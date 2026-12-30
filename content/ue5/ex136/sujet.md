# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 136

**DOSSIER 1 – ALIGNER, ÉVALUER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 46, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2029. BRUMELOR est un studio indépendant de jeux vidéo qui conçoit, édite et exploite lui-même ses jeux pour ordinateurs et consoles. Société par actions simplifiée fondée en 2011, dont le siège et le studio principal sont à Velmondière, une ville moyenne de l'ouest de la France, il dispose d'un second studio dans une grande ville du sud de la France. Son capital est détenu à 56 % par ses quatre fondateurs, à 14 % par des salariés et à 30 % par un éditeur international de jeux vidéo. Il exploite trois jeux : un jeu de gestion de cités médiévales sorti en 2022 et son extension sortie en 2024, vendus une fois, et un jeu de stratégie en ligne sorti en 2025, dont les parties multijoueurs passent par les serveurs du studio et qui propose un abonnement ; un quatrième jeu est en production pour une sortie en 2030. Les jeux comptent 1,8 million de joueurs actifs par mois et six millions de comptes de joueurs, réservés aux personnes majeures. En 2028, le chiffre d'affaires a atteint 52 M€, dont 39 M€ de ventes de jeux et 13 M€ de contenus additionnels et d'abonnements ; 88 % des ventes passent par quatre boutiques numériques et magasins de consoles, qui prélèvent une commission, et 12 % par la boutique en ligne du studio. BRUMELOR emploie 310 salariés, dont 240 à Velmondière, et fait appel à une soixantaine d'indépendants (traducteurs, testeurs, musiciens). Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Cap 2032 », adopté par les associés en 2028, fixe quatre objectifs : passer du jeu vendu une fois au jeu entretenu dans la durée, avec des contenus réguliers et des abonnements ; sortir le quatrième jeu en 2030 sur ordinateurs et consoles, en douze langues ; ouvrir les jeux aux créations des joueurs ; sécuriser les créations du studio et réduire son empreinte environnementale. Le système d'information de BRUMELOR comprend deux ensembles. L'outillage de production, géré par l'équipe des outils et de l'infrastructure de production du directeur technique (quatorze personnes), réunit le moteur de jeu, le dépôt du code et des ressources graphiques, la gestion des tâches, une ferme de calcul et les serveurs du jeu multijoueur, loués chez un fournisseur d'informatique en nuage. Le SI de gestion, géré par un service de neuf personnes, réunit un progiciel de comptabilité et d'achats, un logiciel de paie, la boutique en ligne, le service d'assistance aux joueurs, les comptes des joueurs et des outils d'analyse des données de jeu. Les dépenses du système d'information se sont élevées à environ 6 M€ en 2028.

Vous êtes le directeur (la directrice) des opérations de BRUMELOR, recruté(e) en septembre 2028 après dix ans chez un éditeur de logiciels de gestion, et rattaché(e) à la présidente, Mme Lucie TARVENOT, cofondatrice et directrice de la création. Le directeur technique, M. Hugo MERSANDIER, cofondateur, dirige l'équipe des outils et de l'infrastructure de production ; la responsable des systèmes d'information de gestion, Mme Inès PALOVRAN, est rattachée à la direction administrative et financière. La présidente vous confie trois travaux : aligner, évaluer et faire évoluer le système d'information (dossier 1) ; ouvrir, analyser et héberger les données des jeux (dossier 2) ; auditer, fiabiliser et sécuriser le système d'information et en mesurer l'empreinte (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de BRUMELOR et chiffres clés

BRUMELOR est un studio indépendant de jeux vidéo, société par actions simplifiée fondée en 2011, qui conçoit, édite et exploite lui-même ses jeux pour ordinateurs et consoles. Son siège et son studio principal sont à Velmondière, une ville moyenne de l'ouest de la France ; il dispose d'un second studio dans une grande ville du sud de la France. Son capital est détenu à 56 % par ses quatre fondateurs, à 14 % par des salariés et à 30 % par un éditeur international de jeux vidéo. Mme Lucie TARVENOT, cofondatrice et directrice de la création, en est la présidente ; M. Hugo MERSANDIER, cofondateur, en est le directeur technique ; Mme Inès PALOVRAN, responsable des systèmes d'information de gestion, est rattachée à la direction administrative et financière. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**Les jeux**

| Jeu | Genre | Sortie | Modèle |
|---|---|---|---|
| *Castelmire* | gestion de cités médiévales | 2022 | vendu une fois |
| *Castelmire – Les Marches d'hiver* | extension de *Castelmire* | 2024 | vendue une fois |
| *Thalvorn* | stratégie en ligne ; parties multijoueurs sur les serveurs du studio | 2025 | propose un abonnement |
| *Ombrelune* | quatrième jeu, en production | prévue en 2030 | — |

**BRUMELOR en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Joueurs actifs | 1,8 million par mois |
| Comptes de joueurs | six millions, réservés aux personnes majeures |
| Chiffre d'affaires | 52 M€ |
| Répartition du chiffre d'affaires | ventes de jeux 39 M€ ; contenus additionnels et abonnements 13 M€ |
| Canaux de vente | 88 % par quatre boutiques numériques et magasins de consoles, qui prélèvent une commission ; 12 % par la boutique en ligne du studio |
| Salariés | 310, dont 240 à Velmondière et 70 au second studio |
| Indépendants (traducteurs, testeurs, musiciens) | une soixantaine |
| Équipe des outils et de l'infrastructure de production | 14 personnes |
| Service des systèmes d'information de gestion | 9 personnes |
| Dépenses du système d'information | environ 6 M€ |

**Le système d'information en quelques lignes**

- L'outillage de production, géré par l'équipe des outils et de l'infrastructure de production du directeur technique : le moteur de jeu ; le dépôt du code et des ressources graphiques ; la gestion des tâches ; une ferme de calcul ; les serveurs du jeu multijoueur, loués chez un fournisseur d'informatique en nuage.
- Le SI de gestion, géré par le service de Mme PALOVRAN : un progiciel de comptabilité et d'achats ; un logiciel de paie ; la boutique en ligne ; le service d'assistance aux joueurs ; les comptes des joueurs ; des outils d'analyse des données de jeu.

**Le plan « Cap 2032 » (2028)**

1. Passer du jeu vendu une fois au jeu entretenu dans la durée, avec des contenus réguliers et des abonnements.
2. Sortir le quatrième jeu en 2030 sur ordinateurs et consoles, en douze langues.
3. Ouvrir les jeux aux créations des joueurs.
4. Sécuriser les créations du studio et réduire son empreinte environnementale.

### ANNEXE 1.2 – « Du jeu vendu au jeu entretenu » (extrait du plan « Cap 2032 » et constats rassemblés par la direction des opérations, février 2029)

**A. Ce que change le jeu entretenu dans la durée (extrait de « Cap 2032 »)**

« Nos joueurs ne doivent plus acheter un jeu puis l'oublier : ils doivent y revenir. À partir de 2030, chacun de nos jeux recevra une mise à jour de contenu toutes les six semaines (nouvelles cartes, quêtes, unités, événements). L'abonnement, aujourd'hui limité à *Thalvorn*, sera proposé pour tous nos jeux, y compris *Ombrelune* ; nous visons 400 000 abonnés en 2032, contre 120 000 à la fin de 2028. L'assistance aux joueurs répondra tous les jours de l'année. Les données de jeu seront suivies chaque jour pour décider des contenus à produire. »

Le plan a été rédigé en 2028 par la présidente, le directeur administratif et financier et la directrice du marketing, puis adopté par les associés.

**B. Constats sur le système d'information**

| Thème | Constat |
|---|---|
| Préparation du plan | Ni M. MERSANDIER, ni Mme PALOVRAN n'ont participé à la rédaction de « Cap 2032 ». M. MERSANDIER, associé, a voté le plan : « J'ai découvert le rythme de six semaines en lisant le document. Aujourd'hui, nous publions quatre mises à jour de contenu par an, tous jeux confondus. » Aucune instance ne réunit la direction, la production et la gestion pour décider des projets du système d'information : chaque service adresse ses demandes directement à l'une ou l'autre équipe. |
| Outils d'analyse des données de jeu | En 2027, l'équipe du marketing a souscrit seule, sans en parler au service de Mme PALOVRAN, un abonnement à des outils d'analyse en ligne, alimentés par les événements envoyés par les jeux. Ces outils ne sont reliés ni aux comptes des joueurs ni à leurs achats : personne ne sait si les abonnés de *Thalvorn* jouent plus ou moins que les autres joueurs. En janvier 2029, le marketing a demandé l'achat d'un second outil, « plus puissant ». |
| Boutique en ligne | Choisie en 2021 pour vendre des jeux et des contenus à l'unité, elle ne sait pas gérer un paiement qui se renouvelle chaque mois. Les abonnements à *Thalvorn* ne sont donc vendus que par les boutiques numériques et les magasins de consoles. Mme PALOVRAN : « Personne ne m'a demandé si la boutique pouvait vendre des abonnements. » |
| Assistance aux joueurs | 14 conseillers, du lundi au vendredi de 9 h à 18 h, renforcés par des intérimaires pendant les semaines de sortie d'un jeu. En 2028 : environ 90 000 demandes, dont 35 % sur l'abonnement ou les achats ; délai moyen de première réponse de deux jours en temps normal et de six jours pendant les semaines de sortie. L'outil de gestion des demandes n'est pas relié aux comptes des joueurs : le conseiller recherche le compte à la main. |
| Comptes des joueurs | Les comptes, créés à la première connexion à un jeu, contiennent le pseudonyme, l'adresse électronique, le pays et les achats faits sur la boutique en ligne ; les achats faits sur les boutiques numériques et les magasins de consoles n'y figurent pas. |

Aucun calcul de rentabilité, aucune analyse stratégique générale du secteur et aucun produit du marché ne sont attendus.

### ANNEXE 1.3 – Deux SI, deux niveaux de pratique (constats rassemblés par la direction des opérations auprès des deux équipes, février 2029)

**A. Constats**

| Domaine | Outillage de production (équipe de M. MERSANDIER) | SI de gestion (service de Mme PALOVRAN) |
|---|---|---|
| Gestion des changements | Chaque nuit, les modifications du code déposées dans la journée sont intégrées automatiquement et le jeu est reconstruit ; une version qui ne se construit pas est signalée le matin. Toute modification du code est relue par un second développeur avant d'être acceptée. Depuis 2026, une procédure écrite de mise à jour des jeux (étapes, validation par le directeur technique, retour à la version précédente en cas d'échec) est appliquée par les deux studios. Aucun résultat de ces pratiques n'est mesuré. | Les mises à jour du progiciel de comptabilité et d'achats sont installées à la date proposée par son éditeur, sans essai préalable ; Mme PALOVRAN prévient les utilisateurs par courriel quelques jours avant. Les modifications du paramétrage du progiciel et du logiciel de paie sont faites par le membre du service qui reçoit la demande, sans trace écrite. |
| Gestion des incidents | Un tableau de suivi des défauts, commun aux deux studios : chaque défaut est enregistré, classé selon une échelle de gravité écrite (bloquant, majeur, mineur), attribué à un développeur et suivi jusqu'à sa correction. Aucun délai de correction n'est fixé ni mesuré. | Les pannes et les demandes arrivent par courriel, par téléphone ou de vive voix ; aucune n'est enregistrée. En 2028, la paie de mars a été calculée deux fois à la suite d'une panne dont personne n'a recherché la cause. |
| Gestion des accès | Les droits sur le dépôt du code sont accordés par l'équipe de M. MERSANDIER, sur demande d'un chef de projet, selon trois profils (lecture, écriture, administration) ; la règle n'est pas écrite ; les droits accordés ne sont jamais revus. | Les droits sur le progiciel, le logiciel de paie et la boutique en ligne sont accordés au cas par cas, sur simple courriel d'un responsable ; il n'existe ni profil ni liste des droits accordés. |
| Autres constats | — | Les relevés des ventes des quatre boutiques numériques et magasins de consoles sont ressaisis chaque mois dans des tableurs. Le progiciel est sauvegardé chaque nuit, mais aucune restauration n'a jamais été essayée. |

BRUMELOR n'a jamais évalué la maturité de ses pratiques. Aucune démarche de certification n'est envisagée.

**B. Deux référentiels (résumé établi par la direction des opérations)**

| Référentiel | Ce qu'il évalue | Échelle |
|---|---|---|
| CMMI | la maturité des pratiques d'une organisation | cinq niveaux : 1 initial (pratiques improvisées, qui dépendent des personnes) ; 2 géré (pratiques planifiées et suivies, mais propres à une équipe ou à un projet) ; 3 défini (pratiques écrites, communes à l'organisation et appliquées par tous) ; 4 géré quantitativement (pratiques pilotées par des mesures et des objectifs chiffrés) ; 5 en optimisation (pratiques améliorées en continu à partir des mesures) |
| COBIT 2019 | la capacité de chaque processus de gouvernance et de management de l'informatique (40 objectifs répartis en cinq domaines) à atteindre son but | niveaux de capacité de 0 (processus absent ou incomplet) à 5 |

### ANNEXE 1.4 – La localisation des textes des jeux (description du processus par M. Théo VARNELLIER, responsable de la localisation, et proposition de M. Hugo MERSANDIER, février 2029)

**A. Le processus actuel**

Les textes des jeux (dialogues, quêtes, menus, descriptions des objets) sont écrits en français ; un jeu en compte environ 180 000 lignes. Ils sont traduits en onze langues par 25 traducteurs indépendants, pour une diffusion en douze langues.

| N° | Étape | Acteur | Support |
|---|---|---|---|
| 1 | Écriture des textes dans le moteur de jeu | scénaristes et concepteurs | moteur de jeu |
| 2 | Export des textes à traduire, un tableur par langue | équipe de la localisation (quatre personnes) | tableurs |
| 3 | Envoi des tableurs aux traducteurs | équipe de la localisation | courriel |
| 4 | Traduction, sans voir le jeu ni l'écran où le texte s'affichera ; questions sur le contexte posées par courriel | traducteurs indépendants | tableurs, courriel |
| 5 | Retour des tableurs traduits | traducteurs indépendants | courriel |
| 6 | Réintégration des traductions dans le moteur de jeu, ligne à ligne | deux personnes de l'équipe de la localisation | copier-coller |
| 7 | Vérification à l'écran | testeurs (annexe 1.5) | jeu en cours de test |

**B. Ce qui s'est passé pour la mise à jour de *Thalvorn* de novembre 2028 (environ 6 000 lignes nouvelles ou modifiées)**

- Huit semaines se sont écoulées entre l'export des textes et la fin de leur réintégration.
- Trois traducteurs ont rendu leur tableur avec plus de deux semaines de retard.
- 900 lignes ont été traduites à partir d'une version ancienne du texte français, modifié après l'export.
- Les testeurs ont signalé 1 400 textes coupés à l'écran, parce que la traduction était plus longue que l'espace prévu.
- 250 corrections du texte français, faites pendant les tests, n'ont pas été reportées dans au moins une des onze autres langues.

M. VARNELLIER : « Avec une mise à jour toutes les six semaines et *Ombrelune* en douze langues, nous n'y arriverons pas avec des tableurs et des courriels. »

**C. La proposition de M. Hugo MERSANDIER**

« Un grand modèle d'IA générative, accessible en ligne chez un fournisseur, pourrait produire une pré-traduction de chaque ligne, que nos traducteurs relisent et corrigent au lieu de tout traduire. Le même type d'outil pourrait générer des images de travail pour les décors d'*Ombrelune* : nos artistes exploreraient des ambiances en quelques heures au lieu de plusieurs jours de croquis, avant de dessiner eux-mêmes les décors définitifs. »

**D. Les premiers essais (janvier 2029)**

- Pré-traduction de 2 000 lignes de *Thalvorn* en anglais et en allemand, relue par quatre traducteurs : temps de travail réduit d'environ un tiers sur les menus et les descriptions d'objets ; aucun gain sur les dialogues, presque entièrement repris (humour, ton propre à chaque personnage) ; plusieurs noms propres inventés pour le jeu traduits à tort comme des mots courants ; une réplique mentionnait une quête qui n'existe pas dans le jeu.
- Images de travail : deux artistes ont obtenu une quarantaine d'images d'ambiance en une journée ; plusieurs reprenaient des éléments très proches du style de jeux connus.
- Pour ces essais, des textes et des descriptions d'*Ombrelune*, jeu non encore annoncé, ont été saisis dans le service en ligne du fournisseur.

Mme TARVENOT : « Nos décors sont notre signature. Je ne veux pas d'un jeu qui ressemble à tous les autres. »

Aucune analyse juridique des droits sur les textes, les traductions ou les images, aucun détail technique des échanges et aucun produit du marché ne sont attendus.

### ANNEXE 1.5 – Le contrat de tests avec QUALDRAN Tests (note de Mme Clémence AUBRIVAL, responsable de la production, et extrait des conditions actuelles, mars 2029)

**A. Extrait des conditions actuelles**

QUALDRAN Tests est l'entreprise de services du numérique (ESN), spécialisée dans les tests de jeux vidéo, qui teste les jeux de BRUMELOR depuis 2019.

| Rubrique | Conditions actuelles |
|---|---|
| Objet | campagnes de tests des jeux et de leurs mises à jour avant leur publication : une trentaine de testeurs mobilisés pour chaque campagne |
| Durée | trois ans, du 1er juillet 2026 au 30 juin 2029 ; les parties examinent le renouvellement au plus tard deux mois avant le terme, soit le 30 avril 2029 |
| Prix | 350 € par jour de testeur, facturé au nombre de jours réalisés, sans engagement de volume |
| Rapports | un rapport des défauts constatés est remis à la fin de chaque campagne, sans délai fixé |
| Confidentialité | une clause générale de confidentialité ; aucune règle particulière pour les versions non publiées |
| Niveaux de service, pénalités | aucun |

**B. Note de Mme Clémence AUBRIVAL**

| Donnée (2028) | Valeur |
|---|---|
| Campagnes de tests | 6 |
| Jours de testeur facturés | 1 800 |
| Montant facturé | 630 k€ |
| Testeurs nouveaux sur le jeu, en moyenne, sur les trente d'une campagne | 18 |
| Délai moyen de remise du rapport après la fin d'une campagne | 6 jours |
| Défauts majeurs signalés par les joueurs après la publication d'une mise à jour (blocage d'une quête, sauvegarde perdue, arrêt du jeu au lancement) | 12 |
| Part de BRUMELOR dans le chiffre d'affaires de QUALDRAN Tests | environ 25 % |

- En novembre 2028, des images d'*Ombrelune*, jeu non encore annoncé, ont été diffusées sur un forum de joueurs ; QUALDRAN Tests a reconnu qu'elles provenaient d'un de ses testeurs.
- Avec « Cap 2032 » et *Ombrelune*, nous prévoyons environ 2 000 jours de testeur en 2029, puis environ 2 400 jours par an à partir de 2030 : les mises à jour toutes les six semaines seront testées par des campagnes plus courtes, limitées aux contenus nouveaux, et nos développeurs automatiseront une partie des tests.
- Le directeur commercial de QUALDRAN Tests demande, pour renouveler le contrat, un prix de 400 € par jour et un engagement de BRUMELOR sur 2 000 jours par an pendant trois ans.
- Deux autres ESN ont fait une offre : la première propose 330 € par jour et une équipe de 20 testeurs dédiés, mais n'a jamais testé de jeu sur consoles ; la seconde propose 410 € par jour, une salle de tests sécurisée dans ses locaux et des rapports quotidiens, avec un engagement de trois ans.
- Une nouvelle ESN aurait besoin d'environ trois mois pour connaître nos jeux et nos outils. La prochaine campagne, celle de la mise à jour de *Thalvorn* de l'été, commence le 1er juillet 2029.
- Ce que je veux obtenir : une équipe stable, avec un noyau d'au moins 20 testeurs qui connaissent nos jeux ; des rapports remis dans les 48 heures qui suivent la fin d'une campagne ; une confidentialité renforcée pour les versions non publiées ; des pénalités si ces engagements ne sont pas tenus.
- La direction administrative et financière n'acceptera pas un prix supérieur à 370 € par jour.

Aucune procédure de choix d'un prestataire n'est à organiser et aucune analyse juridique au-delà du principe n'est attendue.

### ANNEXE 1.6 – Deux projets à lancer en 2029 (fiches des projets, mars 2029)

| Rubrique | Projet A – Nouveau progiciel de gestion | Projet B – Portail des comptes des joueurs |
|---|---|---|
| Objet | remplacer le progiciel de comptabilité et d'achats et le logiciel de paie par un progiciel de gestion intégré, déjà choisi | offrir à chaque joueur un espace en ligne pour gérer son abonnement (souscription, changement de formule, résiliation), consulter l'historique de ses achats, suivre ses demandes d'assistance et régler ses préférences (langue, notifications) |
| Sponsor | directeur administratif et financier | Mme Lucie TARVENOT, présidente |
| Date | bascule fixée au 1er janvier 2030 : l'éditeur de l'ancien progiciel cesse de le maintenir le 31 décembre 2029 | aucune date imposée ; une première version est souhaitée avant la sortie d'*Ombrelune* en 2030 |
| Besoins | connus et stables : les processus comptables, d'achats et de paie ne changent pas ; ils ont été décrits en 2028 avec les utilisateurs | encore incertains : ils évolueront avec les retours des joueurs ; le marketing et l'assistance aux joueurs n'ont pas les mêmes priorités |
| Contraintes | la paie des 310 salariés doit être juste dès janvier 2030 ; les règles de paie et les déclarations à produire chaque mois sont connues et ne changent pas avec le progiciel ; les cumuls de l'année 2029 doivent être repris | relier le portail aux comptes des joueurs, à la boutique en ligne et à l'outil de gestion des demandes d'assistance ; les données des joueurs sont des données personnelles |
| Équipe | trois membres du service de Mme PALOVRAN ; l'intégrateur du progiciel, au forfait ; six utilisateurs clés de la comptabilité, des achats et de la paie, disponibles deux jours par semaine | quatre développeurs (deux du service de Mme PALOVRAN, deux de l'équipe de M. MERSANDIER) ; la responsable de l'assistance aux joueurs, disponible deux jours par semaine ; 500 joueurs volontaires pour essayer les nouvelles fonctions |

Aucun chiffrage des projets et aucun produit du marché ne sont attendus.

### ANNEXE 1.7 – Ce que l'on oublie d'un jeu à l'autre (constats et témoignages recueillis par la direction des opérations, février 2029)

**A. Constats**

- À la fin de chaque projet (jeu, extension, mise à jour majeure de contenu, adaptation d'un jeu aux consoles), l'équipe rédige un bilan (ce qui a fonctionné, ce qui a échoué, ce qu'il faudrait refaire). Quatorze bilans ont été retrouvés depuis 2019, dans cinq espaces de stockage différents ; aucun n'a été relu au lancement du projet suivant.
- Pour *Castelmire* (2022) comme pour *Thalvorn* (2025), les textes ont été arrêtés trop tard pour être traduits à temps : les versions dans quatre langues sont sorties deux mois après les autres.
- En 2028, l'équipe de Velmondière a passé trois mois à développer un outil qui mesure les performances des jeux sur consoles ; le second studio en utilisait un, qu'il avait mis au point en 2026.
- Trois développeurs expérimentés ont quitté BRUMELOR en 2028 ; l'un d'eux était le seul à connaître l'outil d'export des textes vers les tableurs.
- Outils existants : un wiki technique d'environ 900 pages, tenu par l'équipe de M. MERSANDIER (documentation du moteur et des outils de production) ; une gestion électronique des documents (GED) des contrats (indépendants, boutiques, prestataires), réservée à la direction administrative et financière ; un forum interne ouvert en 2023, dont le dernier message date de 2025 ; un intranet d'actualités (annonces, vie des deux studios), tenu par la communication interne.

**B. Témoignages**

- **M. Hugo MERSANDIER** : « Le wiki est notre mémoire technique, mais personne n'y écrit à la fin d'un projet : on passe au jeu suivant. Et la gestion des tâches ou le dépôt du code ne renvoient jamais vers ses pages. »
- **Mme Maëlle QUENTRIC, productrice au second studio** : « Nous découvrons ce que fait Velmondière en lisant l'intranet d'actualités. Nos questions techniques passent par la messagerie instantanée, et les réponses s'y perdent. »
- **M. Théo VARNELLIER** : « J'avais écrit dans le bilan de *Castelmire* qu'il fallait arrêter les textes trois mois avant la sortie. Personne ne l'a lu avant de planifier *Thalvorn*. »
- **Mme Inès PALOVRAN** : « La GED des contrats est bien tenue, mais ce que nous avons appris en négociant avec nos prestataires n'est écrit nulle part. »

Aucun produit du marché n'est à choisir et la gestion des compétences n'est pas à traiter.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique | modèle d'alignement stratégique (SAM) de Henderson et Venkatraman (1993), modèle théorique | l'alignement est la mise en cohérence permanente de la stratégie de l'organisation et de son système d'information ; le modèle croise deux axes : l'ajustement stratégique (entre les choix tournés vers l'extérieur et l'organisation interne) et l'intégration fonctionnelle (entre le domaine des métiers et celui des technologies de l'information) ; il en résulte quatre domaines : stratégie de l'organisation, stratégie des technologies de l'information, organisation et processus métiers, infrastructure et processus du SI ; les perspectives d'alignement décrivent le chemin suivi entre trois domaines : exécution de la stratégie (la stratégie de l'organisation fixe l'organisation, que l'infrastructure du SI soutient), transformation technologique (la stratégie de l'organisation appelle une stratégie des technologies de l'information, qui fixe l'infrastructure du SI), potentiel concurrentiel (une technologie ouvre une stratégie nouvelle), niveau de service (le SI vise à mieux servir les métiers) |
| Maturité | CMMI V3.0 (CMMI Institute, ISACA) ; COBIT 2019 (ISACA), référentiel de gouvernance et de management de l'informatique, en vigueur | évaluer la maturité, c'est situer chaque domaine, preuves à l'appui, sur une échelle de niveaux décrits, puis fixer une cible et les étapes pour l'atteindre ; un niveau n'est atteint que si toutes ses exigences sont satisfaites ; ni CMMI ni COBIT 2019 ne sont des normes |
| Processus et architecture du SI | notions de cours | un processus est un enchaînement d'activités, déclenché par un événement, qui produit un résultat ; l'architecture du SI organise les applications et leurs échanges : une donnée de référence a un seul propriétaire, elle est saisie une seule fois et circule par des échanges automatiques plutôt que par des ressaisies |
| Intelligence artificielle | notions de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 : en vigueur, application échelonnée | l'apprentissage automatique produit des prédictions ou des classements à partir d'un modèle entraîné sur des exemples ; un grand modèle d'IA générative, entraîné sur de très grands volumes de textes ou d'images, produit un contenu nouveau en enchaînant les éléments les plus probables : ce contenu est plausible, non garanti exact ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA doivent assurer à leur personnel un niveau suffisant de maîtrise de l'IA ; depuis le 2 août 2026, des obligations de transparence s'appliquent, dont le marquage des contenus générés |
| Relation avec une ESN et négociation | notions de cours (principes) | niveaux de service mesurables (délais, qualité), pénalités, confidentialité, réversibilité ; préparer une négociation : objectifs hiérarchisés et points non négociables, marge de chaque objectif (position idéale, position acceptable, point de rupture), concessions et contreparties, risques, solution de repli en cas d'échec |
| Méthodes de projet | notions de cours ; The Scrum Guide (novembre 2020) | cycle en V : phases successives (besoin, spécifications, conception, réalisation) et tests en miroir, jusqu'à la recette ; agile : livraisons courtes et fréquentes, priorités revues avec les utilisateurs ; Scrum : Product Owner, Scrum Master, Developers, sprints d'un mois au plus, revue de sprint, rétrospective ; approche hybride : cadrage et socle en V, parties évolutives en itérations ; jalons : points de décision datés |
| Gestion des connaissances | notions de cours | connaissances tacites (savoir-faire des personnes) et explicites (formalisées) ; un dispositif de gestion des connaissances combine outils, processus et culture du partage ; outils : gestion électronique des documents (GED : classement, métadonnées, versions, droits d'accès), wiki (pages rédigées et mises à jour à plusieurs), forum (questions et réponses), intranet (portail d'information interne), intégrés au travail quotidien et aux autres applications |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des joueurs (pseudonyme, adresse électronique, pays, achats, données de jeu rattachées au compte), des salariés et des indépendants sont protégées ; seules les données nécessaires à la finalité poursuivie sont collectées |

### Travail à faire

« Cap 2032 » a été adopté sans les responsables du système d'information ; la production et la gestion n'ont pas le même niveau de pratique, sans que personne l'ait mesuré ; la localisation des textes ne suivra pas le rythme d'une mise à jour toutes les six semaines, et le directeur technique propose d'y recourir à l'IA générative ; le contrat de tests arrive à son terme après une fuite d'images d'*Ombrelune* ; deux projets doivent être lancés ; et les leçons de chaque jeu se perdent avant le suivant. Mme TARVENOT vous demande d'aligner, d'évaluer et de faire évoluer le système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – L'alignement du système d'information sur « Cap 2032 » (3,5 points)**

Présentez le modèle d'alignement stratégique de Henderson et Venkatraman (deux axes, quatre domaines, perspectives d'alignement). Analysez ensuite, à partir de l'annexe 1.2, trois signes de désalignement entre « Cap 2032 » et le système d'information, en situant chacun dans le modèle. Identifiez la perspective d'alignement que BRUMELOR devrait suivre, puis proposez trois actions d'alignement. Aucun calcul de rentabilité et aucune analyse stratégique générale du secteur ne sont attendus.

**1.2 – La maturité des pratiques de la production et de la gestion (2,5 points)**

Présentez l'intérêt d'une évaluation de la maturité et comparez les deux référentiels de l'annexe 1.3. Attribuez ensuite, à partir de cette annexe, un niveau argumenté par des preuves aux trois domaines (gestion des changements, gestion des incidents, gestion des accès), pour l'outillage de production et pour le SI de gestion, puis fixez une cible à deux ans pour chacun de ces six couples. Aucune démarche de certification n'est attendue.

**1.3 – La localisation des textes (1,5 point)**

Décrivez, à partir de l'annexe 1.4, le processus actuel de localisation des textes et trois de ses dysfonctionnements, puis montrez comment l'architecture du système d'information (référentiel unique des textes, liaison avec le moteur de jeu, portail des traducteurs) peut le rationaliser. Aucun détail technique des échanges n'est attendu.

**1.4 – L'IA générative dans la production (1 point)**

Expliquez le fonctionnement d'un grand modèle d'IA générative, puis appréciez, à partir de l'annexe 1.4, les deux usages proposés par M. MERSANDIER : leurs apports, deux limites et une condition de mise en œuvre. Aucune analyse juridique des droits n'est attendue.

**1.5 – Le renouvellement du contrat avec QUALDRAN Tests (1,5 point)**

Préparez, à partir de l'annexe 1.5, la négociation du renouvellement du contrat de tests : objectifs de BRUMELOR et points non négociables, marges et concessions possibles, trois risques de la négociation et solution de repli en cas d'échec.

**1.6 – Les méthodes des deux projets (1,5 point)**

Présentez le cycle en V, les méthodes agiles et l'approche hybride, puis choisissez et justifiez, à partir de l'annexe 1.6, une méthode pour chacun des deux projets, en précisant pour chacun deux jalons ou rituels. Aucun chiffrage des projets n'est attendu.

**1.7 – Les outils de gestion des connaissances au service des bilans de projet et des deux studios (1,5 point)**

Proposez, à partir de l'annexe 1.7, l'intégration du wiki, de la GED, du forum et de l'intranet dans l'outillage de production et dans le SI de gestion, pour capitaliser les bilans de fin de projet et relier les deux studios : précisez le rôle de chaque outil et ses liens avec la gestion des tâches et le dépôt du code, puis deux conditions d'appropriation de ce dispositif. La gestion des compétences n'est pas à traiter.
