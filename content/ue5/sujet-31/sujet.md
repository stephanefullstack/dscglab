# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 31

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ORIENTER LE SYSTÈME D'INFORMATION ET SA GOUVERNANCE AU SERVICE DU PROJET COOPÉRATIF | 13 points | 59 min |
| DOSSIER 2 | ORGANISER, ANALYSER ET VALORISER LES DONNÉES AGRONOMIQUES ET DE COLLECTE | 13 points | 58 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 18 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation d'ORGELANDE et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | La veille et les signaux du terrain (note de Mme Éléonore BRASSELIN, directrice générale, enquête auprès des adhérents et témoignages, juin 2028) |
|  | Annexe 1.3 | La DSI et les directions (extraits du compte rendu du comité de direction du 12 juin 2028, note du directeur des systèmes d'information et témoignages, juin 2028) |
|  | Annexe 1.4 | Le processus de collecte (description établie par M. Hervé LANGERAC et Mme Carole MESNARDIÈRE, responsable du silo de la vallée, et constats de la campagne 2027-2028, juillet 2028) |
|  | Annexe 1.5 | Le contrat de maintenance du PGI (extraits du contrat avec MOISSANDRE Logiciels et note de M. Thibault VERNAZOL, directeur des systèmes d'information, août 2028) |
|  | Annexe 1.6 | Les savoirs des techniciens-conseil (note de Mme Solène VAUDRIMONT, directrice agronomique, et témoignages, juin 2028) |
|  | Annexe 1.7 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les données des exploitations, des parcelles et des lots (note de Mme Nadège ROUVERAIN, responsable des données à la DSI, et extraits de fichiers, juillet 2028) |
|  | Annexe 2.2 | La qualité des blés et le suivi technique (note de M. Hervé LANGERAC, directeur de la collecte et des marchés, et tableaux du service de la collecte, fin août 2028) |
|  | Annexe 2.3 | L'hébergement des données agronomiques (note de M. Thibault VERNAZOL, directeur des systèmes d'information, extraits de la proposition de GRANOVELT et témoignages, juin 2028) |
|  | Annexe 2.4 | Le projet « Parcelles connectées » (extraits de la proposition de SOLVINAR et note de M. Bruno ESCARVILLE, directeur administratif et financier, juillet 2028) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'extranet « Mon ORGELANDE » (demande du conseil d'administration et note de Mme Sabine TRAVENEL, responsable de l'audit interne, juillet 2028) |
|  | Annexe 3.2 | Les silos, leurs automatismes et les itinérants (note de M. Hervé LANGERAC, directeur de la collecte et des marchés, et de M. Loïc SARVENTIN, responsable de la sécurité du système d'information, août 2028) |
|  | Annexe 3.3 | Les comptes des adhérents et les tableaux de marge (note de M. Bruno ESCARVILLE, directeur administratif et financier, août 2028) |
|  | Annexe 3.4 | La sécurité du système d'information (note de M. Loïc SARVENTIN, responsable de la sécurité du système d'information, et échelle d'évaluation des risques, août 2028) |
|  | Annexe 3.5 | Un numérique responsable pour les adhérents (note de Mme Coralie FRESNAVAL, responsable de la responsabilité sociétale, et demande de la commission « adhérents » du conseil d'administration, juillet 2028) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ORIENTER LE SYSTÈME D'INFORMATION ET SA GOUVERNANCE AU SERVICE DU PROJET COOPÉRATIF (13 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES AGRONOMIQUES ET DE COLLECTE (13 points)

### ANNEXE 2.1 – Les données des exploitations, des parcelles et des lots (note de Mme Nadège ROUVERAIN, responsable des données à la DSI, et extraits de fichiers, juillet 2028)

**A. Note de la responsable des données**

- **Les sources** : les exploitations des adhérents, leurs parcelles, leurs apports et les lots vendus sont enregistrés dans le PGI ; les techniciens-conseil créent de leur côté les parcelles et les cultures de leurs adhérents dans l'outil de préconisation ; les adhérents qui utilisent l'extranet « Mon ORGELANDE » y décrivent eux-mêmes leur plan de cultures (parcelles, cultures et variétés semées). Aucune de ces trois sources n'est reliée aux deux autres.
- **Les exploitations** : le PGI compte 4 650 fiches d'exploitation actives pour les 4 200 adhérents actuels. Quand une exploitation est une société de plusieurs associés, il existe souvent une fiche pour la société et une fiche pour chaque associé, créées à des dates différentes par des services différents ; les apports et les contrats sont répartis entre ces fiches. S'y ajoutent environ 600 fiches d'adhérents sortis de la coopérative depuis plus de cinq ans (retraite, cessation d'activité, transmission) : elles n'ont jamais été clôturées et portent encore les nom, adresse, téléphone et coordonnées bancaires de ces anciens adhérents.
- **Les parcelles** : environ 35 000 parcelles, pour environ 170 000 ha. Une même parcelle porte un identifiant différent dans chaque outil (extrait B) : on ne peut ni rapprocher les préconisations des apports, ni comparer les surfaces d'un adhérent d'un outil à l'autre. Environ 3 % des parcelles du PGI n'ont pas de surface ou ont une surface nulle ; pour certains adhérents, la somme des surfaces décrites dans l'extranet dépasse de beaucoup la surface de l'exploitation connue du PGI.
- **Les cultures et les variétés** : leurs noms sont saisis librement, sans liste de valeurs. Le blé tendre apparaît sous 14 graphies différentes dans le PGI ; les 12 variétés de blé tendre collectées en 2027-2028 y figurent sous une quarantaine de graphies.
- **Les lots** : les lots sont constitués dans les silos, puis enregistrés dans le PGI au moment de leur vente, avec leur culture, leur tonnage et leurs analyses moyennes, mais sans lien avec les apports qui les composent. Aucun des quelque 1 200 lots de blé et d'orge vendus en 2027-2028 n'est relié dans le PGI aux apports, aux adhérents et aux parcelles dont il provient.
- **La conservation** : rien n'est jamais supprimé, ni dans le PGI depuis 2011, ni dans l'outil de préconisation, ni dans l'extranet.
- **Les responsabilités** : personne ne répond de ces données. La DSI estime que leur contenu relève des directions ; les directions estiment que « c'est l'informatique ». Chacun corrige dans son outil ce qui le gêne, les techniciens dans l'outil de préconisation, le service des comptes des adhérents dans le PGI, sans prévenir les autres.
- **Les clients** : les meuniers et les malteurs des contrats de filière demandent, pour chaque lot livré, la liste des apports qui le composent, avec l'adhérent, la parcelle, la variété et les analyses de chaque apport.

**B. Une même parcelle dans les trois outils (extraits, juillet 2028)**

| Donnée | PGI | Outil de préconisation | Extranet « Mon ORGELANDE » |
|---|---|---|---|
| Exploitation | fiche 01842 « EARL DES TROIS NOYERS » et fiche 03317 « M. Damien BARDELIN », associé de l'EARL, à la même adresse | « Bardelin D. » | compte de M. Damien BARDELIN |
| Identifiant de la parcelle | 01842-07 | « Grand champ » | P7 |
| Surface | 12,40 ha | 12,4 ha | 124 ha |
| Culture semée pour 2028 | Blé tendre | BLE | blé t. |
| Variété semée pour 2028 | GALVÉRINE | Galverine | galverine 2 |
| Dernière mise à jour | 2019 | mars 2028 | octobre 2027 |

**C. Lots vendus enregistrés dans le PGI (extrait de la campagne 2027-2028)**

| Lot | Culture | Tonnage | Protéines (moyenne du lot) | Contrat | Apports d'origine |
|---|---|---:|---:|---|---|
| 28-V-114 | Blé tendre | 600 t | 11,8 % | contrat meunier M-07 | non renseigné |
| 28-N-031 | BLE | 450 t | 11,2 % | contrat meunier M-07 | non renseigné |
| 28-P-009 | Orge brasserie | 800 t | — | contrat malteur B-02 | non renseigné |
| 28-V-115 | blé tendre | | 12,1 % | — | non renseigné |

**D. Règles de conservation fixées par le comité de direction en juin 2028**

Ce sont des règles internes à ORGELANDE, et non des durées imposées par un texte.

| Données | Durée de conservation | Au terme de la durée |
|---|---|---|
| Composition de chaque lot vendu sous contrat de filière (apports, adhérents, parcelles, variétés, analyses) | cinq ans après la livraison du lot, durée demandée par les contrats de filière | suppression |
| Fiche, parcelles et apports d'un adhérent sorti de la coopérative | cinq ans après sa sortie | suppression des données qui permettent de l'identifier ; seuls des chiffres agrégés par secteur et par culture sont gardés |

### ANNEXE 2.2 – La qualité des blés et le suivi technique (note de M. Hervé LANGERAC, directeur de la collecte et des marchés, et tableaux du service de la collecte, fin août 2028)

**A. Note du directeur de la collecte et des marchés**

- **Le seuil** : les contrats meuniers n'acceptent que le blé dont la teneur en protéines atteint au moins 11,5 % ; le blé qui n'atteint pas ce seuil est vendu à d'autres débouchés, moins bien valorisés.
- **Le suivi parcellaire** : un tiers des adhérents producteurs de blé ont souscrit le « suivi parcellaire » de la coopérative : cinq visites de leur technicien-conseil par campagne et un plan de fertilisation azotée de chaque parcelle de blé, ajusté au printemps. Ils livrent la moitié du blé collecté ; leurs surfaces de blé sont en moyenne deux fois plus grandes que celles des autres adhérents (60 ha contre 30 ha). Les autres adhérents reçoivent le bulletin technique de la coopérative et peuvent appeler leur technicien.
- **Les variétés** : les variétés de blé sont classées en deux groupes, les variétés « qualité », plus riches en protéines, et les variétés « rendement », plus productives mais moins riches en protéines. Le choix de la variété appartient à l'adhérent ; les adhérents suivis en parlent avec leur technicien avant les semis.
- **La récolte 2027** : printemps très pluvieux et moisson retardée, dans tous les secteurs.
- **Le débat** : au comité de direction de septembre 2027, j'ai attribué la qualité décevante des blés de la récolte 2027 à un conseil insuffisant sur la fertilisation azotée. Mme Solène VAUDRIMONT, directrice agronomique, m'a répondu : « Le conseil n'y est pour rien, c'est la météo. » Le débat n'a pas été tranché.
- **La restitution actuelle** : chaque année en décembre, le service de la collecte extrait du PGI les analyses des apports, les retraite dans des tableurs pendant trois semaines et en tire un rapport de 40 pages, envoyé par courriel aux techniciens-conseil et au conseil d'administration. Les adhérents ne reçoivent que les analyses de leurs propres apports, sur leurs relevés. Les tableurs ne savent pas rapprocher les apports des parcelles, et la part de blé « au seuil » du rapport diffère parfois de celle du service commercial, qui ne retient pas les mêmes apports.
- **Les attentes** :
  - un technicien-conseil du secteur du plateau : « Au printemps, avant le dernier apport d'azote, je voudrais voir sur ma tablette, au champ comme chez l'adhérent, les résultats des récoltes passées de chacun de mes adhérents, par parcelle et par variété. » ;
  - un adhérent du secteur ouest : « Je voudrais comparer mes résultats à ceux de mon secteur sur “Mon ORGELANDE”, sans attendre décembre. » ;
  - M. Gautier MORVILLAND, président du conseil d'administration : « Quarante pages une fois par an, personne ne les lit. Je veux savoir sur une page, après chaque moisson, si la qualité de nos blés progresse et pourquoi. »

**B. Tableau 1 – Part du blé collecté qui atteint le seuil de protéines des contrats meuniers, par récolte**

| Adhérents | Récolte 2026 | Récolte 2027 | Récolte 2028 |
|---|---:|---:|---:|
| avec suivi parcellaire | 72 % | 52 % | 68 % |
| sans suivi parcellaire | 52 % | 30 % | 48 % |
| **Ensemble** | **62 %** | **41 %** | **58 %** |

**C. Tableau 2 – Part du blé qui atteint le seuil, par secteur (récolte 2028)**

| Secteur | Part du blé du secteur livrée par des adhérents suivis | Avec suivi parcellaire | Sans suivi parcellaire | Ensemble du secteur |
|---|---:|---:|---:|---:|
| Nord | 60 % | 72 % | 52 % | 64 % |
| Sud | 50 % | 70 % | 50 % | 60 % |
| Est | 50 % | 68 % | 48 % | 58 % |
| Ouest | 40 % | 70 % | 50 % | 58 % |
| Vallée (sols profonds) | 50 % | 74 % | 54 % | 64 % |
| Plateau (sols superficiels) | 50 % | 56 % | 36 % | 46 % |

Les six secteurs livrent des tonnages de blé voisins.

**D. Tableau 3 – Part du blé qui atteint le seuil, par groupe de variétés (récolte 2028)**

| Groupe de variétés | Part du blé livré : avec suivi | Part du blé livré : sans suivi | Au seuil : avec suivi | Au seuil : sans suivi |
|---|---:|---:|---:|---:|
| Variétés « qualité » | 60 % | 25 % | 80 % | 70 % |
| Variétés « rendement » | 40 % | 75 % | 50 % | 40 % |
| **Ensemble** | **100 %** | **100 %** | **68 %** | **48 %** |

### ANNEXE 2.3 – L'hébergement des données agronomiques (note de M. Thibault VERNAZOL, directeur des systèmes d'information, extraits de la proposition de GRANOVELT et témoignages, juin 2028)

**A. Note du directeur des systèmes d'information**

- **Les données** : depuis 2026, la coopérative reçoit des données agronomiques d'un genre nouveau, qui s'ajoutent aux données du PGI : les images satellitaires de toutes les parcelles des adhérents, renouvelées tous les cinq jours en saison, dont une partie est inutilisable à cause des nuages ; les cartes de modulation des doses d'engrais, transmises aux machines des adhérents ; les données de rendement remontées par les moissonneuses de certains adhérents ; demain, les mesures des stations météo et des capteurs d'humidité des sols du projet « Parcelles connectées », envoyées toutes les quinze minutes.
- **Les volumes** : environ 5 téraoctets (To) en 2026, 20 To en 2028, 60 To prévus en 2030. Les images forment l'essentiel du volume ; les mesures des capteurs, l'essentiel du nombre d'enregistrements. Une partie de ces données doit être traitée en quelques heures : une carte de modulation ne sert que pendant la période d'épandage, une alerte de risque de maladie ne vaut que quelques jours.
- **La salle informatique du siège**, qui héberge le PGI depuis 2011, est saturée : il n'y a plus de place pour de nouveaux équipements, et la climatisation comme l'alimentation électrique sont à leur maximum. La DSI ne compte personne qui sache exploiter de tels volumes.
- **Les trois solutions envisagées** :

| Solution | Description | Coût annoncé |
|---|---|---|
| 1. Plateforme agricole GRANOVELT | plateforme en ligne d'un groupe agro-industriel dont le siège est situé hors de l'Union européenne et qui vend aussi des semences et des produits de protection des plantes ; hébergement des données et outils d'analyse prêts à l'emploi (cartes, alertes, comparaisons entre exploitations) | aucun frais pendant cinq ans, en échange de l'usage des données (extrait B) |
| 2. Hébergeur en nuage OSMAREL | hébergeur européen, dont le siège et les centres de données sont situés dans l'Union européenne ; il annonce une offre « conforme à SecNumCloud » ; stockage et puissance de calcul à la demande, sur lesquels ORGELANDE installerait les outils d'analyse de son choix | environ 100 k€ par an pour 20 To, en proportion du volume stocké |
| 3. Extension de la salle informatique du siège | nouveaux équipements, climatisation et alimentation électrique renforcées | environ 800 k€ d'investissement, pour une capacité suffisante pendant environ quatre ans, et une à deux personnes de plus à la DSI |

- **Le droit applicable** : selon le conseil juridique de la coopérative, le droit du pays où se trouve le siège du groupe GRANOVELT peut obliger ce groupe à communiquer à ses autorités des données hébergées par ses filiales, quel que soit le pays où se trouvent ses centres de données.
- **Mon avis** : « La solution de GRANOVELT est la plus simple, et elle ne coûte rien. »

**B. Extraits de la proposition de GRANOVELT (mai 2028)**

- « Hébergement illimité des données agronomiques d'ORGELANDE et de ses adhérents et accès à tous nos outils d'analyse, sans frais pendant cinq ans. »
- « En contrepartie, ORGELANDE autorise GRANOVELT à utiliser les données des parcelles, sous une forme agrégée, pour améliorer ses services et développer de nouvelles offres. »
- « Les données sont hébergées dans nos centres de données situés dans l'Union européenne. »
- « Les données peuvent être exportées à tout moment, au format de la plateforme. »
- « GRANOVELT peut faire évoluer les présentes conditions, après en avoir informé ORGELANDE trois mois à l'avance. »

**C. Témoignages**

- **M. Gautier MORVILLAND, président du conseil d'administration** : « Les données de nos parcelles disent ce que nous semons, ce que nous épandons et ce que nous récoltons. Je ne veux pas qu'un groupe qui nous vend des semences en sache plus que nous sur nos fermes. »
- **Une adhérente du secteur est, à l'assemblée de section de juin 2028** : « Ces données sont celles de mon exploitation. Qui les verra ? Pourrai-je les récupérer si je change de prestataire ? »
- **Mme Solène VAUDRIMONT, directrice agronomique** : « Les techniciens ont besoin d'outils d'analyse tout de suite ; je ne veux pas attendre que la DSI les développe. »

### ANNEXE 2.4 – Le projet « Parcelles connectées » (extraits de la proposition de SOLVINAR et note de M. Bruno ESCARVILLE, directeur administratif et financier, juillet 2028)

**A. Extraits de la proposition de SOLVINAR, fournisseur de capteurs agricoles (juin 2028)**

- **L'objet** : équiper 300 adhérents pilotes d'une station météo et de capteurs d'humidité des sols, reliés à une plateforme en ligne qui envoie aux techniciens-conseil et aux adhérents des alertes (risque de maladie, humidité des sols) et des conseils sur la date des apports d'azote.
- **Les coûts sur cinq ans** :

| Poste | Montant sur cinq ans |
|---|---:|
| Matériel : stations et capteurs posés (1 000 € par adhérent pilote, payés la première année) | 300 k€ |
| Abonnements à la plateforme et à la transmission des données (200 € par adhérent pilote et par an) | 300 k€ |
| Intégration au PGI et à l'extranet « Mon ORGELANDE » (première année) | 100 k€ |
| Formation des techniciens-conseil et des adhérents pilotes | 50 k€ |
| **Total** | **750 k€** |

- **Le retour sur investissement** : « Nos clients économisent en moyenne 15 € par hectare et par an d'engrais et de produits de protection des plantes. Sur les 25 000 ha de blé et de maïs de vos 300 pilotes, l'économie atteint 375 k€ par an : votre investissement est remboursé en deux ans. » Cette économie moyenne a été mesurée chez des clients du fournisseur, dans d'autres régions, sur deux campagnes.
- **La garantie** : « Nos capteurs sont garantis cinq ans. »

**B. Note du directeur administratif et financier**

- **Les coûts omis par le fournisseur**, estimés sur cinq ans avec la DSI et la direction agronomique :

| Coût omis | Estimation sur cinq ans |
|---|---:|
| Temps des techniciens-conseil : lecture des alertes, visites et conseils supplémentaires chez les pilotes, pris sur leur temps de travail actuel | 400 k€ |
| Assistance aux adhérents pilotes par le support de la DSI (questions, pannes, déplacements) | 100 k€ |
| Connectivité : relais radio pour les pilotes des zones mal couvertes par le réseau mobile, environ 30 % d'entre eux | 50 k€ |
| Remplacement des capteurs abîmés par les machines ou dont la batterie est épuisée, hors garantie : environ un tiers en cinq ans, selon une coopérative qui les utilise | 100 k€ |
| Stockage et traitement des données sur l'hébergement commun des données agronomiques | 100 k€ |

- **Les dépenses** : le matériel et l'intégration seraient des dépenses d'investissement, payées la première année ; les autres coûts, des dépenses de fonctionnement, réparties sur les cinq ans.
- **Les économies** : les économies d'intrants reviendraient aux adhérents pilotes, alors que la coopérative supporterait les coûts. Aucune mesure de la consommation actuelle d'intrants des pilotes n'existe, qui permettrait de vérifier l'économie annoncée. Le fournisseur ne dit rien de la qualité des blés, de la fidélité des adhérents pilotes ni de la valeur des données recueillies pour le conseil.
- **La position de la directrice générale** : « Je ne déciderai pas sur la promesse d'un fournisseur. Je veux connaître le coût réel du projet et ce qu'il apporte, à la coopérative comme aux adhérents. »

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel, dont celles qui se rapportent à un exploitant ou à un associé identifié (nom, coordonnées, parcelles et apports de son exploitation), sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; l'organisation qui les confie à un prestataire chargé de les traiter pour son compte en reste responsable ; aucune analyse juridique n'est attendue |
| Partage des données | règlement (UE) 2023/2854 du 13 décembre 2023 concernant des règles harmonisées portant sur l'équité de l'accès aux données et de l'utilisation des données (Data Act), applicable depuis le 12 septembre 2025 | il organise l'accès des utilisateurs de produits connectés aux données que ces produits génèrent et leur partage ; pour les produits connectés mis sur le marché après le 12 septembre 2026, l'accès à ces données doit être prévu dès la conception ; il facilite le changement de fournisseur de services d'informatique en nuage ; aucune analyse juridique n'est attendue |
| Informatique en nuage de confiance | SecNumCloud, référentiel d'exigences applicables aux prestataires de services d'informatique en nuage, version 3.2 (8 mars 2022), ANSSI | référentiel qui permet à l'ANSSI de qualifier une offre d'informatique en nuage précise ; une offre qualifiée doit notamment être protégée contre l'application de lois extra-européennes, ce qui limite la part du capital et des droits de vote du prestataire détenue hors de l'Union européenne ; la qualification est délivrée par l'ANSSI, elle ne se déduit pas de l'annonce du prestataire |
| Gestion des données | DAMA-DMBOK (Data Management Body of Knowledge), 2e édition (2017), révision lancée en 2024, DAMA International | référentiel de bonnes pratiques, et non norme, qui organise la gestion des données en onze domaines autour de la gouvernance, dont la qualité des données, les métadonnées et les données de référence |

### Travail à faire

Les données des exploitations, des parcelles et des lots d'ORGELANDE sont dispersées entre trois outils, en doublon et sans responsable, alors que les meuniers et les malteurs exigent la traçabilité de chaque lot. La qualité des blés fait débat entre la direction de la collecte et la direction agronomique, et ses résultats ne sont restitués qu'une fois par an. Les données agronomiques ne tiennent plus dans la salle informatique du siège, et un fournisseur promet que le projet « Parcelles connectées » sera remboursé en deux ans. Mme BRASSELIN vous demande d'organiser, d'analyser et de valoriser les données agronomiques et de collecte. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – La gouvernance des données des exploitations, des parcelles et des lots (4 points)**

Après avoir défini la qualité des données, relevez, à partir de l'annexe 2.1, trois défauts de qualité des données des exploitations, des parcelles et des lots, en rattachant chacun à une dimension de la qualité et en montrant sa conséquence pour la coopérative. Proposez ensuite la gouvernance de ces données : trois règles de qualité, dont l'une est suivie par un indicateur que vous préciserez par sa formule, sa source, sa fréquence, sa cible et son axe ; la structure d'un dictionnaire de données, illustrée par quatre entrées ; les étapes du cycle de vie de ces données ; leurs responsables. Aucun modèle de données, aucun schéma de base et aucune requête ne sont attendus.

**2.2 – Le diagnostic de la qualité des blés et l'outil décisionnel (4 points)**

a) Tirez des tableaux de l'annexe 2.2 trois constats argumentés.

b) Appréciez, dans un diagnostic argumenté, l'affirmation de la directrice agronomique selon laquelle « le conseil n'y est pour rien, c'est la météo », puis proposez la représentation visuelle adaptée à chacun des trois publics : les techniciens-conseil, les adhérents et le conseil d'administration.

c) Appréciez la restitution actuelle des résultats, puis recommandez un outil décisionnel en libre-service pour les techniciens-conseil et les adhérents : ses sources, ses pages et son indicateur principal, précisé par sa formule, sa source, sa fréquence, sa cible et son axe, ainsi que deux conditions de sa réussite. Aucun calcul statistique et aucune marque d'outil ne sont attendus.

**2.3 – L'hébergement des données agronomiques (2,5 points)**

Analysez, à partir des annexes 2.3 et 2.5, les enjeux de l'hébergement des données agronomiques au regard du Big Data, de l'informatique en nuage et des centres de données, et de la souveraineté numérique, puis recommandez de façon argumentée l'une des trois solutions envisagées, avec deux conditions de sa mise en œuvre. Aucune analyse juridique, aucune expertise technique des infrastructures et aucune comparaison chiffrée ne sont attendues.

**2.4 – Le coût complet et le retour sur investissement du projet « Parcelles connectées » (2,5 points)**

Après avoir défini le coût complet de possession (TCO) d'un projet de système d'information, analysez, à partir de l'annexe 2.4, le coût complet du projet « Parcelles connectées » sur cinq ans en distinguant les coûts directs, les coûts indirects et les coûts cachés, puis appréciez le retour sur investissement « en deux ans » annoncé par le fournisseur. Les totaux se calculent de tête ; aucun calcul actualisé n'est demandé.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – L'extranet « Mon ORGELANDE » (demande du conseil d'administration et note de Mme Sabine TRAVENEL, responsable de l'audit interne, juillet 2028)

**A. La demande du conseil d'administration (extrait du procès-verbal de la séance du jeudi 29 juin 2028)**

« Plusieurs administrateurs relaient les plaintes d'adhérents sur l'extranet "Mon ORGELANDE". Le conseil demande à la responsable de l'audit interne de conduire une mission d'audit de l'extranet, de dire s'il rend le service attendu, s'il protège les données des adhérents et s'il est correctement piloté, et de lui en présenter le rapport à sa séance du jeudi 23 novembre 2028, afin que le président puisse en rendre compte à l'assemblée générale du jeudi 14 décembre 2028. »

**B. Note de la responsable de l'audit interne**

- **L'extranet** : ouvert en 2016, il a été développé par une agence web régionale, qui en assure la maintenance. Chaque nuit, il reçoit du PGI les apports, les contrats, les factures et le relevé du compte de chaque adhérent ; les adhérents s'y connectent avec un identifiant et un mot de passe.
- **Les comptes** : l'extranet compte environ 3 400 comptes actifs, alors qu'environ 2 300 adhérents l'utilisent (55 % des 4 200 adhérents). Environ 400 comptes appartiennent à des adhérents sortis de la coopérative (retraite, transmission de l'exploitation), qui peuvent toujours s'y connecter. Dans les exploitations de plusieurs associés, un seul compte est souvent partagé par tous les associés, qui voient les relevés de chacun, y compris ceux d'un associé qui a quitté l'exploitation.
- **Les plaintes reçues de juillet 2027 à juillet 2028 (environ 300)** :
  - pendant la moisson, le soir entre 19 h et 22 h, l'affichage d'un relevé d'apports demande souvent plus de 30 secondes, et l'extranet a été indisponible trois soirs en juillet 2028 ;
  - en mai 2028, après une mise à jour de l'agence web, une douzaine d'adhérents ont pu consulter pendant deux jours les factures et les relevés d'autres adhérents ; personne n'a su dire combien de documents avaient été vus, ni qui devait décider de la suite à donner ;
  - des adhérents ne retrouvent pas leurs factures de plus de deux ans ; d'autres demandent pourquoi ceux d'un associé parti restent visibles.
- **La gouvernance** : aucun propriétaire de l'extranet n'est désigné. La DSI le considère comme un outil des directions, qui le considèrent comme « un outil de l'informatique ». Le contrat de l'agence web se renouvelle chaque année par tacite reconduction, sans niveau de service écrit. Personne ne mesure la disponibilité de l'extranet, ses temps de réponse ni la satisfaction des adhérents ; aucune instance ne l'a examiné depuis son ouverture.
- **La conformité** : l'extranet traite des données personnelles des adhérents (identité, coordonnées, apports, factures, relevés de compte). Aucune information n'est donnée aux adhérents sur l'usage de leurs données ; aucune durée de conservation n'a été fixée ; personne n'est chargé de la protection des données personnelles à ORGELANDE.
- **Les moyens** : je suis seule à l'audit interne, rattachée à la directrice générale depuis 2025 ; je viens de la comptabilité et je n'ai pas de compétence technique en sécurité. Le budget permet de faire appel au cabinet VELDRAC Conseil pour une dizaine de jours. La mission pourrait se dérouler du lundi 18 septembre au vendredi 27 octobre 2028, après la moisson.
- **Les attentes du président** : M. Gautier MORVILLAND souhaite « un rapport clair, qui dise ce qui ne va pas et ce qu'il faut faire, et que je puisse expliquer aux adhérents ».

### ANNEXE 3.2 – Les silos, leurs automatismes et les itinérants (note de M. Hervé LANGERAC, directeur de la collecte et des marchés, et de M. Loïc SARVENTIN, responsable de la sécurité du système d'information, août 2028)

- **Les liaisons** : les 62 sites de collecte sont reliés au siège. Une quarantaine disposent d'une liaison fixe satisfaisante ; les 22 autres, situés dans des zones rurales mal desservies, passent par une liaison radio ou mobile qui se coupe plusieurs fois par jour en moisson.
- **Les automatismes** : dans chaque site, des automates commandent la ventilation des cellules de stockage, à partir de sondes de température placées dans le grain, et les séchoirs de maïs. Le prestataire BRUNAVENT Automatismes les surveille et les règle à distance, grâce à un accès permanent ouvert sur chaque site. Selon M. LANGERAC, un arrêt de la ventilation de plus de deux jours en été peut faire chauffer le grain stocké et le déclasser.
- **Les postes des ponts-bascules** : les 62 postes de pesée fonctionnent sous un système d'exploitation que son éditeur ne met plus à jour depuis 2020. Le logiciel de pesée ne fonctionne pas sur une version plus récente ; son fournisseur annonce une nouvelle version pour 2030.
- **Les tablettes** : les 120 itinérants travaillent sur des tablettes qui contiennent les fiches, les parcelles et les contrats des adhérents qu'ils suivent, soit plusieurs dizaines d'adhérents par tablette. Une dizaine de tablettes ont été perdues ou volées en 2027-2028 ; aucune n'a été retrouvée.
- **Les courriels piégés** : en avril 2028, une trentaine d'itinérants ont reçu un courriel qui imitait la messagerie de la coopérative et leur demandait de « confirmer leur mot de passe ». Six l'ont saisi. L'un des comptes a ensuite servi à envoyer à des adhérents de faux avis de changement des coordonnées bancaires de la coopérative ; deux adhérents ont payé leur facture d'engrais sur le compte frauduleux.
- **Une coopérative voisine** : en juillet 2027, en pleine moisson, une coopérative céréalière voisine a subi un rançongiciel, entré par l'accès à distance d'un prestataire de maintenance. Ses ponts-bascules et sa gestion se sont arrêtés pendant quatre jours ; elle a refusé les bennes, et ses adhérents ont livré leur récolte à des négociants. Selon un écho dans la presse agricole, une partie d'entre eux ne sont pas revenus.
- **Le séchoir du secteur est** : en octobre 2027, pendant le séchage du maïs, une sonde a détecté une surchauffe et l'automate a déclenché une alarme, qui aurait dû être transmise au téléphone de l'agent d'astreinte. La liaison du site était coupée : l'alarme n'est jamais arrivée. Un chauffeur de passage a vu la fumée et prévenu l'agent ; l'incendie a été évité de peu.
- **La moisson** : l'essentiel de la collecte arrive pendant les six semaines de la moisson, quand les silos travaillent sept jours sur sept, de 6 h à 22 h, avec environ 150 saisonniers.

### ANNEXE 3.3 – Les comptes des adhérents et les tableaux de marge (note de M. Bruno ESCARVILLE, directeur administratif et financier, août 2028)

- **Le compte de l'adhérent** : chaque adhérent dispose dans le PGI d'un compte unique. Y figurent, d'un côté, ses achats d'approvisionnement (engrais, semences, produits de protection des plantes, aliments du bétail) et les prestations de conseil facturées ; de l'autre, les paiements de sa récolte, dont le montant résulte des règles fixées par le conseil d'administration. Un relevé mensuel est publié sur l'extranet et envoyé par courrier aux adhérents qui ne l'utilisent pas.
- **Les avoirs et les remises** : environ 6 000 avoirs et remises ont été saisis à la main en 2027-2028 (remises de quantité sur les engrais, retours de marchandises, gestes commerciaux). Le PGI n'impose ni motif, ni plafond, ni validation : un commercial peut accorder une remise de n'importe quel montant, et le même agent du service des comptes des adhérents peut saisir un avoir et le mettre en paiement.
- **La facturation du conseil** : les prestations de conseil facturées (analyses de sol, plans de fumure), environ 1 500 par an, sont relevées chaque trimestre par un export de l'outil de préconisation en ligne. L'export est retraité dans un tableur par une assistante de la direction agronomique, qui ajoute les tarifs et rapproche à la main chaque nom d'adhérent de son numéro dans le PGI, puis le service des comptes des adhérents ressaisit les factures dans le PGI. Personne ne vérifie que toutes les prestations exportées ont été facturées, ni qu'aucune ne l'a été deux fois.
- **Les tableaux de marge** : chaque mois, le contrôle de gestion construit les tableaux de marge par activité et par silo présentés au comité de direction et, chaque trimestre, au conseil d'administration. Il copie une quinzaine d'extractions du PGI dans un classeur de tableurs, puis les corrige à la main (reclassements entre silos, frais de séchage répartis à la main). En février 2028, une erreur de formule avait attribué pendant quatre mois les frais de séchage du silo de la vallée à un autre silo ; en mars 2028, trois versions du tableau du même mois circulaient, avec trois marges différentes pour le même silo.
- **Les réclamations** : environ 800 réclamations d'adhérents sur leur relevé en 2027-2028 ; selon le service des comptes des adhérents, environ une sur trois tient à une remise ou à un avoir erroné, oublié ou saisi deux fois, et environ une sur dix à une prestation de conseil facturée deux fois ou à tort.
- **Les droits** : environ 140 utilisateurs du PGI peuvent créer ou modifier une facture, un avoir ou une remise sur le compte d'un adhérent, dont les 75 commerciaux, les vendeurs des magasins et des stagiaires. Ces droits n'ont jamais été revus.
- **La traçabilité** : le PGI ne conserve que la dernière version d'un avoir, d'une remise ou d'une facture modifiée : on ne sait ni qui l'a modifiée, ni quand, ni pourquoi. Les corrections faites dans les tableurs ne laissent aucune trace.

Aucune écriture, aucune règle comptable et aucun audit légal ne relèvent de cette note.

### ANNEXE 3.4 – La sécurité du système d'information (note de M. Loïc SARVENTIN, responsable de la sécurité du système d'information, et échelle d'évaluation des risques, août 2028)

**A. Note du responsable de la sécurité du système d'information**

Je consacre la moitié de mon temps à la sécurité depuis 2026 ; je suis rattaché au directeur des systèmes d'information. Mme BRASSELIN souhaite soumettre une politique de cybersécurité au conseil d'administration lors de sa séance du jeudi 25 janvier 2029.

- **Aucune règle écrite** : ORGELANDE n'a pas de politique de sécurité du système d'information. La charte informatique date de 2012 ; elle est signée à l'embauche, puis oubliée ; aucune sensibilisation n'a été organisée depuis 2019, et les saisonniers n'en reçoivent aucune.
- **Les sauvegardes du PGI** : elles sont faites chaque nuit sur un serveur situé dans la même salle informatique que le PGI, au siège. Il n'existe aucune copie hors ligne ni hors du siège, et aucune restauration n'a jamais été essayée.
- **Les silos** : sur chaque site, le poste du pont-bascule s'ouvre avec un mot de passe unique, partagé par tous les agents et les saisonniers, et souvent noté sur une étiquette collée sur l'écran.
- **Les prestataires** : les consultants de MOISSANDRE Logiciels se connectent au PGI à distance, à tout moment et sans prévenir, avec un compte d'administrateur commun. BRUNAVENT Automatismes accède en permanence aux automates des 62 sites avec un même identifiant, inchangé depuis 2015. Aucune trace de ces connexions n'est conservée.
- **Le réseau** : dans chaque site, les automates, le poste du pont-bascule et l'analyseur sont reliés au même réseau, lui-même relié sans séparation au réseau de gestion du siège, où se trouve le PGI.
- **Les tablettes** : elles ne sont pas chiffrées, aucun code de verrouillage n'est imposé et on ne peut pas les effacer à distance. La messagerie et le module mobile du PGI s'ouvrent avec un simple mot de passe.
- **La contrainte des métiers** : M. LANGERAC rappelle qu'aucune mesure ne doit arrêter la collecte en moisson, et que les automatismes doivent continuer de fonctionner même lorsque la liaison d'un site est coupée.

**B. Échelle d'évaluation des risques retenue par la direction générale**

| Niveau | Vraisemblance | Gravité |
|---|---|---|
| 1 | minime : jamais observé dans le secteur ; vulnérabilités maîtrisées | mineure : gêne interne, sans effet pour les adhérents |
| 2 | significative : déjà observé dans le secteur ; quelques vulnérabilités | significative : données de quelques adhérents exposées, ou arrêt d'un site pendant moins d'une journée |
| 3 | forte : survenu dans une organisation proche ou annoncé par des incidents dans la coopérative ; vulnérabilités connues et non traitées | grave : données de plusieurs dizaines d'adhérents exposées, ou arrêt de plusieurs sites, ou arrêt de la collecte pendant moins de deux jours |
| 4 | maximale : déjà survenu plusieurs fois dans la coopérative au cours de l'année | critique : arrêt de la collecte pendant plus de deux jours en moisson, atteinte à la sécurité des personnes, ou données de la plupart des adhérents exposées |

Un risque est **prioritaire** lorsque sa vraisemblance et sa gravité sont toutes deux au moins de niveau 3.

### ANNEXE 3.5 – Un numérique responsable pour les adhérents (note de Mme Coralie FRESNAVAL, responsable de la responsabilité sociétale, et demande de la commission « adhérents » du conseil d'administration, juillet 2028)

**A. Note de la responsable de la responsabilité sociétale**

Je suis rattachée à la directrice générale depuis 2027. ORGELANDE ne publie aucun rapport de durabilité ; le plan « ORGELANDE 2032 » veut « un numérique utile à tous les adhérents, y compris les moins équipés, et sobre ».

- **Les adhérents qui n'utilisent pas l'extranet (45 %, environ 1 900)** : interrogés au printemps 2028, ils donnent pour première raison : « c'est trop compliqué » ou « je ne sais pas m'en servir » (35 %) ; « je n'ai ni ordinateur ni téléphone adapté » (30 %) ; « le réseau est insuffisant à la ferme » (25 %) ; « je préfère le papier ou mon technicien » (10 %). Environ 30 % des exploitations sont situées dans des zones mal couvertes par le réseau mobile et sans accès à l'internet à haut débit. Pour réduire ses coûts, la direction administrative et financière propose de supprimer en 2029 l'envoi des relevés par courrier.
- **L'extranet** : il ne s'affiche correctement que sur un ordinateur ; ses caractères sont petits et ses contrastes faibles ; le relevé d'apports pèse environ 8 Mo. L'outil EcoIndex lui attribue la note F, sur une échelle de A à G.
- **Les préconisations** : les préconisations de fertilisation de l'outil en ligne sont envoyées aux adhérents sans explication. L'éditeur présente son outil comme « fondé sur l'intelligence artificielle », sans en expliquer ni les données ni la méthode ; les techniciens-conseil n'ont reçu aucune formation à ce sujet. M. Pascal GUÉDRANNE, adhérent du secteur est : « L'outil m'a conseillé quarante unités d'azote de plus que l'an dernier. Personne n'a su me dire pourquoi. Et c'est la coopérative qui me vend l'engrais. »
- **Les images satellitaires** : toutes les images reçues depuis 2026 sont conservées en haute définition, sans limite de durée, y compris celles que les nuages rendent inutilisables, et chacune est copiée deux fois par les sauvegardes. Leur volume a quadruplé en deux ans ; aucune durée de conservation n'a été fixée.
- **Les tablettes** : les 120 tablettes sont renouvelées toutes ensemble tous les trois ans, quel que soit leur état ; les anciennes sont rangées dans un local du siège ou jetées.
- **L'énergie** : la salle informatique du siège n'a pas de compteur propre ; sa climatisation est réglée à 18 °C toute l'année ; d'anciens serveurs, dont on ignore l'usage, restent allumés. Les postes des silos restent allumés toute l'année, y compris hors campagne. L'inventaire des équipements ne donne pas la date d'achat d'environ 40 % des postes de travail.
- **La mesure** : ORGELANDE n'a jamais mesuré la consommation ni l'empreinte environnementale de son numérique ; aucun chiffre n'est disponible.

**B. Demande de la commission « adhérents » du conseil d'administration (Mme Martine ROUSSELAY, agricultrice, présidente de la commission, 10 juillet 2028)**

« Nous demandons à la direction générale trois choses : que la coopérative n'oublie aucun adhérent en passant au numérique, que l'on nous explique les conseils que l'on nous donne, et que l'on sache enfin ce que pèse notre numérique. »

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les informations relatives aux adhérents exploitants (identité, coordonnées, apports, factures, relevés de compte) et aux salariés sont des données personnelles. Elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; les personnes sont informées des traitements qui les concernent. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est documentée et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle dans les 72 heures. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques, l'engagement de la direction et l'amélioration continue ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Bonnes pratiques de sécurité | Guide d'hygiène informatique de l'ANSSI, version de 2017, « Renforcer la sécurité de son système d'information en 42 mesures » | Guide de bonnes pratiques, et non norme : 42 mesures de base, de niveau standard ou renforcé (sensibilisation, connaissance du système d'information, authentification, sécurisation des postes et du réseau, administration, nomadisme, mises à jour, supervision, réaction aux incidents). | En vigueur |
| Appréciation des risques | EBIOS Risk Manager, version 1.5 (2024), ANSSI | Méthode française d'appréciation et de traitement des risques numériques, en cinq ateliers, qui part des sources de risque et des scénarios d'attaque, y compris par l'écosystème (prestataires, fournisseurs). | En vigueur |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | Approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel. Aucun classement d'un système n'est attendu. | Application générale depuis le 02/08/2026 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens et avec une connexion de faible débit. | Publié le 17/05/2024 |

### Travail à faire

Le conseil d'administration doute du service rendu par l'extranet « Mon ORGELANDE » et de la protection des données des adhérents. Les silos, leurs automatismes et les tablettes des itinérants sont exposés à des risques que personne n'a recensés, les comptes des adhérents et les tableaux de marge reposent sur des saisies et des tableurs non contrôlés, et ORGELANDE n'a ni politique de cybersécurité ni mesure de l'empreinte de son numérique, alors que 45 % des adhérents n'utilisent pas l'extranet. Mme BRASSELIN vous demande d'organiser l'audit de l'extranet, d'analyser les risques du système d'information, de proposer la fiabilisation des comptes des adhérents, la politique de cybersécurité et l'architecture de confiance, puis une gouvernance responsable du système d'information et la mesure de son impact environnemental. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La conduite de la mission d'audit de l'extranet « Mon ORGELANDE » (2,5 points)**

Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, la conduite de la mission d'audit de l'extranet demandée par le conseil d'administration : ses objectifs au regard de la performance, de la conformité et de la gouvernance de l'extranet, son périmètre, ses étapes et leur calendrier, ses acteurs et leurs rôles, et ses livrables. Aucun constat d'audit n'est à rédiger ; aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.2 – Les risques des silos, de leurs automatismes et des itinérants (2 points)**

Après avoir présenté la typologie des risques du système d'information (cybermenaces, défaillances opérationnelles, risques réglementaires et risques métiers), identifiez, à partir de l'annexe 3.2, quatre risques des silos, de leurs automatismes et des itinérants, formulés chacun comme un événement redouté, avec ses causes et ses conséquences pour la coopérative, et classez-les dans cette typologie. Les quatre risques couvrent au moins trois des quatre catégories. Aucune analyse d'impact chiffrée et aucun traitement ne sont attendus.

**3.3 – La fiabilisation des comptes des adhérents et des tableaux de marge (2 points)**

Après avoir indiqué ce que recouvre la fiabilisation d'un système d'information comptable et décisionnel, proposez, à partir de l'annexe 3.3, quatre mesures de fiabilisation des comptes des adhérents et des tableaux de marge, relevant respectivement des contrôles applicatifs, des interfaces, des droits d'accès et de la piste d'audit, chacune justifiée par un fait de l'annexe. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.4 – La politique de cybersécurité et l'architecture de confiance (4 points)**

a) Après avoir défini une politique de cybersécurité fondée sur l'analyse des risques, proposez, à partir des annexes 3.2 et 3.4, celle d'ORGELANDE : trois risques évalués avec l'échelle de l'annexe 3.4 B, chacun justifié, puis les principes, le périmètre (siège, silos, itinérants, prestataires) et les engagements de chacun des acteurs. Aucune démarche de reconnaissance formelle d'une norme n'est attendue.

b) Après avoir présenté la notion d'architecture de confiance, proposez, à partir des annexes 3.2 et 3.4, l'architecture de confiance des accès à distance aux automatismes et au PGI et des tablettes des itinérants, en traitant l'authentification, le chiffrement et la segmentation, et en tenant compte de la contrainte de la moisson. Aucun paramétrage d'équipement et aucun produit du marché ne sont attendus.

**3.5 – La gouvernance responsable du système d'information et la mesure de son impact environnemental (3,5 points)**

a) Après avoir défini une gouvernance du système d'information orientée vers la responsabilité sociétale, proposez-la pour ORGELANDE, à partir de l'annexe 3.5 : ses instances et ses acteurs, puis une mesure pour l'inclusion, une pour l'éthique et une pour la sobriété, chacune justifiée par un fait de l'annexe. Le RGESN et l'AI Act ne sont à citer qu'en principe.

b) Présentez la démarche et les outils de mesure de l'impact environnemental du système d'information d'ORGELANDE, puis proposez trois indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'empreinte et aucun chiffrage ne sont attendus ; aucun cadre de durabilité n'est à appliquer à ORGELANDE.
