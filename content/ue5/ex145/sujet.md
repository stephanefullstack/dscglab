# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 145

**DOSSIER 1 – ALIGNER, ORGANISER ET OUTILLER LE SYSTÈME D'INFORMATION DU GROUPE (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 49, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2029. Le groupe DORMENAC distribue du matériel électrique, de plomberie, de chauffage et de génie climatique aux professionnels du bâtiment et de la maintenance : 31 000 clients actifs, pour l'essentiel des électriciens, des plombiers-chauffagistes et des entreprises de génie climatique, mais aussi les services de maintenance d'industriels et de collectivités. Sa société de tête, DORMENAC Distribution, est une société par actions simplifiée fondée en 1979, dont le siège et la plateforme logistique principale sont à Vernistal, une ville moyenne du centre-est de la France ; elle est détenue à 84 % par la famille fondatrice, au travers d'une holding, et à 16 % par 52 cadres. En mars 2027, elle a racheté la totalité du capital d'HALDREVIN, un distributeur régional de plomberie, de chauffage et de génie climatique qui exploite 18 agences et son propre entrepôt. Le groupe compte 88 agences, ouvertes de 7 h à 18 h du lundi au samedi midi, qui associent un comptoir de vente, une zone de libre-service et un stock ; il propose 140 000 références de 650 fabricants. En 2028, il a réalisé un chiffre d'affaires de 560 M€ (470 M€ pour DORMENAC Distribution et 90 M€ pour HALDREVIN), dont 46 % au comptoir des agences, 36 % par des livraisons sur les chantiers et 18 % par son site et son application de commande en ligne pour les professionnels. Il emploie 1 480 salariés : 1 060 dans les agences (dont 140 technico-commerciaux itinérants), 260 dans la logistique (dont 120 chauffeurs-livreurs) et 160 au siège. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « Cap Chantier 2032 », adopté en 2028, fixe quatre objectifs : devenir le partenaire des installateurs dans la rénovation énergétique (pompes à chaleur, panneaux solaires, bornes de recharge), avec des services de dimensionnement, de devis et de préparation des chantiers ; livrer sur les chantiers en moins de trois heures dans les grandes agglomérations et porter la commande en ligne à 30 % du chiffre d'affaires ; intégrer HALDREVIN et ouvrir dix agences ; réduire l'empreinte environnementale des livraisons, des emballages et du système d'information. La direction des systèmes d'information, de 40 personnes, gère le progiciel de gestion du négoce utilisé depuis 2015 (achats, stocks, ventes, prix, facturation), hébergé dans la salle informatique du siège ; le logiciel de gestion de la plateforme logistique, automatisée depuis 2026 ; le logiciel de gestion des tournées et les terminaux des chauffeurs ; le logiciel de gestion de la relation client des technico-commerciaux ; un outil décisionnel ; la messagerie et la bureautique, en mode SaaS. Le site et l'application de commande en ligne sont gérés par une équipe de la direction commerciale. Depuis 2026, les factures du groupe sont émises et reçues par une plateforme agréée de facturation électronique. HALDREVIN garde son propre progiciel, sa salle informatique et une équipe informatique de 6 personnes. Les dépenses du système d'information du groupe se sont élevées à environ 9,5 M€ en 2028.

Vous êtes le directeur (la directrice) administratif et financier du groupe, en poste depuis 2027 et rattaché(e) à la directrice générale, Mme Agnès FALCORANE. Le président, M. Édouard DORMENAC, est le fils du fondateur ; le directeur des systèmes d'information, M. Yannick SORVANDE, vous est rattaché. La directrice générale vous confie trois travaux : aligner, organiser et outiller le système d'information du groupe (dossier 1) ; architecturer, analyser et gouverner les données et piloter la performance logistique (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe DORMENAC et chiffres clés

Le groupe DORMENAC distribue du matériel électrique, de plomberie, de chauffage et de génie climatique aux professionnels du bâtiment et de la maintenance. Sa société de tête, DORMENAC Distribution, est une société par actions simplifiée fondée en 1979 ; son siège et sa plateforme logistique principale sont à Vernistal, une ville moyenne du centre-est de la France. Son capital est détenu à 84 % par la famille fondatrice, au travers d'une holding, et à 16 % par 52 cadres. En mars 2027, elle a racheté la totalité du capital d'HALDREVIN, un distributeur régional de plomberie, de chauffage et de génie climatique. Le président est M. Édouard DORMENAC, fils du fondateur ; la directrice générale est Mme Agnès FALCORANE ; M. Yannick SORVANDE est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2028, clos le 31 décembre 2028, est le dernier exercice clos.

**DORMENAC en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Clients | 31 000 clients professionnels actifs : électriciens, plombiers-chauffagistes, entreprises de génie climatique, services de maintenance d'industriels et de collectivités |
| Agences | 88, dont les 18 agences d'HALDREVIN ; ouvertes de 7 h à 18 h du lundi au samedi midi ; chacune associe un comptoir de vente, une zone de libre-service et un stock |
| Offre | 140 000 références de 650 fabricants |
| Logistique | plateforme logistique principale à Vernistal, automatisée depuis 2026 ; entrepôt propre d'HALDREVIN |
| Chiffre d'affaires | 560 M€, dont DORMENAC Distribution 470 M€ et HALDREVIN 90 M€ |
| Répartition du chiffre d'affaires | comptoir des agences 46 % ; livraisons sur les chantiers 36 % ; site et application de commande en ligne pour les professionnels 18 % |
| Salariés | 1 480 : 1 060 dans les agences (dont 140 technico-commerciaux itinérants), 260 dans la logistique (dont 120 chauffeurs-livreurs), 160 au siège |
| Direction des systèmes d'information | 40 personnes, au siège |
| Équipe informatique d'HALDREVIN | 6 personnes |
| Dépenses du système d'information du groupe | environ 9,5 M€ |

**Le système d'information en quelques lignes**

- un progiciel de gestion du négoce, utilisé depuis 2015 (achats, stocks, ventes, prix, facturation), hébergé dans la salle informatique du siège ;
- un logiciel de gestion de la plateforme logistique, automatisée depuis 2026 ;
- un logiciel de gestion des tournées et les terminaux des chauffeurs ;
- un logiciel de gestion de la relation client des technico-commerciaux ;
- un outil décisionnel ;
- la messagerie et la bureautique, en mode SaaS ;
- le site et l'application de commande en ligne pour les professionnels, gérés par une équipe de la direction commerciale ;
- une plateforme agréée de facturation électronique, par laquelle les factures du groupe sont émises et reçues depuis 2026 ;
- chez HALDREVIN : un progiciel propre, une salle informatique propre et une équipe informatique de 6 personnes.

**Le plan stratégique « Cap Chantier 2032 » (2028)**

1. Devenir le partenaire des installateurs dans la rénovation énergétique (pompes à chaleur, panneaux solaires, bornes de recharge), avec des services de dimensionnement, de devis et de préparation des chantiers.
2. Livrer sur les chantiers en moins de trois heures dans les grandes agglomérations et porter la commande en ligne à 30 % du chiffre d'affaires.
3. Intégrer HALDREVIN et ouvrir dix agences.
4. Réduire l'empreinte environnementale des livraisons, des emballages et du système d'information.

### ANNEXE 1.2 – « Cap Chantier 2032 » et le portefeuille de la DSI (extrait du plan, projets de la direction des systèmes d'information pour 2029 et propos recueillis en avril 2029)

**A. Les cibles du plan (extrait)**

| Objectif | Cibles fixées par le plan |
|---|---|
| 1. Partenaire des installateurs dans la rénovation énergétique | pompes à chaleur, panneaux solaires et bornes de recharge : 10 % du chiffre d'affaires en 2028, 25 % en 2032 ; un service de dimensionnement et de devis proposé aux installateurs par toutes les agences en 2031 |
| 2. Livraison rapide et commande en ligne | livraison sur les chantiers en moins de trois heures dans les huit plus grandes agglomérations desservies en 2031 ; commande en ligne : 18 % du chiffre d'affaires en 2028, 30 % en 2032 |
| 3. Intégration d'HALDREVIN et croissance | HALDREVIN travaille avec les mêmes processus et les mêmes outils que DORMENAC Distribution fin 2030 ; dix agences ouvertes d'ici 2032, toutes sur le même modèle |
| 4. Empreinte environnementale | 25 % de kilomètres en moins par livraison en 2032 ; emballages des livraisons sur chantier tous réutilisables ou recyclables ; durée d'usage des postes de travail et des terminaux portée de quatre à six ans |

**B. Le portefeuille de la direction des systèmes d'information pour 2029 (part de la capacité de ses 40 personnes)**

| Projet ou activité | Demandé par | Part de la capacité en 2029 |
|---|---|---|
| Montée de version technique du progiciel de gestion du négoce (passage à la version courante de l'éditeur, à fonctions identiques) | direction des systèmes d'information | 45 % |
| Maintenance courante, corrections et assistance aux utilisateurs | toutes les directions | 25 % |
| Migration de la messagerie vers la nouvelle offre de son éditeur | direction des systèmes d'information | 10 % |
| Renouvellement de 500 postes de travail âgés de quatre ans | direction des systèmes d'information | 10 % |
| Nouveaux états de l'outil décisionnel pour la clôture des comptes | direction administrative et financière | 5 % |
| Traitement automatisé des factures des fournisseurs (annexe 1.4) | direction administrative et financière | 5 % |
| Outil de dimensionnement et de devis (annexe 1.6) | direction commerciale | aucune capacité affectée |
| Préparation et suivi des livraisons en moins de trois heures | direction de la logistique | aucune capacité affectée |
| Intégration du système d'information d'HALDREVIN | direction générale | repoussée à 2031 |
| Passage en SaaS de la plateforme de commerce en ligne (annexe 1.5) | direction commerciale | conduit par l'équipe du commerce en ligne et son prestataire, sans la direction des systèmes d'information |

Le portefeuille est arrêté chaque année par le directeur des systèmes d'information avec le directeur (la directrice) administratif et financier. Aucune instance ne l'examine au regard du plan.

**C. Propos recueillis en avril 2029**

- **M. Stéphane CORVALEC, directeur commercial** : « Le plan a un an, et je ne vois rien dans les projets de la DSI pour le dimensionnement ni pour la livraison en trois heures. Les installateurs nous demandent des devis de pompes à chaleur en quelques heures, et plusieurs fabricants leur proposent déjà leurs propres outils. Pour la commande en ligne, mon équipe avance seule avec son prestataire : c'est plus rapide. »
- **M. Yannick SORVANDE, directeur des systèmes d'information** : « La montée de version prend 45 % de mes équipes : c'est un chantier technique, mais sans lui rien ne tient. Les autres demandes arrivent sans priorités, et la direction financière, à laquelle je suis rattaché, a les siennes. Personne ne m'a présenté le plan en détail. HALDREVIN attendra 2031. »

Aucun tri de technologies émergentes, aucun calcul de rentabilité et aucun chiffrage des projets ne sont attendus ; aucune analyse stratégique générale du marché ni de la concurrence n'est demandée.

### ANNEXE 1.3 – L'organisation de l'informatique du groupe (organigramme simplifié et constats de M. Yannick SORVANDE, avril 2029)

**A. Organigramme simplifié**

| Équipe | Effectif | Rattachement | Missions |
|---|---|---|---|
| Direction des systèmes d'information (siège) | 40 | M. Yannick SORVANDE, directeur des systèmes d'information, rattaché au directeur (à la directrice) administratif et financier depuis la création de la direction en 2015 | direction (2) ; infrastructures : serveurs, salle informatique du siège, réseau, postes de travail (10) ; études : progiciel de négoce et logiciels de la logistique, des tournées, de la relation client et de l'outil décisionnel (14) ; exploitation : traitements, sauvegardes, supervision (6) ; assistance aux utilisateurs des agences et du siège (8) |
| Équipe du commerce en ligne | 8 | responsable du commerce en ligne, rattaché au directeur commercial depuis 2025 | site et application de commande en ligne pour les professionnels ; choix et pilotage de son propre prestataire de développement |
| Équipe informatique d'HALDREVIN | 6 | directeur général d'HALDREVIN | progiciel d'HALDREVIN, salle informatique, réseau et postes des 18 agences et de l'entrepôt de la filiale, assistance |

**B. Constats**

- La direction des systèmes d'information est organisée par technologies. Une agence qui signale un problème de prix sur une commande peut être renvoyée successivement vers l'assistance, les études et l'exploitation.
- La sécurité du système d'information est confiée au responsable des infrastructures, « en plus de son poste » ; elle n'a ni temps dédié ni règles communes au groupe.
- Aucun rôle n'est défini sur les données : personne n'est chargé de dire qui en répond, ni à l'échelle du groupe, ni dans les directions.
- L'équipe du commerce en ligne choisit ses outils et ses prestataires seule ; la direction des systèmes d'information apprend ses décisions après coup, et les échanges entre le site et le progiciel de négoce sont développés par le prestataire du commerce en ligne.
- L'équipe d'HALDREVIN applique les priorités du dirigeant de la filiale ; aucune règle commune ne la relie à la direction des systèmes d'information du groupe.
- Le président, M. Édouard DORMENAC, a demandé en comité de direction de « ne plus avoir deux informatiques ». La directrice générale vous demande votre avis sur l'organisation cible et sur le rattachement du directeur des systèmes d'information.

La gestion des compétences n'est pas à traiter et aucun droit du travail n'est à exposer.

### ANNEXE 1.4 – Le traitement automatisé des factures des fournisseurs (note de Mme Hélène TRASSERIN, responsable de la comptabilité des fournisseurs de DORMENAC Distribution, avril 2029)

**A. La situation actuelle**

- Nous recevons chaque mois environ 40 000 factures et 4 000 avoirs de 2 000 fournisseurs, dont les 650 fabricants, qui en émettent 90 %.
- Depuis 2026, les factures nous parviennent par la plateforme agréée de facturation électronique, dans un format structuré ; elles sont intégrées sans ressaisie dans le progiciel de négoce.
- Douze comptables rapprochent chaque facture de la commande et de la réception enregistrées dans le progiciel, traitent les écarts avec les acheteurs et les magasins, puis mettent les factures en paiement à l'échéance.
- En 2028, 8 % des factures présentaient un prix supérieur au tarif négocié par la direction des achats avec le fabricant. Ces écarts tiennent souvent à des tarifs négociés saisis avec retard dans le progiciel.

**B. Le projet**

Une société spécialisée propose un module d'intelligence artificielle, relié à la plateforme agréée et au progiciel de négoce, qui apprend à partir de l'historique de nos rapprochements :
- il rapproche automatiquement chaque facture de la commande et de la réception ;
- il valide sans intervention humaine les factures dont chaque ligne présente un écart inférieur à 50 € ;
- il met les factures validées en paiement automatiquement à l'échéance ;
- il transmet les autres aux comptables, qui ne traiteraient plus que ces exceptions.

L'éditeur annonce que 80 % des factures seraient traitées sans intervention humaine.

**C. L'essai de février et mars 2029 (factures de trois fabricants)**

- 70 % des factures ont été validées et mises en paiement sans intervention humaine.
- Une facture d'un fabricant de pompes à chaleur, de 300 lignes, présentait sur chaque ligne un écart de prix de 30 € : sous le seuil ligne par ligne, elle a été validée et payée, soit 9 000 € d'écart au total.
- Un fabricant de chauffe-eau se plaint du retard de paiement de ses factures de mars : son tarif négocié de 2029, signé en janvier, n'avait pas encore été saisi dans le progiciel ; le module a rapproché ses factures du tarif de 2028, en a validé une partie et rejeté les autres, et nous ne savons pas lui expliquer comment il a pris chacune de ces décisions.

**D. Ce que j'entends dans le service et chez les acheteurs**

- « Si la machine valide tout, à quoi je sers ? » (une comptable)
- « Qui sera responsable si le module paie une facture fausse ? » (un comptable)
- « Les tarifs négociés, nous les saisissons quand nous avons le temps. » (un acheteur)

Aucune règle comptable, aucune écriture, aucune règle fiscale et aucun calendrier de la réforme de la facturation électronique ne sont à exposer ; le droit des relations commerciales n'est pas à traiter.

### ANNEXE 1.5 – Le projet de contrat de la plateforme de commerce en ligne (extraits du projet de contrat SaaS transmis pour avis à la direction des systèmes d'information, et engagement de celle-ci envers les agences, avril 2029)

En 2028, le site et l'application de commande en ligne ont réalisé environ 100 M€ de ventes. La direction commerciale veut confier la plateforme, à partir de septembre 2029, à un éditeur qui la fournira en mode SaaS, pour un abonnement de 40 k€ par mois ; la signature est prévue en juin 2029. La plateforme contiendra les comptes des installateurs et de leurs salariés (identité, coordonnées), les adresses des chantiers à livrer et les prix nets négociés avec chacun des 31 000 clients. Les installateurs passent 40 % de leurs commandes en ligne entre 7 h et 10 h ; quand le site ne fonctionne pas, ils appellent leur agence.

**A. Extraits du projet de contrat**

| Article | Extrait |
|---|---|
| Article 5 – Disponibilité | « L'éditeur s'engage sur une disponibilité de la plateforme de 98 % par mois, mesurée hors de la plage de maintenance quotidienne de 7 h à 12 h. » |
| Article 6 – Pénalités | « En cas de manquement, l'éditeur verse une pénalité de 0,5 % de l'abonnement mensuel par point de disponibilité manquant, dans la limite de 2 % de l'abonnement mensuel, soit 800 € par mois. » |
| Article 7 – Support | « Le support de l'éditeur est joignable par l'équipe du commerce en ligne du client, du lundi au vendredi, de 9 h à 17 h. » |
| Article 9 – Hébergement | « L'éditeur confie l'hébergement de la plateforme au sous-traitant de son choix, établi hors de l'Union européenne ; il peut en changer sans en informer le client. » |
| Article 11 – Données | « Les données du client restent sa propriété. » |
| Article 14 – Fin du contrat | « La réversibilité est assurée sur demande du client. » |

Le projet ne contient aucune clause sur la confidentialité des prix nets des clients ni aucune clause sur le traitement des données personnelles par l'éditeur pour le compte du groupe.

**B. L'engagement de la direction des systèmes d'information envers les agences (catalogue de services de 2027)**

- Assistance joignable de 7 h à 18 h du lundi au vendredi, et de 7 h à 12 h le samedi.
- Incident bloquant une agence : prise en charge en moins de 30 minutes, rétablissement en moins de 4 heures.

Aujourd'hui, quand une agence signale une panne du site, l'assistance de la direction des systèmes d'information n'a ni accès à la plateforme ni contact chez son prestataire : elle transmet un courriel à l'équipe du commerce en ligne.

Aucune analyse juridique au-delà du principe et aucune négociation ne sont attendues ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.6 – Les ateliers du futur outil de dimensionnement (compte rendu de la direction de l'offre, mars 2029)

L'outil doit permettre de dimensionner une installation chez un particulier (pompe à chaleur, panneaux solaires, borne de recharge), d'en établir le devis avec le matériel du groupe et de préparer le chantier. La direction commerciale veut une première version pour le début de la saison de chauffe, en septembre 2030. Trois ateliers ont réuni huit technico-commerciaux, six installateurs clients et l'équipe de la direction de l'offre.

| N° | Besoin exprimé | Atelier |
|---|---|---|
| B1 | « Calculer la puissance de la pompe à chaleur à partir de la surface, de l'isolation du logement et de la zone climatique. » | technico-commerciaux |
| B2 | « Un bouton pour importer le plan de la maison en photo. » | technico-commerciaux |
| B3 | « Que ça marche sur la tablette chez le particulier, même au sous-sol où il n'y a pas de réseau. » | technico-commerciaux |
| B4 | « Comme le logiciel du fabricant X, avec ses menus déroulants. » | technico-commerciaux |
| B5 | « Le devis doit reprendre les prix nets de l'installateur et la disponibilité du matériel dans son agence. » | installateurs |
| B6 | « Je veux le devis en PDF dans ma boîte mail. » | installateurs |
| B7 | « Si ça met plus de dix secondes à calculer, je reprends ma feuille de papier. » | installateurs |
| B8 | « Un bouton pour envoyer la commande au comptoir. » | installateurs |
| B9 | « Mettre mon logo sur le devis que je remets au particulier. » | installateurs |
| B10 | « Proposer automatiquement les accessoires nécessaires : supports, liaisons, protections électriques. » | direction de l'offre |
| B11 | « Les articles et les prix doivent venir du progiciel de négoce, pas d'un fichier à part. » | direction de l'offre |
| B12 | « Afficher le montant des aides publiques auxquelles le particulier a droit. » | direction de l'offre |

L'outil enregistrera le nom, l'adresse et les caractéristiques du logement des particuliers chez qui les installateurs interviennent.

Aucun chiffrage du projet, aucun choix de solution ni de méthode de projet et aucune règle des aides à la rénovation énergétique ne sont attendus.

### ANNEXE 1.7 – L'assistance technique et ses fiches de solutions (constats de M. Romain PELVARDIN, responsable de l'assistance technique, avril 2029)

- Douze conseillers techniques, au siège, répondent par téléphone aux installateurs, de 7 h 30 à 18 h : environ 600 appels par jour, dont 60 % en génie climatique, 30 % en électricité et 10 % en plomberie.
- Depuis le rachat, les conseillers utilisent une base de 1 200 fiches de solutions héritée d'HALDREVIN : diagnostic d'une panne, réglage, procédure de mise en service. Neuf fiches sur dix portent sur le génie climatique.
- En électricité, il n'existe pas de base : environ 150 notes sont éparpillées dans des dossiers partagés et des messageries.
- Un fabricant de pompes à chaleur a renouvelé sa gamme en 2028 : ses codes d'erreur ont changé, mais les fiches correspondantes n'ont pas été revues. En janvier 2029, un conseiller a dicté à un installateur le réglage d'un ancien modèle ; l'installateur a dû retourner chez le particulier.
- Tout conseiller peut créer ou modifier une fiche ; personne n'est chargé de les valider ; aucune fiche ne porte de date de révision.
- Les appels sont enregistrés dans un outil de suivi des appels (date, conseiller, installateur, domaine), qui n'est pas relié à la base des fiches. L'usage de la base n'est pas mesuré. La plupart des conseillers préfèrent appeler un collègue, souvent l'un des deux techniciens venus d'HALDREVIN ; l'un d'eux part à la retraite en 2030.

Aucun choix d'un produit ou d'un outil n'est attendu ; la gestion des compétences n'est pas à traiter.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique | notion de cours ; modèle d'alignement stratégique de Henderson et Venkatraman (1993) | mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation, dans les deux sens : le SI sert la stratégie, et une technologie peut ouvrir une stratégie nouvelle |
| Organisation de la fonction SI | notion de cours | modèle centralisé (une direction des systèmes d'information unique décide et opère), décentralisé (chaque entité gère son informatique), fédéral (une direction centrale fixe la gouvernance, l'architecture, la sécurité et le socle commun ; des équipes locales servent les besoins locaux), bimodal (un mode stable et un mode exploratoire au sein de la même direction des systèmes d'information) |
| Rôles transverses | notion de cours | le responsable de la sécurité des systèmes d'information pilote la politique de sécurité, les risques et les incidents, avec une autorité transverse, distincte des équipes qu'il contrôle ; un responsable des données veille, à l'échelle de l'organisation, à ce que chaque ensemble de données ait un responsable |
| Gouvernance du système d'information | COBIT 2019, cadre de gouvernance et de management de l'information et des technologies d'entreprise publié par l'ISACA, en vigueur | la gouvernance évalue, oriente et surveille ; le management planifie, construit, exploite et contrôle |
| Niveaux de service | ITIL, référentiel de bonnes pratiques de gestion des services informatiques, en vigueur | SLA : engagement de niveaux de service mesurables pris par un fournisseur, externe ou interne, envers son client, avec une mesure contrôlable et des conséquences en cas de manquement ; OLA : accord interne entre équipes d'une même organisation (délais, responsabilités, transmission des incidents) qui permet de tenir un SLA |
| Contrat de services numériques | notions de cours (principes) | en mode SaaS, le client reste responsable de ses données, de ses accès et de ses usages ; réversibilité : capacité de reprendre ses données et ses services en fin de contrat ; portabilité : possibilité de les transférer vers un autre environnement dans un format exploitable ; confidentialité ; localisation des données ; encadrement des sous-traitants |
| Cahier des charges | notion de cours | le cahier des charges exprime le besoin (ce que la solution doit permettre, et pourquoi) et les contraintes de son environnement, sans imposer la solution ; chaque exigence est vérifiable ; la méthode MoSCoW classe les exigences en indispensables (*must*), importantes (*should*), souhaitables (*could*) et exclues de la version (*won't*) |
| Gouvernance d'un dispositif de connaissances | notion de cours | rôles (sponsor, responsable du dispositif, référents, contributeurs), règles de publication, de validation, de mise à jour et de retrait, indicateurs d'usage et de qualité |
| Piste d'audit | notion de cours | possibilité de suivre une opération de son origine (commande, réception) jusqu'à son paiement, et inversement, en sachant qui ou quel traitement a fait quoi, quand et selon quelle règle |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | un système d'apprentissage automatique apprend de données passées et peut se tromper ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel |
| Facturation électronique | généralisation de la facturation électronique entre entreprises établies en France (loi de finances pour 2024) | les factures sont échangées par des plateformes agréées par l'administration, dans un format structuré (Factur-X, UBL ou CII) ; aucun calendrier n'est à appliquer |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des installateurs et de leurs salariés, des particuliers chez qui ont lieu les chantiers et des salariés du groupe sont protégées ; seules les données nécessaires sont collectées ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement (instructions, sécurité, recours à d'autres prestataires, aide en cas de violation, sort des données en fin de contrat) ; un transfert hors de l'Union européenne n'est possible qu'avec les garanties prévues par le règlement |

### Travail à faire

Le groupe DORMENAC s'est donné un plan ambitieux, mais la direction des systèmes d'information consacre l'essentiel de ses forces à un chantier technique, trois équipes informatiques coexistent, la comptabilité des fournisseurs veut confier la validation des factures à un module d'intelligence artificielle, le contrat de la plateforme de commerce en ligne protège mal le groupe, les besoins du futur outil de dimensionnement restent en vrac et les fiches de l'assistance technique vieillissent sans responsable. La directrice générale vous demande d'aligner, d'organiser et d'outiller le système d'information du groupe. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – La stratégie du système d'information au service de « Cap Chantier 2032 » (3,5 points)**

Après avoir présenté la notion d'alignement stratégique du système d'information et son évolution vers les enjeux environnementaux, sociaux et de gouvernance (ESG) et vers l'intelligence artificielle, proposez, à partir des annexes 1.1 et 1.2, une orientation du système d'information pour chacun des quatre objectifs de « Cap Chantier 2032 ». Relevez ensuite trois désalignements du portefeuille de 2029, en précisant pour chacun le risque qu'il fait courir au groupe, puis indiquez ce que devra contenir la trajectoire du système d'information pour les trois prochaines années. Aucun calcul de rentabilité et aucun chiffrage ne sont attendus.

**1.2 – L'organisation de l'informatique du groupe (3 points)**

Présentez les modèles d'organisation d'une direction des systèmes d'information (centralisé, décentralisé, fédéral, bimodal). Caractérisez ensuite, à partir de l'annexe 1.3, l'organisation actuelle de l'informatique du groupe, comparez deux modèles cibles et retenez-en un. Prenez enfin position, en argumentant, sur le rattachement du directeur des systèmes d'information, ainsi que sur la place d'un responsable de la sécurité des systèmes d'information et d'un responsable des données. La gestion des compétences n'est pas à traiter et aucun droit du travail n'est à exposer.

**1.3 – Les impacts du traitement automatisé des factures des fournisseurs (2,5 points)**

Présentez les impacts organisationnels, juridiques et comptables qu'une nouvelle architecture du système d'information peut avoir sur les métiers. Analysez ensuite, à partir de l'annexe 1.4, ceux du traitement automatisé des factures des fournisseurs : l'évolution de deux métiers et les compétences qu'elle demande, la responsabilité en cas d'erreur du module d'intelligence artificielle, et trois conditions d'une piste d'audit fiable. Les impacts juridiques et comptables sont attendus en principe, sans analyse juridique, sans écriture, sans règle comptable et sans règle fiscale.

**1.4 – Le contrat de la plateforme de commerce en ligne (1,5 point)**

Présentez les points d'un contrat de service SaaS qui protègent le client. Relevez ensuite, à partir de l'annexe 1.5, trois points du projet de contrat à renégocier, en précisant pour chacun le risque qu'il fait courir au groupe et le principe de la clause à obtenir. Indiquez enfin comment articuler l'engagement de l'éditeur avec celui de la direction des systèmes d'information envers les agences. Aucune analyse juridique au-delà du principe ni aucune négociation ne sont attendues.

**1.5 – Le cahier des charges de l'outil de dimensionnement (2 points)**

Présentez la structure d'un cahier des charges fonctionnel et technique et le rôle des utilisateurs dans son élaboration. À partir de l'annexe 1.6, reformulez ensuite quatre besoins exprimés sous forme de solutions, formulez deux exigences non fonctionnelles vérifiables, puis classez six besoins de votre choix selon la méthode MoSCoW en justifiant chaque classement. Aucun chiffrage du projet n'est attendu.

**1.6 – La gouvernance des fiches de solutions de l'assistance technique (1,5 point)**

Présentez les composantes de la gouvernance d'un dispositif de gestion des connaissances. Proposez ensuite, à partir de l'annexe 1.7, la gouvernance de la base des fiches de solutions de l'assistance technique : les rôles, la politique de mise à jour et deux indicateurs de pilotage, l'un d'usage et l'autre de qualité, en précisant pour au moins l'un d'eux sa formule, sa source, sa fréquence, sa cible et son axe. Aucun choix d'outil n'est attendu.
