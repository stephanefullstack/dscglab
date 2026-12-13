# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 88

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR LA STRATÉGIE DE SERVICES ET PILOTER SES PROJETS (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 30, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2028. CHANTIERS VORTANEL est une société anonyme familiale créée en 1962 à Galmerande, une ville portuaire de la façade atlantique, et détenue par la famille VORTANEL. Elle construit des voiliers de croisière de 9 à 15 mètres et des vedettes à moteur, dont une gamme électrique lancée en 2025, sur deux sites de production : Galmerande et un site intérieur situé à 60 km. Elle vend ses bateaux à des plaisanciers et à des loueurs par un réseau de 140 concessionnaires indépendants dans 30 pays, et elle contrôle trois filiales commerciales en Europe. En 2027, le groupe a livré 1 900 bateaux, réalisé un chiffre d'affaires consolidé de 310 M€, dont 72 % à l'export, et employé 1 100 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « VORTANEL 2031 », adopté par le conseil d'administration en janvier 2028, fixe quatre objectifs. Le premier est de porter de 8 % à 20 % la part des services dans le chiffre d'affaires : abonnements d'entretien, location par les concessionnaires et revente certifiée de bateaux d'occasion. Le deuxième est de réduire de moitié les retours sous garantie. Le troisième est de réduire de 30 % l'empreinte carbone par bateau et de publier un état de durabilité fiable. Le quatrième est de sécuriser le système d'information et les bateaux connectés. Le système d'information comprend un progiciel de gestion intégré qui pilote les deux usines, des logiciels de conception, un portail des concessionnaires avec configurateur, une plateforme en nuage qui reçoit les données des boîtiers connectés installés sur 5 000 bateaux, une application des propriétaires et de nombreux tableurs.

Vous êtes chargé(e) de mission « gouvernance et performance du SI » auprès de la directrice des systèmes d'information, Mme Laurine TERVOSSE, depuis février 2028. Le président-directeur général, M. Bastien VORTANEL, petit-fils du fondateur, vous confie trois travaux : aligner le SI sur la stratégie de services et piloter ses projets (dossier 1) ; organiser, analyser et gouverner les données des bateaux connectés (dossier 2) ; auditer, sécuriser et fiabiliser le système d'information et les données de durabilité (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CHANTIERS VORTANEL et chiffres clés

CHANTIERS VORTANEL est une société anonyme à conseil d'administration, non cotée, créée en 1962 à Galmerande, ville portuaire de la façade atlantique, et détenue par la famille VORTANEL. Son président-directeur général, M. Bastien VORTANEL, est le petit-fils du fondateur. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Le groupe**

| Élément | Description |
|---|---|
| Sites de production | Galmerande (voiliers de croisière ; siège et direction des systèmes d'information) et le site intérieur, à 60 km (vedettes à moteur thermiques et électriques) |
| Filiales commerciales | trois filiales détenues par CHANTIERS VORTANEL : la filiale d'Europe du Nord, la filiale d'Europe du Sud et la filiale d'Europe centrale |
| Réseau de distribution | 140 concessionnaires indépendants dans 30 pays, qui vendent les bateaux neufs, assurent l'entretien et les réparations dans leurs ateliers, et pour certains louent des bateaux |
| Clients finaux | des plaisanciers propriétaires et des loueurs, servis par les concessionnaires |

**Les gammes et l'activité en 2027**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires consolidé | 310 M€, dont 72 % à l'export |
| Bateaux livrés | 1 900 |
| Voiliers de croisière de 9 à 15 mètres | 60 % des bateaux livrés |
| Vedettes à moteur | 40 % des bateaux livrés ; les vedettes électriques, gamme lancée en 2025, représentent 15 % des vedettes livrées |
| Services (entretien, pièces, abonnements) | 8 % du chiffre d'affaires |

**L'effectif et le système d'information**

| Donnée | Valeur |
|---|---|
| Effectif au 31/12/2027 | 1 100 salariés, dont 800 en production |
| Direction des systèmes d'information (DSI) | 38 personnes, à Galmerande, dirigées par Mme Laurine TERVOSSE, directrice des systèmes d'information |
| Dépenses du système d'information en 2027 | environ 9 M€, soit environ 3 % du chiffre d'affaires |
| Bateaux connectés | 5 000 bateaux équipés du boîtier embarqué « VORTANEL Bord », proposé en option depuis 2024 et installé de série sur les vedettes depuis 2026 |

**Le système d'information en quelques lignes**

- **Progiciel de gestion intégré (PGI)** : installé en 2012 dans la salle informatique de Galmerande ; il pilote les achats, la production des deux usines, les ventes, les garanties et la comptabilité.
- **Logiciels de conception** des coques et des aménagements intérieurs.
- **Portail des concessionnaires** avec configurateur : commandes, choix des options, suivi des livraisons et demandes de garantie ; développé en 2019 par l'ESN KORALDIS Numérique, qui en assure la maintenance.
- **Plateforme en nuage** chez l'hébergeur NIMBARELLE : elle reçoit les données des boîtiers « VORTANEL Bord » (position, moteur, batteries, alarmes).
- **Application des propriétaires**, alimentée par la plateforme en nuage.
- **Base de connaissances techniques** du service après-vente.
- **De nombreux tableurs**, notamment pour les données environnementales et sociales.

**Le plan « VORTANEL 2031 » (janvier 2028)**

1. Porter la part des services de 8 % à 20 % du chiffre d'affaires : abonnements d'entretien, location par les concessionnaires et revente certifiée de bateaux d'occasion.
2. Réduire de moitié les retours sous garantie.
3. Réduire de 30 % l'empreinte carbone par bateau et publier un état de durabilité fiable.
4. Sécuriser le système d'information et les bateaux connectés.

**La durabilité**

Depuis l'exercice 2025, le groupe publie volontairement un état de durabilité conforme aux normes européennes d'information en matière de durabilité (ESRS), à la demande de ses banques et de grands loueurs.

### ANNEXE 1.2 – La stratégie de services et le système d'information (extraits de « VORTANEL 2031 », note de Mme Gwenola PERDRIAC, directrice des services, et témoignages, mai 2028)

**A. Les services dans « VORTANEL 2031 » (extraits)**

| Service | Ce que le plan en attend |
|---|---|
| Abonnements d'entretien | un contrat annuel identique dans tout le réseau : visites d'entretien, hivernage, suivi à distance de l'état du bateau ; vendu par les concessionnaires, géré avec le siège |
| Location par les concessionnaires | une offre commune de location à la semaine des bateaux VORTANEL du réseau, réservable dans tous les pays |
| Revente certifiée d'occasion | des bateaux d'occasion contrôlés par les concessionnaires et revendus avec un certificat VORTANEL qui garantit leur historique d'entretien |
| Rôle du siège | « passer de la vente d'un bateau à une relation suivie avec chaque bateau et son propriétaire, pendant toute la vie du bateau » |

**B. Note de la directrice des services**

- **Le chiffre d'affaires des services** : environ 25 M€ en 2027 (8 % du chiffre d'affaires), dont 60 % de pièces détachées, 30 % de prestations d'entretien et de réparation et 10 % d'abonnements d'entretien. La location et l'occasion ne rapportent rien au groupe.
- **Les abonnements d'entretien** : une quarantaine de concessionnaires en vendent, chacun avec son propre contrat, ses prix et son tableur. Le siège ne sait ni combien de bateaux sont sous contrat, ni ce que couvrent les contrats.
- **La location** : une trentaine de concessionnaires louent des bateaux VORTANEL avec leurs propres logiciels de réservation. Le siège ne voit ni les bateaux loués, ni les réservations.
- **L'occasion** : environ 1 200 bateaux VORTANEL changent de propriétaire chaque année, de particulier à particulier ou par un concessionnaire. L'historique d'entretien est dispersé entre carnets papier et ateliers ; les acheteurs s'en méfient.
- **Les boîtiers connectés** : les données des 5 000 bateaux arrivent sur la plateforme en nuage, mais elles ne servent qu'à l'application des propriétaires (position, alarmes). Ni mon service ni les concessionnaires n'y ont accès.
- **La concurrence** : depuis 2026, le constructeur OSTRAMER Yachts vend à ses propriétaires un abonnement connecté : son réseau propose une visite dès que les données du bateau signalent une usure. Deux de nos concessionnaires de la filiale d'Europe du Nord vendent désormais aussi ses bateaux.

**C. Le système d'information vu par la DSI (note de Mme Laurine TERVOSSE)**

- **Le PGI** a été conçu en 2012 pour produire et livrer des bateaux : il suit chaque coque de la commande à la livraison. Après la livraison, le bateau « disparaît » : ni le propriétaire actuel, ni les entretiens, ni les réparations ne sont enregistrés, sauf les demandes de garantie.
- **Le portail des concessionnaires** est centré sur les commandes de bateaux neufs ; il ne connaît ni les abonnements, ni la location, ni l'occasion. Sa refonte, « Portail 2 », est en cours (annexe 1.5).
- **La DSI** est rattachée au directeur administratif et financier et ne siège pas au comité de direction. Elle consacre environ 70 % de son temps à faire fonctionner l'existant, surtout les applications des usines. Les dépenses du SI de 2027 (environ 9 M€) se répartissent en 7 M€ pour faire fonctionner l'existant et 2 M€ de projets.
- **Les investissements du SI** sont décidés au coup par coup, lors du budget annuel, à la demande de chaque direction : en 2027, un logiciel de suivi des moules pour le site intérieur, des écrans d'atelier et une nouvelle version du configurateur. Aucun n'a été relié à « VORTANEL 2031 ».

**D. Témoignages**

- **M. Bastien VORTANEL, président-directeur général** : « Nos services doivent devenir notre deuxième métier. Je veux savoir ce que le système d'information fait pour cela. »
- **Mme Gwenola PERDRIAC, directrice des services** : « Je dois vendre des abonnements avec des outils faits pour fabriquer des bateaux. »
- **Un concessionnaire de la filiale d'Europe du Sud** : « Pour louer vos bateaux, j'ai acheté mon propre logiciel. Si demain vous en imposez un autre, il faudra qu'il fasse au moins aussi bien. »
- **Mme Laurine TERVOSSE, directrice des systèmes d'information** : « On vient nous voir quand une machine s'arrête ou quand un écran manque. Personne ne nous a demandé ce que nos données de bateaux connectés pourraient rapporter. »

### ANNEXE 1.3 – Le pilotage du système d'information et la responsabilité (note de Mme Laurine TERVOSSE et demande du conseil d'administration, avril 2028)

**A. Le tableau de bord actuel**

Chaque trimestre, le comité de direction reçoit de la DSI une seule page : les dépenses du SI du trimestre comparées au budget. Aucun indicateur ne porte sur l'environnement, les personnes ou la protection des données.

**B. La demande du conseil d'administration (délibération de mars 2028)**

« Le conseil demande que le système d'information soit piloté aussi au regard de ses effets sur l'environnement et sur les personnes et de sa gouvernance. Il souhaite suivre, en plus du budget, l'énergie consommée par les serveurs et par le nuage, le renouvellement des équipements, l'accessibilité de l'application des propriétaires, la protection des données des plaisanciers et la place des femmes dans les métiers du numérique. Il recevra une synthèse chaque année ; le comité de direction suivra ces sujets chaque trimestre. »

**C. Les données disponibles, sujet par sujet (relevé de la DSI)**

| Sujet | Situation en 2027 | Données disponibles |
|---|---|---|
| Énergie des serveurs et du nuage | salle informatique de Galmerande : environ 400 MWh ; plateforme en nuage : environ 100 MWh, selon une estimation annuelle de NIMBARELLE ; soit environ 500 MWh au total | compteur électrique propre à la salle, relevé chaque mois ; estimation annuelle de l'hébergeur |
| Renouvellement des équipements | 1 300 postes de travail, ordinateurs portables et tablettes d'atelier ; tous remplacés au bout de quatre ans, par lots, quel que soit leur état ; 330 remplacés en 2027 | outil de gestion du parc (date d'achat et date de retrait de chaque équipement) ; devenir des équipements retirés non suivi |
| Accessibilité de l'application des propriétaires | jamais évaluée ; des propriétaires âgés ou malvoyants se plaignent de textes trop petits et d'alarmes difficiles à lire | aucune |
| Protection des données des plaisanciers | positions des bateaux, coordonnées des propriétaires, alarmes ; 12 traitements inscrits au registre des traitements, dont 5 revus depuis 2025 | registre des traitements tenu par la déléguée à la protection des données |
| Place des femmes dans les métiers du numérique | 7 femmes sur les 38 personnes de la DSI ; aucune parmi les 6 responsables d'équipe | données de la direction des ressources humaines |

**D. Les attentes exprimées**

- **Le directeur administratif et financier** : « Je ne veux pas d'un second tableau de bord à côté du budget. »
- **La responsable de la durabilité** : « L'état de durabilité du groupe a ses propres indicateurs. Ce que le conseil demande ici, c'est de piloter le système d'information lui-même. »

### ANNEXE 1.4 – Le contrôle des coques par la vision artificielle (note de M. Loïc DAVERNAS, directeur de la qualité, et proposition de LUMIVIRE Vision, mai 2028)

**A. Note du directeur de la qualité**

- **Les coques** sont moulées et stratifiées (couches de fibre de verre imprégnées de résine) dans les deux usines. Douze contrôleurs inspectent chaque coque à l'œil et à la lampe, à la sortie du moule.
- **Les défauts de stratification** : bulles d'air emprisonnées entre les couches, zones sèches où la résine manque, fissures fines en surface. Beaucoup ne sont découverts qu'à l'assemblage, voire chez le propriétaire, après quelques mois de navigation. Ils sont à l'origine d'environ un retour sous garantie sur quatre.
- **Les vedettes électriques** ont des coques plus légères, avec une autre résine ; les contrôleurs les connaissent encore mal.
- **Les contrôleurs** : « Si une caméra fait notre travail, que deviendrons-nous ? Et c'est nous qui allons lui apprendre le métier. »

**B. Proposition de LUMIVIRE Vision (éditeur de logiciels de vision industrielle)**

- **L'installation** : des caméras haute définition et un éclairage rasant au-dessus de chaque poste de démoulage, dans les deux usines.
- **Le modèle** : il apprend à partir d'environ 40 000 photos de coques sur lesquelles des contrôleurs ont entouré les défauts et noté leur type (bulle, zone sèche, fissure). Environ un tiers de ces photos provient d'un autre constructeur, client de LUMIVIRE Vision, qui utilise d'autres moules et d'autres couleurs de coque ; le reste proviendra des contrôleurs de CHANTIERS VORTANEL.
- **La détection** : pour chaque nouvelle coque, le logiciel analyse les images, entoure les zones suspectes, propose un type de défaut et un niveau de confiance. Le contrôleur confirme ou écarte chaque signalement, et sa décision est enregistrée.
- **Les performances annoncées** sur un jeu d'essai : le modèle laisse passer environ un défaut sur vingt et environ une zone signalée sur dix se révèle sans défaut.
- **L'argument commercial** : « Avec notre solution, plus aucun défaut ne sortira de vos usines. »

### ANNEXE 1.5 – La refonte du portail des concessionnaires (compte rendu du comité de pilotage, extraits du contrat avec KORALDIS Numérique et constats de M. Hugo FERRANDEL, chef de projet à la DSI, mai 2028)

**A. Compte rendu du comité de pilotage du 15 mai 2028**

- **Objet du projet « Portail 2 »** : remplacer le portail de 2019 par un portail plus rapide, utilisable sur tablette, traduit dans les langues du réseau, qui reprend les commandes, le configurateur, le suivi des livraisons et les demandes de garantie.
- **Contrat** : forfait signé en septembre 2027 avec KORALDIS Numérique, sur la base du cahier des charges de juin 2027. Mise en service prévue en avril 2028, annoncée désormais pour juillet 2028.
- **Périmètre** : en janvier 2028, après l'adoption de « VORTANEL 2031 », la directrice des services a demandé par courriel à KORALDIS Numérique d'ajouter la vente des abonnements d'entretien et la réservation des locations. L'ESN a accepté, sans avenant ni nouveau calendrier ; elle annonce qu'elle présentera « une facture complémentaire ».
- **Organisation** : le comité de pilotage, présidé par le directeur du réseau, s'est réuni deux fois depuis septembre 2027. M. Hugo FERRANDEL consacre la moitié de son temps au projet.
- **Utilisateurs** : six concessionnaires français ont donné leur avis sur les maquettes des écrans ; aucun concessionnaire étranger n'a été associé ; les traductions sont prévues « à la fin ». Le portail actuel compte environ 1 200 utilisateurs dans les concessions.

**B. Extraits du contrat avec KORALDIS Numérique**

| Clause | Texte |
|---|---|
| Objet | « Réalisation du portail selon le cahier des charges de juin 2027. » |
| Délais | « Mise en service en avril 2028. En cas de retard imputable au prestataire, des pénalités pourront être appliquées après accord des parties. » |
| Recette | « Le prestataire réalise les tests et remet un procès-verbal de tests. La livraison vaut acceptation à défaut de réserve du client dans les huit jours. » |
| Maintenance | « Le prestataire corrige gratuitement les anomalies signalées pendant trois mois après la mise en service. Au-delà, un contrat de maintenance sera négocié. » |
| Modifications | « Toute modification du périmètre fait l'objet d'un avenant. » |
| Code et documentation | « Le code source est conservé sur les serveurs du prestataire. » Le contrat ne prévoit ni remise de la documentation, ni conditions de fin de contrat. |

**C. Constats du chef de projet**

- **La recette** : KORALDIS Numérique teste seule, sur sa propre plateforme, et a remis en avril un procès-verbal de tests qu'elle a elle-même signé. Ni le cahier des charges ni le contrat ne fixent de critères d'acceptation ; personne chez CHANTIERS VORTANEL n'a écrit de cas de test.
- **Les échanges avec le PGI** : le portail envoie les commandes et les demandes de garantie au PGI de 2012 par des fichiers échangés chaque nuit ; ces échanges ont été écrits pour cette version du PGI, que son éditeur cessera de maintenir à la fin de 2029. Seuls deux développeurs de KORALDIS Numérique les connaissent.
- **La montée en charge** : avec la location et les abonnements, KORALDIS Numérique estime que les connexions pourraient tripler d'avril à juin, au moment des réservations ; le portail a été dimensionné pour les volumes de 2019.
- **Les comptes** : chaque concession dispose d'un seul identifiant, partagé par tous ses vendeurs et mécaniciens ; avec les abonnements, le portail contiendra les coordonnées des plaisanciers.
- **Les risques** : aucun registre des risques n'est tenu.

**D. Échelle de cotation des risques retenue par la DSI**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | rare | faible : gêne sans effet sur les ventes |
| 2 | possible | moyen : retard ou surcoût limité |
| 3 | probable | fort : service aux concessionnaires dégradé, objectif de « VORTANEL 2031 » retardé |
| 4 | quasi certaine | critique : commandes ou données du réseau bloquées ou exposées |

Criticité = probabilité × impact. Un risque de criticité égale ou supérieure à 9 est traité en priorité et suivi à chaque comité de pilotage.

### ANNEXE 1.6 – La base de connaissances techniques (note de M. Ronan QUÉLAVEN, responsable du service après-vente, et témoignages, mai 2028)

**A. Note du responsable du service après-vente**

- **Le contenu** : 900 fiches de diagnostic et de réparation, rédigées depuis 2021 par quatre techniciens du siège, en français seulement. Ce sont des documents de 10 à 20 pages, consultables depuis le portail des concessionnaires ; la recherche ne porte que sur leur titre.
- **L'usage** : en 2027, 20 % des ateliers des concessionnaires ont consulté la base au moins une fois par mois ; les autres ne l'ouvrent presque jamais.
- **La hotline** : trois techniciens du siège ont reçu 9 000 appels de mécaniciens en 2027 ; environ 60 % portaient sur une panne déjà décrite par une fiche.
- **Les contributions** : les ateliers ne peuvent ni commenter une fiche, ni en proposer une ; aucune fiche ne vient d'un atelier.
- **Les moteurs électriques** : en 2027, 150 interventions, souvent répétées sur les mêmes bateaux, ont porté sur la même panne du chargeur des vedettes électriques, réparée de façon différente d'un pays à l'autre. Un atelier de la filiale d'Europe du Sud avait trouvé la cause en 2026 ; le siège ne l'a appris que huit mois plus tard.

**B. Témoignages**

- **Un mécanicien d'un concessionnaire de la filiale d'Europe du Nord** : « Je répare à bord, au ponton, avec mon téléphone. Un document de vingt pages en français, je ne le lis pas : j'appelle la hotline. »
- **Le chef d'atelier d'un concessionnaire de la filiale d'Europe du Sud** : « Nous avons trouvé la panne du chargeur avant le siège. Personne ne nous a demandé comment. »
- **Un technicien de la hotline** : « Je réponds dix fois par jour à la même question, et je n'ai pas le temps d'écrire la fiche qui éviterait ces appels. »
- **Un rédacteur des fiches au siège** : « Nous écrivons comme des ingénieurs, pour des ingénieurs. Nous ne savons pas ce que les mécaniciens cherchent. »

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Modèle d'alignement stratégique | Henderson J. C. et Venkatraman N., « Strategic alignment: leveraging information technology for transforming organizations », IBM Systems Journal, 1993 | l'alignement croise deux axes : l'ajustement entre les choix tournés vers l'extérieur (stratégie) et l'organisation interne, et l'intégration entre le métier et les technologies de l'information ; il en résulte quatre domaines (stratégie de l'entreprise, stratégie des technologies de l'information, organisation et processus métier, infrastructures et processus du SI) qui doivent rester cohérents ; plusieurs chemins d'alignement existent, le métier pouvant entraîner le SI ou la technologie ouvrir une stratégie nouvelle |
| Tableau de bord du SI | notion de cours | sélection limitée d'indicateurs reliés aux objectifs, chacun défini par une formule, une source, une fréquence, une cible et un axe ; les dimensions environnementale, sociale et de gouvernance (ESG) s'intègrent aux autres axes au lieu de former un tableau séparé |
| Apprentissage automatique | notion de cours | un modèle apprend, à partir d'exemples dont la bonne réponse est connue (apprentissage supervisé), à classer ou à détecter des cas nouveaux ; ses erreurs se mesurent et dépendent de la qualité et de la représentativité des exemples ; l'IA générative, qui produit des contenus nouveaux, en est une autre famille |
| Règlement sur l'intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; application générale depuis le 2 août 2026 |
| Règlement général sur la protection des données | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles, dont les positions des bateaux rattachées à leurs propriétaires, sont protégées ; le registre des traitements recense les traitements de l'organisation |
| Pilotage d'un projet | notion de cours | un comité de pilotage décide aux jalons ; le périmètre, le calendrier et les risques sont tenus à jour, et tout changement de périmètre est analysé et décidé avant d'être réalisé ; le registre des risques cote, traite et suit chaque risque, y compris ceux de la maintenance, de l'évolutivité et de la sécurité |
| Plan qualité et recette | notions de cours | le plan qualité fixe les rôles, les revues, le plan de tests, les critères d'acceptation et la gestion des anomalies ; la recette, conduite par le client avec ses utilisateurs, vérifie que le livrable répond aux exigences avant de le déclarer conforme |
| Contrat au forfait avec une ESN | notion de cours | le prestataire s'engage sur un livrable défini, un prix et un délai ; le contrat précise le périmètre et ses modifications, les niveaux de service et les pénalités, la recette, la maintenance et la réversibilité (restitution des données, de la documentation et des moyens de reprendre l'application) |
| Gestion des connaissances et appropriation | notions de cours | connaissances tacites (savoir-faire des personnes) et explicites (formalisées) ; un dispositif de gestion des connaissances combine outils, pratiques et culture du partage ; il n'est adopté que s'il est utile, intégré au travail quotidien, alimenté par ses utilisateurs et reconnu |

### Travail à faire

« VORTANEL 2031 » veut faire des services le deuxième métier de CHANTIERS VORTANEL. Or le système d'information a été conçu pour produire et livrer des bateaux : il ignore le bateau après sa livraison, il n'est piloté que par son budget, la qualité des coques repose sur le seul regard des contrôleurs, la refonte du portail des concessionnaires dérive, le contrat avec l'ESN protège mal l'entreprise, et les ateliers du réseau n'utilisent pas la base de connaissances techniques. Mme Laurine TERVOSSE vous demande d'analyser l'alignement du système d'information sur la stratégie de services, de proposer son tableau de bord, d'éclairer la décision sur la vision artificielle, de redresser le projet « Portail 2 » et la relation avec KORALDIS Numérique, puis de faire adopter la base de connaissances par les ateliers. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – L'alignement du système d'information sur la stratégie de services (4 points)**

a) Présentez le modèle d'alignement stratégique de Henderson et Venkatraman, puis analysez, à partir de l'annexe 1.2, les défauts d'alignement entre le système d'information de CHANTIERS VORTANEL et sa stratégie de services, en mobilisant les quatre domaines du modèle.

b) Proposez trois évolutions du système d'information qui rétablissent l'alignement, chacune rattachée à un domaine du modèle et à un objectif de « VORTANEL 2031 ». Aucun chiffrage n'est demandé.

**1.2 – Le tableau de bord du système d'information (2,5 points)**

Après avoir précisé ce qu'apporte l'intégration des dimensions environnementale, sociale et de gouvernance à un tableau de bord du SI, proposez, à partir de l'annexe 1.3, le tableau de bord du SI destiné au comité de direction et au conseil d'administration : quatre indicateurs, dont au moins un par dimension environnementale, sociale et de gouvernance, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et deux règles de pilotage. L'état de durabilité du groupe n'est pas à traiter.

**1.3 – La vision artificielle au contrôle des coques (2 points)**

Expliquez, à partir de l'annexe 1.4, le fonctionnement de la solution de vision artificielle proposée par LUMIVIRE Vision (apprentissage sur des images annotées, modèle, détection, erreurs possibles), puis appréciez ses usages et trois de ses limites pour le contrôle des coques. Aucun calcul n'est demandé ; l'AI Act n'est à citer qu'en principe, sans classement du système au regard de ce règlement.

**1.4 – Le pilotage du projet « Portail 2 » (2,5 points)**

a) Diagnostiquez, à partir de l'annexe 1.5, trois erreurs de pilotage du projet « Portail 2 », en indiquant pour chacune sa conséquence.

b) Construisez le registre de trois risques du projet, l'un de maintenance, l'un d'évolutivité et l'un de sécurité, cotés avec l'échelle de l'annexe 1.5, avec une mesure de traitement pour chacun.

c) Proposez les éléments du plan qualité de la recette de « Portail 2 » : les tests, les critères d'acceptation et le rôle des concessionnaires. Aucun planning ni aucun chiffrage du projet ne sont demandés.

**1.5 – La relation avec KORALDIS Numérique (1,5 point)**

Indiquez, à partir de l'annexe 1.5, trois points du contrat en cours à compléter par un avenant pour sécuriser la relation avec KORALDIS Numérique, en justifiant chacun par un enjeu opérationnel et un enjeu juridique. Aucune analyse juridique détaillée n'est attendue, et aucune procédure de choix d'un prestataire n'est à organiser.

**1.6 – L'appropriation de la base de connaissances techniques (1,5 point)**

Après avoir précisé pourquoi la gestion des connaissances ne se réduit pas à un outil documentaire, proposez, à partir de l'annexe 1.6, trois leviers d'appropriation de la base de connaissances techniques par les ateliers des concessionnaires. La gestion des compétences n'est pas à traiter.
