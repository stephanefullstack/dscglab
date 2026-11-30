# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 65

**DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DES CONTENUS, DES LECTEURS ET DES ARCHIVES (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 2.1 – Les contenus et leur publication (note de Mme Ophélie DRAVENAC, rédactrice en chef adjointe chargée du numérique, octobre 2027)

**A. Ce que nous savons mal de nos propres contenus**

En 2026, la rédaction du siège, les neuf agences et les correspondants ont produit environ 120 000 articles. Un même article est souvent publié plusieurs fois : dans le journal papier, parfois dans plusieurs éditions locales et à des pages différentes, sur le site, dans l'application et dans une ou plusieurs des douze lettres d'information, et de nouveau sur le site quand il est mis à jour.

Aujourd'hui, nous ne savons pas répondre simplement à des questions comme : « Combien d'articles avons-nous publiés sur telle commune cette année, et sur quels supports ? », « Quels articles d'un correspondant ont paru dans le papier, et dans quelles éditions ? », « Combien de temps s'écoule entre la création d'un article et sa première publication en ligne ? ». Le système éditorial et l'outil du site donnent chacun leur propre numéro à un même article ; la rubrique et les communes sont saisies de nouveau, à la main, sur le site, où l'on trouve « Valbrune », « VALBRUNE » et « Valbrune centre » pour la même commune. La zone couverte compte 420 communes, chacune rattachée à une seule des neuf éditions locales.

Avant le nouveau système éditorial et l'entrepôt de données, je souhaite que nous décrivions nos contenus et leurs publications une fois pour toutes, indépendamment de tout outil. La relecture et la validation des articles ne font pas partie de cette description.

**B. Les règles de gestion**

- **RG1** – Un article est identifié par un numéro unique, attribué à sa création ; on connaît son titre, sa date de création et son type (information, enquête, portrait, service pratique, résultat sportif…).
- **RG2** – Un article relève d'une seule rubrique. Une rubrique est identifiée par un code ; on connaît son libellé. Une rubrique nouvellement créée peut ne compter encore aucun article.
- **RG3** – Un auteur est identifié par un code ; on connaît son nom et sa catégorie (journaliste ou correspondant). Un article est rédigé par un ou plusieurs auteurs ; pour chaque article, on enregistre le rôle de chacun de ses auteurs (rédaction ou photo) ; un auteur n'a qu'un rôle sur un même article. Un auteur peut n'avoir encore signé aucun article.
- **RG4** – Une commune est identifiée par un code ; on connaît son nom. Un article concerne aucune, une ou plusieurs communes (un article qui porte sur toute la zone n'est rattaché à aucune commune) ; une commune peut n'être concernée par aucun article.
- **RG5** – Une édition locale est identifiée par un code ; on connaît son nom. Chaque commune est couverte par une seule édition locale ; une édition couvre plusieurs communes.
- **RG6** – Un support est identifié par un code ; on connaît son libellé et son type (papier, site, application, lettre d'information). Chacune des douze lettres d'information est un support distinct. Un support nouvellement créé peut n'avoir encore diffusé aucun article.
- **RG7** – Une publication est identifiée par un numéro ; on connaît sa date et son heure. Elle diffuse un seul article sur un seul support. Pour le papier seulement, elle paraît dans une seule édition locale, à une page dont on connaît le numéro ; une publication sur le site, dans l'application ou dans une lettre n'est rattachée à aucune édition. Une édition reçoit chaque jour de nombreuses publications. Un même article peut être publié plusieurs fois ; un article créé peut aussi n'être jamais publié.

### ANNEXE 2.2 – Les données des lecteurs, éparpillées (note de M. Fabien TRÉMOULAS, DSI, octobre 2027)

**A. Cinq sources, aucun identifiant commun**

| Source | Ce qu'elle contient | Comment le lecteur ou le contenu y est identifié |
|---|---|---|
| Outil de gestion des abonnements et de la facturation | abonnés papier et numériques, offres, dates et canal de souscription (en ligne, téléphone, guichet des agences), factures | numéro d'abonné ; courriel, pour les abonnés numériques |
| Site et application (outil de gestion des contenus) | 180 000 comptes de lecteurs, abonnés ou inscrits gratuitement ; articles lus par les lecteurs connectés | identifiant de connexion (un courriel choisi par le lecteur) ; pour les visiteurs non connectés, un témoin de navigation, s'ils l'acceptent |
| Outil d'envoi des lettres d'information | 150 000 inscrits aux douze lettres ; ouvertures et clics | courriel |
| Outil de mesure d'audience | visites et pages vues par article, par jour, par moment de la journée et par appareil | aucun lecteur identifié : les visites sont agrégées |
| Système éditorial | articles, rubriques, auteurs, communes, pages du papier | numéro d'article du système éditorial, différent du numéro du même article sur le site |

**B. Les constats**

- **Doublons et incohérences.** En septembre 2027, nous avons contrôlé 1 000 abonnés numériques tirés au hasard : 150 ont au moins deux comptes sur le site ; 100 ont, dans l'outil des abonnements, un autre courriel que celui de leur compte sur le site ; 50 sont inscrits deux fois à la même lettre d'information, sous deux courriels.
- **Des extractions mensuelles en tableurs.** Chaque mois, les deux analystes de l'équipe produit extraient les données de chaque outil dans des tableurs et les rapprochent à la main, par le courriel quand il concorde : environ huit jours de travail par mois. Les chiffres d'un mois sont connus vers le 20 du mois suivant.
- **Deux chiffres pour un même mois.** En septembre 2027, le comité de direction a reçu deux nombres de nouveaux abonnés numériques pour le mois d'août : 520 selon la direction des abonnements et du marketing, à partir de l'outil des abonnements ; 470 selon l'équipe produit, à partir du site.
- **Des demandes qui s'accumulent.** La rédaction voudrait suivre chaque matin, en conférence de rédaction, l'audience de la veille par rubrique, par édition et par commune. Le marketing voudrait savoir quels articles déclenchent les abonnements et quels inscrits aux lettres deviennent abonnés. La directrice générale voudrait un tableau de bord mensuel du plan « Valbrunois 2030 », avec des chiffres que personne ne conteste.
- **Une proposition.** Un analyste suggère de « tout verser tel quel dans un lac de données, y compris le détail de chaque clic de chaque lecteur, sans limite de durée, et de voir plus tard ce qu'on en tire ».

Les données à réunir sont des tables structurées. Aucun dimensionnement technique ni aucun chiffrage du projet n'est attendu.

### ANNEXE 2.3 – Quels articles font les abonnés ? (note de Mme Inès VALDEROUX, responsable du produit numérique, octobre 2027)

En 2026, 6 000 abonnements numériques ont été souscrits : 4 000 en ligne, rattachés à un article ; 1 000 en ligne sans article identifié ; 1 000 par téléphone ou au guichet des agences, rattachés à aucun article. Un abonnement est dit **déclenché** par un article lorsqu'il est souscrit au cours de la visite où ce lecteur a lu cet article ; s'il en a lu plusieurs, on retient le dernier lu avant l'abonnement. Les parts ci-dessous portent sur l'année 2026 ; les chiffres sont arrondis. Environ un tiers des articles publiés en ligne sont réservés aux abonnés.

**A. Par rubrique**

| Rubrique | Part des articles publiés en ligne | Part des articles de la rubrique réservés aux abonnés | Part des visites | Part des abonnements déclenchés | Abonnements déclenchés |
|---|---|---|---|---|---|
| Faits divers | 15 % | 10 % | 35 % | 10 % | 400 |
| Sport local | 25 % | 30 % | 20 % | 20 % | 800 |
| Vie des communes | 30 % | 50 % | 15 % | 30 % | 1 200 |
| Enquêtes | 3 % | 100 % | 5 % | 20 % | 800 |
| Économie locale | 10 % | 60 % | 10 % | 15 % | 600 |
| Services pratiques | 17 % | 0 % | 15 % | 5 % | 200 |
| **Ensemble** | **100 %** | **environ un tiers** | **100 %** | **100 %** | **4 000** |

**B. Par moment**

| Moment | Part des visites | Part des abonnements déclenchés |
|---|---|---|
| Matin, du lundi au vendredi (6 h – 12 h) | 35 % | 20 % |
| Après-midi, du lundi au vendredi (12 h – 18 h) | 25 % | 20 % |
| Soir et nuit, du lundi au vendredi (18 h – 6 h) | 15 % | 25 % |
| Fin de semaine (samedi et dimanche) | 25 % | 35 % |

**C. Par appareil**

| Appareil | Part des visites | Part des abonnements déclenchés |
|---|---|---|
| Téléphone | 70 % | 45 % |
| Ordinateur | 20 % | 40 % |
| Tablette | 10 % | 15 % |

Sur téléphone, s'abonner demande de créer un compte puis de passer six écrans successifs ; sur ordinateur, tout se fait sur une seule page.

**D. Ce que l'on sait de ces chiffres**

- **La règle d'attribution** ne retient que le dernier article lu. Or, dans le mois qui précède leur abonnement, les lecteurs qui s'abonnent en ligne ont lu en moyenne une douzaine d'articles.
- **Les abonnements non rattachés** : 2 000 des 6 000 abonnements souscrits ne sont rattachés à aucun article, dont les 1 000 souscrits par téléphone ou au guichet ; les lecteurs âgés s'abonnent plus souvent ainsi.
- **Les témoins refusés** : environ un visiteur sur trois refuse le témoin de mesure ; ses visites ne sont pas comptées par article, et son abonnement en ligne n'est rattaché à aucun article. Les parts des visites ne portent que sur les visiteurs qui l'acceptent.
- **Le découpage des rubriques** a changé le 1er juin 2026 : la rubrique « Vie des communes » a absorbé l'ancienne rubrique « Associations et loisirs » et les articles sur les commerces, auparavant classés en « Économie locale ». Les analystes ont reclassé à la main les articles de janvier à mai 2026 ; les chiffres de 2026 ne sont pas comparables à ceux de 2025.
- **La fabrication** : les chiffres ont été établis à partir d'extractions de l'outil de mesure d'audience et de l'outil des abonnements, rapprochées dans un tableur par les deux analystes de l'équipe produit.

**E. L'affirmation de M. Gaëtan LAMBERNE, rédacteur en chef, au comité de direction du 12/10/2027**

« Les faits divers font notre audience, donc ils font nos abonnés : il faut en publier davantage. »

### ANNEXE 2.4 – Les archives du journal (note de Mme Martine OSSELANGE, documentaliste, et proposition de la société MNÉSYRA, octobre 2027)

**A. La note de la documentaliste**

- **Le fonds** : 1,3 million de pages du journal, de 1945 à aujourd'hui, et 2,5 millions de photos numérisées. Les pages de 1945 à 2009 ont été numérisées en 2010 à partir des microfilms ; depuis 2010, chaque page est versée dans la base des archives après le bouclage.
- **La qualité** : le texte des pages a été reconnu automatiquement lors de la numérisation ; pour les pages de 1945 à 1980, environ un mot sur cinq est mal reconnu, et une recherche sur un nom ou sur une commune en manque beaucoup. Seules 45 % des pages sont indexées par commune ; aucune ne l'est par personne. Un million des photos anciennes, numérisées dans la base des archives, n'ont ni légende ni date ; seule la photothèque, qui ne gère que les photos entrées depuis 2009, enregistre l'auteur et la date de chaque photo.
- **Les photos d'auteurs extérieurs** : environ 700 000 photos ont été prises par des photographes extérieurs au journal (agences, photographes indépendants, anciens correspondants) ; pour la plupart, on n'a pas retrouvé les conditions dans lesquelles le journal peut les réutiliser.
- **Les personnes** : les pages et les photos citent ou montrent des centaines de milliers d'habitants de la zone : naissances, mariages et décès, résultats d'examens, faits divers, photos de classe, de mariage ou de fête de village.
- **La conservation** : la base des archives tourne depuis 2010 sur deux serveurs de la salle informatique du siège, dont le fabricant a cessé la maintenance en 2024 ; les images sont dans un format propre au logiciel de numérisation de 2010. La sauvegarde est faite chaque semaine sur des bandes rangées dans la même salle. En 2026, une panne de disque a rendu la base indisponible pendant trois jours, sans perte.
- **Les usages** : environ 2 000 recherches par an pour les journalistes ; la rubrique « Il y a cinquante ans », réservée aux abonnés, figure parmi les dix rubriques du site les plus lues par les abonnés ; 1 500 commandes par an de reproductions de pages et de photos par des lecteurs, pour 60 k€ ; le livre des 80 ans du *Valbrunois*, en 2025, vendu à 8 000 exemplaires.
- **Personne n'en a la charge** : la photothèque relève de la fabrication, la base des archives (pages et photos anciennes) de la DSI, les ventes de reproductions de la direction des abonnements et du marketing. Aucun responsable des archives ni des données n'est désigné ; aucune règle ne dit qui peut autoriser un usage nouveau. « Je ne sais pas qui pourrait signer une licence », résume Mme OSSELANGE.

**B. La proposition de la société MNÉSYRA (courrier de septembre 2027)**

MNÉSYRA, entreprise qui développe des modèles d'intelligence artificielle générative de texte et d'image, propose :
- une licence non exclusive d'utilisation de toutes les pages et de toutes les photos, pour entraîner ses modèles, pendant dix ans, contre 400 k€ versés en une fois à la signature ;
- une copie complète du fonds transférée sur ses serveurs, chez un fournisseur d'informatique en nuage, en un lieu que la proposition ne précise pas ; les contenus utilisés pour l'entraînement « ne pourront pas être retirés des modèles » à la fin de la licence ;
- la remise au journal, sans frais, du texte corrigé de toutes les pages et d'un index par commune et par personne, produits automatiquement par ses outils ;
- la possibilité, pour les utilisateurs de son assistant, de l'interroger sur l'histoire de la zone depuis 1945 ;
- une réponse attendue avant le 31/12/2027.

**C. Les positions**

- **Mme Claire MONTESSAC, directrice administrative et financière** : « 400 k€, c'est plus de six années de ventes de reproductions, et notre résultat est proche de l'équilibre. »
- **M. Gaëtan LAMBERNE, rédacteur en chef** : « Nos archives sont ce qu'aucun concurrent n'a : quatre-vingts ans de vie locale. »
- **Mme Annick PELLESTRAN, administratrice au titre du collège des lecteurs** : « Les lecteurs sont devenus sociétaires en 2021 pour que ce journal reste celui de la vallée. Ses archives sont notre mémoire commune : personne ne nous a demandé si nos photos de mariage pouvaient nourrir une machine. » En octobre 2027, 1 200 sociétaires lecteurs ont signé une lettre qui demande que toute cession d'usage des archives leur soit présentée avant d'être décidée.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles sont collectées pour des finalités déterminées et ne sont pas réutilisées pour des finalités incompatibles ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées. L'organisme tient un registre de ses traitements et peut désigner un délégué à la protection des données. | Applicable depuis le 25/05/2018 |
| Intelligence artificielle | Règlement (UE) 2024/1689 établissant des règles harmonisées concernant l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 | Approche par les risques. Depuis le 02/08/2025, les fournisseurs de modèles d'IA à usage général ont des obligations de documentation. Depuis le 02/08/2026, des obligations de transparence s'appliquent (information des personnes, marquage des contenus générés). | En vigueur ; application échelonnée |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision 2024 | Référentiel de bonnes pratiques : il organise la gestion des données en onze domaines de connaissance autour de la gouvernance des données, dont la qualité, la sécurité, les métadonnées, les documents et contenus. Ce n'est ni une norme, ni un logiciel. | En vigueur |

### Travail à faire

*Le Valbrunois* produit chaque jour des contenus et des données : articles et publications, visites et abonnements, quatre-vingts ans d'archives. Mais ces données sont éparpillées entre des outils qui ne se parlent pas, personne n'en a la charge, et le journal ne sait pas dire sûrement ce qui fait s'abonner ses lecteurs. Or le plan « Valbrunois 2030 » lui demande de gagner 20 000 abonnés numériques et de valoriser ses contenus, ses archives et les données de ses lecteurs sans trahir leur confiance. Mme DARBORIEUX vous demande de modéliser les contenus et leur publication, de proposer l'architecture qui réunira les données de l'audience, des abonnements et des contenus, d'analyser ce qui déclenche les abonnements, puis d'éclairer la décision sur les archives et la gouvernance des contenus et des données. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Le modèle des contenus et de leur publication (2,5 points)**

À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des contenus et de leur publication, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez. Aucune requête n'est attendue.

**2.2 – L'entrepôt de données de l'audience, des abonnements et des contenus (2 points)**

a) Après avoir défini l'entrepôt de données, proposez, à partir de l'annexe 2.2, l'architecture d'un entrepôt qui réunisse l'audience, les abonnements et les contenus (sources, alimentation, entrepôt, restitution), sous la forme d'un schéma ou d'un tableau. Justifiez ensuite le choix d'un entrepôt plutôt que d'un lac de données, comme le suggère un analyste.

b) Proposez deux mesures qui assurent la cohérence et la qualité des données des lecteurs, dont le rapprochement de leurs identifiants, puis un indicateur qui permette d'en suivre l'effet, précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

**2.3 – Ce qui déclenche les abonnements (5 points)**

a) Décrivez la chaîne de traitement des données qui produit l'analyse des abonnements déclenchés par les articles, de la collecte à la restitution, en montrant à chaque étape une limite de l'annexe 2.3 qu'elle doit traiter.

b) Après avoir distingué l'analyse descriptive et l'analyse exploratoire, conduisez une lecture exploratoire des tableaux de l'annexe 2.3 : formulez trois constats argumentés, dont un sur l'écart entre la part des visites et la part des abonnements déclenchés. Aucun calcul statistique n'est attendu.

c) Appréciez l'affirmation de M. LAMBERNE. Indiquez ensuite la représentation visuelle qui montrerait le mieux au comité de direction l'écart entre visites et abonnements par rubrique, puis rédigez, en dix lignes au plus, le diagnostic que vous lui présenterez.

**2.4 – Les archives et la gouvernance des contenus et des données (3,5 points)**

a) Montrez, à partir de l'annexe 2.4, en quoi les archives du *Valbrunois* constituent un patrimoine immatériel, ce qui fait leur valeur et quels risques elles portent. Appréciez ensuite la proposition de MNÉSYRA, puis concluez. Aucun calcul de valeur ni aucune analyse juridique n'est attendu.

b) Proposez une politique de gouvernance stratégique des contenus et des données de VALBRUNE MÉDIAS : un principe pour chacun des quatre enjeux (qualité, conformité, sécurité, valorisation), appliqué au cas ; le cycle de vie des archives ; l'instance qui décide d'une licence d'usage des contenus et la façon dont elle décide.
