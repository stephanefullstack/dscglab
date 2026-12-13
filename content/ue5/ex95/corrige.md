# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 95 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire : données de référence, entrepôt, lac ; § 6.2, choisir entre entrepôt, lac et référentiel de données maîtres ; § 7, interopérabilité ; § 8.1, rôles ; § 8.3, qualité ; § 8.6, monétisation et valeur des données), F08 décisionnel et visualisation (§ 2, méthodes d'analyse ; § 4, qualité d'un extrait ; § 5, biais, corrélation et causalité ; § 7, pièges), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI : centres de coûts et de services, refacturation, inducteurs, ratio de cadrage ; § 7, benchmark fictif), F15 RGPD opérationnel (§ 1, DPO ; § 2, registre des traitements), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données des produits | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 2,5 |
| 2.2 Les échanges avec les clients professionnels | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 2 |
| 2.3 Les avis des clients et les ruptures de stock | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model | 4,5 |
| 2.4 Les données du Cercle OLMIRÈNE | `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 2 |
| 2.5 Les coûts du système d'information et leur refacturation | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 2 |
| **Dossier 2 – Organiser, analyser et valoriser les données des produits et des clients** |  | **13** |

Répartition indicative : connaissances (référentiel de données maîtres, entrepôt et lac de données, interopérabilité et ses niveaux, API et formats ouverts et normalisés, méthodes d'analyse descriptive, exploratoire et prédictive, corrélation et causalité, monétisation directe et indirecte, principes du RGPD, pseudonymisation et anonymisation, centre de coûts et centre de services, refacturation interne, inducteurs, ratio de cadrage) environ 3,5 points (l'item 2.3 b-1 et la moitié des items 2.1-1, 2.1-2, 2.1-3, 2.2-2, 2.4-1, 2.4-2, 2.5-1, 2.5-3 et 2.5-4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit 73 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les données des produits (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », comparaison du référentiel de données maîtres, de l'entrepôt de données et du lac de données selon trois critères, puis choix justifié pour les données des produits de deux marques. Limites : aucun modèle de données (ni modèle conceptuel, ni modèle relationnel, ni schéma en étoile), aucun dictionnaire de données, aucune requête, aucun chiffrage ; aucune réglementation des produits cosmétiques : les listes d'ingrédients et les mentions de composition sont traitées comme des données à tenir justes, sans analyse de leur régime.

**Annexes mobilisées** : annexe 2.1 (60 tableurs, base produits du site remplie à la main, 15 000 visuels, références de PÉTALUNE absentes du PGI, jusqu'à quatre codes par produit, 35 fiches sur 100 avec une différence, 12 listes d'ingrédients périmées sur le site, extrait de la crème confort au calendula, places de marché et 30 fiches suspendues, 6 semaines par lancement ; trois propositions ; attente de M. FERRANDAC) ; annexe 1.1 (900 et 120 références, PGI de 2014, site de l'agence web CORALVIS, logiciels loués de PÉTALUNE, plan « OLMIRÈNE 2032 ») ; annexe 2.2 (codes propres aux grossistes et aux distributeurs) ; annexe 2.3 (sources de données aux codes différents).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Référentiel de données maîtres défini (données de référence partagées, gérées une fois et diffusées) et apprécié selon les trois critères : il corrige les incohérences à la source | 0,5 |
| 2 | Entrepôt de données défini (orienté sujet, intégré, historisé, non volatile, pour l'analyse) et apprécié : utile au pilotage des ventes, il ne corrige pas les fiches ; « il réglera tout » réfuté | 0,5 |
| 3 | Lac de données défini (données brutes, structure définie à la lecture, exploration) et apprécié : n'apporte ni fiche juste ni code unique ; risque de « marécage » sans gouvernance, dépendance à l'agence | 0,5 |
| 4 | Recommandation : référentiel de données maîtres des produits d'abord, entrepôt ensuite alimenté par lui ; lac écarté ou différé ; architectures complémentaires et non concurrentes | 0,5 |
| 5 | Trois conditions de réussite appliquées au cas (responsables des données produits et circuit de validation, reprise et nettoyage des fiches existantes, diffusion automatique à tous les canaux dont PÉTALUNE et les places de marché) | 0,5 |

**Réponse attendue**

**Le problème à résoudre** : il est opérationnel avant d'être analytique. Un même produit est décrit dans une soixantaine de tableurs et dans trois applications, sous quatre codes ; aucune source ne fait foi ; un tiers des fiches contrôlées (35 sur 100) présente une différence, et le site affiche sur 12 d'entre elles une liste d'ingrédients qui n'est plus celle de la formule. L'extrait de la crème confort au calendula le montre : quatre codes, trois versions de la liste des ingrédients, une contenance périmée en Espagne, trois mentions de composition différentes (97, 98 et 99 %). Le client, le distributeur et la place de marché reçoivent des informations contradictoires ; chaque lancement demande 6 semaines ; le groupe ne peut pas additionner ses ventes par produit.

**La comparaison** (0,5 pt par architecture) (F07 § 1 et 6.2) :

| Critère | Référentiel de données maîtres | Entrepôt de données | Lac de données |
|---|---|---|---|
| **Finalité** | gérer une seule fois les **données de référence** partagées par de nombreuses applications (ici les produits), dans un référentiel unique qui les diffuse aux applications qui les utilisent ; il sert les opérations (vendre, livrer, décrire) | base **orientée sujet, intégrée, historisée et non volatile**, structurée pour l'**analyse** et le pilotage : ventes par produit, par canal et par pays, dans la durée | stockage de **données brutes et hétérogènes** (fichiers, images, textes, journaux), dont la structure n'est définie qu'au moment de la lecture, pour l'**exploration** |
| **Effet sur les incohérences des fiches** | il les **corrige à la source** : une fiche validée, un code unique du groupe avec la correspondance des anciens codes, une diffusion automatique ; le site, le PGI, les filiales et les places de marché reçoivent la même description | **aucun** : il charge chaque nuit des fiches contradictoires et les reproduit dans les tableaux de bord ; pire, sans code commun, il ne peut pas rapprocher les ventes d'un même produit vendu sous quatre codes ; « il réglera tout » est faux : il réunit les données, il ne les met pas d'accord | **aucun** : il conserve les 60 tableurs et les 15 000 visuels tels quels, versions contradictoires comprises ; il déplace le désordre sans le résoudre |
| **Conditions de réussite** | des responsables métier qui définissent et valident les fiches, des règles de qualité, la reprise des fiches existantes, la diffusion à toutes les applications | des données de référence fiables (les codes produits), un processus de chargement documenté, des indicateurs définis : il dépend du référentiel | une gouvernance forte (catalogue, propriétaires, droits), sinon il devient un « marécage de données » ; ici, hébergé par l'agence web, il accroîtrait aussi la dépendance à CORALVIS |

**La recommandation** (0,5 pt) : un **référentiel de données maîtres des produits**, commun aux deux marques, est l'architecture adaptée au besoin exprimé (« qu'un produit soit décrit de la même façon partout »). Il sert directement « OLMIRÈNE 2032 » : intégrer PÉTALUNE (ses 120 références y reçoivent un code du groupe, quels que soient les logiciels qui les utilisent), vendre sur les places de marché et à l'export (fiches complètes par langue et par pays), lancer plus vite. Les trois architectures sont **complémentaires et non concurrentes** : l'**entrepôt de données** viendra ensuite, alimenté par le référentiel, pour répondre à la seconde attente de M. FERRANDAC (suivre les ventes du groupe par produit) ; le **lac de données** n'a pas de besoin identifié pour les fiches produits : il pourra être reconsidéré plus tard pour explorer des données non structurées (textes des avis, parcours sur le site), une fois la gouvernance en place, sans en confier la maîtrise à l'agence.

**Trois conditions de réussite** (0,5 pt) parmi :
1. **Des responsables et un circuit de validation** : un propriétaire des données produits (la direction du marketing pour la description, avec la direction de la recherche et de la formulation pour la liste des ingrédients et la direction de l'export pour les traductions) et un gestionnaire au quotidien (une petite équipe chargée des fiches) ; une fiche n'est publiée qu'après validation (F07 § 8.1). Sans eux, le référentiel serait un tableur de plus.
2. **La reprise et le nettoyage de l'existant** : choisir la version de référence de chaque fiche, attribuer le code unique et conserver la correspondance des anciens codes, supprimer les tableurs une fois repris ; mesurer la qualité (complétude, exactitude, unicité) avant et après (F07 § 8.3).
3. **La diffusion automatique à tous les canaux** : PGI, site marchand, plateforme de PÉTALUNE, filiales, distributeurs, places de marché ; aucune fiche n'est plus saisie ailleurs. C'est le lien avec les échanges de la question 2.2.
4. **Une progressivité** : commencer par les références vendues en ligne et à l'export, avant la fin d'année, puis étendre ; associer PÉTALUNE dès la définition des fiches pour préserver son agilité.

**Réponses tolérées**
- Entrepôt de données recommandé en même temps que le référentiel, s'il est explicitement alimenté par lui et s'il ne sert pas à corriger les fiches.
- Architecture hybride des données (*lakehouse*) évoquée pour plus tard, si le candidat la conditionne à une gouvernance.
- Gestion de l'information produit présentée comme une forme de référentiel de données maîtres consacrée aux produits, si elle est définie.
- Propriétaire des données produits placé à la direction générale ou dans une direction des données, si le choix est justifié.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`) — ou lac présenté comme « un entrepôt moderne ».
- *Sigle du référentiel de données maîtres non développé* (`ET-13`) — il se confond avec la gestion des terminaux mobiles.
- *Entrepôt présenté comme la solution aux incohérences* — il reproduit les fiches contradictoires : « il réglera tout » doit être réfuté.
- *Architecture réduite à un outil à acheter* (`JUR-S06`) — sans responsables, sans reprise de l'existant ni diffusion.
- *Modèle de données ou dictionnaire de données construit* (`JUR-T07`) — non demandés.
- *Réglementation des produits cosmétiques mobilisée* — non demandée : les écarts sont traités comme un problème de qualité des données.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données de référence, référentiel de données maîtres, entrepôt, lac | définitions et comparaison | F07 § 1 et 6.2 | notion de cours |
| Propriétaire et gestionnaire des données ; dimensions de la qualité | rôles et méthode | F07 § 8.1 et 8.3 | notion de cours |

---

### 2.2 – Les échanges avec les clients professionnels (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », rôle des interfaces de programmation, des formats ouverts et normalisés et des échanges de données informatisés, sur le plan technique et sur le plan organisationnel, appliqué aux commandes et aux catalogues des clients professionnels ; la facturation électronique déjà en place sert d'exemple. Limites : aucun détail technique des échanges, aucune analyse juridique de la facturation électronique, aucun choix d'un prestataire ; le rôle des plateformes agréées n'est pas à développer.

**Annexes mobilisées** : annexe 2.2 (tableau des commandes : 50 000 commandes, environ 9 sur 10 ressaisies, formats et codes propres à chaque grossiste et distributeur, EDI avec deux enseignes ; 10 personnes sur 18 à la ressaisie, 3 % d'erreurs, un à deux jours de délai ; tableur mensuel des distributeurs ; stocks des places de marché mis à jour à la main et 400 commandes sur produits épuisés ; factures structurées en France, PDF à l'export ; positions) ; annexe 2.6 (facturation électronique, formats Factur-X, UBL et CII) ; annexe 2.1 (codes multiples, fiches des places de marché) ; annexe 1.1 (canaux, export, PÉTALUNE).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Deux limites de l'organisation actuelle, tirées de l'annexe 2.2, avec leur conséquence (ressaisie massive et erreurs ; un format et des codes par client ; stocks non synchronisés ; distributeurs informés par tableur) | 0,5 |
| 2 | Rôle des API et des formats ouverts et normalisés présenté (ce qu'ils sont, à quoi ils servent) et relié au cas ; EDI et factures structurées déjà en place cités comme modèle ; la définition de l'interopérabilité et de ses niveaux est valorisée, non exigée | 0,5 |
| 3 | Organisation cible par catégorie de clients : grossistes répartiteurs et enseignes, pharmacies en direct, distributeurs et filiales, places de marché ; une plateforme d'échanges unique plutôt qu'une interface par client | 0,5 |
| 4 | Plan organisationnel : codes communs issus du référentiel produits, conventions d'échange (responsables, fréquence, qualité, incidents), catalogue des échanges, priorités selon les volumes, accompagnement des clients | 0,5 |

**Réponse attendue**

**Deux limites** (0,5 pt) parmi :
1. **Une ressaisie massive, source d'erreurs et de lenteur** : environ 9 des 50 000 commandes annuelles sur 10 sont ressaisies dans le PGI ; une dizaine des 18 personnes de l'administration des ventes y passent l'essentiel de leur temps ; 3 % des commandes ressaisies comportent une erreur, soit plus d'un millier par an, avec réclamations, avoirs et renvois ; une commande attend un à deux jours avant d'être enregistrée. *Conséquence* : un coût caché, des clients mécontents, et une organisation qui ne pourra pas absorber la croissance voulue par « OLMIRÈNE 2032 ».
2. **Un format et des codes par client** : chaque grossiste, chaque distributeur envoie son tableur, dans sa langue et avec ses propres codes produits ; chaque place de marché impose son interface et son format. *Conséquence* : chaque nouveau client ajoute un traitement manuel ; les données ne veulent pas dire la même chose d'un fichier à l'autre (interopérabilité sémantique absente).
3. **Des stocks et des catalogues non synchronisés** : les distributeurs reçoivent chaque mois un tableur dépassé ; les stocks des places de marché sont mis à jour à la main deux fois par jour, d'où 400 commandes acceptées sur des produits épuisés en décembre 2027. *Conséquence* : ventes manquées, annulations et avis négatifs (annexe 2.3).
4. **Une rupture entre la facture et la commande** : les factures françaises sont déjà structurées, mais les commandes qui les précèdent arrivent par courriel ; à l'export, factures en PDF ressaisies par les distributeurs.

**L'interopérabilité et ses outils** (0,5 pt) : l'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle se joue sur quatre niveaux : **technique** (moyens d'échange), **syntaxique** (formats), **sémantique** (même sens des données : mêmes codes produits, mêmes unités) et **organisationnel** (processus, responsabilités, engagements) (F07 § 7). Trois outils, à présenter dans leur rôle et non dans leur fonctionnement :
- une **interface de programmation (API)** est un point d'accès publié par une application, qui permet à une autre application d'interroger ou de transmettre des données de façon automatisée, selon un contrat stable (données échangées, versions, droits d'accès) : elle convient aux échanges fréquents ou en temps réel (stocks, commandes des places de marché, catalogue consulté par un distributeur) ;
- un **format ouvert** a une spécification publique, utilisable sans dépendre d'un éditeur (XML, JSON, CSV) ; un **format normalisé** est en outre fixé par une norme ou un standard partagé par toute une profession : c'est ce qui permet à deux entreprises de se comprendre sans accord au cas par cas ;
- l'**échange de données informatisé (EDI)** transmet des documents commerciaux structurés (commandes, avis d'expédition, factures) entre les systèmes de deux entreprises, selon des messages standardisés ; OLMIRÈNE le pratique déjà avec deux enseignes de parfumerie, avec des commandes enregistrées en quelques minutes.

**La facture électronique est l'exemple à suivre** : depuis le 1er septembre 2026, les factures d'OLMIRÈNE à ses clients français partent sous une forme structurée (formats Factur-X, UBL ou CII, annexe 2.6), lisible directement par le logiciel du client. Mme BRUSSIÈRE a raison : la même logique doit s'étendre en amont, aux commandes et aux catalogues.

**L'organisation cible** (0,5 pt) :
- **Une plateforme d'échanges unique**, reliée au PGI, qui reçoit et émet tous les échanges professionnels et convertit les formats : on raccorde chaque client à la plateforme, et non au PGI ; cela répond à Mme CARBOUNEL (« pas une interface différente pour chaque client »).
- **Grossistes répartiteurs et enseignes** (environ 18 000 commandes, 39 % du chiffre d'affaires) : commandes, avis d'expédition et factures par EDI, dans les messages standardisés de la profession ; c'est le gisement le plus rapide, avec peu de partenaires pour un gros volume.
- **Pharmacies en direct** (30 000 commandes, le plus gros volume) : les délégués commerciaux saisissent la commande une fois, dans une application de prise de commande reliée au PGI, ou les pharmacies commandent sur un portail destiné aux professionnels ; la ressaisie disparaît.
- **Filiales et distributeurs** : un portail ou des API qui donnent accès au catalogue à jour (fiches du référentiel produits, question 2.1), aux stocks disponibles et à l'état des commandes ; commandes reçues dans un format commun publié par OLMIRÈNE (ou par EDI pour les plus grands) ; factures structurées pour ceux qui le demandent.
- **Places de marché** : un connecteur unique, alimenté par le référentiel produits pour les fiches et par le stock réel du logiciel de gestion de l'entrepôt ou de PÉTALUNE, de façon automatique et fréquente : plus de vente de produits épuisés.

**Le plan organisationnel** (0,5 pt) :
- **Interopérabilité sémantique** : un code produit unique du groupe, avec la correspondance des codes des clients, tenue dans le référentiel produits ; des unités et des conditionnements définis une fois.
- **Des conventions d'échange** avec chaque partenaire et avec chaque équipe interne : qui émet, qui reçoit, quelles données, à quelle fréquence, quels contrôles de qualité, qui traite un rejet et dans quel délai ; un **catalogue des échanges** tenu par la DSI ; un responsable métier à l'administration des ventes.
- **Des priorités** fixées selon les volumes et les gains : grossistes et pharmacies d'abord (42 000 commandes), places de marché avant les fêtes, distributeurs ensuite, pays par pays.
- **L'accompagnement** : les clients migrent progressivement ; l'administration des ventes passe de la ressaisie au contrôle des rejets et au service des clients, ce qui se prépare.

**Réponses tolérées**
- Plateforme d'échanges louée en mode SaaS ou portée par le PGI, si elle reste unique et gouvernée.
- Portail d'échange de fichiers au format commun pour les petits distributeurs, à la place des API, si le format est publié et stable.
- Factures structurées proposées aux distributeurs étrangers, dans les formats qu'ils acceptent, sans affirmer d'obligation hors de France.
- Formats XML ou JSON cités comme exemples de formats ouverts, sans détail de leur structure.

**Erreurs fréquentes**
- *Interopérabilité seulement technique* (`ET-36`) — oublier les codes communs, les conventions d'échange et les responsabilités.
- *Détail technique des échanges* (`JUR-T07`) — description des messages, des protocoles ou de la sécurité des connexions : non demandée.
- *Analyse juridique de la facturation électronique* — obligations, sanctions, régime des plateformes : non demandées ; la réforme se cite d'après l'annexe 2.6 (`JUR-N02`).
- *Une interface par client* — elle multiplie les développements et la dépendance.
- *Format ouvert confondu avec format gratuit ou avec tableur* — un tableur à la mise en forme libre n'est pas un format normalisé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Généralisation de la facturation électronique (loi de finances pour 2024) | réception par toutes les entreprises et émission par les grandes entreprises et les ETI depuis le 01/09/2026, émission par les PME et micro-entreprises à compter du 01/09/2027 ; formats Factur-X, UBL, CII | `facturation_electronique_fr` ; annexe 2.6 | en vigueur ; émission PME et micro-entreprises applicable le 01/09/2027 |
| Plateformes agréées et portail public de facturation | transmission des factures ; annuaire et concentration des données | `facturation_electronique_pa` ; annexe 2.6 | en vigueur |
| Interopérabilité, niveaux, API, formats ouverts, EDI | définitions et rôle | F07 § 7 | notion de cours |

---

### 2.3 – Les avis des clients et les ruptures de stock (4,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », trois constats tirés du rapprochement de deux tableaux, appréciation critique d'une affirmation et conséquences pour la décision ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », choix de la méthode qui anticipe les ruptures de stock, données nécessaires et limites. Limites : aucun calcul statistique, aucun test, aucun développement d'apprentissage automatique, aucun choix d'outil ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.3 (tableau A : avis, notes, avis négatifs, retours et ruptures par gamme en 2026 et 2027 ; tableau B : motifs des avis négatifs en 2027 ; 35 % de motifs de livraison et d'indisponibilité en 2026 ; 60 % des avis négatifs en novembre et décembre ; retours pour pompe défectueuse ; prévisions au tableur à + 10 % ; plans de fabrication à 10 semaines ; données disponibles ; souhait de Mme MARQUENTIN ; positions de M. QUERBANE et de M. PALUSSIÈRE) ; annexe 1.1 (35 % des ventes en ligne en novembre et décembre, objectif de doubler les ventes en ligne) ; annexe 2.1 (codes produits différents) ; annexe 2.2 (400 commandes sur produits épuisés).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Premier constat tiré du rapprochement d'au moins deux informations, interprété | 0,5 |
| a-2 | Deuxième constat argumenté de même | 0,5 |
| a-3 | Troisième constat argumenté de même | 0,5 |
| a-4 | Affirmation de M. QUERBANE appréciée : vraie en partie pour la gamme visage, fausse comme explication de la hausse ; corrélation et causalité, biais de confirmation | 0,5 |
| a-5 | Conséquences pour les décisions de la fin d'année 2028 : ne pas revenir à l'ancien flacon dans l'urgence, traiter la pompe, sécuriser stocks et livraisons des références à risque | 0,5 |
| b-1 | Analyses descriptive, exploratoire et prédictive distinguées par leur objet | 0,5 |
| b-2 | Analyse prédictive recommandée et justifiée par la question (« que va-t-il se passer ? ») et par le délai de fabrication, adossée à la description et à l'exploration ; calendrier réaliste (2029, mesures simples pour 2028) | 0,5 |
| b-3 | Données nécessaires tirées de l'annexe (historique par référence et par jour, promotions et lancements, stocks et ruptures, délais, fréquentation), rapprochées par un code produit commun | 0,5 |
| b-4 | Deux limites de la méthode (ventes perdues non observées, nouveaux produits sans historique, changement de contexte, prévision incertaine, qualité et codes des données) | 0,5 |

**Réponse attendue**

La question est dense pour 4,5 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – Trois constats, l'affirmation de M. QUERBANE et les décisions de la fin d'année*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations rapprochées, leur interprétation, la conséquence) :

1. **La dégradation touche toutes les gammes et les deux marques, pas seulement la gamme visage.** La part des avis négatifs passe de 6 à 11 % pour le visage, mais aussi de 5 à 9 % pour le corps, de 7 à 11 % pour les cheveux et de 4 à 9 % pour PÉTALUNE ; la note moyenne recule partout de 0,2 à 0,3 point. Or seule la gamme visage a changé de flacon, et les produits de PÉTALUNE n'ont pas de flacon. *Conséquence* : la cause principale est commune à toutes les gammes ; elle n'est pas dans l'emballage d'une seule.
2. **Les avis négatifs portent surtout sur la livraison et l'indisponibilité, et se concentrent en fin d'année.** « Délai de livraison » et « produit indisponible » font 55 % des avis négatifs du visage et 65 à 70 % de ceux des autres gammes en 2027, contre environ 35 % en 2026 ; 60 % des avis négatifs sont publiés en novembre et décembre, qui ne font que 35 % des ventes en ligne. *Conséquence* : le mécontentement naît de la période de pointe, quand le service ne suit pas.
3. **Les ruptures de fin d'année ont presque triplé et durent deux fois plus longtemps.** Les références en rupture au moins un jour en novembre-décembre passent de 22 à 59, toutes gammes confondues (de 8 à 20 pour le visage, de 3 à 10 pour PÉTALUNE), et la durée moyenne d'une rupture passe de 3 ou 4 jours à 7 à 9 jours. Ces ruptures coïncident avec la montée des motifs « produit indisponible » et « délai de livraison ». *Conséquence* : la prévision et la fabrication des références de fin d'année sont en cause (prévision au tableur à + 10 %, sans promotions ni lancements, plans de fabrication à 10 semaines).
4. **Le flacon pose un vrai problème, mais limité à la gamme visage.** Le motif « flacon » fait 20 % des avis négatifs du visage, contre 5 % pour le corps et les cheveux ; le taux de retour du visage passe de 3 à 4 %, alors qu'il est stable pour le corps et les cheveux, et un retour du visage sur quatre concerne une pompe qui ne fonctionne pas. *Conséquence* : un défaut de la pompe à traiter, pas une remise en cause du flacon.

**L'affirmation de M. QUERBANE** (0,5 pt) est **vraie en partie, fausse comme explication d'ensemble** :
- elle est vraie pour une part du visage : le flacon est le seul motif propre à cette gamme, et la pompe provoque des retours ;
- elle n'explique pas la hausse : même en imputant au flacon tous les avis qui le citent, il pèse au plus 20 % des 11 % d'avis négatifs du visage, soit environ 2 points, moins de la moitié des 5 points de hausse ; et les gammes sans nouveau flacon, PÉTALUNE comprise, se dégradent autant ;
- le changement de flacon et la hausse des avis négatifs sont **simultanés**, ce qui ne prouve pas que l'un cause l'autre : la croissance des ventes en ligne et les ruptures de fin d'année touchent toutes les gammes en même temps (facteur commun) ; retenir le seul chiffre qui conforte son idée est un **biais de confirmation** (F08 § 5) ;
- **prudence** : les motifs sont ceux que déclarent les clients, un avis peut en citer un seul, les volumes d'avis varient d'une gamme à l'autre ; les écarts sont assez nets pour écarter le flacon comme cause principale, pas pour mesurer précisément la part de chaque cause.

**Les décisions de la fin d'année 2028** (0,5 pt) :
- **ne pas revenir à l'ancien flacon dès novembre** : la mesure coûterait trois mois et une ligne de conditionnement en pleine période des fêtes (M. PALUSSIÈRE), sans traiter la cause principale ; traiter plutôt le défaut de la **pompe** avec le fournisseur et contrôler les lots ;
- **sécuriser les références à risque** : repérer celles qui ont manqué en 2027 (59 références) et les meilleures ventes, relever leurs stocks de sécurité, avancer leur fabrication dans la limite des 10 semaines, revoir la prévision des promotions prévues ;
- **tenir la promesse de livraison** : capacité de préparation à l'entrepôt en novembre et décembre, délais affichés honnêtement, mise à jour automatique des stocks sur les places de marché (question 2.2) ;
- **suivre chaque semaine** les ruptures, les délais et les avis par motif pendant la période, pour réagir.

*2.3 b) – La méthode pour anticiper les ruptures*

**Trois méthodes** (0,5 pt) (F08 § 2) :
- l'**analyse descriptive** dit ce qui s'est passé : totaux, moyennes, répartitions, évolutions (les tableaux de l'annexe 2.3 en relèvent) ;
- l'**analyse exploratoire** cherche à comprendre pourquoi : elle croise les données selon plusieurs axes, compare des groupes, repère des motifs et des valeurs inattendues, et formule des explications à vérifier (c'est ce que fait la question a) ;
- l'**analyse prédictive** estime ce qui va se passer à partir des données passées : prévision des ventes d'une référence en tenant compte de la tendance, de la saisonnalité et des événements (promotions, lancements), score de risque de rupture ; on en interprète les résultats et la fiabilité, sans construire le modèle à l'examen.

**La recommandation** (0,5 pt) : anticiper les ruptures, c'est savoir **dès septembre** quelles références risquent de manquer en novembre et décembre, assez tôt pour que l'usine, qui arrête ses plans 10 semaines à l'avance, les fabrique : la question porte sur l'avenir, c'est donc une **analyse prédictive** : une prévision des ventes en ligne par référence et par semaine, comparée aux stocks et aux capacités, qui signale les références à risque. Elle s'appuie sur une **description** (ventes, ruptures passées) et sur une **exploration** (effet des promotions, des lancements, de la saisonnalité, profils des références qui manquent) qui en fixent les variables. Le calendrier doit être réaliste : pour la fin de 2028, il est trop tard pour construire la méthode, d'où les mesures simples de la question a) ; la prévision sera mise en place en 2029, testée sur les années passées, puis utilisée dès septembre 2029, et sa qualité suivie (écart entre ventes prévues et réalisées) pour l'améliorer. Elle aide la décision des équipes du marketing et de l'usine ; elle ne la remplace pas.

**Les données nécessaires** (0,5 pt) :
- l'**historique des ventes en ligne par référence et par jour** depuis 2021 pour le site et depuis 2023 pour PÉTALUNE, qui donne la tendance et la saisonnalité ;
- le **calendrier des promotions et des lancements**, aujourd'hui dans les tableurs du marketing, à structurer ;
- les **stocks de chaque jour** (logiciel de gestion de l'entrepôt), qui disent quand une référence était en rupture, et les **délais de fabrication et d'approvisionnement** (PGI), qui fixent l'horizon de la prévision ;
- la **fréquentation du site, les mises au panier et les paniers abandonnés**, qui signalent une demande non servie ;
- une **condition** : un **code produit commun** à toutes ces sources (référentiel de la question 2.1), sans lequel elles ne se rapprochent pas.

**Deux limites** (0,5 pt) parmi :
1. **Les ventes perdues ne sont pas observées** : pendant une rupture, l'historique enregistre zéro vente, pas la demande réelle ; une prévision tirée de ces données sous-estime les références qui ont manqué, celles-là mêmes qu'il faut protéger. Il faut corriger l'historique des périodes de rupture (paniers abandonnés, ventes des jours précédents).
2. **Les nouveautés et les changements de contexte** : une référence lancée dans l'année, les produits de PÉTALUNE (historique court, entrée dans le groupe), l'objectif de doubler les ventes en ligne ou la vente sur de nouvelles places de marché changent les comportements ; le passé ne s'extrapole pas sans précaution.
3. **Une prévision reste incertaine** : elle donne une fourchette, pas une certitude ; elle doit être confrontée au jugement du marketing et révisée chaque semaine.
4. **La qualité des données** : codes différents, calendrier des promotions incomplet, historique d'avant 2021 absent.

**Réponses tolérées**
- Autres constats (note moyenne encore élevée malgré la baisse, hausse des avis publiés, retours stables hors visage), s'ils rapprochent au moins deux informations et débouchent sur une conséquence.
- Appréciation formulée comme « affirmation non démontrée », si les chiffres sont mobilisés.
- Analyse prescriptive évoquée en prolongement (quantité à fabriquer recommandée), si la prédictive est bien le cœur de la réponse.
- Recommandation d'une analyse exploratoire préalable, puis prédictive, si l'anticipation est bien confiée à la prédictive.
- Apprentissage automatique cité comme une famille de méthodes possibles pour la prévision, sans développement.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — « le flacon a changé et les avis négatifs ont augmenté, donc le flacon est en cause ».
- *Lecture d'une seule gamme* (`JUR-T08`) — conclure sur le visage sans regarder les gammes sans nouveau flacon ni PÉTALUNE.
- *Extrapolation sans précaution* (`JUR-D06`) — prévoir 2028 en ajoutant un pourcentage à 2027, comme le tableur actuel.
- *Analyse descriptive ou exploratoire choisie pour anticiper* — elles expliquent le passé ; elles ne disent pas ce qui va manquer.
- *Science des données confondue avec la BI* (`ET-25`) — un tableau de bord des ruptures ne prévoit rien.
- *Développement d'un modèle ou calcul statistique* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive (et prescriptive en principe) | définitions | F08 § 2 | notion de cours |
| Biais de confirmation, facteur commun, corrélation et causalité, extrapolation | méthode | F08 § 5 et 7 | notion de cours |
| Qualité et rapprochement des sources | méthode | F08 § 4 ; F07 § 8.3 | notion de cours |

---

### 2.4 – Les données du Cercle OLMIRÈNE (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », monétisation des données d'un programme de fidélité analysée de façon critique (modèle économique, valeur, risques, éthique), au regard des principes du RGPD rappelés dans l'annexe 2.6 et du rôle du DPO et du registre. Limites : RGPD en principe, sans analyse juridique, sans qualification des fondements ni des rôles des parties, sans formalité ni sanction ; aucune valorisation financière des données ; aucun droit de la consommation ni des contrats.

**Annexes mobilisées** : annexe 2.4 (offre de TRAMÉLIS Médias : données détaillées mensuelles des 1,2 million de membres, profils pour des annonceurs tiers, adresses « transformées en codes », 900 k€ par an, exclusivité ; programme commun de VERLANDINE : adhésion distincte, totaux par gamme et par trimestre, référencement de PÉTALUNE ; note de la DPO : finalité de 2016, registre ; positions) ; annexe 2.6 (principes du RGPD, anonymisation et pseudonymisation, guide de l'autorité de contrôle sur la monétisation) ; annexe 1.1 (société à mission, comité de mission, 340 M€ de chiffre d'affaires, Cercle OLMIRÈNE).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Monétisation définie (directe, indirecte) ; offre de TRAMÉLIS Médias appréciée de façon critique : modèle économique (recette faible et exclusive), valeur périssable, risques de confiance et de réputation, contradiction avec la mission | 0,5 |
| 2 | Principes du RGPD appliqués à l'offre : finalité de 2016, réutilisation incompatible, loyauté et transparence, minimisation ; données codées pseudonymisées et non anonymes ; pas de cession de propriété ; DPO et registre | 0,5 |
| 3 | Programme commun de VERLANDINE apprécié : valorisation par partenariat, adhésion distincte et données limitées, cohérent avec la mission ; risques et points à encadrer | 0,5 |
| 4 | Recommandation argumentée : refus de l'offre de TRAMÉLIS Médias ; étude du programme commun sous conditions ; décision du comité de direction après avis de la DPO et du comité de mission ; valorisation interne à privilégier | 0,5 |

**Réponse attendue**

**L'offre de TRAMÉLIS Médias** (0,5 pt pour l'analyse économique et éthique, 0,5 pt pour les principes du RGPD) :

La **monétisation des données** consiste à tirer une valeur économique des données : **directement**, en les vendant ou en les louant à des tiers ; **indirectement**, en les utilisant pour mieux décider, mieux servir les clients ou créer des services, ou en les partageant avec des partenaires (F07 § 8.6). L'offre de TRAMÉLIS Médias est une monétisation directe ; elle doit être appréciée de façon critique :
- **un modèle économique faible** : 900 k€ par an représentent moins de 0,3 % du chiffre d'affaires d'OLMIRÈNE ; l'exclusivité de trois ans ferme toute autre option ; la recette n'est pas « sans aucun coût », comme le pense M. SAURVELLE : elle met en jeu la relation avec 1,2 million de clients ;
- **une valeur périssable et fragile** : la valeur des données tient à la confiance des membres qui les fournissent ; des membres qui recevraient des publicités de voyages « parce qu'ils ont acheté une crème » (M. QUERBANE) quitteraient le programme et n'en fourniraient plus ;
- **des risques** de réputation et de confiance pour une marque de soin, de perte de maîtrise (les données partent chaque mois vers un tiers, qui en fait des profils pour d'autres annonceurs, y compris des marques concurrentes), de dépendance à un acheteur unique ;
- **l'éthique et la mission** : la société à mission s'est engagée à « prendre soin des personnes » (Mme GIRVELLE) ; vendre ce que les membres lui ont confié contredirait ses engagements ; le comité de mission demande à être consulté.

Au regard des **principes du RGPD** (annexe 2.6, en principe) :
- **finalité** : les membres ont confié leurs données en 2016 « pour gérer leurs points et recevoir les offres d'OLMIRÈNE » ; leur transmission à une régie pour cibler les publicités d'annonceurs tiers est une finalité nouvelle, sans rapport avec celle qui leur a été annoncée : elle n'est pas compatible ;
- **loyauté et transparence** : aucune transmission à des tiers n'a été annoncée aux membres ;
- **minimisation** : l'offre porte sur l'historique complet des achats, chaque mois, de tous les membres ;
- **anonymat contesté** : une adresse électronique transformée en code reste une donnée personnelle : c'est une **pseudonymisation**, pas une anonymisation, puisqu'il suffit de disposer de la même adresse pour reconnaître la personne (annexe 2.6 ; note de la DPO) ; l'argument de TRAMÉLIS Médias ne tient pas ;
- **pas de vente de propriété** : selon l'autorité de contrôle, on ne cède pas la propriété de données personnelles et l'on ne renonce pas à ses droits sur elles ; les données des membres ne sont pas un stock à vendre ;
- **gouvernance** : la DPO doit être consultée avant toute décision (F15 § 1) ; le registre des traitements décrit le programme avec sa seule finalité de fidélité : toute nouvelle utilisation y serait inscrite après examen (F15 § 2). Aucune analyse juridique n'est attendue au-delà de ces principes.

**Le programme commun de VERLANDINE** (0,5 pt) : c'est une **valorisation par partenariat**, plus indirecte :
- *atouts* : la participation repose sur une **adhésion distincte** des membres, qui choisissent en connaissance de cause ; les données échangées sont **limitées** (totaux d'achats par gamme et par trimestre, pour les seuls membres volontaires), ce qui respecte la minimisation ; elles restent individuelles, donc des données personnelles ; la valeur est commerciale et durable (points communs, fidélisation, 150 magasins ouverts à PÉTALUNE, ce qui sert l'intégration de PÉTALUNE et l'objectif de développement d'« OLMIRÈNE 2032 ») ; il est compatible avec la mission ;
- *points à encadrer* : une information claire des membres sur ce qui est partagé et avec qui ; une convention écrite avec VERLANDINE sur les données échangées, leur usage, leur sécurité et la fin du partenariat ; l'interdiction de toute revente ou de tout usage publicitaire pour des tiers ; la dépendance commerciale à un distributeur.

**La recommandation** (0,5 pt) :
- **refuser l'offre de TRAMÉLIS Médias** : la recette est faible au regard des risques ; la finalité est incompatible avec celle annoncée aux membres ; les données codées ne sont pas anonymes ; l'offre contredit la mission ;
- **étudier le programme commun de VERLANDINE sous conditions** : adhésion distincte et révocable, information claire, données limitées aux totaux par gamme et par trimestre (qui restent des données personnelles des membres), convention écrite, avis préalable de la DPO et inscription au registre, présentation au comité de mission ; puis décision du comité de direction ;
- **privilégier la valorisation interne** des données du Cercle, dans la finalité annoncée aux membres : offres plus pertinentes, connaissance de la demande par gamme et par période (utile aussi pour anticiper les ruptures, question 2.3) ;
- **instaurer une règle** : toute nouvelle utilisation des données des clients est examinée par la DPO et décidée par le comité de direction, après avis du comité de mission quand elle touche ses engagements.

**Réponses tolérées**
- Refus des deux propositions, si le refus du programme commun est argumenté (dépendance, complexité) et la valorisation interne proposée.
- Contre-proposition à TRAMÉLIS Médias limitée à des statistiques agrégées sur les ventes, sans donnée individuelle, si le candidat en montre l'intérêt limité et l'avis préalable de la DPO.
- Rôle d'un administrateur des données (CDO) évoqué pour instruire les projets de valorisation, présenté comme un choix d'organisation.

**Erreurs fréquentes**
- *Monétisation présentée sans regard critique* — accepter 900 k€ comme « une recette sans coût ».
- *Pseudonymisation confondue avec l'anonymisation* — reprendre l'argument « les adresses sont codées, donc les données sont anonymes ».
- *« Les données appartiennent à l'entreprise »* — pour des données personnelles, c'est faux (F07 § 10).
- *Analyse juridique* — fondements des traitements, droits des membres, sanctions, droit des contrats : non demandés, exclus par l'énoncé et relevant de l'UE 1.
- *DPO présentée comme décisionnaire ou confondue avec le RSSI* (`ET-29`) — elle conseille et contrôle ; la décision appartient à la direction.
- *Valorisation financière des données* — chiffrer la « valeur » du fichier des membres : non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : finalités, compatibilité des réutilisations, loyauté et transparence, minimisation, registre, DPO, en principe | `rgpd` ; F15 § 1 et 2 ; annexe 2.6 | en vigueur |
| Autorité de contrôle française, « L'anonymisation de données personnelles » (19/05/2020) | anonymisation irréversible ; données pseudonymisées = données personnelles | `cnil_anonymisation_2020` ; F07 § 8.6 ; annexe 2.6 | publié |
| Autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? » (17/11/2025) | pas de cession de propriété ; refus d'environ un tiers des personnes de vendre leurs données | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.6 | publié |
| Monétisation directe et indirecte, valeur d'usage, limites économiques et éthiques | définitions et approche critique | F07 § 8.6 | notion de cours |

---

### 2.5 – Les coûts du système d'information et leur refacturation (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », centre de coûts et centre de services, refacturation interne et inducteurs présentés dans leur principe et appliqués à un groupe qui vient d'acquérir une entreprise, interprétation du ratio des dépenses du SI rapportées au chiffre d'affaires face à un repère fictif. Limites : aucun montant à calculer, aucune analyse d'écarts, aucun coût complet de produit ni de projet, aucun prix de cession interne, aucune règle comptable ni fiscale.

**Annexes mobilisées** : annexe 2.5 (dépenses du SI 2027 par nature, 85 % pour l'existant et 15 % pour les projets, abonnements hors SI de PÉTALUNE et de la filiale canadienne, ratio de 2,5 % et repère de 3,5 % ; répartition au prorata du chiffre d'affaires ; mesures de l'usage de janvier à septembre 2028 ; positions) ; annexe 1.1 (340 M€, 8,5 M€, DSI de 36 personnes, PGI de 2014, logiciel de gestion des formules de 2006, PÉTALUNE en logiciels loués) ; annexe 2.1 (projet de référentiel des produits).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Fondamentaux présentés : objet du contrôle de gestion du SI, centre de coûts et centre de services, refacturation interne, inducteurs, coûts directs et indirects | 0,5 |
| 2 | Répartition actuelle appréciée par les mesures de l'usage : simple mais sans lien avec la consommation (PÉTALUNE : aucun utilisateur du PGI, 6 % des coûts ; filiale canadienne), opaque, sans effet sur les comportements | 0,5 |
| 3 | Refacturation proposée : catalogue de services, trois inducteurs reliés aux services (utilisateurs du PGI, comptes gérés ou demandes d'assistance, commandes du site), coûts communs par une clé simple, tarifs connus à l'avance, revue annuelle | 0,5 |
| 4 | Ratio interprété : 2,5 % contre 3,5 % ; ratio de cadrage et non objectif ; périmètre incomplet, 85 % pour l'existant, applications anciennes, besoins d'« OLMIRÈNE 2032 » ; conclusion sur un possible sous-investissement | 0,5 |

**Réponse attendue**

**Les fondamentaux** (0,5 pt) (F09 § 2) : le **contrôle de gestion appliqué au système d'information** rend la dépense numérique lisible et la relie à la valeur qu'elle produit : combien coûte le SI, à qui il sert, ce qu'il apporte. La DSI peut être :
- un **centre de coûts** : elle reçoit un budget et ses dépenses ne sont pas refacturées ; c'est simple, mais les utilisateurs ne voient pas ce que coûtent leurs demandes ;
- un **centre de services** : elle **refacture** à ses clients internes les services qu'elle leur rend, à un coût fixé à l'avance ; c'est ce que demande Mme CARBOUNEL (« ce que nous fournissons, service par service »).
La **refacturation interne** impute les coûts du SI aux entités qui les consomment ; elle s'appuie sur des **inducteurs**, c'est-à-dire des grandeurs mesurables qui expliquent la consommation d'un service (nombre d'utilisateurs, de comptes, de demandes d'assistance, de commandes) ; les **coûts directs** se rattachent à un service, les **coûts indirects** (réseau, sécurité, gouvernance) sont communs et répartis par une clé simple.

**La répartition actuelle** (0,5 pt) :
- *ses atouts* : une clé simple, stable, facile à calculer, que M. SAURVELLE juge « incontestable » ;
- *ses limites* : elle est **sans lien avec la consommation**. PÉTALUNE, qui n'a aucun utilisateur du PGI et aucune commande sur le site d'OLMIRÈNE, supporte 6 % des coûts (510 k€) en plus de ses propres abonnements ; la filiale canadienne, avec 5 utilisateurs du PGI sur 675, une centaine de demandes d'assistance sur 8 300 et aucune commande sur le site, en supporte 4 % ; à l'inverse, OLMIRÈNE consomme près de neuf dixièmes de chaque service pour 80 % de la charge. La facture d'une entité augmente avec son chiffre d'affaires, même si son usage diminue (filiale canadienne) ;
- *ses effets* : elle est **contestée** (fondateurs de PÉTALUNE, filiales), **opaque** (personne ne comprend ce qu'il paie) et **sans effet sur les comportements** : une entité n'a aucun intérêt à consommer moins ou mieux ; elle nourrit l'idée que la DSI est une dépense, et pousse les entités à souscrire leurs propres logiciels (filiale canadienne, PÉTALUNE).

**La refacturation proposée** (0,5 pt) :
- un **catalogue de services** de la DSI, chacun avec son contenu, son niveau de service et son tarif annuel, fixé à l'avance à partir des coûts prévus (coût standard) et connu de chaque entité au moment de son budget ;
- **trois inducteurs**, reliés aux services qu'ils expliquent :
  - le **nombre d'utilisateurs du PGI** pour le service « PGI » (licences, maintenance, exploitation) : PÉTALUNE ne paie rien tant qu'elle ne l'utilise pas ;
  - le **nombre de comptes gérés** (postes et messageries) pour le service « poste de travail et messagerie », ou le **nombre de demandes d'assistance** pour l'assistance : PÉTALUNE paie ses 70 comptes et son assistance ;
  - le **nombre de commandes passées sur le site marchand** pour le service « commerce en ligne » : seules les filiales espagnole et italienne, dont les pays sont livrés par le site, le supportent ;
- les **coûts communs** (sécurité, réseau, gouvernance, projets du groupe comme le référentiel des produits) répartis par une clé simple et expliquée (chiffre d'affaires ou effectif), présentée à part ;
- une **revue annuelle** du catalogue et des tarifs avec les entités, et un compte rendu à chacune de ce qu'elle a consommé.
Le système reste simple : quelques services, peu d'inducteurs, faciles à mesurer ; une refacturation trop fine coûterait plus qu'elle ne rapporte. Aucun prix de cession interne n'est à fixer et la refacturation n'a pas d'objectif fiscal ni comptable ici.

**Le ratio des dépenses du SI rapportées au chiffre d'affaires** (0,5 pt) :
- c'est un **ratio de cadrage**, à lire avec prudence et non un objectif : 2,5 % pour OLMIRÈNE contre 3,5 % pour le repère sectoriel fictif ; dépenser moins que le secteur **n'est pas en soi une bonne nouvelle** ;
- son **périmètre est incomplet** : les abonnements de PÉTALUNE et de la filiale canadienne (environ 350 k€) n'y figurent pas, ni le temps des équipes passé à ressaisir (questions 2.1 et 2.2), qui est un coût caché du SI ;
- sa **structure** compte davantage que son niveau : 85 % des dépenses font fonctionner l'existant et 15 % seulement financent des projets, alors que le PGI date de 2014, le logiciel de gestion des formules de 2006, et qu'« OLMIRÈNE 2032 » demande d'intégrer PÉTALUNE, de doubler les ventes en ligne et de développer l'export ;
- *conclusion* : le niveau inférieur au repère signale plutôt un **risque de sous-investissement** qu'une performance ; il ne faut ni viser 3,5 % mécaniquement ni se féliciter de 2,5 %, mais relier les dépenses aux projets d'« OLMIRÈNE 2032 » et suivre la part consacrée aux projets.

**Réponses tolérées**
- Demandes d'assistance et comptes gérés retenus comme deux inducteurs distincts, à la place des commandes du site, si chacun est relié à un service.
- Maintien d'une clé de chiffre d'affaires pour les seuls coûts communs, si les services consommés sont refacturés par inducteurs.
- Méthode des coûts à base d'activités citée en principe pour fonder les tarifs, sans calcul.
- Centre de profit évoqué et écarté (la DSI ne vend pas à l'extérieur).

**Erreurs fréquentes**
- *Montants refacturés calculés* — non demandés ; le raisonnement porte sur le principe et les inducteurs.
- *Analyse d'écarts budgétaires ou prix de cession interne* — hors programme de l'UE 5 (UE 3).
- *Ratio lu comme un objectif* — « 2,5 % < 3,5 %, donc la DSI est performante » ; c'est un ratio de cadrage, à lire (F09 § 2).
- *Inducteur sans lien avec le service refacturé* — refacturer le PGI au nombre de commandes du site.
- *Indicateurs de coûts dans une logique fermée* (`JUR-A03`) — oublier les coûts cachés et les abonnements hors SI.
- *Règle comptable ou fiscale de la refacturation* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : centre de coûts, centre de services, refacturation interne, inducteurs, coûts directs, indirects et cachés | définitions et méthode | F09 § 2 | notion de cours |
| Ratio des dépenses du SI rapportées au chiffre d'affaires, repère sectoriel fictif | lecture et interprétation | F09 § 2 et 7 | notion de cours |
