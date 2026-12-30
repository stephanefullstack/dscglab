# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 46

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER, ÉVALUER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION | 13 points | 58 min |
| DOSSIER 2 | OUVRIR, ANALYSER ET HÉBERGER LES DONNÉES DES JEUX | 12 points | 54 min |
| DOSSIER 3 | AUDITER, FIABILISER ET SÉCURISER LE SYSTÈME D'INFORMATION ET EN MESURER L'EMPREINTE | 15 points | 1 h 08 |

Le sujet comporte 19 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de BRUMELOR et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | « Du jeu vendu au jeu entretenu » (extrait du plan « Cap 2032 » et constats rassemblés par la direction des opérations, février 2029) |
|  | Annexe 1.3 | Deux SI, deux niveaux de pratique (constats rassemblés par la direction des opérations auprès des deux équipes, février 2029) |
|  | Annexe 1.4 | La localisation des textes des jeux (description du processus par M. Théo VARNELLIER, responsable de la localisation, et proposition de M. Hugo MERSANDIER, février 2029) |
|  | Annexe 1.5 | Le contrat de tests avec QUALDRAN Tests (note de Mme Clémence AUBRIVAL, responsable de la production, et extrait des conditions actuelles, mars 2029) |
|  | Annexe 1.6 | Deux projets à lancer en 2029 (fiches des projets, mars 2029) |
|  | Annexe 1.7 | Ce que l'on oublie d'un jeu à l'autre (constats et témoignages recueillis par la direction des opérations, février 2029) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | « Ouvrir le jeu aux créateurs » (demandes de la communauté et note de M. Hugo MERSANDIER, directeur technique, février 2029) |
|  | Annexe 2.2 | « Faut-il garder le mode multijoueur ? » (question de la présidente, données disponibles et tableau de bord du marketing, mars 2029) |
|  | Annexe 2.3 | Les données des jeux et leur hébergement (note de Mme Inès PALOVRAN, responsable des systèmes d'information de gestion, mars 2029) |
|  | Annexe 2.4 | Les serveurs du jeu multijoueur (comparaison préparée par l'équipe de M. Hugo MERSANDIER et coûts relevés par la direction des opérations, mars 2029) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | La chaîne de publication des mises à jour (procédure de 2026, entretien avec M. Loïc FERNAGUET, responsable des publications, incidents de 2028 et demande de la présidente, février 2029) |
|  | Annexe 3.2 | Deux propositions d'ORMÉLIDE (faits rassemblés par la direction des opérations, note de la société et questions du comité de direction, février 2029) |
|  | Annexe 3.3 | Des revenus aux tableaux de bord (note de M. Damien CHAVERLOT, directeur administratif et financier, février 2029) |
|  | Annexe 3.4 | La fuite d'une version de travail d'*Ombrelune* (chronologie et état des accès établis par M. Hugo MERSANDIER, février 2029) |
|  | Annexe 3.5 | L'empreinte environnementale du studio (premier bilan de Mme Nadia ROUSSEMIN, office manager, données rassemblées par la direction des opérations et demande de la présidente, février 2029) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER, ÉVALUER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (13 points)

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

---

## DOSSIER 2 – OUVRIR, ANALYSER ET HÉBERGER LES DONNÉES DES JEUX (12 points)

### ANNEXE 2.1 – « Ouvrir le jeu aux créateurs » (demandes de la communauté et note de M. Hugo MERSANDIER, directeur technique, février 2029)

**A. Ce que font aujourd'hui les créateurs**

Environ 3 000 créateurs de modifications publient des cartes, des scénarios et des unités pour *Castelmire* et *Thalvorn* ; une quinzaine de sites communautaires tiennent des guides, des encyclopédies des unités et des classements. Faute d'accès prévu par le studio, ils récupèrent les données en lisant directement les fichiers installés avec le jeu, ou en relevant automatiquement les pages du classement de *Thalvorn* publié sur le site du studio.

- Les fichiers du jeu sont enregistrés dans des formats internes propres au moteur de jeu, non documentés, qui changent d'une mise à jour à l'autre. Après la mise à jour de *Thalvorn* de novembre 2028, environ 60 % des modifications ne fonctionnaient plus, et les sites ont affiché pendant trois semaines des caractéristiques d'unités fausses.
- Les relevés automatiques du classement atteignent 50 000 consultations par heure les soirs de tournoi ; le site du studio a été ralenti à deux reprises en 2028.
- En janvier 2029, un site a publié la liste des 1 000 meilleurs joueurs de *Thalvorn*, avec leur pseudonyme, leur pays et l'historique de leurs parties, reconstitués à partir des pages du classement.

**B. Les demandes de la communauté (synthèse des messages du forum officiel, janvier 2029)**

| Demande | Origine |
|---|---|
| Modifier les cartes, les règles et les unités pour créer des scénarios | créateurs de modifications de *Castelmire* et de *Thalvorn* |
| Disposer des caractéristiques des unités, des bâtiments et des objets dans un format lisible et stable, à chaque mise à jour | créateurs et sites communautaires |
| Publier des statistiques des parties classées de *Thalvorn* (taux de victoire par faction et par unité, durée des parties) | sites de guides et de classements |
| Suivre les parties classées en cours, avec la position des unités des deux joueurs | deux sites qui diffusent des parties commentées |
| Afficher une fiche par joueur : historique de ses parties, pays, temps de jeu | un site de classements |

**C. Une unité de *Thalvorn* décrite sous deux formes (extrait fourni par l'équipe de M. MERSANDIER, à lire)**

Forme XML :

```
<unite id="arbaletrier_lourd" version_jeu="3.2">
  <nom langue="fr">Arbalétrier lourd</nom>
  <faction>Ordre du Lichen</faction>
  <cout or="120" bois="40"/>
  <points_de_vie>180</points_de_vie>
  <portee>6</portee>
</unite>
```

Forme JSON :

```
{
  "id": "arbaletrier_lourd",
  "version_jeu": "3.2",
  "nom": {"fr": "Arbalétrier lourd"},
  "faction": "Ordre du Lichen",
  "cout": {"or": 120, "bois": 40},
  "points_de_vie": 180,
  "portee": 6
}
```

**D. La note de M. Hugo MERSANDIER**

« Les créateurs ouvrent déjà nos jeux à leurs créations, mais sans nous et avec des données souvent fausses. Je propose d'ouvrir une interface de programmation publique et gratuite, réservée aux créateurs inscrits sur un portail du studio. Nos formats internes changent à chaque mise à jour : l'interface doit être stable et séparée des fichiers du jeu. L'outil d'export de nos cartes produit déjà du XML ; les créateurs, qui travaillent surtout avec des outils du web, nous réclament du JSON. Je peux y consacrer deux personnes de mon équipe pendant six mois, pas davantage, car *Ombrelune* mobilise tout le monde. Trois risques m'inquiètent : la charge sur nos serveurs, la triche dans les parties classées et les données personnelles des joueurs. »

Aucune requête, aucun schéma XML ou JSON à écrire, aucun détail technique des échanges et aucun produit du marché ne sont attendus.

### ANNEXE 2.2 – « Faut-il garder le mode multijoueur ? » (question de la présidente, données disponibles et tableau de bord du marketing, mars 2029)

**A. La question de Mme Lucie TARVENOT**

« Le mode multijoueur de *Thalvorn* attire de moins en moins de joueurs et ses serveurs nous coûtent de plus en plus cher. Faut-il le garder tel quel, le réduire ou le fermer pour reporter nos efforts sur *Ombrelune* ? Je veux une réponse argumentée, fondée sur nos données, pour le comité de direction de juin 2029. »

**B. Quelques chiffres de *Thalvorn*, rassemblés par les équipes**

| Donnée | 2026 | 2027 | 2028 |
|---|---|---|---|
| Joueurs actifs de *Thalvorn*, en moyenne par mois | 700 000 | 650 000 | 600 000 |
| Part de ces joueurs ayant joué au moins une partie multijoueur dans le mois | 45 % | 38 % | 30 % |
| Parties multijoueurs, en moyenne par mois | 9 millions | 7 millions | 5 millions |
| Temps d'attente moyen avant une partie classée | 1 minute | 2 minutes | 4 minutes |
| Part des parties multijoueurs abandonnées avant la fin | 10 % | 14 % | 20 % |
| Abonnés de *Thalvorn* en fin d'année | 90 000 | 110 000 | 120 000 |
| Facture du fournisseur d'informatique en nuage pour les serveurs du jeu multijoueur, sur l'année | 750 k€ | 900 k€ | 1 050 k€ |

- **M. Hugo MERSANDIER** : « La facture a augmenté parce que le fournisseur a relevé ses prix en 2027 et en 2028, et parce que nous avons ouvert en 2027 des serveurs dans deux régions du monde supplémentaires, qui fonctionnent même quand peu de joueurs sont connectés. »
- **La directrice du marketing** : « Les joueurs du mode multijoueur dépensent en moyenne deux fois plus en contenus additionnels que les autres. Fermer ce mode ferait fuir nos meilleurs clients. »

**C. Les données disponibles (inventaire dressé par l'analyste des données)**

| Source | Contenu | Défauts connus |
|---|---|---|
| Événements de jeu envoyés par les jeux installés chez les joueurs | début et fin de chaque partie, mode (solo, multijoueur libre, multijoueur classé), durée, abandon, faction jouée, identifiant du compte | un même événement est parfois envoyé deux fois quand la connexion se coupe ; l'heure enregistrée est celle de l'appareil du joueur, sans fuseau horaire |
| Journaux des serveurs du jeu multijoueur | parties en cours, temps d'attente avant une partie, occupation de chaque serveur, par région du monde | conservés trente jours seulement |
| Comptes des joueurs | pseudonyme, adresse électronique, pays, date de création, achats faits sur la boutique en ligne | environ 40 000 comptes créés par les testeurs et les développeurs, mêlés aux comptes des joueurs, sans marque distinctive |
| Achats et abonnements | relevés mensuels des quatre boutiques numériques et magasins de consoles, et ventes de la boutique en ligne | les relevés des boutiques ne portent pas l'identifiant du compte BRUMELOR ; environ 60 % des joueurs ont relié leur compte de boutique à leur compte BRUMELOR |
| Tickets d'assistance | demandes des joueurs, catégorie choisie par le joueur, texte libre | environ 6 000 tickets en 2028 sur l'attente ou les déconnexions en multijoueur, souvent classés « autre » |
| Avis publiés sur les boutiques | note de 1 à 5 et commentaire, par langue | les avis ne distinguent pas le jeu en solo du jeu en multijoueur |

**D. Le tableau de bord actuel de l'équipe du marketing**

- Quarante indicateurs sur six pages, mis à jour chaque semaine par l'analyste des données à partir de cinq exports retraités dans un tableur.
- Exemples : nombre total de comptes créés depuis 2025 ; téléchargements de la bande-annonce d'*Ombrelune* ; abonnés aux comptes du studio sur les réseaux sociaux ; note moyenne des avis, toutes langues et tous jeux confondus ; nombre de parties jouées, solo et multijoueur ensemble.
- Aucun indicateur ne porte sur le coût des serveurs, le temps d'attente ou les abandons ; aucun n'a de cible ni de définition écrite.
- D'après l'analyste, seule la première page est lue.

BRUMELOR compte un analyste des données, rattaché au service de Mme PALOVRAN, et aucun spécialiste de la visualisation. Aucun calcul statistique, aucune requête et aucun produit du marché ne sont attendus.

### ANNEXE 2.3 – Les données des jeux et leur hébergement (note de Mme Inès PALOVRAN, responsable des systèmes d'information de gestion, mars 2029)

« **Ce que nous collectons.** Les jeux envoient en continu des événements de télémétrie : en moyenne 1,5 To par jour, et jusqu'à 4 To par jour pendant la semaine qui suit la sortie d'une mise à jour. Environ 2 000 To sont conservés depuis la sortie de *Thalvorn*, sans règle de suppression. S'y ajoutent les journaux des serveurs du jeu, les textes des tickets d'assistance et les avis publiés sur les boutiques, rédigés dans une dizaine de langues. Les données sont traitées chaque nuit : la production découvre le lendemain qu'une nouvelle unité déséquilibre les parties, alors qu'elle voudrait le savoir dans l'heure qui suit une mise à jour.

**Où nous les hébergeons.** Les comptes des six millions de joueurs et la télémétrie, rattachée à chaque compte par son identifiant, sont hébergés chez le fournisseur d'informatique en nuage qui loue aussi nos serveurs de jeu. Il nous fournit le stockage, des bases de données et des outils d'analyse, facturés à l'usage. Les centres de données qu'il utilise pour BRUMELOR sont situés dans l'Union européenne, mais sa maison mère est établie hors de l'Union, dans un pays dont le droit permet aux autorités d'exiger d'une entreprise du pays l'accès aux données qu'elle héberge, y compris à l'étranger. Récupérer nos données chez lui nous coûterait cher en transferts sortants, et nos traitements utilisent plusieurs de ses services propres.

**Deux options.**
- Option 1 : tout laisser chez le fournisseur actuel.
- Option 2 : migrer les comptes des joueurs vers un hébergeur européen dont l'offre est qualifiée SecNumCloud, et garder chez le fournisseur actuel une télémétrie anonymisée, qui ne porterait plus l'identifiant du compte. Migration : environ 150 k€ et deux personnes de mon service pendant six mois ; hébergement des comptes : environ 40 k€ de plus par an ; l'hébergeur européen propose moins d'outils d'analyse.

**La demande de l'éditeur actionnaire.** L'éditeur international qui détient 30 % du capital, établi hors de l'Union européenne et qui publie lui-même des jeux de stratégie, demande à recevoir chaque jour une copie de toutes les données brutes de nos jeux, comptes des joueurs compris, "pour les croiser avec celles de ses propres jeux et mieux conseiller BRUMELOR". Je ne sais pas quoi lui répondre. »

Aucune analyse juridique et aucun produit du marché ne sont attendus.

### ANNEXE 2.4 – Les serveurs du jeu multijoueur (comparaison préparée par l'équipe de M. Hugo MERSANDIER et coûts relevés par la direction des opérations, mars 2029)

**A. La comparaison de l'équipe du directeur technique, pour trois ans (2030 à 2032)**

Les montants sont en milliers d'euros (k€) sur trois ans, au niveau des prix et de la fréquentation de 2028. *Ombrelune* n'est pas compris dans la comparaison.

- **Option A – rester dans le nuage, à la demande** (situation actuelle) : les serveurs du jeu sont des machines louées à l'heure chez le fournisseur d'informatique en nuage, ajoutées ou retirées selon le nombre de joueurs connectés. Consommation des machines : **2 700** (900 par an).
- **Option B – louer des serveurs dédiés à un hébergeur** : des serveurs physiques réservés à BRUMELOR, loués au mois avec un engagement ferme de trois ans. Location : **1 350** (450 par an) ; mise en place (installation, migration des serveurs du jeu, essais) : **300** la première année.

Conclusion de l'équipe : « L'option B coûte 1 650 k€ contre 2 700 k€ : 1 050 k€ d'économies en trois ans. Avec 450 k€ d'économies par an, la mise en place est remboursée en huit mois : c'est un retour sur investissement en huit mois. »

**B. Les coûts que la comparaison n'a pas retenus (relevés auprès de l'équipe et de la direction administrative et financière, en k€ sur trois ans)**

| Coût | Option A | Option B |
|---|---|---|
| Transferts sortants (données envoyées aux joueurs pendant les parties) | 450 (150 par an), facturés par le fournisseur en plus de la consommation | 150 (50 par an), facturés au-delà du volume compris dans la location |
| Capacité d'appoint pour les pics de lancement (semaines de sortie d'une mise à jour) | comprise dans la consommation | 450 (150 par an) : serveurs loués à la demande en complément, les serveurs dédiés étant prévus pour la fréquentation habituelle |
| Outil de supervision des serveurs | compris dans l'offre du fournisseur | 90 (30 par an) : part des serveurs du jeu dans l'outil partagé avec la ferme de calcul |
| Astreintes des nuits et des week-ends | 30 (10 par an) | 180 (60 par an) : pannes matérielles à traiter avec l'hébergeur |
| Temps de l'équipe des outils et de l'infrastructure de production | 120 (40 par an) : l'équivalent d'une demi-personne | 480 (160 par an) : l'équivalent de deux personnes (mises à jour des systèmes, capacité, pannes) |

- À prix et à régions inchangés, chaque baisse de 10 % du nombre de parties multijoueurs réduirait la consommation de l'option A d'environ 70 k€ par an ; la location de l'option B ne baisse pas pendant les trois ans de l'engagement.
- Mme TARVENOT doit dire en juin 2029 si le mode multijoueur de *Thalvorn* est gardé, réduit ou fermé (annexe 2.2).

Aucun calcul actualisé, aucune écriture, aucune règle comptable et aucune analyse d'écarts ne sont attendus ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les comptes des joueurs (pseudonyme, adresse électronique, pays, achats) et les données de jeu rattachées à un compte sont des données personnelles : elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées ; l'organisation qui les confie à un prestataire en reste responsable ; leur transfert hors de l'Union européenne n'est possible que dans les conditions prévues par le règlement ; des données réellement anonymisées, qu'on ne peut plus rattacher à une personne, ne sont plus des données personnelles, alors que des données pseudonymisées (identifiant remplacé par un code) le restent ; aucune analyse juridique n'est attendue |
| Changement de fournisseur en nuage | règlement (UE) 2023/2854 du 13 décembre 2023 concernant des règles harmonisées portant sur l'équité de l'accès aux données et de l'utilisation des données (Data Act), applicable depuis le 12 septembre 2025 | il facilite notamment le changement de fournisseur de services d'informatique en nuage et la récupération de ses données par le client ; aucune analyse juridique n'est attendue |
| Informatique en nuage de confiance | référentiel du cloud de confiance du Cigref, V1 (27 mai 2021), V2 disponible | trois piliers : la sécurité, l'immunité aux lois extra-européennes et la maîtrise de la dépendance ; toute exigence opérationnelle doit aussi pouvoir être exigée par contrat ; ce n'est ni un label ni une norme |
| Qualification d'une offre en nuage | SecNumCloud, référentiel d'exigences applicables aux prestataires de services d'informatique en nuage, version 3.2 (8 mars 2022), ANSSI | référentiel qui permet à l'ANSSI de qualifier une offre d'informatique en nuage précise ; une offre qualifiée doit notamment être protégée contre l'application de lois extra-européennes ; ce n'est ni un produit ni une norme |

### Travail à faire

Les créateurs de modifications récupèrent les données des jeux sans accès prévu par le studio ; la présidente se demande s'il faut garder le mode multijoueur de *Thalvorn* ; les données des jeux grossissent chaque jour chez un fournisseur d'informatique en nuage soumis à un droit étranger, et l'éditeur actionnaire demande à y accéder ; enfin, le directeur technique propose de changer de mode d'hébergement des serveurs du jeu. Mme TARVENOT vous demande d'ouvrir, d'analyser et d'héberger les données des jeux. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Une interface publique pour les créateurs (4 points)**

Présentez les notions d'interopérabilité, d'interface de programmation et de format ouvert, puis comparez les formats XML et JSON en vous appuyant sur l'extrait de l'annexe 2.1. Proposez ensuite, à partir de cette annexe, l'interface publique que BRUMELOR ouvrirait aux créateurs : les données exposées et celles qui ne le seront pas, le format retenu et sa justification, la gestion des versions, la documentation et trois règles d'usage. Présentez enfin deux risques de cette ouverture et la parade à chacun. Aucune requête, aucun schéma XML ou JSON à écrire et aucun détail technique des échanges ne sont attendus.

**2.2 – Les données au service de la décision sur le mode multijoueur (4 points)**

Présentez les étapes de la chaîne de valeur des données. Appliquez-la ensuite, à partir de l'annexe 2.2, à la question de la présidente : question reformulée, données retenues et données écartées, trois traitements de nettoyage et analyses à mener, en appréciant l'affirmation de la directrice du marketing. Concevez deux visualisations destinées au comité de direction (type de graphique, données représentées, message). Relevez enfin trois défauts du tableau de bord actuel du marketing et proposez l'indicateur qui devrait ouvrir le tableau de bord de la décision (formule, source, fréquence, cible et axe). Aucun calcul statistique et aucune requête ne sont attendus.

**2.3 – Les mégadonnées des jeux, l'informatique en nuage et la souveraineté (2 points)**

Présentez les caractéristiques des mégadonnées, en les illustrant par les données des jeux de BRUMELOR, ainsi que les enjeux de l'informatique en nuage et de la souveraineté numérique. Comparez ensuite, à partir des annexes 2.3 et 2.5, les deux options d'hébergement au regard de trois critères et recommandez l'une d'elles, puis indiquez la réponse que vous proposez de faire à la demande de l'éditeur actionnaire. Aucune analyse juridique n'est attendue.

**2.4 – Le coût des serveurs du jeu multijoueur (2 points)**

Définissez le coût total de possession et distinguez les coûts directs, indirects et cachés. Complétez ensuite, à partir de l'annexe 2.4, la comparaison des deux options sur trois ans, en classant chaque coût dans l'une de ces trois catégories. Appréciez enfin le « retour sur investissement en huit mois » annoncé par l'équipe du directeur technique et indiquez l'option que vous recommandez. Les totaux s'obtiennent par additions ; aucun calcul actualisé n'est attendu.

---

## DOSSIER 3 – AUDITER, FIABILISER ET SÉCURISER LE SYSTÈME D'INFORMATION ET EN MESURER L'EMPREINTE (15 points)

### ANNEXE 3.1 – La chaîne de publication des mises à jour (procédure de 2026, entretien avec M. Loïc FERNAGUET, responsable des publications, incidents de 2028 et demande de la présidente, février 2029)

**A. La procédure écrite de 2026**

Depuis 2026, une procédure écrite encadre la publication des mises à jour des jeux (contenus nouveaux et correctifs) par les deux studios. En 2028, BRUMELOR a publié 26 mises à jour, tous jeux confondus : 4 mises à jour de contenu et 22 correctifs.

| N° | Étape | Acteur prévu | Outil |
|---|---|---|---|
| 1 | Validation du code : chaque modification est relue par un second développeur avant d'être acceptée | développeurs | dépôt du code |
| 2 | Compilation de la version candidate, pour les ordinateurs et pour chaque console | responsable des publications | ferme de calcul |
| 3 | Tests internes de la version candidate | testeurs salariés | tableau de suivi des défauts |
| 4 | Tests externalisés : campagne de l'ESN de tests, puis rapport des défauts | ESN de tests | espace d'échange de fichiers |
| 5 | Approbation : signature de la fiche de publication, si aucun défaut bloquant n'est ouvert | directeur technique | fiche de publication (tableur) |
| 6 | Envoi aux quatre boutiques numériques et magasins de consoles ; contrôle de conformité de la version par chaque fabricant de console (cinq à dix jours) | responsable des publications | portails des boutiques et des fabricants |
| 7 | Mise en ligne sur les serveurs du jeu multijoueur (*Thalvorn*), à la date d'activation fixée | responsable des publications | console d'administration du fournisseur d'informatique en nuage |

La procédure prévoit aussi le « retour à la version précédente en cas d'échec », sans en décrire les modalités.

**B. Ce que dit M. Loïc FERNAGUET, responsable des publications**

- « Pour les correctifs urgents, je compile, j'approuve et je publie moi-même : M. MERSANDIER m'a demandé de ne pas l'attendre quand des joueurs sont bloqués. Rien n'écrit ce qu'est un correctif urgent. En 2028, 15 des 22 correctifs sont passés ainsi, sans sa signature. »
- « Les tests externalisés durent deux semaines ; pour un correctif urgent, nous nous contentons des tests internes, parfois d'une demi-journée. »
- « J'ai les droits d'administration sur les portails des quatre boutiques et sur la console d'administration des serveurs du jeu ; deux développeurs les ont aussi, pour me remplacer pendant mes congés. »
- « La fiche de publication est un tableur : 9 des 26 publications de 2028 n'en ont pas. Je ne garde que la dernière version compilée de chaque jeu, faute de place sur la ferme de calcul. »
- « Nous ne savons pas toujours quelles modifications contient un correctif : la liste n'est tenue que pour les mises à jour de contenu. »

**C. Trois incidents de 2028**

| Date | Incident | Conséquences |
|---|---|---|
| Vendredi 22 septembre 2028, 21 h | correctif de *Thalvorn* compilé, approuvé et publié par M. FERNAGUET, sans tests externalisés | classement des parties classées remis à zéro pour 40 000 joueurs ; deux jours pour le rétablir ; environ 3 000 demandes d'assistance |
| Mardi 17 octobre 2028 | version de test de *Castelmire*, qui contient les commandes de triche réservées aux testeurs, envoyée par erreur sur le portail d'une boutique numérique à la place de la version candidate | version en ligne pendant six heures, téléchargée par environ 12 000 joueurs ; vidéos des commandes de triche publiées par des joueurs |
| Jeudi 7 décembre 2028 | correctif de *Castelmire – Les Marches d'hiver* qui provoque l'arrêt du jeu au lancement sur certains ordinateurs | retour à la version précédente impossible, celle-ci n'ayant pas été conservée ; quatre jours pour produire un nouveau correctif ; environ 1 500 avis négatifs sur les boutiques |

**D. La demande de Mme Lucie TARVENOT, présidente**

« À partir de 2030, chacun de nos jeux recevra une mise à jour de contenu toutes les six semaines : nous ne pouvons plus publier comme en 2028. Je vous demande de conduire un audit interne de la chaîne de publication des mises à jour, avec l'aide d'un cabinet spécialisé dans l'audit des systèmes d'information, et de présenter vos conclusions au comité de direction du lundi 4 juin 2029. Je veux savoir où sont les risques et quels contrôles nous devons mettre en place. »

Le cabinet propose d'apprécier chaque risque par sa probabilité (faible, moyenne ou forte) et par son impact (limité, important ou grave). Un risque est jugé **majeur** si sa probabilité est forte et son impact au moins important, ou si son impact est grave et sa probabilité au moins moyenne ; les autres risques sont jugés modérés.

Aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus ; le contrat de l'ESN de tests n'est pas à traiter dans ce dossier.

### ANNEXE 3.2 – Deux propositions d'ORMÉLIDE (faits rassemblés par la direction des opérations, note de la société et questions du comité de direction, février 2029)

ORMÉLIDE est une jeune entreprise de services fondés sur les registres distribués, rencontrée par M. Hugo MERSANDIER lors d'un salon professionnel.

**A. Les faits**

- En 2028, un jeu publié par un autre studio reprenait un thème musical très proche de celui de *Castelmire*. Pour dater sa création, BRUMELOR n'a pu présenter que la date du fichier dans le dépôt du code, qu'un administrateur peut modifier, et des courriels échangés avec le musicien indépendant qui l'avait composé.
- Environ 40 000 créations graphiques et musicales (croquis, modèles en trois dimensions, décors, morceaux de musique) sont déposées chaque année dans le dépôt du code et des ressources graphiques.
- En 2028, BRUMELOR a payé par virement international 25 traducteurs et testeurs indépendants établis hors de la zone euro : environ 1 200 virements, pour environ 900 k€. Les frais bancaires et de change supportés par BRUMELOR ont atteint environ 36 k€ ; chaque virement met trois à cinq jours ouvrés à arriver, et plusieurs indépendants se plaignent des frais que leur propre banque leur prélève.

**B. Extrait de la note d'ORMÉLIDE**

« **Proposition 1 – Horodater vos créations.** Chaque fois qu'une création est déposée dans votre dépôt, notre service calcule son empreinte numérique, une courte suite de caractères qui change si le fichier change d'un seul point, et l'inscrit sur une blockchain publique à preuve d'enjeu, avec le nom du fichier, le nom du projet et l'heure. Le fichier lui-même ne quitte jamais votre dépôt. Vous disposez ainsi d'une preuve infalsifiable de l'antériorité de vos créations, consultable par tous. Abonnement : 20 k€ par an.

**Proposition 2 – Payer vos indépendants en jetons.** Vous nous versez des euros ; nous les convertissons en jetons de monnaie électronique adossés à l'euro, émis par un établissement de monnaie électronique partenaire, et nous les transférons en quelques minutes dans le portefeuille numérique de chaque indépendant, qui les conserve ou les échange contre sa monnaie locale sur la plate-forme de son choix. Nos frais : 0,4 % des montants versés, soit des frais divisés par dix. Notre demande d'agrément comme prestataire de services sur crypto-actifs est en cours d'examen.

Nos services emploient le vocabulaire de la norme ISO 22739 : c'est la garantie de leur sérieux. »

**C. Les questions du comité de direction**

- M. Damien CHAVERLOT, directeur administratif et financier : « Une blockchain, n'est-ce pas une base de données partagée comme une autre ? Et nos indépendants y gagneront-ils vraiment ? »
- Mme Lucie TARVENOT : « Une preuve infalsifiable, c'est exactement ce qu'il nous faut pour les décors d'*Ombrelune*. »
- M. Hugo MERSANDIER : « Le registre est public : tout le monde pourra lire ce que nous y inscrivons. »

Aucun développement, aucune écriture, aucune fiscalité et aucune analyse juridique de la valeur probante d'un horodatage ou des droits sur les créations ne sont attendus.

### ANNEXE 3.3 – Des revenus aux tableaux de bord (note de M. Damien CHAVERLOT, directeur administratif et financier, février 2029)

**A. Les canaux de vente en 2028**

| Canal | Part des ventes | Relevé reçu chaque mois | Devises | Commissions et remboursements |
|---|---|---|---|---|
| Boutique numérique A (ordinateurs) | 40 % | fichier dans le format propre de la boutique | dollar américain | montants nets : commission et remboursements déjà déduits |
| Boutique numérique B (ordinateurs) | 18 % | relevé en PDF | euro | montants bruts ; commission sur une ligne à part ; remboursements portés sur le relevé du mois suivant |
| Magasin de consoles C | 20 % | export du portail du fabricant | six devises | montants bruts ; commission et remboursements dans un second fichier |
| Magasin de consoles D | 10 % | fichier dans le format propre du fabricant | trois devises | montants nets de commission ; remboursements mêlés aux ventes |
| Boutique en ligne du studio | 12 % | ventes enregistrées par la boutique ; paiements encaissés par un prestataire de paiement, qui reverse les fonds chaque semaine | euro | frais du prestataire déduits de ses versements |

Les boutiques et les magasins de consoles versent les revenus d'un mois 30 à 45 jours après sa fin. Les abonnements à *Thalvorn* sont vendus par les boutiques et les magasins de consoles : ils figurent dans leurs relevés, mêlés aux ventes de jeux et de contenus additionnels.

**B. Ce que je constate**

- Chaque mois, une comptable ressaisit les quatre relevés dans un tableur (plus de 3 000 lignes : un jeu, un pays, une devise et un type de vente par ligne), convertit les devises au taux du jour de la ressaisie, regroupe les lignes, puis saisit les totaux dans le progiciel de comptabilité et d'achats. Il lui faut trois jours par mois. Quatre personnes ont modifié ce tableur en 2028, sans aucune trace des modifications.
- À la clôture de 2028, les ventes enregistrées pour les quatre boutiques et magasins de consoles différaient de 420 k€ des versements reçus. Trois semaines de recherches en ont expliqué 260 k€ : un relevé du magasin de consoles D saisi deux fois, des remboursements du magasin C enregistrés comme des ventes, des devises converties à des taux différents d'un mois à l'autre. 160 k€ restent inexpliqués.
- La boutique en ligne affiche 6,24 M€ de ventes en 2028 ; le prestataire de paiement a versé 6,10 M€. Personne n'a jamais rapproché les commandes de la boutique des encaissements du prestataire : la différence de 140 k€ mêle sans doute ses frais, des remboursements et des paiements refusés.
- Le tableau des revenus présenté chaque mois au comité de direction est tiré du tableur, avant les corrections de la comptabilité : ses totaux ne sont jamais ceux du progiciel.

**C. Combien de joueurs actifs ?**

| Document | Joueurs actifs par mois (moyenne de 2028) | Mode de calcul |
|---|---|---|
| Tableau de bord du marketing | 2,4 millions | comptes connectés au moins une fois dans le mois, au site, à la boutique ou à un jeu, y compris les comptes créés par les testeurs et les développeurs |
| Rapport de la production | 1,3 million | comptes ayant joué au moins une heure dans le mois |
| Rapport annuel aux associés | 1,8 million | comptes ayant lancé au moins un jeu dans le mois, calculés par l'analyste des données dans un tableur, à partir des événements envoyés par les jeux |

« Les associés et l'éditeur actionnaire nous demandent pourquoi le chiffre change d'un document à l'autre. Aucun document n'en donne la définition. »

Aucune règle comptable, aucune écriture, aucun audit légal et aucune analyse d'écarts ne sont attendus ; aucun calcul n'est à faire au-delà de la lecture des montants.

### ANNEXE 3.4 – La fuite d'une version de travail d'*Ombrelune* (chronologie et état des accès établis par M. Hugo MERSANDIER, février 2029)

**A. Chronologie de l'incident**

- **Jeudi 28 décembre 2028, 3 h du matin** : une version de travail jouable d'*Ombrelune* (environ deux heures de jeu) est téléchargée depuis le dépôt du code, avec le compte d'un musicien indépendant dont la mission s'est terminée en septembre 2028. Personne ne le remarque.
- **Samedi 13 janvier 2029** : la version est diffusée sur un forum de joueurs et téléchargée environ 200 000 fois en deux jours ; un écho dans la presse spécialisée affirme que le jeu « ne sera jamais prêt pour 2030 ».
- **Lundi 15 janvier 2029** : l'équipe retrouve le compte en cause et le désactive. Le musicien affirme n'avoir rien téléchargé ; il utilisait le même mot de passe sur d'autres sites. Les journaux de connexion du dépôt, conservés trente jours, ne permettent pas de savoir ce qui a été téléchargé avec ce compte avant le 16 décembre 2028.

**B. L'état des accès en janvier 2029**

| Ressource | Comptes | Constats |
|---|---|---|
| Dépôt du code et des ressources graphiques | 250 comptes de salariés ; 85 comptes d'indépendants et de salariés de prestataires (ESN de tests, studio de capture de mouvements) | 30 des 85 comptes externes appartiennent à des personnes sans mission en cours ; 52 comptes externes ont le profil « écriture », qui donne accès à tout le dépôt, *Ombrelune* compris ; 12 comptes d'administration, dont 3 appartiennent à des salariés partis |
| Consoles de développement | 40 consoles prêtées par les fabricants | trois comptes partagés sur les portails des fabricants de consoles, utilisés par une cinquantaine de personnes ; mots de passe notés dans le wiki technique |
| Messagerie et gestion des tâches | 380 comptes | 9 des 21 salariés partis en 2028 ont encore un compte actif ; les départs sont signalés à l'équipe de M. MERSANDIER par courriel, quand on y pense |
| Accès à distance | tous les comptes | les indépendants se connectent depuis leurs propres ordinateurs, de n'importe où, avec un identifiant et un mot de passe ; aucune authentification forte n'est demandée, pour aucun compte |

Les droits sur le dépôt sont accordés selon trois profils (lecture, écriture, administration), à la demande d'un chef de projet ; aucune règle n'est écrite et les droits ne sont jamais revus. BRUMELOR n'a ni responsable de la sécurité, ni politique de sécurité écrite.

**C. La continuité de la production et des jeux**

- Le dépôt du code et des ressources graphiques (environ 120 To) est sauvegardé chaque nuit chez le fournisseur d'informatique en nuage qui loue les serveurs du jeu, dans le même centre de données. Aucune restauration n'a jamais été essayée ; M. MERSANDIER estime qu'une restauration complète prendrait « plusieurs jours ». Sans le dépôt, les 180 personnes qui produisent *Ombrelune* ne peuvent plus travailler.
- **Mardi 21 novembre 2028**, mise à jour de contenu de *Thalvorn* : la base des parties classées n'a pas redémarré après la mise à jour ; l'équipe l'a reconstruite à partir de la sauvegarde de la nuit précédente. Les serveurs du jeu sont restés indisponibles 14 heures, les résultats des parties classées jouées pendant les neuf heures qui ont précédé la mise à jour ont été perdus, et environ 2 500 demandes d'assistance ont suivi.
- Les abonnés de *Thalvorn* paient chaque mois l'accès au jeu en ligne. Aucune durée maximale d'interruption ni aucune perte de données admissible n'ont été fixées ; il n'existe aucun plan de continuité ni de reprise.

Aucune qualification pénale de la fuite, aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucun produit du marché ne sont attendus ; le choix de l'hébergeur n'est pas à traiter dans ce dossier.

### ANNEXE 3.5 – L'empreinte environnementale du studio (premier bilan de Mme Nadia ROUSSEMIN, office manager, données rassemblées par la direction des opérations et demande de la présidente, février 2029)

**A. Le premier bilan**

« En 2028, nos bureaux de Velmondière ont consommé 900 MWh d'électricité et 400 MWh de gaz pour le chauffage, d'après nos factures. Selon le calculateur gratuit de notre fournisseur d'énergie, cela représente environ 100 tonnes équivalent CO2, soit à peine un tiers de tonne par salarié. Notre studio est sobre. »

**B. Les données disponibles**

| Élément | Données de 2028 |
|---|---|
| Postes de création | 300 ordinateurs puissants (cartes graphiques haut de gamme), chacun avec deux écrans, renouvelés tous les trois ans « pour suivre le moteur de jeu » ; 100 ordinateurs retirés en 2028, donnés ou stockés sans suivi ; 40 consoles de développement |
| Second studio | 70 salariés dans des bureaux loués ; aucune donnée collectée |
| Ferme de calcul | 120 serveurs dans une salle du sous-sol des bureaux de Velmondière, sur le même compteur ; elle reconstruit chaque nuit les jeux pour toutes les plateformes et fonctionne jour et nuit |
| Serveurs du jeu et stockage des données | loués chez le fournisseur d'informatique en nuage, dans trois régions du monde ; le fournisseur propose dans sa console d'administration un calculateur des émissions de ses services, que personne n'a consulté |
| Téléchargements | environ 15 000 To téléchargés par les joueurs (jeux, extension, mises à jour) ; une mise à jour oblige à retélécharger des fichiers entiers, même pour une petite modification |
| Usage chez les joueurs | 1,8 million de joueurs actifs par mois ; temps de jeu moyen d'environ 20 heures par mois ; jeux conçus pour des ordinateurs et des consoles récents |

**C. Les outils envisagés**

- le calculateur d'émissions du fournisseur d'informatique en nuage, pour les serveurs du jeu et le stockage des données ;
- l'analyse du cycle de vie d'un poste de création, proposée par un bureau d'études ;
- le RGESN, pour la conception des jeux, des mises à jour et du site ;
- la méthode Bilan Carbone ou le GHG Protocol, pour un bilan d'ensemble.

**D. La demande de Mme Lucie TARVENOT**

« "Cap 2032" nous engage à réduire notre empreinte environnementale. Avant de fixer un objectif, je veux une mesure sérieuse de l'empreinte de notre système d'information et deux indicateurs suivis chaque année par le comité de direction. »

Aucun calcul d'émissions, aucun facteur d'émission et aucun chiffre d'étude nationale ne sont attendus ; aucun assujettissement à un cadre de durabilité n'est à déterminer ; le coût et l'hébergement des serveurs du jeu ne sont pas à traiter dans ce dossier.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Gouvernance du SI | COBIT 2019 (ISACA), en vigueur | référentiel de gouvernance et de management de l'information et des technologies, organisé en 40 objectifs répartis en cinq domaines ; utilisable comme grille d'audit ; ce n'est ni une norme ni un logiciel |
| Contrôle interne | COSO, *Internal Control — Integrated Framework* (2013), en vigueur | cadre de contrôle interne en cinq composantes (environnement de contrôle, évaluation des risques, activités de contrôle, information et communication, pilotage) et dix-sept principes ; les activités de contrôle comprennent des contrôles généraux sur la technologie |
| Vocabulaire des registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme de terminologie (bloc, nœud, consensus, jeton, contrat intelligent…) ; elle ne fixe aucune exigence et ne donne lieu à aucune certification |
| Crypto-actifs | règlement (UE) 2023/1114 du 31 mai 2023 sur les marchés de crypto-actifs (MiCA), applicable depuis le 30/12/2024 et, pour ses dispositions sur les jetons de monnaie électronique, depuis le 30/06/2024 | il encadre l'offre au public de crypto-actifs, l'émission des jetons dits stables et l'agrément des prestataires de services sur crypto-actifs (conservation, échange…) ; un jeton de monnaie électronique vise à garder une valeur stable en se référant à une seule monnaie officielle et ne peut être émis que par un établissement de crédit ou un établissement de monnaie électronique |
| Services de confiance | règlement (UE) 2024/1183 du 11 avril 2024 modifiant le règlement (UE) n° 910/2014 (eIDAS 2), en vigueur | cadre européen de l'identité numérique et des services de confiance, dont la signature électronique, l'horodatage électronique et les registres électroniques ; aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences*, en vigueur | norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, dont le contrôle des accès et la gestion des identités ; son application est volontaire |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences*, en vigueur | norme d'exigences d'un système de management de la continuité d'activité : analyse des impacts sur l'activité, stratégies de continuité, plans, exercices et amélioration ; son application est volontaire |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), Arcep, Arcom et ADEME, en vigueur depuis le 17/05/2024 | critères d'écoconception des services numériques, regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…), dont la compatibilité des services avec des équipements anciens |
| Mesure des émissions | GHG Protocol, *Corporate Accounting and Reporting Standard* (WRI et WBCSD) ; méthode Bilan Carbone | cadres de comptabilité des émissions de gaz à effet de serre en trois périmètres : émissions directes (scope 1), émissions liées à l'énergie achetée (scope 2), autres émissions indirectes, dont la fabrication des équipements achetés, les services achetés et l'utilisation des produits vendus (scope 3) |
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des joueurs (pseudonyme, adresse électronique, pays, achats, données de jeu rattachées au compte), des salariés et des indépendants (identité, accès, coordonnées de paiement) sont des données personnelles : collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; aucune analyse juridique n'est attendue |

### Travail à faire

La publication des mises à jour a provoqué trois incidents en 2028 ; une jeune entreprise propose d'horodater les créations du studio sur un registre distribué et de payer les indépendants en jetons ; les revenus des boutiques et le nombre de joueurs actifs changent d'un document à l'autre ; une version de travail d'*Ombrelune* a fuité, et ni le dépôt du code ni les serveurs du jeu ne sont couverts par un plan de continuité ; enfin, le premier bilan de l'empreinte du studio se limite aux bureaux de Velmondière. Mme TARVENOT vous demande d'auditer, de fiabiliser et de sécuriser le système d'information et d'en mesurer l'empreinte. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – L'audit de la chaîne de publication des mises à jour (2 points)**

Présentez les étapes d'une méthodologie d'audit du système d'information, de la cartographie des processus à l'évaluation des risques et des contrôles internes. Appliquez-la ensuite, à partir des annexes 3.1 et 3.6, à la chaîne de publication des mises à jour : établissez une cartographie sommaire du processus, évaluez trois risques selon l'échelle proposée par le cabinet, puis proposez trois contrôles internes, dont un contrôle de séparation des tâches. Aucun constat n'est à rédiger ; aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

**3.2 – L'horodatage des créations et le paiement en jetons (1,5 point)**

Évaluez, à partir des annexes 3.2 et 3.6, les deux propositions d'ORMÉLIDE, en présentant pour chacune une opportunité et deux risques. Situez-les ensuite au regard du règlement MiCA, du règlement eIDAS 2 et de la norme ISO 22739, puis formulez votre recommandation. Aucun développement, aucune fiscalité et aucune analyse juridique de la valeur probante ne sont attendus.

**3.3 – La fiabilité des revenus et des indicateurs (4 points)**

Présentez les enjeux de la fiabilité d'un système d'information comptable et décisionnel (exhaustivité, exactitude, traçabilité, rapprochements, définitions communes). Relevez ensuite, à partir de l'annexe 3.3, quatre failles de la chaîne qui va des relevés des boutiques et des encaissements jusqu'au progiciel de comptabilité et aux tableaux de bord, puis proposez quatre mesures de fiabilisation, chacune rattachée à une faille. Proposez enfin un indicateur de suivi de la fiabilité de cette chaîne, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune règle comptable, aucune écriture et aucun audit légal ne sont attendus.

**3.4 – Les accès et la continuité de la production et des jeux (4 points)**

Présentez la gestion des identités et des accès, puis distinguez le plan de continuité d'activité du plan de reprise d'activité. Proposez ensuite, à partir des annexes 3.4 et 3.6, un dispositif de gestion des accès des salariés, des indépendants et des prestataires (cycle de vie des comptes, moindre privilège, revues, authentification forte, fin des comptes partagés), puis les principes d'un plan de continuité et de reprise pour le dépôt du code et pour les serveurs du jeu (durée maximale d'interruption admissible, perte de données maximale admissible, sauvegardes, exercices). Proposez enfin un indicateur de suivi, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune qualification pénale, aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – La mesure de l'empreinte environnementale du système d'information (3,5 points)**

Présentez les outils et les indicateurs de mesure de l'impact environnemental d'un système d'information (périmètres, analyse du cycle de vie, calculateurs, référentiels). Critiquez ensuite, à partir de l'annexe 3.5, le premier bilan de Mme ROUSSEMIN en relevant trois limites, puis proposez une démarche de mesure couvrant quatre postes (postes de création, ferme de calcul, serveurs du jeu, téléchargements et usage chez les joueurs), en précisant l'apport et la limite des outils envisagés. Proposez enfin deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'émissions n'est attendu.
