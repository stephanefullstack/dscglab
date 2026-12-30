# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 138

**DOSSIER 3 – AUDITER, FIABILISER ET SÉCURISER LE SYSTÈME D'INFORMATION ET EN MESURER L'EMPREINTE (15 points)**

Durée conseillée : 1 h 08 (15 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
