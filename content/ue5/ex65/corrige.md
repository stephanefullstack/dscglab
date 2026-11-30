# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 65 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Fiches mobilisées : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 1 et 6.2, entrepôt et lac de données ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie et archivage ; § 8.6, valeur des données et monétisation), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, indicateurs ; § 5, représentations et biais), F13 intelligence artificielle (AI Act, IA générative), F15 RGPD opérationnel, glossaire (vérifiés les 25 et 26/10/2026).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des contenus et de leur publication | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 L'entrepôt de données de l'audience, des abonnements et des contenus | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) ; `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 2 |
| 2.3 Ce qui déclenche les abonnements | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 5 |
| 2.4 Les archives et la gouvernance des contenus et des données | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques ; `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression | 3,5 |
| **Dossier 2 – Organiser et exploiter les données des contenus, des lecteurs et des archives** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, entrepôt et lac de données, dimensions de la qualité, chaîne de traitement, analyses descriptive et exploratoire, choix d'une représentation, patrimoine immatériel et valeur des données, gouvernance des données) environ 3 points (la moitié des items 2.1-1, 2.1-5, 2.2 a-1, 2.2 a-2, 2.2 b-1, 2.3 a-1, 2.3 b-1, 2.3 c-2, 2.4 a-1, 2.4 b-1 et 2.4 b-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10 points, soit plus de 75 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Le modèle des contenus et de leur publication (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (sept entités, une association à cardinalité 0,1, deux associations plusieurs à plusieurs, dont une porteuse d'un attribut). Aucune requête ; modèle physique seulement nommé. Le modèle ne décrit ni la relecture ni la validation des articles.

**Annexes mobilisées** : annexe 2.1 (contenus et publications, numéros différents d'un outil à l'autre, communes saisies à la main, 420 communes et neuf éditions, règles de gestion RG1 à RG7) ; annexe 1.1 (neuf éditions locales, site, application, douze lettres d'information, système éditorial et outil du site).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Sept entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; support et commune traités en entités, avec une justification (douze lettres distinctes ; commune rattachée à une édition) | 0,5 |
| 2 | Associations relever, couvrir, diffuser et utiliser, avec leurs cardinalités lues dans les deux sens (article jamais publié, rubrique ou support sans article) | 0,5 |
| 3 | Publication traitée en entité (un article publié plusieurs fois) ; association paraitre à cardinalité 0,1 du côté de la publication (papier seulement), numéro de page dans la publication | 0,5 |
| 4 | Associations plusieurs à plusieurs rediger, porteuse du rôle, et concerner, avec leurs cardinalités (1,n pour l'article dans rediger ; 0,n des deux côtés de concerner) | 0,5 |
| 5 | Règles de passage énoncées ; modèle logique de neuf tables, clés primaires, clés étrangères (#), clé étrangère facultative #code_edition, tables Redaction et Localisation à clé composée | 0,5 |

**Réponse attendue**

**Le modèle conceptuel des données** représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). C'est ce que demande Mme DRAVENAC : décrire les contenus « une fois pour toutes, indépendamment de tout outil », alors qu'aujourd'hui le système éditorial et l'outil du site donnent chacun leur numéro au même article. Les identifiants sont soulignés.

Entités et attributs (item 1) :
- **Article** (<u>num_article</u>, titre, date_creation, type_article) (RG1) ;
- **Rubrique** (<u>code_rubrique</u>, libelle_rubrique) (RG2) ;
- **Auteur** (<u>code_auteur</u>, nom_auteur, categorie_auteur) (RG3) ;
- **Commune** (<u>code_commune</u>, nom_commune) (RG4) ;
- **Edition** (<u>code_edition</u>, nom_edition) (RG5) ;
- **Support** (<u>code_support</u>, libelle_support, type_support) (RG6) ;
- **Publication** (<u>id_publication</u>, date_publication, heure_publication, num_page) (RG7).

Le **support** est une entité, et non un simple attribut de la publication, parce que chacune des douze lettres d'information est un support distinct, qui a son libellé et son type, et qu'un support peut exister sans avoir encore rien diffusé. La **commune** est une entité, parce qu'elle a son code et qu'elle est rattachée à une édition locale (RG5) : un code unique met fin aux « Valbrune », « VALBRUNE » et « Valbrune centre » saisis à la main sur le site (annexe 2.1 A). Le type d'article et la catégorie d'auteur restent des attributs : les règles ne leur donnent aucune propriété propre (F07 § 2).

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| relever | Article **1,1** — Rubrique **0,n** | un article relève d'une seule rubrique ; une rubrique nouvellement créée peut ne compter aucun article (RG2) |
| rediger (rôle) | Article **1,n** — Auteur **0,n** | un article est rédigé par au moins un auteur ; un auteur peut n'avoir signé aucun article ; le rôle (rédaction ou photo) dépend du couple article-auteur (RG3) |
| concerner | Article **0,n** — Commune **0,n** | un article concerne aucune, une ou plusieurs communes ; une commune peut n'être concernée par aucun article (RG4) |
| couvrir | Edition **1,n** — Commune **1,1** | chaque commune est couverte par une seule édition ; une édition couvre plusieurs communes (RG5) |
| diffuser | Publication **1,1** — Article **0,n** | une publication diffuse un seul article ; un article peut être publié plusieurs fois, ou jamais (RG7) |
| utiliser | Publication **1,1** — Support **0,n** | une publication se fait sur un seul support ; un support nouvellement créé peut n'avoir rien diffusé (RG6, RG7) |
| paraitre | Publication **0,1** — Edition **1,n** | une publication papier paraît dans une seule édition ; une publication en ligne n'est rattachée à aucune ; une édition reçoit de nombreuses publications (RG7) |

Trois points font la qualité du modèle (items 2 à 4) :
- la **publication est une entité** (item 3), avec son propre identifiant, sa date et son heure : c'est elle qui permet de publier le même article plusieurs fois (papier dans deux éditions, site, application, lettres, mise à jour), et de mesurer le délai entre la création d'un article et sa première publication en ligne, comme le souhaite Mme DRAVENAC ;
- l'association **paraitre** a une cardinalité **0,1** du côté de la publication : seule une publication papier paraît dans une édition ; le **numéro de page** est un attribut de la publication, vide en ligne. Une publication papier ne paraît que dans une édition : un article repris dans deux éditions fait l'objet de deux publications ;
- le **rôle** est un attribut de l'association **rediger**, car il dépend à la fois de l'article et de l'auteur (le même correspondant est photographe d'un article, rédacteur d'un autre) ; RG3 limite chaque auteur à un rôle par article, ce qui permet une clé composée du seul couple article-auteur.

Le modèle n'exprime pas par ses seules clés qu'une publication papier doit avoir une édition et une page, ni qu'une publication en ligne n'en a pas : c'est une règle de contrôle à programmer (valorisé, non exigé).

**Le modèle logique** (item 5) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (relever, couvrir, diffuser, utiliser, paraitre), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée si la cardinalité est 1,1, et peut rester vide si elle est 0,1 (paraitre) ;
3. une association dont toutes les pattes ont une cardinalité maximale n (rediger, concerner) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; les attributs de l'association (le rôle) en deviennent des colonnes.

- Rubrique (<u>code_rubrique</u>, libelle_rubrique)
- Article (<u>num_article</u>, titre, date_creation, type_article, #code_rubrique)
- Auteur (<u>code_auteur</u>, nom_auteur, categorie_auteur)
- Edition (<u>code_edition</u>, nom_edition)
- Commune (<u>code_commune</u>, nom_commune, #code_edition)
- Support (<u>code_support</u>, libelle_support, type_support)
- Publication (<u>id_publication</u>, date_publication, heure_publication, num_page, #num_article, #code_support, #code_edition)
- Redaction (<u>#num_article, #code_auteur</u>, role)
- Localisation (<u>#num_article, #code_commune</u>)

Dans Publication, `#code_edition` et `num_page` sont **facultatives** : elles restent vides pour une publication sur le site, dans l'application ou dans une lettre. Le modèle physique (types, index sur les clés étrangères, listes fermées des types d'articles, des catégories d'auteurs, des rôles et des types de supports) se déduirait du modèle logique ; il n'est pas demandé. Les noms des auteurs sont des données personnelles : le modèle s'en tient à ce que demande la gestion des contenus.

**Réponses tolérées**
- Publication modélisée par une association ternaire entre l'article, le support et une entité Date (ou Calendrier), si le candidat montre comment il distingue deux publications du même article sur le même support le même jour ; il perd alors en lisibilité, et l'édition reste à rattacher.
- Édition rattachée à toutes les publications avec une valeur « en ligne », si le candidat le dit et le justifie ; la cardinalité 0,1 reste préférable.
- Rôle placé dans la clé de Redaction (un auteur à la fois rédacteur et photographe du même article), si le candidat écarte explicitement la restriction de RG3.
- Cardinalité minimale 1 pour la rubrique, l'édition ou le support (1,n), si le candidat la justifie : elle ne change pas le modèle logique.
- Noms différents pour les tables d'association (Signature, Concerne), notation Merise ou « pattes de corbeau », dès lors que le schéma est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou clé étrangère placée du mauvais côté (#id_publication dans Article).
- *Publication réduite à des attributs de l'article* (date et support de publication dans Article) — un article ne pourrait être publié qu'une fois, contrairement à RG7.
- *Cardinalité 1,1 de la publication dans paraitre* — elle imposerait une édition aux publications en ligne.
- *Rôle placé dans Auteur ou dans Article* — le rôle dépend du couple article-auteur.
- *Table d'association oubliée* pour rediger ou concerner, ou clé composée incomplète.
- *Relecture ou validation modélisée* — l'annexe 2.1 l'exclut expressément ; *requêtes écrites* (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, attribut d'association, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |

---

### 2.2 – L'entrepôt de données de l'audience, des abonnements et des contenus (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », architecture d'un entrepôt en quatre couches et choix entre entrepôt et lac ; `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », rapprochement des identifiants et qualité des données des lecteurs ; `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », dimensions de la qualité appliquées aux constats de doublons de l'annexe 2.2. Pas de schéma en faits et dimensions, aucun dimensionnement technique, aucun nom de logiciel ; les protocoles ne sont pas détaillés.

**Annexes mobilisées** : annexe 2.2 (note de M. TRÉMOULAS : cinq sources, identifiants, contrôle de 1 000 abonnés, extractions mensuelles, deux chiffres d'août 2027, demandes des directions, proposition d'un lac) ; annexe 2.5 (RGPD, en principe) ; annexe 1.1 (outils du système d'information, 30 000 abonnés numériques, 150 000 inscrits, équipe produit).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Entrepôt défini ; architecture en quatre couches appliquée au cas : cinq sources, alimentation (extraction, nettoyage, rapprochement, chargement), entrepôt par sujets, restitution par destinataire | 0,5 |
| a-2 | Choix de l'entrepôt justifié par les besoins de l'annexe 2.2 (indicateurs stables et partagés, données structurées, chiffres incontestés) ; lac défini et écarté, avec la limite de la conservation sans limite de chaque clic ; place éventuelle d'un lac plus tard | 0,5 |
| b-1 | Deux mesures précises : rapprochement des identifiants (identifiant unique, table de correspondance, règles) et prévention à la source (compte unique relié au numéro d'abonné, définitions communes) ; dimensions de la qualité nommées | 0,5 |
| b-2 | Un indicateur complet (formule, source, fréquence, cible, axe), relié aux constats de l'annexe 2.2 | 0,5 |

**Réponse attendue**

*2.2 a) – L'architecture de l'entrepôt et le choix de l'entrepôt*

**Un entrepôt de données** (item a-1) est une base orientée sujet, intégrée, historisée et non volatile, structurée pour l'analyse et la décision ; ses données sont extraites des applications de gestion, contrôlées et transformées à l'alimentation selon un schéma défini à l'avance (F07 § 1 et 6). Pour VALBRUNE MÉDIAS, il réunirait une fois pour toutes, avec les mêmes définitions, ce que les deux analystes rapprochent à la main chaque mois.

| Couche | Ce qu'elle fait à VALBRUNE MÉDIAS |
|---|---|
| **Sources** | outil des abonnements et de la facturation (abonnés, offres, canal et date de souscription) ; site et application (comptes, lectures des lecteurs connectés) ; outil d'envoi des lettres (inscrits, ouvertures, clics) ; outil de mesure d'audience (visites agrégées par article, jour, moment, appareil) ; système éditorial (articles, rubriques, auteurs, communes, publications, selon le modèle de la question 2.1) |
| **Alimentation** (extraction, transformation, chargement) | extraction automatique chaque nuit ; **nettoyage** (formats de courriel, doublons, communes écrites de plusieurs façons) ; **rapprochement** : un identifiant unique du lecteur et un numéro unique de l'article, communs au système éditorial et au site ; **transformation** selon des définitions écrites (nouvel abonné, abonnement déclenché, visite) ; **pseudonymisation** des lecteurs pour les analyses ; chargement, avec un journal des rejets |
| **Entrepôt** | données organisées par sujets (audience, abonnements, contenus et publications, lecteurs pseudonymisés), historisées depuis 2026, non modifiées après chargement ; magasins de données pour la rédaction (audience par rubrique, édition et commune), le marketing (parcours des inscrits aux lettres et des lecteurs jusqu'à l'abonnement) et la direction (plan « Valbrunois 2030 ») ; droits d'accès selon les besoins |
| **Restitution** | relevé quotidien de l'audience de la veille pour la conférence de rédaction ; analyses du marketing ; tableau de bord mensuel du plan pour le comité de direction, avec un seul chiffre des nouveaux abonnés |

Gains attendus : les huit jours de rapprochement mensuel des analystes sont libérés pour l'analyse ; les chiffres d'un mois sont connus le lendemain, et non vers le 20 du mois suivant ; le comité de direction ne reçoit plus deux chiffres (520 et 470) pour le même mois.

**Le choix de l'entrepôt plutôt que d'un lac** (item a-2). Un **lac de données** stocke des données brutes et hétérogènes, dont le schéma n'est défini qu'à la lecture, pour l'exploration ; sans gouvernance, il devient un « marécage » (F07 § 1 et 6.2). Ici, l'entrepôt l'emporte :
- **les besoins** sont des indicateurs récurrents, définis et partagés (audience par rubrique, abonnements déclenchés, tableau de bord du plan), et la directrice générale veut « des chiffres que personne ne conteste » : c'est la finalité d'un entrepôt, dont les données sont contrôlées et transformées avant d'être chargées ; un lac laisserait chaque direction calculer ses propres chiffres, comme aujourd'hui ;
- **les données** sont des tables structurées (annexe 2.2) ; la difficulté n'est pas leur variété, mais l'absence d'identifiant commun, que l'alimentation de l'entrepôt traite ;
- **verser « chaque clic de chaque lecteur, sans limite de durée »** pour « voir plus tard » contredit les principes de l'annexe 2.5 : des données personnelles collectées pour des finalités déterminées, limitées au nécessaire et conservées pendant une durée limitée ; et le plan demande de valoriser les données des lecteurs « sans trahir leur confiance ».

Un lac pourrait servir plus tard, pour un usage précis et gouverné : par exemple les pages et les photos des archives, données non structurées (question 2.4), ou des analyses exploratoires ponctuelles.

*2.2 b) – Cohérence et qualité des données des lecteurs*

**Deux mesures** (item b-1), qui visent l'**unicité**, la **cohérence** entre les outils et l'**exactitude** des données des lecteurs (F07 § 8.3) :
1. **Le rapprochement des identifiants dans l'alimentation de l'entrepôt.** Chaque lecteur reçoit un identifiant unique, et une table de correspondance relie son numéro d'abonné, ses comptes du site, ses courriels d'inscription aux lettres et, s'il l'accepte, son témoin de navigation. Les règles de rapprochement sont écrites (courriel identique, puis nom et adresse postale de l'abonnement), et les cas douteux sont vérifiés par la relation avec les abonnés. Le contrôle de l'annexe 2.2 en montre l'enjeu : sur 1 000 abonnés, 150 ont plusieurs comptes, 100 ont un courriel différent d'un outil à l'autre et 50 sont inscrits deux fois à la même lettre.
2. **La prévention à la source et des définitions communes.** À la souscription en ligne, le compte du site est créé ou relié au numéro d'abonné, sans second compte possible ; les comptes en double repérés sont fusionnés avec l'accord du lecteur ; le courriel est vérifié à la création ; l'inscription à une lettre reconnaît un courriel déjà inscrit. Les notions sont définies une fois pour toutes : un nouvel abonné est compté à la date de souscription de l'outil des abonnements, ce qui met fin aux deux chiffres d'août. La directrice des abonnements et du marketing est responsable de ces données ; la DSI applique les contrôles.

**L'indicateur** (item b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'abonnés numériques en doublon | nombre d'abonnés numériques ayant plus d'un compte sur le site / nombre d'abonnés numériques × 100 | table de correspondance des identifiants de l'entrepôt, contrôlée à chaque chargement | mensuelle, présentée au comité de direction avec le tableau de bord du plan | moins de 2 % à la fin de 2028, contre 15 % dans le contrôle de septembre 2027 | processus (BSC) |

**Réponses tolérées**
- Architecture présentée en schéma plutôt qu'en tableau, ou avec une couche de stockage intermédiaire (zone de préparation), dès lors que les quatre couches sont appliquées au cas (`JUR-T10`).
- Choix d'un « lakehouse » (lac doté d'une zone structurée et contrôlée), si le candidat montre que la zone structurée joue le rôle de l'entrepôt et qu'il limite la conservation des données brutes.
- Rapprochement présenté comme un référentiel unique des lecteurs, s'il reste appliqué aux identifiants de l'annexe 2.2.
- Autre seconde mesure précise : contrôle mensuel d'un échantillon d'abonnés, règles de saisie au guichet et au téléphone, nettoyage initial des 150 000 inscrits aux lettres.
- Autre indicateur complet : taux de rapprochement des abonnés numériques à un compte du site, écart entre le nombre de nouveaux abonnés de l'outil des abonnements et celui de l'entrepôt, délai de mise à disposition des chiffres du mois.

**Erreurs fréquentes**
- *Entrepôt et lac confondus* (`ET-24`), ou lac retenu parce qu'il est « plus moderne », sans rapport avec les besoins.
- *Décisionnel réduit à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'un logiciel de tableaux de bord », sans alimentation ni rapprochement.
- *Architecture générique* (`JUR-T01`) — quatre couches récitées sans les cinq sources, les identifiants ni les demandes des directions.
- *Détail technique* (`JUR-T12`) — serveurs, volumes, protocoles ou logiciels nommés : non demandés.
- *Données personnelles ignorées* (`JUR-D04`) — conservation sans limite de chaque clic acceptée sans discussion.
- *Indicateur incomplet* (`ET-18`) — sans formule, sans source ou sans cible.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt et lac de données, alimentation | définitions et choix | F07 § 1 et 6 ; F08 § 1 | notion de cours |
| Dimensions de la qualité des données | définitions | F07 § 8.3 | notion de cours |
| Fiche d'indicateur à cinq champs | méthode | F08 § 3 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : finalités, minimisation, durée de conservation limitée | principe donné en annexe 2.5 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.3 – Ce qui déclenche les abonnements (5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique […] » ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model » ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun algorithme, aucun outil à choisir ; lecture critique des corrélations et des biais, reliée au plan « Valbrunois 2030 ».

**Annexes mobilisées** : annexe 2.3 (abonnements souscrits en 2026, tableaux par rubrique, par moment et par appareil, parcours d'abonnement, limites, affirmation de M. LAMBERNE) ; annexe 2.2 (identifiants, extractions en tableurs) ; annexe 1.1 (30 000 abonnés numériques, objectif de 50 000 en 2030, abonnements numériques 7 M€ contre 31 M€ pour le papier).

**Barème indicatif (5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement définie ; collecte et nettoyage, chacun avec une limite de l'annexe 2.3 (témoins refusés, abonnements non rattachés ; rapprochement à la main dans un tableur) | 0,5 |
| a-2 | Structuration et analyse, chacune avec une limite (découpage des rubriques de juin 2026 ; attribution au dernier article lu) | 0,5 |
| a-3 | Restitution, avec une limite (parts lues comme exhaustives, sans note de méthode) ; conclusion | 0,5 |
| b-1 | Analyses descriptive et exploratoire distinguées, chacune appliquée à l'annexe 2.3 | 0,5 |
| b-2 | Constat sur l'écart entre visites et abonnements, argumenté et lu dans les tableaux (faits divers, enquêtes, vie des communes), avec sa portée | 0,5 |
| b-3 | Deuxième constat argumenté (articles réservés aux abonnés, rendement des enquêtes, moments ou appareils) | 0,5 |
| b-4 | Troisième constat argumenté, présenté comme une piste à vérifier | 0,5 |
| c-1 | Affirmation appréciée : audience et abonnement distingués, biais de l'attribution et des articles réservés, corrélation et causalité, risque pour le plan ; conclusion nuancée | 0,5 |
| c-2 | Représentation choisie et justifiée (barres horizontales appariées par rubrique, triées par écart), avec ce qu'il faut éviter | 0,5 |
| c-3 | Diagnostic de dix lignes au plus : constat, cause probable, fragilité des chiffres, recommandations reliées au plan | 0,5 |

**Réponse attendue**

*2.3 a) – La chaîne de traitement des abonnements déclenchés*

**La chaîne de traitement des données** (item a-1) est la suite des étapes par lesquelles des données brutes deviennent une information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Ce n'est pas un outil, mais une démarche, avec des règles écrites et des responsables à chaque étape ; une limite non traitée à une étape se retrouve dans la décision. Pour les abonnements déclenchés :

| Étape | Ce que fera la chaîne | Limite de l'annexe 2.3 qu'elle traite |
|---|---|---|
| **Collecte** | chargement automatique des visites (outil de mesure d'audience), des lectures des lecteurs connectés (site), des souscriptions et de leur canal (outil des abonnements) et des articles avec leur rubrique (système éditorial) ; au téléphone et au guichet, une question posée à la souscription (« qu'est-ce qui vous a décidé ? ») | un visiteur sur trois refuse le témoin : ses visites et son abonnement échappent à l'analyse ; 2 000 abonnements sur 6 000, soit un tiers, ne sont rattachés à aucun article, dont ceux des lecteurs âgés qui s'abonnent par téléphone |
| **Nettoyage** | rapprochement automatique et tracé des lecteurs, des abonnements et des articles par les identifiants uniques de la question 2.2, journal des rejets | les chiffres viennent d'extractions rapprochées à la main dans un tableur, sans trace des choix faits |
| **Structuration** | nomenclature des rubriques écrite et datée ; reclassement tracé article par article (articles sur les commerces) et correspondance des rubriques (« Associations et loisirs »), qui permettent de recalculer 2025 ; définition écrite de l'abonnement déclenché | depuis le 1er juin 2026, « Vie des communes » a absorbé une rubrique et une partie d'une autre ; les articles de janvier à mai ont été reclassés à la main ; 2026 n'est pas comparable à 2025 |
| **Analyse** | attribution comparée selon plusieurs règles : dernier article, premier article, ensemble des articles lus dans le mois ; distinction entre articles gratuits et réservés aux abonnés ; parts rapportées au nombre d'articles de chaque rubrique | seul le dernier article lu compte, alors que les lecteurs ont lu une douzaine d'articles dans le mois qui précède leur abonnement ; une rubrique où tout est réservé déclenche mécaniquement l'offre d'abonnement |
| **Restitution** | tableau de bord qui affiche la part des abonnements non rattachés et une note de méthode, mis à jour chaque jour | des parts présentées sans ces limites ont nourri l'affirmation de M. LAMBERNE au comité de direction |

**Conclusion** (item a-3) : les limites de l'annexe 2.3 ne sont pas des erreurs de calcul, mais des choix de mesure et des trous de collecte non documentés. La chaîne les traite par des règles écrites et des contrôles, une fois pour toutes, et non par le tableur des analystes ; c'est la condition pour arbitrer les moyens de la rédaction sur des chiffres fiables.

*2.3 b) – Analyse descriptive, analyse exploratoire et trois constats*

**Les deux démarches** (item b-1) (F08 § 2) :
- l'**analyse descriptive** dit ce qui s'est passé, par des totaux, des parts et des évolutions : en 2026, 6 000 abonnements numériques ont été souscrits, dont 4 000 rattachés à un article ; les faits divers font 35 % des visites ;
- l'**analyse exploratoire** recherche, en croisant les variables, des profils, des écarts, des anomalies et des liens, pour formuler des **hypothèses** à vérifier : ici, comparer la part des visites et la part des abonnements de chaque rubrique, de chaque moment et de chaque appareil, et rapprocher ces écarts de la part d'articles réservés aux abonnés ou du parcours d'abonnement. Elle ne prouve rien par elle-même : elle oriente les analyses et les tests suivants.

**Trois constats** parmi les suivants (item b-2 pour le premier, items b-3 et b-4 pour les deux autres : le fait lu dans les tableaux, son interprétation et sa portée) :
1. **L'audience et l'abonnement ne viennent pas des mêmes rubriques** (constat sur l'écart, obligatoire). Les faits divers font 35 % des visites, mais seulement 10 % des abonnements déclenchés : l'écart le plus fort, 25 points. À l'inverse, la vie des communes fait 15 % des visites et 30 % des abonnements, et les enquêtes 5 % et 20 %. La vie des communes, les enquêtes et l'économie locale, c'est-à-dire l'information locale propre au journal, font 30 % des visites et 65 % des abonnements ; les faits divers et les services pratiques, la moitié des visites et 15 % des abonnements. Le sport local est à l'équilibre (20 % et 20 %). Portée : ce qui attire le visiteur n'est pas ce qui le fait payer.
2. **Les enquêtes ont un rendement exceptionnel, mais en partie mécanique.** Avec 3 % des articles publiés en ligne, elles déclenchent 20 % des abonnements. Mais elles sont toutes réservées aux abonnés, contre 10 % des faits divers et aucun service pratique : un lecteur arrêté par un article réservé se voit proposer l'abonnement, ce qui gonfle la part des rubriques les plus réservées. Le lien n'est pas mécanique pour autant : rapportée aux visites, l'économie locale, réservée à 60 %, déclenche une fois et demie sa part des visites (15 % contre 10 %), et la vie des communes, réservée à 50 %, deux fois (30 % contre 15 %). Hypothèse à vérifier : la valeur perçue des contenus exclusifs, et pas seulement la barrière de l'abonnement.
3. **On s'abonne le soir et en fin de semaine.** Le soir, la nuit et la fin de semaine font 40 % des visites, mais 60 % des abonnements ; le matin en semaine, 35 % des visites et 20 % des abonnements. Le matin, on vient chercher l'information rapide ; le soir et le week-end, on a le temps de lire et de décider. Portée : publier et mettre en avant les contenus réservés à ces moments.
4. **Le téléphone convertit mal.** Il fait 70 % des visites mais 45 % des abonnements, alors que l'ordinateur fait 20 % des visites et 40 % des abonnements. Une piste : le parcours d'abonnement en six écrans sur téléphone, contre une seule page sur ordinateur. Mais les lecteurs sur ordinateur peuvent aussi être plus âgés ou plus attachés au journal : l'hypothèse se vérifie en simplifiant le parcours et en comparant avant et après.

*2.3 c) – L'affirmation de M. LAMBERNE, la représentation et le diagnostic*

**L'affirmation** (item c-1) « les faits divers font notre audience, donc ils font nos abonnés » est à moitié vraie, et sa conclusion ne suit pas :
- la prémisse est exacte : les faits divers sont la première rubrique de l'audience, 35 % des visites, avec 15 % des articles ;
- le « donc » confond **audience** et **abonnement** : les faits divers ne déclenchent que 10 % des abonnements, la part la plus faible après les services pratiques ; plus de faits divers, c'est sans doute plus de visites, pas forcément plus d'abonnés, alors que le plan vise 50 000 abonnés numériques en 2030 et non une audience ;
- les chiffres la tempèrent dans les deux sens : la règle du dernier article lu peut sous-estimer les faits divers, si un lecteur les découvre par eux avant de s'abonner après une enquête ; seuls 10 % d'entre eux sont réservés, ce qui leur laisse peu d'occasions de déclencher l'offre ; un tiers des abonnements n'est pas rattaché ;
- une relation observée n'est pas une cause (`ET-26`) : on ne peut conclure ni que les faits divers font les abonnés, ni l'inverse, sans tester, par exemple en réservant une partie des faits divers sur une période et en mesurant les abonnements selon plusieurs règles d'attribution.

Conclusion : l'affirmation n'est pas fondée en l'état ; les faits divers ont un rôle d'appel, mais l'abonnement vient de l'information locale propre au journal. Publier davantage de faits divers risque de détourner des moyens de la rédaction des enquêtes et de la vie des communes, qui font les abonnés.

**La représentation** (item c-2) : un **graphique en barres horizontales appariées**, une ligne par rubrique, avec deux barres côte à côte (part des visites, part des abonnements déclenchés), de couleurs distinctes, triées par écart, des faits divers (- 25 points) aux enquêtes et à la vie des communes (+ 15 points), sur un axe commun qui part de zéro. Il montre d'un coup d'œil, pour chaque rubrique, si elle attire plus qu'elle ne convertit ; un graphique en haltères (deux points reliés par un trait) ou un nuage de points (visites en abscisse, abonnements en ordonnée, avec la diagonale où les deux parts sont égales) conviennent aussi. Une note rappelle que les parts ne portent que sur les abonnements rattachés et les visiteurs qui acceptent le témoin. À éviter : deux graphiques en secteurs côte à côte, qui empêchent la comparaison rubrique par rubrique, la 3D et un axe tronqué (F08 § 5).

**Le diagnostic** (item c-3), en dix lignes au plus, par exemple :

<!-- note -->
L'audience et l'abonnement ne viennent pas des mêmes contenus. Les faits divers font 35 % des visites mais 10 % des abonnements ; la vie des communes, les enquêtes et l'économie locale, 30 % des visites, en déclenchent 65 %. On s'abonne pour l'information locale introuvable ailleurs, surtout le soir et le week-end. Ces chiffres sont fragiles : un tiers des abonnements n'est rattaché à aucun article, et seul le dernier lu compte. Je recommande de ne pas augmenter les faits divers, de renforcer enquêtes et vie des communes, de simplifier l'abonnement sur téléphone et de fiabiliser la mesure avant d'arbitrer les moyens de 2028.
<!-- /note -->

**Réponses tolérées**
- Autres découpages de la chaîne (stockage distinct de la structuration, décision en étape propre), si chaque étape porte une limite de l'annexe 2.3.
- Constat lu par article : la part des abonnements rapportée à la part des articles croît avec la part réservée, des services pratiques aux enquêtes ; il est accepté s'il est présenté comme une piste (effet de la barrière d'abonnement) et non comme une preuve.
- Constats différents (sport local à l'équilibre, services pratiques gratuits mais déclencheurs de 5 % des abonnements), s'ils sont lus dans les tableaux et interprétés ; ordres de grandeur (« deux fois », « sept fois plus de visites ») acceptés.
- Analyse diagnostique présentée comme une variante de l'analyse exploratoire, si la recherche d'hypothèses est bien dite.
- Appréciation plus sévère ou plus nuancée de l'affirmation, si elle distingue audience et abonnement et tient compte d'au moins deux limites.
- Représentation en barres verticales groupées ou en tableau à cellules colorées, si le choix est justifié par le message (écart par rubrique).
- Diagnostic d'une autre forme (constat, causes, recommandations), s'il tient en dix lignes et se relie au plan.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — « les enquêtes font les abonnés » ou « les faits divers ne servent à rien », sans les limites de l'attribution ni l'effet des articles réservés.
- *Chiffres lus sans leurs limites* (`JUR-D06`) — parts lues comme si tous les abonnements étaient rattachés, ou 2026 comparé à 2025 malgré le nouveau découpage.
- *Analyses descriptive et exploratoire confondues*, ou exploratoire présentée comme une preuve.
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) — « un tableau de bord suffit ».
- *Calcul statistique ou algorithme* (`JUR-T07`) — corrélations calculées, modèle d'attribution à programmer : hors attente ; *outil décisionnel à choisir* : non demandé.
- *Diagnostic sans lien avec la stratégie* (`JUR-T03`) — constats juxtaposés sans conséquence pour l'objectif de 50 000 abonnés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement et chaîne décisionnelle (collecte, nettoyage, structuration, analyse, restitution) | définitions et méthode | F08 § 1 | notion de cours |
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 | notion de cours |
| Choix d'une représentation, biais, corrélation et causalité | méthode | F08 § 5 | notion de cours |

---

### 2.4 – Les archives et la gouvernance des contenus et des données (3,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », archives du journal comme actif, valeur d'usage et d'échange, risques ; `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques » ; `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », cycle de vie des archives. Limites : monétisation abordée de façon critique ; ni calcul de valeur, ni traitement comptable ; aucun droit d'auteur ni droit voisin (les droits incertains sur les photos sont un fait) ; RGPD et AI Act en principe, d'après l'annexe 2.5 ; gouvernance illustrative, non normative.

**Annexes mobilisées** : annexe 2.4 (fonds, qualité, photos d'auteurs extérieurs, personnes, conservation, usages, absence de responsable, proposition de MNÉSYRA, positions) ; annexe 2.5 (RGPD, AI Act, DAMA-DMBOK) ; annexe 1.1 (archives numérisées, trois collèges de sociétaires, conseil d'administration, plan « Valbrunois 2030 », chiffre d'affaires, résultat proche de l'équilibre).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Patrimoine immatériel défini ; valeur d'usage, d'échange et stratégique des archives appliquée au cas | 0,5 |
| a-2 | Au moins trois risques tirés de l'annexe 2.4 (perte, obsolescence, qualité, données personnelles, droits incertains donnés comme un fait, confiance, absence de responsable) | 0,5 |
| a-3 | Apports et limites de la proposition de MNÉSYRA (somme, texte corrigé et index ; irréversibilité, perte d'exclusivité, copie complète en un lieu non précisé, photos et personnes, confiance des sociétaires), AI Act en principe | 0,5 |
| a-4 | Conclusion argumentée : ne pas signer en l'état, préalables et conditions d'une éventuelle licence | 0,5 |
| b-1 | Un principe pour chacun des quatre enjeux, appliqué au cas | 0,5 |
| b-2 | Cycle de vie des archives, étape par étape, appliqué au cas ; stockage et archivage distingués | 0,5 |
| b-3 | Instance qui décide d'une licence, sa composition et sa façon de décider (critères, avis, consultation des sociétaires lecteurs) | 0,5 |

**Réponse attendue**

*2.4 a) – Les archives, un patrimoine immatériel : valeur, risques et proposition de MNÉSYRA*

**Un patrimoine immatériel** (item a-1) est un ensemble d'actifs sans substance physique (données, contenus, savoirs, marques) que l'organisation maîtrise et dont elle attend des avantages futurs ; sa valeur tient à ses usages et à sa rareté, et elle se perd si l'actif est mal conservé, mal décrit ou cédé sans maîtrise (F07 § 8.6 ; aucun traitement comptable n'est attendu). Les archives du *Valbrunois*, 1,3 million de pages et 2,5 millions de photos depuis 1945, en sont un :
- **valeur d'usage** : 2 000 recherches par an pour les journalistes ; la rubrique « Il y a cinquante ans », réservée aux abonnés et parmi les dix plus lues par eux, qui sert directement l'objectif d'abonnement du plan ;
- **valeur d'échange** : 1 500 commandes de reproductions par an (60 k€), le livre des 80 ans vendu à 8 000 exemplaires, et désormais l'intérêt d'une entreprise d'IA (400 k€ proposés) ;
- **valeur stratégique** : quatre-vingts ans de vie locale « qu'aucun concurrent n'a » (M. LAMBERNE), et un lien affectif avec les lecteurs, devenus sociétaires pour que le journal « reste celui de la vallée » : un actif de différenciation et de confiance.

Cette valeur reste en grande partie **latente** : un fonds mal décrit se cherche mal et se valorise mal.

**Les risques** (item a-2), parmi :
- **perte** : la base tourne sur deux serveurs dont la maintenance a cessé en 2024, et la seule sauvegarde est rangée dans la même salle : un sinistre détruirait à la fois les données et leur copie ; la panne de 2026 en est un signal ;
- **obsolescence** : les images sont dans un format propre au logiciel de 2010 ; si plus rien ne sait le lire, le fonds devient inutilisable ;
- **qualité** : un mot sur cinq mal reconnu dans les pages de 1945 à 1980, 45 % seulement des pages indexées par commune, aucune par personne, un million de photos anciennes de la base des archives sans légende ni date (seule la photothèque, depuis 2009, enregistre l'auteur et la date) : le fonds existe, mais une grande partie en est introuvable ;
- **usages incertains** : pour la plupart des 700 000 photos d'auteurs extérieurs, plus d'un quart des photos, le journal ne sait pas dans quelles conditions il peut les réutiliser (fait donné par l'annexe, sans analyse juridique) ;
- **données personnelles** : les pages et les photos citent ou montrent des centaines de milliers d'habitants ; toute réutilisation nouvelle doit respecter les principes de l'annexe 2.5 (finalités compatibles, minimisation) ;
- **confiance et gouvernance** : aucun responsable n'est désigné, personne ne sait qui peut autoriser un usage nouveau (« Je ne sais pas qui pourrait signer une licence », dit Mme OSSELANGE), et 1 200 sociétaires lecteurs demandent à être consultés ; une décision mal conduite abîmerait la confiance que le plan veut préserver.

**La proposition de MNÉSYRA** (item a-3) :
- **apports** : 400 k€ en une fois, soit, comme le relève Mme MONTESSAC, plus de six années de ventes de reproductions, pour un journal dont le résultat est proche de l'équilibre ; surtout, le texte corrigé de toutes les pages et un index par commune et par personne, qui rendraient le fonds enfin exploitable ; une licence non exclusive, qui n'interdit pas d'autres usages ;
- **limites** :
  - **irréversibilité** : les contenus « ne pourront pas être retirés des modèles » : la décision engage le fonds au-delà des dix ans de la licence ;
  - **perte d'exclusivité et concurrence** : l'assistant de MNÉSYRA répondrait sur l'histoire de la zone depuis 1945, c'est-à-dire sur ce qui fait la rubrique « Il y a cinquante ans » et la différence du journal ; la licence pourrait détourner des lecteurs de l'abonnement ;
  - **prix** : une somme forfaitaire, sans lien avec l'usage qui sera fait du fonds ; sur dix ans, elle représente 40 k€ par an, moins que les seules reproductions, et moins de 1 % du chiffre d'affaires d'une année ;
  - **maîtrise des données** : une copie complète, chez un fournisseur en nuage, en un lieu non précisé, sans règle de sécurité ni de restitution ;
  - **périmètre** : la proposition porte sur toutes les photos, dont les 700 000 dont le journal ignore s'il peut les réutiliser, et sur les données de centaines de milliers d'habitants, réutilisées pour une finalité sans rapport avec leur publication ;
  - **confiance** : la position de Mme PELLESTRAN et des 1 200 signataires montre que la licence, décidée sans eux, contredirait l'objectif de valoriser les contenus « sans trahir la confiance » des lecteurs ;
  - **AI Act** (annexe 2.5, en principe) : MNÉSYRA, fournisseur de modèles d'IA à usage général, a des obligations de documentation depuis le 02/08/2025, que le journal peut lui demander de justifier ; le règlement ne règle pas pour autant la décision du journal, qui reste un choix de gouvernance.

**Conclusion** (item a-4) : ne pas signer en l'état avant le 31/12/2027. L'échéance imposée ne laisse le temps ni de désigner qui décide, ni de connaître le fonds, ni de consulter les sociétaires. Il est recommandé : d'abord, de désigner l'instance qui décide (question b) et de dresser l'inventaire du fonds (ce qui est décrit, ce dont l'usage est connu, ce qui contient des données personnelles) ; ensuite, de répondre à MNÉSYRA par une contre-proposition, si l'instance le décide : un périmètre limité aux pages dont le journal maîtrise l'usage, sans les photos d'auteurs extérieurs ; une durée courte ; des copies hébergées dans l'Union européenne, sécurisées et supprimées en fin de licence ; aucune réponse de l'assistant qui se substitue au journal, ou des réponses qui citent et renvoient vers lui ; une rémunération liée à l'usage ; la remise du texte corrigé et de l'index dans tous les cas, au besoin achetée comme une prestation distincte. Le refus pur reste une option légitime si l'instance juge que l'exclusivité et la confiance valent plus que la somme.

*2.4 b) – Une politique de gouvernance stratégique des contenus et des données*

**La gouvernance stratégique des données** fixe qui décide de quoi, selon quels principes et avec quels contrôles, pour que les données soient traitées comme un actif au service de la stratégie (F07 § 8). Le DAMA-DMBOK (annexe 2.5), référentiel de bonnes pratiques et non norme, place la gouvernance au centre de onze domaines, dont la qualité, la sécurité, les métadonnées, les documents et contenus : il sert de cadre, sans être appliqué tel quel (F07 § 8.2).

**Quatre principes** (item b-1), un par enjeu :

| Enjeu | Principe | Application à VALBRUNE MÉDIAS |
|---|---|---|
| **Qualité** | toute donnée et tout contenu sont décrits dès leur création, et un responsable répond de leur qualité | métadonnées obligatoires au versement (date, auteur, rubrique, communes, légende, conditions d'usage connues) ; programme de correction du texte et d'indexation des pages anciennes ; indicateurs de qualité suivis (part des pages indexées, part des photos légendées, taux de doublons des lecteurs) |
| **Conformité** | aucune donnée n'est utilisée hors des finalités pour lesquelles elle a été collectée, et l'organisme sait ce qu'il traite | registre des traitements (lecteurs, archives, entrepôt) ; minimisation et durées de conservation (pas de « chaque clic sans limite ») ; délégué(e) à la protection des données désigné(e) et consulté(e) sur tout usage nouveau ; aucun usage d'une photo dont les conditions de réutilisation ne sont pas connues |
| **Sécurité** | les données sont classées selon leur valeur et protégées en conséquence | archives classées comme actif critique : deux copies, dont une hors du siège, sur des matériels maintenus, contrôles d'intégrité réguliers ; droits d'accès à l'entrepôt selon les besoins ; données des lecteurs pseudonymisées pour l'analyse ; toute copie remise à un tiers encadrée |
| **Valorisation** | la valeur des contenus et des données sert d'abord la mission et l'abonnement ; toute valorisation externe est décidée, réversible et transparente | archives d'abord au service des abonnés (« Il y a cinquante ans », dossiers locaux, livres) ; licence externe instruite selon des critères écrits (exclusivité, réversibilité, données personnelles, usages connus, confiance) ; information des sociétaires |

**Le cycle de vie des archives** (item b-2), selon les étapes du programme (`2.3.b`, F07 § 8.4) :
1. **Création** : chaque page bouclée et chaque photo sont versées avec leurs métadonnées (auteur, date, légende, communes, conditions d'usage) ; les fonds anciens sont décrits par la correction du texte et l'indexation.
2. **Stockage** : deux copies au moins, dont une hors du siège, dans des formats ouverts et durables ; migration des images du format de 2010.
3. **Usage** : recherches de la rédaction, rubrique pour les abonnés, reproductions, livres, licences éventuelles, chacun selon des droits d'accès et des règles écrites.
4. **Archivage** : le fonds patrimonial est conservé sans limite de durée, car il est la mémoire du journal ; l'archivage n'est pas un simple stockage : il garantit l'intégrité, la lisibilité dans le temps et la traçabilité, par des contrôles réguliers et des migrations de formats.
5. **Suppression** : elle ne vise pas le fonds, mais les copies de travail, les doublons de photos, les extractions, les copies remises à un licencié à la fin de la licence, et les données dérivées sur les personnes (index par personne) qui ne servent plus une finalité.

**L'instance qui décide d'une licence** (item b-3) : un **comité des contenus et des données**, présidé par la directrice générale, réunit le rédacteur en chef, la directrice des abonnements et du marketing, la directrice administrative et financière, le directeur (la directrice) des opérations et du numérique, la documentaliste et le (la) délégué(e) à la protection des données. Le comité instruit toute demande de licence selon une grille écrite (valeur et prix, exclusivité, réversibilité, périmètre et usages connus, données personnelles, sécurité et localisation, effet sur l'abonnement et sur la confiance), recueille l'avis du (de la) délégué(e) à la protection des données, puis propose une décision. Une licence qui engage le fonds patrimonial, comme celle de MNÉSYRA, est décidée par le **conseil d'administration**, qui a adopté le plan « Valbrunois 2030 » et où siègent des représentants des lecteurs, après présentation aux sociétaires lecteurs, comme le demandent les 1 200 signataires. La décision est motivée, publiée auprès des sociétaires et revue à son échéance.

**Réponses tolérées**
- Autres formulations de la valeur (valeur informationnelle, de réputation, de connaissance), si elles s'appuient sur les usages de l'annexe 2.4.
- Recommandation d'accepter la licence avec de fortes conditions, ou de la refuser, si l'argumentation pèse les apports et les limites de l'annexe 2.4 ; une licence restreinte aux seules pages anciennes corrigées, ou un partenariat limité à la correction et à l'indexation, sont acceptés.
- Cycle de vie en sept étapes (collecte, stockage, traitement, partage, archivage, destruction…), s'il est appliqué aux archives.
- Instance différente (comité du numérique, comité de direction élargi), si sa composition associe la rédaction, les métiers, la protection des données et le numérique, et si les décisions engageant le fonds remontent au conseil d'administration.

**Erreurs fréquentes**
- *Monétisation sans regard critique* (limite du programme, partie 2.3 : « monétisation abordée de façon critique ») — « 400 k€, il faut signer », sans l'irréversibilité, l'exclusivité ni la confiance des sociétaires.
- *Analyse du droit d'auteur ou des contrats* (`JUR-T07`) — discussion de la propriété des photos ou de la validité des clauses : non demandée ; les droits incertains sont un fait.
- *Valeur chiffrée ou traitement comptable des archives* — aucun calcul de valeur n'est demandé.
- *Stockage et archivage confondus* — une sauvegarde dans la même salle n'est pas un archivage.
- *Référentiel confondu avec une norme ou un logiciel* (`ET-01`) — le DAMA-DMBOK est un corpus de bonnes pratiques.
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`) — MNÉSYRA entraîne des modèles qui génèrent du texte et des images.
- *Gouvernance purement technique ou générique* (`JUR-T01`, `JUR-T03`) — principes récités sans les archives, les sociétaires ni la proposition.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données comme actif, valeur d'usage et d'échange, monétisation critique | définitions | F07 § 8.6 | notion de cours |
| Gouvernance des données, qualité, cycle de vie et archivage | définitions et méthode | F07 § 8, 8.3 et 8.4 | notion de cours |
| DAMA-DMBOK : onze domaines autour de la gouvernance | principe donné en annexe 2.5 | `dama_dmbok2` / F07 § 8.2 | en vigueur (2e édition, 2017 ; révision 2024) |
| Règlement (UE) 2016/679 (RGPD) : finalités, minimisation, durée de conservation, registre, délégué à la protection des données | principe donné en annexe 2.5 | `rgpd` / F15 | applicable depuis le 25/05/2018 |
| Règlement (UE) 2024/1689 (AI Act) : obligations de documentation des fournisseurs de modèles d'IA à usage général | principe donné en annexe 2.5 | `ai_act` / F13 | en vigueur ; application échelonnée (02/08/2025 pour les modèles à usage général) |
| IA générative et apprentissage automatique | définitions | F13 | notion de cours |
