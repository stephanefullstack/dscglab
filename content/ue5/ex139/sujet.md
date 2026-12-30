# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 139

**DOSSIER 1 – ORIENTER, GOUVERNER ET ORGANISER LE SYSTÈME D'INFORMATION DU RÉSEAU (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
