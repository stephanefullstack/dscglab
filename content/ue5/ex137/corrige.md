# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 137 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F03 architecture, urbanisation et informatique en nuage (§ 3, interopérabilité et interfaces de programmation ; § 5.1, modèles de service et de déploiement ; § 5.2, responsabilité partagée ; § 5.3, réversibilité, portabilité et souveraineté), F07 données et gouvernance (§ 0, caractéristiques des mégadonnées ; § 7, interopérabilité, formats et niveaux ; § 8.3, qualité ; § 8.4, cycle de vie ; § 8.5, souveraineté et portabilité ; § 8.6, anonymisation et pseudonymisation, valeur des données), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, tableau de bord et indicateurs ; § 4, qualité d'un extrait ; § 5, choix des graphiques, biais, corrélation et causalité), F09 performance du SI (§ 2, coûts directs, indirects et cachés ; § 3.1, TCO ; § 3.3, ROI et délai de récupération), F15 RGPD opérationnel (§ 7, transferts hors de l'Union, en principe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, totaux de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Une interface publique pour les créateurs | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4 |
| 2.2 Les données au service de la décision sur le mode multijoueur | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation | 4 |
| 2.3 Les mégadonnées des jeux, l'informatique en nuage et la souveraineté | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique | 2 |
| 2.4 Le coût des serveurs du jeu multijoueur | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI | 2 |
| **Dossier 2 – Ouvrir, analyser et héberger les données des jeux** |  | **12** |

---

### 2.1 – Une interface publique pour les créateurs (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », appliquée à l'ouverture des données d'un jeu à une communauté de créateurs. Limites : aucun détail technique des échanges ; l'interopérabilité est abordée sur le plan technique et sur le plan organisationnel ; aucune requête, aucun schéma XML ou JSON à écrire.

**Annexes mobilisées** : annexe 2.1 (3 000 créateurs et une quinzaine de sites qui lisent les fichiers du jeu ou relèvent les pages du classement ; formats internes non documentés ; 60 % des modifications hors d'usage après la mise à jour de novembre 2028 ; 50 000 consultations par heure les soirs de tournoi ; liste des 1 000 meilleurs joueurs publiée avec pays et historique ; cinq demandes de la communauté ; extrait XML et JSON d'une unité ; note du directeur technique : interface publique et gratuite, deux personnes pendant six mois, trois risques) ; annexe 2.5 (RGPD) ; annexe 1.1 (objectif 3 de « Cap 2032 », jeux exploités, équipe de quatorze personnes).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Interopérabilité (et ses niveaux technique, syntaxique, sémantique, organisationnel), interface de programmation et format ouvert définis et rapportés à la situation actuelle (lecture des fichiers du jeu) | 1 |
| 2 | XML et JSON comparés sur l'extrait : points communs (formats ouverts, texte structuré, hiérarchique) et différences (balises et attributs contre paires clé-valeur, poids, validation, usages) | 0,5 |
| 3 | Données exposées et données non exposées, chacune justifiée au regard des cinq demandes de l'annexe 2.1 | 1 |
| 4 | Format retenu et justifié ; gestion des versions ; documentation | 0,5 |
| 5 | Trois règles d'usage | 0,5 |
| 6 | Deux risques de l'ouverture, chacun avec sa parade | 0,5 |

**Réponse attendue**

**Les notions** (item 1) :
- l'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle. Elle a plusieurs niveaux : **technique** (moyens d'accès), **syntaxique** (format des données), **sémantique** (même sens donné à chaque donnée : ce que signifient « portée » ou « coût en or ») et **organisationnel** (qui publie, qui utilise, selon quelles règles et avec quelles responsabilités) (F07 § 7). Aujourd'hui, il n'y a pas d'interopérabilité organisée entre BRUMELOR et les créateurs : ceux-ci lisent des fichiers qui n'ont pas été faits pour eux, et chaque mise à jour casse leurs outils (60 % des modifications hors d'usage en novembre 2028) ;
- une **interface de programmation** (API) est un point d'accès publié par une application pour mettre certaines de ses données ou de ses services à la disposition d'autres applications, de façon normalisée, documentée et contrôlée : le studio choisit ce qu'il expose, à qui, dans quelle version et dans quelles limites (accès, quotas) (F03 § 3). C'est le contraire de la lecture des fichiers ou du relevé automatique des pages, que le studio subit ;
- un **format ouvert** est un format dont la spécification est publique et utilisable par tous, sans dépendance à un éditeur. XML et JSON sont des formats ouverts ; les formats internes du moteur de jeu, non documentés et changeants, ne le sont pas.

**XML et JSON** (item 2), sur l'extrait de l'annexe 2.1 :
- **points communs** : deux formats ouverts, en texte lisible par une personne et par un programme, qui décrivent une même unité de façon structurée et hiérarchique (le coût contient l'or et le bois ; le nom contient une langue) ;
- **XML** décrit les données par des **balises** ouvrantes et fermantes, complétées d'**attributs** (`id`, `version_jeu`, `langue`, `or`, `bois`) ; il est plus **verbeux**, dispose d'un mécanisme de **validation** par schéma ancien et très répandu, et sert aux échanges normalisés de documents ; l'outil d'export des cartes du studio le produit déjà ;
- **JSON** décrit les données par des **paires clé-valeur** et des objets imbriqués, distingue les nombres des textes (120, 180, 6 sans guillemets) ; il est plus **léger** et se lit directement par les outils du web, ce qui explique la demande des créateurs ;
- l'extrait montre la même information sous les deux formes : le choix ne porte pas sur le contenu, mais sur les usages, le poids et les outils des utilisateurs.

**Les données exposées et non exposées** (item 3) :

| Données | Exposées ? | Justification |
|---|---|---|
| Caractéristiques des unités, des bâtiments, des objets et des factions de *Castelmire* et de *Thalvorn*, pour chaque version du jeu | oui, en lecture | demande de tous les créateurs ; données de jeu, sans donnée personnelle ; met fin aux informations fausses des sites |
| Cartes, règles et scénarios dans un format documenté, pour créer des modifications | oui | objectif 3 de « Cap 2032 » ; remplace la lecture des formats internes |
| Statistiques agrégées des parties classées de *Thalvorn* : taux de victoire par faction et par unité, durée des parties, par semaine et par version, calculées le lendemain | oui, agrégées et différées | demande des sites de guides ; aucun joueur n'est identifiable ; aucune information utile pendant une partie |
| Classement public : rang et pseudonyme, tels qu'ils figurent déjà dans le jeu | oui, à titre limité | remplace le relevé des pages ; sans pays ni historique |
| Fiche par joueur (historique des parties, pays, temps de jeu), adresse électronique, achats | non | données personnelles (annexe 2.5) : aucune nécessité pour les créateurs ; la liste des 1 000 meilleurs joueurs publiée en janvier 2029 montre le risque |
| Parties classées en cours, avec la position des unités | non | information utilisable pour tricher par un joueur ou par un complice qui regarde la partie |
| Formats internes du moteur, contenus non publiés (*Ombrelune*), ventes, abonnements, coûts | non | données internes et stratégiques du studio, sans lien avec les créations des joueurs |

**Le format, les versions et la documentation** (item 4) :
- **format** : JSON, demandé par les créateurs, léger, lu directement par leurs outils du web ; le XML de l'outil d'export des cartes peut rester un format interne, converti à la publication ; avec deux personnes pendant six mois, un seul format publié limite la charge ;
- **versions** : une version de l'interface, distincte de la version du jeu, et chaque donnée marquée de la version du jeu à laquelle elle se rapporte (comme `version_jeu` dans l'extrait) ; données d'une mise à jour publiées le jour de sa sortie ; toute modification de l'interface annoncée à l'avance, l'ancienne version restant disponible pendant une période fixée (par exemple six mois), avec un journal des modifications : les modifications des créateurs ne cessent plus de fonctionner du jour au lendemain ;
- **documentation** : un portail des créateurs qui décrit chaque donnée (nom, définition, unité, valeurs possibles : interopérabilité sémantique), donne des exemples comme l'extrait de l'annexe, publie les conditions d'usage et le journal des versions, et ouvre un espace de questions ; un responsable de l'interface au sein de l'équipe du directeur technique, interlocuteur de la communauté (niveau organisationnel).

**Trois règles d'usage** (item 5), parmi :
- **inscription et clé d'accès personnelle** pour chaque créateur ou site : le studio sait qui utilise l'interface et peut retirer l'accès en cas d'abus ;
- **quotas** d'appels par heure et par clé, et fin des relevés automatiques des pages du site : les statistiques, calculées une fois par jour, n'ont pas à être demandées en continu ;
- **interdiction de republier ou de reconstituer des données individuelles** de joueurs (fiches, historiques) ;
- **modifications des règles limitées aux parties non classées** : une modification ne peut pas changer une partie classée ;
- **mention de la source et de la version du jeu** dans les contenus publiés par les sites.

**Deux risques et leur parade** (item 6), parmi :
- **charge sur les serveurs** (50 000 consultations par heure aujourd'hui) : interface séparée des serveurs du jeu, données préparées une fois par jour et servies telles quelles, quotas par clé ;
- **triche dans les parties classées** : aucune donnée en temps réel, statistiques différées et agrégées, modifications des règles réservées aux parties non classées ;
- **données personnelles des joueurs** : aucune donnée individuelle exposée hors du rang et du pseudonyme du classement, agrégats calculés sur un nombre suffisant de parties, règle d'usage interdisant la reconstitution de fiches (annexe 2.5) ;
- **modifications cassées à chaque mise à jour** : gestion des versions décrite à l'item 4 ;
- **charge de l'équipe** (deux personnes pendant six mois, *Ombrelune* en production) : ouverture par étapes, d'abord les caractéristiques des unités et les cartes, puis les statistiques.

**Réponses tolérées**
- Format XML retenu, ou XML et JSON publiés tous deux, si le choix est justifié (outil d'export existant, validation par un schéma) et si la charge de l'équipe est discutée.
- Classement public non exposé, ou limité aux joueurs qui choisissent d'y figurer dans les paramètres de leur compte.
- Diffusion de parties terminées, avec un délai, pour les sites de parties commentées, si le candidat écarte toute donnée en temps réel.
- Autres règles d'usage pertinentes (conditions d'usage commercial des données, rappel en principe des droits du studio sur ses créations, sans analyse juridique).

**Erreurs fréquentes**
- *Interopérabilité réduite à sa dimension technique ou au choix d'un format* : responsables, règles d'usage et documentation oubliés (ET-36 ; `JUR-T01`).
- *Exposer toutes les données demandées par la communauté*, y compris les fiches de joueurs et les parties en cours, sans examen des risques (`JUR-T03`).
- *Interface de programmation présentée comme un produit à acheter*, ou XML et JSON définis sans les rapporter à l'extrait (ET-01 ; `JUR-T01`).
- *Écrire un schéma, une requête ou décrire le détail technique des échanges* — non demandé et hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité, niveaux, formats ouverts, XML, JSON | définitions et usages, sans détail technique | F07 § 7 | notion de cours |
| Interface de programmation | accès normalisé, documenté et contrôlé (versions, accès, quotas) | F03 § 3 | notion de cours |
| Données personnelles | minimisation, données des joueurs, en principe | `rgpd` ; F15 | règlement (UE) 2016/679, applicable depuis le 25/05/2018 |

---

### 2.2 – Les données au service de la décision sur le mode multijoueur (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ». Limites : « le développement d'algorithmes de machine learning n'est pas attendu » ; l'usage des outils ne dispense pas d'une lecture critique des corrélations et des biais ; l'interprétation est reliée à la stratégie. Aucun calcul statistique, aucune requête.

**Annexes mobilisées** : annexe 2.2 (question de la présidente pour juin 2029 ; tableau 2026-2028 : joueurs actifs de *Thalvorn*, part jouant en multijoueur 45 %, 38 %, 30 %, parties 9, 7 et 5 millions par mois, attente 1, 2 et 4 minutes, abandons 10 %, 14 % et 20 %, abonnés 90 000, 110 000 et 120 000, facture 750, 900 et 1 050 k€ ; explication du directeur technique ; affirmation de la directrice du marketing ; six sources et leurs défauts ; tableau de bord de quarante indicateurs ; un analyste, aucun spécialiste de la visualisation) ; annexe 1.1 (*Thalvorn*, abonnement, objectif 1 de « Cap 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Étapes de la chaîne de valeur des données, de la question à la décision, avec le rôle de chaque étape | 0,5 |
| 2 | Question de la présidente reformulée en questions précises ; données retenues et données écartées, justifiées | 1 |
| 3 | Trois traitements de nettoyage appliqués aux défauts de l'annexe (doublons, fuseaux horaires, comptes de test, ou autre défaut pertinent) | 0,5 |
| 4 | Analyses à mener (descriptives et exploratoires), appliquées au tableau ; corrélation distinguée de la causalité dans l'affirmation du marketing ; conclusion prudente | 0,5 |
| 5 | Deux visualisations : type de graphique, données représentées, message | 0,5 |
| 6 | Trois défauts du tableau de bord du marketing ; indicateur complet (formule, source, fréquence, cible, axe) | 1 |

**Réponse attendue**

**La chaîne de valeur des données** (item 1) conduit de la question à la décision : formuler la question de décision ; identifier et collecter les données utiles ; les nettoyer et les préparer (qualité, rapprochement des sources) ; les stocker et les structurer dans le temps ; les analyser ; les restituer (visualisations, note, message) ; décider, puis suivre la décision par un petit nombre d'indicateurs (F08 § 1). Chaque étape ajoute de la valeur ou en perd : un outil d'analyse ne corrige pas une question mal posée ni des données fausses (ET-05).

**La question et les données** (item 2) :
- **question reformulée** : « Le mode multijoueur de *Thalvorn* rapporte-t-il assez, en joueurs, en abonnés et en achats, pour justifier son coût, et quelle option (garder, réduire, fermer) sert le mieux le jeu entretenu dans la durée ? », déclinée en questions précises :
  - la baisse touche-t-elle tous les joueurs, ou certains pays, régions de serveurs ou profils (abonnés, joueurs anciens) ?
  - pourquoi les joueurs quittent-ils le multijoueur : attente, abandons, déconnexions ?
  - combien coûte une partie, ou un joueur, du multijoueur, et où ce coût se forme-t-il (régions peu occupées, hausse des prix) ?
  - que perdrait BRUMELOR en le fermant : abonnés et achats des joueurs qui jouent en multijoueur ?
- **données retenues** : événements de jeu (mode, durée, abandons, compte) ; journaux des serveurs (attente, occupation par région), à extraire dès maintenant puisqu'ils ne sont conservés que trente jours ; comptes (ancienneté, pays) ; abonnements et achats, pour les 60 % de joueurs dont les comptes sont reliés ; facture du fournisseur détaillée par région ; tickets sur l'attente et les déconnexions, après reclassement de la catégorie « autre » ;
- **données écartées ou secondaires** : avis des boutiques, qui ne distinguent pas le solo du multijoueur (lecture qualitative seulement) ; indicateurs de notoriété du marketing (bande-annonce, réseaux sociaux), sans lien avec la question ; l'adresse électronique, inutile à l'analyse (minimisation : un identifiant de compte suffit).

**Trois traitements de nettoyage** (item 3), parmi :
- **supprimer les doublons d'événements** envoyés deux fois après une coupure (même compte, même partie, même événement) : sinon les parties et les abandons sont surestimés ;
- **ramener les heures à un fuseau unique**, à partir du pays du compte ou de la région du serveur : sinon les pics horaires et les comparaisons entre régions sont faux ;
- **exclure les 40 000 comptes de test**, en les marquant à la source pour l'avenir : sinon l'activité de test, concentrée autour des mises à jour, se mêle à celle des joueurs ;
- **reclasser les tickets « autre »** par la lecture de leur texte, pour compter ceux qui portent sur l'attente ou les déconnexions ;
- **signaler le biais du rapprochement** des abonnements : 60 % seulement des joueurs ont relié leurs comptes, et rien ne dit qu'ils ressemblent aux autres.

**Les analyses** (item 4) sont descriptives et exploratoires, sans calcul statistique (F08 § 2) :
- **évolution du coût et de l'usage** : la facture augmente de 40 % entre 2026 et 2028 (750 à 1 050 k€) alors que les parties sont presque divisées par deux (9 à 5 millions par mois) : le coût d'une partie a plus que doublé ; à détailler par région, pour vérifier l'explication du directeur technique (prix relevés, deux régions qui fonctionnent avec peu de joueurs) ;
- **un cercle à vérifier** : moins de joueurs, donc une attente plus longue (1 à 4 minutes), donc plus d'abandons (10 % à 20 %), donc moins de joueurs ; l'analyse par région et par heure dira si l'on peut le rompre en regroupant les joueurs sur moins de serveurs ;
- **abonnés et multijoueur** : les abonnés augmentent (90 000 à 120 000) pendant que le multijoueur recule ; il faut savoir quelle part des abonnés y joue avant de le fermer ;
- **corrélation et causalité** : l'affirmation du marketing (« les joueurs du multijoueur dépensent deux fois plus ») est une corrélation. Les joueurs les plus engagés jouent à la fois davantage en multijoueur et achètent davantage (facteur commun : l'engagement) ; fermer le mode ne ferait pas forcément baisser leurs achats de moitié. Pour s'en approcher, il faudrait comparer des joueurs d'engagement comparable, ou suivre les achats des joueurs qui ont cessé de jouer en multijoueur (ET-26) ;
- **conclusion prudente** : les données montrent un mode de moins en moins utilisé et de plus en plus coûteux par partie ; elles ne permettent pas encore de dire ce que sa fermeture coûterait en abonnés et en achats ; la réduction (moins de régions, files d'attente regroupées) est une option à chiffrer avant la fermeture.

**Deux visualisations** (item 5), parmi :
- deux **courbes** mensuelles de 2026 à 2028, l'une au-dessus de l'autre, sur des axes partant de zéro : le nombre de parties multijoueurs et le coût des serveurs par partie ; message : « une partie coûte de plus en plus cher pendant que l'usage baisse » ; deux graphiques alignés plutôt qu'un double axe, qui fabriquerait une impression de lien ;
- des **barres** par région du monde : taux d'occupation des serveurs et temps d'attente moyen ; message : « certaines régions fonctionnent presque à vide et allongent l'attente » ;
- des **barres empilées à 100 %** : part des abonnés qui jouent en multijoueur, en solo seulement, ou les deux ; message : « ce que la fermeture du mode mettrait en jeu pour l'abonnement » ;
- une **courbe** du temps d'attente et une **courbe** de la part des parties abandonnées, alignées : message : « l'attente et les abandons augmentent ensemble », à présenter comme une piste et non comme une preuve.

**Le tableau de bord du marketing** (item 6) : trois défauts, parmi :
- **trop d'indicateurs** : quarante sur six pages, dont seule la première est lue ; un tableau de bord est un ensemble restreint d'indicateurs choisis pour une décision (F08 § 3) ;
- **aucun lien avec la décision** : rien sur le coût des serveurs, l'attente ou les abandons ;
- **indicateurs cumulés ou de notoriété**, qui ne peuvent que monter ou ne mesurent pas l'usage : comptes créés depuis 2025, téléchargements de la bande-annonce, abonnés aux réseaux sociaux ;
- **agrégats qui masquent l'information** : note moyenne de tous les jeux et de toutes les langues, parties solo et multijoueur ensemble ;
- **ni cible ni définition écrite**, et une **alimentation manuelle** (cinq exports retraités dans un tableur chaque semaine), source d'erreurs et de charge pour le seul analyste.

L'indicateur qui ouvrirait le tableau de bord de la décision :

| Champ | Contenu |
|---|---|
| Nom | part des joueurs actifs de *Thalvorn* qui jouent en multijoueur |
| Formule | joueurs actifs du mois ayant joué au moins une partie multijoueur / joueurs actifs du mois × 100, hors comptes de test et après suppression des doublons |
| Source | événements de jeu nettoyés, rapprochés des comptes des joueurs |
| Fréquence | mensuelle pour le comité de direction ; hebdomadaire pendant le mois qui suit une mise à jour |
| Cible | à fixer par le comité de direction en juin 2029 : par exemple remonter à 35 % fin 2029 (30 % en 2028), avec un seuil d'alerte à 25 % qui déclenche la réduction du mode |
| Axe | client (BSC) |

**Réponses tolérées**
- Indicateur principal financier, par exemple le coût des serveurs par joueur multijoueur actif ou par heure de jeu multijoueur (facture mensuelle / joueurs ou heures du mois, hors comptes de test), s'il porte ses cinq champs.
- Autres visualisations justifiées par le message (carte des régions, barres des tickets par motif).
- Autres questions précises, si elles servent la décision de juin 2029.
- Analyse des avis par lecture d'un échantillon de commentaires, présentée comme un indice qualitatif.

**Erreurs fréquentes**
- *Conclure que fermer le multijoueur ferait perdre la moitié des achats de ses joueurs* : corrélation prise pour une causalité (ET-26).
- *Chaîne réduite à un nouvel outil de visualisation, sans question, sans nettoyage ni restitution* (ET-05 ; `JUR-D01`).
- *Extrapoler la tendance 2026-2028 sans précaution* (prix relevés, régions ouvertes en 2027) (`JUR-D06`).
- *Indicateur sans formule, source, fréquence, cible ou axe, ou liste d'indicateurs génériques* (ET-18) ; calcul statistique ou requête — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle | question, collecte, nettoyage, stockage, analyse, restitution, décision | F08 § 1 | notion de cours |
| Méthodes d'analyse | descriptive, exploratoire | F08 § 2 | notion de cours |
| Qualité des données | doublons, formats, données de test | F08 § 4 ; F07 § 8.3 | notion de cours |
| Visualisation, biais, corrélation et causalité | choix du graphique, double axe, facteur commun | F08 § 5 | notion de cours |
| Tableau de bord, indicateur à cinq champs | ensemble restreint, formule, source, fréquence, cible, axe | F08 § 3 | notion de cours |

---

### 2.3 – Les mégadonnées des jeux, l'informatique en nuage et la souveraineté (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ». Limites : « L'expertise technique des infrastructures (serveurs, réseaux) n'est pas attendue. » Aucune analyse juridique, aucune base de traitement à rechercher : le RGPD, le Data Act, le référentiel du Cigref et SecNumCloud sont mobilisés en principe, d'après l'annexe 2.5.

**Annexes mobilisées** : annexe 2.3 (1,5 To par jour en moyenne, 4 To au pic, 2 000 To conservés sans règle de suppression ; journaux, tickets et avis dans une dizaine de langues ; traitements de nuit ; comptes et télémétrie chez un fournisseur dont la maison mère est soumise à un droit à portée extraterritoriale, centres de données dans l'Union ; transferts sortants coûteux, services propres ; deux options ; demande de l'éditeur actionnaire) ; annexe 2.5 (RGPD, Data Act, référentiel du cloud de confiance du Cigref, SecNumCloud) ; annexe 2.2 (abonnés et multijoueur, données de jeu rattachées au compte) ; annexe 1.1 (six millions de comptes, capital).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Caractéristiques des mégadonnées illustrées par les données des jeux (volume, vélocité, variété, véracité, valeur) | 0,5 |
| 2 | Enjeux de l'informatique en nuage (élasticité, paiement à l'usage, dépendance, coûts de sortie, responsabilité) et de la souveraineté (droit applicable distingué de la localisation, maîtrise de la dépendance) | 0,5 |
| 3 | Deux options comparées selon trois critères ; option recommandée et argumentée | 0,5 |
| 4 | Réponse à la demande de l'éditeur actionnaire, argumentée et assortie d'une proposition | 0,5 |

**Réponse attendue**

**Les mégadonnées** (item 1) désignent des données dont le volume, la vitesse de production et la diversité dépassent les outils et les méthodes habituels (F07 § 0) ; chez BRUMELOR :
- **volume** : 1,5 To par jour en moyenne, environ 2 000 To conservés ;
- **vélocité** : un flux continu, avec des pointes à 4 To par jour après une mise à jour ; un traitement de nuit ne répond pas au besoin de la production de détecter un déséquilibre dans l'heure ;
- **variété** : événements structurés, journaux des serveurs, textes libres des tickets et des avis dans une dizaine de langues ;
- **véracité** : doublons, heures sans fuseau, comptes de test (annexe 2.2) ;
- **valeur** : les données n'en ont que si elles servent une décision (équilibre des unités, avenir du multijoueur) ; 2 000 To conservés sans règle de suppression coûtent sans rapporter, et les données rattachées à un compte ne peuvent être gardées sans limite (annexe 2.5).

**L'informatique en nuage et la souveraineté** (item 2) :
- le nuage apporte l'**élasticité** (absorber les pointes de 4 To), le **paiement à l'usage** et des **services d'analyse** prêts à l'emploi ; il crée une **dépendance** au fournisseur (services propres, coût des transferts sortants pour reprendre les données), des **coûts variables** difficiles à prévoir, et ne transfère pas la responsabilité : BRUMELOR reste responsable des données qu'il confie à son prestataire (F03 § 5.2 ; annexe 2.5) ;
- la **souveraineté numérique** est la maîtrise du lieu où sont les données, du **droit qui s'applique au prestataire** et des dépendances. Des centres de données situés dans l'Union ne suffisent pas : la maison mère du fournisseur est soumise à un droit qui permet à ses autorités d'exiger l'accès aux données, même hébergées à l'étranger (ET-37). Le référentiel du Cigref retient trois piliers (sécurité, immunité aux lois extra-européennes, maîtrise de la dépendance) ; SecNumCloud permet de qualifier une offre protégée contre ces lois ; le Data Act facilite le changement de fournisseur et la récupération des données (annexe 2.5).

**La comparaison des deux options** (item 3), selon trois critères, parmi :

| Critère | Option 1 : tout laisser chez le fournisseur actuel | Option 2 : comptes chez un hébergeur européen, télémétrie anonymisée chez le fournisseur actuel |
|---|---|---|
| Protection et souveraineté des données des joueurs | faible : six millions de comptes, et la télémétrie qui leur est rattachée, exposés à un droit étranger | forte pour les comptes (offre qualifiée SecNumCloud) ; la télémétrie n'est plus une donnée personnelle si elle est réellement anonymisée, ce qui est à vérifier : des parcours de jeu très détaillés permettent parfois de retrouver un joueur, et une télémétrie seulement pseudonymisée resterait une donnée personnelle (annexe 2.5) |
| Capacité d'analyse | forte : données reliées, outils d'analyse du fournisseur | réduite : sans l'identifiant du compte, plus d'analyse par abonné ou par ancienneté, que la question du multijoueur exige (annexe 2.2) ; outils moins nombreux chez l'hébergeur européen |
| Coût, effort et dépendance | aucun effort immédiat, mais une dépendance qui grandit avec le volume et les services propres | environ 150 k€, deux personnes pendant six mois et 40 k€ de plus par an ; deux prestataires à piloter ; dépendance réduite pour les données les plus sensibles |

Conclusion : **l'option 2, aménagée**, parce que les comptes des joueurs sont les données les plus sensibles et le cœur de l'abonnement : avant l'anonymisation, ajouter aux événements des attributs non identifiants (abonné ou non, tranche d'ancienneté, région) pour garder les analyses utiles ; réaliser les analyses par compte chez l'hébergeur européen ; fixer une durée de conservation de la télémétrie ; préparer la récupération des données chez le fournisseur actuel en s'appuyant sur le Data Act ; programmer la migration après la décision de juin 2029 sur le multijoueur.

**La réponse à l'éditeur actionnaire** (item 4) : **ne pas transmettre une copie quotidienne de toutes les données brutes**, et proposer un partage limité :
- les comptes et les données de jeu rattachées sont des données personnelles : une finalité imprécise (« mieux conseiller »), l'absence de minimisation et un envoi hors de l'Union européenne ne sont pas acceptables en l'état : les joueurs ont confié ces données à BRUMELOR pour jouer, et le studio, qui répond de leur protection, en perdrait la maîtrise une fois copiées chez un tiers (annexe 2.5) ;
- les données de jeu sont un actif stratégique du studio, et l'éditeur publie lui-même des jeux de stratégie : les lui livrer brutes revient à lui transmettre un savoir-faire concurrent ;
- proposer à la place : préciser avec l'éditeur les questions sur lesquelles il veut conseiller BRUMELOR ; lui transmettre, à intervalle régulier, des indicateurs agrégés et anonymisés (fréquentation, fidélité des joueurs, usage du multijoueur) ; encadrer ce partage dans une convention (finalité, données, durée, sécurité, interdiction de tenter une réidentification), décidée par la présidente après avis de la personne chargée de la protection des données, sans analyse juridique au-delà du principe.

**Réponses tolérées**
- Option 1 retenue, si elle s'accompagne de mesures argumentées (exigences contractuelles inspirées du référentiel du Cigref, plan de réversibilité, réduction des données conservées) et si le risque lié au droit étranger est explicitement assumé.
- Mégadonnées présentées par trois ou quatre caractéristiques (les « 3 V » ou « 4 V ») si elles sont illustrées par l'annexe.
- Autres critères pertinents (réversibilité, compétences de l'équipe, délai de mise en œuvre).
- Partage avec l'éditeur par un tableau de bord commun ou par l'interface de programmation de l'annexe 2.1, s'il reste limité à des données agrégées.

**Erreurs fréquentes**
- *Hébergement « souverain » réduit à des centres de données situés en Europe* (ET-37).
- *Modèles de service et de déploiement confondus, ou nuage présenté comme une externalisation sans responsabilité du client* (ET-30 ; `JUR-G11`).
- *Accepter la demande de l'éditeur parce qu'il est actionnaire, ou la refuser sans proposer de partage utile* (`JUR-N01`).
- *Analyse juridique des transferts ou recherche d'une base de traitement* — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Mégadonnées | volume, vélocité, variété, véracité, valeur | F07 § 0 | notion de cours |
| Informatique en nuage | modèles, responsabilité partagée, réversibilité, souveraineté | F03 § 5 ; F07 § 8.5 | notion de cours |
| Anonymisation et pseudonymisation | données personnelles ou non | F07 § 8.6 | notion de cours |
| Données personnelles et transferts | finalité, minimisation, responsabilité, transferts hors de l'Union en principe | `rgpd` ; F15 § 7 | règlement (UE) 2016/679, applicable depuis le 25/05/2018 |
| Changement de fournisseur en nuage | récupération des données, en principe | `data_act` | règlement (UE) 2023/2854, applicable depuis le 12/09/2025 |
| Cloud de confiance | trois piliers | `cigref_cloud_confiance` | Cigref, V1 du 27/05/2021, V2 disponible |
| SecNumCloud | qualification d'une offre, protection contre les lois extra-européennes | `secnumcloud_3_2` | ANSSI, version 3.2 du 08/03/2022, en vigueur |

---

### 2.4 – Le coût des serveurs du jeu multijoueur (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », appliquée à la comparaison de deux modes d'hébergement des serveurs du jeu sur trois ans, par additions de tête. Limites : aucun calcul actualisé, aucune analyse d'écarts, aucune règle comptable ; ce n'est pas le coût complet d'un produit au sens du contrôle de gestion.

**Annexes mobilisées** : annexe 2.4 (option A, nuage à la demande : consommation 2 700 ; option B, serveurs dédiés : location 1 350, mise en place 300, engagement ferme de trois ans ; conclusion de l'équipe : 1 050 k€ d'économies, « retour sur investissement en huit mois » ; coûts non retenus : transferts sortants, capacité d'appoint, supervision, astreintes, temps de l'équipe ; sensibilité de 70 k€ par an pour 10 % de parties ; décision de juin 2029) ; annexe 2.2 (parties de 9 à 5 millions par mois, facture de 1 050 k€ en 2028) ; annexe 1.1 (dépenses du SI d'environ 6 M€, équipe de quatorze personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | TCO défini (tous les coûts sur la durée, y compris ceux que personne ne facture, sans actualisation) ; coûts directs, indirects et cachés distingués | 0,5 |
| 2 | Comparaison complétée et coûts classés : A 3 300 k€ (2 700, 150, 450) ; B 3 000 k€ (1 650, 750, 600) | 0,5 |
| 3 | ROI et délai de récupération distingués ; « huit mois » apprécié : coûts récurrents omis, économie réelle de 200 k€ par an et non de 450, récupération en 18 mois environ, absence d'hypothèses | 0,5 |
| 4 | Option recommandée et justifiée, avec ses conditions (décision sur le multijoueur, sensibilité à la fréquentation, engagement ferme) | 0,5 |

**Réponse attendue**

**Le coût total de possession (TCO)** (item 1) est la somme de tous les coûts d'une solution sur sa durée d'utilisation : acquisition ou location, mise en place, exploitation, supervision, support, temps des équipes internes, évolutions et sortie, y compris les coûts que personne ne facture (F09 § 3.1). Il ne s'actualise pas ; il se compare entre options sur un même horizon, ici trois ans. On distingue :
- les **coûts directs**, facturés pour la seule solution comparée : la consommation des machines ou la location des serveurs, leur mise en place ;
- les **coûts indirects**, ressources partagées dont une part revient à la solution : temps de l'équipe des outils et de l'infrastructure, astreintes, outil de supervision commun avec la ferme de calcul ;
- les **coûts cachés**, absents du prix affiché et révélés par l'usage : transferts sortants, capacité d'appoint pour les pics de lancement (F09 § 2).

**La comparaison complétée** (item 2), en milliers d'euros sur trois ans :

| Catégorie | Option A : nuage à la demande | Option B : serveurs dédiés loués |
|---|---|---|
| **Coûts directs** | consommation : **2 700** | location 1 350 + mise en place 300 : **1 650** |
| **Coûts indirects** | temps de l'équipe 120 + astreintes 30 : **150** | temps de l'équipe 480 + astreintes 180 + supervision 90 : **750** |
| **Coûts cachés** | transferts sortants : **450** | transferts sortants 150 + capacité d'appoint 450 : **600** |
| **Coût total sur trois ans** | **3 300**, soit 1 100 par an | **3 000**, soit 900 par an hors mise en place |

Lecture : la comparaison initiale annonçait 1 050 k€ d'économies ; l'option B reste moins chère, mais de **300 k€** seulement sur trois ans (environ 9 %). Elle déplace des coûts vers l'équipe du directeur technique (l'équivalent de deux personnes au lieu d'une demi-personne, alors qu'*Ombrelune* la mobilise) et vers les pics de lancement. L'option A représente environ 1,1 M€ par an, près d'un cinquième des dépenses du SI (6 M€) : la décision relève de la présidente.

**Le retour annoncé** (item 3) : le **ROI** rapporte le gain net au coût engagé ; le **délai de récupération** est le temps nécessaire pour que les économies cumulées couvrent le coût de départ (F09 § 3.3). Les « huit mois » de l'équipe sont un délai de récupération, présenté à tort comme un retour sur investissement, et il est surestimé :
- il compare la seule consommation de A (900 par an) à la seule location de B (450 par an) : en comptant tous les coûts récurrents, A coûte 1 100 par an et B 900 ; l'**économie réelle est de 200 k€ par an**, et non de 450 ;
- la mise en place de 300 k€ est donc couverte en **18 mois** environ, et non en huit ;
- le calcul ne dit pas ses **hypothèses** : fréquentation et prix de 2028 supposés stables, *Ombrelune* exclu, engagement ferme de trois ans ignoré.

**La recommandation** (item 4) : **ne pas signer l'option B avant la décision de juin 2029 sur le multijoueur**, et garder l'option A en attendant, en réduisant son coût (regrouper les joueurs sur moins de régions, comme l'annexe 2.2 le suggère).
- Si le mode est **gardé** et sa fréquentation stabilisée, l'option B devient intéressante : environ 300 k€ d'économies sur trois ans, à condition de prévoir la charge de l'équipe et la capacité des pics de lancement.
- Si le mode est **réduit** ou si la baisse continue, l'option A est préférable : une baisse de 30 % des parties, comparable à celle de 2028 (7 à 5 millions par mois), réduit la consommation de A d'environ 210 k€ par an et efface l'avantage de B, dont la location reste due pendant trois ans.
- Si le mode est **fermé**, l'engagement ferme de B deviendrait un coût sans usage.

**Réponses tolérées**
- Autre classement justifié : transferts sortants et capacité d'appoint parmi les coûts directs (facturés par le fournisseur ou l'hébergeur), coûts cachés limités à ceux que la comparaison initiale a omis ; temps de l'équipe et astreintes parmi les coûts cachés (coûts internes non facturés) ; l'essentiel est le total de chaque option et la distinction argumentée.
- Recommandation de l'option B, si elle repose sur une hypothèse explicite de maintien du multijoueur et de stabilité de sa fréquentation, et sur des conditions (charge de l'équipe, durée d'engagement négociée).
- Délai de récupération exprimé de façon approchée (« plus d'un an », « environ un an et demi »).
- Mention qu'un ratio simple ne tient pas compte du moment où les coûts et les économies surviennent.

**Erreurs fréquentes**
- *TCO réduit au prix de la consommation ou de la location ; temps de l'équipe ou coûts cachés oubliés* (ET-33).
- *ROI et délai de récupération confondus ; retour annoncé accepté sans critique* (ET-33 ; `JUR-T03`).
- *Choix fondé sur le seul total, sans sensibilité à la fréquentation ni lien avec la décision sur le multijoueur* (`JUR-T03` ; `JUR-D06`).
- *Calcul actualisé, analyse d'écarts ou traitement comptable des serveurs* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TCO, coûts directs, indirects et cachés | définition, postes, horizon | F09 § 2 et § 3.1 | notion de cours |
| ROI et délai de récupération | définitions, calcul de tête, limites | F09 § 3.3 | notion de cours |
| Informatique en nuage | paiement à l'usage, élasticité, coûts variables | F03 § 5.1 | notion de cours |
