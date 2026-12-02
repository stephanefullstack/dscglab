# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 75

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DES CINÉMAS (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 25, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2027. CINÉMAS ALVERDAN est une société par actions simplifiée fondée en 1968 à Varendol, une ville moyenne de l'Ouest, par Lucien ALVERDAN. Elle exploite dix-huit cinémas multiplexes, soit 150 salles, dans des villes moyennes de l'Ouest et du Centre ; cinq d'entre eux, des cinémas indépendants, ont été rachetés en 2025. La famille ALVERDAN détient 80 % du capital et une quarantaine de cadres, réunis dans une société holding, en détiennent 20 %. En 2026, le réseau a accueilli 6,2 millions de spectateurs et réalisé un chiffre d'affaires de 78 M€ ; il employait 900 salariés, dont près de la moitié d'étudiants à temps partiel. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Écrans 2030 », adopté en juin 2027 par le comité stratégique, fixe quatre objectifs. Le premier est de retrouver 7 millions de spectateurs par an d'ici 2030, face aux plateformes de vidéo à la demande, grâce aux formats premium, aux événements et à la carte d'abonnement. Le deuxième est de vendre 60 % des billets en ligne ou sur borne, contre 35 % en 2026, avec une billetterie et une application uniques pour les dix-huit cinémas. Le troisième est d'intégrer pleinement les cinq cinémas rachetés et de sécuriser les ventes et les paiements. Le quatrième est de réduire de 20 % l'énergie consommée par les cinémas. Le système d'information s'est construit cinéma par cinéma : quatre logiciels de billetterie différents, des serveurs dans chaque cinéma et de nombreux tableurs.

Vous êtes directeur (directrice) du numérique et des données de CINÉMAS ALVERDAN depuis septembre 2027, poste créé par le plan, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la présidente, Mme Hélène ALVERDAN. Elle vous demande trois travaux : aligner le système d'information sur « Écrans 2030 » et préparer le passage à la billetterie unique (dossier 1) ; organiser, exploiter et valoriser les données des séances et des spectateurs, et maîtriser les coûts de la vente (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information des cinémas (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CINÉMAS ALVERDAN et chiffres clés

CINÉMAS ALVERDAN est une société par actions simplifiée fondée en 1968 à Varendol, une ville moyenne de l'Ouest, par Lucien ALVERDAN. Elle exploite dix-huit cinémas multiplexes, soit 150 salles, dans des villes moyennes de l'Ouest et du Centre : treize cinémas historiques, dont le premier, à Varendol, et cinq cinémas indépendants rachetés en 2025. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Les cinémas**

| Donnée | Valeur |
|---|---|
| Cinémas | 18 cinémas multiplexes : 13 cinémas historiques et 5 cinémas indépendants rachetés en 2025 |
| Salles | 150 salles, dont 12 salles en format premium (grand écran, son immersif, fauteuils animés) |
| Horaires | cinémas ouverts tous les jours, de 10 h à minuit ; pics de fréquentation le mercredi, jour des sorties de films, et le week-end |
| Équipe d'un cinéma | un directeur (une directrice) de cinéma, un ou deux projectionnistes-techniciens et des équipes d'accueil, de caisse et de confiserie |

**Le capital et la gouvernance**

| Instance | Composition et rôle |
|---|---|
| Associés | la famille ALVERDAN détient 80 % du capital ; une quarantaine de cadres, réunis dans une société holding, en détiennent 20 % |
| Présidente | Mme Hélène ALVERDAN, petite-fille du fondateur |
| Comité stratégique | six membres : quatre membres de la famille ALVERDAN, dont la présidente, un représentant des cadres associés et une personnalité extérieure ; il adopte le plan et le budget ; il a adopté le plan « Écrans 2030 » en juin 2027 |
| Directeur général délégué | M. Régis CALMONDE, chargé de l'exploitation ; les dix-huit directeurs (directrices) de cinéma lui sont rattachés |
| Comité de direction | la présidente, le directeur général délégué et les directeurs (directrices) de la programmation, du marketing et de la relation avec les spectateurs, administratif et financier, des ressources humaines, du patrimoine et des travaux, et du numérique et des données |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Spectateurs | 6,2 millions |
| Séances | environ 250 000 |
| Prix moyen du billet | environ 8,70 € |
| Carte d'abonnement « ALVERDAN Illimité » | 38 000 abonnés à la fin de 2026 |
| Canaux de vente des billets | 35 % en ligne (site et application) ou sur borne ; 65 % en caisse |

**Le chiffre d'affaires 2026 (78 M€)**

| Activité | Montant |
|---|---|
| Billetterie | 54 M€ |
| Confiserie | 16 M€ |
| Publicité à l'écran et privatisations de salles | 8 M€ |

Une part des recettes de billetterie, de l'ordre de la moitié, est reversée aux distributeurs des films. Les dépenses du système d'information se sont élevées à 2,3 M€, soit environ 3 % du chiffre d'affaires.

**L'effectif au 31/12/2026 (900 salariés)**

| Site | Effectif |
|---|---|
| Siège, à Varendol | 70, dont la direction des systèmes d'information (DSI) : 14 personnes |
| Dix-huit cinémas | 830, dont environ 430 étudiants à temps partiel |

**Le système d'information en quelques lignes**

- **Billetterie** : quatre logiciels de billetterie différents : l'un est installé sur un serveur dans chacun des treize cinémas historiques ; les trois autres équipent les cinq cinémas rachetés.
- **Confiserie** : des caisses d'un autre éditeur, non reliées à la billetterie.
- **Vente en ligne** : un site web et une application mobile de réservation, développés par une agence ; des bornes de vente automatiques dans dix cinémas.
- **Projection** : 150 serveurs de projection numérique, un par salle, alimentés par les fichiers des films et les clés de diffusion envoyés par les distributeurs.
- **Cinémas** : écrans d'affichage dynamique dans les halls ; vidéoprotection ; réseau Wi-Fi ouvert aux spectateurs.
- **Siège** : comptabilité, paie et gestion des plannings ; messagerie et bureautique en ligne.
- **Parc** : environ 400 postes de travail et terminaux de caisse.
- **Projet décidé en octobre 2027** : une billetterie unique en mode SaaS, GUICHÈNE, de l'éditeur MORVELIA Solutions, pour les dix-huit cinémas, reliée au site, à l'application, aux bornes et aux caisses de confiserie.

**Organigramme simplifié (novembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | présidence de la société | Mme Hélène ALVERDAN, présidente |
| Présidente | direction générale déléguée, chargée de l'exploitation | M. Régis CALMONDE ; sous son autorité, les dix-huit directeurs (directrices) de cinéma |
| Présidente | direction de la programmation | Mme Odile MARCASSOL |
| Présidente | direction du marketing et de la relation avec les spectateurs | Mme Laetitia BRONVILLE |
| Présidente | direction administrative et financière | M. Hervé MAUGENDRE |
| Présidente | direction des ressources humaines | Mme Sylvie ARCHAMBELLE |
| Présidente | direction du patrimoine et des travaux | M. Pascal DUVERNOIS |
| Présidente | direction du numérique et des données | vous, depuis septembre 2027 (poste créé par le plan « Écrans 2030 ») ; sous votre autorité, la DSI (14 personnes), dirigée par M. Franck LESTOURNEL, responsable de la DSI |

### ANNEXE 3.1 – La projection numérique (demande du comité stratégique et constats de Mme Corinne LOUVENOT, responsable de l'audit interne, novembre 2027)

**A. La demande du comité stratégique (séance du 28 septembre 2027)**

« La projection est le cœur de notre métier : une séance qui ne démarre pas, ce sont des spectateurs remboursés et une soirée gâchée. Le comité veut savoir si la projection numérique fonctionne aussi bien qu'elle le devrait, si elle respecte nos propres règles, nos contrats et les demandes des distributeurs, et qui en répond. Il demande au service d'audit interne une mission sur la projection numérique des dix-huit cinémas, et attend, à sa séance du 13 décembre 2027, une note de synthèse sur les premiers constats et sur la suite de la mission. »

**B. La mission**

- **Équipe** : Mme LOUVENOT, rattachée à la présidente, et deux auditeurs internes venus de la comptabilité et du contrôle de gestion ; aucun d'eux n'est spécialiste de la projection.
- **Calendrier** : prise de connaissance en octobre et novembre 2027 (entretiens au siège, visites de six cinémas) ; travaux dans les cinémas de janvier à mars 2028 ; rapport au comité stratégique en avril 2028.

**C. Les constats de la prise de connaissance**

- **Le parc** : 150 serveurs de projection, un par salle, et leurs projecteurs ; 60 serveurs ont été installés entre 2012 et 2016, 70 entre 2017 et 2021 et 20 depuis 2022. Ils viennent de trois fabricants et fonctionnent avec sept versions différentes de logiciel. Aucune liste à jour des serveurs, de leurs versions et de leurs dates d'installation n'existe au siège. Chaque directeur de cinéma décide lui-même du remplacement d'un serveur ; deux serveurs ont été achetés en 2026 sans que le siège en soit informé.
- **Les films et les clés de diffusion** : les fichiers des films sont reçus des distributeurs par téléchargement (environ 70 %) ou sur un disque livré au cinéma (environ 30 %), puis chargés par le projectionniste-technicien. Chaque film ne peut être projeté qu'avec une clé de diffusion, un fichier propre à un serveur et valable pour une période donnée, que le distributeur envoie par courriel à l'adresse du cinéma. Les distributeurs demandent que les disques leur soient renvoyés ou effacés à la fin de l'exploitation du film ; dans quatre des six cinémas visités, des disques de films sortis depuis plus de six mois étaient rangés en cabine.
- **La maintenance** : les 115 serveurs des treize cinémas historiques sont entretenus depuis 2019 par SCÉNOVALD Maintenance, pour environ 150 k€ en 2026. Le contrat ne fixe ni délai d'intervention ni indicateur ; le prestataire n'envoie aucun rapport, et ses factures sont payées sur le seul visa du directeur de cinéma. Dans les cinq cinémas rachetés, les 35 serveurs sont dépannés au cas par cas, pour environ 30 k€ en 2026. Le délai moyen entre l'appel d'un cinéma et l'arrivée d'un technicien a été d'environ 30 heures en 2026.
- **Les mises à jour et les mots de passe** : les logiciels des serveurs sont mis à jour par le prestataire « lors de ses passages », sans suivi ; 45 serveurs n'ont reçu aucune mise à jour depuis plus de trois ans. Sur 30 serveurs examinés dans les six cinémas visités, 10 s'ouvrent encore avec le mot de passe d'origine du fabricant.
- **Les séances annulées** : en 2026, 300 séances ont été annulées sur environ 250 000, soit un peu plus d'une pour mille : 120 faute de clé de diffusion valide et 180 après une panne d'un serveur ou d'un projecteur. Environ 7 500 spectateurs ont été remboursés ou replacés dans une autre salle ; 40 de ces séances étaient programmées un mercredi de sortie ou un samedi soir. Dans 80 des 120 cas, la clé était arrivée à temps dans la boîte de courriel du cinéma, mais elle n'avait pas été chargée sur le serveur.
- **Les responsabilités** : aucun responsable de la projection n'est désigné au siège. Le responsable de la DSI estime que « la projection relève de l'exploitation » ; le directeur général délégué, qu'« un serveur, c'est de l'informatique ». Aucune règle écrite ne porte sur la projection, en dehors des procédures propres à chaque cinéma.

### ANNEXE 3.2 – Le premier samedi d'un grand film (récit établi par la direction du numérique et des données et note de M. Hervé MAUGENDRE, directeur administratif et financier, novembre 2027)

**A. Le samedi 23 octobre 2027**

- **Le contexte** : la suite très attendue d'un grand film d'animation familial est sortie le mercredi 20 octobre 2027. Pour le samedi 23 octobre, le réseau attendait environ 60 000 spectateurs, trois à quatre fois un jour moyen ; à 14 h, 25 000 billets avaient déjà été vendus en ligne pour la journée.
- **La panne** : de 14 h à 18 h, le site et l'application de réservation ont été indisponibles. Le trafic a atteint environ dix fois celui d'un samedi ordinaire ; le site est hébergé sur un seul serveur loué par l'agence PIXONDRE, qui l'a développé et qui n'intervient que du lundi au vendredi, de 9 h à 18 h. Son dirigeant a été joint à 16 h 30, sur son téléphone personnel ; le site a été rétabli à 18 h. Le site et l'application étant reliés aux quatre logiciels de billetterie, les dix-huit cinémas ont été touchés.
- **Dans les cinémas** : les spectateurs qui n'ont pas pu acheter en ligne sont venus aux caisses ; à Varendol et dans six autres cinémas, l'attente a dépassé une heure, et des familles sont reparties sans billet. Les places mises dans un panier en ligne au moment de la panne sont restées bloquées dans les billetteries : 35 séances étaient affichées complètes aux caisses alors qu'environ la moitié de leurs fauteuils sont restés vides. Les spectateurs qui avaient acheté en ligne ne pouvaient plus afficher leur billet dans l'application : les équipes les ont laissés entrer sur présentation d'une capture d'écran ou d'un courriel, sans contrôle possible.
- **Les paiements** : environ 500 paiements en ligne ont été débités sans qu'aucun billet soit émis ; ils ont été remboursés en trois semaines, pour environ 15 k€. Environ 200 places ont été vendues deux fois : en ligne avant la panne, puis en caisse pendant la panne.
- **Les spectateurs** : 2 000 invitations ont été offertes aux spectateurs qui se sont plaints ; la note moyenne de l'application sur les magasins d'applications est passée de 4,3 à 2,6 sur 5 en une semaine ; la panne a eu un écho dans la presse régionale.

**B. La note de M. MAUGENDRE**

| Élément (samedi 23 octobre 2027) | Montant estimé |
|---|---|
| Recettes de billetterie attendues | 520 k€ |
| Recettes de billetterie réalisées | 420 k€ |
| Recettes de billetterie perdues, dont environ la moitié serait revenue aux distributeurs | 100 k€ |
| Recettes de confiserie perdues | 30 k€ |
| Invitations offertes (2 000 places, au plein tarif) | 20 k€ |
| Renforts et heures supplémentaires des équipes | 10 k€ |
| Paiements débités sans billet, remboursés | 15 k€ |

« Pendant deux semaines, deux personnes de la comptabilité ont rapproché à la main les paiements reçus par notre prestataire de paiement, les ventes enregistrées par le site et celles des quatre billetteries. La clôture des comptes d'octobre a pris une semaine de retard, et environ 5 k€ d'écarts restent inexpliqués à la fin de novembre. Aucune analyse d'impact n'a jamais été réalisée : nous ne savons pas quelles activités sont critiques, ce que coûte une heure sans vente en ligne un samedi, ni combien de temps nous pouvons tenir. Or, à partir de 2028, la billetterie unique GUICHÈNE concentrera toutes les ventes des dix-huit cinémas, en caisse, sur borne, sur le site et sur l'application : une panne comme celle du 23 octobre arrêterait toutes les ventes du réseau, en dehors d'un mode de secours limité des caisses. Et "Écrans 2030" vise 60 % des billets vendus en ligne ou sur borne. »

### ANNEXE 3.3 – La sécurité dans les cinémas (note de Mme Morgane TALUREC, responsable de la sécurité des systèmes d'information, novembre 2027)

**A. Les constats**

Mme TALUREC est responsable de la sécurité des systèmes d'information (RSSI) depuis mars 2027 ; rattachée au responsable de la DSI, elle travaille seule et consacre environ la moitié de son temps au support.

- **Un seul réseau par cinéma** : dans chaque cinéma, les caisses, les terminaux de paiement, les bornes là où il y en a, le serveur de billetterie, les serveurs de projection, les enregistreurs de vidéoprotection, les écrans d'affichage dynamique, les postes des bureaux et le Wi-Fi des spectateurs sont reliés au même réseau ; depuis n'importe quel équipement, on peut en joindre un autre. Le mot de passe du Wi-Fi des spectateurs est affiché dans le hall ; il n'a pas changé depuis 2022. Un samedi de juillet 2027, dans un cinéma racheté, un appareil connecté à ce Wi-Fi a tenté pendant trois heures de se connecter aux caisses, aux enregistreurs de vidéoprotection et aux serveurs de projection ; personne n'a pu dire s'il avait atteint des données.
- **Des comptes partagés aux caisses** : dans la moitié des cinémas, les caissiers d'une même équipe se partagent un identifiant. En 2026, les annulations de billets payés en espèces ont atteint 40 k€ ; un tiers n'ont aucun motif, et aucune ne peut être attribuée à une personne.
- **La fraude au paiement sur le site** : de janvier à octobre 2027, environ 3 000 tentatives de paiement ont été faites sur le site avec des numéros de cartes bancaires volés ; 400 ont abouti. Les paiements contestés par les titulaires des cartes ont été repris par le prestataire de paiement, pour environ 5 k€ ; en septembre, celui-ci a prévenu qu'il augmenterait ses frais si la part des paiements contestés ne baissait pas.
- **Les robots** : pour chacune des 40 avant-premières de 2027 en présence de l'équipe du film, des programmes automatiques ont acheté des dizaines de billets en quelques secondes ; ces billets ont été revendus trois à quatre fois leur prix sur des sites de revente. Des copies d'un même billet électronique ont été présentées à l'entrée par plusieurs personnes : 600 spectateurs ont été refoulés en 2027. Un compte de spectateur se crée sur le site avec une adresse électronique et un mot de passe d'au moins six caractères.
- **L'accès à distance du prestataire de projection** : SCÉNOVALD Maintenance se connecte à distance aux 115 serveurs de projection des cinémas historiques par un logiciel de prise en main installé en permanence, avec un même compte et un même mot de passe pour tous les serveurs, connus de ses huit techniciens. Aucune trace des connexions n'est conservée ; la DSI ne sait pas quand le prestataire se connecte. En 2026, un exploitant de cinémas de l'Est a vu les serveurs de projection de ses quatre cinémas bloqués pendant tout un week-end, après le vol du mot de passe de son prestataire de maintenance.
- **La vidéoprotection** : les caméras filment les halls, les entrées des salles et les sorties. Les enregistreurs s'ouvrent depuis n'importe quel poste du cinéma avec l'identifiant d'origine ; les images sont conservées jusqu'à ce que le disque soit plein, soit environ 60 jours. En 2027, un directeur de cinéma a remis à un spectateur qui le demandait la copie d'une séquence où apparaissaient d'autres spectateurs.
- **Les règles** : aucune politique de sécurité du système d'information n'a été approuvée par la direction. Seules existent des règles d'accès écrites par la DSI en 2023 pour les cinémas historiques, appliquées de façon inégale ; les cinq cinémas rachetés n'ont aucune règle écrite.

**B. L'échelle d'évaluation des risques proposée par la RSSI**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | faible : jamais survenu dans le réseau ni chez un autre exploitant connu | limitée : gêne pour les spectateurs ou les équipes, sans perte de recettes ni atteinte à des données |
| 2 | moyenne : survenu chez un autre exploitant, ou dans le réseau il y a plus de deux ans, ou dont une partie des causes seulement est présente dans le réseau | sérieuse : ventes ou séances interrompues dans un cinéma, pertes de quelques milliers d'euros, données personnelles exposées en petit nombre, confiance d'un partenaire entamée |
| 3 | forte : survenu dans le réseau depuis moins de deux ans, ou dont toutes les causes sont présentes dans le réseau | grave : ventes ou séances interrompues dans plusieurs cinémas, pertes de plus de 50 k€, données de paiement ou de nombreux spectateurs divulguées |

La criticité est le produit de la probabilité et de la gravité, de 1 à 9 : 6 ou plus, risque prioritaire ; 3 ou 4, risque à traiter ; 1 ou 2, risque à surveiller.

### ANNEXE 3.4 – Un numérique plus responsable (note de M. Pascal DUVERNOIS, directeur du patrimoine et des travaux, et courrier de l'association CLAIRSÉANCE, octobre et novembre 2027)

**A. La note de M. DUVERNOIS**

*L'électricité des dix-huit cinémas en 2026 : environ 20 000 MWh* (répartition estimée par le bureau d'études qui a réalisé l'audit énergétique de 2026 ; aucun sous-compteur ne mesure les usages)

| Usage | Part |
|---|---|
| Chauffage, ventilation et climatisation | 50 % |
| Projection (projecteurs et serveurs de projection) | 20 % |
| Éclairage | 15 % |
| Autres équipements numériques (écrans d'affichage dynamique, caisses, bornes, serveurs de billetterie, réseau, postes, vidéoprotection), environ 1 600 MWh | 8 % |
| Confiserie et divers | 7 % |

- **Les écrans d'affichage dynamique** : 200 écrans, dans les halls, les couloirs et sur les façades, sont allumés tous les jours de 9 h à 1 h, alors que les cinémas accueillent le public de 10 h à minuit ; ceux des couloirs diffusent des bandes-annonces même quand aucune séance ne commence. Ils consomment environ 300 MWh par an. Le service du marketing envisage d'installer en 2028 trente écrans géants supplémentaires sur les façades, allumés jusqu'à 1 h, pour la publicité.
- **La projection** : les serveurs de projection et les projecteurs restent en veille toutes les nuits et, dans la journée, dans les salles sans séance : environ 250 MWh par an.
- **Les terminaux** : les 400 terminaux de caisse et postes de travail sont renouvelés tous les trois ans, par lots, quel que soit leur état ; les anciens sont repris par le fournisseur des nouveaux, sans que l'on sache ce qu'ils deviennent.
- **Le chauffage et la climatisation** fonctionnent selon un horaire fixe, de 9 h à 1 h, dans toutes les salles, qu'une séance y soit programmée ou non. Les équipements de gestion technique des bâtiments pourraient suivre la programmation des séances, mais ils ne reçoivent aucune donnée de la billetterie.
- **Le suivi** : aucun indicateur de l'impact environnemental du système d'information n'existe. « Écrans 2030 » prévoit de réduire de 20 % l'énergie consommée par les cinémas d'ici 2030, par rapport à 2026.

**B. Le courrier de l'association CLAIRSÉANCE (association de spectateurs, fictive, environ 1 200 adhérents dans les villes où sont implantés les cinémas)**

« Madame la Présidente,

Nos adhérents aiment vos cinémas, mais ils s'y sentent de moins en moins bienvenus.

- L'application et les bornes sont difficiles à utiliser pour les personnes malvoyantes ou âgées : textes petits et peu contrastés, application qui ne fonctionne pas avec la lecture vocale des téléphones, huit écrans successifs pour acheter un billet ; les bornes sont placées trop haut pour une personne en fauteuil roulant. À Varendol, une seule caisse est désormais ouverte le matin.
- Les spectateurs sans téléphone sont désavantagés : les billets des avant-premières ne sont vendus qu'en ligne, et le billet acheté en ligne coûte 1 € de moins qu'en caisse.
- Nous avons lu que votre société envisage, comme d'autres réseaux, de faire varier le prix des places selon la demande, par un outil automatique. Nous craignons que les séances les plus demandées, le samedi soir ou le jour d'une sortie, deviennent plus chères pour les familles, et que personne ne sache comment le prix est fixé.

Notre courrier de mars 2027 sur les mêmes sujets est resté sans réponse. »

*Commentaire de Mme Hélène ALVERDAN, en vous transmettant ce courrier* : « Personne n'a répondu, parce qu'aucune instance de la société ne traite ces sujets. Je voudrais que ce soit le cas en 2028. »

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité. | En vigueur |
| Gouvernance du système d'information | COBIT 2019, publié par l'ISACA | Référentiel de gouvernance et de management de l'information et des technologies : 40 objectifs répartis en cinq domaines (évaluer, diriger et surveiller ; aligner, planifier et organiser ; construire, acquérir et mettre en œuvre ; délivrer, servir et soutenir ; surveiller, évaluer et apprécier). | En vigueur |
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles, comme les images de vidéoprotection, sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données est une faille de sécurité qui entraîne, de façon accidentelle ou illicite, la destruction, la perte, l'altération ou la divulgation non autorisée de données personnelles, ou l'accès non autorisé à ces données ; le responsable du traitement consigne toute violation dans un registre et la notifie à l'autorité de contrôle dans les meilleurs délais et, si possible, 72 heures au plus tard, sauf si elle ne présente pas de risque pour les personnes ; il en informe les personnes concernées si le risque est élevé. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

« Écrans 2030 » demande au système d'information de vendre davantage en ligne, de sécuriser les ventes et les paiements et de réduire de 20 % l'énergie consommée par les cinémas. Or la projection numérique n'a pas de responsable, la panne du site un samedi d'affluence a coûté cher sans que personne ait mesuré ce risque, le même réseau relie dans chaque cinéma les caisses, la projection et le Wi-Fi des spectateurs, et aucune instance ne traite de l'accessibilité, de l'éthique ni de l'impact environnemental du numérique. Mme ALVERDAN vous demande de préparer l'audit de la projection numérique, d'analyser l'impact de la panne du 23 octobre, de proposer la politique de cybersécurité et l'architecture de confiance des cinémas, puis une gouvernance du système d'information orientée RSE et ses indicateurs. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – L'audit de la projection numérique (2 points)**

a) Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, les objectifs, le périmètre et la démarche de la mission d'audit de la projection numérique, en précisant ce qu'elle examinera au titre de la performance, de la conformité et de la gouvernance.

b) Établissez, à partir des constats de l'annexe 3.1, le diagnostic de trois constats prioritaires (constat, risque, recommandation, priorité, échéance), puis rédigez la note de synthèse attendue par le comité stratégique (15 lignes au maximum). Aucune norme technique de la projection n'est à citer ; aucune écriture, aucune règle comptable, aucun audit légal.

**3.2 – La panne du 23 octobre 2027 et les référentiels de maîtrise des risques (3,5 points)**

a) Après avoir défini l'analyse d'impact sur l'activité, analysez, à partir de l'annexe 3.2, l'impact de la panne du 23 octobre 2027 sur les processus, sur la continuité de service et sur les états financiers (recettes, remboursements, fiabilité des comptes), puis indiquez ce que la billetterie unique change à cet impact. Aucune écriture n'est attendue, et aucun plan de continuité détaillé ni aucune durée maximale d'interruption n'est à chiffrer.

b) Indiquez trois référentiels qui peuvent guider la maîtrise de ces risques, en précisant la nature de chacun (norme, référentiel de bonnes pratiques ou texte réglementaire) et ce qu'il apporterait à CINÉMAS ALVERDAN, en principe. Aucune démarche de certification n'est à décrire.

**3.3 – La politique de cybersécurité et l'architecture de confiance des cinémas (4 points)**

a) Évaluez, à partir de l'annexe 3.3 et de son échelle, trois risques de sécurité des cinémas, formulés chacun comme un événement redouté, puis déduisez-en, après avoir défini la politique de sécurité du système d'information, quatre principes d'une politique de cybersécurité pour CINÉMAS ALVERDAN, chacun justifié par un risque ou un constat.

b) Proposez l'architecture de confiance d'un cinéma du réseau, en précisant les zones du réseau et les échanges autorisés entre elles, l'authentification des personnes (caissiers, prestataires, administrateurs, spectateurs) et ce qui doit être chiffré. Aucun paramétrage d'équipement ni aucune expertise des réseaux n'est attendu, et aucun produit du marché n'est à nommer.

**3.4 – Une gouvernance du système d'information orientée RSE et ses indicateurs (3,5 points)**

a) Proposez, à partir de l'annexe 3.4, une gouvernance du système d'information orientée RSE pour CINÉMAS ALVERDAN : l'instance (composition, rattachement, missions), puis vos propositions en matière d'inclusion et d'accessibilité, d'éthique de la tarification dynamique et de sobriété numérique, chacune appuyée sur un fait de l'annexe. L'intérêt économique de la tarification dynamique n'est pas à traiter.

b) Proposez quatre indicateurs de l'impact environnemental du système d'information des cinémas, dont au moins un sur l'énergie et un sur la durée de vie ou la fin de vie des équipements ; précisez pour chacun sa formule, sa source, sa fréquence, sa cible et son axe, et sa valeur de départ quand l'annexe la donne. Aucun calcul d'empreinte n'est attendu.
