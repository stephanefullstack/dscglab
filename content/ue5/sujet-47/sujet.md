# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 47

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ORIENTER, GOUVERNER ET ORGANISER LE SYSTÈME D'INFORMATION DU RÉSEAU | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER, EXPLOITER ET VALORISER LES DONNÉES ET PILOTER LES COÛTS DU SI | 13 points | 58 min |
| DOSSIER 3 | AUDITER, PROTÉGER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION | 13 points | 59 min |

Le sujet comporte 19 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de TALVÉRANE Vétérinaires et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | « Comment nous suivons les nouveautés » (constats et témoignages recueillis par la direction de la transformation, et note de deux vétérinaires référents, mars 2029) |
|  | Annexe 1.3 | Qui décide du SI ? (constats établis avec M. Julien HALVERDT et témoignages, mars 2029) |
|  | Annexe 1.4 | Les échanges avec les partenaires (description des flux par M. Julien HALVERDT, mars 2029) |
|  | Annexe 1.5 | Le support informatique des cliniques (note de M. Julien HALVERDT, mars 2029) |
|  | Annexe 1.6 | Le déploiement du logiciel unique (plan établi par M. Olivier BRASTEUIL, chef de projet du déploiement à la DSI, avril 2029) |
|  | Annexe 1.7 | Les connaissances cliniques (constats de Mme Sylvie GRANDELOT, responsable de la qualité des soins, mars 2029) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les données des animaux et des propriétaires (constats de Mme Clémence ORVANDIER, responsable des données à la DSI, et extrait de fiches, mars 2029) |
|  | Annexe 2.2 | Les tableaux de suivi (inventaire et note de M. Damien FALCOURT, contrôleur de gestion, et propos recueillis, mars 2029) |
|  | Annexe 2.3 | Deux demandes et la conservation des dossiers (courriers reçus et note de M. Hugo BERTILLAC, personne chargée de la protection des données, janvier à mars 2029) |
|  | Annexe 2.4 | Les dépenses du SI (note de Mme Isabelle TRENVAULT, directrice administrative et financière, mars 2029) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'audit de la chaîne des médicaments (décision de l'assemblée des associés, constats et propos recueillis par la direction de la transformation, mars et avril 2029) |
|  | Annexe 3.2 | Les propositions de CERTAVÈLE (faits rassemblés par la direction de la transformation, extrait de la note de la société et réactions, mars 2029) |
|  | Annexe 3.3 | Les processus et leur dépendance au SI (entretiens avec des directeurs de clinique, le directeur du centre hospitalier de Brévillange et la directrice administrative et financière, mars 2029) |
|  | Annexe 3.4 | L'interruption de l'archivage des images au centre hospitalier de Brévillange (chronologie établie par la direction de la transformation, organisation actuelle et propos recueillis, mars 2029) |
|  | Annexe 3.5 | Le SI et l'environnement (constats de la DSI et de la direction de la transformation, et demande de la directrice générale, mars 2029) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ORIENTER, GOUVERNER ET ORGANISER LE SYSTÈME D'INFORMATION DU RÉSEAU (14 points)

### ANNEXE 1.2 – « Comment nous suivons les nouveautés » (constats et témoignages recueillis par la direction de la transformation, et note de deux vétérinaires référents, mars 2029)

**A. Constats et témoignages**

- **La veille aujourd'hui** : chaque vétérinaire suit les nouveautés à sa façon, par les revues professionnelles, les congrès, les formations et les visites des délégués des fournisseurs. Personne n'est chargé de la veille ; rien n'est enregistré ni diffusé. La DSI ne suit que les nouvelles versions annoncées par les éditeurs des trois logiciels de gestion vétérinaire.
- **Deux achats sans suite** : en 2027, une clinique pour animaux de compagnie a acheté 40 capteurs de glycémie connectés, prêtés aux propriétaires de chats diabétiques ; les alertes arrivaient sur la messagerie d'une seule vétérinaire, les mesures n'entraient pas dans le dossier de l'animal, et les capteurs ont été abandonnés au bout de six mois. En 2028, une clinique mixte a proposé à trois élevages des capteurs connectés de la température des vaches ; personne n'ayant été désigné pour répondre aux alertes de la nuit, les éleveurs ont arrêté. La DSI n'a été informée d'aucun de ces deux achats.
- **Un vétérinaire associé d'une clinique pour animaux de compagnie** : « Je lis deux revues et je vais à un congrès par an. Ce que j'y apprends reste dans mes notes : je n'ai ni le temps ni l'endroit pour le partager. »
- **Une directrice de clinique** : « Des propriétaires nous demandent si nous pouvons suivre leur chien à distance. Certains achètent en ligne un collier connecté et nous envoient ses courbes par courriel. Nous ne savons pas quoi en faire. »
- **M. Julien HALVERDT, directeur des systèmes d'information** : « J'apprends l'achat d'un matériel connecté le jour où la clinique me demande de le brancher. »

**B. Note de Mme Agnès MORLANCHE, vétérinaire associée, référente de l'imagerie au centre hospitalier de Brévillange, et de M. Benoît ESCALDIER, vétérinaire associé, référent de la prévention (février 2029)**

- **Première technologie : l'aide à l'interprétation des images par une intelligence artificielle, avec la lecture à distance des examens.** Des logiciels d'IA analysent les radiographies et proposent en quelques minutes une interprétation (anomalies probables). Reliés à la transmission des examens, ils permettraient aux six vétérinaires spécialisés en imagerie des quatre centres hospitaliers de lire à distance les examens des cliniques. Aujourd'hui, les cliniques envoient leurs radiographies difficiles par courriel ou appellent un centre hospitalier ; la réponse prend deux à trois jours, ou l'animal est transféré ; ces avis ne sont pas facturés. Lors d'un essai de trois mois mené en 2028 au centre hospitalier de Brévillange sur 1 000 radiographies, l'interprétation proposée par l'IA a été jugée juste par les spécialistes dans neuf cas sur dix ; dans les autres cas, elle signalait une anomalie inexistante ou en manquait une.
- **Seconde technologie : les colliers et capteurs connectés de suivi des animaux à domicile.** Ils mesurent en continu l'activité, le sommeil, la fréquence respiratoire au repos ou le poids de l'animal, et transmettent une alerte à la clinique quand une mesure s'écarte de l'habitude (animal âgé, cardiaque ou diabétique, convalescence après une opération). Les mesures passent par la plateforme du fabricant de l'objet avant d'arriver à la clinique.
- **Notre modèle économique actuel** : le réseau est payé à l'acte. Les consultations et les actes ont représenté 84 M€ en 2028, environ deux tiers du chiffre d'affaires, et les ventes de médicaments et d'aliments 44 M€, environ un tiers. Les propriétaires viennent surtout quand leur animal est malade ; rien n'est facturé pour le suivi d'un animal entre deux visites.
- **Ce que prévoit « Réseau 2032 »** : proposer à partir de 2030 des forfaits de prévention mensuels (visites, vaccins, traitements antiparasitaires, suivi à distance), payés chaque mois par les propriétaires ; aucun forfait n'existe aujourd'hui.
- « Ces technologies ne remplaceront pas l'examen de l'animal par un vétérinaire, et d'autres réseaux s'y intéressent déjà. Nous avons besoin que le réseau décide, au lieu que chaque clinique achète de son côté. »

### ANNEXE 1.3 – Qui décide du SI ? (constats établis avec M. Julien HALVERDT et témoignages, mars 2029)

**A. Constats**

- **Les rachats** : depuis 2019, chaque clinique rachetée a gardé son logiciel de gestion vétérinaire et ses prestataires informatiques locaux ; c'est ainsi que les logiciels B et C sont restés en place à côté du logiciel A. En 2028, la direction générale a décidé, sur proposition du DSI, de généraliser le logiciel A ; la décision a été annoncée par courriel aux 28 cliniques concernées.
- **Les décisions** : la DSI choisit seule les outils communs. Certains associés influents obtiennent directement des outils pour leurs cliniques : en 2027, un associé a fait acheter pour ses trois cliniques un service d'agenda en ligne, qui fait double emploi avec le service de prise de rendez-vous du réseau.
- **Les instances** : aucune instance ne traite du système d'information ; l'assemblée annuelle des associés ne l'a jamais inscrit à son ordre du jour.
- **Les demandes des cliniques** : 120 demandes attendent une réponse de la DSI, dont 35 depuis plus d'un an. Elles arrivent par courriel ou par téléphone et sont traitées dans l'ordre d'arrivée, ou selon l'insistance de leur auteur.

| Objet des demandes en attente | Nombre |
|---|---|
| Logiciels B et C (corrections, éditions, nouveaux modèles de documents) | 45 |
| Logiciel A | 30 |
| Prise de rendez-vous en ligne et application des propriétaires | 20 |
| Portail des éleveurs | 10 |
| Postes de travail, imprimantes et réseau | 15 |
| Total | 120 |

- **Les indicateurs** : aucun indicateur ne mesure le service rendu par le système d'information ; ni la direction générale ni les associés ne savent combien de temps une clinique attend une réponse, ni si les équipes sont satisfaites de leurs outils.
- **Les éditeurs** : les éditeurs des logiciels B et C avaient été choisis par les cliniques avant leur rachat, sans aucun critère environnemental ; personne ne réunit les trois éditeurs, et celui du logiciel A n'a jamais présenté ses projets d'évolution au réseau. En 2028, une nouvelle version du logiciel B a obligé à remplacer 90 postes de travail en état de marche, devenus incompatibles ; personne n'avait examiné ce point avant la mise à jour.

**B. Témoignages**

- **M. Thierry MERLAUDIN, vétérinaire associé, directeur d'une clinique mixte** : « Le logiciel unique a été décidé au siège et annoncé par courriel. Nous sommes les propriétaires du réseau et ceux qui soignent : nous voulons avoir notre mot à dire sur nos outils, pas les découvrir. Beaucoup d'associés craignent de perdre la maîtrise de leur façon de travailler. »
- **Mme Camille ROSTANDEL, directrice d'une clinique rachetée en 2024** : « J'ai demandé en 2027 que les ordonnances puissent être envoyées par courriel aux propriétaires. Je ne sais toujours pas si ma demande a été lue. »
- **M. Marc KESSLINGER, président** : « Les associés me demandent ce que le système d'information apporte aux cliniques. Je n'ai rien à leur répondre. »
- **M. Julien HALVERDT** : « Je tranche seul, parce que personne d'autre ne tranche. Quand un associé insiste, je cède. »

**C. Deux repères cités par M. HALVERDT**

- COBIT 2019, référentiel publié par l'ISACA, distingue la gouvernance, par laquelle la direction évalue les besoins, oriente les décisions et surveille les résultats, du management, qui planifie, construit, exploite et suit les activités dans le cadre fixé.
- ISO/IEC 38500:2024, norme de lignes directrices pour la gouvernance des technologies de l'information, énonce six principes : responsabilité, stratégie, acquisition, performance, conformité et comportement humain.

### ANNEXE 1.4 – Les échanges avec les partenaires (description des flux par M. Julien HALVERDT, mars 2029)

**A. Les échanges selon le logiciel de la clinique**

| Partenaire | Échanges | Cliniques du logiciel A (34) | Cliniques du logiciel B (18) | Cliniques du logiciel C (10) |
|---|---|---|---|---|
| Deux laboratoires d'analyses | demandes d'analyses ; résultats | demande saisie sur le site du laboratoire ; résultats reçus par courriel en PDF, rattachés à la main au dossier de l'animal | demande envoyée depuis le logiciel ; résultats du premier laboratoire intégrés automatiquement au dossier, ceux du second reçus par courriel en PDF | demande sur papier ; résultats reçus par courriel en PDF, imprimés puis numérisés dans le dossier |
| Une dizaine d'assureurs d'animaux | devis avant une opération ; feuilles de soins pour le remboursement des propriétaires | actes ressaisis sur le site de chaque assureur | formulaire papier de l'assureur, rempli et signé, remis au propriétaire | formulaire papier de l'assureur, rempli et signé, remis au propriétaire |
| Le grossiste en médicaments | commandes ; livraisons | commande passée à la centrale d'achat interne, qui commande au grossiste ; livraisons saisies dans le stock à partir du bon de livraison | commande passée directement au grossiste depuis le logiciel, sans la centrale ; livraisons enregistrées automatiquement | commande par téléphone ou sur le site du grossiste ; bons de livraison ressaisis |
| Le fichier national d'identification des animaux | consultation (retrouver le propriétaire d'un animal identifié) ; mise à jour (nouvelle identification, changement de propriétaire) | consultation et mises à jour ressaisies sur le site du fichier | mises à jour transmises automatiquement depuis le logiciel | consultation et mises à jour ressaisies sur le site du fichier |

**B. Constats**

- Un même propriétaire est enregistré trois fois : dans le logiciel de sa clinique, dans le service de prise de rendez-vous en ligne et dans l'application des propriétaires ; un changement d'adresse ou de téléphone fait dans l'un n'est reporté dans aucun des deux autres. Un propriétaire qui consulte dans deux cliniques du réseau y a deux fiches.
- Les auxiliaires estiment consacrer en moyenne trois heures par semaine et par clinique à ressaisir des résultats, des feuilles de soins, des livraisons et des identifications.
- En 2028, deux résultats d'analyses ont été rattachés par erreur au dossier d'un autre animal ; les erreurs ont été vues avant tout traitement.
- La centrale d'achat ne voit pas les commandes des 18 cliniques du logiciel B, passées directement au grossiste, et ne peut donc pas regrouper les achats du réseau.
- Le premier laboratoire propose de transmettre ses résultats sous une forme structurée à tout logiciel capable de les recevoir ; seul le logiciel B le fait aujourd'hui. Chaque assureur a ses propres formulaires et son propre site.
- Le logiciel A doit être généralisé à toutes les cliniques en 2030 (annexe 1.6).

### ANNEXE 1.5 – Le support informatique des cliniques (note de M. Julien HALVERDT, mars 2029)

**A. La situation en 2028**

- Les postes de travail, les imprimantes, le réseau local et la téléphonie des cliniques sont entretenus au titre de 41 contrats locaux de maintenance passés avec 19 prestataires, la plupart hérités des rachats ; leurs échéances s'étalent de juin 2029 à décembre 2030. Personne ne dispose de l'inventaire complet des matériels des cliniques.
- 30 des 41 contrats ne comportent aucun engagement sur le délai d'intervention ; les délais constatés vont de un à cinq jours ouvrés ; aucun prestataire n'intervient la nuit ni le week-end.
- La DSI compte deux techniciens au siège, à Brévillange, qui répondent au téléphone pour les 62 cliniques et se déplacent pour les cas urgents.
- Une nuit de novembre 2028, le réseau local d'un centre hospitalier est tombé en panne ; le prestataire local n'intervenant pas la nuit, les urgences ont été envoyées jusqu'au matin vers un autre centre hospitalier, à 60 km.

**B. Les trois options étudiées par la DSI**

| Option | Description | Coût annuel estimé |
|---|---|---|
| 1 – Maintien des contrats locaux | renouvellement des 41 contrats à leur échéance, chaque clinique gardant ses prestataires ; les deux techniciens du siège continuent d'assurer l'assistance téléphonique | environ 600 k€ (coût actuel) |
| 2 – Régie de techniciens | huit techniciens d'une entreprise de services du numérique (ESN), un par secteur géographique, mis à disposition de la DSI et payés au temps passé ; la DSI organise et dirige leur travail ; les nuits et les week-ends ne sont couverts que par une astreinte, en supplément | environ 700 k€, plus 80 k€ pour l'astreinte |
| 3 – Infogérance du parc et du réseau | une ESN prend en charge les postes, les imprimantes, le réseau et la téléphonie des 62 cliniques, avec un centre de services joignable jour et nuit et des engagements de niveau de service : intervention en moins de quatre heures, jour et nuit, dans les centres hospitaliers, et en moins d'un jour ouvré dans les autres cliniques ; pénalités en cas de manquement ; contrat de trois ans | environ 780 k€, plus 60 k€ la première année pour l'inventaire et la reprise du parc |

Les coûts sont des estimations en sommes rondes, à lire seulement.

### ANNEXE 1.6 – Le déploiement du logiciel unique (plan établi par M. Olivier BRASTEUIL, chef de projet du déploiement à la DSI, avril 2029)

**A. Le projet**

- En 2028, le réseau a choisi de généraliser le logiciel A, déjà utilisé par 34 cliniques, dont les quatre centres hospitaliers. 28 cliniques doivent y basculer : les 18 cliniques du logiciel B et les 10 cliniques du logiciel C. Le paramétrage commun du logiciel A et les outils de reprise des données sont préparés en 2029 ; le déploiement commence le lundi 7 janvier 2030.
- L'éditeur du logiciel B cesse de le maintenir le 30 juin 2030 : les cliniques du logiciel B basculent donc les premières.
- La DSI dispose de deux équipes de déploiement de quatre personnes. Dans chaque clinique, l'équipe paramètre le logiciel, reprend les données, forme les équipes et les accompagne après la bascule.

**B. Les vagues**

| Vague | Cliniques | Contenu (en semaines) | Durée |
|---|---|---|---|
| Pilote | 2 cliniques du logiciel B, dont une mixte | paramétrage 2, reprise des données 1, formation 1, accompagnement 2 | 6 semaines, suivies d'un bilan de 2 semaines |
| V1, V2, V3, V4 | 4 cliniques du logiciel B chacune | paramétrage 2, reprise des données 2, formation 2, accompagnement 2 | 8 semaines chacune |
| V5, V6 | 5 cliniques du logiciel C chacune, dont des cliniques mixtes | paramétrage 2, reprise des données 3, formation 2, accompagnement 3 | 10 semaines chacune |

**C. Conventions**

- Les durées sont en semaines entières, du lundi au vendredi ; la semaine 1 (S1) est celle du lundi 7 janvier 2030.
- La vague pilote est conduite par l'équipe 1 (S1 à S6) ; le bilan du pilote, exigé par le comité de pilotage, occupe les semaines S7 et S8 ; aucune autre vague ne commence avant la fin du bilan.
- Chaque vague est conduite par une seule équipe, du début à la fin ; une équipe ne conduit qu'une vague à la fois. Les vagues sont lancées dans l'ordre du tableau, chacune par la première équipe libre (l'équipe 1 si les deux le sont).
- Une vague ne peut pas être interrompue : elle doit se dérouler entièrement en dehors des périodes interdites, qui sont les semaines comportant des jours d'août (S30 à S34) et les deux dernières semaines de décembre avec la semaine du 1er janvier (S50 à S52). Une vague qui ne peut pas s'achever avant une période interdite commence après elle.

**D. Repères de calendrier (lundi de chaque semaine)**

| Mois | Semaines |
|---|---|
| janvier 2030 | S1 (07/01), S2 (14/01), S3 (21/01), S4 (28/01) |
| février 2030 | S5 (04/02), S6 (11/02), S7 (18/02), S8 (25/02) |
| mars 2030 | S9 (04/03), S10 (11/03), S11 (18/03), S12 (25/03) |
| avril 2030 | S13 (01/04), S14 (08/04), S15 (15/04), S16 (22/04), S17 (29/04) |
| mai 2030 | S18 (06/05), S19 (13/05), S20 (20/05), S21 (27/05) |
| juin 2030 | S22 (03/06), S23 (10/06), S24 (17/06), S25 (24/06) |
| juillet 2030 | S26 (01/07), S27 (08/07), S28 (15/07), S29 (22/07), S30 (29/07, interdite) |
| août 2030 | S31 à S34 (interdites) |
| septembre 2030 | S35 (02/09), S36 (09/09), S37 (16/09), S38 (23/09), S39 (30/09) |
| octobre 2030 | S40 (07/10), S41 (14/10), S42 (21/10), S43 (28/10) |
| novembre 2030 | S44 (04/11), S45 (11/11), S46 (18/11), S47 (25/11) |
| décembre 2030 | S48 (02/12), S49 (09/12), S50 à S52 (interdites) |

**E. La demande des associés**

À l'assemblée des associés de mars 2029, plusieurs associés ont demandé d'achever le déploiement six mois plus tôt que la date prévue avec deux équipes, pour lancer les forfaits de prévention de « Réseau 2032 » sur un logiciel unique. Trois leviers ont été évoqués :
- ajouter une troisième équipe de déploiement, fournie par l'éditeur du logiciel A et disponible à partir de S9, pour un coût estimé à environ 300 k€ de mars à juillet 2030 ;
- ramener la vague pilote à 3 semaines (S1 à S3), sans bilan ;
- réduire d'une semaine la formation dans chaque vague (V1 à V6).

Aucun chiffrage du projet n'est demandé au-delà de ce montant.

### ANNEXE 1.7 – Les connaissances cliniques (constats de Mme Sylvie GRANDELOT, responsable de la qualité des soins, mars 2029)

- **Les protocoles de soins** : 14 cliniques sur 62 ont rédigé des protocoles de soins (anesthésie, prise en charge de la douleur, vaccination, usage des antibiotiques en élevage), chacune pour elle-même, sous traitement de texte, dans ses dossiers partagés ; ils ne sont ni datés ni validés. Pour une même stérilisation de chatte, on compte au moins neuf protocoles d'anesthésie différents dans le réseau.
- **Les cas complexes** : les vétérinaires en discutent par messagerie instantanée, dans des groupes créés entre collègues qui se connaissent ; les échanges ne sont ni retrouvables ni rattachés au dossier de l'animal, et les vétérinaires des cliniques rachetées en sont souvent absents.
- **Les avis des spécialistes** : les cliniques appellent les vétérinaires spécialistes des quatre centres hospitaliers (chirurgie, imagerie, médecine interne), environ 40 fois par jour ; aucun avis n'est noté, et les spécialistes disent répéter souvent les mêmes conseils.
- **Les formations** : les 420 vétérinaires du réseau suivent chaque année des congrès et des formations ; leurs comptes rendus, quand ils existent, restent dans leur messagerie.
- **Les expertises rares** : personne ne sait qui, dans le réseau, pratique l'échographie cardiaque ou suit des élevages d'ovins. En 2028, une clinique a adressé un chien à un cardiologue extérieur au réseau, alors qu'une vétérinaire d'une clinique voisine pratique la cardiologie.
- **Ce qui va changer** : à la fin du déploiement (annexe 1.6), toutes les cliniques utiliseront le logiciel A, qui contient le dossier médical de chaque animal.
- **Mme GRANDELOT** : « Le premier objectif de « Réseau 2032 » est la même qualité de soins partout. Aujourd'hui, la qualité dépend de la clinique où l'animal est soigné et du vétérinaire qu'il rencontre. »

La gestion des compétences n'est pas à traiter.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Veille technologique | notion de cours | la veille technologique est une surveillance active et organisée des technologies et de leurs effets ; elle part de besoins ciblés et va jusqu'aux décisions, à l'opposé d'une veille passive qui attend l'information |
| Modèle économique | notion de cours | manière dont une organisation crée de la valeur pour ses clients et en tire des revenus ; ses composantes comprennent notamment la proposition de valeur, les sources de revenus, les ressources et les partenaires clés |
| Intelligence artificielle | notion de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 | un système d'IA d'analyse d'images produit des résultats probables, non garantis exacts ; l'AI Act suit une approche par les risques : depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA doivent assurer un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec une IA, marquage des contenus générés) |
| Gouvernance du système d'information | COBIT 2019 (ISACA), référentiel de gouvernance et de management ; ISO/IEC 38500:2024, norme de lignes directrices pour la gouvernance des technologies de l'information | la direction évalue, oriente et surveille ; le management exécute ; les instances, les rôles, les règles de décision et les indicateurs rendent la gouvernance visible |
| Urbanisation et cohérence inter-organisationnelle | notion de cours | l'urbanisation organise le système d'information en blocs faiblement couplés, reliés par des échanges maîtrisés ; une donnée de référence a un seul système maître ; avec des partenaires, la cohérence suppose des référentiels et des règles d'échange partagés |
| Contrats de prestation informatique | notions de cours ; ITIL 4, référentiel de gestion des services informatiques | régie, forfait, infogérance, tierce maintenance applicative, logiciel en ligne loué ; centre de services et niveaux de service |
| Planification d'un projet | notion de cours | les ressources, les délais, les coûts et la qualité d'un projet se planifient ensemble : agir sur l'une de ces dimensions modifie les autres |
| Gestion des connaissances | notion de cours | dispositif qui identifie, capte, valide, organise, diffuse et fait vivre les connaissances d'une organisation, en combinant des personnes, des pratiques et des outils |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des propriétaires (identité, coordonnées, animaux, factures), des éleveurs et des salariés sont protégées ; les données médicales des animaux ne sont pas des données de santé de personnes |

### Travail à faire

Les nouveautés technologiques entrent dans les cliniques au hasard des achats ; personne ne décide ensemble du système d'information du réseau ; les échanges avec les partenaires diffèrent d'un logiciel à l'autre ; le support des cliniques repose sur 41 contrats locaux ; le logiciel unique doit être déployé dans 28 cliniques ; les connaissances cliniques restent dispersées. Mme DROUSSANT vous demande d'orienter, de gouverner et d'organiser le système d'information du réseau. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – La veille technologique et l'impact de deux technologies sur le modèle économique du réseau (3,5 points)**

Présentez les étapes et les outils d'une veille technologique, puis relevez, à partir de l'annexe 1.2, trois défauts de la veille actuelle du réseau et proposez un dispositif de veille organisé (cibles, sources, rôles, diffusion jusqu'aux décisions). Analysez ensuite l'impact des deux technologies présentées (l'aide à l'interprétation des images par une IA avec la lecture à distance des examens ; les colliers et capteurs connectés) sur trois composantes du modèle économique du réseau : la proposition de valeur, les sources de revenus, les ressources et les partenaires clés. Aucun calcul de rentabilité, aucune analyse stratégique générale du secteur et aucune règle d'exercice de la médecine vétérinaire à distance ne sont attendus.

**1.2 – La gouvernance du système d'information du réseau (3,5 points)**

Présentez les principes d'une gouvernance du système d'information qui intègre les parties prenantes, puis proposez, à partir de l'annexe 1.3, l'organisation de la gouvernance du système d'information du réseau : ses instances (composition, rôle, fréquence), le rôle des associés, des directeurs de clinique, de la DSI et des éditeurs, et trois règles de priorisation des demandes des cliniques. Proposez enfin deux indicateurs de performance, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et deux critères de durabilité à appliquer aux décisions. Aucun droit des sociétés n'est attendu.

**1.3 – L'urbanisation des échanges avec les partenaires (2 points)**

Présentez les principes de l'urbanisation du système d'information et de la cohérence inter-organisationnelle, puis relevez, à partir de l'annexe 1.4, trois incohérences des échanges avec les partenaires et proposez trois règles d'urbanisation qui y répondent (système maître de chaque donnée, plateforme d'échanges, référentiels communs). Aucun détail technique des échanges et aucun modèle de données ne sont attendus.

**1.4 – Le support informatique des cliniques (2 points)**

Présentez la typologie des contrats de prestation informatique (régie, forfait, infogérance, tierce maintenance applicative, logiciel en ligne), puis comparez, à partir de l'annexe 1.5, les trois options de support selon trois critères, recommandez-en une et montrez comment l'intégrer dans la stratégie du système d'information et dans un portefeuille de contrats piloté. Aucune analyse juridique n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – L'échéancier du déploiement du logiciel unique (1,5 point)**

Présentez les dimensions de la planification d'un projet (ressources, délais, coûts, qualité), puis établissez, à partir de l'annexe 1.6, l'échéancier des vagues avec deux équipes et la date d'achèvement du déploiement. Appréciez enfin la demande des associés en mesurant, par de simples additions de semaines, l'effet de chacun des trois leviers (sans refaire l'échéancier complet pour chacun), et recommandez une réponse.

**1.6 – Le système de connaissances cliniques (1,5 point)**

Présentez l'architecture fonctionnelle d'un système de gestion des connaissances, puis proposez, à partir de l'annexe 1.7, celle du système de connaissances cliniques du réseau (capture, validation, indexation, recherche et diffusion des connaissances, annuaire des expertises, liens avec le logiciel de gestion vétérinaire) et deux conditions de son appropriation par les vétérinaires. Aucun choix de produit n'est attendu.

---

## DOSSIER 2 – ORGANISER, EXPLOITER ET VALORISER LES DONNÉES ET PILOTER LES COÛTS DU SI (13 points)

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

---

## DOSSIER 3 – AUDITER, PROTÉGER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (13 points)

### ANNEXE 3.1 – L'audit de la chaîne des médicaments (décision de l'assemblée des associés, constats et propos recueillis par la direction de la transformation, mars et avril 2029)

**A. La chaîne des médicaments**

| N° | Étape | Acteurs | Outil |
|---|---|---|---|
| 1 | Prescription : le vétérinaire établit l'ordonnance après l'examen de l'animal ou la visite de l'élevage | vétérinaires | logiciel de gestion vétérinaire de la clinique |
| 2 | Délivrance : au comptoir de la clinique, ou dans l'élevage lors d'une visite | vétérinaires, auxiliaires spécialisés vétérinaires | au comptoir, logiciel de la clinique ; en élevage, carnet à souches, puis saisie dans le logiciel au retour à la clinique |
| 3 | Stock de la clinique : réception, rangement, inventaire annuel au 31 décembre | auxiliaires spécialisés vétérinaires | module de pharmacie du logiciel de la clinique |
| 4 | Réapprovisionnement : commandes regroupées par la centrale d'achat interne et livrées depuis son entrepôt | centrale d'achat | progiciel de gestion (achats) ; les cliniques du logiciel B commandent directement au grossiste depuis leur logiciel, celles du logiciel C par téléphone ou sur le site du grossiste |
| 5 | Registres des médicaments : inscription des entrées et des sorties | auxiliaires spécialisés vétérinaires, vétérinaires | logiciel de la clinique dans 42 cliniques ; registre papier dans 20 cliniques |
| 6 | Déclaration annuelle des cessions d'antibiotiques à une plateforme publique, chaque année en mars | vétérinaires référents des élevages | tableur, à partir des factures |

Les registres et la déclaration annuelle sont des obligations données ici comme des faits.

**B. Les premiers éléments**

- À l'inventaire du 31 décembre 2028, le stock de médicaments des 62 cliniques s'élevait à 5,0 M€ selon les logiciels et à 4,6 M€ selon les comptages : l'écart de 0,4 M€ se répartit entre les cliniques du logiciel A (0,10 M€), du logiciel B (0,15 M€) et du logiciel C (0,15 M€) ; la moitié de l'écart provient des 10 cliniques mixtes. Personne n'analyse les écarts : chaque clinique corrige son stock dans le logiciel après l'inventaire.
- Les quantités d'antibiotiques déclarées pour 2028 à la plateforme publique ne représentent qu'environ 75 % des quantités achetées par les cliniques mixtes la même année ; personne ne sait expliquer la différence. En mars 2029, les vétérinaires référents ont mis trois semaines à reconstituer la déclaration à la main à partir des factures.
- Lors d'un contrôle d'un mois fait en 2028 par une clinique mixte, une délivrance en élevage sur dix notée sur le carnet à souches n'avait jamais été saisie dans le logiciel.
- Un même médicament porte un code différent dans chacun des trois logiciels et à la centrale d'achat.

**C. La décision de l'assemblée des associés du samedi 24 mars 2029**

« L'assemblée des associés, sur proposition du président, demande un audit de la chaîne des médicaments, de la prescription à la déclaration annuelle des cessions d'antibiotiques. Il est conduit par le directeur (la directrice) de la transformation, avec l'appui d'un cabinet spécialisé dans l'audit des systèmes d'information, sur un échantillon de cliniques. Le rapport sera présenté à l'assemblée des associés du jeudi 28 juin 2029. »

Les premiers éléments de préparation, en avril 2029 :
- le cabinet propose deux auditeurs, spécialistes des progiciels de gestion et du contrôle interne, pour 25 jours ; aucun ne connaît le métier vétérinaire ni les médicaments vétérinaires ;
- l'échantillon proposé par le président réunit les 12 cliniques dont les directeurs se sont portés volontaires : toutes utilisent le logiciel A, et aucune n'est une clinique mixte ;
- la mission doit commencer le lundi 16 avril 2029 ; les campagnes de vaccination de printemps occupent les vétérinaires des cliniques mixtes jusqu'à la fin de mai.

**D. Ce que disent les intéressés**

- **M. Thierry MERLAUDIN, vétérinaire associé, directeur d'une clinique mixte** : « C'est un audit de contrôle : on cherche qui se sert dans les stocks. Je n'ouvrirai pas mes registres à des consultants qui ne distinguent pas un vaccin d'un antibiotique. »
- **M. Julien HALVERDT, directeur des systèmes d'information** : « Les données sont dans trois logiciels qui n'ont pas les mêmes codes ; pour le logiciel C, seul l'éditeur sait faire une extraction, en trois semaines et contre facture. Je n'ai personne de disponible avant juillet : toute mon équipe prépare le logiciel unique. Je peux vous prêter l'ingénieur qui a paramétré le module de pharmacie du logiciel A : il connaît tout. »
- **Le responsable de la centrale d'achat** : « Je vous enverrai mes propres tableaux des écarts ; inutile d'aller chercher dans le progiciel. »
- **Mme Valérie DROUSSANT, directrice générale** : « Je ne veux ni d'un rapport qui finisse dans un tiroir, ni d'un audit qui braque les associés un an avant le logiciel unique. »

Aucune norme d'audit, aucun audit légal, aucune écriture, aucune règle comptable et aucune règle de la pharmacie vétérinaire au-delà des faits donnés ne sont attendus.

### ANNEXE 3.2 – Les propositions de CERTAVÈLE (faits rassemblés par la direction de la transformation, extrait de la note de la société et réactions, mars 2029)

CERTAVÈLE est une jeune entreprise de services fondés sur les registres distribués ; elle a présenté trois propositions à M. Marc KESSLINGER, président.

**A. Les faits**

- Les 10 cliniques mixtes délivrent des antibiotiques aux 1 100 élevages suivis ; les médicaments viennent du grossiste, directement ou par la centrale d'achat. Chaque éleveur tient son propre registre d'élevage, le plus souvent sur papier.
- En 2028, les cliniques ont établi environ 30 000 certificats de vaccination, demandés par les propriétaires pour une pension, un voyage ou une exposition, sur papier signé ou en PDF. Deux pensions pour animaux ont signalé trois faux certificats portant l'en-tête d'une clinique du réseau.
- Des propriétaires d'animaux de race demandent à garder des souvenirs numériques de leur animal (photos, origines, prix d'exposition).

**B. Extrait de la note de CERTAVÈLE**

« **Proposition 1 – Tracer les antibiotiques, du grossiste à l'élevage.** Le grossiste, la centrale d'achat, la clinique et l'éleveur inscrivent chacun chaque lot à son passage sur une blockchain de consortium, dont nous faisons fonctionner les nœuds. La déclaration annuelle des cessions se fera toute seule. Abonnement : 60 k€ par an.

**Proposition 2 – Des certificats de vaccination infalsifiables.** Chaque certificat est inscrit sur une blockchain publique, avec le nom de l'animal, son numéro d'identification, le nom du propriétaire, le vaccin et la date ; une pension ou une compagnie aérienne le vérifie en lisant un code imprimé sur le certificat.

**Proposition 3 – Des jetons de collection pour les animaux de race.** Nous émettons pour chaque animal un jeton non fongible unique (photo, origines, prix d'exposition), vendu 30 € au propriétaire et revendable sur une place de marché ; nous reversons au réseau 10 % de chaque revente. C'est une nouvelle source de revenus et un lien fort avec vos clients.

Nos registres sont conformes à la norme ISO 22739 : nous vous en fournirons le certificat. »

**C. Les réactions**

- **Mme Isabelle TRENVAULT, directrice administrative et financière** : « Une blockchain, n'est-ce pas simplement une base de données partagée ? Pourquoi payer 60 k€ par an ? »
- **M. Yannick SOLBREUX, vétérinaire associé, référent des élevages des cliniques mixtes** : « Si l'éleveur doit inscrire lui-même ses lots, la moitié ne le fera pas. »
- **M. Marc KESSLINGER** : « Les jetons de collection plairaient aux jeunes propriétaires. »

Aucun développement, aucune fiscalité, aucune écriture et aucune analyse juridique ne sont attendus ; aucun cryptoactif n'est à étudier.

### ANNEXE 3.3 – Les processus et leur dépendance au SI (entretiens avec des directeurs de clinique, le directeur du centre hospitalier de Brévillange et la directrice administrative et financière, mars 2029)

**A. Les cinq processus**

| Processus | Systèmes utilisés | Solution de repli aujourd'hui | Périodes critiques | Ordre de grandeur |
|---|---|---|---|---|
| Urgences et hospitalisation (quatre centres hospitaliers, jour et nuit) | logiciel A (dossier de l'animal, prescriptions et soins des animaux hospitalisés) ; système d'archivage des images et appareils d'imagerie ; réseau local et téléphone des urgences | aucune : il n'existe pas de dossier papier et les images ne sont lisibles qu'à travers le système d'archivage ; les urgences sont envoyées vers un autre centre, souvent hors du réseau | toute l'année ; nuits et week-ends, qui concentrent environ 60 % des urgences | environ 80 k€ de chiffre d'affaires par jour pour les quatre centres ; une centaine d'animaux hospitalisés en permanence |
| Consultations (58 autres cliniques) | logiciel de la clinique (agenda, dossier médical) ; prise de rendez-vous en ligne | dans une partie des cliniques du logiciel A, agenda du lendemain imprimé chaque soir ; aucun accès au dossier médical | samedis ; saisons des vaccinations des animaux de compagnie (printemps, rentrée) | environ 200 k€ de consultations et d'actes par jour ouvré ; les rendez-vous manqués sont en grande partie reportés |
| Délivrance des médicaments (comptoir et élevages) | module de pharmacie du logiciel (ordonnance, stock, registre) | ventes au comptoir notées sur papier, puis ressaisies ; en élevage, carnet à souches | campagnes de vaccination de printemps en élevage (de mars à mai) | environ 130 k€ de ventes de médicaments et d'aliments par jour ouvré |
| Facturation et encaissement | logiciel de la clinique (factures) ; terminaux de paiement du prestataire de paiement ; progiciel de gestion, qui reçoit chaque nuit les ventes des cliniques | factures manuscrites sur carnet ; les terminaux de paiement fonctionnent seuls | fins de mois ; clôture annuelle : les ventes et les stocks de l'exercice doivent être dans le progiciel au plus tard le 10 janvier | environ 400 k€ facturés par jour ouvré pour tout le réseau |
| Approvisionnement par la centrale d'achat | progiciel de gestion (achats) ; logiciel de l'entrepôt | commandes par téléphone au grossiste | campagnes de vaccination de printemps (vaccins) ; inventaire de fin d'année | environ 30 M€ d'achats par an, soit environ 100 k€ par jour ouvré ; environ deux mois de stock de médicaments en moyenne dans les cliniques, mais une à deux semaines seulement de vaccins pendant les campagnes de printemps |

Les cliniques sont ouvertes environ 300 jours par an ; les centres hospitaliers, tous les jours. Les montants sont des ordres de grandeur en sommes rondes, à lire seulement.

**B. Les sauvegardes**

- Logiciel A : serveurs au siège, sauvegardés chaque nuit.
- Logiciels B et C : un serveur dans chaque clinique, sauvegardé chaque semaine sur un disque.
- Systèmes d'archivage des images : hébergés par un prestataire, sauvegardés chaque nuit.
- Progiciel de gestion : hébergé par son éditeur, sauvegardé chaque nuit.

**C. Ce que disent les intéressés**

- **M. Patrice LAUDREMONT, vétérinaire associé, directeur du centre hospitalier de Brévillange** : « Sans le dossier, l'équipe de nuit ne sait pas ce que l'animal a reçu dans la journée ; sans les images, un chirurgien n'opère pas une fracture. Une heure sans le système, c'est déjà trop. »
- **Une directrice de clinique pour animaux de compagnie** : « Si le logiciel s'arrête une matinée, nous vaccinons et nous notons tout sur papier ; au-delà, nous ne retrouvons plus les traitements en cours et les propriétaires partent. »
- **M. Thierry MERLAUDIN** : « Au printemps, nos dix cliniques mixtes vaccinent jusqu'à trente élevages par jour : si la centrale ne livre pas les vaccins, la campagne s'arrête. »
- **Mme Isabelle TRENVAULT, directrice administrative et financière** : « En janvier 2028, le serveur d'une clinique du logiciel C est resté en panne quatre jours : ses ventes de fin décembre ne sont arrivées dans le progiciel qu'après le 10 janvier, et l'inventaire de ses médicaments a dû être refait. »

**D. L'échelle proposée par la direction générale (impact d'une journée d'interruption)**

| Niveau | Soins | Financier (chiffre d'affaires perdu ou décalé par jour) | Image | Réglementaire |
|---|---|---|---|---|
| 1 | aucun effet sur les soins | moins de 10 k€ | aucun effet visible hors du réseau | aucun effet |
| 2 | soins courants retardés | de 10 à 50 k€ | quelques propriétaires ou éleveurs mécontents | saisie en retard, rattrapable sans perte |
| 3 | soins dégradés ou reportés | de 50 à 150 k€ | plaintes nombreuses, avis négatifs en ligne | traçabilité des médicaments incomplète |
| 4 | vie ou sécurité d'animaux en jeu | plus de 150 k€ | réputation du réseau durablement atteinte | registres ou déclaration annuelle impossibles à tenir de façon exacte |

Un montant seulement décalé, c'est-à-dire rattrapé dans les jours qui suivent, est coté un niveau en dessous d'un montant perdu.

Aucune règle comptable, aucune écriture et aucun calcul ne sont attendus au-delà de la lecture des ordres de grandeur.

### ANNEXE 3.4 – L'interruption de l'archivage des images au centre hospitalier de Brévillange (chronologie établie par la direction de la transformation, organisation actuelle et propos recueillis, mars 2029)

**A. La chronologie**

- **Samedi 10 février 2029, 22 h** : Mme Chloé ARVENIER, vétérinaire salariée de garde, ne peut plus afficher ni enregistrer les radiographies d'un chien accidenté. Le numéro d'assistance de la DSI ne répond pas le week-end ; elle laisse un message et envoie un courriel au DSI et au directeur du centre.
- **Dimanche 11 février, 9 h** : un technicien de la DSI lit le message. Le système d'archivage des images est hébergé depuis 2026 dans le centre de données de STOLVÈRE ; STOLVÈRE répond que ses serveurs fonctionnent et renvoie vers l'éditeur du logiciel d'archivage, dont l'assistance n'ouvre que du lundi au vendredi.
- **Lundi 12 février, 11 h** : M. HALVERDT informe Mme DROUSSANT. L'éditeur constate qu'une mise à jour de sécurité installée par STOLVÈRE le samedi soir sur ses serveurs empêche le logiciel d'archivage de fonctionner. STOLVÈRE accepte de revenir à la version précédente sur demande écrite du « client », mais le contrat ne désigne aucun interlocuteur pour une crise : la DSI estime que la décision revient au directeur du centre, qui estime qu'elle revient à la DSI.
- **Mardi 13 février, 15 h** : Mme DROUSSANT signe la demande ; le système est rétabli à 22 h.
- **Conséquences** : trois jours d'interruption ; 14 opérations programmées reportées ; 35 examens d'imagerie refaits, dont 6 sous anesthésie ; 4 animaux transférés vers un autre centre hospitalier du réseau ; 20 images prises pendant la panne perdues.
- **Mardi 20 février** : M. Hugo BERTILLAC, personne chargée de la protection des données, apprend l'incident par un courriel ; le système d'archivage contient aussi le nom et les coordonnées des propriétaires.

**B. L'organisation actuelle**

- TALVÉRANE n'a pas de responsable de la sécurité des systèmes d'information : un ingénieur système de la DSI s'en occupe « quand il a le temps ». M. BERTILLAC est rattaché à la directrice administrative et financière.
- Le contrat de STOLVÈRE prévoit l'hébergement, les sauvegardes et une disponibilité mensuelle de 99,5 % ; il ne prévoit ni délai de rétablissement, ni interlocuteur joignable la nuit et le week-end, ni information du réseau avant une mise à jour. L'éditeur du logiciel d'archivage en assure la maintenance aux heures ouvrées.
- Aucune liste des systèmes critiques n'existe, et aucune règle ne dit qui décide pendant une crise.

**C. Les systèmes jugés critiques par les uns et les autres**

| Interlocuteur | Systèmes jugés critiques |
|---|---|
| M. Julien HALVERDT, directeur des systèmes d'information | progiciel de gestion (comptabilité, achats, paie) ; logiciel A ; messagerie ; réseau du siège |
| M. Patrice LAUDREMONT, directeur du centre hospitalier de Brévillange | système d'archivage des images ; appareils d'imagerie ; logiciel A ; réseau local et téléphone des urgences |
| Mme Isabelle TRENVAULT, directrice administrative et financière | progiciel de gestion ; facturation des trois logiciels ; terminaux de paiement |
| Le responsable de la centrale d'achat | progiciel de gestion (achats) ; logiciel de l'entrepôt |
| M. Yannick SOLBREUX, référent des élevages | portail des éleveurs ; module de pharmacie des trois logiciels |

**D. Ce que disent les intéressés**

- **Mme Chloé ARVENIER** : « J'ai donné l'alerte, mais je ne savais pas à qui. Pendant trois jours, nous avons soigné sans images. »
- **M. Julien HALVERDT** : « La sécurité, c'est mon équipe qui s'en charge : nous installons les correctifs et nous surveillons les serveurs. »
- **M. Patrice LAUDREMONT** : « Personne ne m'a jamais dit que j'étais responsable de quoi que ce soit en informatique. »
- **Mme Valérie DROUSSANT** : « J'ai appris la panne trente-sept heures après la première alerte. »

Aucune qualification pénale, aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucune sanction ne sont attendus ; le choix de l'hébergeur et l'analyse du contrat ne sont pas à traiter.

### ANNEXE 3.5 – Le SI et l'environnement (constats de la DSI et de la direction de la transformation, et demande de la directrice générale, mars 2029)

**A. Les constats**

| Domaine | Constats |
|---|---|
| Images médicales | conservées sans limite de durée depuis la mise en service des systèmes d'archivage, examens complets compris (séries ratées, doublons) ; 120 To d'images (comptées en un exemplaire) à la fin de 2025, 240 To à la fin de 2028 ; chaque image est en outre conservée en trois exemplaires chez STOLVÈRE ; selon l'éditeur, moins de 5 % des images de plus de deux ans sont rouvertes |
| Postes de travail | 1 300 postes (ordinateurs et écrans des cliniques, des centres et du siège), remplacés par lots tous les quatre ans, qu'ils fonctionnent ou non ; 320 postes retirés en 2028, stockés ou cédés sans suivi |
| Impression | ordonnances, comptes rendus d'examen et factures imprimés systématiquement, les ordonnances en deux exemplaires dont un est classé, alors que tous ces documents sont aussi conservés dans les logiciels ; environ 3 millions de pages imprimées en 2028 sur 180 imprimantes |
| Serveurs | 16 serveurs anciens des cliniques rachetées restent allumés jour et nuit pour quelques consultations d'archives par an |
| Application des propriétaires | utilisée par 90 000 propriétaires ; environ 60 Mo à l'installation et 8 Mo à chaque ouverture, des vidéos de conseils se lançant automatiquement ; elle ne fonctionne pas sur les téléphones de plus de cinq ans ; la page d'accueil du service de prise de rendez-vous en ligne obtient la note F à l'EcoIndex |
| Objets connectés | « Réseau 2032 » prévoit de proposer aux propriétaires des colliers et des capteurs connectés pour le suivi à distance de 20 000 animaux en 2032 ; le modèle envisagé transmet une mesure par minute, conservée sans limite, et sa batterie, qui ne peut pas être remplacée, oblige à changer le collier tous les deux ans |
| Pilotage et achats | aucune politique, aucun responsable et aucun indicateur environnemental ; les postes, les imprimantes et l'hébergement sont achetés au meilleur prix, sans critère environnemental |

**B. La demande de Mme Valérie DROUSSANT**

« Le quatrième objectif de « Réseau 2032 » nous engage à réduire l'empreinte environnementale du réseau. Les associés me parlent d'éteindre les lumières et de trier le papier. Je veux une stratégie pour notre système d'information, intégrée à nos décisions et à nos achats, avec deux indicateurs que le comité de direction suivra chaque année. »

Aucun calcul d'émissions, aucun facteur d'émission et aucun chiffre d'étude nationale ne sont attendus ; aucun assujettissement à un cadre de durabilité n'est à déterminer ; la durée de conservation des dossiers médicaux n'est pas à traiter.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Gouvernance du SI | COBIT 2019 (ISACA), en vigueur | référentiel de gouvernance et de management de l'information et des technologies, organisé en 40 objectifs ; utilisable comme grille d'audit ; ce n'est ni une norme ni un logiciel |
| Contrôle interne | COSO, *Internal Control — Integrated Framework* (2013), en vigueur | cadre de contrôle interne en cinq composantes (environnement de contrôle, évaluation des risques, activités de contrôle, information et communication, pilotage) et dix-sept principes ; les activités de contrôle comprennent des contrôles généraux sur la technologie |
| Vocabulaire des registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme de terminologie (bloc, nœud, consensus, jeton, contrat intelligent…) ; elle ne fixe aucune exigence et ne donne lieu à aucune certification |
| Management du risque | ISO 31000:2018, *Management du risque — Lignes directrices*, en vigueur | lignes directrices générales : principes, cadre et processus de management du risque (identification, analyse, évaluation et traitement des risques) |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences*, en vigueur | norme d'exigences d'un système de management de la continuité d'activité : analyse des impacts sur l'activité, stratégies de continuité, plans, exercices et amélioration ; son application est volontaire |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences*, en vigueur | norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques ; la direction s'y implique et les rôles et responsabilités en matière de sécurité sont définis et attribués ; son application est volontaire |
| Gestion des services informatiques | ITIL 4 (PeopleCert), en vigueur | cadre de bonnes pratiques de gestion des services informatiques (incidents, changements, niveaux de service) |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), Arcep, Arcom et ADEME, en vigueur depuis le 17/05/2024 | critères d'écoconception des services numériques, regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…), dont la compatibilité des services avec des équipements anciens |
| Mesure d'une page web | EcoIndex (Collectif Conception Numérique Responsable), outil en ligne | note de A à G d'une page web, calculée à partir de la complexité de la page, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui ne mesure pas l'empreinte complète d'un service |
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des propriétaires (identité, coordonnées, animaux, factures), des éleveurs et des salariés sont protégées : collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; la personne chargée de la protection des données conseille et contrôle ; les données médicales des animaux ne sont pas des données de santé de personnes ; aucune analyse juridique n'est attendue |

### Travail à faire

L'assemblée des associés a décidé un audit de la chaîne des médicaments ; une jeune entreprise propose trois usages d'un registre distribué ; personne n'a mesuré ce qu'une interruption du système d'information coûterait à chaque processus ; l'archivage des images d'un centre hospitalier s'est arrêté trois jours sans que personne sache qui devait décider ; le système d'information n'a aucune politique environnementale. Mme DROUSSANT vous demande d'auditer, de protéger et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les conditions de réussite de l'audit de la chaîne des médicaments (2,5 points)**

Présentez les facteurs de succès et les points de vigilance propres à un audit du système d'information. Appliquez-les ensuite, à partir des annexes 3.1 et 3.6, à l'audit décidé par l'assemblée des associés : présentez trois facteurs de succès à réunir et trois points de vigilance, en proposant pour chacun la réponse à apporter. Aucune démarche complète de la mission, aucune lettre de mission, aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

**3.2 – Les trois usages proposés par CERTAVÈLE (1 point)**

Situez, à partir des annexes 3.2 et 3.6, les trois usages proposés dans la typologie des applications des registres distribués (traçabilité, certification, finance décentralisée, jetons non fongibles), en précisant ce qu'un registre distribué apporte par rapport à une base de données partagée. Appréciez ensuite la pertinence de chacun pour le réseau et formulez votre recommandation. Aucun développement, aucune fiscalité et aucune analyse juridique ne sont attendus.

**3.3 – L'analyse d'impact sur les processus (3 points)**

Présentez la méthode d'une analyse d'impact sur les processus. Établissez ensuite, à partir des annexes 3.3 et 3.6, la grille d'impact des cinq processus selon l'échelle de la direction générale (soins, financier, image, réglementaire), en fixant pour chacun une durée maximale d'interruption admissible et une perte de données maximale admissible, puis classez les processus par ordre de criticité. Montrez enfin deux conséquences qu'une interruption du système d'information peut avoir sur les états financiers du réseau. Aucune règle comptable, aucune écriture et aucun calcul ne sont attendus.

**3.4 – Les rôles et les responsabilités autour des systèmes critiques (3 points)**

Présentez les rôles et les responsabilités des acteurs dans la gouvernance des systèmes critiques. Proposez ensuite, à partir des annexes 3.4 et 3.6, une liste commune des systèmes critiques du réseau, puis une matrice des responsabilités (réalise, rend compte, consulté, informé) pour trois activités : la tenue de la liste des systèmes critiques, les changements apportés à un système critique et la conduite d'une crise. Vous y ferez figurer la direction générale, la DSI, un responsable de la sécurité des systèmes d'information à créer, dont vous justifierez le rattachement, la personne chargée de la protection des données, les directeurs de centre et de clinique, les vétérinaires, les prestataires et les éditeurs. Proposez enfin un indicateur de suivi, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune qualification pénale, aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – Une stratégie SI responsable pour le réseau (3,5 points)**

Présentez les principes d'une stratégie SI responsable (durabilité, sobriété numérique, exigences RSE et environnementales). Proposez ensuite, à partir des annexes 3.5 et 3.6, la stratégie du réseau sous la forme de quatre actions (conservation des images, durée de vie des postes, impression, services aux propriétaires et objets connectés), puis montrez comment l'intégrer à la gouvernance du système d'information et aux achats. Proposez enfin deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'émissions et aucun assujettissement à un cadre de durabilité ne sont attendus.
