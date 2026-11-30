# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 60

**DOSSIER 3 – RÉPONDRE AUX DEMANDES DE DURABILITÉ DES CLIENTS ET SÉCURISER LA PLATEFORME COMMUNE (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
