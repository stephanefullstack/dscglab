# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 133

**DOSSIER 1 – PLANIFIER, GOUVERNER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 45, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en février 2029. Le groupe VARENGEOL exploite trente-quatre campings et villages de vacances, vingt-deux sur le littoral et douze dans l'arrière-pays, qui proposent des emplacements nus et des hébergements locatifs (mobil-homes, chalets, tentes équipées), avec des piscines, des bars, des restaurants, des épiceries et des animations. Sa société de tête, VARENGEOL et Cie, est une société en commandite par actions non cotée fondée en 1971, dont le siège est à Tamarelle, une ville moyenne du sud-est de la France ; l'associé commandité est une société de la branche fondatrice de la famille, et les actions sont détenues par soixante et un membres de trois branches familiales. Le groupe gère 11 600 emplacements, dont 6 100 hébergements locatifs, et a vendu 310 000 séjours au cours de l'exercice clos le 30 septembre 2028 ; 58 % de ces séjours ont été vendus en direct (site, application, centre d'appels, accueil des domaines) et 42 % par des plateformes de réservation et des voyagistes. Son chiffre d'affaires a atteint 168 M€, dont 131 M€ pour l'hébergement et 37 M€ pour les services (restauration, épiceries, animations, locations de vélos). Il emploie 640 salariés permanents et jusqu'à 2 400 saisonniers en juillet et en août ; les domaines sont ouverts d'avril à octobre. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Horizon 2033 », arrêté par la gérance et présenté au conseil de surveillance en 2028, fixe quatre objectifs : porter la part des ventes directes à 70 % ; allonger la saison des domaines de mars à novembre ; moderniser et fiabiliser le système d'information ; réduire les consommations d'eau et d'énergie et rendre les séjours accessibles aux personnes en situation de handicap. Le système d'information du groupe comprend un logiciel de gestion des réservations et des séjours utilisé en ligne par tous les domaines, un gestionnaire de canaux qui le relie aux plateformes de réservation, un site de réservation et une application des clients développés par une entreprise de services du numérique, un progiciel de gestion intégré (comptabilité, achats), des caisses dans les bars, les restaurants et les épiceries, ainsi que des équipements techniques connectés dans les domaines : barrières d'entrée à lecture des plaques d'immatriculation, bornes électriques des emplacements, gestion technique des piscines et compteurs d'eau et d'énergie. Le service des systèmes d'information du siège compte seize personnes ; dans chaque domaine, un assistant de direction sert de référent informatique. Les dépenses du système d'information se sont élevées à environ 4,6 M€ au cours du dernier exercice.

Vous êtes le chargé (la chargée) de mission auprès du gérant, M. Thibault VARENGEOL, recruté(e) en octobre 2028 après plusieurs années de conseil en organisation. Le directeur des systèmes d'information, M. Damien VELMONTAIS, est rattaché au gérant ; le conseil de surveillance est présidé par Mme Françoise OSPRADEL. Le gérant vous confie trois travaux : planifier, gouverner et faire évoluer le système d'information (dossier 1) ; fiabiliser, analyser et gouverner les données et piloter le support (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe VARENGEOL et chiffres clés

Le groupe VARENGEOL exploite des campings et des villages de vacances, appelés « domaines ». Sa société de tête, VARENGEOL et Cie, fondée en 1971 avec un premier camping, est une société en commandite par actions non cotée ; son siège est à Tamarelle, une ville moyenne du sud-est de la France. L'associé commandité est une société de la branche fondatrice de la famille ; les actions sont détenues par soixante et un membres de trois branches familiales. M. Thibault VARENGEOL est le gérant du groupe ; Mme Françoise OSPRADEL préside le conseil de surveillance ; M. Damien VELMONTAIS, directeur des systèmes d'information (DSI), est rattaché au gérant. L'exercice va du 1er octobre au 30 septembre : l'exercice clos le 30 septembre 2028 est le dernier exercice clos.

**Les activités**

- Hébergement : emplacements nus (tentes, caravanes, camping-cars) et hébergements locatifs (mobil-homes, chalets, tentes équipées).
- Services : piscines, bars, restaurants, épiceries, animations, locations de vélos.
- Vente des séjours en direct (site de réservation, application des clients, centre d'appels, accueil des domaines) et par des plateformes de réservation et des voyagistes.

**Le groupe VARENGEOL en quelques chiffres (exercice clos le 30 septembre 2028)**

| Donnée | Valeur |
|---|---|
| Domaines | 34, dont 22 sur le littoral et 12 dans l'arrière-pays |
| Période d'ouverture des domaines | d'avril à octobre |
| Emplacements | 11 600, dont 6 100 hébergements locatifs |
| Séjours vendus | 310 000 |
| Répartition des ventes de séjours | 58 % en direct ; 42 % par des plateformes de réservation et des voyagistes |
| Chiffre d'affaires | 168 M€, dont 131 M€ pour l'hébergement et 37 M€ pour les services |
| Salariés permanents | 640 |
| Saisonniers | jusqu'à 2 400 en juillet et en août |
| Service des systèmes d'information du siège | 16 personnes |
| Dépenses du système d'information | environ 4,6 M€ |

**Le système d'information en quelques lignes**

- un logiciel de gestion des réservations et des séjours, fourni par un éditeur et utilisé en ligne par tous les domaines ;
- un gestionnaire de canaux, qui relie ce logiciel aux plateformes de réservation ;
- un site de réservation et une application des clients, développés par une entreprise de services du numérique (ESN) ;
- un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ;
- des caisses dans les bars, les restaurants et les épiceries ;
- des équipements techniques connectés dans les domaines : barrières d'entrée à lecture des plaques d'immatriculation, bornes électriques des emplacements, gestion technique des piscines, compteurs d'eau et d'énergie.

Dans chaque domaine, un assistant de direction sert de référent informatique.

**Le plan « Horizon 2033 » (2028)**

1. Porter la part des ventes directes à 70 %.
2. Allonger la saison des domaines de mars à novembre.
3. Moderniser et fiabiliser le système d'information.
4. Réduire les consommations d'eau et d'énergie et rendre les séjours accessibles aux personnes en situation de handicap.

### ANNEXE 1.2 – Le « schéma directeur 2029-2033 » de la DSI (extrait du document remis au gérant en décembre 2028) et constats du diagnostic

**A. Extrait du document de la DSI**

Le document compte quatre pages : une page de titre, le tableau ci-dessous, une page sur les effectifs du service et une page de remerciements.

| N° | Projet | Début | Fin | Chef de projet |
|---|---|---|---|---|
| 1 | Nouvelle messagerie du siège | janvier 2029 | juin 2029 | Bastien (DSI) |
| 2 | Renouvellement des postes de travail du siège | janvier 2029 | décembre 2029 | Bastien (DSI) |
| 3 | Remplacement des caisses, seconde phase | octobre 2028 | avril 2029 | Corinne (comptabilité) |
| 4 | Montée de version du progiciel de gestion intégré | mars 2029 | décembre 2029 | Hélène (DSI) |
| 5 | Mise à jour du gestionnaire de canaux | avril 2029 | septembre 2029 | Mathis (DSI) |
| 6 | Refonte de l'application des clients | mars 2029 | juin 2030 | Mathis (DSI) |
| 7 | Wi-Fi des clients dans les domaines | avril 2029 | décembre 2031 | Karim (DSI) |
| 8 | Remplacement des serveurs locaux des domaines | janvier 2030 | décembre 2030 | Karim (DSI) |
| 9 | Refonte du site de réservation | septembre 2030 | juin 2031 | Mathis (DSI) |
| 10 | Nouveau standard téléphonique du centre d'appels | octobre 2030 | mars 2031 | Bastien (DSI) |
| 11 | Supervision des bornes électriques | janvier 2031 | décembre 2031 | Karim (DSI) |
| 12 | Télérelève des compteurs d'eau | octobre 2031 | septembre 2032 | Karim (DSI) |
| 13 | Écrans d'affichage des animations | janvier 2032 | juin 2032 | Hélène (DSI) |
| 14 | Archivage des sauvegardes | octobre 2032 | mars 2033 | Hélène (DSI) |

Le document ne contient ni état des lieux, ni description du système d'information visé en 2033, ni référence au plan « Horizon 2033 », ni ordre de priorité, ni indicateur.

**B. Constats rassemblés par le chargé (la chargée) de mission (janvier 2029)**

- **Ventes directes** : la part des ventes directes est de 58 % ; 70 % des visites du site de réservation viennent d'un téléphone mobile, mais seulement 25 % des réservations du site y sont faites ; sur un téléphone, une page du site met environ 8 secondes à s'afficher. Environ 30 000 séjours vendus chaque année par des voyagistes sont ressaisis à la main dans le logiciel de réservation ; 600 réservations en double (deux clients pour un même hébergement) ont été constatées pendant la saison 2028.
- **Allongement de la saison** : les barrières, les bornes électriques et la gestion technique des piscines n'ont pas été conçues pour fonctionner par temps froid ; la DSI ne sait pas lesquelles peuvent l'être. Les contrats de support de l'éditeur du logiciel de réservation et du prestataire de maintenance des barrières ne couvrent que la période d'avril à octobre. Le Wi-Fi des clients est coupé hors saison.
- **Fiabilité** : 120 incidents des caisses ont été déclarés en juillet et en août 2028 (annexe 1.6) ; le logiciel de réservation a été inaccessible deux samedis d'arrivée en juillet 2028.
- **Eau et énergie** : seuls 9 domaines sur 34 ont des compteurs d'eau connectés, dont personne ne centralise les relevés ; dans les autres, les compteurs sont relevés à la main une fois par an. Le groupe ne connaît pas les consommations d'eau de chaque domaine avant la facture annuelle.
- **Accessibilité** : ni le site ni l'application n'ont été évalués au regard de leur accessibilité aux personnes en situation de handicap.

Aucun chiffrage des projets, aucun calcul de rentabilité et aucune analyse stratégique générale du secteur ne sont attendus.

### ANNEXE 1.3 – « Qui décide des projets ? » (demandes de projets pour 2029 et témoignages recueillis en janvier 2029)

**A. Les demandes de projets pour 2029, en jours de travail de la DSI**

| Demande | Direction qui la porte | Jours de travail de la DSI |
|---|---|---|
| Refonte de l'application des clients | direction commerciale | 900 |
| Wi-Fi des clients dans les domaines | directeurs de domaine | 700 |
| Remplacement des caisses, seconde phase | direction de l'exploitation | 500 |
| Fiabilité du logiciel de réservation avant l'été | direction de l'exploitation | 400 |
| Montée de version du progiciel de gestion intégré | direction administrative et financière | 400 |
| Mise à jour du gestionnaire de canaux | direction commerciale | 200 |
| Renouvellement des postes de travail du siège | DSI | 200 |
| Nouvelle messagerie du siège | DSI | 200 |
| **Total des demandes** | | **3 500** |
| **Capacité de la DSI consacrée aux projets en 2029** | | **2 500** |

Les jours indiqués comprennent ceux que la DSI commande à ses prestataires. Les demandes dépassent d'environ 40 % la capacité de la DSI consacrée aux projets.

**B. Témoignages**

- **Mme Aurélie DESCARVILLE, directrice commerciale** : « La refonte de l'application et le programme de fidélité sont les seuls projets qui font progresser les ventes directes. Comme la DSI n'a jamais le temps, j'ai confié le programme de fidélité à une agence de communication : il sera lancé en mai 2029. L'agence a seulement besoin d'un fichier des clients et de leurs achats chaque nuit. »
- **M. Gilles ORNASSIER, directeur de l'exploitation** : « Avant l'été, je veux des caisses qui fonctionnent et un logiciel de réservation qui ne tombe pas un samedi d'arrivée. Tant que ces deux points ne sont pas réglés, le reste peut attendre. »
- **Un directeur de domaine du littoral, au nom de plusieurs collègues** : « Les clients parlent du Wi-Fi dans leurs avis. Nous le demandons depuis trois ans ; chaque année, on nous répond que c'est prévu. »
- **M. Damien VELMONTAIS, directeur des systèmes d'information** : « Chaque directeur vient voir le gérant, qui dit oui à chacun. Je ne peux pas tout faire en même temps. J'ai appris l'existence du programme de fidélité quand l'agence m'a demandé un accès à la base des clients. »
- **M. Thibault VARENGEOL, gérant** : « Je tranche au cas par cas, et je donne souvent raison au dernier qui est venu me voir. Je voudrais que les choix soient faits ensemble, une fois par an, et que chacun les connaisse. »

**C. Constats**

- Aucune instance ne réunit le gérant, les directions et la DSI pour décider des projets du système d'information ; le système d'information n'a jamais été inscrit à l'ordre du jour du comité de direction mensuel.
- Les projets n'ont pas de sponsor désigné ; aucun comité de pilotage ne se réunit pour les projets en cours.
- Le programme de fidélité a été commandé par la direction commerciale sur son propre budget, sans avis de la DSI ; il utilisera les données personnelles des clients (identité, coordonnées, séjours, achats).

Aucun calcul de rentabilité n'est attendu et la gestion des compétences n'est pas à traiter.

### ANNEXE 1.4 – Le parcours du client, de la réservation au départ (description de l'existant par Mme Nathalie BRUSCAMBEL, responsable de la relation client, janvier 2029)

1. **La réservation.** Le client réserve sur le site ou sur l'application, développés par l'ESN TORVANEL Numérique : la réservation est enregistrée aussitôt dans le logiciel de réservation, et le client peut y indiquer la plaque d'immatriculation de son véhicule. Au centre d'appels du siège, les conseillers saisissent les réservations directement dans le logiciel. Les réservations des plateformes arrivent dans le logiciel par le gestionnaire de canaux, qui envoie en retour aux plateformes les hébergements encore libres ; cette mise à jour n'a lieu qu'une fois par heure. Les voyagistes envoient chaque semaine un tableur de leurs réservations, que deux assistantes du siège ressaisissent dans le logiciel (environ 30 000 séjours par an).
2. **Avant l'arrivée.** Chaque matin, l'accueil de chaque domaine exporte dans un tableur la liste des arrivées du jour, puis ressaisit à la main les plaques d'immatriculation connues dans le système des barrières.
3. **L'arrivée.** La barrière lit la plaque du véhicule et s'ouvre si la plaque a été saisie ; sinon, le client attend que l'accueil ouvre la barrière. À l'accueil, l'agent attribue l'hébergement ou l'emplacement dans le logiciel de réservation, remet les clés et fait signer un état des lieux sur papier.
4. **Le séjour.** Les caisses des bars, des restaurants et des épiceries ne sont pas reliées au logiciel de réservation : le client paie chaque achat sur place et ne peut pas le reporter sur la note de son séjour ; chaque soir, les ventes des caisses sont envoyées par fichier au progiciel de gestion intégré. Les inscriptions aux animations se font sur papier à l'accueil. Les bornes électriques des emplacements sont mises en service par l'accueil dans le système des bornes, à partir de la liste des arrivées. Le Wi-Fi des clients ne couvre que l'accueil et le bar ; son code est remis à l'accueil.
5. **Le départ.** L'état des lieux de sortie se fait sur papier ; la facture est éditée par le logiciel de réservation, sans les achats faits aux caisses. Le lendemain du départ, le logiciel envoie un questionnaire de satisfaction au client ; les avis déposés sur les plateformes restent sur les plateformes.

**Les installations techniques en quelques lignes.** Le logiciel de réservation est hébergé par son éditeur et utilisé en ligne ; le site et l'application sont hébergés par l'ESN. Chaque domaine dispose d'un serveur local qui fait fonctionner les barrières, les bornes électriques et la gestion technique des piscines ; les caisses sont reliées à un serveur de l'éditeur des caisses, par internet. Chaque domaine n'a qu'une liaison internet : par fibre optique dans 22 domaines, par une liaison radio de faible débit dans 12 domaines de l'arrière-pays.

Aucune solution du marché n'est à proposer et aucun détail technique des échanges n'est attendu.

### ANNEXE 1.5 – La relation avec l'ESN TORVANEL Numérique (note de M. Damien VELMONTAIS au gérant et extrait des conditions de la relation, janvier 2029)

**A. Note du directeur des systèmes d'information**

« TORVANEL Numérique, ESN régionale d'environ 80 salariés, développe et fait évoluer notre site de réservation depuis 2021, puis notre application des clients depuis 2023. Elle travaille en régie : nous lui commandons chaque année des jours de travail (450 jours facturés en 2028), et ses développeurs réalisent les demandes que la direction commerciale leur transmet au fil de l'eau.

- Deux développeurs de TORVANEL Numérique connaissent seuls le code du site et de l'application ; l'un d'eux a annoncé qu'il quitterait l'ESN à l'été 2029.
- Il n'existe aucune documentation du site ni de l'application.
- Le code est conservé sur les serveurs de l'ESN ; nous n'en avons aucune copie.
- Nous n'avons aucun environnement de test : l'ESN met elle-même en production les nouvelles versions, souvent le vendredi soir, sans que personne chez nous ne les ait validées. Un samedi d'août 2028, une mise en production a bloqué le paiement sur l'application pendant 6 heures.
- TORVANEL Numérique propose de réaliser la refonte de l'application des clients au forfait, pour une livraison en mai 2030, à partir d'une expression des besoins de deux pages rédigée par la direction commerciale. »

**B. Extrait des conditions de la relation (bon de commande annuel 2029, en préparation)**

| Rubrique | Contenu |
|---|---|
| Objet | « mise à disposition de développeurs pour le site de réservation et l'application des clients de VARENGEOL » |
| Volume | 450 jours, facturés au temps passé |
| Direction des travaux | « selon les demandes transmises par VARENGEOL » |
| Code et documentation | rien n'est prévu |
| Données des clients | rien n'est prévu |
| Mises en production | rien n'est prévu |

Aucune analyse juridique au-delà du principe n'est attendue, aucune procédure de choix d'un prestataire n'est à organiser et aucun calcul n'est attendu.

### ANNEXE 1.6 – Le projet de remplacement des caisses (journal du projet tenu par la DSI et échelle d'évaluation des risques)

**A. Journal du projet**

| Date | Événement |
|---|---|
| septembre 2027 | Lancement par M. Gilles ORNASSIER, directeur de l'exploitation, sponsor : remplacer les caisses des bars, des restaurants et des épiceries « avant la saison 2028 ». La note de cadrage tient sur une page et ne fixe aucun objectif mesurable. |
| octobre 2027 | Mme Corinne VASSERAUD, comptable au siège, est nommée cheffe de projet ; elle y consacre la moitié de son temps et conserve son poste. Elle n'a jamais conduit de projet. |
| novembre 2027 | Recueil des besoins auprès de deux grands domaines du littoral, sur 34 ; ni les domaines de l'arrière-pays ni les responsables de bar et d'épicerie ne sont consultés. |
| décembre 2027 | Choix d'une solution de caisse d'un éditeur : les caisses fonctionnent uniquement en ligne, reliées au serveur de l'éditeur ; seule une liaison avec le progiciel de gestion intégré est prévue. |
| janvier à mars 2028 | Paramétrage par l'éditeur, avec six semaines de retard ; le comité de pilotage ne se réunit plus après janvier. |
| mars 2028 | Pour tenir la date, la recette, prévue sur 10 jours, est réduite à 2 jours ; elle se déroule au siège, sur la liaison par fibre optique du siège. La formation des saisonniers est fixée à la veille de l'ouverture. |
| avril 2028 | Mise en service des 170 nouvelles caisses dans les 34 domaines le même jour ; les anciennes caisses sont reprises par leur fournisseur le même jour. |
| juillet 2028 | Dans les domaines reliés par liaison radio, les caisses se bloquent à chaque coupure du réseau (40 coupures dans le mois) : les ventes sont notées sur papier, puis ressaisies. Écarts de caisse dans 15 domaines, dus à des ventes enregistrées deux fois après le retour du réseau. |
| septembre 2028 | Bilan : 120 incidents en juillet et en août ; 6 anomalies, dont les ventes enregistrées deux fois, ne sont toujours pas corrigées. |
| avril 2029 (prévu) | Seconde phase : relier les caisses au logiciel de réservation pour que le client puisse reporter ses achats sur la note de son séjour ; la caisse affichera le nom du client et son numéro d'hébergement. L'éditeur des caisses développera pour cela une liaison propre à VARENGEOL. |

Informations complémentaires sur la seconde phase :
- le contrat de maintenance de l'éditeur des caisses ne couvre que les anomalies bloquantes, et seulement d'avril à octobre ;
- l'éditeur du logiciel de réservation a annoncé une nouvelle version de son logiciel pour 2030 ;
- l'éditeur des caisses promet un fonctionnement hors connexion dans une prochaine version, sans date ;
- dans chaque domaine, tous les saisonniers d'une même caisse utilisent le même identifiant et le même mot de passe.

**B. Échelle d'évaluation des risques de la DSI**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | improbable | mineur : gêne limitée, sans effet sur les clients |
| 2 | possible | modéré : service dégradé dans quelques domaines |
| 3 | probable | important : ventes perdues ou clients gênés dans de nombreux domaines |
| 4 | quasi certaine | critique : activité arrêtée en pleine saison dans de nombreux domaines, ou données des clients exposées |

Criticité d'un risque (lecture de la matrice, sans calcul) :

| Impact \ Probabilité | 1 – improbable | 2 – possible | 3 – probable | 4 – quasi certaine |
|---|---|---|---|---|
| 4 – critique | moyenne | élevée | critique | critique |
| 3 – important | faible | moyenne | élevée | critique |
| 2 – modéré | faible | moyenne | moyenne | élevée |
| 1 – mineur | faible | faible | faible | moyenne |

Aucun chiffrage du projet n'est attendu, aucune règle comptable n'est à exposer et aucun test technique de sécurité n'est à décrire.

### ANNEXE 1.7 – Le guide numérique d'ouverture et de fermeture des domaines (constats de M. Yannick POURCHERAN, responsable du service technique, et témoignages, janvier 2029)

**A. Constats**

| Donnée | Valeur |
|---|---|
| Guide créé en 2027 par le service technique | 60 fiches : mise en eau des piscines, hivernage des équipements, réglage des bornes électriques, contrôles avant l'ouverture |
| Accès au guide | sur l'intranet du groupe, depuis l'ordinateur du bureau d'accueil, avec un identifiant personnel |
| Directeurs de domaine ayant ouvert le guide au moins une fois en 2028 | 7 sur 34 |
| Directeurs de domaine en poste depuis plus de quinze ans | 18 sur 34 |
| Techniciens expérimentés du service technique partant à la retraite en 2029 | 2, qui interviennent chacun dans une vingtaine de domaines |
| Incidents à l'ouverture d'avril 2028 | piscine ouverte avec retard dans 5 domaines ; bornes électriques mal réglées dans 8 domaines |
| Opérations d'ouverture et de fermeture des domaines | 68 par an aujourd'hui (une ouverture et une fermeture par domaine) ; 136 par an quand la saison ira de mars à novembre (ouverture partielle en mars puis complète en avril, fermeture partielle en octobre puis complète en novembre) |

**B. Témoignages**

- **Un directeur de domaine de l'arrière-pays, en poste depuis 1996** : « Mon carnet, je le tiens depuis trente ans : tout y est. Chaque domaine est différent ; un guide écrit au siège ne connaît pas ma piscine. »
- **Une directrice de domaine du littoral, arrivée en 2026** : « Le guide m'a servi pour ma première ouverture, mais il manque tout ce qui est propre à mon domaine. Personne ne m'a dit si je pouvais le compléter. »
- **Un saisonnier de l'équipe technique** : « On m'a parlé d'un guide, mais je ne l'ai jamais trouvé sur mon téléphone. Je fais comme le technicien me montre. »
- **L'un des deux techniciens qui partent à la retraite** : « Ce que je sais, je le montre, je ne l'écris pas. Le jour où je pars, il faudra bien que quelqu'un l'ait vu faire. »
- **M. Yannick POURCHERAN** : « Nous avons mis six mois à écrire ce guide et presque personne ne l'ouvre. Personne n'a expliqué aux directeurs pourquoi il existait, et le gérant n'en a jamais parlé. »

Aucun choix d'outil n'est attendu, la gestion des compétences n'est pas à traiter et aucune règle d'hygiène ou de sécurité des piscines n'est à exposer.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Schéma directeur du système d'information | notion de cours | document de planification qui fixe, pour trois à cinq ans et à partir de la stratégie de l'organisation, les orientations du SI : diagnostic de l'existant, cible, axes, feuille de route des projets priorisés, pilotage par des indicateurs et révision annuelle ; il ne se confond pas avec le plan d'un projet |
| Gouvernance du système d'information | notion de cours ; COBIT 2019, référentiel de gouvernance et de management de l'informatique publié par l'ISACA, en vigueur | la direction évalue les besoins, oriente par des priorités et surveille les résultats ; le service des SI exécute et gère au quotidien ; instances usuelles : comité stratégique du SI, comité d'arbitrage du portefeuille de projets, comités de pilotage des projets |
| Cartographie du système d'information | notion de cours ; ArchiMate 3.2, langage de modélisation d'architecture d'entreprise en couches publié par The Open Group | quatre couches : métier (processus, acteurs), fonctionnelle (fonctions, indépendamment des logiciels), applicative (applications et flux : nature, sens, fréquence, mode), technique (serveurs, réseaux, hébergement) ; repérer ressaisies, doublons et ruptures |
| Relation avec une ESN | notions de cours (principes) | régie : mise à disposition de compétences, facturées au temps passé, sous la direction du client, qui garde la maîtrise et le risque du résultat ; forfait : livrable défini, prix et délai fixés, le prestataire s'engageant à livrer ce qui a été spécifié ; principes de sécurisation : documentation, transfert de compétences, recette avant mise en production, droits sur le code développé, confidentialité |
| Pilotage et risques d'un projet | notions de cours | phases : cadrage, conception, réalisation et recette, déploiement ; risques identifiés, évalués (probabilité et impact sur l'échelle donnée), traités et suivis ; maintenance corrective (anomalies), évolutive (nouvelles fonctions), adaptative (évolution de l'environnement technique ou réglementaire) |
| Conduite du changement | huit étapes de Kotter (1995-1996) ; ADKAR (Prosci, Hiatt) | Kotter : créer l'urgence, former une coalition, bâtir une vision, la communiquer, lever les obstacles, obtenir des succès rapides, consolider, ancrer dans la culture ; ADKAR : conscience, désir, connaissance, capacité, renforcement, pour chaque personne ; l'appropriation d'un dispositif de connaissances ne se réduit pas à un outil documentaire |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des clients (identité, coordonnées, séjours, achats, plaques d'immatriculation) et des salariés et saisonniers (identité, plannings) sont protégées ; elles ne sont utilisées que pour des finalités déterminées |

### Travail à faire

Le plan « Horizon 2033 » fixe des objectifs ambitieux, mais le système d'information n'y est pas préparé : un « schéma directeur » qui n'est qu'une liste de projets, des demandes qui dépassent la capacité de la DSI et que le gérant arbitre au cas par cas, un parcours du client fait de ressaisies, un site et une application qui dépendent de deux développeurs d'une ESN, un projet de caisses mal conduit dont la seconde phase approche, et un guide d'ouverture des domaines que presque personne n'ouvre. M. VARENGEOL vous demande de planifier, de gouverner et de faire évoluer le système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – Du « schéma directeur » de la DSI à un véritable schéma directeur du système d'information (3,5 points)**

Distinguez un schéma directeur du système d'information d'un plan de projet et présentez les étapes et les productions de la démarche. À partir de l'annexe 1.2, relevez trois insuffisances du document de la DSI, puis proposez trois axes du schéma directeur, chacun rattaché à un ou plusieurs objectifs du plan « Horizon 2033 », une feuille de route en trois étapes et un indicateur par axe, précisé par sa formule, sa source, sa fréquence, sa cible et son axe de pilotage. Aucun chiffrage des projets, aucun calcul de rentabilité et aucune analyse stratégique générale du secteur ne sont attendus.

**1.2 – L'arbitrage des projets entre la DSI, la gérance et les directions métiers (2,5 points)**

Analysez, à partir de l'annexe 1.3, deux conflits de priorités entre la DSI, la gérance et les directions métiers, en précisant pour chacun les acteurs, les faits et la cause. Après avoir distingué la gouvernance du système d'information de la gestion courante du service des SI, proposez les instances de gouvernance du SI (comité stratégique, comité d'arbitrage du portefeuille, comités de pilotage des projets), en précisant leur composition, leur fréquence et leur rôle, ainsi que trois règles d'arbitrage, dont l'une fixe le sort des projets menés hors de la DSI. Aucun calcul de rentabilité n'est attendu et la gestion des compétences n'est pas à traiter.

**1.3 – La cartographie du parcours du client (2,5 points)**

Présentez les quatre couches d'une cartographie du système d'information. Établissez ensuite, à partir de l'annexe 1.4, la cartographie du parcours du client de la réservation au départ, sous la forme d'un schéma à main levée qui fait apparaître les étapes du parcours, les applications et les flux principaux, avec leur mode (automatique, fichier, ressaisie). Relevez enfin trois zones de rupture et leurs conséquences pour le client et pour le groupe. Aucune solution du marché et aucun détail technique des échanges ne sont attendus.

**1.4 – La relation avec l'ESN TORVANEL Numérique (1,5 point)**

Après avoir distingué la régie et le forfait, relevez, à partir de l'annexe 1.5, trois risques de la relation actuelle avec TORVANEL Numérique, puis proposez trois mesures qui la sécurisent, dont au moins une mesure opérationnelle et une mesure juridique de principe. Aucune analyse juridique au-delà du principe n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le projet de remplacement des caisses (2 points)**

Diagnostiquez, à partir de l'annexe 1.6, les erreurs de pilotage du projet de remplacement des caisses, phase par phase (cadrage, conception, réalisation et recette, déploiement). Après avoir distingué les maintenances corrective, évolutive et adaptative, identifiez trois risques de la seconde phase (un risque de maintenance, un risque d'évolutivité et un risque de sécurité), évaluez chacun avec l'échelle fournie et proposez pour chacun une mesure, en précisant le type de maintenance concerné lorsqu'il y en a un. Aucun chiffrage du projet n'est attendu.

**1.6 – La conduite du changement autour du guide d'ouverture et de fermeture des domaines (2 points)**

Analysez, à partir de l'annexe 1.7, les résistances au guide numérique d'ouverture et de fermeture des domaines. Proposez ensuite une démarche de conduite du changement fondée sur les huit étapes de Kotter ou, si vous en justifiez le choix, sur le modèle ADKAR, appliquée aux directeurs de domaine et aux saisonniers, ainsi qu'un indicateur qui mesure l'appropriation du guide, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun choix d'outil n'est attendu et la gestion des compétences n'est pas à traiter.
