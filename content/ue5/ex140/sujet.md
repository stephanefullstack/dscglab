# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 140

**DOSSIER 2 – ORGANISER, EXPLOITER ET VALORISER LES DONNÉES ET PILOTER LES COÛTS DU SI (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 47, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2029. TALVÉRANE Vétérinaires est un réseau de 62 cliniques vétérinaires constitué depuis 2009 par regroupements et rachats successifs. Société d'exercice libéral par actions simplifiée dont le siège et le premier centre hospitalier vétérinaire sont à Brévillange, une ville moyenne du nord-est de la France, elle est détenue par ses 140 vétérinaires associés, qui exercent tous dans les cliniques. Le réseau compte 48 cliniques consacrées aux animaux de compagnie, 10 cliniques mixtes qui suivent aussi des élevages de bovins et d'ovins, et 4 centres hospitaliers vétérinaires qui assurent les urgences jour et nuit, la chirurgie spécialisée et l'imagerie médicale ; 22 cliniques ont été rachetées depuis 2019. Il suit 380 000 animaux pour 260 000 propriétaires et 1 100 élevages. En 2028, son chiffre d'affaires a atteint 128 M€, dont 84 M€ de consultations et d'actes et 44 M€ de ventes de médicaments et d'aliments. TALVÉRANE emploie 1 240 personnes : 140 vétérinaires associés, 280 vétérinaires salariés, 690 auxiliaires spécialisés vétérinaires et agents d'accueil, et 130 personnes au siège. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Réseau 2032 », adopté par les associés en 2028, fixe quatre objectifs : offrir la même qualité de soins dans toutes les cliniques ; développer la prévention et le suivi à distance des animaux ; mieux accompagner les élevages, notamment dans l'usage raisonné des antibiotiques ; sécuriser les soins et réduire l'empreinte environnementale du réseau. La direction des systèmes d'information, de 24 personnes, gère un système d'information hérité des rachats : trois logiciels de gestion vétérinaire différents (dossiers médicaux des animaux, agenda, facturation, pharmacie), utilisés respectivement par 34, 18 et 10 cliniques ; un système d'archivage des images médicales dans chaque centre hospitalier ; un service de prise de rendez-vous en ligne et une application pour les propriétaires ; un progiciel de gestion pour la comptabilité, les achats et la paie ; la centrale d'achat interne et son entrepôt ; un portail des éleveurs. Les dépenses du système d'information se sont élevées à environ 5,2 M€ en 2028.

Vous êtes le directeur (la directrice) de la transformation de TALVÉRANE, recruté(e) en octobre 2028 après huit ans dans le conseil en organisation, et rattaché(e) à la directrice générale, Mme Valérie DROUSSANT. Le président, M. Marc KESSLINGER, vétérinaire associé, est élu par les associés ; le directeur des systèmes d'information, M. Julien HALVERDT, est rattaché à la directrice générale. Celle-ci vous confie trois travaux : orienter, gouverner et organiser le système d'information du réseau (dossier 1) ; organiser, exploiter et valoriser les données et piloter les coûts du SI (dossier 2) ; auditer, protéger et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de TALVÉRANE Vétérinaires et chiffres clés

TALVÉRANE Vétérinaires est une société d'exercice libéral par actions simplifiée fondée en 2009 ; elle a constitué son réseau de cliniques vétérinaires par regroupements et rachats successifs. Son siège et son premier centre hospitalier vétérinaire sont à Brévillange, ville moyenne du nord-est de la France. Son capital est détenu par ses 140 vétérinaires associés, qui exercent tous dans les cliniques. Le président, M. Marc KESSLINGER, vétérinaire associé, est élu par les associés. La directrice générale, Mme Valérie DROUSSANT, n'est pas vétérinaire ; le directeur des systèmes d'information, M. Julien HALVERDT, lui est rattaché et dirige une direction des systèmes d'information de 24 personnes. L'exercice correspond à l'année civile : l'exercice 2028, clos le 31 décembre 2028, est le dernier exercice clos.

**Les cliniques et les animaux suivis**

| Type de clinique | Nombre | Activité |
|---|---|---|
| Cliniques pour animaux de compagnie | 48 | soins des animaux de compagnie |
| Cliniques mixtes | 10 | animaux de compagnie et élevages de bovins et d'ovins |
| Centres hospitaliers vétérinaires | 4 | urgences jour et nuit, chirurgie spécialisée, imagerie médicale |
| Réseau | 62 | dont 22 cliniques rachetées depuis 2019 |

Le réseau suit 380 000 animaux, pour 260 000 propriétaires, et 1 100 élevages.

**Les chiffres clés de 2028**

| Donnée | 2028 |
|---|---|
| Chiffre d'affaires | 128 M€ |
| dont consultations et actes | 84 M€ |
| dont ventes de médicaments et d'aliments | 44 M€ |
| Effectif | 1 240 personnes |
| dont vétérinaires associés | 140 |
| dont vétérinaires salariés | 280 |
| dont auxiliaires spécialisés vétérinaires et agents d'accueil | 690 |
| dont personnes au siège | 130 |
| Dépenses du système d'information | environ 5,2 M€ |

**Le système d'information en quelques lignes**

- Trois logiciels de gestion vétérinaire différents, hérités des rachats (dossiers médicaux des animaux, agenda, facturation, pharmacie), désignés ici logiciel A, logiciel B et logiciel C, utilisés respectivement par 34, 18 et 10 cliniques.
- Un système d'archivage des images médicales dans chaque centre hospitalier.
- Un service de prise de rendez-vous en ligne et une application pour les propriétaires.
- Un progiciel de gestion pour la comptabilité, les achats et la paie.
- La centrale d'achat interne et son entrepôt.
- Un portail des éleveurs.

**Le plan « Réseau 2032 » (adopté par les associés en 2028)**

1. Offrir la même qualité de soins dans toutes les cliniques.
2. Développer la prévention et le suivi à distance des animaux.
3. Mieux accompagner les élevages, notamment dans l'usage raisonné des antibiotiques.
4. Sécuriser les soins et réduire l'empreinte environnementale du réseau.

### ANNEXE 2.1 – Les données des animaux et des propriétaires (constats de Mme Clémence ORVANDIER, responsable des données à la DSI, et extrait de fiches, mars 2029)

**A. Constats**

- **Trois façons d'enregistrer un animal** : chaque logiciel de gestion vétérinaire a sa propre fiche de l'animal. L'espèce est choisie dans une liste dans le logiciel A (chien, chat, lapin, autre animal de compagnie, bovin, ovin, équin) et dans le logiciel C, avec une autre liste (« carnivore domestique », « rongeur », « ruminant »…) ; elle est saisie en texte libre dans le logiciel B (« chien », « Chien », « canin », « CN »). La race est saisie en texte libre dans les trois logiciels. Le poids est un nombre sans unité : selon les cliniques, il est noté en kilogrammes ou en grammes.
- **L'identification des animaux** : le numéro d'identification de l'animal (puce électronique ou tatouage), qui permet de le retrouver dans le fichier national d'identification des animaux, est absent de 18 % des fiches d'animaux ; dans le logiciel B, il est souvent noté dans le champ « remarques » pour les animaux identifiés avant leur arrivée dans la clinique.
- **Les propriétaires** : les trois logiciels comptent ensemble environ 300 000 fiches de propriétaires pour 260 000 propriétaires, soit environ 40 000 fiches en double : des propriétaires fréquentent deux cliniques, ont déménagé ou ont été ressaisis avec une autre orthographe. Un animal vu dans une autre clinique du réseau, par exemple aux urgences d'un centre hospitalier, y reçoit une nouvelle fiche, sans son historique.
- **Les actes** : chaque logiciel a son propre catalogue d'actes (environ 900 codes dans le logiciel A, 1 400 dans le logiciel B et 600 dans le logiciel C) ; la vaccination annuelle d'un chien porte trois codes et trois libellés différents. Personne ne peut comparer l'activité des cliniques par type d'acte.
- **Les produits** : les médicaments et les aliments ont un code propre à chaque logiciel, sans correspondance avec les codes de la centrale d'achat, qui utilise ceux du grossiste ; 20 % des lignes de vente de produits sont saisies en « divers », avec un libellé libre. La centrale ne sait pas ce que chaque clinique vend, et les vétérinaires référents ne retrouvent pas les antibiotiques délivrés à chaque élevage.
- **Les rappels de prévention** : chaque clinique envoie les rappels de vaccination depuis son logiciel. En 2028, sur 200 000 rappels envoyés, environ 10 % concernaient un animal déjà vacciné dans une autre clinique du réseau, un animal décédé ou un propriétaire injoignable.
- **Les règles** : aucun dictionnaire des données n'existe et personne n'est désigné comme responsable d'une donnée ; chaque clinique crée ses fiches comme elle l'entend, et la DSI corrige les erreurs quand on les lui signale.
- **Ce qui est prévu** : le logiciel A doit être généralisé à toutes les cliniques en 2030 ; les données des logiciels B et C y seront reprises.

**B. Trois fiches d'un même animal (extrait)**

| Donnée | Logiciel A (centre hospitalier de Brévillange) | Logiciel B (clinique rachetée en 2022) | Logiciel C (clinique pour animaux de compagnie) |
|---|---|---|---|
| Nom de l'animal | FILOU | Filou | FILOU |
| Espèce | Chien | canin | Carnivore domestique |
| Race | Border collie | border | (vide) |
| Date de naissance | 12/03/2021 | 03/2021 | 2021 |
| Poids | 18,4 | 18400 | 18 |
| Numéro d'identification | renseigné (15 chiffres) | « voir remarques » | (vide) |
| Propriétaire | VASTRELIN Jérôme | M. VASTRELIN J. | Vastrelin Jérome |
| Téléphone | 06 xx xx xx 12 | 03 xx xx xx 45 | 06 xx xx xx 12 |
| Dernière vaccination | 15/04/2028 | 02/05/2027 | (vide) |
| Rappel de vaccination | prochain rappel prévu en avril 2029 | rappel envoyé en mai 2028 | aucun |

**C. Les besoins de « Réseau 2032 »**

- Suivre un animal d'une clinique à l'autre, notamment entre les cliniques et les centres hospitaliers, avec son dossier complet.
- Adresser à chaque propriétaire des rappels de prévention justes (vaccins, traitements antiparasitaires) et développer le suivi des animaux à distance.
- Suivre, pour chaque élevage, les visites, les vaccinations et les antibiotiques délivrés.
- Échanger avec les partenaires (fichier national d'identification des animaux, laboratoires d'analyses, assureurs d'animaux, grossiste) à partir d'identifiants communs.

### ANNEXE 2.2 – Les tableaux de suivi (inventaire et note de M. Damien FALCOURT, contrôleur de gestion, et propos recueillis, mars 2029)

**A. Les fichiers de tableur recensés**

| Domaine suivi | Nombre de fichiers | Tenus par | Alimentation |
|---|---|---|---|
| Activité des cliniques (consultations, actes) | 120 | directeurs de clinique, contrôle de gestion | extraction manuelle mensuelle des trois logiciels |
| Fréquentation et rendez-vous | 60 | accueil des cliniques | saisie à la main, à un rythme variable |
| Ventes de médicaments et d'aliments | 70 | cliniques, centrale d'achat | extraction manuelle mensuelle |
| Stocks | 50 | cliniques, centrale d'achat | comptages saisis à la main |
| **Total** | **300** | | |

**B. La note de M. FALCOURT**

- Chaque mois, j'extrais les données des trois logiciels, dans trois présentations différentes, je les recopie et je consolide les 62 cliniques : cela me prend une semaine par mois. Les chiffres du réseau arrivent au comité de direction trois semaines après la fin du mois.
- Chaque fichier a ses propres règles de calcul, rarement écrites ; plusieurs versions d'un même fichier circulent par messagerie. Deux directeurs de clinique ont construit des fichiers avec des macros ; l'un d'eux est parti en 2028, et plus personne ne sait faire fonctionner son fichier.
- Au comité de direction de février 2029, le chiffre d'affaires de janvier du centre hospitalier de Brévillange était de 1 050 k€ selon le directeur du centre et de 980 k€ selon le contrôle de gestion ; la séance a porté sur le bon chiffre. Le fichier du centre compte les ventes d'aliments et retient la date des factures ; le mien ne compte pas les aliments et retient la date des actes.
- Certains fichiers contiennent les noms et les téléphones des propriétaires, par exemple pour suivre les factures impayées, et circulent par messagerie.
- Les vétérinaires référents des élevages n'ont aucun fichier : ils reconstituent à la main, à partir des factures, les antibiotiques délivrés à chaque élevage.

**C. Les besoins de trois profils d'utilisateurs**

- **La direction du réseau** – Mme Valérie DROUSSANT, directrice générale : « Je veux chaque mois une vue du réseau (activité, chiffre d'affaires, ventes, comparaison des cliniques entre elles), avec les mêmes chiffres pour tout le monde, et pouvoir descendre jusqu'à une clinique quand un chiffre m'étonne. »
- **Les directeurs de clinique** – Mme Pauline DORSENNE, directrice d'une clinique pour animaux de compagnie : « Je veux suivre chaque semaine, sans attendre le siège, mon activité, mes rendez-vous non honorés, mes ventes et mes stocks, en les voyant pendant que je travaille dans le logiciel. Je ne suis pas informaticienne et je n'ai pas le temps de construire des tableaux. »
- **Les vétérinaires référents** – M. Yannick SOLBREUX, vétérinaire associé, référent des élevages des cliniques mixtes : « Pour chacun des élevages que je suis, je veux voir les visites, les vaccinations et les antibiotiques délivrés, et les comparer à ceux des autres élevages du réseau, y compris depuis ma tablette quand je suis dans l'élevage. Je me pose de nouvelles questions chaque mois. »

**D. Trois familles d'outils étudiées par la DSI**

| Famille d'outils | Description |
|---|---|
| Tableurs avancés partagés | classeurs communs déposés sur un espace partagé, alimentés par des extractions des logiciels, avec tableaux croisés dynamiques, filtres et graphiques |
| Outil de visualisation en libre-service | outil décisionnel relié à plusieurs sources, dans lequel des utilisateurs formés construisent et partagent leurs tableaux et leurs graphiques à partir d'un modèle de données commun préparé par la DSI ; licences par utilisateur |
| Tableaux de bord intégrés aux logiciels | tableaux de bord prêts à l'emploi fournis par l'éditeur du logiciel A : activité, rendez-vous, ventes et stocks de la clinique, mis à jour en continu, peu modifiables, limités aux données de ce logiciel |

### ANNEXE 2.3 – Deux demandes et la conservation des dossiers (courriers reçus et note de M. Hugo BERTILLAC, personne chargée de la protection des données, janvier à mars 2029)

**A. Le courrier d'un assureur d'animaux (extraits, janvier 2029)**

« Environ 30 000 animaux suivis par vos cliniques sont assurés chez nous. Nous vous proposons de vous verser 90 k€ par an (3 € par animal assuré) pour un accès permanent aux dossiers médicaux et aux factures de ces animaux : diagnostics, traitements, opérations, montants facturés. Ces données nous permettront d'ajuster le tarif de chaque contrat selon les antécédents de l'animal. Le droit européen encourage aujourd'hui le partage des données : le Data Act nous ouvre cet accès. »

**B. Le courrier d'un fabricant d'aliments pour animaux (extraits, février 2029)**

« Nous offrirons à chacun de vos clients un bon de réduction de 10 € sur nos aliments si vous nous transmettez son nom, son adresse, son adresse électronique et le poids de ses animaux, mis à jour à chaque visite. Nous lui adresserons des offres adaptées, notamment pour les animaux en surpoids. Nous vous verserons en outre 1 € par propriétaire transmis. »

La centrale d'achat de TALVÉRANE référence une partie des aliments de ce fabricant, mais aussi ceux de ses concurrents ; les aliments sont vendus dans les cliniques sur les conseils des vétérinaires et des auxiliaires.

**C. La note de M. BERTILLAC**

- Les dossiers médicaux des animaux et les factures sont rattachés à l'identité et aux coordonnées des propriétaires. Ces données ont été collectées pour soigner les animaux, délivrer les médicaments et facturer ; les propriétaires n'ont jamais été informés d'une transmission à des tiers.
- Le registre des traitements existe depuis 2027 ; aucune durée de conservation n'y est inscrite pour les dossiers des animaux ni pour les fiches des propriétaires.
- Depuis 2009, aucune donnée n'a été supprimée : environ 25 % des fiches de propriétaires concernent des personnes qui ne sont pas venues depuis plus de cinq ans.
- Les archives de 16 des 22 cliniques rachetées (dossiers, ordonnances, registres et factures antérieurs au rachat) sont restées sur les serveurs anciens de ces cliniques, avec des logiciels qui ne sont plus maintenus ; seul un ancien prestataire sait encore les lire, et aucune copie n'a été vérifiée.
- Les ordonnances et les registres des médicaments sont conservés tantôt sur papier, tantôt dans les logiciels, selon les cliniques.
- En février 2029, la direction a fixé, sur mes conseils, les durées de conservation suivantes :

| Documents | Durée de conservation fixée par la direction |
|---|---|
| Dossier médical de l'animal | 5 ans après la dernière visite de l'animal |
| Ordonnances | 5 ans après la délivrance des médicaments |
| Registres des médicaments | 5 ans après la dernière inscription |
| Factures | 10 ans après la fin de l'exercice |
| Fiche d'un propriétaire dont aucun animal n'est plus suivi | 3 ans après le dernier contact |

Ces durées sont des faits fixés par la direction : elles ne sont pas à discuter et aucune analyse juridique n'est attendue.

### ANNEXE 2.4 – Les dépenses du SI (note de Mme Isabelle TRENVAULT, directrice administrative et financière, mars 2029)

**A. Les dépenses de la DSI en 2028 (en milliers d'euros)**

| Nature | Fonctionnement | Projets | Total |
|---|---|---|---|
| Personnel de la DSI (24 personnes) | 1 500 | 300 | 1 800 |
| Licences et abonnements (trois logiciels de gestion vétérinaire, progiciel de gestion, messagerie, archivage des images) | 1 300 | 100 | 1 400 |
| Prestations (maintenance des postes et des réseaux des cliniques par des prestataires locaux, environ 600 k€ ; hébergement, assistance des éditeurs, conseil) | 700 | 300 | 1 000 |
| Matériels (postes de travail, serveurs, équipements de réseau) | 400 | 200 | 600 |
| Télécommunications | 400 | 0 | 400 |
| **Total** | **4 300** | **900** | **5 200** |

Le fonctionnement regroupe les dépenses nécessaires pour faire tourner le système d'information existant ; les projets, celles qui le transforment (en 2028 : choix et préparation du logiciel unique, nouvelle version de l'application des propriétaires).

**B. Les dépenses informatiques des cliniques**

Les cliniques achètent aussi, sans passer par la DSI, des matériels et des services informatiques, payés sur leurs frais généraux et suivis par personne. Un relevé fait en mars 2029 les estime à environ 800 k€ pour 2028 : matériels (postes supplémentaires, tablettes, imprimantes) 400 k€ ; abonnements à des services en ligne (agenda en ligne, partage de fichiers, logiciels de lecture des radiographies) 300 k€ ; petites prestations de prestataires locaux 100 k€. Toutes sont des dépenses de fonctionnement.

**C. La question des associés et les repères**

- À l'assemblée des associés de mars 2029, plusieurs associés ont demandé : « Combien coûte le SI par clinique ? Est-ce trop ? »
- Mme TRENVAULT : « Les dépenses de la DSI représentent environ 4 % du chiffre d'affaires ; elles ne comprennent pas ce que les cliniques achètent elles-mêmes. »
- Repères d'un panel de réseaux de soins multisites de taille comparable (valeurs fictives, à usage pédagogique ; coût complet du SI, achats des sites compris) :

| Ratio | Repère du panel |
|---|---|
| Coût complet du SI / chiffre d'affaires | de 3 % à 5 % |
| Part des projets dans le coût complet du SI | de 25 % à 35 % |
| Coût complet du SI par site | de 60 k€ à 90 k€ |

Conventions : montants en sommes rondes ; les ratios s'obtiennent par des additions et des divisions simples, en ordre de grandeur (par exemple, 5 % de 128 M€ représentent 6,4 M€). Aucune refacturation, aucune analyse d'écarts, aucune règle comptable et aucun calcul actualisé ne sont à traiter.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données de référence et référentiel commun | notion de cours | données partagées et stables (animaux, propriétaires, actes, produits) gérées dans un référentiel unique, avec un responsable, et diffusées aux applications qui les utilisent |
| Dictionnaire des données | notion de cours | description de chaque donnée : nom, définition, format, valeurs admises, règle de saisie ou de calcul, source, responsable |
| Qualité des données | notion de cours ; ISO/IEC 25012, norme qui décrit un modèle de qualité des données | dimensions usuelles : exactitude, complétude, unicité, cohérence, actualité, accessibilité |
| Gestion des données | DAMA-DMBOK (DAMA International), 2e édition (2017), révisée en 2024 : référentiel de bonnes pratiques | il organise la gestion des données en onze domaines de connaissance autour de la gouvernance des données, dont la qualité, les données de référence, l'intégration et l'interopérabilité, l'entrepôt et l'informatique décisionnelle |
| Interopérabilité | notion de cours | capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle est technique (formats, interfaces) et organisationnelle (responsabilités, règles communes) |
| Informatique décisionnelle | notion de cours | démarche qui collecte, nettoie, intègre, stocke et restitue les données pour aider à la décision ; le libre-service permet aux utilisateurs de construire leurs propres analyses à partir de données préparées et gouvernées |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des propriétaires (identité, coordonnées, animaux, factures), des éleveurs et des salariés sont protégées ; elles sont collectées pour des finalités déterminées et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire et conservées le temps nécessaire à la finalité ; le responsable du traitement tient un registre de ses traitements ; les données médicales des animaux ne sont pas des données de santé de personnes |
| Données des produits connectés | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12 septembre 2025 | l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la transmission à un tiers de son choix |
| Monétisation des données | autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? », 17 novembre 2025 | céder un droit de propriété sur ses données personnelles n'est pas possible dans le cadre légal actuel, et l'on ne renonce pas à ses droits sur ses données ; selon un sondage qu'elle présente, environ un tiers des personnes refusent de vendre leurs données, quel qu'en soit le prix |
| Anonymisation | autorité de contrôle française, « L'anonymisation de données personnelles », 19 mai 2020 | des données anonymisées ne permettent plus d'identifier une personne : il ne doit plus être possible d'isoler un individu, de relier des données le concernant ni d'en déduire des informations sur lui ; des données seulement pseudonymisées restent des données personnelles |
| Archivage | NF Z42-013 (AFNOR) et son équivalent international ISO 14641 : normes volontaires d'archivage électronique ; ISO 15489-1 : gestion des documents d'activité (concepts et principes) | un système d'archivage électronique conserve les documents en garantissant leur intégrité, leur lisibilité dans le temps et la traçabilité des opérations ; chaque document a une durée de conservation, puis un sort final (destruction ou conservation définitive) |
| Cycle de vie des données | notion de cours | une donnée passe par la création, le stockage, l'usage, l'archivage et la suppression ; elle est conservée tant que sa finalité le justifie, puis archivée ou supprimée |
| Contrôle de gestion du SI | notion de cours | les dépenses du SI se présentent par nature (personnel, licences, prestations, matériels, télécommunications) et par destination (fonctionnement, projets) ; les ratios de cadrage se lisent sur un périmètre identique à celui du repère auquel on les compare |

### Travail à faire

Les animaux, les propriétaires, les actes et les produits sont enregistrés différemment dans les trois logiciels de gestion vétérinaire ; 300 fichiers de tableur tiennent lieu de pilotage ; un assureur d'animaux et un fabricant d'aliments demandent des données des cliniques, alors qu'aucune donnée n'a jamais été supprimée ; les associés demandent combien coûte le système d'information. Mme DROUSSANT vous demande d'organiser, d'exploiter et de valoriser les données et de piloter les coûts du SI. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Le référentiel commun des animaux, des propriétaires, des actes et des produits (4 points)**

Présentez les principes d'organisation des données d'un système d'information : référentiel commun et données de référence, dictionnaire des données, qualité des données, interopérabilité. Relevez ensuite, à partir de l'annexe 2.1, quatre défauts des données du réseau, chacun rattaché à une dimension de la qualité, puis proposez l'organisation d'un référentiel commun des animaux, des propriétaires, des actes et des produits : identifiants, système maître et responsables des données, règles de qualité, circulation des données vers les cliniques et les partenaires. Proposez enfin un indicateur de qualité des données, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun modèle de données, aucune requête, aucun schéma de données et aucun produit du marché ne sont attendus.

**2.2 – Les outils décisionnels du réseau (4 points)**

Présentez les trois familles d'outils décisionnels décrites dans l'annexe 2.2 (tableur avancé, outil de visualisation en libre-service, tableaux de bord intégrés aux logiciels), avec une limite de chacune, en distinguant l'outil de la démarche décisionnelle. Relevez ensuite, à partir de l'annexe 2.2, trois défauts du suivi actuel, puis recommandez un outil pour chacun des trois profils d'utilisateurs, en justifiant votre choix, et présentez les quatre conditions d'un libre-service maîtrisé (modèle de données partagé, définitions communes, droits d'accès, accompagnement des utilisateurs). Aucun calcul statistique, aucune requête et aucun produit du marché ne sont attendus.

**2.3 – Les deux demandes et la conservation des dossiers (2,5 points)**

Présentez les enjeux réglementaires et économiques de la monétisation des données et de leur archivage. Répondez ensuite, à partir des annexes 2.3 et 2.5, à chacune des deux demandes (risques, conditions éventuelles, recommandation), puis proposez trois règles de conservation et d'archivage des dossiers du réseau. Aucune analyse juridique, aucune base légale à qualifier et aucune règle des assurances ne sont attendues.

**2.4 – Le coût du système d'information du réseau (2,5 points)**

Présentez les fondamentaux du contrôle de gestion appliqué au système d'information (dépenses par nature et par destination, fonctionnement et projets, coûts engagés hors de la DSI, ratios de cadrage). Reconstituez ensuite, à partir de l'annexe 2.4, le coût complet du SI de 2028 en ajoutant les dépenses des cliniques, calculez en ordre de grandeur trois ratios (coût du SI par clinique, part du chiffre d'affaires, part des projets), puis interprétez-les au regard des repères du panel et de la question des associés. Aucune refacturation, aucune analyse d'écarts et aucune règle comptable ne sont attendues.
