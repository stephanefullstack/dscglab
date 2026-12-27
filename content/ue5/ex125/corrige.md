# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 125 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire : données de référence et métadonnées ; § 7, interopérabilité ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie et archivage ; § 8.5, Data Act ; § 8.6, monétisation et valeur des données ; § 10, pièges), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 3, tableau de bord et indicateurs ; § 5, biais ; § 6, outils décisionnels), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI ; § 4, indicateurs à cinq champs), F15 RGPD opérationnel (§ 2, registre des traitements), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, indicateurs, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données de configuration des produits | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes | 4 |
| 2.2 L'outil décisionnel et le tableau de bord du réseau d'artisans | `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.3 L'offre de CALORDIS | `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 2,5 |
| 2.4 La répartition des coûts du SI | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 2,5 |
| **Dossier 2 – Organiser, analyser et valoriser les données et répartir les coûts du SI** |  | **13** |

Répartition indicative : connaissances (dimensions de la qualité des données, données de référence et référentiel, interopérabilité technique et organisationnelle, informatique décisionnelle comme démarche, limites des outils, tableau de bord et indicateurs à cinq champs, principes du RGPD, Data Act, monétisation, cycle de vie et conservation, centres de coûts, refacturation interne, inducteurs, ratio des dépenses du SI au chiffre d'affaires) environ 3,5 points (la moitié des items 2.1-2, 2.1-4, 2.2-1, 2.2-3, 2.3-1, 2.4-1 et de l'item 2.2-5, et le quart des items 2.1-1, 2.2-2 et 2.4-3) ; analyse des annexes et recommandations environ 9,5 points, soit 73 %. Durée conseillée : 13 points × 4,5 minutes = 58 minutes.

---

### 2.1 – Les données de configuration des produits (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », diagnostic des données de configuration des produits rattaché aux dimensions de la qualité, organisation en référentiel de données de référence avec identifiant commun, application maîtresse, responsables et circulation vers les applications, interopérabilité technique et organisationnelle avec des logiciels tiers. Limites : aucun modèle de données (ni modèle conceptuel, ni modèle relationnel), aucune requête, aucun détail technique des échanges, aucun produit du marché ; ni cartographie du système d'information, ni convergence des applications des deux sociétés, ni audit de la chaîne de commande.

**Annexes mobilisées** : annexe 2.1 (une même commande décrite dans le configurateur-chiffreur, le progiciel de SOLMÉRAN, le logiciel de pilotage des ateliers et le progiciel de PELTRIER ; options en texte libre, quatre sur dix ; règles codées dans le configurateur-chiffreur et recopiées à la main dans les fiches de contrôle des ateliers ; 38 et 24 coloris codés différemment, largeur hors tout et largeur du coffre ; articles créés par chaque service ; 500 artisans et les négoces avec leur propre logiciel de devis, catalogue en fichier de tableur deux fois par an ; 100 000 commandes, 3 % avec une erreur, quatre causes, 1,2 M€ de refabrications) ; annexe 2.5 (données de référence, qualité des données, ISO/IEC 25012, DAMA-DMBOK, interopérabilité) ; annexe 1.1 (applications des deux sociétés, plan « SOLMÉRAN 2031 » : réduire les délais et les erreurs de commande).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois défauts de structuration relevés dans l'annexe 2.1, chacun appuyé sur un fait de l'annexe et rattaché à une dimension de la qualité (0,5 par défaut) | 1,5 |
| 2 | Données de référence définies ; référentiel unique des produits, des options et des règles de configuration ; identifiant commun aux deux sociétés avec correspondance des anciens codes ; application maîtresse ; propriétaires et gestionnaire des données | 1 |
| 3 | Circulation des données depuis le référentiel vers le configurateur-chiffreur, les deux progiciels et le logiciel de pilotage des ateliers, sans ressaisie, avec des versions datées des règles | 0,5 |
| 4 | Deux conditions d'interopérabilité avec les logiciels de devis des artisans et des négoces, l'une technique, l'autre organisationnelle, appliquées au cas (0,5 chacune) | 1 |

**Réponse attendue**

**Trois défauts de structuration** (1,5 pt) parmi (F07 § 8.3 ; annexe 2.5). La **qualité des données** est leur aptitude à servir l'usage qu'on en fait ; elle se mesure selon des dimensions (exactitude, complétude, unicité, cohérence, actualité, accessibilité : ISO/IEC 25012, en principe).

| Défaut relevé dans l'annexe 2.1 | Dimension de la qualité atteinte | Conséquence |
|---|---|---|
| **Options saisies en texte libre** (coloris, poignées, vitrages spéciaux, environ quatre options sur dix), traduites ensuite en codes par le service clients ; « gris foncé mat » peut désigner deux coloris | **exactitude** (la valeur enregistrée ne correspond pas sûrement au produit voulu) ; à défaut, cohérence | première cause des erreurs : 35 % des 3 000 commandes erronées |
| **Règles de configuration codées dans le configurateur-chiffreur et recopiées à la main** dans les fiches de contrôle des ateliers, deux à trois semaines de retard à chaque saison ; dimension maximale non reportée en septembre 2028 | **actualité** (la règle utilisée n'est plus la règle en vigueur) et **cohérence** (deux versions de la même règle) | 25 % des erreurs |
| **Deux codifications sans correspondance** entre SOLMÉRAN et PELTRIER (38 coloris codés sur trois caractères, 24 coloris nommés ; fenêtre décrite par sa largeur hors tout, volet par la largeur de son coffre) | **cohérence** entre applications, et cohérence sémantique : un même mot ne désigne pas la même chose | 25 % des erreurs : volets qui ne correspondent pas aux fenêtres |
| **Articles créés par chaque service, sans responsable** : un même produit porte deux ou trois codes | **unicité** | double saisie, risque de commander un article périmé ou un doublon |
| **Catalogue envoyé en fichier de tableur deux fois par an**, sans les règles de configuration ; références supprimées entre deux envois | **actualité** et **accessibilité** (les règles ne sont pas disponibles pour ceux qui établissent les devis) | 15 % des erreurs ; commandes ressaisies |

Le constat commun est celui de Mme MARQUEVAL : « personne ne corrige à la source » ; chaque application tient sa propre description du produit, et la qualité dépend de ressaisies manuelles.

**L'organisation proposée** (1 pt) (F07 § 1 et 8.1 ; annexe 2.5) :
- **définition** : les **données de référence** sont des données partagées et stables (ici, les produits, les options, les coloris, les dimensions admises et les règles de configuration) dont dépendent de nombreuses transactions ; elles sont gérées dans un **référentiel unique**, avec un propriétaire, puis diffusées aux applications qui les utilisent ; c'est l'objet de la gestion des données de référence (*Master Data Management*), l'un des domaines du DAMA-DMBOK ;
- **un référentiel des produits, des options et des règles de configuration** : chaque modèle, chaque option et chaque coloris y existe une seule fois, avec sa définition, ses valeurs admises (listes fermées : plus de texte libre) et ses dates d'effet ; les **règles de configuration** (dimensions maximales, compatibilités entre ouvrants, vitrages, coloris et volets) y sont enregistrées comme des données, et non plus dans le programme du configurateur-chiffreur ; la correspondance fenêtre-volet (largeur hors tout de la fenêtre, largeur du coffre du volet) y devient une règle explicite ;
- **un identifiant commun aux deux sociétés** : un identifiant unique de produit, d'option et de coloris pour le groupe, avec une **table de correspondance** des anciens codes de SOLMÉRAN et de PELTRIER, tenue tant que les deux progiciels coexistent ; les doublons d'articles sont rapprochés puis supprimés ;
- **l'application maîtresse** : le référentiel est la seule application où l'on crée et modifie un produit, une option ou une règle ; les autres applications le consultent ou en reçoivent une copie, sans pouvoir le modifier ;
- **les responsables** : un **propriétaire** des données des produits et des règles, côté métier (par exemple la direction industrielle, qui définit ce que les usines savent fabriquer, avec la direction commerciale pour l'offre et le catalogue) ; un **gestionnaire** (intendant) des données, par exemple à l'administration des ventes, qui contrôle la qualité, crée les articles selon une procédure et suit les erreurs ; la DSI administre l'outil.

**La circulation des données** (0,5 pt) :
- à chaque création ou modification validée, le référentiel **diffuse automatiquement** les données au configurateur-chiffreur, au progiciel de SOLMÉRAN, au progiciel de PELTRIER (par la table de correspondance) et au logiciel de pilotage des ateliers, dont les fiches de contrôle sont produites à partir des mêmes règles : plus de recopie à la main ;
- les règles sont **versionnées et datées** : une nouvelle règle de saison s'applique le même jour dans toutes les applications ;
- la commande saisie dans le configurateur-chiffreur part avec les **identifiants** du référentiel (et non des libellés), y compris pour le volet commandé avec la fenêtre : le service clients ne traduit plus de texte libre.

**Deux conditions d'interopérabilité** (1 pt) (F07 § 7 ; annexe 2.5). L'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle est technique et organisationnelle :
1. **Condition technique** : publier le catalogue **et** les règles de configuration dans un **format ouvert, structuré et lisible par machine**, à partir du référentiel, et mettre à disposition une **interface de programmation** (API) que les logiciels de devis des artisans et des négoces interrogent pour obtenir les données à jour ; recevoir en retour des commandes structurées, avec les identifiants du référentiel, plutôt que des courriels ressaisis. Cela supprime le décalage des envois semestriels (15 % des erreurs) et la ressaisie.
2. **Condition organisationnelle** : convenir avec les éditeurs des logiciels de devis et avec les négoces de **règles communes** : une codification partagée, le calendrier des mises à jour et la date d'effet des changements de saison, un préavis avant toute suppression de référence, un interlocuteur désigné de part et d'autre, le traitement des anomalies ; accompagner les 500 artisans concernés (information, assistance au raccordement).

**Réponses tolérées**
- Défaut non listé dans le tableau, s'il est tiré de l'annexe 2.1 et rattaché à une dimension de la qualité.
- Dimension nommée autrement (fraîcheur pour actualité, conformité pour exactitude), si elle est expliquée.
- Configurateur-chiffreur désigné comme application maîtresse des règles de configuration, si les autres applications en reçoivent les règles sans recopie et si un propriétaire métier est désigné.
- Niveaux d'interopérabilité (technique, syntaxique, sémantique, organisationnelle) présentés en plus des deux conditions.
- Portail de commande en ligne proposé aux négoces à la place de l'interface de programmation, s'il est relié au référentiel.

**Erreurs fréquentes**
- *Interopérabilité réduite à sa dimension technique* (`ET-36`) — oublier les règles communes avec les éditeurs et les négoces.
- *Gestion des données de référence désignée par son sigle seul* (`ET-13`) — le sigle désigne aussi la gestion des terminaux mobiles.
- *Modèle de données ou schéma d'échange construit* (`JUR-T07`) — non demandé.
- *Solution réduite à l'achat d'un outil* — le référentiel suppose des responsables et des règles.
- *Défauts non rattachés à une dimension de la qualité ou sans lien avec les causes des erreurs* (`JUR-T01`) — morceau de cours.
- *Hors sujet vers la cartographie du SI, la convergence des applications ou l'audit de la chaîne de commande* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012, modèle de qualité des données | dimensions de la qualité, en principe | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | domaines des données de référence, de la qualité, de l'intégration et de l'interopérabilité | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |
| Données de référence, référentiel, interopérabilité, propriétaire et gestionnaire des données | définitions et organisation | F07 § 1, 7 et 8.1 | notion de cours |

---

### 2.2 – L'outil décisionnel et le tableau de bord du réseau d'artisans (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », rôle et limites des outils décisionnels, informatique décisionnelle comme démarche organisationnelle (besoins, gouvernance des données, compétences et culture de la donnée), structure d'un tableau de bord conçue sur papier (pages, indicateurs, filtres). Limites : aucun calcul statistique, aucune requête, aucune manipulation d'outil, aucun produit du marché ; ni comparaison d'outils, ni tableau de bord du SI.

**Annexes mobilisées** : annexe 2.2 (PANORELLE souscrit par la DSI en mars 2027 sans les directions, 60 licences ; quarante tableaux d'un stagiaire, à partir du seul progiciel de SOLMÉRAN rechargé chaque dimanche, sans documentation ; aucune définition d'indicateur, 112 M€ contre 124 M€ ; trois utilisateurs réguliers, commerciaux non formés ; liste des tableaux : 14 tableaux de ventes ouverts 25 fois au 4e trimestre, aucun sur PELTRIER ; demande de Mme FLAVIGNOT : 35 % de devis transformés, sept semaines de délai pour cinq promises, vingt départs et vingt-cinq arrivées ; sources des données) ; annexe 2.1 (3 % de commandes erronées) ; annexe 2.5 (informatique décisionnelle, RGPD) ; annexe 1.1 (1 600 artisans, 240 adhérents, objectifs de « SOLMÉRAN 2031 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | a) Informatique décisionnelle définie comme une démarche (collecte, nettoyage, intégration, stockage, restitution, décision) qui suppose besoins, gouvernance et compétences, et non comme un outil ; application : PANORELLE acheté comme un outil | 0,5 |
| 2 | a) Trois conditions manquantes, chacune appuyée sur un fait de l'annexe 2.2 (0,5 par condition) | 1,5 |
| 3 | a) Deux limites des outils décisionnels, appliquées au cas | 0,5 |
| 4 | b) Deux pages du tableau de bord (contenu, destinataires) et filtres, appliqués à la demande de Mme FLAVIGNOT | 0,5 |
| 5 | b) Trois indicateurs complets (formule, source, fréquence, cible, axe), reliés aux attentes de la directrice commerciale et aux objectifs de « SOLMÉRAN 2031 » | 1 |

**Réponse attendue**

**a) Pourquoi PANORELLE n'est presque pas utilisé**

**La démarche décisionnelle** (0,5 pt) (F08 § 1) : l'**informatique décisionnelle** est une démarche qui collecte les données des applications de gestion, les nettoie, les rapproche et les intègre, les stocke de façon historisée, puis les restitue sous forme de tableaux de bord et d'analyses, pour éclairer des décisions précises ; elle suppose des besoins exprimés par les métiers, des données gouvernées (définitions, propriétaires, qualité) et des utilisateurs formés. Un outil décisionnel n'en est que la couche de restitution. À SOLMÉRAN, PANORELLE a été acheté comme un outil, sans démarche : d'où trois utilisateurs réguliers pour 60 licences.

**Trois conditions qui ont manqué** (1,5 pt) parmi :
1. **Des besoins exprimés par les métiers et un commanditaire** : l'outil a été choisi par la DSI sur une démonstration, sans les directions commerciale, industrielle et financière ; les quarante tableaux ont été construits par un stagiaire à partir des données disponibles, et non à partir des décisions à prendre ; aucun ne répond à la question de la directrice commerciale (le réseau d'artisans), aucun ne couvre PELTRIER ; les quatorze tableaux de ventes n'ont été ouverts que 25 fois au dernier trimestre. Un catalogue de tableaux n'est pas un tableau de bord.
2. **Des données gouvernées et intégrées** : aucune définition écrite des indicateurs (chiffre d'affaires des factures dans PANORELLE, des commandes dans les tableurs), aucune documentation des calculs, aucun propriétaire ; une seule source, le progiciel de SOLMÉRAN, rechargée chaque dimanche, sans le configurateur-chiffreur, l'outil de gestion de la relation client ni les applications de PELTRIER. Résultat : 112 M€ contre 124 M€ pour le même chiffre d'affaires des adhérents ; le comité de direction débat du bon chiffre au lieu de décider, et la défiance s'installe.
3. **Des compétences, un accompagnement et une culture de la donnée** : les douze commerciaux n'ont jamais été formés et gardent leurs tableurs envoyés par courriel ; personne n'est chargé de faire évoluer les tableaux depuis le départ du stagiaire ; les demandes de modification restent sans réponse ; aucune habitude de décider à partir de chiffres partagés.
4. *Accepté en remplacement* : **une organisation de la chaîne de données** (intégration des sources, fréquence de rafraîchissement adaptée au rythme des décisions, contrôle de la qualité), si elle n'est pas confondue avec la deuxième condition.

**Deux limites des outils décisionnels** (0,5 pt) parmi (F08 § 5 et 6) :
- **ils ne valent que ce que valent les données** : un outil restitue fidèlement des données fausses, incomplètes ou mal définies ; ici, il affiche un chiffre d'affaires des adhérents sans les volets de PELTRIER ;
- **ils montrent sans expliquer** : un tableau de bord décrit ce qui s'est passé ; il ne dit pas pourquoi (une corrélation n'est pas une causalité) et ne remplace pas l'analyse des commerciaux ni la décision ;
- **la multiplication des tableaux et des versions** : sans règles, chacun crée ses tableaux et ses définitions, ce qui reproduit dans l'outil la dispersion des tableurs ;
- **un coût sans usage** : licences payées pour des utilisateurs qui ne s'en servent pas (60 licences, trois utilisateurs), dépendance à l'éditeur et compétences rares pour faire évoluer l'outil.

**b) Le tableau de bord du réseau d'artisans**

**Les deux pages et les filtres** (0,5 pt) (F08 § 3) :

| Page | Contenu | Destinataires |
|---|---|---|
| **1. Le réseau** (synthèse) | pour l'ensemble des artisans et pour les adhérents de « Partenaires SOLMÉRAN » : chiffre d'affaires réalisé avec les deux sociétés et son évolution, taux de transformation des devis, taux de commandes avec erreur et ses causes, délai de livraison comparé aux cinq semaines promises, délai de traitement du service après-vente, entrées et sorties d'adhérents ; alertes sur les écarts à la cible et commentaire de la directrice | directrice commerciale, responsable du réseau, directoire (point mensuel) |
| **2. La fiche de l'artisan** | pour un artisan : devis, commandes et chiffre d'affaires par société et par famille de produits, erreurs de commande et leurs causes, délais de ses livraisons, demandes de service après-vente en cours, situation au regard du réseau (adhérent ou non, ancienneté, formations suivies), dernières visites | commerciaux, avant chaque visite ; responsable du réseau |

**Filtres** : période (mois, saison de printemps ou d'automne, année) ; société (SOLMÉRAN, PELTRIER, groupe) ; statut de l'artisan (adhérent ou non) ; secteur du commercial ; famille de produits ; artisan. Chaque commercial n'accède qu'aux artisans de son secteur : les données des artisans (identité, chiffre d'affaires réalisé avec le groupe) sont des données personnelles protégées (annexe 2.5). *Préalables* : une définition écrite de chaque indicateur, validée par la directrice commerciale ; un identifiant unique de l'artisan pour rapprocher les données des deux sociétés ; l'intégration des sources listées dans l'annexe 2.2 D, y compris le service après-vente de SOLMÉRAN, aujourd'hui dans une messagerie ; la fin des tableurs des commerciaux, qui lisent tous les mêmes chiffres.

**Trois indicateurs complets** (1 pt) parmi (F08 § 3 ; F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de transformation des devis en commandes | commandes issues d'un devis du configurateur-chiffreur / devis établis sur la période | configurateur-chiffreur | mensuelle | 40 % à la fin de 2030 (35 % en 2028) | client |
| Taux de commandes avec erreur | commandes ayant donné lieu à une refabrication / commandes livrées sur la période | tableur de l'administration des ventes, puis progiciels | mensuelle | 1 % au plus à la fin de 2030 (3 % en 2028) | processus |
| Délai moyen de livraison | somme des durées entre la date de commande et la date de livraison / nombre de commandes livrées | progiciels de SOLMÉRAN et de PELTRIER | mensuelle, hebdomadaire pendant les pics | cinq semaines au plus, y compris au printemps (sept semaines en 2028) | client |
| Délai moyen de traitement des demandes de service après-vente | somme des durées entre l'ouverture et la clôture des demandes / nombre de demandes clôturées | outil de service après-vente de PELTRIER, étendu aux produits de SOLMÉRAN | mensuelle | dix jours ouvrés au plus, à confirmer après une première mesure | client |
| Solde des adhésions au réseau | nombre d'adhérents entrés − nombre d'adhérents sortis sur l'année | outil de gestion de la relation client | trimestrielle | au moins + 10 par an (+ 5 en 2028) | apprentissage |

Chaque indicateur répond à une attente de Mme FLAVIGNOT et à un objectif de « SOLMÉRAN 2031 » : renforcer le réseau (transformation des devis, adhésions), réduire les délais et les erreurs de commande.

**Réponses tolérées**
- Troisième page (par exemple les produits ou les secteurs commerciaux) proposée en plus des deux pages demandées, si elle reste lisible.
- Part du chiffre d'affaires réalisée avec les adhérents, ou nombre de visites par artisan, proposé comme indicateur, s'il porte ses cinq champs.
- Indicateurs classés selon un axe ESG (social pour les formations suivies par les artisans), si l'axe est justifié.
- Cibles différentes de celles proposées, si elles sont chiffrées, datées et reliées aux constats.

**Erreurs fréquentes**
- *Informatique décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`) — proposer « un meilleur outil » ou « plus de tableaux ».
- *Conditions générales sans lien avec l'annexe* (`JUR-T01`) — ne pas citer les 112 et 124 M€, les trois utilisateurs ou l'achat par la DSI seule.
- *Indicateurs sans cible ni source, ou liste générique* (`ET-18`) — un tableau de bord est un petit nombre d'indicateurs choisis.
- *Corrélation présentée comme une causalité* (`ET-26`) — lire une baisse de transformation comme l'effet des plateformes sans analyse.
- *Comparaison d'outils, requête ou calcul statistique* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Informatique décisionnelle, chaîne de traitement, limites des outils | démarche et limites | F08 § 1, 5 et 6 ; annexe 2.5 | notion de cours |
| Tableau de bord et indicateurs à cinq champs | structure et construction | F08 § 3 ; F09 § 4 | notion de cours |

---

### 2.3 – L'offre de CALORDIS (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », exigences de conservation et de valorisation (principes du RGPD, Data Act, conservation des commandes et des dossiers de garantie, registre des traitements), monétisation analysée de façon critique (risques, conditions, valeur), recommandation. Limites : RGPD et Data Act en principe d'après l'annexe 2.5, sans analyse juridique, sans base légale à qualifier, sans qualification des parties, sans formalité ni sanction ; sécurité des données des volets non traitée ; aucune valorisation financière des données ; ni analyse prospective des technologies, ni cycle de vie détaillé.

**Annexes mobilisées** : annexe 2.3 (offre de CALORDIS : 150 k€ par an pendant trois ans pour les projets des particuliers depuis 2015 et les données d'usage des volets avec l'adresse, travaux confiés aux artisans de sa liste ; 210 000 projets, 35 000 en 2028, finalité annoncée au particulier ; 40 000 volets dans 15 000 logements, données conservées depuis 2025 sans durée ; garanties de dix et cinq ans, dossiers de garantie dispersés ; rien n'a été trié depuis 2015 ; deux demandes d'utilisateurs ; positions) ; annexe 2.5 (RGPD, Data Act, monétisation, cycle de vie) ; annexe 1.1 (chiffre d'affaires de 260 M€, réseau d'artisans, plan « SOLMÉRAN 2031 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Exigences présentées et appliquées : principes du RGPD (finalité annoncée, réutilisation incompatible, minimisation, conservation limitée, registre) ; Data Act (accès des utilisateurs aux données des volets et transmission à un tiers, conception des produits mis sur le marché après le 12/09/2026) ; conservation des commandes et des dossiers de garantie pendant la garantie, puis archivage ou suppression ; pas de cession de propriété des données personnelles | 1 |
| 2 | Offre appréciée selon les trois critères : risques (données personnelles et habitudes de présence, confiance, réseau d'artisans concurrencé, qualité des données), conditions (anonymisation et agrégation, usage limité, transparence, décision du directoire), valeur (150 k€ par an, moins de 0,1 % du chiffre d'affaires, contre la valeur d'usage des projets pour le réseau) | 1 |
| 3 | Recommandation argumentée : refus de la vente des données individuelles, valorisation interne, tri et durées de conservation ; réponse aux deux utilisateurs des volets | 0,5 |

**Réponse attendue**

**Les exigences** (1 pt) (F07 § 8.4 à 8.6 ; F15 § 2 ; annexe 2.5) :
- **RGPD (principes)** : les projets (nom, adresse, logement, photos des fenêtres) et les données d'usage des volets rattachées à une adresse sont des **données personnelles**. Les projets ont été collectés pour être « transmis à un artisan de son secteur pour l'établissement d'un devis » : les vendre à une plateforme qui proposera ses propres travaux est une **finalité nouvelle, incompatible** avec celle annoncée. Les heures d'ouverture et le mode « absence » révèlent les **habitudes de vie et les absences** des occupants. La **minimisation** et la **conservation limitée** sont méconnues : 210 000 projets conservés depuis 2015 sans durée, données des volets conservées depuis 2025 sans durée. Le **registre des traitements** doit décrire chaque traitement, sa finalité et sa durée de conservation.
- **Monétisation** : on ne cède pas un droit de propriété sur des données personnelles, et environ un tiers des personnes refusent de vendre leurs données (annexe 2.5) : la « vente » des projets et des usages n'est pas une simple cession d'actif.
- **Data Act (en principe)** : depuis le 12 septembre 2025, l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la **transmission à un tiers de son choix** : les deux demandes reçues appellent une réponse ; les volets mis sur le marché après le 12 septembre 2026 doivent être conçus pour que ces données soient accessibles **par défaut** : l'application doit évoluer. Ce texte organise un partage décidé par l'utilisateur ; il ne donne pas au fabricant le droit de vendre ces données à sa place.
- **Conservation des commandes et des dossiers de garantie** : une commande et son dossier de garantie doivent pouvoir être retrouvés pendant **toute la durée de la garantie** (dix ans pour les menuiseries, cinq ans pour les volets et les portes de garage), en un dossier unique par commande, puis archivés ou supprimés ; aujourd'hui, le dossier d'une fenêtre posée en 2020 n'est pas toujours retrouvé.

**L'appréciation de l'offre** (1 pt) selon les trois critères (F07 § 8.6) :
- **Les risques** : transmission de données personnelles pour une finalité incompatible, y compris des habitudes de présence qui intéressent aussi des personnes mal intentionnées ; perte de confiance des particuliers et atteinte à l'image du groupe ; surtout, **menace pour le réseau** : CALORDIS confie les chantiers aux poseurs de sa liste, et recevrait les projets des clients des artisans du groupe, à l'inverse de l'objectif « renforcer le réseau d'artisans face aux plateformes » (Mme FLAVIGNOT) ; données de qualité incertaine (projets anciens, aboutis ou non, jamais triés) ; engagement de trois ans qui fige la décision.
- **Les conditions** à poser si une valorisation était envisagée : uniquement des **statistiques agrégées et anonymisées** (par type et année de construction des logements, par exemple), sans nom, sans adresse ni aucune donnée de présence ; usage limité par contrat, interdiction de rapprocher les données d'autres sources, sans exclusivité ; information des particuliers ; mise à jour du registre ; décision du directoire, et non de la filiale seule.
- **La valeur** : 150 k€ par an représentent **moins de 0,1 %** du chiffre d'affaires de 260 M€, et huit fois moins que le coût des refabrications de 2028 (1,2 M€, annexe 2.1) ; ce n'est pas une recette « sans rien faire » (M. DAUMERIN) : il faudrait trier, extraire et contrôler les données. La **valeur d'usage** des projets est bien supérieure pour le groupe et pour le réseau : 35 000 projets par an sont autant de demandes de clients à transmettre aux artisans, notamment aux adhérents, avec un suivi ; les données des volets peuvent servir le service après-vente et la conception des produits, dans le respect de leur finalité.

**La recommandation** (0,5 pt) :
- **refuser la vente des projets et des données d'usage individuelles** ; tout au plus, étudier la fourniture de statistiques agrégées et anonymisées, sans exclusivité, si CALORDIS s'engage à adresser aux artisans du réseau les projets portant sur les menuiseries du groupe ;
- **valoriser en interne** : transmettre chaque projet de particulier à un artisan du réseau, avec un suivi de son aboutissement ;
- **trier et fixer des durées** : supprimer les projets anciens non aboutis au terme d'une durée courte fixée par le groupe, limiter la conservation des données d'usage des volets à ce que le service exige, constituer un dossier de garantie unique par commande, conservé jusqu'au terme de la garantie, puis archivé ou supprimé ; inscrire ces durées dans le registre ;
- **répondre aux deux utilisateurs** : leur fournir les données de leurs volets dans un format structuré et lisible par machine, ou les transmettre au service de leur choix, et ajouter cette fonction à l'application.

**Réponses tolérées**
- Refus total, y compris des statistiques agrégées, s'il est argumenté par la protection du réseau d'artisans et la confiance des particuliers.
- Report de la décision jusqu'au tri des données et à la mise à jour du registre, s'il est assorti d'une valorisation interne.
- Recours à une personne compétente en protection des données pour instruire la décision, présenté comme un choix d'organisation.
- Durée légale de conservation des pièces justificatives (commandes, factures) citée en principe en plus de la durée de la garantie, sans analyse juridique.

**Erreurs fréquentes**
- *Monétisation présentée sans regard critique* — accepter 150 k€ comme une recette sans effort.
- *« Les données appartiennent au groupe »* — faux pour les données personnelles des particuliers et des utilisateurs des volets (F07 § 10).
- *Analyse juridique* — base légale, qualification des parties, droits des personnes, sanctions : non demandés et relevant de l'UE 1.
- *Data Act confondu avec le RGPD ou présenté comme un droit du fabricant à vendre les données* — il organise l'accès de l'utilisateur et la transmission au tiers qu'il choisit.
- *Durées de conservation affirmées sans fondement* — la durée de la garantie suffit au raisonnement.
- *Hors sujet vers la sécurité des données des volets* — exclue par l'énoncé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : finalités, compatibilité des réutilisations, minimisation, conservation limitée, registre, en principe | `rgpd` ; F15 § 2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès des utilisateurs aux données des produits connectés et transmission à un tiers ; conception des produits mis sur le marché après le 12/09/2026, en principe | `data_act` ; F07 § 8.5 ; annexe 2.5 | en vigueur |
| Autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? » (17/11/2025) | pas de cession de propriété ; refus d'environ un tiers des personnes de vendre leurs données | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.5 | publié |
| Monétisation directe et indirecte ; cycle de vie et conservation | définitions et approche critique | F07 § 8.4 et 8.6 | notion de cours |

---

### 2.4 – La répartition des coûts du SI (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », centres de coûts du SI, refacturation interne (principe), inducteurs, ratio des dépenses du SI au chiffre d'affaires interprété. Limites : multiplications simples sur des sommes rondes ; aucune règle comptable, aucune fiscalité, aucune analyse d'écarts, aucun coût complet au sens du contrôle de gestion ; ni coût total de possession, ni tableau de bord du SI, ni instance de gouvernance.

**Annexes mobilisées** : annexe 2.4 (dépenses de 2028 par nature : 5 200 k€, dont 5 100 k€ payés par SOLMÉRAN et 100 k€ d'achats propres payés par PELTRIER (hébergement de l'application des volets, module de service après-vente) ; services rendus à PELTRIER sans facturation ; trois centres de coûts de 2 000, 1 800 et 1 300 k€, inducteurs et volumes ; convention de répartition au prorata, refacturation trimestrielle sur les montants prévus ; ratios de 2 % et 1 %, repère de 1,5 % à 2,5 % ; positions) ; annexe 2.2 (60 licences de PANORELLE pour trois utilisateurs réguliers) ; annexe 2.5 (contrôle de gestion du SI) ; annexe 1.1 (chiffres d'affaires de 205 et 55 M€).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Centre de coûts du SI et refacturation interne présentés (regroupement des dépenses, inducteurs, imputation aux entités consommatrices, montants prévus) et appliqués : SOLMÉRAN supporte seule 5 100 k€ | 0,5 |
| 2 | Répartition des trois centres par multiplications simples : 1 600 / 400, 1 350 / 450, 1 040 / 260 k€ ; totaux 3 990 et 1 110 k€ (1 210 k€ avec les achats propres de PELTRIER) | 1 |
| 3 | Ratios interprétés : groupe à 2 % dans le repère ; PELTRIER à 1 % avant le rachat, environ 2 % une fois les services refacturés ; un ratio mesure un effort, pas une performance | 0,5 |
| 4 | Deux effets attendus de la refacturation, appliqués au cas (responsabilisation, coût réel visible, dialogue sur les services, maîtrise de la demande), avec une condition ou un risque | 0,5 |

**Réponse attendue**

**Les centres de coûts et la refacturation interne** (0,5 pt) (F09 § 2 ; annexe 2.5) : un **centre de coûts du SI** regroupe des dépenses homogènes, liées à un même service (ici, l'infrastructure et les postes de travail, les applications de gestion, les portails et configurateurs), pour en connaître le coût. La **refacturation interne** impute ce coût aux entités qui consomment le service, au moyen d'un **inducteur**, grandeur mesurable qui explique la consommation (postes, utilisateurs, commandes) ; la DSI devient alors un centre de services. Elle se fait de préférence sur des **montants prévus** en début d'année, pour que l'entité facturée ne supporte pas les dérives de la DSI. À SOLMÉRAN, la DSI rend des services aux deux sociétés, mais SOLMÉRAN paie 5 100 k€ des 5 200 k€ ; PELTRIER ne paie que ses achats propres (hébergement de l'application des volets, module de service après-vente : 100 k€).

**La répartition** (1 pt) : au prorata des volumes de l'inducteur (annexe 2.4 C) :

| Centre de coûts | Dépenses (k€) | Coût par unité d'inducteur | SOLMÉRAN (k€) | PELTRIER (k€) |
|---|---|---|---|---|
| Infrastructure et postes de travail | 2 000 | 2 000 k€ / 1 000 postes = 2 k€ par poste | 800 × 2 = **1 600** | 200 × 2 = **400** |
| Applications de gestion | 1 800 | 1 800 k€ / 600 utilisateurs = 3 k€ par utilisateur | 450 × 3 = **1 350** | 150 × 3 = **450** |
| Portails et configurateurs | 1 300 | 1 300 k€ / 100 000 commandes = 13 € par commande | 80 000 × 13 € = **1 040** | 20 000 × 13 € = **260** |
| **Total** | **5 100** | | **3 990** | **1 110** |

PELTRIER se verrait refacturer 1 110 k€, soit environ un cinquième des dépenses réparties, proche de sa part du chiffre d'affaires du groupe (55 M€ sur 260 M€) ; avec ses achats propres (hébergement de l'application des volets, module de service après-vente : 100 k€), qu'elle paie déjà, ses dépenses du SI atteindraient 1 210 k€.

**Les ratios** (0,5 pt) :
- **le groupe** : 2 % du chiffre d'affaires, au milieu du repère de la profession (1,5 % à 2,5 %) : ni sous-investissement ni dérive apparente ;
- **PELTRIER** : 1 % avant le rachat, sous le repère : ce niveau traduisait un système d'information réduit, et non une meilleure efficacité ; une fois les services de la DSI refacturés, PELTRIER se situerait **autour de 2 %** (1,1 M€ pour 55 M€, un peu plus avec ses achats propres), comme SOLMÉRAN (environ 4 M€ pour 205 M€). La comparaison de M. DAUMERIN porte sur deux périmètres différents : avant le rachat, sa société ne payait pas les services que la DSI du groupe lui rend aujourd'hui ;
- **la portée du ratio** : il mesure un **effort**, pas une performance ; il se complète par la structure des dépenses (fonctionnement et projets), la qualité de service rendue et la valeur créée.

**Deux effets attendus de la refacturation** (0,5 pt) parmi :
- **la transparence du coût réel** : chaque société connaît ce que le SI lui coûte ; le résultat de PELTRIER intègre enfin le coût de son informatique ;
- **la responsabilisation et la maîtrise de la demande** : une direction qui paie un service en mesure le besoin (postes inutiles, licences inutilisées : 60 licences de PANORELLE pour trois utilisateurs réguliers) ;
- **un dialogue sur les services** : la DSI justifie ses coûts et ses niveaux de service auprès des deux sociétés ; ses dépenses cessent d'être vues comme « une charge de SOLMÉRAN » (M. VANDRESSE) ;
- *condition ou risque à signaler* : des inducteurs simples et compris, des montants prévus et connus à l'avance ; sinon contestation (« nous n'avons rien demandé »), coût administratif, ou tentation d'acheter des outils hors de la DSI pour échapper à la refacturation.

**Réponses tolérées**
- Répartition présentée en pourcentages (80 % / 20 %, 75 % / 25 %, 80 % / 20 %) puis appliquée aux montants, si les résultats sont justes.
- Traitement des achats propres de PELTRIER (hébergement de l'application des volets, module de service après-vente) discuté ou maintenu hors répartition, si le choix est expliqué.
- Effet sur l'image de la DSI ou sur la préparation du budget présenté comme l'un des deux effets, s'il est relié au cas.

**Erreurs fréquentes**
- *Calcul faux par confusion des volumes* — appliquer le nombre d'utilisateurs aux postes de travail.
- *Ratio lu comme une performance* — « PELTRIER était plus efficace à 1 % ».
- *Analyse d'écarts budgétaires ou coût complet calculé* — hors programme de l'UE 5 (UE 3).
- *Règles comptables ou fiscales de la facturation entre sociétés d'un groupe* — non demandées.
- *Indicateurs de coûts dans une logique fermée* (`JUR-A03`) — limiter la discussion au montant refacturé.
- *Hors sujet vers une instance de gouvernance du SI* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : centre de coûts, centre de services, refacturation interne, inducteurs, ratio des dépenses du SI au chiffre d'affaires | définitions, méthode et lecture | F09 § 2 ; annexe 2.5 | notion de cours |
