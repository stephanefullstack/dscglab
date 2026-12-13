# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 30

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER LE SYSTÈME D'INFORMATION SUR LA STRATÉGIE DE SERVICES ET PILOTER SES PROJETS | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES BATEAUX CONNECTÉS | 12 points | 54 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET FIABILISER LE SYSTÈME D'INFORMATION ET LES DONNÉES DE DURABILITÉ | 14 points | 1 h 03 |

Le sujet comporte 18 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de CHANTIERS VORTANEL et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | La stratégie de services et le système d'information (extraits de « VORTANEL 2031 », note de Mme Gwenola PERDRIAC, directrice des services, et témoignages, mai 2028) |
|  | Annexe 1.3 | Le pilotage du système d'information et la responsabilité (note de Mme Laurine TERVOSSE et demande du conseil d'administration, avril 2028) |
|  | Annexe 1.4 | Le contrôle des coques par la vision artificielle (note de M. Loïc DAVERNAS, directeur de la qualité, et proposition de LUMIVIRE Vision, mai 2028) |
|  | Annexe 1.5 | La refonte du portail des concessionnaires (compte rendu du comité de pilotage, extraits du contrat avec KORALDIS Numérique et constats de M. Hugo FERRANDEL, chef de projet à la DSI, mai 2028) |
|  | Annexe 1.6 | La base de connaissances techniques (note de M. Ronan QUÉLAVEN, responsable du service après-vente, et témoignages, mai 2028) |
|  | Annexe 1.7 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les données des bateaux connectés (note de M. Maël GALVEZIC, responsable des données à la DSI, mai 2028) |
|  | Annexe 2.2 | Les pannes des moteurs électriques (note de Mme Gwenola PERDRIAC, directrice des services, et tableau du bureau d'études, avril 2028) |
|  | Annexe 2.3 | Les données de navigation (note de Mme Armelle CORVENNEC, déléguée à la protection des données, courriels reçus et règles internes, mai 2028) |
|  | Annexe 2.4 | Le pilotage de l'offre « Bord Sérénité » (note de M. Fabrice LAVERNOUX, contrôleur de gestion, et tableau de bord actuel, mai 2028) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'audit des demandes de garantie (feuille de travail de Mme Solène CASTRÉVAL, auditrice interne, mai 2028) |
|  | Annexe 3.2 | Le passeport numérique du bateau (proposition de la jeune pousse QUILLARIS, note de la DSI et réactions, mai 2028) |
|  | Annexe 3.3 | Le boîtier connecté et la plateforme (note de M. Tanguy VELLORIN, responsable de la sécurité du système d'information, mai 2028) |
|  | Annexe 3.4 | Les accès et la continuité (note de M. Tanguy VELLORIN, responsable de la sécurité du système d'information, et chronologie de la panne de mars 2028) |
|  | Annexe 3.5 | Les données de l'état de durabilité (note de Mme Maëlle TRÉGOVAN, responsable de la durabilité, et extrait du rapport du vérificateur, mai 2028) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR LA STRATÉGIE DE SERVICES ET PILOTER SES PROJETS (14 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES BATEAUX CONNECTÉS (12 points)

### ANNEXE 2.1 – Les données des bateaux connectés (note de M. Maël GALVEZIC, responsable des données à la DSI, mai 2028)

**A. Les sources de données**

| Source | Données | Fréquence et volume | Où elles se trouvent |
|---|---|---|---|
| Boîtiers « VORTANEL Bord » | en navigation, un message par minute : position, vitesse et, pour les bateaux à moteur, régime, température et heures de fonctionnement du moteur ; au port, un message par heure sur l'état des batteries ; alarmes envoyées dès qu'elles se produisent (surchauffe du moteur, batterie faible, eau dans la cale, sortie d'une zone choisie par le propriétaire) | environ 90 millions de messages en 2027, dont plus de la moitié de juin à septembre ; environ 250 Go conservés depuis 2024 ; environ 1 000 bateaux de plus chaque année | plateforme en nuage de NIMBARELLE : une seule base, où tous les messages sont conservés tels qu'ils arrivent |
| Progiciel de gestion intégré (PGI) | bateaux livrés (numéro de coque, modèle, moteur, options, date de livraison, concessionnaire vendeur) ; demandes de garantie acceptées (date, pièce, panne déclarée) | quelques milliers de lignes par an | salle informatique de Galmerande |
| Portail des concessionnaires | concessionnaires et ateliers (coordonnées, pays, filiale de rattachement) ; demandes de garantie saisies par les ateliers | quelques milliers de lignes par an | portail maintenu par l'ESN |
| Application des propriétaires | comptes des propriétaires (nom, adresse électronique, bateaux rattachés) ; souscriptions à l'offre « Bord Sérénité » | environ 5 000 comptes | plateforme en nuage de NIMBARELLE |

**B. Le circuit actuel, décrit en texte**

- Les boîtiers envoient leurs messages à la plateforme en nuage par le réseau de téléphonie mobile, ou les gardent en mémoire quand le bateau est hors de portée, puis les envoient d'un coup au retour à la côte. L'application des propriétaires lit directement la base de la plateforme pour afficher la position et les alarmes.
- Un même bateau n'a pas le même identifiant partout : numéro de coque dans le PGI, numéro de série du boîtier sur la plateforme, compte du propriétaire dans l'application. La correspondance entre boîtier et coque est tenue dans un tableur par l'usine du site intérieur ; environ 150 boîtiers, remplacés ou posés par des concessionnaires, ne sont rattachés à aucune coque.
- Chaque mois, j'extrais des fichiers de la plateforme, du PGI et du portail, puis je les rapproche dans des tableurs pour produire le rapport du comité de direction : quatre jours de travail, un rapport remis le 10 du mois suivant, des chiffres qui ne concordent pas toujours d'un mois sur l'autre.
- Les ingénieurs du bureau d'études demandent à NIMBARELLE des extractions de la base pour leurs analyses : trois semaines de délai à chaque demande.
- L'équipe des données de la DSI compte deux personnes : une analyste et moi.

**C. Les besoins exprimés**

| Demandeur | Besoin |
|---|---|
| Mme Gwenola PERDRIAC, directrice des services | « Quand une alarme grave arrive (surchauffe, eau dans la cale), le concessionnaire du bateau doit être prévenu dans les minutes qui suivent, avec le bateau, son propriétaire et son historique. Aujourd'hui, seul le propriétaire la reçoit sur son téléphone. » |
| Responsable de la fiabilité au bureau d'études | « Il nous faut plusieurs années d'historique des moteurs et des batteries, rapprochées des modèles, des options et des demandes de garantie, pour comprendre les pannes. » |
| Comité de direction | un rapport mensuel fiable et produit sans ressaisie : bateaux connectés, abonnés à « Bord Sérénité », alarmes et pannes par modèle |
| Propriétaires | la position et les alarmes de leur bateau en temps réel dans l'application, comme aujourd'hui |

### ANNEXE 2.2 – Les pannes des moteurs électriques (note de Mme Gwenola PERDRIAC, directrice des services, et tableau du bureau d'études, avril 2028)

**A. Note de la directrice des services**

- **Le parc** : 300 vedettes électriques ont été livrées depuis le lancement de la gamme en 2025 ; 280 sont équipées du boîtier. Elles ont deux moteurs possibles : un moteur de 30 kW pour les vedettes de 7 à 8 mètres et un moteur de 60 kW pour celles de 9 à 10 mètres. Toutes sont encore sous garantie : leurs pannes sont connues par les demandes de garantie, que le bureau d'études rapproche à la main des données des boîtiers.
- **Une panne immobilisante** est une panne qui empêche le bateau de naviguer : remorquage, sortie gâchée, client mécontent. Les interventions sur le chargeur des vedettes électriques, dont la cause est désormais connue, ne figurent pas dans le tableau.
- **Les données des capteurs** : sur les 280 vedettes connectées, pendant la saison 2027, environ 10 % sont restées plus d'un mois sans rien envoyer (boîtier débranché, abonnement de communication expiré, capteur en panne) ; environ 5 % envoient des températures impossibles (– 40 °C ou 250 °C). Environ 8 % des messages reçus arrivent en double ou en triple : au retour à la côte, le boîtier renvoie parfois plusieurs fois les messages gardés en mémoire, datés de l'heure de leur envoi et non de l'heure de la mesure. Le compteur d'heures de fonctionnement repart à zéro quand un boîtier est remplacé.
- **Les loueurs** possèdent un quart des vedettes électriques connectées et ont subi la moitié des pannes ; leurs vedettes naviguent en moyenne trois fois plus d'heures par an que celles des plaisanciers.
- **L'hypothèse du bureau d'études** : la panne du moteur de 60 kW viendrait d'une usure du circuit de refroidissement ; elle n'est pas encore démontrée.
- **La demande du président-directeur général** : « Je veux savoir quelles pannes on peut prévoir avant que le client ne les subisse. »
- **Mon projet** : un abonnement d'entretien, à lancer avec les concessionnaires au printemps 2029, qui promettrait au propriétaire que son concessionnaire interviendra avant la panne.

**B. Pannes immobilisantes des vedettes électriques connectées, de 2025 à mars 2028**

| Moteur | Heures de fonctionnement du moteur | Vedettes | Pannes | Pannes pour 100 vedettes |
|---|---|---:|---:|---:|
| 30 kW | moins de 200 h | 70 | 4 | 6 |
| 30 kW | de 200 à 400 h | 50 | 3 | 6 |
| 30 kW | plus de 400 h | 20 | 1 | 5 |
| **30 kW** | **ensemble** | **140** | **8** | **6** |
| 60 kW | moins de 200 h | 50 | 3 | 6 |
| 60 kW | de 200 à 400 h | 50 | 10 | 20 |
| 60 kW | plus de 400 h | 40 | 18 | 45 |
| **60 kW** | **ensemble** | **140** | **31** | **22** |
| **Ensemble** | | **280** | **39** | |

Heures de fonctionnement relevées par le compteur du boîtier au moment de la panne, ou au 31 mars 2028 pour les vedettes sans panne.

**C. Alarmes reçues dans les 30 jours précédant la panne**

| Moteur | Pannes | Précédées d'une alarme de température du moteur | Sans aucune alarme | Boîtier muet pendant ces 30 jours |
|---|---:|---:|---:|---:|
| 30 kW | 8 | 1 | 6 | 1 |
| 60 kW | 31 | 22 | 5 | 4 |

Depuis 2025, 70 vedettes de 60 kW ont émis au moins une alarme de température du moteur : 22 sont tombées en panne dans les 30 jours suivants. Pour le moteur de 30 kW, 30 vedettes ont émis une telle alarme, et une seule est tombée en panne.

### ANNEXE 2.3 – Les données de navigation (note de Mme Armelle CORVENNEC, déléguée à la protection des données, courriels reçus et règles internes, mai 2028)

**A. Note de la déléguée à la protection des données**

- **Les positions** : chaque minute de navigation, le boîtier envoie la position du bateau, la date, l'heure et la vitesse. Plus de 100 millions de positions sont conservées sans limite sur la plateforme de NIMBARELLE depuis 2024, rattachées au bateau et au compte de son propriétaire. Elles disent où se trouve le propriétaire, quand il navigue, et où est le port d'attache de son bateau : ce sont des données personnelles.
- **Les usages** : l'application affiche la position actuelle et l'historique des sorties ; les propriétaires consultent presque uniquement les sorties de l'année écoulée. Le bureau d'études utilise les heures et les zones de navigation (mers chaudes ou froides) pour concevoir les bateaux ; le service commercial voudrait connaître les zones de navigation par pays.
- **Les copies** : 12 tableurs contenant des positions extraites de la plateforme sont stockés sur le serveur partagé de la DSI et du bureau d'études ; 3 d'entre eux contiennent aussi le nom et l'adresse électronique des propriétaires. Aucun n'a de date de suppression.
- **La revente** : environ 300 bateaux connectés ont changé de propriétaire en 2027. L'application ne sait pas quand un bateau est vendu : l'ancien propriétaire garde l'accès à la position du bateau tant qu'il ne l'a pas retiré lui-même de son compte, et le nouveau propriétaire voit tout l'historique des sorties depuis la livraison dès qu'il rattache le bateau à son compte.
- **L'archivage** : NIMBARELLE propose un archivage froid cinq fois moins cher que le stockage actuel, avec un délai de restitution des données de 48 heures. Son commercial conseille d'y « tout mettre, sans limite de durée, puisque cela ne coûte presque rien ».

**B. Courriels reçus**

- **Le nouveau propriétaire d'une vedette d'occasion (avril 2028)** : « En créant mon compte, j'ai découvert tous les trajets de l'ancien propriétaire depuis 2025. Et lui, voit-il encore où je navigue ? »
- **L'ancien propriétaire d'un voilier, vendu en février 2028 (mai 2028)** : « Je ne veux pas que mes trajets restent chez vous ni qu'ils soient montrés à l'acheteur. Je garde mon compte pour mon nouveau bateau VORTANEL. »
- **Un ingénieur du bureau d'études (mai 2028)** : « Je n'ai pas besoin de savoir à qui appartient le bateau. Il me faut les heures et les zones de navigation, et les données des moteurs, sur plusieurs années. »

**C. Règles internes**

- La charte des données des bateaux connectés de 2024 prévoit que « les données sont conservées tant que le boîtier est actif ».
- Le comité de direction a fixé en mai 2028, sur proposition de la déléguée à la protection des données, les durées de conservation suivantes. Ce sont des règles internes à CHANTIERS VORTANEL, et non des durées imposées par un texte.

| Données | Usages autorisés | Durée de conservation | Au terme de la durée |
|---|---|---|---|
| Positions détaillées, rattachées au bateau et à son propriétaire | application des propriétaires (position, historique des sorties, alarmes de sortie de zone) | 12 mois après leur enregistrement, et jamais au-delà d'un mois après le changement de propriétaire | suppression |
| Données techniques des moteurs et des batteries, rattachées au numéro de coque, sans position | alertes aux concessionnaires, analyses de fiabilité, garanties | 10 ans après la livraison du bateau, dont 2 ans en ligne | archivage au-delà de 2 ans, puis suppression |
| Données de navigation agrégées, sans aucun moyen d'identifier un bateau ni son propriétaire (heures et zones par modèle, par pays et par mois) | bureau d'études, service commercial | sans limite | réexamen tous les 5 ans |

### ANNEXE 2.4 – Le pilotage de l'offre « Bord Sérénité » (note de M. Fabrice LAVERNOUX, contrôleur de gestion, et tableau de bord actuel, mai 2028)

**A. Note du contrôleur de gestion**

- **L'offre** : lancée en mars 2026, « Bord Sérénité » est un abonnement annuel gratuit, que le propriétaire active puis renouvelle chaque année dans l'application des propriétaires, réservé aux bateaux équipés du boîtier : alertes sur le téléphone (alarmes du moteur et des batteries, sortie d'une zone choisie), historique des sorties et assistance téléphonique sept jours sur sept en saison.
- **Les abonnés** : 700 fin 2026, 1 500 fin 2027, 1 700 fin avril 2028, sur 5 300 bateaux connectés (5 000 fin 2027).
- **Le renouvellement** : d'après un relevé que j'ai fait à la main en janvier 2028, environ un abonné sur quatre de 2026 n'a pas renouvelé son abonnement. Personne ne sait pourquoi.
- **La satisfaction** : aucune enquête n'a été faite. L'application est notée 3 sur 5 par ses utilisateurs ; les avis négatifs citent des alertes reçues en retard ou en double.
- **Les pannes évitées** : aucune donnée ; personne ne sait si une alerte a permis d'éviter une panne.
- **Les coûts** : la plateforme de NIMBARELLE et les abonnements de communication des boîtiers ont coûté environ 600 k€ en 2027, soit environ 120 € par bateau connecté. Ces coûts croissent avec le nombre de bateaux et le volume des données, que le bateau soit abonné ou non.
- **Les concessionnaires** ne savent pas lesquels de leurs clients sont abonnés et ne reçoivent aucune alerte.

**B. Tableau de bord mensuel de la plateforme (construit par la DSI en 2026, envoyé au comité de direction et à la DSI) : extrait d'avril 2028**

| Indicateur | Avril 2028 | Avril 2027 |
|---|---:|---:|
| Bateaux connectés | 5 300 | 4 300 |
| Messages reçus (millions) | 6 | 5 |
| Volume de données reçues (Go) | 6 | 5 |
| Disponibilité de la plateforme | 99,9 % | 99,8 % |

Le tableau ne comporte ni cible, ni commentaire. Il n'a jamais été modifié depuis sa création, et son auteur a quitté la DSI fin 2027 ; sa production demande une journée par mois. Il n'est envoyé ni à la directrice des services, ni aux concessionnaires.

**C. Témoignages**

- **M. Bastien VORTANEL, président-directeur général** : « Notre abonnement connecté doit préparer l'abonnement d'entretien de 2029. Je veux savoir chaque trimestre si elle tient ses promesses. »
- **Mme Gwenola PERDRIAC, directrice des services** : « Ce tableau me dit que la plateforme fonctionne, pas si nos clients restent ni si l'offre vaut ce qu'elle coûte. »
- **Mme Laurine TERVOSSE, directrice des systèmes d'information** : « Nous avons fait ce tableau avec les données que nous avions. Personne ne nous a dit ce qu'il fallait suivre. »

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel, dont les positions d'un bateau rattachées à son propriétaire, sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; leur protection est prise en compte dès la conception d'un traitement et par défaut ; le responsable du traitement tient un registre de ses traitements ; des données pseudonymisées (le nom remplacé par un code) restent des données personnelles, alors que des données rendues réellement anonymes n'en sont plus ; aucune analyse juridique n'est attendue |
| Gestion des données | DAMA-DMBOK (Data Management Body of Knowledge), 2e édition (2017), révision lancée en 2024, DAMA International | référentiel de bonnes pratiques, et non norme, qui organise la gestion des données en onze domaines autour de la gouvernance, dont l'architecture des données, l'intégration et l'interopérabilité, la qualité, la sécurité et les données de référence |

### Travail à faire

Les boîtiers « VORTANEL Bord » envoient chaque année des dizaines de millions de messages, mais CHANTIERS VORTANEL n'en tire presque rien : les données sont dispersées et rapprochées à la main, les pannes des moteurs électriques ne sont pas anticipées, les positions des plaisanciers sont conservées sans limite, et l'offre « Bord Sérénité » est pilotée par des indicateurs techniques. Mme Laurine TERVOSSE vous demande de proposer l'architecture des données des bateaux connectés, d'organiser le traitement et l'analyse des données des capteurs, de fixer le cycle de vie des données de navigation, puis de revoir le pilotage de l'offre « Bord Sérénité ». Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – L'architecture des données des bateaux connectés (3,5 points)**

Après avoir défini une architecture orientée données, proposez, à partir de l'annexe 2.1, l'architecture adaptée aux flux des boîtiers « VORTANEL Bord » et aux données du PGI, du portail des concessionnaires et de l'application des propriétaires : les zones de stockage et leur rôle, les traitements en continu et par lots, et les restitutions destinées à chaque public. Indiquez deux limites de cette architecture. Aucun schéma technique d'infrastructure, aucun modèle de données ni aucune requête ne sont attendus.

**2.2 – Les pannes des moteurs électriques (4 points)**

a) Après avoir rappelé les étapes d'une chaîne de traitement des données, décrivez, à partir de l'annexe 2.2, celle des données des capteurs des vedettes électriques, de la collecte à la restitution, en précisant le traitement des capteurs muets ou aberrants et des messages en double.

b) Tirez des tableaux de l'annexe 2.2 trois constats argumentés.

c) Après avoir distingué les analyses descriptive, exploratoire et prédictive, recommandez celle qui répond à la demande du président-directeur général et au projet d'abonnement d'entretien, et indiquez deux conditions de sa réussite. Aucun calcul statistique ni aucun algorithme ne sont demandés.

**2.3 – Le cycle de vie des données de navigation (2 points)**

Après avoir défini le cycle de vie des données, proposez, à partir des annexes 2.3 et 2.5, les règles qui s'appliquent aux données de navigation des plaisanciers à chaque étape, de leur création à leur suppression, en tenant compte de la revente des bateaux et des principes du RGPD. Aucune analyse juridique n'est attendue.

**2.4 – Le pilotage de l'offre « Bord Sérénité » (2,5 points)**

a) Après avoir précisé ce qu'est la revue d'un dispositif de pilotage, appréciez, à partir de l'annexe 2.4, le tableau de bord actuel de l'offre « Bord Sérénité » : trois faiblesses.

b) Proposez la revue et l'amélioration continue de ce dispositif : trois améliorations, deux indicateurs précisés chacun par sa formule, sa source, sa fréquence, sa cible et son axe, et le rythme de la revue. Aucun calcul de coût ni aucune analyse d'écarts ne sont demandés.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET FIABILISER LE SYSTÈME D'INFORMATION ET LES DONNÉES DE DURABILITÉ (14 points)

### ANNEXE 3.1 – L'audit des demandes de garantie (feuille de travail de Mme Solène CASTRÉVAL, auditrice interne, mai 2028)

**A. La mission**

- **Origine** : le comité de direction a demandé cet audit en février 2028, après l'adoption de « VORTANEL 2031 », dont le deuxième objectif est de réduire de moitié les retours sous garantie. Le président-directeur général attend mon rapport pour la fin de juin 2028 : « Je veux savoir ce qui ne va pas et par quoi commencer. »
- **Objet** : le processus de traitement des demandes de garantie, depuis la saisie d'une demande par l'atelier d'un concessionnaire jusqu'au remboursement du concessionnaire et à la transmission des données aux ingénieurs. Les conditions de la garantie (durée, pièces couvertes) sont fixées par les contrats avec les concessionnaires et ne font pas partie de la mission.
- **Volumes** : environ 5 000 demandes reçues en 2027 ; environ 6 M€ remboursés aux concessionnaires (pièces et main-d'œuvre) en 2027, contre 5 M€ en 2025 ; six gestionnaires au service garantie, à Galmerande.

**B. Le processus tel qu'il fonctionne**

1. L'atelier du concessionnaire saisit la demande sur le portail des concessionnaires : numéro de coque, pièce, description de la panne en texte libre, heures de main-d'œuvre, photos.
2. Chaque nuit, le portail transmet les demandes au PGI.
3. Un gestionnaire du service garantie examine la demande dans le PGI et l'accepte ou la refuse.
4. Pour les pièces de plus de 500 €, le concessionnaire doit renvoyer la pièce remplacée à l'usine pour expertise.
5. Le concessionnaire est remboursé chaque mois des demandes acceptées.
6. Chaque mois, les demandes acceptées sont transmises au bureau d'études et à la qualité, qui analysent les pannes.

**C. Constats bruts (sondage sur un échantillon de 200 demandes de 2027, dont toutes celles de plus de 5 000 € du premier trimestre, et entretiens)**

| N° | Constat | Éléments recueillis |
|---|---|---|
| 1 | Photos non obligatoires | Le portail accepte une demande sans photo. 90 demandes de l'échantillon sur 200, soit 45 %, n'en comportent aucune ; elles ont été acceptées sur la seule description de l'atelier. |
| 2 | Acceptation au-dessus du seuil par une seule personne | La note de service de 2020 impose, au-dessus de 5 000 € par demande, l'accord du responsable du service garantie en plus de celui du gestionnaire. Le PGI permet à chaque gestionnaire d'accepter seul une demande, quel que soit son montant. Sur les 30 demandes de plus de 5 000 € de l'échantillon, 22, soit environ trois sur quatre, ont été acceptées par une seule personne. |
| 3 | Pièces remplacées non rapprochées des retours | Le PGI n'enregistre pas le retour des pièces. Le magasin de l'usine reçoit des colis sans référence à une demande. Sur les 60 demandes de l'échantillon dont la pièce devait être renvoyée, 24 pièces, soit 40 %, n'ont jamais été reçues ; aucune relance n'a été faite et toutes ces demandes ont été remboursées. |
| 4 | Doublons de demandes | Le portail ne signale pas une demande portant sur le même bateau, la même pièce et la même panne qu'une demande déjà saisie. L'échantillon compte 12 doublons, saisis à quelques jours d'intervalle, dont 9 ont été remboursés deux fois. |
| 5 | Délais de traitement non mesurés | Ni le portail ni le PGI ne restituent le délai entre la saisie d'une demande et le remboursement. Reconstitué à la main sur l'échantillon, il va de deux jours à quatre mois. Les concessionnaires s'en plaignent, sans que le service garantie puisse leur répondre. |
| 6 | Données de garantie ressaisies dans un tableur | Chaque mois, un technicien de la qualité exporte du PGI les quelque 400 demandes acceptées, les recopie dans un tableur partagé et classe chaque panne dans l'une des 35 familles du bureau d'études, à partir de descriptions rédigées dans les langues du réseau. Sur 50 lignes vérifiées, 6, soit environ une sur huit, comportent une erreur de pièce ou de famille de panne. Ce tableur sert à suivre l'objectif de réduction des retours sous garantie. |

**D. Entretiens**

- **Le responsable du service garantie** : « Avec six gestionnaires pour 5 000 demandes, nous acceptons ce qui paraît plausible. Nous n'avons jamais eu le temps de vérifier les pièces renvoyées. »
- **Un concessionnaire de la filiale d'Europe du Sud** : « J'attends parfois trois mois mon remboursement, et personne ne sait me dire où en est ma demande. »
- **Le directeur administratif et financier** : « Le coût de la garantie augmente plus vite que le nombre de bateaux livrés. Je ne sais pas quelle part tient aux pannes et quelle part tient à nos contrôles. »

### ANNEXE 3.2 – Le passeport numérique du bateau (proposition de la jeune pousse QUILLARIS, note de la DSI et réactions, mai 2028)

**A. Proposition de QUILLARIS**

- **Le besoin** : environ 35 000 bateaux VORTANEL naviguent encore, et environ 1 200 changent de propriétaire chaque année. Pour sa revente certifiée d'occasion, CHANTIERS VORTANEL veut que l'acheteur puisse se fier à l'historique du bateau.
- **La solution** : un « passeport VORTANEL » tenu sur un registre distribué permissionné. Chaque participant autorisé tient une copie du registre sur son propre serveur (un « nœud ») : CHANTIERS VORTANEL, ses trois filiales, deux assureurs de bateaux de plaisance, un groupement d'experts maritimes et les concessionnaires qui le souhaitent. Seuls des participants identifiés et admis par le groupe peuvent écrire et valider.
- **Le fonctionnement annoncé** : chaque événement de la vie du bateau (livraison, entretien, réparation, sinistre, changement de propriétaire) est enregistré par le participant qui l'a réalisé, signé par lui et daté. Les nouveaux enregistrements sont regroupés et validés par l'accord d'une majorité des nœuds, sans calcul intensif, puis ajoutés à la suite des précédents, chacun portant une empreinte du bloc précédent. L'acheteur d'un bateau d'occasion consulte l'historique à partir d'un code imprimé dans le bateau.
- **L'argument commercial** : « Un historique infalsifiable, la confiance sans intermédiaire. »
- **Les coûts annoncés** : environ 400 k€ de mise en place, puis environ 150 k€ par an, soit environ 1,2 M€ sur cinq ans ; chaque concessionnaire qui veut son propre nœud paie en outre environ 5 k€ par an, les autres passent par un nœud tenu par QUILLARIS. Délai de mise en place : neuf mois.

**B. L'alternative proposée par la DSI**

Une base de données centralisée, le « carnet VORTANEL », hébergée par CHANTIERS VORTANEL : les concessionnaires y saisissent les entretiens et les réparations depuis le portail ; un journal d'audit, que personne ne peut modifier, conserve l'auteur, la date et le contenu de chaque saisie et de chaque correction ; l'acheteur consulte l'historique certifié par CHANTIERS VORTANEL. Coût estimé : environ 150 k€ de développement, puis environ 30 k€ par an, soit environ 0,3 M€ sur cinq ans. Délai : six mois.

**C. Réactions**

- **Sur 20 concessionnaires consultés**, 14 refusent que d'autres concessionnaires voient le nom de leurs clients et les prix de leurs entretiens. Un petit concessionnaire : « Tenir un serveur pour un registre, je n'en ai ni les moyens ni les compétences. »
- **La directrice des services** : « Pour les bateaux de plus de cinq ans, environ 40 % des entretiens sont faits hors du réseau, par des chantiers indépendants ou par les propriétaires eux-mêmes. Qui les enregistrera ? »
- **Un expert maritime** : « Un historique n'a de valeur que si quelqu'un vérifie ce qui y est écrit. Une facture d'entretien inventée reste fausse, même bien datée. »
- **Un assureur** : « Nous serions intéressés par l'historique des sinistres, à condition de ne pas porter les coûts du projet. »
- **La directrice des systèmes d'information** : « Les noms des propriétaires successifs sont des données personnelles. Que fera-t-on si un ancien propriétaire demande à ne plus y figurer, dans un registre qu'on ne peut pas modifier ? »

### ANNEXE 3.3 – Le boîtier connecté et la plateforme (note de M. Tanguy VELLORIN, responsable de la sécurité du système d'information, mai 2028)

- **Le boîtier « VORTANEL Bord »** est fabriqué par un sous-traitant électronique selon le cahier des charges de CHANTIERS VORTANEL, qui le met sur le marché sous sa propre marque et en écrit le logiciel. Il est vendu avec les bateaux dans les 30 pays du réseau ; 72 % du chiffre d'affaires est réalisé à l'export.
- **Les mises à jour** du logiciel des boîtiers sont envoyées à distance par deux développeurs de la DSI, quatre fois en 2027. Aucune procédure écrite ne fixe qui décide une mise à jour, comment elle est vérifiée avant l'envoi, ni comment revenir en arrière. Le mardi 12 octobre 2027, une mise à jour a empêché 300 bateaux d'envoyer leurs alarmes pendant quatre jours.
- **Une vulnérabilité** a été signalée le mardi 11 janvier 2028 par un chercheur en sécurité indépendant, par un courriel adressé au service client : elle permettait de lire les messages d'un boîtier à partir de son seul numéro de série. Le courriel est parvenu à la DSI trois semaines plus tard ; la correction a été installée le mardi 18 avril 2028. Nous ne savons pas si quelqu'un a exploité cette faille. CHANTIERS VORTANEL n'a aucune politique de signalement des vulnérabilités : ni adresse dédiée, ni délai de réponse, ni suivi ; le chercheur a annoncé qu'il publierait sa découverte.
- **L'outil d'installation des boîtiers**, ouvert aux ateliers des 140 concessionnaires pour vérifier qu'un boîtier posé ou remplacé émet bien, affiche la dernière position de n'importe quel bateau connecté à partir de son numéro de boîtier, quel que soit le concessionnaire qui l'a vendu. Cet affichage n'avait pas été prévu dans la conception de l'outil.
- **La plateforme en nuage** est exploitée par NIMBARELLE. Le contrat signé en 2023 ne fixe aucune exigence de sécurité, et NIMBARELLE n'annonce aucune certification de sa sécurité. Nous ne savons pas où sont les copies de sauvegarde des données des boîtiers.
- **L'organisation** : la sécurité du boîtier et de la plateforme est traitée au fil des incidents ; il n'existe ni analyse des risques, ni politique de sécurité couvrant les produits connectés.
- **Un grand loueur de la filiale d'Europe du Nord** demande désormais à ses fournisseurs d'équipements connectés « la preuve d'une démarche de sécurité reconnue, et un engagement sur la durée des mises à jour de sécurité ».

### ANNEXE 3.4 – Les accès et la continuité (note de M. Tanguy VELLORIN, responsable de la sécurité du système d'information, et chronologie de la panne de mars 2028)

**A. Les accès au portail des concessionnaires et aux serveurs**

- **Les identifiants des concessionnaires** : le portail compte 160 identifiants de concessionnaires actifs, alors que le réseau compte 140 concessionnaires. Chaque concession reçoit un seul identifiant à son entrée dans le réseau, partagé par ses vendeurs et ses mécaniciens, soit environ 1 200 utilisateurs ; il est protégé par un mot de passe qui n'est jamais changé. Les 20 identifiants des concessionnaires qui ont quitté le réseau depuis 2019 n'ont jamais été désactivés : deux ont servi en 2028, dont celui d'un ancien concessionnaire qui vend désormais les bateaux d'un concurrent.
- **Les droits** : tous les identifiants ont les mêmes droits (commandes, prix d'achat des bateaux et remises, demandes de garantie, suivi des livraisons), quel que soit le métier de l'utilisateur.
- **Les arrivées et les départs** : le directeur du réseau décide de l'entrée et de la sortie des concessionnaires, mais il n'en informe pas la DSI ; un nouveau salarié d'une concession reçoit l'identifiant de ses collègues.
- **L'ESN KORALDIS Numérique** : ses cinq intervenants utilisent un même compte administrateur, actif en permanence et protégé par un simple mot de passe, pour accéder à distance au portail et au serveur des échanges avec le PGI. Aucune trace ne permet de savoir lequel d'entre eux a fait quoi.
- **La revue des accès** : personne ne revoit jamais la liste des identifiants ni leurs droits.

**B. Chronologie de la panne de la salle informatique de Galmerande**

| Date et heure | Événement |
|---|---|
| lundi 6 mars 2028, 5 h 30 | Panne de la climatisation de la salle informatique ; les serveurs s'arrêtent par surchauffe, dont celui du PGI ; une partie du matériel est endommagée. |
| lundi 6 mars, 7 h | Les deux usines ne peuvent plus lancer les ordres de fabrication ni sortir les pièces du magasin : ces informations n'existent que dans le PGI. Les équipes de production sont affectées au rangement et à la formation. |
| lundi 6 mars, 14 h | La copie de sauvegarde du vendredi 3 mars au soir, faite chaque soir du lundi au vendredi sur des disques placés dans la même salle, est incomplète ; personne ne l'avait remarqué. Seule celle du jeudi 2 mars au soir est utilisable. |
| mercredi 8 mars 2028, 6 h | Le PGI redémarre sur un serveur prêté par son éditeur. Toutes les saisies du vendredi 3 mars (réceptions, sorties de stock, avancement des coques) sont perdues ; leur ressaisie prend deux semaines. |
| mars et avril 2028 | 25 bateaux sont livrés aux concessionnaires avec une à trois semaines de retard, au début de la saison. |

**C. Constats et attentes**

- **Les sauvegardes** : la restauration du PGI n'avait été essayée qu'une fois, en 2021. Il n'existe aucun site de secours ; le site intérieur, à 60 km, dispose d'un local technique peu utilisé.
- **Les procédures** : aucun plan ne prévoit comment les usines, le magasin ou le service des livraisons travaillent sans le PGI, ni qui décide pendant la crise.
- **Le directeur de l'usine de Galmerande** : « Avec des ordres de fabrication imprimés à l'avance, nous pouvons tenir une demi-journée sans le PGI ; au-delà, les équipes s'arrêtent. »
- **La responsable du magasin du site intérieur** : « Ressaisir une heure de mouvements de stock, c'est faisable. Une journée entière, comme en mars, ce sont des semaines d'erreurs de stock. »
- **Le directeur administratif et financier** : « La comptabilité peut attendre quelques jours, pas les usines. »

### ANNEXE 3.5 – Les données de l'état de durabilité (note de Mme Maëlle TRÉGOVAN, responsable de la durabilité, et extrait du rapport du vérificateur, mai 2028)

**A. Note de la responsable de la durabilité**

- **Le contexte** : le groupe a publié volontairement trois états de durabilité conformes aux ESRS, pour les exercices 2025, 2026 et 2027. Les banques et les grands loueurs les lisent de près, et le troisième objectif de « VORTANEL 2031 » (réduire de 30 % l'empreinte carbone par bateau) ne pourra être suivi qu'avec des données fiables.
- **Les données collectées** :

| Données | Source | Mode de collecte |
|---|---|---|
| Énergie des deux usines (électricité, gaz) | factures des fournisseurs, compteurs | tableur rempli chaque trimestre par le service technique de chaque usine et envoyé par courriel |
| Résines et fibres de verre consommées | achats enregistrés dans le PGI | extraction du PGI retraitée dans un tableur par la qualité |
| Déchets de composites (chutes de stratification, moules usagés) | bordereaux papier des prestataires de collecte | saisie dans un tableur par chaque usine |
| Transport des bateaux livrés (camions, navires) | factures des transporteurs | distances estimées par le service des livraisons dans un tableur |
| Données sociales (effectifs, accidents du travail, heures de formation) | logiciel de paie pour CHANTIERS VORTANEL ; tableurs pour les filiales | tableur envoyé par chacune des trois filiales |

- **La consolidation** : une quarantaine de tableurs, reçus par courriel en plusieurs versions, sont consolidés à la main par une assistante et moi ; il nous a fallu dix semaines au printemps 2028.
- **Les formules** : elles sont modifiées d'une année à l'autre par ceux qui remplissent les tableurs, sans trace. Pour l'exercice 2027, une formule modifiée dans le tableur du site intérieur a compté deux fois la consommation de gaz d'un trimestre : l'énergie de ce site était surestimée d'environ 10 %. C'est le vérificateur qui l'a découvert.
- **Les définitions** : la filiale d'Europe du Nord compte ses effectifs en personnes, celle d'Europe du Sud en équivalents temps plein ; certaines filiales comptent tous les accidents du travail, d'autres seulement ceux qui entraînent un arrêt ; les formations en ligne sont comptées ou non selon les filiales.
- **La DSI** : son rôle n'a jamais été défini. Elle a appris en avril 2028 que l'état de durabilité reprenait des extractions du PGI.
- **Le format** : les banques souhaitent recevoir l'état de durabilité dans un format électronique lisible par une machine ; nous publions un document mis en page.

**B. Extrait du rapport du vérificateur sur l'état de durabilité de l'exercice 2027 (observations)**

Le vérificateur est un cabinet indépendant que le groupe a choisi, à la demande de ses banques.

1. Les modalités de collecte et de calcul ne sont décrites par écrit pour aucun des indicateurs environnementaux, et pour une partie seulement des indicateurs sociaux.
2. Pour plusieurs indicateurs, nous n'avons pas pu relier le chiffre publié aux documents sources (factures, bordereaux, extractions) : il manque une piste d'audit entre les sources et l'état publié.
3. Une erreur de calcul dans un tableur a conduit à surestimer la consommation d'énergie du site intérieur ; elle a été corrigée avant publication.
4. Les définitions des indicateurs sociaux ne sont pas homogènes entre les entités du groupe, ce qui nuit à la comparabilité des chiffres consolidés.
5. Les tableurs ne sont protégés par aucun contrôle d'accès : toute personne qui les reçoit peut les modifier, et les modifications ne sont pas conservées.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Diagnostic d'audit | notion de cours | pour chaque constat établi par des faits : le risque qu'il fait courir, sa cause, la recommandation, la priorité, le responsable et l'échéance ; une conclusion adressée au destinataire du rapport donne l'appréciation d'ensemble et les actions prioritaires |
| Registres distribués | ISO 22739:2024, Chaînes de blocs et technologies de registres distribués — Vocabulaire (2e édition) | norme qui fixe le vocabulaire des chaînes de blocs et des registres distribués ; ce n'est pas une norme d'exigences |
| Cyber-résilience des produits connectés | Règlement (UE) 2024/2847 du 23 octobre 2024 (Cyber Resilience Act) | exigences de cybersécurité pour les produits comportant des éléments numériques mis sur le marché, à la charge des fabricants : sécurité dès la conception, gestion des vulnérabilités, mises à jour de sécurité, marquage CE ; signalement des vulnérabilités activement exploitées et des incidents graves depuis le 11 septembre 2026 ; application générale le 11 décembre 2027 |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les positions des bateaux rattachées à leurs propriétaires, les noms des propriétaires et les données des salariés sont des données personnelles ; elles sont limitées à ce qui est nécessaire, accessibles aux seules personnes qui en ont besoin et protégées par des mesures de sécurité adaptées, dès la conception et par défaut ; une violation de données présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures ; aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022 | norme internationale volontaire, certifiable, qui fixe les exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques et sur l'amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques) |
| Continuité d'activité | ISO 22301:2019 | norme internationale volontaire qui fixe les exigences d'un système de management de la continuité d'activité : analyse des effets d'une interruption sur l'activité, plans de continuité, exercices réguliers |
| Information en matière de durabilité | Directive (UE) 2022/2464 (CSRD), modifiée par les directives (UE) 2025/794 et 2026/470 (« Omnibus I ») | les informations de durabilité portent sur les impacts de l'entreprise sur l'environnement et les personnes et sur les effets des enjeux de durabilité sur l'entreprise (double matérialité) ; elles sont publiées dans un état de durabilité et vérifiées par un tiers indépendant ; CHANTIERS VORTANEL publie volontairement selon les ESRS : son assujettissement n'est pas à déterminer |
| Normes de durabilité | Règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027, avec option pour l'exercice 2026 | deux normes transversales (exigences générales, informations générales) et des normes thématiques environnementales (climat, pollution, eau, biodiversité, ressources et économie circulaire), sociales (personnel de l'entreprise, travailleurs de la chaîne de valeur, communautés affectées, consommateurs et utilisateurs finaux) et de gouvernance (conduite des affaires) ; le périmètre de l'état de durabilité est celui du groupe |
| Format électronique | Directive (UE) 2026/470 (« Omnibus I ») | le balisage électronique de l'état de durabilité n'est pas exigible tant que les règles correspondantes ne sont pas adoptées |

### Travail à faire

« VORTANEL 2031 » veut réduire de moitié les retours sous garantie, certifier l'historique des bateaux d'occasion, sécuriser les bateaux connectés et publier un état de durabilité fiable. Or le traitement des demandes de garantie est peu contrôlé, le passeport numérique proposé par une jeune pousse reste à évaluer, le boîtier connecté et sa plateforme sont sécurisés au fil des incidents, les accès au portail et la continuité du PGI ne sont pas maîtrisés, et les données de durabilité circulent dans des tableurs. Mme Laurine TERVOSSE vous demande d'aider l'auditrice interne à rédiger son diagnostic, d'éclairer la décision sur le passeport numérique, de situer le boîtier et la plateforme au regard des textes et des normes qui les concernent, de proposer la gestion des accès et la continuité du PGI, puis de définir le rôle du système d'information et de la DSI dans la fiabilité de l'état de durabilité. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Le diagnostic d'audit des demandes de garantie (2,5 points)**

Rédigez, à partir de l'annexe 3.1, le diagnostic d'audit du processus de traitement des demandes de garantie : pour quatre des six constats, précisez le risque, la cause, la recommandation et la priorité, puis rédigez la conclusion adressée au président-directeur général, en huit lignes au plus. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus ; les conditions de la garantie ne sont pas à discuter.

**3.2 – Le passeport numérique du bateau (2 points)**

a) Expliquez, à partir de l'annexe 3.2, le fonctionnement du registre distribué permissionné proposé par QUILLARIS (registre partagé, consensus, horodatage, immuabilité), en le distinguant de la base de données centralisée proposée par la DSI.

b) Appréciez la valeur ajoutée, les coûts et trois limites du registre distribué face à la base centralisée, puis recommandez une solution. Aucun calcul n'est demandé.

**3.3 – Le boîtier connecté et la plateforme au regard des textes et des normes (3 points)**

Après avoir précisé la nature de chacun d'eux, présentez, à partir des annexes 3.3 et 3.6, ce que le Cyber Resilience Act, le RGPD et la norme ISO/IEC 27001:2022 imposent ou apportent, en principe, au boîtier « VORTANEL Bord » et à la plateforme en nuage, et proposez une action pour chacun d'eux. Aucune analyse juridique, aucune démarche de reconnaissance formelle d'une norme et aucun essai technique de sécurité ne sont attendus.

**3.4 – Les accès et la continuité (3 points)**

a) Proposez, à partir de l'annexe 3.4, le dispositif de gestion des identités et des accès des concessionnaires et de KORALDIS Numérique : cycle de vie des comptes, droits, authentification et revue des accès.

b) Après avoir distingué le plan de continuité d'activité (PCA) et le plan de reprise d'activité (PRA), proposez les grandes lignes du PCA et du PRA du PGI qui pilote les deux usines, avec une durée maximale d'interruption et une perte de données maximale admissibles justifiées par l'annexe. Aucun réglage d'équipement ni aucun chiffrage ne sont demandés.

**3.5 – La fiabilité des données de l'état de durabilité (3,5 points)**

a) Présentez, à partir des annexes 3.5 et 3.6, ce que la CSRD et les ESRS exigent en matière de collecte, de traçabilité et de fiabilité des données de durabilité, et ce que cela implique pour CHANTIERS VORTANEL, qui publie volontairement son état de durabilité.

b) Proposez trois mesures qui définissent le rôle du système d'information et de la DSI pour fiabiliser l'état de durabilité de CHANTIERS VORTANEL. Aucun assujettissement n'est à déterminer, aucun indicateur n'est à calculer et la gouvernance de la responsabilité sociétale n'est pas à traiter.
