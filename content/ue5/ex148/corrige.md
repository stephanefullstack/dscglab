# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 148 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, SAM ; § 2, chaîne de valeur et SI ; § 4, relations DSI / DG / métiers ; § 7, gabarit ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel, modèle ; § 2, gouvernance et management ; § 5, ITIL et catalogue de services ; § 6, comitologie), F03 architecture (§ 1, couches ; § 2, cartographies ; § 3, intégration point à point ; § 7, pièges), F04 ESN et contrats (§ 1, typologie ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 6, risques et shadow IT ; § 7, pièges), F05 projets et changement (§ 1, acteurs ; § 5, risques projet ; § 6, qualité, recette, maintenance ; § 7, leviers), F06 connaissances (§ 2.3, appropriation ; § 6, pièges), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La chaîne de valeur du Muséum et l'alignement du système d'information | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) | 3,5 |
| 1.2 Le service du numérique, la direction et les directions métiers | `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 3 |
| 1.3 La cartographie du parcours d'une pièce de collection | `1.3.b` Cartographie applicative et fonctionnelle des SI | 2,5 |
| 1.4 Le projet de contrat de l'intégrateur multimédia | `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques | 1,5 |
| 1.5 Le pilotage du projet de la galerie « Vivant en mouvement » | `1.5.a` Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable ; `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) | 2 |
| 1.6 L'appropriation des outils par les médiateurs et les agents d'accueil | `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 1,5 |
| **Dossier 1 – Aligner, organiser et outiller le système d'information de l'établissement** |  | **14** |

Répartition indicative : connaissances (SAM et chaîne de valeur, enjeux relationnels, cartographies, principes d'une relation sécurisée avec une ESN, étapes du pilotage d'un projet, leviers d'appropriation) environ 4 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, 1.4 a-1, 1.5 a-1, 1.6 a-1, et la part de définition de 1.1 a-4) ; analyse des annexes et recommandations environ 10 points, soit plus de 70 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des collectivités ni de l'établissement public n'est attendu : le statut, les membres, le conseil d'administration et sa présidente sont des faits donnés par l'énoncé. Aucun calcul de rentabilité, aucun chiffrage de projet, aucune analyse stratégique générale, aucune règle de l'achat public ni procédure de choix d'un prestataire, aucune règle du code du patrimoine, aucun droit des contrats ou des droits sur les logiciels au-delà du principe, aucun droit du travail, aucune gestion des compétences et aucun choix de produit ne sont demandés.

---

### 1.1 – La chaîne de valeur du Muséum et l'alignement du système d'information (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ». Limite : « ne pas confondre alignement stratégique et simple adéquation technique ».

**Annexes mobilisées** : annexes 1.2 (extrait du projet d'établissement, inventaire des outils par activité, témoignages), 1.1 (missions, sites, système d'information, « Nature en partage 2033 ») et 1.8 (SAM, chaîne de valeur).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (mise en cohérence permanente et réciproque, pas une adéquation technique) ; SAM : deux axes, quatre domaines, perspectives d'alignement ; apport de la chaîne de valeur (activités principales et de soutien, le SI automatise, informe, transforme et relie les maillons) (1 pt si le SAM et la chaîne de valeur sont présentés ; 0,5 si l'un des deux manque ou si le SAM est incomplet) | 1 |
| a-2 | Chaîne de valeur du Muséum adaptée à un service public (activités principales tournées vers la mission : collections, savoirs, publics ; activités de soutien), avec les applications et outils de l'annexe 1.2 placés dans les maillons (1 pt si au moins quatre activités principales et trois activités de soutien sont outillées d'après l'annexe ; 0,5 si la chaîne est celle d'une entreprise marchande non adaptée ou si les outils ne sont pas placés) | 1 |
| a-3 | Trois manques, chacun appuyé sur l'annexe 1.2 et rattaché à un objectif de « Nature en partage 2033 » (portail et publication des collections, prêts, contenus de médiation, relation avec les mécènes, offre pour les publics éloignés, liens entre les maillons) | 0,5 |
| a-4 | Perspective dominante aujourd'hui (une exécution de la stratégie réduite à sa dernière étape, direction par direction, sans stratégie des technologies de l'information) et perspective requise (transformation technologique), chacune justifiée par les annexes (0,5 par perspective justifiée) | 1 |

**Réponse attendue**

*L'alignement stratégique, le SAM et la chaîne de valeur* (1 pt)

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation ; il est **dynamique** (il se refait quand la stratégie change), **réciproque** (le numérique peut aussi ouvrir des choix nouveaux) et **organisationnel** autant que technique : il ne se réduit ni à une liste d'outils ni à une adéquation technique (annexe 1.8 ; F01 § 1).

Le **modèle SAM** de Henderson et Venkatraman (1993) le décrit par :
- **deux axes** : l'**ajustement stratégique**, entre les choix tournés vers l'extérieur (positionnement, offre) et l'organisation interne qui les met en œuvre ; l'**intégration fonctionnelle**, entre le domaine métier et le domaine des technologies de l'information ;
- **quatre domaines** : stratégie de l'organisation ; stratégie des technologies de l'information (champ des technologies, compétences, gouvernance du SI) ; organisation et processus ; infrastructure et processus du SI ;
- des **perspectives d'alignement**, chemins qui partent d'un domaine « moteur » : **exécution de la stratégie** (stratégie de l'organisation → organisation → infrastructure du SI : le SI suit), **transformation technologique** (stratégie de l'organisation → stratégie des TI → infrastructure du SI), **potentiel concurrentiel** (stratégie des TI → stratégie de l'organisation → organisation : la technologie ouvre une offre nouvelle), **niveau de service** (stratégie des TI → infrastructure du SI → organisation : la DSI fournit des services).

La **chaîne de valeur** (Porter, 1985) découpe l'activité en **activités principales**, qui produisent ce que reçoivent les bénéficiaires, et **activités de soutien** ; elle sert à examiner, maillon par maillon, ce que le SI **automatise**, ce qu'il **informe** et ce qu'il **transforme**, et surtout s'il **relie** les maillons entre eux. Elle rend l'alignement concret : elle montre où le SI sert la mission, où il manque et où il cloisonne (F01 § 2).

*La chaîne de valeur du Muséum* (1 pt)

Pour un établissement public culturel et scientifique, la « marge » de Porter devient le **service rendu à la mission** : collections conservées et documentées, savoirs produits et partagés, publics accueillis et élargis.

| Maillon | Contenu | Applications et outils actuels (annexe 1.2) | Ce que fait le SI aujourd'hui |
|---|---|---|---|
| **Activités principales** | | | |
| 1. Constituer et conserver les collections | entrées (dons, achats, collectes), inventaire, localisation, conservation en réserve | tableur des entrées, dossiers papier ; logiciel de gestion des collections (2012) ; tableur de localisation ; gestion technique des bâtiments | automatise partiellement l'inventaire (35 % des spécimens) ; ressaisies entre tableur et logiciel |
| 2. Étudier, numériser et partager les savoirs | recherche, numérisation, prêts, sciences participatives | base d'images (université) ; modèles 3D sur un disque ; tableur des prêts, courriels, conventions papier ; application de sciences participatives (université) | informe chaque équipe séparément ; les images et les prêts ne sont pas reliés à l'inventaire |
| 3. Exposer et transmettre | galeries, planétarium, médiation | bornes interactives (2022) ; logiciel de pilotage du planétarium ; fiches personnelles, base partagée des contenus de médiation (2027) | automatise les séances du planétarium ; médiation peu outillée |
| 4. Accueillir les publics | billetterie, réservation des groupes, pass annuel, boutique | billetterie et réservation en SaaS (2023) ; caisse de la boutique | automatise la vente ; choisie par la direction des publics seule |
| 5. Diffuser et faire connaître | site, communication, publication des collections | site internet (agence, 2024) ; aucun outil de publication des collections | informe le public ; aucune collection publiée |
| **Activités de soutien** | | | |
| Direction et pilotage | projet d'établissement, comité de direction | aucun outil commun ; le numérique absent du projet | — |
| Administration, finances, ressources humaines | finances, achats, paie | progiciels de la métropole | automatise, hors de la maîtrise de l'établissement |
| Bâtiments et sécurité | climat des réserves, locaux | gestion technique des bâtiments | automatise la régulation |
| Ressources et partenariats | mécénat (0,8 M€), programmes de recherche (0,9 M€) | tableur de la chargée du mécénat, courriels | peu outillé |
| Infrastructure numérique | réseau, postes, messagerie, bureautique | gérés par le service du numérique | automatise, socle commun |

Lecture : chaque maillon a ses outils, choisis par sa direction ; le SI **automatise** quelques tâches mais ne **relie** pas les maillons (l'image n'est pas reliée à la fiche, le prêt n'est pas relié à l'inventaire) et ne **transforme** encore aucune activité.

*Trois manques rattachés à « Nature en partage 2033 »* (0,5 pt)

| Manque | Faits (annexe 1.2) | Objectif concerné |
|---|---|---|
| **1. Aucun maillon « publier les collections »** | aucun outil de publication ; le logiciel de 2012 n'a jamais été examiné pour alimenter un portail ; images à l'université sans lien avec l'inventaire (témoignage de M. DERSANVAL) | objectif 1 : portail des collections en 2031, chaque spécimen inventorié avec ses images |
| **2. Des prêts et des échanges hors du système d'information** | tableur des prêts, courriels, conventions papier ; « suivi peu outillé » | objectif 3 : prêts plus nombreux, programmes communs avec les réseaux de muséums |
| **3. Des contenus de médiation dispersés** | fiches personnelles ; base partagée de 2027 peu alimentée ; aucun outil pour les publics éloignés | objectif 2 : galerie riche en dispositifs interactifs, offre pour les publics éloignés, 450 000 entrées |
| Autres manques admis : **relation avec les mécènes** (tableur personnel, aucun historique partagé, alors que le mécénat finance l'établissement) ; **aucune offre numérique pour les publics éloignés** ; **aucun volet SI dans le projet d'établissement** ; **numérique sobre** affiché sans qu'aucun acteur en soit chargé (objectif 4) | | |

*La perspective dominante aujourd'hui et celle que requiert le projet* (1 pt)

- **Aujourd'hui : une exécution de la stratégie réduite à sa dernière étape.** Le SI suit l'organisation : chaque direction (domaine organisation et processus) choisit ses outils pour ses besoins immédiats (base d'images, billetterie, site), et l'infrastructure suit. Mais aucune stratégie de l'établissement ne pilote ces choix (ils précèdent « Nature en partage 2033 » ou l'ignorent), et le domaine **stratégie des technologies de l'information est vide** : le projet ne comporte aucun volet SI, le service du numérique n'y a pas été associé. C'est ce que dit la directrice : « le numérique suit chaque direction, il ne porte aucun projet de l'établissement ». L'alignement est **local et fonctionnel**, direction par direction, pas stratégique.
- **Ce que requiert le projet : la transformation technologique.** « Nature en partage 2033 » fixe des objectifs qui ne peuvent être atteints qu'en passant par une **stratégie des technologies de l'information** : quelles données des collections publier et comment relier inventaire, images et modèles 3D pour le portail ; quels dispositifs et quels engagements pour la galerie ; comment partager les données avec l'université et les réseaux de muséums ; quel numérique sobre. Cette stratégie se traduit ensuite dans l'infrastructure et les processus du SI (référentiel des collections, liaisons, hébergement). Le projet d'établissement est le moteur ; le SI devient un levier de la mission, et non plus le reflet des choix de chaque direction.

**Réponses tolérées**
- Perspective requise **potentiel concurrentiel** (ici, un « potentiel de service public ») : le numérique ouvre des services nouveaux qui transforment la mission (collections en ligne, modèles 3D, sciences participatives, galerie interactive) ; acceptée si la réponse montre que la stratégie des TI doit alors être construite avant l'organisation. Une combinaison des deux perspectives, justifiée, est valorisée.
- Perspective dominante qualifiée de **niveau de service dégradé** (un service du numérique qui fournit, sans stratégie, l'exploitation et le dépannage), si la réponse relève l'absence de stratégie des TI.
- Autre découpage de la chaîne (par exemple « collecter, conserver, étudier, exposer, transmettre » en activités principales ; mécénat ou communication en activités principales), si la logique de service public est explicite et les outils placés.
- Mention de l'IT Balanced Scorecard comme autre grille d'alignement, en appui.

**Erreurs fréquentes**
- *Alignement réduit à une liste d'outils ou à un choix technique* (« remplacer le logiciel de 2012 ») (`JUR-G02` ; ET-06 ; F01 § 8).
- *SAM récité sans application au cas*, perspectives nommées sans être justifiées par les annexes (`JUR-G03` ; `JUR-T01`).
- *Chaîne de valeur d'une entreprise marchande recopiée* (logistique, production, vente) sans adaptation à la mission (`JUR-T01`).
- *SAM attribué à Porter ou daté de 1999* (F01 § 8).
- *Calcul de rentabilité, chiffrage du portail ou analyse stratégique générale du secteur des musées* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle SAM (Henderson et Venkatraman, 1993) | deux axes, quatre domaines, perspectives d'alignement | `henderson_venkatraman_1993` ; F01 § 1 | publié [V pour la référence, S pour le contenu] |
| Chaîne de valeur (Porter, 1985) | activités principales et de soutien ; le SI automatise, informe, transforme | `porter_chaine_valeur_1985` ; F01 § 2 | publié [S] |
| Pièges de l'alignement | standardisation logicielle, absence de modèle | F01 § 8 ; ET-06 | notion de cours |

---

### 1.2 – Le service du numérique, la direction et les directions métiers (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers » ; le périmètre y rattache les instances de gouvernance, les rôles, les arbitrages et les conflits de priorités.

**Annexes mobilisées** : annexes 1.3 (entretiens, faits), 1.2 (témoignages de la directrice et du responsable du numérique), 1.1 (outils choisis hors du service du numérique) et 1.8 (relations entre la DSI, la direction et les métiers, COBIT 2019, ITIL, RGPD).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Enjeux relationnels présentés : posture de fournisseur ou de partenaire, rôle de la direction (évaluer, orienter, surveiller), confiance et contournement (SI réalisés hors de la DSI), appliqués à un établissement public | 0,5 |
| a-2 | Posture actuelle caractérisée à partir de l'annexe 1.3 : fournisseur réactif réduit à l'exploitation et au dépannage, contourné, absent des décisions | 0,5 |
| a-3 | Deux tensions analysées, chacune avec ses acteurs, les faits, la cause et la conséquence (0,5 par tension) | 1 |
| a-4 | Quatre dispositifs relationnels, chacun avec son contenu et ses acteurs, et rôle de la directrice (1 pt si quatre dispositifs et le rôle de la directrice sont présents ; 0,5 pour deux ou trois dispositifs ou si le rôle de la directrice manque) | 1 |

**Réponse attendue**

*Les enjeux des relations entre la DSI, la direction et les directions métiers* (0,5 pt)

La relation entre la DSI, la direction générale et les directions métiers conditionne l'alignement : une DSI peut se comporter en **fournisseur**, qui répond aux demandes et exploite les outils, ou en **partenaire**, qui construit les solutions avec les métiers et éclaire les choix de la direction (F01 § 4). La **direction** évalue, oriente et surveille le SI au service de la stratégie (COBIT 2019, en appui ; F02 § 2) : elle fixe les priorités et la règle du jeu. Les **directions métiers** expriment les besoins et portent les usages. Les enjeux sont la **confiance** (la DSI est-elle jugée utile ou lente ?), la **place de la DSI dans les décisions**, la **cohérence** du SI et la **maîtrise des risques** : quand la relation se dégrade, les métiers contournent la DSI et souscrivent eux-mêmes des outils (SI réalisés hors de la DSI, ou « shadow IT »), ce qui disperse les données et les contrats (F04 § 6). Dans un établissement public de taille moyenne, avec un service de 7 personnes, l'enjeu n'est pas de tout centraliser mais d'organiser la demande et la décision.

*La posture actuelle du service du numérique* (0,5 pt)

Le service du numérique est un **fournisseur réactif réduit à l'exploitation et au dépannage** : il fait « tourner ce que les autres ont choisi » (annexe 1.2), il est « le dépannage » pour les directions, il reçoit des demandes non enregistrées et toutes urgentes (annexe 1.3). Il est **contourné** : quatre outils ont été choisis sans lui (base d'images, application de sciences participatives, billetterie, site). Il est **absent des décisions** : ni comité du numérique, ni présence au comité de direction, ni participation au projet d'établissement. Il n'a ni catalogue de ses services ni interlocuteur désigné dans les directions. C'est l'inverse d'une posture de partenaire.

*Deux tensions* (1 pt)

| Tension | Acteurs | Faits (annexe 1.3) | Cause | Conséquence |
|---|---|---|---|---|
| **1. Des outils choisis sans le service du numérique, qu'il doit ensuite dépanner** | M. TRESSALDE (collections et recherche), Mme BRISSAUDEL (publics), la directrice de la communication et du mécénat / M. DERSANVAL | base d'images hébergée à l'université « pour aller plus vite » ; billetterie choisie en deux mois « sans le service du numérique : il aurait tout ralenti » ; site sans rien sur l'hébergement, chaque modification facturée ; « nous découvrons les outils le jour où ils tombent en panne » ; le service ne connaît ni le contrat ni le paramétrage de la billetterie | le service est perçu comme lent ; aucune règle n'exige son avis avant de souscrire ou de faire héberger un outil ; aucune instance où en parler | dépannage sans moyens, contrats sans clauses maîtrisées, dépendance à l'université, à l'agence et à l'éditeur, données des collections et des visiteurs dispersées hors de l'établissement (RGPD, en principe, pour les visiteurs et les enseignants) ; le portail ne peut pas s'appuyer sur ces outils |
| **2. Un service absorbé par l'urgence, qui ne porte aucun projet** | la directrice / M. DERSANVAL / les conservateurs et les directions | « le numérique suit chaque direction, il ne porte aucun projet » ; demandes par courriel, chez n'importe lequel des sept agents, sans priorité ; un conservateur « ne sait pas ce que le service peut faire » ; le responsable n'assiste pas au comité de direction et a découvert le portail en lisant le projet | la demande n'est pas organisée (pas de point d'entrée, pas de description des services, pas de priorités) et le service n'a aucune place dans les décisions | le service ne peut préparer ni le portail ni la galerie ; les directions, mal servies, contournent davantage : cercle vicieux qui nourrit la tension 1 |
| Autre tension admise : **entre directions**, autour du portail (les collections en détiennent les données, la communication le site, les publics les visiteurs), sans arbitre désigné | | | | |

*Quatre dispositifs relationnels et le rôle de la directrice* (1 pt)

| Dispositif | Contenu | Acteurs |
|---|---|---|
| **1. Des correspondants numériques dans chaque direction** | un agent par direction (collections et recherche, publics, communication et mécénat) et un au service des bâtiments, qui recueille et filtre les besoins, connaît les outils de sa direction (billetterie, base d'images, site), relaie les utilisateurs et participe aux choix | désignés par chaque directeur (directrice), en lien avec M. DERSANVAL |
| **2. Un rôle de relation avec les métiers dans le service du numérique** | M. DERSANVAL et un ou deux agents deviennent les interlocuteurs attitrés d'une direction : ils la rencontrent régulièrement, comprennent ses projets, l'accompagnent dans le choix d'un outil et reprennent la connaissance des outils souscrits (contrats, paramétrage, hébergement) | service du numérique, directeurs (directrices) ; sans changement d'organisation ni de rattachement |
| **3. Un catalogue de services et un point d'entrée unique** | liste de ce que rend le service (postes et messagerie, assistance, logiciel de gestion des collections, accompagnement d'un projet ou de la souscription d'un service en ligne) ; comment le demander (un seul point d'entrée, demande enregistrée et qualifiée : incident, demande courante, projet) ; délais annoncés par niveau de priorité ; conditions pour souscrire un service en ligne (avis du service sur le contrat, l'hébergement, les données) (ITIL, en principe) | service du numérique, publié à tous les agents ; validé par l'administrateur (l'administratrice) général(e) |
| **4. Une instance de la demande numérique (comité du numérique)** | chaque trimestre, examine les demandes et les projets numériques, fixe les priorités au regard de « Nature en partage 2033 », donne un avis obligatoire avant toute souscription ou tout hébergement d'un outil ; le responsable du numérique est invité au comité de direction quand le numérique est à l'ordre du jour | présidé par la directrice ; administrateur (administratrice) général(e), trois directeurs (directrices), responsable du numérique, responsable des bâtiments |

**Rôle de la directrice** : elle est la **commanditaire** de la démarche. Elle préside le comité du numérique, y tranche les priorités entre directions au regard du projet d'établissement, **rend obligatoire** la règle « aucun outil sans avis du service du numérique », fait ajouter un volet numérique à « Nature en partage 2033 » (question 1.1) et montre, par sa présence, que le numérique est l'affaire de l'établissement et non d'un service support. L'administrateur (l'administratrice) général(e), auquel (à laquelle) le service est rattaché, prépare les décisions et porte la démarche auprès des directeurs.

**Réponses tolérées**
- Autres dispositifs pertinents : revue annuelle des outils choisis hors du service du numérique (contrats, hébergement, données) ; enquête de satisfaction des directions, sans indicateurs de service détaillés ; présence permanente du responsable du numérique au comité de direction.
- Comité du numérique semestriel, ou rattaché au comité de direction élargi, si sa fonction de décision est nette.
- Posture cible décrite comme « partenaire » ou « conseil » des directions, avec la même logique.

**Erreurs fréquentes**
- *Tensions réduites à des personnes* (« la directrice des publics ne respecte pas le service ») sans cause organisationnelle (`JUR-T03`).
- *Interdire tout outil hors du service du numérique* sans organiser la demande ni répondre au reproche de lenteur, ou accepter le contournement sans règle.
- *Choix d'un modèle d'organisation de la DSI ou changement de rattachement du service* : non demandé (`JUR-T07`).
- *Dispositifs sans contenu ni acteurs*, ou directrice absente (`JUR-T01`).
- *Catalogue de services confondu avec un tableau d'indicateurs*, gouvernance confondue avec la gestion courante (F02 § 8 ; `JUR-G06`).
- *Droit du travail, statut des agents ou gestion des compétences du service* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Relations DSI / DG / métiers | fournisseur ou partenaire, correspondants métiers, comité stratégique | F01 § 4 | notion de cours |
| Gouvernance du SI ; COBIT 2019 | évaluer, orienter, surveiller, en appui | `cobit_2019` ; F02 § 2 et § 3 | en vigueur [V] |
| Comitologie | comité stratégique ou du numérique | F02 § 6 | notion de cours |
| ITIL | catalogue de services, en principe | `itil_4` ; F02 § 5 | en vigueur [V] |
| SI réalisés hors de la DSI | services souscrits par les métiers sans contrat maîtrisé | F04 § 6 | notion de cours |
| RGPD | données des visiteurs et des enseignants dans la billetterie, en principe | `rgpd` | en vigueur [V] |

---

### 1.3 – La cartographie du parcours d'une pièce de collection (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.b` « Cartographie applicative et fonctionnelle des SI » ; le périmètre y rattache la cartographie en couches, les flux et les zones de rupture. Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (parcours d'une pièce, installations), 1.2 (inventaire des outils, portail des collections) et 1.8 (cartographies du système d'information).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Quatre cartographies présentées et distinguées (métier, fonctionnelle, applicative, technique), avec leurs usages (diagnostic, repérage des ruptures, préparation d'une évolution) | 0,5 |
| a-2 | Cartographie fonctionnelle et applicative du parcours (entrée, inventaire, localisation, constat d'état, numérisation, prêt, publication) : fonctions, applications et outils de l'annexe 1.4, flux légendés par leur mode (automatique, fichier, ressaisie, papier) (1 pt si les fonctions, les principaux outils et les flux légendés y figurent, sans exhaustivité exigée ; 0,5 si les fonctions ne sont pas distinguées des outils ou si les modes des flux manquent) | 1 |
| a-3 | Trois redondances ou ruptures tirées de la cartographie, chacune avec sa conséquence | 0,5 |
| a-4 | Deux améliorations, reliées aux ruptures et au portail des collections | 0,5 |

**Réponse attendue**

*Les cartographies du système d'information et leurs usages* (0,5 pt)

Le SI se représente en **quatre niveaux** reliés entre eux (annexe 1.8 ; F03 § 1 et § 2) :
- **métier** : les processus, leurs étapes, leurs acteurs et leurs événements (ici, le parcours d'une pièce de l'entrée à la publication) ;
- **fonctionnel** : les fonctions que le SI doit rendre (enregistrer une entrée, inventorier, localiser), **indépendamment des logiciels** ;
- **applicatif** : les applications qui portent ces fonctions et les **flux** qui les relient, caractérisés par leur nature, leur sens, leur fréquence et leur mode ;
- **technique** : serveurs, réseaux, hébergement, décrits en principe seulement.

Usages : établir un **diagnostic** partagé (qui fait quoi, avec quel outil), repérer **ressaisies, doublons et ruptures**, et **préparer une évolution** (ici, alimenter le portail des collections) en mesurant ce qu'elle touche. La cartographie sert une démarche de gestion, pas un inventaire technique.

*La cartographie fonctionnelle et applicative du parcours d'une pièce* (1 pt)

Représentation attendue : les étapes du parcours (couche métier) en haut ; les fonctions au-dessous ; puis les applications et outils (boîtes) reliés par des flux (flèches légendées) ; la couche technique en quelques mots. Une présentation en tableau est acceptée.

| Étape (métier) | Fonction | Applications et outils | Flux | Mode |
|---|---|---|---|---|
| **Entrée** | enregistrer l'entrée du spécimen | dossier d'entrée papier ; tableur des entrées (numéro provisoire) | Φ1 dossier papier et carnet de terrain → tableur des entrées | **papier**, puis saisie |
| **Inventaire** | inventorier et documenter | logiciel de gestion des collections (numéro définitif) | Φ2 tableur des entrées et carnet → logiciel | **ressaisie** ; numéro provisoire non repris |
| **Localisation** | localiser et suivre les mouvements | tableur de localisation du régisseur ; rubrique de localisation du logiciel (non tenue) | Φ3 notes des réserves → tableur de localisation | **papier**, puis **ressaisie** une fois par mois ; aucun flux vers le logiciel |
| **Constat d'état** | constater l'état | formulaire papier ; dossier partagé du centre (classé par date) | Φ4 formulaire → dossier partagé | **papier** numérisé en **fichier** ; aucun lien avec la fiche |
| **Numérisation** | produire et rattacher les images et les modèles 3D | base d'images (université) ; disque du laboratoire de numérisation | Φ5 numéro d'inventaire → nom de chaque fichier d'image | **ressaisie** à la main ; **aucun flux** base d'images ↔ logiciel, ni disque ↔ logiciel |
| **Prêt** | préparer, contractualiser et suivre le prêt | tableur des prêts ; courriels ; convention papier ; tableur de localisation | Φ6 logiciel → tableur des prêts (liste des spécimens) ; Φ7 tableur des prêts → tableur de localisation (sortie) | **fichier** (export), puis **ressaisie** ; convention **papier** ; aucun retour vers le logiciel |
| **Publication** | publier les fiches des spécimens | site (agence) ; portail prévu | Φ8 textes et photographies → agence | **fichier** (pièces jointes par courriel), puis **ressaisie** par l'agence ; **aucun flux** logiciel → site ou portail |

Couche technique, en quelques mots : logiciel sur un serveur du centre de conservation ; tableurs et dossier partagé sur le réseau du centre ; base d'images sur les serveurs d'un laboratoire de l'université ; modèles 3D sur un disque du laboratoire de numérisation ; site hébergé par l'agence chez un grand fournisseur d'informatique en nuage. Les informations d'une même pièce sont réparties entre trois lieux (centre, université, fournisseur de l'agence) et **sept outils** (tableur des entrées, logiciel, tableur de localisation, dossier partagé, base d'images, disque, tableur des prêts), sans compter le papier.

Commentaire attendu : le **logiciel de gestion des collections**, qui devrait être le pivot, n'est alimenté que par ressaisie et n'alimente presque rien (un export vers le tableur des prêts) ; toutes les autres fonctions vivent dans des outils séparés, reliés par la main de l'homme.

*Trois redondances ou ruptures* (0,5 pt)

| Redondance ou rupture | Où elle apparaît | Conséquence |
|---|---|---|
| **1. Un identifiant de la pièce qui ne suit pas la pièce** | Φ2 : numéro provisoire perdu à l'inventaire ; Φ5 : numéro d'inventaire ressaisi dans le nom des fichiers | lien perdu ou faux entre le dossier d'entrée, la fiche et les images ; spécimens entrés mais introuvables dans l'inventaire ; frein au passage de 35 % à 60 % de spécimens inventoriés |
| **2. La localisation et les prêts tenus en double hors du logiciel** | Φ3 et Φ7 : tableur de localisation, tableur des prêts et rubrique du logiciel non tenue ; reports mensuels | trois sources qui divergent ; une pièce introuvable ou dont on ignore qu'elle est prêtée ; aucun historique des prêts dans la fiche, alors que le projet veut des prêts plus nombreux |
| **3. Images, modèles 3D et constats séparés de la fiche** | aucun flux base d'images, disque ou dossier partagé ↔ logiciel | le portail ne peut pas présenter « chaque spécimen inventorié avec ses images » ; conservateurs et chercheurs cherchent dans trois endroits ; les ressources numériques dépendent d'outils que l'établissement ne maîtrise pas |
| Autres admises : **publication par courriel à l'agence** (Φ8), hors de toute donnée de collection ; **dossier d'entrée sur papier**, non rattaché à la fiche ; **double saisie** tableur des entrées puis logiciel | | |

*Deux améliorations* (0,5 pt)

1. **Faire du logiciel de gestion des collections le référentiel unique de la pièce** : le numéro est attribué une seule fois, dès l'entrée, par une fiche provisoire créée dans le logiciel ; la localisation, les mouvements, les constats d'état et les prêts y sont enregistrés (fonctions du logiciel existantes ou à demander à son éditeur) ; les tableurs des entrées, de localisation et des prêts sont retirés. Les ruptures 1 et 2 disparaissent.
2. **Rattacher les ressources numériques à la fiche et préparer la publication** : les images et les modèles 3D sont reliés à la fiche par le numéro d'inventaire, par une liaison automatique et non plus par ressaisie, et stockés sous la responsabilité de l'établissement ou dans le cadre d'une convention avec l'université ; le portail est alimenté automatiquement, depuis le logiciel, par les fiches validées pour publication, sans passer par l'agence. La rupture 3 disparaît et l'objectif 1 devient atteignable.

**Réponses tolérées**
- Schéma en couloirs (régisseur, chargés de collections, laboratoire de numérisation, chargé des prêts, agence) ou tableau sans numérotation des flux.
- Fonctions regroupées (« documenter » pour l'inventaire, le constat et la numérisation), si les outils et les flux restent distincts.
- Autre amélioration : un circuit de prêt dématérialisé (demande, liste, convention, sortie et retour enregistrés dans le logiciel), ou un accord de rapatriement de la base d'images, sans solution du marché.
- Mention de l'urbanisation (une fonction, un seul outil ; une donnée de référence, un seul propriétaire) en appui.

**Erreurs fréquentes**
- *Couches confondues* : fonctions nommées par des logiciels (« fonction tableur »), ou couche technique détaillée (F03 § 7 ; ET-20).
- *Schéma sans légende* ou flux manuels non distingués des flux automatiques (`JUR-T10`).
- *Ruptures sans conséquence*, ou sans lien avec le portail et les objectifs du projet (`JUR-T03`).
- *Règles du code du patrimoine (inventaire, récolement, prêts), détail technique des échanges ou choix d'un logiciel du marché* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Couches et cartographies | métier, fonctionnelle, applicative, technique ; flux, ressaisies, ruptures | F03 § 1 et § 2 | notion de cours |
| Intégration point à point | fragilité des ressaisies et des fichiers | F03 § 3 | notion de cours |
| Pièges | urbanisation réduite à la technique, schéma sans légende | F03 § 7 ; ET-20 | notion de cours |

---

### 1.4 – Le projet de contrat de l'intégrateur multimédia (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ». Limite : l'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE.

**Annexes mobilisées** : annexes 1.5 (projet de contrat), 1.6 (durée de vie de la galerie, retour d'expérience des bornes actuelles) et 1.8 (relation avec une ESN).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Principes d'une relation sécurisée : type de contrat adapté (forfait sur un besoin spécifié, régie sous la direction du client), engagements mesurables et critères de recette, propriété des livrables et accès aux codes sources, maintenance sur une durée adaptée, réversibilité, instances de suivi | 0,5 |
| a-2 | Trois faiblesses du projet, chacune avec le risque pour le Muséum et la mesure opérationnelle ou la clause attendue (1 pt pour trois faiblesses complètes ; 0,5 pour deux, ou pour trois sans risque ou sans mesure) | 1 |

**Réponse attendue**

*Les principes d'une relation contractuelle sécurisée* (0,5 pt)

Une relation sécurisée avec une ESN repose sur (annexe 1.8 ; F04 § 1, § 4 et § 5) :
- un **type de contrat** adapté au besoin : le **forfait** engage l'ESN sur un résultat défini, à prix et délai fixés, et suppose un besoin précisément spécifié ; la **régie** fournit des compétences sous la direction du client, qui garde le risque du résultat. Pour une galerie livrée clés en main, le forfait convient, à condition de reposer sur un cahier des charges précis ;
- des **engagements mesurables** (qualité, délais, disponibilité) et des **critères de recette** qui conditionnent la réception et les paiements ;
- la **propriété des livrables** : droits d'utilisation et de modification des logiciels développés, accès aux codes sources et à la documentation, données et contenus qui restent au client ;
- une **maintenance** (corrective, évolutive, adaptative) sur une durée cohérente avec la durée de vie de ce qui est livré, avec des délais d'intervention et de remise en service ;
- une **réversibilité** organisée : documentation, transfert de compétences, assistance à la reprise par le client ou par un autre prestataire ;
- une **gouvernance** de la relation : comités réguliers, suivi des engagements.

Ces principes se traduisent en clauses, énoncées ici sans analyse juridique.

*Trois faiblesses du projet de contrat* (1 pt)

| Faiblesse (annexe 1.5) | Risque pour le Muséum | Mesure opérationnelle ou clause attendue |
|---|---|---|
| **1. Un forfait sans critères de recette** : réception « par la signature d'un procès-verbal », aucun critère ; dernier paiement à l'ouverture | réceptionner des dispositifs qui fonctionnent le jour de l'installation mais pas sous l'usage du public ; litiges sur ce qui était dû ; aucun levier après paiement | **critères de recette** écrits, reliés aux exigences du cahier des charges (fonctionnement, robustesse, accessibilité, contenus validés par les conservateurs) ; recette en atelier puis sur site, et période de vérification de quelques semaines après l'ouverture ; **dernier paiement conditionné** à la levée des réserves |
| **2. Des logiciels conservés par l'intégrateur**, sans rien sur les codes sources ni sur les droits du Muséum ; mises à jour « à sa convenance » | dépendance complète pendant quinze ans : impossible de corriger, de faire évoluer les contenus ou de confier la maintenance à un autre, comme pour les bornes de 2022 dont le logiciel « ne peut plus être modifié » | **droits d'utilisation et de modification** des logiciels accordés au Muséum pour la durée de vie de la galerie ; **remise des codes sources et de la documentation**, ou dépôt chez un tiers accessible si l'intégrateur cesse son activité ; contenus et données qui restent au Muséum ; mises à jour planifiées et validées par le Muséum |
| **3. Une maintenance de deux ans pour une galerie de quinze ans**, pannes corrigées « dans les meilleurs délais », pièces « selon disponibilité » | dispositifs hors service pendant des mois dès la troisième année, faute de contrat et de pièces, comme 4 des 12 bornes actuelles | **maintenance** sur la durée de vie, par périodes renouvelables, avec des **délais de remise en service** mesurables ; **engagement de disponibilité des pièces** (ou stock de pièces remis au Muséum, matériel standard et remplaçable) ; annonce de la fin de fabrication d'un matériel |
| Autres faiblesses admises : **un forfait global et ferme fixé avant le cahier des charges** (projet d'avril 2029, cahier des charges de septembre à décembre 2029) : prix et périmètre sans fondement, avenants ou dispositifs appauvris ; mesure : ne s'engager au forfait qu'une fois le cahier des charges validé (jalon J1), ou séparer une phase de conception d'une phase de réalisation ; cette faiblesse peut aussi être rattachée à la faiblesse 1 ; **aucune réversibilité** (plan de réversibilité : documentation, transfert de compétences, assistance à la reprise) ; **suivi « à la demande »** (comité de pilotage mensuel pendant le projet, comité de suivi annuel pendant la maintenance) ; **mises à jour à distance sans règles** (accès encadré, annoncé et tracé : question 1.5) | | |

**Réponses tolérées**
- Regroupement des faiblesses 2 et 3 sous « dépendance à l'intégrateur », si deux mesures distinctes sont proposées.
- Licence d'utilisation et de modification au lieu d'une cession des droits : acceptée, l'essentiel étant de pouvoir maintenir et faire évoluer.
- Séparer le contrat de réalisation et le contrat de maintenance, si la durée et les engagements de la maintenance sont fixés dès le départ.

**Erreurs fréquentes**
- *Régie et forfait inversés* (« au forfait, le Muséum dirige les développeurs ») (ET-31 ; F04 § 7).
- *Mesures uniquement juridiques*, sans recette ni organisation de la maintenance, ou uniquement opérationnelles.
- *Faiblesses relevées sans le risque*, ou sans lien avec la durée de vie de quinze ans et le retour d'expérience des bornes (`JUR-T03`).
- *Analyse juridique des clauses, régime des droits d'auteur sur le logiciel ou procédure de choix d'un prestataire* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des contrats | régie, forfait | F04 § 1 ; ET-31 | notion de cours |
| Clauses critiques (principes) | périmètre et livrables, propriété et codes sources, réversibilité | F04 § 4 | notion de cours |
| Gouvernance de la relation | comités stratégique, de pilotage, opérationnel | F04 § 5 | notion de cours |
| Risques de la relation | dépendance, défaillance du prestataire | F04 § 6 | notion de cours |

---

### 1.5 – Le pilotage du projet de la galerie « Vivant en mouvement » (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.a` « Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable » ; `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) ». Limite : l'aspect budgétaire détaillé ne relève pas du programme de l'UE.

**Annexes mobilisées** : annexes 1.6 (note de cadrage, échelle d'évaluation des risques), 1.5 (projet de contrat), 1.7 (médiateurs non associés) et 1.8 (pilotage d'un projet).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Étapes du pilotage présentées : cadrage, cahier des charges, conception, réalisation, recette, déploiement, maintenance ; place du plan qualité et de l'analyse des risques | 0,5 |
| a-2 | Organisation du projet : instances (comité de pilotage, comité de projet), maîtrise d'ouvrage et maîtrise d'œuvre attribuées aux acteurs de l'annexe 1.6, quatre jalons datés | 0,5 |
| a-3 | Trois éléments du plan qualité, appliqués à la galerie | 0,5 |
| a-4 | Trois risques (maintenance, évolutivité, sécurité), chacun avec sa cause tirée des annexes, évalué avec l'échelle fournie (probabilité, impact, criticité lue dans le tableau) et traité dans une logique de performance durable | 0,5 |

**Réponse attendue**

*Les étapes du pilotage d'un projet de système d'information* (0,5 pt)

Un projet se pilote par étapes : **cadrage** (objectifs, périmètre, sponsor, organisation) ; **cahier des charges** (besoins et exigences, y compris de qualité, rédigés par la maîtrise d'ouvrage) ; **conception** ; **réalisation** ; **recette** (vérification de la conformité aux exigences) ; **déploiement** ; puis **maintenance** (corrective, évolutive, adaptative). Le **plan d'assurance qualité** fixe dès le cadrage l'organisation, les exigences, les revues, les tests et les critères d'acceptation ; l'**analyse des risques** identifie, évalue, traite et suit les risques tout au long du projet (annexe 1.8 ; F05 § 1, § 5 et § 6). Une logique de **performance durable** juge le projet sur toute la durée de vie de ce qu'il livre (ici quinze ans), et non au seul jour de l'ouverture.

*L'organisation du projet de la galerie* (0,5 pt)

| Rôle | Acteurs |
|---|---|
| **Sponsor** | la directrice, Mme ARMANTIER : la galerie porte l'objectif 2 du projet d'établissement |
| **Maîtrise d'ouvrage** | la direction des publics (cheffe de projet : Mme BRISSAUDEL ou une personne qu'elle désigne), avec les conservateurs (contenus scientifiques et leur validation) et des médiateurs et agents d'accueil comme utilisateurs clés ; le service du numérique en appui (exigences techniques, raccordement au réseau, sécurité, réception) |
| **Maîtrise d'œuvre** | VOLTAMIRE Interactif (dispositifs et logiciels), le scénographe (espace et parcours), le service du numérique (réseau et intégration au SI du Muséum), le service des bâtiments (alimentation électrique, locaux) |

| Instance | Composition | Fréquence | Rôle |
|---|---|---|---|
| **Comité de pilotage** | présidé par la directrice ; directrice des publics, directeur des collections et de la recherche, administrateur (administratrice) général(e), responsable du numérique ; VOLTAMIRE Interactif et le scénographe pour leur partie | mensuelle, et à chaque jalon | valide les jalons, arbitre les choix, suit les risques et la qualité |
| **Comité de projet** | cheffe de projet, scénographe, intégrateur, service du numérique, service des bâtiments, un conservateur, un médiateur | hebdomadaire ou bimensuelle | coordonne le travail, prépare les décisions |

Quatre jalons :
- **J1 – décembre 2029** : cahier des charges validé, exigences de qualité comprises ;
- **J2 – mi-2030** : conception validée, maquettes et prototypes essayés avec des publics et des médiateurs, contenus validés par les conservateurs ;
- **J3 – fin 2030** : recette des dispositifs en atelier ;
- **J4 – printemps 2031** : recette sur site, puis ouverture ;
- un bilan six mois après l'ouverture (passage en maintenance) est valorisé.

*Trois éléments du plan qualité* (0,5 pt)

1. **Des exigences de qualité écrites et mesurables**, aujourd'hui absentes : disponibilité des dispositifs (par exemple au moins 28 dispositifs sur 30 en état de marche chaque jour d'ouverture), délai de remise en service, robustesse à un usage intensif par des enfants, accessibilité, mise à jour des contenus scientifiques.
2. **Un plan de tests et des critères de recette** : essais avec des publics dès les prototypes, recette en atelier puis sur site selon les critères du contrat (question 1.4), période de vérification après l'ouverture.
3. **Des revues et une gestion des versions** : validation scientifique de chaque contenu par un conservateur ; mises à jour (logiciels et contenus) annoncées, validées par le Muséum et tracées ; documentation technique et d'utilisation remise au Muséum.

*Trois risques évalués et traités* (0,5 pt)

| Risque (type) | Cause et effet (annexes 1.5 et 1.6) | Probabilité | Impact | Criticité | Traitement |
|---|---|---|---|---|---|
| **R1 – Dispositifs hors service faute de maintenance et de pièces** (maintenance) | matériel grand public « choisi pour son prix », maintenance de deux ans, pièces « selon disponibilité » ; déjà 4 bornes sur 12 hors service depuis plus de trois mois : galerie dégradée durablement | 3 – forte (déjà constatée : 4 bornes sur 12 hors service) | 3 – fort (dispositifs durablement hors service) | **critique** | **réduire** : matériel de qualité professionnelle, standard et remplaçable ; maintenance sur la durée de vie avec délais de remise en service ; pièces garanties ou stockées (question 1.4) |
| **R2 – Des contenus et des dispositifs impossibles à faire évoluer** (évolutivité) | logiciels propriété de l'intégrateur, contenus scientifiques appelés à changer pendant quinze ans ; textes des bornes actuelles inchangés depuis 2022 : galerie figée, contenus dépassés | 3 – forte (déjà constatée : logiciel des bornes non modifiable, textes inchangés depuis 2022) | 2 – moyen (contenus qui vieillissent) | **élevée** | **réduire** : droits et codes sources (question 1.4) ; outil de gestion des contenus permettant aux conservateurs et aux médiateurs de les mettre à jour sans développement ; formats ouverts |
| **R3 – Des dispositifs reliés au réseau et administrés à distance** (sécurité) | dispositifs grand public sur le réseau du muséum, mis à jour à distance par l'intégrateur « à sa convenance » : porte d'entrée vers le SI de l'établissement, ou dispositif détourné qui affiche un contenu inapproprié au public | 2 – moyenne (favorisée par les choix de la note de cadrage, jamais constatée au Muséum) | 3 – fort (système d'information de l'établissement atteint) | **élevée** | **réduire** : dispositifs séparés du reste du réseau ; accès à distance de l'intégrateur autorisé, limité et tracé ; exigences de sécurité écrites dans le cahier des charges et vérifiées à la recette, avec le service du numérique |

Lecture : R1 est critique et se traite d'abord ; les trois traitements relèvent de la performance durable, car ils visent une galerie disponible, à jour et sûre pendant quinze ans, et non au seul jour de l'ouverture.

**Réponses tolérées**
- Sponsor confié à la directrice des publics, si la directrice préside le comité de pilotage ; service du numérique placé en maîtrise d'œuvre seulement, si son rôle est décrit.
- Jalons différents (validation du scénario de visite, fin de fabrication), s'ils sont datés dans le calendrier de l'annexe 1.6.
- Cotations différentes, si elles sont justifiées par un fait de l'annexe et lues correctement dans le tableau (une probabilité 2 et un impact 2 donnent une criticité moyenne ; une probabilité 3 et un impact 3, une criticité critique). En particulier, R3 coté en probabilité 3 (criticité critique) est accepté si le candidat s'appuie sur le raccordement au réseau et sur les mises à jour « à sa convenance ».
- Traitement par transfert (engagements de l'intégrateur assortis de pénalités), s'il est expliqué.

**Erreurs fréquentes**
- *MOA et MOE inversées* (l'intégrateur en maîtrise d'ouvrage) (ET-32).
- *Étapes récitées sans application* au calendrier et aux acteurs de la galerie (`JUR-T01` ; `JUR-P03`).
- *Risques génériques* sans cause tirée des annexes ; criticité qui ne correspond pas au tableau fourni.
- *Sécurité réduite à une liste d'outils techniques* (ET-01) ; test technique de sécurité des dispositifs (`JUR-T07`) — non demandé.
- *Chiffrage du projet, cahier des charges complet ou politique de sécurité de l'établissement* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Acteurs du projet | sponsor, MOA, MOE, utilisateurs clés, comités | F05 § 1 ; F02 § 6 | notion de cours |
| Risques projet | identifier, évaluer sur l'échelle donnée, traiter, suivre ; maintenance, évolutivité, sécurité | F05 § 5 | notion de cours |
| Qualité, recette, maintenance | plan d'assurance qualité, recette, maintenance corrective, évolutive, adaptative | F05 § 6 | notion de cours |

---

### 1.6 – L'appropriation des outils par les médiateurs et les agents d'accueil (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : la gestion des connaissances dépasse la seule numérisation de l'information ; le lien avec la gestion des compétences (RH) est complémentaire mais distinct.

**Annexes mobilisées** : annexes 1.7 (constats, témoignages), 1.6 (galerie « Vivant en mouvement ») et 1.8 (appropriation d'un outil, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Leviers d'appropriation présentés (sens, participation, intégration au travail, relais et exemplarité, reconnaissance, accompagnement au bon moment), en rappelant que l'appropriation ne se réduit pas à la formation | 0,5 |
| a-2 | Trois leviers, chacun répondant à un frein identifié dans l'annexe 1.7 (sens, reconnaissance, horaires et accès), appliqués aux médiateurs et aux agents d'accueil | 0,5 |
| a-3 | Un indicateur d'appropriation complet (formule, source, fréquence, cible, axe), relié aux constats (0 si un champ manque) | 0,5 |

**Réponse attendue**

*Les leviers d'appropriation* (0,5 pt)

L'**appropriation** est le processus par lequel les personnes comprennent un outil, l'adoptent et l'intègrent à leur pratique, au point de transformer leur manière de travailler. Elle **ne se réduit pas à la formation** : elle dépend du **sens** donné à l'outil (à quoi il sert dans le métier), de la **participation** des utilisateurs à sa conception, de son **intégration au travail quotidien** (accessible là où l'on travaille, au moment où l'on en a besoin), de **relais** et de l'**exemple** donné, de la **reconnaissance** des contributions et d'un **accompagnement au bon moment** (annexe 1.8 ; F05 § 7 ; F06 § 2.3). La base partagée de 2027, annoncée par un simple courriel et ouverte par 9 médiateurs sur 24 et 2 agents d'accueil sur 20 en 2028 (11 agents sur 44, soit 25 %), montre qu'un outil mis à disposition n'est pas un outil approprié.

*Trois leviers répondant à trois freins* (0,5 pt)

| Frein (annexe 1.7) | Levier | Application |
|---|---|---|
| **1. Un doute sur le sens du numérique dans la médiation** : « les enfants viennent voir des spécimens, pas des tablettes » ; personne n'a expliqué ce que la galerie changera | **donner du sens en associant les médiateurs à la conception** | ateliers avec le scénographe et l'intégrateur où les médiateurs construisent les scénarios des dispositifs ; essais des maquettes avec des classes animés par eux ; principe affiché : le dispositif sert le spécimen, placé à côté de lui (le témoignage de la médiatrice volontaire sur le squelette qui bouge en est la preuve) |
| **2. Des savoirs gardés dans des fiches personnelles, faute d'intérêt à les partager** : « une base que personne ne lit » ; 45 fiches sur 60 écrites par deux personnes | **reconnaître les contributions et intégrer la base au travail** | la base devient le support officiel de préparation des visites et des ateliers de la galerie ; chaque fiche porte le nom de son auteur ; un temps de contribution est prévu dans les plannings ; les deux médiatrices volontaires deviennent les relais de l'équipe et présentent ce qu'elles ont fait ; Mme SORIGNAC, responsable de la médiation, et la directrice des publics citent les contributions |
| **3. Des horaires décalés et un accès difficile** : un week-end sur deux, nocturne du jeudi, formation le mardi matin ; base inaccessible depuis l'accueil et les tablettes | **un accompagnement de proximité, adapté aux horaires et aux postes de travail** | séances courtes sur site à plusieurs créneaux (samedi, jeudi soir), animées par les médiatrices volontaires ; prise en main sur les prototypes de la galerie ; accès à la base depuis le poste de l'accueil et les tablettes de médiation, demandé au service du numérique |

*Un indicateur d'appropriation* (0,5 pt)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des médiateurs et des agents d'accueil ayant utilisé la base partagée des contenus de médiation dans le trimestre** | médiateurs et agents d'accueil ayant ouvert ou enrichi au moins une fiche de la base dans le trimestre / 44 médiateurs et agents d'accueil × 100 | journal des consultations et des contributions de la base partagée | trimestrielle | au moins 39 agents sur 44 chaque trimestre (les 24 médiateurs et au moins 15 agents d'accueil sur 20) avant l'ouverture de la galerie au printemps 2031, alors que 11 agents sur 44 (25 %) avaient ouvert la base au moins une fois sur toute l'année 2028 | apprentissage |

Les consultations enregistrées concernent des agents : l'indicateur est suivi par équipe, pour piloter l'accompagnement, et non pour évaluer chaque personne (RGPD, en principe).

**Réponses tolérées**
- Autres leviers pertinents : exemplarité de l'encadrement (la responsable de la médiation prépare elle-même ses visites avec la base) ; communauté des médiateurs qui se réunit autour des contenus de la galerie ; reconnaissance par la direction lors d'un temps fort.
- Mention des huit étapes de Kotter en appui d'un levier, sans application complète ; de même, mention du modèle ADKAR (Prosci, Hiatt).
- Autres indicateurs complets : part des fiches de médiation de la galerie rédigées ou validées par l'équipe ; part des visites de la galerie préparées à partir des fiches de la base ; nombre de médiateurs contributeurs de la base (45 fiches sur 60 rédigées par deux médiateurs en 2028).

**Erreurs fréquentes**
- *Appropriation réduite à la formation* ou à la mise en ligne d'un outil (F05 § 7 ; F06 § 6, piège 1 ; limite du programme).
- *Leviers sans frein tiré de l'annexe*, ou appliqués aux seuls médiateurs sans les agents d'accueil (`JUR-T01` ; `JUR-P04`).
- *Indicateur incomplet ou sans cible* (ET-18).
- *Choix d'un produit, gestion des compétences ou règles de temps de travail des agents* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Leviers de la conduite du changement | sponsor visible, utilisateurs associés, accompagnement de proximité | F05 § 7 | notion de cours |
| Appropriation d'un dispositif de connaissances | culture, reconnaissance, temps dédié, intégration au travail | F06 § 2.3 et § 6 | notion de cours |
| RGPD | consultations des agents suivies par équipe, en principe | `rgpd` | en vigueur [V] |
