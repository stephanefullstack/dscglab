# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 128 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 7, interopérabilité ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.4, cycle de vie ; § 8.5, Data Act ; § 8.6, valeur des données et donnée comme actif ; § 10, pièges), F08 décisionnel et visualisation (§ 1, chaîne de traitement ; § 2, méthodes d'analyse ; § 3, tableau de bord et indicateurs ; § 7, pièges, dont corrélation et causalité), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI ; § 4, indicateurs à cinq champs ; § 7, pièges), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, indicateurs, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les échanges avec les constructeurs, les organismes de financement et les plateformes d'annonces | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 3,5 |
| 2.2 Le taux de fidélisation à l'atelier | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | 4 |
| 2.3 Le patrimoine de données du groupe | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques | 2,5 |
| 2.4 Les coûts du système d'information | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2 |
| **Dossier 2 – Organiser, analyser et protéger les données et maîtriser les coûts du SI** |  | **12** |

Répartition indicative : connaissances (format d'échange structuré, interface de programmation, format ouvert, niveaux d'interopérabilité, chaîne de traitement des données, corrélation et causalité, patrimoine immatériel, valeur d'usage et valeur d'échange, structure des dépenses du SI, ratio des dépenses du SI au chiffre d'affaires, indicateur à cinq champs) environ 3 points (l'item 2.1-1, la moitié des items 2.1-3, 2.2-1, 2.2-5 et 2.3-1, et le quart des items 2.3-2, 2.4-1 et 2.4-3) ; analyse des annexes et recommandations environ 9 points, soit 75 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les échanges avec les constructeurs, les organismes de financement et les plateformes d'annonces (3,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », rôle des formats structurés, des interfaces de programmation et des formats ouverts, choix d'un standard adapté à un échange, conditions organisationnelles de l'interopérabilité. Limites : aucun modèle de données, aucune requête, aucun schéma XML ou JSON à écrire, aucun détail technique des échanges, aucun produit du marché ; ni cartographie du SI ni architecture cible, ni analyse des contrats de financement, ni risque de fraude aux financements.

**Annexes mobilisées** : annexe 2.1 (quatre échanges : 14 000 commandes saisies dans les portails puis ressaisies, 700 écarts, interface proposée par les constructeurs A et B et inutilisée ; 10 000 demandes de financement, interface documentée de FINELVA reliée au seul logiciel n° 1, dossiers numérisés envoyés par courriel à BELCAURE Finance, 1 200 dossiers incomplets, deux heures contre trois jours ; annonces par fichier XML nocturne, deux structures de fichier, véhicules vendus encore en ligne deux jours, 300 appels par mois, 150 prix erronés, passage d'AUTONELLE à une interface au 1er octobre 2029 ; 40 000 alertes des véhicules connectés dans deux formats propres ; nouvelle version de l'interface de FINELVA, 400 demandes ressaisies, raccordement non documenté, identifiant partagé) ; annexe 2.5 (interopérabilité, DAMA-DMBOK, RGPD, Data Act) ; annexe 1.1 (applications du groupe, plan « BRESCALIN 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Format d'échange structuré (XML), interface de programmation (API) et format ouvert présentés, chacun avec son intérêt et une illustration tirée de l'annexe 2.1 | 1 |
| 2 | Trois des quatre échanges analysés : difficultés appuyées sur l'annexe 2.1 et standard d'échange adapté, justifié (0,5 par échange) | 1,5 |
| 3 | Deux conditions d'interopérabilité durable, appliquées au cas (documentation et responsable de chaque échange, gestion des versions, sécurité des accès, règles communes de codification) (0,5 chacune) | 1 |

**Réponse attendue**

**Les trois notions** (1 pt) (F07 § 7 ; annexe 2.5). L'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; les standards d'échange en sont le socle technique :
- un **format d'échange structuré**, tel que **XML**, décrit chaque donnée par une balise et la range dans une structure hiérarchique définie à l'avance (par un schéma), si bien qu'une application peut lire le fichier sans ressaisie et contrôler qu'il est complet ; transmis sous forme de fichier, il sert aux **échanges par lots**, à intervalles réguliers (le fichier des annonces déposé chaque nuit) ; c'est le mode d'échange par fichier, et non le format, qui empêche l'information de circuler à l'instant, puisqu'une interface de programmation peut aussi transmettre des données en XML ; JSON, plus léger, joue le même rôle, notamment avec les interfaces de programmation ;
- une **interface de programmation (API)** est un point d'accès qu'une application ouvre à d'autres pour leur permettre de lire ou d'envoyer des données, ou de déclencher un traitement, selon un **contrat publié** (données attendues, réponses, versions, droits d'accès) ; l'échange se fait **à l'événement**, sans fichier ni intervention humaine : la demande de financement transmise à FINELVA reçoit une réponse en deux heures environ ;
- un **format ouvert** est un format dont la **spécification est publique** et utilisable par tous, sans dépendance à un éditeur ni à un partenaire ; il garantit que les données restent lisibles par n'importe quel partenaire et dans la durée, à l'inverse du format propre au constructeur A ; une structure de fichier propre à une seule plateforme (AUTONELLE), même en XML, oblige en outre à produire un fichier par partenaire.

Ces standards règlent la forme de l'échange (interopérabilité technique et syntaxique) ; ils ne suffisent pas sans un sens partagé des données (codes des modèles, des options, du statut « vendu ») et sans règles d'organisation (responsables, versions, accès).

**Trois des quatre échanges** (1,5 pt) :

| Échange | Difficultés (annexe 2.1) | Standard adapté et justification |
|---|---|---|
| **Commandes de véhicules neufs** | chaque commande est saisie deux fois (14 000 en 2028), les confirmations et les dates de livraison sont recopiées ; 700 écarts (5 %) entre le portail et le logiciel, découverts à la livraison ou à la facturation ; les portails changent de version plusieurs fois par an | utiliser l'**interface de programmation** que proposent déjà les constructeurs A et B : la commande saisie une seule fois est transmise au constructeur, et la confirmation et la date de livraison reviennent automatiquement dans le logiciel de la concession ; les écarts disparaissent avec la ressaisie. Pour C et D, demander au moins un **fichier structuré** des confirmations, en attendant une interface. Le groupe dépend du contrat de l'interface fixé par chaque constructeur : il doit en suivre les versions |
| **Demandes de financement** | deux façons opposées d'échanger : FINELVA expose une interface documentée, mais seules les concessions de la marque A y sont reliées, les autres ressaisissent sur l'extranet ; BELCAURE Finance reçoit des documents numérisés par courriel, non structurés, qu'il faut relire et ressaisir : 30 % de dossiers incomplets, trois jours de délai contre deux heures ; des copies de pièces d'identité circulent par simple courriel | **étendre l'interface de FINELVA** aux logiciels n° 2 et n° 3 (ou la raccorder une seule fois au groupe), puisqu'elle est documentée et donne une réponse en deux heures ; demander à BELCAURE Finance une **interface de programmation** ou, à défaut, une transmission **structurée** (formulaire de données structurées, pièces déposées dans un espace d'échange protégé), avec un **contrôle de complétude** avant envoi, qui réduit les 30 % de dossiers incomplets ; les données personnelles des clients ne transitent plus par simple courriel (RGPD, en principe : sécurité adaptée ; annexe 2.5) |
| **Annonces des véhicules d'occasion** | le fichier XML n'est produit qu'une fois par nuit, à partir de deux sources qui ne concordent pas (tableur du stock commun et logiciels) : véhicules vendus encore en ligne jusqu'à deux jours (300 appels par mois), 150 prix erronés ; deux structures de fichier à tenir ; AUTONELLE n'acceptera plus de fichier au 1er octobre 2029 | d'abord **une seule source** du stock et des prix (le site des véhicules d'occasion, alimenté sans tableur parallèle) ; puis une transmission **à l'événement par interface de programmation** : obligatoire pour AUTONELLE à l'échéance, à proposer à ROULAVIA et OCCAMIRA, afin qu'une vente retire l'annonce dans l'heure ; le fichier XML, déjà standard et commun à deux plateformes, reste acceptable tant qu'une plateforme n'a pas d'interface, à condition d'être produit plus souvent qu'une fois par nuit |
| **Alertes des véhicules connectés** | deux formats propres à chaque constructeur, l'un par fichier, l'autre en consultation sur portail et export en tableur ; 40 000 alertes lues à la main, quand les réceptionnaires en ont le temps ; aucune n'arrive dans les logiciels de concession | demander aux constructeurs A et B une **interface de programmation** ou au moins un **format structuré ouvert et documenté**, commun aux deux, pour que les alertes alimentent automatiquement la prise de rendez-vous de l'atelier ; le Data Act (annexe 2.5, en principe) permet à l'utilisateur d'un produit connecté de demander la transmission des données générées par son usage à un tiers de son choix, ce qui peut appuyer, avec l'accord de l'utilisateur du véhicule (son propriétaire ou son locataire), la demande du groupe ; seules les données utiles au rendez-vous sont reçues (RGPD, en principe) |

**Deux conditions d'interopérabilité durable** (1 pt) parmi (F07 § 7 ; annexe 2.5 ; DAMA-DMBOK, domaine de l'intégration et de l'interopérabilité) :
1. **Documenter chaque échange et lui donner un responsable** : tenir la liste des échanges (partenaire, données, format, fréquence, responsable métier, responsable technique, contact chez le partenaire) et la documentation de chaque raccordement ; le raccordement à FINELVA ne doit plus être connu du seul technicien d'ORBELTIS.
2. **Gérer les versions** : suivre les annonces de nouvelles versions des partenaires (FINELVA a prévenu six mois à l'avance, AUTONELLE change au 1er octobre 2029, les portails changent plusieurs fois par an), planifier l'adaptation, tester avant l'arrêt de l'ancienne version et prévoir une période de coexistence ; les 400 demandes ressaisies de 2028 venaient d'un préavis non exploité.
3. **Sécuriser les accès** : un identifiant par application ou par utilisateur, et non un identifiant et un mot de passe partagés par toutes les concessions de la marque A ; des droits limités aux données nécessaires, retirés au départ d'une personne ; des transmissions protégées pour les données personnelles (pièces d'identité, justificatifs), conformément au principe de sécurité du RGPD.
4. **Convenir de règles communes** avec chaque partenaire : codification partagée (modèles, options, statut « réservé » ou « vendu »), définition des données échangées, interlocuteurs désignés, traitement des anomalies ; c'est la dimension organisationnelle et sémantique de l'interopérabilité.

**Réponses tolérées**
- JSON présenté à la place ou à côté de XML comme format d'échange structuré, s'il est expliqué.
- Échange de données informatisé cité pour les commandes aux constructeurs, s'il est présenté comme un échange structuré entre entreprises selon une norme commune.
- Analyse des quatre échanges : les trois meilleures sont retenues.
- Point d'échange commun du groupe (une seule interface vers chaque partenaire, quel que soit le logiciel de concession) proposé, s'il n'est pas développé en architecture cible.
- Engagement de niveau de service du partenaire sur son interface (disponibilité, préavis des versions) proposé comme condition, sans analyse juridique.

**Erreurs fréquentes**
- *Interopérabilité réduite à sa dimension technique* (`ET-36`) — choisir un format sans responsable, sans gestion des versions ni règles communes.
- *Détail technique des échanges, schéma XML ou JSON écrit* (`JUR-T07`) — non demandé.
- *Format ouvert confondu avec un fichier lisible par tous* — un dossier numérisé en image se lit à l'écran, mais il n'est ni structuré ni exploitable par une application.
- *Interface de programmation présentée comme un logiciel à acheter* — c'est un point d'accès défini par un contrat publié.
- *Proposer de quitter les portails ou de changer de partenaires* — les portails sont imposés par les constructeurs et la question porte sur les standards d'échange.
- *Hors sujet vers la cartographie du SI, l'architecture cible ou la détection de la fraude aux financements* — non demandés.
- *Définitions sans illustration tirée de l'annexe* (`JUR-T01`) — morceau de cours.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité, formats structurés, interfaces de programmation, formats ouverts | définitions, niveaux technique, syntaxique, sémantique et organisationnel | F07 § 7 ; annexe 2.5 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | domaine de l'intégration et de l'interopérabilité | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès de l'utilisateur aux données de son produit connecté et transmission à un tiers, en principe | `data_act` ; F07 § 8.5 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | minimisation et sécurité des données personnelles échangées, en principe | `rgpd` ; annexe 2.5 | en vigueur |

---

### 2.2 – Le taux de fidélisation à l'atelier (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », chaîne appliquée à un indicateur de l'après-vente, nettoyage décrit et non exécuté (doublons, formats, catégories mêlées, données mal rattachées), règles de calcul écrites, restitution par concession ; lecture critique d'une corrélation. Limites : aucun calcul statistique, aucune requête, aucune manipulation d'un outil, aucun produit du marché ; ni tableau de bord ESG, ni outil décisionnel à choisir.

**Annexes mobilisées** : annexe 2.2 (demande de M. MONTARGUEL : clients ayant acheté en 2025, revenus à l'atelier en 2027 ou en 2028, par concession, comité des associés de juin 2029 puis chaque trimestre ; données dans trois logiciels, chaque concession ne voit que ses clients ; essai de deux concessions : 1 800 et 1 500 véhicules vendus, 30 % et 5 % de flottes, 40 % et 10 % de contrats d'entretien, unité comptée, rapprochement et garanties traités différemment, 62 % et 31 % ; fiches en double, 10 % et 15 % ; plaques sous deux formats ; numéro de série sur toutes les ventes et 70 % des ordres de réparation ; flottes mêlées aux particuliers ; position de M. DUBREUVAL) ; annexe 1.1 (douze concessions, trois logiciels, plan « BRESCALIN 2032 » : développer l'après-vente).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de traitement présentée comme une démarche (cinq étapes, règles écrites, responsables) ; collecte appliquée au cas : ventes de 2025 et ordres de réparation de 2027 et 2028 des trois logiciels, interventions sous garantie comprises, douze concessions | 0,5 |
| 2 | Nettoyage : trois anomalies de l'annexe 2.2, chacune avec son effet sur le taux et son traitement (0,5 par anomalie) | 1,5 |
| 3 | Structuration : identifiant unique du client et du véhicule (numéro de série), règles de calcul écrites et communes (population, unité comptée, retour, garanties, flottes à part), base commune aux trois logiciels | 0,5 |
| 4 | Analyse et restitution : taux par concession, comparé à la moyenne du groupe, ventilé (particuliers et flottes, neufs et occasion, marques), commenté au comité des associés chaque trimestre ; indicateur défini par écrit et joint à la restitution (formule, population, source, fréquence) | 0,5 |
| 5 | Affirmation de M. DUBREUVAL : corrélation et causalité distinguées ; au moins deux facteurs qui expliquent l'écart sans les contrats (méthodes de calcul différentes, flottes, marques, choix des clients qui souscrivent) ; vérification proposée (comparer, après nettoyage et dans une même concession, les clients avec et sans contrat, de profil comparable, sur plusieurs années) | 1 |

**Réponse attendue**

**La chaîne de traitement et la collecte** (0,5 pt) (F08 § 1). La **chaîne de traitement des données** est la démarche qui transforme des données dispersées en une information fiable pour décider : **collecte** des données sources, **nettoyage**, **structuration** (rapprochement et chargement dans une base organisée pour l'analyse), **analyse**, **restitution**. Ce n'est pas un outil : chaque étape a des règles écrites et un responsable. Ici, M. MONTARGUEL est le propriétaire de l'indicateur (il en fixe la définition), Mme PERMONTEL conduit le calcul, le service des SI organise les extractions.
- **Collecte** : extraire, à la même date et selon les mêmes règles dans les **trois logiciels**, les factures de vente de 2025 (véhicules neufs et d'occasion, avec le numéro de série) et **tous** les ordres de réparation de 2027 et 2028 des **douze concessions**, interventions sous garantie comprises, et non ceux de la seule concession vendeuse ; seules les données nécessaires sont reprises (identifiant du client, type de client, véhicule, dates, nature de l'intervention, existence d'un contrat d'entretien), en application du principe de minimisation du RGPD.

**Le nettoyage : trois anomalies** (1,5 pt) parmi :

| Anomalie (annexe 2.2) | Effet sur le taux | Traitement |
|---|---|---|
| **Fiches clients en double** (10 % dans la concession 1, 15 % dans la concession 8), créées à la vente puis à l'atelier avec une orthographe ou une adresse différente | un client revenu à l'atelier sous une autre fiche n'est pas reconnu : le taux est **sous-estimé** | rapprocher les fiches (nom normalisé, adresse, téléphone, véhicule), **fusionner** les doublons sous un identifiant unique au lieu de les supprimer ; corriger à la source : rechercher le client avant de créer une fiche |
| **Plaques sous deux formats** (« AB-123-CD » ou « AB123CD ») | le rapprochement par la plaque (concession 8) échoue pour une partie des véhicules : taux **sous-estimé** | normaliser le format avant tout rapprochement (majuscules, sans tirets) et rapprocher de préférence par le **numéro de série**, présent sur toutes les factures de vente ; rendre sa saisie obligatoire à la réception de l'atelier (70 % des ordres seulement) |
| **Flottes mêlées aux particuliers** (30 % des ventes de la concession 1, 5 % de la concession 8 ; une entreprise de 40 véhicules compte pour 1 ou pour 40) | la concession 1 compte chaque véhicule, mais rapproche les ventes et les interventions par le numéro de client : il suffit qu'un véhicule d'une flotte revienne pour que tous les véhicules de l'entreprise, qui partagent ce numéro, soient comptés comme revenus, d'où un taux **gonflé** ; la concession 8 compte la même flotte comme un seul client : les deux taux ne portent pas sur la même population | marquer le type de client (particulier, entreprise) et présenter les flottes à part ; fixer une seule unité de compte pour tout le groupe |
| **Interventions sous garantie facturées au constructeur** (comptées dans la concession 1, pas dans la concession 8) | un client venu pour une intervention sous garantie n'apparaît pas comme revenu : taux **sous-estimé** là où elles sont exclues | rattacher l'ordre de réparation au **véhicule** (numéro de série) et au client qui l'utilise, et non au payeur ; compter la visite comme un retour |
| **Client entretenu dans une autre concession du groupe**, inconnu de celle-ci | un client fidèle au groupe paraît perdu | rapprocher au niveau du groupe, sur les douze ateliers |

**La structuration** (0,5 pt) :
- un **identifiant unique du client** pour le groupe, avec une table de correspondance des numéros de client des trois logiciels, et le **numéro de série** comme identifiant du véhicule ;
- des **règles de calcul écrites et communes** (fiche de définition de l'indicateur) : population (acheteurs d'un véhicule neuf ou d'occasion en 2025 dans l'une des douze concessions, particuliers et entreprises distingués) ; unité comptée (le client pour les particuliers, le véhicule pour les flottes, par exemple, mais la même partout) ; retour (au moins un ordre de réparation, payant ou sous garantie, dans n'importe quel atelier du groupe en 2027 ou en 2028) ;
- une **base commune** de l'après-vente, alimentée chaque mois par les extractions des trois logiciels et historisée, où le taux est calculé une seule fois pour toutes les concessions.

**L'analyse et la restitution** (0,5 pt) (F08 § 2 et 3) :
- **analyse descriptive** : taux par concession, comparé à la moyenne du groupe, puis ventilé par marque, par type de client (particuliers, flottes), par véhicule neuf ou d'occasion, et selon l'existence d'un contrat d'entretien ; repérer où vont les clients (autre concession du groupe, perte) ;
- **restitution** : un tableau d'une page pour le comité des associés, présenté en juin 2029 puis chaque trimestre : taux par concession, évolution, commentaire et action décidée ; la définition de l'indicateur est jointe pour que chaque associé lise le même chiffre (fiche de l'indicateur donnée à titre de modèle : la cible et l'axe ne sont pas exigés) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de fidélisation à l'atelier | clients ayant acheté un véhicule neuf ou d'occasion en année N dans une concession du groupe et revenus au moins une fois dans un atelier du groupe en N+2 ou N+3, interventions sous garantie comprises / clients ayant acheté un véhicule en N ; particuliers et flottes présentés séparément | base commune alimentée par les trois logiciels (factures de vente, ordres de réparation, interventions sous garantie), identifiant unique du client, numéro de série | trimestrielle, en cumul sur la période d'observation de la cohorte | + 5 points d'ici 2031 par rapport à la première mesure fiable de juin 2029, pour chaque concession | client |

**L'affirmation de M. DUBREUVAL** (1 pt) (F08 § 7 ; `erreurs_types.md`). Une **corrélation** constate que deux grandeurs varient ensemble ; une **causalité** suppose de montrer que l'une produit l'autre, toutes choses égales par ailleurs. Ici, même la corrélation n'est pas établie :
- **les deux taux ne sont pas comparables** : la concession 1 a compté les véhicules, y compris ceux des flottes, rapproché par le numéro de client et compté les garanties ; la concession 8 a compté les fiches, rapproché par la plaque et exclu les garanties. Une partie de l'écart, peut-être la totalité, vient de la mesure ;
- **d'autres facteurs expliquent l'écart** : 30 % de flottes contre 5 % (dans la concession 1, les véhicules d'une flotte sont comptés un par un mais rapprochés par le numéro de client de l'entreprise : un seul retour suffit à les compter tous), deux marques et deux clientèles différentes ;
- **le sens de la relation est incertain** : les acheteurs qui souscrivent un contrat d'entretien sont souvent ceux qui comptaient déjà revenir ; le contrat peut être une conséquence de la fidélité autant que sa cause ;
- **deux concessions** ne permettent pas de généraliser au groupe.

**Comment la vérifier** : après nettoyage et avec les règles communes, comparer **dans chaque concession** le taux des acheteurs **avec** contrat et celui des acheteurs **sans** contrat, à profil comparable (particuliers seulement, même marque, véhicule neuf ou d'occasion, même ancienneté du véhicule) ; observer plusieurs cohortes ; au besoin, proposer le contrat à une partie des acheteurs d'une période et comparer leur retour à celui des autres. La décision de faire vendre davantage de contrats dans toutes les concessions attend ce résultat.

**Réponses tolérées**
- Étapes nommées autrement (extraction, transformation et chargement ; stockage dans un entrepôt ou un magasin de données de l'après-vente), si les cinq fonctions de la chaîne y figurent.
- Unité comptée différente (le véhicule partout, ou le client partout), si elle est la même dans tout le groupe et si les flottes sont présentées à part.
- Exclusion des flottes de l'indicateur, suivies par un indicateur distinct, si elle est justifiée.
- Cible exprimée autrement (seuil d'alerte par concession, niveau fixé après la première mesure), si elle est datée et justifiée.
- Vérification par la comparaison de concessions de même marque et de même taille, à méthodes identiques, si les flottes sont mises à part.

**Erreurs fréquentes**
- *Chaîne de traitement réduite à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'acheter un outil de tableaux de bord ».
- *Corrélation présentée comme causalité* (`ET-26`) — donner raison à M. DUBREUVAL sur la seule comparaison des deux taux.
- *Anomalies citées sans effet sur le taux ni traitement* (`JUR-T01`, `JUR-T03`).
- *Doublons supprimés au lieu d'être fusionnés* — on perd l'historique du client.
- *Généralisation au groupe à partir de deux concessions* (`JUR-D06`).
- *Calcul statistique, requête ou formule de tableur proposés* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | étapes, règles, responsables | F08 § 1 | notion de cours |
| Analyse descriptive, tableau de bord et indicateur à cinq champs | restitution au comité des associés | F08 § 2 et 3 ; F09 § 4 | notion de cours |
| Corrélation et causalité | lecture critique d'un écart | F08 § 7 ; `erreurs_types.md` | notion de cours |

---

### 2.3 – Le patrimoine de données du groupe (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », données comme actif immatériel, valeur d'usage et valeur d'échange, risques de fuite, de perte, d'altération, d'obsolescence et de perte de maîtrise, mesures de protection générales. Limites : aucune analyse juridique, aucune base légale à qualifier, aucune qualification des parties, aucune évaluation financière, aucun traitement comptable ; il n'est pas demandé de décider de la réponse au constructeur A ni à COTAVIEL ; ni alignement sur le modèle d'agent, ni politique de cybersécurité, ni évaluation du processus de reprise.

**Annexes mobilisées** : annexe 2.3 (210 000 clients dans trois logiciels et l'outil de relation client, 50 000 inactifs depuis plus de cinq ans, exports ouverts à tous les vendeurs ; historiques de 300 000 véhicules ; cotes internes de 120 000 véhicules depuis 2012 dans un tableur partagé, modifiable par une trentaine de personnes, sans historique ni sauvegarde identifiée ; export de 9 000 clients par un associé parti ; aucune donnée inventoriée ni responsable ; demande de transmission mensuelle du constructeur A, 70 000 clients, sans accès réciproque ; proposition d'achat des cotes par COTAVIEL ; question du président) ; annexe 2.5 (RGPD, DAMA-DMBOK) ; annexe 1.1 (groupe fondé en 1991, plan « BRESCALIN 2032 » : après-vente et occasion).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Patrimoine immatériel défini (actif non physique, accumulé, source d'avantage durable, qui s'inventorie, se gère et se protège) et appliqué au groupe (données accumulées depuis 1991, convoitées par le constructeur A et par COTAVIEL, jamais inventoriées) | 0,5 |
| 2 | Valeur appréciée pour les trois ensembles : valeur d'usage, valeur d'échange ou rareté, éléments qui la réduisent (1 pour les trois, 0,5 pour deux) | 1 |
| 3 | Trois risques tirés de l'annexe 2.3 (fuite par export, perte de maîtrise par la transmission au constructeur A, perte ou altération des cotes, obsolescence et conservation sans limite, perte d'avantage par la cession des cotes) | 0,5 |
| 4 | Deux mesures de protection appliquées au cas (inventaire et classification avec propriétaires ; maîtrise des accès et des exports ; sauvegarde et contrôle des cotes ; conditions posées à toute transmission ; tri et durées de conservation) | 0,5 |

**Réponse attendue**

**Un patrimoine immatériel** (0,5 pt) (F07 § 8.6). Les données sont un **actif immatériel** : elles n'ont pas de forme physique, elles se sont **accumulées dans le temps** (depuis 1991 pour les clients, depuis 2012 pour les cotes), elles procurent un **avantage durable** (le président le dit : « la connaissance de nos clients et de leurs véhicules », que les constructeurs n'ont pas) et elles ont une **valeur d'usage** (servir l'après-vente et l'occasion) et parfois une **valeur d'échange** (le constructeur A les réclame, COTAVIEL veut acheter les cotes). Comme tout patrimoine, elles s'**inventorient**, se confient à des **responsables**, s'entretiennent (qualité) et se **protègent** ; faute de quoi elles se dégradent ou partent. Or le groupe ne les a jamais inventoriées et aucune n'a de responsable. L'approche reste de gestion : ni évaluation financière ni traitement comptable.

**La valeur de trois ensembles de données** (1 pt) :

| Ensemble | Valeur d'usage pour le groupe | Valeur d'échange, rareté | Ce qui réduit la valeur |
|---|---|---|---|
| **Base des clients** (210 000) | relancer l'entretien, proposer le renouvellement du véhicule et la reprise, cibler l'occasion ; avec le modèle d'agent, c'est ce qui permet au groupe de garder un lien propre avec ses clients | convoitée par le constructeur A (70 000 clients de la marque) et emportée par un ancien associé : sa valeur est reconnue par d'autres ; ce sont des données personnelles, qui ne se vendent pas comme une marchandise (RGPD, en principe : finalités déterminées) | dispersée dans trois logiciels et l'outil de relation client, doublons, 50 000 clients inactifs depuis plus de cinq ans, près d'un quart de la base |
| **Historiques d'entretien** (300 000 véhicules) | planifier l'atelier, proposer l'entretien au bon moment, diagnostiquer plus vite, estimer un véhicule repris (un véhicule entretenu dans le réseau se revend mieux) : cœur de l'après-vente, objectif du plan « BRESCALIN 2032 » | rare : seul le réparateur la détient, le constructeur A la demande ; elle se rattache à des clients identifiés, donc à des données personnelles | éclatée concession par concession, sans identifiant commun ; plus utile une fois reliée au numéro de série et aux alertes des véhicules |
| **Cotes des véhicules d'occasion** (120 000 véhicules depuis 2012) | fixer le prix de chaque reprise et de chaque revente, prévoir le délai de vente : elle conditionne la marge de l'occasion, l'une des activités les plus rentables du groupe | savoir propre au groupe, tiré de dix-sept ans de transactions, qui intéresse COTAVIEL ; vendue, elle profiterait aussi aux distributeurs et aux garages concurrents à qui COTAVIEL vend ses estimations : sa rareté, donc son avantage, disparaîtrait | fragile : tableur modifiable par une trentaine de personnes, sans historique ni sauvegarde ; périssable : les cotes anciennes perdent de leur intérêt |

**Trois risques** (0,5 pt) parmi :
- **la fuite** : un associé parti a emporté 9 000 clients sans que personne le remarque, et tous les vendeurs peuvent encore exporter toute la base ; le groupe perd des clients et manque à l'obligation de sécurité du RGPD (en principe) ;
- **la perte de maîtrise** : transmettre chaque mois au constructeur A l'identité, les véhicules et l'historique de 70 000 clients, sans accès réciproque, revient à céder la part la plus précieuse du patrimoine et à dépendre du constructeur pour la relation avec ses propres clients ;
- **la perte ou l'altération** : une erreur de manipulation ou la perte du classeur des cotes effacerait dix-sept ans de savoir, sans possibilité de reconstitution (ni historique, ni sauvegarde identifiée) ;
- **l'obsolescence et la conservation sans limite** : 50 000 clients inactifs depuis plus de cinq ans, des doublons, des données jamais triées : un coût et un risque sans valeur correspondante, contraires au principe de conservation limitée du RGPD (en principe) ;
- **la perte d'avantage** : céder les cotes à COTAVIEL, qui revend ses estimations à d'autres, banaliserait un savoir qui donne au groupe son avantage dans les reprises.

**Deux mesures de protection** (0,5 pt) parmi (F07 § 8.1 et 8.6 ; DAMA-DMBOK, gouvernance des données ; annexe 2.5) :
- **inventorier et classer** les ensembles de données (contenu, localisation, sensibilité, valeur, durée de conservation) et désigner pour chacun un **propriétaire** métier (le directeur de l'après-vente pour les historiques, la direction des véhicules d'occasion pour les cotes, la direction commerciale pour les clients) et un intendant qui en suit la qualité ;
- **maîtriser les accès et les exports** : droits limités à la fonction et à la concession, exports massifs soumis à autorisation et tracés, accès retirés au départ d'une personne ;
- **mettre les cotes à l'abri** : application avec historique des modifications, droits de modification réservés à quelques personnes, sauvegardes régulières et testées ;
- **poser des conditions à toute transmission ou cession**, décidées par la direction et non au fil des demandes : données strictement nécessaires, usage défini, contrepartie et accès réciproque, sans analyse juridique ;
- **trier et fixer des durées de conservation** : archiver ou supprimer les clients inactifs au terme d'une durée définie, fusionner les doublons.

**Réponses tolérées**
- « Actif informationnel » ou « capital informationnel » à la place de patrimoine immatériel, s'il est défini.
- Valeur appréciée selon d'autres critères (valeur stratégique, coût de reconstitution, valeur pour un tiers), s'ils sont appliqués aux trois ensembles.
- Risque de non-conformité au RGPD retenu comme l'un des trois risques, s'il est relié à un fait de l'annexe et exprimé en principe.
- Comité de gouvernance des données ou responsable des données du groupe proposé comme mesure, s'il est relié à l'inventaire et aux propriétaires.

**Erreurs fréquentes**
- *Évaluation financière des données ou inscription au bilan* — hors programme de l'UE 5.
- *Données personnelles des clients présentées comme une propriété du groupe, libre de vente* (F07 § 10) — elles sont protégées par le RGPD.
- *Analyse juridique de la demande du constructeur A ou du départ de l'associé* — non demandée.
- *Décision de répondre au constructeur A ou de vendre les cotes à COTAVIEL* (`JUR-T07`) — non demandée : les demandes illustrent la valeur et les risques.
- *Mesures réduites à des outils techniques de sécurité* (F07 § 8.6) — la protection d'un patrimoine commence par l'inventaire, les responsables et les règles d'accès.
- *Valeur affirmée sans application aux trois ensembles* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Donnée comme actif, valeur d'usage et valeur d'échange, risques | patrimoine immatériel, inventaire, classification, propriétaire | F07 § 8.6 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | gouvernance des données, rôles de propriétaire et d'intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités déterminées, conservation limitée et sécurité des données des clients, en principe | `rgpd` ; F07 § 8.4 ; annexe 2.5 | en vigueur |

---

### 2.4 – Les coûts du système d'information (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord », structure des dépenses du SI, lecture d'un coût par unité d'activité et d'un ratio au chiffre d'affaires, leviers d'optimisation chiffrés, indicateur de suivi. Limites : additions et multiplications simples sur des sommes rondes ; aucune règle comptable, aucune analyse d'écarts, aucun coût complet au sens du contrôle de gestion ; ni coût total de possession, ni refacturation, ni gouvernance du contrat de l'ESN.

**Annexes mobilisées** : annexe 2.4 (dépenses de 2028 par nature : 4 100 k€, dont licences 1 100 k€ (440 licences, 2, 3 et 2,5 k€), portails 600 k€ fixés par concession et non négociables, ESN 900 k€ au forfait jusqu'à fin 2030, matériels 500, personnel 600, télécommunications 200 en douze contrats, autres 200 dont 60 k€ de prise de rendez-vous ; dépenses propres des concessions 2 100 k€ et coût par véhicule neuf de 100 à 300 €, 150 € en moyenne ; ratio de 0,8 % et repère de 0,7 à 1,2 % ; trois logiciels aux mêmes fonctions ; 40 licences inutilisées ; offres de télécommunications (− 20 %) et de prise de rendez-vous (25 k€) ; aucun suivi en cours d'année) ; annexe 1.1 (chiffre d'affaires de 520 M€, 14 000 véhicules neufs, trois logiciels).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Structure et différences analysées : logiciels et portails 1 700 k€, plus de 40 % des dépenses, en grande partie imposés par les constructeurs ; ESN 900 k€ au forfait jusqu'à fin 2030 ; trois logiciels pour les mêmes fonctions ; coût par véhicule neuf de 100 à 300 € expliqué par des abonnements fixes et des prix de licence rapportés à des volumes différents, et non par la gestion des concessions ; ratio de 0,8 % dans le bas du repère, qui mesure un effort et non une performance | 0,5 |
| 2 | Trois leviers chiffrés : licences inutilisées 20 + 30 + 50 = 100 k€ ; télécommunications 200 × 20 % = 40 k€ ; prise de rendez-vous 12 × 5 − 25 = 35 k€ ; total 175 k€, un peu plus de 4 % des dépenses (1 pour les trois, 0,5 pour deux) | 1 |
| 3 | Un indicateur de suivi des coûts du SI, avec sa formule, sa source, sa fréquence, sa cible et son axe, relié à un constat de l'annexe | 0,5 |

**Réponse attendue**

**La structure des dépenses et les différences entre concessions** (0,5 pt) (F09 § 2) :
- **une dépense en grande partie imposée** : les licences des logiciels de concession (1 100 k€) et les abonnements aux portails (600 k€) font 1 700 k€, **plus de 40 %** des 4 100 k€ ; les portails sont fixés par les constructeurs et non négociables, les logiciels n° 1 et n° 2 sont imposés par les constructeurs A et B. Le contrat d'ORBELTIS (900 k€, un peu plus d'un cinquième) est forfaitaire jusqu'à la fin de 2030, et le personnel (600 k€) ne se réduit pas à court terme : à court terme, la marge de manœuvre porte sur les licences, les télécommunications, les matériels et les autres dépenses ;
- **une redondance de structure** : trois logiciels assurent les mêmes fonctions, avec trois contrats de maintenance, trois rythmes de mises à jour et trois raccordements au progiciel de comptabilité ; ce coût ne se réduit qu'à long terme ;
- **le coût par véhicule neuf** va de **100 €** (concession 3) à **300 €** (concessions 5 et 12), pour 150 € en moyenne. Les écarts tiennent d'abord à des **coûts fixes rapportés à des volumes différents** : l'abonnement au portail est le même pour chaque concession d'une marque (55 k€ pour la concession 12, qui vend 600 véhicules neufs, soit près du tiers des 180 k€ de ses dépenses propres) ; ils tiennent ensuite au **prix des licences**, plus élevé pour le logiciel imposé par le constructeur B (3 k€ contre 2 k€ pour le A). Ils traduisent la marque et la taille, pas la qualité de la gestion : ils ne servent pas à classer les directeurs de concession ; ils ne couvrent d'ailleurs que les dépenses propres, sans les dépenses communes, ni l'activité de l'atelier et de l'occasion ;
- **le ratio de 0,8 %** se situe dans le bas du repère de la profession (0,7 % à 1,2 %, valeur fictive) : il mesure un **effort**, pas une performance. Un ratio bas n'est pas la preuve d'un SI efficace : il ne compte pas les coûts cachés (ressaisies des commandes et des dossiers de financement, tableurs, appels pour des véhicules déjà vendus), et il peut signaler un sous-investissement au moment où le plan veut fiabiliser le SI. Enfin, personne ne suit ces dépenses en cours d'année : les directeurs découvrent leur coût à la clôture.

**Trois leviers d'optimisation chiffrés** (1 pt) :

| Levier | Calcul (annexe 2.4) | Gain annuel |
|---|---|---|
| Résilier les 40 licences inutilisées à leur échéance, et revoir les licences à chaque départ | 10 × 2 + 10 × 3 + 20 × 2,5 = 20 + 30 + 50 | **100 k€** |
| Regrouper les douze contrats de télécommunications en un contrat unique, à service égal | 200 × 20 % | **40 k€** |
| Remplacer les douze abonnements de prise de rendez-vous en ligne par un abonnement de groupe | 12 × 5 − 25 = 60 − 25 | **35 k€** |
| **Total** | 100 + 40 + 35 | **175 k€**, un peu plus de 4 % des 4 100 k€ |

Ces gains sont modestes au regard du total, parce que l'essentiel des dépenses est imposé ou engagé ; ils ont aussi un effet d'exemple : chaque concession voit que le SI se gère. Le levier de long terme, la réduction du nombre de logiciels de concession, n'est pas chiffrable avec les données de l'annexe.

**Un indicateur de suivi des coûts du SI** (0,5 pt) parmi (F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Dépenses propres du SI par véhicule neuf vendu | dépenses propres du SI de la concession (licences, abonnement au portail, matériels, télécommunications) / véhicules neufs vendus par la concession ; moyenne du groupe et comparaison entre concessions d'une même marque | factures des fournisseurs classées par concession et par nature dans le progiciel de comptabilité ; ventes des logiciels de gestion de concession | trimestrielle, en cumul annuel | environ 140 € en moyenne en 2030 (150 € en 2028) : si les 100 k€ de licences et les 40 k€ de télécommunications portent sur les concessions, leurs dépenses propres passent de 2 100 à 1 960 k€ pour 14 000 véhicules | financier |
| Taux d'utilisation des licences payées | licences utilisées au moins une fois au cours des 90 derniers jours / licences payées, par logiciel de gestion de concession | consoles d'administration des trois logiciels ; liste des salariés présents ; factures des éditeurs | trimestrielle, et avant chaque échéance annuelle des licences | au moins 98 % à la fin de 2029 (environ 91 % à la fin de 2028 : 400 sur 440) | processus |

**Réponses tolérées**
- Autre indicateur complet et relié au cas (dépenses du SI rapportées au chiffre d'affaires, part des dépenses imposées par les constructeurs, économies réalisées rapportées aux économies prévues).
- Calcul des licences par le prix moyen (40 × 2,5 = 100 k€), qui donne le même résultat.
- Hypothèse d'un gain partiel la première année (licences résiliées à leur échéance), si elle est expliquée.
- Analyse de la part des prestations externes (ESN) ou du personnel interne dans la structure, si elle est reliée au cas.

**Erreurs fréquentes**
- *Réduire les abonnements aux portails ou le contrat d'ORBELTIS* — les premiers sont non négociables, le second est forfaitaire jusqu'à fin 2030.
- *Coût par véhicule lu comme une performance des directeurs de concession* — il reflète la marque et la taille.
- *Ratio bas présenté comme la preuve d'un SI efficace* — il mesure un effort.
- *Analyse d'écarts budgétaires ou coût complet calculé* — hors programme de l'UE 5 (UE 3).
- *Indicateur sans source ni cible* (`ET-18`) ; *indicateurs de coûts dans une logique fermée* (`JUR-A03`).
- *Hors sujet vers la gouvernance du contrat de l'ESN* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : structure des dépenses, coûts directs et communs, coûts cachés, ratio des dépenses du SI au chiffre d'affaires | lecture et analyse | F09 § 2 | notion de cours |
| Indicateur à cinq champs (formule, source, fréquence, cible, axe) | indicateur de suivi des coûts | F09 § 4 | notion de cours |
