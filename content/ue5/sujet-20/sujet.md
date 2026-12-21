# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 20

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER LE SYSTÈME D'INFORMATION COMMUN SUR « VÉLARDIS 2030 » ET PRÉPARER L'ARRIVÉE DE L'IA GÉNÉRATIVE CHEZ LES CONSEILLERS | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER, EXPLOITER ET PARTAGER LES DONNÉES DES VOYAGES | 13 points | 59 min |
| DOSSIER 3 | RÉPONDRE AUX DEMANDES DE DURABILITÉ DES CLIENTS ET SÉCURISER LA PLATEFORME COMMUNE | 13 points | 58 min |

Le sujet comporte 17 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation du GIE VÉLARDIS et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Ce qui change pour les agences (note de Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données, juillet 2027, et témoignages) |
|  | Annexe 1.3 | Le système d'information commun et sa gouvernance (constats de la DSI, juillet 2027) |
|  | Annexe 1.4 | Le projet d'assistant d'IA générative des conseillers (note de M. Julien CASTELBRAN, responsable des études et du mid-office à la DSI, août 2027) |
|  | Annexe 1.5 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les politiques voyage et les réservations (note de Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données, juin 2027) |
|  | Annexe 2.2 | Les billets non utilisés et les réservations hors politique, 2024 à 2026 (tableaux de Mme Solène CARVIGNY, mai 2027) |
|  | Annexe 2.3 | À qui sont les données des voyages ? (extraits d'échanges reçus par la DSI, mai à juillet 2027) |
|  | Annexe 2.4 | La proposition de TÉLIOVA pour les commissions hôtelières (note de Mme Ophélie VARENGUEL, responsable des achats et partenariats, juin 2027, et extraits de la proposition) |
|  | Annexe 2.5 | Les alertes de l'outil de réservation en ligne (note de M. Régis TALMONIER, responsable du centre d'assistance, août 2027) |
|  | Annexe 2.6 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Les demandes des grands clients (courriel d'un grand client, mai 2027, et note de Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données, juin 2027) |
|  | Annexe 3.2 | Les équipements et le numérique dans le réseau (constats de Mme Margaux GORSEVAL, responsable du support et des postes de travail à la DSI, juin 2027) |
|  | Annexe 3.3 | Les incidents et les faiblesses de la plateforme commune (note de M. Loïc BRASSENAY, ingénieur de la DSI chargé de la sécurité à mi-temps, juillet 2027) |
|  | Annexe 3.4 | Qui est responsable de quoi ? (extraits du règlement intérieur du GIE et témoignages, juillet 2027) |
|  | Annexe 3.5 | La revue demandée par le conseil des membres (courriel de M. Hervé LANDROVAL, président du conseil des membres, août 2027) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION COMMUN SUR « VÉLARDIS 2030 » ET PRÉPARER L'ARRIVÉE DE L'IA GÉNÉRATIVE CHEZ LES CONSEILLERS (14 points)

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

---

## DOSSIER 2 – ORGANISER, EXPLOITER ET PARTAGER LES DONNÉES DES VOYAGES (13 points)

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

---

## DOSSIER 3 – RÉPONDRE AUX DEMANDES DE DURABILITÉ DES CLIENTS ET SÉCURISER LA PLATEFORME COMMUNE (13 points)

### ANNEXE 3.1 – Les demandes des grands clients (courriel d'un grand client, mai 2027, et note de Mme Solène CARVIGNY, responsable de l'offre aux entreprises et des données, juin 2027)

**Courriel de la directrice du développement durable d'un groupe pharmaceutique (9 000 salariés), client d'une agence de Rennes** : « Notre groupe publie son état de durabilité selon les ESRS. Les déplacements de nos salariés font partie des émissions de notre chaîne de valeur, et notre auditeur de durabilité nous a demandé d'en justifier les chiffres. À partir de l'exercice 2027, nous attendons de votre réseau, pour chaque déplacement : le mode de transport, la distance, la classe, le nombre de nuitées à l'hôtel et les émissions estimées, avec la méthode et les facteurs d'émission utilisés. Ces données devront pouvoir être rattachées à chaque réservation, et notre auditeur devra pouvoir les vérifier. Nous voulons le fichier de l'exercice 2027 avant la fin de février 2028. Aujourd'hui, je reçois deux chiffres différents pour les mêmes vols. »

**Note de Mme Solène CARVIGNY**

Les 45 grands clients nous adressent tous, à quelques nuances près, la même demande. En 2026, ils ont fait environ 350 000 réservations dans nos agences : 140 000 en avion, 105 000 en train, 77 000 à l'hôtel et 28 000 en location de voitures et autres.

Ce que nous savons faire aujourd'hui :
- **Avion.** L'outil de réservation en ligne affiche une estimation des émissions de chaque vol, calculée selon la méthode de l'éditeur. Nous ne connaissons ni le détail de cette méthode, ni ses facteurs d'émission. L'éditeur les a changés en mars 2026 sans nous prévenir : pour un même trajet, les chiffres du premier et du deuxième trimestre de 2026 ne sont pas comparables. En 2026, l'outil a estimé les émissions de 120 000 vols des grands clients, réservés dans l'outil par les voyageurs ou par les conseillers.
- **Réservations faites hors de l'outil.** Les 20 000 autres vols ont été réservés par les conseillers directement sur le site d'une compagnie, puis ressaisis en partie dans l'outil. Ils n'ont aucune estimation ; ils n'apparaissent pas dans le rapport des émissions.
- **Train et hôtel.** Ni l'outil en ligne, ni le mid-office n'estiment les émissions des trajets en train et des nuitées. Pour le train, la distance n'est pas enregistrée dans le dossier ; pour l'hôtel, le nombre de nuitées l'est, mais pas toujours le pays.
- **Trois agences** (Amiens, Brest et Laval) calculent elles-mêmes, dans des tableurs, les émissions du train et de l'hôtel pour six grands clients, chacune avec ses propres facteurs d'émission, trouvés sur des sites différents ; l'une d'elles recalcule aussi les vols avec ses propres facteurs.
- **Reporting.** Les émissions sont ajoutées au rapport trimestriel en tableur des grands clients. Quand une erreur est trouvée, le tableur est corrigé et renvoyé, sans indiquer ce qui a changé.

Deux clients ont relevé des écarts en 2026. Le premier, client de l'une des trois agences, a reçu pour le même trimestre deux chiffres des émissions de ses vols, écartés d'environ 20 % : celui du tableur de l'agence et celui du rapport trimestriel. Le second a compté environ 3 000 vols dans les notes de frais de ses salariés, contre 2 600 dans notre rapport : les vols réservés par téléphone manquaient.

Les données de janvier à septembre 2027 sont dans les dossiers de réservation, le mid-office et les progiciels de back-office des agences, avec les mêmes lacunes. Les grands clients ne nous demandent aucun bilan des émissions du GIE lui-même.

### ANNEXE 3.2 – Les équipements et le numérique dans le réseau (constats de Mme Margaux GORSEVAL, responsable du support et des postes de travail à la DSI, juin 2027)

**Les postes des agences.** Les 38 agences ont environ 900 postes de travail. Chaque agence choisit et achète les siens, auprès d'une vingtaine de fournisseurs au total, et les renouvelle en moyenne tous les quatre ans, soit environ 225 postes par an pour le réseau. En 2026, 230 postes ont été remplacés : 60 ont été donnés ou revendus aux salariés, 40 ont été déposés en déchetterie, les 130 autres sont stockés dans les agences. Aucune reprise n'est organisée et aucune agence ne sait ce que deviennent ses anciens postes. En 2026 aussi, la nouvelle version de l'outil commercial utilisé par une dizaine d'agences demandait plus de mémoire : ces agences ont remplacé 120 postes de trois ans, alors qu'un ajout de mémoire aurait suffi.

**Le centre d'assistance.** Les 20 postes du centre d'assistance du siège ont chacun trois écrans. Ils restent allumés jour et nuit, alors que quatre conseillers seulement travaillent la nuit.

**Les usages.** En 2026, les agences ont imprimé environ 250 000 carnets de voyage, souvent par habitude, alors que l'outil en ligne envoie le même carnet au voyageur par courriel. Il n'existe aucune charte commune d'usage du numérique.

**Les agences engagées.** Trois agences mènent une démarche de numérique responsable : celle de Nantes garde ses postes six ans et achète des postes reconditionnés ; celle de Caen n'imprime plus de carnets ; celle de Lille a formé ses salariés. Les 35 autres ne font rien de particulier.

**Une idée en débat.** La dirigeante de l'agence de Nantes propose que le GIE porte une centrale d'achat et de reconditionnement : un catalogue commun de postes durables et réparables, des postes reconditionnés, la reprise des anciens postes pour les reconditionner ou les recycler par une filière agréée. Plusieurs dirigeants hésitent : « chaque agence doit rester libre de choisir son matériel » ; « nous n'avons pas le temps de changer nos habitudes ».

Aucun chiffre d'empreinte n'est disponible pour le réseau ; aucun calcul d'empreinte n'est demandé. Aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 3.3 – Les incidents et les faiblesses de la plateforme commune (note de M. Loïc BRASSENAY, ingénieur de la DSI chargé de la sécurité à mi-temps, juillet 2027)

La plateforme commune comprend l'outil de réservation en ligne, le mid-office, le progiciel de back-office et de facturation, la base du programme hôtelier et l'outil du centre d'assistance (annexe 1.1). Les conseillers des agences y accèdent par l'internet, depuis les postes de leur agence.

**A. Ce qui s'est passé en 2026**
- **Une panne d'une journée.** Le mardi 17 mars 2026, une mise à jour de l'éditeur a rendu l'outil de réservation en ligne indisponible de 7 heures à 19 heures. Aucune agence n'a pu réserver dans l'outil. Les conseillers ont pris les demandes urgentes par téléphone et réservé sur les sites des compagnies, puis tout ressaisi : environ 4 000 réservations ont été différées. Aucune procédure de secours commune n'existait. Depuis, l'éditeur fait ses mises à jour la nuit et peut revenir à la version précédente en moins d'une heure.
- **Un rançongiciel dans une agence.** En octobre 2026, un rançongiciel, arrivé par un courriel piégé, a chiffré les 25 postes et le serveur de fichiers d'une agence d'Évreux (28 salariés). L'agence n'a pu travailler que par téléphone pendant cinq jours ; elle n'avait pas de sauvegarde hors ligne. Ses conseillers étaient connectés à l'outil en ligne et au mid-office au moment de l'attaque. La plateforme n'a pas été atteinte : « nous avons eu de la chance », dit l'équipe d'exploitation.
- **Des comptes de voyageurs détournés.** 120 comptes de voyageurs de l'outil en ligne ont été utilisés par des fraudeurs, qui en avaient obtenu le mot de passe.

**B. Ce que montre la revue de juin 2027**
- Les conseillers se connectent à l'outil en ligne et au mid-office avec un identifiant et un mot de passe, sans second facteur.
- Les agences disposent de 700 comptes sur l'outil en ligne et le mid-office, pour 620 salariés en poste qui en ont besoin : 80 comptes appartiennent à des salariés partis, que leur agence n'a pas signalés ; 12 d'entre eux ont été utilisés après le départ, dont celui d'un ancien conseiller passé chez un concurrent.
- Environ 40 000 profils de voyageurs (identité, numéro de passeport, préférences, cartes de fidélité) ont été exportés en tableur de l'outil en ligne vers les outils commerciaux de 22 agences, puis complétés par les agences. Nul ne sait qui accède à ces copies, ni comment elles sont protégées.
- Lors des renouvellements de contrats de 2027, 9 des 45 grands clients ont envoyé un questionnaire sur les mesures de sécurité appliquées par toutes les agences qui traitent leurs voyageurs. Le GIE n'a pu répondre que pour la plateforme commune. Un grand client, qui pèse 2 % du volume d'affaires, subordonne la reconduction de son contrat à un plan de sécurité commun au réseau d'ici la fin de 2028.
- Il n'existe aucune analyse des risques commune au GIE et aux agences, et aucune exigence de sécurité n'est imposée aux membres. Aucun plan de continuité commun n'existe.

**C. Les échelles retenues par l'administratrice**

| Niveau | Vraisemblance | Gravité |
|---|---|---|
| 1 – faible | jamais constaté et peu plausible | gêne d'une seule agence pendant moins d'une journée, sans atteinte aux données des voyageurs ni aux clients |
| 2 – moyen | plausible, ou déjà constaté mais dont les causes ont été corrigées depuis | toutes les agences gênées pendant une journée au plus, ou une agence arrêtée plusieurs jours, ou données de quelques voyageurs touchées, ou perte de quelques grands clients |
| 3 – fort | constaté dans le réseau depuis 2026 et dont les causes demeurent, ou faiblesse connue non corrigée | toutes les agences arrêtées plus d'une journée, ou données personnelles de milliers de voyageurs divulguées, ou départ d'une part importante des grands clients |

Quand plusieurs niveaux conviennent, on retient le plus élevé. Les risques dont la vraisemblance et la gravité sont toutes deux de niveau 3 sont traités en priorité. Aucun essai technique de sécurité ni aucun réglage d'équipement n'est à proposer.

### ANNEXE 3.4 – Qui est responsable de quoi ? (extraits du règlement intérieur du GIE et témoignages, juillet 2027)

**Extraits du règlement intérieur du GIE**
- « Le GIE met à la disposition de ses membres le système d'information commun, le centre d'assistance et le programme hôtelier. L'administratrice en organise le fonctionnement. »
- « Chaque membre choisit, acquiert et gère ses postes de travail, ses outils commerciaux et sa messagerie. »
- « Les règles communes à tous les membres sont adoptées par l'assemblée des membres, à la majorité des deux tiers, sur proposition du conseil des membres. »

Le règlement intérieur ne dit rien de la sécurité. Chaque agence gère seule ses postes, ses comptes et sa messagerie. Le GIE n'a pas de responsable de la sécurité des systèmes d'information : M. Loïc BRASSENAY y consacre la moitié de son temps, l'autre moitié à l'exploitation des serveurs.

**Mme Armelle QUINTAVEL, dirigeante d'une agence de Lisieux (6 salariés)** : « Je refuse que le GIE vienne contrôler nos postes. Nous sommes une société indépendante : notre informatique, c'est notre affaire. Et je n'ai ni le temps ni l'argent pour des audits. »

**M. Gaëtan ROUVELLIER, dirigeant d'une agence du Havre (50 salariés)** : « Après le rançongiciel d'Évreux, mes clients m'ont demandé ce que nous faisions. Je n'ai rien pu leur dire pour le réseau. Je préfère des règles communes, même contraignantes, à une attaque qui nous arrêterait tous. Mais il faut que le GIE nous aide : comme la plupart des agences, nous n'avons pas d'informaticien. »

**M. Loïc BRASSENAY** : « Je n'ai aucun interlocuteur désigné dans les agences. Quand un compte doit être fermé, j'écris au dirigeant, qui ne répond pas toujours. »

**Mme Inès FAUCHERAND, déléguée à la protection des données** : « Les copies des profils dans les outils commerciaux des agences ne figurent dans aucun registre. Si l'une d'elles fuyait, je ne saurais ni qui prévenir dans l'agence, ni comment tenir le délai de notification. »

**Décision du conseil des membres (juin 2027)** : le conseil veut un socle de sécurité commun au GIE et à tous ses membres, applicable avant la fin de 2028 et proposé à l'assemblée des membres de juin 2028. Il demande qu'il reste « à la portée d'une agence de quatre salariés ».

### ANNEXE 3.5 – La revue demandée par le conseil des membres (courriel de M. Hervé LANDROVAL, président du conseil des membres, août 2027)

« Avant d'envoyer, en février 2028, les premières données d'émissions de l'exercice 2027 à nos 45 grands clients, le conseil veut s'assurer qu'elles sont fiables. Il a demandé à Mme Nadège SORBELIN, chargée de l'audit et du contrôle interne de l'agence de Lille (70 salariés), la plus grande du réseau, de mener en janvier 2028 une revue de la chaîne de ces données, de la réservation jusqu'au fichier remis à chaque client. Pour l'exercice 2027, cette chaîne partira des réservations de l'outil en ligne et de celles que les conseillers font hors de l'outil, passera par le mid-office et les progiciels de back-office, reprendra pour le premier semestre les tableurs des trois agences, appliquera une table de facteurs d'émission et produira un fichier annuel par client. Comment cette revue sera-t-elle menée, et que devra-t-elle tester ? Les auditeurs de durabilité de nos clients pourront demander à remonter d'un chiffre jusqu'à la réservation. »

La revue n'est ni un audit légal, ni la vérification des informations de durabilité des clients. Ni son calendrier détaillé, ni le rapport de la revue ne sont à établir.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Information de durabilité | directive (UE) 2022/2464 (CSRD), modifiée par les directives (UE) 2025/794 et 2026/470 (« Omnibus I », en vigueur depuis le 18/03/2026) ; règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées) | les entreprises dans le champ de la CSRD établissent un état de durabilité selon les ESRS, fondé sur la double matérialité (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise) et couvrant sa chaîne de valeur ; les ESRS comprennent des normes transversales et des normes thématiques (environnement, dont le changement climatique ; social ; gouvernance) ; les ESRS révisées s'appliquent aux exercices ouverts à compter du 01/01/2027 ; l'état de durabilité est vérifié par un auditeur de durabilité. Les 45 grands clients publient selon les ESRS ; le GIE leur fournit des données ; aucun assujettissement n'est à déterminer |
| Émissions de gaz à effet de serre | GHG Protocol, *Corporate Accounting and Reporting Standard* (édition révisée de 2004) et *Scope 3 Standard* (2011), WRI et WBCSD | distingue les émissions directes (scope 1), les émissions indirectes liées à l'énergie achetée (scope 2) et les autres émissions indirectes de la chaîne de valeur (scope 3), parmi lesquelles les déplacements professionnels des salariés ; aucun calcul n'est demandé |
| Numérique responsable | loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (« REEN ») | sensibiliser au numérique responsable ; limiter le renouvellement des terminaux (lutte contre l'obsolescence logicielle, reconditionnement) ; promouvoir des usages et des services numériques sobres ; des centres de données et des réseaux moins consommateurs |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles sont protégées par des mesures de sécurité adaptées au risque ; une violation de données est une atteinte, accidentelle ou illicite, à leur confidentialité, à leur intégrité ou à leur disponibilité ; elle est notifiée à l'autorité de contrôle dans les meilleurs délais et, si possible, dans les 72 heures après en avoir pris connaissance, sauf si elle ne présente pas de risque pour les personnes ; elle est communiquée aux personnes concernées si le risque est élevé ; toute violation est documentée, même non notifiée |
| Sécurité de l'information | ISO/IEC 27001:2022 | norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques, avec l'engagement de la direction et une amélioration continue ; son annexe A compte 93 mesures en quatre thèmes (organisationnelles, liées aux personnes, physiques, technologiques) |
| Gestion des risques | ISO/IEC 27005:2022 | lignes directrices de gestion des risques liés à la sécurité de l'information : identifier, analyser, évaluer puis traiter les risques et les surveiller ; quatre options de traitement : réduire le risque, l'accepter, l'éviter ou le transférer |
| Bonnes pratiques | Guide d'hygiène informatique de l'ANSSI, version de 2017 | guide de 42 mesures de sécurité, en niveau standard et renforcé, qui portent notamment sur la sensibilisation, l'authentification, la gestion des comptes, les mises à jour, les sauvegardes et le cloisonnement |

### Travail à faire

Le plan « VÉLARDIS 2030 » promet aux grands clients des données fiables sur leurs déplacements, dont leurs émissions, et la protection de la plateforme commune dont dépend chaque agence. Or les émissions ne sont estimées que pour une partie des vols, selon des méthodes qui diffèrent ; les postes des agences sont renouvelés sans règle commune ; une panne et un rançongiciel ont montré la fragilité du réseau, et personne ne sait qui, du GIE ou des agences, répond de la sécurité. Mme ARBOUZAC vous demande d'organiser la chaîne des données d'émissions, de proposer une démarche de numérique responsable pour le réseau, d'analyser et de traiter les risques de la plateforme, de définir le socle de sécurité commun au GIE et à ses membres, enfin de préparer la revue de la chaîne des données d'émissions demandée par le conseil des membres. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les données d'émissions demandées par les grands clients (3,5 points)**

a) Après avoir présenté, en principe et d'après l'annexe 3.6, ce que les ESRS attendent des informations de durabilité publiées par les grands clients, analysez, à partir de l'annexe 3.1, les exigences de collecte, de traçabilité et de fiabilité que leurs demandes font peser sur le système d'information du GIE, ainsi que le rôle de la DSI. Aucun assujettissement n'est à déterminer et aucun calcul d'émissions n'est demandé.

b) Proposez quatre mesures qui organisent la chaîne des données d'émissions, de la réservation au fichier remis au client, dans une stratégie de système d'information responsable, chacune justifiée par un constat de l'annexe 3.1. Précisez l'indicateur qui permettrait de suivre la chaîne (formule, source, fréquence, cible, axe).

**3.2 – Le numérique responsable dans le réseau (2 points)**

a) Après avoir distingué la sobriété numérique du Green IT, proposez, à partir de l'annexe 3.2, trois actions de numérique responsable pour le réseau : une sur le cycle de vie des postes, une sur les achats et le reconditionnement mis en commun, une sur les usages. Aucun calcul d'empreinte n'est demandé.

b) Proposez la gouvernance qui ferait adopter ces actions par 38 sociétés indépendantes (instance, charte, engagements des agences), ainsi que l'indicateur qu'elle suivrait (formule, source, fréquence, cible, axe).

**3.3 – Les risques de la plateforme commune (3 points)**

a) Identifiez, à partir de l'annexe 3.3, quatre risques de la plateforme commune, un de chaque type (cybermenace, défaillance opérationnelle, risque réglementaire, risque métier), chacun formulé comme un événement redouté avec sa cause et sa conséquence. Cotez-les avec les échelles de l'annexe et classez-les.

b) Pour les deux risques les plus graves, indiquez l'option de traitement retenue et deux mesures. Situez ensuite, en principe et d'après l'annexe 3.6, les obligations du RGPD en cas de violation de données personnelles et l'apport de l'ISO/IEC 27001:2022 au GIE, sans déterminer qui, du GIE ou des agences, est responsable du traitement.

**3.4 – Le socle de sécurité commun au GIE et à ses membres (3 points)**

a) Après avoir défini une politique de sécurité du système d'information fondée sur l'analyse des risques, présentez, à partir des annexes 3.3 et 3.4, quatre principes du socle de sécurité commun au GIE et à ses 38 membres, chacun justifié par un constat.

b) Répartissez les rôles et les responsabilités de la sécurité entre le GIE et les agences : l'administratrice, vous-même, le responsable de la sécurité du GIE, à désigner, les dirigeants d'agences et leurs référents sécurité, la déléguée à la protection des données. Proposez ensuite deux moyens de faire respecter le socle par des membres indépendants, en répondant à Mme QUINTAVEL.

**3.5 – La revue de la chaîne des données d'émissions (1,5 point)**

Après avoir précisé ce qu'est un contrôle clé, présentez, à partir des annexes 3.1 et 3.5, les étapes de la revue demandée par le conseil des membres (cartographie du processus, évaluation des risques, contrôles clés), puis deux contrôles clés que Mme SORBELIN devra tester, chacun avec le risque qu'il couvre et la manière de le tester.
