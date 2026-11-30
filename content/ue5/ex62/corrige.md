# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 62 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 1 et 8.3, dictionnaire et qualité des données ; § 8.1 et 8.2, rôles et DAMA-DMBOK ; § 8.6, la donnée comme actif et la monétisation), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 5, représentations et biais), F06 gestion des connaissances (§ 1, connaissances tacites et explicites, modèle SECI ; § 2, dispositif, gouvernance et appropriation ; § 3, GED), F11 registres distribués (§ 1, fonctionnement ; § 2, usages, grille d'opportunité et limites ; § 3, MiCA et ISO 22739), F15 RGPD opérationnel (délégué à la protection des données), glossaire, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle logique exécuté, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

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
