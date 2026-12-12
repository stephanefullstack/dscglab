# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 28

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER LE SYSTÈME D'INFORMATION SUR « CAP ÉCOUTE 2031 » ET CONDUIRE LA REFONTE DE LA RÉPARTITION | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER, ANALYSER ET VALORISER LES DONNÉES DES ŒUVRES ET DES ÉCOUTES, ET PILOTER LE COÛT DU SI | 14 points | 1 h 03 |
| DOSSIER 3 | SÉCURISER LES VERSEMENTS AUX AUTEURS ET RENDRE PLUS SOBRE LE TRAITEMENT DES ÉCOUTES | 12 points | 54 min |

Le sujet comporte 16 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de VOXARIANE et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Ce qui change pour la gestion collective (extraits de « Cap Écoute 2031 » et note de M. Fabrice LANTHERMOZ, directeur des perceptions, février 2028) |
|  | Annexe 1.3 | La répartition de décembre 2027 (note de M. Julien CASTELBRUNE, responsable de la DSI, extraits du compte rendu du conseil d'administration et grille d'évaluation, janvier et février 2028) |
|  | Annexe 1.4 | L'architecture actuelle et les propositions de la jeune pousse TRAMÉLYS (schéma établi par la DSI et note de TRAMÉLYS, mars 2028) |
|  | Annexe 1.5 | La refonte du moteur de répartition (note de cadrage et propositions de l'ESN QUERVANT Numérique, mars 2028) |
|  | Annexe 1.6 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les œuvres, les auteurs et les échanges (note de Mme Sophie BRESSOLIAC, directrice de la documentation et des répartitions, et extraits de l'application de gestion des droits, février 2028) |
|  | Annexe 2.2 | L'identification des écoutes de 2024 à 2027 (note et tableaux de Mme Maëlle QUINSOLAT, responsable des données à la direction de la transformation numérique et des données, mars 2028) |
|  | Annexe 2.3 | Les demandes sur les données et leur conservation (deux courriels reçus en février 2028 et note de M. Julien CASTELBRUNE, responsable de la DSI, mars 2028) |
|  | Annexe 2.4 | Ce que coûte le système d'information (note de M. Grégoire TAVELLIN, contrôleur de gestion à la direction administrative et financière, mars 2028) |
|  | Annexe 2.5 | L'audit du traitement des écoutes non identifiées (notes de Mme Élodie MONTRAVELLE, auditrice interne, mission de janvier à mars 2028) |
|  | Annexe 2.6 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Le scénario redouté (note de Mme Aurore LESCAVIN, responsable de la sécurité des systèmes d'information, et de M. Pascal TRÉMOUVILLE, directeur administratif et financier, mars 2028) |
|  | Annexe 3.2 | Les comptes des auteurs (chronologie des incidents établie par Mme Aurore LESCAVIN, responsable de la sécurité des systèmes d'information, et constats de M. Julien CASTELBRUNE, responsable de la DSI, février 2028) |
|  | Annexe 3.3 | Le coût environnemental des écoutes (note de M. Julien CASTELBRUNE, responsable de la DSI, mars 2028) |
|  | Annexe 3.4 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « CAP ÉCOUTE 2031 » ET CONDUIRE LA REFONTE DE LA RÉPARTITION (14 points)

### ANNEXE 1.2 – Ce qui change pour la gestion collective (extraits de « Cap Écoute 2031 » et note de M. Fabrice LANTHERMOZ, directeur des perceptions, février 2028)

**A. Les évolutions de l'écoute (extrait de « Cap Écoute 2031 »)**

| Indicateur | 2023 | 2027 |
|---|---|---|
| Lignes d'écoute déclarées par les utilisateurs | 2 milliards | 6 milliards |
| Part des plateformes d'écoute en ligne dans les droits perçus | 35 % | 50 % |
| Part des écoutes portant sur des épisodes de moins de dix minutes | 20 % | 45 % |
| Montant moyen des droits par ligne d'écoute déclarée par les plateformes | indice 100 | indice 50 |
| Part des nouvelles œuvres mises en ligne par les plateformes et signalées par elles comme produites par IA générative (fictions générées, voix de synthèse) | presque nulle | environ une sur dix |

« L'écoute se fragmente : des millions d'épisodes courts, écoutés quelques minutes, produisent beaucoup de lignes et peu de droits par ligne. Chaque ligne coûte pourtant à traiter. Si nos coûts suivent les volumes, l'objectif de 8 % de frais de gestion est hors d'atteinte. »

**B. Note du directeur des perceptions à la directrice générale**

- **Les entreprises d'IA générative** : en 2027, trois entreprises qui conçoivent des modèles de génération de voix et de fictions sonores nous ont demandé l'autorisation d'utiliser les œuvres de notre répertoire pour entraîner leurs modèles. L'une propose une somme forfaitaire de 2 M€ pour tout le répertoire. Nous n'avons ni offre type, ni tarif, ni moyen de savoir quelles œuvres seraient utilisées, ni de suivre ce qui serait ensuite produit. Les contrats en discussion sont suivis dans un tableur.
- **Les œuvres produites par IA générative** : des catalogues de plusieurs milliers d'épisodes générés automatiquement apparaissent sur les plateformes et captent une part croissante des écoutes. Certains de leurs producteurs nous déclarent ces épisodes comme des œuvres. Des auteurs signalent aussi des voix de synthèse qui imitent la leur. Nous ne savons pas distinguer ces contenus dans nos traitements.
- **Les plateformes** : deux des trois principales plateformes, qui représentent ensemble 35 % de nos droits perçus, proposent de nous déclarer les écoutes en continu, par API, au lieu des fichiers mensuels actuels. Elles attendent une réponse avant la fin de 2028.
- **Les registres distribués** : quatre jeunes pousses ont démarché nos auteurs en 2027. Elles proposent d'horodater leurs œuvres dans un registre distribué et de les payer directement, chaque mois, pour les écoutes de leurs podcasts. L'une d'elles, TRAMÉLYS, nous a adressé des propositions (annexe 1.4).
- **Les auteurs** : dans notre enquête de décembre 2027 (4 000 répondants), 70 % des auteurs jugent le délai de versement trop long, 60 % disent ne pas comprendre leurs relevés et 25 % des auteurs de podcasts se disent prêts à confier la gestion de leurs écoutes en ligne à un intermédiaire numérique qui les paierait chaque mois. « Une plateforme me paie mes autres revenus chaque mois ; VOXARIANE me paie neuf mois plus tard, sans que je sache pour quelles écoutes », écrit un auteur de podcasts.

### ANNEXE 1.3 – La répartition de décembre 2027 (note de M. Julien CASTELBRUNE, responsable de la DSI, extraits du compte rendu du conseil d'administration et grille d'évaluation, janvier et février 2028)

**A. Note du responsable de la DSI (janvier 2028)**

- **Une règle votée en juin, découverte en novembre** : l'assemblée générale du 22 juin 2027 a voté une nouvelle règle de répartition des droits des podcasts, qui tient compte de la durée réellement écoutée et non plus du seul nombre d'écoutes, applicable dès la répartition de décembre. La direction de la documentation et des répartitions en a rédigé la note d'application en septembre ; la DSI ne l'a reçue que le 8 novembre 2027.
- **Une modification en urgence** : la règle a été programmée en trois semaines dans l'application de 2003, par les deux seuls développeurs qui en connaissent le code, et testée en trois jours. La répartition, prévue le 15 décembre 2027, a été versée le 19 janvier 2028, soit avec cinq semaines de retard.
- **Les tableurs** : avant le versement, la direction de la documentation et des répartitions a corrigé à la main, dans des tableurs, les montants de certains auteurs qu'elle jugeait anormaux, sans en informer la DSI.
- **Les demandes** : la DSI a reçu 180 demandes d'évolution en 2027, par courriel ou par téléphone, sans aucune priorisation ; elle consacre environ 70 % de son temps à maintenir l'existant. Le dernier schéma directeur couvrait les années 2019 à 2022 et n'a pas été renouvelé.
- **Les plateformes** : en octobre 2027, le directeur des perceptions s'est engagé auprès de deux plateformes à recevoir leurs déclarations par API à partir de juillet 2028, sans associer la DSI. Celle-ci l'a appris en décembre par le courriel d'une plateforme qui lui demandait les spécifications techniques.
- **Les instances** : le système d'information n'est abordé en comité de direction qu'en « questions diverses » (trois fois en 2027) ; aucune instance ne relie les décisions de l'assemblée générale et du conseil d'administration aux travaux de la DSI.

**B. Extraits du compte rendu du conseil d'administration du 24 janvier 2028**

- **Mme Lucie ARMANSAC, administratrice, autrice de fictions sonores** : « Qui décide de l'informatique, ici ? L'assemblée générale vote des règles, et nous apprenons six mois plus tard qu'on ne sait pas les appliquer. »
- **M. Bastien CORVALENNE, président** : « Les auteurs ont attendu leurs droits de décembre jusqu'à la fin de janvier. Le conseil n'a jamais vu ni un plan du système d'information ni un suivi de ses projets. »
- **Mme Héloïse MARCAVEL, directrice générale** : « La DSI n'était pas dans la boucle. Les directions la considèrent comme un atelier qui exécute leurs demandes. »
- **Mme Sophie BRESSOLIAC, directrice de la documentation et des répartitions** : « Nous ne pouvons pas attendre la DSI : les tableurs sont notre filet de sécurité. »
- **M. Fabrice LANTHERMOZ, directeur des perceptions** : « Les plateformes n'attendent pas. Si je ne m'engage pas, elles traiteront directement avec les auteurs. »
- **Décision** : le conseil demande à la directrice générale de lui présenter en juin 2028 l'organisation des décisions relatives au système d'information et souhaite en être informé deux fois par an.

**C. Grille simplifiée d'évaluation de la capacité des processus et constats (DSI, février 2028)**

| Niveau | Descriptif |
|---|---|
| 1 – Initial | le processus est réalisé au cas par cas ; son résultat dépend de quelques personnes ; rien n'est écrit ni planifié |
| 2 – Géré | le processus est planifié et suivi par l'équipe qui le réalise ; les responsabilités sont désignées ; la documentation est partielle |
| 3 – Défini | le processus est décrit par une procédure écrite, commune à toute l'organisation, outillée et revue périodiquement |
| 4 – Mesuré | le processus est piloté par des indicateurs assortis de cibles ; les écarts sont analysés et donnent lieu à des actions |
| 5 – En optimisation | le processus est amélioré en continu, à partir des mesures et des innovations, selon une démarche organisée |

| Processus | Constats |
|---|---|
| Déclaration des œuvres | Une procédure écrite, commune à tous les canaux de réception et à toutes les équipes qui traitent des déclarations, s'applique depuis 2024 et est revue chaque année. 60 % des déclarations arrivent par le portail, qui contrôle automatiquement qu'aucune information obligatoire ne manque ; les autres arrivent par formulaire papier ou par courriel et sont saisies par la documentation selon la même procédure. Le délai de traitement des déclarations est mesuré chaque mois, sans cible ni analyse des écarts. |
| Identification des écoutes | Le moteur d'identification traite toutes les lignes d'écoute selon une procédure écrite et commune, revue chaque année. La direction fixe chaque année une cible de taux d'identification automatique (78 % pour 2027 ; 80 % atteints). Le taux est mesuré chaque mois, par utilisateur ; les écarts sont analysés chaque trimestre en comité de documentation et donnent lieu à des actions. Les règles de rapprochement sont modifiées au cas par cas, sans démarche organisée d'amélioration. |
| Calcul de la répartition | Les règles de répartition sont programmées dans l'application de 2003 ; aucune documentation ne décrit les règles effectivement programmées, que seuls deux développeurs connaissent. Aucun calendrier de prise en compte des règles votées n'existe. Des montants sont corrigés à la main dans des tableurs. Aucun indicateur n'est suivi. |

### ANNEXE 1.4 – L'architecture actuelle et les propositions de la jeune pousse TRAMÉLYS (schéma établi par la DSI et note de TRAMÉLYS, mars 2028)

**A. L'architecture actuelle (schéma établi par la DSI)**

```
   Utilisateurs (radios, plateformes, éditeurs)        Sociétés sœurs étrangères
                 |  fichiers mensuels, un format par utilisateur      |  fichiers
                 v                                                    v
   +--------------------------------------+        +-----------------------------+
   | Moteur d'identification des écoutes  | <----- | copie du répertoire des     |
   | (hébergeur en nuage)                 |  hebdo | œuvres extraite chaque      |
   +--------------------------------------+        | semaine de l'application    |
                 |  écoutes identifiées, fichier mensuel             +-------------+
                 v
   +---------------------------------------------------------------+
   | Application de gestion des droits (2003, salle informatique)  |
   | membres + œuvres + contrats avec les utilisateurs + calcul    |
   | de la répartition, dans une même base                         |
   +---------------------------------------------------------------+
        ^  exports et imports nocturnes          |  fichier des montants à verser,
        v                                        v  importé à la main
   +---------------------------+        +-------------------------------+
   | Portail des membres et    |        | Progiciel de gestion          |
   | application mobile (base  |        | financière (versements,       |
   | propre des membres et des |        | comptabilité ; fichier propre |
   | déclarations)             |        | des auteurs et de leurs RIB)  |
   +---------------------------+        +-------------------------------+

Hors schéma : plus de 200 tableurs (corrections de la répartition, suivi des contrats
   avec les entreprises d'IA, conflits de déclaration avec les sociétés sœurs).
```

Remarques de la DSI :
- Toute nouvelle règle de répartition oblige à modifier le code de l'application de 2003.
- Les auteurs existent dans trois fichiers (application, portail, progiciel), mis à jour à des moments différents ; certains auteurs sont enregistrés deux fois.
- Une déclaration d'œuvre faite sur le portail un lundi n'apparaît dans l'application que le mardi, puis dans le moteur d'identification la semaine suivante.
- Les conflits de déclaration avec les sociétés sœurs (une même œuvre déclarée auprès de deux sociétés) se règlent par courriel, en plusieurs mois.

**B. Note de Mme Inès ZABORELLE, fondatrice de TRAMÉLYS**

« Nous proposons à VOXARIANE trois services fondés sur les registres distribués.

1. **Un registre partagé des déclarations d'œuvres avec des sociétés sœurs.** VOXARIANE et quatre sociétés sœurs européennes, qui se sont dites intéressées, formeraient un consortium. Chaque déclaration d'œuvre reçue par l'une d'elles serait inscrite dans un registre distribué sous forme d'empreinte, horodatée et signée par la société qui la reçoit ; les données elles-mêmes resteraient chez chaque société. Seuls les membres du consortium, identifiés, valideraient les inscriptions, par un mécanisme de consensus peu consommateur d'énergie. Les déclarations concurrentes d'une même œuvre apparaîtraient aussitôt. Coût : 250 000 € de mise en place, puis 80 000 € par an.
2. **Des jetons non fongibles d'œuvres vendus aux auditeurs.** Pour chaque fiction sonore volontaire, nous émettrions une collection de 1 000 jetons numérotés, inscrits sur une chaîne de blocs publique et vendus aux auditeurs en crypto-actifs sur une place de marché ouverte. À chaque revente, un contrat autoexécutable reverserait automatiquement 10 % du prix à l'auteur et 2 % à VOXARIANE. Un nouveau revenu, sans attendre la répartition !
3. **Le paiement des droits en jeton de monnaie électronique.** Les auteurs qui le souhaitent recevraient leurs droits en jetons de monnaie électronique adossés à l'euro, émis par un établissement de monnaie électronique partenaire, sur leur portefeuille électronique, en quelques minutes, sept jours sur sept. TRAMÉLYS conserverait les jetons des auteurs qui n'ont pas de portefeuille ; notre demande d'agrément de prestataire de services sur crypto-actifs est en cours d'instruction. Des auteurs étrangers nous disent attendre ce service. »

### ANNEXE 1.5 – La refonte du moteur de répartition (note de cadrage et propositions de l'ESN QUERVANT Numérique, mars 2028)

**A. Note de cadrage (direction de la transformation numérique et des données, mars 2028)**

- **Objet** : remplacer le calcul de la répartition de l'application de 2003 par un nouveau moteur de répartition, dans lequel les règles votées par l'assemblée générale sont décrites et paramétrées, et non plus programmées. Le reste de l'application de 2003 n'est pas concerné par ce projet.
- **Des règles qui changent** : l'assemblée générale vote chaque année en juin les règles applicables aux répartitions suivantes. Celle de juin 2028 doit voter une règle nouvelle pour les livres audio ; une autre, pour les œuvres produites avec l'aide de l'IA générative, est à l'étude pour juin 2029.
- **Des dates intangibles** : les quatre répartitions (15 mars, 15 juin, 15 septembre, 15 décembre) ne peuvent pas être déplacées.
- **Le calendrier** : le projet démarre en juin 2028, après le choix de la formule contractuelle.
- **Une bascule sûre** : l'ancien et le nouveau moteur calculeront en parallèle les répartitions de juin 2029 et de septembre 2029 ; le nouveau moteur sera seul utilisé à partir de la répartition de décembre 2029.
- **Les ressources internes** : une cheffe de projet de la direction de la documentation et des répartitions, Mme Nadège VILLORAUX ; trois experts des règles de répartition, disponibles à mi-temps, sauf pendant les quatre semaines qui précèdent chaque répartition, où ils ne sont pas disponibles ; à la DSI, un chef de projet et un architecte ; les deux développeurs de l'application de 2003, dont l'un part à la retraite en juin 2029 et l'autre en décembre 2029.
- **L'enveloppe** : le conseil d'administration a autorisé une enveloppe de 2 M€ pour l'ensemble du projet. Aucun autre chiffrage n'est disponible.

| Lot | Contenu | Durée estimée | Charge estimée | Dépendances |
|---|---|---|---|---|
| 1. Référentiel des règles | inventaire et description des règles de répartition en vigueur et passées, avec leur date de vote et leur date d'effet ; paramétrage dans le nouveau moteur | 3 mois | 300 jours de travail | — |
| 2. Calcul | moteur de calcul des parts de chaque auteur, par source de droits (plateformes, radios, éditeurs, sociétés sœurs) | 8 mois | 1 200 jours de travail | règles du lot 1 décrites |
| 3. Relevés des auteurs | relevé détaillé par œuvre, par source et par période, consultable sur le portail | 5 mois | 400 jours de travail | format des résultats du lot 2 |
| 4. Reprise de l'historique | reprise des répartitions des dix dernières années, nécessaires aux régularisations | 6 mois | 300 jours de travail | connaissance de l'application de 2003 |
| **Total** | | | **2 200 jours de travail**, dont environ 1 500 pour l'ESN et 700 pour l'équipe interne | |

**Exigences de qualité** :
- pendant les deux répartitions calculées en parallèle, aucun écart entre l'ancien et le nouveau moteur ne reste inexpliqué ;
- chaque montant versé peut être relié à la règle appliquée et à la date de son vote ;
- une répartition est calculée en deux jours au plus, contre cinq aujourd'hui ;
- les nouveaux relevés sont validés par un panel de 30 auteurs avant leur mise en ligne.

**B. Propositions de QUERVANT Numérique (M. Thomas OSTRALDE, directeur de compte)**

| Formule | Contenu | Prix annoncé |
|---|---|---|
| A. Forfait global | les quatre lots réalisés par QUERVANT Numérique pour un prix et une date de livraison fixés, sur un cahier des charges figé en septembre 2028 ; toute règle nouvelle votée après cette date fait l'objet d'un avenant | 1,9 M€ ferme |
| B. Régie | six à huit consultants mis à disposition et facturés au temps passé, travaillant sous la direction des équipes de VOXARIANE, sans engagement sur le résultat | environ 1,6 M€ selon l'estimation de l'ESN |
| C. Forfait par lots courts | le projet découpé en incréments de trois mois ; chaque incrément est réalisé au forfait sur un périmètre fixé au début de l'incrément ; VOXARIANE peut réorienter ou arrêter le projet à la fin de chaque incrément | environ 1,8 M€ au total, prix fixé incrément par incrément |

M. OSTRALDE précise : « La formule A vous protège des dépassements ; la formule B vous donne toute souplesse ; la formule C combine les deux, à condition que vos experts soient disponibles pour valider chaque incrément. »

### ANNEXE 1.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique du système d'information | notion de cours | mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; il se refait à chaque changement de stratégie et ne se réduit pas à un choix technique |
| Modèle économique | notion de cours | manière dont une organisation crée de la valeur pour ses parties prenantes et couvre ses coûts ; pour un organisme de gestion collective : percevoir, identifier, répartir, et financer son fonctionnement par les frais de gestion |
| Apprentissage automatique et IA générative | notions de cours | l'apprentissage automatique produit, à partir de données passées, un modèle qui prédit, classe ou attribue un score ; l'IA générative, une famille de ces techniques, produit des contenus nouveaux (textes, voix, images) |
| Règlement sur l'intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | approche par les risques ; depuis le 2 août 2025, les fournisseurs de modèles d'IA à usage général ont des obligations de documentation, dont un résumé des données utilisées pour l'entraînement ; depuis le 2 août 2026 (le 2 décembre 2026 pour les systèmes déjà mis sur le marché), des obligations de transparence s'appliquent, dont le marquage des contenus générés par une IA |
| Relations entre la DSI, la direction générale et les métiers | notion de cours | la DSI peut être vue comme un fournisseur qui exécute des demandes ou comme un partenaire associé aux décisions ; des instances (comité stratégique du SI, comité d'arbitrage des demandes, comité de pilotage des projets) organisent les décisions |
| Maturité et capacité des processus | notions de cours ; CMMI (*Capability Maturity Model Integration*), CMMI Institute (ISACA), version 3.0 (2023) ; COBIT 2019 (ISACA) | une grille de maturité situe des processus sur des niveaux différenciés pour fixer une cible et un plan de progression ; le CMMI décrit cinq niveaux de maturité, de l'initial à l'optimisation ; COBIT 2019, référentiel de gouvernance et de management du système d'information, évalue la capacité des processus de 0 à 5 |
| Urbanisation du système d'information | notion de cours | démarche qui découpe le système d'information, comme une ville, en zones, quartiers et îlots faiblement couplés, reliés par des échanges maîtrisés, pour le faire évoluer avec la stratégie sans tout reconstruire |
| Registre distribué | notion de cours ; ISO 22739:2024 | registre partagé entre plusieurs participants, répliqué entre leurs nœuds et mis à jour selon un mécanisme de consensus, sans administrateur central unique ; la chaîne de blocs en est une forme ; ISO 22739:2024 est une norme de vocabulaire des chaînes de blocs et des technologies de registres distribués, et non une norme d'exigences |
| Règlement sur les marchés de crypto-actifs | Règlement (UE) 2023/1114 du 31 mai 2023 (« MiCA »), applicable depuis le 30/12/2024 ; dispositions relatives aux jetons stables applicables depuis le 30/06/2024 | encadre l'offre au public de crypto-actifs, l'émission des jetons qui visent une valeur stable (les jetons de monnaie électronique, qui se réfèrent à une seule monnaie officielle, ne peuvent être émis que par un établissement de crédit ou un établissement de monnaie électronique) et l'agrément des prestataires de services sur crypto-actifs (PSCA), dont la conservation de crypto-actifs pour le compte de clients ; depuis le 02/07/2026, seuls les PSCA agréés peuvent exercer ; sont exclus de son champ les crypto-actifs uniques et non fongibles avec d'autres crypto-actifs ; il ne fixe ni traitement comptable ni régime fiscal |
| Règlement général sur la protection des données | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des auteurs (identité, coordonnées bancaires, adresse d'un portefeuille électronique) sont protégées ; VOXARIANE répond de leur traitement |
| Méthodes de conduite de projet | notions de cours ; *The Scrum Guide* (Schwaber et Sutherland, novembre 2020) | le cycle en V enchaîne spécification, conception et réalisation, puis des tests en miroir ; les méthodes agiles, comme Scrum, livrent le produit par itérations courtes à partir d'un carnet de produit priorisé par un responsable de produit ; une démarche hybride combine les deux |
| Contrats de prestation informatique | notions de cours | en régie, le prestataire met à disposition des compétences facturées au temps passé, sous la direction du client ; au forfait, il s'engage à livrer un résultat défini pour un prix et un délai fixés |

### Travail à faire

« Cap Écoute 2031 » demande au système d'information d'identifier plus d'écoutes, de verser les droits plus vite, à moindre coût, et d'offrir aux auteurs un portail unique. Or l'IA générative et les registres distribués bousculent la gestion collective, la répartition de décembre 2027 a révélé que personne ne relie les décisions des instances aux travaux de la DSI, l'architecture repose sur une application de 2003 qui mêle tout, une jeune pousse propose trois services fondés sur les registres distribués, et le moteur de répartition doit être refondu avant le départ de ses deux derniers connaisseurs. Mme MARCAVEL vous demande d'analyser ce qui change pour VOXARIANE et d'en tirer des orientations, d'analyser les relations révélées par la répartition de décembre et la maturité des processus, de proposer une architecture cible et une suite aux propositions de TRAMÉLYS, puis de conduire la refonte du moteur de répartition. Vous mobiliserez pour cela les annexes 1.1 à 1.6 ainsi que vos connaissances professionnelles.

**1.1 – L'IA générative, les registres distribués et « Cap Écoute 2031 » (3,5 points)**

a) Après avoir distingué l'IA générative de l'apprentissage automatique, analysez, à partir de l'annexe 1.2, l'impact de l'IA générative et des registres distribués sur le modèle économique de VOXARIANE : pour chacune de ces deux technologies, une opportunité et une menace, puis une conclusion sur ce qui change pour la gestion collective. Aucune analyse juridique des droits des auteurs n'est attendue ; l'AI Act n'est à citer qu'en principe.

b) Proposez trois orientations du système d'information, chacune reliée à un objectif de « Cap Écoute 2031 » et à un fait de l'annexe 1.2. Aucun chiffrage n'est demandé.

**1.2 – Les relations révélées par la répartition de décembre et la maturité des processus (3 points)**

a) Analysez, à partir de l'annexe 1.3, trois enjeux relationnels entre la DSI, la direction générale, les directions métiers et le conseil d'administration révélés par la répartition de décembre 2027, puis proposez deux mesures pour les traiter. Aucune analyse juridique des pouvoirs des instances n'est attendue.

b) Après avoir défini la maturité d'un processus, situez avec la grille de l'annexe 1.3 chacun des trois processus en justifiant le niveau retenu, puis proposez deux priorités de progrès, chacune précisée par le niveau visé, une action et un indicateur (formule, source, fréquence, cible et axe).

**1.3 – L'architecture cible et les propositions de TRAMÉLYS (4 points)**

a) Après avoir défini l'urbanisation du système d'information, proposez, à partir de l'annexe 1.4, une architecture cible urbanisée du système d'information de gestion des droits, en quatre à six zones et leurs quartiers, sous la forme d'un schéma ou d'un tableau commenté, et précisez la place qu'y prendrait un registre distribué.

b) Rattachez chacune des trois propositions de TRAMÉLYS à un type d'application des registres distribués, appréciez pour chacune ses opportunités et ses risques pour VOXARIANE, y compris ce que le règlement MiCA régit ou ne régit pas, puis recommandez une suite pour chacune. Aucune règle comptable ni aucun régime fiscal ne sont attendus, et aucun développement de chaîne de blocs n'est demandé.

**1.4 – La refonte du moteur de répartition (3,5 points)**

a) Recommandez, à partir de l'annexe 1.5, une méthode de conduite de la refonte du moteur de répartition (cycle en V, agile ou hybride), en la justifiant par quatre caractéristiques du projet.

b) Présentez la planification des quatre lots au regard des ressources, des délais, des coûts et de la qualité : enchaînement des lots et jalons, contraintes de ressources, coûts et critères de qualité. Aucun calcul de dates ni aucun diagramme n'est demandé.

c) Choisissez, parmi les trois formules de QUERVANT Numérique, le type de contrat adapté, puis précisez son intégration dans la gouvernance du projet. Aucune analyse juridique du contrat n'est attendue, et aucune procédure de choix d'un prestataire n'est à organiser.

---

## DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES DES ŒUVRES ET DES ÉCOUTES, ET PILOTER LE COÛT DU SI (14 points)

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

---

## DOSSIER 3 – SÉCURISER LES VERSEMENTS AUX AUTEURS ET RENDRE PLUS SOBRE LE TRAITEMENT DES ÉCOUTES (12 points)

### ANNEXE 3.1 – Le scénario redouté (note de Mme Aurore LESCAVIN, responsable de la sécurité des systèmes d'information, et de M. Pascal TRÉMOUVILLE, directeur administratif et financier, mars 2028)

**A. L'origine de la note**

Le mardi 14 mars 2028, la veille de la répartition de mars, une gestionnaire de la direction de la documentation et des répartitions a remarqué par hasard qu'un auteur allait recevoir cinquante fois son montant habituel : un paramètre saisi le matin même était faux. Il a été corrigé à temps. Le comité de direction nous a demandé d'analyser ce qui se passerait si une erreur de ce type n'était découverte qu'après le versement.

**B. Le scénario étudié (hypothèse de travail)**

- **La saisie des paramètres** : les paramètres des règles de répartition (pondérations par type de diffusion, par durée écoutée, par source de droits) sont saisis dans l'application de gestion des droits par l'un des deux développeurs qui la connaissent, sans relecture par la direction de la documentation et des répartitions et sans comparaison automatique avec la répartition précédente.
- **L'erreur** : pour la répartition du jeudi 15 juin 2028, qui porte sur environ 50 M€ versés à environ 30 000 auteurs, la pondération des diffusions de nuit des radios est saisie à 1 au lieu de 0,1. Le total versé ne change pas, mais il est mal partagé : environ 4 M€ sont attribués à tort, versés en trop à environ 3 000 auteurs d'œuvres diffusées la nuit et manquant d'autant à environ 9 000 autres auteurs.
- **Les relevés** : le mardi 20 juin, les relevés de droits, faux, sont mis en ligne sur le portail des membres et envoyés par courriel aux auteurs.
- **La découverte** : le jeudi 6 juillet, trois semaines après le versement, des auteurs de documentaires diffusés la nuit signalent des montants dix fois supérieurs à l'habitude ; la DSI confirme l'erreur le lundi 10 juillet. Entre-temps, des auteurs lésés ont commencé à appeler la direction des relations avec les auteurs, qui reçoit d'habitude environ 400 appels par semaine.
- **Le recalcul** : l'application ne conserve ni les données ni les paramètres tels qu'ils étaient le jour du calcul. Pour refaire la répartition de juin, les deux développeurs devraient d'abord reconstituer cet état, ce qu'ils estiment à six semaines de travail, puis préparer la répartition de septembre, qui mobilise les mêmes personnes. La correction ne pourrait donc être versée qu'avec la répartition de septembre, qui serait elle-même retardée d'environ trois semaines.
- **Les trop-perçus** : ils seraient retenus sur les répartitions suivantes des auteurs concernés ; certains d'entre eux ne perçoivent presque plus de droits ou résident à l'étranger.

**C. Les remarques du directeur administratif et financier**

« Les droits perçus et non encore versés figurent dans nos comptes comme des dettes envers les auteurs, de même que les quelque 15 M€ de droits en attente d'identification ; nos frais de gestion, environ 22 M€ par an, financent notre fonctionnement. Une erreur de répartition ne change pas le total versé, mais elle fausse ce que nous devons à chaque auteur. Pour payer sans attendre les 9 000 auteurs lésés, il faudrait avancer environ 4 M€ sur notre trésorerie, puis récupérer les trop-perçus au fil des répartitions ; j'estime à environ 0,5 M€ la part qui ne serait jamais récupérée. La situation au 30 juin est présentée au conseil d'administration en septembre, et les comptes de l'exercice 2028 seront arrêtés au printemps 2029. Je ne demande aucune analyse comptable : je veux savoir quels montants, quelles échéances et quelles informations seraient touchés. »

**D. Les référentiels évoqués en interne**

- **Mme Aurore LESCAVIN** : « ISO/IEC 27001:2022 nous aiderait à traiter ce risque comme nos autres risques de sécurité de l'information. »
- **M. Pascal TRÉMOUVILLE** : « Je pense plutôt à ISO 22301:2019 : c'est la continuité de nos versements qui est en jeu. »
- **Le délégué à la protection des données, juriste au secrétariat général** : « Les relevés et les montants dus à chaque auteur sont des données personnelles : le RGPD s'applique. »

Personne ne sait dire ce que chacun de ces référentiels apporterait.

**E. L'échelle d'impact retenue par le comité de direction**

| Niveau | Processus et auteurs | Continuité de service | États financiers |
|---|---|---|---|
| 1 – Mineur | moins de 100 auteurs touchés ; correction dans le travail courant | aucune répartition fausse ni retardée | moins de 0,1 M€ mal attribué |
| 2 – Significatif | 100 à 1 000 auteurs touchés ; réclamations traitées par la direction des relations avec les auteurs | une répartition retardée d'une semaine au plus | 0,1 à 1 M€ mal attribué, sans perte |
| 3 – Grave | 1 000 à 10 000 auteurs touchés ; relevés à refaire | une répartition fausse, ou retardée de plus d'une semaine | 1 à 5 M€ mal attribués, ou une perte de 0,1 à 1 M€ |
| 4 – Critique | plus de 10 000 auteurs touchés ; conseil d'administration saisi, confiance des associés atteinte | deux répartitions successives fausses ou retardées | plus de 5 M€ mal attribués, ou une perte de plus de 1 M€ |

La perte est la somme versée à tort qui ne serait jamais récupérée. Le niveau d'impact d'un scénario est le plus élevé des niveaux atteints sur les trois axes. Un scénario de niveau 3 ou 4 désigne un processus critique, qui doit disposer de mesures de prévention, de détection et de reprise.

### ANNEXE 3.2 – Les comptes des auteurs (chronologie des incidents établie par Mme Aurore LESCAVIN, responsable de la sécurité des systèmes d'information, et constats de M. Julien CASTELBRUNE, responsable de la DSI, février 2028)

**A. Les trois versements détournés en 2027**

| Répartition | Ce qui s'est passé | Montant détourné |
|---|---|---|
| Mars 2027 | Une autrice de podcasts n'a pas reçu ses droits : ses coordonnées bancaires avaient été remplacées sur le portail huit jours avant la répartition, lors d'une connexion avec son identifiant et son mot de passe depuis un pays où elle ne s'est jamais rendue. En février, elle avait répondu à un faux courriel « VOXARIANE » qui l'invitait à vérifier son relevé. | 5 000 € |
| Juin 2027 | Un traducteur a découvert en juillet que ses droits avaient été versés sur un compte inconnu ; son mot de passe, identique à celui qu'il utilisait sur un site de commerce en ligne piraté en 2026, avait été réutilisé. | 12 000 € |
| Décembre 2027 | Un auteur de fictions sonores âgé n'a pas reçu ses droits : ses coordonnées bancaires avaient été modifiées depuis l'application mobile, trois jours avant la répartition. | 8 000 € |

Dans les trois cas, l'auteur n'a reçu aucun message l'informant du changement, et VOXARIANE lui a versé ses droits une seconde fois.

**B. Les constats de la DSI**

- **La connexion** : les auteurs se connectent au portail et à l'application mobile par un identifiant et un mot de passe seulement ; la même connexion permet de consulter les relevés et de modifier les coordonnées bancaires. Environ 1 500 changements de coordonnées bancaires sont faits chaque année, dont 60 % dans les deux semaines qui précèdent une répartition ; aucun n'est confirmé auprès de l'auteur. Les salariés se connectent à l'application de gestion des droits et au progiciel de gestion financière par un mot de passe seulement.
- **Les coordonnées bancaires** : saisies sur le portail, elles sont copiées chaque nuit dans l'application de gestion des droits de 2003, où elles sont stockées en clair ; tout salarié qui a accès à l'application peut les lire, à la direction de la documentation et des répartitions, à la direction des relations avec les auteurs et à la DSI. Elles figurent aussi dans le fichier des montants à verser, déposé chaque trimestre dans un dossier partagé, puis importé à la main dans le progiciel de gestion financière.
- **Le réseau** : le portail, accessible depuis Internet, l'application de gestion des droits, le progiciel de gestion financière et les postes de travail des salariés sont sur un même réseau ; depuis le serveur du portail, on peut atteindre directement la base de données de l'application de 2003.
- **Les comptes d'administration** : l'application de 2003, le portail et le progiciel ont chacun un compte d'administration unique, dont le mot de passe est connu de 12 personnes de la DSI ; il n'a pas été changé depuis le départ de deux administrateurs en 2026. Depuis mars 2028, QUERVANT Numérique, l'ESN qui prépare la refonte du moteur de répartition, utilise le compte d'administration de l'application de 2003 pour étudier les règles programmées et préparer sa proposition, sans date de fin. Les actions faites avec ces comptes ne sont rattachées à aucune personne.
- **Les traitements chez l'hébergeur** : le contrat de l'hébergeur en nuage, qui exécute les traitements de masse du moteur d'identification des écoutes, ne précise ni qui surveille ces traitements, ni qui prévient VOXARIANE en cas d'incident, ni qui peut accéder aux données.

**C. Les responsabilités (note de Mme LESCAVIN)**

- « Personne n'est désigné responsable du moteur de répartition : la DSI dit que les règles relèvent de la direction de la documentation et des répartitions, qui répond que le calcul est un programme de la DSI. »
- « Le portail a été voulu par la direction des relations avec les auteurs et développé par la DSI ; personne ne valide ses évolutions ni ses règles de connexion. »
- « Le progiciel de gestion financière est utilisé par la direction administrative et financière ; les montants à verser y sont importés sans aucun contrôle des changements de coordonnées bancaires. »
- « Je suis rattachée au responsable de la DSI depuis mon arrivée en 2025 et je consacre la moitié de mon temps à administrer le réseau. Je n'ai jamais présenté la sécurité au comité de direction. »
- « Le délégué à la protection des données n'a été informé d'aucun des trois détournements. »
- « Aucune instance ne suit les risques des systèmes qui portent les versements. »

**D. La demande de la directrice générale**

« Je ne veux plus qu'un auteur puisse être volé avec un simple mot de passe, et je veux savoir qui répond de quoi. Mais les auteurs ne doivent pas renoncer au portail : la moitié d'entre eux s'y connectent depuis leur téléphone, et beaucoup sont âgés. »

### ANNEXE 3.3 – Le coût environnemental des écoutes (note de M. Julien CASTELBRUNE, responsable de la DSI, mars 2028)

- **Les traitements de masse** : chaque mois, le moteur d'identification des écoutes traite les lignes reçues dans le mois, environ 0,5 milliard, et transmet les écoutes identifiées à l'application de gestion des droits. Avant chaque répartition, il retraite en outre toutes les lignes d'écoute reçues depuis 2015, soit près de 30 milliards de lignes, dont environ 1,5 milliard de lignes nouvelles du trimestre, pour rapprocher les lignes encore non identifiées des œuvres déclarées depuis le traitement précédent ; les lignes déjà identifiées, qui ne changent pas, sont recalculées à chaque fois. Ce retraitement dure environ quatre jours chez l'hébergeur en nuage et représente l'essentiel de la puissance de calcul que nous lui louons.
- **Le rythme** : pour verser les droits trois mois après l'écoute, comme le prévoit « Cap Écoute 2031 », nous envisageons de traiter les écoutes chaque semaine. Si le retraitement complet de l'historique était conservé à ce rythme, ces retraitements seraient environ treize fois plus nombreux.
- **Les fichiers des déclarations** : les fichiers bruts reçus des utilisateurs depuis 2015 sont tous gardés, en quatre copies : deux chez l'hébergeur, une à la salle informatique du siège et une sur les disques de l'équipe chargée des échanges, soit environ 800 To, tous sur un stockage immédiatement accessible. Les fichiers des années anciennes ne sont presque jamais ouverts, sauf lors de rares réclamations.
- **La salle informatique du siège** : 40 serveurs physiques, allumés jour et nuit, utilisés en moyenne à environ 10 % de leur capacité ; une dizaine n'hébergent plus aucune application utilisée. La climatisation, installée en 2010, fonctionne toute l'année.
- **Le portail des membres** : la page d'accueil pèse environ 10 Mo ; elle lance une vidéo de présentation et affiche des graphiques animés des écoutes, recalculés à chaque connexion. Elle s'affiche lentement sur les téléphones anciens, alors que la moitié des auteurs se connectent depuis leur téléphone.
- **Les postes de travail** : 240 ordinateurs portables (postes des salariés, des prestataires présents au siège et postes de prêt) et leurs écrans sont renouvelés tous les trois ans, par lots entiers, quel que soit leur état ; les anciens postes sont cédés à un négociant, sans que l'on sache s'ils sont réemployés ou recyclés.
- **L'hébergeur** : il propose d'exécuter nos traitements dans trois régions, toutes situées dans l'Union européenne ; deux d'entre elles sont alimentées par une électricité moins carbonée que celle de la région utilisée aujourd'hui, choisie en 2019 pour son prix. Il ne fournit aucun chiffre de consommation ni d'émissions propre à VOXARIANE, et aucune mesure de l'empreinte du numérique de VOXARIANE n'existe.
- **Mon avis** : « Le plus simple est de déplacer nos traitements dans la région la moins carbonée et de louer davantage de puissance pour tenir le rythme hebdomadaire. Le reste est secondaire. »

### ANNEXE 3.4 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité ; elle s'appuie notamment sur une analyse des impacts sur l'activité. | En vigueur |
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles des auteurs (identité, coordonnées bancaires, montants des droits) sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés, de manière accidentelle ou illicite) est consignée dans un registre et notifiée à l'autorité de contrôle dans les 72 heures si elle présente un risque pour les personnes. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes (stratégie, contenus, interface, hébergement, algorithmes…) ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

« Cap Écoute 2031 » veut verser les droits plus vite, mieux protéger les données et les versements, et réduire l'empreinte environnementale du numérique. Or une erreur de saisie d'un paramètre de la répartition pourrait fausser les droits de milliers d'auteurs, trois versements ont été détournés en 2027 avec de simples mots de passe, personne ne répond des systèmes qui portent les versements, et le moteur d'identification retraite tout l'historique des écoutes à chaque répartition. Mme MARCAVEL vous demande d'analyser l'impact du scénario redouté et l'apport des référentiels évoqués, de proposer une architecture de confiance et la répartition des responsabilités sur les systèmes critiques, puis de rendre plus sobre le traitement des écoutes. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.4 ainsi que vos connaissances professionnelles.

**3.1 – L'analyse d'impact d'une erreur de répartition et les référentiels (4 points)**

a) Après avoir défini l'analyse d'impact sur l'activité, conduisez, à partir de l'annexe 3.1, l'analyse d'impact du scénario redouté : évaluez avec l'échelle fournie son impact sur les processus, sur la continuité de service et sur les états financiers, en justifiant chaque niveau par des faits de l'annexe, puis concluez sur le niveau d'impact du scénario et sur ce qu'il implique pour le processus de répartition. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus, et aucun calcul n'est demandé.

b) Indiquez ce que chacun des trois référentiels évoqués en interne apporte à la maîtrise de ce risque, en précisant sa nature et une mesure à laquelle il conduit, puis indiquez comment vous les combineriez. Ces référentiels ne sont à citer qu'en principe, sans démarche de reconnaissance formelle d'une norme ni analyse juridique.

**3.2 – L'architecture de confiance du portail des membres et la gouvernance des systèmes critiques (4 points)**

a) Après avoir défini l'architecture de confiance, proposez, à partir de l'annexe 3.2, celle du portail des membres et des versements, en trois volets (authentification, chiffrement, segmentation), chacun justifié par des constats de l'annexe, en tenant compte de la demande de la directrice générale. Aucun paramétrage d'équipement ni aucun essai technique de sécurité n'est attendu.

b) Désignez un propriétaire pour chacun des trois systèmes critiques des versements (moteur de répartition, portail des membres, progiciel de gestion financière), puis précisez, dans un tableau, les rôles et les responsabilités de quatre autres acteurs de leur gouvernance, parmi lesquels la responsable de la sécurité, dont vous justifierez le rattachement, et les prestataires.

**3.3 – Le Green IT des traitements de masse et la transition numérique responsable (4 points)**

a) Après avoir distingué le Green IT de la sobriété numérique, proposez, à partir de l'annexe 3.3, quatre bonnes pratiques Green IT : une d'écoconception des traitements de masse, une d'écoconception du portail des membres, une de mutualisation des serveurs du siège et une sur le cycle de vie des postes de travail, chacune appuyée sur un fait de l'annexe.

b) Proposez une stratégie de transition numérique responsable de l'hébergement des calculs des écoutes, en répondant à l'avis du responsable de la DSI, puis indiquez trois limites de cette stratégie et deux indicateurs de suivi, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'empreinte n'est attendu, et le choix de l'hébergeur n'est pas à remettre en cause.
