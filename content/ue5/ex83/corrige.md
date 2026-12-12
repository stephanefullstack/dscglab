# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 83 — Dossier 2 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, données de référence ; § 6.2, référentiel unique ; § 7, interopérabilité ; § 8.1, rôles ; § 8.3, qualité ; § 8.4, cycle de vie et archivage ; § 8.6, monétisation et valeur des données), F08 décisionnel et visualisation (§ 2, méthodes d'analyse ; § 3, indicateurs ; § 5, représentations et biais), F06 (§ 5, archivage), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI ; § 4, tableau de bord et indicateurs à cinq champs ; § 4.3, revue et amélioration continue), F10 audit (§ 1.2, démarche et livrables ; § 3.1 et 3.2, séparation des tâches et traçabilité ; § 5, note de synthèse), F15 RGPD opérationnel (§ 1, DPO ; § 2, registre des traitements), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le référentiel des œuvres et les échanges | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4 |
| 2.2 L'identification des écoutes | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.3 Les demandes sur les données et leur conservation | `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données ; `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression | 2 |
| 2.4 Le coût du système d'information et son tableau de bord | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI ; `3.1.e` Revue et amélioration continue des dispositifs de pilotage ; `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| 2.5 L'audit du traitement des écoutes non identifiées | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ; `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| **Dossier 2 – Organiser, analyser et valoriser les données des œuvres et des écoutes, et piloter le coût du SI** |  | **14** |

Répartition indicative : connaissances (données de référence et référentiel unique, normes et standards d'échange, niveaux d'interopérabilité, méthodes d'analyse descriptive, exploratoire et prédictive, règles de choix d'une représentation, principes du RGPD, stockage et archivage, contrôle de gestion du SI et inducteurs, indicateur à cinq champs, note de synthèse d'audit, facteurs de succès d'un audit) environ 3 points (l'item 2.2 a-1, et la moitié des items 2.1 a-2, 2.1 b-1, 2.2 a-2, 2.2 c-2, 2.3-3, 2.4 a-1, 2.4 b-2, 2.5 a-1 et 2.5 b, qui mêlent définition et application) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 2.1 – Le référentiel des œuvres et les échanges (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », appliquée au référentiel des œuvres et des auteurs (défauts, identifiant unique, règles de cohérence, rôles) ; `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », apport des standards et organisation des échanges avec quatre familles de partenaires. Limites : aucun modèle conceptuel ou logique, aucun schéma XML, aucun développement, aucun fonctionnement technique des échanges ; aucun standard réel propre à la profession ; aucun droit de la propriété intellectuelle (les parts des coauteurs sont des données à rendre cohérentes, non des droits à qualifier).

**Annexes mobilisées** : annexe 2.1 (fiche créée à chaque déclaration sans recherche préalable, 6 % de fiches en double, 41 500 fiches d'auteurs pour 38 000 associés, 30 000 œuvres dont les parts ne font pas 100 %, identifiant international renseigné pour 45 % des œuvres, modifications par trois acteurs sans règle ni responsable ; extraits des fiches de « La Maison des marées » et des « Voix du canal » ; quatre familles de partenaires, formats propres à chacun, 120 programmes de conversion, 14 blocages, 30 % des lignes portant l'identifiant, deux plateformes prêtes à transmettre par API, erreurs signalées par courriel, fichiers mensuels avec les sociétés sœurs) ; annexe 2.2 (93 % d'identification avec l'identifiant, 56 % sans, 12 des 15 M€ en attente sans identifiant) ; annexe 1.1 (1,8 million d'œuvres, 6 milliards de lignes, objectif de 95 % et de trois mois, portail unique).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois défauts du référentiel tirés de l'annexe 2.1, chacun avec sa conséquence pour l'identification ou la répartition | 1 |
| a-2 | Organisation cible : référentiel unique des œuvres et des auteurs (données de référence), identifiant unique et identifiant international, règles de cohérence bloquantes, rôles (propriétaire, gestionnaires, auteur), reprise de l'existant et diffusion | 1 |
| b-1 | Apport des normes et standards (XML, API, formats ouverts) et des niveaux d'interopérabilité, appliqué à VOXARIANE | 0,5 |
| b-2 | Plateformes : API pour celles qui le proposent, format publié par VOXARIANE pour les autres, identifiant international demandé, compte rendu d'identification | 0,5 |
| b-3 | Radios et éditeurs de livres audio : format ouvert publié, dépôt contrôlé sur un espace des partenaires ou modèle de tableur, contrôles à la réception | 0,5 |
| b-4 | Sociétés sœurs et gouvernance des échanges : format commun convenu et identifiant international, contrat d'interface, versions, catalogue des flux, responsable | 0,5 |

**Réponse attendue**

*2.1 a) – Les défauts du référentiel et son organisation cible*

**Trois défauts** (1 pt) parmi :
1. **Une même œuvre a plusieurs fiches** : chaque déclaration crée une fiche, sans recherche préalable ; 6 % des fiches créées en 2027 portaient sur une œuvre déjà présente ; « La Maison des marées » existe sous trois titres, avec deux genres. *Conséquence* : le moteur trouve plusieurs œuvres candidates pour une même ligne et ne l'identifie pas automatiquement (une ligne n'est identifiée que si elle se rapproche d'une seule œuvre) ; les écoutes d'une œuvre sont dispersées, et la répartition dépend de la fiche retenue.
2. **Un même auteur a plusieurs fiches** : 41 500 fiches pour 38 000 associés ; A-10233 et A-31560 sont la même autrice. *Conséquence* : droits et relevés éclatés entre deux numéros (relevés incompréhensibles, réclamations), parts calculées sur des fiches différentes, et nombre d'auteurs faux pour le pilotage.
3. **Des données incohérentes acceptées sans contrôle** : la somme des parts n'est pas contrôlée (30 000 œuvres ; 110 % pour « Les Voix du canal », 60/40 puis 50/50 pour « La Maison des marées »). *Conséquence* : droits bloqués quand la somme dépasse 100 %, reliquat en attente quand elle est inférieure : des droits ne sont pas versés.
4. **Un identifiant international trop rarement renseigné** : il est renseigné pour 45 % des œuvres du répertoire (champ facultatif), et seules 30 % des lignes reçues le portent elles-mêmes, ce qui oblige à rapprocher les autres par le titre. *Conséquence* : le rapprochement se fait par le titre, l'auteur et la durée, de façon fragile ; l'annexe 2.2 le confirme : les lignes portant sur des œuvres dont l'identifiant est renseigné dans le répertoire sont identifiées à 93 %, les autres à 56 %, et ces dernières portent 12 des 15 M€ en attente.
5. **Des règles de saisie sans règles de cohérence ni responsable** : la procédure de 2024 fixe le circuit et les informations obligatoires, que le portail contrôle, mais trois acteurs modifient les fiches sans règle qui dise quelle source fait foi, comment reconnaître une œuvre ou un auteur déjà inscrits, ni qui contrôle doublons et parts ; les corrections suivent les réclamations. *Conséquence* : une fiche complète n'est pas pour autant cohérente ; la qualité se dégrade à mesure que les déclarations augmentent, et chaque correction peut être défaite par un autre acteur.

**L'organisation cible** (1 pt) :
- **Un référentiel unique des œuvres et des auteurs**, géré comme des **données de référence** : données stables partagées par toutes les applications (application de gestion des droits, moteur d'identification, portail, progiciel), tenues une seule fois et diffusées aux applications qui les utilisent (F07 § 1 et 6.2 ; gestion des données de référence, en anglais *Master Data Management*, à écrire en toutes lettres). C'est une organisation, pas d'abord un logiciel.
- **Des identifiants** : un identifiant unique, non signifiant et stable pour chaque œuvre et pour chaque auteur ; le pseudonyme et le nom civil deviennent deux noms d'une même fiche d'auteur ; les titres variants (« Maison des marées (La) ») deviennent des titres secondaires d'une même œuvre. L'**identifiant international** est demandé à chaque déclaration et recherché pour les œuvres anciennes les plus écoutées, car c'est la clé partagée avec les plateformes et les sociétés sœurs.
- **Des règles de cohérence**, contrôlées à la saisie et bloquantes : recherche d'une œuvre existante (titre, auteurs, durée) avant toute création ; **somme des parts égale à 100 %**, sans quoi la déclaration n'est pas validée ; champs obligatoires (auteurs, parts, genre, durée, identifiant international s'il existe) ; une seule fiche par auteur, vérifiée à l'inscription. Ces règles traduisent les dimensions de la qualité : unicité, cohérence, complétude, exactitude (F07 § 8.3).
- **Des rôles** : un **propriétaire** des données des œuvres et des auteurs, la directrice de la documentation et des répartitions, qui fixe les règles et arbitre ; des **gestionnaires** (intendants) de la documentation qui traitent les doublons et les anomalies ; l'auteur déclare et corrige sur le portail dans le cadre des règles, la direction des relations avec les auteurs relaie les réclamations sans modifier les fiches elle-même ; la DSI met en œuvre les contrôles ; la responsable des données suit des indicateurs de qualité (part de doublons, part d'œuvres avec identifiant, part d'œuvres dont les parts font 100 %).
- **La reprise de l'existant**, par priorité : fusion des doublons d'auteurs et d'œuvres (proposés par un traitement, validés par un gestionnaire, tracés), mise en cohérence des 30 000 œuvres aux parts incohérentes avec leurs coauteurs, recherche de l'identifiant pour les œuvres les plus écoutées. La circulation suit : chaque création, modification ou fusion est diffusée à toutes les applications, sans ressaisie.

*2.1 b) – Les normes et standards d'échange et l'organisation des échanges*

**L'apport des normes et des standards** (0,5 pt) (F07 § 7) : l'interopérabilité est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle est technique (moyens de transmission, API), syntaxique (formats), sémantique (même sens des données : mêmes définitions, mêmes identifiants) et organisationnelle (responsabilités, contrats d'interface, fréquence, traitement des erreurs).
- **XML** (et JSON) : formats structurés et lisibles par une machine, décrits par un schéma qui permet de contrôler automatiquement un fichier à la réception ;
- **API** : interface publiée par laquelle une application en appelle une autre selon un contrat stable (données, versions, sécurité), en continu plutôt que par fichiers mensuels ;
- **formats ouverts** : spécification publique, utilisable par tous sans dépendre d'un éditeur.
Pour VOXARIANE, un format publié remplacerait les 120 programmes de conversion et leurs blocages ; un identifiant commun (l'identifiant international) assurerait l'interopérabilité sémantique, sans laquelle un fichier bien formé reste mal identifié ; des échanges plus fréquents servent l'objectif de verser trois mois après l'écoute.

**L'organisation des échanges** (1,5 pt) :
- **Un format de déclaration publié par VOXARIANE**, ouvert, structuré (XML ou JSON) et accompagné d'un dictionnaire des données : champs obligatoires (identifiant international quand il existe, titre, auteurs, durée écoutée, date), contrôles décrits. Il s'impose progressivement à tous les partenaires, dans les contrats qu'ils renouvellent.
- **Plateformes** (80 % des lignes) : accepter la transmission **par API** proposée par les deux principales plateformes (35 % des droits perçus), au fil de l'eau ou chaque jour, au format publié ; pour les autres plateformes, le même format par fichier. Leur demander l'identifiant international dans chaque ligne et leur renvoyer un **compte rendu d'identification** (lignes rejetées, lignes non identifiées), pour qu'elles corrigent à la source.
- **Radios et éditeurs de livres audio** (petits partenaires, tableurs) : un modèle de tableur conforme au format publié, ou une saisie sur un espace des partenaires qui contrôle le fichier dès son dépôt (colonnes, durée, titres) et le refuse avec un message clair ; à terme, le format publié lui-même.
- **Sociétés sœurs** : convenir avec elles d'un **format commun** pour les déclarations d'œuvres et les droits, fondé sur l'identifiant international, plutôt que vingt formats bilatéraux ; un seul fichier du répertoire, au même format pour toutes, avec les titres de référence ; à terme, une API.
- **La gouvernance des échanges** : un **contrat d'interface** par flux (qui transmet, quoi, sous quel format, à quelle fréquence, avec quels contrôles, qui traite les erreurs et dans quel délai) ; un **catalogue des flux** tenu par la DSI ; une gestion des **versions** du format, annoncées à l'avance, pour que la modification d'un partenaire ne bloque plus le chargement ; un responsable des échanges à la direction des perceptions, avec la DSI ; des indicateurs (part des lignes au format publié, part des lignes portant l'identifiant, délai entre l'écoute et la réception).

**Réponses tolérées**
- Référentiel porté par l'application de gestion des droits plutôt que par un référentiel distinct, si les règles, les rôles et la diffusion aux autres applications sont prévus.
- Propriétaire placé auprès de la direction de la transformation numérique et des données (responsable des données), si la documentation garde la responsabilité des contrôles au quotidien.
- Défaut « absence de responsable et de règles » combiné avec un autre défaut, s'il est argumenté.
- Échanges avec les sociétés sœurs organisés par une plateforme commune ou un registre partagé, cité comme piste sans en faire le cœur de la réponse, si le format commun et l'identifiant international restent la base.

**Erreurs fréquentes**
- *Référentiel réduit à un outil* (`JUR-T03`) — « acheter un logiciel de référentiel » sans règles, sans rôles ni reprise des doublons.
- *Interopérabilité seulement technique* (`ET-36`) — tout attendre de l'API, en oubliant l'identifiant commun et le contrat d'interface : une API qui transmet des titres mal orthographiés ne règle rien.
- *Gestion des données de référence confondue avec la gestion des terminaux mobiles* (`ET-13`) — le sigle doit être écrit en toutes lettres.
- *Modèle conceptuel, schéma XML ou détail technique des échanges* (`JUR-T07`) — non demandés.
- *Défauts sans conséquence* (`JUR-T01`) — recopier l'annexe sans dire ce que le défaut coûte à l'identification ou à la répartition.
- *Analyse juridique des parts des coauteurs ou des mandats* — hors du sujet : les parts sont des données à rendre cohérentes.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données de référence et référentiel unique | définitions | F07 § 1 et 6.2 | notion de cours |
| Qualité des données : unicité, cohérence, complétude, exactitude | règles de cohérence | F07 § 8.3 | notion de cours |
| Propriétaire et gestionnaire (intendant) des données | rôles | F07 § 8.1 | notion de cours |
| Interopérabilité, XML, API, formats ouverts | apport et organisation | F07 § 7 | notion de cours |

---

### 2.2 – L'identification des écoutes (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », choix justifié de la méthode adaptée à la question de la directrice générale ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », constats tirés du rapprochement des tableaux, appréciation critique d'une affirmation, critique d'un graphique et choix d'une représentation. Limites : aucun calcul statistique, aucun algorithme, aucune approche prédictive construite, aucun outil cité ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.2 (définitions, mesure en lignes et en euros, limites des données, question de Mme MARCAVEL, affirmation de M. LANTHERMOZ ; évolution de 2024 à 2027 ; tableau par source, genre, ancienneté et identifiant ; graphique présenté au conseil) ; annexe 2.1 (identifiant renseigné pour 45 % des œuvres, doublons, formats) ; annexe 1.1 (droits perçus par source, objectif de 95 %).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyses descriptive, exploratoire et prédictive distinguées par leur objet | 0,5 |
| a-2 | Analyse exploratoire choisie, adossée à la description, justifiée par la question (où, pourquoi) et par les données et leurs limites ; prédictive écartée pour ce besoin | 0,5 |
| b-1 | Premier constat tiré du rapprochement d'au moins deux informations et interprété | 0,5 |
| b-2 | Deuxième constat argumenté de même | 0,5 |
| b-3 | Troisième constat argumenté de même | 0,5 |
| b-4 | Affirmation de M. LANTHERMOZ appréciée : en partie vraie en volume (effet de structure), fausse comme cause principale (taux des podcasts en hausse, proche de la moyenne, 4 M€ sur 15) ; levier principal ailleurs ; limites et biais | 0,5 |
| c-1 | Trois défauts du graphique (secteur à douze parts, regroupements additionnés jusqu'à 45 M€, ni titre ni unité ni date, 3D, taux absent) | 0,5 |
| c-2 | Représentation proposée et justifiée par son message (barres horizontales triées par regroupement avec repères de 80 % et de 95 %, ou trajectoire avec cible), titre, unité, source | 0,5 |

**Réponse attendue**

*2.2 a) – La méthode d'analyse*

**Trois méthodes** (0,5 pt) (F08 § 2) :
- l'**analyse descriptive** dit ce qui s'est passé : totaux, taux, répartitions, évolutions, écart à une cible (80 % en 2027, 78 % en 2024, 15 M€ en attente) ; c'est le niveau du tableau de bord ;
- l'**analyse exploratoire** cherche où et pourquoi : elle croise les données selon plusieurs axes, compare des groupes, repère des concentrations et des motifs inattendus, et formule des explications à vérifier ;
- l'**analyse prédictive** estime ce qui va se passer à partir des données passées (prévision des volumes, probabilité qu'une ligne soit identifiée) ; on en interprète les résultats, sans construire le modèle.

**Le choix** (0,5 pt) : « Où agir pour atteindre 95 % ? » demande de localiser les lignes non identifiées et d'en comprendre les causes : c'est une **analyse exploratoire**, adossée à une description préalable. Le taux global ne dit rien des leviers ; il faut le décomposer par source, par genre, par ancienneté et selon l'identifiant, rapprocher les lignes des euros, et chercher ce qui distingue les lignes non identifiées (identifiant absent, œuvre en double, format du partenaire). Les données le permettent en partie : le moteur et l'application fournissent ces axes, mais le détail des lignes n'est gardé que douze mois, les règles ont changé depuis 2024, le genre est déclaré par l'auteur, et le classement des lignes non identifiées par genre, ancienneté et identifiant est approché (d'après l'œuvre rattachée à la main ou la plus probable) ; les explications sont donc des hypothèses à vérifier, par exemple en croisant l'identifiant et le genre. L'**analyse prédictive** ne répond pas à la question (elle prévoit sans dire où agir) ; elle servira ensuite, par exemple pour estimer si la trajectoire atteint 95 % en 2031.

*2.2 b) – Trois constats et l'affirmation de M. LANTHERMOZ*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations rapprochées, leur interprétation, la conséquence) :

1. **L'identifiant international est le facteur le plus discriminant.** Les lignes portant sur des œuvres dont l'identifiant est renseigné dans le répertoire sont identifiées à 93 % ; les autres, à 56 %, et ce taux a baissé (60 % en 2024). Les lignes sans identifiant ne font que 35 % des lignes, mais 77 % des lignes non identifiées et 12 des 15 M€ en attente. Or l'identifiant n'est renseigné que pour 45 % des œuvres (annexe 2.1). *Conséquence* : le premier levier est le référentiel (identifiant demandé à la déclaration et recherché pour les œuvres anciennes, doublons fusionnés : question 2.1), et non un segment d'écoute ; c'est le seul qui, à lui seul, rapproche l'ensemble de l'objectif (si les lignes sans identifiant étaient identifiées comme les autres, le taux approcherait 93 %).
2. **Le taux progresse trop lentement pendant que le volume à traiter explose.** Le taux passe de 78 % à 80 % en trois ans, alors que les lignes doublent (3 à 6 milliards) et que les droits en attente passent de 10 à 15 M€. *Conséquence* : à ce rythme, 95 % en 2031 est hors d'atteinte ; un traitement manuel ne peut pas suivre le volume (questions 2.5 et 2.4) : il faut agir à la source.
3. **Les lignes et les euros ne disent pas la même chose.** Les plateformes font 80 % des lignes et 72 % des non identifiées, mais 7 M€ en attente sur 110 M€ perçus ; les livres audio (genre) font 15 % des lignes mais 6 M€ en attente, autant que les œuvres de 1998 à 2009 ; les sociétés sœurs, 5 % des lignes, 60 % d'identification en baisse et 3 M€ en attente pour 22 M€ perçus. *Conséquence* : pour l'objectif de 95 % (mesuré en lignes), agir sur les plateformes ; pour les auteurs et les 15 M€, agir aussi sur les livres audio, l'étranger et les œuvres anciennes. Le tableau de bord doit suivre les deux mesures.
4. **Les œuvres anciennes reculent.** Les œuvres déclarées de 1998 à 2009 ont le plus faible taux (68 %, en baisse depuis 70 %), 32 % des lignes non identifiées et 6 M€ en attente ; elles ont été déclarées sur papier, avant que l'identifiant ne se diffuse. Les œuvres de 2025 à 2027 (83 %) sont moins bien identifiées que celles de 2020 à 2024 (88 %), car une partie est écoutée avant d'être déclarée. *Conséquence* : une campagne de reprise des œuvres anciennes les plus écoutées, et une déclaration plus rapide des œuvres nouvelles.

**L'affirmation de M. LANTHERMOZ** (0,5 pt) est **en partie vraie, mais fausse comme explication et comme priorité** :
- *ce qui est vrai* : les podcasts sont passés de 30 % à 60 % des lignes, avec un taux plus faible que celui des fictions et des documentaires (87 % et 85 %) en 2024, au niveau de celui des livres audio (70 %) ; leur croissance a donc freiné le taux global (effet de structure), et ils font 63 % des lignes non identifiées ;
- *ce qui est faux* : leur taux est celui qui a le plus progressé (70 % → 79 %, + 9 points) et il est aujourd'hui proche de la moyenne (80 %) ; leurs 63 % de lignes non identifiées correspondent à peu près à leur poids (60 % des lignes) : c'est un **effet de taille**, pas une anomalie ; ils ne pèsent que 4 des 15 M€ en attente, contre 6 M€ pour les livres audio, dont le taux est le plus bas des genres (72 %) ;
- *la cause probable est ailleurs* : l'absence d'identifiant (56 % contre 93 %) traverse tous les genres ; « mal déclarés » vise en réalité la qualité du référentiel et des formats, pas un genre ;
- *prudence* : les règles de rapprochement ont changé depuis 2024, certains podcasts sont déclarés comme des fictions, et le tableau ne croise pas le genre et l'identifiant ; il faudrait ce croisement pour conclure. Retenir l'explication qu'on avait en tête est un **biais de confirmation** ; un lien entre deux chiffres n'est pas une preuve de cause (F08 § 5).

Conclusion : concentrer les moyens sur les podcasts traiterait un symptôme ; la priorité est l'identifiant international et la qualité du référentiel, puis les formats des partenaires.

*2.2 c) – Le graphique et son remplacement*

**Trois défauts** (0,5 pt) parmi :
- un **secteur à douze parts**, illisible : un secteur ne se lit qu'avec deux à cinq parts, et la 3D déforme les surfaces (F08 § 5) ;
- il **additionne trois regroupements** différents (sources, genres, anciennetés) qui découpent chacun les mêmes 15 M€ : le total affiché est de 45 M€, d'où la question de l'administrateur ; un secteur suppose des parts d'un même tout ;
- **ni titre, ni unité, ni date**, ni source : le lecteur ne sait ni ce qui est mesuré (des euros), ni à quelle date ;
- il **ne montre ni le taux, ni la cible, ni l'évolution** : il ne répond pas à la question du conseil (où en est-on de l'objectif de 95 %, où agir ?) ; et il ne montre pas l'identifiant, le facteur le plus discriminant.

**La représentation proposée** (0,5 pt) : des **barres horizontales triées**, une petite série par regroupement (source, genre, ancienneté, identifiant), donnant le taux d'identification de 2027 de chaque segment, avec une **ligne verticale à 80 %** (taux actuel) et une **à 95 %** (cible de « Cap Écoute 2031 ») ; à côté de chaque barre, les droits en attente en M€. Titre explicite (« Où se perdent les écoutes non identifiées en 2027 »), unités (% des lignes, M€), date et source. Message : les lignes sans identifiant (56 %, 12 M€) sont l'écart principal, bien plus que les podcasts. En complément, une **courbe** du taux de 2024 à 2027 prolongée par la trajectoire nécessaire jusqu'à 95 % en 2031 montre le retard. À éviter : secteur, 3D, axe tronqué qui grossirait les écarts.

**Réponses tolérées**
- Analyse descriptive retenue comme méthode, si le candidat la prolonge par des croisements qui relèvent en fait de l'exploration et en tire des pistes d'action.
- Analyse diagnostique, ou analyse prescriptive citée comme étape suivante, si la recherche des causes est au cœur de la réponse.
- Autres constats (radios bien identifiées, 88 %, avec 2 M€ en attente ; sociétés sœurs seules en baisse avec les œuvres anciennes), s'ils rapprochent au moins deux informations et débouchent sur une conséquence.
- Appréciation plus sévère (« l'affirmation est fausse »), si elle s'appuie sur la progression du taux des podcasts et sur leur poids en euros ; appréciation plus favorable, si elle reconnaît l'effet de structure et le compare à l'effet de l'identifiant.
- Carte de chaleur croisant le genre et l'identifiant, proposée comme analyse à produire, si le candidat signale que le tableau ne la permet pas encore.

**Erreurs fréquentes**
- *Valeurs absolues lues au lieu des taux* (`ET-26`) — « les podcasts font 63 % des lignes non identifiées, ils sont donc le problème » sans rapprocher ce chiffre de leurs 60 % de lignes.
- *Corrélation présentée comme causalité* (`ET-26`) — attribuer la stagnation aux podcasts parce que leur volume et le taux ont évolué ensemble.
- *Lignes et euros confondus* (`JUR-D06`) — raisonner sur les droits en attente comme sur le taux, ou l'inverse, sans le dire.
- *Analyse prédictive choisie pour localiser les causes* — prévoir le taux ne dit pas où agir.
- *Calcul statistique ou algorithme* (`JUR-T07`) — non demandés.
- *Constat sans conséquence* (`JUR-T03`) — décrire le tableau sans dire où agir.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 | notion de cours |
| Choix d'une représentation, secteur, 3D, axe tronqué, valeurs absolues et taux | méthode | F08 § 5 | notion de cours |
| Biais de confirmation, corrélation et causalité, prudence d'interprétation | méthode | F08 § 5 et 7 | notion de cours |

---

### 2.3 – Les demandes sur les données et leur conservation (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », appréciation de deux demandes au regard des principes du RGPD donnés par l'annexe 2.6 et d'une approche critique de la monétisation, puis règles de conservation tirées des durées fixées par l'annexe 2.3 et des principes de l'archivage ; `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », stockage distingué de l'archivage et sort final des données. Limites : RGPD en principe, sans base légale à qualifier, sans droits des personnes, sans formalité ni sanction (UE 1) ; aucune durée légale inventée ; aucune analyse juridique des contrats avec les plateformes ; ni sécurité des coordonnées ni du portail (dossier 3).

**Annexes mobilisées** : annexe 2.3 (demande de PERVENOR Études, fichier détaillé avec code d'abonné, 150 000 € par an, licence exclusive de trois ans, revente ; demande de SONARELLE ; contrats réservant les déclarations à la perception et à la répartition ; relevés depuis 1998 copiés dans des tableurs ; pièces des versements sans limite ; 2 500 fiches d'auteurs décédés ; aucun tableau des durées ; délégué non consulté ; durées fixées en 2027 ; « le stockage n'est pas cher » ; positions) ; annexe 2.6 (RGPD, anonymisation, monétisation, archivage électronique) ; annexe 1.1 (frais de gestion de 22 M€, droits perçus des plateformes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Demande de PERVENOR Études appréciée (code d'abonné : donnée pseudonymisée, donc personnelle ; finalité et contrat ; monétisation critique : 150 k€ face à 22 M€ de frais, exclusivité, confiance des plateformes) ; réponse : refus du fichier détaillé, baromètre agrégé et anonymisé possible, sous conditions | 0,5 |
| 2 | Demande de SONARELLE appréciée (données collectées pour gérer les droits, finalité incompatible, propriété des données, conflit d'intérêts) ; réponse : refus de transmettre, position commune et information des auteurs | 0,5 |
| 3 | Conservation actuelle appréciée : durée illimitée contraire au principe de conservation limitée, copies en tableurs ouverts, coordonnées des auteurs décédés, aucun tableau des durées ni registre à jour ; stockage distingué de l'archivage | 0,5 |
| 4 | Deux règles de conservation tirées des durées fixées en 2027 (relevés et pièces : base active puis archivage électronique jusqu'à dix ans, puis destruction tracée, tableurs supprimés ; coordonnées des auteurs décédés supprimées cinq ans après le dernier versement), avec leur mise en œuvre | 0,5 |

**Réponse attendue**

**La demande de PERVENOR Études** (0,5 pt) :
- *Appréciation* : le fichier détaillé contient le code d'abonné attribué par la plateforme ; des données **pseudonymisées** restent des **données personnelles** (annexe 2.6) : les écoutes de chaque abonné, avec leur heure et leur région, permettent de suivre une personne. Les lignes ont été transmises pour la perception et la répartition (contrats des plateformes) : les vendre serait une **finalité incompatible**, et VOXARIANE n'en est pas libre à l'égard des plateformes. Sur le fond, la monétisation se juge de façon critique : 150 000 € par an pèsent moins de 1 % des 22 M€ de frais de gestion, l'exclusivité de trois ans et la revente échappent à VOXARIANE, et la confiance des plateformes, qui déclarent leurs écoutes à VOXARIANE, et des auteurs vaut davantage.
- *Réponse* : **refuser le fichier détaillé** ; examiner un **baromètre agrégé** (écoutes par genre et par région, chaque mois), calculé par VOXARIANE elle-même et **anonymisé** (aucun code d'abonné, des regroupements assez larges pour qu'on ne puisse isoler personne), après accord des plateformes, avis du délégué à la protection des données et décision du conseil d'administration, sans exclusivité longue ; inscrire ce traitement au registre.

**La demande de SONARELLE** (0,5 pt) :
- *Appréciation* : les coordonnées des auteurs ont été confiées à VOXARIANE pour gérer leurs droits (« pas pour être démarchés ») ; les transmettre à une plateforme pour qu'elle les démarche serait une finalité incompatible ; VOXARIANE n'en est pas propriétaire et ne peut pas en disposer (annexe 2.6 : une personne ne peut pas céder ses données ni renoncer à ses garanties) ; la demande vise de plus à traiter directement avec les auteurs, en concurrence avec la gestion collective.
- *Réponse* : **refuser la transmission**, par écrit, avec l'avis du délégué ; proposer à SONARELLE de présenter son offre par ses propres canaux ; informer les auteurs de podcasts de la demande reçue et de la réponse de VOXARIANE. La crainte de M. LANTHERMOZ se traite par la relation commerciale (API, comptes rendus d'identification : question 2.1), non par la cession de données.

**La conservation actuelle** (0,5 pt) : tout conserver sans limite contredit le principe de **conservation limitée** et la **minimisation** (annexe 2.6) : 1 500 auteurs décédés sans droits depuis plus de cinq ans gardent adresse, téléphone et courriel ; les relevés et les pièces sont **copiés dans des tableurs** ouverts à toute une direction, sans durée ni contrôle ; aucun tableau des durées n'existe et le registre des traitements ne mentionne ni les tableurs ni les durées. L'argument « le stockage n'est pas cher » confond **stockage et archivage** : le stockage garde des données vivantes et modifiables dans les applications ; l'archivage conserve des documents figés, intègres, lisibles dans le temps, tracés et d'accès restreint, pendant une durée définie, puis les détruit ou les conserve définitivement (annexe 2.6 ; F06 § 5 ; F07 § 8.4). Le coût réel tient aux risques (fuite, données inexactes, régularisations impossibles à prouver), non aux disques.

**Deux règles de conservation** (0,5 pt), tirées des durées fixées en 2027 (aucune durée légale n'est à inventer) :
1. **Relevés de répartition et pièces des versements** : en base active, consultables par l'auteur sur le portail pendant cinq ans ; puis versés dans un **système d'archivage électronique** (intégrité, traçabilité, accès réservé à quelques personnes, conception inspirée de NF Z42-013) jusqu'à dix ans après la répartition ou le versement ; puis **détruits**, avec une trace de la destruction. Les copies dans les tableurs sont supprimées.
2. **Données des auteurs décédés** : les coordonnées sont supprimées cinq ans après le dernier versement de droits ; l'identité reste attachée aux œuvres dans le référentiel.
Mise en œuvre : un tableau des durées par catégorie de données, validé par le secrétariat général et le délégué à la protection des données, reporté dans le registre des traitements ; des purges programmées dans les applications ; un responsable par catégorie (propriétaire des données) ; une revue annuelle.

**Réponses tolérées**
- Baromètre refusé en totalité, si la réponse est argumentée par la finalité, le contrat avec les plateformes et le faible enjeu financier.
- Transmission à SONARELLE envisagée seulement pour les auteurs qui l'auraient expressément demandé, si le candidat en fait une démarche de l'auteur et non une cession par VOXARIANE.
- Autres règles de conservation (tableurs supprimés au profit d'une seule source ; données d'écoute détaillées gardées douze mois), si elles s'appuient sur l'annexe et distinguent stockage et archivage.

**Erreurs fréquentes**
- *Données pseudonymisées présentées comme anonymes* — le code d'abonné laisse les données personnelles.
- *Monétisation présentée sans regard critique* (`JUR-T03`) — accepter les 150 000 € pour le taux de frais de gestion sans voir la finalité, le contrat ni la confiance des partenaires.
- *Stockage confondu avec l'archivage* — « tout garder sur les serveurs, c'est archiver ».
- *Durée légale inventée* — les durées sont celles que l'annexe donne.
- *Analyse juridique* (`JUR-T07`) — bases légales, droits des personnes, sanctions de l'autorité de contrôle : non demandés (UE 1).
- *DPO confondu avec le responsable de la sécurité* (`ET-29`) — le délégué conseille et contrôle ; il ne décide pas à la place de la direction.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| RGPD, règlement (UE) 2016/679 | finalités, minimisation, conservation limitée, registre, données pseudonymisées, en principe | `rgpd` ; annexe 2.6 ; F15 § 1 et 2 | en vigueur depuis le 25/05/2018 |
| Anonymisation (autorité de contrôle, 19/05/2020) | trois critères | `cnil_anonymisation_2020` ; annexe 2.6 | publié |
| Monétisation des données personnelles (autorité de contrôle, 17/11/2025) | pas de cession de ses données | `cnil_monetisation_2025` ; annexe 2.6 ; F07 § 8.6 | publié |
| NF Z42-013 | archivage électronique, en principe | `nf_z42_013` ; F06 § 5 | en vigueur, norme volontaire |

---

### 2.4 – Le coût du système d'information et son tableau de bord (2 points)

**Référence au programme**
- §3.1 – Mesurer et piloter la performance des systèmes d'information : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », centre de coûts, imputation aux missions par des inducteurs, lien avec le taux de frais de gestion, critique d'un ratio par auteur ; `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », critique et refonte du tableau de bord de 2019 ; `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », deux indicateurs nouveaux à cinq champs. Limites : aucun calcul de coût complet, aucune analyse d'écarts, aucun calcul actualisé, aucune règle comptable ; aucune analyse financière de VOXARIANE.

**Annexes mobilisées** : annexe 2.4 (dépenses par nature, 5 000 k€, hébergement facturé selon les volumes et passé de 450 à 900 k€, un seul centre de coûts, temps de la DSI non suivi, près d'un quart des frais de gestion, taux suivi globalement, question des administrateurs et calcul de 130 € par auteur, moitié des auteurs sous 300 € ; tableau de bord de 2019) ; annexe 1.1 (220 M€, 10 % puis 8 %, 6 milliards de lignes, 80 %, neuf mois puis trois) ; annexe 2.2 (lignes en hausse).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Contrôle de gestion du SI défini et appliqué : du centre de coûts unique à l'imputation aux quatre missions par des inducteurs tirés de l'annexe | 0,5 |
| a-2 | Lien avec le taux de frais de gestion (près d'un quart des frais, coûts qui suivent les volumes, objectif de 8 %) et réponse argumentée aux administrateurs (moyenne par auteur trompeuse, coût par mission et par ligne identifiée) | 0,5 |
| b-1 | Deux améliorations de structure et de revue (indicateurs obsolètes supprimés, indicateurs reliés à « Cap Écoute 2031 » sur les axes du BSC et l'ESG, cibles, responsables, destinataires, revue périodique selon la roue de Deming) | 0,5 |
| b-2 | Deux indicateurs nouveaux, chacun avec formule, source, fréquence, cible et axe | 0,5 |

**Réponse attendue**

*2.4 a) – Le contrôle de gestion du SI de VOXARIANE*

**Les fondamentaux** (0,5 pt) (F09 § 2) : le contrôle de gestion du SI rend la dépense lisible et la relie à la valeur produite : combien coûte le SI, quelles activités le consomment, ce qu'il leur apporte. Il suppose de sortir du seul **centre de coûts** « informatique » suivi par nature, pour **imputer** les dépenses aux activités qui les consomment, grâce à des **inducteurs** (une démarche de type ABC, en principe). À VOXARIANE, les missions sont percevoir, identifier, répartir et servir les auteurs :
- l'**hébergement** des traitements de masse (900 k€), facturé selon les volumes, va à l'**identification**, au prorata des lignes traitées ;
- le **personnel de la DSI** (2 100 k€), par un suivi simple du temps par application et par mission (application de 2003 : répartition et perception ; moteur : identification ; portail : auteurs) ;
- l'**ESN** (700 k€) au portail (auteurs) et à l'application de 2003 ; les **licences du progiciel** aux versements (répartition) ;
- la maintenance et le matériel, mutualisés, au prorata du personnel ou des postes.
Le résultat est montré aux directions (refacturation interne en principe, sans écriture), pour qu'elles voient ce que coûtent leurs demandes.

**Le lien avec le taux de frais de gestion et la réponse aux administrateurs** (0,5 pt) : le SI représente près d'un quart des frais de gestion ; l'objectif de 8 % demande de savoir quelle mission les consomme et comment ils évoluent. L'hébergement a doublé avec les lignes (450 k€ en 2024, 900 k€ en 2027) : si les coûts suivent les volumes, l'objectif est hors d'atteinte ; il faut donc suivre un **coût par ligne identifiée**, qui doit baisser, et réduire le traitement manuel (questions 2.2 et 2.5). Aux administrateurs : « 130 € par auteur » est une **moyenne trompeuse** ; les dépenses du SI ne dépendent pas du nombre d'auteurs mais des lignes traitées et des répartitions, et les auteurs sont très inégaux (la moitié perçoit moins de 300 € par an). Mieux vaut leur présenter le **coût du SI par mission**, le **coût par million de lignes identifiées** et la **part des dépenses du SI dans les droits perçus** (5 M€ sur 220 M€, un peu plus de 2 %), suivis dans le temps.

*2.4 b) – Trois améliorations du tableau de bord du SI*

**Trois améliorations** (0,5 pt pour la structure et la revue, 0,5 pt pour les deux indicateurs) (F09 § 4 et 4.3) :
1. **Faire le tri** : supprimer les indicateurs qui ne sont plus calculés (messagerie, impressions, schéma directeur 2019-2022) et ramener les indicateurs techniques (disques, traitement nocturne, fichiers chargés) au tableau de bord opérationnel de la DSI.
2. **Relier le tableau de bord à « Cap Écoute 2031 »**, en peu d'indicateurs répartis sur les axes du Balanced Scorecard adapté à la DSI (contribution financière, auteurs et partenaires, processus, apprentissage) et un indicateur environnemental : taux d'identification automatique, délai entre l'écoute et le versement, coût du SI par ligne identifiée, satisfaction des auteurs, qualité du référentiel ; chacun avec cible, seuil d'alerte, responsable et commentaire ; deux niveaux, le comité de direction chaque mois et le conseil d'administration deux fois par an.
3. **Organiser sa revue** : revue annuelle des indicateurs et des cibles selon la roue de Deming (planifier, faire, vérifier, agir), en comité de direction, avec retrait des indicateurs devenus inutiles ; le contrôleur de gestion et la responsable des données en sont les garants.

**Deux indicateurs nouveaux** parmi :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Coût du SI par million de lignes identifiées automatiquement | dépenses du SI de la période / nombre de millions de lignes identifiées automatiquement | dépenses suivies par le contrôle de gestion ; moteur d'identification | trimestrielle, en cumul annuel | en baisse chaque année (environ 1 000 € en 2027 : 5 M€ pour 4 800 millions de lignes) | financier |
| Taux d'identification automatique des écoutes | lignes identifiées automatiquement / lignes déclarées × 100 | moteur d'identification | mensuelle, par source | 95 % en 2031 (80 % en 2027), avec une étape intermédiaire chaque année | processus |
| Délai moyen entre l'écoute et le versement | moyenne, pondérée par les montants, du nombre de mois entre la date d'écoute et la date de versement | application de gestion des droits et progiciel de gestion financière | à chaque répartition (trimestrielle) | trois mois en 2031 (neuf en 2027) | client (auteurs) |

**Réponses tolérées**
- Inducteurs différents (nombre de relevés pour la répartition, connexions au portail pour les auteurs), s'ils sont justifiés par l'annexe.
- Indicateur de qualité du référentiel (part des œuvres portant l'identifiant international) ou de satisfaction des auteurs, s'il porte ses cinq champs.
- Indicateur environnemental (énergie ou empreinte des traitements de masse) cité sans chiffre de référence, s'il porte ses cinq champs.

**Erreurs fréquentes**
- *Calcul de coût complet ou analyse d'écarts* (`JUR-T07`) — non demandés.
- *Indicateurs génériques ou seulement techniques* (`ET-18`) — reconduire les indicateurs de 2019 avec une cible.
- *Indicateur sans formule, source, fréquence, cible ou axe* (`JUR-A02`) — une liste de noms ne suffit pas.
- *Moyenne par auteur acceptée sans critique* (`JUR-D06`) — elle masque la dispersion et ne correspond à aucun inducteur.
- *Règle comptable ou analyse financière de VOXARIANE* — hors du sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion du SI : centre de coûts, inducteurs, refacturation interne | méthode | F09 § 2 | notion de cours |
| Balanced Scorecard adapté à la DSI (IT Balanced Scorecard, Van Grembergen) | axes du tableau de bord | `van_grembergen_it_bsc` ; F09 § 4.1 | publié |
| Indicateur à cinq champs, revue et amélioration continue (roue de Deming) | méthode | F08 § 3 ; F09 § 4.2 et 4.3 | notion de cours |

---

### 2.5 – L'audit du traitement des écoutes non identifiées (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse », note bornée, hiérarchisée, adressée au conseil d'administration, tenant compte des réponses des audités ; `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI », appliqués à la seconde phase. Limites : aucun audit légal, aucune règle comptable, aucun test technique, aucune démarche d'audit à décrire.

**Annexes mobilisées** : annexe 2.5 (mission, périmètre, méthode, passé de l'auditrice, seconde phase ; neuf constats, dont trois bonnes pratiques ; deux constats contestés et la précision de l'auditrice) ; annexe 2.2 (droits en attente de 10 à 15 M€, taux mesuré chaque mois) ; annexe 1.1 (conseil d'administration, objectif de 95 % et de trois mois).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Note adressée au conseil, objet et périmètre, appréciation d'ensemble en une phrase et points forts (procédure, double validation, suivi du taux), vingt lignes au plus | 0,5 |
| a-2 | Trois constats regroupés et hiérarchisés (règles modifiées sans trace et séparation des tâches ; traitement sans priorité selon les montants ; droits en attente non suivis et traces insuffisantes), chacun avec risque, recommandation, responsable, échéance ; contestations traitées | 1 |
| b | Deux points de vigilance appliqués (indépendance de l'auditrice, accès aux journaux, compétences, adhésion des audités, suivi des recommandations) | 0,5 |

**Réponse attendue**

*2.5 a) – La note de synthèse* (1,5 pt)

La note s'organise ainsi (F10 § 5) : objet et périmètre ; appréciation d'ensemble ; points forts ; trois constats hiérarchisés, regroupés à partir des neuf notes (4 et 5 ; 1 ; 6, 7 et 8), chacun avec son risque, sa recommandation, son responsable et son échéance ; prise en compte des deux contestations ; suite. Les deux contestations sont traitées sans être écartées : la première (équité envers les auteurs de podcasts) conduit à une priorité par montant assortie d'un délai garanti pour les petits montants ; la seconde ne tient pas faute de compte rendu, ce qui confirme le constat.

<!-- note -->
Au conseil d'administration – Audit interne du traitement des écoutes non identifiées (2027)
Appréciation : traitement manuel encadré, mais ni ciblé ni tracé : maîtrise insuffisante
au regard des 15 M€ en attente. Points forts : procédure écrite à jour, double validation
au-delà de 500 €, taux suivi chaque mois et analysé chaque trimestre.
1. Priorité 1 – Règles du moteur modifiées sans trace : 35 changements en 2027, sans
demande ni validation, par des analystes qui valident aussi des identifications. Risque :
erreurs de répartition indétectables, fraude possible. Recommandation : circuit de
changement (demande, validation, historique) et séparation des tâches. Responsables :
directrice de la documentation et responsable de la DSI ; avant la répartition de juin
2028. La direction conteste ; aucun compte rendu ne permet de le vérifier.
2. Priorité 1 – Traitement sans priorité selon les montants : 70 % des lignes traitées
valent moins d'un centime, 5 % des lignes portent 60 % des droits. Risque : droits
importants bloqués, coût élevé. Recommandation : traiter d'abord les gros montants, avec
un délai garanti pour les petits, regroupés par auteur, ce qui répond à la crainte de la
direction d'oublier les petits auteurs. Directrice de la documentation ; septembre 2028.
3. Priorité 2 – Attente non suivie par ancienneté (lignes de 2023), tableur sans
historique, journaux gardés douze mois. Risque : droits jamais répartis, preuves perdues.
Recommandation : suivi par ancienneté et échéances, traces conservées. Responsable des
données et DSI ; décembre 2028. Suite : seconde phase de mai à juillet, suivi au conseil.
<!-- /note -->

*2.5 b) – Deux points de vigilance pour la seconde phase* (0,5 pt) parmi (F10 § 1.2 ; périmètre 3.2.e) :
- **L'indépendance** : Mme MONTRAVELLE a été gestionnaire à la direction qu'elle audite jusqu'en 2025, et deux constats sont contestés ; l'exactitude des identifications manuelles faites par ses anciens collègues doit être vérifiée par une autre personne ou avec un appui extérieur, et ses constats étayés par des preuves écrites.
- **L'accès aux données** : les journaux du moteur ne sont gardés que douze mois par l'hébergeur ; une partie des journaux de 2027 est déjà perdue ; il faut obtenir dès maintenant l'extraction et la conservation des journaux encore disponibles (depuis le printemps 2027) et de ceux de 2028, ainsi que le tableur des identifications manuelles figé à une date, faute de quoi la seconde phase n'aura plus de preuves.
- **Les compétences** : vérifier des règles de rapprochement et des identifications demande des compétences en données et en SI que l'auditrice seule n'a pas ; associer la responsable des données (sans qu'elle audite son propre travail) ou un auditeur SI.
- **L'adhésion des audités et le suivi** : faire valider les constats de façon contradictoire avec la direction de la documentation, et présenter au conseil un plan d'action avec responsables et échéances, suivi à chaque séance.

**Réponses tolérées**
- Note structurée autrement (constats regroupés par risque : maîtrise du moteur, efficacité du traitement, suivi de l'attente), si elle reste dans les vingt lignes et donne pour chaque constat le risque, la recommandation, le responsable et l'échéance.
- Hiérarchie différente (traitement par montant en premier, au regard des 15 M€), si elle est justifiée.
- Échéances différentes, si elles sont cohérentes avec le calendrier des répartitions et la seconde phase.

**Erreurs fréquentes**
- *Liste de constats non hiérarchisés, sans risque ni responsable* (`JUR-T03`) — recopier les neuf notes.
- *Note qui dépasse vingt lignes ou ignore le destinataire* (`JUR-S07`) — le conseil attend une appréciation et des priorités, pas un rapport.
- *Contestations ignorées ou acceptées sans examen* — la note dit ce qu'il en reste.
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`) — aucune règle comptable n'est en jeu.
- *Points de vigilance génériques* (`JUR-T01`) — citer l'indépendance sans dire pourquoi elle pose question ici.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Note de synthèse d'audit : appréciation, constats, risque, recommandation, responsable, échéance | méthode | F10 § 1.2 et 5 | notion de cours |
| Séparation des tâches et traçabilité | constats | F10 § 3.1 et 3.2 | notion de cours |
| Facteurs de succès de l'audit du SI : indépendance, accès aux données, compétences, adhésion, suivi | vigilance | F10 § 1.2 ; périmètre 3.2.e | notion de cours |
