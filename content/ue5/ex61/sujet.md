# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 61

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « KALIVÈNE 2030 » ET CONDUIRE LE PROJET DE PLATEFORME (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 21, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en octobre 2027. KALIVÈNE est une association de solidarité internationale, régie par la loi de 1901, créée en 1984 à Lyon. Elle conduit des programmes de sécurité alimentaire, d'eau et d'assainissement et de transferts monétaires aux ménages dans douze pays d'Afrique et du Proche-Orient, à partir de quarante bases opérationnelles. En 2026, ses 96 projets ont accompagné 2,1 millions de personnes. Ses ressources se sont élevées à 148 M€, dont 110 M€ de fonds de 38 bailleurs institutionnels et 32 M€ de dons et legs de 210 000 donateurs. L'association emploie 250 salariés au siège de Lyon, 180 salariés expatriés et 2 400 salariés recrutés dans les pays d'intervention ; 600 bénévoles l'aident en France. Les organisations, les personnes et les données de ce cas sont fictives.

Le plan « KALIVÈNE 2030 », adopté en juin 2027 par le conseil d'administration, fixe quatre objectifs. Le premier est de piloter chaque projet, de la réponse à l'appel du bailleur jusqu'au rapport final, dans une plateforme unique, pour répondre plus vite et réduire les dépenses refusées par les bailleurs. Le deuxième est de capitaliser les savoir-faire acquis dans un pays et de les mettre à la disposition des autres. Le troisième est de fidéliser les donateurs réguliers et de porter les dons et legs de 32 M€ à 40 M€. Le quatrième est de protéger les équipes, les bénéficiaires et leurs données, avec un numérique sobre et adapté au terrain. Le système d'information s'est construit pays par pays : le siège dispose de ses propres outils, et chaque mission a ajouté les siens, souvent sur des liaisons lentes.

Vous êtes directeur (directrice) du support aux opérations de KALIVÈNE depuis mai 2027. Vous dirigez la logistique, les achats, les systèmes d'information et la sécurité des équipes, et vous rendez compte au directeur général, M. Bastien OLLIVRAC. Il vous demande trois travaux : aligner le système d'information sur « KALIVÈNE 2030 » et conduire le projet de plateforme (dossier 1) ; organiser les données des programmes et des donateurs et capitaliser les savoir-faire (dossier 2) ; piloter, fiabiliser, sécuriser et rendre plus sobre le système d'information des missions (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de KALIVÈNE et chiffres clés

KALIVÈNE est une association de solidarité internationale, régie par la loi de 1901, créée en 1984 à Lyon (Rhône), où se trouve son siège. Elle conduit trois types de programmes : la sécurité alimentaire, l'eau et l'assainissement, et les transferts monétaires aux ménages. Elle intervient dans douze pays d'Afrique de l'Ouest, d'Afrique centrale, d'Afrique de l'Est et du Proche-Orient, désignés dans ce cas par les lettres A à L ; chaque pays est une mission. Ses projets sont financés par des bailleurs institutionnels (agences publiques de coopération, organisations internationales, collectivités, fondations) et par des donateurs privés. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**La gouvernance**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale | membres de l'association |
| Conseil d'administration | quinze administrateurs bénévoles, présidé par une présidente bénévole, Mme Odile SARRANCOURT ; il a adopté le plan « KALIVÈNE 2030 » en juin 2027 |
| Direction générale | M. Bastien OLLIVRAC, directeur général salarié |
| Comité de direction | le directeur général et les directeurs (directrices) des opérations, de la collecte et de la relation avec les donateurs, des finances, des ressources humaines, et du support aux opérations |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Pays d'intervention et missions | douze pays, une mission par pays |
| Bases opérationnelles | quarante |
| Projets en cours | 96, financés par 38 bailleurs institutionnels |
| Personnes accompagnées | 2,1 millions |
| Transferts monétaires | versés à 160 000 ménages, par téléphone mobile ou en espèces |
| Donateurs actifs | 210 000, dont 90 000 donateurs réguliers par prélèvement mensuel |

**Les ressources en 2026 (148 M€)**

| Origine | Montant |
|---|---|
| Fonds des bailleurs institutionnels | 110 M€ |
| Dons et legs | 32 M€ ; objectif du plan : 40 M€ |
| Autres ressources | 6 M€ |

Les frais de fonctionnement du siège représentent 8 % des ressources ; ce ratio est suivi par les donateurs et par les bailleurs.

**L'effectif**

| Lieu | Effectif |
|---|---|
| Siège de Lyon | 250 salariés : opérations et qualité des programmes 70 ; collecte et relation avec les donateurs 55 ; finances 40 ; support aux opérations 45, dont systèmes d'information 19 ; ressources humaines 20 ; direction générale 20 |
| Missions | 180 salariés expatriés et 2 400 salariés recrutés dans les pays d'intervention, dont un(e) responsable informatique par mission, soit douze, recrutés par les missions et rattachés à leur chef de mission |
| Bénévoles | 600, en France |

**Le système d'information en quelques lignes**

En 2026, les dépenses du système d'information ont atteint 4,4 M€ : 2,9 M€ au siège et 1,5 M€ dans les missions.

- **Au siège** : progiciel de gestion comptable et financière ; outil de suivi des conventions de financement développé en 2011 par un bénévole (base de données locale, maintenue par une seule personne de la DSI) ; outil de gestion de la relation avec les donateurs, en ligne ; paie et gestion des ressources humaines externalisées ; messagerie et bureautique en ligne ; intranet de 2009, trois wikis et des disques partagés.
- **Dans les missions** : logiciel de comptabilité installé sur un poste par mission, dont les données sont envoyées chaque mois au siège par fichier ; application de collecte de données mobile (formulaires sur téléphones, synchronisés quand le réseau le permet) ; listes des bénéficiaires en tableurs ; serveur de fichiers local dans les grandes bases.
- **Connexions** : fibre au siège ; liaisons satellite ou réseau mobile dans les bases, avec des coupures fréquentes.
- **Parc** : 3 300 postes de travail et 1 900 téléphones.
- **Projet en cours** : la plateforme de gestion des projets et des conventions (projet TRAMÈDE), un progiciel en ligne paramétré par un intégrateur, qui remplacera l'outil de 2011.

**Organigramme simplifié (octobre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | conseil d'administration | présidente : Mme Odile SARRANCOURT |
| Conseil d'administration | direction générale | M. Bastien OLLIVRAC, directeur général |
| Directeur général | direction des opérations et de la qualité des programmes | Mme Hélène VAUDRESSE, directrice des opérations |
| | direction de la collecte et de la relation avec les donateurs | M. Florent CAMBELIER, directeur de la collecte |
| | direction des finances | Mme Nathalie ROUSTERGUE, directrice des finances |
| | direction des ressources humaines | M. Laurent MÉZIBAN, directeur des ressources humaines |
| | direction du support aux opérations : logistique, achats, systèmes d'information, sécurité des équipes | vous ; responsable des systèmes d'information (DSI du siège, 19 personnes) : M. Karim DELVEZAN |
| Directrice des opérations | douze missions (pays A à L), chacune dirigée par un chef (une cheffe) de mission | chefs de mission ; dans chaque mission, un(e) responsable informatique rattaché(e) au chef de mission |

### ANNEXE 1.2 – Ce que le système d'information apporte, ou n'apporte pas, aux activités de KALIVÈNE (témoignages recueillis en septembre 2027)

**Mme Hélène VAUDRESSE, directrice des opérations** : « Pour répondre à un appel d'un bailleur, il faut monter une proposition en quatre à six semaines : un cadre logique, un budget, des références de projets passés. Ces éléments sont dispersés dans les disques partagés, les messageries et l'outil de 2011, qui ne connaît que les montants et les dates des conventions. Nous laissons passer des appels faute de temps. Ensuite, chaque mission suit ses projets dans ses propres tableurs : au siège, je ne vois l'avancement d'un projet qu'au moment du rapport. »

**Mme Aminata SOULAMBÉ, cheffe de la mission du pays A (Afrique de l'Ouest)** : « L'application de collecte mobile nous a beaucoup apporté : nos équipes enregistrent les distributions et les visites sur leur téléphone, même loin de tout. Mais ses données s'arrêtent là. Pour un rapport, nous exportons les formulaires dans un tableur, nous les recoupons avec les listes de bénéficiaires et avec la comptabilité de la mission, puis nous recopions les résultats dans le modèle du bailleur. Mon responsable informatique y passe une semaine par rapport, au lieu de s'occuper du réseau de nos cinq bases. »

**M. Florent CAMBELIER, directeur de la collecte** : « L'outil de gestion de la relation avec les donateurs fonctionne bien pour les dons, mais il ne sait rien des projets. Quand un donateur régulier demande ce qu'a permis son don, nous cherchons des photos et des chiffres auprès des missions, par courriel. Nous racontons nos programmes avec un an de retard. »

**Mme Nathalie ROUSTERGUE, directrice des finances** : « Les rapports financiers aux bailleurs sont reconstitués à la main, à partir des fichiers comptables envoyés chaque mois par les missions. Quand une dépense est refusée par un bailleur, c'est de l'argent que l'association doit trouver ailleurs, souvent sur les dons. »

**Quelques chiffres (données de la direction des opérations et de la direction des finances)**

| Indicateur | 2024 | 2025 | 2026 |
|---|---|---|---|
| Appels des bailleurs repérés et jugés pertinents | 160 | 180 | 200 |
| dont appels auxquels l'association n'a pas pu répondre à temps | 20 | 30 | 40 |
| Rapports remis aux bailleurs (intermédiaires et finaux) | 240 | 260 | 280 |
| dont rapports remis après la date convenue avec le bailleur | 30 | 50 | 70 |
| Délai moyen de production d'un rapport, de la fin de la période à la remise | 4 semaines | 5 semaines | 6 semaines |
| Dépenses refusées par les bailleurs, en part des fonds des bailleurs | 1 % | 1,5 % | 2 % |

### ANNEXE 1.3 – L'organisation du système d'information et les relations entre directions (note de M. Karim DELVEZAN, responsable des systèmes d'information, et extraits du comité de direction, septembre 2027)

**A. La note du responsable des systèmes d'information**

- **La DSI du siège** compte 19 personnes : le responsable, 6 personnes pour le support et les postes de travail, 5 pour les applications du siège (dont le technicien qui maintient l'outil de 2011), 4 pour les infrastructures et les réseaux, 3 pour les projets. Elle gère les outils du siège et répond aux demandes des missions. En 2026, une demande d'une mission a attendu en moyenne 15 jours ouvrés avant d'être traitée.
- **Les douze responsables informatiques de mission** sont recrutés par les missions et rattachés à leur chef de mission. Leur profil va du technicien de maintenance des postes à l'administrateur de réseaux. La DSI du siège n'a aucun lien formel avec eux ; elle les connaît surtout par leurs demandes d'aide.
- **Les achats** : en 2026, les missions ont acheté elles-mêmes environ 350 postes de travail et 25 logiciels ou abonnements en ligne, sans avis du siège. Trois missions ont acheté, chacune de son côté, un outil différent de suivi des projets ; aucune des trois n'en partage les données avec le siège.
- **Les règles** : il n'existe aucune règle commune au siège et aux missions sur le choix des logiciels, les matériels, la conservation des documents des projets ou le nommage des fichiers. Chaque mission fait selon ses habitudes et celles de son responsable informatique.

**B. Extraits du comité de direction du 14 septembre 2027**

**Mme Hélène VAUDRESSE, directrice des opérations** : « La DSI du siège est lente. Une mission qui attend trois semaines un logiciel finit par l'acheter elle-même, et je la comprends : elle a des bénéficiaires à servir. »

**Mme Nathalie ROUSTERGUE, directrice des finances** : « La DSI coûte cher, et je ne sais pas ce qui, dans ces dépenses, sert les programmes. Chaque année, elle demande davantage. »

**M. Florent CAMBELIER, directeur de la collecte** : « Notre métier change vite : campagnes en ligne, dons par téléphone, relation avec les donateurs réguliers. Je veux ma propre équipe numérique de cinq personnes, qui choisisse ses outils sans attendre la DSI. »

**M. Karim DELVEZAN, responsable des systèmes d'information** (invité) : « Chacun me reproche ce que les autres exigent : les opérations la lenteur, les finances le coût, la collecte le manque d'autonomie. Personne ne fixe les priorités entre leurs demandes. »

**M. Bastien OLLIVRAC, directeur général** : « Je ne veux plus douze informatiques, ni une treizième pour la collecte. Mais je ne veux pas non plus que le siège décide de tout depuis Lyon. »

### ANNEXE 1.4 – Le cycle d'un projet financé (note de Mme Hélène VAUDRESSE, directrice des opérations, septembre 2027)

**A. Les étapes, de la réponse à l'appel du bailleur au rapport final**

| Étape | Acteurs | Outils et pratiques actuels | Ce qui ne va pas |
|---|---|---|---|
| 1. Veille des appels | chargés des financements institutionnels du siège ; chefs de mission | alertes reçues par courriel, portails des bailleurs consultés un à un | aucune liste commune des appels : deux missions ont préparé en 2026 une réponse au même appel sans le savoir |
| 2. Montage de la proposition (quatre à six semaines) | siège, mission, partenaire local | cadre logique et budget en tableurs, échangés par courriel ; références de projets passés cherchées dans les disques partagés | plusieurs versions du budget circulent ; les chiffres des projets passés sont recopiés à la main |
| 3. Signature de la convention | siège, bailleur | convention en PDF ; montant, dates et bailleur saisis dans l'outil de 2011 | le budget ligne par ligne et les indicateurs de la convention ne sont pas enregistrés dans l'outil |
| 4. Lancement | mission | le budget et les indicateurs sont recopiés dans le tableur de suivi de la mission | deuxième saisie du budget, avec des écarts de libellés |
| 5. Exécution et suivi | mission, partenaire local | dépenses saisies dans la comptabilité de la mission ; activités enregistrées dans l'application de collecte mobile ; listes des bénéficiaires en tableurs | trois outils qui ne se parlent pas ; le siège ne voit rien avant le rapport |
| 6. Rapports intermédiaires et final | mission, siège (opérations et finances), bailleur | rapport narratif rédigé par la mission ; rapport financier reconstitué au siège à partir des fichiers comptables ; chaque rapport est mis dans le modèle du bailleur, puis déposé sur son portail ou envoyé par courriel | rapprochements à la main ; le budget a été saisi quatre fois depuis la proposition (tableur, outil de 2011, tableur de la mission, comptabilité de la mission) |
| 7. Clôture | siège, mission | documents rangés dans les disques partagés de la mission ; l'outil de 2011 est mis à jour « quand on y pense » | rien ne garantit qu'un projet clos puisse être retrouvé et réutilisé |

**B. Les projets en consortium et les bailleurs**

- KALIVÈNE est chef de file de onze consortiums, qui réunissent chacun de deux à cinq organisations non gouvernementales (ONG). Le chef de file signe la convention avec le bailleur et lui remet un rapport unique pour tout le consortium.
- Chaque membre envoie ses données dans son propre format : tableurs construits à sa façon, rapports en PDF, périodes et rubriques budgétaires différentes. L'équipe du siège consolide le tout à la main ; en 2026, sept rapports de consortium sur dix ont été remis après la date convenue, faute d'avoir reçu à temps les données d'un membre.
- Les 38 bailleurs utilisent une vingtaine de modèles de rapport différents ; douze d'entre eux ont leur propre portail de dépôt. Aucune organisation n'est chargée, au siège, de suivre les exigences de chaque bailleur en matière de rapport.

### ANNEXE 1.5 – Le projet de plateforme TRAMÈDE (note de cadrage et documents du projet, octobre 2027)

**A. La note de cadrage (extraits, juin 2027)**

- **Objet** : piloter chaque projet dans une plateforme unique, de la veille des appels au rapport final et à la clôture (objectif 1 du plan « KALIVÈNE 2030 »), et remplacer l'outil de 2011.
- **Solution retenue** : un progiciel en ligne de gestion des projets et des conventions, conçu pour les ONG. Il propose en standard plusieurs langues, plusieurs devises et un mode hors connexion sur téléphone et sur poste, qui se synchronise au retour du réseau. Il est paramétré par la société VERNOLAC Intégration, dans le cadre d'un contrat au forfait signé en juin 2027. L'éditeur publie quatre versions du progiciel par an. Aucune procédure de choix d'un prestataire n'est à organiser dans ce dossier.
- **Lots** : le premier lot couvre les conventions, les budgets, les indicateurs et le suivi des projets ; le second lot couvre la veille des appels, le montage des propositions, les rapports aux bailleurs et les échanges avec les membres des consortiums.
- **Déploiement** : d'abord dans deux missions pilotes (pays A, en Afrique de l'Ouest, et pays K, au Proche-Orient), puis dans les dix autres missions.
- **Rôles** : la directrice des opérations est maître d'ouvrage ; la DSI du siège pilote le projet avec VERNOLAC Intégration ; un référent par mission sera désigné pour chaque mission avant sa formation.

**B. Extrait du cahier des charges, rédigé au siège en février 2027**

| Exigence | Texte |
|---|---|
| E1 | L'interface de l'outil est en français. |
| E2 | L'outil est utilisé en ligne, depuis un navigateur : une connexion à internet est nécessaire pour toute saisie. |
| E3 | Les montants des budgets et des dépenses sont exprimés en euros. |
| E4 | L'outil doit être simple et rapide. |
| E5 | Les rapports aux bailleurs sont produits automatiquement. |
| E6 | Chaque projet est rattaché à une ou plusieurs conventions. |
| E7 | Les données de l'outil actuel sont reprises. |
| E8 | L'accès est réservé aux salariés du siège et aux chefs de mission. |

À la lecture de cet extrait, la cheffe de la mission du pays A a fait remarquer que trois missions travaillent en anglais et deux en arabe, dont la mission pilote du pays K, que les dépenses des missions sont payées en monnaie locale et que plusieurs bailleurs financent en dollars, que les équipes de terrain et les partenaires locaux saisissent la plupart des données, et que, dans ses cinq bases, la connexion est coupée plusieurs heures par jour. Le cahier des charges servira encore au paramétrage du second lot.

**C. L'outil de 2011**

L'outil de suivi des conventions a été développé en 2011 par un bénévole, parti en 2019. Il fonctionne sur une base de données installée sur un serveur du siège. Un seul technicien de la DSI, M. Gilles PERNOUX, sait le faire fonctionner et le corriger ; il n'existe aucune documentation. L'outil contient environ 600 conventions enregistrées depuis 2011, dont 130 sont en cours ; certains bailleurs y figurent sous plusieurs noms, et de nombreux champs sont vides. Les conventions en cours doivent être reprises dans la plateforme avant le pilote.

**D. Le paramétrage de la plateforme**

Depuis juillet 2027, VERNOLAC Intégration a reçu 60 demandes d'adaptation venues des directions et des missions (écrans, champs, états propres à une mission ou à un bailleur). Elle propose d'en traiter 15 par des développements spécifiques ajoutés au progiciel. Aucune instance du projet ne décide quelles demandes sont acceptées.

**E. Les tâches restant à conduire**

Le planning ci-dessous a été arrêté après la recette du premier lot. Il commence la première semaine de novembre 2027. Pour simplifier, on compte quatre semaines par mois : les semaines 1 à 4 correspondent à novembre 2027, les semaines 5 à 8 à décembre 2027, les semaines 9 à 12 à janvier 2028, et ainsi de suite. Une tâche commencée n'est pas interrompue ; une tâche commence dès que ses antériorités sont achevées.

| Tâche | Contenu | Durée | Antériorités | Ressources |
|---|---|---|---|---|
| A | Correction des anomalies du premier lot et nouvelle recette | 4 semaines | — | VERNOLAC Intégration, référents du siège |
| B | Reprise des données des 130 conventions en cours depuis l'outil de 2011 | 4 semaines | — | M. Gilles PERNOUX, VERNOLAC Intégration |
| C | Formation des référents des deux missions pilotes | 2 semaines | A, B | VERNOLAC Intégration, responsables informatiques des missions pilotes |
| D | Pilote dans les deux missions | 12 semaines | C | missions pilotes, référents du siège |
| E | Paramétrage du second lot | 8 semaines | A | VERNOLAC Intégration, DSI du siège |
| F | Recette du second lot | 4 semaines | E | référents du siège, VERNOLAC Intégration |
| G | Bilan du pilote et ajustements | 2 semaines | D, F | comité de direction, VERNOLAC Intégration |
| H | Formation des référents des dix autres missions | 4 semaines | G | VERNOLAC Intégration, référents du siège |
| I | Déploiement dans les dix autres missions | 16 semaines | H | missions, DSI du siège, VERNOLAC Intégration |

Deux jalons sont prévus : la **mise en service dans les deux missions pilotes**, à la fin de la tâche C, et la **décision de généraliser la plateforme**, à la fin de la tâche G. L'outil de 2011 sera arrêté à la fin du déploiement.

**F. Le plan qualité et la recette du premier lot**

Le plan qualité du projet fixe les critères d'acceptation suivants pour la recette de chaque lot :
- aucune anomalie bloquante (qui empêche d'utiliser une fonction) ;
- au plus 5 anomalies majeures (fonction utilisable avec un contournement), chacune avec une date de correction ;
- au moins 95 % des cas de test réussis ;
- un essai réussi en mode hors connexion dans une base : saisies faites pendant deux jours sans connexion, puis synchronisées sans perte ni doublon ;
- une page de suivi d'un projet affichée en moins de 10 secondes, au siège comme dans une base.

La recette du premier lot s'est déroulée en octobre 2027, au siège, avec des référents de la direction des opérations et de la direction des finances. Résultats :

| Critère | Résultat |
|---|---|
| Cas de test | 200 cas, dont 170 réussis ; tous rédigés en français, en euros, sur des projets du siège |
| Anomalies | 2 bloquantes (un budget de plus de 100 lignes ne s'enregistre pas ; la synchronisation après une coupure s'arrête sans message), 12 majeures, 40 mineures |
| Essai hors connexion, dans une base du pays A | sur 300 saisies faites pendant deux jours sans connexion, 30 ont été perdues à la synchronisation et 15 ont été enregistrées deux fois ; le mode hors connexion n'avait pas été paramétré |
| Affichage d'une page de suivi | 3 secondes au siège ; 40 secondes dans la base, sur liaison satellite |

VERNOLAC Intégration propose de mettre la plateforme en service dans les deux missions pilotes dès novembre 2027 et de « corriger le reste en cours de pilote ».

**G. La prestation de VERNOLAC Intégration**

- Le contrat au forfait, signé en juin 2027, couvre le paramétrage des deux lots, la reprise des données, la formation des référents et l'assistance pendant le déploiement.
- Le paramétrage du premier lot a été livré avec trois semaines de retard, sans que KALIVÈNE en ait été prévenue à l'avance.
- Aucune instance de suivi de la prestation n'est prévue : les échanges ont lieu par courriel, entre le chef de projet de VERNOLAC Intégration et la DSI du siège.
- Le contrat ne fixe aucun indicateur de suivi et ne comporte pas de clause d'audit. Les deux parties sont d'accord pour le compléter par un avenant avant le pilote.

### ANNEXE 1.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Chaîne de valeur | chaîne de valeur, M. E. Porter, *Competitive Advantage*, 1985 | modèle théorique : l'organisation est décomposée en activités principales et en activités de soutien, qui créent ensemble la valeur ; le système d'information peut soutenir chaque activité et relier les activités entre elles |
| Organisation de la fonction système d'information | modèles centralisé, décentralisé, fédéré ou hybride | notions de cours : répartition des décisions et des moyens du système d'information entre une direction centrale et des entités proches du terrain |
| Interopérabilité | niveaux technique, sémantique et organisationnel | notion de cours : des organisations échangent sans ressaisie si elles s'accordent sur les formats, sur le sens des données et sur les responsabilités et les processus |
| Méthode agile Scrum | The Scrum Guide, K. Schwaber et J. Sutherland, novembre 2020 | cadre de travail itératif : cycles courts d'un mois au plus, un Product Owner qui ordonne les besoins, une équipe qui livre à chaque cycle un incrément utilisable |
| Cycle en V | notion de cours | méthode séquentielle : spécification, conception, réalisation, puis tests et recette en miroir de chaque étape de conception |
| Recette et plan qualité | notions de cours | le plan qualité fixe les critères d'acceptation ; la recette les contrôle et se conclut par un procès-verbal, avec ou sans réserves |

### Travail à faire

Le plan « KALIVÈNE 2030 » fait de la plateforme TRAMÈDE le pivot du pilotage des projets. Or le système d'information de KALIVÈNE s'est construit mission par mission, sans règles communes ni arbitrage entre les directions ; le cycle d'un projet financé multiplie les ressaisies, jusqu'aux rapports remis aux bailleurs et aux membres des consortiums ; et le projet TRAMÈDE, conduit depuis le siège, sort d'une recette décevante avec un intégrateur que personne ne pilote. M. OLLIVRAC vous demande de montrer ce que le système d'information doit apporter à chaque activité de l'association, de proposer l'organisation de la fonction système d'information entre le siège et les missions, d'analyser le cycle d'un projet financé, puis de reprendre en main le projet TRAMÈDE et la prestation de son intégrateur. Vous mobiliserez pour cela les annexes 1.1 à 1.6 ainsi que vos connaissances professionnelles.

**1.1 – La chaîne de valeur et les orientations du système d'information (3,5 points)**

a) Après avoir présenté la chaîne de valeur, adaptez-la aux activités d'une association de solidarité internationale comme KALIVÈNE, puis montrez, à partir de l'annexe 1.2, le rôle actuel et le rôle attendu du système d'information dans chacune de ces activités.

b) Après avoir défini l'alignement stratégique du système d'information, proposez trois orientations du système d'information alignées sur « KALIVÈNE 2030 », chacune justifiée par un objectif du plan et par un constat des annexes. Aucun chiffrage n'est demandé.

**1.2 – L'organisation de la fonction système d'information entre le siège et les missions (2,5 points)**

a) Après avoir présenté les modèles d'organisation de la fonction système d'information (centralisé, décentralisé, fédéré ou hybride), recommandez, à partir de l'annexe 1.3, l'organisation qui convient à KALIVÈNE entre le siège et les missions, en précisant la place des responsables informatiques de mission.

b) Analysez deux tensions entre la DSI, la direction générale et les directions métiers révélées par l'annexe 1.3, et proposez pour chacune un moyen de la réduire. La gestion des compétences n'est pas à traiter.

**1.3 – Le cycle d'un projet financé et les échanges avec les consortiums et les bailleurs (2 points)**

a) Après avoir défini un processus métier, relevez, à partir de l'annexe 1.4, trois ruptures du processus actuel du cycle d'un projet financé, avec l'effet de chacune, puis montrez comment la plateforme TRAMÈDE peut rationaliser ce processus.

b) Proposez deux mesures qui assurent la cohérence des échanges de KALIVÈNE avec les membres des consortiums et avec les bailleurs, l'une d'ordre organisationnel, l'autre portant sur les données. Il n'est demandé ni modèle des données, ni détail technique des échanges.

**1.4 – La conduite du projet TRAMÈDE (3,5 points)**

a) Après avoir présenté le cycle en V et les méthodes agiles, justifiez, à partir de l'annexe 1.5, une approche hybride pour le projet TRAMÈDE.

b) Construisez le diagramme de Gantt des tâches de l'annexe 1.5 E, puis indiquez la durée totale du projet restant à conduire, sa date de fin et la date des deux jalons. Aucun calcul de marge n'est demandé.

c) Relevez quatre faiblesses de l'extrait du cahier des charges (annexe 1.5 B) au regard des besoins du terrain, et reformulez chacune en une exigence vérifiable.

d) Présentez deux risques de maintenance ou d'évolutivité, l'un lié à l'outil de 2011, l'autre au paramétrage de la plateforme, chacun avec une mesure pour le traiter. Aucun registre coté des risques n'est demandé.

e) Appréciez les résultats de la recette du premier lot au regard des critères d'acceptation du plan qualité, puis dites si la mise en service dans les deux missions pilotes peut être décidée, et à quelles conditions.

**1.5 – Le pilotage de la prestation de VERNOLAC Intégration (1,5 point)**

Proposez, à partir de l'annexe 1.5, le dispositif de pilotage de la prestation de VERNOLAC Intégration jusqu'à la fin du déploiement : une instance de suivi, trois indicateurs de suivi, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et une clause d'audit à négocier par l'avenant, en indiquant pour chacun de ces éléments le risque qu'il couvre. Aucune analyse juridique du contrat n'est attendue.
