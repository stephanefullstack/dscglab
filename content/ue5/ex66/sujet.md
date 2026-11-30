# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 66

**DOSSIER 3 – PILOTER, SÉCURISER ET RENDRE PLUS SOBRE LE NUMÉRIQUE DU JOURNAL (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 3.1 – La facture de l'hébergement en nuage (note de Mme Claire MONTESSAC, directrice administrative et financière, et relevés de la DSI et de l'équipe produit, octobre 2027)

**A. La note de Mme MONTESSAC**

« Le site et l'application sont hébergés chez un fournisseur d'informatique en nuage, qui facture chaque mois les ressources consommées. De 2024 à 2026, la facture a doublé, alors que l'audience a crû d'un tiers. Je découvre chaque année, au moment du budget, une hausse que personne ne sait m'expliquer. Je ne demande pas de réduire le site : je demande que quelqu'un réponde de cette facture. »

*La facture de l'hébergement du site et de l'application, par poste (en milliers d'euros)*

| Poste | 2024 | 2025 | 2026 |
|---|---|---|---|
| Calcul (serveurs qui font tourner le site, l'application et l'outil de gestion des contenus) | 130 | 160 | 180 |
| Stockage des vidéos | 40 | 90 | 160 |
| Diffusion des contenus aux lecteurs (pages, photos, vidéos) | 60 | 90 | 110 |
| Environnements de test | 30 | 60 | 90 |
| Sauvegardes | 40 | 50 | 60 |
| **Total** | **300** | **450** | **600** |
| *Pour mémoire : visites du site et de l'application, par mois* | *6 millions* | *7 millions* | *8 millions* |
| *Pour mémoire : abonnés numériques au 31 décembre* | *24 000* | *27 000* | *30 000* |

*Ce que l'on sait de la facture*

- **Le calcul** est réservé à un niveau fixe, choisi en 2024 pour absorber trois fois le trafic moyen. Il est utilisé à 20 % de sa capacité en moyenne. La DSI le relève à la main avant les soirées électorales et les grands événements sportifs ; après un grand événement sportif de l'été 2026, la capacité relevée est restée en place trois mois, faute d'avoir été redescendue.
- **Les vidéos** : le journal en produit et en reçoit de plus en plus. Les 25 000 vidéos mises en ligne depuis 2018 sont toutes conservées, chacune en cinq formats (l'original et quatre versions adaptées aux écrans), sans durée de conservation. Les trois quarts n'ont été regardées par personne en 2026.
- **Les environnements de test** : la DSI et l'équipe produit en utilisent six, un par projet. Ils restent allumés jour et nuit, sept jours sur sept, alors qu'ils ne servent qu'aux heures de bureau, soit environ 50 heures sur les 168 heures d'une semaine. Deux n'ont plus servi depuis la fin de leur projet, en 2025.
- **Les sauvegardes** copient chaque nuit l'ensemble des données hébergées, y compris les six environnements de test et tous les formats de chaque vidéo ; elles sont conservées sans durée définie.
- **Personne ne répond de la facture.** Elle arrive chaque mois au service comptable, qui la paie. Elle tient en une seule ligne par poste : les ressources ne sont rattachées ni à un projet ni à une équipe, alors que l'outil du fournisseur le permettrait. Ni la DSI ni l'équipe produit ne la reçoivent. La direction administrative et financière en fait un seul point par an, au moment du budget.

**B. Ce que chacun mesure aujourd'hui (relevés de M. Fabien TRÉMOULAS, DSI, et de Mme Inès VALDEROUX, responsable du produit numérique)**

| Mesure | Qui la suit, avec quel outil | Valeur en 2026 |
|---|---|---|
| Disponibilité du site et de l'application sur l'année | DSI, console de supervision du fournisseur | 99,8 % ; cinq interruptions de plus d'un quart d'heure, dont deux des soirs de grands événements |
| Temps moyen d'affichage d'une page d'article sur téléphone | équipe produit, outil de mesure de la vitesse des pages | 5 secondes (2 secondes en 2024) |
| Essais de restauration des sauvegardes | DSI | aucun depuis 2024 |
| Facture de l'hébergement | direction administrative et financière | un relevé par an, au moment du budget |

Il n'existe aucun tableau de bord du système d'information : chacun suit ses mesures de son côté, et le comité de direction n'en voit aucune. M. TRÉMOULAS prévient : « Réduire la capacité réservée, c'est prendre un risque les soirs d'élection. »

### ANNEXE 3.2 – La publication d'un contenu non relu (note de Mme Ophélie DRAVENAC, rédactrice en chef adjointe chargée du numérique, octobre 2027)

**A. Comment un contenu est publié en ligne aujourd'hui**

Un contenu destiné au site est d'abord **rédigé**. Les 100 journalistes du siège l'écrivent directement dans l'outil de gestion des contenus du site. Les journalistes des agences l'écrivent dans le système éditorial ; un des deux éditeurs web du siège le recopie ensuite dans l'outil du site, sauf pour six journalistes d'agence qui publient eux-mêmes. Les correspondants envoient leurs textes et leurs photos par messagerie ou par le formulaire en ligne au journaliste de leur agence, qui les reprend. Depuis 2026, pour publier les résultats sportifs le dimanche soir, l'agence de la vallée a fait ouvrir des comptes de publication à 25 de ses correspondants.

Le contenu est ensuite **relu**. Le guide de publication de la rédaction, écrit en 2025, prévoit que « tout contenu est relu par le chef d'édition de permanence avant sa mise en ligne ». Quatre chefs d'édition se relaient de 6 heures à 23 heures ; après 23 heures, aucun n'est de permanence. L'outil du site propose un état « à relire », mais il ne l'impose pas : tout compte qui a le droit de publier peut mettre en ligne directement.

Le contenu est alors **mis en ligne** sur le site. Il est **diffusé** aussitôt, automatiquement, sur la page d'accueil de l'application et sur les comptes du journal dans les réseaux sociaux ; le lendemain matin, les éditeurs web choisissent à la main les contenus repris dans les lettres d'information.

Enfin, le contenu est **corrigé** si nécessaire : tout compte qui a le droit de publier peut modifier un contenu en ligne. L'outil ne conserve que la dernière version, sans historique des modifications.

**B. L'incident du dimanche 19 septembre 2027**

À 23 h 40, un contenu mettant en cause nommément un commerçant de Valbrune a été mis en ligne depuis le compte d'un correspondant de l'agence de la vallée, sans relecture. Il a été diffusé aussitôt dans l'application et sur les réseaux sociaux du journal, et partagé plusieurs centaines de fois. Alerté par un lecteur, un chef d'édition, joint chez lui, l'a retiré à 1 h 40, deux heures plus tard. Le commerçant a protesté auprès de la rédaction en chef le lendemain.

Le correspondant titulaire du compte a quitté le journal en mars 2026 ; son compte était toujours actif et son mot de passe n'avait jamais été changé. Il affirme ne pas avoir écrit ce contenu. Nous ne savons pas qui l'a publié : l'outil enregistre le compte, pas la personne. Nous ne savons pas non plus exactement ce que le contenu disait à 23 h 40 : il a été modifié deux fois avant son retrait, et seule la dernière version a été conservée.

**C. Ce que l'enquête interne a relevé (octobre 2027)**

- **Les droits de publication** : 140 comptes peuvent publier sur le site sans autre validation : les 100 journalistes du siège, les six journalistes d'agence qui publient eux-mêmes, les deux éditeurs web, les quatre chefs d'édition, les 25 correspondants de l'agence de la vallée et trois comptes partagés (« sport », « météo », « web »), dont plusieurs personnes connaissent le mot de passe. Sept des 25 comptes de correspondants appartiennent à des correspondants partis. Aucune revue des comptes n'a jamais été faite. Les comptes des correspondants partis conservent leur nom, leur courriel et leur numéro de téléphone.
- **La relecture** : sur une semaine d'octobre 2027, 1 400 contenus ont été mis en ligne, dont 420 sans être passés par l'état « à relire ». Aucune trace ne dit qui a relu un contenu, ni quand. Quand la relecture a lieu, il s'écoule en moyenne 50 minutes entre la fin de la rédaction et la mise en ligne, dont 40 minutes d'attente d'un chef d'édition disponible. Les journalistes se plaignent de ces délais, que certains contournent en publiant directement.
- **Les corrections** : 280 des 1 400 contenus ont été modifiés après leur mise en ligne, sans historique.

### ANNEXE 3.3 – Le soir du bouclage, et les faux (rapport de M. Fabien TRÉMOULAS, DSI, octobre 2027)

**A. La panne du système éditorial, le mercredi 20 octobre 2027**

- **Les faits** : à 21 heures, le serveur de base de données du système éditorial, installé en 2012 dans la salle informatique du siège, s'est arrêté à la suite de la panne d'un disque. Le serveur de secours, qui n'était plus mis à jour depuis 2019, n'a pas pu prendre le relais. Le système a été rétabli à 23 h 30, à partir de la sauvegarde de la nuit précédente : les pages et les articles modifiés depuis 2 heures du matin et non encore envoyés ont dû être reconstitués à partir des fichiers et des courriels des journalistes.
- **Le papier** : à 21 heures, cinq des neuf éditions locales avaient été envoyées à l'imprimeur. Trois des quatre autres, à la pagination réduite, ont été envoyées entre 0 h 30 et 1 h 15 ; imprimées avec deux heures de retard, elles ont été portées chez les abonnés jusqu'à 9 heures au lieu de 7 heures. La quatrième, l'édition du Sud de la zone, a manqué le créneau de l'imprimeur : elle n'a pas été distribuée, et ses quelque 4 000 abonnés papier n'ont pas reçu leur journal.
- **Le numérique** : l'édition numérique, copie des pages du papier proposée aux abonnés numériques, n'a été disponible qu'à 10 heures le lendemain. Les deux éditeurs web ont mis en ligne à la main, dans l'outil du site, 35 contenus reçus par courriel ; deux comportaient des erreurs de résultats sportifs.
- **Les annonceurs** : les publicités de 18 annonceurs locaux et 60 petites annonces devaient paraître dans l'édition non distribuée. La direction de la publicité leur a proposé une nouvelle parution gratuite.
- **Les abonnés** : le service de la relation avec les abonnés a reçu 700 appels le lendemain. La direction des abonnements et du marketing envisage d'offrir un mois d'abonnement aux abonnés de l'édition non distribuée.
- **Les prestataires** : l'imprimeur facture le créneau de nuit supplémentaire ; la société de portage, les heures de ses porteurs.
- **L'organisation** : aucun mode dégradé n'était prévu : ni procédure écrite, ni liste de ce qui doit partir en priorité, ni personne désignée pour décider de réduire la pagination ou de retarder l'impression. Le rédacteur en chef l'a décidé à 22 h 15. L'éditeur du système éditorial n'est joignable que de 8 heures à 19 heures ; le seul technicien de la DSI qui connaît ce serveur a été joint par hasard, sur son téléphone personnel.

**B. Les images et documents falsifiés, et la proposition d'un outil d'IA**

- **Les contributions** : la rédaction reçoit chaque mois environ 1 500 photos, vidéos et documents envoyés par des lecteurs, en plus de ceux des correspondants.
- **Juin 2027** : une photo de l'incendie d'un entrepôt de la zone d'activités de Valbrune, envoyée par un lecteur, a été publiée sur le site et dans l'application. Les pompiers ont indiqué qu'aucun incendie n'avait eu lieu : l'image avait été produite par une IA générative. Elle a été retirée au bout de 50 minutes.
- **Août 2027** : une agence a reçu par courriel un faux arrêté municipal annonçant la fermeture d'une école. Il n'a pas été publié : le journaliste a appelé la mairie.
- **La proposition de la DSI** : un outil d'IA, proposé en service en ligne par une jeune entreprise, attribue à chaque image ou document reçu un score de probabilité de génération ou de retouche, à partir d'un modèle entraîné sur de très grands volumes d'images authentiques et falsifiées. L'entreprise annonce qu'il « détecte 99 % des faux ». Les fichiers analysés sont envoyés sur ses serveurs, dont la localisation n'est pas précisée ; sauf option payante, elle s'en sert pour améliorer son modèle. L'outil donne un score, sans expliquer ce qui l'a produit.
- **L'essai d'août et de septembre 2027** : sur 3 000 images analysées, l'outil en a signalé 45 comme probablement falsifiées. Après vérification par les journalistes, neuf l'étaient vraiment. Deux images falsifiées n'ont pas été signalées ; les journalistes les ont repérées eux-mêmes.

**C. Les faux courriels de la directrice générale (début octobre 2027)**

Douze journalistes ont reçu un courriel signé « Solène DARBORIEUX », envoyé d'une adresse qui ne différait de la sienne que d'une lettre. Écrit dans son style, sans faute, il citait la conférence de rédaction du matin et demandait d'envoyer « en toute discrétion » à un « conseil extérieur » les documents et les contacts d'une enquête en cours. Deux journalistes ont aussi reçu un message vocal qui imitait sa voix. Deux ont commencé à répondre avant que l'un d'eux ne s'étonne auprès de Mme DARBORIEUX. Aucune règle ne dit comment vérifier une demande inhabituelle de la direction.

### ANNEXE 3.4 – Les sources et les soirées électorales (note de Mme Nadège VESCOMBRE, déléguée à la protection des données, et de M. Fabien TRÉMOULAS, DSI, octobre 2027)

**A. Les sources et les enquêtes**

- **Les terminaux** : aucun des 470 ordinateurs portables n'est chiffré. Les 300 téléphones professionnels ne sont gérés par aucun outil : la DSI ne peut ni les verrouiller ni les effacer à distance. En 2027, sept portables et téléphones ont été perdus ou volés. En juillet, le téléphone d'un journaliste de l'agence de la vallée a été volé dans sa voiture pendant un reportage ; protégé par un simple code à quatre chiffres, il contenait les numéros et les messages de plusieurs de ses sources.
- **Les échanges avec les sources** : faute d'outil fourni par le journal, beaucoup de journalistes échangent avec leurs sources par une messagerie grand public, souvent sur leur téléphone personnel ; certaines conversations sont sauvegardées automatiquement dans le service en ligne personnel du journaliste.
- **Les documents des enquêtes** : les notes, les enregistrements et les documents d'une enquête sur la gestion d'un établissement médico-social de la zone sont stockés dans un dossier partagé de la bureautique en ligne, ouvert aux 190 personnes de la rédaction et à douze correspondants ; trois liens de partage permettent à toute personne qui les détient d'ouvrir certains fichiers.
- **L'hameçonnage ciblé** : en septembre 2027, l'auteure de cette enquête a reçu un courriel qui imitait la page de connexion de la bureautique en ligne et citait une personne qu'elle avait rencontrée la veille. Elle y a saisi son identifiant et son mot de passe. La double authentification n'est activée que pour 30 % des comptes, et pas pour le sien. Une connexion inhabituelle depuis l'étranger a été remarquée par hasard deux jours plus tard. Les journaux de connexion ne sont conservés que trente jours et personne ne les consulte : on ignore quels documents ont été ouverts.
- **Les règles** : il n'existe ni politique de sécurité, ni charte d'utilisation, ni formation des journalistes à la sécurité. Mme VESCOMBRE rappelle que les noms et coordonnées des sources sont des données personnelles, et que le registre des traitements ne mentionne pas les fichiers des enquêtes. M. Gaëtan LAMBERNE, rédacteur en chef : « Si une seule de nos sources est identifiée par notre faute, plus personne ne nous confiera rien. »

**B. Les soirées électorales**

- **La dernière soirée électorale (printemps 2027)** : à 20 heures, le trafic du site a été multiplié par dix en quelques minutes. Le site et l'application sont restés indisponibles quarante minutes, de 20 h 02 à 20 h 42 ; les résultats commune par commune n'étaient plus consultables. Lors du redémarrage, les résultats saisis par les journalistes entre 20 h 30 et 20 h 42 ont été perdus et ressaisis. Le même soir, la saisie des résultats dans le système éditorial a été ralentie, et le bouclage a été retardé d'une heure.
- **La surveillance** : l'alerte est venue de lecteurs, sur les réseaux sociaux. Les alertes de la console de supervision du fournisseur partent par courriel vers une boîte de la DSI, lue aux heures ouvrées. Aucun dispositif ne surveille le site ni le système éditorial le soir, la nuit et le week-end.
- **L'astreinte** : le DSI et deux ingénieurs « restent joignables » les soirs de grands événements, par habitude, sans planning, sans liste de numéros ni règle d'appel du fournisseur. Ce soir-là, le premier ingénieur a été joint à 20 h 25.
- **La continuité** : il n'existe aucun plan de continuité, aucune page de secours, aucune liste de ce qui doit rester en ligne en priorité, et aucun exercice n'a jamais été fait. La base de données de l'outil du site est sauvegardée une fois par nuit.
- **Les attentes de la rédaction** (M. LAMBERNE) : « Un soir d'élection, les lecteurs n'attendent pas plus d'un quart d'heure, et aucun résultat saisi ne doit être perdu. Le papier doit partir chez l'imprimeur au plus tard à 1 heure. »
- **Le calendrier** : le journal couvre plusieurs soirées électorales et grands événements sportifs chaque année.

### ANNEXE 3.5 – Le numérique et l'environnement (constats de l'équipe produit numérique et de la DSI, octobre 2027)

**A. Le site et l'application**

| Constat | 2024 | 2026 |
|---|---|---|
| Poids moyen d'une page d'article | 2 Mo | 4 Mo |
| Nombre moyen de requêtes pour afficher une page d'article | 100 | 200 |
| Traceurs publicitaires et de mesure par page d'article | une dizaine | une vingtaine |
| Pages d'article avec une vidéo en lecture automatique | 10 % | 60 % |
| Score EcoIndex moyen des vingt pages les plus consultées | D | F |

- 70 % des visites se font sur téléphone.
- Depuis sa mise à jour de mars 2027, l'application ne fonctionne plus sur les téléphones de plus de six ans. Environ 10 % de ses utilisateurs, souvent des abonnés âgés, ont dû changer de téléphone ou se replier sur le site ; le service de la relation avec les abonnés a reçu 300 réclamations.
- L'équipe produit n'a jamais évalué le site ni l'application au regard d'un référentiel d'écoconception.
- M. Thibaut ROCHEMARIN, directeur de la publicité : « Les vidéos en lecture automatique et les traceurs font une part de nos recettes publicitaires en ligne. On ne peut pas les supprimer sans en parler. »

**B. Les équipements et l'hébergement**

- Les 470 ordinateurs portables sont renouvelés tous les trois ans, soit environ 160 achats par an. Les portables remplacés sont pour moitié remis à un collecteur, qui les détruit, et pour moitié stockés dans un local du siège.
- Le fournisseur d'informatique en nuage met à disposition, chaque mois, une estimation des émissions de gaz à effet de serre liées à l'hébergement du journal, selon sa propre méthode. Personne ne la consulte.
- Aucun indicateur environnemental du numérique n'est suivi.

**C. Les sociétaires**

À l'assemblée générale de juin 2027, plusieurs sociétaires du collège des lecteurs ont demandé quelle était l'empreinte environnementale du numérique du journal, et pourquoi les vidéos démarraient seules et vidaient la batterie de leur téléphone. Personne n'a su leur répondre.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. L'organisme tient un registre de ses traitements et peut désigner un délégué à la protection des données. | Applicable depuis le 25/05/2018 |
| Intelligence artificielle | Règlement (UE) 2024/1689 établissant des règles harmonisées concernant l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 | Approche par les risques. Depuis le 02/02/2025, les organisations qui utilisent des systèmes d'IA veillent à un niveau suffisant de maîtrise de l'IA de leur personnel. Depuis le 02/08/2026, des obligations de transparence s'appliquent (information des personnes, marquage des contenus générés, signalement des hypertrucages). | En vigueur ; application échelonnée |
| Sécurité de l'information | ISO/IEC 27001:2022, *Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité. | En vigueur |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Référentiel de critères d'écoconception, regroupés par thèmes (stratégie, spécifications, architecture, expérience et interface utilisateur, contenus, *frontend*, *backend*, hébergement, algorithmie) ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens et que l'organisme publie une déclaration d'écoconception. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores ; stratégie numérique responsable des communes de plus de 50 000 habitants. | En vigueur |
| Mesure d'une page web | EcoIndex (Collectif Conception Numérique Responsable / GreenIT.fr), outil en ligne | Note de A à G d'une page web, calculée à partir du nombre d'éléments de la page, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui ne mesure pas l'empreinte sur tout le cycle de vie. | Outil en ligne |

### Travail à faire

Le numérique est devenu le cœur du plan « Valbrunois 2030 » : il doit gagner des abonnés, publier vite et sûrement, tenir les soirs de grands événements, protéger les sources et réduire son empreinte. Or la facture de l'hébergement a doublé sans que personne en réponde ; un contenu non relu a été mis en ligne par un compte qui n'aurait plus dû exister ; une panne du système éditorial a privé des abonnés de leur journal ; des faux circulent jusque dans la rédaction ; les sources sont mal protégées ; le site tombe quand tout le monde vient ; et aucun indicateur environnemental n'est suivi. Mme DARBORIEUX vous demande de reprendre en main les coûts et le pilotage du système d'information, de fiabiliser la publication en ligne, de tirer les leçons de la panne et des faux, de sécuriser les sources et la continuité du site, puis de proposer une stratégie numérique responsable. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les coûts de l'hébergement et le tableau de bord du système d'information (2,5 points)**

a) Après avoir montré en quoi la facturation à l'usage de l'informatique en nuage change le pilotage des coûts du système d'information, analysez, à partir de l'annexe 3.1, les causes de la hausse de la facture de l'hébergement de 2024 à 2026, puis proposez trois leviers d'optimisation, chacun avec le responsable qui le porte. Aucune analyse d'écarts n'est attendue.

b) Construisez un tableau de bord du système d'information de quatre indicateurs qui équilibrent la performance, les risques et les coûts du site et de l'application, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

**3.2 – Le processus de publication en ligne (2 points)**

a) Établissez, à partir de l'annexe 3.2, la cartographie du processus de publication d'un contenu en ligne, sous la forme d'un schéma ou d'un tableau : acteurs, étapes, points de contrôle existants et points de contrôle manquants.

b) Évaluez ce processus au regard de quatre critères : fiabilité, efficacité, sécurité et conformité. Appuyez chaque critère sur un fait de l'annexe 3.2 et assortissez-le d'une recommandation. Le contenu publié le 19 septembre n'est pas à apprécier sur le plan du droit.

**3.3 – La panne du bouclage et l'IA face aux faux (3 points)**

a) Après avoir présenté l'analyse d'impact sur l'activité, analysez, à partir de l'annexe 3.3, l'impact de la panne du 20 octobre 2027 sur les processus, sur la continuité de service et sur les produits du journal (éditions, site, application, publicité), en identifiant les postes du compte de résultat exposés. Aucune quantification ni aucune écriture n'est attendue.

b) Après avoir distingué l'IA générative et l'apprentissage automatique, présentez deux apports et deux limites de l'outil d'IA de détection proposé par la DSI, puis montrez, à partir des faux courriels de l'annexe 3.3, comment l'IA sert aussi les attaquants et ce que le journal doit en tirer.

**3.4 – La protection des sources et la continuité des soirées électorales (3,5 points)**

a) Après avoir défini une politique de cybersécurité fondée sur l'analyse des risques, proposez, à partir de l'annexe 3.4, quatre mesures de protection des sources et des enquêtes, chacune reliée à un risque de l'annexe et assortie d'un indicateur d'efficacité précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun paramétrage d'équipement n'est attendu, et le droit de la presse n'est pas à traiter.

b) Proposez le dispositif de surveillance et de continuité du site, de l'application et du système éditorial pour les soirées électorales : surveillance, mode dégradé, astreinte, durée maximale d'interruption et perte de données maximale admissibles, en distinguant le plan de continuité d'activité (PCA) du plan de reprise d'activité (PRA).

**3.5 – Les indicateurs environnementaux et la stratégie SI responsable (3 points)**

a) Après avoir indiqué d'où vient l'essentiel de l'empreinte environnementale du numérique, proposez, à partir de l'annexe 3.5, trois indicateurs de l'impact environnemental — un pour le site, un pour l'application, un pour les équipements —, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et indiquez une limite de chacun. Aucun calcul d'empreinte n'est attendu.

b) Après avoir distingué la sobriété numérique de la seule efficacité énergétique, proposez une stratégie SI responsable en trois axes alignés sur « Valbrunois 2030 ». Montrez comment l'intégrer à la gouvernance du système d'information plutôt que de l'ajouter à la marge, et situez le RGESN dans cette stratégie.
