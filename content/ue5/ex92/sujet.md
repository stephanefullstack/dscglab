# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 92

**DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES AGRONOMIQUES ET DE COLLECTE (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
