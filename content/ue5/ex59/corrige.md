# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 59 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 7, interopérabilité ; § 8.1 à 8.3, rôles, DAMA-DMBOK et qualité ; § 8.6, valeur des données), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 5, représentations et biais ; § 6, outils décisionnels), F11 blockchain et crypto-actifs (§ 1, principes ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3, MiCA et ISO 22739), F13 intelligence artificielle (§ 1, typologie ; § 2 et 3, usages et risques), F15 RGPD opérationnel, glossaire, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle logique exécuté, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des politiques voyage et des réservations, et l'interopérabilité | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) ; `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4,5 |
| 2.2 Les billets non utilisés et la restitution des données | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés ; `2.2.d` Outils décisionnels | 4 |
| 2.3 La gouvernance des données des voyages | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 1,5 |
| 2.4 Le registre partagé des commissions hôtelières | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.b` Fonctionnement des technologies de registres distribués (DLT) ; `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 2 |
| 2.5 L'intelligence artificielle de détection des comportements anormaux | `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 1 |
| **Dossier 2 – Organiser, exploiter et partager les données des voyages** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, interopérabilité et ses niveaux, chaîne de traitement, choix d'une représentation, outil décisionnel, gouvernance des données et rôles, registre partagé et grille d'opportunité, MiCA, apprentissage automatique) environ 3 points (la moitié des items 2.1 a-1, 2.1 a-4, 2.1 b-1, 2.2 a-1, 2.2 c-1, 2.3-1, 2.4 a-1, 2.4 b et 2.5-1, qui mêlent définition et application, et une partie de 2.1 a-5) ; analyse des annexes et recommandations environ 10 points, soit environ 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 2.1 – Le modèle des politiques voyage et des réservations, et l'interopérabilité (4,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (six entités, une association un à un, une association plusieurs à plusieurs, des versions successives) ; `2.1.a` « Structurer et organiser les données […] afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes » ; `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », sans détail de protocole. L'interopérabilité est traitée sur le plan technique et sur le plan organisationnel (limite du programme). Aucune requête ; modèle physique seulement nommé.

**Annexes mobilisées** : annexe 2.1 (codes des entreprises clientes, politiques saisies deux fois, fichier nocturne des quatre back-offices propres, demande des grands clients, règles de gestion RG1 à RG7) ; annexe 1.1 (outil de réservation en ligne, mid-office, back-office hébergé pour 34 agences, reporting en tableur, 2 400 entreprises clientes, 45 grands clients).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Six entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; code unique du GIE et SIREN de l'entreprise ; agence gestionnaire, prestation, fournisseur et catégorie traités en attributs, avec une justification | 0,5 |
| a-2 | Associations avoir, comporter, appartenir et concerner, avec leurs cardinalités lues dans les deux sens (entreprise sans voyageur, voyageur sans réservation) | 0,5 |
| a-3 | Réservation contrôlée au regard d'une seule version (controler, 1,1 — 0,n) et rôle de l'historique ; dérogation portée par une réservation hors politique au plus (0,1 — 1,1) ; association plusieurs à plusieurs entre dérogation et règles | 0,5 |
| a-4 | Règles de passage énoncées : table par entité, clé étrangère côté 1, clé étrangère unique pour l'association un à un, table à clé composée pour l'association plusieurs à plusieurs | 0,5 |
| a-5 | Modèle logique de sept tables, clés primaires, clés étrangères (#), clé étrangère unique dans Derogation, table Ecart à clé composée ; règle non exprimée par les clés signalée (politique de l'entreprise du voyageur ; valorisé) | 0,5 |
| b-1 | Interopérabilité définie, ses niveaux (technique, syntaxique, sémantique, organisationnel) appliqués aux quatre constats de l'annexe 2.1 A | 0,5 |
| b-2 | Mesure 1 : référentiel commun des entreprises clientes (code du GIE, SIREN, correspondance des 3 100 codes, politique saisie une fois), niveau sémantique, condition organisationnelle | 0,5 |
| b-3 | Mesure 2 : interfaces de programmation publiées par la plateforme pour les back-offices et les outils de notes de frais, à la place du fichier nocturne et des envois à la main, niveau technique, condition organisationnelle | 0,5 |
| b-4 | Mesure 3 : formats ouverts et documentés, contrat d'interface (qui publie, qui reçoit, fréquence, qualité, incidents), niveau syntaxique et organisationnel ; ordre de mise en œuvre | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour le contrôle et la dérogation) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Entreprise_cliente** (<u>code_client</u>, raison_sociale, siren, code_agence) (RG1) ;
- **Politique_voyage** (<u>num_politique</u>, num_version, date_effet) (RG2) ;
- **Regle** (<u>num_regle</u>, prestation_visee, categorie_voyageur, duree_trajet_min, classe_autorisee, ville, plafond_nuit) (RG3) ;
- **Voyageur** (<u>num_voyageur</u>, nom_voyageur, categorie) (RG4) ;
- **Reservation** (<u>num_reservation</u>, date_reservation, date_depart, prestation, fournisseur, montant, conformite) (RG5) ;
- **Derogation** (<u>num_derogation</u>, motif, approbateur, date_accord) (RG7).

Le **code de l'entreprise cliente** est attribué par le GIE et vaut pour toutes les agences et tous les outils ; le SIREN en est un attribut de contrôle, qui permet de reconnaître une même entreprise sous plusieurs anciens codes : c'est la réponse aux 3 100 codes de l'annexe 2.1 A. L'agence gestionnaire, la prestation, le fournisseur et la catégorie du voyageur restent des attributs : les règles de gestion ne leur donnent aucune propriété propre (F07 § 2). La ville et le plafond ne sont renseignés que pour les règles hôtelières, la classe et la durée de trajet pour les règles de transport.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| avoir | Entreprise_cliente **1,n** — Politique_voyage **1,1** | une entreprise a au moins une politique, les versions successives s'ajoutant ; une politique appartient à une seule entreprise (RG2) |
| comporter | Politique_voyage **1,n** — Regle **1,1** | une politique comporte au moins une règle ; une règle appartient à une seule politique (RG3) |
| appartenir | Voyageur **1,1** — Entreprise_cliente **0,n** | un voyageur appartient à une seule entreprise ; une entreprise peut n'avoir encore aucun voyageur (RG4) |
| concerner | Reservation **1,1** — Voyageur **0,n** | une réservation concerne un seul voyageur ; un voyageur peut n'avoir encore aucune réservation (RG5) |
| controler | Reservation **1,1** — Politique_voyage **0,n** | une réservation est contrôlée au regard d'une seule version de politique, celle en vigueur à sa date ; une politique peut n'avoir servi à aucun contrôle (RG6) |
| porter | Derogation **1,1** — Reservation **0,1** | une dérogation porte sur une seule réservation ; une réservation en porte au plus une : aucune si elle est conforme (RG7) |
| s_ecarter | Derogation **1,n** — Regle **0,n** | une dérogation s'écarte d'au moins une règle ; une règle peut n'avoir donné lieu à aucune dérogation, ou à plusieurs (RG7) |

Deux points font la qualité du modèle. D'abord, les **versions successives** de la politique sont des occurrences distinctes de Politique_voyage, et chaque réservation reste reliée à la version au regard de laquelle elle a été contrôlée (controler) : quand l'entreprise change de politique, le contrôle passé reste justifiable. Ce lien ne se déduit pas de l'entreprise du voyageur, puisque l'entreprise a plusieurs versions. Ensuite, la **dérogation** est une entité à part, reliée à une seule réservation (association un à un) et aux règles enfreintes (association plusieurs à plusieurs) : on saura quelles règles sont le plus souvent écartées, et pourquoi. Le modèle n'exprime pas, par ses seules clés, que la politique qui contrôle une réservation appartient à l'entreprise du voyageur, ni qu'une réservation conforme n'a pas de dérogation : ce sont des règles applicatives (valorisé, non exigé). Le modèle ne contient ni les profils complets des voyageurs ni aucune donnée d'émission (annexe 2.1 B).

**Le modèle logique** (0,5 pt pour les règles de passage, 0,5 pt pour les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 et l'autre une cardinalité maximale n (avoir, comporter, appartenir, concerner, controler), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée, puisque la cardinalité est 1,1 ;
3. pour l'association un à un porter (1,1 — 0,1), l'identifiant de la réservation migre comme clé étrangère dans la table de la dérogation, du côté 1,1, avec une contrainte d'unicité : une réservation ne peut porter qu'une dérogation ;
4. une association dont toutes les pattes ont une cardinalité maximale n (s_ecarter) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère.

- Entreprise_cliente (<u>code_client</u>, raison_sociale, siren, code_agence)
- Politique_voyage (<u>num_politique</u>, num_version, date_effet, #code_client)
- Regle (<u>num_regle</u>, prestation_visee, categorie_voyageur, duree_trajet_min, classe_autorisee, ville, plafond_nuit, #num_politique)
- Voyageur (<u>num_voyageur</u>, nom_voyageur, categorie, #code_client)
- Reservation (<u>num_reservation</u>, date_reservation, date_depart, prestation, fournisseur, montant, conformite, #num_voyageur, #num_politique)
- Derogation (<u>num_derogation</u>, motif, approbateur, date_accord, #num_reservation) — #num_reservation unique
- Ecart (<u>#num_derogation, #num_regle</u>)

Le modèle physique (types, index sur les clés étrangères, listes fermées des prestations, des catégories et des motifs, motif obligatoire) se déduirait du modèle logique ; il n'est pas demandé. Le motif de la dérogation, obligatoire dans le modèle, règle aussi les 25 % de motifs non renseignés de l'annexe 2.2 D.

*2.1 b) – L'interopérabilité et trois mesures*

**L'interopérabilité** (0,5 pt) est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle (F07 § 7). Elle se joue à plusieurs niveaux : **technique** (moyen d'échange, interfaces), **syntaxique** (format des données), **sémantique** (même sens et mêmes codes) et **organisationnel** (processus, responsabilités, engagements). Les constats de l'annexe 2.1 A touchent chacun un niveau : les 3 100 codes et les politiques saisies deux fois sont un défaut **sémantique** ; le fichier nocturne est un défaut **technique** (pas d'échange au fil de l'eau, aucun retour vers la plateforme) et **syntaxique** (format propre au mid-office, sans description) ; les fichiers construits à la main pour deux grands clients, et l'absence de règle sur qui fournit quoi, sont un défaut **organisationnel**.

**Trois mesures** (0,5 pt chacune) :

| Mesure | Ce qu'elle change dans le cas | Niveau traité | Condition organisationnelle |
|---|---|---|---|
| **1. Un référentiel commun des entreprises clientes et des politiques voyage** (données de référence, gérées dans un référentiel unique : F07 § 1) | chaque entreprise reçoit un code unique du GIE, contrôlé par son SIREN ; une table de correspondance rattache les 3 100 anciens codes des agences aux 2 400 entreprises ; le groupe agroalimentaire n'a plus qu'un code et une politique, ses filiales étant rattachées au groupe ; la politique est saisie une fois dans le référentiel et lue par l'outil en ligne et par le mid-office, ce qui supprime les 30 écarts sur 200 politiques contrôlées | sémantique | un propriétaire du référentiel (l'offre aux entreprises et données) et un intendant par agence, qui seul crée ou modifie un client ; règle de création (recherche par SIREN avant toute création) ; reprise des anciens codes planifiée |
| **2. Des interfaces de programmation (API) publiées par la plateforme commune** (point d'accès documenté par lequel un système demande ou reçoit des données d'un autre : F07 § 7) | les quatre back-offices propres reçoivent chaque réservation au fil de l'eau, et renvoient leurs annulations et leurs remboursements, au lieu du fichier nocturne ; les outils de notes de frais des 30 grands clients reçoivent chaque réservation dès qu'elle est faite, sans fichier construit à la main ; une même interface sert tous les éditeurs | technique | une équipe de la DSI responsable des interfaces ; des droits d'accès limités aux données de chaque client ; un engagement de disponibilité et un suivi des incidents ; les éditeurs des notes de frais et des back-offices s'y raccordent à leurs frais |
| **3. Des formats ouverts et documentés, et un contrat d'interface** (format dont la spécification est publique, sans dépendance à un éditeur, par exemple JSON ou XML, et liste commune des données échangées) | le format propre au mid-office, non décrit, est remplacé par un format publié, le même pour les back-offices et pour les grands clients ; chaque échange est décrit par un contrat d'interface : qui publie, qui reçoit, quelles données, à quelle fréquence, avec quels contrôles de qualité, qui traite les incidents | syntaxique et organisationnel | le format et la liste des données sont arrêtés par la gouvernance des données (question 2.3) ; tout changement est annoncé et versionné ; les données transmises aux grands clients se limitent à ce dont ils ont besoin pour les notes de frais |

**Ordre de mise en œuvre** : le référentiel d'abord, sans lequel les interfaces transporteraient trois codes pour une même entreprise ; puis le format et le contrat d'interface ; puis les interfaces, en commençant par les quatre back-offices propres, dont les données manquent au reporting. Ces mesures servent le troisième objectif du plan « VÉLARDIS 2030 », des données fiables sur les déplacements.

**Réponses tolérées**
- Agence traitée en entité (Agence, reliée à l'entreprise cliente par une association gérer), ou Fournisseur et Categorie traités en entités, si le candidat le justifie : RG1 et RG5 n'en font que des attributs, mais un référentiel des fournisseurs serait utile.
- Approbateur relié à Voyageur par une association approuver (Derogation 1,1 — Voyageur 0,n), si le candidat suppose, et le dit, que les approbateurs sont des voyageurs enregistrés.
- Politique identifiée par le couple (code de l'entreprise, numéro de version), en identification relative, si elle est expliquée.
- Lien de la réservation à la politique omis, si le candidat montre qu'il retrouve la version par la date d'effet et qu'il en dit la limite (changement rétroactif de politique) ; RG6 demande toutefois de conserver ce lien.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).
- Mesures équivalentes, si elles couvrent le référentiel, les interfaces et les formats, par exemple un référentiel de données maîtres nommé en toutes lettres ; une passerelle d'échange de données entre les outils, si son rôle organisationnel est précisé.

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou clé étrangère placée du mauvais côté (#num_derogation dans Reservation sans justification, #num_reservation dans Voyageur).
- *Versions de politique écrasées* — une seule politique par entreprise, modifiée à chaque changement : le contrôle des réservations passées n'est plus justifiable.
- *Dérogation en simple attribut de la réservation* — on perd les règles enfreintes et l'association plusieurs à plusieurs ; ou cardinalité 1,1 côté réservation, qui impose une dérogation aux réservations conformes.
- *Interopérabilité réduite à la technique* (`ET-36`) — des interfaces sans référentiel commun transportent les trois codes du groupe agroalimentaire.
- *Détail technique des échanges* (`JUR-T07`) — description des messages, des méthodes d'appel ou des modes d'authentification des interfaces : non demandée.
- *Requêtes écrites* (`JUR-T07`) — la question n'en demande aucune.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Interopérabilité : niveaux, API, formats ouverts, contrat d'interface | définitions | F07 § 7 | notion de cours |
| Données de référence et référentiel unique | définition | F07 § 1 et 6.2 | notion de cours |

---

### 2.2 – Les billets non utilisés et la restitution des données (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation » ; `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés » ; `2.2.d` « Outils décisionnels », comparés et choisis sans manipulation. Limites : aucun calcul statistique ; lecture critique des corrélations et des biais ; interprétation reliée au plan « VÉLARDIS 2030 ».

**Annexes mobilisées** : annexe 2.2 (billets non utilisés par mode, par taille de client et selon le délai, motifs, réservations hors politique, limites des chiffres, affirmation du dirigeant de l'agence d'Amiens, restitution actuelle et deux options) ; annexe 2.1 (codes des clients, fichier nocturne, annulations et remboursements qui ne reviennent pas) ; annexe 1.1 (950 000 réservations, 45 grands clients, objectif de données fiables).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement présentée ; collecte et nettoyage, chacun avec une limite (Saint-Brieuc ; remboursements partiels saisis comme des annulations, doublons) | 0,5 |
| a-2 | Structuration et analyse, chacune avec une limite (définition changée en 2025 ; taux pour 100 billets émis, tailles de clients) | 0,5 |
| a-3 | Restitution et décision, avec une limite (ruptures non signalées) ; conclusion | 0,5 |
| b-1 | Deux constats argumentés et chiffrés, avec leur portée | 0,5 |
| b-2 | Troisième constat argumenté et chiffré | 0,5 |
| b-3 | Affirmation appréciée : part des billets réservés tôt, prix, motifs, limites des chiffres, corrélation et causalité ; conclusion et leviers | 0,5 |
| c-1 | Comparaison des deux options selon trois critères appliqués au cas ; recommandation de l'option 2 | 0,5 |
| c-2 | Outil décisionnel recommandé comme démarche (définitions communes, droits par client, compétences) ; représentation visuelle choisie et justifiée (barres groupées en taux) | 0,5 |

**Réponse attendue**

*2.2 a) – La chaîne de traitement des billets non utilisés*

**La chaîne de traitement des données** (0,5 pt avec la collecte et le nettoyage) est la suite des étapes par lesquelles des données brutes deviennent une information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Une donnée perdue ou mal saisie en amont n'est rattrapée par aucune analyse. Pour les billets non utilisés :

| Étape | Ce que fera la chaîne | Limite traitée |
|---|---|---|
| **Collecte** | chargement automatique des réservations (outil en ligne), des contrôles et dérogations (mid-office), des annulations, échanges et remboursements (back-office du GIE et quatre back-offices propres, par les interfaces de la question 2.1) ; contrôle d'exhaustivité par agence et par mois, avec une alerte quand une agence n'envoie rien | l'agence de Saint-Brieuc n'a rien transmis pendant six mois, sans que personne ne le voie : environ 500 billets non utilisés manquent en 2026 |
| **Nettoyage** | règles écrites de classement des opérations : un remboursement partiel reste un billet non utilisé, partiellement remboursé, et non une annulation ; repérage des doublons (deux billets pour un même voyageur et un même trajet) ; rattachement de chaque réservation au code unique de l'entreprise ; journal des corrections | environ 2 000 billets par an sortent des billets non utilisés, et leur part non remboursée n'est comptée nulle part ; les doublons (15 % des cas examinés) et les 3 100 codes faussent le comptage par client |
| **Structuration** | définition du billet non utilisé écrite et datée dans le dictionnaire de données ; série recalculée à définition constante, ou rupture signalée ; chaque billet rattaché au mode, à la taille du client, au délai de réservation, à la conformité et au motif | la définition changée en 2025 ajoute environ 3 000 billets par an : 2024 n'est pas comparable aux années suivantes |
| **Analyse** | taux pour 100 billets émis plutôt que nombres, par mode, par taille de client et par délai ; valeur non remboursée, et pas seulement valeur payée ; comparaisons à périmètre et à définition constants | les tailles de clients n'émettent pas le même nombre de billets (300 000, 165 000, 200 000) ; une hausse en nombre peut ne refléter que l'activité |
| **Restitution et décision** | tableau de bord trimestriel aux agences et aux grands clients, chacun limité à ses données, annoté des ruptures et des corrections ; décisions sur le suivi des remboursements et sur la politique voyage | les chiffres du rapport annuel ont été publiés sans aucune de ces annotations, d'où des conclusions hâtives comme celle de l'annexe 2.2 F |

**Conclusion** (0,5 pt avec la restitution) : les limites de l'annexe 2.2 sont des défauts de collecte, de saisie et de définition, non documentés ; la chaîne les traite une fois pour toutes, par des contrôles, des règles écrites et un dictionnaire, au lieu des extractions trimestrielles en tableur. Elle suppose les interfaces et le référentiel de la question 2.1.

*2.2 b) – Trois constats et l'affirmation du dirigeant de l'agence d'Amiens*

**Trois constats** parmi les suivants (0,5 pt pour deux constats, 0,5 pt pour le troisième : le fait chiffré, son interprétation et sa portée) :
1. **Les billets non utilisés augmentent bien plus vite que l'activité, même corrigés.** Publiés, ils passent de 19 000 à 28 000, soit près de 50 % de plus. À la définition de 2024, 2026 en compte environ 25 000 ; en ajoutant les remboursements partiels (environ 2 000 chaque année) et les billets manquants de Saint-Brieuc (environ 500), la série corrigée passe d'environ 21 000 à environ 27 500, soit une hausse de près d'un tiers, quand les billets émis n'augmentent que d'environ 5 % (630 000 à 665 000). La hausse est donc réelle : près d'un tiers, et non près de la moitié comme le montrent les chiffres publiés, mais six fois plus que celle des billets émis (les deux lectures sont acceptées si le candidat dit laquelle il retient).
2. **L'enjeu est concentré sur l'avion et sur les grands clients.** L'avion représente 5 000 k€ des 6 000 k€ de billets non utilisés en 2026, plus des quatre cinquièmes de la valeur, et sa part remboursée baisse de 40 % à 30 % : environ 3,5 M€ restent non remboursés pour l'avion seul, environ 3,9 M€ en tout. Les grands clients ont la moitié des billets non utilisés (14 000 sur 28 000) pour 30 % des billets émis, soit 7 pour 100 billets émis contre 3 pour les autres, et ne s'en font rembourser que 25 % de la valeur contre 45 %. C'est moins de 1 % du volume d'affaires, mais c'est une perte supportée par les clients que le GIE veut garder, et que personne ne suit (annexe 2.2 B).
3. **Les réservations hors politique progressent, et leur premier motif tient à l'outil.** Leur part passe de 12 % à 16 %, et atteint 25 % chez les grands clients. Le premier motif renseigné est le « tarif conforme introuvable dans l'outil en ligne » (30 %), et non le comportement des voyageurs ; un quart des dérogations n'a aucun motif, ce qui empêche toute analyse : c'est un défaut de qualité que le motif obligatoire du modèle de la question 2.1 corrige.
4. **Les réservations sont de plus en plus tardives.** Le délai moyen passe de 18 à 14 jours ; 55 % des billets non utilisés ont été réservés dans les sept jours précédant le départ, au prix moyen le plus élevé (500 € en avion, contre 250 € plus de trois semaines avant).

**L'affirmation du dirigeant de l'agence d'Amiens** (0,5 pt) n'est pas fondée, et sa solution aggraverait le coût des voyages :
- les billets réservés plus de trois semaines avant le départ ne sont que 15 % des billets non utilisés, pour 20 % des billets émis : ils sont **moins** souvent perdus que la moyenne ; ceux de la dernière semaine sont 55 % des billets non utilisés pour 45 % des billets émis ;
- les motifs examinés ne mettent pas en cause la date de réservation : réunions annulées ou déplacées (40 %), retours non utilisés (25 %), doublons dont l'un est réservé hors de l'outil (15 %) ;
- l'interdiction reporterait les réservations vers des délais où le billet d'avion coûte en moyenne 350 € ou 500 € au lieu de 250 € : l'économie sur les billets perdus serait inférieure au surcoût sur tous les autres ;
- les chiffres mêmes sur lesquels il s'appuie ont trois limites (définition, données manquantes, remboursements partiels), et une impression tirée d'un total annuel n'établit aucune cause (`ET-26`, `JUR-D06`).

Conclusion : les leviers sont ailleurs : suivre chaque billet non utilisé et en demander le remboursement ou l'échange, surtout pour les grands clients ; repérer les doublons grâce au référentiel et aux interfaces ; proposer des tarifs modifiables pour les trajets dont la date est incertaine ; alerter le voyageur avant le départ. Leur effet se mesurera dans la chaîne de a).

*2.2 c) – Les deux options de restitution, l'outil décisionnel et la représentation*

**Comparaison selon trois critères** (0,5 pt avec la recommandation), parmi les suivants :

| Critère | Option 1 : tableaux de bord de l'éditeur | Option 2 : outil décisionnel en libre-service |
|---|---|---|
| **Couverture et fiabilité des données** | les seules réservations de l'outil en ligne (68 %) ; ni les réservations faites hors de l'outil, ni les annulations, remboursements et billets non utilisés constatés après le départ, qui sont dans les back-offices : l'option 1 ne peut pas produire l'analyse de a) | toutes les sources, y compris les back-offices ; condition : les interfaces des quatre back-offices propres et le référentiel commun (question 2.1) |
| **Adaptation aux besoins et définitions** | 20 tableaux prédéfinis, avec les définitions de l'éditeur ; aucune analyse propre aux grands clients | tableaux communs et analyses composées par chaque utilisateur, à partir d'indicateurs définis en commun ; risque de définitions concurrentes si la gouvernance fait défaut |
| **Délai, coût et compétences** | 3 mois ; 60 k€ par an, soit 180 k€ sur trois ans ; aucune compétence nouvelle | 9 mois ; 150 k€ puis 50 k€ par an, soit 300 k€ sur trois ans, plus un analyste de données non chiffré ; en contrepartie, les 15 jours-personne d'extraction par trimestre (60 par an) disparaissent |
| **Maîtrise des données** | données et indicateurs dans l'outil de l'éditeur, sous contrat jusqu'en 2029 : dépendance accrue | données du GIE, hébergées dans son nuage, réutilisables pour les grands clients et pour le programme hôtelier |

**Recommandation** : l'**option 2**, parce qu'elle seule couvre les données des back-offices, sans lesquelles l'analyse des billets non utilisés est impossible, et parce qu'elle laisse les données au GIE. L'option 1 peut être tolérée pour quelques mois en transition, si le candidat en dit les limites.

**L'outil décisionnel recommandé** (0,5 pt avec la représentation) n'est pas qu'un logiciel : c'est une démarche qui collecte, intègre et restitue les données pour la décision (`ET-05`, F08 § 6). Ses conditions de réussite dans le cas : des définitions communes (billet non utilisé, réservation hors politique) écrites dans le dictionnaire ; des droits d'accès qui limitent chaque agence à ses clients et chaque grand client à ses données ; un analyste et une formation des utilisateurs ; une gouvernance des données qui arbitre les indicateurs (question 2.3).

**La représentation visuelle** : un **diagramme en barres groupées**, une série de barres par taille d'entreprise cliente et, dans chaque série, une barre pour l'avion et une pour le train, en **billets non utilisés pour 100 billets émis**, axe commençant à zéro, avec la moyenne en ligne de référence. Les barres comparent bien des catégories (F08 § 5) ; le taux neutralise l'effet de taille, alors qu'en nombres les PME paraîtraient aussi touchées que les grands clients ; un second graphique, ou une info-bulle, peut donner la valeur non remboursée. À éviter : le diagramme en secteurs, qui ne croise pas deux dimensions, les valeurs absolues et les effets en trois dimensions.

**Réponses tolérées**
- Autres étapes de la chaîne, si elles couvrent collecte, nettoyage, structuration, analyse et restitution (chargement nommé ETL, base d'analyse) ; autres limites rattachées à l'étape juste.
- Autres constats chiffrés et argumentés (part remboursée du train stable à 60 % ; valeur moyenne d'un billet d'avion non utilisé d'environ 400 €).
- Lecture de la hausse en nombres publiés (+ 9 000), si le candidat signale au moins une des limites.
- Affirmation jugée partiellement fondée, si le candidat montre qu'une interdiction ne viserait que 15 % des billets non utilisés et en mesure le surcoût.
- Tableau à double entrée coloré selon le taux (carte de chaleur) ; barres empilées à 100 % de la valeur par mode, si le candidat justifie le message retenu.

**Erreurs fréquentes**
- *Chaîne incomplète ou réduite à l'outil* (`JUR-D01`, `ET-05`) — l'outil de restitution présenté sans collecte, nettoyage ni règles ; *BI réduite à un simple outil* (`JUR-D02`).
- *Corrélation prise pour une causalité* (`ET-26`) — accepter ou rejeter l'affirmation sur la seule hausse du total, sans le tableau des délais ni les motifs.
- *Données d'avant comparées sans précaution* (`JUR-D06`) — 2024 comparé à 2026 sans la nouvelle définition.
- *Valeurs absolues au lieu de taux* — conclure que les PME perdent autant de billets que les grands clients.
- *Calcul statistique ou manipulation d'outil* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle, collecte, nettoyage, restitution | définitions et méthode | F08 § 1 | notion de cours |
| Choix d'une représentation, biais, corrélation et causalité | méthode | F08 § 5 | notion de cours |
| Outils décisionnels en principe, critères de choix | définitions | F08 § 6 | notion de cours |

---

### 2.3 – La gouvernance des données des voyages (1,5 point)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques » ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) ». Limites : rôles illustratifs, non normatifs ; valorisation abordée de façon critique. Ni gouvernance du système d'information (dossier 1), ni analyse juridique des données personnelles (bases légales, droits des personnes, obligations des parties).

**Annexes mobilisées** : annexe 2.3 (agence de Vannes, grand client, achats et partenariats, offre aux entreprises, constats de la DSI, déléguée à la protection des données) ; annexe 2.6 (DAMA-DMBOK, RGPD en principe) ; annexe 1.1 (GIE, agences indépendantes, organigramme).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance des données définie (rôles, règles, instance) et ses enjeux appliqués au cas ; DAMA-DMBOK situé comme référentiel ; les données des voyages ne sont la « propriété » ni de l'agence ni du GIE | 0,5 |
| 2 | Trois rôles, chacun confié à un acteur du cas, avec sa mission | 0,5 |
| 3 | Deux règles communes, chacune en réponse à une demande de l'annexe 2.3 | 0,5 |

**Réponse attendue**

**La gouvernance des données** (0,5 pt) est l'ensemble des rôles, des règles et des instances qui fixent qui décide de quoi sur les données (définitions, qualité, accès, usages, partage, conservation) pour qu'elles soient fiables, protégées et utilisées conformément aux engagements de l'organisation ; elle traite les données comme un actif (F07 § 8). Le DAMA-DMBOK, référentiel de bonnes pratiques et non norme (annexe 2.6), place la gouvernance au centre de ses onze domaines ; ici, les domaines prioritaires sont les données de référence, la qualité et la sécurité des accès. Dans un GIE de 38 sociétés indépendantes, l'enjeu est d'abord de **valorisation** (programme hôtelier, comparaisons pour les grands clients) et de **confiance** : les trois demandes de l'annexe 2.3 se contredisent parce qu'aucune règle ne dit à qui servent les données. Les profils sont des données personnelles des voyageurs (annexe 2.6) : ni l'agence de Vannes ni le GIE n'en sont « propriétaires » au sens où ils pourraient en disposer librement (F07 § 8.6).

**Trois rôles** (0,5 pt), parmi les suivants :
1. **Propriétaire des données des entreprises clientes et des réservations** : Mme CARVIGNY, responsable de l'offre aux entreprises et des données ; elle fixe les définitions, la qualité attendue, les droits d'accès et les usages autorisés, et répond des données devant l'administratrice.
2. **Intendants des données** : un référent données dans chaque agence ; il crée et tient les fiches de ses clients dans le référentiel, veille à la saisie des motifs de dérogation et corrige les anomalies signalées par la chaîne de traitement.
3. **Comité des données des voyages** : instance qui réunit l'offre aux entreprises et données, la DSI, les achats et partenariats, des dirigeants d'agences désignés par le conseil des membres et, pour avis, la déléguée à la protection des données ; il arrête les règles d'usage et de partage, arbitre les demandes (programme hôtelier, comparaisons sectorielles) et suit la qualité.
4. **Dépositaire technique** : la DSI, qui exploite les outils, applique les droits d'accès et les règles de conservation et de restitution, sans décider des usages.
5. **Conseil et contrôle de la conformité** : Mme FAUCHERAND, déléguée à la protection des données, qui conseille sur les finalités et la minimisation et contrôle leur respect.

**Deux règles communes** (0,5 pt), parmi les suivantes :
1. **Des usages limités à des finalités écrites, et le partage sous forme agrégée** (réponse au grand client, à Mme VARENGUEL et à Mme CARVIGNY) : les données d'une entreprise cliente servent d'abord à la servir (réservation, contrôle, restitution) ; tout autre usage figure sur une liste de finalités approuvée par le comité et communiquée aux clients. La négociation du programme hôtelier et les comparaisons sectorielles se font sur des données agrégées de toutes les agences, sans identifier ni l'entreprise ni le voyageur ; un client peut demander que ses données en soient exclues. Toutes les agences transmettent les nuitées par la chaîne commune, ce qui met fin aux 34 envois dans des formats différents.
2. **Une règle de sortie d'une agence** (réponse à l'agence de Vannes) : à son départ, l'agence reçoit, dans un format ouvert, les données des entreprises clientes qui la suivent, avec l'accord de chacune d'elles ; elle ne reçoit pas des profils « à elle » ; les données qui ne servent plus sont supprimées selon les durées fixées, et celles déjà agrégées dans les analyses communes y restent sous cette forme.
3. **Une règle de qualité et de responsabilité** : toute entreprise cliente est créée dans le référentiel commun par l'intendant de son agence, après recherche par SIREN ; la qualité de chaque domaine est mesurée et présentée chaque trimestre au comité.

**Réponses tolérées**
- Un responsable des données du GIE (Chief Data Officer) à la place du propriétaire, si son rôle est distingué de celui de la DSI (ne pas le confondre avec un directeur du numérique).
- Propriété confiée à l'entreprise cliente pour ses données, et le GIE en dépositaire, si les rôles sont précisés et attribués.
- Règles portant sur la sécurité des accès ou la conservation, si elles répondent à une demande de l'annexe.
- Restitution à l'agence sortante des données de ses clients, si le candidat suppose, et le dit, que le GIE traite ces données pour le compte de l'agence (annexe 2.6, prestataire agissant sur instructions), sans analyse juridique.

**Erreurs fréquentes**
- *« Les données sont la propriété de l'agence » ou « du GIE »* (F07 § 10) — l'agence de Vannes ne peut pas emporter des profils comme un stock.
- *Gouvernance des données confondue avec celle du SI*, ou réduite à la DSI — les rôles sont d'abord métier ; la DSI est au cœur de la gouvernance des données, sans en être le seul acteur (`JUR-G10`).
- *Analyse juridique du RGPD* (`JUR-T07`) — bases légales, droits des personnes et obligations des parties ne sont pas demandés ; *déléguée à la protection des données présentée comme responsable des données* (`ET-29`).
- *Rôles listés sans acteur du cas* (`JUR-T01`) — « nommer un data owner » sans dire qui.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre des domaines de la gestion des données | `dama_dmbok2` ; F07 § 8.2 | en vigueur |
| Règlement (UE) 2016/679 (RGPD) | finalités déterminées, minimisation, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| Rôles de la gouvernance des données ; valeur des données | définitions | F07 § 8.1 et 8.6 | notion de cours |

---

### 2.4 – Le registre partagé des commissions hôtelières (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations » ; `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) », registre partagé et synchronisé, consensus, horodatage, permissionné, distinction avec une base de données distribuée ; `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO ». Limites : aucun développement de registre ni de contrat automatisé ; MiCA en principe, sans analyse juridique ; aucun traitement comptable ou fiscal des jetons.

**Annexes mobilisées** : annexe 2.4 (problème des commissions, proposition de TÉLIOVA, coûts, avis, alternative centralisée) ; annexe 2.6 (MiCA, ISO 22739:2024, RGPD) ; annexe 2.3 (grand client opposé à l'usage de ses nuitées) ; annexe 1.1 (2 100 hôtels, base du programme hôtelier, part des commissions dans le budget du GIE).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Registre partagé défini (copies synchronisées, inscriptions signées et horodatées, blocs chaînés, consensus, permissionné) et distingué d'une base centralisée ; appliqué à la proposition | 0,5 |
| a-2 | Grille d'opportunité appliquée : acteurs qui écrivent, confiance et tiers de confiance, inaltérabilité et oracle, données partageables, volume, coût et adoption | 0,5 |
| a-3 | Comparaison avec l'alternative centralisée (causes traitées, coûts sur trois ans, délai, adoption) ; conclusion argumentée | 0,5 |
| b | Ce que MiCA encadre : émission des jetons par un émetteur agréé ; conservation et échange par un prestataire agréé selon MiCA depuis le 02/07/2026 ; conséquence pratique pour le GIE | 0,5 |

**Réponse attendue**

*2.4 a) – L'opportunité de la proposition de TÉLIOVA*

**Un registre partagé fondé sur une chaîne de blocs** (0,5 pt) est un registre distribué dont chaque participant autorisé (nœud) détient une copie ; les inscriptions, signées par leur auteur et horodatées, sont regroupées en blocs chaînés par leurs empreintes et ajoutées selon une règle de consensus, si bien qu'une inscription passée ne peut plus être modifiée sans que cela se voie. Il permet à des acteurs qui ne se font pas confiance de partager une même information sans dépendre d'un tiers (F11 § 1 ; vocabulaire de l'ISO 22739:2024). Il se distingue d'une base de données centralisée, ou distribuée, tenue sous l'autorité d'un administrateur qui peut la modifier (`ET-08`). La proposition de TÉLIOVA est une chaîne **privée et permissionnée**, dont les nœuds seraient le GIE, TÉLIOVA et quelques groupes hôteliers ; les 1 800 hôtels indépendants et les agences n'y accéderaient que par le portail de TÉLIOVA.

**La grille d'opportunité** (0,5 pt), appliquée au cas (F11 § 2.2) :

| Question de la grille | Réponse dans le cas | Verdict |
|---|---|---|
| Plusieurs acteurs écrivent-ils dans le registre ? | oui : l'outil en ligne inscrit les réservations, les hôtels les arrivées et les départs | favorable |
| Se méfient-ils les uns des autres, sans tiers de confiance accepté ? | en partie : hôtels et GIE se contestent les séjours (1,2 M€), mais la méfiance porte sur les faits déclarés, pas sur la tenue du registre ; le GIE, partie aux contrats, est déjà l'intermédiaire accepté qui facture et encaisse, et un journal horodaté consultable par l'hôtel (annexe 2.4 D) suffit à rendre ses écritures vérifiables ; en pratique, les nœuds seraient surtout le GIE et TÉLIOVA, et tous les autres passeraient par le portail de TÉLIOVA : c'est une plateforme centrale, sous un autre nom | peu favorable |
| Faut-il une inscription inaltérable et horodatée ? | utile pour prouver ce qui a été déclaré et quand ; mais le registre garantit l'inscription, pas la vérité de la donnée : c'est l'hôtel, celui qui paie la commission, qui inscrit le départ ou la non-présentation (40 % des contestations), et un séjour réservé hors de l'outil (20 %) n'y figure jamais ; « il n'y aura plus de contestation » est faux | peu favorable |
| Les données peuvent-elles être partagées ? | le registre copierait chez chaque nœud le nom du voyageur, son entreprise, l'hôtel, les dates et le prix : les groupes hôteliers verraient les séjours chez leurs concurrents, le grand client de l'annexe 2.3 s'y oppose, et des données personnelles inscrites pour toujours se concilient mal avec la minimisation (annexe 2.6) ; il faudrait n'y inscrire que des empreintes | défavorable |
| Le volume et le délai sont-ils compatibles ? | environ 150 000 séjours par an : sans difficulté, et un consensus sans minage limite la consommation d'énergie ; mais ce volume ne demande aucune technologie distribuée | neutre |
| Le coût et l'adoption sont-ils justifiés ? | 400 + 3 × (120 + 40) = 880 k€ sur trois ans, plus 2 000 € de connecteur par hôtel ; le portefeuille de jetons à alimenter d'avance rebute les indépendants (Saint-Malo), les groupes refusent de changer leur règlement mensuel, les agences veulent des euros ; dépendance envers trois partenaires, dont une jeune entreprise créée en 2024 | défavorable |

**Comparaison avec l'alternative centralisée et conclusion** (0,5 pt) : le module de rapprochement de l'éditeur du back-office traite les causes réelles des contestations : un format commun de dépôt des séjours, un rapprochement automatique, le suivi de chaque contestation et un journal horodaté consultable par l'hôtel et l'agence, qui apporte la traçabilité recherchée ; le prélèvement autorisé par l'hôtel raccourcit le délai d'encaissement de 120 jours sans jetons. Il coûte 150 + 3 × 40 = 270 k€ sur trois ans, soit 610 k€ de moins, il est en service en six mois et prolonge un outil que le GIE utilise déjà. Les deux solutions visent le même gain : une partie des 1,2 M€ contestés ou impayés (15 % des 8 M€ facturés) et une grande partie du travail des quatre personnes du rapprochement.

**Conclusion** : la proposition de TÉLIOVA n'est pas opportune aujourd'hui ; la méfiance porte sur la vérité des séjours déclarés, que le registre ne garantit pas (oracle), et les données ne peuvent pas être partagées entre hôtels concurrents, et le règlement en jetons répond à un problème de moyen de paiement que le GIE n'a pas : son problème est la preuve du séjour et le délai. Il est recommandé de retenir l'alternative centralisée, complétée de l'interface proposée par les groupes hôteliers et d'une incitation à réserver dans l'outil, pour réduire les séjours réservés directement auprès des hôtels. Le registre pourrait être réexaminé si le programme était partagé avec d'autres réseaux, sans tiers de confiance commun.

*2.4 b) – Ce que MiCA encadre dans le règlement en jetons*

**MiCA** (0,5 pt), règlement (UE) 2023/1114, applicable depuis le 30/12/2024 et, pour les jetons de monnaie électronique, depuis le 30/06/2024 (annexe 2.6), encadre dans la proposition :
- **l'émission des jetons de monnaie électronique** adossés à l'euro : ce sont des jetons stables qui se réfèrent à une seule monnaie officielle, et leur émetteur doit être agréé comme établissement de crédit ou établissement de monnaie électronique ; le GIE devrait vérifier l'agrément de l'émetteur partenaire de TÉLIOVA ;
- **les services du prestataire** qui conserverait les jetons pour le compte du GIE et des agences et les échangerait contre des euros : ce sont des services sur crypto-actifs, réservés à un prestataire agréé ; depuis le 02/07/2026, seuls les prestataires agréés selon MiCA peuvent exercer, et un ancien enregistrement sous le régime français ne suffit plus ;
- en conséquence, TÉLIOVA, que l'annexe ne présente ni comme émetteur ni comme prestataire agréé, ne pourrait ni émettre, ni conserver, ni échanger elle-même les jetons.

Le règlement ne dit rien de l'opportunité du registre, de sa gouvernance, du contrat automatisé ni des contestations avec les hôtels. Les questions comptables et fiscales des jetons relèvent d'autres règles et ne sont pas demandées.

**Réponses tolérées**
- Critère de la confiance jugé favorable (hôtels et GIE se contestent les séjours), si le candidat montre que le registre ne vérifie pas le départ déclaré par l'hôtel.
- Projet pilote sur 30 hôtels volontaires (groupes hôteliers) recommandé, s'il est assorti de conditions : empreintes seulement dans le registre, règlement en euros, critères d'arrêt.
- Autres questions de grille équivalentes (gouvernance du consortium, intégration au back-office, réversibilité) ; coût sur trois ans omis, si l'écart de coûts est décrit.
- Prestataire nommé par son sigle (PSCA), si l'agrément selon MiCA est précisé.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (`ET-08`) ; *« infalsifiable » sans nuance, oubli de l'oracle* (F11 § 2.3) — le registre garantit l'inscription, pas la vérité du départ déclaré par l'hôtel.
- *Projet jugé sans grille ni alternative* (F11 § 6) — technologie présentée comme immédiatement opérationnelle, sans coût, adoption ni gouvernance.
- *Champ de MiCA étendu à des questions qu'il ne traite pas* (`ET-35`) ; *régime français antérieur présenté comme encore valable après le 01/07/2026* (F11 § 6).
- *Développement ou contrat automatisé décrit en détail* (`JUR-T07`) — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2023/1114 (MiCA) | jetons de monnaie électronique, émetteur agréé, prestataires de services sur crypto-actifs agréés, fin de la période transitoire le 01/07/2026 | `mica` ; F11 § 3 | applicable depuis le 30/12/2024 (jetons stables depuis le 30/06/2024) |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués | `iso_22739_2024` ; F11 § 3.4 | 2e édition, en vigueur |
| Règlement (UE) 2016/679 (RGPD) | minimisation, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| Principes, grille d'opportunité, limites des registres distribués | définitions et méthode | F11 § 1 et 2 | notion de cours |

---

### 2.5 – L'intelligence artificielle de détection des comportements anormaux (1 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (détection de fraude, analyse comportementale ; limites : faux positifs, biais, explicabilité). Limites : aucun développement d'algorithme ; la politique de sécurité de la plateforme n'est pas à traiter.

**Annexes mobilisées** : annexe 2.5 (fraudes de 2026, module proposé, essai) ; annexe 2.6 (RGPD en principe) ; annexe 1.1 (180 000 voyageurs, centre d'assistance joignable jour et nuit, part des réservations en ligne).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Module situé dans l'apprentissage automatique (score de risque, détection d'anomalies), distingué de l'IA générative ; deux apports appliqués à l'annexe 2.5 | 0,5 |
| 2 | Deux limites appliquées à l'annexe 2.5 (faux positifs et charge, explicabilité et dépendance, données personnelles, fraudes manquées), avec une conséquence | 0,5 |

**Réponse attendue**

**La famille de l'IA** (0,5 pt avec les apports) : le module relève de l'**apprentissage automatique** : il apprend à partir de l'historique le comportement habituel de chaque voyageur et repère ce qui s'en écarte (détection d'anomalies), pour produire un **score de risque** ; il ne produit aucun contenu, à la différence de l'IA générative (F13 § 1 ; `ET-09`).

**Deux apports**, parmi les suivants :
1. **Détecter ce que les règles fixes ne voient pas, avant le départ.** Les règles actuelles n'ont repéré aucun des 120 comptes utilisés en 2026 ; pendant l'essai, le module a signalé 40 des 45 fraudes, bloquées avant l'émission du billet, alors que sept fraudes sur dix étaient découvertes après le départ, 25 jours plus tard en moyenne. Pour 80 k€ par an, il aurait évité l'essentiel (40 fraudes sur 45 à l'essai) des quelque 300 k€ de fraudes facturées aux clients en 2026.
2. **S'adapter à chaque voyageur et aux nouvelles fraudes.** Il compare chaque réservation au comportement propre du voyageur et à celui de l'ensemble des voyageurs des clients de l'éditeur, et repère des combinaisons (appareil nouveau, passager inconnu, délai inhabituel) qu'aucune règle écrite ne décrit ; il sert l'objectif du plan de protéger les données des 180 000 voyageurs et la confiance des clients.

**Deux limites** (0,5 pt), parmi les suivantes :
1. **Beaucoup de faux positifs, et leur coût.** 260 des 300 alertes de l'essai, près de neuf sur dix, visaient des voyageurs de bonne foi ; à raison de 10 minutes par alerte, l'essai a demandé 50 heures au centre d'assistance, et, rapporté aux quelque 650 000 réservations en ligne de l'année, ce serait de l'ordre de 5 000 alertes et 800 heures, de jour comme de nuit ; trente voyageurs ont attendu leur billet plusieurs heures et deux grands clients se sont plaints. Le seuil arbitre entre fraudes manquées et voyageurs bloqués : il doit être fixé par le GIE, pas par l'éditeur.
2. **Un score sans explication.** Le module ne dit pas pourquoi il alerte : le centre d'assistance ne peut ni l'expliquer au voyageur ni corriger une erreur répétée, et le GIE dépend de l'éditeur pour le réglage ; il risque aussi de pénaliser certains profils (voyageurs souvent à l'étranger ou qui se connectent la nuit).
3. **Des données personnelles et une analyse des comportements.** Le module exploite les heures, lieux et appareils de connexion des voyageurs, et le comportement des voyageurs d'autres clients de l'éditeur : il faut en limiter les données à la finalité de détection de la fraude et encadrer leur traitement par l'éditeur dans le contrat (annexe 2.6, en principe).
4. **Il n'est pas infaillible et ne traite pas la cause.** Cinq fraudes ont échappé au module ; les comptes ont été pris par des mots de passe réutilisés ou des faux courriels : la détection complète la protection des comptes, qui relève de la politique de sécurité, sans la remplacer.

**Réponses tolérées**
- Module présenté comme mêlant détection d'anomalies et apprentissage sur des fraudes connues (supervisé), si la distinction avec l'IA générative est faite.
- Apport tiré de l'allègement des contestations de factures par les entreprises clientes.
- Limite tirée de la dépendance envers l'éditeur, sous contrat jusqu'en 2029.

**Erreurs fréquentes**
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`).
- *Opportunités sans limites, ou l'inverse* (`ET-19`) — un module « qui règle la fraude », ou rejeté pour ses seuls faux positifs.
- *Politique de sécurité développée* (`JUR-T07`) — authentification, mots de passe ou mesures techniques des comptes ne sont pas demandés ici.
- *Réponse générale, sans les chiffres de l'essai* (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie de l'IA, apprentissage automatique et IA générative | définitions | F13 § 1 | notion de cours |
| Détection de la fraude, faux positifs, biais, explicabilité | usages et risques | F13 § 2 et 3 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | finalités déterminées, minimisation, prestataire agissant sur instructions, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
