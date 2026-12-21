# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 109

**DOSSIER 1 – ORIENTER, GOUVERNER ET CONDUIRE L'ÉVOLUTION DU SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 37, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2028. CORMAVEL Enchères est une société par actions simplifiée fondée en 1984 à Bressalde, dans l'ouest de la France, où se trouve toujours son siège ; son capital est détenu à parts égales par ses sept commissaires-priseurs associés. Maison de ventes aux enchères d'objets d'art et de collection, elle dispose de deux hôtels des ventes et de douze départements spécialisés (tableaux, mobilier, bijoux, livres, vins, véhicules de collection…). En 2027, elle a organisé 230 ventes, dont 140 ventes uniquement en ligne, et adjugé 110 000 lots pour un montant de 140 M€ ; son chiffre d'affaires, constitué des frais facturés aux vendeurs et aux acheteurs, s'est élevé à 34 M€. Six lots sur dix ont été adjugés à des enchérisseurs en ligne, résidant dans 95 pays. L'entreprise emploie 150 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « CORMAVEL 2032 », adopté par les associés en décembre 2027, fixe quatre objectifs. Le premier est de développer les ventes en ligne et la clientèle internationale, sans perdre la relation personnelle avec les vendeurs et les collectionneurs. Le deuxième est de garantir la confiance : authenticité et provenance des objets, fiabilité des comptes des vendeurs et des acheteurs. Le troisième est de moderniser et de sécuriser le système d'information et les données. Le quatrième est de conduire un numérique responsable. Le système d'information comprend un logiciel de gestion des ventes en mode SaaS (inventaires, catalogues, procès-verbaux, bordereaux, comptes des vendeurs et des acheteurs), une application d'enchères en ligne développée et maintenue par une agence, des connexions à deux plateformes internationales d'enchères en direct, une photothèque de 350 000 images en haute définition conservée sur des serveurs au siège, un outil de gestion de la relation client, un progiciel de gestion intégré pour la comptabilité, un site internet, une messagerie et une bureautique en nuage. La direction des systèmes d'information compte six personnes ; les serveurs, le réseau et les postes de travail sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 2,1 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis février 2028, membre du comité de direction et rattaché(e) au président, M. Grégoire SALVATIER, commissaire-priseur associé ; la secrétaire générale est Mme Inès LORVANDE. Le président vous confie trois travaux : orienter, gouverner et conduire l'évolution du système d'information (dossier 1) ; organiser et valoriser les données et piloter les coûts du système d'information (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CORMAVEL Enchères et chiffres clés

CORMAVEL Enchères est une société par actions simplifiée fondée en 1984 à Bressalde, ville de l'ouest de la France où se trouvent son siège et son premier hôtel des ventes. Son capital est détenu à parts égales par ses sept commissaires-priseurs associés, qui dirigent chacun un ou plusieurs de ses douze départements spécialisés. Son président, M. Grégoire SALVATIER, commissaire-priseur associé, dirige aussi le département des tableaux et dessins ; la secrétaire générale est Mme Inès LORVANDE. Le président réunit un comité de direction, dont font partie la secrétaire générale et le directeur (la directrice) des systèmes d'information. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les deux hôtels des ventes et les douze départements**

| Élément | Description |
|---|---|
| Hôtels des ventes | Bressalde (siège) et Morvezan, autre ville de l'ouest de la France ; les ventes en salle y sont retransmises en direct ; les autres ventes se tiennent uniquement en ligne |
| Départements spécialisés | tableaux et dessins ; art moderne et contemporain ; mobilier et objets d'art ; céramiques et verrerie ; argenterie et orfèvrerie ; bijoux et montres ; livres et manuscrits ; arts d'Asie ; design ; vins et spiritueux ; véhicules de collection ; jouets et objets de collection |
| Autres activités | inventaires et estimations, y compris chez les particuliers |

**L'activité de 2027**

| Donnée | Valeur |
|---|---|
| Ventes organisées | 230, dont 140 ventes uniquement en ligne |
| Lots adjugés | 110 000 |
| Montant adjugé | 140 M€ |
| Chiffre d'affaires (frais facturés aux vendeurs et aux acheteurs) | 34 M€ |
| Lots adjugés à des enchérisseurs en ligne | six sur dix |
| Pays de résidence des enchérisseurs en ligne | 95 |
| Salariés | 150 |

**Le système d'information en quelques lignes**

- La direction des systèmes d'information (DSI) compte six personnes, au siège. Les serveurs, le réseau et les postes de travail sont confiés à l'entreprise de services du numérique (ESN) TERMOLYS.
- Les applications : un logiciel de gestion des ventes en mode SaaS (inventaires, catalogues, procès-verbaux, bordereaux, comptes des vendeurs et des acheteurs) ; une application d'enchères en ligne développée et maintenue par l'agence PIXORANE ; des connexions aux deux plateformes internationales d'enchères en direct ORBALOT et VENDAVIO ; une photothèque de 350 000 images en haute définition, conservée sur des serveurs au siège ; un outil de gestion de la relation client ; un progiciel de gestion intégré (PGI) pour la comptabilité ; un site internet ; une messagerie et une bureautique en nuage.
- Les dépenses du système d'information se sont élevées à environ 2,1 M€ en 2027.

**Le plan « CORMAVEL 2032 » (décembre 2027)**

1. Développer les ventes en ligne et la clientèle internationale, sans perdre la relation personnelle avec les vendeurs et les collectionneurs.
2. Garantir la confiance : authenticité et provenance des objets, fiabilité des comptes des vendeurs et des acheteurs.
3. Moderniser et sécuriser le système d'information et les données.
4. Conduire un numérique responsable.

### ANNEXE 1.2 – Le projet de feuille de route du système d'information (extraits du projet d'ALDERVANCE Conseil et réactions, mars 2028)

**A. Extraits du projet remis par le cabinet ALDERVANCE Conseil**

Avant votre arrivée, le président avait demandé au cabinet ALDERVANCE Conseil une « feuille de route du système d'information ». Le cabinet a rencontré le président et votre prédécesseur, puis a remis son projet en mars 2028.

« La présente feuille de route couvre les années 2028 et 2029 ; elle sera révisée si besoin. Elle comprend les douze projets ci-dessous, que la DSI conduira. »

| N° | Projet | Année prévue |
|---|---|---|
| 1 | Nouvelle application d'enchères en ligne | 2028 |
| 2 | Nouveau site internet | 2028 |
| 3 | Renouvellement de l'outil de gestion de la relation client | 2028 |
| 4 | Raccordement automatique aux deux plateformes d'enchères en direct | 2028 |
| 5 | Renouvellement des postes de travail | 2028 |
| 6 | Couverture sans fil des deux hôtels des ventes | 2028 |
| 7 | Tableau de bord de la direction | 2028 |
| 8 | Application mobile pour les inventaires chez les particuliers | 2029 |
| 9 | Base des fiches d'expertise | 2029 |
| 10 | Numérisation des archives des catalogues | 2029 |
| 11 | Transfert de la photothèque vers un hébergement en nuage | 2029 |
| 12 | Nouvel intranet | 2029 |

Le document ne comporte ni état des lieux du système d'information, ni lien entre les projets et les objectifs de « CORMAVEL 2032 », ni description du système d'information visé, ni ordre de priorité, ni étapes intermédiaires, ni estimation de la charge des projets au regard de la capacité de la DSI, ni estimation des dépenses. Aucun associé autre que le président et aucun responsable de département n'ont été rencontrés.

**B. Réactions lors de la réunion des associés du 3 avril 2028**

- **M. Antonin VERNOSSAC, associé, directeur du département des vins et spiritueux** : « Tout cela est nécessaire : faisons tout en 2028. Nos concurrents n'attendent pas. »
- **Mme Hortense BRAMEVILLE, associée, directrice des départements des véhicules de collection et des jouets et objets de collection** : « D'abord l'application d'enchères : c'est là que se font nos ventes. Le reste attendra. »
- **Mme Inès LORVANDE, secrétaire générale** : « L'enveloppe du système d'information votée par les associés pour 2028 est de 2,2 M€, et le fonctionnement courant en absorbe déjà l'essentiel. Je ne vois dans ce document ni ce que coûtent ces projets, ni dans quel ordre les lancer. »
- **Note de votre prédécesseur (janvier 2028)** : « L'exploitation et l'assistance aux utilisateurs occupent environ les deux tiers du temps des six personnes de la DSI. »

### ANNEXE 1.3 – Qui décide du système d'information ? (constats et témoignages, avril 2028)

**A. Les associés et leurs départements**

| Associé | Départements dirigés |
|---|---|
| M. Grégoire SALVATIER, président | tableaux et dessins |
| M. Antonin VERNOSSAC | vins et spiritueux |
| Mme Hortense BRAMEVILLE | véhicules de collection ; jouets et objets de collection |
| M. Laurent QUESSIGNAC | bijoux et montres ; argenterie et orfèvrerie |
| Mme Adèle FONTMORIN | mobilier et objets d'art ; céramiques et verrerie |
| Deux autres associés | livres et manuscrits ; arts d'Asie ; art moderne et contemporain ; design |

**B. Constats**

- **Les achats des départements** : chaque associé achète les outils de ses départements. En 2027, les départements ont acheté 14 outils ou abonnements numériques, pour environ 150 k€, dont un logiciel en ligne de gestion des stocks de vins confiés à la vente, une base de données des véhicules de collection réalisée par un développeur indépendant et installée sur le poste d'une assistante, et 5 abonnements à des bases de prix d'objets d'art, pour 60 k€ par an, dont 2 couvrent les mêmes objets. La DSI a découvert ces achats à la réception des factures.
- **Les instances** : les associés se réunissent chaque mois ; le système d'information n'y est abordé qu'en cas d'incident. Le comité de direction ne traite pas des demandes adressées à la DSI. Il n'existe aucune instance commune aux associés, aux départements et à la DSI pour décider des projets et des achats.
- **Les demandes** : les responsables de départements adressent leurs demandes directement à la DSI, par courriel ou par téléphone ; la DSI les traite dans l'ordre d'arrivée, sauf quand un associé insiste.
- **Les indicateurs** : aucun indicateur sur le système d'information n'est présenté aux associés.
- **La durabilité** : le contrat de TERMOLYS prévoit le remplacement de chacun des 180 postes de travail tous les trois ans, qu'il fonctionne ou non ; les 350 000 images de la photothèque sont toutes conservées en haute définition, sans durée fixée. Ces questions n'ont jamais été posées aux associés.

**C. Témoignages**

- **M. Grégoire SALVATIER, président** : « Nous sommes sept associés égaux ; chacun doit être entendu. Mais je ne veux pas d'une réunion de plus chaque semaine. »
- **M. Antonin VERNOSSAC** : « Si j'avais attendu la DSI, ma vente de printemps n'aurait jamais eu son outil de suivi des stocks. »
- **Mme Inès LORVANDE, secrétaire générale** : « Je découvre les abonnements en payant les factures. Personne ne sait ce que dépense réellement chaque département pour le numérique. »
- **M. Laurent QUESSIGNAC** : « Je veux bien des règles communes, à condition qu'elles soient claires et que mes demandes ne passent pas toujours après celles des autres. »

### ANNEXE 1.4 – Les échanges avec les partenaires (tableau établi par la DSI et constats, avril 2028)

**A. Les échanges aujourd'hui**

| Partenaire | Ce qui est échangé | Comment |
|---|---|---|
| Plateformes d'enchères en direct ORBALOT et VENDAVIO | avant chaque vente retransmise : descriptions, estimations et images des lots ; après la vente : enchères gagnées par les enchérisseurs de chaque plateforme | exports manuels du logiciel de gestion des ventes, reclassés à la main dans les catégories propres à chaque plateforme ; chaque plateforme attribue ses propres numéros de lots ; les enchères gagnées sont ressaisies dans le logiciel de gestion des ventes |
| Application d'enchères de PIXORANE | lots mis en vente, enchères, comptes des enchérisseurs | les comptes des enchérisseurs de l'application sont distincts des comptes des acheteurs du logiciel de gestion des ventes |
| Prestataire de paiement en ligne PAYVERANE | paiements par carte des acheteurs | PAYVERANE verse les paiements avec sa propre référence de transaction, sans lien avec les comptes des acheteurs ; ils sont rapprochés à la main chaque matin |
| Transporteurs d'œuvres (trois sociétés) | lots à enlever, adresses de livraison | courriels envoyés par le service des expéditions ; aucun retour sur l'état des livraisons |

**B. Constats**

- **Les catégories** : le logiciel de gestion des ventes classe les lots dans des rubriques propres aux douze départements ; ORBALOT et VENDAVIO ont chacune leurs propres catégories, différentes. Pour chaque vente retransmise, deux personnes passent environ une journée à reclasser et à exporter les lots, puis une demi-journée à ressaisir les enchères gagnées.
- **Les lots adjugés deux fois** : lors de la vente de mobilier et objets d'art d'octobre 2027, 9 lots ont été adjugés deux fois, une fois en salle et une fois sur une plateforme, faute de mise à jour à temps ; les deux adjudications ont dû être reprises et les acheteurs ont été dédommagés.
- **Les doublons d'acheteurs** : un même acheteur peut avoir un compte dans le logiciel de gestion des ventes, un compte dans l'application d'enchères et un compte sur chaque plateforme ; un sondage du service des comptes estime qu'un compte d'acheteur sur dix est un doublon.
- **Les paiements** : en 2027, environ 1 200 paiements reçus par PAYVERANE sont restés plus d'une semaine sans être rattachés au compte d'un acheteur.
- **Les livraisons** : les acheteurs appellent le service des expéditions pour savoir où se trouve leur lot ; personne ne le sait sans appeler le transporteur.

### ANNEXE 1.5 – Les contrats informatiques en cours (tableau de Mme Inès LORVANDE, secrétaire générale, avril 2028)

| Contrat | Objet | Rémunération du prestataire | Montant 2027 | Échéance | Suivi actuel |
|---|---|---|---|---|---|
| Éditeur du logiciel de gestion des ventes | utilisation du logiciel en ligne, hébergé et mis à jour par l'éditeur ; données conservées chez l'éditeur | abonnement annuel par utilisateur | 190 k€ | 31/12/2029, reconduction tacite | aucun suivi de la disponibilité ; conditions de restitution des données non connues |
| Agence PIXORANE | développement et maintenance de l'application d'enchères en ligne | jours de développeurs facturés au temps passé, à la demande ; aucun engagement sur un résultat ni sur un délai | 420 k€ | 30/06/2028, reconduction tacite chaque année | les départements adressent leurs demandes directement aux développeurs de l'agence ; personne ne contrôle le temps facturé |
| ESN TERMOLYS | exploitation des serveurs et du réseau, gestion des postes de travail, assistance aux utilisateurs | redevance mensuelle fixe, avec des niveaux de service (disponibilité, délais d'intervention) | 360 k€ | 31/03/2029 | rapports mensuels de niveaux de service reçus, jamais lus |
| Éditeur de la photothèque | logiciel de photothèque acheté en 2016 et installé sur les serveurs du siège ; corrections et mises à jour | maintenance annuelle | 40 k€ | 30/09/2028 | aucun |
| Société KODARINE | module de prise de rendez-vous en ligne pour les estimations, à réaliser pour un prix de 60 k€ et une livraison en septembre 2027 | prix et délai fixés à la commande | 40 k€ payés en 2027, soit les deux tiers du prix | livraison prévue en septembre 2027 | livré en janvier 2028 incomplet ; aucune réception prononcée ; le besoin avait été décrit en une page |
| Plateformes ORBALOT et VENDAVIO (deux contrats) | mise en ligne des ventes retransmises et enchères en direct | commission sur chaque lot adjugé sur la plateforme, non comprise dans les dépenses du système d'information | — | sans échéance, conditions générales des plateformes | aucun |

Mme LORVANDE : « Ces contrats ont été signés à des moments différents, par des personnes différentes. Je n'ai aucune vue d'ensemble de leurs échéances ni de ce que nous obtenons pour ce que nous payons. »

### ANNEXE 1.6 – La nouvelle application d'enchères (note de Mme Maëlle TOURNIVAL, cheffe de projet de la DSI, avril 2028)

**A. Le projet**

- **L'existant** : l'application d'enchères actuelle, développée par PIXORANE en 2019, ne permet ni de payer en ligne, ni de déposer un ordre d'achat à l'avance, et n'existe qu'en français, sur ordinateur.
- **Des besoins qui bougent** : les départements demandent un paiement intégré, des enchères automatiques (l'enchérisseur fixe à l'avance un montant maximal), une application mobile et plusieurs langues ; personne n'a encore arrêté le parcours de paiement, les langues à proposer ni l'ordre de ces besoins. Les enchérisseurs étrangers, qui font une large part des ventes en ligne, n'ont jamais été consultés.
- **Des dates imposées** : le calendrier des ventes ne s'arrête pas. La grande vente de prestige aura lieu le samedi 9 décembre 2028 ; toute nouveauté doit être en service à la fin de novembre 2028, aucune mise en service n'étant autorisée en décembre.
- **L'équipe** : deux personnes de la DSI ; M. Thibault ARNESSAC, responsable des ventes en ligne, à mi-temps sur le projet, entièrement pris par les grandes ventes en juin et en décembre ; des développeurs de PIXORANE, dans le cadre de son contrat actuel.

**B. Les quatre ensembles de fonctionnalités**

| Ensemble | Contenu | Charge estimée |
|---|---|---|
| Socle | catalogue en ligne, comptes uniques des enchérisseurs, enchères en direct | 100 jours |
| Paiement intégré | paiement en ligne rattaché au compte de l'acheteur | 60 jours |
| Enchères automatiques | ordres d'achat déposés à l'avance, enchères portées automatiquement jusqu'au montant fixé | 40 jours |
| Application mobile en plusieurs langues | application pour téléphone et tablette, en français et en d'autres langues à choisir | 80 jours |

Conventions : le travail commence début mai 2028. La capacité de l'équipe est de 40 jours de travail par mois, sauf en juin, où elle tombe à 20 jours, faute de responsable métier disponible pour préciser les besoins et essayer ce qui est produit. Le socle doit être réalisé en premier : les trois autres ensembles s'appuient sur lui. Un ensemble peut être commencé dans un mois et achevé dans un mois suivant.

### ANNEXE 1.7 – L'expertise, un savoir dispersé (note de Mme Adèle FONTMORIN, commissaire-priseure associée, directrice des départements du mobilier et objets d'art et des céramiques et verrerie, avril 2028)

- **Les spécialistes** : 24 experts et catalogueurs, répartis dans les douze départements, décrivent, authentifient et estiment les objets.
- **Les fiches d'expertise** : chacun tient ses fiches dans ses propres tableurs ; on en compte environ 60 000, sans présentation commune ; personne ne peut consulter celles d'un collègue.
- **Les références de prix** : elles se trouvent dans les 5 abonnements à des bases de prix souscrits par les départements et dans les résultats des ventes passées du logiciel de gestion des ventes, que les experts ne savent pas interroger.
- **Les archives** : les catalogues imprimés depuis 1984 sont conservés sur papier au siège ; ils ne sont consultables que sur place.
- **Ce que savent les experts** : les provenances déjà rencontrées, les faux repérés et les « mains » d'un atelier ne sont connus que des experts qui les ont vus. Mme Colette DARMANGES, experte en céramiques, partira à la retraite en 2029 ; M. Hubert CAVERIAC, expert en livres anciens, en 2030.
- **Ce que veulent les experts** : « Devant un objet, je veux retrouver en quelques minutes un objet comparable, sa provenance et le prix auquel il a été vendu, y compris quand je fais un inventaire chez un particulier, où la connexion est souvent mauvaise. »
- **Les images** : les photographies des objets vendus sont dans la photothèque ; on ne les retrouve qu'à partir du numéro de la vente.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Planification stratégique du système d'information | notion de cours (schéma directeur, feuille de route) | démarche qui oriente le système d'information sur plusieurs années à partir de la stratégie de l'organisation : état des lieux, cible, portefeuille de projets priorisé, trajectoire, pilotage et révision |
| Gouvernance du système d'information | notion de cours ; COBIT 2019 (ISACA), référentiel de gouvernance et de management ; ISO/IEC 38500:2024, norme de lignes directrices pour la gouvernance des technologies de l'information | la direction évalue, oriente et surveille ; le management exécute ; les instances, les rôles, les règles de décision et les indicateurs rendent la gouvernance visible |
| Urbanisation et interopérabilité | notions de cours | l'urbanisation organise le système d'information en blocs faiblement couplés, reliés par des échanges maîtrisés : une donnée de référence a un seul propriétaire ; l'interopérabilité est la capacité de systèmes différents, y compris de plusieurs organisations, à échanger des données et à les utiliser |
| Contrats de prestation informatique | notions de cours | régie, forfait, infogérance, tierce maintenance applicative, logiciel en ligne loué (SaaS), licence d'un progiciel avec maintenance ; la gouvernance contractuelle organise le suivi de l'ensemble des contrats |
| Méthodes de conduite de projet | notions de cours ; The Scrum Guide (version de novembre 2020) | le cycle en V enchaîne des phases planifiées ; les méthodes agiles livrent par itérations courtes, d'un mois au plus selon le Scrum Guide, et s'adaptent aux besoins qui évoluent |
| Gestion des connaissances | notion de cours | dispositif qui organise l'identification, la capture, l'organisation, la recherche, le partage et la mise à jour des connaissances de l'organisation |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des vendeurs, des acheteurs, des enchérisseurs et des salariés sont protégées |

### Travail à faire

CORMAVEL Enchères dispose d'une feuille de route du système d'information qui ne dit ni pourquoi ni dans quel ordre, chaque associé achète ses outils sans que personne ne décide ensemble, les échanges avec les plateformes, le prestataire de paiement et les transporteurs reposent sur des exports et des ressaisies, les contrats informatiques ne sont suivis par personne, la nouvelle application d'enchères doit avancer au rythme du calendrier des ventes, et le savoir des experts reste dans leurs tableurs et leur mémoire. M. SALVATIER vous demande d'orienter, de gouverner et de conduire l'évolution du système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – La planification stratégique du système d'information (3,5 points)**

a) Relevez, à partir de l'annexe 1.2, trois insuffisances du projet de feuille de route d'ALDERVANCE Conseil, en vous appuyant aussi sur les réactions des associés.

b) Après avoir défini la planification stratégique du système d'information, présentez la démarche que vous proposez aux associés pour construire le plan du système d'information de CORMAVEL Enchères : ses étapes et ce que chacune produit, les acteurs associés à chacune, son horizon, trois critères de priorité des projets et sa révision. Aucun calcul, aucun chiffrage et aucune analyse stratégique générale du secteur ne sont attendus.

**1.2 – La gouvernance du système d'information (3 points)**

Après avoir défini la gouvernance du système d'information, proposez, à partir de l'annexe 1.3, celle de CORMAVEL Enchères, qui associe les associés, les départements et la DSI : ses instances (composition, rôle, fréquence), trois règles de décision sur les achats d'outils et sur les projets, et deux indicateurs de pilotage, dont un de durabilité, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun droit des sociétés n'est attendu.

**1.3 – La cohérence des échanges avec les partenaires (2 points)**

Après avoir défini l'urbanisation et l'interopérabilité du système d'information, analysez, à partir de l'annexe 1.4, trois défauts de cohérence des échanges de CORMAVEL Enchères avec ses partenaires, puis proposez trois principes d'urbanisation et d'interopérabilité entre organisations qui y répondent. Aucun schéma technique, aucun format d'échange et aucun détail technique des échanges ne sont attendus.

**1.4 – Le portefeuille des contrats informatiques (2 points)**

Rattachez, à partir de l'annexe 1.5, chacun des six contrats (ou groupes de contrats) du tableau à un type de contrat de prestation informatique, en justifiant brièvement, puis relevez deux risques du portefeuille actuel et proposez trois mesures de gouvernance contractuelle. Aucune analyse juridique n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – La conduite du projet de nouvelle application d'enchères (2 points)**

a) Après avoir présenté le principe d'une méthode agile, justifiez, à partir de l'annexe 1.6, son choix pour la nouvelle application d'enchères, en précisant le rôle des acteurs du projet.

b) Planifiez les quatre ensembles de fonctionnalités de mai à novembre 2028 au regard de la capacité de l'équipe : ordre retenu et justifié, mois d'achèvement de chaque ensemble, effet du mois de juin, et conséquence pour la vente de prestige du 9 décembre 2028. Aucun diagramme de Gantt, aucun calcul de marge et aucun chiffrage ne sont demandés.

**1.6 – La base de l'expertise (1,5 point)**

Proposez, à partir de l'annexe 1.7, l'architecture fonctionnelle d'une base de l'expertise pour CORMAVEL Enchères : ses contenus, ses fonctions de capture, d'organisation, de recherche et de partage, ses liens avec le logiciel de gestion des ventes et la photothèque, et son accès lors des inventaires chez les particuliers. La gestion des compétences n'est pas à traiter, pas plus que l'organisation des données de la photothèque ou des documents de provenance ; aucun produit du marché n'est à citer.
