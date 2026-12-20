# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 107

**DOSSIER 2 – ORGANISER ET ANALYSER LES DONNÉES ET MAÎTRISER LES COÛTS DU SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 36, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. Autocars ESTRALVE est une société à responsabilité limitée familiale fondée en 1961 par M. Léon ESTRALVE à Tarvenne, dans le centre de la France, où se trouve toujours son siège. Elle exploite 220 autocars depuis cinq dépôts. Ses activités sont de trois ordres : quatorze lignes régulières interurbaines et 160 circuits de transport scolaire exploités pour le compte de la région, dans le cadre de conventions qui courent jusqu'en 2031 ; le transport occasionnel et le tourisme (sorties scolaires, excursions, voyages de groupes) ; depuis 2026, un service de transport à la demande dans deux communautés de communes. En 2027, l'entreprise a transporté environ 3,2 millions de voyageurs sur ses lignes régulières et 9 000 élèves chaque jour d'école, réalisé un chiffre d'affaires de 38 M€ et employé 310 salariés, dont 250 conducteurs. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ESTRALVE 2032 », adopté par la gérante et le comité de direction en décembre 2027, fixe quatre objectifs. Le premier est de développer le transport à la demande et la vente en ligne du tourisme, sans dégrader la qualité du service rendu pour le compte de la région. Le deuxième est de fiabiliser l'exploitation : ponctualité, information des voyageurs et sécurité des élèves. Le troisième est de moderniser et de sécuriser le système d'information et les données, dont une partie est partagée avec la région. Le quatrième est de réduire l'empreinte environnementale de l'entreprise, celle de sa flotte comme celle de son numérique. Le système d'information comprend un logiciel d'exploitation en mode SaaS (planification des services, affectation des conducteurs et des autocars), un système d'aide à l'exploitation et d'information des voyageurs (SAE) qui géolocalise les autocars grâce à un boîtier embarqué, les valideurs du système billettique de la région installés à bord, un logiciel de gestion de l'atelier, un logiciel de paie et de gestion des temps, un progiciel de gestion intégré pour la comptabilité et la facturation, un site de réservation pour le tourisme, une messagerie et une bureautique en nuage. La direction des systèmes d'information compte sept personnes, au siège ; le réseau et les postes de travail sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 1,5 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la gérante, Mme Clarisse ESTRALVE, petite-fille du fondateur ; le directeur de l'exploitation est M. Patrice ORBEZAC. La gérante vous confie trois travaux : situer le système d'information dans la stratégie et conduire son évolution (dossier 1) ; organiser et analyser les données et maîtriser les coûts du système d'information (dossier 2) ; contrôler, sécuriser et rendre plus sobre le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'Autocars ESTRALVE et chiffres clés

Autocars ESTRALVE est une société à responsabilité limitée familiale, fondée en 1961 par M. Léon ESTRALVE à Tarvenne, ville du centre de la France où se trouvent son siège et son premier dépôt. Son capital est détenu par la famille ESTRALVE. La société est dirigée par sa gérante, Mme Clarisse ESTRALVE, petite-fille du fondateur, qui réunit un comité de direction ; le directeur de l'exploitation est M. Patrice ORBEZAC. L'exercice coïncide avec l'année civile : l'exercice 2027, clos le 31 décembre 2027, est le dernier exercice clos.

**Les activités**

| Activité | Contenu |
|---|---|
| Lignes régulières et transport scolaire, pour le compte de la région | quatorze lignes régulières interurbaines et 160 circuits de transport scolaire, exploités dans le cadre de conventions avec la région qui courent jusqu'en 2031 |
| Transport occasionnel et tourisme | sorties scolaires, excursions, voyages de groupes |
| Transport à la demande | service exploité depuis 2026 dans deux communautés de communes |

**L'entreprise en chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Voyageurs transportés sur les lignes régulières | environ 3,2 millions |
| Élèves transportés chaque jour d'école | 9 000 |
| Chiffre d'affaires | 38 M€ |
| Salariés | 310, dont 250 conducteurs |
| Autocars | 220 |
| Dépôts | 5, dont celui de Tarvenne |
| Direction des systèmes d'information | 7 personnes, au siège |
| Dépenses du système d'information | environ 1,5 M€ |

**Le système d'information en quelques lignes**

- **Logiciel d'exploitation en mode SaaS** : planification des services, affectation des conducteurs et des autocars.
- **Système d'aide à l'exploitation et d'information des voyageurs (SAE)** : il géolocalise les autocars grâce à un boîtier embarqué.
- **Valideurs du système billettique de la région**, installés à bord : le système billettique appartient à la région ; Autocars ESTRALVE en reçoit les données de validation.
- **Logiciel de gestion de l'atelier**, **logiciel de paie et de gestion des temps**, **progiciel de gestion intégré (PGI)** pour la comptabilité et la facturation.
- **Site de réservation pour le tourisme**, **messagerie et bureautique en nuage**.
- Le réseau et les postes de travail sont confiés à une entreprise de services du numérique (ESN).

**Le plan « ESTRALVE 2032 » (décembre 2027)**

1. Développer le transport à la demande et la vente en ligne du tourisme, sans dégrader la qualité du service rendu pour le compte de la région.
2. Fiabiliser l'exploitation : ponctualité, information des voyageurs et sécurité des élèves.
3. Moderniser et sécuriser le système d'information et les données, dont une partie est partagée avec la région.
4. Réduire l'empreinte environnementale de l'entreprise, celle de sa flotte comme celle de son numérique.

### ANNEXE 2.1 – Les données de l'offre (note de Mme Armelle DOUVRESSAC, responsable des méthodes d'exploitation, janvier 2028)

**A. Où sont décrites les données de l'offre**

| Donnée | Logiciel d'exploitation | SAE | Site de réservation du tourisme | Tableur des circuits scolaires | Région |
|---|---|---|---|---|---|
| Lignes et horaires | créés par le service des méthodes : 14 lignes, environ 1 200 modifications d'horaires par an | ressaisis à la main par le poste de commandement après chaque modification | — | — | fiches horaires publiées par la région, à partir de fichiers de tableur envoyés par courriel |
| Arrêts | 1 900 arrêts, avec un code interne | 2 100 arrêts, avec un code propre au SAE et leur position | points de prise en charge des groupes, en texte libre | arrêts décrits en texte libre (« devant la boulangerie ») | 1 850 arrêts, avec un code de la région, utilisé dans les données de validation et l'information des voyageurs |
| Circuits scolaires | 160 itinéraires | ressaisis à la main | — | élèves et horaires de passage par arrêt, tenus par le service du transport scolaire | inscriptions des élèves |
| Autocars | 220, par immatriculation | par numéro de boîtier | catégories d'autocars proposées aux groupes | — | — |

Le logiciel de gestion de l'atelier désigne en outre chaque autocar par un numéro de parc.

**B. Un même arrêt dans chaque outil**

| Outil | Désignation de l'arrêt « Collège » de la ligne 6 |
|---|---|
| Logiciel d'exploitation | « COLL-L6 » |
| SAE | arrêt n° 2215 |
| Tableur des circuits scolaires | « parking du collège » (circuits 41 et 42) |
| Région | code régional « R06-0412 » |

**C. Faits relevés en 2027**

- **L'arrêt déplacé** : en octobre 2027, l'arrêt « Collège » a été déplacé de 300 mètres pour six semaines de travaux. Le poste de commandement l'a modifié dans le SAE, mais ni dans le logiciel d'exploitation ni dans le tableur des circuits, et personne n'a prévenu la région : son information des voyageurs a annoncé l'ancien arrêt pendant toute la durée des travaux.
- **Les horaires de la rentrée** : les horaires de trois lignes ont été modifiés en septembre 2027 dans le logiciel d'exploitation, puis dans le SAE. Le fichier envoyé par courriel à la région n'a été pris en compte qu'en novembre : pendant deux mois, les fiches horaires publiées par la région ne correspondaient pas aux passages réels.
- **Les codes d'arrêts** : environ 250 arrêts du SAE n'ont pas d'équivalent connu parmi les codes de la région. Une table de correspondance est tenue à la main dans un tableur ; elle n'a pas été mise à jour depuis 2025.
- **Les autocars** : douze autocars du tourisme, utilisés en remplacement sur les lignes, ne sont pas connus du SAE.
- **Les responsabilités** : le service des méthodes crée les lignes et les horaires, le poste de commandement les arrêts provisoires, le service du transport scolaire les circuits, l'atelier les autocars, le service commercial les points de prise en charge du tourisme. Personne ne répond des arrêts dans leur ensemble.

**D. La demande de la région (courrier de décembre 2027)**

À partir de janvier 2029, la région demande à chacun de ses transporteurs **un fichier unique de son offre** (lignes, arrêts désignés par les codes de la région, horaires, circuits scolaires), chaque trimestre et à chaque modification, dans le format d'échange qu'elle publie. Elle rejettera tout fichier qui comporterait un arrêt inconnu de son référentiel. Aucun détail technique des échanges n'est à traiter.

### ANNEXE 2.2 – Fréquentation et ponctualité (extraits des données de 2027 et note de Mme Sylvaine CORDELAIS, directrice administrative et financière, février 2028)

**A. Note de la directrice administrative et financière**

- **Les sources** :
  - les **données de validation** sont envoyées chaque mois par la région, sous la forme d'un fichier comportant une ligne par validation (date, heure, valideur, ligne, code régional de l'arrêt, type de titre). Les voyageurs qui achètent un ticket au conducteur et ceux qui ne valident pas n'y figurent pas : environ 15 % des voyageurs paient un ticket au conducteur, et une partie des abonnés ne valide pas. Selon les comptages, environ trois voyages sur quatre donnent lieu à une validation (2,4 millions de validations pour environ 3,2 millions de voyageurs), mais cette part varie fortement d'une ligne à l'autre ;
  - les **comptages manuels** sont réalisés chaque année, un jour de semaine de novembre, par des agents qui comptent les montées sur chaque course ; l'estimation de 3,2 millions de voyageurs de l'annexe 1.1 en est tirée ;
  - les **données de ponctualité** sont calculées par le SAE à partir de la position des autocars. Dans les dépôts de Tarvenne et B, le retard est mesuré au départ du terminus ; dans les dépôts C, D et E, à chaque arrêt. Une course est comptée « à l'heure » si son retard est inférieur à 5 minutes dans le rapport annuel remis à la région, à 3 minutes dans l'étude de ponctualité que l'exploitation a fait réaliser en 2026. Les avances ne sont comptées nulle part.
- **Les défauts relevés** :
  - environ 6 % des validations n'ont pas d'arrêt identifié, et 15 % au dépôt D : le valideur ne reçoit pas la position de l'autocar quand le boîtier du SAE est inactif ;
  - une quinzaine d'autocars roulent certains jours sans boîtier actif (pannes, autocars du tourisme utilisés en remplacement) : leurs courses n'ont aucune mesure de ponctualité ;
  - en mars et en avril 2027, après un incident de transmission, la région a envoyé deux fois environ 30 000 validations ; ces doublons n'ont jamais été retirés ;
  - au dépôt D, de juillet à octobre 2027, des autocars du tourisme sans valideur ont remplacé plusieurs autocars de la ligne 13 : les voyageurs ont alors acheté leur ticket au conducteur.
- **La question de la gérante** : « Faut-il réduire l'offre des quatre lignes les moins fréquentées et renforcer le transport à la demande ? » L'offre des lignes est décidée par la région. Une analyse doit être présentée au comité de suivi de la convention, qui réunira la région et l'entreprise en juin 2028 ; aucune négociation avec la région n'est à analyser.
- **Le transport à la demande** : il existe dans les communautés de communes A et B. Les lignes 13 et 14 desservent la communauté de communes A ; les lignes 11 et 12, des communes où il n'existe pas. En 2027, il a assuré environ 25 000 voyages ; une demande sur cinq a été refusée faute de place. Ses véhicules comptent huit places ; un autocar de ligne, 55 places.
- **Le classeur de suivi des lignes** : chaque mois, le contrôleur de gestion fusionne à la main quatre extractions (validations de la région, tickets vendus à bord relevés par la comptabilité, kilomètres réalisés du logiciel d'exploitation, réservations du transport à la demande tenues dans un tableur du standard), ce qui lui prend trois jours. Les lignes et les arrêts sont rapprochés grâce à la table de correspondance de l'annexe 2.1. Les calculs reposent sur des macros écrites par un salarié parti en 2025, que personne ne sait modifier. Les graphiques sont recopiés dans la présentation mensuelle du comité de direction ; rien ne se met à jour automatiquement. En janvier 2028, quatre versions du classeur circulaient par courriel, avec des totaux différents. Les chefs de dépôt ne reçoivent aucun chiffre.

**B. Tableau 1 – Fréquentation et ponctualité des quatorze lignes en 2027**

| Ligne | Dépôt | Validations 2027 (milliers) | Part des validations | Évolution des validations 2025-2027 | Part des kilomètres de l'offre | Validations par course | Ponctualité (retard de moins de 5 min) | Courses sans mesure de ponctualité |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Tarvenne | 432 | 18 % | + 4 % | 14 % | 34 | 94 % | 2 % |
| 2 | Tarvenne | 360 | 15 % | + 6 % | 12 % | 33 | 93 % | 2 % |
| 3 | B | 288 | 12 % | + 2 % | 10 % | 32 | 92 % | 3 % |
| 4 | C | 240 | 10 % | + 3 % | 9 % | 30 | 81 % | 4 % |
| 5 | B | 216 | 9 % | 0 % | 8 % | 30 | 93 % | 3 % |
| 6 | C | 192 | 8 % | − 2 % | 7 % | 30 | 80 % | 5 % |
| 7 | D | 168 | 7 % | + 5 % | 7 % | 26 | 84 % | 10 % |
| 8 | E | 144 | 6 % | + 1 % | 6 % | 26 | 82 % | 4 % |
| 9 | Tarvenne | 120 | 5 % | − 3 % | 6 % | 22 | 95 % | 2 % |
| 10 | E | 96 | 4 % | − 1 % | 5 % | 21 | 83 % | 5 % |
| 11 | B | 48 | 2 % | + 20 % | 4 % | 12 | 92 % | 3 % |
| 12 | C | 48 | 2 % | − 10 % | 4 % | 11 | 78 % | 5 % |
| 13 | D | 24 | 1 % | − 20 % | 5 % | 5 | 86 % | 25 % |
| 14 | E | 24 | 1 % | 0 % | 3 % | 9 | 85 % | 4 % |
| **Ensemble** | | **2 400** | **100 %** | **+ 2 %** | **100 %** | **26** | **88 %** | **5 %** |

Les validations comprennent les doublons de mars et d'avril 2027 ; la ponctualité est calculée sur les seules courses mesurées.

**C. Tableau 2 – Les quatre lignes les moins fréquentées, par tranche horaire (2027)**

| Tranche horaire | Ligne 11 : part des validations | Ligne 11 : validations par course | Ligne 12 : part | Ligne 12 : par course | Ligne 13 : part | Ligne 13 : par course | Ligne 14 : part | Ligne 14 : par course |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pointe du matin (6 h - 9 h) | 40 % | 22 | 35 % | 20 | 35 % | 9 | 45 % | 18 |
| Journée (9 h - 16 h) | 20 % | 7 | 25 % | 8 | 25 % | 3 | 15 % | 4 |
| Pointe du soir (16 h - 19 h) | 30 % | 18 | 30 % | 16 | 30 % | 8 | 35 % | 14 |
| Soirée, samedi et dimanche | 10 % | 5 | 10 % | 4 | 10 % | 2 | 5 % | 2 |
| **Ensemble** | **100 %** | **12** | **100 %** | **11** | **100 %** | **5** | **100 %** | **9** |

**D. Tableau 3 – Comptages manuels d'un jour de semaine de novembre, pour les quatre lignes**

| Ligne | Voyageurs comptés en 2025 | Voyageurs comptés en 2027 | Part des voyageurs comptés en 2027 qui ont validé |
|---|---:|---:|---:|
| 11 | 160 | 190 | 85 % |
| 12 | 250 | 230 | 70 % |
| 13 | 140 | 130 | 60 % |
| 14 | 110 | 110 | 75 % |

### ANNEXE 2.3 – La géolocalisation et l'hébergement du futur SAE (note de MOBIRANDE Systèmes, éditeur du futur SAE, et exigences de la région, février 2028)

**A. Note de MOBIRANDE Systèmes**

- **Les données produites** : le boîtier de chaque autocar envoie sa position toutes les dix secondes, de la sortie à la rentrée au dépôt, soit jusqu'à 1,3 million de positions par jour si les 220 autocars roulaient tous de 5 h 30 à 21 h 30 ; comme beaucoup d'autocars rentrent au dépôt entre deux services, de l'ordre de 300 millions par an en pratique. S'y ajoutent les événements de conduite (freinages brusques, dépassements de vitesse) et d'ouverture des portes, environ 50 000 par jour, l'état des boîtiers, les horaires réellement réalisés et les messages échangés avec le poste de commandement. Les positions alimentent en temps réel la console des régulateurs, les écrans d'information aux arrêts et l'information des voyageurs de la région, mise à jour toutes les trente secondes.
- **L'historique** : « Nous proposons de conserver toutes vos données sans limite de durée, pour vos analyses futures. » L'éditeur estime le volume à environ un demi-téraoctet par an.
- **Le rattachement aux conducteurs** : chaque position et chaque événement sont rattachés au service de conduite, donc au conducteur. L'éditeur propose un module d'analyse de l'écoconduite par conducteur.
- **L'hébergement** : le futur SAE est fourni en service (SaaS). MOBIRANDE Systèmes l'héberge chez un fournisseur de nuage public dont le siège est établi hors de l'Union européenne. Les données de production sont stockées dans un centre de données situé dans l'Union européenne ; les copies de sauvegarde, dans un autre centre de données du même fournisseur, dont la localisation n'est pas précisée. Le support technique du fournisseur est assuré depuis plusieurs pays.
- **Un fait signalé par la région** : selon sa direction juridique, le droit du pays où se trouve le siège de ce fournisseur peut l'obliger à communiquer à ses autorités des données qu'il héberge, quel que soit le pays où elles sont stockées. Aucune analyse juridique n'est attendue.

**B. Les exigences de la région (courrier de janvier 2028)**

- Pouvoir récupérer à tout moment, sans frais et dans un format ouvert, les données de son réseau : horaires réalisés, positions, ponctualité, validations rattachées aux arrêts.
- Connaître le lieu de stockage de toutes ces données, y compris des copies de sauvegarde.
- Disposer sans interruption de l'information des voyageurs en temps réel, de 5 h 30 à 21 h 30, sept jours sur sept.

**C. Le point de vue du directeur de l'exploitation**

M. Patrice ORBEZAC : « Avec dix ans de positions et d'événements, nous saurons tout de nos lignes et de nos conducteurs. Pourquoi effacer quoi que ce soit ? »

### ANNEXE 2.4 – Équiper les conducteurs (tableau de la direction des systèmes d'information et de la direction administrative et financière, et argumentaire de QUENDRALE Mobilité, mars 2028)

**A. Le besoin et les deux options**

Les 250 conducteurs remplissent à la main environ 5 500 feuilles de route par mois (prise de service, heures, kilomètres, incidents) ; deux agents ressaisissent les heures dans le logiciel de paie. Le comité de direction veut une feuille de route numérique, reliée au logiciel d'exploitation et à la paie, à partir de janvier 2029. Deux options sont étudiées, sur cinq ans (2029 à 2033) :

- **Option A** : 220 tablettes durcies achetées, fixées au poste de conduite de chaque autocar ; logiciel de feuille de route acheté (licence et maintenance annuelle) ; support assuré par l'ESN qui gère déjà le réseau et les postes de travail. Les tablettes sont garanties cinq ans ; leur durée d'usage est estimée à sept ans.
- **Option B** : 250 smartphones du marché loués avec une offre de services (renouvellement au bout de trois ans, remplacement en cas de panne), confiés chacun à un conducteur, qui le garde avec lui ; application de feuille de route de QUENDRALE Mobilité, en abonnement. Les appareils sont rendus à la fin du loyer. Les téléphones professionnels actuels des conducteurs, des modèles simples, ne permettent pas d'installer l'application ; ils restent en service dans les deux options et leur coût n'est pas repris.

**B. Coûts sur cinq ans (en milliers d'euros)**

| Poste | Option A | Option B |
|---|---:|---:|
| *Coûts figurant dans les offres* | | |
| Achat des tablettes durcies (220 × 1 500 €), première année | 330 | — |
| Loyer des smartphones, offre de services comprise | — | 400 |
| Installation des supports dans les autocars / déploiement des appareils | 50 | 20 |
| Licence du logiciel de feuille de route, première année | 120 | — |
| Maintenance du logiciel (20 k€ par an) | 100 | — |
| Abonnement à l'application (250 conducteurs × 10 € par mois) | — | 150 |
| Support par l'ESN (30 k€ par an) | 150 | — |
| Formation des conducteurs | 30 | 30 |
| **Total des offres** | **780** | **600** |
| *Coûts que les offres ne mentionnent pas (estimations de la DSI et des chefs de dépôt)* | | |
| Forfaits de données mobiles des tablettes (compris dans le loyer de l'option B) | 120 | — |
| Remplacement des appareils après casse ou vol, non couvert par la garantie ou par l'offre de services | 60 | 150 |
| Assistance aux conducteurs par la DSI (questions, pannes, appareils oubliés), l'option B ne comprenant pas de support | — | 100 |
| Temps des chefs de dépôt : remise et reprise des appareils, conducteurs saisonniers de l'été, suivi des appareils manquants | 40 | 200 |
| **Total des coûts non mentionnés** | **220** | **450** |

**C. Argumentaire de QUENDRALE Mobilité (extrait)**

« Avec notre offre, à 120 k€ par an, votre retour sur investissement est atteint en un an grâce à la fin des feuilles de route papier. Gains annuels :
- temps des conducteurs, qui ne rempliront plus leur feuille de route (10 minutes par jour) : 300 k€ ;
- ressaisie des heures par deux agents, supprimée : 100 k€ ;
- papier, impression, transport et archivage des feuilles : 40 k€ ;
- erreurs de paie évitées : 60 k€.
Soit 500 k€ de gains par an. »

**D. Remarques de Mme Sylvaine CORDELAIS, directrice administrative et financière**

- Les conducteurs sont payés selon les services planifiés : les 10 minutes gagnées chaque jour ne réduiront la paie que si les services sont replanifiés, ce qui n'est pas prévu.
- Les deux agents de saisie ne seraient pas remplacés : ils rejoindraient le standard du transport à la demande, qui refuse aujourd'hui une demande sur cinq.
- Le montant des erreurs de paie évitées est une estimation du fournisseur.
- Le déploiement se ferait dépôt par dépôt pendant six mois, durant lesquels le papier et le numérique coexisteront.
- Mme Clarisse ESTRALVE : « Je veux choisir sur ce que chaque option nous coûtera vraiment, et pas sur le prix affiché. » Aucun calcul actualisé, aucune écriture et aucune règle comptable ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel, dont la position des conducteurs géolocalisés avec leur autocar et les données des voyageurs, sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; l'organisation qui les confie à un prestataire en reste responsable ; aucune analyse juridique n'est attendue |
| Partage des données | règlement (UE) 2023/2854 du 13 décembre 2023 concernant des règles harmonisées portant sur l'équité de l'accès aux données et de l'utilisation des données (Data Act), applicable depuis le 12 septembre 2025 | il organise l'accès des utilisateurs de produits connectés aux données que ces produits génèrent ; il facilite le changement de fournisseur de services d'informatique en nuage ; aucune analyse juridique n'est attendue |
| Qualité des données | ISO/IEC 25012, modèle de qualité des données (2008) | norme internationale qui décrit la qualité des données par des caractéristiques, telles que l'exactitude, la complétude, la cohérence, l'actualité ou l'accessibilité |
| Informatique en nuage de confiance | SecNumCloud, référentiel d'exigences applicables aux prestataires de services d'informatique en nuage, version 3.2 (8 mars 2022), ANSSI | référentiel qui permet à l'ANSSI de qualifier une offre d'informatique en nuage précise ; une offre qualifiée doit notamment être protégée contre l'application de lois extra-européennes, ce qui limite la part du capital et des droits de vote du prestataire détenue hors de l'Union européenne |
| Informatique en nuage de confiance | référentiel du cloud de confiance du Cigref, version 1 (27 mai 2021), version 2 disponible | grille d'exigences fondée sur trois piliers : la sécurité, l'immunité aux lois extra-européennes et la maîtrise de la dépendance envers le fournisseur ; ce n'est ni un label ni une certification |

### Travail à faire

Les données de l'offre d'Autocars ESTRALVE sont décrites séparément dans quatre outils, au moment où la région demande un fichier unique de l'offre. Les données de fréquentation et de ponctualité sont incomplètes et mesurées de façon différente selon les dépôts, alors que la gérante doit préparer pour le comité de suivi avec la région une décision sur les quatre lignes les moins fréquentées, et que le classeur de suivi des lignes ne suffit plus. Le futur SAE produira un grand volume de données, hébergées dans le nuage d'un fournisseur établi hors de l'Union européenne, et deux options d'équipement des conducteurs sont à comparer. Mme Clarisse ESTRALVE vous demande d'organiser et d'analyser les données et de maîtriser les coûts du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données de référence de l'offre (2 points)**

Après avoir défini les données de référence, proposez, à partir de l'annexe 2.1, une organisation des données de l'offre d'Autocars ESTRALVE (lignes, arrêts, horaires, circuits scolaires, autocars) qui en garantisse la cohérence, la qualité, la circulation entre les logiciels et l'interopérabilité avec la région, en précisant quatre éléments : le référentiel unique, les identifiants, les responsabilités de mise à jour et la diffusion aux logiciels et à la région. Aucun modèle de données et aucun détail technique des échanges ne sont attendus.

**2.2 – La qualité et le cycle de vie des données de fréquentation et de ponctualité (2,5 points)**

Relevez, à partir de l'annexe 2.2, trois défauts de qualité des données de fréquentation et de ponctualité, en rattachant chacun à une dimension de la qualité des données et en montrant sa conséquence pour l'analyse. Proposez ensuite trois règles de qualité, puis trois entrées d'un dictionnaire de données, dont la ponctualité d'une course, que vous préciserez comme un indicateur par sa formule, sa source, sa fréquence, sa cible et son axe. Présentez enfin les étapes du cycle de vie de ces données. Aucune durée légale de conservation n'est à rechercher.

**2.3 – La démarche d'analyse pour les quatre lignes les moins fréquentées (2,5 points)**

Proposez, à partir de l'annexe 2.2, la démarche d'analyse qui éclairera la décision de la gérante sur les quatre lignes les moins fréquentées : trois questions à traiter, les données à mobiliser, les analyses, deux visualisations construites sur les données de l'annexe et la restitution au comité de suivi. Appréciez ensuite ce que les données disponibles permettent de conclure et ce qu'elles ne permettent pas de conclure. Aucun calcul statistique n'est demandé.

**2.4 – Le classeur de suivi et l'outil de visualisation des données (1,5 point)**

Appréciez, à partir de l'annexe 2.2, trois limites du classeur de suivi des lignes, puis indiquez ce qu'un outil de visualisation des données apporterait à Autocars ESTRALVE et à quelles conditions : données sources, droits d'accès, compétences, gouvernance des rapports. Aucun produit du marché n'est à nommer.

**2.5 – L'hébergement des données du futur SAE (2 points)**

Analysez, à partir des annexes 2.3 et 2.5, les enjeux de l'hébergement des données du futur SAE au regard du Big Data, de l'informatique en nuage et des centres de données, et de la souveraineté numérique, puis indiquez trois conditions à poser à MOBIRANDE Systèmes. Aucune analyse juridique et aucune expertise technique des infrastructures ne sont attendues.

**2.6 – Le coût total de possession des deux options d'équipement des conducteurs (2,5 points)**

Après avoir défini le coût total de possession (TCO), comparez, à partir de l'annexe 2.4, celui des deux options d'équipement des conducteurs sur cinq ans, en distinguant les coûts directs, les coûts indirects et les coûts cachés. Appréciez ensuite le retour sur investissement « en un an » annoncé par QUENDRALE Mobilité, puis recommandez une option. Les totaux se calculent de tête ; aucun calcul actualisé n'est demandé.
