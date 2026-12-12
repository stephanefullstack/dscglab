# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 86 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie ; § 8.6, valeur des données), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 3, indicateurs ; § 5, biais de lecture ; § 6, outils décisionnels ; § 7, pièges), F09 performance du SI (§ 4, tableau de bord et indicateurs à cinq champs), F15 RGPD opérationnel (§ 2, registre ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle logique exécuté, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les inspections d'ouvrages | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 3,5 |
| 2.2 Les dépassements d'heures | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.3 La gouvernance des données des ouvrages | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2,5 |
| 2.4 Le tableau de bord du système d'information | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| **Dossier 2 – Organiser, analyser et gouverner les données des ouvrages et des affaires** |  | **12** |

Répartition indicative : connaissances (modèle conceptuel, cardinalités et règles de passage, informatique décisionnelle comme démarche, gouvernance des données et ses rôles, DAMA-DMBOK, cycle de vie, principes du RGPD, tableau de bord et indicateur à cinq champs) environ 2,75 points (la moitié des items 2.1 a-1, a-2 et a-5, 2.2 b-2, 2.3 a-1, 2.3 b-1 et 2.3 b-2, et la moitié des quatre items de 2.4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,25 points, soit 77 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les inspections d'ouvrages (3,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (sept entités, huit associations, dont deux associations plusieurs à plusieurs, l'une porteuse de données, et deux associations distinctes entre les mêmes entités), puis usage du modèle pour répondre à deux besoins métier. Aucune requête ; modèle physique seulement nommé ; ni type, ni matériau, ni agence, ni qualification en entités.

**Annexes mobilisées** : annexe 2.1 (constats et besoins de M. SALANÇON ; règles de gestion RG1 à RG8) ; annexe 1.1 (1 800 ouvrages inspectés, OUVRASCOPE, GESTARC, troisième objectif d'« ARCAVÈNE 2032 ») ; annexe 2.3 A (9 600 fiches pour environ 7 000 ouvrages, catégories et échelles de gravité différentes avant 2027).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Sept entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; note globale et date de remise du rapport portées par l'inspection, et non par l'ouvrage ; rapport non érigé en entité (RG5) | 0,5 |
| a-2 | Associations hiérarchiques posséder, porter sur, rattacher, affecter et classer, avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles (ouvrage jamais inspecté, affaire de conception, catégorie sans désordre) | 0,5 |
| a-3 | Deux associations entre l'ingénieur et l'inspection : participer (plusieurs à plusieurs) et diriger (une inspection a un seul responsable) ; règle « le responsable fait partie des participants », à contrôler à la saisie | 0,5 |
| a-4 | Association constater entre l'inspection et le désordre, porteuse de la note de gravité et de l'observation, justifiée : la gravité dépend du couple (désordre, inspection) | 0,5 |
| a-5 | Règles de passage énoncées et appliquées : neuf tables, clés primaires, clés étrangères (#), tables Participation et Constat à clé composée | 0,5 |
| b-1 | Chemin du suivi de la gravité d'un désordre et chemin de la liste des ouvrages d'un maître d'ouvrage avec la dernière note et les désordres graves | 0,5 |
| b-2 | Une condition de fiabilité tirée des annexes (code d'ouvrage unique et dédoublonnage des 9 600 fiches, catégories et échelle communes, revue de chaque désordre à chaque inspection) | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour les deux associations entre l'ingénieur et l'inspection, 0,5 pt pour l'association constater) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (annexe 2.5 ; F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Maître d'ouvrage** (<u>code_mo</u>, nom_mo, type_mo, ville) (RG1) ;
- **Ouvrage** (<u>code_ouvrage</u>, nom_ouvrage, type_ouvrage, materiau, annee_construction, commune) (RG2) ;
- **Affaire** (<u>num_affaire</u>, intitule, agence, date_ouverture) (RG3) ;
- **Ingénieur** (<u>matricule</u>, nom, prenom, agence, niveau_qualification) (RG4) ;
- **Inspection** (<u>num_inspection</u>, date_inspection, type_inspection, note_globale, date_remise_rapport) (RG5) ;
- **Désordre** (<u>num_desordre</u>, partie_ouvrage, description) (RG7) ;
- **Catégorie** (<u>code_categorie</u>, libelle_categorie) (RG7).

Quatre choix font la qualité du modèle :
- la **note globale est un attribut de l'inspection**, et non de l'ouvrage : c'est la note attribuée à l'issue d'une inspection donnée ; la placer dans l'ouvrage reproduirait le défaut d'OUVRASCOPE, qui écrase la note précédente (annexe 2.1 A) ;
- le **rapport n'est pas une entité** : chaque inspection donne lieu à un seul rapport, qui n'existe pas sans elle (RG5) ; ses propriétés (date de remise) sont portées par l'inspection ;
- le **désordre est une entité distincte de son constat** : il existe d'une inspection à l'autre (une même fissure), alors que sa gravité change à chaque inspection ; c'est ce qui permet d'en suivre l'évolution ;
- les **agences, les types et les matériaux restent des attributs**, conformément à la consigne de l'annexe ; la date du premier constat d'un désordre n'est pas stockée : elle se déduit de la première inspection qui le constate.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| posséder | Ouvrage **1,1** — Maître d'ouvrage **1,n** | un ouvrage appartient à un seul maître d'ouvrage ; un maître d'ouvrage enregistré possède au moins un ouvrage (RG1, RG2) |
| porter_sur | Inspection **1,1** — Ouvrage **0,n** | une inspection porte sur un seul ouvrage ; un ouvrage peut être inspecté de nombreuses fois, ou jamais s'il vient d'être conçu par ARCAVÈNE (RG2, RG5) |
| rattacher | Inspection **1,1** — Affaire **0,n** | une inspection est rattachée à une seule affaire ; une affaire d'inspection en comprend de nombreuses, une affaire de conception aucune (RG3, RG5) |
| diriger | Inspection **1,1** — Ingénieur **0,n** | une inspection a un seul ingénieur responsable ; un ingénieur peut n'avoir jamais été responsable (RG6) |
| participer | Ingénieur **0,n** — Inspection **1,n** | une inspection est conduite par un ou plusieurs ingénieurs ; un ingénieur participe à de nombreuses inspections, ou à aucune (RG6) |
| affecter | Désordre **1,1** — Ouvrage **0,n** | un désordre affecte un seul ouvrage ; un ouvrage peut n'en présenter aucun (RG7) |
| classer | Désordre **1,1** — Catégorie **0,n** | un désordre relève d'une seule catégorie ; une catégorie peut n'être encore associée à aucun désordre (RG7) |
| constater (note_gravite, observation) | Inspection **0,n** — Désordre **1,n** | une inspection constate plusieurs désordres, ou aucun ; un désordre est constaté par au moins une inspection, puis revu à chaque inspection suivante, avec une note de gravité et une observation (RG8) |

Deux points demandent une justification :
- **participer et diriger** relient les mêmes entités, mais traduisent deux règles différentes : l'équipe de l'inspection (plusieurs à plusieurs) et son responsable unique, qui signe le rapport (un à plusieurs). Le responsable doit aussi figurer parmi les participants : cette règle ne se lit pas sur les cardinalités et se contrôle à la saisie ;
- **constater porte des données** : la note de gravité et l'observation ne dépendent ni du seul désordre (sa gravité change dans le temps), ni de la seule inspection (elle constate plusieurs désordres), mais du couple (désordre, inspection). C'est la règle RG8 qui impose cette association porteuse de données.

**Le modèle logique** (0,5 pt pour les règles de passage et les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (posséder, porter_sur, rattacher, diriger, affecter, classer), l'identifiant de l'entité de l'autre côté migre comme clé étrangère, obligatoire, dans la table de l'entité du côté 1,1 ;
3. une association dont les deux pattes ont une cardinalité maximale n (participer, constater) devient une table dont la clé primaire est composée des identifiants des deux entités, chacun étant aussi clé étrangère ; les attributs de l'association (note_gravite, observation) deviennent ses colonnes.

- MaitreOuvrage (<u>code_mo</u>, nom_mo, type_mo, ville)
- Ouvrage (<u>code_ouvrage</u>, nom_ouvrage, type_ouvrage, materiau, annee_construction, commune, #code_mo)
- Affaire (<u>num_affaire</u>, intitule, agence, date_ouverture)
- Ingenieur (<u>matricule</u>, nom, prenom, agence, niveau_qualification)
- Inspection (<u>num_inspection</u>, date_inspection, type_inspection, note_globale, date_remise_rapport, #code_ouvrage, #num_affaire, #matricule)
- Participation (<u>#matricule, #num_inspection</u>)
- Categorie (<u>code_categorie</u>, libelle_categorie)
- Desordre (<u>num_desordre</u>, partie_ouvrage, description, #code_ouvrage, #code_categorie)
- Constat (<u>#num_inspection, #num_desordre</u>, note_gravite, observation)

La clé étrangère #matricule de la table Inspection désigne le responsable ; les participants sont dans la table Participation. Les cardinalités minimales 1 (une inspection a au moins un participant, un désordre est constaté au moins une fois) ne se traduisent pas par une clé et se contrôlent à la saisie, comme deux règles de cohérence : le responsable figure parmi les participants, et un désordre n'est constaté que par une inspection du même ouvrage. Le numéro d'affaire est celui de GESTARC (RG3), ce qui relie enfin une inspection à son affaire et à ses heures. Le modèle physique (types, index sur #code_ouvrage et #num_desordre) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – La réponse aux besoins de M. SALANÇON*

**Les deux chemins** (0,5 pt) :
- **L'évolution de la gravité de chaque désordre** : pour un ouvrage, on retrouve ses désordres (Desordre, #code_ouvrage), puis, pour chacun, ses constats (Constat, #num_desordre), classés par date de l'inspection (Inspection, date_inspection). On lit ainsi la suite des notes de gravité et des observations : par exemple, la fissure relevée en 2021 que cite M. SALANÇON, notée 2 alors et 3 en 2027, s'aggrave ; un désordre constaté pour la première fois apparaît sans constat antérieur. La note globale de chaque inspection est conservée, ce qui donne aussi l'évolution de l'état de l'ouvrage.
- **La liste des ouvrages d'un maître d'ouvrage** : à partir du maître d'ouvrage, on retrouve ses ouvrages (Ouvrage, #code_mo), puis, pour chacun, sa dernière inspection (Inspection, #code_ouvrage, date la plus récente), qui donne la dernière note globale ; les constats de cette inspection dont la note de gravité est 3 ou 4 (Constat, puis Desordre et Categorie) donnent les désordres les plus graves, avec leur catégorie et leur emplacement. Un ouvrage jamais inspecté apparaît sans note, grâce à la cardinalité minimale nulle. C'est la base du suivi numérique promis par « ARCAVÈNE 2032 ».

**Une condition** de fiabilité parmi (0,5 pt) :
- un **code d'ouvrage unique pour toute l'entreprise** (RG2) et, avant de remplir le modèle, le **dédoublonnage des fiches existantes** : 9 600 fiches pour environ 7 000 ouvrages (annexe 2.3 A) ; sinon un maître d'ouvrage verrait un même viaduc trois fois, avec trois notes différentes ;
- des **catégories et une échelle de gravité communes**, appliquées par toutes les agences : les relevés antérieurs à 2027, notés de 1 à 3 ou de 1 à 4 avec des listes de catégories différentes, sont à convertir ou à signaler comme non comparables ;
- la **revue de chaque désordre déjà connu à chaque inspection** (RG8), avec une note, faute de quoi un désordre non revu paraîtrait stable ;
- la saisie sur tablette au moment de l'inspection, et non une ressaisie depuis le rapport.

**Réponses tolérées**
- Une seule association participer, porteuse d'un attribut « rôle » (responsable ou équipier), à la place de participer et diriger, si le candidat indique que l'unicité du responsable se contrôle à la saisie.
- Rapport traité comme une entité reliée à l'inspection par une association 1,1 — 1,1, si le candidat justifie ce choix (par exemple pour gérer des versions) ; une table de plus.
- Désordre relié au seul constat, sans association affecter avec l'ouvrage, si le candidat montre que l'ouvrage se retrouve par l'inspection.
- Cardinalité 0,n du côté du maître d'ouvrage, si le candidat pose l'hypothèse qu'un client est enregistré avant ses ouvrages.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle logique non dérivé du modèle conceptuel.
- *Note de gravité placée dans le désordre ou note globale placée dans l'ouvrage* — l'historique est perdu, ce qui est le défaut même d'OUVRASCOPE.
- *Table d'association oubliée* — participer ou constater traduite par une clé étrangère, qui ne permet qu'un ingénieur par inspection ou qu'un constat par désordre.
- *Responsable déduit de l'équipe sans règle* — le modèle ne dit plus qui signe le rapport.
- *Agence, type d'ouvrage ou matériau traités en entités* — contraire à la consigne de l'annexe 2.1.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, association porteuse de données, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 ; annexe 2.5 | notion de cours |
| Qualité des données : unicité, cohérence | méthode | F07 § 8.3 | notion de cours |

---

### 2.2 – Les dépassements d'heures (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », constats tirés du rapprochement des tableaux, appréciation critique d'une affirmation et conséquences pour la décision ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », rôle et limites des tableurs et d'un outil décisionnel, informatique décisionnelle comme démarche. Limites : aucun calcul statistique, aucun algorithme, aucune marque imposée, aucune manipulation d'outil ; aucune analyse d'écarts, aucun calcul de coût ; la fiabilité de la saisie des temps n'est pas à auditer ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.2 (définitions ; tableaux par activité, par taille, selon l'évolution de la mission, par agence et depuis 2024 ; tableurs d'agence ; positions de M. DORSANGE, de Mme BERVANCHE et de Mme ORTALIVE) ; annexe 1.1 (2 400 affaires, 620 000 heures, 30 % en dépassement, objectif de 15 %, GESTARC) ; annexe 2.5 (informatique décisionnelle).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Premier constat tiré du rapprochement d'au moins deux informations, interprété et assorti de sa conséquence | 0,5 |
| a-2 | Deuxième constat argumenté de même | 0,5 |
| a-3 | Troisième constat argumenté de même | 0,5 |
| a-4 | Affirmation de M. DORSANGE appréciée : vraie en fréquence pour les petites affaires, fausse en heures et pour l'inspection dans son ensemble ; deux dimensions non croisées par les tableaux ; prudence sur les données | 0,5 |
| a-5 | Conséquences pour la décision : agir sur les missions modifiées et les grandes affaires ; objectif compté en affaires à compléter par un indicateur en heures ; définition commune | 0,5 |
| b-1 | Tableurs d'agence appréciés : trois défauts au moins (consolidation manuelle et tardive, versions et définitions divergentes, erreurs de macros, aucune vue commune) | 0,5 |
| b-2 | Outil décisionnel recommandé comme démarche : source unique GESTARC, préparation et définitions communes, contenu par entreprise, agence et affaire avec seuils d'alerte, actualisation hebdomadaire, droits par profil | 0,5 |
| b-3 | Deux limites de l'outil, appliquées au cas | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.2 a) – Trois constats, l'affirmation de M. DORSANGE et les conséquences pour la décision*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations rapprochées, leur interprétation, la conséquence) :

1. **En heures, les dépassements se concentrent sur les grandes affaires et sur la conception.** Les affaires de plus de 500 h, soit un sixième des affaires (400 sur 2 400), font 60 % des heures de dépassement ; une affaire de cette taille en dépassement consomme en moyenne 350 h de trop, contre 15 h pour une affaire de moins de 100 h. La conception d'ouvrages neufs fait 25 % des affaires et 55 % des heures produites, mais 70 % des heures de dépassement, avec 40 % de ses affaires en dépassement. *Conséquence* : c'est sur les grandes affaires de conception que se jouent la plupart des quelque 47 000 heures perdues.
2. **Les missions modifiées sans révision du budget sont le premier foyer de dépassement, et il grandit.** Elles représentent 21 % des affaires en 2027, mais 72 % d'entre elles sont en dépassement et elles font 65 % des heures de dépassement ; quand la mission est modifiée et le budget revu avec l'accord du client, seules 15 % des affaires dépassent, moins que les missions inchangées (20 %). Depuis 2024, la part des missions modifiées sans révision est passée de 12 % à 21 %, pendant que la part des affaires en dépassement passait de 22 % à 30 %. *Conséquence* : le levier principal est la révision du budget (et de la mission facturée) dès que le client modifie sa demande ; le parallèle des deux courbes suggère un lien, sans le prouver.
3. **Les écarts entre agences existent, mais leurs tableaux de bord les masquent.** Selon GESTARC, la part des affaires en dépassement va de 24 % (agence n° 2) à 40 % (agences n° 4 et n° 6) ; or ce sont les agences les plus en dépassement dont le tableau de bord s'écarte le plus de GESTARC (agence n° 4 : 25 % contre 40 % ; n° 6 : 30 % contre 40 % ; n° 7 : 20 % contre 36 %), parce que les agences n'appliquent pas la même définition (affaires de l'année exclues à l'agence n° 1, budget revu sans accord du client, affaires terminées seules, seuil de 10 %), et deux agences ne calculent rien. *Conséquence* : aucune comparaison entre agences n'est possible sans une définition commune, appliquée à une source unique ; c'est la réponse à l'incompréhension de Mme BERVANCHE.
4. **Les petites affaires dépassent souvent, mais de peu.** Les affaires de moins de 100 h sont les plus souvent en dépassement (36 %), avec le plus fort dépassement en part du budget (30 %), mais ce dépassement représente 15 h par affaire et 10 % seulement des heures de dépassement.

**L'affirmation de M. DORSANGE** (0,5 pt) n'est que **partiellement fondée** :
- elle est **vraie en fréquence pour les petites affaires** : les affaires de moins de 100 h, aux trois quarts des affaires d'inspection, sont les plus souvent en dépassement (36 %) ;
- elle est **fausse en heures et pour l'inspection prise dans son ensemble** : l'inspection et le diagnostic sont dans la moyenne (30 % d'affaires en dépassement, contre 40 % en conception), avec un dépassement moyen de 30 h ; ils font 30 % des heures produites mais 25 % seulement des heures de dépassement ; les petites affaires ne pèsent que 10 % des heures perdues ;
- les tableaux **ne croisent pas la taille et l'activité** : on ne connaît pas le taux de dépassement des seules petites affaires d'inspection ; l'affirmation rapproche deux informations que les données ne relient pas. La retenir d'emblée serait un **biais de confirmation** (F08 § 5) ;
- **prudence** : le relevé des modifications de mission peut être incomplet ; GESTARC compare les heures au dernier budget enregistré, ce qui flatte les affaires dont le budget a été revu ; un lien entre deux chiffres n'est pas une preuve de cause.

**Ce que les constats changent pour la décision** (0,5 pt) :
- « serrer la vis sur les inspections » viserait le mauvais levier : il faut d'abord **organiser la révision du budget à chaque modification de mission** (avenant proposé au client, budget revu dans GESTARC par une personne habilitée, et non par l'agence seule comme à l'agence n° 4) et **suivre de près les grandes affaires de conception** (revue hebdomadaire des affaires de plus de 500 h) ;
- l'objectif d'« ARCAVÈNE 2032 » est compté **en nombre d'affaires** : supprimer les dépassements des seules petites affaires (360 affaires, soit 15 % des 2 400) suffirait à l'atteindre, alors qu'il resterait 90 % des heures perdues. Il faut donc le compléter par un indicateur **en heures** (heures de dépassement rapportées aux heures produites, près de 8 % aujourd'hui) ;
- une **définition commune** du dépassement (heures saisies dans GESTARC comparées au budget initial et au budget revu avec l'accord du client) est la condition de toute comparaison et de tout pilotage.

*2.2 b) – Les tableurs d'agence et l'outil décisionnel*

**L'appréciation des tableurs** (0,5 pt) : le tableur est un outil souple et maîtrisé par les agences, utile pour une analyse ponctuelle (F08 § 6), mais il ne convient pas à un suivi partagé :
- **une consolidation manuelle et tardive** : extraction mensuelle de GESTARC, copier-coller, macros, envoi au siège, quatre jours de consolidation ; les chiffres d'un mois sont connus vers le 20 du mois suivant, quand les heures sont déjà consommées ;
- **des versions et des définitions divergentes** : copies complétées à la main par les chefs de projet, neuf tableurs aux colonnes et aux définitions différentes (tableau E) ; personne ne regarde les mêmes chiffres ;
- **des erreurs non détectées** : une macro a compté deux fois les heures de l'agence n° 2, erreur découverte au comité de direction ; aucune traçabilité des calculs ;
- **aucune vue commune ni aucun croisement** : impossible de suivre une affaire chaque semaine ou de croiser la taille et l'activité, ce qui laisse sans réponse l'affirmation de M. DORSANGE.

**L'outil recommandé** (0,5 pt) : l'**informatique décisionnelle** est une démarche, et non un outil (annexe 2.5 ; F08 § 1) ; elle se traduit ici par un tableau de bord partagé des heures des affaires :
- *sources et préparation* : GESTARC, source unique des temps et des budgets, extrait automatiquement chaque semaine après la saisie des temps ; les données sont préparées dans une base de données de pilotage des affaires (un petit entrepôt), avec la **définition commune** du dépassement, inscrite dans un dictionnaire et validée par le comité de direction, et l'indication de la modification de la mission, saisie dans GESTARC et non plus dans les comptes rendus ;
- *contenu* : une page pour l'entreprise (part des affaires et part des heures en dépassement, évolution, comparaison des agences), une page par agence, une page par affaire (heures consommées et budget initial et revu) ; **alertes** dès qu'une affaire atteint un seuil (par exemple 80 % de son budget) ; filtres par activité, taille, client et modification de mission, qui permettent enfin les croisements ;
- *fréquence* : actualisation hebdomadaire, comme le demande Mme ORTALIVE ;
- *destinataires et droits* : la PDG et le comité de direction voient toutes les agences, chaque directeur d'agence et chaque chef de projet voient leurs affaires ; consultation en ligne, sans copie ;
- un outil de BI du marché ou le module décisionnel de GESTARC peut convenir : le choix se fait sur la connexion à GESTARC, l'autonomie des utilisateurs et la sécurité, aucune marque n'est attendue.

**Deux limites** parmi (0,5 pt) :
- **l'outil ne vaut que ce que valent les données** : il affiche les heures et les budgets saisis dans GESTARC ; si une modification de mission n'est pas enregistrée ou si un budget est revu sans accord du client, le tableau de bord sera faux, mais plus vite ; la qualité des données de GESTARC reste une condition, hors du champ de cette question ;
- **un outil ne fait pas une démarche** : sans définitions communes, sans propriétaire des indicateurs, sans formation des directeurs d'agence et sans revue hebdomadaire des alertes, il deviendra un tableau de plus (`JUR-D02`) ;
- **il montre des corrélations, pas des causes** : il dira quelles affaires dérapent, pas pourquoi ; l'explication reste une analyse à conduire avec les chefs de projet ;
- **des tableaux qui prolifèrent** : en libre-service, chaque agence risque de recréer ses propres pages et ses propres définitions ; une gouvernance de l'outil (qui publie, qui valide) est nécessaire ;
- **un coût et une dépendance** : abonnement ou licences, compétences à acquérir ; aucun calcul n'est attendu.

**Réponses tolérées**
- Autres constats (évolution du nombre d'affaires, structures de bâtiments les moins exposées, missions revues mieux tenues que les missions inchangées), s'ils rapprochent au moins deux informations et débouchent sur une conséquence.
- Affirmation jugée « non fondée » sans nuance, si l'argument en heures et en activité est donné.
- Tableur avancé partagé, alimenté automatiquement depuis GESTARC, retenu comme première étape, si le candidat traite la source unique, la définition commune et la fréquence hebdomadaire.
- Intégration directe des tableaux de bord dans GESTARC, si le candidat traite les mêmes conditions.

**Erreurs fréquentes**
- *Fréquence lue sans les heures* (F08 § 5, valeurs absolues et taux) — « 36 % des petites affaires dépassent, donc ce sont elles qui coûtent ».
- *Corrélation présentée comme causalité* (`ET-26`) — « les modifications de mission expliquent la hausse » sans réserve.
- *BI réduite à un outil* (`ET-05`, `JUR-D02`) — « acheter un logiciel de tableaux de bord » sans source unique, définitions ni gouvernance.
- *Analyse d'écarts budgétaires ou calcul du coût des heures perdues* — non demandés, hors programme de l'UE 5.
- *Audit de la saisie des temps* — hors de la question, qui analyse les dépassements.
- *Constat sans conséquence* (`JUR-T03`) — décrire le tableau sans dire ce qu'il implique pour la décision.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle (collecte, préparation, stockage, restitution), BI comme démarche | définitions | F08 § 1 ; annexe 2.5 | notion de cours |
| Fréquence et valeur absolue, biais de confirmation, corrélation et causalité | méthode | F08 § 5 et 7 | notion de cours |
| Tableur avancé et outils de BI : rôle, limites, critères de choix | méthode | F08 § 6 | notion de cours |

---

### 2.3 – La gouvernance des données des ouvrages (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée aux données des ouvrages confiées par les maîtres d'ouvrage ou produites par ARCAVÈNE ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) ». Limites : RGPD en principe d'après l'annexe 2.5 ; aucune analyse juridique, les contrats et les durées de conservation étant des faits donnés ; aucun droit de la propriété intellectuelle ; ni souveraineté, ni patrimoine, ni demande de valorisation par un tiers ; organisation de la gouvernance illustrative et non normative.

**Annexes mobilisées** : annexe 2.3 (données reçues et produites, doublons, qualité inégale, absence de responsable, accès, données personnelles, durées de conservation non appliquées, valorisation possible ; courriels de CORVALIÈRE Agglomération et de SORNAVIA) ; annexe 2.5 (gouvernance des données, DAMA-DMBOK, cycle de vie, RGPD) ; annexe 2.1 (code d'ouvrage unique, catégories et échelle communes) ; annexe 1.1 (comité de direction, OUVRASCOPE, troisième objectif d'« ARCAVÈNE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance stratégique définie ; principes de qualité (référentiel unique des ouvrages, catégories et échelle communes, correction à la source) et de cycle de vie (application des durées de l'annexe, restitution des documents confiés) appliqués aux faits | 0,5 |
| a-2 | Principes de conformité (règles des contrats, données personnelles en principe), de sécurité (accès par affaire) et de valorisation, appliqués aux faits | 0,5 |
| a-3 | Suite motivée aux courriels de CORVALIÈRE Agglomération (export complet en format ouvert, conservation annoncée) et de SORNAVIA (retrait, règle d'accord écrit avant toute réutilisation) | 0,5 |
| b-1 | DAMA-DMBOK présenté comme référentiel ; propriétaires et intendants des données définis et désignés chez ARCAVÈNE | 0,5 |
| b-2 | Comité de gouvernance des données (composition, fréquence, décisions) ; DSI dépositaire, place des directeurs d'agence | 0,5 |

**Réponse attendue**

La question est dense pour 2,5 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – Les principes de la gouvernance des données des ouvrages*

La **gouvernance des données** est l'ensemble des règles, des rôles et des instances par lesquels l'entreprise décide de ce que ses données doivent être (qualité), de ce qui peut en être fait (conformité, sécurité, valorisation) et de leur durée de vie (annexe 2.5 ; F07 § 8). Elle est **stratégique** chez ARCAVÈNE parce que les données des ouvrages sont, selon la directrice technique, « notre premier actif », qu'elles fondent le suivi numérique promis par « ARCAVÈNE 2032 » et que leur mauvais usage engage la confiance des maîtres d'ouvrage. Elle n'est ni un outil, ni l'affaire de la seule DSI.

**Qualité et cycle de vie** (0,5 pt) :
- un **référentiel unique des ouvrages**, avec un code commun à toute l'entreprise (question 2.1) ; les 9 600 fiches sont dédoublonnées (environ 7 000 ouvrages) avant la reprise, en fixant une fiche de référence par ouvrage ; les fiches incomplètes (année de construction absente sur 40 %) sont complétées à partir des plans reçus ;
- des **définitions communes** : liste des catégories de désordres et échelle de gravité de 2027 appliquées partout ; les relevés antérieurs sont convertis ou signalés comme non comparables ; les données sont corrigées à la source, par l'agence qui inspecte, selon des règles écrites, et non par la DSI ;
- le **cycle de vie** : appliquer les durées fixées par la direction technique (annexe 2.3), par une purge programmée et tracée : photos non retenues détruites cinq ans après le rapport, versions intermédiaires des maquettes deux ans après la fin de l'affaire ; **documents confiés par un maître d'ouvrage restitués ou détruits à la fin de l'affaire**, sauf accord écrit ; fiches, rapports et relevés archivés tant que l'ouvrage est suivi, puis trente ans. Les durées sont données ; aucune durée légale n'est à inventer.

**Conformité, sécurité et valorisation** (0,5 pt) :
- *conformité* : chaque donnée confiée porte les règles de son contrat (communication à un tiers interdite sans accord, remise des données en fin de contrat), enregistrées avec l'affaire et connues de ceux qui l'utilisent ; les **données personnelles** (noms et signatures des inspecteurs, contacts des maîtres d'ouvrage, passants et plaques lisibles sur les photos) sont traitées selon les principes du RGPD rappelés à l'annexe 2.5 : finalité déterminée, minimisation (flouter visages et plaques sur les photos qui sortent de l'entreprise), conservation limitée, sécurité ; un fichier unique des contacts remplace les fichiers d'agence ; aucune analyse juridique n'est attendue ;
- *sécurité* : accès accordés **selon l'affaire**, et non à tout salarié de l'agence ; plans protégés à la demande du gestionnaire (ouvrages ferroviaires) partagés dans un espace contrôlé, et non par la messagerie ; les mesures techniques relèvent de la politique de sécurité et ne sont pas à détailler ici ;
- *valorisation* : les relevés comparables de quarante ans d'inspections ont une valeur d'usage (connaissance du vieillissement des ouvrages, offre de suivi numérique) ; toute réutilisation hors de l'affaire (étude interne, communication commerciale) est **autorisée au préalable** par le propriétaire des données, dans le respect du contrat ; une réutilisation commerciale des données d'un client n'est jamais présumée.

**La suite à donner aux deux courriels** (0,5 pt) :
- **CORVALIÈRE Agglomération** : **accord**, puisque le contrat prévoit la remise des données. ARCAVÈNE prépare, avant décembre 2028, un export complet des fiches, des inspections, des relevés de désordres, des notes et des photos de ses 140 ponts dans un **format ouvert et documenté** (par exemple un format tabulaire décrit par un dictionnaire de données, avec les photos et les rapports liés par le code de l'ouvrage), testé avec son logiciel ; elle lui indique ce qu'elle conservera après le contrat, selon les durées de l'annexe 2.3 (fiches, rapports et relevés archivés ; documents confiés restitués). Cette demande montre l'intérêt du modèle de la question 2.1 : sans lui, seuls des PDF peuvent être remis.
- **SORNAVIA** : **retrait immédiat de la plaquette**, réponse écrite et excuses ; ARCAVÈNE lui communique les règles qu'elle applique désormais : aucune donnée, photo ou extrait de plan d'un client n'est réutilisé hors de son affaire sans l'accord écrit du client, enregistré avec l'affaire ; les photos utilisables pour la communication sont repérées dans la photothèque. La cause est un défaut de gouvernance : la directrice de l'agence n° 7 a puisé dans le serveur de l'agence « sans savoir à quel client elles se rapportaient ». La propriété des photos n'est pas à analyser.

*2.3 b) – Les rôles et les responsabilités*

**Le référentiel et les rôles de terrain** (0,5 pt) : le **DAMA-DMBOK** (DAMA International, 2e édition de 2017, révisée à partir de 2024) est un **référentiel de bonnes pratiques**, et non une norme ni un logiciel : il organise la gestion des données en onze domaines autour de la gouvernance (qualité, données de référence, sécurité, documents et contenus, métadonnées…) et en décrit les rôles (F07 § 8.2). Les rôles qui suivent sont illustratifs : leur organisation n'est pas imposée.
- **Propriétaires des données** (responsables métier d'un domaine : définitions, qualité attendue, règles d'accès, de conservation et de réutilisation) : la **directrice technique** pour le référentiel des ouvrages, les catégories de désordres et l'échelle de gravité, et pour les règles de réutilisation ; le **responsable de l'activité d'inspection** pour les inspections et les relevés de désordres ; le **directeur des agences** pour les données des affaires et des contacts des maîtres d'ouvrage.
- **Intendants des données** (ils font appliquer les règles au quotidien : contrôles de qualité, dédoublonnage, corrections, réponses aux questions) : un **référent des données d'inspection par agence**, inspecteur expérimenté, et un intendant au siège qui tient le référentiel des ouvrages et prépare les exports demandés par les maîtres d'ouvrage.
- **Directeurs d'agence et chefs de projet** : ils appliquent les règles des contrats à leurs affaires et demandent l'accord du propriétaire avant toute réutilisation.

**Le comité et la DSI** (0,5 pt) :
- *Comité de gouvernance des données* : présidé par la directrice technique ; il réunit le directeur des agences, le responsable de l'inspection, le directeur (la directrice) des systèmes d'information, la directrice administrative et financière (contrats) et, pour les données personnelles, la personne chargée de la protection des données ; il se réunit chaque trimestre, et à la demande pour une réutilisation ou une demande de maître d'ouvrage ; il adopte les définitions communes et les règles d'accès et de réutilisation, fait appliquer les durées de conservation, arbitre les doublons, valide les formats d'export, suit des indicateurs de qualité (part de fiches en double, fiches complètes) et rend compte au comité de direction.
- *DSI* : **dépositaire** technique ; elle exploite OUVRASCOPE et le futur référentiel, applique les droits décidés par les propriétaires, exécute les purges et les exports ; elle ne décide plus seule du sens ni de l'usage des données.

**Réponses tolérées**
- Délégué ou administrateur général des données (Chief Data Officer) proposé pour animer la gouvernance, s'il est présenté comme un choix d'organisation et non comme une obligation.
- Propriétaire unique (la directrice technique) pour toutes les données des ouvrages, si les intendants sont désignés par agence.
- Comité intégré au comité de direction, si ses décisions sont précisées.
- Accord sous conditions de SORNAVIA pour une réutilisation future, si le retrait et la règle d'accord écrit sont posés.

**Erreurs fréquentes**
- *Gouvernance confiée à la DSI* — la DSI est dépositaire, pas propriétaire des données des ouvrages.
- *DAMA-DMBOK présenté comme une norme ou un logiciel* (`ET-01`).
- *Analyse juridique* (propriété des photos et des plans, responsabilité contractuelle) — non demandée, exclue par l'énoncé.
- *Durée de conservation inventée ou présentée comme légale* — les durées sont données par l'annexe 2.3.
- *Stockage confondu avec archivage* — conserver tout sur les serveurs n'est pas archiver.
- *Liste de principes sans application aux faits* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : données personnelles, finalités, minimisation, conservation limitée, sécurité, en principe | `rgpd` ; F15 § 2 et 4 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de gestion des données, onze domaines, rôles | `dama_dmbok2` ; F07 § 8.2 | en vigueur |
| Propriétaire, intendant, comité, CDO | rôles illustratifs | F07 § 8.1 | notion de cours |
| Qualité, cycle de vie, valeur d'usage | définitions | F07 § 8.3, 8.4 et 8.6 | notion de cours |

---

### 2.4 – Le tableau de bord du système d'information (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », quatre indicateurs à cinq champs pour le conseil d'administration, reliés aux faits de l'annexe et aux objectifs d'« ARCAVÈNE 2032 ». Limites : pas de revue d'un tableau de bord existant ; aucun coût complet, aucune analyse d'écarts, aucun calcul actualisé.

**Annexes mobilisées** : annexe 2.4 (demande du conseil d'administration ; licences et relevé d'un éditeur ; demandes d'assistance non enregistrées ; interruptions des serveurs de calcul ; projets en retard ; aucun maître d'ouvrage en ligne ; enquête de satisfaction ; position d'un administrateur) ; annexe 1.1 (3 M€ de dépenses du SI, objectifs d'« ARCAVÈNE 2032 ») ; annexe 2.2 (projet de suivi partagé des heures).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Un indicateur de contribution aux objectifs (« ce que rapporte ») avec ses cinq champs, relié à un fait de l'annexe | 0,5 |
| 2 | Un indicateur de performance opérationnelle (disponibilité des serveurs de calcul ou équivalent) avec ses cinq champs | 0,5 |
| 3 | Un indicateur de risque (projets dans les délais ou équivalent) avec ses cinq champs | 0,5 |
| 4 | Un indicateur de coût (taux d'utilisation des licences ou équivalent) avec ses cinq champs, cible reliée au relevé de l'annexe | 0,5 |

**Réponse attendue**

Un **tableau de bord** réunit un petit nombre d'indicateurs reliés aux objectifs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe, pour décider et non pour décrire (F09 § 4 ; F08 § 3). Celui du conseil d'administration répond à sa demande (« voir en une page ce que rapporte, ce que coûte et ce que risque l'informatique ») en équilibrant **performance**, **risques** et **coûts**, sur les axes du tableau de bord prospectif. Quatre indicateurs (0,5 pt chacun) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des maîtres d'ouvrage clients qui suivent leurs ouvrages en ligne** (ce que rapporte l'informatique) | maîtres d'ouvrage ayant accès en ligne aux fiches, aux rapports et aux désordres de leurs ouvrages / maîtres d'ouvrage dont ARCAVÈNE a inspecté au moins un ouvrage dans les trois dernières années × 100 | référentiel des ouvrages et des inspections (OUVRASCOPE) ; comptes d'accès des maîtres d'ouvrage | trimestrielle | 0 % aujourd'hui ; au moins 30 % fin 2029, 100 % en 2032 (troisième objectif d'« ARCAVÈNE 2032 ») | client |
| **Taux de disponibilité des serveurs de calcul** (performance) | heures de fonctionnement des deux serveurs / heures de service prévues (24 h sur 24, 7 jours sur 7, hors maintenance programmée) × 100 | outil de supervision des serveurs, à installer ; journal des interruptions | mensuelle, présentée chaque trimestre | au moins 99,5 % chaque mois et aucune interruption de plus de 4 h (deux jours d'arrêt en novembre 2027, une offre décalée) | processus |
| **Part des projets du SI qui respectent leur calendrier** (risque) | projets du portefeuille dont le dernier jalon prévu a été tenu à moins d'un mois près / projets en cours × 100 | fiche mensuelle de suivi de chaque projet, consolidée par la DSI | mensuelle, présentée chaque trimestre | au moins 80 % fin 2028, contre quatre projets sur sept aujourd'hui ; chaque retard présenté avec ses conséquences et un plan d'action | processus |
| **Taux d'utilisation des licences de calcul et de maquette numérique** (coût) | licences ouvertes au moins une fois au cours des trois derniers mois / licences détenues × 100, par logiciel | journaux des serveurs de licences et relevés des éditeurs ; inventaire des licences tenu par la DSI | mensuelle, présentée chaque trimestre | au moins 90 % fin 2029, contre environ 70 % chez l'éditeur relevé en mars 2028 ; licences inutilisées depuis trois mois rendues ou réaffectées | financier |

Ces indicateurs se lisent ensemble, sur une page : pour chacun, la valeur, la cible, la tendance et un commentaire avec la décision proposée. Les licences pèsent près de la moitié des 3 M€ : leur taux d'utilisation dit si l'informatique « coûte ce qu'elle doit coûter », sans calcul de coût complet. Plusieurs indicateurs supposent d'abord de **mesurer** (supervision des serveurs, enregistrement des demandes d'assistance, fiche de suivi des projets) : la première présentation au conseil peut indiquer « mesure en cours » et la date de la première valeur. Chaque indicateur a un **responsable** (DSI, directrice technique pour le suivi en ligne) et une **action** prévue en cas d'écart à la cible.

**Réponses tolérées**
- Délai moyen de résolution des demandes d'assistance, ou nombre d'incidents bloquants, comme indicateur de performance ou de risque, s'il porte ses cinq champs et prévoit l'enregistrement des demandes (aujourd'hui 300 par mois non enregistrées).
- Taux de satisfaction des utilisateurs (52 % en 2027) comme indicateur de contribution, axe client, avec une cible.
- Part des affaires suivies chaque semaine dans le tableau de bord partagé des heures (question 2.2) comme indicateur de contribution au deuxième objectif.
- Coût des licences par ingénieur ou part des dépenses du SI dans le chiffre d'affaires comme indicateur de coût, s'il est assorti d'une cible et lu sans calcul de coût complet.
- Axe « apprentissage » pour les projets, s'il est justifié.

**Erreurs fréquentes**
- *Indicateurs génériques ou sans cible ni source* (`ET-18`, `JUR-A02`) — « qualité de l'informatique » sans formule.
- *Tableau de bord réduit aux coûts ou aux indicateurs techniques* — il doit équilibrer contribution, performance, risques et coûts (`ET-18`).
- *Coût complet, coûts cachés ou retour sur investissement chiffré* — non demandés.
- *Analyse d'écarts ou procédure budgétaire* — hors programme de l'UE 5.
- *Trop d'indicateurs pour une page* — le conseil a demandé une page.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord, indicateur à cinq champs, axes du tableau de bord prospectif | définitions et méthode | F09 § 4 ; F08 § 3 | notion de cours |
| Disponibilité, projets, coûts des licences | exemples d'indicateurs | F09 § 4.2 | notion de cours |
