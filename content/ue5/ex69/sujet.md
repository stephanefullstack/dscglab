# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 69

**DOSSIER 3 – PILOTER, AUDITER ET SÉCURISER LE SYSTÈME D'INFORMATION, À TERRE COMME À BORD (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 3.1 – Ce que coûtera la plateforme ÉTRAVE (argumentaire de QUINTRELLE Intégration et note de M. Damien VIGNARDON, contrôleur de gestion, novembre 2027)

**A. L'argumentaire de QUINTRELLE Intégration (extrait, octobre 2027)**

« Avec ÉTRAVE, ALCYRANE Traversées rentabilise son investissement en deux ans. »

| Poste | Montant (k€) | Précision |
|---|---|---|
| *Coûts* | | |
| Abonnement à la plateforme ÉTRAVE, versé à son éditeur | 300 par an | dû dès la signature, en janvier 2028 |
| Intégration au forfait par QUINTRELLE Intégration (paramétrage, interfaces, bascule) | 400 | une fois |
| 40 terminaux d'embarquement, qui remplacent ceux qui ne lisent pas les nouveaux billets, et 10 bornes de vente supplémentaires | 100 | une fois |
| *Gains annoncés* | | |
| Cinq agents de guichet en moins, grâce à la vente en ligne et aux bornes (50 k€ par agent, charges comprises) | 250 par an | |
| Ventes supplémentaires hors saison, grâce à des tarifs ajustés au remplissage de chaque départ | 200 par an | |
| Fin de la maintenance du progiciel de 2009 | 100 par an | |

Calcul de l'ESN : « Investissement : 400 + 100 = 500 k€. Gain net : 550 − 300 = 250 k€ par an. L'investissement est remboursé en deux ans. »

**B. La note de M. VIGNARDON à Mme Corinne BALMONTE, directrice administrative et financière**

*Ce que l'argumentaire ne compte pas*
- L'abonnement court dès janvier 2028, alors que la plateforme ne sera pas en service avant juin : au moins six mois d'abonnement, soit au moins 150 k€, sans aucun gain.
- Le progiciel de 2009 reste maintenu jusqu'à la bascule : six mois de plus, soit 50 k€.
- La formation : 120 agents des ports et de bord, deux jours chacun, remplacés pendant ce temps : environ 60 k€.
- La reprise et le nettoyage des données des clients et des cartes de résident, hors du forfait : environ 50 k€.
- Le temps de la DSI : environ 500 jours de travail en 2028, soit environ 200 k€.
- Les terminaux et les bornes sont renouvelés tous les trois ans (annexe 3.4) : l'argumentaire ne compte leur achat qu'une fois.
- Personne n'a estimé le temps perdu par les agents et les passagers pendant les premières semaines.

*Ce que je pense des gains*
- Les agents de guichet sont aussi, l'été, agents d'embarquement : les cinq postes ne disparaîtront ni en juillet ni en août. Aucun départ n'est prévu ; supprimer cinq postes supposerait de fermer des guichets.
- Hors saison, les deux tiers des billets sont vendus au tarif des habitants des îles, fixé par le Département. L'ESN ne dit pas d'où viennent les 200 k€ ; ils supposent une offre commerciale qui n'existe pas encore, et ce sont des recettes, pas une marge.
- La fin de la maintenance du progiciel est un gain certain, mais à partir de la bascule seulement.

*Comment nous suivons aujourd'hui les dépenses du système d'information*
- Le budget du système d'information (2,3 M€ en 2026) est tenu par la direction administrative et financière **par nature** de dépense : matériel, logiciels et abonnements, prestations, télécommunications. Les salaires des 12 personnes de la DSI sont compris dans la masse salariale du siège.
- Aucune dépense n'est rattachée à un projet, et le temps de la DSI n'est pas relevé. La DSI découvre son budget en mars, une fois l'exercice commencé.
- Personne ne saura dire, en 2029, ce qu'ÉTRAVE aura coûté ni ce qu'elle aura rapporté.

Mme BALMONTE : « Je veux un chiffre que le conseil d'administration puisse croire, et quelqu'un qui en réponde. »

### ANNEXE 3.2 – L'audit de la chaîne des recettes (constats de Mme Laurence PRADELIOT, responsable de l'audit interne, mission de septembre à novembre 2027)

**A. La mission**

- **Demande** : la présidente-directrice générale a demandé cet audit en août 2027, après des écarts de caisse constatés à bord des vedettes.
- **Périmètre** : de la vente d'un billet (sur le site, aux guichets des quatre ports, à bord des vedettes) jusqu'aux recettes enregistrées en comptabilité et déclarées chaque mois au Département.
- **Méthode** : entretiens, observation au guichet de Port-Salvert et à bord de deux vedettes, examen des ventes de juillet à octobre 2027, sondage de 200 billets vendus au tarif des habitants des îles.
- **Les canaux de vente** : en 2026, les recettes des billets (passagers et véhicules, 62 M€) se répartissent ainsi : site de réservation 50 %, guichets 45 %, ventes à bord des vedettes 5 %.

**B. Les constats, dans l'ordre de la mission**

1. **Les ventes à bord des vedettes** sont faites sur une caisse autonome, en espèces ou par carte. Le soir, les tickets de caisse sont rapportés au guichet de Port-Salvert, qui ressaisit les ventes dans le progiciel le lendemain. Les espèces sont déposées à la banque deux fois par semaine. Les caisses n'identifient pas le vendeur.
2. **En juillet et en août 2027**, les ventes à bord ressaisies dépassent les encaissements (espèces déposées et paiements par carte) de 20 k€ en juillet et de 30 k€ en août. Personne n'a su expliquer ces écarts.
3. **Les paiements par carte** des trois canaux sont rapprochés des ventes une fois par mois, à la main, par la direction administrative et financière ; les différences de moins de 500 € ne sont pas recherchées.
4. **Le tarif des habitants des îles** : au guichet, l'agent regarde la carte de résident et choisit le tarif dans une liste ; le progiciel n'exige pas le numéro de la carte. Sur les 200 billets du sondage d'octobre 2027, 30 ne portent aucun numéro de carte et 12 portent le numéro d'une carte expirée ou inconnue. À bord des vedettes, le tarif est accordé sur simple déclaration.
5. **Les recettes déclarées au Département** : chaque mois, en plus de ses tableaux d'activité, la direction de l'exploitation déclare au Département les recettes de chaque ligne. Elle extrait du progiciel les ventes par ligne, les recopie dans un tableur de quatorze onglets, corrige « les lignes qui semblent fausses » et envoie le résultat. Les recettes déclarées pour 2026 diffèrent de 0,4 M€ des ventes enregistrées en comptabilité ; la différence n'est pas expliquée.
6. **Le transfert vers la comptabilité** : chaque mois, une personne de la direction administrative et financière extrait un fichier du progiciel, le corrige à la main dans un tableur (codes de lignes, ventes rejetées), puis le charge dans le progiciel comptable. Aucun total ne permet de vérifier que tout a été transféré ; les corrections ne laissent aucune trace.
7. **Les annulations de billets** : 40 comptes du progiciel peuvent annuler un billet et le rembourser, en espèces au guichet ou sur la carte du client.

| Titulaires des comptes qui peuvent annuler et rembourser | Comptes |
|---|---|
| Identifiants partagés des guichets des quatre ports, connus de tous les agents, saisonniers compris | 4 |
| Chefs (cheffes) d'escale | 4 |
| Agents du service des réservations par téléphone | 8 |
| Personnes de la DSI | 4 |
| Techniciens de l'ESN régionale qui maintient le progiciel | 6 |
| Saisonniers des quais de 2026 et de 2027, partis en septembre, dont les comptes sont restés actifs | 14 |

Le progiciel enregistre l'annulation et le compte utilisé, sans motif ; avec un identifiant partagé, on ne sait pas qui a annulé. De janvier à octobre, les annulations remboursées sont passées de 1 200 en 2025 à 2 400 en 2027. Personne ne les examine.

**C. Les réactions et la demande**

- **Mme Corinne BALMONTE, directrice administrative et financière** : « Les écarts de caisse sont des erreurs de saisie de l'été, pas des vols. Nos comptes sont justes : ce sont les tableaux de l'exploitation qui sont faux. »
- **Mme Clémence LANDREVIC, présidente-directrice générale** : « Le conseil d'administration du 20 janvier 2028 veut savoir si nos recettes sont sous contrôle. Un administrateur indépendant m'a demandé si le chiffre que nous déclarons au Département était fiable : en 2031, nous serons jugés aussi sur nos chiffres. Je veux une synthèse d'une page, pas le rapport. »

### ANNEXE 3.3 – Les navires connectés (note de M. Patrice LOUVERGNE, directeur de l'armement, et de M. Arnaud TESSELIN, responsable de la DSI, novembre 2027)

**A. Ce qui est connecté à bord d'un transbordeur**

| Équipement | Fourni et maintenu par | Usage |
|---|---|---|
| Systèmes de navigation de la passerelle (radar, cartes électroniques, pilote automatique) | constructeur des équipements de passerelle | conduite du navire |
| Surveillance des moteurs et des installations (alarmes, températures, pressions) | constructeur du navire et motoriste | salle des machines et passerelle |
| Ordinateur de passerelle | constructeur des équipements de passerelle | mise à jour des cartes électroniques, manuels des équipements |
| Ordinateur du capitaine | DSI | messagerie, listes des passagers reçues par courriel avant chaque départ, documents de bord, tableurs |
| Caisses du bar et terminaux d'embarquement portables | DSI | ventes à bord, contrôle des billets |
| Wifi des passagers (depuis 2024) | prestataire choisi par la direction commerciale et marketing | accès des passagers à internet |
| Capteurs de consommation de carburant (essayés en 2027 sur deux transbordeurs, puis retirés ; installation envisagée sur les neuf navires) | motoriste | mesure de la consommation |

**B. Les constats**

- **Un seul réseau à bord.** Sur chacun des quatre transbordeurs, tous ces équipements, wifi des passagers compris, sont reliés au même réseau du bord, qui sort vers la terre par un seul boîtier de connexion au réseau mobile. En 2026, un technicien de l'ESN, venu dépanner une caisse, a remarqué que l'ordinateur du capitaine était visible depuis le wifi des passagers. En août 2027, un samedi, le wifi des passagers du *Ville-de-Quérel*, saturé, a bloqué les caisses du bar pendant une heure.
- **Des mots de passe partagés.** L'ordinateur du capitaine et l'ordinateur de passerelle s'ouvrent avec un compte commun, « passerelle », dont le mot de passe est le même sur les quatre transbordeurs et n'a pas changé depuis 2022 : il est connu des 18 équipages, saisonniers compris. Les terminaux d'embarquement et les tablettes n'ont aucun code ; deux ont été perdus en 2027, avec la liste des passagers du jour.
- **Des mises à jour par clé USB.** Les cartes électroniques et les logiciels des constructeurs sont mis à jour par clé USB, apportée par le technicien du constructeur ou préparée par un officier sur son ordinateur personnel. Les prises USB des ordinateurs de bord servent aussi à recharger les téléphones des équipages.
- **L'incident de mars 2027.** L'ordinateur de passerelle du *Pointe-de-Sablonne* a été infecté par un logiciel malveillant, introduit par une clé de mise à jour des cartes. Le radar et le pilote automatique n'ont pas été touchés, et le navire a continué de naviguer avec ses autres moyens, sans conséquence sur la navigation. Le constructeur a mis trois jours à réinstaller l'ordinateur. On ignore d'où venait la clé et si le logiciel malveillant a atteint d'autres équipements du réseau du bord.
- **Les liaisons avec la terre.** La connexion passe par le réseau mobile près des côtes et devient intermittente au large. Les listes des passagers sont envoyées au capitaine par courriel, sans chiffrement. À partir de l'été 2028, la plateforme ÉTRAVE synchronisera les terminaux et les caisses avec la terre à chaque escale.
- **Les constructeurs.** Leurs contrats ne disent rien des mises à jour de sécurité. Le motoriste prévient que ses équipements « ne sont pas conçus pour être reliés à un réseau partagé ».
- **Personne n'est responsable.** M. TESSELIN : « La DSI n'a pas la charge des navires : les systèmes de bord sont ceux des constructeurs, et nos 12 personnes travaillent à terre. » M. LOUVERGNE : « Mes capitaines sont des marins, pas des informaticiens : tout ce qui a un écran relève de la DSI. » Les capitaines appellent tantôt la DSI, tantôt le constructeur. Il n'existe ni responsable de la sécurité des systèmes d'information (RSSI) ni politique de sécurité, et la sécurité n'a jamais été abordée au comité de direction. Mme LANDREVIC envisage de créer un poste de RSSI en 2028 ; M. LOUVERGNE propose de le placer sous l'autorité du responsable de la DSI.
- **Une offre.** Un partenaire de QUINTRELLE Intégration propose « le Zero Trust clés en main pour les navires » : un boîtier à installer sur chaque transbordeur, « qui rend le navire sûr dès sa mise en service ».

**C. L'échelle d'évaluation des risques retenue par le comité de direction**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | faible : moins d'une fois en cinq ans | limitée : gêne pour l'équipage ou les passagers, sans retard de départ ni atteinte à des données |
| 2 | moyenne : au moins une fois en cinq ans | sérieuse : départs retardés, recettes perdues, données personnelles exposées |
| 3 | forte : au moins une fois par an, ou déjà survenu dans l'année | grave : sécurité du navire ou des passagers en jeu, navire immobilisé plusieurs jours, desserte des îles interrompue |

La criticité est le produit de la probabilité et de la gravité, de 1 à 9 : 6 ou plus, risque prioritaire ; 3 ou 4, risque à traiter ; 1 ou 2, risque à surveiller.

### ANNEXE 3.4 – Les terminaux et les habitants des îles (constats de Mme Nadège FOURCAILLE, directrice de l'exploitation, novembre 2027)

**A. Les terminaux, les bornes et les tablettes**

| Appareils | Nombre | Modèles | Usage |
|---|---|---|---|
| Terminaux d'embarquement portables | 90 | trois modèles, de deux fournisseurs | lecture des billets à la passerelle et à bord |
| Bornes de vente dans les ports | 12 | un modèle | vente de billets par carte bancaire |
| Tablettes | 18 | un modèle, d'un troisième fournisseur | chefs (cheffes) d'escale et agents de bord |
| **Total** | **120** | **cinq modèles** | |

- **Le renouvellement** : les appareils sont renouvelés par lots tous les trois ans, à la date prévue par le contrat d'achat, quel que soit leur état. Aucune donnée ne dit combien de temps ils fonctionneraient encore.
- **Les batteries** ne sont presque jamais changées : en été, un terminal de plus de deux ans tient quatre heures au lieu de dix, et les agents en changent en cours de journée.
- **Les pièces de rechange** : chaque port garde ses propres appareils de rechange, chargeurs et batteries, qui ne servent pas d'un modèle à l'autre.
- **Les appareils remplacés** sont stockés dans un local du siège : 70 appareils, dont les données (listes de passagers, identifiants) n'ont pas été effacées. L'inventaire n'est pas tenu : 8 appareils sont introuvables. Les 40 terminaux remplacés en 2028 pour ÉTRAVE (annexe 3.1) s'y ajouteront.
- **Les achats** ne comportent aucun critère de durée de vie, de réparabilité ou de reprise.

**B. Les habitants des îles**

- Quérel compte 5 200 habitants permanents et Sablonne 1 900. À Sablonne, un habitant sur trois a plus de 65 ans, et le réseau mobile ne couvre que le bourg.
- Hors saison, 70 % des billets des habitants des îles sont achetés au guichet, souvent le jour même du départ.
- Pour obtenir l'économie d'agents annoncée par QUINTRELLE Intégration (annexe 3.1), la direction envisage de fermer d'octobre à mars les guichets de Quérel et de Sablonne et de les remplacer par des bornes de paiement par carte.
- **M. Yves CALMARÈDE, président de l'association des habitants de Sablonne** (courrier d'octobre 2027) : « Une borne ne répond pas aux questions. Ma voisine a 82 ans : elle n'a ni téléphone portable ni carte bancaire, et elle va sur le continent pour se soigner. L'hiver, le bateau est notre seule route. »
- **Le Département**, par un courrier de novembre 2027, demande à la compagnie de maintenir un accès au service pour tous les habitants des îles, y compris ceux qui n'utilisent pas internet, et de lui présenter les mesures prévues.
- Le plan « Cap 2031 » retient l'accueil des habitants des îles parmi les critères de la qualité du service. Aucune instance de la compagnie ne traite des effets du numérique sur les habitants ni sur l'environnement.

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles sont limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; une violation de données qui présente un risque pour les personnes est notifiée à l'autorité de contrôle dans les 72 heures. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Architecture de confiance | *Le modèle Zero Trust*, avis scientifique et technique de l'ANSSI (2021) | Aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un réseau : chaque accès est vérifié. La démarche est progressive et complète la défense en profondeur. | Publié en 2021 |
| Cybersécurité des produits | Règlement (UE) 2024/2847 du 23 octobre 2024 (Cyber Resilience Act) | Exigences de cybersécurité pour les produits comportant des éléments numériques, à la charge des fabricants : sécurité dès la conception, gestion des vulnérabilités, mises à jour de sécurité. | Signalement des vulnérabilités activement exploitées et des incidents graves par les fabricants depuis le 11/09/2026 ; application générale à partir du 11/12/2027 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

Le plan « Cap 2031 » demande à la compagnie de prouver la qualité de son service, de sécuriser ses navires connectés et de garder la confiance des habitants des îles. Or le retour sur investissement de la plateforme ÉTRAVE repose sur un argumentaire de l'ESN que personne n'a contrôlé ; l'audit interne a trouvé une chaîne des recettes fragile, jusqu'au chiffre déclaré au Département ; les navires ont connu un premier incident informatique sans que personne en soit responsable ; et l'économie promise aux guichets inquiète les habitants des îles. Mme LANDREVIC vous demande de reprendre en main les coûts de la plateforme, de présenter l'audit des recettes au conseil d'administration et de fiabiliser cette chaîne, de sécuriser les navires connectés, puis de gérer durablement les terminaux sans fermer le service à ceux qui en dépendent. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – Les coûts et le retour sur investissement de la plateforme ÉTRAVE (2 points)**

a) Après avoir distingué les coûts directs, indirects et cachés d'un projet de système d'information, classez les coûts de la plateforme ÉTRAVE à partir de l'annexe 3.1. Appréciez ensuite le retour sur investissement « en deux ans » annoncé par QUINTRELLE Intégration : relevez deux gains surestimés, puis les coûts que l'argumentaire oublie, et indiquez, en sommes rondes, ce qu'ils changent au coût de départ et au délai de récupération. Aucun calcul actualisé n'est attendu.

b) Indiquez comment le contrôle de gestion du système d'information devrait suivre ce projet : le centre de responsabilité, le suivi par projet plutôt que par nature, et deux indicateurs à produire pour la direction générale, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.

**3.2 – La synthèse de l'audit de la chaîne des recettes (2 points)**

Rédigez, à l'attention du conseil d'administration, la synthèse de l'audit de la chaîne des recettes (20 lignes au maximum) : une appréciation d'ensemble ; trois constats, regroupés à partir des notes de l'annexe 3.2 B et hiérarchisés, chacun avec son risque ; trois recommandations, chacune avec son responsable et son échéance. La synthèse répond à l'objection de Mme BALMONTE. La démarche de l'audit n'est pas demandée, et aucune règle comptable n'est à mobiliser.

**3.3 – La fiabilisation du système d'information des recettes (1,5 point)**

Après avoir défini la piste d'audit, proposez trois contrôles qui fiabilisent le système d'information comptable et décisionnel des recettes, du terminal de vente au chiffre déclaré au Département : un contrôle automatique à la saisie, un rapprochement et une piste d'audit. Pour chacun, précisez le constat de l'annexe 3.2 auquel il répond, s'il est préventif ou détectif, et qui l'exerce. Aucune écriture et aucun audit légal ne sont attendus.

**3.4 – Les risques des navires connectés (2,5 points)**

a) Établissez, à partir de l'annexe 3.3, la cartographie des risques des navires connectés : quatre risques de natures différentes — une cybermenace, une défaillance opérationnelle, un risque réglementaire et un risque métier —, chacun formulé comme un événement redouté, appuyé sur un fait de l'annexe et évalué avec l'échelle de l'annexe 3.3 C.

b) Après avoir présenté les options de traitement d'un risque, retenez pour chacun des quatre risques une option, justifiée, et la mesure qui la met en œuvre. Aucun essai technique et aucun paramétrage d'équipement ne sont attendus.

**3.5 – L'architecture de confiance d'un transbordeur et les rôles dans la sécurité des navires (3 points)**

a) Après avoir montré en quoi le Zero Trust est un principe d'architecture et non un produit, proposez, à partir de l'annexe 3.3, l'architecture de confiance d'un transbordeur et de ses liaisons avec la terre : cloisonnement des réseaux du navire, authentification des équipages, chiffrement des terminaux et des liaisons. Appréciez au passage l'offre du partenaire de QUINTRELLE Intégration. Aucun paramétrage et aucune expertise technique des réseaux ne sont attendus.

b) Répartissez les rôles et les responsabilités dans la sécurité des navires entre la direction générale, le capitaine, un officier référent à bord, la DSI, un RSSI, QUINTRELLE Intégration et les constructeurs, puis donnez votre avis sur le rattachement du RSSI proposé par M. LOUVERGNE.

**3.6 – Les terminaux et l'accès des habitants des îles au service (2 points)**

a) Proposez, à partir de l'annexe 3.4, trois bonnes pratiques de gestion du cycle de vie des terminaux, des bornes et des tablettes, de l'achat à la fin de vie, chacune appuyée sur un constat. Aucun calcul d'empreinte n'est attendu.

b) Après avoir montré ce qu'apporte une gouvernance du système d'information orientée vers la RSE, proposez deux mesures qui garantissent l'accès des habitants des îles au service, puis montrez comment l'inclusion s'intègre à cette gouvernance, avec un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. La délégation de service public n'est pas à analyser sur le plan du droit.
