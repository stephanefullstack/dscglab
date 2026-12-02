# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 74

**DOSSIER 2 – ORGANISER, EXPLOITER ET VALORISER LES DONNÉES DES SÉANCES ET DES SPECTATEURS, ET MAÎTRISER LES COÛTS DE LA VENTE (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 25, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2027. CINÉMAS ALVERDAN est une société par actions simplifiée fondée en 1968 à Varendol, une ville moyenne de l'Ouest, par Lucien ALVERDAN. Elle exploite dix-huit cinémas multiplexes, soit 150 salles, dans des villes moyennes de l'Ouest et du Centre ; cinq d'entre eux, des cinémas indépendants, ont été rachetés en 2025. La famille ALVERDAN détient 80 % du capital et une quarantaine de cadres, réunis dans une société holding, en détiennent 20 %. En 2026, le réseau a accueilli 6,2 millions de spectateurs et réalisé un chiffre d'affaires de 78 M€ ; il employait 900 salariés, dont près de la moitié d'étudiants à temps partiel. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Écrans 2030 », adopté en juin 2027 par le comité stratégique, fixe quatre objectifs. Le premier est de retrouver 7 millions de spectateurs par an d'ici 2030, face aux plateformes de vidéo à la demande, grâce aux formats premium, aux événements et à la carte d'abonnement. Le deuxième est de vendre 60 % des billets en ligne ou sur borne, contre 35 % en 2026, avec une billetterie et une application uniques pour les dix-huit cinémas. Le troisième est d'intégrer pleinement les cinq cinémas rachetés et de sécuriser les ventes et les paiements. Le quatrième est de réduire de 20 % l'énergie consommée par les cinémas. Le système d'information s'est construit cinéma par cinéma : quatre logiciels de billetterie différents, des serveurs dans chaque cinéma et de nombreux tableurs.

Vous êtes directeur (directrice) du numérique et des données de CINÉMAS ALVERDAN depuis septembre 2027, poste créé par le plan, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la présidente, Mme Hélène ALVERDAN. Elle vous demande trois travaux : aligner le système d'information sur « Écrans 2030 » et préparer le passage à la billetterie unique (dossier 1) ; organiser, exploiter et valoriser les données des séances et des spectateurs, et maîtriser les coûts de la vente (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information des cinémas (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CINÉMAS ALVERDAN et chiffres clés

CINÉMAS ALVERDAN est une société par actions simplifiée fondée en 1968 à Varendol, une ville moyenne de l'Ouest, par Lucien ALVERDAN. Elle exploite dix-huit cinémas multiplexes, soit 150 salles, dans des villes moyennes de l'Ouest et du Centre : treize cinémas historiques, dont le premier, à Varendol, et cinq cinémas indépendants rachetés en 2025. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Les cinémas**

| Donnée | Valeur |
|---|---|
| Cinémas | 18 cinémas multiplexes : 13 cinémas historiques et 5 cinémas indépendants rachetés en 2025 |
| Salles | 150 salles, dont 12 salles en format premium (grand écran, son immersif, fauteuils animés) |
| Horaires | cinémas ouverts tous les jours, de 10 h à minuit ; pics de fréquentation le mercredi, jour des sorties de films, et le week-end |
| Équipe d'un cinéma | un directeur (une directrice) de cinéma, un ou deux projectionnistes-techniciens et des équipes d'accueil, de caisse et de confiserie |

**Le capital et la gouvernance**

| Instance | Composition et rôle |
|---|---|
| Associés | la famille ALVERDAN détient 80 % du capital ; une quarantaine de cadres, réunis dans une société holding, en détiennent 20 % |
| Présidente | Mme Hélène ALVERDAN, petite-fille du fondateur |
| Comité stratégique | six membres : quatre membres de la famille ALVERDAN, dont la présidente, un représentant des cadres associés et une personnalité extérieure ; il adopte le plan et le budget ; il a adopté le plan « Écrans 2030 » en juin 2027 |
| Directeur général délégué | M. Régis CALMONDE, chargé de l'exploitation ; les dix-huit directeurs (directrices) de cinéma lui sont rattachés |
| Comité de direction | la présidente, le directeur général délégué et les directeurs (directrices) de la programmation, du marketing et de la relation avec les spectateurs, administratif et financier, des ressources humaines, du patrimoine et des travaux, et du numérique et des données |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Spectateurs | 6,2 millions |
| Séances | environ 250 000 |
| Prix moyen du billet | environ 8,70 € |
| Carte d'abonnement « ALVERDAN Illimité » | 38 000 abonnés à la fin de 2026 |
| Canaux de vente des billets | 35 % en ligne (site et application) ou sur borne ; 65 % en caisse |

**Le chiffre d'affaires 2026 (78 M€)**

| Activité | Montant |
|---|---|
| Billetterie | 54 M€ |
| Confiserie | 16 M€ |
| Publicité à l'écran et privatisations de salles | 8 M€ |

Une part des recettes de billetterie, de l'ordre de la moitié, est reversée aux distributeurs des films. Les dépenses du système d'information se sont élevées à 2,3 M€, soit environ 3 % du chiffre d'affaires.

**L'effectif au 31/12/2026 (900 salariés)**

| Site | Effectif |
|---|---|
| Siège, à Varendol | 70, dont la direction des systèmes d'information (DSI) : 14 personnes |
| Dix-huit cinémas | 830, dont environ 430 étudiants à temps partiel |

**Le système d'information en quelques lignes**

- **Billetterie** : quatre logiciels de billetterie différents : l'un est installé sur un serveur dans chacun des treize cinémas historiques ; les trois autres équipent les cinq cinémas rachetés.
- **Confiserie** : des caisses d'un autre éditeur, non reliées à la billetterie.
- **Vente en ligne** : un site web et une application mobile de réservation, développés par une agence ; des bornes de vente automatiques dans dix cinémas.
- **Projection** : 150 serveurs de projection numérique, un par salle, alimentés par les fichiers des films et les clés de diffusion envoyés par les distributeurs.
- **Cinémas** : écrans d'affichage dynamique dans les halls ; vidéoprotection ; réseau Wi-Fi ouvert aux spectateurs.
- **Siège** : comptabilité, paie et gestion des plannings ; messagerie et bureautique en ligne.
- **Parc** : environ 400 postes de travail et terminaux de caisse.
- **Projet décidé en octobre 2027** : une billetterie unique en mode SaaS, GUICHÈNE, de l'éditeur MORVELIA Solutions, pour les dix-huit cinémas, reliée au site, à l'application, aux bornes et aux caisses de confiserie.

**Organigramme simplifié (novembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | présidence de la société | Mme Hélène ALVERDAN, présidente |
| Présidente | direction générale déléguée, chargée de l'exploitation | M. Régis CALMONDE ; sous son autorité, les dix-huit directeurs (directrices) de cinéma |
| Présidente | direction de la programmation | Mme Odile MARCASSOL |
| Présidente | direction du marketing et de la relation avec les spectateurs | Mme Laetitia BRONVILLE |
| Présidente | direction administrative et financière | M. Hervé MAUGENDRE |
| Présidente | direction des ressources humaines | Mme Sylvie ARCHAMBELLE |
| Présidente | direction du patrimoine et des travaux | M. Pascal DUVERNOIS |
| Présidente | direction du numérique et des données | vous, depuis septembre 2027 (poste créé par le plan « Écrans 2030 ») ; sous votre autorité, la DSI (14 personnes), dirigée par M. Franck LESTOURNEL, responsable de la DSI |

### ANNEXE 2.1 – Les séances et les ventes (note de Mme Odile MARCASSOL, directrice de la programmation, octobre 2027)

**A. Ce dont la programmation a besoin**

- Chaque mardi, mon équipe arrête les séances de la semaine suivante pour les dix-huit cinémas : quels films, dans quelles salles, à quelles heures, dans quelle version. Nous décidons aujourd'hui à partir des entrées de la semaine passée, que chaque cinéma nous envoie dans son propre tableur.
- Je veux connaître, **pour chaque film et chaque format de salle, le taux d'occupation par créneau horaire et par cinéma**, c'est-à-dire la part des fauteuils offerts qui ont été occupés. Je veux aussi pouvoir distinguer le mercredi, la semaine et le week-end.
- La billetterie unique GUICHÈNE, qui sera déployée en 2028, deviendra la source de ces données. Je demande que le modèle des données des séances et des ventes soit établi et validé par la programmation avant son paramétrage.

**B. Les règles de gestion**

- **RG1** – Un distributeur est identifié par un code ; on connaît sa raison sociale et l'adresse électronique à laquelle il reçoit les déclarations d'entrées. Un distributeur n'est enregistré qu'à l'arrivée de son premier film : il distribue au moins un film.
- **RG2** – Un film est identifié par un code interne ; on connaît son titre, son type (grand film populaire, film d'auteur, film pour enfants, événement), sa durée en minutes et sa date de sortie. Il est distribué par un seul distributeur.
- **RG3** – Un cinéma est identifié par un code ; on connaît son nom, sa ville et son statut (historique ou racheté). Il comprend plusieurs salles ; une salle appartient à un seul cinéma. Une salle est identifiée par un code unique dans le réseau ; on connaît son numéro dans le cinéma, sa capacité en fauteuils et son format (standard ou premium).
- **RG4** – Une séance est identifiée par un numéro ; on connaît sa date, son heure de début et la version projetée (originale sous-titrée ou française). Elle projette un seul film dans une seule salle. Un même film est souvent projeté en version française dans une séance et en version originale sous-titrée dans une autre. Un film annoncé peut n'avoir encore aucune séance ; une salle fermée pour travaux peut n'en avoir aucune.
- **RG5** – Une vente est identifiée par un numéro ; on connaît sa date et son heure, et son canal (caisse, borne, site, application, plateforme de réservation tierce). Elle comprend un ou plusieurs billets.
- **RG6** – Un billet est identifié par un numéro ; on connaît son tarif (plein, réduit, enfant, abonné, invitation), son prix et son statut (valide ou annulé). Il appartient à une seule vente et donne accès à une seule séance ; une séance peut n'avoir vendu aucun billet.
- **RG7** – Un abonné est identifié par le numéro de sa carte « ALVERDAN Illimité » ; on connaît son nom, son prénom, son adresse électronique, sa date d'adhésion et, s'il a résilié, sa date de résiliation. Un billet au tarif abonné est réglé par une seule carte ; les autres billets ne le sont par aucune. Un nouvel abonné peut n'avoir encore utilisé sa carte pour aucun billet.
- **RG8** – Une privatisation (séminaire d'entreprise, anniversaire, projection privée) est identifiée par un numéro ; on connaît sa date, ses heures de début et de fin, le nom du client et son objet. Elle réserve une ou plusieurs salles d'un même cinéma ; une salle peut être privatisée plusieurs fois dans l'année, ou jamais. Pour chaque salle réservée, on enregistre le montant facturé.

Les tarifs, les canaux, les plateformes de réservation et les achats de confiserie ne sont pas à modéliser en entités.

### ANNEXE 2.2 – Les échanges avec les distributeurs et les plateformes de réservation (constats de M. Franck LESTOURNEL, responsable de la DSI, novembre 2027)

**A. Les déclarations d'entrées aux distributeurs**

- Chaque lundi, chaque cinéma déclare à chacun des distributeurs dont il a projeté les films les entrées et les recettes de la semaine écoulée. En 2026, les films de 60 distributeurs ont été programmés ; le réseau envoie environ 350 déclarations par semaine. Une part des recettes de billetterie, de l'ordre de la moitié, revient aux distributeurs : chaque déclaration a donc une conséquence financière.
- Chaque cinéma extrait les entrées de sa billetterie, les ressaisit dans un tableur au modèle demandé par chaque distributeur, puis l'envoie par courriel. Les modèles diffèrent : certains distributeurs veulent les entrées par séance, d'autres par jour ; certains veulent les invitations à part, d'autres non. Les directeurs de cinéma estiment ce travail à une demi-journée par cinéma et par semaine.
- **MORLAVINE Films** a contesté en septembre 2027 les déclarations de trois cinémas pour un grand film populaire : 800 entrées d'écart sur quatre semaines avec ses propres relevés. Le service de la programmation a mis trois semaines à retrouver l'origine de l'écart, des billets vendus en ligne comptés deux fois dans un cinéma racheté.
- **ESTRELON Distribution** relève que deux cinémas rachetés déclarent les entrées par jour et non par séance, et que les invitations sont comptées par certains cinémas et omises par d'autres.
- MORLAVINE Films demande à tous ses exploitants, d'ici 2029, **un échange automatique et normalisé** des entrées et des recettes, sans ressaisie, au moins une fois par jour.

**B. Les plateformes de réservation tierces**

- Deux plateformes de réservation, **SORTÉLIA** et **TICKORAL**, vendent des billets pour les séances des dix-huit cinémas, environ 3 % des billets du réseau. Chaque plateforme dispose d'un contingent fixe de 20 places par séance.
- Chaque matin, elles envoient à chaque cinéma un fichier de leurs ventes de la veille, chacune dans son format ; les équipes de caisse le ressaisissent dans la billetterie, comme des ventes en caisse.
- Entre janvier et octobre 2027, 45 séances ont été survendues, presque toutes un mercredi, un vendredi ou un samedi soir : environ 300 spectateurs ont été replacés dans une autre salle ou remboursés. À l'inverse, une plateforme affiche « complet » dès que son contingent est épuisé, alors que la salle a encore des places.

**C. Ce qui va changer**

La billetterie unique GUICHÈNE, déployée de mars à décembre 2028, enregistrera toutes les ventes des dix-huit cinémas en temps réel. Son éditeur indique qu'elle dispose d'interfaces de programmation (API) documentées pour échanger des données avec d'autres applications.

### ANNEXE 2.3 – La fréquentation de 2026 (tableaux et constats de M. Bastien GALLORET, contrôleur de gestion, octobre 2027, et position du directeur général délégué)

**A. Comment les chiffres sont produits**

- **Collecte** : chaque mois, M. GALLORET reçoit dix-huit extractions des billetteries, produites par les quatre logiciels, chacun dans son format, un fichier de l'agence pour les ventes du site et de l'application, et un fichier du fabricant des bornes.
- **Consolidation** : il copie ces fichiers dans un tableur, les met en forme et les consolide ; cela lui prend environ quatre jours par mois. Le tableau de fréquentation est envoyé au comité de direction vers le 20 du mois suivant.
- **Trois défauts** relevés en 2026 :
  1. *Des doublons* : dans les cinq cinémas rachetés, un billet acheté sur le site ou l'application, puis retiré en caisse, est enregistré une seconde fois par la billetterie ; il figure aussi dans le fichier de l'agence. Environ 30 000 billets ont été comptés deux fois en 2026.
  2. *Des invitations et des annulations comptées différemment* : onze cinémas comptent les invitations, environ 4 % des entrées, comme des entrées, sept ne les comptent pas ; les billets annulés et remboursés sont déduits par les cinémas historiques, mais pas par les cinémas rachetés.
  3. *Des films et des séances codés différemment* : chaque logiciel a ses propres codes de films ; un même film apparaît sous plusieurs titres (titre seul, titre suivi de « VF » ou de « VOST », titre abrégé) ; deux logiciels enregistrent l'heure des séances en texte libre (« 14h », « 14:00 », « AM »). M. GALLORET recode à la main environ 3 000 lignes chaque mois.
- **Autre limite** : la capacité des salles vient d'une liste établie en 2019, qui n'a pas été mise à jour après la rénovation de neuf salles.

**B. Taux d'occupation des séances de 2026 par créneau et par type de jour**

Le taux d'occupation rapporte les fauteuils occupés aux fauteuils offerts. Chiffres arrondis ; les parts et les taux sont donnés, aucun calcul n'est nécessaire. Chaque case donne le taux d'occupation, puis, entre parenthèses, la part de cette case dans l'ensemble des séances de 2026. Taux d'occupation de l'ensemble du réseau en 2026 : **18 %**.

| Créneau | Semaine (lundi, mardi, jeudi, vendredi) | Mercredi | Week-end | Ensemble |
|---|---|---|---|---|
| Matin (10 h – 13 h) | 3 % (6 %) | 16 % (2 %) | 20 % (4 %) | 11 % (12 %) |
| Après-midi (13 h – 18 h) | 10 % (24 %) | 24 % (6 %) | 30 % (13 %) | 18 % (43 %) |
| Début de soirée (18 h – 21 h) | 18 % (15 %) | 28 % (3 %) | 38 % (7 %) | 25 % (25 %) |
| Fin de soirée (21 h – minuit) | 9 % (11 %) | 16 % (3 %) | 24 % (6 %) | 15 % (20 %) |
| **Ensemble** | **11 % (56 %)** | **22 % (14 %)** | **29 % (30 %)** | **18 % (100 %)** |

Pendant les vacances scolaires, le taux d'occupation des matins de semaine atteint environ 6 %, contre 2 % hors vacances. Les séances du matin du mercredi et du week-end projettent surtout des films pour enfants.

**C. Taux d'occupation par format et par type de film (chiffres arrondis)**

| Format | Part des séances | Part des spectateurs | Taux d'occupation |
|---|---|---|---|
| Standard (138 salles) | 92 % | 81 % | 16 % |
| Premium (12 salles) | 8 % | 19 % | 43 % ; 85 % le samedi en début de soirée |

| Type de film | Part des séances | Part des spectateurs | Taux d'occupation |
|---|---|---|---|
| Grand film populaire | 40 % | 55 % | 25 % |
| Film d'auteur | 33 % | 16 % | 9 % |
| Film pour enfants | 25 % | 22 % | 16 % ; 30 % le mercredi et le week-end, 6 % en semaine hors vacances scolaires |
| Événement (avant-première, retransmission d'opéra, de concert ou de match) | 2 % | 6 % | 55 % |

Les événements sont décidés cinéma par cinéma ; en 2026, onze cinémas en ont organisé, sept aucun.

**D. Part des billets vendus par canal en 2026**

| Canal | Caisse | Site web | Application | Bornes | Total |
|---|---|---|---|---|---|
| Part des billets | 65 % | 15 % | 10 % | 10 % | 100 % |

Les billets vendus par SORTÉLIA et TICKORAL, ressaisis en caisse, sont comptés dans la caisse. Pour les séances du samedi soir, la part des billets vendus en ligne ou sur borne atteint 50 %.

**E. La position du directeur général délégué (comité de direction du 9 novembre 2027)**

M. Régis CALMONDE : « Les séances du matin sont vides. Il faut les supprimer dans les dix-huit cinémas dès janvier : nous économiserons du personnel et de l'énergie. »

### ANNEXE 2.4 – Les données des abonnés (note de Mme Laetitia BRONVILLE, directrice du marketing et de la relation avec les spectateurs, novembre 2027)

**A. Ce que nous savons de nos abonnés**

- **Les abonnés** : 38 000 abonnés à « ALVERDAN Illimité » à la fin de 2026, suivis dans quatre fichiers, un par logiciel de billetterie.
- **À l'adhésion**, nous recueillons : nom, prénom, date de naissance, adresse postale, adresse électronique, téléphone, photo (imprimée sur la carte), coordonnées bancaires pour le prélèvement mensuel ; un questionnaire facultatif demande aussi le nombre et l'âge des enfants, la profession et les genres de films préférés.
- **À chaque passage**, la billetterie enregistre le film, le cinéma, la date et l'heure de la séance ; depuis 2025, la remise de 10 % en confiserie s'obtient en présentant la carte, et les achats correspondants sont copiés chaque mois dans le fichier des abonnés.
- **La conservation** : rien n'est jamais supprimé. Les fichiers contiennent aussi environ 25 000 anciens abonnés, dont certains ont résilié en 2012, avec leurs coordonnées bancaires et leur historique.
- **Les copies** : chaque mois, l'ensemble des fichiers, historiques compris, est copié dans un outil d'envoi de courriels en ligne, souscrit par mon service en 2024 sans passer par la DSI, alors qu'il ne sert qu'à envoyer la lettre mensuelle, la même pour tous. Trois directeurs de cinéma exportent en outre la liste de leurs abonnés dans un tableur pour leurs invitations locales.
- **Les désinscriptions** : un abonné qui se désinscrit de la lettre dans l'outil d'envoi est réinscrit à la copie suivante, car la désinscription n'est pas reportée dans les billetteries ; nous avons reçu 40 réclamations en 2027.
- **La responsabilité** : personne n'est désigné comme responsable de ces données ; le registre des traitements tenu par la DSI date de 2019 et ne mentionne ni l'outil d'envoi ni la confiserie.
- **L'usage** : nous n'exploitons pas les historiques ; nous ne savons pas proposer à un abonné un film qui lui corresponde.

**B. Deux propositions reçues en octobre 2027**

- **MORLAVINE Films**, distributeur, propose d'acheter chaque mois les profils des abonnés (âge, ville, films vus, horaires de venue, adresse électronique) pour cibler ses campagnes de lancement sur les réseaux sociaux : 2 € par abonné et par an, soit 76 k€ par an.
- **AUDIVANE Médias**, régie publicitaire, propose d'insérer dans l'application de réservation un module qui suit les écrans consultés et les films réservés par chaque utilisateur, rapproche ces données de l'historique des abonnés et affiche des publicités ciblées pour des annonceurs (restaurants, automobiles, opérateurs de téléphonie). Les données recueillies par le module seraient conservées par la régie. Elle garantit 150 k€ par an, puis la moitié des recettes au-delà.

**C. Les positions**

- **Mme BRONVILLE** : « Nos abonnés sont notre meilleur atout face aux plateformes de vidéo à la demande. Avant de vendre quoi que ce soit, je voudrais m'en servir pour leur proposer les bons films. »
- **M. Hervé MAUGENDRE, directeur administratif et financier** : « 76 k€ d'un côté, au moins 150 k€ de l'autre : ce sont des recettes sans dépense. »

### ANNEXE 2.5 – Les bornes de vente automatiques (note de M. Bastien GALLORET, contrôleur de gestion, octobre 2027)

**A. Le parc et les coûts suivis**

Quarante bornes, achetées en 2023, sont installées dans dix cinémas, quatre par cinéma : huit cinémas historiques et deux cinémas rachetés. Ces dix cinémas accueillent environ 60 % des spectateurs du réseau. En 2026, les bornes ont vendu environ 620 000 billets, soit 10 % des billets du réseau et environ un sixième des billets dans les cinémas équipés. Les ventes par borne vont d'environ 5 000 billets par an dans le cinéma le moins fréquenté à environ 30 000 à Varendol.

Coûts annuels suivis, en milliers d'euros (sommes rondes) :

| Poste | Contenu | Montant annuel |
|---|---|---|
| Achat | 40 bornes à 10 k€, soit 400 k€, pour une durée d'usage de cinq ans | 80 k€ |
| Logiciel des bornes | abonnement annuel à l'éditeur du logiciel de vente | 40 k€ |
| Maintenance | contrat avec le fabricant (pièces et interventions) | 30 k€ |
| Consommables et paiement | papier des billets, location et frais des terminaux de paiement | 20 k€ |
| Connexion | liaisons des bornes avec la billetterie et la banque | 10 k€ |
| Support de la DSI | temps de la DSI (installation, mises à jour, dépannage à distance) | 20 k€ |
| **Total** | | **200 k€** |

**B. Ce qui ne figure nulle part**

- Les agents d'accueil aident les spectateurs qui n'y arrivent pas aux bornes, surtout les soirs d'affluence : les directeurs de cinéma estiment ce temps à environ 2 000 heures par an pour les dix cinémas, soit environ 30 k€.
- En 2026, les bornes ont connu 150 pannes, dont une sur trois un mercredi, un vendredi ou un samedi soir. Pendant une panne, les files se reportent sur les caisses : les directeurs ouvrent alors une caisse de plus, soit environ 10 k€ de temps de caissiers sur l'année. Certains spectateurs renoncent et repartent ; personne ne sait combien.
- Les projectionnistes-techniciens redémarrent souvent eux-mêmes une borne bloquée ; ce temps n'est pas compté.

**C. Le suivi des dépenses du système d'information**

- Toutes les dépenses du système d'information, 2,3 M€ en 2026, sont suivies au siège dans un seul budget, géré par la DSI et présenté par nature (matériel, logiciels, prestations, personnel de la DSI, télécommunications). Aucune dépense n'est imputée aux cinémas : un directeur de cinéma ne sait pas ce que coûtent les bornes, les caisses ou les postes de son cinéma.
- Le directeur général délégué propose d'équiper les huit autres cinémas (cinq historiques et trois rachetés, plus petits) de 32 bornes, quatre par cinéma, soit un achat de 320 k€.

**D. Les positions**

- **M. Julien PORVELLEC, directeur d'un cinéma historique** : « Les bornes ne coûtent rien à mon cinéma. J'en voudrais deux de plus. »
- **M. Hervé MAUGENDRE, directeur administratif et financier** : « Le comité stratégique me demande ce que coûte un billet vendu selon le canal. Je ne sais pas répondre. »
- **M. Franck LESTOURNEL, responsable de la DSI** : « Si l'on impute les coûts du système d'information aux cinémas, je passerai mon temps à justifier des factures internes. »

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Interopérabilité | notions de cours | capacité de systèmes différents à échanger des données et à les utiliser sans ressaisie ; elle se joue sur plusieurs plans : technique (une interface de programmation, ou API, permet à une application d'interroger une autre application ou de lui transmettre des données), syntaxique (un format commun, de préférence ouvert, c'est-à-dire dont la spécification est publique et utilisable sans dépendre d'un éditeur), sémantique (les mêmes données ont le même sens pour tous) et organisationnel (responsabilités, fréquence, traitement des écarts) |
| Chaîne de traitement et analyse des données | notions de cours | collecte, nettoyage (doublons, valeurs manquantes, incohérences), structuration (par exemple dans un entrepôt de données organisé en faits et en dimensions), analyse, restitution ; une moyenne peut masquer des écarts entre sous-groupes ; une corrélation n'est pas une causalité |
| Cycle de vie des données | notions de cours | création, stockage, usage, archivage, suppression ; pour chaque donnée, une durée de conservation et un sort final |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées ; lorsqu'un traitement repose sur le consentement de la personne, celui-ci est libre, spécifique, éclairé et univoque, et il peut être retiré à tout moment ; une personne peut s'opposer à tout moment à l'utilisation de ses données à des fins de prospection ; aucune analyse juridique n'est attendue |
| Valeur et monétisation des données | notions de cours | une donnée a une valeur d'usage (ce qu'elle permet de décider ou de produire) et une valeur d'échange (ce qu'un tiers serait prêt à donner pour l'obtenir) ; la monétisation est directe (vente, location ou mise à disposition contre rémunération) ou indirecte (meilleures décisions, nouveaux services) ; elle s'apprécie au regard du modèle économique, de l'éthique et de la confiance des personnes |
| Contrôle de gestion du système d'information | notions de cours | coût complet : coûts directs, coûts indirects et coûts cachés (temps des utilisateurs, indisponibilités, travail reporté sur d'autres équipes) ; centre de responsabilité : centre de coûts (son responsable répond des coûts qu'il maîtrise), centre de profit (son responsable répond de ses recettes et de ses coûts) ; imputation ou refacturation interne des coûts du système d'information aux entités qui les consomment, au moyen d'inducteurs (nombre de postes, de billets vendus, de demandes de support) |

### Travail à faire

« Écrans 2030 » veut retrouver 7 millions de spectateurs et vendre 60 % des billets en ligne ou sur borne. Or la programmation décide sans connaître l'occupation de ses salles, les déclarations aux distributeurs et les ventes des plateformes sont ressaisies à la main, la fréquentation est consolidée dans un tableur, les données des abonnés sont conservées sans limite et convoitées par des partenaires, et personne ne sait ce que coûtent les bornes. Mme ALVERDAN vous demande de modéliser les données des séances et des ventes, d'organiser les échanges avec les distributeurs et les plateformes, d'analyser l'occupation des salles, d'encadrer les données des abonnés et leur valorisation, puis de rendre lisibles les coûts de la vente sur borne. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Les séances et les ventes (2,5 points)**

a) À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des séances et des ventes, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez.

b) Montrez comment ce modèle permet de répondre au besoin de Mme MARCASSOL, puis indiquez une condition pour que le taux d'occupation obtenu soit fiable. Aucune requête n'est attendue.

**2.2 – Les échanges avec les distributeurs et les plateformes (1,5 point)**

Après avoir défini l'interopérabilité, analysez, à partir de l'annexe 2.2, trois défauts des échanges avec les distributeurs et les plateformes de réservation, en rattachant chacun à un plan de l'interopérabilité, puis proposez une solution d'interopérabilité pour chacun des deux types de partenaires : interface, format, fréquence et organisation. Le fonctionnement technique des échanges n'est pas à détailler, et aucune réglementation des déclarations d'entrées n'est à mobiliser.

**2.3 – L'occupation des salles (4 points)**

a) Décrivez, à partir de l'annexe 2.3 A, la chaîne de traitement des données de fréquentation qui devrait remplacer la consolidation mensuelle, de la collecte à la restitution, puis proposez une règle de nettoyage pour chacun de trois défauts que vous relevez.

b) Formulez, à partir des tableaux de l'annexe 2.3, trois constats sur l'occupation, chacun tiré du croisement d'au moins deux informations et relié à une décision de programmation, puis appréciez l'affirmation de M. CALMONDE. Aucun calcul statistique n'est attendu.

c) Indiquez la représentation visuelle la plus adaptée pour montrer au comité de direction où se trouvent les fauteuils vides, et formulez en cinq lignes au plus le diagnostic que vous lui présenteriez.

**2.4 – Les données des abonnés (2 points)**

a) Décrivez, à partir de l'annexe 2.4, le cycle de vie des données des abonnés, de la collecte à la suppression, et relevez trois manquements aux principes du RGPD rappelés dans l'annexe 2.6.

b) Appréciez les deux propositions reçues au regard de la valeur de ces données pour CINÉMAS ALVERDAN, de l'éthique et de la confiance des abonnés, puis indiquez pour chacune votre réponse et les conditions qui la rendraient acceptable. Aucune analyse juridique et aucun calcul de valeur ne sont attendus.

**2.5 – Le coût des bornes et le contrôle de gestion du système d'information (3 points)**

a) Présentez, à partir de l'annexe 2.5, le coût complet annuel des quarante bornes, en distinguant les coûts suivis et les coûts cachés, puis indiquez ce qu'il faut prendre en compte avant d'équiper les huit autres cinémas et donnez votre avis sur ce projet. Aucun calcul actualisé et aucun chiffrage du projet ne sont attendus.

b) Proposez les principes d'un contrôle de gestion du système d'information pour le réseau : les centres de responsabilité, l'imputation des coûts du système d'information entre le siège et les cinémas, avec ses inducteurs, et l'intérêt de cette imputation, en répondant à M. LESTOURNEL. Proposez enfin un indicateur du coût de la vente sur borne, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts et aucune écriture ne sont attendues.
