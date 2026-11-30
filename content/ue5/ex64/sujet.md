# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 64

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « VALBRUNOIS 2030 » ET PRÉPARER LE NOUVEAU SYSTÈME ÉDITORIAL (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 22, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2027. VALBRUNE MÉDIAS est une société coopérative d'intérêt collectif (SCIC) constituée en société anonyme, dont le siège est à Valbrune, ville fictive de 160 000 habitants du Centre-Est de la France. Elle édite *Le Valbrunois*, quotidien régional fondé en 1945, en neuf éditions locales qui couvrent trois départements, ainsi que son site, son application et douze lettres d'information. Depuis 2021, la coopérative réunit trois collèges de sociétaires : 210 salariés, 5 400 lecteurs et 60 partenaires locaux. En 2026, *Le Valbrunois* a vendu 48 000 exemplaires papier par jour en moyenne et comptait 30 000 abonnés numériques. Son chiffre d'affaires s'est élevé à 56 M€. La coopérative emploie 440 salariés, dont 160 journalistes, et travaille avec 280 correspondants locaux. Les organisations, les personnes et les données de ce cas sont fictives.

Le plan « Valbrunois 2030 », adopté en juin 2027 par le conseil d'administration, fixe quatre objectifs. Le premier est de porter les abonnés numériques de 30 000 à 50 000 en 2030, pour compenser la baisse des ventes papier, d'environ 5 % par an. Le deuxième est de passer à une rédaction unique, qui produit d'abord pour le numérique puis pour le papier, avec un nouveau système éditorial. Le troisième est de valoriser les contenus, les archives et les données des lecteurs sans trahir leur confiance. Le quatrième est de protéger les sources des journalistes, de garantir la disponibilité du site lors des grands événements et de réduire l'empreinte environnementale du numérique. Le système d'information s'est construit pour le journal papier : le numérique a été ajouté outil par outil.

Vous êtes directeur (directrice) des opérations et du numérique de VALBRUNE MÉDIAS depuis juin 2027. Vous dirigez la direction des systèmes d'information, l'équipe produit numérique, la fabrication et la relation avec les abonnés, et vous rendez compte à la directrice générale, Mme Solène DARBORIEUX. Elle vous demande trois travaux : aligner le système d'information sur « Valbrunois 2030 » et préparer le nouveau système éditorial (dossier 1) ; organiser et exploiter les données des contenus, des lecteurs et des archives (dossier 2) ; piloter, sécuriser et rendre plus sobre le numérique du journal (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de VALBRUNE MÉDIAS et chiffres clés

VALBRUNE MÉDIAS est une société coopérative d'intérêt collectif (SCIC) constituée en société anonyme à conseil d'administration, dont le siège est à Valbrune, ville fictive du Centre-Est de la France. Elle édite *Le Valbrunois*, quotidien régional fondé en 1945, devenu coopérative en 2021 après sa cession par un groupe de presse national. Le journal paraît en neuf éditions locales, préparées par neuf agences locales, qui couvrent trois départements, désignés dans ce cas par leur position (« le département du Nord de la zone », « l'agence de la vallée »…). Il publie aussi un site, une application et douze lettres d'information. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Le statut et la gouvernance**

| Instance | Composition et rôle |
|---|---|
| Sociétaires | trois collèges : 210 salariés, 5 400 lecteurs, 60 partenaires locaux (associations, entreprises et organismes) |
| Conseil d'administration | douze membres issus des trois collèges, présidé par M. Bernard SAULCHÈRE ; il a adopté le plan « Valbrunois 2030 » en juin 2027 |
| Direction générale | Mme Solène DARBORIEUX, directrice générale salariée |
| Comité de direction | la directrice générale, le rédacteur en chef, et les directeurs (directrices) des abonnements et du marketing, de la publicité, administratif et financier, des ressources humaines, et des opérations et du numérique |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Éditions locales et agences locales | neuf éditions, neuf agences |
| Exemplaires papier vendus par jour, en moyenne | 48 000, dont 36 000 par abonnement (portage ou poste) ; ventes en baisse d'environ 5 % par an |
| Abonnés numériques | 30 000 ; objectif du plan : 50 000 en 2030 |
| Visites du site et de l'application | 8 millions par mois |
| Lettres d'information | douze lettres, 150 000 inscrits |
| Impression et portage | impression confiée à un imprimeur extérieur, portage à une société de portage |
| Archives numérisées, depuis 1945 | 1,3 million de pages et 2,5 millions de photos |

**Le chiffre d'affaires en 2026 (56 M€)**

| Nature | Montant |
|---|---|
| Ventes papier (au numéro et par abonnement) | 31 M€ |
| Abonnements numériques | 7 M€ |
| Publicité et petites annonces | 14 M€ |
| Événements et autres | 4 M€ |

Le résultat de l'exercice 2026 est proche de l'équilibre.

**L'effectif (440 salariés)**

| Direction | Effectif |
|---|---|
| Rédaction | 190, dont 160 journalistes, répartis entre le siège et les neuf agences |
| Abonnements et relation avec les lecteurs | 60 |
| Publicité | 50 |
| Fabrication (maquette, prépresse, photothèque et documentation) | 45 |
| Numérique | 40 : direction des systèmes d'information (DSI) 22, équipe produit numérique 18 |
| Fonctions support | 45 |
| Direction | 10 |

Le journal travaille en outre avec 280 correspondants locaux, non salariés, qui envoient textes et photos.

**Le système d'information en quelques lignes**

En 2026, les dépenses du système d'information ont atteint 3,4 M€, dont 0,6 M€ d'hébergement en nuage du site et de l'application.

- **Rédaction et fabrication** : système éditorial de rédaction et de mise en page du papier, installé en 2012 sur les serveurs de la salle informatique du siège, fourni par un petit éditeur ; outil de gestion des contenus du site et de l'application, hébergé chez un fournisseur d'informatique en nuage ; les contenus sont ressaisis ou recopiés d'un outil à l'autre ; photothèque et base des archives numérisées, vieillissantes.
- **Lecteurs et annonceurs** : outil de gestion des abonnements et de la facturation ; outil de gestion de la publicité ; outil de mesure d'audience ; outil d'envoi des lettres d'information.
- **Outils communs** : messagerie et bureautique en ligne ; tableurs.
- **Correspondants** : textes et photos envoyés par messagerie ou par un formulaire en ligne.
- **Parc** : 470 ordinateurs portables et 300 téléphones.
- **Projet en cours de cadrage** : le système éditorial multisupport ENCRIVE, un service en ligne sur abonnement de la société PAGINOR, qui remplacera le système éditorial de 2012 et l'outil de gestion des contenus du site.

**Organigramme simplifié (novembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | conseil d'administration | président : M. Bernard SAULCHÈRE |
| Conseil d'administration | direction générale | Mme Solène DARBORIEUX, directrice générale |
| Directrice générale | rédaction en chef | M. Gaëtan LAMBERNE, rédacteur en chef |
| | direction des abonnements et du marketing | Mme Léonie FARGEVAL, directrice |
| | direction de la publicité | M. Thibaut ROCHEMARIN, directeur |
| | direction administrative et financière | Mme Claire MONTESSAC, directrice |
| | direction des ressources humaines | M. Rémi PORCHERAND, directeur |
| | direction des opérations et du numérique : DSI, équipe produit numérique, fabrication, relation avec les abonnés | vous ; DSI : M. Fabien TRÉMOULAS ; responsable du produit numérique : Mme Inès VALDEROUX |
| Rédacteur en chef | neuf agences locales, chacune dirigée par un chef (une cheffe) d'agence | chefs d'agence |

### ANNEXE 1.2 – Le journal face à « Valbrunois 2030 » (témoignages recueillis en octobre 2027, extraits du plan et chiffres)

**A. Les témoignages**

**M. Gaëtan LAMBERNE, rédacteur en chef** : « Toute la journée tourne autour du bouclage du soir, à 22 h 30, sept jours sur sept. La conférence de rédaction de 10 heures choisit les pages du lendemain ; le site vient après. Nos neuf agences écrivent pour le papier : un article est calibré pour une page, et l'équipe du site le reprend le lendemain matin. Une information locale sort donc en ligne après le journal, quand tout le monde l'a déjà vue ailleurs. Je veux une rédaction unique qui publie d'abord en ligne, à toute heure, puis qui construit le papier. Mais nos journalistes, surtout en agence, n'ont ni l'habitude de publier d'abord en ligne ni les outils pour le faire. »

**Mme Léonie FARGEVAL, directrice des abonnements et du marketing** : « Les abonnements numériques rapportent 7 M€, contre 31 M€ pour le papier. Le plan en fait notre première ressource à terme. Un lecteur s'abonne pour l'information de sa commune, qu'il ne trouve nulle part ailleurs, au moment où elle se produit. Nous ne vendrons pas en ligne une information que nous publions le lendemain. »

**M. Fabien TRÉMOULAS, DSI** : « La DSI passe l'essentiel de son temps à maintenir : le système éditorial de 2012, les serveurs du siège, l'outil des abonnements, les postes. Le système éditorial n'a qu'une sortie, la page papier. Pour publier sur le site, on copie le texte dans l'outil du site, on ressaisit le titre et les légendes, on recharge les photos depuis la photothèque. Les demandes de l'équipe produit s'empilent : nous les traitons entre deux urgences de bouclage. Personne ne m'a demandé ce que le système d'information devait devenir. »

**B. Extraits du plan « Valbrunois 2030 » (juin 2027)**

- « L'abonnement numérique deviendra la première ressource du journal à l'horizon du plan. Il repose sur l'information locale, publiée vite et en continu. »
- « La rédaction devient unique : siège et agences produisent d'abord pour le numérique, puis pour le papier. »
- « La stratégie du journal fixe le cap. Elle exige de nouveaux choix technologiques, au premier rang desquels un système éditorial en ligne et multisupport, qui transformeront ensuite l'infrastructure et les processus du système d'information. »

**C. Quelques chiffres (rédaction en chef, direction des abonnements et du marketing, DSI)**

| Indicateur | 2024 | 2025 | 2026 | Cible du plan |
|---|---|---|---|---|
| Abonnés numériques au 31 décembre | 24 000 | 27 000 | 30 000 | 50 000 en 2030 |
| Exemplaires papier vendus par jour, en moyenne | 53 000 | 50 500 | 48 000 | — |
| Part des articles publiés en ligne avant leur parution dans le papier | 10 % | 15 % | 20 % | 80 % |
| Délai moyen de mise en ligne d'une information locale, de sa réception par la rédaction à sa publication sur le site | 20 h | 19 h | 18 h | moins de 2 h |
| Demandes de l'équipe produit en attente à la DSI au 31 décembre | 40 | 70 | 110 | — |

### ANNEXE 1.3 – La fonction numérique et la maturité numérique de la rédaction (note de Mme Inès VALDEROUX, responsable du produit numérique, et résultats d'une évaluation, octobre 2027)

**A. La DSI et l'équipe produit numérique**

- **La DSI** compte 22 personnes : le DSI, 7 personnes pour l'exploitation et les infrastructures, 5 pour le système éditorial et les applications de la rédaction, 4 pour l'outil des abonnements et les applications de gestion, 5 pour le support et les postes de travail. Elle fait tourner les outils dont dépendent le bouclage, la facturation des abonnés et la paie. Elle met les applications en production une fois par mois, la nuit du premier mardi, pendant une fenêtre de maintenance.
- **L'équipe produit numérique** compte 18 personnes : la responsable, 3 chefs de produit (site, application, lettres d'information), 8 développeurs, 2 designers, 2 analystes des données d'audience et 2 éditeurs web, qui reprennent en ligne les articles des agences. Créée en 2023, elle était rattachée à la direction des abonnements et du marketing jusqu'en juin 2027 ; elle est depuis rattachée au directeur (à la directrice) des opérations et du numérique. Elle travaille par cycles de deux semaines et voudrait livrer une amélioration du site ou de l'application à la fin de chaque cycle.
- **Les mises en production** : en 2026, l'équipe produit a mené 26 cycles, mais le site et l'application n'ont connu que 12 mises en production, celles des fenêtres de la DSI. Une amélioration prête attend jusqu'à quatre semaines. Le site dépend de l'outil des abonnements, maintenu par la DSI, pour reconnaître les abonnés et leur ouvrir les articles réservés.
- **L'incident de mars 2027** : une nouvelle page d'abonnement, mise en ligne par l'équipe produit hors de la fenêtre de la DSI, a bloqué pendant quatre heures la connexion de tous les abonnés numériques. Depuis, la DSI refuse toute mise en production hors fenêtre.
- **Les arbitrages** : la rédaction, le marketing et la publicité adressent leurs demandes à la DSI ou à l'équipe produit, selon les habitudes de chacun. Aucune instance ne fixe les priorités entre une demande de la rédaction, une demande du marketing et une mise à jour de la DSI. « C'est celui qui insiste le plus qui est servi », résume Mme VALDEROUX.
- **Les positions** : M. TRÉMOULAS : « Le soir du bouclage, rien ne doit bouger. La stabilité d'abord. » Mme VALDEROUX : « Nous perdons des semaines à attendre une fenêtre, et nos concurrents en ligne n'attendent pas. »

**B. L'évaluation de la maturité numérique de la rédaction (septembre 2027)**

L'équipe produit et la rédaction en chef ont évalué la maturité numérique de la rédaction sur une grille à cinq niveaux, inspirée des niveaux de maturité du CMMI. La rédaction du siège compte 100 journalistes ; les neuf agences en comptent 60 au total, avec les 280 correspondants.

*La grille*

| Dimension | 1 – Initial | 2 – Géré | 3 – Défini | 4 – Quantitativement géré | 5 – En optimisation |
|---|---|---|---|---|---|
| Usage des outils numériques | chacun utilise les outils à sa façon ; textes et photos circulent par messagerie | une partie de l'équipe utilise les outils du site, selon des consignes propres au service ou à l'agence | tous les journalistes publient eux-mêmes en ligne, avec les mêmes outils et des règles écrites communes à toute la rédaction | les délais et la qualité de la publication en ligne sont mesurés et suivis | les outils et les usages sont améliorés en continu à partir des mesures et des retours |
| Production pour le numérique | les articles sont écrits pour le papier et repris en ligne ensuite par d'autres | certaines informations sont publiées en ligne avant le papier, à l'initiative d'un chef de service ou d'agence | une règle commune « numérique d'abord » s'applique à toute l'équipe, avec un planning de publication en ligne | des objectifs chiffrés de publication en ligne sont fixés et suivis | de nouveaux formats sont expérimentés et évalués |
| Données d'audience | elles ne sont pas consultées | elles sont consultées de temps en temps, par quelques personnes | elles sont présentées chaque jour en conférence de rédaction et servent aux choix éditoriaux | des objectifs d'audience et d'abonnements sont suivis par rubrique et par édition | elles servent à tester et à améliorer les contenus |
| Formation au numérique | aucune ; chacun se forme seul | des formations ponctuelles, à la demande | un parcours commun suivi par tous les journalistes | les effets des formations sont mesurés | la formation est continue et s'adapte aux besoins |

**Règle de positionnement** : une entité atteint un niveau lorsque toutes ses dimensions l'atteignent ; son niveau est donc celui de sa dimension la moins avancée.

*Les observations*

| Dimension | Rédaction du siège | Neuf agences locales |
|---|---|---|
| Usage des outils numériques | depuis 2025, les 100 journalistes du siège publient eux-mêmes sur le site, avec les mêmes outils et un guide de publication écrit pour toute la rédaction | les journalistes des agences envoient leurs articles au siège par le système éditorial ; 6 sur 60 publient eux-mêmes en ligne, chacun à sa manière ; les correspondants envoient textes et photos par messagerie |
| Production pour le numérique | les services des sports et de la locale de Valbrune publient en ligne avant le papier les résultats et les faits divers, à l'initiative de leur chef de service ; les autres services écrivent pour le papier | les agences écrivent pour le papier ; leurs articles sont mis en ligne le lendemain matin par les éditeurs web du siège ; seule l'agence de la vallée publie, depuis 2026, les résultats sportifs du dimanche en ligne le soir même, à l'initiative de son chef d'agence |
| Données d'audience | les analystes de l'équipe produit envoient chaque lundi un relevé d'audience par courriel ; trois chefs de service le lisent ; il n'est pas présenté en conférence de rédaction | les agences ne reçoivent aucune donnée d'audience ; aucun chef d'agence n'a accès à l'outil de mesure d'audience |
| Formation au numérique | des formations à l'outil du site sont organisées à la demande des chefs de service : 35 journalistes formés depuis 2025 | aucune formation depuis 2023 ; les journalistes se forment entre eux |

### ANNEXE 1.4 – Le futur système éditorial multisupport ENCRIVE (note de cadrage, schéma de l'existant, projet de contrat et positions internes, octobre 2027)

**A. La note de cadrage (extraits, septembre 2027)**

- **Objet** : remplacer le système éditorial de 2012 et l'outil de gestion des contenus du site par un seul outil, ENCRIVE, dans lequel le journaliste écrit une fois, publie d'abord en ligne, puis où la page papier est mise en page ; le même contenu alimente le site, l'application et les lettres d'information.
- **Solution choisie en principe** par le comité de direction en septembre 2027 : un service en ligne sur abonnement, édité par la société PAGINOR, spécialiste des systèmes éditoriaux pour la presse régionale. Les données (articles, photos importées, pages, comptes des utilisateurs) seront hébergées par PAGINOR, chez un fournisseur d'informatique en nuage. Aucune procédure de choix d'un prestataire n'est à organiser.
- **Liens avec les autres outils** : la photothèque (photos importées et légendées dans ENCRIVE) ; l'outil des abonnements (articles réservés aux abonnés) ; l'outil de mesure d'audience (audience de chaque article affichée dans ENCRIVE) ; l'outil d'envoi des lettres d'information ; l'envoi des pages à l'imprimeur ; un espace de dépôt des textes et photos des correspondants. La base des archives numérisées reste à part.
- **Métiers** : les 12 maquettistes du service de la fabrication ne dessineront plus chaque page : ENCRIVE propose une mise en page à partir de modèles, que la maquette conçoit et ajuste. Les 18 secrétaires de rédaction relisent et hiérarchisent les contenus pour tous les supports, tout au long de la journée, et plus seulement le soir. Les journalistes publient eux-mêmes en ligne. La DSI n'exploite plus de serveurs pour le système éditorial ; elle suit le service rendu par PAGINOR.
- **Dépenses** : le système de 2012 a été acheté (licences, serveurs et installation) et devrait, pour rester dans ce modèle, être racheté et réinstallé, comme tous les dix ans environ. ENCRIVE sera payé par un abonnement annuel, fonction du nombre d'utilisateurs.
- **Calendrier visé** : signature du contrat au premier trimestre 2028, bascule du siège puis des agences en 2028, arrêt du système de 2012 à la fin de 2028. L'éditeur du système de 2012 en assure la maintenance jusqu'à la fin de 2029.

**B. Le schéma de l'existant (flux entre les outils)**

| Flux | De | Vers | Mode |
|---|---|---|---|
| Textes et photos des correspondants | correspondants | journalistes des agences | messagerie ou formulaire en ligne |
| Articles et pages du papier | système éditorial de 2012 (serveurs du siège) | imprimeur | envoi des pages chaque soir |
| Articles publiés en ligne | système éditorial de 2012 | outil de gestion des contenus du site et de l'application (en nuage) | copie du texte, ressaisie du titre et des légendes |
| Photos | photothèque | système éditorial ; outil du site | import dans le premier ; nouveau chargement à la main dans le second |
| Droits d'accès des abonnés | outil des abonnements | outil du site | liaison automatique |
| Audience des articles | site et application | outil de mesure d'audience | automatique ; relevé hebdomadaire envoyé par courriel |
| Contenus des lettres d'information | outil du site | outil d'envoi des lettres | liens copiés à la main |

**C. Le projet de contrat de PAGINOR (points saillants, octobre 2027)**

| Point | Proposition de PAGINOR |
|---|---|
| Durée | cinq ans, puis reconduction tacite par périodes de trois ans |
| Prix | abonnement annuel par utilisateur nommé ; prix révisé chaque année selon la grille tarifaire de PAGINOR en vigueur, sans plafond |
| Niveaux de service | niveaux standard, identiques pour tous les clients : disponibilité de 99,5 % par mois, mesurée du lundi au vendredi, de 8 heures à 19 heures ; assistance du lundi au vendredi, de 9 heures à 18 heures |
| Grands événements | aucune garantie de capacité renforcée les soirs d'élection : « montée en charge selon les ressources disponibles » |
| Versions | quatre nouvelles versions par an, installées par PAGINOR à la date qu'elle choisit |
| Liens avec les autres outils | lien avec la photothèque inclus ; liens avec l'outil des abonnements et l'outil de mesure d'audience « à développer par le client ou sur devis » |
| Localisation des données | non précisée : « chez un fournisseur d'informatique en nuage de premier plan » |
| Réversibilité | une phrase : « En fin de contrat, PAGINOR restituera les données selon des modalités à convenir. » |
| Conditions commerciales | remise de 15 % sur la première année si le contrat est signé avant le 31 décembre 2027 |

PAGINOR compte une quarantaine de journaux clients en Europe. Son directeur commercial a indiqué qu'elle « discute volontiers de la durée et des services, plus difficilement du prix ».

**D. Les positions internes**

**M. Fabien TRÉMOULAS, DSI** : « Je n'aurai plus de serveurs à faire tourner pour le système éditorial, et c'est tant mieux. Mais l'assistance s'arrête à 18 heures, alors que nous bouclons à 22 h 30, sept jours sur sept. Et je ne sais pas comment nous récupérerions quinze ans d'articles et de pages si nous devions quitter PAGINOR. »

**M. Gaëtan LAMBERNE, rédacteur en chef** : « Il me faut l'outil en 2028. Mais je ne veux pas d'une nouvelle version installée la veille d'une soirée électorale, ni d'un outil qui ralentit quand tout le monde vient sur le site. Les maquettistes et les secrétaires de rédaction s'inquiètent : il faudra leur expliquer ce que devient leur travail. »

**Mme Claire MONTESSAC, directrice administrative et financière** : « Un abonnement lisse la dépense, au lieu d'un gros investissement tous les dix ans. Mais cinq ans d'engagement avec un prix révisé sans plafond, c'est un engagement dont je ne maîtrise pas le coût. Je préfère un engagement plus court ou un prix encadré. »

### ANNEXE 1.5 – La documentation et les connaissances locales (note de Mme Martine OSSELANGE, documentaliste, octobre 2027)

- **Le service** : trois documentalistes, au siège, rattachés à la fabrication. Ils répondent aux demandes des journalistes et tiennent à jour les dossiers documentaires de la photothèque.
- **Les fiches locales** : la zone couverte compte 420 communes. Environ 6 000 fiches décrivent les communes et les acteurs locaux (élus, associations, clubs, entreprises, établissements scolaires) : fonctions, coordonnées professionnelles, dates des manifestations. Elles sont dispersées dans 14 tableurs (un par agence, d'autres au siège) et dans les carnets personnels des journalistes. Un même maire figure dans trois tableurs, avec trois numéros différents.
- **Les savoirs des correspondants** : les 280 correspondants connaissent le calendrier des fêtes et des manifestations de leurs communes, les associations actives, les élus et leurs délégations, l'histoire locale. Ces savoirs ne sont écrits nulle part. En 2026, 45 correspondants sont partis ; 30 communes sont restées plus de trois mois sans correspondant, et l'agence a dû tout reconstituer.
- **Aucune règle** : personne n'est responsable des fiches ; aucune règle ne dit qui les crée, qui les met à jour ni quand. Après les élections municipales de mars 2026, un tiers des fiches des maires n'avait toujours pas été mis à jour en septembre 2027. Aucun indicateur ne mesure l'état des fiches ni leur usage.
- **Les effets** : un journaliste d'agence passe en moyenne 20 minutes à retrouver un contact local, ce qui retarde d'autant la mise en ligne d'une information.
- **Les outils** : ENCRIVE propose un module de fiches de référence, consultables depuis l'écran de rédaction, que chaque journaliste peut compléter.
- **Le périmètre** : les fiches ne contiennent que des informations publiques ou données pour être publiées. Les contacts confidentiels des journalistes n'y figurent pas et ne sont pas traités dans ce dossier.

### ANNEXE 1.6 – La proposition d'un administrateur (courriel de M. Joël BRASSENAC, administrateur au titre du collège des partenaires locaux, président d'une association de photographes amateurs de Valbrune, octobre 2027, et éléments recueillis par la DSI)

**A. Le courriel**

« Madame la directrice générale,

Le mois dernier, une photo d'inondation présentée comme une photo du *Valbrunois*, avec notre logo, a été partagée 20 000 fois sur les réseaux sociaux. Nous ne l'avions jamais publiée : c'était un montage. Je propose d'inscrire sur une chaîne de blocs publique l'empreinte de chaque photo que nous publions. N'importe qui pourra ainsi vérifier qu'une photo vient bien du *Valbrunois* et qu'elle n'a pas été modifiée. Un prestataire de Valbrune propose ce service : il regroupe les empreintes des photos publiées et les inscrit une fois par heure sur la chaîne de blocs publique la plus répandue, qui fonctionne par preuve de travail ; les frais de chaque inscription sont payés en crypto-actifs, que le journal devrait acheter et détenir. Avec la blockchain, plus aucune fausse photo ne passera.

Joël BRASSENAC »

**B. Les éléments recueillis par la DSI**

- Le journal publie environ 600 photos par jour, dont une partie envoyée par les correspondants par messagerie ; l'origine de ces photos n'est pas vérifiée avant leur publication.
- Chaque photo est recadrée et compressée pour le site, l'application et le papier : il en existe plusieurs versions, et chaque version a une empreinte différente.
- La photothèque enregistre déjà, pour chaque photo, son auteur, sa date et son empreinte. La DSI pourrait publier sur le site un registre des empreintes des photos publiées, tenu par le journal, horodaté et signé électroniquement, consultable par tous.
- Les lecteurs qui partagent une image sur les réseaux sociaux ne vérifient pas eux-mêmes son origine ; une vérification suppose un outil simple, sur le site ou dans l'application.

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Modèle d'alignement stratégique | *Strategic Alignment Model* (SAM), J. C. Henderson et N. Venkatraman, *IBM Systems Journal*, vol. 32, n° 1, 1993 | modèle théorique : il croise la stratégie et l'organisation interne, d'une part, le métier et les technologies de l'information, d'autre part ; il en tire quatre domaines et plusieurs perspectives d'alignement |
| Modèles d'organisation de la DSI | centralisé, décentralisé, fédéré, bimodal, externalisé | notions de cours : le modèle bimodal fait coexister, dans la fonction SI, un mode orienté vers la stabilité et un mode orienté vers l'exploration rapide |
| Maturité | CMMI (*Capability Maturity Model Integration*), CMMI Institute (ISACA), version 3.0 (2023) : cinq niveaux de maturité, de l'initial à l'optimisation | référentiel de bonnes pratiques ; une grille de maturité s'en inspire pour situer une organisation et fixer sa progression |
| Service en ligne | logiciel fourni comme un service, sur abonnement (*Software as a Service*) | notion de cours : le fournisseur héberge et fait évoluer l'application ; le client reste responsable de ses données, de ses accès et de ses usages ; la réversibilité permet de récupérer ses données et de changer de solution |
| Négociation | objectifs hiérarchisés, marges de concession, point de rupture, solution de repli | notions de cours : on prépare ce que l'on veut obtenir, ce que l'on peut céder et ce en deçà de quoi on ne signe pas |
| Gestion des connaissances | rôles, règles de mise à jour, indicateurs | notions de cours : un dispositif de connaissances se gouverne comme un actif, avec des responsables, des règles et une mesure |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués – Vocabulaire* (2e édition) | norme de vocabulaire : elle définit les termes du domaine (registre distribué, bloc, nœud, consensus, contrat intelligent, jeton…) ; elle ne fixe aucune exigence |
| Crypto-actifs | règlement (UE) 2023/1114 sur les marchés de crypto-actifs (MiCA), applicable depuis le 30/12/2024 ; ses dispositions sur les jetons se référant à des actifs et sur les jetons de monnaie électronique s'appliquent depuis le 30/06/2024 | il encadre l'offre au public de crypto-actifs et leur admission à la négociation, l'émission de jetons qui visent une valeur stable et l'agrément des prestataires de services sur crypto-actifs (conservation pour le compte de clients, échange contre des fonds…) ; depuis le 02/07/2026, seuls les prestataires agréés selon MiCA peuvent exercer en France |

### Travail à faire

Le plan « Valbrunois 2030 » demande au journal de devenir une rédaction unique qui publie d'abord en ligne. Or son système d'information s'est construit pour le papier ; la DSI et l'équipe produit numérique avancent à des rythmes que personne n'arbitre ; la rédaction, et plus encore les agences, restent peu familières du numérique ; le futur système éditorial ENCRIVE se négocie sur un projet de contrat défavorable ; les connaissances locales se perdent à chaque départ d'un correspondant ; et un administrateur propose de certifier les photos par une chaîne de blocs. Mme DARBORIEUX vous demande d'analyser l'alignement du système d'information sur le plan, d'organiser la fonction numérique et de situer la maturité numérique de la rédaction, de présenter l'architecture cible et les impacts d'ENCRIVE et de préparer sa négociation, de proposer la gouvernance des connaissances locales, puis d'apprécier la proposition de l'administrateur. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – L'alignement du système d'information sur « Valbrunois 2030 » (3 points)**

a) Après avoir présenté le modèle d'alignement stratégique (SAM) de Henderson et Venkatraman, analysez, à partir de l'annexe 1.2, l'alignement actuel du système d'information du *Valbrunois* sur chacun des quatre domaines du modèle, puis indiquez, en la justifiant, la perspective d'alignement que traduit le plan « Valbrunois 2030 ».

b) Proposez deux orientations du système d'information, chacune justifiée par un objectif du plan et par un constat des annexes. Aucun chiffrage n'est demandé.

**1.2 – L'organisation de la fonction numérique et la maturité numérique de la rédaction (3,5 points)**

a) Après avoir présenté le modèle bimodal d'organisation de la DSI, appréciez, à partir de l'annexe 1.3, son intérêt et ses limites pour VALBRUNE MÉDIAS, puis proposez deux règles qui articulent le travail de la DSI et celui de l'équipe produit numérique.

b) Positionnez la rédaction du siège et les agences sur la grille de maturité de l'annexe 1.3, en justifiant le niveau de chaque dimension par un fait, puis proposez deux actions qui permettent aux agences de gagner un niveau. La gestion des compétences n'est pas à traiter.

**1.3 – L'architecture cible et les impacts du système éditorial ENCRIVE (2 points)**

a) Présentez, à partir de l'annexe 1.4, l'architecture cible des outils de la rédaction autour d'ENCRIVE, sous la forme d'un schéma ou d'un tableau, puis appréciez-la au regard de deux critères : la cohérence et la dépendance.

b) Analysez les impacts organisationnels, juridiques et comptables du passage à ENCRIVE, en principe. Il n'est attendu ni écriture, ni règle comptable, ni analyse juridique.

**1.4 – La préparation de la négociation avec PAGINOR (1,5 point)**

Préparez, à partir de l'annexe 1.4, la négociation du contrat d'ENCRIVE avec PAGINOR : trois objectifs hiérarchisés, une concession acceptable, un point de rupture, et deux risques que la négociation doit couvrir. Aucune procédure de choix d'un prestataire n'est à organiser et aucune analyse juridique n'est attendue.

**1.5 – La gouvernance de la documentation et des connaissances locales (1,5 point)**

Après avoir défini la gestion des connaissances, proposez, à partir de l'annexe 1.5, la gouvernance du dispositif de documentation et de connaissances locales : trois rôles avec leurs responsabilités, et deux indicateurs de pilotage, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Montrez comment cette gouvernance sert la stratégie de gestion des connaissances du journal.

**1.6 – La proposition de certifier les photos par une chaîne de blocs (1,5 point)**

a) Appréciez, à partir de l'annexe 1.6, l'opportunité de la proposition de M. BRASSENAC, en présentant ses apports, ses limites et l'alternative d'un registre centralisé tenu par le journal, puis corrigez son affirmation finale.

b) Indiquez, d'après les repères de l'annexe 1.7, ce que le règlement MiCA régit et ne régit pas dans ce projet, et ce qu'apporte la norme ISO 22739.
