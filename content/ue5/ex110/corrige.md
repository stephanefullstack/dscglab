# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 110 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire : métadonnées, entrepôt, lac de données ; § 6.2, choisir entre entrepôt, lac et référentiel ; § 7, interopérabilité ; § 8.1, rôles ; § 8.3, qualité ; § 8.4, cycle de vie et archivage ; § 8.6, monétisation et valeur des données), F03 architecture et urbanisation (§ 3, interopérabilité et intégration), F06 connaissances et documents (§ 4, cycle de vie documentaire et ISO 15489-1 ; § 5, archivage électronique à valeur probante et NF Z42-013), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 4, qualité d'un extrait ; § 5, biais, corrélation et causalité), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI ; § 4, indicateurs à cinq champs), F15 RGPD opérationnel (§ 1, DPO ; § 2, registre des traitements), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, indicateurs, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les images, les documents et les résultats des lots | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 2 |
| 2.2 Les échanges avec les plateformes d'enchères en direct | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 2 |
| 2.3 La justesse des estimations | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 3,5 |
| 2.4 La demande de QUOTARELLE | `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 2 |
| 2.5 Le contrôle de gestion du système d'information | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 2,5 |
| **Dossier 2 – Organiser et valoriser les données et piloter les coûts du système d'information** |  | **12** |

Répartition indicative : connaissances (types de données, lac de données, entrepôt, métadonnées, interopérabilité et ses niveaux, interface de programmation et format ouvert, méthodes d'analyse descriptive, exploratoire et prédictive, chaîne de traitement, dimensions de la qualité, monétisation directe et indirecte, principes du RGPD, cycle de vie et archivage, contrôle de gestion du SI, centre de coûts, inducteurs, indicateurs à cinq champs) environ 3,5 points (l'item 2.3 a-1 et la moitié des items 2.1-1, 2.1-2, 2.2-2, 2.2-3, 2.3 b-1, 2.4-1, 2.4-2, 2.4-4, 2.5-1 et 2.5-5, qui mêlent définition et application) ; analyse des annexes et recommandations environ 8,5 points, soit 71 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les images, les documents et les résultats des lots (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », conception d'une architecture qui associe des contenus non structurés (images, documents numérisés, vidéos) et des données structurées (résultats des ventes), en zones, avec un rattachement à l'objet et au lot, des métadonnées et des restitutions par usage. Limites : aucun modèle de données (ni modèle conceptuel, ni modèle relationnel, ni schéma en étoile), aucun calcul de volume, aucun choix d'hébergement ni de produit ; la sécurité de la photothèque, l'empreinte des images et la gestion des connaissances des experts ne sont pas à traiter.

**Annexes mobilisées** : annexe 2.1 (350 000 images en haute définition depuis 2016, photographies des lots courants dans le logiciel de gestion des ventes, 60 000 documents de provenance rangés par vendeur, 500 vidéos, résultats depuis 2010 ; numéro du lot dans deux noms d'images sur trois, nouveau numéro à chaque remise en vente, aucune description des images, trois ou quatre copies d'une même image, recherche de plus d'une demi-heure ; besoins d'un expert et de la responsable du marketing) ; annexe 1.1 (photothèque sur des serveurs au siège, logiciel de gestion des ventes en mode SaaS, douze départements, plan « CORMAVEL 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois types de données caractérisés et reconnus dans l'annexe 2.1 (résultats structurés ; noms de fichiers, informations de prise de vue et fichiers des plateformes semi-structurés ; images, documents et vidéos non structurés) ; conséquence : ni une base structurée seule ni un stockage brut seul ne conviennent | 0,5 |
| 2 | Trois zones et leur rôle appliqués au cas (dépôt des contenus d'origine, zone organisée où les contenus sont rattachés, décrits et dédoublonnés et les résultats nettoyés, zone d'exploitation par usage) ; catalogue des données | 0,5 |
| 3 | Rattachement par un identifiant unique de l'objet conservé à chaque passage en vente, le lot étant un passage ; reprise de l'existant ; trois familles de métadonnées (descriptives, techniques, de gestion) appliquées | 0,5 |
| 4 | Restitutions aux experts (tous les passages d'un objet en une recherche, sans connaître la date) et au marketing (lots adjugés au-dessus de l'estimation par département, période et pays, images validées) ; justification du choix et responsables des données | 0,5 |

**Réponse attendue**

**Les types de données** (0,5 pt) (F07 § 1 et 6.2) :
- **données structurées** : organisées selon un schéma fixe, en lignes et en colonnes, exploitables directement par une requête ou un tableau de bord ; ici, les **résultats des ventes** du logiciel de gestion des ventes (vente, lot, département, description, estimations, prix d'adjudication) ;
- **données semi-structurées** : porteuses d'étiquettes ou d'une structure souple, sans schéma fixe ; ici, les **noms de fichiers** saisis à la main (« 2027-10 mobilier lot 45 bis face retouchée »), les **informations de prise de vue** enregistrées par l'appareil, les **fichiers tableur** échangés avec les plateformes ;
- **données non structurées** : contenus sans structure exploitable tant qu'ils ne sont pas décrits ; ici, les **350 000 images**, les **60 000 documents de provenance numérisés** (lettres, factures anciennes, certificats) et les **500 vidéos**, qui forment l'essentiel du volume.
*Conséquence* : une base structurée ou un entrepôt de données ne conserve pas des images et des vidéos ; un simple stockage de fichiers bruts, comme aujourd'hui, ne permet ni de retrouver un objet ni d'analyser les résultats. Il faut une architecture qui garde les contenus dans leur forme d'origine et les **relie** aux données structurées par des métadonnées.

**L'architecture proposée** : un **lac de données gouverné**, organisé en trois zones, relié à un **espace structuré des résultats des ventes** et décrit par un **catalogue des données** (une architecture hybride, parfois appelée *lakehouse*).

**Les trois zones** (0,5 pt) :

| Zone | Rôle | Application au cas |
|---|---|---|
| **Zone de dépôt** (données brutes) | recevoir les contenus tels qu'ils sont produits, sans les modifier, avec les informations techniques captées à l'arrivée | images originales des photographes, documents numérisés, vidéos des ventes, extractions du logiciel de gestion des ventes ; l'original de chaque image n'existe qu'une fois |
| **Zone organisée** (données préparées) | rattacher chaque contenu à l'objet et au lot, le décrire, supprimer les doublons, relier les versions dérivées à leur original ; nettoyer les résultats | images rattachées et décrites, versions retouchée, catalogue et site reliées à l'original ; documents de provenance rattachés à l'objet et non plus au seul nom du vendeur ; vidéos repérées au moment du passage de chaque lot ; résultats contrôlés (question 2.3) |
| **Zone d'exploitation** (restitution) | mettre à disposition des vues adaptées à chaque usage, avec des droits d'accès | portail de recherche des experts ; magasin de données et banque d'images du marketing ; tableaux de bord des associés |

Le **catalogue des données** décrit, pour chaque ensemble, son contenu, sa source, son propriétaire, ses règles et ses droits d'utilisation ; sans lui, le lac deviendrait un « marécage de données » où l'on ne retrouve rien, ce qui est déjà la situation des dossiers actuels.

**Le rattachement et les métadonnées** (0,5 pt) :
- **un identifiant unique de l'objet**, attribué dès sa prise en charge et **conservé à chaque passage en vente** ; le **lot** devient un passage de l'objet dans une vente (numéro de vente et numéro de lot). Les images, les documents de provenance et les extraits de vidéo sont rattachés à l'objet et au lot ; un objet invendu puis remis en vente garde son identifiant, et ses images ne sont plus recopiées ;
- **la reprise de l'existant** : rattachement automatique des images dont le nom contient le numéro du lot (environ deux sur trois), puis rattachement à la main par ordre de priorité (objets remis en vente, objets de grande valeur, documents de provenance) ; repérage du passage de chaque lot dans les vidéos, à partir de l'ordre de passage des lots dans la vente ou de l'heure d'adjudication si le logiciel l'enregistre (hypothèse à mentionner) ;
- **trois familles de métadonnées** (F07 § 1 : les métadonnées décrivent les données et portent leur traçabilité) :
  - *descriptives* : département, type d'objet, époque, matière, vue, mots-clés, reprises de la description du lot plutôt que ressaisies ;
  - *techniques* : format, définition, date de prise de vue, version (originale ou dérivée), lien avec l'original ;
  - *de gestion* : identifiants de l'objet et du lot, auteur de la prise de vue, droits d'utilisation, présence de données personnelles (noms dans les documents de provenance), durée de conservation, propriétaire.

**Les restitutions et la justification** (0,5 pt) :
- **pour les experts** : une recherche par objet qui restitue en une fois tous ses passages (images, documents de provenance, description, estimations, prix), sans connaître la date des ventes, et une recherche d'objets comparables par les métadonnées descriptives ;
- **pour le marketing** : un magasin de données des résultats (lots adjugés au-dessus de leur estimation par département, par période, par type de vente et par pays de l'acheteur, en données agrégées) relié à une banque d'images validées, dont les droits d'utilisation sont connus ;
- **la justification** : l'architecture épouse les types de données (contenus non structurés conservés tels quels, résultats structurés analysés), supprime les copies multiples et les recherches d'une demi-heure, et sert le plan « CORMAVEL 2032 » (ventes en ligne, confiance dans les provenances, modernisation des données) ;
- **les responsables** : la responsable de la photothèque comme gestionnaire des contenus, chaque département comme propriétaire des descriptions de ses objets, la DSI pour l'architecture et le catalogue (F07 § 8.1).

**Réponses tolérées**
- Gestion des actifs numériques (photothèque structurée) pour les images, si elle est reliée à l'identifiant de l'objet et aux résultats, et si les zones et les métadonnées sont décrites.
- Zones nommées autrement (brute, nettoyée, exploitable ; ou trois niveaux de raffinement), si leur rôle est expliqué.
- Entrepôt de données distinct du lac pour les résultats, plutôt qu'un espace structuré dans le lac, si les deux sont reliés par l'identifiant de l'objet.
- Métadonnées de traçabilité ou de droits présentées comme une quatrième famille.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec le lac de données* (`ET-24`) — ou images et vidéos « chargées dans l'entrepôt ».
- *Lac de données sans gouvernance* — tout verser « pour plus tard » reproduit le désordre actuel des dossiers.
- *Architecture réduite à un outil à acheter ou à un hébergement* (`JUR-S06`) — choisir un nuage ou un produit n'est pas demandé.
- *Modèle de données construit* (`ET-23`, `JUR-T07`) — non demandé.
- *Rattachement au seul numéro de lot* — il change à chaque remise en vente ; c'est l'objet qu'il faut identifier.
- *Hors sujet vers la sécurité ou l'empreinte de la photothèque* — exclues par l'énoncé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données structurées et non structurées, métadonnées, entrepôt, lac de données | définitions et choix d'architecture | F07 § 1 et 6.2 | notion de cours |
| Propriétaire et gestionnaire des données | responsabilités | F07 § 8.1 | notion de cours |

---

### 2.2 – Les échanges avec les plateformes d'enchères en direct (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », limites d'échanges par fichiers préparés à la main, rôle d'une interface de programmation et d'un format ouvert de description, sur le plan technique et sur le plan organisationnel, comparés à un connecteur sur mesure. Limites : aucun détail technique des échanges, aucun schéma XML ; la cohérence d'ensemble des échanges avec le prestataire de paiement et les transporteurs n'est pas à traiter.

**Annexes mobilisées** : annexe 2.2 (deux modèles de fichiers, 400 et 250 catégories, estimations converties à la main en dollars, enchères gagnées reçues le lendemain, ressaisie pour VENDAVIO ; 90 ventes retransmises, changements non répercutés, bordereaux tardifs, montants en dollars non convertis, troisième plateforme en 2029 ; interface de programmation et format ouvert d'ORBALOT, annonce de VENDAVIO, interface du logiciel de gestion des ventes jamais utilisée, connecteur sur mesure proposé par PIXORANE) ; annexe 2.3 (devises et doublons) ; annexe 1.1 (ORBALOT, VENDAVIO, PIXORANE, six lots sur dix adjugés en ligne, 95 pays).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois limites appuyées sur l'annexe 2.2 : échanges point à point préparés à la main et non évolutifs ; données décalées (changements non répercutés, enchères le lendemain) ; hétérogénéité des catégories et des devises ; ressaisie source d'erreurs et de doublons | 0,5 |
| 2 | Interopérabilité définie et ses quatre niveaux (technique, syntaxique, sémantique, organisationnel) ; apport technique de l'interface de programmation (échanges automatiques et au fil de l'eau, logiciel de gestion des ventes comme source unique) et du format ouvert (un seul modèle, catégories communes, devise explicite) | 0,5 |
| 3 | Apport organisationnel (fin des envois et des ressaisies, responsabilités, contrat d'interface, indépendance vis-à-vis d'un prestataire) ; comparaison avec le connecteur sur mesure (point à point, un par plateforme, dépendance à l'agence) | 0,5 |
| 4 | Deux conditions de mise en œuvre appliquées au cas (correspondance unique des rubriques vers la liste commune avec un propriétaire, logiciel de gestion des ventes comme seule source des changements, contrat d'interface et suivi des échanges, essai sur une vente, solution d'attente pour VENDAVIO) | 0,5 |

**Réponse attendue**

**Trois limites des échanges actuels** (0,5 pt) parmi :
1. **Des échanges point à point, préparés à la main et non évolutifs** : deux envois par vente retransmise, soit 180 envois en 2027, chacun à un modèle différent (45 et 30 colonnes) et avec sa propre correspondance des catégories (400 et 250) ; une troisième plateforme, souhaitée pour 2029, demanderait un troisième modèle et une troisième correspondance : le coût croît avec chaque partenaire.
2. **Des données décalées** : les changements faits après l'envoi ne sont pas répercutés (lots retirés restés en ligne, descriptions corrigées jamais mises à jour), ce qui expose la maison à vendre ce qui n'est plus à vendre ou à décrire faussement un objet, alors que la confiance est un objectif de « CORMAVEL 2032 » ; les enchères gagnées arrivent le lendemain et les acheteurs des plateformes reçoivent leur bordereau un à deux jours après ceux de la salle.
3. **Une hétérogénéité sémantique** : chaque plateforme a ses catégories ; VENDAVIO travaille en dollars, et ses montants sont enregistrés sans conversion, ce qui fausse les résultats (4 000 lots, annexe 2.3).
4. **Une ressaisie source d'erreurs** : les enchères de VENDAVIO sont ressaisies à la main ; l'import suivi d'une ressaisie produit des doublons (1 500 lots, annexe 2.3).

**L'interopérabilité et l'apport de l'interface de programmation et du format ouvert** (0,5 pt pour le plan technique, 0,5 pt pour le plan organisationnel et la comparaison) (F07 § 7 ; F03 § 3) :

L'**interopérabilité** est la capacité de systèmes différents, ici ceux de CORMAVEL Enchères et de deux plateformes, à **échanger des données et à les utiliser** sans intervention manuelle. Elle se joue à quatre niveaux : **technique** (le canal d'échange), **syntaxique** (la forme des données), **sémantique** (le même sens pour les mêmes données : catégories, devises) et **organisationnel** (processus, responsabilités, engagements entre partenaires).

*Sur le plan technique* :
- une **interface de programmation** (API) est un point d'accès publié par une application, documenté et sécurisé, par lequel une autre application lit ou transmet des données sans passer par un fichier. Reliée à celle du logiciel de gestion des ventes (comprise dans l'abonnement), l'interface d'ORBALOT permet de publier les lots et leurs images au fil de l'eau, de répercuter immédiatement un retrait ou une estimation corrigée, et de recevoir chaque enchère gagnée dès l'adjudication : le logiciel de gestion des ventes devient la **source unique** des lots, sans export ni ressaisie ;
- un **format ouvert** est un format dont la spécification est publique et utilisable sans dépendre d'un éditeur. Le format de description des lots apporte l'interopérabilité **syntaxique** (un seul modèle pour toutes les plateformes qui l'adoptent, au lieu d'un fichier par plateforme) et **sémantique** (une liste commune de catégories, une devise indiquée pour chaque montant, ce qui supprime la confusion entre dollars et euros).

*Sur le plan organisationnel* :
- le temps passé à préparer deux envois par vente et à ressaisir les enchères est libéré pour des tâches de contrôle ; chaque changement est fait une fois, dans le logiciel, par le département responsable ;
- les échanges deviennent des engagements : un **contrat d'interface** avec chaque plateforme (données échangées, délais, disponibilité, traitement des incidents, évolutions) ;
- le format ouvert réduit la **dépendance** : une troisième plateforme qui l'adopte se raccorde sans nouveau modèle de fichier ; la maison ne dépend plus d'un prestataire pour chaque raccordement.

*La comparaison avec le connecteur sur mesure de PIXORANE* : il automatiserait les fichiers actuels, mais garderait des échanges **point à point**, un par plateforme, avec leurs correspondances propres ; il serait développé et maintenu par l'agence, facturée au temps passé, ce qui accroîtrait la dépendance à PIXORANE et le coût de chaque nouvelle plateforme ; il prolongerait un modèle d'échange que les plateformes abandonnent. Il ne se justifie, au plus, que comme **solution d'attente** pour VENDAVIO jusqu'à son interface annoncée pour 2029.

**Deux conditions de mise en œuvre** (0,5 pt) parmi :
1. **Une correspondance unique et gouvernée** entre les rubriques des douze départements et la liste commune de catégories du format, tenue par un propriétaire désigné (le responsable des ventes en ligne avec les départements) : c'est une donnée de référence, à faire vivre.
2. **Le logiciel de gestion des ventes comme seule source** : tout changement (estimation, retrait, description) y est fait, jamais sur une plateforme ; les montants y sont enregistrés avec leur devise et convertis selon une règle unique.
3. **Le pilotage des échanges** : contrat d'interface avec chaque plateforme, suivi des échanges (rejets, retards), gestion des versions de l'interface ; un développement confié à l'agence ou à l'éditeur sur un résultat défini, et non en jours facturés sans engagement.
4. **Une mise en œuvre progressive** : un essai sur une vente retransmise avec ORBALOT avant la généralisation, puis VENDAVIO en 2029.

**Réponses tolérées**
- Mention de XML ou de JSON comme exemples de formats structurés, sans développement technique.
- Échange de données informatisé cité comme forme ancienne d'échanges structurés entre entreprises, si le candidat montre qu'une interface de programmation répond mieux au besoin d'échanges au fil de l'eau.
- Connecteur sur mesure accepté pour VENDAVIO à titre transitoire, s'il est limité dans le temps et confié sur un résultat défini.

**Erreurs fréquentes**
- *Interopérabilité seulement technique* (`ET-36`) — oublier les catégories, les devises et les responsabilités.
- *Format ouvert confondu avec un logiciel libre ou gratuit* — c'est la spécification qui est publique.
- *Interface de programmation confondue avec un format* — l'une est un canal d'accès, l'autre une forme de données ; ils se complètent.
- *Détail technique des échanges* — non demandé (limite du programme).
- *Hors sujet vers le prestataire de paiement et les transporteurs* — non demandés dans ce dossier.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité et ses quatre niveaux ; interfaces de programmation ; formats ouverts | définitions et apport | F07 § 7 ; F03 § 3 | notion de cours |

---

### 2.3 – La justesse des estimations (3,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », choix de la méthode qui répond à une question de justesse des estimations dans une maison de ventes ; `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », traitement de défauts de qualité relevés dans un extrait ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », lecture critique d'une affirmation au vu de tableaux de parts (effet de composition, corrélation et causalité) et choix de la restitution. Limites : aucun calcul statistique, aucune requête, aucun développement d'apprentissage automatique ; aucune réglementation des ventes aux enchères.

**Annexes mobilisées** : annexe 2.3 (question du président ; convention de la fourchette ; tableau A par département : parts, part en ligne, évolution, + 9 points pour les bijoux et montres ; tableau B par type de vente : 38 % au-dessus en ligne contre 24 % en salle, 62 % pour les lots remis en vente, 30 % pour les autres lots ; quatre défauts ; positions de M. QUESSIGNAC, de Mme BRAMEVILLE et de M. ARNESSAC) ; annexe 2.2 (montants de VENDAVIO en dollars, ressaisie) ; annexe 2.1 (nouveau numéro de lot à chaque remise en vente) ; annexe 1.1 (230 ventes, 110 000 lots adjugés, six lots sur dix adjugés en ligne).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyses descriptive (que s'est-il passé ?), exploratoire (pourquoi ? croisements, anomalies) et prédictive (que va-t-il se passer ?) distinguées | 0,5 |
| a-2 | Choix justifié : une base descriptive fiable, puis une analyse exploratoire pour expliquer les écarts et éprouver l'affirmation ; prédictive écartée pour l'instant (question sur le passé, données non fiables) | 0,5 |
| b-1 | Chaîne en cinq étapes appliquée au cas (collecte des sources, nettoyage, structuration avec définitions communes, analyse, restitution aux associés) et responsables | 0,5 |
| b-2 | Deux défauts traités, chacun avec le traitement des données de 2027 et la correction à la source | 0,5 |
| b-3 | Troisième défaut traité de même ; prévention par des contrôles à la saisie, un identifiant de l'objet et un suivi de la qualité | 0,5 |
| c-1 | Lecture des tableaux : écart brut de 14 points, réduit à 6 points sans les lots remis en vente ; effet de la composition par département ; effet des défauts, dont le bond des bijoux et montres | 0,5 |
| c-2 | Appréciation : affirmation non établie en l'état ; « trop basses » relève aussi d'un choix commercial ; proposition de validation par un associé disproportionnée ; mesures proportionnées proposées | 0,5 |

**Réponse attendue**

**a) La méthode d'analyse** (1 pt) (F08 § 2) :
- l'**analyse descriptive** répond à la question « que s'est-il passé ? » : parts, répartitions, évolutions, comparaisons à une cible ; c'est ce que donnent les tableaux de l'annexe 2.3 ;
- l'**analyse exploratoire** répond à « pourquoi ? » : elle croise les données selon plusieurs axes, cherche des motifs, des anomalies et des facteurs explicatifs ;
- l'**analyse prédictive** répond à « que va-t-il se passer ? » : elle s'appuie sur l'historique pour prévoir un résultat, par exemple le prix probable d'un objet.

*Le choix* : la question « nos estimations sont-elles justes ? » porte sur le passé et demande d'expliquer des écarts, département par département. Il faut d'abord une **analyse descriptive fiable** (des indicateurs de justesse calculés sur des données corrigées : part des lots adjugés dans, au-dessus et au-dessous de la fourchette, part d'invendus), puis une **analyse exploratoire** qui croise le type de vente, le département, le premier passage ou la remise en vente, la modification ou non de l'estimation, la tranche d'estimation et l'expert, pour comprendre d'où viennent les écarts et éprouver l'affirmation de M. QUESSIGNAC. L'analyse **prédictive** n'est pas adaptée aujourd'hui : elle répond à une autre question, et elle apprendrait sur des données faussées (estimations remplacées, montants en dollars, doublons) ; elle pourra être étudiée plus tard, sur un historique propre, comme une aide aux experts et non comme un substitut à leur jugement.

**b) La chaîne de traitement et les défauts** (1,5 pt) (F08 § 1 et 4 ; F07 § 8.3) :

*La chaîne* (0,5 pt) :
1. **Collecte** : le logiciel de gestion des ventes (lots, estimations, prix, statut, type de vente, département, expert), les enchères des plateformes reçues par interface de programmation (question 2.2), le cours des devises du jour de chaque vente.
2. **Nettoyage** : traitement des défauts relevés (ci-dessous), consigné dans un journal des corrections.
3. **Structuration** : un magasin de données des résultats, dont chaque ligne est un passage d'un lot en vente, avec ses axes d'analyse (département, type de vente, date, expert, premier passage ou remise en vente, tranche d'estimation) et des **définitions communes** écrites dans un dictionnaire (« estimation de référence = estimation publiée dans le catalogue », « lot retiré », « invendu »).
4. **Analyse** : descriptive puis exploratoire, comme indiqué en a).
5. **Restitution** : un tableau de bord pour les associés, par département et par type de vente, avec des barres empilées à 100 % (au-dessous, dans, au-dessus, invendus), les évolutions et un commentaire ; présenté avant l'été, comme demandé, puis chaque trimestre.
*Les responsables* : chaque associé, propriétaire des résultats de ses départements ; M. ARNESSAC, gestionnaire des données au quotidien ; la DSI, qui construit et fait fonctionner la chaîne.

*Trois défauts traités* (0,5 pt pour les deux premiers, 0,5 pt pour le troisième et la prévention) parmi :

| Défaut | Traitement des données de 2027 | Correction à la source |
|---|---|---|
| **Estimations modifiées sans historique** (un lot sur cinq des ventes en ligne) | l'estimation publiée n'est plus connue : la retrouver, pour un échantillon, dans les catalogues publiés ; à défaut, signaler ces lots et lire leurs résultats avec prudence | conserver toutes les versions de l'estimation, avec leur date et leur auteur ; mesurer la justesse sur l'estimation publiée ; justifier toute modification après publication |
| **Lots retirés comptés en invendus** (environ 3 000) | les reclasser dans un statut « retiré » et les sortir du calcul des parts | statut « retiré » distinct et obligatoire, avec son motif, dans le logiciel de gestion des ventes |
| **Montants en dollars non convertis** (environ 4 000 lots de VENDAVIO) | les convertir en euros au cours du jour de la vente avant toute comparaison avec l'estimation | enregistrer chaque montant avec sa devise et le convertir automatiquement à l'import ; le format ouvert indique la devise (question 2.2) |
| **Doublons** (environ 1 500 lots) | dédoublonner par la vente, le numéro de lot et l'enchère ; relier les passages d'un même objet | import automatique sans ressaisie (question 2.2), contrôle d'unicité à l'enregistrement, identifiant de l'objet conservé à chaque remise en vente (question 2.1) |

*La prévention* : des contrôles à la saisie, un propriétaire par domaine de données et des indicateurs de qualité suivis (part des lots sans estimation publiée connue, part des montants sans devise, part des doublons) ; corriger à la source vaut mieux que nettoyer chaque année.

**c) L'affirmation et la proposition de M. QUESSIGNAC** (1 pt) (F08 § 5) :

*La lecture des tableaux* (0,5 pt) :
- **l'écart brut existe** : dans les ventes uniquement en ligne, 38 % des lots sont adjugés au-dessus de la fourchette, contre 24 % dans les ventes en salle retransmises, soit 14 points ; « plus d'un lot sur trois » est exact ;
- **il tient pour une large part aux lots remis en vente** : un lot sur quatre des ventes en ligne est un objet invendu remis en vente avec une estimation abaissée, et 62 % de ces lots partent au-dessus ; pour les autres lots des ventes en ligne, la part est de 30 %, soit 6 points de plus que la salle seulement (en comparant avec prudence, car la part des lots remis en vente dans les ventes en salle n'est pas connue). Abaisser l'estimation d'un invendu est une décision voulue, pas une erreur d'estimation ;
- **la composition par département pèse** : les départements qui vendent au moins la moitié de leurs lots en ligne (jouets et objets de collection 40 %, vins et spiritueux 38 %, livres et manuscrits 34 %, céramiques et verrerie 30 %) ont des parts au-dessus élevées, ceux qui vendent surtout en salle des parts faibles (tableaux et dessins et mobilier et objets d'art 18 %, art moderne et contemporain 16 %), à l'exception des arts d'Asie (30 % au-dessus pour 30 % de lots en ligne) ; on ne sait pas, à ce stade, si c'est le type de vente ou la nature des objets qui explique l'écart : seule l'analyse exploratoire, à département égal, le dira (corrélation n'est pas causalité) ;
- **les défauts faussent la lecture, dans les deux sens** : les estimations abaissées la veille de la vente (un lot sur cinq en ligne) gonflent la part au-dessus des ventes en ligne ; les montants en dollars, enregistrés lors de ventes en salle retransmises, gonflent au contraire la part au-dessus de la salle si le dollar vaut moins que l'euro, et leur correction creuserait l'écart ; le **bond de + 9 points des bijoux et montres**, sur lequel M. QUESSIGNAC s'appuie, coïncide avec l'apparition, en 2027, des 2 000 lots de ce département adjugés sur VENDAVIO et enregistrés en dollars, lors de ventes **en salle retransmises** : un montant en dollars lu comme un montant en euros fausse le prix ; ce bond ne dit donc rien des ventes en ligne.

*L'appréciation et la proposition* (0,5 pt) :
- **l'affirmation n'est pas établie** en l'état : l'écart brut tient en partie aux lots remis en vente et à la composition des départements, et des défauts qui jouent dans les deux sens empêchent d'en mesurer le reste ; seule une analyse sur données corrigées, à département égal, permettra de conclure ;
- **« trop basses » est aussi un jugement** : pour Mme BRAMEVILLE, une estimation attractive est un choix commercial qui attire les enchérisseurs, et les ventes en ligne ont moins d'invendus (20 % contre 25 %) ; la justesse d'une estimation dépend de l'objectif fixé (informer le vendeur, attirer les enchères), que les associés doivent arrêter ensemble ;
- **la proposition est disproportionnée** : faire valider par un associé plus de 60 000 estimations par an est impossible (M. ARNESSAC), coûteux pour les associés et non fondé sur des données fiables ;
- **des mesures proportionnées** : corriger les données et produire l'analyse avant l'été ; interdire toute modification d'estimation après publication sans trace ; fixer, par département, une fourchette cible des parts au-dessus et au-dessous ; réserver un contrôle par le directeur du département aux lots de grande valeur ou aux écarts répétés ; suivre ces parts chaque trimestre.

**Réponses tolérées**
- Analyse diagnostique présentée comme une forme d'analyse exploratoire.
- Analyse prédictive proposée comme étape ultérieure d'aide à l'estimation, si elle est conditionnée à des données corrigées et laissée à l'appréciation des experts.
- Autre ordre de traitement des défauts, ou doublons et lots retirés traités ensemble, si chaque traitement et sa correction à la source sont précisés.
- Hypothèse sur le sens de l'effet des dollars, si elle est formulée comme telle ; effet des dollars sur l'écart entre ventes en ligne et ventes en salle lu dans un sens ou dans l'autre, s'il est justifié.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — conclure que le canal en ligne « cause » des estimations trop basses.
- *Analyse prédictive confondue avec une description* — « prédire » à partir des parts de 2027.
- *Défauts ignorés* — lire les tableaux comme des données sûres alors que l'annexe en relève quatre.
- *Calcul statistique ou requête* — non demandés.
- *Analyse décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`) — citer un logiciel de tableaux de bord sans chaîne de traitement.
- *Interprétation sans conséquence pour la décision* (`JUR-D06`) — ne pas se prononcer sur la proposition de M. QUESSIGNAC.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive | définitions et choix | F08 § 2 | notion de cours |
| Chaîne décisionnelle (collecte, nettoyage, structuration, analyse, restitution) ; qualité d'un extrait | méthode | F08 § 1 et 4 ; F07 § 8.3 | notion de cours |
| Biais de lecture, effet de composition, corrélation et causalité | lecture critique | F08 § 5 | notion de cours |

---

### 2.4 – La demande de QUOTARELLE (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », demande d'achat de données appréciée de façon critique (valeur, modèle économique, risques), en distinguant des résultats publiés et des données personnelles d'enchérisseurs au regard des principes du RGPD rappelés dans l'annexe 2.6, du rôle du DPO et du registre ; règles de conservation et d'archivage de documents d'activité. Limites : RGPD en principe, sans analyse juridique, sans base légale à qualifier, sans qualification des parties, sans formalité ni sanction ; aucune durée de conservation à rechercher ; aucun droit d'auteur ; aucune réglementation des ventes aux enchères ; aucune valorisation financière des données.

**Annexes mobilisées** : annexe 2.4 (offre de QUOTARELLE : historique depuis 1984, 150 k€ puis 30 k€ par an, exclusivité de cinq ans, option des 40 000 enchérisseurs pour 60 k€ par an, abonnements de 20 k€ remplacés ; note du DPO : résultats publiés sans nom, provenances nominatives dans certaines descriptions, numérique depuis 2010 seulement, finalité des comptes des enchérisseurs, registre, procès-verbaux et bordereaux conservés sans règle ; positions) ; annexe 2.6 (principes du RGPD, guide sur la monétisation, cycle de vie, ISO 15489-1, NF Z42-013) ; annexe 2.3 (défauts des données de résultats) ; annexe 1.1 (chiffre d'affaires de 34 M€, enchérisseurs de 95 pays).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Monétisation définie (directe, indirecte) ; résultats appréciés : données en principe non personnelles et déjà publiées, valeur d'une série historique, mais historique numérique limité à 2010, provenances nominatives, qualité des données, exclusivité, recette modeste | 0,5 |
| 2 | Données des enchérisseurs appréciées au regard des principes du RGPD : finalité initiale, réutilisation incompatible, transparence, minimisation ; pas de cession de propriété ; DPO et registre ; risque pour la confiance des meilleurs clients | 0,5 |
| 3 | Recommandation argumentée : refus de l'option ; licence non exclusive et limitée des résultats depuis 2010, corrigés et sans nom, ou report ; décision des associés après avis du DPO | 0,5 |
| 4 | Deux règles de conservation et d'archivage des procès-verbaux et des bordereaux, appliquées au cas (tableau de gestion avec durée, sort final et responsable ; archivage électronique qui garantit intégrité, pérennité et traçabilité, réversibilité ; inventaire du papier ; destruction tracée) | 0,5 |

**Réponse attendue**

La **monétisation des données** consiste à en tirer une valeur économique : **directement**, en les vendant ou en concédant un droit de les utiliser ; **indirectement**, en les utilisant pour mieux décider ou mieux servir les clients, ou en les échangeant contre un service (F07 § 8.6). La demande de QUOTARELLE est une monétisation directe, assortie d'un échange (l'accès gratuit à sa base) ; elle doit être appréciée de façon critique, en distinguant deux ensembles de données.

**Les résultats des ventes** (0,5 pt) :
- *ce qui plaide pour* : publiés sur le site sans nom de vendeur ni d'acheteur, ils ne sont en principe pas des données personnelles ; leur valeur tient à la **série historique structurée**, que la maison est seule à détenir ; leur diffusion dans une base de prix accroît la visibilité de la maison auprès des vendeurs et des collectionneurs (« notre vitrine », M. SALVATIER) ;
- *ce qui appelle la prudence* :
  - l'historique « depuis 1984 » **n'existe pas sous forme numérique** : de 1984 à 2009, les résultats ne figurent que dans les procès-verbaux papier, avec les noms des vendeurs et des acheteurs ; les en extraire coûterait cher et exposerait des données personnelles ;
  - certaines descriptions citent une **provenance nominative** (« ancienne collection de M. X. ») : ce sont des données personnelles, à retirer avant toute cession ;
  - la **qualité** des résultats est douteuse (estimations remplacées, montants en dollars, doublons, question 2.3) : vendre des données fausses, que QUOTARELLE diffuserait dans le monde entier, nuirait à la réputation de la maison ;
  - l'**exclusivité de cinq ans** prive la maison de toute autre valorisation de son propre patrimoine de données ;
  - la **recette est modeste** : 150 k€ représentent moins de 0,5 % du chiffre d'affaires annuel de 34 M€, et 30 k€ par an moins de 0,1 % ; ce n'est pas une « recette sans effort » (Mme LORVANDE) : il faut corriger, extraire et contrôler les données.

**Les données des enchérisseurs** (0,5 pt), au regard des principes du RGPD (annexe 2.6, en principe) :
- **finalité** : les enchérisseurs ont créé leur compte « pour participer aux ventes de CORMAVEL Enchères et recevoir ses catalogues » ; transmettre leurs données à un tiers pour qu'il leur vende ses abonnements et annonce les ventes d'autres maisons est une finalité nouvelle, **incompatible** avec celle qui leur a été annoncée ;
- **loyauté et transparence** : aucune transmission à des tiers ne leur a été annoncée ;
- **minimisation** : la liste comprend les départements suivis et le **montant maximal enchéri**, informations sans rapport avec un abonnement à une base de prix ;
- **pas de cession de propriété** : selon l'autorité de contrôle, on ne cède pas un droit de propriété sur des données personnelles et l'on ne renonce pas à ses droits sur elles ; environ un tiers des personnes refusent de vendre leurs données, quel qu'en soit le prix ;
- **gouvernance** : le DPO doit être consulté avant toute décision (F15 § 1) ; le registre décrit la gestion des comptes des enchérisseurs avec sa seule finalité (F15 § 2) ;
- **l'enjeu économique** : ces 40 000 enchérisseurs actifs sont « le premier capital » de la maison (M. SALVATIER) ; les céder, pour 60 k€ par an, à un acteur qui les orienterait vers des maisons partenaires, donc concurrentes, détruirait leur confiance et la relation personnelle que « CORMAVEL 2032 » veut préserver.

**La recommandation** (0,5 pt) :
- **refuser l'option sur les enchérisseurs**, sans négociation possible ;
- pour les résultats, **ne pas céder, mais concéder une licence d'utilisation non exclusive et limitée dans le temps** (par exemple trois ans), portant sur les résultats depuis 2010, **après correction** des défauts relevés, sans nom ni provenance nominative ; refuser l'exclusivité ; exiger la mention de la source ; accepter l'accès gratuit à la base de QUOTARELLE ; à défaut d'accord sur ces conditions, reporter, et valoriser d'abord ces données en interne (analyse des estimations, recherche des experts : questions 2.1 et 2.3) ;
- **faire décider les associés**, sur l'avis préalable du DPO ; instaurer la règle selon laquelle toute nouvelle utilisation de données de clients lui est soumise avant d'être décidée.

**Deux règles de conservation et d'archivage** (0,5 pt) parmi (annexe 2.6 ; F07 § 8.4 ; F06 § 4 et 5) :
1. **Un tableau de gestion des documents** : pour chaque catégorie (procès-verbaux, bordereaux, et aussi documents de provenance, images), la durée d'utilité courante, la **durée de conservation fixée par la réglementation**, que le conseil juridique précisera, le **sort final** (destruction tracée ou versement dans les archives définitives, par exemple pour les procès-verbaux, mémoire des ventes de la maison) et le responsable ; c'est l'application des principes de la gestion des documents d'activité (ISO 15489-1).
2. **Un archivage électronique des procès-verbaux et des bordereaux numériques** : versement régulier, par exemple chaque année, depuis le logiciel de gestion des ventes vers un système d'archivage qui garantit l'**intégrité**, la **pérennité** de la lisibilité (formats durables) et la **traçabilité** des accès et des opérations, sur le modèle de la NF Z42-013, citée en principe ; assorti d'une clause de **restitution** des données dans un format lisible si le contrat avec l'éditeur prenait fin.
3. **L'inventaire du papier** : recenser les cartons conservés depuis 1984 par catégorie et par année, les conserver dans des conditions qui les protègent, numériser selon une procédure fiable ce qui sert encore, sans détruire les originaux tant que leur durée de conservation n'est pas échue.
4. **La destruction tracée au terme des durées** : supprimer ou détruire les documents et les données personnelles dont la durée est échue, en conservant la trace de la destruction (limitation de la conservation, RGPD), et séparer les archives de la base de production, avec un accès restreint.

**Réponses tolérées**
- Refus de toute la demande, y compris des résultats, s'il est argumenté (qualité des données, exclusivité, avantage donné aux concurrents) et assorti d'une valorisation interne.
- Contre-proposition de statistiques agrégées par département et par période, à la place des résultats lot par lot.
- Rôle d'un administrateur des données évoqué pour instruire les projets de valorisation, présenté comme un choix d'organisation.

**Erreurs fréquentes**
- *Monétisation présentée sans regard critique* — accepter 150 k€ comme une « recette sans effort ».
- *« Les données appartiennent à l'entreprise »* — faux pour les données personnelles des enchérisseurs (F07 § 10).
- *Analyse juridique* — base légale, droits des personnes, sanctions, droit des contrats : non demandés et relevant de l'UE 1.
- *Durées de conservation inventées* — l'énoncé les renvoie au conseil juridique ; aucune recherche n'est attendue.
- *DPO présenté comme décisionnaire ou confondu avec le RSSI* (`ET-29`) — il conseille et contrôle ; la décision appartient aux associés.
- *Archivage confondu avec une simple sauvegarde* — l'archivage garantit l'intégrité et la lisibilité sur la durée de conservation, puis le sort final.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : finalités, compatibilité des réutilisations, loyauté et transparence, minimisation, conservation limitée, registre, DPO, en principe | `rgpd` ; F15 § 1 et 2 ; annexe 2.6 | en vigueur |
| Autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? » (17/11/2025) | pas de cession de propriété ; refus d'environ un tiers des personnes de vendre leurs données | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.6 | publié |
| ISO 15489-1, gestion des documents d'activité (concepts et principes) | tableau de gestion, sort final | `iso_15489_1` ; F06 § 4 ; annexe 2.6 | en vigueur |
| NF Z42-013, archivage électronique (AFNOR) | intégrité, pérennité, traçabilité, en principe | `nf_z42_013` ; F06 § 5 ; annexe 2.6 | en vigueur |
| Monétisation directe et indirecte ; cycle de vie et archivage | définitions et approche critique | F07 § 8.4 et 8.6 | notion de cours |

---

### 2.5 – Le contrôle de gestion du système d'information (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », objet du contrôle de gestion du SI, centre de coûts, budget du SI, coûts directs, indirects et cachés, affectation des dépenses par inducteurs sans refacturation, suivi des achats numériques hors DSI, indicateurs à cinq champs. Limites : aucun montant à calculer, aucune refacturation, aucune analyse d'écarts, aucun coût complet au sens du contrôle de gestion, aucune règle comptable.

**Annexes mobilisées** : annexe 2.5 (dépenses de 1 700, 1 900 et 2 100 k€ de 2025 à 2027 par nature, hausse portée par l'agence et les abonnements ; ligne unique ; enveloppe globale de 2,2 M€ pour 2028 sans détail ni suivi ; achats directs de 90, 120 et 150 k€ hors dépenses du SI ; mesures disponibles par département ; témoignages) ; annexe 1.1 (douze départements, 150 salariés, DSI de six personnes, TERMOLYS, PIXORANE, dépenses d'environ 2,1 M€) ; annexe 2.1 (images sans département).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Fondamentaux présentés : objet (combien coûte le SI, à qui il sert, ce qu'il apporte), centre de coûts et centre de services, budget du SI, coûts directs, indirects et cachés, inducteurs ; CORMAVEL Enchères positionnée comme centre de coûts avec affectation pour information | 0,5 |
| 2 | Budget du SI construit avec les départements (fonctionnement et projets, par nature et par projet) à la place de l'enveloppe globale, appuyé sur la lecture de la hausse de 400 k€ ; suivi trimestriel des dépenses | 0,5 |
| 3 | Trois inducteurs reliés aux dépenses qu'ils expliquent (utilisateurs du logiciel de gestion des ventes, lots publiés en ligne ou jours de l'agence par département, postes ou demandes d'assistance) ; coûts communs ; enregistrement préalable des demandes à l'agence | 0,5 |
| 4 | Suivi des achats directs : recensement, déclaration à la DSI, intégration dans un budget du SI consolidé par département, repérage des factures, revue des doublons | 0,5 |
| 5 | Deux indicateurs complets (formule, source, fréquence, cible, axe) reliés aux constats | 0,5 |

**Réponse attendue**

**Les fondamentaux** (0,5 pt) (F09 § 2) : le **contrôle de gestion appliqué au système d'information** rend la dépense numérique lisible et la relie à la valeur produite ; il répond à trois questions : combien coûte le SI, à qui il sert, ce qu'il apporte. Il repose sur :
- un **budget du SI**, structuré par nature (personnel, prestations, abonnements, licences, télécommunications) et par destination (fonctionnement de l'existant, projets) ;
- la distinction des **coûts directs** (rattachables à une application ou à un service : l'abonnement au logiciel de gestion des ventes), **indirects** (communs : réseau, messagerie, équipe de la DSI) et **cachés** (temps de ressaisie, achats hors DSI, doublons d'abonnements) ;
- des **inducteurs**, grandeurs mesurables qui expliquent la consommation d'un service (utilisateurs, postes, demandes, lots) ;
- un positionnement de la DSI : **centre de coûts** (elle reçoit un budget et ses dépenses ne sont pas facturées) ou **centre de services** (elle facture ses services aux utilisateurs internes).
Ici, Mme LORVANDE ne veut pas facturer les départements : la DSI reste un **centre de coûts**, mais ses dépenses sont **affectées pour information** aux départements, pour que chacun sache ce qu'il consomme.

**Le budget du SI** (0,5 pt) :
- *le constat* : les dépenses ont crû de 400 k€ en deux ans (de 1 700 à 2 100 k€), d'abord sous l'effet de l'**agence** (+ 170 k€, jours facturés au temps passé, demandes adressées directement aux développeurs), puis des **abonnements** (+ 70 k€), du **personnel** (+ 60 k€) et des **autres prestations** (+ 60 k€), le reste (ESN, licences, télécommunications) pour + 40 k€ ; s'y ajoutent des achats directs des départements passés de 90 à 150 k€, hors des dépenses du SI, soit environ 2 250 k€ de dépenses numériques réelles en 2027. L'enveloppe globale de 2,2 M€ votée pour 2028, sans détail ni suivi, ne couvre que le périmètre de la DSI, alors que la hausse a été de 200 k€ par an depuis 2025, et ignore les achats directs : elle ne permet ni de comprendre cette hausse ni de la maîtriser ;
- *la proposition* : construire chaque automne, avec les départements, un **budget du SI** qui distingue le **fonctionnement** (abonnements, ESN, licences, personnel, télécommunications) et les **projets** (évolutions de l'application d'enchères, autres projets), par nature et par projet, avec les demandes de chaque département ; les associés votent ce budget, ventilé par nature et par projet, et non plus une enveloppe globale ;
- *le suivi* : un point trimestriel des dépenses engagées et réalisées par nature et par projet, présenté au comité de direction et aux associés, avec une prévision de fin d'année.

**L'affectation aux départements par trois inducteurs** (0,5 pt), reliés aux dépenses qu'ils expliquent :
1. le **nombre d'utilisateurs nommés du logiciel de gestion des ventes** par département, pour l'abonnement à ce logiciel, facturé par utilisateur (la liste existe déjà) ;
2. le **nombre de lots publiés en ligne** par département, pour l'application d'enchères et les raccordements aux plateformes ; le mobilier, qui vend surtout en salle, en supporte peu, ce qui répond à Mme FONTMORIN ; à terme, les **jours de l'agence** rattachés à chaque département, dès que les demandes seront enregistrées ;
3. le **nombre de postes de travail** (ou de demandes d'assistance) par département, pour la redevance de TERMOLYS, à partir de l'inventaire des postes et du nom des demandeurs.
Les **coûts communs** (équipe de la DSI pour sa part transverse, PGI, messagerie, télécommunications) sont présentés à part ou affectés par une clé simple et expliquée, comme l'effectif. *Condition préalable* : toute demande adressée à l'agence passe par la DSI et indique le département demandeur, ce qui sert à la fois l'affectation et la maîtrise de la principale source de hausse. Le dispositif reste simple : peu d'inducteurs, déjà mesurables ; la photothèque pourra être affectée par le nombre d'images une fois celles-ci rattachées aux départements (question 2.1).

**Le suivi des achats directs** (0,5 pt) :
- **recenser** les outils et abonnements achetés par les départements, avec leur coût, leur échéance et leur utilisateur ;
- **faire déclarer à la DSI** tout nouvel achat numérique avant la commande, pour vérifier qu'il ne double pas un outil existant et qu'il respecte les règles de sécurité et de données ;
- **les intégrer dans un budget du SI consolidé**, présenté par département (dépenses de la DSI affectées + achats directs), afin que M. VERNOSSAC sache ce que le numérique coûte réellement à son département ;
- **repérer** les factures numériques dans le PGI et revoir chaque année les doublons d'abonnements.

**Deux indicateurs** (0,5 pt) parmi (F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des dépenses du SI affectées à un département par un inducteur | dépenses du SI affectées par un inducteur / dépenses du SI totales, achats directs compris | tableau de suivi du budget du SI (secrétariat général) ; mesures des inducteurs | trimestrielle | au moins 70 % à la fin de 2029 | financier |
| Part des achats numériques des départements déclarés à la DSI | montant des achats numériques des départements déclarés à la DSI avant la commande / montant total des achats numériques des départements repérés dans le PGI | PGI ; registre des demandes d'achat de la DSI | trimestrielle | 100 % des nouveaux achats en 2029 | gouvernance |
| Part des jours de l'agence rattachés à une demande enregistrée et à un département | jours facturés par PIXORANE rattachés à une demande enregistrée par la DSI / jours facturés par PIXORANE | relevés mensuels de l'agence ; registre des demandes de la DSI | mensuelle | 100 % dès la fin de 2028 | processus |

**Réponses tolérées**
- Demandes d'assistance et postes de travail retenus comme deux inducteurs distincts, à la place des lots publiés en ligne, si chacun est relié à une dépense.
- Coût du SI par lot adjugé, ou part des dépenses consacrées aux projets, proposé comme indicateur, s'il porte ses cinq champs.
- Méthode des coûts à base d'activités citée en principe pour fonder l'affectation, sans calcul.

**Erreurs fréquentes**
- *Refacturation proposée* — Mme LORVANDE l'exclut ; l'affectation est faite pour information.
- *Analyse d'écarts budgétaires ou coût complet calculé* — hors programme de l'UE 5 (UE 3).
- *Montants affectés calculés* — non demandés ; le raisonnement porte sur le principe et les inducteurs.
- *Inducteur sans lien avec la dépense* — affecter la redevance de l'ESN au nombre de lots publiés en ligne.
- *Indicateurs de coûts dans une logique fermée* (`JUR-A03`) — oublier les achats directs et les coûts cachés.
- *Indicateur sans cible ni source* (`ET-18`) — liste générique.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : centre de coûts, centre de services, budget du SI, coûts directs, indirects et cachés, inducteurs | définitions et méthode | F09 § 2 | notion de cours |
| Indicateurs à cinq champs (formule, source, fréquence, cible, axe) | construction | F09 § 4 ; F08 § 3 | notion de cours |
