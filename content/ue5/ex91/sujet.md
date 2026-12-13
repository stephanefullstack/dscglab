# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 91

**DOSSIER 1 – ORIENTER LE SYSTÈME D'INFORMATION ET SA GOUVERNANCE AU SERVICE DU PROJET COOPÉRATIF (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 31, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en septembre 2028. ORGELANDE est une société coopérative agricole créée en 1965 à Fontbrézeuil, un bourg d'une plaine céréalière du centre de la France. Elle appartient à ses 4 200 agriculteurs associés coopérateurs, qui élisent son conseil d'administration. Elle collecte, stocke et vend leurs céréales et leurs oléagineux, sur 62 sites de collecte équipés de silos ; elle leur fournit engrais, semences et produits de protection des plantes ; ses 45 techniciens-conseil les accompagnent dans la conduite de leurs cultures ; elle exploite enfin 18 magasins de libre-service agricole. Sur l'exercice clos le 30 juin 2028, elle a collecté 1,1 million de tonnes de grains, réalisé un chiffre d'affaires de 520 M€ et employé 650 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ORGELANDE 2032 », adopté par le conseil d'administration en février 2028, fixe quatre objectifs. Le premier est de mieux valoriser la récolte des adhérents par la qualité et par des filières contractualisées avec des meuniers et des malteurs, qui exigent la traçabilité de chaque lot. Le deuxième est d'accompagner les adhérents dans la réduction des intrants et l'agriculture de précision. Le troisième est de moderniser, de fiabiliser et de sécuriser le système d'information et les silos. Le quatrième est d'offrir un numérique utile à tous les adhérents, y compris les moins équipés, et sobre. Le système d'information comprend un progiciel de gestion intégré agricole installé en 2011, les logiciels de pesée et d'analyse des silos, les automatismes de ventilation et de séchage supervisés à distance, un extranet des adhérents, un outil de préconisation agronomique en ligne, les tablettes des salariés itinérants et de nombreux tableurs.

Vous êtes responsable de la transformation numérique d'ORGELANDE depuis mars 2028, rattaché(e) à la directrice générale, Mme Éléonore BRASSELIN ; le directeur des systèmes d'information est M. Thibault VERNAZOL et le président du conseil d'administration, agriculteur, est M. Gautier MORVILLAND. La directrice générale vous confie trois travaux : orienter le système d'information et sa gouvernance au service du projet coopératif (dossier 1) ; organiser, analyser et valoriser les données agronomiques et de collecte (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ORGELANDE et chiffres clés

ORGELANDE est une société coopérative agricole créée en 1965 à Fontbrézeuil, bourg d'une plaine céréalière du centre de la France, où se trouve son siège. Elle appartient à ses 4 200 associés coopérateurs, des exploitations de grandes cultures, dont une partie en polyculture-élevage : ils lui livrent leur récolte, lui achètent leurs approvisionnements et bénéficient de son conseil. L'exercice va du 1er juillet au 30 juin : l'exercice 2027-2028, clos le 30 juin 2028, est le dernier exercice clos.

**La coopérative en quelques chiffres (exercice 2027-2028)**

| Donnée | Valeur |
|---|---|
| Associés coopérateurs (adhérents) | 4 200 |
| Conseil d'administration | 18 agriculteurs, élus par les associés coopérateurs ; président : M. Gautier MORVILLAND, agriculteur |
| Sites de collecte équipés de silos | 62 |
| Magasins de libre-service agricole | 18 |
| Techniciens-conseil | 45 |
| Grains collectés | 1,1 million de tonnes |
| Chiffre d'affaires | 520 M€ |
| Salariés au 30 juin 2028 | 650 |

**Les activités et leur part du chiffre d'affaires**

| Activité | Contenu | Part du chiffre d'affaires |
|---|---|---|
| Collecte et vente des grains | réception, séchage et stockage de la récolte des adhérents dans les silos ; vente aux meuniers, aux malteurs, aux fabricants d'aliments du bétail et à l'exportation | 68 % |
| Approvisionnement des exploitations | engrais, semences, produits de protection des plantes, aliments du bétail | 27 % |
| Magasins et services | 18 magasins de libre-service agricole et services aux adhérents | 5 % |

**La collecte de 2027-2028 (1,1 million de tonnes)**

| Culture | Part du tonnage collecté |
|---|---|
| Blé tendre | 55 % |
| Orge de brasserie | 20 % |
| Maïs | 15 % |
| Colza | 10 % |

Le blé, l'orge et le colza sont récoltés et livrés aux silos pendant la moisson, de juillet à la mi-août ; le maïs, à l'automne.

**L'organisation (septembre 2028)**

| Fonction | Titulaire et périmètre |
|---|---|
| Direction générale | Mme Éléonore BRASSELIN, directrice générale ; elle réunit chaque mois le comité de direction, composé d'elle-même et des cinq directeurs ci-dessous |
| Direction de la collecte et des marchés | M. Hervé LANGERAC : sites de collecte et silos, ventes de grains, contrats de filière |
| Direction agronomique | Mme Solène VAUDRIMONT : 45 techniciens-conseil |
| Direction des approvisionnements | M. Fabien CORMASSE : achats et ventes d'intrants, 75 commerciaux |
| Direction des magasins | Mme Agnès PELTRIGNAC : 18 magasins |
| Direction administrative et financière | M. Bruno ESCARVILLE : comptabilité, comptes des adhérents ; la direction des systèmes d'information (DSI), dirigée par M. Thibault VERNAZOL, lui est rattachée |
| Transformation numérique | vous, depuis mars 2028, rattaché(e) à la directrice générale |

**L'effectif et le système d'information en chiffres**

| Donnée | Valeur |
|---|---|
| Salariés | 650, dont 120 itinérants (45 techniciens-conseil et 75 commerciaux), équipés de tablettes |
| Direction des systèmes d'information | 22 personnes, au siège |
| Dépenses du système d'information de l'exercice | environ 5,5 M€, soit environ 1 % du chiffre d'affaires |
| Extranet des adhérents « Mon ORGELANDE » | utilisé par 55 % des adhérents |

**Le système d'information en quelques lignes**

- **Progiciel de gestion intégré (PGI) agricole** de l'éditeur MOISSANDRE Logiciels, installé en 2011 dans la salle informatique du siège : collecte, approvisionnement, comptes des adhérents et comptabilité.
- **Logiciels de pesée et d'analyse** dans chaque site de collecte : ponts-bascules, analyseurs d'humidité et de protéines.
- **Automatismes de ventilation et de séchage** des silos, supervisés à distance par un prestataire spécialisé.
- **Extranet des adhérents « Mon ORGELANDE »** : apports, contrats, factures, préconisations.
- **Outil de préconisation agronomique en ligne**, acquis en 2026, sur abonnement.
- **Tablettes** des 120 itinérants et **nombreux tableurs**.

**Le plan « ORGELANDE 2032 » (février 2028)**

1. Mieux valoriser la récolte des adhérents par la qualité et par des filières contractualisées avec des meuniers et des malteurs, qui exigent la traçabilité de chaque lot.
2. Accompagner les adhérents dans la réduction des intrants et l'agriculture de précision.
3. Moderniser, fiabiliser et sécuriser le système d'information et les silos.
4. Offrir un numérique utile à tous les adhérents, y compris les moins équipés, et sobre.

### ANNEXE 1.2 – La veille et les signaux du terrain (note de Mme Éléonore BRASSELIN, directrice générale, enquête auprès des adhérents et témoignages, juin 2028)

**A. Note de la directrice générale**

Le 15 mai 2028, le conseil d'administration m'a demandé « ce que ces technologies changent pour la coopérative ». Je n'ai pas pu lui répondre de façon argumentée.

- **La veille aujourd'hui** : chacun s'informe de son côté, au hasard. Les directeurs visitent deux ou trois salons agricoles par an ; les revues agricoles reçues au siège circulent de bureau en bureau ; les fournisseurs de semences, d'engrais et de machines présentent leurs nouveautés aux techniciens-conseil lors de leurs visites. Personne n'en est chargé. Rien n'est enregistré, partagé ni archivé : les informations restent dans les carnets et les boîtes de courriel de chacun.
- **Premier signal, l'agriculture de précision** : des images satellitaires montrent l'état des cultures, zone par zone, dans chaque parcelle ; elles servent à établir des cartes de modulation des doses d'engrais, transmises aux machines équipées d'un guidage par satellite, qui épandent davantage là où la culture en a besoin et moins ailleurs. Notre outil de préconisation n'utilise pas d'images. La coopérative voisine CORVAMBRE vend depuis 2027 à ses adhérents un conseil fondé sur ces images, facturé à l'hectare. Selon un écho dans la presse agricole, une quarantaine de nos adhérents des secteurs limitrophes y ont souscrit.
- **Deuxième signal, les plateformes en ligne de vente d'intrants** : deux plateformes nationales vendent en ligne engrais, semences et produits de protection des plantes, avec des prix affichés et comparables et une livraison à la ferme. Un quart de nos adhérents y ont déjà acheté, contre un sur dix deux ans plus tôt. L'une d'elles annonce pour 2029 l'achat de céréales en ligne aux agriculteurs.
- **Troisième signal, les attentes des jeunes adhérents** : ils veulent suivre leurs apports le soir même de la livraison, signer leurs contrats en ligne et recevoir un conseil personnalisé sur leur téléphone.

**B. Enquête auprès de 400 adhérents (printemps 2028)**

| Part des adhérents qui… | Moins de 40 ans | 40 à 60 ans | Plus de 60 ans | Ensemble |
|---|---|---|---|---|
| Répartition des 4 200 adhérents | 20 % | 45 % | 35 % | 100 % |
| … utilisent l'extranet « Mon ORGELANDE » | 80 % | 60 % | 35 % | 55 % |
| … ont acheté au moins une fois des intrants sur une plateforme en ligne en 2027-2028 | 50 % | 25 % | 10 % | 25 % |
| … utilisent des cartes de modulation des doses d'engrais | 20 % | 10 % | 5 % | 10 % |
| … attendent davantage de services numériques de la coopérative | 90 % | 65 % | 35 % | 60 % |

En 2025-2026, 10 % des adhérents avaient acheté des intrants sur une plateforme en ligne.

**C. Témoignages**

- **M. Gautier MORVILLAND, président du conseil d'administration** : « Nos adhérents sont à la fois les propriétaires, les fournisseurs et les clients de la coopérative. Si une plateforme leur vend les engrais et si une autre coopérative leur vend le conseil, que restera-t-il de ce qui nous lie ? »
- **Mme Clémence AUBRIGNAC, adhérente installée en 2025** : « Je module déjà ma fertilisation avec des cartes que j'achète à un prestataire. J'aimerais que mon technicien s'en serve pour son conseil, et voir mes apports sur mon téléphone le soir de la livraison. »
- **M. Julien TREVEZAN, technicien-conseil du secteur nord** : « Les vendeurs de machines parlent de précision à mes adhérents avant moi. Je découvre les nouveautés au salon, une fois par an. »
- **Mme Solène VAUDRIMONT, directrice agronomique** : « Si nos conseils font baisser les doses d'engrais, nos ventes d'engrais baisseront aussi. Il faudra bien que le conseil se paie. »
- **M. Thibault VERNAZOL, directeur des systèmes d'information** : « Je n'ai ni le temps ni la mission de suivre les nouveautés : la DSI fait tourner l'existant. »

### ANNEXE 1.3 – La DSI et les directions (extraits du compte rendu du comité de direction du 12 juin 2028, note du directeur des systèmes d'information et témoignages, juin 2028)

**A. Extraits du compte rendu du comité de direction du 12 juin 2028**

Présents : Mme BRASSELIN, M. LANGERAC, Mme VAUDRIMONT, M. CORMASSE, Mme PELTRIGNAC, M. ESCARVILLE et vous-même, invité(e). Le directeur des systèmes d'information n'est pas membre du comité de direction ; il n'a pas été invité.

- **Dépenses du système d'information** : M. ESCARVILLE présente les dépenses de l'exercice, environ 5,5 M€. Mme BRASSELIN : « La DSI nous coûte 5,5 M€ par an et je ne sais pas ce qu'elle rapporte. » Elle demande une baisse de 10 % de ces dépenses pour l'exercice 2028-2029.
- **Outil de préconisation** : Mme VAUDRIMONT annonce le renouvellement de l'abonnement de l'outil de préconisation en ligne, acheté en 2026 par la direction agronomique sans consulter la DSI, pour 60 k€ par an, payés sur le budget de sa direction. Chaque printemps, les 45 techniciens-conseil y ressaisissent les parcelles et les cultures de leurs adhérents, relevées dans le PGI. Les préconisations sont envoyées aux adhérents en document joint à un courriel : elles n'apparaissent pas dans la rubrique « préconisations » de l'extranet, qui reste vide. L'outil n'a d'interface ni avec le PGI ni avec l'extranet. Le renouvellement est approuvé.
- **Moisson 2028** : M. LANGERAC rappelle que les deux nouveaux contrats de filière signés avec un malteur demandaient un nouveau code d'article et une nouvelle analyse dans le PGI. Demandés à la DSI en mai, ils ne seront prêts qu'à la fin d'août, après la moisson. « À chaque moisson, c'est la même chose. »
- **Relevé de décisions** : « Le directeur des systèmes d'information sera informé des décisions qui le concernent. »

**B. Note de M. Thibault VERNAZOL, directeur des systèmes d'information**

- **Les demandes** : la DSI a reçu environ 300 demandes d'évolution en 2027-2028. Environ 120 d'entre elles ont été adressées directement, par téléphone ou par courriel, à l'un des six développeurs, sans passer par moi. Il n'existe ni liste commune des demandes ni arbitrage des priorités : chaque développeur sert d'abord la direction qui l'appelle le plus.
- **La charge** : environ 70 % du temps de la DSI est consacré à l'exploitation et à la maintenance de l'existant. Pendant la moisson, toutes les directions demandent tout en même temps, alors que la DSI doit d'abord faire fonctionner les silos et la collecte.
- **La place de la DSI** : je suis rattaché au directeur administratif et financier et je ne siège pas au comité de direction. J'apprends les projets des directions quand les logiciels sont déjà achetés ; j'ai appris l'existence de l'outil de préconisation quand son éditeur nous a demandé un export des données du PGI.

**C. Témoignages**

- **Mme Solène VAUDRIMONT, directrice agronomique** : « La DSI nous aurait demandé un cahier des charges et un an de délai. L'outil était prêt en trois semaines, et les techniciens l'apprécient. »
- **M. Hervé LANGERAC, directeur de la collecte et des marchés** : « Pendant la moisson, chaque jour perdu peut faire déclasser un lot. La DSI est là pour nous servir : qu'elle s'organise. »
- **M. Bruno ESCARVILLE, directeur administratif et financier** : « J'arbitre les dépenses du système d'information sur leur coût. Je ne sais pas lesquelles servent “ORGELANDE 2032”. »
- **Un développeur de la DSI** : « Je reçois des demandes des silos, de la comptabilité, des magasins. Je fais au plus pressé, c'est-à-dire pour celui qui insiste le plus. »
- **M. Thibault VERNAZOL** : « On ne nous appelle que quand quelque chose ne marche pas. Personne ne nous demande ce que le numérique pourrait apporter à la coopérative. »

### ANNEXE 1.4 – Le processus de collecte (description établie par M. Hervé LANGERAC et Mme Carole MESNARDIÈRE, responsable du silo de la vallée, et constats de la campagne 2027-2028, juillet 2028)

**A. Les étapes du processus, de l'arrivée de la benne au paiement de l'adhérent**

| N° | Étape | Acteur | Support ou outil | Constats |
|---|---|---|---|---|
| 1 | Arrivée de la benne et réception | chauffeur (adhérent ou salarié de l'exploitation), agent de silo | bon d'apport papier en trois exemplaires, rempli à la main par l'agent (numéro d'adhérent, culture, variété déclarée, parcelle d'origine) et signé par le chauffeur | aux heures de pointe, numéro d'adhérent ou parcelle d'origine parfois omis ou mal lus |
| 2 | Pesée au pont-bascule | agent de silo | logiciel de pesée du site | poids imprimé sur un ticket, puis recopié à la main sur le bon |
| 3 | Prélèvement d'un échantillon | agent de silo | sonde de prélèvement | — |
| 4 | Analyse de l'humidité, des protéines (blé) et des impuretés | agent de silo | analyseur et logiciel d'analyse du site | résultats enregistrés sur le poste du site, copiés sur une clé USB et apportés au siège deux fois par semaine pendant la moisson |
| 5 | Affectation à une cellule du silo | agent de silo | décision selon la culture et les résultats d'analyse, notée sur le bon et sur un tableau blanc | — |
| 6 | Allotissement : regroupement des cellules en lots homogènes destinés à la vente | responsable de silo | un tableur par site (62 tableurs, chacun présenté à sa façon) | personne au siège ne voit l'état des cellules et des lots sans téléphoner au site |
| 7 | Rattachement des lots aux contrats de filière | service de la collecte, au siège | contrats en traitement de texte, tableurs des sites | contrôle à la main du respect des exigences de chaque contrat (variété, taux de protéines) ; des non-conformités ne sont découvertes qu'au chargement |
| 8 | Enregistrement dans le PGI | huit agents du siège | bons papier reçus chaque semaine par le courrier interne, clés USB | poids, analyses et affectations ressaisis dans le PGI |
| 9 | Paiement de l'adhérent | service des comptes des adhérents | PGI ; relevés d'apports publiés sur l'extranet | le PGI calcule les sommes dues selon les règles fixées par le conseil d'administration ; l'adhérent ne voit ses apports sur l'extranet qu'après leur enregistrement dans le PGI |

**B. Chiffres et constats de la campagne 2027-2028**

- Environ 45 000 apports, dont 80 % entre le début de juillet et la mi-août.
- Délai moyen entre un apport et son enregistrement complet dans le PGI pendant la moisson : trois semaines.
- Environ 2 % des apports, soit environ 900, ont été rectifiés après paiement (poids, analyse ou adhérent erronés), souvent à la suite d'une réclamation de l'adhérent.
- Retrouver la composition d'un lot (apports, adhérents, parcelles d'origine, analyses) demande environ deux jours de recherche dans les bons et les tableurs. Les meuniers et les malteurs exigent l'origine de chaque lot livré sous 24 heures ; l'un des malteurs annonce qu'à partir de la campagne 2029 il réservera ses contrats aux fournisseurs capables de la fournir.
- Les contrats de filière ont porté sur 30 % de la collecte de blé et d'orge en 2027-2028 ; « ORGELANDE 2032 » vise 50 %.

**C. Témoignage de Mme Carole MESNARDIÈRE, responsable du silo de la vallée**

« En moisson, nous recevons jusqu'à 100 bennes par jour. Nous écrivons, nous pesons, nous recopions. Le soir, je mets à jour mon tableur des lots. Quand le siège veut savoir si j'ai assez de blé riche en protéines pour un contrat, il m'appelle. »

### ANNEXE 1.5 – Le contrat de maintenance du PGI (extraits du contrat avec MOISSANDRE Logiciels et note de M. Thibault VERNAZOL, directeur des systèmes d'information, août 2028)

**A. Extraits du contrat de maintenance du PGI**

| Clause | Contenu |
|---|---|
| Objet | maintenance corrective et évolutive du PGI, assistance téléphonique, mises à jour de version |
| Durée | du 1er juillet 2024 au 30 juin 2029 ; renouvellement par tacite reconduction pour trois ans, sauf dénonciation par l'une des parties au moins six mois avant l'échéance |
| Prix | redevance annuelle de 400 k€ ; les développements spécifiques et le paramétrage sont facturés en plus, sur devis |
| Niveaux de service | assistance du lundi au vendredi, de 9 h à 17 h ; prise en compte d'une anomalie bloquante dans les quatre heures ouvrées ; aucun délai de correction ; aucune pénalité |
| Développements et documentation | développements spécifiques et paramétrage réalisés par l'éditeur ; la documentation du paramétrage n'est pas remise à ORGELANDE |
| Fin du contrat | aucune disposition sur la restitution des données ni sur l'assistance au passage à une autre solution |

**B. Note du directeur des systèmes d'information**

- **La hausse annoncée** : par lettre du 1er juillet 2028, MOISSANDRE Logiciels annonce qu'au renouvellement la redevance annuelle passera de 400 k€ à 460 k€, soit une hausse de 15 %, « compte tenu des développements réalisés ».
- **Les niveaux de service pendant la moisson 2028** : les silos travaillent sept jours sur sept, de 6 h à 22 h. Le samedi 8 juillet, l'enregistrement des tickets de pesée s'est bloqué au siège ; l'éditeur a pris l'incident en compte le lundi et l'a résolu le mardi. Le 24 juillet, une anomalie a faussé les relevés d'apports publiés sur l'extranet ; elle a été corrigée en neuf jours ouvrés.
- **La version** : la version 7 du PGI est installée ; MOISSANDRE Logiciels cessera son support standard le 31 décembre 2029. Le passage à la version 9 serait un projet de migration facturé à part.
- **La dépendance** : l'éditeur a réalisé 120 développements spécifiques depuis 2011 ; seuls deux de ses consultants maîtrisent notre paramétrage, que la DSI ne sait pas modifier.
- **Les évolutions demandées depuis 2026, sans réponse** : la traçabilité par lot (un module « lots » est annoncé, en option payante) et des interfaces avec les logiciels de pesée et d'analyse, l'outil de préconisation et l'extranet ; l'éditeur facture chaque interface au cas par cas.
- **Les autres éditeurs** : en 2028, OSTRALINE et BLÉVIANCE Systèmes ont présenté au salon des progiciels agricoles accessibles en ligne par abonnement, avec un module de traçabilité par lot et des interfaces publiées. Aucun n'a été consulté. Changer de PGI demanderait, selon moi, 18 à 24 mois.
- **Les positions internes** : M. ESCARVILLE propose de laisser le contrat se renouveler, « pour ne pas prendre de risque ». Mme BRASSELIN : « Je veux un contrat qui nous serve, pas un contrat qui nous tienne. »

### ANNEXE 1.6 – Les savoirs des techniciens-conseil (note de Mme Solène VAUDRIMONT, directrice agronomique, et témoignages, juin 2028)

**A. Note de la directrice agronomique**

- **L'organisation** : les 45 techniciens-conseil, répartis en six secteurs, suivent chacun environ 90 adhérents : visites aux champs, tours de plaine, réunions techniques et réponses aux questions par téléphone.
- **Les fiches techniques** : environ 350 fiches (variétés, fertilisation, désherbage, maladies et ravageurs, dates de semis), rédigées en traitement de texte et rangées sur un disque partagé du siège. Elles ne sont consultables que depuis les postes du siège, pas depuis les tablettes au champ. Environ 40 % n'ont pas été revues depuis plus de trois ans, et plusieurs fiches existent en deux ou trois versions.
- **Les essais en plein champ** : environ 120 essais par an (comparaison de variétés, doses d'azote). Leurs résultats sont saisis dans des tableurs personnels ; leur synthèse est faite à la main pour la réunion technique d'hiver. Les résultats de cinq ans d'essais d'un technicien parti en 2024 sont introuvables.
- **Les échanges entre techniciens** : un groupe de discussion sur une messagerie grand public, installée sur les téléphones personnels, sert à partager des photos de parcelles et de maladies, souvent avec le nom de l'adhérent. Les réponses utiles se perdent dans le fil des messages.
- **Les départs** : 12 techniciens partiront à la retraite d'ici 2032, dont 5 d'ici 2030 ; ils connaissent les sols de leur secteur et l'histoire des exploitations.
- **Les questions des adhérents** : environ 6 000 questions par an, dont 60 % portent sur une vingtaine de sujets récurrents (dates de semis, doses d'engrais, seuils d'intervention, résultats des essais).
- **Les outils en place** : les tablettes des itinérants portent le module mobile du PGI (fiches des adhérents, parcelles déclarées, contrats, commandes), qui fonctionne hors connexion et se synchronise au retour du réseau ; l'extranet « Mon ORGELANDE » comporte une rubrique « préconisations », vide ; le PGI tient les adhérents, leurs parcelles et leurs contrats.
- **Le réseau** : environ 30 % des visites aux champs se font dans des zones mal couvertes par le réseau mobile.

**B. Témoignages**

- **M. Lucien GRASSOLAY, technicien-conseil du secteur du plateau, qui partira à la retraite en 2029** : « Ce que je sais des sols du plateau, je ne l'ai écrit nulle part. On me le demande quand un collègue a un problème. »
- **Mme Aurélie BASCOURT, technicienne-conseil recrutée en 2027** : « Au champ, je n'ai pas les fiches. J'appelle un collègue ou je fouille la messagerie, sans savoir si la réponse est encore valable. »
- **Un adhérent du secteur sud** : « Je pose chaque printemps la même question sur la date de semis. J'aimerais trouver la réponse moi-même, le dimanche soir, sur “Mon ORGELANDE”. »

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Veille technologique | notion de cours | surveillance active et prospective des technologies et de leurs effets sur le modèle économique de l'organisation ; une veille passive, qui attend que l'information arrive, ne suffit pas |
| Effets du système d'information sur la chaîne de valeur | notion de cours | pour chaque activité, le système d'information peut automatiser (gain de productivité), informer (pilotage) ou transformer (nouveau service, nouveau modèle) |
| Relations entre la DSI, la direction générale et les métiers | notion de cours | la DSI peut être tenue pour un fournisseur (relation de client à fournisseur, centre de coûts) ou pour un partenaire (construction commune des projets, correspondants dans les métiers) ; son rattachement à la direction générale et sa présence dans les instances de décision pèsent sur sa place dans la stratégie |
| Informatique parallèle | notion de cours | applications ou services en ligne souscrits par les métiers sans la DSI, hors des contrats et des règles de l'organisation |
| Comitologie du système d'information | notion de cours | instances qui orientent et arbitrent : comité stratégique du système d'information (direction générale, directions métiers, DSI), comité d'arbitrage des demandes et des projets, comités de pilotage |
| Processus métier et urbanisation | notions de cours | un processus est un enchaînement d'activités qui produit un résultat pour un client ; l'urbanisation organise le système d'information en blocs reliés par des échanges maîtrisés : une donnée de référence a un seul propriétaire, elle est saisie une seule fois, les échanges passent par des interfaces plutôt que par des ressaisies |
| Progiciel de gestion intégré | notion de cours | progiciel à base de données unique couvrant les processus de gestion ; il apporte la cohérence des données mais crée une dépendance envers son éditeur |
| Contrats informatiques et négociation | notions de cours | clauses à négocier : périmètre, niveaux de service mesurables et pénalités, durée, prix et leur évolution, réversibilité (restitution des données dans un format exploitable, assistance au changement de prestataire) ; principal risque de la relation : la dépendance envers le prestataire |
| Gestion des connaissances | notions de cours | connaissances tacites (savoir-faire des personnes) et explicites (formalisées) ; un dispositif de gestion des connaissances combine outils, processus et culture du partage ; outils : gestion électronique des documents, base de connaissances, wiki, forums, intranet, intégrés au travail quotidien |

### Travail à faire

Le conseil d'administration veut savoir ce que les nouvelles technologies changent pour la coopérative, mais personne n'organise la veille. La DSI, rattachée au directeur administratif et financier, est absente des décisions, et les directions contournent ses procédures. Le processus de collecte repose sur le papier et les ressaisies, alors que les meuniers et les malteurs exigent la traçabilité de chaque lot. Le contrat de maintenance du PGI arrive à échéance et les savoirs des techniciens-conseil restent dispersés. Mme BRASSELIN vous demande d'orienter le système d'information et sa gouvernance au service du projet coopératif. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – La veille technologique et l'impact des technologies sur le modèle de la coopérative (4 points)**

a) Après avoir défini la veille technologique, proposez, à partir de l'annexe 1.2, un dispositif de veille technologique pour ORGELANDE : les étapes de son cycle, ses sources et ses outils, ses acteurs et leurs rôles, et la diffusion de ses résultats jusqu'aux décisions.

b) Analysez l'impact de deux technologies repérées dans l'annexe 1.2, l'agriculture de précision et les plateformes en ligne de vente d'intrants, sur le modèle économique de la coopérative : pour chacune, ses effets sur les activités, sur les revenus et sur la relation avec l'adhérent, puis une orientation pour ORGELANDE. Aucune analyse stratégique générale et aucun chiffrage ne sont demandés.

**1.2 – Les relations entre la DSI, la direction générale et les directions métiers (3 points)**

Après avoir présenté les enjeux des relations entre une DSI, la direction générale et les directions métiers, analysez, à partir de l'annexe 1.3, trois tensions entre la DSI, la direction générale et les directions métiers d'ORGELANDE, dont celle que révèle l'achat de l'outil de préconisation, puis proposez trois mesures pour les apaiser. La gestion des compétences n'est pas à traiter.

**1.3 – Le processus de collecte et le rôle de l'architecture du système d'information (2,5 points)**

Après avoir défini un processus métier, analysez, à partir de l'annexe 1.4, trois dysfonctionnements du processus de collecte, de l'arrivée de la benne au paiement de l'adhérent, puis montrez le rôle que l'architecture du système d'information peut jouer dans sa rationalisation. Aucune modélisation, aucun schéma technique et aucun calcul ne sont demandés.

**1.4 – La négociation du renouvellement du contrat de maintenance du PGI (1,5 point)**

Présentez, à partir de l'annexe 1.5, la démarche de négociation du renouvellement du contrat de maintenance du PGI avec MOISSANDRE Logiciels : sa préparation, les objectifs et les marges de négociation sur trois points du contrat, et deux risques de cette négociation, avec la parade à chacun. Aucune analyse juridique n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Les outils de gestion des connaissances des techniciens-conseil (2 points)**

Après avoir rappelé ce qui distingue la gestion des connaissances d'un simple outil documentaire, proposez, à partir de l'annexe 1.6, l'intégration de trois outils de gestion des connaissances des techniciens-conseil dans l'environnement du système d'information d'ORGELANDE (tablettes, extranet, PGI), en tenant compte du travail hors connexion. Aucun produit du marché n'est à nommer ; la gestion des compétences n'est pas à traiter.
