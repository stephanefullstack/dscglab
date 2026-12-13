# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 94

**DOSSIER 1 – ORIENTER ET GOUVERNER LE SYSTÈME D'INFORMATION DU GROUPE ÉLARGI (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 32, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en octobre 2028. OLMIRÈNE est une société par actions simplifiée créée en 1986 à Ambrevent, une petite ville du sud-est de la France, et contrôlée par la famille de son fondateur ; elle a pris en 2022 la qualité de société à mission. Elle formule, fabrique et vend des cosmétiques d'origine naturelle (soins du visage et du corps, produits pour les cheveux) dans les pharmacies et les parapharmacies, dans les parfumeries et les grands magasins, sur son site marchand et, à l'export, par trois filiales de distribution et des distributeurs. En 2027, elle a réalisé un chiffre d'affaires de 340 M€ et employé 1 150 salariés. En avril 2028, elle a racheté la totalité du capital de PÉTALUNE, jeune marque de cosmétiques solides vendus surtout en ligne, dont les deux fondateurs sont restés à la tête. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « OLMIRÈNE 2032 », arrêté par la présidente en juin 2028 après avis du comité de mission, fixe quatre objectifs. Le premier est d'intégrer PÉTALUNE en préservant son agilité, pour faire du groupe une référence de la cosmétique naturelle. Le deuxième est de doubler les ventes en ligne directes et de développer l'export. Le troisième est de garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons. Le quatrième est de disposer d'un système d'information sûr, sobre et cohérent avec la mission de l'entreprise. Le système d'information d'OLMIRÈNE comprend un progiciel de gestion intégré installé en 2014 dans la salle informatique du siège, un logiciel de gestion des formules développé en interne en 2006, un logiciel de gestion de l'entrepôt, un site marchand et une application développés et maintenus par une agence web, un outil de gestion de la relation client qui porte le programme de fidélité, et de nombreux tableurs ; celui de PÉTALUNE repose entièrement sur des logiciels en ligne loués.

Vous êtes responsable de la gouvernance du système d'information du groupe depuis juin 2028, rattaché(e) au directeur général, M. Anselme FERRANDAC ; la présidente est Mme Bérangère DARVILLE et la directrice des systèmes d'information est Mme Gwenaëlle CARBOUNEL. Le directeur général vous confie trois travaux : orienter et gouverner le système d'information du groupe élargi (dossier 1) ; organiser, analyser et valoriser les données des produits et des clients (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information du groupe (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'OLMIRÈNE et chiffres clés

OLMIRÈNE est une société par actions simplifiée créée en 1986 à Ambrevent, petite ville du sud-est de la France, où se trouvent son siège, son usine, son laboratoire de formulation et son entrepôt. Elle est contrôlée par la famille DARVILLE, celle de son fondateur. Depuis 2022, elle est une société à mission : un comité de mission suit les engagements qu'elle s'est fixés et donne son avis sur ses grandes orientations. Elle vend à l'export par trois filiales de distribution, en Espagne, en Italie et au Canada, et par des distributeurs dans une trentaine de pays. En avril 2028, elle a racheté la totalité du capital de PÉTALUNE SAS, dont les deux fondateurs sont restés à la tête. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**OLMIRÈNE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires | 340 M€ |
| Références vendues | environ 900 références (soins du visage et du corps, produits pour les cheveux) |
| Programme de fidélité « Cercle OLMIRÈNE » | 1,2 million de membres |
| Saisonnalité des ventes en ligne | les mois de novembre et de décembre font environ 35 % des ventes en ligne de l'année |
| Salariés au 31 décembre 2027 | 1 150, dont environ 520 dans l'usine et l'entrepôt et 90 à la recherche et à la formulation (dont 25 formulateurs) |
| Direction des systèmes d'information (DSI) | 36 personnes, au siège |
| Dépenses du système d'information | environ 8,5 M€, soit 2,5 % du chiffre d'affaires |

**Les canaux de vente et leur part du chiffre d'affaires de 2027**

| Canal | Part du chiffre d'affaires |
|---|---|
| Pharmacies et parapharmacies, en France | 40 % |
| Parfumeries et grands magasins, en France | 15 % |
| Vente en ligne directe (site marchand et application) | 17 % |
| Export (trois filiales de distribution et distributeurs) | 28 % |

**PÉTALUNE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Création et activité | SAS créée en 2019 ; cosmétiques solides (shampoings, savons, soins), fabriqués dans son atelier |
| Dirigeants | ses deux fondateurs : Mme Albane TRÉVISOL, présidente, et M. Nathan COURBEYRE, directeur général |
| Salariés | 70 |
| Chiffre d'affaires | 24 M€, dont 75 % en ligne (site propre et places de marché) |
| Références vendues | environ 120 références |

**L'organisation du groupe (octobre 2028)**

| Fonction | Titulaire et périmètre |
|---|---|
| Présidence | Mme Bérangère DARVILLE, présidente d'OLMIRÈNE |
| Direction générale | M. Anselme FERRANDAC, directeur général ; il réunit chaque mois le comité de direction, composé de lui-même, des six directeurs ci-dessous et de la directrice des systèmes d'information |
| Direction du marketing | M. Rodolphe QUERBANE : marque OLMIRÈNE, programme de fidélité |
| Direction du commerce en ligne | Mme Solveig MARQUENTIN : site marchand et application d'OLMIRÈNE |
| Direction de l'export | M. Damien ORSELLAC : trois filiales de distribution et distributeurs |
| Direction industrielle | M. Jérôme PALUSSIÈRE : achats, usine et entrepôt |
| Direction de la recherche et de la formulation | Mme Clotilde ARMANGEAT : laboratoire de formulation |
| Direction administrative et financière | M. Bertrand SAURVELLE : finance et comptabilité |
| Direction des systèmes d'information | Mme Gwenaëlle CARBOUNEL, rattachée au directeur général |
| Gouvernance du système d'information du groupe | vous, depuis juin 2028, rattaché(e) au directeur général |
| PÉTALUNE | Mme Albane TRÉVISOL et M. Nathan COURBEYRE, qui la dirigent |
| Comité de mission | présidé par Mme Danièle GIRVELLE, personnalité extérieure |

**Les deux systèmes d'information en quelques lignes**

- **OLMIRÈNE** : un progiciel de gestion intégré (PGI) d'un éditeur spécialisé, installé en 2014 dans la salle informatique du siège (achats, production, ventes, comptabilité) ; un logiciel de gestion des formules développé en interne en 2006 ; un logiciel de gestion de l'entrepôt ; un site marchand et une application développés et maintenus par l'agence web CORALVIS ; un outil de gestion de la relation client qui porte le programme de fidélité « Cercle OLMIRÈNE » ; de nombreux tableurs, dont les fiches des produits. Le schéma directeur du système d'information 2024-2028 arrive à échéance.
- **PÉTALUNE** : uniquement des logiciels en ligne loués : une plateforme de commerce en ligne, un logiciel de gestion commerciale et des stocks, un logiciel de comptabilité et une messagerie.

**Le plan « OLMIRÈNE 2032 » (juin 2028)**

1. Intégrer PÉTALUNE en préservant son agilité, pour faire du groupe une référence de la cosmétique naturelle.
2. Doubler les ventes en ligne directes et développer l'export.
3. Garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons.
4. Disposer d'un système d'information sûr, sobre et cohérent avec la mission de l'entreprise.

### ANNEXE 1.2 – Le schéma directeur 2024-2028 et son bilan (extraits du schéma directeur et note de Mme Gwenaëlle CARBOUNEL, directrice des systèmes d'information, septembre 2028)

**A. Extraits du schéma directeur du système d'information 2024-2028 (novembre 2023)**

« Le présent schéma directeur a pour objet de moderniser l'infrastructure et les applications d'OLMIRÈNE. Il comprend vingt projets, conduits par la DSI selon le calendrier ci-dessous. »

| N° | Projet (extrait : 8 projets sur 20) | Année prévue | Situation en septembre 2028 |
|---|---|---|---|
| 1 | Renouvellement des serveurs de la salle informatique | 2024 | réalisé |
| 2 | Montée de version du PGI | 2024 | réalisé en 2025 |
| 3 | Renouvellement des postes de travail | 2024-2025 | réalisé |
| 4 | Nouvelle téléphonie | 2025 | réalisé |
| 5 | Couverture sans fil de l'usine et de l'entrepôt | 2025 | réalisé |
| 6 | Remplacement du logiciel de gestion des formules | 2025-2026 | abandonné en 2025, « faute de ressources » |
| 7 | Refonte de l'intranet | 2026 | abandonné |
| 8 | Sauvegardes externalisées | 2027 | en cours |

Le document ne comporte ni diagnostic de l'existant, ni orientations, ni description du système d'information visé, ni indicateur de suivi. Il ne mentionne ni le site marchand, ni l'export, ni l'origine des ingrédients, ni la mission prise par l'entreprise en 2022.

**B. Note de la directrice des systèmes d'information**

- **L'élaboration** : le schéma directeur a été rédigé par la DSI en six semaines, à partir d'entretiens avec deux des six directeurs. Il a été présenté au comité de direction en novembre 2023, qui en a pris acte. Il n'a jamais été revu depuis.
- **Le bilan des vingt projets prévus** : 12 ont été réalisés (60 %), dont 10 projets d'infrastructure ; 5 ont été abandonnés (25 %) ; 3 sont en cours (15 %).
- **Les projets ajoutés** : 10 projets non prévus, soit la moitié du nombre de projets prévus, ont été lancés en cours de route, à la demande d'un directeur ou du directeur général : la nouvelle application du site marchand (2025), un outil d'envoi des offres aux membres du Cercle OLMIRÈNE (2026), la création de comptes et de messageries pour PÉTALUNE (2028)… Ils ont absorbé environ 40 % du temps des équipes de projet de la DSI.
- **Le suivi** : « Nous savons ce que nous avons livré, pas ce que cela a apporté. Le schéma directeur était notre plan de charge, pas une stratégie. »
- **Le rachat de PÉTALUNE** : il n'était pas prévu ; aucun principe n'existait pour intégrer le système d'information d'une entreprise rachetée.
- **La demande du directeur général (comité de direction du 4 septembre 2028)** : « Je veux un schéma directeur 2029-2032 qui serve vraiment : qu'il parte de nos objectifs, que le comité de direction le pilote et qu'il nous dise chaque année où nous en sommes. »

### ANNEXE 1.3 – Qui décide du système d'information ? (extraits du compte rendu du comité de direction du 4 septembre 2028 et témoignages)

**A. Extraits du compte rendu du comité de direction du 4 septembre 2028**

- **Les demandes adressées à la DSI** : en 2027-2028, la DSI a reçu environ 240 demandes d'évolution ou de nouveaux outils, venues des directions, des filiales et, depuis avril, de PÉTALUNE. Environ 200 ont été classées par la DSI seule, selon l'urgence qu'elle leur attribuait ; environ 40 ont été tranchées par le directeur général, au cas par cas, à la demande du directeur qui insistait. 110 ont été réalisées ; 130 sont en attente, sans date. Sur les 35 demandes de l'usine, 5 ont été réalisées.
- **Les entités sans instance commune** : la marque OLMIRÈNE, l'usine, les trois filiales de distribution et PÉTALUNE expriment leurs besoins chacune de son côté. Les filiales envoient leurs demandes par courriel à la DSI ; aucune n'y a d'interlocuteur. La filiale canadienne a souscrit seule, en 2027, un logiciel en ligne de suivi des commandes de ses clients. Les fondateurs de PÉTALUNE choisissent seuls leurs logiciels loués.
- **Les indicateurs** : la DSI suit la disponibilité de ses serveurs et le nombre de demandes d'assistance. Aucun indicateur sur le système d'information n'est présenté au comité de direction.
- **Le comité de mission** : dans son avis de juin 2028 sur « OLMIRÈNE 2032 », il demande « comment le système d'information sert la mission de l'entreprise » et souhaite suivre, chaque année, au moins un indicateur à ce sujet.
- **Relevé de décisions** : la présidente demande que le responsable de la gouvernance du système d'information du groupe propose un dispositif de gouvernance avant la fin de l'année.

**B. Témoignages**

- **Mme Bérangère DARVILLE, présidente** : « Je veux un dispositif lisible : qui décide de quoi, quand, et selon quels critères. Et je veux pouvoir rendre compte au comité de mission. »
- **Mme Albane TRÉVISOL, présidente de PÉTALUNE** : « Chez nous, un nouvel outil se décide en une semaine. Nous ne voulons pas être absorbés par la lourdeur du siège. Mais nous savons qu'il faudra partager certaines règles. »
- **M. Jérôme PALUSSIÈRE, directeur industriel** : « L'usine tourne en trois équipes. Nos demandes passent toujours après celles du marketing, qui insiste plus fort que nous. »
- **M. Damien ORSELLAC, directeur de l'export** : « Les filiales découvrent les changements du PGI le jour où ils arrivent. Personne ne leur demande leur avis. »
- **Mme Gwenaëlle CARBOUNEL, directrice des systèmes d'information** : « Je classe seule des demandes qui relèvent de choix d'entreprise. Ce n'est pas à la DSI de décider si l'usine passe avant le marketing. »
- **Mme Danièle GIRVELLE, présidente du comité de mission** : « La mission parle de prendre soin des personnes et de préserver la nature d'où viennent nos ingrédients. Je ne sais pas ce que le système d'information fait pour elle. »

### ANNEXE 1.4 – Deux systèmes d'information à faire converger (tableau établi par la DSI et constats, septembre 2028)

**A. Les applications des deux entreprises par domaine**

| Domaine | OLMIRÈNE | PÉTALUNE |
|---|---|---|
| Formulation | logiciel de gestion des formules développé en interne (2006) | tableur partagé en ligne |
| Achats et production | PGI (2014), modules achats et production | logiciel de gestion commerciale et des stocks loué |
| Ventes et commandes (pharmacies, parfumeries, filiales, distributeurs, revendeurs) | PGI, module ventes | logiciel de gestion commerciale et des stocks loué |
| Commerce en ligne | site marchand et application développés par l'agence web CORALVIS | plateforme de commerce en ligne louée ; places de marché |
| Relation client et fidélité | outil de gestion de la relation client et « Cercle OLMIRÈNE » | fichier des clients de la plateforme de commerce en ligne ; lettre d'information |
| Stocks et logistique | logiciel de gestion de l'entrepôt d'Ambrevent | logiciel de gestion commerciale et des stocks loué ; expéditions depuis l'atelier |
| Finance et comptabilité | PGI, module comptabilité | logiciel de comptabilité loué |

**B. Constats**

- Les deux systèmes d'information n'ont **aucune interface** entre eux.
- Le groupe a **deux sites marchands**, **deux fichiers de clients**, qui contiennent des clients communs dont personne ne connaît le nombre, et **deux comptabilités**.
- Pour suivre les ventes du groupe, une gestionnaire du siège consacre une journée par semaine à **ressaisir dans le PGI**, à partir d'exports en tableur, les commandes de la semaine de PÉTALUNE, par produit et par canal ; les écarts avec les chiffres de PÉTALUNE sont fréquents.
- Les 120 références de PÉTALUNE n'existent pas dans le PGI.
- La plateforme de commerce en ligne et le logiciel de gestion commerciale de PÉTALUNE offrent des interfaces de programmation (API) publiées et documentées. Le PGI dispose d'un module d'échanges qui permet de recevoir des commandes d'autres applications ; il n'a jamais été utilisé.

**C. Deux scénarios, sans choix arrêté**

- **Scénario 1, proposé par la DSI : « tout basculer dans le PGI »**. PÉTALUNE abandonne ses logiciels loués : ses achats, sa production, ses ventes, ses stocks et sa comptabilité passent dans le PGI ; sa boutique en ligne rejoint le site marchand d'OLMIRÈNE. Durée estimée par la DSI : 18 mois. Mme CARBOUNEL : « Un seul système, une seule vérité. »
- **Scénario 2, proposé par les fondateurs de PÉTALUNE : « laisser coexister les deux systèmes d'information »**. Rien ne change ; les ressaisies continuent. M. COURBEYRE : « Nos outils marchent, nos équipes les ont choisis ; les basculer dans le PGI nous ferait perdre ce qui fait notre force. »
- **Les positions** : M. SAURVELLE, directeur administratif et financier : « Je ne peux pas suivre les ventes du groupe avec une journée de ressaisie par semaine. » M. FERRANDAC : « Je veux un système d'information cohérent, sans casser ce qui fait la force de PÉTALUNE. »

### ANNEXE 1.5 – Le futur site marchand commun (note de Mme Solveig MARQUENTIN, directrice du commerce en ligne, septembre 2028)

**A. Les deux sites aujourd'hui**

- **Le site et l'application d'OLMIRÈNE** sont développés et maintenus depuis 2018 par l'agence web CORALVIS, en régie : l'agence facture le temps passé par ses développeurs, au fil des demandes. Les demandes partent directement du marketing ou de mon équipe vers les développeurs de l'agence ; personne, à OLMIRÈNE, ne fixe les priorités ni ne contrôle le temps facturé.

| | 2025 | 2026 | 2027 |
|---|---|---|---|
| Montant facturé par CORALVIS | 600 k€ | 750 k€ | 900 k€ |
| Évolutions mises en ligne | 40 | 38 | 35 |

  Le montant facturé a augmenté de 50 % en deux ans, alors que le nombre d'évolutions mises en ligne a baissé.
- **La dépendance** : trois développeurs de l'agence connaissent le code du site ; ce code est conservé chez l'agence ; aucune documentation n'a été remise à OLMIRÈNE.
- **Les fêtes de fin d'année** : les évolutions demandées en septembre pour les fêtes sont souvent livrées en janvier. En 2027, la page des coffrets de fin d'année, demandée en septembre, a été mise en ligne le 5 décembre.
- **Le site de PÉTALUNE** repose sur une plateforme de commerce en ligne louée : abonnement annuel et commission sur les ventes. L'équipe de PÉTALUNE met elle-même une nouvelle offre en ligne en deux jours. La plateforme gère plusieurs langues et plusieurs devises, et son éditeur assure la montée en charge. Elle n'accepte que les adaptations prévues par son paramétrage ; les données sont hébergées chez son éditeur.

**B. Le projet de site commun aux deux marques**

Le comité de direction a décidé, en juillet 2028, de construire un site marchand commun aux deux marques, chacune gardant son univers, avec une mise en ligne avant novembre 2030. Les besoins exprimés sont les suivants : vendre dans plusieurs langues et plusieurs devises pour l'export ; tenir la charge de novembre et de décembre ; reconnaître les membres du Cercle OLMIRÈNE ; permettre aux équipes du marketing et du commerce en ligne de lancer elles-mêmes une offre ; échanger les commandes et les stocks avec le PGI et le logiciel de gestion de l'entrepôt.

**C. Trois formules envisagées**

| Formule | Contenu |
|---|---|
| 1. Refonte au forfait puis tierce maintenance applicative par CORALVIS | CORALVIS construit le site commun pour un prix et un délai fixés à partir d'un cahier des charges à rédiger par OLMIRÈNE, puis en assure la maintenance corrective et évolutive dans un contrat annuel de tierce maintenance applicative, avec des niveaux de service. L'offre ne dit rien de la remise du code et de la documentation. |
| 2. Plateforme de commerce en ligne en mode SaaS, paramétrée | Le site commun repose sur une plateforme louée (celle de PÉTALUNE ou une autre), paramétrée pour les deux marques par un intégrateur pour un prix fixé, puis animée par les équipes du groupe ; abonnement annuel et commission sur les ventes. |
| 3. Régie maintenue | CORALVIS construit puis fait évoluer le site commun en régie, comme aujourd'hui, au fil des besoins. |

**D. Positions**

- **Mme Solveig MARQUENTIN** : « Je veux pouvoir lancer une offre de Noël en quelques jours, pas en trois mois. »
- **Mme Gwenaëlle CARBOUNEL** : « Quelle que soit la formule, je veux pouvoir changer de prestataire sans tout perdre, et que les échanges avec le PGI soient maîtrisés. »
- **M. Nathan COURBEYRE, directeur général de PÉTALUNE** : « Notre plateforme fonctionne ; nous l'avons paramétrée nous-mêmes. »
- **Le directeur de clientèle de CORALVIS** : « Nous connaissons votre site mieux que personne. Avec la régie, vous gardez toute la souplesse. »

### ANNEXE 1.6 – Le remplacement du logiciel de gestion des formules (note de Mme Clotilde ARMANGEAT, directrice de la recherche et de la formulation, et liste des tâches, octobre 2028)

**A. Note de la directrice de la recherche et de la formulation**

- **Le logiciel actuel** : développé en interne en 2006, il contient environ 1 200 formules actives et 9 000 formules archivées, ainsi que la base des 1 500 ingrédients utilisés et leurs fiches de sécurité. Il est maintenu par un seul développeur de la DSI, M. Gilbert MALTERNE, qui partira à la retraite le 31 décembre 2029. Le nouveau logiciel doit donc être mis en service avant la fin de 2029.
- **Le choix fait** : en septembre 2028, le comité de direction a retenu un progiciel spécialisé de gestion des formules, accessible en ligne par abonnement. Il reste à le paramétrer, à y reprendre les données, à le relier au PGI et à l'adapter au travail des formulateurs.
- **Les besoins stables** : la gestion des formules (composition, versions, historique), la base des ingrédients, les fiches de sécurité des ingrédients et les droits d'accès sont décrits depuis 2006 ; ils ne changeront pas.
- **Les besoins mouvants** : les formulateurs ne savent pas encore comment ils veulent travailler avec les écrans du nouvel outil, qu'ils devront essayer ; les liens avec le référentiel des produits que le groupe envisage restent à préciser, car son contenu n'est pas arrêté ; les formules solides de PÉTALUNE devront y entrer.
- **Les acteurs** : un chef de projet de la DSI ; deux formulateurs référents, dont un de PÉTALUNE ; l'éditeur du progiciel ; l'équipe des interfaces de la DSI ; M. MALTERNE pour la reprise des données et la bascule.

**B. Les tâches du projet**

Le projet commence la première semaine de mars 2029. Pour simplifier, on compte quatre semaines par mois : les semaines 1 à 4 correspondent à mars 2029, les semaines 5 à 8 à avril 2029, et ainsi de suite jusqu'aux semaines 37 à 40, qui correspondent à décembre 2029. Une tâche commence dès que ses antériorités sont achevées ; une tâche commencée n'est pas interrompue.

| Tâche | Contenu | Durée | Antériorités | Ressources |
|---|---|---|---|---|
| A | Cadrage et paramétrage du socle (formules, ingrédients, fiches de sécurité, droits d'accès) | 8 semaines | — | éditeur, chef de projet de la DSI, formulateurs référents |
| B | Reprise des données des formules et des ingrédients (nettoyage, migration à blanc, contrôle) | 16 semaines | A | M. MALTERNE, éditeur |
| C | Interface avec le PGI | 6 semaines | A | équipe des interfaces de la DSI, éditeur |
| D | Adaptation des écrans des formulateurs, en trois cycles de quatre semaines, chacun conclu par un essai avec les formulateurs | 12 semaines | A | formulateurs référents, éditeur |
| E | Recette d'ensemble | 4 semaines | B, C, D | formulateurs référents, chef de projet de la DSI |
| F | Formation des formulateurs d'OLMIRÈNE et de PÉTALUNE | 4 semaines | E | éditeur, formulateurs référents |
| G | Bascule, mise en service et arrêt de l'ancien logiciel | 2 semaines | F | chef de projet de la DSI, M. MALTERNE |

Deux jalons sont fixés : la **validation du socle** par la directrice de la recherche et de la formulation, à la fin de la tâche A, et la **mise en service**, à la fin de la tâche G, qui doit intervenir au plus tard à la fin de décembre 2029.

### ANNEXE 1.7 – Les savoirs des formulateurs (note de Mme Clotilde ARMANGEAT, directrice de la recherche et de la formulation, et témoignages, octobre 2028)

**A. Note de la directrice de la recherche et de la formulation**

- **L'équipe** : 25 formulateurs à Ambrevent ; trois formulateurs chez PÉTALUNE.
- **Des savoir-faire détenus par quelques anciens** : Mme Monique ESPARVIER, formulatrice depuis 1990, sait juger, à l'aspect et au toucher, si une émulsion restera stable, et corriger l'ordre ou la température d'incorporation des ingrédients ; M. Raymond VERDOULAC sait par quel ingrédient remplacer un ingrédient naturel en rupture, après une mauvaise récolte, sans changer les qualités du produit : en 2027, il a traité 12 des 15 reformulations dues à des ruptures d'ingrédients. Mme Zoé LANCRIVEL, formulatrice de PÉTALUNE, sait transformer une formule liquide en formule solide, savoir-faire nouveau pour OLMIRÈNE, qui veut lancer une gamme de soins solides en 2030.
- **Les traces écrites** : chaque formulateur tient un cahier de laboratoire personnel, sur papier ; environ 40 % des essais ne sont consignés que dans ces cahiers. Le logiciel de gestion des formules enregistre la composition de chaque formule, mais pas le « pourquoi » des choix : essais écartés, raisons d'un changement d'ingrédient.
- **Les départs** : 6 formulateurs partiront à la retraite d'ici 2032, dont Mme ESPARVIER en juin 2030 et M. VERDOULAC en 2031.
- **PÉTALUNE** : ses formulateurs travaillent autrement, par petites séries et essais rapides ; ils notent leurs essais dans un tableur partagé en ligne et échangent par une messagerie instantanée.

**B. Témoignages**

- **Mme Monique ESPARVIER** : « Ce que je vois dans un bécher, je ne l'ai jamais écrit. On vient me chercher quand une crème tourne. »
- **Un formulateur recruté en 2026** : « Je retrouve la composition des anciennes formules, jamais la raison pour laquelle elles sont ainsi. »
- **Mme Zoé LANCRIVEL** : « Passer du liquide au solide, cela ne s'apprend pas dans une fiche : il faut le faire ensemble à la paillasse. »

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Schéma directeur du système d'information | notion de cours | document de planification qui oriente le système d'information sur plusieurs années à partir de la stratégie de l'organisation, en arrêtant une cible, des priorités et une trajectoire ; un plan de projet organise, lui, la réalisation d'un seul projet |
| Gouvernance du système d'information | notion de cours ; COBIT 2019 (ISACA), référentiel de gouvernance et de management du système d'information | la direction évalue les besoins, oriente par ses décisions et surveille les résultats ; le management exécute ; les instances, les rôles et les règles de décision rendent la gouvernance visible |
| Urbanisation du système d'information | notion de cours | organisation du système d'information en grands domaines (zones), subdivisés en quartiers et en îlots, reliés par des échanges maîtrisés : une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire |
| Interopérabilité | notion de cours | capacité de systèmes différents à échanger des données et à les utiliser, par des interfaces publiées plutôt que par des ressaisies |
| Contrats de prestation informatique | notions de cours | la régie met à disposition des compétences facturées au temps passé, sous la direction du client ; le forfait engage le prestataire sur un livrable défini, à prix et délai fixés ; la tierce maintenance applicative confie la maintenance d'une application ; le SaaS loue un logiciel en ligne standard ; la réversibilité permet de reprendre ses données et de changer de prestataire |
| Méthodes de conduite de projet | notions de cours ; The Scrum Guide (version de novembre 2020) | le cycle en V enchaîne spécification, conception, réalisation puis tests et recette en miroir ; les méthodes agiles livrent par cycles courts et s'adaptent aux besoins qui évoluent ; une approche hybride combine les deux |
| Diagramme de Gantt | notion de cours | représentation des tâches d'un projet par des barres sur un axe du temps, avec leurs antériorités, leurs ressources et les jalons |
| Gestion des connaissances | notions de cours ; modèle SECI (Nonaka et Takeuchi, 1995) | les connaissances tacites tiennent aux personnes, les connaissances explicites sont formalisées ; selon le modèle SECI, la connaissance se crée par des conversions successives entre ces deux formes |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des clients, des membres du programme de fidélité et des salariés sont protégées |

### Travail à faire

Le schéma directeur 2024-2028 s'achève sans avoir orienté le système d'information, personne ne sait qui décide des demandes depuis le rachat de PÉTALUNE, les deux systèmes d'information coexistent sans interface, le site marchand dépend d'une régie qui dérive, le logiciel de gestion des formules doit être remplacé avant le départ de son unique développeur, et les savoirs des formulateurs tiennent à quelques personnes. M. FERRANDAC vous demande d'orienter et de gouverner le système d'information du groupe élargi. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – Le bilan du schéma directeur 2024-2028 et la structure du schéma directeur 2029-2032 (3 points)**

a) Dressez, à partir de l'annexe 1.2, le bilan du schéma directeur 2024-2028 en trois limites.

b) Après avoir distingué un schéma directeur d'un plan de projet, présentez la structure du schéma directeur 2029-2032 d'OLMIRÈNE : le diagnostic, la vision cible, les axes reliés aux objectifs d'« OLMIRÈNE 2032 », la feuille de route et le suivi, que vous illustrerez par un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun chiffrage ni aucune analyse stratégique générale ne sont demandés.

**1.2 – La gouvernance du système d'information du groupe (3 points)**

Après avoir défini la gouvernance du système d'information, proposez, à partir de l'annexe 1.3, celle du groupe élargi : ses instances (composition, rôle, fréquence), qui associent la marque OLMIRÈNE, l'usine, les filiales de distribution, PÉTALUNE et le comité de mission ; trois règles d'arbitrage des demandes ; deux indicateurs de pilotage, dont un critère de durabilité, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun droit des sociétés n'est attendu.

**1.3 – La convergence des deux systèmes d'information (2 points)**

Analysez, à partir de l'annexe 1.4, la cohérence des deux systèmes d'information selon une démarche d'urbanisation, en regroupant leurs applications par zones, puis recommandez un scénario de convergence argumenté, en précisant l'interopérabilité nécessaire pendant la transition. Aucune cartographie applicative ni aucun schéma technique ne sont demandés.

**1.4 – Le contrat du site marchand commun (2 points)**

Comparez, à partir de l'annexe 1.5, les trois formules de contrat envisagées pour le site marchand commun selon quatre critères (maîtrise du besoin, partage du risque, dépendance et réversibilité, réactivité avant les fêtes), puis recommandez-en une au regard de la stratégie du système d'information et de la gouvernance contractuelle. Aucune analyse juridique n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – La conduite du projet de remplacement du logiciel de gestion des formules (3 points)**

a) Recommandez, à partir de l'annexe 1.6, la méthode de conduite du projet (cycle en V, méthode agile ou approche hybride), en justifiant votre choix par la nature des besoins et en précisant les rôles des acteurs.

b) Construisez le diagramme de Gantt du projet à partir de la liste des tâches de l'annexe 1.6, avec ses deux jalons, puis indiquez la date de fin du projet et s'il tient le jalon de mise en service. Aucun calcul de marge ni aucun chiffrage ne sont demandés.

**1.6 – Les savoirs des formulateurs (1 point)**

Distinguez, à partir de l'annexe 1.7, les savoirs tacites et les savoirs explicites des formulateurs, puis proposez la cartographie de deux savoirs critiques (détenteurs, degré de formalisation, risque de perte) et, pour chacun, son mode de transmission selon le modèle SECI. La gestion des compétences n'est pas à traiter.
