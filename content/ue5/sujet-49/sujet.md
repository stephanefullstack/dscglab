# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 49

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER, ORGANISER ET OUTILLER LE SYSTÈME D'INFORMATION DU GROUPE | 14 points | 1 h 03 |
| DOSSIER 2 | ARCHITECTURER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE LOGISTIQUE | 12 points | 54 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 19 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation du groupe DORMENAC et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | « Cap Chantier 2032 » et le portefeuille de la DSI (extrait du plan, projets de la direction des systèmes d'information pour 2029 et propos recueillis en avril 2029) |
|  | Annexe 1.3 | L'organisation de l'informatique du groupe (organigramme simplifié et constats de M. Yannick SORVANDE, avril 2029) |
|  | Annexe 1.4 | Le traitement automatisé des factures des fournisseurs (note de Mme Hélène TRASSERIN, responsable de la comptabilité des fournisseurs de DORMENAC Distribution, avril 2029) |
|  | Annexe 1.5 | Le projet de contrat de la plateforme de commerce en ligne (extraits du projet de contrat SaaS transmis pour avis à la direction des systèmes d'information, et engagement de celle-ci envers les agences, avril 2029) |
|  | Annexe 1.6 | Les ateliers du futur outil de dimensionnement (compte rendu de la direction de l'offre, mars 2029) |
|  | Annexe 1.7 | L'assistance technique et ses fiches de solutions (constats de M. Romain PELVARDIN, responsable de l'assistance technique, avril 2029) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Trois besoins de données (note de M. Yannick SORVANDE, directeur des systèmes d'information, au directeur (à la directrice) administratif et financier, avril 2029) |
|  | Annexe 2.2 | Le pilote « libre-service élargi et retrait en casiers » (extraits de la présentation de M. Stéphane CORVALEC, directeur commercial, au comité de direction, et résultats du pilote, avril 2029) |
|  | Annexe 2.3 | Cinq situations sur les données (extraits de comptes rendus de réunions de direction, janvier à avril 2029) |
|  | Annexe 2.4 | Le tableau de bord de la logistique et des livraisons (extrait du tableau de bord mensuel et constats de Mme Laure ABRESSAC, directrice de la logistique, avril 2029) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'audit flash des stocks en agence (notes de travail de Mme Solène BRIZARDEL, auditrice interne du groupe, avril 2029) |
|  | Annexe 3.2 | Le registre des prix dérogatoires (note de M. Philippe GANDRELOT, directeur des achats, et proposition de la jeune entreprise TRESSALYS, avril 2029) |
|  | Annexe 3.3 | Cinq situations à risque (relevé de la direction des systèmes d'information, avril 2029) |
|  | Annexe 3.4 | Le réseau et les accès (description par M. Yannick SORVANDE et extrait résumé de la doctrine Zero Trust, avril 2029) |
|  | Annexe 3.5 | Le regroupement des salles informatiques et deux projets (note de M. Yannick SORVANDE, avril 2029) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER, ORGANISER ET OUTILLER LE SYSTÈME D'INFORMATION DU GROUPE (14 points)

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

---

## DOSSIER 2 – ARCHITECTURER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE LOGISTIQUE (12 points)

### ANNEXE 2.1 – Trois besoins de données (note de M. Yannick SORVANDE, directeur des systèmes d'information, au directeur (à la directrice) administratif et financier, avril 2029)

Trois directions me demandent, chacune, « une base de données » pour 2030. Ce sont trois besoins de nature différente ; je souhaite que nous choisissions pour chacun l'architecture adaptée, et que ces architectures travaillent ensemble.

**Besoin 1 – Un référentiel unique des produits (demandé par la direction des achats et la direction de l'offre)**

- Le catalogue de DORMENAC Distribution, tenu dans le progiciel de gestion du négoce, compte 140 000 références : c'est l'offre du groupe. Le progiciel d'HALDREVIN en tient 45 000 : environ 36 000 (80 %) désignent des produits également au catalogue de DORMENAC Distribution, mais sous d'autres codes, d'autres libellés et d'autres familles ; les 9 000 autres (20 %) sont des produits que leurs fabricants ne fabriquent plus, restés actifs dans le progiciel de la filiale.
- Les 650 fabricants envoient leurs données (prix publics, caractéristiques techniques, poids et dimensions, photos, notices) dans des formats différents : environ 150 utilisent un format commun à la profession ; les 500 autres envoient des tableurs de présentations diverses ou des catalogues à lire et à ressaisir.
- Environ 8 000 fiches de produits sont créées ou modifiées chaque mois. Les acheteurs créent les références dans le progiciel avec leur prix ; l'équipe du commerce en ligne ajoute ses propres descriptions et photos dans l'outil du site.
- Sur les 140 000 fiches, 42 000 (30 %) n'ont ni poids ni dimensions, et beaucoup n'ont pas les caractéristiques techniques que les installateurs cherchent en ligne (puissance, tension, diamètre de raccordement).

**Besoin 2 – L'analyse des ventes et des marges sur cinq ans (demandée par la direction administrative et financière et la direction commerciale)**

- La directrice générale veut suivre les ventes et les marges commerciales par agence, par famille de produits et par client, mois par mois, sur les cinq dernières années (2024 à 2028), et comparer les agences d'HALDREVIN à celles de DORMENAC Distribution.
- Le groupe facture environ 6 millions de lignes de vente par an, soit environ 30 millions sur cinq ans.
- L'outil décisionnel ne lit que le mois en cours et le mois précédent, directement dans le progiciel de négoce ; il ne lit pas le progiciel d'HALDREVIN. Pour le reste, deux contrôleurs de gestion font des extractions des deux progiciels et les rapprochent dans des tableurs : ils y passent huit jours par mois, et deux directions présentent rarement le même chiffre d'affaires pour la même famille de produits.

**Besoin 3 – Les données des opérations logistiques (demandées par Mme Laure ABRESSAC, directrice de la logistique)**

- Les automates de la plateforme logistique produisent environ 3 millions d'événements par jour (passages de bacs, pesées, arrêts et alertes des convoyeurs).
- Les terminaux des 120 chauffeurs-livreurs envoient leur position toutes les 30 secondes pendant les tournées, soit environ 150 000 positions par jour, et enregistrent environ 1 500 preuves de livraison par jour (heure d'arrivée, signature, photo du matériel déposé).
- Depuis 2028, les installateurs peuvent joindre à leurs commandes en ligne des photos du chantier (accès, emplacement prévu du matériel) : environ 2 000 photos par jour, en forte hausse.
- Mme ABRESSAC veut conserver ces données pour les explorer : repérer les causes des retards, les chantiers difficiles d'accès, les arrêts des automates, et préparer la livraison en moins de trois heures. Elle ne sait pas encore quelles analyses seront utiles. Aujourd'hui, ces données restent chacune dans son logiciel et ne sont jamais rapprochées des commandes ni des produits.

Aucun nom de produit ni de logiciel, aucun modèle de données, aucune requête, aucun détail technique des échanges, aucune option d'hébergement et aucun chiffrage du projet ne sont attendus.

### ANNEXE 2.2 – Le pilote « libre-service élargi et retrait en casiers » (extraits de la présentation de M. Stéphane CORVALEC, directeur commercial, au comité de direction, et résultats du pilote, avril 2029)

**A. Le pilote**

En octobre 2027, la direction commerciale a lancé un pilote dans 20 des 88 agences : un libre-service agrandi, et des casiers installés devant l'agence, où les installateurs retirent à toute heure le matériel commandé en ligne. Les 20 agences pilotes ont été choisies par la direction commerciale parmi des agences volontaires : 16 sont situées dans une grande agglomération (contre 15 des 50 autres agences de DORMENAC Distribution) ; 12 ont été ouvertes ou rénovées entre 2024 et 2026 (contre 5 des 50 autres). Les 18 agences d'HALDREVIN ne sont pas comparées : leurs ventes sont tenues dans un autre progiciel.

**B. Les résultats (2028 par rapport à 2026, année précédant le pilote)**

| Indicateur | 20 agences pilotes | 50 autres agences de DORMENAC Distribution |
|---|---|---|
| Chiffre d'affaires de l'agence (ventes au comptoir et commandes retirées à l'agence ou en casiers) | 70 M€ en 2026, 80 M€ en 2028 (+ 14 %) | 150 M€ en 2026, 159 M€ en 2028 (+ 6 %) |
| dont agences d'une grande agglomération | 16 agences : 60 M€, puis 69 M€ (+ 15 %) | 15 agences : 50 M€, puis 56 M€ (+ 12 %) |
| dont autres agences | 4 agences : 10 M€, puis 11 M€ (+ 10 %) | 35 agences : 100 M€, puis 103 M€ (+ 3 %) |
| Nombre de clients actifs de l'agence | + 12 % | + 3 % |
| Panier moyen | + 2 % | + 3 % |
| Part des commandes retirées en casiers en 2028 | 9 % | sans objet |

Part des commandes des agences pilotes retirées en casiers, par trimestre :

| 2027 T4 | 2028 T1 | 2028 T2 | 2028 T3 | 2028 T4 | 2029 T1 |
|---|---|---|---|---|---|
| 3 % | 6 % | 8 % | 10 % | 12 % | 13 % |

Moment du retrait en casiers en 2028 : pendant les heures d'ouverture de l'agence (de 7 h à 18 h du lundi au vendredi, de 7 h à midi le samedi), 40 % ; avant 7 h, 35 % ; après 18 h, le samedi après-midi et le dimanche, 25 %.

**C. Extraits de la présentation de M. Stéphane CORVALEC**

- « Je commence par le chiffre qui résume tout : + 40 % de chiffre d'affaires à l'agence pilote de Vernistal-Est. »
- « Je vous présente les 12 agences pilotes dont le chiffre d'affaires a progressé de plus de 10 % ; les 8 autres ont connu des difficultés locales, travaux de voirie ou départ d'un vendeur, qui ne disent rien du concept. »
- « Le pilote a fait gagner huit points de croissance. Je propose de l'étendre aux 88 agences en 2030, HALDREVIN comprise. »

Aucun calcul statistique, aucune tarification et aucun calcul de rentabilité ne sont attendus.

### ANNEXE 2.3 – Cinq situations sur les données (extraits de comptes rendus de réunions de direction, janvier à avril 2029)

1. **Les camions mal chargés** : le logiciel de gestion des tournées calcule le chargement de chaque camion à partir du poids et des dimensions des produits. Quand ces données manquent, il retient des valeurs par défaut. Au premier trimestre 2029, environ 400 livraisons ont été reportées au lendemain parce que le matériel ne tenait pas dans le camion prévu. Les acheteurs disent que ces données « ne sont pas leur travail » ; la logistique constate les erreurs sans pouvoir corriger les fiches.
2. **Les positions des chauffeurs** : le logiciel de gestion des tournées conserve toutes les positions des chauffeurs-livreurs depuis 2026. Elles servent à annoncer aux installateurs l'heure d'arrivée du camion. Personne n'a fixé leur durée de conservation, et elles sont consultables par tous les agents d'exploitation de la plateforme et par les 70 agences de DORMENAC Distribution.
3. **L'export des prix nets** : en janvier 2029, la veille de sa démission, un technico-commercial a exporté du logiciel de gestion de la relation client la liste de ses 250 clients, avec leurs prix nets négociés ; il a rejoint un distributeur concurrent. Chacun des 140 technico-commerciaux peut consulter et exporter les prix nets de tous les clients du groupe.
4. **Les données de vente convoitées** : un fabricant de pompes à chaleur et un fabricant de matériel électrique proposent de payer, chaque trimestre, le détail des ventes de leurs produits par client installateur (nom de l'entreprise, quantités, commune du chantier). Beaucoup de ces installateurs sont des artisans qui exercent en nom propre. La direction des achats y voit « une recette facile ».
5. **Les données d'HALDREVIN** : depuis le rachat, les clients, les produits et les prix d'HALDREVIN restent dans le progiciel de la filiale, et personne au groupe n'en répond. Environ 4 000 clients d'HALDREVIN sont aussi clients de DORMENAC Distribution, avec d'autres codes et d'autres conditions. Quand le contrôle de gestion demande une donnée, l'équipe informatique de la filiale répond « selon ses disponibilités ».

Le groupe n'a aucune instance consacrée aux données : chaque direction décide seule pour les applications qu'elle utilise.

Aucune analyse juridique, aucun droit de la concurrence et aucune évaluation financière des données ne sont attendus.

### ANNEXE 2.4 – Le tableau de bord de la logistique et des livraisons (extrait du tableau de bord mensuel et constats de Mme Laure ABRESSAC, directrice de la logistique, avril 2029)

**A. Les indicateurs du tableau de bord**

| Indicateur | Définition | Cible (fixée en 2024) | Moyenne de 2028 |
|---|---|---|---|
| Taux de service de la plateforme | lignes de commande préparées complètes / lignes commandées | 95 % | 97 % |
| Livraisons à l'heure | camions partis de la plateforme à l'heure prévue / camions partis | 90 % | 96 % |
| Commandes livrées complètes | commandes livrées sans produit manquant / commandes livrées | 92 % | 93 % |
| Coût moyen d'une livraison | coûts de la logistique des livraisons / nombre de livraisons | 60 € | 58 € |
| Réclamations sur les livraisons | réclamations des installateurs / 1 000 livraisons | 10 | 12 |

**B. Constats**

- Le tableau de bord a été créé en 2024, avant l'automatisation de la plateforme ; ses indicateurs et ses cibles n'ont jamais été revus.
- Il ne porte que sur la plateforme de Vernistal et les livraisons de DORMENAC Distribution : l'entrepôt et les livraisons d'HALDREVIN n'y figurent pas.
- Le groupe livre environ 1 500 commandes par jour sur les chantiers. En 2028, la moitié des réclamations sur les livraisons portaient sur un camion arrivé en retard sur le chantier. Un relevé fait en mars 2029 à partir des preuves de livraison horodatées montre que 80 % des camions sont arrivés sur le chantier dans le créneau annoncé à l'installateur, alors que l'indicateur « livraisons à l'heure » affiche 96 %.
- Depuis janvier 2029, la livraison en moins de trois heures est proposée à l'essai dans deux agglomérations ; aucun indicateur ne la mesure.
- Rien n'est mesuré sur l'empreinte environnementale des livraisons, alors que les terminaux des chauffeurs enregistrent les tournées.
- Le tableau de bord est envoyé par courriel le 10 de chaque mois au comité de direction et aux responsables d'agence. Aucune réunion ne l'examine ; aucune action n'est décidée ni suivie à partir de ses chiffres.

Aucune analyse d'écarts, aucune refacturation et aucun calcul de coût ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des installateurs et de leurs salariés, des particuliers chez qui ont lieu les chantiers et des salariés du groupe (dont les positions des chauffeurs) sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; les données d'un artisan qui exerce en nom propre sont des données personnelles |
| Monétisation des données personnelles | publication de l'autorité de contrôle française du 17 novembre 2025 sur la monétisation des données personnelles | céder un droit de propriété sur ses données personnelles n'est pas possible dans le cadre légal actuel : une donnée personnelle n'est pas une marchandise |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | la qualité d'une donnée s'apprécie selon des critères, dont l'exactitude, la complétude, l'unicité, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les données de référence et les données maîtres, les entrepôts de données et l'informatique décisionnelle) autour de la gouvernance des données ; on y associe les rôles de propriétaire et d'intendant des données |
| Amélioration continue | roue de Deming (planifier, faire, vérifier, agir), notion de cours | un dispositif de pilotage se revoit en boucle : on fixe les objectifs et les indicateurs, on les met en œuvre, on mesure leur utilité et leurs résultats, puis on ajuste les indicateurs, les cibles et les actions |

Aucune analyse juridique n'est attendue.

### Travail à faire

Le groupe DORMENAC décrit ses produits dans deux catalogues incomplets, analyse ses ventes par extractions et laisse dormir les données de sa logistique ; son directeur commercial veut généraliser un pilote sur la foi de résultats choisis ; aucune règle ne dit qui répond des données, combien de temps on les garde ni à qui on peut les vendre ; le tableau de bord de la logistique affiche de bons résultats que démentent les arrivées sur les chantiers. La directrice générale vous demande d'architecturer, d'analyser et de gouverner les données du groupe et de piloter la performance de sa logistique. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les architectures des données du groupe (4 points)**

Présentez l'entrepôt de données, le lac de données, l'architecture hybride (*lakehouse*) et le référentiel de données maîtres, et comparez-les selon quatre critères : leur finalité, la nature des données qu'ils accueillent, le moment où la structure des données est définie et leurs exigences de gouvernance. Retenez ensuite, à partir de l'annexe 2.1, l'architecture adaptée à chacun des trois besoins, en justifiant chaque choix par les données de l'annexe. Montrez enfin comment ces architectures s'articulent et indiquez celle qui doit être mise en place en premier. Aucun nom de produit, aucun modèle de données, aucune requête et aucun chiffrage du projet ne sont attendus.

**2.2 – Le diagnostic du pilote d'agences (3,5 points)**

Présentez les règles de choix d'une représentation visuelle et les biais qui menacent un diagnostic. Choisissez ensuite, à partir de l'annexe 2.2, une représentation pour chacun des trois messages suivants destinés au comité de direction, en justifiant votre choix : la croissance du chiffre d'affaires des agences pilotes comparée à celle des autres agences, à type d'agence comparable ; la montée du retrait en casiers depuis le lancement du pilote ; la répartition des retraits en casiers selon le moment de la journée. Rédigez enfin un diagnostic argumenté du pilote, qui relève deux biais de la présentation du directeur commercial, distingue corrélation et causalité et conclut sur sa proposition de généralisation. Aucun calcul statistique n'est attendu.

**2.3 – La gouvernance stratégique de la donnée (2 points)**

Présentez les composantes d'une gouvernance stratégique de la donnée. Proposez ensuite, à partir des annexes 2.3 et 2.5, la gouvernance des données du groupe : ses principes, ses instances et ses rôles, puis une mesure appliquée au cas pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation et le cycle de vie des données. Aucune analyse juridique et aucune évaluation financière des données ne sont attendues.

**2.4 – La revue du tableau de bord de la logistique (2,5 points)**

Présentez la revue d'un dispositif de pilotage et la roue de Deming. Relevez ensuite, à partir de l'annexe 2.4, quatre faiblesses du tableau de bord de la logistique et des livraisons. Proposez les étapes de sa revue selon la roue de Deming (une action par étape), la façon dont ses cibles seront révisées, et un nouvel indicateur défini par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)

### ANNEXE 3.1 – L'audit flash des stocks en agence (notes de travail de Mme Solène BRIZARDEL, auditrice interne du groupe, avril 2029)

**A. Le périmètre et la méthode**

L'audit flash porte sur les stocks des 70 agences de DORMENAC Distribution, gérés dans le progiciel de gestion du négoce ; les 18 agences d'HALDREVIN, qui utilisent un autre progiciel, seront auditées en 2030. J'ai visité dix agences en mars 2029 et examiné les extractions du progiciel pour l'année 2028.

**Un point fort** : à la plateforme logistique de Vernistal, les automates tiennent un inventaire permanent ; les écarts entre le stock compté et le stock enregistré y portent sur moins de 0,5 % des références.

**B. Mes observations, dans l'ordre de mes visites**

- **Observation 1 – Des inventaires tournants abandonnés** : la procédure de 2027 demande à chaque agence de compter chaque mois 200 références tirées au hasard par le progiciel. En 2028, seules 35 des 70 agences ont fait tous leurs comptages ; dix n'en ont fait aucun. Les responsables d'agence invoquent le manque de temps aux heures d'affluence.
- **Observation 2 – Des ajustements de stock libres** : les quelque 600 vendeurs des agences peuvent tous saisir un ajustement de stock, c'est-à-dire corriger la quantité en stock d'une référence dans le progiciel, sans motif obligatoire ni validation. En 2028, environ 48 000 ajustements ont été saisis ; trois sur quatre diminuent le stock, pour environ 1,6 M€ au prix d'achat. Personne ne revoit les ajustements, et le progiciel n'en produit aucun état.
- **Observation 3 – Des transferts qui ne concordent pas** : la plateforme expédie environ 40 000 lignes de transfert par mois vers les agences. Le logiciel de la plateforme enregistre la quantité expédiée ; une interface quotidienne la transmet au progiciel, où l'agence enregistre la quantité reçue. En mars 2029, 800 lignes présentaient une quantité reçue différente de la quantité expédiée ; l'agence corrige alors la quantité à la main, sans que la plateforme en soit informée. Personne ne rapproche les totaux expédiés et reçus.
- **Observation 4 – Des retours de matériel remis en rayon sans contrôle** : le vendeur qui reçoit un matériel rapporté par un installateur l'enregistre lui-même, rembourse le client et remet l'article en rayon, sans lien obligatoire avec la vente d'origine ni contrôle de son état. Dans les dix agences visitées, 30 des 300 retours examinés ne correspondaient à aucune vente au client, et 20 articles remis en rayon étaient incomplets.
- **Observation 5 – Des comptes d'anciens salariés toujours actifs** : sur environ 1 000 comptes actifs du progiciel de négoce, 80 appartiennent à des salariés qui ont quitté le groupe ; 5 ont servi après le départ de leur titulaire, notamment pour saisir des ajustements de stock. Les agences signalent les départs à la direction des systèmes d'information « quand elles y pensent ».
- **Observation 6 – Une démarque inconnue en forte hausse** : la démarque inconnue (stock enregistré dans le progiciel mais introuvable lors du comptage de fin d'année) des 70 agences est passée d'environ 1,5 M€ en 2026 à 2,0 M€ en 2027, puis 3,0 M€ en 2028. Dix agences en concentrent la moitié ; neuf d'entre elles figurent aussi parmi les dix agences qui saisissent le plus d'ajustements de stock.

**C. La demande du président**

M. Édouard DORMENAC : « Je veux une page, pas un rapport : ce qui est grave, ce que l'on fait, qui le fait et pour quand. Je la lirai avant le comité de direction de juin 2029. »

Aucune règle comptable, aucune écriture, aucun audit légal et aucune norme d'audit ne sont attendus.

### ANNEXE 3.2 – Le registre des prix dérogatoires (note de M. Philippe GANDRELOT, directeur des achats, et proposition de la jeune entreprise TRESSALYS, avril 2029)

**A. Le circuit des prix dérogatoires**

1. Pour un chantier important (par exemple quarante pompes à chaleur pour une résidence), un installateur demande à son agence un prix spécial.
2. L'agence transmet la demande au fabricant, par courriel ou sur le portail propre au fabricant.
3. Le fabricant accorde au groupe un prix d'achat réduit pour ce chantier, pour des quantités et une durée limitées : c'est l'accord de prix dérogatoire.
4. L'agence vend le matériel à l'installateur au prix convenu.
5. Chaque mois, la direction des achats demande au fabricant le remboursement de la différence entre le prix d'achat habituel et le prix accordé, pour les quantités vendues.

**B. Les constats de la direction des achats (2028)**

- Environ 10 000 accords de prix dérogatoires ont été conclus avec 180 fabricants ; les dix premiers fabricants représentent 60 % des accords.
- Les demandes de remboursement ont atteint environ 12 M€ ; environ 11 M€ ont été remboursés sans contestation. Les fabricants ont contesté environ 1 M€ (accord introuvable, quantités supérieures à celles accordées, vente hors de la durée de l'accord) ; environ 400 k€ ont été abandonnés faute de pouvoir produire l'accord. Le remboursement intervient en moyenne 75 jours après la demande.
- Les accords sont conservés dans les messageries des agences, sur les portails de trente fabricants et dans des tableurs ; trois gestionnaires de la direction des achats les rapprochent à la main des ventes.
- Le progiciel de négoce comporte une fonction de gestion des accords de prix dérogatoires (numéro d'accord, quantités, durée, rattachement de chaque vente à l'accord), que le groupe n'a jamais mise en service. La direction des systèmes d'information estime sa mise en service à environ 60 k€, puis 10 k€ par an, et peut y ajouter un échange mensuel de fichiers avec les fabricants qui le souhaitent.
- M. GANDRELOT : « Un registre infalsifiable partagé avec les fabricants réglerait tous nos litiges. »

**C. La proposition de TRESSALYS**

- **Le principe** : un registre distribué à permission, partagé entre DORMENAC et les fabricants. Le fabricant y inscrit chaque accord ; le groupe y inscrit chaque vente au prix dérogatoire ; une règle automatique calcule le montant à rembourser, visible des deux parties. Chaque inscription est horodatée, chaînée aux précédentes et ne peut plus être modifiée ; elle est validée par les nœuds des participants, tous identifiés, sans calcul intensif.
- **Les nœuds** : TRESSALYS exploiterait, sur ses propres serveurs, les nœuds des fabricants qui ne souhaitent pas en installer.
- **Le contenu inscrit** : l'accord complet, avec le nom de l'installateur, l'adresse du chantier, les références, les quantités et les prix.
- **Les coûts pour le groupe** : un abonnement de 150 k€ par an ; la direction des systèmes d'information estime à environ 90 k€ le raccordement du registre au progiciel de négoce ; chaque fabricant paierait son propre raccordement.
- **L'accueil des fabricants** : trois des 180 fabricants se sont déclarés intéressés ; ils représentent environ 5 % des accords. Les deux premiers fabricants de pompes à chaleur ont refusé : ils préfèrent leur propre portail.

Aucun droit de la concurrence, aucune règle comptable, aucun développement de chaîne de blocs et aucun jeton ne sont attendus.

### ANNEXE 3.3 – Cinq situations à risque (relevé de la direction des systèmes d'information, avril 2029)

**A. Les situations**

| N° | Situation | Faits |
|---|---|---|
| S1 | Des courriels qui imitent le groupe | De février à avril 2029, trois vagues de courriels reprenant le logo du groupe et la signature de responsables d'agence, envoyés depuis une adresse proche de celle du groupe, ont demandé aux installateurs de régler leurs factures sur « notre nouveau compte bancaire ». Ces courriels citaient des commandes réelles. Soixante installateurs les ont signalés ; sept ont payé, pour environ 210 k€ au total, et demandent au groupe de supporter leur perte. On ignore comment les fraudeurs ont obtenu les données des commandes. |
| S2 | Le rançongiciel d'HALDREVIN | Du lundi 16 au jeudi 19 octobre 2028, un rançongiciel a chiffré les serveurs d'HALDREVIN : ses 18 agences n'ont pu vendre qu'au comptoir, sur papier, pendant quatre jours ; les livraisons sur les chantiers ont été arrêtées, pour une perte de chiffre d'affaires estimée à environ 0,6 M€. Les sauvegardes, sur un serveur du même réseau, avaient été chiffrées elles aussi ; la dernière copie exploitable datait de neuf jours, et les commandes ont été ressaisies à partir des documents papier. En mai 2029, les sauvegardes d'HALDREVIN sont toujours sur le même réseau que ses serveurs, et ce réseau est relié à celui du groupe depuis 2027. L'enquête n'a pas permis de savoir si des données avaient été copiées. |
| S3 | L'assistant d'IA générative des vendeurs | Selon une enquête de mars 2029 auprès de 300 vendeurs et technico-commerciaux, un sur trois utilise chaque semaine, avec un compte personnel gratuit, un assistant d'IA générative grand public pour rédiger des devis et des courriels. Ils y collent les prix nets, le nom et les coordonnées des installateurs, parfois l'adresse du chantier et le nom du particulier. Les conditions du service prévoient que les contenus saisis peuvent servir à l'améliorer. En mars 2029, un devis indiquait une puissance de pompe à chaleur inventée par l'assistant ; l'installateur l'a relevée avant la commande. Le groupe ne fournit ni n'encadre aucun outil d'IA. |
| S4 | La fin du support du progiciel de négoce | En janvier 2029, l'éditeur du progiciel de négoce a annoncé qu'il ne fournirait plus aucun correctif, y compris de sécurité, pour la version utilisée par le groupe après le 31 décembre 2031. Le passage à la version courante est en préparation. Selon l'éditeur, un tel passage dure environ deux ans, et un projet sur trois dépasse son calendrier de plus d'un an. |
| S5 | Un prix erroné sur le site de commande | Le mardi 10 avril 2029, à la suite de l'import d'un tableur de tarifs mal formé, une borne de recharge a été affichée sur le site et l'application de commande en ligne au dixième de son prix pendant six heures : 90 commandes ont été passées, pour un manque à gagner d'environ 60 k€, et le directeur commercial a décidé de les honorer. L'erreur a été découverte grâce à l'appel d'un installateur. Deux erreurs de prix plus courtes s'étaient déjà produites en 2028. Les tarifs importés ne font l'objet d'aucun contrôle de vraisemblance. |

**B. L'échelle de cotation des risques du groupe**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | rare : non attendu dans les trois prochaines années | faible : gêne interne, sans effet pour les clients |
| 2 | possible : pourrait se produire dans les trois prochaines années | modéré : quelques clients touchés, perte inférieure à 100 k€ |
| 3 | probable : déjà arrivé dans le groupe, ou attendu dans l'année | grave : de nombreux clients touchés, perte de 100 k€ à 1 M€, ou atteinte à des données personnelles |
| 4 | quasi certain : se produit déjà, plusieurs fois par an ou de façon continue | critique : activité de nombreuses agences arrêtée ou réduite à un mode dégradé plus d'une journée, ou perte supérieure à 1 M€ |

Le niveau de risque est le produit de la probabilité et de l'impact : **zone rouge** de 9 à 16 (à traiter sans délai), **zone orange** de 4 à 8 (à traiter dans l'année), **zone verte** de 1 à 3 (à surveiller).

Aucune qualification pénale, aucune sanction, aucun test technique de sécurité et aucun paramétrage d'équipement ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – Le réseau et les accès (description par M. Yannick SORVANDE et extrait résumé de la doctrine Zero Trust, avril 2029)

**A. L'architecture actuelle**

| Élément | Description |
|---|---|
| Réseau | un réseau unique relie les 70 agences de DORMENAC Distribution, la plateforme logistique automatisée et le siège : depuis n'importe quel poste d'agence, on peut joindre les serveurs du siège et les automates de la plateforme ; le réseau d'HALDREVIN (18 agences et entrepôt) y est relié depuis 2027, sans séparation ; en octobre 2028, le rançongiciel d'HALDREVIN ne s'est pas propagé au groupe parce que la liaison était coupée ce jour-là pour maintenance |
| Postes de comptoir | environ 350 postes, ouverts le matin par une session commune à l'agence ; chaque vendeur doit ensuite se connecter au progiciel de négoce par son identifiant et son mot de passe, mais, aux heures d'affluence, les vendeurs restent souvent sous l'identifiant du premier arrivé ; aucun second facteur |
| Technico-commerciaux itinérants | 140 ordinateurs portables, non chiffrés, qui contiennent les prix nets et les coordonnées de leurs clients ; accès au logiciel de gestion de la relation client et au progiciel de négoce depuis n'importe quel réseau, par identifiant et mot de passe ; quatre portables volés en 2028 |
| Chauffeurs-livreurs | 120 terminaux, sans code de verrouillage, qui affichent la tournée, l'adresse des chantiers, le nom et le téléphone des installateurs et les photos des livraisons ; six terminaux perdus ou volés en 2028 |
| Installateurs clients | environ 9 000 entreprises clientes commandent en ligne ; un seul compte par entreprise, protégé par un identifiant et un mot de passe, souvent partagé entre le dirigeant et ses salariés ; il donne accès aux prix nets, à l'historique des commandes et aux adresses des chantiers ; en mars 2029, un installateur a découvert douze commandes passées sur son compte par un ancien salarié et livrées sur un autre chantier |
| Télémaintenance des automates | l'éditeur des automates de la plateforme dispose d'un accès permanent, de jour comme de nuit, par un compte unique partagé par tous ses techniciens ; personne ne sait qui se connecte, ni quand ; par le réseau unique, cet accès permet aussi de joindre les serveurs du siège |
| Devis | environ 25 000 devis par an, souvent de plusieurs dizaines de milliers d'euros pour les pompes à chaleur, sont envoyés par courriel en PDF et acceptés par une simple réponse « bon pour accord » ; en 2028, 40 litiges ont porté sur la version, les quantités ou les prix d'un devis accepté |

**B. La doctrine Zero Trust (résumé, par la direction des systèmes d'information, de l'avis de l'ANSSI de 2021)**

- Être dans le réseau de l'entreprise ne donne droit à aucune confiance : un utilisateur, un équipement ou un flux n'est pas réputé sûr du fait de sa place.
- Chaque accès à une ressource est décidé au cas par cas, selon l'identité vérifiée de l'utilisateur, l'état de son équipement et le contexte de la demande, pour le seul besoin, puis il reste surveillé.
- Le système est découpé en zones dont les échanges sont restreints et contrôlés.
- Il s'agit d'un cadre d'architecture qui se met en place par étapes, et non d'un produit ; il s'ajoute à la défense en profondeur sans la remplacer.

**C. La demande de M. Yannick SORVANDE**

« Aujourd'hui, une session de comptoir, un terminal oublié dans un camion ou l'accès d'un technicien de l'éditeur des automates suffit pour aller partout. Je veux que chaque accès soit vérifié, sans ralentir le comptoir à 7 heures du matin. »

Aucun paramétrage d'équipement, aucun test technique de sécurité et aucune démarche de certification ne sont attendus.

### ANNEXE 3.5 – Le regroupement des salles informatiques et deux projets (note de M. Yannick SORVANDE, avril 2029)

**A. Les deux salles informatiques**

Le groupe exploite deux salles : celle du siège, créée en 2008 (60 serveurs), et celle d'HALDREVIN (25 serveurs). Leur refroidissement, par des climatiseurs anciens à remplacer avant 2031, est très énergivore : pour 100 kWh consommés par les serveurs, la salle du siège en consomme environ 100 de plus pour le refroidissement et l'alimentation (indicateur d'efficacité énergétique, ou PUE, d'environ 2). La moitié des 85 serveurs a moins de cinq ans. Je propose de regrouper les deux salles en 2030 et j'ai étudié trois options.

| Critère | Option 1 – Salle du siège modernisée | Option 2 – Centre de données régional en colocation | Option 3 – Nuage public d'un grand fournisseur |
|---|---|---|---|
| Principe | regroupement des deux salles au siège, refroidissement remplacé | serveurs du groupe installés dans un centre de données situé à 50 km de Vernistal, exploité par une entreprise régionale | applications déplacées dans le nuage d'un grand fournisseur dont le siège est hors de l'Union européenne |
| PUE annoncé | 1,6 | 1,3 | 1,2 (moyenne annoncée par le fournisseur pour l'ensemble de ses centres) |
| Électricité | contrat actuel, sans engagement sur son origine | électricité bas-carbone garantie par contrat | origine variable selon les centres ; engagement global du fournisseur, sans données propres au groupe |
| Chaleur dégagée | rejetée dans l'air | récupérée pour alimenter le réseau de chaleur d'un quartier voisin | rejetée, sauf dans certains centres |
| Serveurs existants | les plus récents conservés | les plus récents conservés | tous arrêtés, sans réemploi prévu |
| Continuité | un seul site | deux salles séparées dans le centre ; la salle du siège, réduite, peut servir de secours | plusieurs centres dans le même pays |
| Localisation des données | en France, dans les locaux du groupe | en France, chez un prestataire établi en France ; accès aux serveurs réservé au groupe | dans un autre pays de l'Union européenne ; fournisseur soumis aussi au droit de son pays d'origine |
| Dépendance | aucune | contrat de cinq ans ; serveurs propriété du groupe | outils propres au fournisseur ; données sortantes facturées |
| Progiciel de négoce | inchangé | inchangé | version actuelle non prise en charge par son éditeur dans ce nuage |
| Coût (ordre de grandeur) | 1,2 M€ de travaux, puis 0,3 M€ par an | 0,3 M€ de déménagement, puis 0,4 M€ par an | 0,4 M€ de migration, puis 0,5 à 0,7 M€ par an selon l'usage |
| Délai | 12 mois | 6 mois | 18 mois |

**B. L'assistant de l'outil de dimensionnement**

L'outil de dimensionnement en préparation calculera la puissance des installations selon les règles de calcul de la profession. La direction de l'offre veut y ajouter un assistant conversationnel qui aide l'installateur à décrire le logement et à choisir le matériel. Deux modèles ont été essayés sur les mêmes 1 000 questions de technico-commerciaux.

| | Grand modèle généraliste | Modèle spécialisé plus petit |
|---|---|---|
| Fourniture | service en ligne d'un grand fournisseur, facturé à la question | modèle adapté aux notices des fabricants et aux règles de dimensionnement, hébergé avec les serveurs du groupe |
| Réponses justes à l'essai | 85 % | 90 % |
| Questions sans rapport avec le dimensionnement | il répond à tout | il ne répond qu'au dimensionnement et aux produits du groupe |
| Électricité consommée par réponse à l'essai | environ dix fois celle du modèle spécialisé | référence |
| Données des logements | transmises au fournisseur | conservées dans le système d'information du groupe |
| Coût annoncé pour un million de questions par an | 150 k€ par an | 200 k€ de mise en place, puis 60 k€ par an |

**C. Le catalogue en ligne**

- Les 140 000 références du catalogue en ligne sont illustrées par environ 1,1 million d'images en haute définition (huit par référence en moyenne) et 20 000 vidéos ; la direction de l'offre veut une vidéo en très haute définition pour chaque pompe à chaleur.
- Les images sont envoyées en pleine résolution, y compris aux téléphones : une page de produit pèse en moyenne 8 Mo et met environ 10 secondes à s'afficher en réseau mobile sur un chantier, alors que 70 % des consultations se font depuis un téléphone.
- La moitié des références n'a été consultée aucune fois en 2028.
- Les images et les vidéos sont conservées en trois copies (site, application, sauvegarde) ; leur volume atteint 60 To et augmente d'environ 30 % par an.

**D. La demande de la directrice générale**

Mme Agnès FALCORANE veut, pour le quatrième objectif de « Cap Chantier 2032 », une trajectoire du système d'information en trois étapes jusqu'en 2032, suivie par des indicateurs.

Aucun calcul d'émissions et aucun calcul de rentabilité ne sont attendus ; aucun assujettissement à un cadre n'est à déterminer.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des installateurs et de leurs salariés, des particuliers chez qui ont lieu les chantiers (adresse, photos) et des salariés du groupe sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; la protection des données est prise en compte dès la conception d'un projet ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement ; une violation de données présentant un risque pour les personnes est notifiée à l'autorité de contrôle dans les 72 heures |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué…) ; ce n'est pas une norme d'exigences |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, mesure de l'efficacité, amélioration continue ; ses mesures couvrent notamment le contrôle des accès, l'authentification, la cryptographie, la sauvegarde, la sécurité des réseaux et les relations avec les fournisseurs |
| Appréciation des risques numériques | EBIOS Risk Manager, méthode de l'ANSSI, version 1.5 (2024) | méthode qui apprécie et traite les risques numériques en cinq ateliers : cadrage et socle de sécurité, sources de risque et objectifs visés, scénarios stratégiques (dont l'écosystème : partenaires, prestataires, clients), scénarios opérationnels, traitement du risque |
| Architecture de confiance | « Le modèle Zero Trust », avis de l'ANSSI (2021) | cadre d'architecture, et non produit : voir le résumé de l'annexe 3.4 B |
| Services de confiance | règlement (UE) n° 910/2014 (eIDAS), révisé par le règlement (UE) 2024/1183 du 11 avril 2024 (eIDAS 2), en vigueur | cadre européen de l'identification électronique et des services de confiance (signature électronique, cachet électronique, horodatage électronique) ; trois niveaux de signature électronique : simple ; avancée, liée au signataire de manière univoque, qui permet de l'identifier et de détecter toute modification ultérieure du document ; qualifiée, signature avancée créée par un dispositif qualifié et reposant sur un certificat qualifié, équivalente à une signature manuscrite |
| Écoconception des services numériques | référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, expérience utilisateur, contenus, hébergement, algorithmes et IA…) : par exemple, un service utilisable sur des équipements anciens, des contenus adaptés à l'écran qui les affiche, une déclaration d'écoconception |

Aucune analyse juridique n'est attendue.

### Travail à faire

Les stocks des agences s'évaporent sans que personne ne contrôle les ajustements, la direction des achats rêve d'un registre infalsifiable pour ses prix dérogatoires, de faux courriels, un rançongiciel et des assistants d'IA grand public exposent le groupe et ses clients, un simple poste de comptoir donne accès à tout le réseau, et deux salles informatiques énergivores doivent être regroupées au moment où le groupe veut réduire l'empreinte de son système d'information. La directrice générale vous demande d'auditer, de sécuriser et de rendre responsable le système d'information du groupe. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – L'audit flash des stocks en agence (2,5 points)**

Présentez les techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse. Hiérarchisez ensuite, à partir de l'annexe 3.1, les six observations de l'auditrice interne en justifiant votre classement, puis rédigez le diagnostic de trois d'entre elles, en précisant pour chacune le constat, le risque, la recommandation, la priorité et l'échéance. Rédigez enfin la note de synthèse d'une page demandée par le président, en vingt lignes au plus.

Aucune règle comptable, aucune écriture, aucun audit légal et aucune norme d'audit ne sont attendus.

**3.2 – Un registre distribué des prix dérogatoires ? (1 point)**

Présentez les critères d'analyse de la valeur ajoutée d'un projet de registre distribué (chaîne de blocs). Appréciez ensuite, à partir des annexes 3.2 et 3.6, le besoin réel auquel répondrait le registre proposé par TRESSALYS, proposez une alternative centralisée, relevez deux limites ou coûts du projet et donnez votre recommandation.

Aucun développement de chaîne de blocs, aucun jeton et aucune règle comptable ne sont attendus.

**3.3 – Les risques du système d'information (3,5 points)**

Présentez une typologie des risques liés au système d'information et la démarche qui permet de les détecter, de les évaluer et de les traiter en intégrant leurs dimensions réglementaires, éthiques et technologiques. Classez ensuite, à partir des annexes 3.3 et 3.6, les cinq situations selon cette typologie, placez-les sur la cartographie probabilité × impact en justifiant chaque cotation, et proposez un traitement pour les trois risques les plus élevés. Indiquez enfin ce que l'intelligence artificielle peut apporter à la détection et au traitement de ces risques, et ses limites.

Aucune qualification pénale, aucune sanction, aucun test technique de sécurité et aucun paramétrage d'équipement ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – L'architecture de confiance du groupe (3,5 points)**

Présentez les principes d'une architecture de confiance : le modèle Zero Trust, l'authentification forte, l'accès conditionnel, la micro-segmentation, le chiffrement et la signature électronique. Proposez ensuite, à partir des annexes 3.4 et 3.6, l'architecture de confiance du groupe : l'authentification adaptée à quatre publics (les vendeurs au comptoir, les technico-commerciaux itinérants, les chauffeurs-livreurs et les installateurs clients), deux règles d'accès conditionnel, la segmentation du réseau, le chiffrement et la signature des devis. Définissez enfin un indicateur d'efficacité de cette architecture par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun paramétrage d'équipement, aucun test technique de sécurité et aucune démarche de certification ne sont attendus.

**3.5 – Une trajectoire de numérique responsable (3,5 points)**

Présentez les leviers d'une stratégie de transition numérique responsable : le choix de l'hébergement, des modèles d'IA frugaux et la sobriété des services numériques. Comparez ensuite, à partir des annexes 3.5 et 3.6, les trois options d'hébergement selon quatre critères de votre choix et retenez-en une. Prenez position, en argumentant, sur le modèle de l'assistant de dimensionnement et sur le catalogue en ligne. Proposez enfin une trajectoire en trois étapes jusqu'en 2032, suivie par deux indicateurs définis chacun par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun calcul d'émissions et aucun calcul de rentabilité ne sont attendus ; aucun assujettissement à un cadre n'est à déterminer.
