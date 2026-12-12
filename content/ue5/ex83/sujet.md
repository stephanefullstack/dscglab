# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 83

**DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES DES ŒUVRES ET DES ÉCOUTES, ET PILOTER LE COÛT DU SI (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 28, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2028. VOXARIANE est une société civile créée en 1998 à Ravelnay, une grande ville de l'Ouest. Organisme de gestion collective, elle gère les droits de 38 000 auteurs d'œuvres sonores, qui en sont les associés : auteurs de fictions et de documentaires sonores, de podcasts et de livres audio, adaptateurs et traducteurs. Elle perçoit les droits auprès des radios, des plateformes d'écoute en ligne, des éditeurs de livres audio et de sociétés sœurs étrangères, identifie les œuvres écoutées, puis répartit les sommes aux auteurs quatre fois par an, après une retenue pour frais de gestion. En 2027, VOXARIANE a perçu 220 M€ de droits, traité 6 milliards de lignes d'écoute déclarées et employé 210 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Cap Écoute 2031 », adopté en décembre 2027, fixe quatre objectifs. Le premier est de porter de 80 % à 95 % la part des écoutes identifiées automatiquement et de répartir les droits trois mois après l'écoute, contre neuf aujourd'hui. Le deuxième est de ramener le taux de frais de gestion de 10 % à 8 % des droits perçus. Le troisième est d'offrir aux auteurs un portail unique pour déclarer leurs œuvres, suivre leurs écoutes et recevoir leurs droits. Le quatrième est de réduire l'empreinte environnementale du numérique et de mieux protéger les données et les versements. Le système d'information reste ancien : une application de gestion des droits développée en interne en 2003, un moteur d'identification des écoutes, un portail des membres, un progiciel de gestion financière et de nombreux tableurs.

Vous êtes directeur (directrice) de la transformation numérique et des données de VOXARIANE depuis janvier 2028, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la directrice générale, Mme Héloïse MARCAVEL. Elle vous demande trois travaux : aligner le système d'information sur « Cap Écoute 2031 » et conduire la refonte de la répartition (dossier 1) ; organiser, analyser et valoriser les données des œuvres et des écoutes, et piloter le coût du SI (dossier 2) ; sécuriser les versements aux auteurs et rendre plus sobre le traitement des écoutes (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de VOXARIANE et chiffres clés

VOXARIANE est une société civile créée en 1998 à Ravelnay, une grande ville de l'Ouest, où se trouvent son siège et sa salle informatique. Organisme de gestion collective, elle gère pour le compte de ses associés, les auteurs, les droits dus lorsque leurs œuvres sonores sont diffusées ou écoutées. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**La gestion collective en quelques lignes**

| Étape | Ce que fait VOXARIANE |
|---|---|
| Percevoir | elle autorise les radios, les plateformes d'écoute en ligne et les éditeurs de livres audio à exploiter les œuvres de son répertoire et perçoit auprès d'eux les droits prévus par les contrats ; elle perçoit aussi les droits collectés à l'étranger par des sociétés sœurs pour les œuvres de ses auteurs |
| Identifier | les utilisateurs (radios, plateformes, éditeurs) déclarent les œuvres diffusées ou écoutées sous forme de lignes d'écoute ; VOXARIANE rapproche chaque ligne d'une œuvre de son répertoire pour savoir à quels auteurs revient le droit |
| Répartir | quatre fois par an, elle calcule la part de chaque auteur selon les règles de répartition votées par l'assemblée générale, retient les frais de gestion, verse les droits et adresse à chaque auteur un relevé |

**Les auteurs et le répertoire**

| Donnée | Valeur |
|---|---|
| Auteurs associés | 38 000 : environ 15 000 auteurs de podcasts, 12 000 auteurs de fictions et de documentaires sonores, 7 000 auteurs de livres audio, 4 000 adaptateurs et traducteurs |
| Répertoire | 1,8 million d'œuvres déclarées par les auteurs |

**L'activité en 2027**

| Donnée | Valeur |
|---|---|
| Droits perçus | 220 M€ : plateformes d'écoute en ligne 110 M€ (50 %), radios 66 M€ (30 %), éditeurs de livres audio 22 M€ (10 %), sociétés sœurs étrangères 22 M€ (10 %) |
| Frais de gestion | 10 % des droits perçus, soit environ 22 M€, qui financent le fonctionnement de VOXARIANE |
| Répartitions | quatre par an, en mars, juin, septembre et décembre |
| Lignes d'écoute déclarées par les utilisateurs | 6 milliards |
| Part des écoutes identifiées automatiquement | 80 % |
| Délai moyen entre l'écoute et le versement des droits à l'auteur | neuf mois |
| Droits en attente d'identification à la fin de 2027 | environ 15 M€ |

**Les instances**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale des associés | les 38 000 auteurs ; elle se réunit chaque année en juin et vote notamment les règles de répartition |
| Conseil d'administration | 18 auteurs élus par l'assemblée générale ; il est présidé par M. Bastien CORVALENNE, auteur de documentaires sonores |
| Directrice générale | Mme Héloïse MARCAVEL ; elle dirige VOXARIANE et rend compte au conseil d'administration |
| Comité de direction | la directrice générale et les cinq directeurs (directrices) de l'organigramme ci-dessous ; il se réunit chaque semaine |

**L'effectif au 31/12/2027 (210 salariés)**

| Direction | Effectif |
|---|---|
| Direction générale (secrétariat général, juridique, communication) | 20 |
| Direction des perceptions | 35 |
| Direction de la documentation et des répartitions | 70 |
| Direction des relations avec les auteurs | 30 |
| Direction administrative et financière | 25 |
| Direction de la transformation numérique et des données | 30, dont la direction des systèmes d'information (DSI) : 26 personnes |

Les dépenses du système d'information se sont élevées à environ 5 M€ en 2027.

**Organigramme simplifié (avril 2028)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | direction générale | Mme Héloïse MARCAVEL, directrice générale |
| Directrice générale | direction des perceptions (relations avec les radios, les plateformes, les éditeurs et les sociétés sœurs) | M. Fabrice LANTHERMOZ |
| Directrice générale | direction de la documentation et des répartitions | Mme Sophie BRESSOLIAC |
| Directrice générale | direction des relations avec les auteurs | Mme Camille ORVENNES |
| Directrice générale | direction administrative et financière | M. Pascal TRÉMOUVILLE |
| Directrice générale | direction de la transformation numérique et des données | vous, depuis janvier 2028 ; sous votre autorité, la DSI (26 personnes), dirigée par M. Julien CASTELBRUNE, responsable de la DSI |

**Le système d'information en quelques lignes**

- **Application de gestion des droits** : développée en interne en 2003 ; elle gère les membres, les œuvres, les contrats avec les utilisateurs et le calcul de la répartition ; elle est maintenue par une petite équipe, dont deux développeurs partent à la retraite en 2029.
- **Moteur d'identification des écoutes** : il rapproche les lignes d'écoute déclarées du répertoire ; les traitements de masse sont exécutés chez un hébergeur en nuage.
- **Portail des membres et application mobile** : déclaration des œuvres, relevés de droits, coordonnées bancaires des auteurs.
- **Progiciel de gestion financière** : versements aux auteurs et comptabilité.
- **Échanges avec l'extérieur** : fichiers échangés avec les utilisateurs et les sociétés sœurs.
- **Autres** : une salle informatique au siège ; de nombreux tableurs.
- **Projet** : refonte du moteur de répartition, préparée avec l'ESN QUERVANT Numérique.

**Le plan « Cap Écoute 2031 » (décembre 2027)**

1. Porter de 80 % à 95 % la part des écoutes identifiées automatiquement et verser les droits trois mois après l'écoute, contre neuf mois en 2027.
2. Ramener le taux de frais de gestion de 10 % à 8 % des droits perçus.
3. Offrir aux auteurs un portail unique pour déclarer leurs œuvres, suivre leurs écoutes et recevoir leurs droits.
4. Réduire l'empreinte environnementale du numérique et mieux protéger les données et les versements.

### ANNEXE 2.1 – Les œuvres, les auteurs et les échanges (note de Mme Sophie BRESSOLIAC, directrice de la documentation et des répartitions, et extraits de l'application de gestion des droits, février 2028)

**A. Note de la directrice de la documentation et des répartitions**

- **Les œuvres** : chaque déclaration d'une œuvre crée une fiche dans l'application de gestion des droits. 60 % des déclarations arrivent par le portail des membres ; les autres, par formulaire papier ou par courriel, sont saisies par la documentation. Aucune recherche n'est faite avant la création : une œuvre déjà déclarée sous un autre titre, ou par un autre de ses auteurs, reçoit une nouvelle fiche. Sur 2 000 fiches créées en 2027 et examinées une à une, 6 % concernaient une œuvre déjà présente dans le répertoire.
- **Les auteurs** : VOXARIANE compte 38 000 associés, mais l'application contient 41 500 fiches d'auteurs. Des auteurs sont inscrits deux fois, sous leur pseudonyme et sous leur nom civil, avec deux numéros d'associé : leurs droits et leurs relevés sont partagés entre les deux fiches.
- **Les parts des coauteurs** : chaque fiche d'œuvre indique la part de chaque coauteur dans les droits. L'application accepte une somme des parts différente de 100 % ; environ 30 000 œuvres sont dans ce cas. Quand la somme dépasse 100 %, la documentation bloque les droits de l'œuvre jusqu'à l'accord des coauteurs ; quand elle est inférieure, le reliquat reste en attente.
- **L'identifiant international** : un identifiant international normalisé, attribué à chaque œuvre par une agence internationale, permet à tous les acteurs de la désigner sans ambiguïté. Sur les fiches de VOXARIANE, ce champ est facultatif ; il est renseigné pour 45 % des œuvres du répertoire, surtout les plus récentes.
- **Qui fait quoi** : une fiche d'œuvre ou d'auteur peut être créée ou modifiée par la documentation, par la direction des relations avec les auteurs et par l'auteur lui-même sur le portail. La procédure de déclaration, écrite en 2024, décrit le circuit de réception et de saisie et les informations obligatoires, que le portail contrôle ; mais aucune règle ne dit quelle information fait foi quand ces trois sources divergent, ni comment reconnaître une œuvre ou un auteur déjà inscrits, et rien ne contrôle la cohérence d'une fiche (doublons, somme des parts). Les fiches sont corrigées au fil des réclamations des auteurs. Personne n'est désigné comme responsable des données des œuvres et des auteurs.

**B. Extraits de l'application de gestion des droits (les auteurs sont désignés par leur numéro)**

| Fiche | Titre déclaré | Genre déclaré | Déclarée le | Par | Auteurs et parts | Identifiant international |
|---|---|---|---|---|---|---|
| Œ-0412387 | La Maison des marées | fiction sonore | 14/03/2019 | une autrice, sur le portail | A-10233 : 60 % ; A-20871 : 40 % | non renseigné |
| Œ-1167204 | Maison des marées (La), épisodes 1 à 6 | fiction sonore | 02/09/2021 | un adaptateur, par courriel | A-20871 : 50 % ; A-10233 : 50 % | non renseigné |
| Œ-1590066 | LA MAISON DES MAREES | podcast | 11/01/2025 | une autrice, sur le portail | A-31560 : 60 % ; A-20871 : 40 % | renseigné |
| Œ-0987551 | Les Voix du canal | documentaire sonore | 05/06/2017 | un auteur, par formulaire papier | A-08812 : 50 % ; A-15403 : 30 % ; A-27719 : 30 % | non renseigné |

Les fiches A-10233 et A-31560 désignent la même autrice, inscrite sous son nom civil en 2019, puis sous son pseudonyme en 2025. Les trois premières fiches désignent la même œuvre.

**C. Les déclarations d'écoute et les échanges avec les partenaires**

| Partenaires | Nombre | Ce qu'ils transmettent | Forme | Fréquence |
|---|---|---|---|---|
| Plateformes d'écoute en ligne | 15 | lignes d'écoute : titre, auteur tel que la plateforme le connaît, durée écoutée, date, région de l'auditeur et code de l'abonné attribué par la plateforme | fichiers structurés, chacun selon le modèle propre à la plateforme ; deux des trois principales plateformes, qui représentent ensemble 35 % des droits perçus, proposent de transmettre leurs lignes par API | mensuelle |
| Radios | 60 | relevés des œuvres diffusées | tableurs ou fichiers à plat, chaque radio avec ses propres colonnes ; titres souvent abrégés, durée parfois absente | mensuelle |
| Éditeurs de livres audio | 25 | ventes et écoutes par titre | tableurs | mensuelle |
| Sociétés sœurs étrangères | 20 | droits perçus à l'étranger pour les œuvres des auteurs de VOXARIANE, avec le détail des œuvres ; en retour, VOXARIANE leur envoie les droits perçus en France pour leurs auteurs | fichiers, un format par société, échangés par messagerie | mensuelle |

- VOXARIANE ne publie aucun format de déclaration : elle accepte celui de chaque partenaire. La DSI maintient environ 120 programmes de conversion, un par format ; quand un partenaire change ses colonnes, le chargement de ses fichiers est bloqué jusqu'à la correction du programme (14 blocages en 2027, de 3 à 20 jours chacun).
- 30 % des lignes reçues portent l'identifiant international de l'œuvre ; les autres sont rapprochées du répertoire par le titre, le nom de l'auteur et la durée.
- Les erreurs relevées au chargement sont signalées aux partenaires par courriel, sans suivi ; aucun partenaire ne reçoit de compte rendu de ce qui a été identifié dans ses fichiers.
- Les sociétés sœurs reçoivent chaque mois un fichier du répertoire de VOXARIANE dans le format que chacune a demandé ; une même œuvre y porte parfois des titres différents d'un fichier à l'autre.

### ANNEXE 2.2 – L'identification des écoutes de 2024 à 2027 (note et tableaux de Mme Maëlle QUINSOLAT, responsable des données à la direction de la transformation numérique et des données, mars 2028)

**A. Note de la responsable des données**

- **Définitions** : une ligne d'écoute est identifiée automatiquement quand le moteur d'identification la rapproche d'une seule œuvre du répertoire, sans intervention humaine. Les autres lignes sont traitées à la main ou restent en attente ; leurs droits sont mis en attente d'identification.
- **Deux mesures différentes** : le taux d'identification se mesure en lignes ; les droits en attente se mesurent en euros. Une ligne d'écoute d'une plateforme rapporte en moyenne beaucoup moins qu'une ligne de radio ou de livre audio.
- **Les données** : les taux viennent du moteur d'identification, les droits en attente de l'application de gestion des droits ; j'ai fait les regroupements. L'ancienneté d'une œuvre est l'année de sa déclaration à VOXARIANE. Pour les regroupements par genre, par ancienneté et par identifiant, une ligne non identifiée automatiquement est classée d'après l'œuvre à laquelle elle a été rattachée ensuite à la main ou, si elle reste en attente, d'après l'œuvre la plus probable proposée par le moteur : ce classement est approché. Une ligne peut porter sur une œuvre dont l'identifiant international est renseigné dans le répertoire sans porter elle-même cet identifiant : 30 % des lignes reçues le portent (annexe 2.1).
- **Les limites** : le moteur ne conserve le détail des lignes que douze mois, si bien que les taux de 2024 à 2026 viennent des rapports annuels ; les règles de rapprochement ont été modifiées plusieurs fois depuis 2024 ; le genre est celui que l'auteur a déclaré, et certains podcasts sont déclarés comme des fictions sonores.
- **La question de la directrice générale** (comité de direction du 6 mars 2028) : Mme MARCAVEL demande : « Où agir en priorité pour atteindre 95 % ? »
- **L'affirmation du directeur des perceptions** (même séance) : M. Fabrice LANTHERMOZ déclare : « Ce sont les podcasts qui font baisser le taux : leur nombre explose et ils sont mal déclarés. Concentrons nos moyens sur eux. »

**B. L'évolution de 2024 à 2027**

| Année | 2024 | 2025 | 2026 | 2027 |
|---|---|---|---|---|
| Lignes d'écoute déclarées | 3 milliards | 4 milliards | 5 milliards | 6 milliards |
| Part des lignes identifiées automatiquement | 78 % | 79 % | 79 % | 80 % |
| Droits en attente d'identification en fin d'année | 10 M€ | 12 M€ | 13 M€ | 15 M€ |

**C. L'identification par regroupement (chiffres arrondis)**

Lecture : en 2027, les lignes des plateformes représentent 80 % des lignes déclarées ; 82 % d'entre elles ont été identifiées automatiquement, contre 80 % en 2024 ; sur 100 lignes non identifiées en 2027, 72 venaient des plateformes ; 7 M€ de droits issus des plateformes restaient en attente à la fin de 2027. Les parts et les montants sont donnés : aucun calcul n'est nécessaire.

| Regroupement | Part des lignes déclarées en 2027 | Taux d'identification automatique en 2024 | Taux d'identification automatique en 2027 | Part des lignes non identifiées en 2027 | Droits en attente fin 2027 |
|---|---|---|---|---|---|
| **Ensemble** | **100 %** | **78 %** | **80 %** | **100 %** | **15 M€** |
| *Par source* | | | | | |
| Plateformes d'écoute en ligne | 80 % | 80 % | 82 % | 72 % | 7 M€ |
| Radios | 5 % | 88 % | 88 % | 3 % | 2 M€ |
| Éditeurs de livres audio | 10 % | 70 % | 70 % | 15 % | 3 M€ |
| Sociétés sœurs étrangères | 5 % | 62 % | 60 % | 10 % | 3 M€ |
| *Par genre* | | | | | |
| Fictions sonores | 15 % | 87 % | 88 % | 9 % | 3 M€ |
| Documentaires sonores | 10 % | 85 % | 86 % | 7 % | 2 M€ |
| Podcasts | 60 % (30 % en 2024) | 70 % | 79 % | 63 % | 4 M€ |
| Livres audio | 15 % | 70 % | 72 % | 21 % | 6 M€ |
| *Par ancienneté de l'œuvre* | | | | | |
| Déclarées de 1998 à 2009 | 20 % | 70 % | 68 % | 32 % | 6 M€ |
| Déclarées de 2010 à 2019 | 30 % | 78 % | 78 % | 33 % | 4 M€ |
| Déclarées de 2020 à 2024 | 30 % | 86 % | 88 % | 18 % | 2 M€ |
| Déclarées de 2025 à 2027 | 20 % | — | 83 % | 17 % | 3 M€ |
| *Par identifiant international de l'œuvre* | | | | | |
| Œuvre dont l'identifiant international est renseigné dans le répertoire (45 % des œuvres) | 65 % | 92 % | 93 % | 23 % | 3 M€ |
| Œuvre sans identifiant international dans le répertoire (55 % des œuvres) | 35 % | 60 % | 56 % | 77 % | 12 M€ |

Les œuvres déclarées de 2025 à 2027 n'existaient pas en 2024. Une partie d'entre elles est écoutée avant d'avoir été déclarée par ses auteurs.

**D. Le graphique présenté au conseil d'administration de mars 2028**

Le graphique est un secteur (« camembert ») en trois dimensions, de douze parts de couleurs différentes : une part pour chacune des quatre sources, des quatre genres et des quatre tranches d'ancienneté du tableau C, proportionnelle aux droits en attente. Il n'a ni titre, ni unité, ni date ; une légende, en bas, reprend les douze libellés. Le taux d'identification n'y figure pas. Un administrateur a demandé : « Pourquoi 45 millions d'euros en attente, alors qu'on nous en annonce 15 ? »

### ANNEXE 2.3 – Les demandes sur les données et leur conservation (deux courriels reçus en février 2028 et note de M. Julien CASTELBRUNE, responsable de la DSI, mars 2028)

**A. Courriel de PERVENOR Études, institut d'études**

« Nous souhaitons acheter à VOXARIANE un baromètre mensuel des écoutes de podcasts, de fictions et de livres audio, par genre et par région. L'idéal serait de recevoir chaque mois le fichier détaillé de vos lignes d'écoute (date, heure, œuvre, genre, plateforme, région de l'auditeur et code de l'abonné attribué par la plateforme), que nous agrégerions nous-mêmes. Nous proposons 150 000 € par an pour une licence exclusive de trois ans. Nous revendrions le baromètre aux annonceurs et aux médias. »

**B. Courriel de SONARELLE, l'une des trois principales plateformes d'écoute en ligne**

« Nous souhaitons proposer aux auteurs de podcasts un contrat de rémunération directe, payée chaque mois. Merci de nous transmettre la liste des auteurs de podcasts de votre répertoire écoutés sur notre plateforme, avec leur nom, leur adresse électronique et leur numéro de téléphone. »

**C. Note du responsable de la DSI**

- **Les lignes d'écoute** portent la région de l'auditeur et le code d'abonné attribué par la plateforme, qui remplace le nom de l'abonné. Les contrats signés avec les plateformes prévoient que leurs déclarations servent exclusivement à la perception et à la répartition des droits.
- **Les relevés de répartition** de chaque auteur sont conservés depuis 1998 dans l'application de gestion des droits ; depuis 2010, ils sont aussi copiés à chaque répartition dans des tableurs, déposés dans un dossier partagé ouvert à toute la direction de la documentation et des répartitions. Les **pièces des versements** (ordres de versement et justificatifs) sont conservées sans limite dans le progiciel de gestion financière et en copie dans ces tableurs.
- **Les auteurs décédés** : l'application compte environ 2 500 fiches d'auteurs décédés ; pour 1 500 d'entre eux, aucun droit n'est plus versé depuis plus de cinq ans. Leur adresse, leur téléphone et leur courriel restent dans l'application et dans les tableurs.
- **Les durées** : aucune durée de conservation n'est appliquée et aucun tableau des durées n'existe. Le registre des traitements, tenu par le délégué à la protection des données, juriste au secrétariat général, ne mentionne ni les tableurs ni les durées. Le délégué n'a été consulté sur aucune des deux demandes.
- **Les durées fixées en 2027** : la direction administrative et financière et le secrétariat général ont fixé, à partir des obligations et des besoins de VOXARIANE, des durées qui ne sont pas encore appliquées : relevés de répartition consultables par l'auteur sur le portail pendant cinq ans, puis conservés jusqu'à dix ans après la répartition, durée nécessaire aux régularisations ; pièces des versements conservées dix ans après le versement ; coordonnées d'un auteur décédé supprimées cinq ans après le dernier versement de droits, son identité restant attachée à ses œuvres.
- **L'avis du responsable de la DSI** : « Tout garder ne coûte presque rien : le stockage n'est pas cher. »

**D. Les positions**

- **M. Fabrice LANTHERMOZ, directeur des perceptions** : « 150 000 € par an, c'est bon pour notre taux de frais de gestion. Et refuser SONARELLE, c'est fâcher une plateforme qui pèse lourd dans nos perceptions. »
- **Mme Camille ORVENNES, directrice des relations avec les auteurs** : « Les auteurs nous confient leurs données pour toucher leurs droits, pas pour être démarchés. »

### ANNEXE 2.4 – Ce que coûte le système d'information (note de M. Grégoire TAVELLIN, contrôleur de gestion à la direction administrative et financière, mars 2028)

**A. Les dépenses du système d'information en 2027 (en milliers d'euros, sommes rondes)**

| Poste | Contenu | Montant |
|---|---|---|
| Personnel de la DSI | 26 personnes : exploitation, support, maintenance de l'application de 2003, du moteur d'identification et du portail | 2 100 |
| Hébergement des traitements de masse | traitements du moteur d'identification chez l'hébergeur en nuage, facturés selon les volumes de lignes traitées (450 k€ en 2024) | 900 |
| Prestations de l'ESN | maintenance du portail des membres et de l'application mobile, petites évolutions de l'application de 2003 | 700 |
| Licences | progiciel de gestion financière (versements et comptabilité), bureautique et messagerie, outils de la DSI | 600 |
| Maintenance des matériels et des logiciels | salle informatique, serveurs, postes de travail | 400 |
| Matériel | renouvellement des postes et des serveurs | 300 |
| **Total** | | **5 000** |

**B. Note du contrôleur de gestion**

- Les dépenses du SI sont suivies par nature, dans un seul centre de coûts « informatique ». Elles ne sont imputées à aucune des missions de VOXARIANE : percevoir, identifier, répartir, et servir les auteurs (portail, relevés, réclamations). Le temps des équipes de la DSI n'est pas suivi par activité.
- Elles représentent près d'un quart des frais de gestion (5 M€ sur environ 22 M€). Le taux de frais de gestion, 10 % des droits perçus en 2027, n'est suivi que globalement, une fois par an ; personne ne sait quelle mission en consomme le plus, ni comment les coûts évolueront quand les lignes d'écoute continueront d'augmenter.
- Au conseil d'administration de mars 2028, les administrateurs ont demandé « ce que l'informatique coûte à chaque auteur ». L'un d'eux a fait le calcul : « 5 M€ pour 38 000 auteurs, environ 130 € par auteur et par an, alors que la moitié des auteurs perçoit moins de 300 € de droits par an. »

**C. Le tableau de bord du système d'information (créé en 2019, jamais revu)**

| Indicateur | Fréquence | Situation en 2028 |
|---|---|---|
| Taux de disponibilité de l'application de gestion des droits | mensuelle | calculé ; aucune cible |
| Nombre de demandes reçues par le support | mensuelle | calculé ; aucune cible |
| Taux d'occupation des disques de la salle informatique | mensuelle | calculé |
| Durée du traitement nocturne d'échange avec le portail | quotidienne | calculé |
| Nombre de fichiers d'écoute chargés | mensuelle | calculé |
| Charge du serveur de messagerie | mensuelle | plus calculé depuis 2022 (messagerie passée en service en ligne) |
| Nombre de pages imprimées | mensuelle | plus calculé depuis 2021 |
| Avancement du schéma directeur 2019-2022 | trimestrielle | plus calculé depuis 2023 |

Le tableau est envoyé chaque mois par courriel au comité de direction, sans commentaire. Il n'a jamais été présenté au conseil d'administration ni rapproché des objectifs de « Cap Écoute 2031 ».

### ANNEXE 2.5 – L'audit du traitement des écoutes non identifiées (notes de Mme Élodie MONTRAVELLE, auditrice interne, mission de janvier à mars 2028)

**A. La mission**

- **Demande** : le conseil d'administration a demandé cet audit en décembre 2027, inquiet de la hausse des droits en attente ; la directrice générale l'a confié à Mme MONTRAVELLE, seule auditrice interne de VOXARIANE, rattachée à la directrice générale. Avant 2026, Mme MONTRAVELLE a été gestionnaire pendant six ans à la direction de la documentation et des répartitions.
- **Périmètre** : du rejet d'une ligne par le moteur d'identification jusqu'à sa mise en répartition ou son maintien en attente ; opérations de 2027.
- **Méthode** : entretiens, observation de l'équipe d'identification manuelle, examen des journaux du moteur, sondage de 200 lots de lignes traités à la main.
- **Destinataire** : la note de synthèse sera présentée au conseil d'administration de mai 2028.
- **Suite** : une seconde phase, de mai à juillet 2028, doit vérifier l'exactitude des identifications manuelles et des droits répartis à partir d'elles.

**B. Les constats (notes brutes, dans l'ordre de la mission)**

1. Une équipe de huit gestionnaires de la documentation traite à la main les lignes non identifiées, lot par lot, dans l'ordre d'arrivée des fichiers, sans priorité selon les montants. Dans les 200 lots sondés, 70 % des lignes traitées valaient moins d'un centime chacune ; or 5 % des lignes non identifiées portent 60 % des droits en attente.
2. Une procédure écrite de l'identification manuelle, mise à jour en 2026, est connue et appliquée par l'équipe.
3. Toute identification manuelle portant sur plus de 500 € de droits est validée par un second gestionnaire ; la validation a été effective dans les 40 cas examinés.
4. Les règles de rapprochement du moteur ont été modifiées 35 fois en 2027 par deux analystes de la documentation, directement dans le paramétrage, sans demande écrite, sans validation et sans historique : il est impossible de savoir quelle règle s'appliquait lors d'une répartition donnée.
5. Ces deux analystes peuvent aussi valider des identifications manuelles.
6. Le montant des droits en attente est connu (15 M€), mais pas leur ancienneté ; aucune échéance de traitement n'est fixée. Le sondage a trouvé des lignes de 2023 toujours en attente.
7. Les identifications manuelles sont suivies dans un tableur partagé, modifiable par toute l'équipe, sans historique des modifications.
8. Les journaux du moteur ne sont conservés que douze mois par l'hébergeur : les traitements de 2026 n'ont pas pu être examinés.
9. Le taux d'identification automatique est mesuré chaque mois par utilisateur et analysé chaque trimestre en comité de documentation.

**C. Les réponses de la direction de la documentation et des répartitions**

- **Constat 1, contesté** par Mme BRESSOLIAC : « Traiter d'abord les gros montants, c'est oublier les petits auteurs de podcasts, dont chaque ligne vaut peu, mais qui sont les plus nombreux. »
- **Constat 4, contesté** par Mme BRESSOLIAC : « Chaque modification est discutée en réunion d'équipe ; il n'y a aucune anomalie. » L'auditrice précise qu'aucun compte rendu de ces réunions n'existe.

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | une donnée à caractère personnel est toute information se rapportant à une personne physique identifiée ou identifiable, directement ou indirectement ; les données des auteurs (identité, coordonnées) sont protégées ; les données sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; des données pseudonymisées (le nom remplacé par un code) restent des données personnelles ; aucune analyse juridique n'est attendue |
| Anonymisation | publication de l'autorité de contrôle française, 19/05/2020 | l'anonymisation rend impossible, en pratique et de façon irréversible, l'identification des personnes ; des données anonymisées ne sont plus des données personnelles ; elle s'apprécie selon trois critères : ne pas pouvoir isoler un individu, ne pas pouvoir relier des ensembles de données concernant un même individu, ne pas pouvoir en déduire de nouvelles informations sur un individu |
| Monétisation des données personnelles | publication de l'autorité de contrôle française, 17/11/2025 | une personne ne peut pas céder la propriété de ses données personnelles ni renoncer aux garanties dont elle bénéficie sur ces données |
| Archivage électronique | notion de cours ; NF Z42-013 (AFNOR) | l'archivage conserve, pour une durée définie, des documents figés, en garantissant leur intégrité, leur lisibilité dans le temps, leur traçabilité et leur confidentialité, puis organise leur sort final (destruction tracée ou conservation définitive) ; il se distingue du stockage, qui conserve des données vivantes, modifiables ; NF Z42-013 est une norme volontaire qui spécifie la conception et l'exploitation d'un système d'archivage électronique |

### Travail à faire

« Cap Écoute 2031 » veut porter à 95 % la part des écoutes identifiées automatiquement et ramener le taux de frais de gestion à 8 %. Or une même œuvre et un même auteur figurent plusieurs fois dans le répertoire, chaque partenaire transmet ses déclarations dans son propre format, la direction attribue la stagnation du taux aux podcasts sans analyse, deux demandes de données sont arrivées sans que personne ne sache qui en décide, le coût du SI n'est imputé à aucune mission, et un audit vient de relever des faiblesses dans le traitement des écoutes non identifiées. Mme MARCAVEL vous demande d'organiser le référentiel des œuvres et les échanges, d'analyser l'identification des écoutes, de répondre aux demandes sur les données et d'en organiser la conservation, de piloter le coût du SI, puis de rédiger la synthèse de l'audit pour le conseil d'administration. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Le référentiel des œuvres et les échanges (4 points)**

a) Analysez, à partir de l'annexe 2.1, trois défauts du référentiel des œuvres et des auteurs et leurs conséquences pour l'identification des écoutes et la répartition, puis proposez l'organisation cible de ce référentiel : identifiant unique, règles de cohérence et rôles. Aucun modèle de données n'est attendu.

b) Après avoir présenté l'apport des normes et des standards d'échange (XML, API, formats ouverts), recommandez une organisation des échanges avec les plateformes, les radios, les éditeurs de livres audio et les sociétés sœurs. Aucun schéma XML n'est à écrire, aucun développement n'est demandé et aucun standard propre à la profession n'est attendu.

**2.2 – L'identification des écoutes (4 points)**

a) Après avoir distingué les analyses descriptive, exploratoire et prédictive, indiquez celle qui convient pour répondre à la question de Mme MARCAVEL, en justifiant votre choix par les données dont dispose VOXARIANE.

b) Formulez, à partir des tableaux de l'annexe 2.2, trois constats sur l'identification des écoutes, chacun tiré du rapprochement d'au moins deux informations, puis appréciez l'affirmation de M. LANTHERMOZ. Aucun calcul statistique n'est attendu.

c) Relevez trois défauts du graphique présenté au conseil d'administration, puis proposez la représentation visuelle qui le remplacerait, en précisant le message qu'elle doit porter. Aucun outil n'est à citer.

**2.3 – Les demandes sur les données et leur conservation (2 points)**

Appréciez, à partir des annexes 2.3 et 2.6, les deux demandes reçues et la conservation actuelle des relevés de répartition, des pièces des versements et des données des auteurs décédés au regard des principes du RGPD et de l'archivage, puis recommandez une réponse à chacune des deux demandes et deux règles de conservation. Aucune analyse juridique n'est attendue.

**2.4 – Le coût du système d'information et son tableau de bord (2 points)**

a) Présentez, à partir de l'annexe 2.4, les fondamentaux du contrôle de gestion appliqués au SI de VOXARIANE : l'imputation des dépenses du SI aux missions et le lien avec le taux de frais de gestion ; indiquez à ce titre ce que vous répondez aux administrateurs. Aucun calcul de coût complet et aucune analyse d'écarts ne sont attendus.

b) Proposez trois améliorations du tableau de bord du SI de 2019, dont deux indicateurs nouveaux, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

**2.5 – L'audit du traitement des écoutes non identifiées (2 points)**

a) Rédigez, à l'attention du conseil d'administration, la note de synthèse de l'audit (20 lignes au maximum) : une appréciation d'ensemble et les points forts relevés, puis trois constats, regroupés à partir des notes de l'annexe 2.5 et hiérarchisés, chacun assorti du risque, de la recommandation, de son responsable et de son échéance. La note tient compte des deux constats contestés. La démarche de l'audit n'est pas demandée.

b) Présentez deux points de vigilance pour la seconde phase de la mission.
