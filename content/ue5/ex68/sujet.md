# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 68

**DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DES TRAVERSÉES, DU FRET ET DES NAVIRES (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 23, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en décembre 2027. ALCYRANE Traversées est une société anonyme familiale, créée en 1958 à Port-Salvert, port fictif de la côte atlantique, et détenue par les trois branches de la famille LANDREVIC. Elle relie le continent à trois îles, Quérel, Sablonne et Morlenne, avec neuf navires : quatre transbordeurs pour les passagers et les véhicules, trois vedettes rapides et deux caboteurs de fret. Depuis 2022, elle dessert Quérel et Sablonne toute l'année dans le cadre d'une délégation de service public du Département, conclue jusqu'en 2031 ; la ligne de Morlenne, ouverte d'avril à septembre, est exploitée à ses risques. En 2026, la compagnie a transporté 1,9 million de passagers, 210 000 véhicules et 140 000 tonnes de fret, pour un chiffre d'affaires de 78 M€. Elle emploie 560 salariés, dont 380 navigants. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Cap 2031 », adopté en juin 2027 par le conseil d'administration, fixe quatre objectifs. Le premier est de préparer le renouvellement de la délégation en 2031 en mesurant la qualité du service : ponctualité, fiabilité des réservations, accueil des habitants des îles. Le deuxième est de mieux remplir les navires hors saison et de fluidifier l'embarquement en été. Le troisième est de réduire de 15 % la consommation de carburant par traversée d'ici 2031. Le quatrième est de sécuriser les navires connectés et les données, et de capitaliser les savoir-faire des équipages, alors que près d'un tiers des officiers mécaniciens partiront à la retraite d'ici 2031. Le système d'information s'est construit par couches depuis 2009 : réservation, embarquement, recettes et maintenance des navires communiquent mal.

Vous êtes directeur (directrice) de l'organisation et des systèmes d'information d'ALCYRANE Traversées depuis septembre 2027, dans un poste créé par le plan. Vous dirigez la direction des systèmes d'information et vous rendez compte à la présidente-directrice générale, Mme Clémence LANDREVIC. Elle vous demande trois travaux : construire le schéma directeur du système d'information et conduire le projet de nouvelle plateforme de réservation et d'embarquement (dossier 1) ; organiser et exploiter les données des traversées, du fret et des navires (dossier 2) ; piloter, auditer et sécuriser le système d'information, à terre comme à bord (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ALCYRANE Traversées et chiffres clés

ALCYRANE Traversées est une société anonyme à conseil d'administration, créée en 1958 par Joseph LANDREVIC et détenue à 100 % par les trois branches de la famille LANDREVIC. Son siège est à Port-Salvert, port fictif de la côte atlantique. Elle relie le continent à trois îles fictives : Quérel (5 200 habitants permanents), Sablonne (1 900 habitants permanents) et Morlenne, inhabitée l'hiver et ouverte aux visiteurs d'avril à septembre. Depuis 2022, les lignes de Quérel et de Sablonne et la ligne entre les deux îles sont exploitées dans le cadre d'une délégation de service public du Département, conclue jusqu'en 2031 : le Département fixe les tarifs des habitants des îles, accordés sur présentation d'une carte de résident, et verse à la compagnie une contribution forfaitaire. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Les lignes, les navires et les ports**

| Élément | Description |
|---|---|
| Lignes | Port-Salvert – Quérel et Port-Salvert – Sablonne, toute l'année (délégation de service public) ; Quérel – Sablonne, ligne entre les îles, toute l'année (délégation de service public) ; Port-Salvert – Morlenne, d'avril à septembre, exploitée aux risques de la compagnie |
| Navires | neuf navires : quatre transbordeurs (passagers et véhicules), trois vedettes rapides (passagers), deux caboteurs de fret |
| Ports | quatre ports d'escale, chacun avec un guichet : Port-Salvert, Quérel, Sablonne, Morlenne |

**La gouvernance**

| Instance | Composition et rôle |
|---|---|
| Conseil d'administration | six membres : quatre membres de la famille LANDREVIC et deux administrateurs indépendants ; il a adopté le plan « Cap 2031 » en juin 2027 |
| Présidente-directrice générale | Mme Clémence LANDREVIC, troisième génération de la famille, en fonction depuis 2019 |
| Comité de direction | la présidente-directrice générale et les directeurs (directrices) de l'armement, de l'exploitation, commercial et marketing, administratif et financier, des ressources humaines, et de l'organisation et des systèmes d'information |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Passagers transportés | 1,9 million, dont près de la moitié de juin à septembre |
| Véhicules transportés | 210 000 |
| Fret transporté | 140 000 tonnes |
| Départs | environ 16 000 par an, sur les quatre lignes |

**Le chiffre d'affaires 2026 (78 M€)**

| Nature | Montant |
|---|---|
| Passagers | 46 M€ |
| Véhicules | 16 M€ |
| Fret | 9 M€ |
| Contribution forfaitaire du Département | 4 M€ |
| Services à bord et divers | 3 M€ |

Le carburant a coûté 15 M€ en 2026, et le résultat est légèrement positif. Les dépenses du système d'information se sont élevées à 2,3 M€.

**L'effectif (560 salariés)**

| Activité | Effectif |
|---|---|
| Navigants | 380, dont 120 saisonniers d'avril à septembre |
| Ports, billetterie et embarquement | 95 |
| Atelier de maintenance à terre | 35 |
| Siège | 50, dont la direction des systèmes d'information (DSI) : 12 personnes |

**Le système d'information en quelques lignes**

- **Réservation et billetterie** : progiciel de 2009, d'un petit éditeur régional, installé sur les serveurs du siège et maintenu en régie par une entreprise de services du numérique (ESN) régionale ; site de réservation de 2016, relié au progiciel par un transfert de nuit ; guichets dans les quatre ports.
- **Embarquement** : billets papier ou à code, lus par des terminaux portables qui fonctionnent sans connexion ; listes de passagers imprimées.
- **À bord** : caisses du bar et des billets vendus à bord des vedettes ; wifi des passagers sur les quatre transbordeurs ; systèmes de bord fournis par les constructeurs (navigation, surveillance des moteurs), dont la DSI n'a pas la charge.
- **Maintenance des navires** : logiciel de gestion de la maintenance assistée par ordinateur (GMAO) ancien, complété par des tableurs.
- **Gestion** : progiciel comptable et de paie ; messagerie et bureautique en ligne ; tableurs pour les rapports au Département.
- **Parc** : 140 postes de travail, 90 terminaux d'embarquement, des bornes et des tablettes, 60 téléphones.
- **Connexion des navires** : réseau mobile près des côtes, intermittente au large.
- **Projet décidé en octobre 2027** : la plateforme ÉTRAVE, plateforme unique de réservation, de billetterie et d'embarquement, service en ligne sur abonnement, paramétrée et intégrée par l'ESN QUINTRELLE Intégration.

**Organigramme simplifié (décembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | conseil d'administration | présidente : Mme Clémence LANDREVIC |
| Conseil d'administration | présidence et direction générale | Mme Clémence LANDREVIC, présidente-directrice générale |
| Présidente-directrice générale | direction de l'armement : navires, équipages, maintenance | M. Patrice LOUVERGNE ; sous son autorité, les capitaines des neuf navires et l'atelier de maintenance à terre |
| | direction de l'exploitation : ports, billetterie, embarquement | Mme Nadège FOURCAILLE ; sous son autorité, les chefs (cheffes) d'escale des quatre ports |
| | direction commerciale et marketing | M. Olivier SAMBREVAL |
| | direction administrative et financière | Mme Corinne BALMONTE |
| | direction des ressources humaines | M. Julien SERRAVAL |
| | direction de l'organisation et des systèmes d'information | vous ; sous votre autorité, la DSI (12 personnes), dirigée par M. Arnaud TESSELIN, responsable de la DSI |

### ANNEXE 2.1 – Les traversées et les réservations (note de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027)

**A. Pourquoi modéliser ces données maintenant**

- Les données des traversées et des réservations sont dispersées : les réservations sont dans le progiciel de 2009, les heures de départ dans les journaux de bord et dans un tableur de la direction de l'exploitation, les capacités des navires dans un tableur de la direction de l'armement.
- Le progiciel enregistre une réservation comme une ligne unique : une seule catégorie de passagers et un seul véhicule par réservation. Une famille de deux adultes et deux enfants, avec une voiture et une caravane, doit faire deux réservations, et les guichets contournent la règle en notant le reste dans un commentaire.
- Les cartes de résident sont saisies dans une table à part, sans lien avec le client qui réserve : le guichet ne peut pas vérifier qu'une réservation au tarif des résidents a été faite par un titulaire d'une carte valable.
- La plateforme ÉTRAVE reprendra ces données en 2028. La DSI veut disposer d'un modèle des données validé par les directions métiers avant la reprise.

**B. Les règles de gestion**

- **RG1** – Une ligne est identifiée par un code ; on connaît son port de départ, son port d'arrivée, la durée prévue de la traversée et son régime d'exploitation (délégation de service public ou aux risques de la compagnie). Les ports ne sont décrits que par leur nom.
- **RG2** – Un navire est identifié par un code ; on connaît son nom, son type (transbordeur, vedette rapide, caboteur de fret), sa capacité en passagers et sa capacité en véhicules.
- **RG3** – Une traversée est le départ d'un navire sur une ligne à une date et à une heure prévues ; elle est identifiée par un numéro et on enregistre son heure réelle de départ. Une traversée est assurée par un seul navire, sur une seule ligne. Un navire peut n'assurer aucune traversée de passagers (caboteurs de fret, navire en arrêt technique) ; une ligne saisonnière peut n'avoir encore aucune traversée programmée.
- **RG4** – Un client est identifié par un numéro ; on connaît son nom, son prénom, son adresse, sa commune, son courriel et son téléphone. Un client peut être titulaire d'une carte de résident, dont on connaît le numéro et la date de fin de validité.
- **RG5** – Une réservation est identifiée par un numéro ; on connaît sa date et son canal (site ou guichet). Elle est faite par un seul client et porte sur une seule traversée : un aller-retour donne lieu à deux réservations. Un client a fait au moins une réservation ; une traversée peut n'avoir encore aucune réservation.
- **RG6** – Une catégorie tarifaire est identifiée par un code ; on connaît son libellé (résident, adulte, enfant…) et le justificatif exigé, le cas échéant. Une réservation comprend des passagers d'une ou de plusieurs catégories ; pour chaque catégorie, on connaît le nombre de passagers. Une catégorie peut n'avoir encore aucune réservation, par exemple quand le Département en crée une nouvelle.
- **RG7** – Un véhicule est identifié par son immatriculation ; on connaît son type (voiture, camping-car, utilitaire, deux-roues, caravane) et sa longueur. Une réservation comprend, le cas échéant, un ou plusieurs véhicules ; un même véhicule peut figurer dans plusieurs réservations, du même client ou de clients différents.

Les tarifs, qui dépendent de la ligne, de la saison et de la catégorie, les paiements et l'embarquement ne sont pas à modéliser.

### ANNEXE 2.2 – Les données attendues par le Département (note de Mme Nadège FOURCAILLE, directrice de l'exploitation, et extrait d'un courrier du Département, octobre 2027)

**A. La note de la directrice de l'exploitation**

- **Ce que nous envoyons.** Chaque mois, mon assistante envoie au Département, par courriel, quatre tableurs : la fréquentation par ligne et par mois (passagers et véhicules), la ponctualité par ligne, les réservations des résidents par île et les incidents (départs annulés, avaries, passagers débarqués pour malaise). Elle les prépare à la main, en deux jours, à partir de plusieurs sources ; chaque tableur a sa propre présentation, qui a changé trois fois depuis 2022.
- **Trois sources, trois chiffres.** Pour la ligne Port-Salvert – Quérel en juillet 2026 :

| Source | Passagers de juillet 2026 | Ce qui est compté |
|---|---|---|
| Progiciel de réservation et de billetterie | 110 000 | billets vendus dans le mois, à la date de la vente ; un aller-retour compte pour un billet |
| Listes d'embarquement | 125 000 | passagers embarqués, à la date du voyage ; un aller-retour compte pour deux passages |
| Rapport transmis au Département | 118 000 | chiffre du progiciel, augmenté des billets vendus à bord des vedettes, ressaisis le lendemain à partir des tickets des caisses à bord |

- **Trois définitions du retard.** La direction de l'exploitation compte en retard, depuis mai 2026, tout départ parti plus de 10 minutes après l'heure prévue (15 minutes auparavant) ; la direction de l'armement retient l'heure à laquelle les amarres sont larguées, et un seuil de 15 minutes ; le rapport mensuel au Département a gardé le seuil de 15 minutes et l'heure de fermeture de la rampe des véhicules. Pour la ligne Port-Salvert – Quérel en juillet 2026, la ponctualité est de 75 %, 82 % ou 85 % selon la définition.
- **Les départs annulés** ne figurent dans aucun calcul de ponctualité : un départ annulé n'est ni à l'heure ni en retard.
- **Le Département s'interroge** : en 2027, il a relevé dans nos rapports trois chiffres différents pour la fréquentation d'un même mois, et nous demande de les expliquer.

**B. Extrait du courrier du service des mobilités du Département (septembre 2027)**

« À compter du 1er juillet 2028, le Département souhaite ne plus recevoir de tableurs par courriel. Il demande :
- un accès à vos données de fréquentation, de ponctualité, de réservations des résidents et d'incidents par une interface de programmation (API), qui lui permette de les interroger à tout moment, au jour le jour, sans intervention de vos services ;
- un fichier mensuel de ces mêmes données dans un format ouvert, documenté, que le Département publiera sur son portail de données ouvertes ;
- des définitions écrites de chaque donnée transmise, identiques d'un mois à l'autre ;
- aucune donnée nominative : les réservations des résidents sont transmises en nombres, par île et par mois. »

La plateforme ÉTRAVE doit être mise en service en 2028 ; son éditeur indique qu'elle « dispose d'API ».

### ANNEXE 2.3 – Les retards au départ en 2026 (tableaux de la direction de l'exploitation, octobre 2027)

Conventions : depuis mai 2026, un départ est **en retard** s'il part plus de 10 minutes après l'heure prévue publiée (voir E pour les mois précédents). Hiver : janvier à mars, novembre et décembre ; intersaison : avril, mai et octobre ; été : juin à septembre. Chiffres arrondis.

**A. Départs et retards par ligne**

| Ligne | Navires | Départs | Retards de plus de 10 minutes | Part des départs en retard |
|---|---|---|---|---|
| Port-Salvert – Quérel | transbordeurs, vedettes | 6 000 | 1 500 | 25 % |
| Port-Salvert – Sablonne | transbordeurs, vedettes | 4 000 | 400 | 10 % |
| Quérel – Sablonne | vedettes | 4 000 | 200 | 5 % |
| Port-Salvert – Morlenne (avril à septembre) | vedettes | 2 000 | 300 | 15 % |
| **Ensemble** | | **16 000** | **2 400** | **15 %** |

**B. Départs et retards par période**

| Période | Départs | Retards de plus de 10 minutes | Part des départs en retard |
|---|---|---|---|
| Hiver | 4 000 | 400 | 10 % |
| Intersaison | 4 000 | 200 | 5 % |
| Été | 8 000 | 1 800 | 22,5 % |
| **Ensemble** | **16 000** | **2 400** | **15 %** |

**C. Causes des retards (part des retards de chaque période)**

La cause est choisie par le capitaine dans une liste de quatre rubriques, sans obligation de la renseigner ; une seule cause par retard.

| Cause | Hiver | Intersaison | Été | Ensemble de l'année |
|---|---|---|---|---|
| Embarquement des véhicules | 10 % | 20 % | 55 % | environ 45 % |
| Météo et marée | 60 % | 40 % | 10 % | environ 20 % |
| Attente d'une correspondance (train ou car à Port-Salvert, vedette entre les îles) | 10 % | 20 % | 15 % | environ 15 % |
| Avarie | 10 % | 10 % | 10 % | 10 % |
| Cause non renseignée | 10 % | 10 % | 10 % | 10 % |

**D. L'embarquement des véhicules en été (transbordeurs, ligne Port-Salvert – Quérel)**

Le temps prévu pour l'embarquement est de 40 minutes avant l'heure de départ.

| Véhicules embarqués | Durée moyenne d'embarquement |
|---|---|
| moins de 60 | 25 min |
| de 60 à 120 | 35 min |
| plus de 120 | 55 min |

Les samedis représentent environ 15 % des départs de l'été et 40 % de ses retards.

**E. Comment ces chiffres sont produits, et ce que l'on en sait**

- **L'heure réelle de départ** est notée à la main par l'équipage dans le journal de bord, puis recopiée chaque semaine dans un tableur par l'assistante de la direction de l'exploitation. Les heures sont souvent arrondies aux cinq minutes, et environ 5 % des départs n'ont pas d'heure réelle : ils sont comptés à l'heure.
- **La définition du retard a changé en mai 2026** : jusqu'en avril, un départ n'était compté en retard qu'au-delà de 15 minutes. Les mois de janvier à avril 2026 n'ont pas été recalculés.
- **Les départs annulés ne figurent pas dans les tableaux** : environ 300 en 2026, dont 240 l'hiver pour la météo.
- **L'affluence à quai n'est pas mesurée** : on connaît les véhicules embarqués, mais pas le nombre de véhicules arrivés au port ni leur heure d'arrivée.
- Les tableaux sont présentés une fois par an au comité de direction, sans commentaire.

**F. Une affirmation et une proposition (comité de direction du 8 novembre 2027)**

- **M. Patrice LOUVERGNE, directeur de l'armement** : « Nos retards viennent de la météo, on n'y peut rien. »
- **Mme Nadège FOURCAILLE, directrice de l'exploitation** : « Je voudrais prévoir, quelques jours à l'avance, l'affluence de chaque départ des samedis d'été, à partir des réservations, du calendrier des vacances scolaires et des prévisions météo, pour renforcer les équipes à quai et ouvrir l'embarquement plus tôt quand il le faut. Aujourd'hui, je renforce au jugé. »

### ANNEXE 2.4 – Les données des passagers (note de Mme Agnès PERCHERAN, déléguée à la protection des données, et deux demandes reçues, novembre 2027)

**A. La note de la déléguée à la protection des données**

- **Ce que nous collectons.** À la réservation : nom, prénom, adresse, commune, courriel et téléphone du client, nombre de passagers par catégorie, immatriculation des véhicules. Pour la carte de résident : une copie d'un justificatif de domicile, conservée sur papier dans les guichets et numérisée dans le progiciel depuis 2019. À l'embarquement : la liste des passagers à bord de chaque départ, imprimée et rangée dans des cartons au siège.
- **Combien de temps.** Aucune durée de conservation n'est fixée. Le progiciel contient les données d'environ 400 000 clients, dont les premières réservations remontent à 2009 ; les listes de passagers à bord sont conservées depuis 2009 ; aucune donnée n'a jamais été supprimée, même celles des clients qui n'ont plus voyagé depuis dix ans ou des habitants partis des îles.
- **Où elles sont.** Outre le progiciel, chaque port tient ses propres tableurs (clients habitués, résidents, réclamations), copiés sur des clés USB pour être échangés entre guichets ; le site de réservation garde une copie des réservations ; le Département reçoit des tableaux sans nom.
- **Ce que l'on en fait.** Les données servent à vendre les billets, à embarquer les passagers et à établir les rapports au Département. Depuis 2024, la direction commerciale et marketing envoie aussi une lettre d'information à tous les clients dont elle a l'adresse électronique.

**B. Première demande : l'office de tourisme de l'île de Quérel (courriel de Mme Laure OURSELLE, directrice, octobre 2027)**

« Pour mieux connaître nos visiteurs et préparer la saison 2028, pourriez-vous nous transmettre le fichier de vos clients non résidents qui sont venus à Quérel en 2026 et en 2027 : nom, adresse, commune d'origine, courriel, dates de séjour ? Nous leur enverrions un questionnaire de satisfaction et notre programme d'animations. »

**C. Seconde demande : l'offre de VENDRALIS Audiences (société de marketing fictive, courrier de novembre 2027)**

« Nous vous proposons de racheter votre fichier de clients (nom, adresse, courriel, téléphone, historique de voyages, véhicules) pour 80 k€. Nous le revendrions, par segments, à des loueurs de vacances, à des concessionnaires automobiles et à des assureurs. »

**D. Extraits du comité de direction du 8 novembre 2027**

- **M. Olivier SAMBREVAL, directeur commercial et marketing** : « L'office de tourisme est un partenaire : l'aider, c'est remplir nos navires. Quant aux 80 k€, c'est de l'argent facile. »
- **Mme Corinne BALMONTE, directrice administrative et financière** : « 80 k€, c'est moins de deux millièmes de nos recettes passagers. »
- **Mme Agnès PERCHERAN, déléguée à la protection des données** : « Nos clients nous ont donné leurs coordonnées pour voyager, pas pour recevoir des offres de concessionnaires. Et beaucoup d'habitants des îles sont dans ce fichier. »

### ANNEXE 2.5 – Un registre partagé pour le fret des îles (proposition de M. Thierry VAUCHERAND, directeur du port de Port-Salvert, et données de la compagnie, octobre 2027)

**A. Le fret aujourd'hui**

- En 2026, la compagnie a transporté environ 60 000 envois (palettes, colis, matériaux, produits frais) vers les îles, sur ses deux caboteurs et à bord des transbordeurs, dans des camions.
- Un envoi passe par quatre mains : le transporteur routier qui le prend en charge sur le continent, le port de Port-Salvert qui le stocke sur le terre-plein, la compagnie qui l'embarque, et le commerçant ou l'artisan de l'île qui le reçoit. Chacun tient ses propres documents : un bordereau papier en trois exemplaires, signé à chaque étape, et les tableurs de chacun.
- En 2026, environ 900 envois ont fait l'objet d'un litige, soit 1,5 % des envois : 300 envois perdus ou retrouvés après plusieurs jours, 450 livraisons contestées (« nous n'avons jamais reçu la palette », « elle est arrivée abîmée »), 150 erreurs de documents. La compagnie a versé environ 200 k€ de dédommagements ; chaque litige demande en moyenne deux heures de recherche dans les bordereaux et les tableurs des quatre acteurs.

**B. La proposition du port**

« Nous proposons de créer un registre distribué à permission, partagé entre la compagnie, le port, les 25 transporteurs routiers qui desservent les îles et les quelque 150 commerçants et artisans destinataires. Chaque étape d'un envoi — prise en charge, dépôt sur le terre-plein, embarquement, débarquement, livraison — y serait inscrite par l'acteur concerné, avec l'heure et une photo ; plus personne ne pourrait modifier après coup ce qui a été inscrit. Les nœuds seraient tenus par le port, la compagnie et deux transporteurs. Les commerçants consulteraient leurs envois et confirmeraient la réception sur un téléphone. »

**C. Les coûts pour la compagnie et l'alternative**

| Solution | Mise en place | Chaque année ensuite | Total sur cinq ans |
|---|---|---|---|
| Registre distribué à permission (part de la compagnie) | 120 k€ | 40 k€ | 280 k€ |
| Base de données partagée, hébergée et administrée par le port, accessible aux mêmes acteurs avec des droits par profil, et dont toute modification est conservée dans un journal | 60 k€ | 15 k€ | 120 k€ |

Chaque transporteur paierait en outre 3 k€ par an pour le registre, et 1 k€ par an pour la base partagée ; l'accès serait gratuit pour les commerçants.

**D. L'adhésion des acteurs (enquête du port, septembre 2027)**

- 8 transporteurs sur 25 se disent favorables. Les trois plus grands, qui assurent environ 60 % des tonnes, hésitent : « Nous ne voulons pas que nos concurrents voient nos volumes et nos clients. »
- Les commerçants interrogés veulent surtout « savoir où est la palette » et « ne plus se disputer sur la signature du bordereau ».
- Un transporteur fait remarquer : « Le port est déjà l'arbitre de nos litiges sur le terre-plein ; nous lui faisons confiance. »
- Une partie des envois est déposée sur le terre-plein la nuit, sans agent du port présent.

### ANNEXE 2.6 – Les données de consommation des navires (note de Mme Céline TARDENNE, cheffe mécanicienne du transbordeur *Ville-de-Sablonne*, novembre 2027)

- **Ce qui a été essayé.** De mai à septembre 2027, deux transbordeurs, le *Ville-de-Sablonne* et le *Pointe-de-Sablonne*, ont été équipés à titre d'essai de capteurs de débit de carburant prêtés par le constructeur des moteurs, qui les a repris à la fin de l'essai. Depuis, la consommation de chaque navire n'est de nouveau connue que par les pleins.
- **Ce que l'on a observé** (traversée Port-Salvert – Quérel d'environ 50 minutes, ordres de grandeur) :

| Situation | Consommation par traversée |
|---|---|
| Vitesse de 14 nœuds, mer calme, charge moyenne | environ 400 litres |
| Vitesse de 12 nœuds, mêmes conditions (traversée plus longue d'environ 8 minutes) | environ 300 litres |
| Pleine charge (été) | environ 10 % de plus |
| Mer forte | environ 30 % de plus |
| Départ en retard de 15 minutes, rattrapé en partie en mer | environ 20 % de plus |

- **Les capitaines.** Pendant l'essai, sur le même navire, la même ligne et dans des conditions proches, la consommation par traversée va d'environ 300 à 400 litres selon le capitaine : certains accélèrent et freinent plus que d'autres, certains rattrapent systématiquement le retard pris à quai. Aucun capitaine ne connaît sa propre consommation.
- **Mon idée.** Un tableau de bord d'éco-navigation à la passerelle, qui montrerait en direct au capitaine sa consommation et la vitesse la plus économe compatible avec l'horaire ; puis des bilans pour l'armement et le comité de direction.
- **Les données.** Pendant l'essai, chaque capteur envoyait au siège, chaque seconde, par le réseau mobile, une cinquantaine de mesures (débit, vitesse, régime des moteurs, position, vent…), soit environ 2 Go par navire et par jour ; quand la connexion tombait au large, les envois étaient répétés à l'approche des côtes. Tout est encore stocké sur les serveurs du siège, sans durée de conservation, sur des disques achetés en 2027 pour l'essai. Personne n'a consulté les mesures à la seconde : le constructeur en a tiré, une fois par mois, des moyennes par traversée. Pour les capteurs définitifs, il propose le même réglage.
- **Une crainte.** « Si l'on dit aux capitaines qu'ils consomment moins, la direction ajoutera des départs ou demandera d'aller plus vite pour rattraper les retards. »

### ANNEXE 2.7 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Interopérabilité | notions de cours | capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle, sur les plans technique, syntaxique (formats), sémantique (même sens des données) et organisationnel (responsabilités, règles d'échange) ; une interface de programmation (API) donne un accès programmé et documenté aux données d'un système ; un format ouvert a une spécification publique, utilisable sans dépendre d'un éditeur |
| Chaîne de traitement des données et analyse | notions de cours | collecte, nettoyage, structuration, analyse, restitution ; l'analyse descriptive dit ce qui s'est passé, l'analyse prédictive estime ce qui se passera à partir de l'historique et de facteurs explicatifs, avec une marge d'erreur |
| Cycle de vie des données | notions de cours | création, stockage, usage, archivage, suppression ; à chaque donnée, une durée d'utilité, une durée de conservation et un sort final |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), conservées pendant une durée limitée et protégées contre la perte et l'accès non autorisé ; le délégué à la protection des données conseille l'organisation et contrôle le respect du règlement ; aucune analyse juridique n'est attendue |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués – Vocabulaire* (2e édition) | norme de vocabulaire : elle définit les termes du domaine (registre distribué, bloc, nœud, consensus, contrat intelligent, jeton…) ; ce n'est ni une norme d'exigences ni une solution |
| Numérique responsable | notions de cours | le numérique peut réduire l'empreinte d'une activité (« IT for green »), mais il a sa propre empreinte : fabrication des équipements, réseaux, stockage et traitement des données ; un gain d'efficacité peut accroître l'usage total (effet rebond) ; la sobriété interroge d'abord le besoin |

### Travail à faire

Le plan « Cap 2031 » repose sur des données fiables : la ponctualité et la fréquentation que la compagnie doit montrer au Département, l'embarquement de l'été, la consommation de carburant des navires. Or les données des traversées et des réservations sont mal structurées, trois sources donnent trois chiffres, les retards sont mal mesurés et attribués à la météo, les données des passagers ne sont jamais supprimées et suscitent des demandes, le port propose un registre partagé pour le fret, et un essai de capteurs de consommation a produit des données que personne n'a exploitées. Mme LANDREVIC vous demande d'organiser les données des traversées et des réservations, de préparer la transmission des données au Département, d'analyser les retards, d'éclairer les décisions sur les données des passagers et sur le registre du fret, et de proposer l'exploitation des données de consommation. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.7 ainsi que vos connaissances professionnelles.

**2.1 – Les données des traversées et des réservations (2,5 points)**

À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des traversées et des réservations, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez. Aucune requête n'est attendue.

**2.2 – Les données transmises au Département (1,5 point)**

a) Après avoir défini l'interopérabilité, montrez, à partir de l'annexe 2.2, ce qu'apportent une interface de programmation (API) et un format ouvert pour transmettre les données au Département, et ce qu'ils ne règlent pas. Le fonctionnement technique des échanges n'est pas à détailler.

b) Proposez deux mesures qui assurent la cohérence des données entre les sources, dont une définition commune du retard, écrite de façon précise.

**2.3 – L'analyse des retards au départ (3 points)**

a) Décrivez la chaîne de traitement des données qui produit les tableaux des retards, de la collecte à la restitution, en montrant à chaque étape une limite de l'annexe 2.3 E qu'elle doit traiter.

b) Formulez trois constats argumentés tirés de l'annexe 2.3, puis appréciez l'affirmation de M. LOUVERGNE. Aucun calcul statistique n'est attendu.

c) Après avoir distingué l'analyse descriptive et l'analyse prédictive, expliquez ce qu'une prévision de l'affluence des samedis d'été apporterait à la directrice de l'exploitation et à quelles conditions. Aucun développement d'algorithme n'est attendu.

d) Indiquez la représentation visuelle la plus adaptée pour montrer au comité de direction les causes des retards selon la période, et formulez en cinq lignes au plus le diagnostic que vous lui présenteriez.

**2.4 – Les données des passagers (1,5 point)**

a) Décrivez, à partir de l'annexe 2.4, le cycle de vie des données des passagers, de la réservation à la suppression, et relevez deux défaillances.

b) Appréciez les deux demandes reçues au regard des principes du RGPD rappelés dans l'annexe 2.7 et de la valeur de ces données pour la compagnie, puis proposez une réponse à chacune. Aucune analyse juridique et aucun calcul de valeur ne sont attendus.

**2.5 – Un registre partagé pour le fret des îles (2 points)**

a) Expliquez le fonctionnement d'un registre distribué à permission, puis situez la proposition du port dans la typologie des applications de la chaîne de blocs.

b) Appréciez, à partir de l'annexe 2.5, la valeur ajoutée, les coûts et les limites du registre face à la base de données partagée hébergée par le port, puis donnez votre recommandation. Aucun développement, aucun contrat intelligent et aucun jeton ne sont attendus.

**2.6 – Les données de consommation des navires (2,5 points)**

a) Montrez, à partir de l'annexe 2.6, comment les données de consommation peuvent servir l'objectif de réduction de 15 % de la consommation par traversée : proposez trois usages, de la passerelle au comité de direction, et décrivez la restitution visuelle destinée aux capitaines.

b) Appréciez ce dispositif comme levier d'une transition numérique responsable : les gains attendus, l'effet rebond possible, l'empreinte propre des données (fréquence des envois, stockage), puis proposez deux mesures pour la limiter. Aucun calcul d'empreinte n'est attendu.
