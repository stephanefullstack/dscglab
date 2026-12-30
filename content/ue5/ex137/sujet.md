# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 137

**DOSSIER 2 – OUVRIR, ANALYSER ET HÉBERGER LES DONNÉES DES JEUX (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
