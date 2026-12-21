# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 21

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner le système d'information sur « KALIVÈNE 2030 » et conduire le projet de plateforme | 13 | 1.1 à 1.5 | `exercices/ex61_chaine_valeur_missions_projet_plateforme` |
| 2 – Organiser les données des programmes et des donateurs et capitaliser les savoir-faire | 13 | 2.1 à 2.5 | `exercices/ex62_conventions_donateurs_savoirs_jetons` |
| 3 – Piloter, fiabiliser, sécuriser et rendre plus sobre le système d'information des missions | 14 | 3.1 à 3.5 | `exercices/ex63_pilotage_bailleurs_beneficiaires_terrain` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « KALIVÈNE 2030 » ET CONDUIRE LE PROJET DE PLATEFORME (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La chaîne de valeur et les orientations du système d'information | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3,5 |
| 1.2 L'organisation de la fonction système d'information entre le siège et les missions | `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) ; `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 2,5 |
| 1.3 Le cycle d'un projet financé et les échanges avec les consortiums et les bailleurs | `1.3.f` Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ; `1.3.c` Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle | 2 |
| 1.4 La conduite du projet TRAMÈDE | `1.5.b` Méthodologies de gestion de projet (cycle en V, agile, hybride) ; `1.5.d` Planification des ressources, délais, coûts et qualité ; `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique ; `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) ; `1.5.f` Mise en œuvre et contrôle du plan qualité | 3,5 |
| 1.5 Le pilotage de la prestation de VERNOLAC Intégration | `1.4.e` Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) ; `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques | 1,5 |
| **Dossier 1 – Aligner le système d'information sur « KALIVÈNE 2030 » et conduire le projet de plateforme** |  | **13** |

Répartition indicative : connaissances (chaîne de valeur, alignement stratégique, modèles d'organisation de la fonction SI, processus métier, cycle en V, méthodes agiles et approche hybride) environ 2,5 points (items 1.1 a-1 et b-1 pour moitié, 1.2 a-1, 1.3 a-1 pour moitié, 1.4 a-1 pour moitié, et les définitions incluses dans les autres items) ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 1.1 – La chaîne de valeur et les orientations du système d'information (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (témoignages et chiffres 2024-2026), 1.1 (missions, activité, ressources, système d'information, plan « KALIVÈNE 2030 » dans la présentation), 1.4 (cycle d'un projet) et 1.6 (chaîne de valeur).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de valeur présentée (activités principales et de soutien, qui créent ensemble la valeur ; le SI soutient et relie les activités) et adaptée à une ONG : la « marge » devient la valeur créée pour les bénéficiaires et la confiance des financeurs ; activités principales propres au cas (mobilisation des ressources, conception des projets, mise en œuvre sur le terrain, suivi et évaluation, redevabilité) | 0,5 |
| a-2 | Rôle actuel du SI dans les activités principales, appuyé sur les faits et les chiffres de l'annexe 1.2 (appels sans réponse, tableurs des missions, collecte mobile non reliée, outil des donateurs isolé, rapports reconstitués, retards, dépenses refusées) | 0,5 |
| a-3 | Rôle attendu dans chaque activité principale (automatiser, informer, transformer), relié au constat | 0,5 |
| a-4 | Activités de soutien (direction et finances, ressources humaines, logistique et achats, système d'information et qualité des programmes) : rôle actuel et attendu, liens entre les activités | 0,5 |
| b-1 | Alignement stratégique défini (cohérence permanente entre la stratégie du SI et celle de l'organisation, pas un choix technique) ; première orientation justifiée par un objectif du plan et un constat | 0,5 |
| b-2 | Deuxième orientation, même exigence | 0,5 |
| b-3 | Troisième orientation, même exigence ; orientations formulées comme des choix de stratégie du SI, et non comme des achats de logiciels | 0,5 |

**Réponse attendue**

*1.1 a) – La chaîne de valeur de KALIVÈNE et le rôle du système d'information*

La **chaîne de valeur** (M. E. Porter, 1985, annexe 1.6) décompose une organisation en **activités principales**, qui produisent directement ce qu'elle offre, et en **activités de soutien**, qui les rendent possibles ; la valeur naît de chaque activité et des liens entre elles. Le système d'information soutient chaque activité : il peut l'**automatiser** (gain de temps), l'**informer** (pilotage) ou la **transformer** (nouvelle façon de faire). Pour une association de solidarité internationale, la « marge » n'est pas un profit : c'est la **valeur créée pour les bénéficiaires** au regard des ressources reçues, et la **confiance des financeurs**, bailleurs et donateurs, qui conditionne les ressources futures. La chaîne part donc des financeurs et revient vers eux (0,5 pt).

**Activités principales** (0,5 pt pour le rôle actuel, 0,5 pt pour le rôle attendu) :

| Activité principale | Rôle actuel du SI (annexe 1.2) | Rôle attendu |
|---|---|---|
| **Mobiliser les ressources** : veille des appels des bailleurs et propositions ; collecte auprès des donateurs | faible : éléments des propositions dispersés (disques partagés, messageries, outil de 2011) ; appels sans réponse à temps passés de 20 sur 160 (un sur huit) en 2024 à 40 sur 200 (un sur cinq) en 2026 ; outil des donateurs efficace pour les dons mais sans lien avec les projets | **automatiser et informer** : liste commune des appels, propositions montées à partir des projets passés retrouvés en un point ; **transformer** la relation avec les donateurs en leur montrant les résultats des projets |
| **Concevoir les projets** : besoins, cadre logique, budget, avec la mission et le partenaire local | tableurs échangés par courriel, plusieurs versions du budget, chiffres des projets passés recopiés à la main | **automatiser** : un seul budget et un seul cadre logique, partagés entre le siège, la mission et le partenaire |
| **Mettre en œuvre sur le terrain** : distributions, transferts monétaires, eau et assainissement | utile : l'application de collecte mobile enregistre les activités, même loin de tout ; mais listes des bénéficiaires en tableurs et comptabilité sur un poste | **automatiser** la saisie unique sur le terrain, y compris sans connexion, et **relier** les outils de la mission entre eux |
| **Suivre et évaluer** les projets | chaque mission suit ses projets dans ses tableurs ; le siège « ne voit l'avancement qu'au moment du rapport » ; les données de la collecte mobile « s'arrêtent là » | **informer** : avancement, dépenses et indicateurs visibles au siège en cours de projet, pour corriger à temps |
| **Rendre compte** aux bailleurs et aux donateurs (redevabilité) | rapports reconstitués à la main ; délai moyen de 4 à 6 semaines ; 70 rapports sur 280 (un sur quatre) remis en retard en 2026, contre 30 sur 240 en 2024 ; dépenses refusées passées de 1 % à 2 % des fonds des bailleurs ; résultats racontés aux donateurs « avec un an de retard » | **automatiser** la production des rapports à partir des données de suivi ; **informer** les donateurs ; **transformer** la redevabilité en argument de confiance |

**Activités de soutien** (0,5 pt) :
- **direction et finances** (infrastructure de l'organisation) : comptabilité des missions envoyée chaque mois par fichier, rapports financiers reconstitués ; rôle attendu : relier les dépenses des missions aux projets et aux conventions, pour réduire les dépenses refusées ;
- **ressources humaines** : 180 expatriés, 2 400 salariés nationaux, 600 bénévoles ; rôle actuel : paie et gestion des ressources humaines externalisées (annexe 1.1), sans lien avec les projets ; rôle attendu : des outils en plusieurs langues, que chacun peut utiliser sans formation lourde ;
- **logistique et achats** (support aux opérations) : achats locaux de matériels et de logiciels sans règle commune (annexe 1.3) ; rôle attendu : catalogue et achats encadrés ;
- **système d'information et qualité des programmes** (développement technologique) : un SI construit pays par pays, sans lien entre le siège et les missions ; rôle attendu : relier les activités, ce qui est la condition de toute la chaîne.

Le diagnostic est net : le SI soutient correctement quelques activités isolées (collecte mobile, dons), mais il **ne relie pas** les activités entre elles, alors que la valeur de KALIVÈNE dépend justement du lien entre la mobilisation des ressources, le terrain et la redevabilité.

*1.1 b) – L'alignement stratégique et trois orientations du système d'information*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation : le SI doit servir les objectifs du plan, et ses possibilités peuvent en retour ouvrir de nouvelles façons d'agir. Il ne se réduit pas au choix d'un logiciel.

| Orientation du SI | Objectif de « KALIVÈNE 2030 » servi | Constats des annexes |
|---|---|---|
| **1. Piloter tout le cycle de chaque projet dans un système commun au siège, aux missions et aux partenaires**, où chaque donnée (budget, indicateurs, dépenses, résultats) est saisie une fois et sert jusqu'au rapport (0,5 pt avec la définition) | objectif 1 : une plateforme unique, de l'appel du bailleur au rapport final, pour répondre plus vite et réduire les dépenses refusées | un appel pertinent sur cinq sans réponse en 2026 ; budget saisi quatre fois ; rapports en 6 semaines, un sur quatre en retard ; dépenses refusées doublées en deux ans (annexes 1.2 et 1.4) |
| **2. Concevoir le SI pour le terrain** : outils utilisables sans connexion permanente, en plusieurs langues et devises, légers sur les liaisons lentes, et reliés entre eux dans chaque mission (collecte mobile, listes, comptabilité) (0,5 pt) | objectif 4 : un numérique sobre et adapté au terrain ; il conditionne aussi l'objectif 1, puisque les données naissent sur le terrain | liaisons satellite ou mobiles, coupures fréquentes (annexe 1.1) ; une semaine de travail du responsable informatique par rapport ; collecte mobile « utile mais qui s'arrête là » (annexe 1.2) |
| **3. Relier la relation avec les donateurs aux résultats des projets** : les résultats et les témoignages des projets sont accessibles à la direction de la collecte, sans recherche par courriel (0,5 pt) | objectif 3 : fidéliser les donateurs réguliers et porter les dons et legs de 32 M€ à 40 M€ | outil des donateurs qui « ne sait rien des projets » ; résultats racontés « avec un an de retard » (annexe 1.2) |

Ces orientations disent ce que le SI doit permettre à KALIVÈNE de faire, avant tout choix d'outil : la plateforme TRAMÈDE n'est qu'un moyen de la première.

**Réponses tolérées**
- Orientation tirée de l'objectif 2 (capitaliser les savoir-faire : propositions et projets passés retrouvés et réutilisés d'un pays à l'autre), si elle est justifiée par un constat (références « cherchées dans les disques partagés », projets clos introuvables).
- Orientation « gouverner un SI commun au siège et aux missions » (règles, catalogue, arbitrages), si elle est reliée au plan et aux constats de l'annexe 1.3.
- Autre découpage des activités principales (par exemple « collecte des fonds privés » séparée de la « réponse aux appels des bailleurs », ou « logistique » placée dans les activités principales, puisqu'elle porte l'approvisionnement des distributions), s'il est justifié.
- Référence au modèle d'alignement stratégique (SAM) de Henderson et Venkatraman (1993) pour définir l'alignement, sans développement.

**Erreurs fréquentes**
- *Chaîne de valeur de Porter récitée sans adaptation (logistique interne, production, vente) ou sans le SI* (`JUR-T01` contextualiser) — la chaîne d'une ONG part des financeurs, passe par le terrain et revient vers eux par la redevabilité.
- *Rôle du SI décrit sans les chiffres de l'annexe 1.2* (`JUR-T08` exploiter toutes les annexes) — l'évolution de 2024 à 2026 est l'argument central.
- *Orientations réduites à « acheter la plateforme » ou « installer un logiciel »* (`JUR-G02` alignement réduit à un choix technique ; ET-06) — l'orientation dit ce que le SI doit permettre, au service d'un objectif du plan.
- *Analyse des règles des bailleurs, de la comptabilité des dépenses refusées ou du droit des associations* (`JUR-T07` répondre à la seule question posée) — les dépenses refusées sont un constat ; aucun droit n'est attendu.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de valeur, Porter, *Competitive Advantage*, 1985 | activités principales et de soutien ; rôle du SI dans chaque activité | `porter_chaine_valeur_1985` ; F01 § 2 | modèle théorique |
| Alignement stratégique ; modèle SAM, Henderson et Venkatraman, 1993 (réponse tolérée) | cohérence permanente entre stratégie de l'organisation et stratégie du SI | `henderson_venkatraman_1993` ; F01 § 1 | modèle théorique |

---

### 1.2 – L'organisation de la fonction système d'information entre le siège et les missions (2,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) » ; `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers ».

**Annexes mobilisées** : annexes 1.3 (note du responsable des SI, comité de direction), 1.1 (effectif, organigramme, connexions) et 1.6 (modèles d'organisation).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèles présentés avec leur principe, une force et une limite : centralisé, décentralisé, fédéré, hybride ; situation actuelle qualifiée (décentralisée de fait) | 0,5 |
| a-2 | Organisation recommandée (fédérée) et justifiée par le cas : douze missions éloignées et mal connectées, mais douze informatiques et trois outils de suivi qui s'ignorent ; partage des rôles entre la DSI du siège et les missions | 0,5 |
| a-3 | Place des responsables informatiques de mission : double rattachement (hiérarchique au chef de mission, fonctionnel au responsable des SI), missions, réseau animé, règles communes | 0,5 |
| b-1 | Première tension analysée (acteurs, cause, effet, chiffres) et moyen de la réduire | 0,5 |
| b-2 | Seconde tension, même exigence ; rôle d'arbitrage de la direction générale | 0,5 |

**Réponse attendue**

*1.2 a) – Les modèles d'organisation et la recommandation*

**Les modèles** (0,5 pt) :

| Modèle | Principe | Force | Limite |
|---|---|---|---|
| **Centralisé** | une seule DSI décide et opère pour toute l'organisation | cohérence, économies d'échelle, règles homogènes | éloignement du terrain, lenteur |
| **Décentralisé** | chaque entité gère son informatique | proximité, réactivité | doublons, incohérences, données non partagées |
| **Fédéré** | une DSI centrale porte la gouvernance, l'architecture, les règles et les services communs ; des équipes proches du terrain portent les besoins et le support de leur périmètre | équilibre entre cohérence et proximité | rôles et coordination à clarifier |
| **Hybride** | combinaison de modèles selon les domaines (par exemple services communs centralisés, support local décentralisé, ou une part externalisée) | adaptation fine | lisibilité, risque de zones grises |

KALIVÈNE vit aujourd'hui une organisation **décentralisée de fait** : douze responsables informatiques recrutés et rattachés par les missions, sans lien formel avec le siège ; environ 350 postes et 25 logiciels ou abonnements achetés en 2026 sans avis du siège ; trois outils différents de suivi des projets ; aucune règle commune.

**Recommandation** (0,5 pt) : une organisation **fédérée**. Une centralisation pure ne convient pas : depuis Lyon, une DSI de 19 personnes, qui met déjà 15 jours ouvrés en moyenne à traiter une demande, ne peut pas assurer le support de quarante bases reliées par satellite, dans des contextes de sécurité et des langues différents ; le directeur général ne veut pas que « le siège décide de tout depuis Lyon ». La décentralisation actuelle contredit le plan : une plateforme unique suppose des règles et des données communes. Le partage des rôles :
- **DSI du siège** : gouvernance et règles communes (choix des logiciels, matériels de référence, conservation des documents, nommage), architecture et plateforme commune (TRAMÈDE), catalogue des logiciels et des matériels autorisés, achats groupés, support de second niveau, animation du réseau des responsables informatiques ;
- **missions** : besoins propres, support de proximité, réseaux et équipements des bases, achats locaux dans le catalogue, remontée des besoins.

**La place des responsables informatiques de mission** (0,5 pt) :
- **double rattachement** : hiérarchique au chef de mission, qui garde la proximité, connaît le contexte et la sécurité, et fixe les priorités locales ; **fonctionnel** au responsable des systèmes d'information, qui fixe les règles, les objectifs techniques et les standards, donne un avis sur leur recrutement et sur leurs objectifs annuels ;
- **missions** : relais de la DSI dans la mission, garants des règles communes, référents de TRAMÈDE dans leur mission, support des équipes et des partenaires ;
- **réseau** : réunion mensuelle à distance des douze responsables avec la DSI, partage des solutions, entraide entre missions d'une même région ;
- **ce qu'ils cessent de faire** : acheter hors catalogue ou choisir seuls un outil de suivi des projets.

*1.2 b) – Deux tensions et les moyens de les réduire*

| Tension (annexe 1.3) | Analyse | Moyen de la réduire |
|---|---|---|
| **Opérations et missions face à la DSI : la vitesse contre la cohérence** (0,5 pt) | une demande attend 15 jours ouvrés ; les missions contournent la DSI (350 postes, 25 logiciels, trois outils de suivi) ; la directrice des opérations les approuve (« elle a des bénéficiaires à servir ») ; la DSI subit des choix qu'elle n'a pas faits | un **catalogue de services** avec des délais engagés (par exemple cinq jours ouvrés pour une demande courante), et un **catalogue de logiciels et de matériels autorisés** que les missions achètent elles-mêmes, sans attendre ; ce qui sort du catalogue passe par la DSI, qui s'engage sur un délai de réponse |
| **Collecte face à la DSI : l'autonomie contre l'unité du SI** (0,5 pt) | la direction de la collecte veut une équipe numérique de cinq personnes qui choisisse seule ses outils ; le directeur général refuse « une treizième informatique » ; le risque est un nouvel outil isolé, alors que l'objectif 3 exige justement de relier les donateurs aux projets | reconnaître une **équipe numérique métier** à la collecte (campagnes, parcours des donateurs, priorités), qui choisit ses outils **dans le cadre commun** fixé par la DSI (architecture, données, sécurité) ; un **correspondant de la DSI** dédié à la collecte ; tout nouvel outil est examiné au comité stratégique du SI |
| **Finances face à la DSI, et absence d'arbitrage de la direction générale** (réponse admise à la place de l'une des deux) | la directrice des finances juge la DSI coûteuse sans savoir ce qui sert les programmes ; le responsable des SI subit des reproches contradictoires ; « personne ne fixe les priorités » | un **comité stratégique du SI**, présidé par le directeur général, réunissant les directeurs et vous-même, qui fixe les priorités entre les demandes, arbitre les moyens et présente les dépenses du SI par grand usage (programmes, collecte, fonctionnement) |

Dans tous les cas, le moyen passe par une **instance d'arbitrage présidée par le directeur général** : les tensions viennent moins des personnes que de l'absence de règles du jeu.

**Réponses tolérées**
- Mention, en plus des quatre modèles demandés, des modèles bimodal ou externalisé (F01 § 4), s'ils sont correctement définis ; ils ne sont pas exigés.
- Modèle hybride recommandé (services communs centralisés pour la plateforme, les règles et les achats ; support décentralisé dans les missions), s'il est justifié par les mêmes faits : c'est en substance le modèle fédéré.
- Regroupement des responsables informatiques par région (Afrique de l'Ouest, Afrique centrale, Afrique de l'Est, Proche-Orient), avec un responsable régional rattaché à la DSI, s'il préserve la proximité des bases.
- Rattachement hiérarchique des responsables informatiques à la DSI, avec un lien fonctionnel avec le chef de mission, si le candidat voit qu'il éloigne la DSI du contexte local et se rapproche du modèle centralisé.
- Rattachement du responsable des systèmes d'information au directeur général, s'il est argumenté.

**Erreurs fréquentes**
- *Modèles récités sans recommandation, ou recommandation sans lien avec les faits de l'annexe 1.3* (`JUR-T01` ; `JUR-G05` analyser les déséquilibres organisationnels et recommander de façon réaliste).
- *Fédéré confondu avec décentralisé* (F01 § 8) — dans le modèle fédéré, les règles et la plateforme sont communes.
- *Centralisation totale recommandée sans tenir compte des liaisons lentes et de l'éloignement des bases* (`JUR-G05`).
- *Gestion des compétences, plans de formation ou droit du travail des salariés des missions développés* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles d'organisation de la fonction SI | centralisé, décentralisé, fédéré, hybride ; rattachement ; relations avec la direction générale et les métiers | F01 § 4 | notion de cours |
| Comitologie du SI | comité stratégique du SI, arbitrage des priorités | F02 § 6 | notion de cours |

---

### 1.3 – Le cycle d'un projet financé et les échanges avec les consortiums et les bailleurs (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.f` « Analyse des processus métiers et rôle des architectures SI dans leur rationalisation » ; `1.3.c` « Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (étapes, consortiums, bailleurs), 1.2 (chiffres), 1.5 A (périmètre de TRAMÈDE) et 1.6 (interopérabilité).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Processus métier défini ; trois ruptures de l'annexe 1.4, chacune avec son effet, appuyé sur un chiffre ou un fait | 0,5 |
| a-2 | Rationalisation par la plateforme : saisie unique, données partagées du lancement au rapport, liens avec la comptabilité des missions et la collecte mobile, rapports produits à partir des données, rôles et validations revus ; la plateforme ne suffit pas sans revoir le processus | 0,5 |
| b-1 | Mesure organisationnelle (règles d'échange avec les membres des consortiums, responsables, calendrier ; suivi des exigences des bailleurs) | 0,5 |
| b-2 | Mesure portant sur les données (format commun de KALIVÈNE, rubriques et identifiants communs, correspondance avec les modèles des bailleurs, saisie des membres dans un espace partagé) ; interopérabilité vue comme organisationnelle, sémantique et technique | 0,5 |

**Réponse attendue**

*1.3 a) – Trois ruptures et la rationalisation par la plateforme*

Un **processus métier** est un enchaînement d'activités, réalisées par plusieurs acteurs, qui part d'un événement déclencheur (ici, un appel d'un bailleur) et produit un résultat pour un bénéficiaire du processus (ici, un projet conduit et un rapport final accepté). Une **rupture** est un point où l'information ne passe pas d'une étape à l'autre sans ressaisie, attente ou perte.

**Trois ruptures** (0,5 pt ; trois parmi les suivantes) :

| Rupture (annexe 1.4) | Effet |
|---|---|
| **Le budget saisi quatre fois** : tableur de la proposition, outil de 2011, tableur de la mission, comptabilité de la mission, avec des écarts de libellés | temps perdu, écarts entre ce que le bailleur a accepté et ce que suit la mission ; rapprochements à la main au moment du rapport |
| **Trois outils qui ne se parlent pas pendant l'exécution** : comptabilité de la mission, collecte mobile, listes de bénéficiaires en tableurs ; le siège ne voit rien avant le rapport | rapports reconstitués à la main : délai moyen passé de 4 à 6 semaines, 70 rapports sur 280 (un sur quatre) en retard en 2026 ; une semaine du responsable informatique par rapport (annexe 1.2) ; aucune correction possible en cours de projet |
| **Une veille sans liste commune** | deux missions ont préparé une réponse au même appel ; 40 appels pertinents sur 200 (un sur cinq) sans réponse à temps en 2026 |
| **Des rapports mis à la main dans une vingtaine de modèles et déposés sur douze portails**, et des données de consortium consolidées à la main | sept rapports de consortium sur dix en retard en 2026 |
| **Une clôture sans dossier complet** | projets clos difficiles à retrouver et à réutiliser pour la proposition suivante |

**Rationalisation par la plateforme TRAMÈDE** (0,5 pt) :
- **une donnée saisie une seule fois** : le budget et les indicateurs de la proposition deviennent, à la signature, ceux de la convention, puis ceux du suivi de la mission ; plus de recopie ;
- **un dossier unique par projet**, de la veille à la clôture, visible du siège, de la mission et, pour leur part, des partenaires ;
- **des liens avec les outils qui restent en place** : les dépenses de la comptabilité de la mission et les activités de la collecte mobile alimentent le suivi, au lieu d'être exportées et recoupées ;
- **des rapports produits à partir des données du suivi**, mis en forme selon le modèle de chaque bailleur ;
- **un processus revu, pas seulement outillé** : liste commune des appels avec une décision « répondre ou non » ; validations définies (qui valide le budget, qui valide le rapport) ; échéances des rapports suivies et alertées.

La plateforme ne rationalise le processus que si les étapes et les rôles sont revus en même temps : informatiser les ressaisies actuelles ne ferait que les déplacer.

*1.3 b) – Deux mesures de cohérence avec les consortiums et les bailleurs*

L'**interopérabilité** ne se limite pas à la technique : des organisations échangent sans ressaisie si elles s'accordent sur les responsabilités et les processus (niveau organisationnel), sur le sens des données (niveau sémantique) et sur les formats (niveau technique) (annexe 1.6).

1. **Mesure organisationnelle** (0,5 pt) : des **règles d'échange des données** négociées avec chaque membre dès le montage de la proposition et annexées à l'accord du consortium : données dues, modèle du chef de file, calendrier (données remises par exemple trois semaines avant l'échéance du bailleur), un responsable désigné chez chaque membre, une réunion de consolidation avant chaque rapport. Au siège, un **responsable des exigences de chaque bailleur** tient une fiche par bailleur (modèle de rapport, portail, échéances, règles de dépenses connues), mise à disposition des missions dès la proposition.
2. **Mesure portant sur les données** (0,5 pt) : un **format commun de KALIVÈNE**, avec des rubriques budgétaires et des identifiants communs (convention, projet, membre, période), utilisé par tous les membres du consortium ; une **table de correspondance** par bailleur, entre ce format et chacun de la vingtaine de modèles de rapport, tenue à jour au siège. À terme, les membres saisissent leurs données directement dans un **espace partenaire** de la plateforme, avec des droits limités à leur part du projet.

**Réponses tolérées**
- Processus représenté sous forme de schéma ou de tableau par acteur (siège, mission, partenaire local, bailleur), s'il fait apparaître les ruptures.
- Autres ruptures tirées de l'annexe 1.4 (plusieurs versions du budget, références recopiées à la main, outil de 2011 mis à jour « quand on y pense »), si leur effet est précisé.
- Mesure organisationnelle portée par une instance de coordination des consortiums ou par une charte commune à tous les consortiums dont KALIVÈNE est chef de file.
- Mesure de données fondée sur des formats ouverts et documentés pour les échanges avec les membres, si les rubriques communes sont prévues.

**Erreurs fréquentes**
- *Ruptures citées sans leur effet ni les chiffres* (`JUR-T03` analyser, ne pas décrire ; `JUR-T08`).
- *Rationalisation réduite à l'achat de la plateforme* (`JUR-T03` analyser, ne pas décrire ; F05 § 7) — le processus et les rôles sont à revoir.
- *Interopérabilité réduite aux formats de fichiers ou aux interfaces techniques* (ET-36) — la cohérence entre organisations passe d'abord par des règles et des responsables.
- *Modèle des données des conventions et des indicateurs, ou dictionnaire des indicateurs* (`JUR-T07`) — non demandé dans ce dossier.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Processus métier, cartographie des processus | étapes, acteurs, ruptures | F03 § 2 | notion de cours |
| Interopérabilité et cohérence inter-organisationnelle | niveaux technique, sémantique, organisationnel ; règles d'échange, format commun | F03 § 3 ; F07 § 7 | notion de cours |

---

### 1.4 – La conduite du projet TRAMÈDE (3,5 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.b` « Méthodologies de gestion de projet (cycle en V, agile, hybride) » ; `1.5.d` « Planification des ressources, délais, coûts et qualité » ; `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique » ; `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) » ; `1.5.f` « Mise en œuvre et contrôle du plan qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (note de cadrage, cahier des charges, outil de 2011, paramétrage, tâches, plan qualité et recette), 1.1 (connexions, missions) et 1.6 (cycle en V, Scrum, recette et plan qualité).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cycle en V et méthodes agiles présentés ; approche hybride justifiée par le cas : socle en V (reprise des données, liens avec la comptabilité et la collecte mobile, recette formelle, forfait), itérations avec les référents des missions pour les écrans, les rapports et les usages de terrain, déploiement par vagues | 0,5 |
| b-1 | Gantt lisible : neuf tâches, semaines de début et de fin, antériorités respectées, tâches parallèles (B avec A, E et F pendant le pilote), ressources, deux jalons | 0,5 |
| b-2 | Durée totale de 40 semaines (4 + 2 + 12 + 2 + 4 + 16), fin en août 2028 ; jalon de mise en service des missions pilotes à la fin de la semaine 6 (décembre 2027), décision de généraliser à la fin de la semaine 20 (fin mars 2028) | 0,5 |
| c-1 | Deux faiblesses du cahier des charges au regard du terrain, chacune reformulée en exigence vérifiable (critère mesurable de recette) | 0,5 |
| c-2 | Deux autres faiblesses, même exigence | 0,5 |
| d-1 | Deux risques, l'un de maintenance lié à l'outil de 2011, l'autre d'évolutivité lié au paramétrage (60 demandes, 15 développements spécifiques, quatre versions par an), chacun avec une mesure | 0,5 |
| e-1 | Résultats comparés aux cinq critères (aucun n'est atteint), couverture des tests critiquée ; mise en service refusée en l'état, proposition de l'intégrateur écartée ; conditions précises (corrections, nouvelle recette avec un essai hors connexion dans les bases pilotes, procès-verbal par la maîtrise d'ouvrage, retour arrière prévu) | 0,5 |

**Réponse attendue**

*1.4 a) – Une approche hybride*

Le **cycle en V** enchaîne l'expression du besoin, la spécification, la conception et la réalisation, puis remonte par les tests et la recette, chacun en miroir d'une étape de conception ; il convient à un besoin stable, contractualisé au forfait, avec une recette formelle, mais il découvre tard les écarts (effet tunnel). Les **méthodes agiles**, comme Scrum (annexe 1.6), procèdent par cycles courts d'un mois au plus, chacun livrant un incrément utilisable, avec un Product Owner qui ordonne les besoins ; elles conviennent à un besoin incertain, à condition que les utilisateurs soient disponibles. L'**approche hybride** combine les deux (0,5 pt avec la justification).

Elle convient à TRAMÈDE :
- **en V pour le socle** : la reprise des données de l'outil de 2011, les liens avec la comptabilité des missions et la collecte mobile, et la recette de chaque lot appellent des spécifications précises, des contrôles formels et un procès-verbal ; le contrat au forfait déjà signé avec VERNOLAC Intégration suppose des livrables définis ;
- **en itérations pour les usages** : les écrans de suivi, les rapports aux bailleurs et les échanges avec les consortiums (second lot) sont mal connus du siège, comme le montre un cahier des charges rédigé à Lyon qui ignore les langues, les devises et les coupures ; des cycles de deux à quatre semaines pendant le paramétrage du second lot, avec démonstration aux référents des missions pilotes, font remonter les besoins du terrain tôt, au lieu de les découvrir en recette, comme pour le premier lot ; une référente de la direction des opérations joue le rôle de Product Owner et ordonne les 60 demandes d'adaptation ;
- **par incréments pour le déploiement** : deux missions pilotes, un bilan, puis dix missions : chaque étape corrige la suivante.

*1.4 b) – Le diagramme de Gantt, la durée et les jalons*

Semaine 1 = première semaine de novembre 2027 ; quatre semaines par mois ; une tâche commence dès que ses antériorités sont achevées.

| Tâche | Durée | Antériorités | Semaines | Mois | Ressources | Barre (une case = quatre semaines, de novembre 2027 à août 2028) |
|---|---|---|---|---|---|---|
| A – Correction des anomalies du premier lot et nouvelle recette | 4 | — | 1 à 4 | novembre 2027 | VERNOLAC Intégration, référents du siège | ■□□□□□□□□□ |
| B – Reprise des données des 130 conventions en cours | 4 | — | 1 à 4 | novembre 2027 | M. Gilles PERNOUX, VERNOLAC Intégration | ■□□□□□□□□□ |
| C – Formation des référents des missions pilotes | 2 | A, B | 5 à 6 | décembre 2027 | VERNOLAC Intégration, responsables informatiques des missions pilotes | □◧□□□□□□□□ |
| ◆ Jalon 1 : mise en service dans les deux missions pilotes | — | C | fin de la semaine 6 | mi-décembre 2027 | — | |
| D – Pilote dans les deux missions | 12 | C | 7 à 18 | décembre 2027 à mars 2028 | missions pilotes, référents du siège | □◨■■◧□□□□□ |
| E – Paramétrage du second lot | 8 | A | 5 à 12 | décembre 2027 à janvier 2028 | VERNOLAC Intégration, DSI du siège | □■■□□□□□□□ |
| F – Recette du second lot | 4 | E | 13 à 16 | février 2028 | référents du siège, VERNOLAC Intégration | □□□■□□□□□□ |
| G – Bilan du pilote et ajustements | 2 | D, F | 19 à 20 | mars 2028 | comité de direction, VERNOLAC Intégration | □□□□◨□□□□□ |
| ◆ Jalon 2 : décision de généraliser la plateforme | — | G | fin de la semaine 20 | fin mars 2028 | — | |
| H – Formation des référents des dix autres missions | 4 | G | 21 à 24 | avril 2028 | VERNOLAC Intégration, référents du siège | □□□□□■□□□□ |
| I – Déploiement dans les dix autres missions | 16 | H | 25 à 40 | mai à août 2028 | missions, DSI du siège, VERNOLAC Intégration | □□□□□□■■■■ |

(■ mois entier ; ◧ première moitié du mois ; ◨ seconde moitié du mois ; ◆ jalon.)

Le projet restant à conduire dure **40 semaines** : la suite la plus longue est A (ou B), C, D, G, H, I, soit 4 + 2 + 12 + 2 + 4 + 16 = 40 semaines. Il s'achève à la **fin d'août 2028** (semaine 40), date d'arrêt de l'outil de 2011. Le second lot (E puis F, semaines 5 à 16) est paramétré et recetté pendant le pilote et finit avant lui (semaine 16 contre 18) : il ne retarde pas le bilan. Le **jalon 1**, mise en service dans les missions pilotes, tombe à la **fin de la semaine 6, mi-décembre 2027** ; le **jalon 2**, décision de généraliser, à la **fin de la semaine 20, fin mars 2028** (0,5 pt pour le Gantt, 0,5 pt pour la durée et les jalons).

Le jalon 1 dépend de la nouvelle recette de la tâche A (question e) et de la reprise des données, qui repose sur une seule personne (question d) : ce sont les deux points à surveiller.

*1.4 c) – Quatre faiblesses du cahier des charges et leur reformulation*

Une exigence est **vérifiable** si l'on peut dire, à la recette, si elle est satisfaite : elle porte un critère mesurable et un cas de test.

| Exigence (annexe 1.5 B) | Faiblesse au regard du terrain | Exigence reformulée et vérifiable |
|---|---|---|
| E1 « L'interface est en français. » | trois missions travaillent en anglais et deux en arabe, dont la mission pilote du pays K ; équipes nationales et partenaires locaux exclus de fait | l'interface, les messages et les rapports internes sont disponibles en français, en anglais et en arabe ; chaque utilisateur choisit sa langue ; recette : 100 % des écrans du premier lot vérifiés dans les trois langues par un référent de chaque langue |
| E2 « Une connexion à internet est nécessaire pour toute saisie. » | dans les bases, la connexion est coupée plusieurs heures par jour ; le progiciel a pourtant un mode hors connexion | toutes les saisies du suivi et de la collecte sont possibles sans connexion pendant au moins trois jours, puis synchronisées au retour du réseau sans perte ni doublon ; recette : essai de deux jours dans une base de chaque mission pilote, 100 % des saisies retrouvées une seule fois |
| E3 « Les montants sont exprimés en euros. » | les dépenses sont payées en monnaie locale ; plusieurs bailleurs financent en dollars | chaque budget et chaque dépense sont saisis dans leur devise d'origine et convertis dans la devise de la convention, avec le taux et sa date enregistrés ; recette : cas de test dans trois devises, montants convertis identiques au calcul de référence |
| E4 « L'outil doit être simple et rapide. » | exigence vague, impossible à recetter ; sur liaison satellite, la page de suivi s'affiche en 40 secondes | une page de suivi d'un projet s'affiche en moins de 10 secondes sur la liaison d'une base pilote ; un référent de mission saisit une activité en moins de trois minutes après une demi-journée de formation |

(0,5 pt pour deux faiblesses reformulées, 0,5 pt pour les deux autres.)

*1.4 d) – Deux risques de maintenance et d'évolutivité*

| Risque | Cause (annexe 1.5) | Mesure (0,5 pt pour les deux) |
|---|---|---|
| **Maintenance : perte de l'outil de 2011 ou de ses données avant la fin de la reprise** | un seul technicien sait le faire fonctionner et le corriger, sans aucune documentation ; base locale sur un serveur du siège ; bailleurs en double et champs vides ; les 130 conventions en cours doivent être reprises avant le pilote (tâche B), et l'outil doit tenir jusqu'en août 2028 | binôme immédiat avec M. Gilles PERNOUX et documentation minimale de l'outil et de sa base ; copie complète de la base avant tout ; gel de toute évolution de l'outil ; nettoyage des données (bailleurs en double, champs obligatoires) avant la reprise, migration à blanc puis contrôle des 130 conventions par les missions ; passage en consultation seule après la reprise, archivage des 600 conventions à l'arrêt |
| **Évolutivité : un progiciel en ligne alourdi de développements spécifiques** | 60 demandes d'adaptation sans instance qui décide ; 15 développements spécifiques proposés par l'intégrateur ; l'éditeur publie quatre versions par an | chaque version peut casser les développements spécifiques, qu'il faudra retester et faire corriger par VERNOLAC Intégration, ce qui accroît la dépendance envers elle et le coût de maintenance. Mesure : règle « le standard d'abord » ; instance d'arbitrage des demandes présidée par la maîtrise d'ouvrage (question 1.5) ; développement spécifique admis seulement pour une exigence forte (modèle d'un bailleur, par exemple), documenté et remis à KALIVÈNE ; tests de non-régression à chaque version de l'éditeur |

*1.4 e) – La recette du premier lot et la mise en service des missions pilotes*

| Critère d'acceptation du plan qualité | Résultat | Appréciation |
|---|---|---|
| Aucune anomalie bloquante | 2 bloquantes | non atteint |
| Au plus 5 anomalies majeures, chacune datée | 12 majeures | non atteint |
| Au moins 95 % de cas de test réussis | 170 sur 200, soit 85 % (il manque 20 cas réussis) | non atteint |
| Essai hors connexion réussi dans une base | 30 saisies perdues sur 300 (10 %) et 15 doublées (5 %) ; mode hors connexion non paramétré | non atteint |
| Page de suivi en moins de 10 secondes, au siège comme dans une base | 3 secondes au siège, 40 secondes dans la base, quatre fois le seuil | non atteint dans la base |

**Aucun des cinq critères n'est atteint.** La recette est en outre **mal couverte** : tous les cas étaient en français, en euros, sur des projets du siège, et testés au siège ; elle n'a pas éprouvé ce qui fait la difficulté du pilote (une mission arabophone, des devises locales, des coupures). L'une des deux anomalies bloquantes touche justement le terrain : la synchronisation après une coupure s'arrête sans message, ce qui fait perdre des données sans que l'utilisateur le sache.

**Décision** : la mise en service dans les missions pilotes **ne peut pas être décidée en l'état**. La recette n'est pas prononcée, et la proposition de VERNOLAC Intégration de « corriger le reste en cours de pilote » est écartée : elle ferait des missions pilotes des testeurs, avec des pertes de données et des équipes découragées dès le départ.

**Conditions** de la mise en service au jalon 1 (fin de la semaine 6) :
- les 2 anomalies bloquantes corrigées, au plus 5 majeures restantes, chacune avec une date de correction, pendant la tâche A ;
- le mode hors connexion paramétré, puis un **nouvel essai** dans une base de chacune des deux missions pilotes, sans perte ni doublon ;
- une page de suivi sous 10 secondes dans les bases pilotes (pages allégées) ;
- des cas de test complétés par les référents des missions pilotes : langues, devises, saisie sur le terrain ; au moins 95 % de cas réussis ;
- un **procès-verbal** signé par la directrice des opérations, maître d'ouvrage, éventuellement avec des réserves limitées aux anomalies mineures ;
- un **retour arrière** prévu : les tableurs de suivi des missions pilotes sont conservés pendant les premières semaines du pilote.

Si ces conditions ne sont pas réunies à la fin de la semaine 4, le jalon 1 est décalé, et tout le planning avec lui : c'est une décision du comité de pilotage, pas de l'intégrateur.

**Réponses tolérées**
- Cycle en V pour tout le premier lot et itérations pour le seul second lot, s'il est justifié.
- Gantt dessiné à la main plutôt qu'en tableau, s'il porte les semaines, les antériorités, les ressources et les jalons ; dates exprimées en dates calendaires, si la convention de l'annexe est appliquée.
- Autres faiblesses du cahier des charges : E5 (« produits automatiquement » : pour quels bailleurs, dans quels modèles ? exigence reformulée : rapports produits dans les modèles des dix bailleurs les plus importants, sans retouche, vérifiés sur un rapport réel de chacun) ; E7 (quelles données, de quelle qualité ? reprise des 130 conventions en cours, contrôlées à 100 % par les missions) ; E8 (accès refusé aux équipes de terrain, aux responsables informatiques et aux partenaires locaux qui saisissent les données ; accès par rôle et par mission).
- Risque de dépendance à l'intégrateur ou risque lié aux quatre versions par an présentés comme risque d'évolutivité ; risque de sécurité des données pendant la reprise, s'il est relié à un fait de l'annexe.
- Mise en service limitée à la seule mission du pays A après la nouvelle recette, si le candidat en voit l'intérêt (mission la mieux connue) et la limite (la mission arabophone du pays K reste à éprouver).

**Erreurs fréquentes**
- *Méthodes récitées sans choix justifié par le cas, ou agilité présentée comme l'absence de cahier des charges* (`JUR-P02` méthodes de projet comparées dans le contexte ; ET-32).
- *Gantt sans jalons, sans ressources ou qui fait commencer le pilote avant la formation* (`JUR-P01` Gantt lisible et pertinent) ; durées de toutes les tâches additionnées (56 semaines) au lieu de la suite la plus longue.
- *Exigences reformulées sans critère mesurable* (« l'outil doit être ergonomique ») (`JUR-T03`) — une exigence vérifiable porte son critère de recette.
- *Risques génériques (« risque technique ») sans lien avec l'outil de 2011 ou les 15 développements spécifiques* (`JUR-T08`).
- *Mise en service acceptée parce que 85 % des tests sont réussis, ou recette jugée sur les seuls chiffres sans voir que les tests ignorent le terrain* (`JUR-T03`) — aucun critère n'est atteint.
- *Chiffrage du projet ou registre coté des risques* (`JUR-T07`) — non demandés ; l'aspect budgétaire détaillé est hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| The Scrum Guide, Schwaber et Sutherland, novembre 2020 | cycles d'un mois au plus, Product Owner, incrément | `scrum_guide_2020` ; F05 § 2.2 | en vigueur |
| Cycle en V, approche hybride | phases et recette en miroir ; socle en V, modules en itérations | F05 § 2.1 et § 2.3 | notion de cours |
| Cahier des charges | exigences vérifiables, critères d'acceptation | F05 § 3 | notion de cours |
| Diagramme de Gantt | tâches, antériorités, ressources, jalons | F05 § 4 | notion de cours |
| Risques du projet ; maintenance corrective et évolutive | maintenance, évolutivité, mesures | F05 § 5 et § 6 | notion de cours |
| Plan qualité, recette, mise en production | critères d'acceptation, gravité des anomalies, procès-verbal, retour arrière | F05 § 6 | notion de cours |

---

### 1.5 – Le pilotage de la prestation de VERNOLAC Intégration (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.e` « Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) » ; `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (prestation, recette, paramétrage, planning) et 1.1 (organigramme).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Instance de suivi : composition, fréquence, ordre du jour, décisions (dont l'arbitrage des demandes d'adaptation) ; risque couvert (retards découverts trop tard, décisions non prises) | 0,5 |
| 2 | Trois indicateurs de suivi complets (formule, source, fréquence, cible, axe), mesurés par KALIVÈNE, chacun relié au risque qu'il couvre | 0,5 |
| 3 | Clause d'audit à négocier par l'avenant : qui audite, sur quoi, quand, avec quel accès et quelle suite ; risque couvert | 0,5 |

**Réponse attendue**

Aujourd'hui, la prestation n'est pas pilotée : échanges par courriel, retard de trois semaines découvert à la livraison, recette du premier lot qui n'atteint aucun critère, 60 demandes d'adaptation sans décision. Le dispositif doit tenir jusqu'à la fin du déploiement, en août 2028.

**L'instance de suivi** (0,5 pt) : un **comité de pilotage de la prestation**, mensuel, tous les quinze jours pendant le pilote. Il réunit, pour KALIVÈNE, vous-même ou le responsable des systèmes d'information comme responsable du contrat, la directrice des opérations (maître d'ouvrage), les référents du siège et des missions pilotes ; pour VERNOLAC Intégration, son chef de projet et un responsable de la société. Il examine l'avancement au regard du planning, les indicateurs, les anomalies, les demandes d'adaptation (qu'il accepte ou refuse, selon la règle « le standard d'abord »), les risques, et il décide le passage des jalons. Un point hebdomadaire entre les chefs de projet le prépare. **Risque couvert** : des retards annoncés trop tard et des décisions qui ne sont prises par personne.

**Trois indicateurs de suivi** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe | Risque couvert |
|---|---|---|---|---|---|---|
| Taux de livrables remis à la date du planning | livrables remis à la date prévue / livrables prévus sur la période × 100 | planning du projet et procès-verbaux de livraison tenus par la DSI du siège | mensuelle | 100 % ; tout retard annoncé au moins deux semaines avant | processus | retard sur le jalon 1 et sur le déploiement |
| Taux de cas de test réussis à la première recette d'une livraison | cas de test réussis / cas de test exécutés × 100 | cahier de recette tenu par les référents de KALIVÈNE | à chaque livraison | au moins 95 % | processus | paramétrage de mauvaise qualité, découvert trop tard |
| Taux de correction dans les délais des anomalies bloquantes et majeures | anomalies bloquantes corrigées en deux jours ouvrés et majeures en dix jours ouvrés / anomalies bloquantes et majeures signalées × 100 | outil de suivi des anomalies de KALIVÈNE (date du signalement et date de la correction vérifiée) | hebdomadaire pendant le pilote, mensuelle ensuite | 100 % | processus | pilote et déploiement perturbés par des anomalies non corrigées |

Ces indicateurs sont mesurés par KALIVÈNE à partir de ses propres outils, et non sur les seuls comptes rendus de l'intégrateur.

**La clause d'audit** (0,5 pt) : l'avenant donne à KALIVÈNE, ou à un tiers qu'elle mandate, le **droit de vérifier** la prestation : la conformité du paramétrage aux exigences, la documentation des paramétrages et des développements spécifiques, la qualité de la reprise des données, les moyens affectés au projet et la protection des données confiées (données des projets et des bénéficiaires). L'audit a lieu au moins une fois par lot et à la demande, avec un préavis fixé ; l'intégrateur donne accès aux environnements, aux documents et aux journaux ; les constats donnent lieu à un plan d'action suivi en comité de pilotage. **Risque couvert** : KALIVÈNE ne peut pas vérifier ce que l'intégrateur déclare, et risque de dépendre d'un paramétrage qu'elle ne connaît pas.

**Réponses tolérées**
- Trois niveaux d'instances (stratégique, pilotage, opérationnel), si le comité de pilotage y figure avec ses décisions.
- Autres indicateurs, s'ils sont complets :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des demandes d'adaptation traitées par le paramétrage standard | demandes d'adaptation acceptées et traitées sans développement spécifique / demandes d'adaptation acceptées × 100 | registre des demandes d'adaptation tenu par le comité de pilotage | mensuelle | au moins 80 % | processus |
| Stabilité de l'équipe de l'intégrateur | membres de l'équipe de VERNOLAC Intégration présents au début et à la fin du mois / membres prévus au contrat × 100 | liste nominative de l'équipe remise chaque mois au comité de pilotage | mensuelle | au moins 90 % ; tout remplacement annoncé deux semaines avant | apprentissage |
| Satisfaction des référents des missions après chaque formation | référents satisfaits ou très satisfaits / référents formés × 100 | questionnaire remis aux référents à la fin de chaque formation | à chaque formation | au moins 80 % | client |

- Pénalités de retard ou plan de réversibilité proposés en complément, si la réponse ne développe aucune analyse juridique.

**Erreurs fréquentes**
- *Indicateurs génériques, incomplets ou mesurés par l'intégrateur seul* (ET-18 ; `JUR-A02` justifier chaque choix) — chaque indicateur est relié à un risque du cas.
- *Analyse juridique du contrat ou de la responsabilité de l'intégrateur* (`JUR-T07` ; limite du programme 1.4) — la clause est traitée en principe, comme objet de l'avenant.
- *Instance sans pouvoir de décision* (`JUR-G05`) — le comité arbitre les demandes d'adaptation et décide le passage des jalons.
- *Choix d'un autre type de contrat ou procédure de choix d'un prestataire* (`JUR-T07`) — le forfait est signé ; aucune procédure n'est à organiser.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance de la relation avec un prestataire | comités, indicateurs mesurés par le client, revue | F04 § 5 ; F02 § 6 | notion de cours |
| Clauses critiques ; risques de la relation | clause d'audit, dépendance, dérive de qualité | F04 § 4 et § 6 | notion de cours |

---

## DOSSIER 2 – ORGANISER LES DONNÉES DES PROGRAMMES ET DES DONATEURS ET CAPITALISER LES SAVOIR-FAIRE (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données des conventions, des projets et des indicateurs | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) ; `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 3,5 |
| 2.2 L'analyse des arrêts de dons | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model | 3 |
| 2.3 La valeur du fichier des donateurs | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques ; `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 1,5 |
| 2.4 La capitalisation des savoir-faire entre pays | `1.6.b` Architecture fonctionnelle des systèmes de knowledge management ; `1.6.a` Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle ; `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ; `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 3,5 |
| 2.5 Les registres distribués | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) ; `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT | 1,5 |
| **Dossier 2 – Organiser les données des programmes et des donateurs et capitaliser les savoir-faire** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, dictionnaire et dimensions de la qualité, chaîne de traitement, analyses descriptive et prédictive, choix d'une représentation, actif immatériel, finalité des données, connaissances tacites et explicites, modèle SECI, outils de la gestion des connaissances, registre distribué et typologie des applications) environ 3 points (la moitié des items 2.1 a-1, 2.1 a-4, 2.1 b-1, 2.2 a-1, 2.2 c-1, 2.3 a-1, 2.3 b-1, 2.4 a-1, 2.4 a-2, 2.4 b-1, 2.5-1 et 2.5-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10 points, soit plus de 75 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les données des conventions, des projets et des indicateurs (3,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (six entités, quatre associations hiérarchiques, deux associations plusieurs à plusieurs porteuses d'attributs, des cardinalités minimales nulles à lire dans le texte) ; `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », dictionnaire commun des indicateurs et règles de qualité des mesures. Aucune requête ; modèle physique seulement nommé ; aucune dépense dans le modèle ; aucun format d'échange avec les bailleurs.

**Annexes mobilisées** : annexe 2.1 (constats sur les conventions, les indicateurs et les mesures ; règles de gestion RG1 à RG6) ; annexe 1.1 (38 bailleurs, 96 projets, douze pays, quarante bases, outil de suivi des conventions de 2011, application de collecte mobile) ; annexe 2.6 (DAMA-DMBOK).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Six entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG6, sans attribut répété d'une entité à l'autre ; la base traitée en attribut de la mesure, avec une justification | 0,5 |
| a-2 | Associations signer, se dérouler, concerner et porter, avec leurs cardinalités lues dans les deux sens | 0,5 |
| a-3 | Associations plusieurs à plusieurs financer et suivre, avec leurs attributs (part de financement, cible) et leurs cardinalités, dont la cardinalité 0,n de l'indicateur dans suivre (indicateur du dictionnaire encore suivi par aucun projet) | 0,5 |
| a-4 | Règles de passage énoncées ; modèle logique de huit tables, clés primaires, clés étrangères (#), tables Financement et Suivi à clé composée portant leurs attributs | 0,5 |
| b-1 | Dictionnaire des données défini ; rubriques du dictionnaire commun des indicateurs (définition, unité, mode de calcul et d'agrégation, période, source, propriétaire, version, libellés en plusieurs langues…) | 0,5 |
| b-2 | Exemple « ménages ayant accès à l'eau potable » rempli : une définition tranchée, une unité, une période, une règle d'agrégation ; les deux autres mesures de l'annexe deviennent des indicateurs distincts ; l'addition des 450 000 critiquée | 0,5 |
| b-3 | Deux règles de qualité des mesures, chacune rattachée à une dimension (unicité, complétude, cohérence…) et à un constat de l'annexe 2.1 A ; le moment du contrôle et son responsable sont valorisés, non exigés | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour les associations plusieurs à plusieurs) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Bailleur** (<u>code_bailleur</u>, nom_bailleur, type_bailleur) (RG1) ;
- **Convention** (<u>num_convention</u>, montant_convention, devise, debut_convention, fin_convention) (RG2) ;
- **Projet** (<u>code_projet</u>, intitule_projet, secteur, debut_projet, fin_projet) (RG3) ;
- **Pays** (<u>code_pays</u>, region, langue_travail) (RG4) ;
- **Indicateur** (<u>code_indicateur</u>, libelle_indicateur, definition, unite) (RG5) ;
- **Mesure** (<u>num_mesure</u>, periode, base, valeur, date_saisie) (RG6).

Chaque propriété n'apparaît qu'une fois dans le modèle : les dates de la convention et celles du projet portent des noms distincts. Le **code du bailleur** répond au constat de l'annexe 2.1 A (une fondation sous trois noms) : le nom n'est qu'un attribut. La **base** reste un attribut de la mesure, car les règles de gestion ne lui donnent aucune propriété propre ; la devise reste un attribut de la convention. L'**unité** est portée par l'indicateur, et non par la mesure : toutes les mesures d'un même indicateur s'expriment dans la même unité.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| signer | Bailleur **1,n** — Convention **1,1** | un bailleur a signé au moins une convention ; une convention est signée par un seul bailleur (RG1, RG2) |
| se_derouler | Projet **1,1** — Pays **1,n** | un projet se déroule dans un seul pays ; un pays accueille au moins un projet (RG4) |
| concerner | Mesure **1,1** — Projet **0,n** | une mesure concerne un seul projet ; un projet peut n'avoir encore aucune mesure (RG6) |
| porter | Mesure **1,1** — Indicateur **0,n** | une mesure porte sur un seul indicateur ; un indicateur peut n'avoir encore aucune mesure (RG6) |
| financer (part_financement) | Convention **1,n** — Projet **1,n** | une convention finance au moins un projet ; un projet est financé par au moins une convention ; la part affectée dépend du couple convention-projet (RG3) |
| suivre (cible) | Projet **1,n** — Indicateur **0,n** | un projet suit au moins un indicateur ; un indicateur du dictionnaire peut n'être encore suivi par aucun projet ; la cible dépend du couple projet-indicateur (RG5) |

Deux points font la qualité du modèle. D'abord, **financer** est une association plusieurs à plusieurs : c'est ce qui explique l'écart entre les 130 conventions en cours et les 96 projets en cours, et ce que l'outil de 2011 ne sait pas représenter (projets écrits dans un commentaire). Les cardinalités minimales **0** de l'indicateur (dans suivre et dans porter) et du projet (dans concerner) se lisent dans RG5 et RG6 : le dictionnaire peut contenir des indicateurs que personne ne suit encore, et un projet qui démarre n'a pas encore de mesure. Ensuite, la **part de financement** et la **cible** sont des attributs d'association : elles ne dépendent ni de la convention seule ni du projet seul, ni de l'indicateur seul, mais du couple. Le modèle n'exprime pas, par ses seules clés, qu'une mesure ne peut porter que sur un indicateur suivi par le projet : c'est une règle applicative, ou une contrainte qu'on obtient en faisant référencer la table Suivi par la mesure (valorisé, non exigé).

**Le modèle logique** (0,5 pt) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (signer, se_derouler, concerner, porter), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée, la cardinalité étant 1,1 ;
3. une association dont toutes les pattes ont une cardinalité maximale n (financer, suivre) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; ses attributs deviennent des colonnes de cette table.

- Bailleur (<u>code_bailleur</u>, nom_bailleur, type_bailleur)
- Convention (<u>num_convention</u>, montant_convention, devise, debut_convention, fin_convention, #code_bailleur)
- Pays (<u>code_pays</u>, region, langue_travail)
- Projet (<u>code_projet</u>, intitule_projet, secteur, debut_projet, fin_projet, #code_pays)
- Indicateur (<u>code_indicateur</u>, libelle_indicateur, definition, unite)
- Mesure (<u>num_mesure</u>, periode, base, valeur, date_saisie, #code_projet, #code_indicateur)
- Financement (<u>#num_convention, #code_projet</u>, part_financement)
- Suivi (<u>#code_projet, #code_indicateur</u>, cible)

Les cardinalités minimales 1 (une convention finance au moins un projet, un projet est financé par au moins une convention et suit au moins un indicateur) ne se traduisent pas par une clé : elles se contrôlent à la saisie. Le modèle physique (types, index sur les clés étrangères, liste fermée des types de bailleurs et des secteurs, contrôle que les parts d'une convention ne dépassent pas 100 %) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – Le dictionnaire commun des indicateurs et deux règles de qualité*

**Le dictionnaire des données** (0,5 pt avec les rubriques) est le référentiel qui décrit chaque donnée de façon univoque : nom, définition, format, domaine de valeurs, règle de calcul, source, propriétaire (F07 § 1). Pour des indicateurs de résultats, il fixe ce que l'on compte, comment et quand, pour que des valeurs relevées dans douze pays soient comparables et puissent, ou non, s'additionner ; le DAMA-DMBOK (annexe 2.6) range ce travail dans la gestion des métadonnées et de la qualité des données. Rubriques du dictionnaire commun :

| Rubrique | Contenu |
|---|---|
| Code et libellé | code unique ; libellé en français, en anglais et en arabe, les trois langues de travail des missions |
| Définition | ce qui est compté, et ce qui ne l'est pas |
| Unité | ménage, personne, kit, litre… |
| Mode de calcul et agrégation | stock en fin de période ou flux de la période ; possibilité, ou non, d'additionner les valeurs de plusieurs projets ou pays |
| Période de mesure et fréquence | mois, trimestre ; date limite de saisie |
| Source et mode de collecte | formulaire de l'application de collecte mobile, enquête, relevé |
| Propriétaire et version | responsable de la définition, date de validation, version ; correspondance avec les libellés des bailleurs qui l'utilisent |

**L'exemple rempli** (0,5 pt). Les trois missions ne mesurent pas la même chose : le pays A mesure un accès (distance au point d'eau), le pays D une quantité d'eau disponible par personne, le pays H une distribution de kits, qui est une activité plutôt qu'un résultat. Le dictionnaire tranche et crée trois indicateurs distincts :

| Rubrique | EAU-01 « Ménages ayant accès à l'eau potable » |
|---|---|
| Définition | ménage dont le point d'eau en état de marche est à moins de 500 mètres du logement (définition du pays A, retenue ici parce qu'elle mesure un accès durable ; le choix revient au référent de l'eau et de l'assainissement) |
| Unité | ménage ; aucune conversion en personnes sans une taille moyenne des ménages documentée |
| Mode de calcul | nombre de ménages ayant accès à la fin de la période (stock, non cumulé depuis le début du projet) ; additionnable entre projets seulement si les zones desservies ne se recouvrent pas |
| Période et fréquence | trimestre civil ; saisie dans le mois qui suit |
| Source | formulaire « point d'eau » de l'application de collecte mobile, contrôlé par la base |
| Propriétaire | responsable de la qualité des programmes, avec un référent de l'eau et de l'assainissement |
| Indicateurs voisins | EAU-02 « personnes disposant d'au moins 15 litres d'eau par jour » (pays D) ; EAU-03 « kits de traitement de l'eau à domicile distribués » (pays H, indicateur d'activité) |

Les « 450 000 personnes ayant accès à l'eau potable » du rapport d'activité additionnaient des ménages cumulés, des personnes par trimestre et des kits par mois : ce chiffre n'a pas de sens, et il ne doit plus être publié sous cette forme.

**Deux règles de qualité des mesures** (0,5 pt), parmi :
1. **Unicité** : une seule mesure par projet, indicateur, période et base. Toute seconde saisie est refusée ou rapprochée de la première, et la mesure est saisie une seule fois, à la source, dans l'application de collecte mobile, sans recopie dans un tableur. Constat : 30 mesures en double sur 200 contrôlées dans le pays A, soit 15 %.
2. **Complétude** : une mesure n'est acceptée que si sa période, sa base et sa valeur sont renseignées. Constat : des mesures saisies sans période ou sans base, qui ne peuvent être ni agrégées ni contrôlées.
3. **Cohérence** : la valeur est exprimée dans l'unité de l'indicateur du dictionnaire, la même que celle de la cible du projet ; sinon elle est rejetée. Constat : des mesures saisies dans une autre unité que celle de la cible.

Ces règles sont contrôlées à la saisie, par l'application, plutôt qu'au moment du rapport ; la responsable de la qualité des programmes en est propriétaire et les responsables du suivi des missions les font appliquer (intendants). Deux indicateurs peuvent en suivre l'effet (valorisé, non exigé) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de mesures en double | mesures en double / mesures contrôlées × 100 | contrôle par sondage de la direction des opérations | trimestrielle | moins de 1 % fin 2028 (15 % dans le pays A en 2027) | processus |
| Taux de mesures complètes | mesures avec période, base et valeur dans l'unité du dictionnaire / mesures saisies × 100 | application de collecte mobile | mensuelle | 100 % des mesures saisies après la mise en service des contrôles | processus |

**Réponses tolérées**
- Base opérationnelle traitée en entité (Base, rattachée au pays et reliée à la mesure), si le candidat la justifie, par exemple par les quarante bases et par le besoin de comparer les bases ; sept entités et neuf tables. Devise ou type de bailleur en entité, avec une justification.
- Mesure modélisée comme une association ternaire entre le projet, l'indicateur et une entité Période, si les cardinalités et la table obtenue sont justes et si le candidat explique où se trouve la base.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).
- Autre définition retenue pour EAU-01 (par exemple les 15 litres par personne et par jour), si les deux autres deviennent des indicateurs distincts et si l'addition est proscrite.
- Autres règles de qualité (exactitude par un contrôle de vraisemblance au regard de la cible, actualité par une date limite de saisie), si elles sont rattachées à un constat.

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou table d'association oubliée pour financer ou suivre.
- *Association un à plusieurs entre la convention et le projet* — elle contredit RG3 et reproduit le défaut de l'outil de 2011 ; ou cardinalité 1,n de l'indicateur dans suivre, qui interdit d'inscrire au dictionnaire un indicateur avant qu'un projet le suive.
- *Part de financement ou cible placée dans une entité* — dans la convention ou dans l'indicateur, elle ne peut prendre qu'une valeur, alors qu'elle dépend du couple.
- *Dictionnaire réduit à une liste de libellés* (`JUR-T01`) — sans définition, unité ni règle d'agrégation, il ne règle pas le cas des trois définitions.
- *Requêtes écrites* (`JUR-T07`) — la question n'en demande aucune.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Dictionnaire des données, dimensions de la qualité, propriétaire et intendant | définitions | F07 § 1, 8.1 et 8.3 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, métadonnées et qualité des données | `dama_dmbok2` / F07 § 8.2 | en vigueur |

---

### 2.2 – L'analyse des arrêts de dons (3 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés » ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ». Limites : aucun calcul statistique, aucun développement d'algorithme, aucun outil décisionnel à choisir ; lecture critique des biais, reliée au plan « KALIVÈNE 2030 ».

**Annexes mobilisées** : annexe 2.2 (mouvements des donateurs réguliers, arrêts par ancienneté, par canal et par montant, motifs connus, production des chiffres et limites, affirmation de M. CAMBELIER, projet de score) ; annexe 2.3 (coût de recrutement) ; annexe 1.1 (90 000 donateurs réguliers, dons et legs de 32 M€, objectif de 40 M€) ; annexe 2.6 (RGPD).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement présentée ; collecte et nettoyage, chacun avec une limite (fichiers du prestataire en tableur, doublons comptés comme arrêts) | 0,5 |
| a-2 | Structuration, analyse et restitution, chacune avec une limite (définition revue en 2025, motifs en texte libre, présentation annuelle sans les ruptures) ; conclusion | 0,5 |
| b-1 | Trois constats argumentés et chiffrés, avec leur portée | 0,5 |
| b-2 | Affirmation appréciée (part réelle des sollicitations, corrélation et causalité, autres causes, test proposé) ; représentation choisie et justifiée (courbes de maintien par canal selon l'ancienneté, ou tableau à double entrée coloré, en taux) | 0,5 |
| c-1 | Analyses descriptive et prédictive distinguées et appliquées ; deux apports du score | 0,5 |
| c-2 | Deux biais possibles et deux conditions d'usage, appliqués au projet du prestataire | 0,5 |

**Réponse attendue**

La question est dense pour 3 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.2 a) – La chaîne de traitement des arrêts de dons*

**La chaîne de traitement des données** (0,5 pt avec la collecte et le nettoyage) est la suite des étapes par lesquelles des données brutes deviennent une information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Une donnée mal collectée ou mal définie ne se rattrape pas à l'analyse. Pour les arrêts de dons :

| Étape | Ce que fera la chaîne | Limite traitée |
|---|---|---|
| **Collecte** | chargement automatique et mensuel, dans l'outil de gestion de la relation avec les donateurs, des nouveaux donateurs du prestataire (selon un format et des règles fixés par KALIVÈNE) et des rejets de prélèvements de la banque ; l'outil devient la seule source, et les exports à la main disparaissent | fichiers du prestataire en tableur, importés chaque semaine, et assemblage à la main par la chargée d'études |
| **Nettoyage** | rapprochement de chaque nouveau donateur avec les fiches existantes (nom, adresse, courriel) avant création ; fusion des doublons en une fiche maîtresse, qui n'est jamais comptée comme un arrêt ; journal des fusions | 1 500 fiches en double clôturées et comptées comme des arrêts en 2026 ; seconde fiche pour un donateur déjà connu |
| **Structuration** | définition écrite et datée de l'arrêt, qui distingue l'arrêt demandé par le donateur et l'arrêt après trois prélèvements rejetés ; recalcul de 2024 selon la définition de 2025 ; liste fermée de motifs dans l'outil ; rattachement de chaque donateur à son canal, à sa date de recrutement et à son montant | définition changée au 1er janvier 2025 (environ 3 000 arrêts par an), 2024 non recalculé ; motifs en texte libre (« trop de courriers », « sollicité sans arrêt »…) |
| **Analyse** | taux d'arrêt à définition constante, par cohorte de recrutement (ancienneté), par canal et par montant ; arrêts demandés et arrêts après rejets séparés ; motifs rapportés à la part des arrêts où ils sont connus | motifs connus pour 40 % des arrêts seulement, ceux des donateurs qui ont appelé ou écrit |
| **Restitution et décision** | tableau de bord trimestriel du comité de direction, annoté des ruptures de définition et des corrections, avec une note de méthode ; décisions sur le recrutement et sur la relation avec les nouveaux donateurs | tableaux présentés une fois par an, sans mention des ruptures : ils ont nourri l'affirmation de M. CAMBELIER |

**Conclusion** (0,5 pt avec la structuration, l'analyse et la restitution) : les limites de l'annexe 2.2 ne sont pas des erreurs de calcul, mais des défauts de collecte, de définition et de saisie. La chaîne les traite par des règles écrites et des contrôles à l'entrée, une fois pour toutes, plutôt que dans le tableur de la chargée d'études ; la direction de la collecte en est propriétaire.

*2.2 b) – Trois constats, l'affirmation de M. CAMBELIER et la représentation*

**Trois constats** parmi les suivants (0,5 pt : le fait chiffré, son interprétation et sa portée) :
1. **Les arrêts augmentent, mais moins que ne le disent les chiffres publiés.** Publiés, ils passent de 12 000 à 22 500 (presque le double) et le taux d'arrêt de 15 % à 25 %. À définition constante (2024 recalculé avec environ 3 000 arrêts de plus) et hors doublons nettoyés (1 500 en 2026), ils passent de 15 000 à 18 000 puis 21 000, soit + 40 %, et le taux d'environ 18 % à environ 23 %. La dégradation est réelle. Depuis la fin de 2024, le nombre de donateurs réguliers stagne à 90 000 : le recrutement, qui a coûté environ 2,6 M€ en 2026, ne fait que remplacer les départs, alors que le plan veut porter les dons et legs de 32 M€ à 40 M€.
2. **Les arrêts se concentrent sur les nouveaux donateurs recrutés dans la rue.** La moitié des arrêts de 2026 touche des donateurs de moins d'un an, qui ne représentent que 15 % des donateurs au 1er janvier (ordre de grandeur et non taux : les arrêts de moins d'un an comprennent aussi des donateurs recrutés en 2026, absents du stock au 1er janvier). Le taux d'arrêt est de 35 % pour la rue, contre 16 % en ligne, et de 35 % pour les dons de moins de 10 € par mois (la rue a le don moyen le plus faible, 10 €). Or la part de la rue dans le recrutement passe de 40 % (8 000 sur 20 000) en 2024 à plus de la moitié (12 000 sur 22 500) en 2026 : l'association recrute de plus en plus par le canal qui retient le moins. Une partie de la hausse du taux d'ensemble est un effet de composition.
3. **Une part importante des arrêts n'est pas voulue par le donateur.** Environ 3 000 arrêts par an suivent trois prélèvements rejetés, soit de l'ordre d'un arrêt sur sept en 2026 ; parmi les motifs connus, 20 % sont un prélèvement rejeté ou un changement de banque, et 35 % des difficultés financières. Ces arrêts relèvent de la gestion des prélèvements et de la relation avec le donateur (relance après un rejet, mise à jour simple des coordonnées bancaires, baisse ou suspension du don proposée), et non du nombre de courriers.
4. **Les motifs connus sont un échantillon biaisé** : 40 % des arrêts seulement, ceux des donateurs qui ont pris la peine d'appeler ou d'écrire, classés à la main à partir d'un texte libre ; ils ne disent rien des 60 % restants.

**L'affirmation de M. CAMBELIER** (0,5 pt avec la représentation) n'est que très partiellement fondée :
- elle a un fondement : les sollicitations passent de 10 à 12 par an et par donateur pendant que les arrêts augmentent, et « trop de sollicitations » est un motif cité ;
- mais ce motif ne représente que 15 % des motifs connus, soit environ 6 % de l'ensemble des arrêts (15 % de 40 %), et cet échantillon est biaisé ;
- la hausse simultanée des sollicitations et des arrêts est une corrélation, pas une causalité (`ET-26`) : sur la même période, la définition de l'arrêt a changé, des doublons ont été comptés comme des arrêts et le recrutement s'est déplacé vers la rue ;
- les causes principales visibles sont ailleurs : la première année, la rue, les petits dons, les rejets de prélèvements et les difficultés financières ;
- « il suffit » ignore le coût de l'erreur : moins de courriers peut aussi faire perdre des dons, et l'objectif de 40 M€ suppose de solliciter mieux, pas seulement moins.

Conclusion : avant de réduire les courriers pour tous, il faut corriger les chiffres, puis tester (une partie des nouveaux donateurs, tirée au sort, reçoit moins de sollicitations, et l'on compare leurs arrêts à ceux d'un groupe témoin du même canal), et agir sur les causes visibles : l'accueil des nouveaux donateurs pendant leur première année, la qualité du recrutement dans la rue avec le prestataire, la relance après un prélèvement rejeté.

**La représentation** : des **courbes de maintien par canal** : en abscisse, l'ancienneté en mois depuis le recrutement ; en ordonnée, la part des donateurs recrutés qui donnent encore ; une courbe par canal (rue, téléphone, en ligne, courrier et autres), avec des couleurs distinctes et une légende. Elles montrent d'un seul coup d'œil les deux dimensions demandées : la chute des premiers mois et l'écart entre les canaux, ce que le comité de direction doit voir pour décider du recrutement et de l'accueil des nouveaux donateurs. Elles reposent sur des taux et non sur des valeurs, ce qui évite l'effet de taille des canaux, et sont annotées de la rupture de définition de 2025. À éviter : des secteurs, de la 3D, des nombres d'arrêts en valeur absolue.

*2.2 c) – Analyse descriptive, analyse prédictive et projet de score*

**L'analyse descriptive** dit ce qui s'est passé : nombres, taux, répartitions, évolutions ; les tableaux de l'annexe 2.2 en relèvent. **L'analyse prédictive** estime, à partir de l'historique et de facteurs explicatifs, la probabilité qu'un événement se produise, avec une marge d'incertitude : ici, la probabilité qu'un donateur arrête son don dans les mois qui viennent (F08 § 2). Elle ne s'oppose pas à la première : elle s'appuie sur les mêmes données, et en hérite les défauts.

**Deux apports** (0,5 pt avec les définitions), parmi : agir avant l'arrêt plutôt que le constater, par exemple appeler un nouveau donateur dont le profil est à risque ou proposer de suspendre le don après un rejet ; concentrer les moyens limités de la direction de la collecte sur les donateurs qu'une action peut retenir ; anticiper les dons réguliers de l'année et mesurer l'effet des actions de fidélisation.

**Deux biais possibles** (0,5 pt avec les conditions), parmi :
- **des données d'apprentissage faussées** : le modèle apprendrait sur des arrêts dont la définition a changé en 2025, sur des doublons comptés comme des arrêts et sur des motifs en texte libre : il reproduirait ces erreurs ;
- **des données de quartier achetées** : le revenu moyen et l'âge moyen du quartier attribuent à chaque donateur un profil qui n'est pas le sien ; le score pénaliserait des donateurs selon leur lieu de vie, et cette collecte va au-delà de ce qui est nécessaire (minimisation, annexe 2.6) ;
- **un effet de boucle** : si les donateurs les plus « à risque » ne reçoivent plus de courriers, le score modifie le comportement qu'il cherche à prédire, et le modèle apprend ensuite sur ses propres effets ;
- **un conflit d'intérêts et une boîte noire** : le prestataire, payé pour chaque don qu'il fait augmenter, construit un modèle dont il ne communique pas le détail ; rien ne permet de vérifier que le score sert la fidélisation plutôt que ses appels.

**Deux conditions d'usage**, parmi :
- fiabiliser d'abord les données par la chaîne de a), avec une définition stable de l'arrêt ;
- garder la maîtrise du modèle et des données : variables documentées et explicables, sans données de quartier achetées, modèle et données appartenant à KALIVÈNE, prestataire tenu par contrat à n'agir que sur ses instructions ;
- réserver le score à l'adaptation de la relation (appel de bienvenue, rythme de sollicitation choisi par le donateur, relance après un rejet), et non à l'exclusion des donateurs, avec une décision humaine de la direction de la collecte ;
- l'essayer sur une partie des donateurs, comparée à un groupe témoin, avant de le généraliser, et associer la déléguée à la protection des données dès le départ (en principe, sans analyse juridique).

**Réponses tolérées**
- Autres étapes (stockage distinct de la structuration, décision en étape propre), si chacune porte une limite de l'annexe.
- Constats différents (montant du don, stagnation du nombre de donateurs, coût du recrutement), s'ils sont chiffrés et interprétés ; ordres de grandeur arrondis (« presque le double », « un tiers de plus »).
- Appréciation plus ou moins sévère de l'affirmation, si elle s'appuie sur les chiffres corrigés et sur la part réelle du motif.
- Représentation en tableau à double entrée coloré (carte de chaleur) croisant le canal et l'ancienneté, en taux d'arrêt, ou en barres groupées par canal selon l'ancienneté, si le choix est justifié et en taux.
- Analyse exploratoire évoquée (recherche de profils de donateurs qui partent), si elle reste distinguée de la prédiction.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — « les sollicitations ont augmenté en même temps que les arrêts, donc elles en sont la cause ».
- *Chiffres lus sans leurs limites* (`JUR-D06`) — doublement des arrêts pris tel quel, sans la définition de 2025 ni les doublons.
- *Valeurs absolues comparées* — 10 500 arrêts dans la rue contre 4 000 en ligne, sans rapporter au nombre de donateurs de chaque canal.
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'un logiciel de tableaux de bord ».
- *Score accepté ou rejeté sans examen* (`ET-19`) — apports sans biais ni conditions, ou l'inverse.
- *Calcul statistique ou algorithme* (`JUR-T07`) — modèle à construire, coefficients ou variables à programmer : hors attente.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement et chaîne décisionnelle (collecte, nettoyage, structuration, analyse, restitution) | définitions et méthode | F08 § 1 | notion de cours |
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 | notion de cours |
| Choix d'une représentation, effet de taille, corrélation et causalité, biais | méthode | F08 § 5 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : minimisation, en principe | principe donné en annexe 2.6 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.3 – La valeur du fichier des donateurs (1,5 point)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques » ; `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », monétisation abordée de façon critique et RGPD situé en principe. Limites : ni bases légales, ni droits des personnes, ni obligations des parties au sens du RGPD (UE 1) ; aucun calcul de valeur ; aucun traitement comptable du fichier ; aucune fiscalité des dons.

**Annexes mobilisées** : annexe 2.3 (contenu du fichier, dons et coût de recrutement, retours de courriers, copies chez le prestataire, propositions d'échange et de location, comité de direction) ; annexe 2.2 (dons réguliers d'environ 16 M€, arrêts) ; annexe 2.6 (RGPD) ; annexe 1.1 (210 000 donateurs, dons et legs de 32 M€, objectif de 40 M€).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Actif immatériel défini et appliqué (valeur d'usage, de remplacement, d'échange) ; trois risques tirés de l'annexe 2.3 | 0,5 |
| b-1 | Échange apprécié : valeur apparente, finalité de la collecte (RGPD en principe), éthique et confiance des donateurs | 0,5 |
| b-2 | Location appréciée (recette faible au regard du risque, dépendance envers le prestataire) ; conclusion argumentée et mesures | 0,5 |

**Réponse attendue**

*2.3 a) – Un actif immatériel, et ses risques*

**Un actif immatériel** (0,5 pt avec les risques) est une ressource non physique, que l'organisation maîtrise et dont elle attend des bénéfices futurs ; les données en sont un, à condition d'être inventoriées, de qualité et gouvernées (F07 § 8.6). Le fichier des donateurs l'est à plusieurs titres :
- **valeur d'usage** : il porte la collecte future, environ 16 M€ par an de dons réguliers et les legs, qui viennent presque tous de donateurs fidèles depuis plus de dix ans ; son historique depuis 1995 et les préférences des donateurs permettent de les solliciter à propos ;
- **valeur de remplacement** : recruter un donateur régulier coûte de 60 € à 150 € ; en 2026, KALIVÈNE a dépensé environ 2,6 M€ pour remplacer les départs ;
- **valeur d'échange** : les deux propositions de l'annexe montrent que d'autres organisations sont prêtes à l'échanger ou à le payer.

Cette valeur ne figure pas au bilan et n'a pas à être chiffrée ici : elle tient à la confiance des donateurs, qui peut disparaître très vite.

**Trois risques**, parmi :
- **fuite** : les coordonnées bancaires de 90 000 donateurs réguliers, et une copie des fiches chez le prestataire, hors du contrôle de KALIVÈNE ; une fuite atteindrait la confiance et la collecte ;
- **obsolescence et mauvaise qualité** : 8 % des courriers reviennent pour adresse inconnue, des doublons subsistent ; des données périmées coûtent des envois inutiles et faussent les analyses ;
- **dépendance** : le prestataire garde ses propres fichiers des donateurs qu'il recrute ; KALIVÈNE ne maîtrise pas toute sa donnée ;
- **atteinte à la réputation** : un usage du fichier que les donateurs n'attendent pas, comme l'échange ou la location, ferait fuir des donateurs, comme l'a vécu une autre association en 2025.

*2.3 b) – L'échange et la location*

**L'échange de 50 000 adresses** (0,5 pt) a une valeur apparente : des donateurs proches de ceux de KALIVÈNE, recrutés à bas coût. Mais :
- **finalité** : selon le RGPD (annexe 2.6), les données sont collectées pour des finalités déterminées, explicites et légitimes ; les donateurs ont confié leurs coordonnées pour soutenir les programmes de KALIVÈNE, non pour recevoir les appels d'une autre organisation. La remarque de la déléguée à la protection des données le rappelle : tout dépend de ce qui leur a été annoncé ; aucune analyse juridique n'est attendue ici ;
- **éthique et confiance** : transmettre près d'un quart du fichier des donateurs actifs à un tiers, c'est disposer d'une relation que les donateurs ont nouée avec KALIVÈNE ; l'écho dans la presse de 2025 montre que ce choix se paie en départs, et le fichier vaut surtout par sa fidélité (les legs) ;
- **réciprocité** : les adresses reçues sont celles de donateurs qui n'ont pas choisi KALIVÈNE ; les nouveaux donateurs ainsi recrutés risquent d'arrêter vite, comme ceux de la rue.

**La location** (0,5 pt avec la conclusion) rapporterait environ 20 k€ par an, moins de deux millièmes des 16 M€ de dons réguliers : il suffirait d'une centaine d'arrêts supplémentaires (à environ 180 € par an) pour l'effacer. « Le fichier ne sortirait pas » ne règle rien : il serait utilisé pour d'autres finalités, par un prestataire qui garde déjà ses propres copies et qui est payé pour recruter ; la dépendance envers lui augmenterait.

**Conclusion** : refuser la location ; ne pas échanger le fichier en l'état. Si l'association veut un partenariat avec l'autre association, elle peut organiser des envois croisés où chacune écrit à ses propres donateurs, ou ne proposer l'échange qu'aux donateurs qui l'auraient expressément accepté, après avis de la déléguée à la protection des données. La valeur du fichier se défend autrement : qualité (adresses, doublons), fidélisation, réactivation des 300 000 anciens donateurs, et reprise du contrôle des copies détenues par le prestataire (contrat qui l'oblige à n'agir que pour le compte de KALIVÈNE et à restituer ou supprimer les données).

**Réponses tolérées**
- Échange accepté à des conditions strictes (accord exprès des donateurs, nombre limité, envoi unique), si le candidat discute la finalité et la confiance.
- Autres risques pertinents (perte des données de l'outil en ligne, usage non contrôlé par les prestataires).
- Valeur exprimée en ordres de grandeur (« 2,6 M€ par an pour remplacer les départs »), sans calcul de valeur du fichier.

**Erreurs fréquentes**
- *Monétisation sans regard critique* (`JUR-T03`) — « 20 k€ de recettes sans effort, il faut accepter ».
- *Dérive vers l'UE 1* (`JUR-T07`) — bases légales, droits des personnes, obligations des parties ou pouvoirs de l'autorité de contrôle détaillés : non demandés.
- *Actif immatériel chiffré ou porté au bilan* (`JUR-T07`) — aucun calcul ni traitement comptable n'est attendu.
- *Définition sans application* (`JUR-T01`) — « les données sont un actif » sans les dons, le coût de recrutement ni les risques de l'annexe.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| La donnée comme actif, valeur et risques ; monétisation critique | définitions | F07 § 8.6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : finalités déterminées, minimisation, délégué à la protection des données, en principe | principe donné en annexe 2.6 | `rgpd` / F15 § 1 | applicable depuis le 25/05/2018 |

---

### 2.4 – La capitalisation des savoir-faire entre pays (3,5 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.b` « Architecture fonctionnelle des systèmes de knowledge management », connaissances tacites et explicites, modèle SECI ; `1.6.a` « Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle » ; `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums » ; `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : la gestion des connaissances dépasse la seule numérisation ; approche systémique (outils, processus, culture) ; la gestion des compétences n'est pas à traiter.

**Annexes mobilisées** : annexe 2.4 (rapports et évaluations, wikis, intranet, échanges, équipes, terrain, plateforme TRAMÈDE, témoignages) ; annexe 1.1 (douze missions, quarante bases, 180 expatriés et 2 400 salariés nationaux, intranet de 2009, trois wikis, disques partagés, messagerie en ligne, application de collecte mobile, objectif 2 du plan).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Connaissances tacites et explicites distinguées et appliquées aux savoir-faire de l'annexe 2.4 ; diagnostic (explicite introuvable, tacite enfermé, obstacles) | 0,5 |
| a-2 | Modèle SECI présenté ; fonctions de socialisation et d'externalisation adaptées au cas | 0,5 |
| a-3 | Fonctions de combinaison et d'internalisation adaptées au cas ; rôles du dispositif (qui pilote, anime et alimente) | 0,5 |
| b-1 | Disques partagés et intranet : sort de chacun justifié (GED, portail d'entrée léger) | 0,5 |
| b-2 | Wikis, messagerie et forums, plateforme TRAMÈDE : sort de chacun et place de la plateforme ; un point d'entrée unique | 0,5 |
| c-1 | Deux leviers d'appropriation adaptés aux langues, à la mobilité et à la connexion | 0,5 |
| c-2 | Troisième levier adapté ; conclusion (la gestion des connaissances ne se réduit pas aux outils) | 0,5 |

**Réponse attendue**

*2.4 a) – Connaissances tacites et explicites, et architecture du dispositif*

**Une connaissance tacite** (0,5 pt avec le diagnostic) est un savoir-faire incorporé dans une personne, difficile à formaliser, qui se transmet surtout en le montrant ; **une connaissance explicite** est formalisée et transmissible par un document : procédure, rapport, guide (F06 § 1). À KALIVÈNE :
- les **connaissances explicites** existent, mais on ne les trouve pas : environ 250 rapports finaux et 120 évaluations, en trois langues, cherchés par le seul nom des fichiers ; l'étude de 2023 du pays A, rangée sous « Rapport final v3 def », a été refaite en trois mois dans le pays F ;
- les **connaissances tacites** restent dans les personnes et dans les messageries : l'animateur du pays A sait faire accepter un point d'eau par un village, mais ne l'écrit pas ; la méthode de versement dans les camps sans réseau du pays K a été expliquée au téléphone ;
- les **obstacles** sont propres au cas : trois langues de travail, des salariés nationaux expérimentés mais peu à l'aise à l'écrit en français, des expatriés qui tournent tous les douze à dix-huit mois, des bases mal connectées où l'on travaille sur téléphone, et personne de chargé de la capitalisation.

**Le modèle SECI** (Nonaka et Takeuchi, 1995) décrit la création de connaissances par quatre conversions successives entre savoirs tacites et explicites : socialisation, externalisation, combinaison, internalisation (F06 § 1). L'architecture fonctionnelle du dispositif en découle (0,5 pt pour la socialisation et l'externalisation, 0,5 pt pour la combinaison, l'internalisation et les rôles) :

| Conversion | Fonction du dispositif | Application à KALIVÈNE |
|---|---|---|
| **Socialisation** (tacite → tacite) | mettre en relation ceux qui savent et ceux qui cherchent | communautés de pratique par secteur (eau et assainissement, sécurité alimentaire, transferts monétaires), animées par un référent ; annuaire « qui sait quoi » ; binômes entre missions (le pays K et la mission d'Afrique de l'Est), ateliers régionaux et visites d'échange |
| **Externalisation** (tacite → explicite) | aider à formuler ce qui ne s'écrit pas | fiche de capitalisation courte à la clôture de chaque projet ; récits oraux enregistrés sur téléphone (message vocal, courte vidéo) dans la langue de leur auteur, puis transcrits et traduits ; entretiens menés par un référent avec l'animateur du pays A ou l'équipe du pays K |
| **Combinaison** (explicite → explicite) | classer, relier, synthétiser, retrouver | base documentaire unique des rapports, des évaluations et des études, indexée par secteur, technique, contexte (par exemple : socle rocheux), pays et langue ; synthèses thématiques multilingues (« ce que nous savons des forages en socle ») ; moteur de recherche |
| **Internalisation** (explicite → tacite) | faire apprendre en faisant | consultation des projets comparables avant toute étude ou tout montage de projet ; formations courtes et mises en pratique accompagnées ; retour d'usage vers la communauté |

Les **rôles** : la directrice des opérations est le sponsor ; la responsable de la qualité des programmes pilote le dispositif ; un référent par secteur valide et met à jour les contenus, un correspondant par mission les fait remonter ; tous les salariés contribuent ; la DSI fournit et maintient les outils. Le processus va de l'acquisition à la diffusion, puis à la réutilisation dans les projets suivants.

*2.4 b) – L'intégration aux outils existants et à TRAMÈDE*

**Les disques partagés et l'intranet** (0,5 pt) :
- **disques partagés : transformés.** Les rapports finaux, les évaluations et les études passent dans une gestion électronique des documents (GED) : plan de classement commun, métadonnées (secteur, technique, pays, langue, année), versions et droits d'accès. Les documents existants sont repris par ordre d'utilité, en commençant par les évaluations et les études techniques ; les disques ne gardent que les documents de travail ;
- **intranet de 2009 : abandonné à terme.** Peu consulté (environ 150 connexions par mois, presque toutes depuis le siège), trop lourd pour les liaisons des bases, il est remplacé par un portail d'entrée léger, lisible sur téléphone, qui mène à la GED, au wiki et aux communautés ; les notes de la direction y trouvent leur place.

**Les wikis, la messagerie et TRAMÈDE** (0,5 pt) :
- **trois wikis : regroupés en un seul.** Le wiki des transferts monétaires, encore vivant, sert de modèle ; les pages encore justes des deux autres y sont reprises, puis ceux-ci sont fermés. Le wiki porte les synthèses et les fiches méthodes, en plusieurs langues, avec un référent par page ;
- **messagerie : conservée pour échanger, complétée par des forums.** Les questions techniques passent dans les forums des communautés de pratique, ouverts à toutes les missions et consultables, qui acceptent les messages vocaux ; les échanges utiles ne restent plus dans les boîtes de chacun ;
- **TRAMÈDE : le point d'entrée par projet.** La fiche de capitalisation devient une étape de la clôture du projet dans la plateforme ; les documents joints au projet sont classés selon le plan de classement de la GED ; au démarrage d'un projet ou d'une étude, la plateforme renvoie vers les projets comparables. Son mode hors connexion, une fois au point, permettra de consulter et de contribuer depuis les bases.

Le principe : un seul point d'entrée et un seul endroit de référence pour chaque contenu, et aucun nouvel outil isolé ; la gestion des connaissances ne se réduit pas à la numérisation des documents (`ET-21`).

*2.4 c) – Trois leviers d'appropriation*

**Trois leviers** parmi les suivants (0,5 pt pour deux leviers, 0,5 pt pour le troisième et la conclusion) :
1. **Parler plutôt qu'écrire, dans sa langue.** Accepter les contributions orales et filmées au téléphone, en français, en anglais, en arabe ou dans une langue locale, et confier au siège la transcription, la traduction et la mise en forme : l'animateur du pays A et l'équipe du pays K peuvent contribuer sans écrire un guide en français.
2. **Intégrer la capitalisation au travail.** En faire une étape des projets dans TRAMÈDE (fiche de clôture, consultation des projets comparables avant une étude), avec un temps reconnu pour les référents et les correspondants, plutôt qu'une tâche de plus.
3. **Des contenus adaptés au terrain.** Fiches courtes et légères, synthèses d'une page, consultables sur téléphone et hors connexion, synchronisées au retour du réseau ; pas de vidéos lourdes ni de pages qui ne s'ouvrent pas sur une liaison satellite.
4. **Reconnaître et confier l'animation aux salariés nationaux.** Les auteurs sont cités, les meilleurs contenus présentés lors des ateliers régionaux ; les communautés sont animées par des salariés nationaux expérimentés, qui restent, plutôt que par des expatriés qui changent de poste tous les douze à dix-huit mois.
5. **Des premiers résultats visibles.** Commencer par une question utile à tous (les forages en socle rocheux, les transferts sans réseau), et faire connaître le temps gagné ; l'exemplarité de la direction, qui consulte et cite la base, compte autant que l'outil.

Conclusion : le dispositif réussira par la culture et l'organisation (temps reconnu, animation, reconnaissance) autant que par les outils.

**Réponses tolérées**
- Une base de connaissances au lieu d'une GED et d'un wiki distincts, si ses fonctions (classement, métadonnées, recherche, mise à jour) sont décrites.
- Intranet conservé et transformé en portail léger, plutôt qu'abandonné, si le candidat le justifie.
- Assistant d'intelligence artificielle générative de recherche et de traduction, présenté comme une aide sous gouvernance (validation humaine, documents internes seulement), et non comme le dispositif.
- Autres leviers adaptés au cas (communauté animée par un binôme siège-mission, objectifs collectifs de contribution).

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la GED ou à un outil* (`ET-21`) — « numériser les rapports dans une GED » sans socialisation, sans rôles ni culture.
- *Modèle SECI mal appliqué* (`JUR-T02`) — conversions inversées (l'externalisation n'est pas le passage de l'explicite au tacite) ou modèle cité sans application aux savoir-faire de l'annexe.
- *Leviers génériques* (`JUR-T01`) — « former et communiquer », sans les langues, la mobilité ni la connexion.
- *Hors sujet vers les ressources humaines* (`JUR-T07`) — gestion des compétences, plans de formation individuels ou transmission avant les départs traités comme l'objet de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle SECI (Nonaka et Takeuchi, *The Knowledge-Creating Company*, 1995) ; connaissances tacites et explicites | modèle et définitions | `nonaka_takeuchi_seci` / F06 § 1 | modèle théorique |
| Architecture fonctionnelle, rôles et appropriation d'un dispositif de gestion des connaissances | méthode | F06 § 2 | notion de cours |
| GED, plan de classement, métadonnées | définitions | F06 § 3 | notion de cours |

---

### 2.5 – Les registres distribués (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » ; `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT ». Limites : ni développement d'une chaîne de blocs ni contrat intelligent ; aucun traitement comptable ou fiscal des jetons ; effets environnementaux intégrés à l'analyse ; repères datés donnés par l'annexe 2.6.

**Annexes mobilisées** : annexe 2.5 (courriel de M. LORANCHET, faits recueillis par la direction des opérations) ; annexe 2.6 (MiCA, ISO 22739) ; annexe 1.1 (transferts versés à 160 000 ménages, par téléphone mobile ou en espèces).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Registre distribué expliqué (registre répliqué entre nœuds, blocs chaînés, consensus, chaîne publique ou à permission), distingué d'une base de données distribuée | 0,5 |
| 2 | Trois propositions classées dans la typologie, chacune avec un avis motivé par les faits de l'annexe 2.5 | 0,5 |
| 3 | Affirmation corrigée : intégrité de l'enregistrement et non vérité de la donnée, périmètre limité, comptes établis et vérifiés selon leurs propres règles, conservation sans limite | 0,5 |

**Réponse attendue**

**Un registre distribué** (0,5 pt) est un registre de transactions répliqué entre plusieurs participants (nœuds), mis à jour selon une règle de **consensus**, sans administrateur central unique ; dans une chaîne de blocs, les transactions sont regroupées en blocs chaînés par des empreintes, si bien que toute modification d'un bloc passé se voit (inaltérabilité pratique, et non absolue). Chaque participant signe ses opérations avec une clé privée. Une **chaîne publique** est ouverte à tous, en lecture comme en validation : transparente, mais lente, coûteuse et parfois très consommatrice d'énergie selon son consensus ; une **chaîne à permission** n'admet que des participants identifiés, par exemple les membres d'un consortium (F11 § 1 ; vocabulaire de l'ISO 22739:2024, annexe 2.6). Elle n'est utile que si plusieurs acteurs qui ne se font pas confiance écrivent dans un même registre ; sinon, une base de données centralisée et auditée suffit. Ce n'est pas une base de données distribuée, que son administrateur peut modifier (`ET-08`).

**Les trois propositions** (0,5 pt) :

| Proposition | Type d'application | Avis motivé |
|---|---|---|
| 1. Transferts monétaires en jetons stables | paiement en jetons stables, présenté par l'administrateur comme un outil de traçabilité des fonds ; rattaché à la finance décentralisée au sens large, mais ce n'en est pas au sens strict (prêt, échange sans intermédiaire) : le jeton a un émetteur agréé et sa conversion passe par un intermédiaire | défavorable en l'état : dans le pays A, 70 % des ménages n'ont qu'un téléphone simple et les commerçants n'acceptent que la monnaie locale ; il faudrait convertir les jetons, par un intermédiaire et avec des frais, ce qui annule l'économie promise ; la traçabilité s'arrête à la conversion (la chaîne ne dit pas ce que le ménage achète) ; sur une chaîne publique, chaque paiement serait visible de tous et pour toujours, alors qu'il s'agit de données personnelles des bénéficiaires, dont la divulgation peut mettre des personnes en danger ; KALIVÈNE n'utiliserait que des jetons d'un émetteur agréé (MiCA, en principe) |
| 2. Dons en cryptoactifs | paiement en cryptoactifs, rattaché à la finance décentralisée au sens large ; reçu par un prestataire agréé qui convertit en euros, il n'en relève pas au sens strict | sans priorité : trois demandes en 2026 sur 210 000 donateurs ; cours très variables ; il faudrait passer par un prestataire de services sur crypto-actifs agréé selon MiCA qui convertisse aussitôt en euros, et vérifier l'origine des fonds pour protéger la réputation de l'association ; à n'envisager que par un tel prestataire, si la demande grandit |
| 3. Jetons non fongibles pour les grands donateurs | jetons non fongibles | défavorable : les photos montrent des bénéficiaires reconnaissables, souvent des enfants ; les inscrire sur un jeton revendable, c'est faire circuler leur image sans limite et en faire un objet de spéculation, contraire à leur dignité et à la confiance des donateurs ; le jeton ne donne aucun droit sur l'image ; ces jetons uniques sont, en principe, exclus du champ de MiCA, ce qui n'enlève rien à ces risques ; l'association peut remercier ses grands donateurs autrement (visites, comptes rendus personnalisés) |

**L'affirmation « la blockchain rendra nos comptes incontestables »** (0,5 pt) est fausse :
- la chaîne de blocs garantit l'**intégrité** de ce qui y est inscrit et sa date, pas la **vérité** de la donnée : une distribution fictive ou une erreur de saisie, une fois inscrite, y reste (problème de l'« oracle ») ;
- elle ne couvre que les opérations passées par la chaîne, et non l'ensemble de l'activité : salaires, achats, versements en espèces ;
- les comptes de l'association restent établis et vérifiés selon leurs propres règles, que la chaîne ne change pas ; « inscrit pour toujours » se heurte d'ailleurs à la conservation limitée des données personnelles (annexe 2.6) ;
- un usage utile existe, plus modeste : la **certification**, par exemple l'horodatage de l'empreinte des rapports remis, qui permet de prouver qu'un document n'a pas été modifié depuis sa date ; c'est une preuve d'intégrité, non une garantie d'exactitude.

**Réponses tolérées**
- Proposition 1 classée en traçabilité, ou dans les deux types, si le candidat l'explique.
- Proposition 2, ou proposition 1, présentée comme un simple moyen de paiement qui n'entre dans aucune des quatre catégories, si le candidat le justifie.
- Avis favorable à un essai limité de la proposition 1 sur une chaîne à permission, avec des partenaires, si le candidat traite l'équipement des ménages, la conversion et la protection des données des bénéficiaires.
- Avis favorable à la proposition 2 par un prestataire agréé qui convertit aussitôt en euros, si les risques sont discutés.
- Effets énergétiques évoqués selon le consensus (preuve de travail ou preuve d'enjeu), sans chiffre.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (`ET-08`) — ou présentée comme garante de la vérité des données.
- *MiCA présenté comme cadre comptable ou fiscal* (`ET-35`) — il encadre l'offre de crypto-actifs, les jetons stables et les prestataires ; les jetons non fongibles uniques en sont exclus.
- *Opportunités sans risques* (`ET-19`) — « transparence et frais réduits » sans l'équipement des ménages ni la visibilité des paiements.
- *Développement ou contrat intelligent décrit* (`JUR-T07`) — hors attente.
- *Traitement comptable ou fiscal des jetons ou des dons* (`JUR-T07`) — hors sujet ici.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués : fonctionnement, typologie, grille d'opportunité, limites | définitions et méthode | F11 § 1 et 2 | notion de cours |
| ISO 22739:2024, vocabulaire des chaînes de blocs et des registres distribués | termes du domaine | `iso_22739_2024` / F11 § 3.4 | en vigueur (2e édition, 2024) |
| Règlement (UE) 2023/1114 (MiCA) : jetons de monnaie électronique, prestataires agréés, exclusion des jetons uniques et non fongibles, en principe | principe donné en annexe 2.6 | `mica` / F11 § 3.1 et 3.2 | applicable depuis le 30/12/2024 |
| Fin de la période transitoire des anciens prestataires français (depuis le 02/07/2026, seuls les prestataires agréés selon MiCA exercent) | principe donné en annexe 2.6 | `mica_transition_psan` / F11 § 3.1 | période transitoire close le 01/07/2026 |
| Règlement (UE) 2016/679 (RGPD) : conservation limitée, en principe | principe donné en annexe 2.6 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

## DOSSIER 3 – PILOTER, FIABILISER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION DES MISSIONS (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Le pilotage des dépenses du système d'information | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI ; `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2 |
| 3.2 La fiabilité de la chaîne de la dépense au rapport financier | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 3 |
| 3.3 La protection des données des bénéficiaires et la reprise d'une mission | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) ; `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3,5 |
| 3.4 L'audit du système d'information de la mission du pays K | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ; `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| 3.5 Un numérique sobre, inclusif et adapté au terrain | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Piloter, fiabiliser, sécuriser et rendre plus sobre le système d'information des missions** |  | **14** |

Répartition indicative : connaissances (contrôle de gestion du SI, analyse d'impact, fiabilisation, architecture de confiance, Green IT et sobriété, chacune en partie appliquée au cas) environ 3 points (items 3.1 a-1, 3.2 a-1, 3.2 b-1, 3.3 a-1, 3.5 a-1, et la distinction entre PCA et PRA notée dans 3.3 b-3) ; analyse des annexes et recommandations environ 11 points, soit environ 78 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Le pilotage des dépenses du système d'information (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI » ; `3.1.e` « Revue et amélioration continue des dispositifs de pilotage ». Limites : les méthodes classiques de calcul et de décomposition des écarts ne sont pas approfondies ; ni coût de possession, ni retour sur investissement, ni refacturation ne sont demandés ; le classement comptable des frais de l'association et les règles comptables qui lui sont propres ne sont pas à traiter (UE 4).

**Annexes mobilisées** : annexe 3.1 (dépenses du SI de 2024 à 2026 par nature, part dans les ressources et dans les frais de fonctionnement, partage du temps de la DSI, licences du siège, suivi annuel, objectifs de 2022, débat au conseil d'administration), annexe 3.2 (2,2 M€ de dépenses refusées en 2026), annexe 3.6 (roue de Deming) et annexe 1.1 (ressources de 148 M€, frais de fonctionnement du siège à 8 % des ressources, plan « KALIVÈNE 2030 », DSI de 19 personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Fondamentaux présentés (budget du SI, suivi des coûts par service rendu, lien avec la stratégie) et appliqués : suivi actuel par nature, missions connues à la clôture, objectifs de 2022 sans lien avec le plan | 0,5 |
| a-2 | Présentation par service rendu, reliée aux programmes et aux objectifs du plan, siège et missions ensemble ; réponse argumentée à M. VALCROZE | 0,5 |
| b-1 | Revue proposée : fréquence, participants, contenu revu (dépenses par service, objectifs, indicateurs, actions), objectifs de 2022 remplacés | 0,5 |
| b-2 | Boucle d'amélioration continue décrite et un indicateur complet (formule, source, fréquence, cible, axe), relié à un constat | 0,5 |

**Réponse attendue**

*3.1 a) – Les fondamentaux et une présentation des dépenses par service rendu*

**Fondamentaux** (a-1) : le contrôle de gestion appliqué au système d'information rend la dépense lisible et la relie à ce qu'elle produit (F09 § 2). Il repose sur trois éléments :
- un **budget du SI**, qui prévoit les dépenses par nature et par service et les arbitre selon les priorités de l'organisation ;
- un **suivi des coûts par service rendu** : on recense les services que le SI rend (collecte des données de terrain, comptabilité des missions, relation avec les donateurs…), on rattache à chacun ses coûts directs et une part des coûts communs, et l'on sait ainsi qui en bénéficie et ce qu'il coûte ;
- un **lien avec la stratégie** : les objectifs du SI découlent du plan de l'organisation, et des indicateurs mesurent leur atteinte.

La fonction SI peut être traitée en **centre de coûts**, jugé sur le seul respect d'une enveloppe, ou en **centre de services**, qui identifie et coûte les services rendus à chaque bénéficiaire (avec, le cas échéant, une refacturation interne, non demandée ici).

Application : KALIVÈNE traite son SI en pur centre de coûts, et encore incomplètement. Le suivi présente les dépenses par nature, une fois par an. Les 1,5 M€ des missions ne sont connus qu'à la clôture, en mars de l'année suivante. Le temps de la DSI n'est rattaché à aucun service. Les objectifs de 2022 (2,5 M€ au siège, logiciels de comptabilité, « zéro papier ») ne disent rien des bases, des bailleurs ni des données, et le plan « KALIVÈNE 2030 » ne s'y réfère pas. Au conseil, le SI n'apparaît donc que comme une charge de structure, soit environ un quart des frais de fonctionnement du siège.

**Présenter les dépenses par service rendu** (a-2) : le conseil doit voir, siège et missions ensemble (4,4 M€ en 2026), ce que chaque service apporte aux programmes et à quel objectif du plan il répond.

| Service rendu | Ce qu'il comprend (annexe 3.1) | Bénéficiaires | Objectif du plan servi |
|---|---|---|---|
| Collecte des données et suivi des projets sur le terrain | application de collecte mobile (150 k€), téléphones, postes et serveurs des missions (600 k€), liaisons des bases (550 k€), part de l'assistance de la DSI aux bases | équipes de terrain des 96 projets, partenaires locaux | piloter chaque projet ; numérique adapté au terrain |
| Gestion financière des projets et rapports aux bailleurs | logiciels de comptabilité des missions, progiciel de gestion comptable et financière (100 k€), outil de suivi des conventions, puis plateforme TRAMÈDE | missions, direction des finances, bailleurs | répondre plus vite et réduire les dépenses refusées |
| Protection des équipes, des bénéficiaires et des données | sauvegardes, comptes, sécurité des téléphones et des serveurs des bases | bénéficiaires, salariés | protéger les équipes, les bénéficiaires et leurs données |
| Collecte et relation avec les donateurs | outil de gestion de la relation avec les donateurs (200 k€), environ un quart du temps de la DSI | direction de la collecte, donateurs | porter les dons et legs de 32 à 40 M€ |
| Outils communs | messagerie et bureautique (200 k€), réseau et postes du siège | tous les salariés | fonctionnement général |

Lecture : la moitié du temps de la DSI du siège et la quasi-totalité des 1,5 M€ des missions servent directement les projets. Une large part des 4,4 M€ est donc un **moyen des programmes**, et non une charge de structure. Pour chaque service, on présente au conseil :
- son coût ;
- ce qu'il rend (bases équipées, transferts versés, rapports remis) ;
- un indicateur de résultat.

Il s'agit d'une présentation de gestion destinée au conseil ; le classement comptable des frais n'est pas à traiter.

**Réponse à M. VALCROZE** : l'opposition entre informatique et bénéficiaires est trompeuse.
- Les transferts monétaires à 160 000 ménages supposent des listes, des téléphones et des liaisons : sans SI, pas de programme.
- En 2026, les bailleurs ont refusé environ 2,2 M€ de dépenses, financées sur les dons, soit la moitié des dépenses du SI. La moitié de ces refus vient de pièces manquantes, c'est-à-dire d'une chaîne d'information défaillante (annexe 3.2). Un euro du SI qui évite un euro refusé est un euro rendu aux bénéficiaires.
- La protection des données des ménages est elle-même une protection des bénéficiaires (annexe 3.3).

L'administrateur a toutefois raison sur un point : ce n'est pas un blanc-seing. Chaque service doit être justifié par un objectif du plan et suivi par un indicateur, et le ratio de frais reste surveillé, sans être le seul critère.

*3.1 b) – La revue du dispositif de pilotage et l'amélioration continue*

**La revue** (b-1) :

| Élément | Proposition |
|---|---|
| Fréquence | revue **trimestrielle** au comité de direction ; revue **annuelle** au conseil d'administration (celle de décembre demandée par la présidente) ; revue annuelle des objectifs et des indicateurs eux-mêmes |
| Participants | comité de direction (directeur général, directrices des finances et des opérations, directeur de la collecte, vous) ; responsable des systèmes d'information ; une fois par an, les chefs de mission et les responsables informatiques de mission, qui portent les dépenses des bases |
| Ce qui est revu | dépenses du SI par service et par mission, siège et missions ensemble, comparées aux prévisions de l'année (sans analyse d'écarts) ; avancement des objectifs du SI tirés du plan ; indicateurs de service ; actions décidées à la revue précédente |
| Préalables | les objectifs de 2022 sont remplacés par des objectifs tirés de « KALIVÈNE 2030 » ; les missions enregistrent leurs dépenses du SI sous des libellés communs et les transmettent chaque trimestre, pour ne plus attendre la clôture ; le partage du temps de la DSI est écrit |

**La boucle d'amélioration continue** (b-2) suit la roue de Deming (annexe 3.6) :
- **planifier** : objectifs et prévisions par service, tirés du plan ;
- **faire** : dépenses et services rendus ;
- **vérifier** : revue trimestrielle des dépenses, des indicateurs et des actions ;
- **agir** : ajuster les actions et, chaque année, les objectifs, les indicateurs et la présentation au conseil.

Un indicateur qui ne sert plus est retiré, et un nouvel objectif du plan en appelle un nouveau. Ainsi, des objectifs restés figés depuis 2022 ne sont plus possibles.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des missions ayant transmis leurs dépenses du SI du trimestre** | missions ayant transmis au siège, dans les quinze jours suivant la fin du trimestre, leurs dépenses du SI du trimestre sous les libellés communs / 12 missions × 100 | envois trimestriels des missions, suivis par la direction des finances | trimestrielle | 100 % dès la fin de 2028, contre 0 % aujourd'hui (total connu à la clôture seulement) | processus |

**Réponses tolérées**
- Fondamentaux présentés avec la refacturation interne ou les inducteurs en principe, sans en faire l'objet de la réponse.
- Autres découpages des services (par programme : sécurité alimentaire, eau et assainissement, transferts monétaires ; ou par public : terrain, bailleurs, donateurs, siège), s'ils relient les dépenses aux programmes et au plan.
- Réponse à M. VALCROZE fondée sur le coût d'un SI défaillant (refus, rapports en retard, données perdues dans la mission du pays E), sans calcul de retour sur investissement.
- Revue semestrielle au comité de direction, si la fréquence est justifiée ; comité du SI distinct du comité de direction.
- Autres indicateurs complets, par exemple :
  - **taux de dépenses refusées par les bailleurs** = dépenses refusées / fonds des bailleurs × 100, source notifications des bailleurs consolidées par la direction des finances, trimestriel, cible 1 % en 2029 (2 % en 2026), axe financier ;
  - coût du SI par base équipée, axe financier ;
  - part des dépenses du SI rattachées à un service, cible 100 %.

**Erreurs fréquentes**
- *Fondamentaux récités sans être appliqués au suivi par nature de KALIVÈNE* (`JUR-T01`, `ET-39`).
- *Réponse réduite à baisser les dépenses du SI pour respecter le ratio* — juste : relier chaque dépense au service rendu et au plan (`JUR-T03`).
- *Analyse d'écarts, coût de possession ou retour sur investissement calculés* — non demandés ; l'analyse d'écarts relève de l'UE 3.
- *Classement comptable des frais ou règles comptables propres aux associations* — hors sujet (UE 4).
- *Indicateur sans cible ni source, ou générique* (`JUR-A02`, `ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion du SI | budget du SI, coûts par service, centre de coûts et centre de services | F09 § 0 et § 2 | notion de cours |
| Tableau de bord et revue | indicateur à cinq champs, critique d'un reporting, amélioration continue (roue de Deming) | F09 § 4.1 à 4.3 | notion de cours |

---

### 3.2 – La fiabilité de la chaîne de la dépense au rapport financier (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels ». Limites : l'analyse reste qualitative ; ni écriture, ni règle comptable, ni évaluation chiffrée des postes (UE 4) ; aucune règle d'un bailleur au-delà des faits de l'annexe ; la conformité financière et comptable n'est pas traitée.

**Annexes mobilisées** : annexe 3.2 (chaîne en sept étapes, dépenses refusées en 2026 par motif, rançongiciel de la mission du pays E et ses suites, rapports dus à trois bailleurs) et annexe 1.1 (logiciel de comptabilité sur un poste par mission, envoi mensuel par fichier, 110 M€ de fonds des bailleurs).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Principe de l'analyse d'impact présenté (processus critiques, conséquences dans le temps, durée d'interruption et perte de données subies) et appliqué à l'incident | 0,5 |
| a-2 | Impact sur les processus de la mission et du siège, et sur la continuité du suivi financier (quatre mois perdus, trois semaines sans comptabilité, reconstitution partielle) | 0,5 |
| a-3 | Impact sur les trois rapports aux bailleurs et postes des comptes exposés, exercices 2026 et 2027 touchés, sans quantification | 0,5 |
| b-1 | Fiabilisation définie (exhaustivité, exactitude, autorisation, traçabilité ; contrôles généraux et applicatifs, piste d'audit) et appliquée à la chaîne | 0,5 |
| b-2 | Deux contrôles reliés chacun à un motif de refus, avec nature et responsable | 0,5 |
| b-3 | Troisième contrôle relié au troisième motif, avec nature et responsable ; cohérence d'ensemble (piste d'audit de la pièce au rapport) | 0,5 |

**Réponse attendue**

*3.2 a) – L'impact de la perte de la comptabilité de la mission du pays E*

**Principe** (a-1) : une analyse d'impact (analyse d'impact sur l'activité, ou BIA) part des **processus** touchés par un incident. Elle mesure leurs conséquences **dans le temps** : sur l'activité, sur la continuité du service et, pour un SI comptable, sur les états financiers et les comptes rendus dus aux tiers. Elle compare enfin la **durée d'interruption** et la **perte de données** subies à ce qui serait acceptable (F12 § 4 ; F10 § 4).

Ici, la perte de données réelle est de **quatre mois** d'écritures et de pièces (novembre 2026 à février 2027). Elle tient à deux causes : la seule sauvegarde était branchée sur le poste, et la mission n'avait rien envoyé au siège depuis octobre. La durée d'interruption a été de trois semaines sans aucune comptabilité, puis de six mois de reconstitution, encore à moitié faite.

**Processus et continuité du suivi financier** (a-2) :

| Processus | Impact constaté ou prévisible |
|---|---|
| Paiement des fournisseurs et des partenaires locaux (mission) | paiements suspendus trois semaines, sauf urgence : activités des partenaires et approvisionnements des projets retardés ; risque de payer deux fois ou d'oublier une facture, faute de savoir ce qui a été payé |
| Suivi de la trésorerie (mission) | comptes bancaires et caisses des bases non suivis pendant trois semaines, alors que les espèces pèsent environ un quart des dépenses : un vol ou une erreur de caisse passerait inaperçu |
| Suivi de la consommation des budgets des projets (mission et siège) | impossible de dire ce qu'il reste à dépenser par convention et par ligne ; décisions des chefs de projet prises à l'aveugle |
| Consolidation au siège (direction des finances) | aucune donnée de la mission depuis octobre 2026 : les comptes de 2026, clôturés en mars 2027, n'ont pu intégrer novembre et décembre qu'à partir des données disponibles, puis de la reconstitution ; retard à prévoir aussi pour la clôture de 2027 |
| Continuité du suivi financier | la mission a travaillé en mode dégradé (papier), sans règle préparée ; la reconstitution dépend d'originaux papier dispersés dans les bases et de relevés bancaires ; elle reste partielle six mois après ; la mission n'avait ni plan de continuité ni plan de reprise |

**Rapports aux bailleurs et postes exposés** (a-3) :
- **Les trois rapports financiers finaux**, dus dans six semaines, couvrent une période à moitié reconstituée. Ils risquent d'être remis en retard, ou remis avec des dépenses sans pièce. Les paiements en espèces sont les plus fragiles : une partie des listes signées a été remise aux partenaires. Or la pièce manquante est déjà le premier motif de refus (la moitié des 2,2 M€ refusés en 2026). Les dépenses non justifiées risquent d'être refusées puis financées sur les dons, et la confiance de ces trois bailleurs, donc les financements futurs, est en jeu.
- **Postes des comptes exposés** (sans évaluation chiffrée) :
  - **trésorerie** de la mission (soldes des banques et des caisses des bases à justifier) ;
  - **dettes** envers les fournisseurs et les partenaires locaux (factures de la période, risque d'oubli ou de double paiement) ;
  - **charges des projets** de la période (exhaustivité et imputation des quelque 4 M€ de dépenses) ;
  - **fonds attendus des bailleurs** (part des dépenses qui ne pourra pas être justifiée).

  Deux des quatre mois relèvent de l'exercice 2026, dont la clôture était en cours en mars 2027, les deux autres de l'exercice 2027 : l'exhaustivité et le rattachement des charges à chaque exercice sont exposés, et la production des comptes de 2027 est menacée de retard. L'évaluation de ces postes et leur traitement relèvent de l'UE 4.

*3.2 b) – Trois contrôles qui fiabilisent la chaîne de la dépense au rapport*

**Définition** (b-1) : fiabiliser un système d'information comptable et décisionnel, c'est garantir que les données qu'il produit sont **exhaustives, exactes, autorisées, traçables** et rattachées à la bonne période (F10 § 2 et § 3). On s'appuie pour cela sur :
- des **contrôles généraux informatiques** : accès, changements, exploitation, dont les sauvegardes et une restauration éprouvée ;
- des **contrôles applicatifs** : à la saisie, au traitement, aux interfaces, en sortie ;
- la **séparation des tâches** ;
- une **piste d'audit** qui permet de remonter de chaque montant du rapport au bailleur jusqu'à la pièce, et inversement.

Chez KALIVÈNE, la chaîne compte sept étapes, des ressaisies, un tableur de correspondance et un poste unique non sauvegardé ailleurs : la piste d'audit se rompt à chaque passage.

| Contrôle | Motif de refus (annexe 3.2 B) | Nature | Responsable | Ce qu'il garantit |
|---|---|---|---|---|
| **« Pas de pièce, pas d'écriture »** (b-2) : le logiciel refuse toute dépense sans pièce numérisée jointe et numérotée de façon unique ; pour les espèces, la liste signée par les ménages est numérisée avant toute remise au partenaire, qui n'en reçoit qu'une copie ; chaque mois, avant l'envoi au siège, une autre personne que le comptable rapproche les pièces et les écritures et relance les manquantes ; les pièces sont conservées hors du poste comptable (annexe 3.3) | pièce manquante ou illisible (1 100 k€) | préventive et automatisée à la saisie ; détective et manuelle chaque mois | comptable de la mission pour la saisie ; responsable administratif (administrative) de la mission pour le rapprochement ; direction des finances pour la règle | exhaustivité et justification de chaque dépense ; piste d'audit de la pièce à l'écriture |
| **Lignes budgétaires de chaque convention chargées dans le logiciel** (b-2) : le budget signé, ligne par ligne, est chargé avec un code commun au siège et aux missions ; une dépense ne peut être imputée qu'à une ligne existante et ouverte sur la période de la convention ; toute imputation à une ligne sensible ou nouvelle est validée par le responsable du projet, autre que celui qui saisit | dépense imputée à une ligne qui ne la prévoit pas (600 k€) | préventive, automatisée (liste fermée par convention), puis manuelle (validation) | direction des finances pour le chargement des budgets ; responsable du projet pour la validation | exactitude de l'imputation ; suppression du tableur de correspondance du siège |
| **Une règle de change unique, appliquée automatiquement** (b-3) : la direction des finances fixe une règle commune à toutes les missions (par exemple le taux réel de chaque opération de change, documenté par le bordereau de la banque) ; table de taux unique tenue par la direction des finances ; aucun taux saisi à la main ; le taux et son justificatif restent attachés à l'écriture | taux de change non justifié (300 k€) | préventive et automatisée ; détective et manuelle au siège (revue mensuelle de la table des taux et des justificatifs) | direction des finances | exactitude et justification de la conversion, identique dans toutes les missions |

Ensemble, ces trois contrôles rétablissent une piste d'audit continue, de la pièce de la base au rapport du bailleur, sans ressaisie. À terme, la plateforme TRAMÈDE, qui portera les budgets des conventions, peut en automatiser une partie.

**Réponses tolérées**
- Analyse d'impact présentée par ses étapes (processus critiques, scénario, conséquences dans le temps, objectifs de reprise), ou par les seuls critères disponibilité, intégrité et traçabilité, si elle est appliquée aux processus de la mission.
- Postes nommés autrement, sans règle comptable : « fonds à recevoir des bailleurs », « dépenses des projets », « caisses et banques » ; mention de l'information à donner sur l'incident dans les comptes, en principe.
- Autres contrôles justes, s'ils sont reliés à un motif :
  - double validation des paiements en espèces au-delà d'un seuil ;
  - envoi des pièces numérisées au siège avec le fichier mensuel ;
  - contrôle par le siège, avant le rapport, d'un échantillon de dépenses ;
  - interface entre la comptabilité des missions et le progiciel, sans fichier.
- Règle de change tirée d'une convention, si le candidat la pose comme hypothèse explicite.
- Sauvegarde hors du poste, éprouvée par une restauration, proposée en plus des trois contrôles (contrôle général informatique), si les motifs de refus sont traités.

**Erreurs fréquentes**
- *Impact réduit au coût de l'attaque ou au seul chiffrement du poste* — juste : processus, continuité du suivi, rapports aux bailleurs, postes exposés (`JUR-T03`, `JUR-T08`).
- *Quantification de l'impact sur les comptes, écritures ou règles comptables propres aux associations* — non demandées (UE 4).
- *Règles d'un bailleur inventées* (« le bailleur impose le taux de la banque centrale ») — seuls les faits de l'annexe comptent.
- *Contrôles sans nature ni responsable, ou sans lien avec un motif de refus* (`JUR-T01`).
- *Fiabilisation confondue avec l'audit légal des comptes* (`ET-34`).
- *Réponse réduite au remplacement du logiciel par TRAMÈDE* — juste : contrôles, séparation des tâches et piste d'audit, puis outil (`JUR-T09`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact | processus critiques, conséquences dans le temps, durée d'interruption et perte de données | F12 § 4 ; F10 § 4 | notion de cours |
| Fiabilisation des SI comptables et décisionnels | contrôles généraux et applicatifs, séparation des tâches, piste d'audit | F10 § 2, § 3.1 et § 3.2 | notion de cours |

---

### 3.3 – La protection des données des bénéficiaires et la reprise d'une mission (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » ; `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : la mise en œuvre technique n'est pas exigée ; aucun paramétrage d'équipement, aucun essai technique ; le RGPD n'est mobilisé qu'en principe (droits des personnes, bases légales et pouvoirs de l'autorité de contrôle : UE 1) ; aucun droit du travail ni droit local.

**Annexes mobilisées** : annexe 3.3 (listes des ménages, circulation vers les partenaires, événements des pays C, G et B, comptes et accès), annexe 3.6 (RGPD, ISO/IEC 27001:2022, Zero Trust, PCA et PRA, RTO et RPO) et annexe 1.1 (160 000 ménages, 2 400 salariés nationaux, responsables informatiques de mission, liaisons satellite, serveurs de fichiers dans les grandes bases).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Architecture de confiance définie (identité vérifiée, moindre privilège, chiffrement, cloisonnement, traçabilité ; Zero Trust comme modèle et non comme produit) et appliquée à des menaces aussi physiques et humaines | 0,5 |
| a-2 | Minimisation et chiffrement, chacun relié à un fait de l'annexe | 0,5 |
| a-3 | Cloisonnement par mission et par partenaire, et authentification, chacun relié à un fait de l'annexe | 0,5 |
| b-1 | Gestion des identités et des accès : cycle de vie lié au contrat, rôles et moindre privilège, comptes nominatifs | 0,5 |
| b-2 | Départs et revues adaptés à la rotation (fin de contrat, revue trimestrielle, nettoyage des comptes existants), rôles des acteurs | 0,5 |
| b-3 | PCA et PRA distingués ; sauvegardes hors du pays et effacement à distance | 0,5 |
| b-4 | Reprise depuis une autre base ; RTO et RPO proposés et justifiés par processus | 0,5 |

**Réponse attendue**

*3.3 a) – L'architecture de confiance et quatre mesures*

**Définition** (a-1) : une architecture de confiance organise le système d'information pour que seules des personnes identifiées et authentifiées, autorisées au strict nécessaire, accèdent aux données dont elles ont besoin, depuis des équipements maîtrisés. Les données restent protégées même si un équipement, un réseau ou un tiers est compromis. Elle combine authentification, chiffrement, cloisonnement (segmentation), moindre privilège et traçabilité (F12 § 3). Le **modèle Zero Trust** en est le cadre de référence : aucune confiance n'est accordée d'office selon la place sur le réseau, et chaque accès est vérifié selon le contexte. C'est un **modèle d'architecture, et non un produit**, qui se met en place progressivement (annexe 3.6).

Chez KALIVÈNE, la confiance est aujourd'hui implicite : quiconque détient le fichier, le téléphone ou le mot de passe partagé voit tout. Les menaces sont autant **physiques et humaines** (groupe armé, perte, évacuation) que numériques.

Les données sont des données personnelles des bénéficiaires, dont la divulgation peut mettre des personnes en danger. Les principes du RGPD (minimisation, protection contre l'accès non autorisé) s'appliquent en principe, sans analyse juridique (annexe 3.6).

| Mesure | Fait de l'annexe 3.3 | Risque traité |
|---|---|---|
| **Minimisation** (a-2) : chaque partenaire reçoit les seuls ménages qu'il sert et les seuls champs utiles à la distribution (identifiant, nom, téléphone pour le transfert), sans composition du ménage ni coordonnées GPS ; les listes et les formulaires sont purgés à la fin du projet | listes complètes de la base envoyées chaque mois par messagerie à une trentaine de partenaires, même quand ils ne servent que quelques villages | divulgation massive par un seul partenaire contraint ou négligent, comme dans le pays C |
| **Chiffrement** (a-2) : chiffrement des téléphones de collecte (avec code de verrouillage), des postes portables, des serveurs de fichiers et des fichiers transmis | téléphone perdu dans le pays B avec 300 formulaires non chiffrés ; serveur abandonné allumé et non chiffré dans le pays G ; liste du district sur le portable du partenaire, sans mot de passe, dans le pays C | lecture des données par quiconque trouve ou saisit l'équipement |
| **Cloisonnement des accès par mission et par partenaire** (a-3) : les listes ne circulent plus par messagerie ; elles sont tenues dans un espace commun où chaque mission ne voit que ses ménages, chaque base que les siens et chaque partenaire que sa liste, avec des droits de lecture limités et tracés | listes envoyées en entier par messagerie ; copies multiples dans les boîtes des salariés (pays G) | propagation de la fuite d'une mission ou d'un partenaire à l'ensemble ; copies incontrôlées |
| **Authentification** (a-3) : comptes nominatifs pour tous, plus aucun mot de passe partagé ; authentification à plusieurs facteurs pour les expatriés, pour l'accès aux listes et pour l'administration des serveurs ; un second facteur compatible avec les liaisons des bases (code reçu par message, application sans connexion) | mot de passe unique inchangé depuis 2024, connu de deux anciens salariés (pays C) ; expatriés connectés avec un mot de passe seul depuis des lieux publics | usurpation d'un compte, accès d'anciens salariés, impossibilité de savoir qui a consulté une liste |

*3.3 b) – La gestion des identités et des accès, puis la reprise d'une mission évacuée*

**Gestion des identités et des accès** (b-1 et b-2) :
- **Un annuaire unique** pour la messagerie, l'application de collecte et les serveurs de fichiers (et demain TRAMÈDE). Il est tenu par la DSI du siège, et les responsables informatiques de mission y sont correspondants : la création des comptes ne dépend plus de chaque mission.
- **Un cycle de vie lié au contrat** :
  - à l'arrivée, le compte est créé sur la déclaration de recrutement de la mission, avec une **date de fin égale à la fin du contrat** ou du projet ;
  - en cas de mobilité, les droits changent avec le poste ;
  - au départ, le compte est désactivé à la date de fin, sans attendre que la mission prévienne. C'est décisif quand un quart des salariés nationaux part chaque année (600 sur 2 400 en 2026).
- **Des rôles types** et le **moindre privilège** : agent de collecte, comptable, chef de base, partenaire. Chacun n'accède qu'à sa base ou à sa liste, et les comptes partagés disparaissent.
- **Des revues** : revue trimestrielle des comptes de chaque mission par le chef de mission et le responsable informatique, rapprochée de la liste du personnel ; nettoyage immédiat des 350 comptes de messagerie de salariés partis et des comptes de l'application de collecte.
- **Des acteurs** : vous portez la règle ; la DSI tient l'annuaire ; les missions déclarent les arrivées et les départs ; la déléguée à la protection des données vérifie les accès aux listes.

**Plan de reprise d'une mission dont une base est évacuée** (b-3 et b-4). Il faut d'abord distinguer :
- le **PCA**, qui maintient pendant la crise les activités essentielles, au besoin en mode dégradé : verser les transferts depuis une autre base, payer les fournisseurs urgents ;
- le **PRA**, qui rétablit le système d'information et les données après le sinistre.

Les deux s'appuient sur les mêmes copies et sont intégrés au plan de sécurité de chaque base, établi avec M. RENVALLE.

| Élément | Proposition | Fait qui le justifie |
|---|---|---|
| Sauvegardes hors du pays (b-3) | copies chiffrées, automatiques et quotidiennes quand la liaison le permet, des listes, des formulaires, de la comptabilité et des pièces, vers un hébergement hors du pays, avec une copie hors ligne ; restauration éprouvée chaque année ; le moins de données possible sur place | aucune copie hors du pays du serveur du pays G ; sauvegarde du pays E chiffrée en même temps que le poste |
| Effacement à distance (b-3) | téléphones et postes inscrits dans un outil de gestion de flotte mobile, qui permet de les verrouiller et de les effacer à distance ; serveurs et postes chiffrés ; liste d'évacuation qui dit qui éteint quoi et ce qu'on emporte | serveur laissé allumé et en clair dans le pays G ; téléphone perdu dans le pays B |
| Reprise depuis une autre base (b-4) | une base de repli désignée à l'avance pour chaque base, avec des téléphones de réserve et des droits préparés ; reprise à partir des copies, et non des messageries ; mode dégradé écrit pour les transferts (listes de la dernière copie, contrôle renforcé des paiements) | reprise au bout de six semaines dans le pays G, à partir des fichiers retrouvés dans les messageries |
| Objectifs (b-4) | **listes des ménages et versement des transferts** : RTO de 72 heures, RPO de 24 heures, car les ménages dépendent des transferts et les listes changent à chaque distribution ; **comptabilité de la mission** : RTO d'une semaine, RPO de 24 heures (un jour de saisie au plus), car quatre mois perdus ont menacé trois rapports ; **messagerie** : déjà en ligne, reprise immédiate depuis tout poste | transferts suspendus trois semaines ; quatre mois d'écritures perdus |

Le plan est éprouvé chaque année par un exercice d'évacuation qui comprend une restauration des données dans la base de repli.

**Réponses tolérées**
- Architecture de confiance définie sans nommer le modèle Zero Trust, si le principe de vérification de chaque accès est présent.
- Pseudonymisation des listes (identifiant à la place du nom) au titre de la minimisation ; journalisation des consultations au titre du cloisonnement.
- Autres valeurs de RTO et de RPO, si elles sont justifiées par processus et réalistes au regard des liaisons des bases (par exemple RPO d'une semaine pour la comptabilité, avec envoi hebdomadaire).
- Base de repli remplacée par la reprise depuis la capitale ou depuis le siège, en ligne, si les liaisons et la sécurité sont discutées.
- « Gestion de flotte mobile » nommée MDM (*Mobile Device Management*), si le sigle est précisé.
- Mention, en principe et sans analyse juridique, de la notification des violations de données dans les 72 heures (annexe 3.6) dans la procédure d'incident ou dans le PRA.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit à acheter* (`ET-04`, `JUR-S03`).
- *Mesures sans lien avec un fait de l'annexe, ou liste générique* (`JUR-T01`, `JUR-S05`).
- *PCA et PRA confondus, RTO et RPO inversés ou donnés sans justification* (`ET-02`, `ET-03`, `JUR-S02`).
- *Mot de passe complexe présenté comme une authentification forte* (`ET-28`).
- *MDM laissé sans précision* (confusion avec la gestion des données de référence) (`ET-13`).
- *Analyse juridique du RGPD (bases légales, droits des personnes, sanctions)* — hors sujet en UE 5 (UE 1).
- *Paramétrage d'équipements ou essais techniques détaillés* — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Le modèle Zero Trust, avis de l'ANSSI (2021) | modèle d'architecture, non un produit | `zero_trust_anssi` ; F12 § 3 | en vigueur |
| ISO/IEC 27001:2022 | mesures de sécurité (accès, chiffrement, sauvegardes, appareils mobiles) dans un système de management fondé sur les risques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| RGPD (règlement (UE) 2016/679) | minimisation, protection contre l'accès non autorisé, en principe | `rgpd` ; F15 § 4 | en vigueur |
| Gestion des identités et des accès, PCA et PRA, RTO et RPO | cycle de vie des comptes, revues, continuité et reprise | F12 § 3 et § 4 | notion de cours |

---

### 3.4 – L'audit du système d'information de la mission du pays K (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » ; `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI ». Limites : l'exécution d'essais techniques détaillés n'est pas attendue ; ni la démarche détaillée de l'audit, ni son calendrier, ni ses critères ne sont demandés ; aucun audit légal des comptes.

**Annexes mobilisées** : annexe 3.4 (huit notes brutes et conditions de la mission), annexes 3.2 et 3.3 (rançongiciel du pays E, événements des pays C, G et B, qui éclairent la gravité des constats) et annexe 1.1 (responsable informatique rattaché au chef de mission, douze missions) ; l'annexe 3.4 indique que l'audit a été confié par le directeur général.

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois fiches complètes (constat, cause, risque, recommandation, responsable), chacune regroupant des notes de l'annexe | 0,5 |
| a-2 | Hiérarchisation justifiée (gravité pour les personnes, probabilité au vu des incidents des autres missions) | 0,5 |
| b-1 | Deux facteurs de succès propres à un audit à distance puis sur une base, avec la manière de les réunir | 0,5 |
| b-2 | Deux points de vigilance propres à ce contexte, avec la manière d'y répondre | 0,5 |

**Réponse attendue**

*3.4 a) – Trois fiches de constat hiérarchisées*

Une fiche de constat relie un **fait** observé et prouvé à sa **cause**, au **risque** qu'il fait courir, à une **recommandation** et à un **responsable** ; les fiches sont hiérarchisées pour que le destinataire sache par où commencer (F10 § 1.2 et § 5). Les huit notes se regroupent en trois problèmes ; la note 6 (langue des formulaires) relève de l'inclusion (question 3.5).

| | Fiche 1 – priorité 1 | Fiche 2 – priorité 2 | Fiche 3 – priorité 3 |
|---|---|---|---|
| Notes regroupées | 2, 3 | 1, 4 (et 7 pour la procédure de sauvegarde introuvable) | 5, 7, 8 |
| Constat | 12 comptes de l'application de collecte sur 40 appartiennent à des salariés partis ; un compte « terrain » est partagé ; les listes des ménages sont envoyées en entier, chaque mois, aux deux partenaires, par messagerie | le serveur de fichiers est sauvegardé dans la même pièce, sans restauration jamais essayée ; le poste comptable ne reçoit plus de mises à jour de sécurité depuis 2024 et le mot de passe du comptable est collé sous le clavier | aucun inventaire du matériel (25 téléphones sur 60 introuvables) ; aucune règle de rangement ni de nommage ; documents introuvables ; successeur arrivé sans consigne écrite |
| Cause | aucune procédure de départ ; aucune règle de partage des listes ; poste de responsable informatique vacant deux mois | aucune règle de sauvegarde ni de suivi par le siège ; équipement non renouvelé ; habitudes non encadrées | tout repose sur la mémoire d'une personne, qui est partie ; aucune règle commune au siège et aux missions |
| Risque | divulgation des listes de ménages dans une zone de conflit, avec mise en danger de personnes ; consultation par d'anciens salariés impossible à détecter | perte de la comptabilité et des fichiers, par un rançongiciel comme dans le pays E ou par une évacuation comme dans le pays G ; rapports aux bailleurs compromis | téléphones perdus avec des données de ménages ; achats en double ; perte du savoir-faire à chaque départ |
| Recommandation | fermer d'ici un mois les 12 comptes et le compte partagé ; comptes nominatifs ; listes réduites aux ménages et aux champs utiles, transmises par un espace cloisonné ; revue trimestrielle des comptes | copie automatique hors du pays et copie hors ligne ; restauration éprouvée chaque trimestre ; remplacement ou mise à jour du poste comptable ; mot de passe personnel et second facteur | inventaire physique de tout le matériel de la mission ; procédure écrite de passation des postes clés ; règles communes de rangement et de nommage |
| Responsable | chef de mission du pays K, avec le responsable informatique de la mission ; règles fixées avec la déléguée à la protection des données | responsable informatique de la mission ; DSI du siège pour la solution de sauvegarde | chef de mission et logistique de la mission, avec la responsable de la logistique du siège pour l'inventaire |

**Hiérarchisation** (a-2) :
- La fiche 1 vient en premier : son risque touche la **sécurité des personnes**, il est irréversible une fois les données divulguées, et la pression d'un groupe armé a déjà été constatée dans le pays C.
- La fiche 2 suit : la perte de données s'est déjà produite dans les pays E et G, et elle menace les rapports aux bailleurs et les comptes, mais elle reste réparable en partie.
- La fiche 3 porte sur l'organisation : elle aggrave les deux autres, mais ses effets sont moins immédiats.

*3.4 b) – Facteurs de succès et points de vigilance d'un audit d'abord à distance, puis sur une base*

| | Élément | Manière de le réunir ou d'y répondre |
|---|---|---|
| Facteur de succès 1 (b-1) | **Une phase à distance qui prépare et cible le terrain** | liste des documents envoyée dès le lancement, avec un correspondant désigné dans la mission ; entretiens courts, planifiés aux heures où la liaison tient ; la phase à distance sert à choisir ce que l'on vérifiera sur place (sauvegardes, comptes, matériel), pour utiliser au mieux une semaine sur une base |
| Facteur de succès 2 (b-1) | **L'appui de la direction et des compétences adaptées** | lettre de mission du directeur général, relayée par la directrice des opérations et le chef de mission (accès aux bases, disponibilité des équipes) ; auditrice accompagnée d'un binôme qui lit l'arabe et connaît le terrain, indépendant de la mission auditée (salarié d'une autre mission ou du siège) |
| Point de vigilance 1 (b-2) | **La sécurité limite l'accès et biaise l'échantillon** : deux bases sur quatre inaccessibles, déplacements fixés chaque matin | la sécurité de l'auditrice prime : suivre les consignes du responsable de la sécurité ; compléter par des entretiens à distance avec les bases inaccessibles et des photos ou inventaires qu'elles envoient ; dire dans le rapport que les constats portent sur deux bases sur quatre |
| Point de vigilance 2 (b-2) | **La fiabilité et l'indépendance des preuves** : traductions faites par un responsable de la mission auditée, documents introuvables, interlocuteurs qui changent | traduction par une personne indépendante ; déclarations recoupées par l'observation sur place (matériel présent, sauvegarde, comptes) ; constats relus et validés par écrit avec les interlocuteurs présents avant le départ, puis restitution au chef de mission à son retour, contradictoire |

**Réponses tolérées**
- Autre regroupement des notes, s'il est cohérent. Par exemple, une fiche « accès et mots de passe » (notes 2 et 4) et une fiche « données des bénéficiaires et sauvegardes » (notes 1 et 3), ou une fiche sur la langue des formulaires (note 6), si trois fiches complètes sont rédigées.
- Fiches 1 et 2 inversées, si l'ordre est justifié (incident déjà survenu dans le pays E, échéance des rapports aux bailleurs).
- Fiche présentée en texte plutôt qu'en tableau ; priorité assortie d'une échéance.
- Autres facteurs de succès ou points de vigilance justes :
  - coupures de la liaison (envoi des documents en formats légers, échanges différés) ;
  - confidentialité des données emportées par l'auditrice (copies chiffrées, aucune liste de ménages hors de la mission) ;
  - suites données aux recommandations (plan d'action suivi par la direction générale).

**Erreurs fréquentes**
- *Huit constats recopiés sans regroupement, ni cause ni risque* (`JUR-T03`, `JUR-T08`).
- *Hiérarchie non justifiée, ou fondée sur l'ordre des notes*.
- *Démarche complète de l'audit, calendrier ou critères d'audit exposés* — non demandés (`JUR-T07`).
- *Essais techniques proposés comme diligences* (restauration forcée sur un serveur en service, outils de recherche de failles) — hors programme.
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Fiche de constat et hiérarchisation | constat, cause, risque, recommandation, priorité, responsable | F10 § 1.2 et § 5 | notion de cours |
| Facteurs de succès et points de vigilance de l'audit SI | indépendance, compétences, accès aux données, adhésion des audités | F10 § 0 | notion de cours |

---

### 3.5 – Un numérique sobre, inclusif et adapté au terrain (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul d'empreinte ; aucun cadre de durabilité appliqué à l'association ni assujettissement à déterminer ; ni méthode ni recette du projet TRAMÈDE ; le RGESN et la loi REEN sont situés en principe ; aucune analyse juridique des transferts de données.

**Annexes mobilisées** : annexe 3.5 (énergie des bases, équipements et fin de projet, liaisons facturées au volume, langues, téléphones simples, enquête de vulnérabilité, page de 40 secondes, choix de la région d'hébergement), annexe 3.6 (RGESN, loi REEN, RGPD) et annexe 1.1 (40 bases, liaisons satellite, 3 300 postes et 1 900 téléphones, projet TRAMÈDE).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Green IT et sobriété numérique distingués (la sobriété interroge d'abord le besoin, elle ne se réduit pas à l'économie d'énergie) et appliqués aux bases | 0,5 |
| a-2 | Bonnes pratiques sur l'énergie et sur le cycle de vie des équipements, chacune tirée d'un constat | 0,5 |
| a-3 | Bonne pratique sur le volume des échanges, tirée d'un constat | 0,5 |
| b-1 | Outils inclusifs : langues des équipes et des ménages, téléphones simples des ménages et des partenaires | 0,5 |
| b-2 | Usage éthique des données (enquête allégée, position GPS, information des ménages) et gouvernance qui porte l'exigence | 0,5 |
| c-1 | Exigence sur l'hébergement de production (région, énergie, engagements de l'éditeur) | 0,5 |
| c-2 | Exigence d'allègement des pages, mesurée dans une base, RGESN situé en principe | 0,5 |

**Réponse attendue**

*3.5 a) – Trois bonnes pratiques propres aux bases de terrain*

**Notions** (a-1) :
- Le **Green IT** réduit l'empreinte environnementale du système d'information lui-même : équipements, énergie, logiciels, usages.
- La **sobriété numérique** va plus loin : elle interroge d'abord le **besoin** (renoncer, dimensionner au juste nécessaire) avant de chercher l'efficacité. Elle ne se réduit pas à économiser l'énergie (F14 § 3).
- Pour les équipements, la fabrication pèse lourd dans l'empreinte du numérique : **allonger la durée de vie** est souvent le premier levier.

Dans les bases, la sobriété a un intérêt immédiat : le carburant arrive par la route, les liaisons sont payées au volume, et le matériel coûte cher à acheminer.

| Bonne pratique | Constat de l'annexe 3.5 | Ce qu'elle change |
|---|---|---|
| **Énergie** (a-2) : extinction du serveur et de la climatisation hors des heures de travail, sauf les équipements de liaison indispensables ; moins de serveurs locaux, les données étant tenues dans un espace commun sauvegardé hors du pays (question 3.3) ; équipements peu consommateurs choisis pour fonctionner sur panneaux solaires et batteries | salle informatique : environ un tiers de l'électricité du groupe électrogène, serveur et climatisation allumés jour et nuit alors que les bureaux ferment à 18 heures ; 32 bases sur groupes électrogènes | moins de carburant acheminé et brûlé, plus d'autonomie des bases solaires ; sobriété : on se demande si chaque base a besoin d'un serveur |
| **Cycle de vie des équipements** (a-2) : catalogue commun d'équipements robustes et réparables ; durée d'usage portée de trois à cinq ans ; formation des responsables informatiques de mission à la réparation ; inventaire par base ; à la clôture d'un projet, matériel réaffecté à un autre projet ou à une autre mission, données effacées avant tout don ; retour groupé des équipements hors d'usage vers une filière de reprise | postes remplacés au bout de trois ans ; 300 postes et 200 téléphones sortis du suivi à la clôture de 20 projets ; aucun réparateur ni aucune filière ; 350 postes achetés directement par les missions | moins d'achats et moins de déchets, moins de données qui partent avec le matériel abandonné |
| **Volume des échanges** (a-3) : mises à jour téléchargées une seule fois par base puis distribuées localement, aux heures creuses ; liens vers un espace partagé à la place des pièces jointes ; photos et pièces numérisées à la résolution suffisante, en noir et blanc pour les pièces ; une seule copie de référence, avec une durée de conservation et une purge | liaisons facturées au volume (550 k€ en 2026) ; mises à jour et pièces jointes : deux tiers du volume ; pièces conservées en plusieurs copies sans durée de conservation | moins de volume payé et transmis, liaisons libérées pour les usages utiles, moins de stockage |

*3.5 b) – Des outils inclusifs et éthiques*

**Inclusion** (b-1) :
- **Langues** : les interfaces, les formulaires, les procédures et l'aide sont proposés dans la langue de travail de chaque mission (français, anglais, arabe). Les messages aux ménages sont rédigés dans les langues qu'ils parlent, ou envoyés en message vocal pour ceux qui ne lisent pas. Les salariés nationaux participent à la conception et aux essais des formulaires. Les erreurs de saisie de la mission du pays K (note 6 de l'annexe 3.4) en montrent l'enjeu.
- **Téléphones simples** : rien n'exige un téléphone récent ou une connexion à internet de la part des ménages et des partenaires (70 % des ménages de la mission du pays A n'ont qu'un téléphone simple). L'avis de transfert arrive par message texte ou par appel vocal. Une ligne gratuite permet de poser une question ou de signaler un problème. Les partenaires reçoivent leurs listes sous une forme lisible sur leurs équipements.

**Éthique et gouvernance** (b-2) :
- **Usage des données** :
  - on ne collecte que ce qui sert : les 30 questions qui ne servent à rien sont retirées de l'enquête de 120 questions ;
  - la position GPS n'est plus enregistrée par défaut, mais seulement quand l'activité l'exige (protection des données dès la conception et par défaut, en principe) ;
  - l'information des ménages leur est donnée oralement, dans leur langue, sur ce que l'on fait de leurs données et sur leur durée de conservation ;
  - aucune réutilisation n'est faite pour d'autres fins.

  Le principe est de ne pas nuire : une donnée inutile est un risque pour les personnes sans bénéfice pour elles.
- **Gouvernance** :
  - un comité du numérique responsable est rattaché au comité de direction et piloté par vous. Il réunit la DSI, la déléguée à la protection des données, le responsable de la sécurité des équipes, la direction des opérations, la logistique, et des représentants des salariés nationaux et des partenaires ;
  - il adopte une charte du numérique responsable et éthique, approuvée par le directeur général et présentée au conseil d'administration ;
  - il vérifie, à chaque nouvel outil ou formulaire, la langue, l'accès par téléphone simple et la minimisation des données ;
  - ces exigences entrent dans le tableau de bord du SI.

*3.5 c) – Deux exigences de transition numérique responsable pour la plateforme TRAMÈDE*

**Hébergement de production** (c-1) : le choix de la région reste ouvert jusqu'à la mise en service, puis il est figé. Deux demandes vont de pair :
- **retenir la région européenne**, plus proche du siège et des missions d'Afrique et du Proche-Orient ; elle garde dans l'Union les données de la plateforme (projets, conventions, salariés, et données de bénéficiaires si la plateforme en reçoit un jour), ce qui simplifie en principe le respect du RGPD (sans analyse juridique) ;
- **obtenir de l'éditeur, par un avenant au contrat, des engagements environnementaux** :
  - publication annuelle de l'origine de l'électricité et de l'efficacité énergétique du centre de données ;
  - part d'énergie bas carbone ;
  - durée de conservation et purge des données ;
  - information avant tout changement de centre de données.

Ces critères sont suivis par le comité du numérique responsable. Faute d'engagement, ils pèseront lors du renouvellement du contrat.

**Allègement des pages** (c-2) : une page de suivi doit s'afficher dans une base en **moins de 10 secondes**, contre 40 aujourd'hui. Les leviers sont les suivants :
- texte et chiffres affichés d'abord, cartes et graphiques chargés seulement à la demande ;
- plus d'animations, images compressées ;
- une version « bas débit » pour les bases ;
- un service utilisable sur des équipements anciens.

Le temps d'affichage est **mesuré dans une base**, et non au siège. Le **RGESN** (version 2024, annexe 3.6) sert de référence : c'est un référentiel de critères d'écoconception, ni norme ni logiciel, qui couvre notamment l'architecture, l'interface, les contenus et l'hébergement. On demande à l'éditeur sa déclaration d'écoconception et l'on retient les critères du RGESN dans les exigences du paramétrage. La loi REEN (annexe 3.6) encourage l'écoconception des services numériques, sans que l'association ait d'obligation à déterminer.

**Réponses tolérées**
- Autres bonnes pratiques justes, une par domaine : priorité du solaire pour la salle informatique ; achat d'équipements reconditionnés ; synchronisation de l'application de collecte aux heures creuses ; compression automatique des pièces jointes.
- Toute autre cible de temps d'affichage justifiée, mesurée dans une base.
- Mutualisation entre missions voisines (stock commun d'équipements, maintenance partagée), si elle répond à un constat.
- Accessibilité des outils aux personnes en situation de handicap, citée en principe, en plus des langues et des téléphones simples.
- Gouvernance confiée au comité du SI existant ou au comité de direction plutôt qu'à un comité dédié, si les acteurs (DPO, sécurité des équipes, terrain) sont associés.
- Région d'hébergement nord-américaine écartée aussi pour la latence ou pour la souveraineté des données, en principe et sans analyse juridique.
- Indicateurs associés aux pratiques (durée d'usage moyenne des postes, volume transmis par base, temps d'affichage dans une base), s'ils sont complets.

**Erreurs fréquentes**
- *Sobriété confondue avec la seule économie d'énergie* ; pratiques limitées aux gestes des utilisateurs (`ET-12`).
- *Pratiques génériques de siège* (visioconférence, impression) sans lien avec les bases (`JUR-T01`).
- *Empreinte réduite à l'électricité des bases, chiffres non sourcés ou calcul d'empreinte* — non demandés ; aucun chiffre de l'étude ADEME-Arcep n'est attendu (`ET-38`).
- *Hébergement « souverain » réduit à un hébergement en France* (`ET-37`).
- *Méthode ou recette du projet TRAMÈDE traitées* — hors de la question (dossier 1).
- *Analyse juridique des transferts de données, ou cadre de durabilité affirmé applicable sans repère daté* — hors sujet (`ET-41`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT et sobriété numérique | réduire l'empreinte du SI ; interroger le besoin | F14 § 3 | notion de cours |
| Cloud et centres de données | région d'hébergement, énergie, transparence de l'éditeur | F14 § 5 | notion de cours |
| Référentiel général d'écoconception de services numériques (RGESN), version 2024 | critères d'écoconception, équipements anciens, déclaration d'écoconception | `rgesn_2024` ; F14 § 2 | en vigueur |
| Loi n° 2021-1485 du 15/11/2021 (REEN) | écoconception, limitation du renouvellement des terminaux | `loi_reen` ; F14 § 2 | en vigueur |
| RGPD (règlement (UE) 2016/679) | minimisation, protection dès la conception, en principe | `rgpd` ; F15 § 4 | en vigueur |
| Gouvernance du SI orientée RSE | comité numérique responsable, inclusion, éthique | F14 § 0 | notion de cours |
