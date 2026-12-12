# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 80

**DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES DU RÉSEAU (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 27, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. ORBANELLE est une société par actions simplifiée créée en 2004 à Calvagne, une ville moyenne du Centre-Est. Elle anime le réseau de boulangeries-pâtisseries « Les Fournils d'Orbanelle » : 120 boulangeries, toutes franchisées, exploitées par 85 franchisés, entrepreneurs indépendants dont certains possèdent plusieurs magasins. Le franchiseur apporte l'enseigne, les recettes et le savoir-faire, la formation, le référencement des fournisseurs, la communication et le système d'information du réseau ; il est rémunéré par des droits d'entrée et des redevances. En 2027, les boulangeries du réseau ont réalisé 180 M€ de chiffre d'affaires hors taxes et 22 millions de passages en caisse, avec 1 400 personnes ; ORBANELLE a réalisé 19 M€ de chiffre d'affaires avec 150 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Orbanelle 2031 », adopté en novembre 2027, fixe quatre objectifs. Le premier est de passer de 120 à 160 boulangeries, avec un système d'information commun à tous les magasins. Le deuxième est de porter de 4 % à 15 % la part des ventes passées par la commande en ligne et l'application de fidélité. Le troisième est de réduire les invendus de 9 % à 5 % de la production. Le quatrième est de réduire l'empreinte environnementale du réseau, y compris celle de son numérique, et de mieux protéger ses données. Le système d'information du réseau reste hétérogène : une caisse commune installée dans 70 magasins, des caisses d'autres éditeurs dans les 50 autres, une application de fidélité, un extranet de commande vieillissant, des fours connectés dans 40 magasins et de nombreux tableurs.

Vous êtes directeur (directrice) des services aux franchisés et du numérique d'ORBANELLE depuis octobre 2027, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la présidente, Mme Agathe VERNOUILLAC. Elle vous demande trois travaux : aligner le système d'information du réseau sur « Orbanelle 2031 » et préparer ses projets avec les franchisés (dossier 1) ; organiser, analyser et valoriser les données du réseau (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information des boulangeries (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ORBANELLE et chiffres clés

ORBANELLE est une société par actions simplifiée créée en 2004 à Calvagne, une ville moyenne du Centre-Est, par Mme Agathe VERNOUILLAC, sa présidente et actionnaire majoritaire ; le reste du capital est détenu par des cadres de la société. Son siège, son laboratoire de recettes et son centre de formation sont installés à Calvagne. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Le franchiseur et son modèle**

| Élément | Description |
|---|---|
| Enseigne | « Les Fournils d'Orbanelle » : boulangeries-pâtisseries situées dans des villes moyennes et des centres commerciaux |
| Franchisés | entrepreneurs indépendants qui exploitent les boulangeries ; ORBANELLE n'en exploite aucune |
| Services rendus par le franchiseur | enseigne, recettes et savoir-faire, formation, référencement des fournisseurs, communication, système d'information du réseau |
| Rémunération du franchiseur | droits d'entrée ; redevance d'exploitation, proportionnelle au chiffre d'affaires des magasins ; redevance informatique, mensuelle et par magasin ; formation |
| Approvisionnement | chaque franchisé commande lui-même la farine auprès de deux meuniers référencés, les Moulins de TERNAUVE et la Minoterie GERBAUDEL, et les autres produits auprès de fournisseurs référencés, par l'extranet du franchiseur ou directement ; ORBANELLE n'a ni centrale d'achat ni entrepôt |

**Le réseau en 2027**

| Donnée | Valeur |
|---|---|
| Boulangeries franchisées | 120 |
| Franchisés | 85, dont certains possèdent plusieurs magasins |
| Personnes travaillant dans les magasins (salariés des franchisés : boulangers, pâtissiers, vendeurs, apprentis, saisonniers) | 1 400 |
| Passages en caisse | 22 millions |
| Chiffre d'affaires hors taxes des magasins | 180 M€ |
| Invendus | 9 % de la production |
| Part des ventes passées par la commande en ligne et l'application de fidélité | 4 % |
| Clients inscrits au programme de fidélité | 260 000 |

**ORBANELLE en 2027**

| Donnée | Valeur |
|---|---|
| Salariés au 31/12/2027 | 150, dont 14 à la direction des systèmes d'information (DSI) |
| Chiffre d'affaires | 19 M€ |
| Dépenses du système d'information du réseau | environ 2,4 M€ |

**Le système d'information du réseau en quelques lignes**

- **Caisses** : la caisse commune, logiciel accessible en ligne sur abonnement de l'éditeur OPALDIS Logiciels, dans 70 magasins ; des caisses de trois autres éditeurs dans les 50 autres, exploités par des franchisés venus d'autres enseignes. Les ventes remontent au siège chaque jour pour la caisse commune, par un fichier mensuel pour les autres caisses.
- **Commandes** : un extranet de commande développé en 2012.
- **Clients** : une application de fidélité et le site de l'enseigne ; la commande en ligne avec retrait en magasin, en test dans 12 magasins.
- **Fournils et magasins** : des fours connectés dans 40 magasins ; des écrans d'affichage dynamique.
- **Siège** : l'ERP du franchiseur (facturation des redevances, comptabilité) ; la messagerie et la bureautique ; une salle informatique ; de nombreux tableurs, au siège comme dans les magasins.
- **Projet** : généraliser la caisse commune et la commande en ligne aux 120 magasins avec l'ESN SERVALDÈNE Numérique ; le contrat est en négociation au début de 2028.

**Le plan « Orbanelle 2031 » (novembre 2027)**

1. Passer de 120 à 160 boulangeries en 2031, avec un système d'information commun à tous les magasins.
2. Porter de 4 % à 15 % la part des ventes passées par la commande en ligne et l'application de fidélité.
3. Réduire les invendus de 9 % à 5 % de la production.
4. Réduire l'empreinte environnementale du réseau, y compris celle de son numérique, et mieux protéger ses données.

**Organigramme simplifié (mars 2028)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | présidence | Mme Agathe VERNOUILLAC, présidente ; elle réunit chaque mois le comité de direction |
| Présidente | direction administrative et financière | M. Bruno CASTELMORE |
| Présidente | direction du développement du réseau (recrutement des franchisés, ouvertures, animateurs de secteur) | M. Thibault SALVARGUE |
| Présidente | direction des produits et de la formation (laboratoire de recettes, centre de formation) | Mme Élodie MONTRIVEL |
| Présidente | direction du marketing (enseigne, site, application de fidélité) | Mme Camille ROUSTEAUX |
| Présidente | direction des services aux franchisés et du numérique | vous, depuis octobre 2027 ; sous votre autorité, la DSI (14 personnes), dirigée par M. Nicolas BERTHEVAL, responsable de la DSI |
| — | comité des franchisés | huit franchisés élus par leurs pairs, présidé par M. Alain GRESSOUD ; il est consulté sur la vie du réseau et n'a aucun pouvoir de décision sur le système d'information |

Le comité de direction réunit la présidente et les cinq directeurs (directrices).

### ANNEXE 2.1 – Les données du réseau (note de M. Nicolas BERTHEVAL, responsable de la DSI, et extraits, janvier 2028)

**A. Les sources de données du réseau**

| Source | Données produites | Volume en 2027 | Remontée au siège | Lieu de conservation |
|---|---|---|---|---|
| Caisse commune d'OPALDIS Logiciels (70 magasins) | chaque ticket : magasin, date et heure, articles, quantités, prix, moyen de paiement, numéro du client fidèle quand il est présenté | 13 millions de tickets | chaque nuit, par une extraction automatique | serveurs de l'éditeur, depuis 2023, sans durée de conservation fixée |
| Caisses de trois autres éditeurs (50 magasins) | deux éditeurs : ventes par article et par jour, sans l'heure ; le troisième : ventes par famille de produits et par jour | 9 millions de tickets | un fichier par mois, envoyé par courriel par le franchisé, au format de chaque éditeur | dossier partagé du siège, depuis l'arrivée de chaque magasin |
| Commande en ligne (12 magasins, en test) | commandes, produits, heure de retrait choisie | environ 2 000 commandes par semaine | chaque jour | prestataire de l'application |
| Application de fidélité | 260 000 clients inscrits : identité, coordonnées, achats dans les magasins à caisse commune, points | en continu | en continu | prestataire de l'application |
| Fours connectés (40 magasins, achetés par les franchisés) | chaque fournée : produit, quantité enfournée, heure, programme de cuisson ; une température relevée chaque minute | plusieurs dizaines de fournées par jour et par magasin | aucune : consultation sur la plateforme en ligne du fabricant des fours | plateforme du fabricant, qui efface les relevés au bout de 90 jours |
| Fiches de production et d'invendus | quantités produites et invendues par produit, saisies chaque soir sur un tableur propre à chaque magasin | 120 tableurs | un fichier par mois | dossier partagé du siège |
| Extranet de commande | commandes des magasins aux fournisseurs référencés | environ 16 500 commandes | en continu | salle informatique du siège |
| Données météorologiques | prévisions et observations quotidiennes pour la commune de chaque magasin, achetées depuis 2026 à un fournisseur spécialisé, à la demande de la direction du marketing | une ligne par jour et par magasin | chaque jour | dossier partagé du siège ; jamais exploitées |

**B. Un même produit, six libellés : la baguette de tradition dans les caisses du réseau (extrait de décembre 2027)**

| Caisse | Code | Libellé |
|---|---|---|
| caisse commune, magasin de centre-ville | TRAD01 | Tradition |
| caisse commune, magasin de centre commercial | TRAD-250 | Baguette tradition |
| caisse commune, magasin de zone périurbaine | 0412 | Trad 250 g |
| premier autre éditeur | 4512 | TRADI |
| premier autre éditeur, autre magasin | 4512 | Baguette trad. |
| deuxième autre éditeur | BT | Baguette de tradition |

Le troisième autre éditeur ne remonte que la famille « Pains ».

**C. Constats de la DSI**

- Les caisses comptent 1 900 libellés différents pour environ 180 produits du catalogue national et quelques produits propres à certains magasins : dans la caisse commune, chaque franchisé peut créer ses propres articles.
- En 2026, le laboratoire de recettes a renommé 25 produits (la « fougasse du Fournil » est devenue la « fougasse aux olives et au romarin ») ; les caisses n'ont pas été mises à jour : certains magasins vendent le même produit sous l'ancien et sous le nouveau nom.
- Les mots n'ont pas le même sens partout : certains magasins comptent les invendus en pièces, d'autres en kilos pour le pain vendu au poids ; certains magasins comptent comme vendus les produits donnés aux associations.
- Il n'existe ni dictionnaire de données, ni durée de conservation, ni responsable désigné pour aucune donnée.

**D. Deux demandes adressées à la DSI**

- **Mme Camille ROUSTEAUX, directrice du marketing** : « Mettons tout dans un lac de données : les tickets, les données des clients, leur navigation dans l'application, les fours, la météo, les avis laissés en ligne. On garde tout, sans limite de durée : on saura plus tard quoi en faire. »
- **Mme Maud LOUVERCHE, contrôleuse de gestion** : « Il me faut un entrepôt de données : des chiffres justes, définis une fois pour toutes, par magasin, par produit et par jour, comparables d'une année sur l'autre. Les fours et la météo ne m'intéressent pas. »

M. BERTHEVAL ajoute : « La DSI n'a ni le temps ni les compétences pour entretenir deux systèmes qui s'ignorent. Et les franchisés veulent leurs chiffres, pas une plateforme. »

### ANNEXE 2.2 – Les invendus en 2027 (note de M. Hugo DAVERNAY, responsable des opérations du réseau à la direction du développement du réseau, et tableaux tirés des fiches de production et d'invendus, février 2028)

**A. Part des invendus dans la production, en 2027**

Lecture : la production et les invendus sont mesurés au prix de vente ; la part des invendus est celle de la production de chaque ligne qui n'a pas été vendue. Ensemble du réseau : 9 %. Les parts de la production portent sur les 120 magasins, estimées pour les 20 magasins sans fiches complètes ; les parts des invendus portent sur les 100 magasins qui ont transmis des fiches complètes (B).

*Par gamme*

| Gamme | Part de la production du réseau | Part des invendus dans la production |
|---|---|---|
| Pains | 40 % | 7 % |
| Viennoiseries | 25 % | 12 % |
| Pâtisseries | 20 % | 8 % |
| Snacking (sandwichs, salades, quiches) | 15 % | 11 % |

*Par créneau de la fournée (relevé de quatre semaines d'octobre 2027 dans les 70 magasins à caisse commune : l'heure de chaque fournée a été notée à la main sur la fiche ; ensemble de ces magasins : 8 %)*

| Créneau | Part de la production | Part des invendus dans la production |
|---|---|---|
| Matin (fournées sorties avant 10 h) | 45 % | 4 % |
| Midi (de 10 h à 14 h) | 25 % | 7 % |
| Après-midi (de 14 h à 17 h) | 15 % | 11 % |
| Fin de journée (après 17 h) | 15 % | 18 % |

*Par type de magasin*

| Type de magasin | Magasins | Part de la production du réseau | Part des invendus dans la production |
|---|---|---|---|
| Centre-ville | 50 | 40 % | 7 % |
| Centre commercial | 30 | 30 % | 12 % |
| Zone périurbaine | 40 | 30 % | 9 % |

*Par équipement*

| Équipement | Magasins | Part de la production du réseau | Part des invendus dans la production |
|---|---|---|---|
| Caisse commune | 70 | 60 % | 8 % |
| dont caisse commune et four connecté | 40 | 35 % | 7 % |
| dont caisse commune sans four connecté | 30 | 25 % | 10 % |
| Autres caisses | 50 (taux mesuré sur 30) | 40 % | 10 % |

**B. Note de M. DAVERNAY**

- **Les données** : 100 magasins sur 120 ont transmis des fiches complètes pour 2027 : les 70 magasins à caisse commune et 30 des 50 magasins aux autres caisses. La ligne « Autres caisses » porte sur ces 30 magasins ; les 20 autres n'ont envoyé que quelques mois, ou rien. Les caisses des autres éditeurs ne donnent pas l'heure des ventes.
- **Les fours connectés** : ils équipent 40 magasins, tous à caisse commune et ouverts pour la plupart depuis 2023 ; les fournées qu'ils enregistrent ne sont rapprochées ni des ventes ni des invendus.
- **Les fournées** : les chefs boulangers décident les fournées de tête. Dans les centres commerciaux, ouverts jusqu'à 20 heures, les franchisés veulent « des vitrines pleines jusqu'à la fermeture ».
- **Le devenir des invendus** : 30 % sont donnés à des associations, 20 % sont transformés (chapelure, pain perdu) et 50 % sont jetés.
- **Le rapport du siège** : chaque franchisé reçoit, le 15 du mois suivant, un rapport mensuel en PDF de ses ventes, établi à la main par le contrôle de gestion à partir des tableurs.

**C. Deux avis**

- **Mme Élodie MONTRIVEL, directrice des produits et de la formation** : « Les invendus viennent des magasins qui n'ont pas la caisse commune. Généralisons-la et le problème sera réglé. »
- **M. Alain GRESSOUD, franchisé de trois magasins, président du comité des franchisés** : « Le rapport du siège arrive le 15 du mois suivant. Je veux mes chiffres chaque soir, produit par produit et heure par heure, sur mon téléphone, sans attendre le siège. Mais je ne veux pas devenir informaticien. »

### ANNEXE 2.3 – Où sont les données ? (note de M. Nicolas BERTHEVAL, responsable de la DSI, et échanges avec OPALDIS Logiciels, février 2028)

**A. L'hébergement des données du réseau**

- **La caisse commune** : logiciel accessible en ligne sur abonnement (500 € par mois et par magasin). En juin 2027, OPALDIS Logiciels a été rachetée par un groupe de logiciels établi hors de l'Union européenne. Depuis janvier 2028, les données des caisses (tickets, articles, prix, numéros des clients fidèles) sont hébergées dans un centre de données du groupe situé hors de l'Union. ORBANELLE l'a appris par une mise à jour des conditions générales de l'éditeur.
- **L'application de fidélité et le site** : un prestataire établi en France, qui héberge les données dans l'Union européenne.
- **La salle informatique du siège** : installée en 2012, elle abrite les serveurs de l'ERP, de l'extranet et des fiches techniques des recettes. La climatisation est tombée en panne deux fois en 2027 ; les serveurs arrivent en fin de garantie en 2028 ; une copie est faite chaque semaine sur un disque rangé dans la même salle.
- **Les fours connectés** : leurs données restent sur la plateforme en ligne du fabricant des fours.

**B. Échanges avec OPALDIS Logiciels (février 2028)**

| Question d'ORBANELLE | Réponse d'OPALDIS Logiciels |
|---|---|
| Où sont hébergées nos données ? | « Dans un centre de données de notre groupe, hors de l'Union européenne. Les transferts sont prévus par nos conditions générales. » |
| Pouvez-vous les héberger dans l'Union ? | « Oui : notre offre d'hébergement européen, dans un centre de données de notre groupe situé dans l'Union, coûte 100 € de plus par mois et par magasin, soit 20 % de plus que l'abonnement actuel. » |
| Le groupe pourrait-il être tenu de communiquer nos données aux autorités de son pays d'origine ? | « Notre groupe respecte les lois de tous les pays où il exerce. » |
| Pouvons-nous récupérer tout l'historique des ventes depuis 2023 ? | « Un export est possible sur devis, au format de notre logiciel. » |
| Nos prix évolueront-ils ? | « Une nouvelle grille tarifaire sera publiée au second semestre 2028. » |

**C. Le patrimoine numérique d'ORBANELLE (note de M. BERTHEVAL)**

- **Les recettes** : 350 fiches techniques (recettes, procédés, temps de pousse, températures de cuisson, présentation en vitrine) et leurs photos, sur un serveur de la salle informatique, lisibles depuis tous les postes du siège. « C'est ce que nous vendons aux franchisés. »
- **Les données des clients** : 260 000 clients inscrits à la fidélité, chez le prestataire de l'application.
- **Le site et l'application de l'enseigne**, qui portent l'image de l'enseigne et la commande en ligne.
- **L'historique des ventes** : chez OPALDIS Logiciels depuis 2023 pour les 70 magasins à caisse commune ; fichiers mensuels des autres caisses au siège.
- Aucun inventaire de ces actifs, aucune évaluation de leur valeur, aucun responsable désigné, aucune protection particulière.

**D. Ce qui inquiète**

- **Un franchisé de deux magasins** : « Si l'éditeur augmente ses prix ou disparaît, qu'est-ce qu'on perd ? Et qui peut lire mes ventes ? »
- Selon un écho dans la presse professionnelle, rapporté par un franchisé et non vérifié, une enseigne concurrente aurait perdu en 2027 l'ensemble de ses fiches de recettes après un incident sur son serveur, faute de copie hors de ses locaux.

### ANNEXE 2.4 – Ce que coûte le SI du réseau (note de Mme Maud LOUVERCHE, contrôleuse de gestion, février 2028)

**A. Les dépenses du SI du réseau en 2027 (en milliers d'euros)**

| Poste | Montant (k€) | Qui en bénéficie |
|---|---|---|
| Abonnements à la caisse commune (500 € par mois et par magasin) | 420 | les 70 magasins à caisse commune |
| Application de fidélité, site et commande en ligne (prestataire) | 300 | les clients de tous les magasins ; la fidélité ne fonctionne qu'avec la caisse commune ; la commande en ligne, dans 12 magasins |
| Extranet de commande (maintenance) | 160 | les 120 magasins |
| Salle informatique du siège (serveurs, énergie, maintenance) | 180 | le siège (ERP, extranet, fiches techniques) |
| ERP, messagerie et bureautique du siège (licences) | 140 | le siège |
| Personnel de la DSI (14 personnes) | 950 | tous ; deux personnes y consacrent la moitié de leur temps à reprendre les fichiers mensuels des 50 magasins aux autres caisses |
| Assistance téléphonique des magasins (prestataire de premier niveau) | 150 | les 120 magasins |
| Matériel du siège | 80 | le siège |
| Données météorologiques | 20 | aucun usage à ce jour |
| **Total** | **2 400** | soit 20 k€ par magasin |

**B. Ce que le tableau ne montre pas**

- Les six animateurs de secteur consacrent chacun environ un jour par semaine à dépanner les magasins (caisses, tablettes, imprimantes), en plus de l'assistance téléphonique.
- Dans les 50 magasins aux autres caisses, le franchisé passe environ une demi-journée par mois à préparer le fichier mensuel des ventes ; dans tous les magasins, la saisie de la fiche des invendus prend environ 15 minutes chaque soir.
- La formation aux outils est donnée par le centre de formation pendant la formation initiale des franchisés ; son coût n'est pas rattaché au SI.
- Les matériels des magasins (terminaux de caisse, tablettes, écrans) sont achetés par les franchisés et n'apparaissent nulle part.
- Les dépenses sont suivies par nature (abonnements, salaires, matériel), ni par service rendu ni par magasin.

**C. La redevance informatique**

- Elle est de 1 250 € par mois et par magasin, identique pour tous, que le magasin ait ou non la caisse commune : 1 800 k€ ont été facturés en 2027, soit 75 % des dépenses du SI du réseau ; ORBANELLE finance le reste.
- Les 50 magasins aux autres caisses paient en plus leur propre caisse à leur éditeur, environ 300 € par mois selon eux.
- Depuis septembre 2027, 12 franchisés, à la tête de 20 magasins, refusent de la payer : 100 k€ restaient impayés à la fin de 2027. L'un d'eux écrit : « Je paie une caisse commune que je n'ai pas et une application de fidélité qui ne marche pas avec ma caisse. »

Mme LOUVERCHE conclut : « Personne ne sait ce que coûte chaque service du SI ni ce que coûte un magasin. Avec 160 magasins en 2031, la question de la redevance deviendra intenable si nous ne savons pas y répondre. »

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Entrepôt et lac de données | notions de cours | l'entrepôt de données rassemble des données intégrées, structurées selon un modèle défini à l'avance, historisées et non modifiées, pour l'analyse et le pilotage ; le lac de données stocke des données brutes, de toutes formes, dont la structure n'est définie qu'au moment de leur utilisation, pour l'exploration ; les données de référence (produits, magasins, clients) sont gérées une seule fois, dans un référentiel unique |
| Gouvernance des données | notions de cours ; DAMA-DMBOK (Data Management Body of Knowledge), 2e édition (2017), révision lancée en 2024, DAMA International | règles, rôles et instances qui assurent la qualité, la conformité, la sécurité, la valorisation et la maîtrise du cycle de vie des données ; le DAMA-DMBOK est un référentiel qui organise la gestion des données en onze domaines autour de la gouvernance ; un dictionnaire de données décrit chaque donnée (définition, format, règle, source, responsable) ; le cycle de vie va de la création à la suppression, en passant par le stockage, l'usage et l'archivage |
| Chaîne de traitement et outils décisionnels | notions de cours | collecte, nettoyage, structuration, analyse et restitution des données ; l'informatique décisionnelle est une démarche qui suppose des données fiables, des définitions partagées et des utilisateurs formés, et non un simple outil |
| Informatique en nuage et souveraineté numérique | notions de cours | logiciel, plateforme ou infrastructure fournis comme un service ; la souveraineté numérique est la capacité d'une organisation à garder la maîtrise de ses données et de ses outils : lieu d'hébergement, droit auquel le prestataire est soumis, dépendance et capacité à changer de prestataire (réversibilité) |
| Référentiel du cloud de confiance | Cigref, version 1 du 27/05/2021 (une version 2 est disponible) | trois piliers : la sécurité, l'immunité aux lois extra-européennes et la maîtrise de la dépendance ; ce n'est ni un label ni une certification |
| Qualification SecNumCloud | référentiel d'exigences de l'ANSSI, version 3.2 (08/03/2022) ; doctrine d'utilisation de l'informatique en nuage par l'État (DINUM) | qualification d'offres d'informatique en nuage, qui comporte des critères d'immunité aux lois extra-européennes ; la doctrine de l'État l'exige pour ses données d'une sensibilité particulière |
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des clients, notamment celles de la fidélité, sont protégées ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire et conservées pendant une durée limitée ; un transfert hors de l'Union n'est possible que vers un pays reconnu par une décision d'adéquation de la Commission européenne ou avec des garanties appropriées ; aucune analyse juridique n'est attendue |
| Règlement sur les données | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12/09/2025 | il organise l'accès des utilisateurs aux données produites par les produits connectés qu'ils utilisent et facilite le changement de fournisseur de services d'informatique en nuage |
| Patrimoine numérique | notion de cours | les données, les recettes numérisées et les applications sont des actifs immatériels : elles ont une valeur d'usage et parfois une valeur d'échange, et sont exposées à des risques de perte, de fuite, d'obsolescence et de dépendance ; aucune règle comptable n'est à mobiliser |
| Coûts du SI | notions de cours | coûts directs (rattachés à un service), indirects (partagés entre services) et cachés (temps, ressaisies, interruptions, non suivis) ; le coût total de possession (TCO) les additionne sur la durée de vie ; la refacturation interne répartit les coûts selon l'usage réel des services |

### Travail à faire

« Orbanelle 2031 » veut ramener les invendus de 9 % à 5 % de la production et faire fonctionner 160 boulangeries sur un système d'information commun. Or les données du réseau sont dispersées entre des caisses, des fours, des tableurs et des prestataires, un même produit porte six libellés, les franchisés attendent leurs chiffres jusqu'au 15 du mois suivant, les données de la caisse commune ont quitté l'Union européenne, le patrimoine numérique n'est ni inventorié ni protégé, et la redevance informatique est contestée. Mme VERNOUILLAC vous demande d'organiser les données du réseau, d'en tirer une analyse des invendus utile aux franchisés, de sécuriser leur hébergement et le patrimoine numérique d'ORBANELLE, puis de piloter les coûts du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – L'architecture et la gouvernance des données du réseau (4 points)**

a) Après avoir défini l'entrepôt de données et le lac de données, comparez-les au regard des sources et des usages décrits dans l'annexe 2.1, puis recommandez, en la justifiant, une architecture orientée données pour le réseau. Aucun modèle de données ni aucune requête ne sont attendus.

b) Proposez la gouvernance des données correspondante : trois règles de qualité, chacune reliée à un constat de l'annexe 2.1 ; le cycle de vie des données des ventes, de leur création à leur suppression ; l'ébauche du dictionnaire des articles, avec cinq données au moins, chacune décrite par sa définition, son format ou ses valeurs, sa règle, sa source et son responsable.

**2.2 – Les invendus et l'outil décisionnel des franchisés (4 points)**

a) Tirez des tableaux de l'annexe 2.2 trois constats sur les invendus, puis appréciez l'affirmation de Mme MONTRIVEL. Aucun calcul statistique n'est attendu.

b) Décrivez la chaîne de traitement des données à mettre en place, de la collecte dans les caisses et les fournils jusqu'à la restitution aux franchisés, en précisant pour chaque étape son contenu et son responsable.

c) Recommandez le type d'outil décisionnel à fournir aux franchisés, en justifiant votre choix par leurs besoins, puis présentez deux limites de cet outil. Aucun produit du marché n'est à nommer.

**2.3 – L'hébergement des données et le patrimoine numérique (2,5 points)**

a) Après avoir défini la souveraineté numérique, analysez, à partir de l'annexe 2.3, les enjeux de l'hébergement en nuage des données du réseau, puis recommandez une solution argumentée pour les données de la caisse commune et pour les applications de la salle informatique du siège. Aucune analyse juridique n'est attendue.

b) Appréciez la valeur et les risques du patrimoine numérique d'ORBANELLE (recettes, données des clients, historique des ventes), puis proposez deux mesures pour le protéger. Aucune valorisation financière n'est demandée.

**2.4 – Les coûts du système d'information et la redevance informatique (2,5 points)**

a) Après avoir distingué les coûts directs, indirects et cachés, analysez, à partir de l'annexe 2.4, les coûts du système d'information du réseau, puis les limites de la redevance informatique actuelle.

b) Proposez un dispositif de pilotage des coûts du système d'information : trois leviers d'optimisation, chacun relié à un constat des annexes, et deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun montant de redevance n'est à fixer ; aucune analyse d'écarts, aucune règle comptable et aucun droit de la franchise ne sont attendus.
