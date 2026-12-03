# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 77 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 1, données de référence ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie ; § 8.6, valeur des données et pseudonymisation), F08 décisionnel et visualisation (§ 2, méthodes d'analyse ; § 3, indicateurs ; § 4, qualité d'un extrait ; § 5, représentations et biais), F09 performance du SI (§ 4, tableau de bord et indicateurs à cinq champs ; § 4.3, revue et amélioration continue), F15 RGPD opérationnel (§ 1, DPO ; § 2, registre des traitements ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle logique exécuté, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les séjours et les mouvements des patients | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 Les identités des patients | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes | 1,5 |
| 2.3 Le passage aux urgences | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.4 La gouvernance des données des patients | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2,5 |
| 2.5 Le pilotage du programme de télésurveillance | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) ; `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2,5 |
| **Dossier 2 – Organiser, analyser et gouverner les données des patients, et piloter la télésurveillance** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, données de référence, méthodes d'analyse descriptive, exploratoire et prédictive, choix d'une représentation, gouvernance des données et ses rôles, DAMA-DMBOK, principes du RGPD, cycle de vie, indicateur à cinq champs, amélioration continue) environ 3,25 points (les items 2.1-1 et 2.1-4, l'item 2.3 a-1, et la moitié des items 2.2-2, 2.3 c-1, 2.4 a-1, 2.4 b-1, 2.4 b-2, 2.5 a-1 et 2.5 b-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,75 points, soit 75 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les séjours et les mouvements des patients (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (neuf entités, onze associations hiérarchiques, dont une à cardinalité 0,1 qui donne une clé étrangère facultative et une association 0,1 – 1,1 qui donne une clé étrangère unique), puis usage du modèle pour répondre à deux besoins de pilotage. Aucune requête ; modèle physique seulement nommé ; ni mode d'entrée ou de sortie, ni spécialité, ni programme, ni type d'unité ou de lit en entités.

**Annexes mobilisées** : annexe 2.1 (besoins de Mme PEYROLADE ; règles de gestion RG1 à RG8) ; annexe 1.1 (trois sites, 620 lits et places répartis en 330, 170 et 120, 41 000 séjours, télésurveillance) ; annexe 2.3 A (lits déclarés par téléphone à 9 h et à 15 h, attente d'un lit d'aval).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Neuf entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG8, sans attribut répété ni calculé ; modes d'entrée et de sortie dans le séjour, état dans le lit, début et fin dans le mouvement | 0,5 |
| 2 | Associations hiérarchiques de structure et de séjour (situer, appartenir, compter, rattacher, concerner, se dérouler, avoir pour responsable, comprendre, avoir lieu dans) avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles | 0,5 |
| 3 | Association occuper (mouvement 0,1, lit 0,n) et association donner lieu (inscription 1,1, séjour 0,1), avec leurs cardinalités ; unité portée par le mouvement et non déduite du lit | 0,5 |
| 4 | Règles de passage énoncées ; modèle logique de neuf tables : clés primaires, clés étrangères (#), #code_lit facultative dans Mouvement, #num_sejour unique dans Inscription | 0,5 |
| b | Chemin des lits disponibles (lits ouverts de l'unité sans mouvement en cours) et de la durée de séjour par service (par le médecin responsable ou par les mouvements) ; une condition de fiabilité | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations de structure et de séjour, 0,5 pt pour les associations occuper et donner lieu) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Patient** (<u>num_patient</u>, nom_naissance, prenom, date_naissance, sexe, commune_residence) (RG1) ;
- **Site** (<u>code_site</u>, nom_site, ville) (RG2) ;
- **Service** (<u>code_service</u>, libelle_service) (RG2) ;
- **Unité** (<u>code_unite</u>, libelle_unite, type_unite) (RG3) ;
- **Lit** (<u>code_lit</u>, numero_chambre, type_lit, etat_lit) (RG4) ;
- **Médecin** (<u>matricule</u>, nom, prenom, specialite) (RG5) ;
- **Séjour** (<u>num_sejour</u>, date_heure_entree, mode_entree, date_heure_sortie, mode_sortie) (RG6) ;
- **Mouvement** (<u>num_mouvement</u>, date_heure_debut, date_heure_fin) (RG7) ;
- **Inscription** en télésurveillance (<u>num_inscription</u>, programme, date_inclusion, date_fin, motif_fin) (RG8).

Quatre choix font la qualité du modèle :
- le **mouvement** est le pivot de la gestion des lits : c'est lui qui dit où se trouve un patient, depuis quand et jusqu'à quand ; un séjour sans mouvements ne dirait pas dans quelles unités le patient est passé ;
- le **service n'est pas relié au site** : un service peut avoir des unités sur plusieurs sites (RG2) ; c'est l'unité qui porte à la fois son service et son site ;
- le mouvement est relié **à l'unité et au lit**, et non au seul lit : un patient en fauteuil ou en surnombre est bien dans une unité sans occuper de lit (RG7) ; quand un lit est occupé, il doit appartenir à l'unité du mouvement, règle à contrôler à la saisie ;
- les **durées ne sont pas stockées** : la durée d'un séjour ou d'un mouvement se déduit des dates et heures d'entrée et de sortie, de début et de fin ; de même, l'âge se déduit de la date de naissance.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| appartenir | Unité **1,1** — Service **1,n** | une unité appartient à un seul service ; un service compte au moins une unité (RG3) |
| situer | Unité **1,1** — Site **1,n** | une unité se trouve sur un seul site ; un site compte au moins une unité (RG3) |
| compter | Lit **1,1** — Unité **1,n** | un lit appartient à une seule unité ; une unité compte au moins un lit (RG4) |
| rattacher | Médecin **1,1** — Service **1,n** | un médecin est rattaché à un seul service ; un service compte au moins un médecin (RG5) |
| concerner | Séjour **1,1** — Patient **0,n** | un séjour concerne un seul patient ; un patient peut avoir plusieurs séjours, ou aucun s'il n'est venu qu'en consultation (RG1, RG6) |
| se_derouler | Séjour **1,1** — Site **1,n** | un séjour se déroule sur un seul site ; un site accueille de nombreux séjours (RG6) |
| avoir_pour_responsable | Séjour **1,1** — Médecin **0,n** | un séjour a un seul médecin responsable ; un anesthésiste ou un radiologue peut n'être responsable d'aucun séjour (RG6) |
| comprendre | Mouvement **1,1** — Séjour **1,n** | un mouvement appartient à un seul séjour ; un séjour comprend au moins un mouvement (RG7) |
| avoir_lieu_dans | Mouvement **1,1** — Unité **0,n** | un mouvement se déroule dans une seule unité ; une unité nouvellement ouverte peut n'en avoir aucun (RG7) |
| occuper | Mouvement **0,1** — Lit **0,n** | un mouvement occupe au plus un lit ; un lit peut avoir été occupé par de nombreux mouvements, ou par aucun (RG7) |
| donner_lieu | Inscription **1,1** — Séjour **0,1** | une inscription est décidée au cours d'un seul séjour ; un séjour donne lieu à une inscription au plus, le plus souvent à aucune (RG8) |

**Le modèle logique** (0,5 pt pour les règles et les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1, l'identifiant de l'entité de l'autre côté migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est obligatoire si la cardinalité est 1,1, facultative (valeur nulle admise) si elle est 0,1 : c'est le cas de #code_lit dans Mouvement ;
3. pour l'association donner_lieu, dont les deux pattes ont une cardinalité maximale 1, la clé étrangère est placée du côté 1,1, dans Inscription, et déclarée unique : un séjour ne peut donner lieu qu'à une inscription. Aucune association n'a deux cardinalités maximales n : aucune table d'association n'est créée.

- Patient (<u>num_patient</u>, nom_naissance, prenom, date_naissance, sexe, commune_residence)
- Site (<u>code_site</u>, nom_site, ville)
- Service (<u>code_service</u>, libelle_service)
- Unite (<u>code_unite</u>, libelle_unite, type_unite, #code_service, #code_site)
- Lit (<u>code_lit</u>, numero_chambre, type_lit, etat_lit, #code_unite)
- Medecin (<u>matricule</u>, nom, prenom, specialite, #code_service)
- Sejour (<u>num_sejour</u>, date_heure_entree, mode_entree, date_heure_sortie, mode_sortie, #num_patient, #code_site, #matricule)
- Mouvement (<u>num_mouvement</u>, date_heure_debut, date_heure_fin, #num_sejour, #code_unite, #code_lit)
- Inscription (<u>num_inscription</u>, programme, date_inclusion, date_fin, motif_fin, #num_sejour)

Les cardinalités minimales 1 (un séjour comprend au moins un mouvement, une unité compte au moins un lit) ne se traduisent pas par une clé : elles se contrôlent à la saisie, comme la règle « le lit occupé appartient à l'unité du mouvement » et la règle « l'unité d'un mouvement se trouve sur le site du séjour ». Le modèle physique (types, index sur #code_lit et #code_unite dans Mouvement, sollicités à chaque recherche d'un lit libre) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – La réponse aux besoins de Mme PEYROLADE*

**Les deux chemins** (0,5 pt avec la condition) :
- **Lits disponibles en temps réel** : un lit est disponible s'il est ouvert (Lit, etat_lit) et si aucun mouvement en cours ne l'occupe, c'est-à-dire aucun mouvement qui le référence (#code_lit) et dont la date_heure_fin est vide. On compte ces lits par unité (Lit, #code_unite), puis par site (Unite, #code_site), et l'on peut les filtrer par service (Unite, #code_service) ou par type de lit. Les patients en fauteuil ou en surnombre apparaissent aussi : ce sont les mouvements en cours sans lit, qui signalent une unité saturée.
- **Durées de séjour par service** : deux lectures, à distinguer et à nommer. La **durée du séjour** (date_heure_sortie − date_heure_entree) se rattache au service du médecin responsable (Sejour, #matricule, puis Medecin, #code_service). La **durée de présence dans un service** se calcule à partir des mouvements : chaque mouvement donne une durée (fin − début), rattachée au service de son unité (Mouvement, #code_unite, puis Unite, #code_service) ; c'est la seule lecture juste pour un patient passé par la chirurgie puis par la médecine. Les deux se suivent par site, par mode d'entrée (part des entrées par les urgences) et par âge du patient.

**Une condition** de fiabilité parmi :
- les **mouvements enregistrés au moment où ils se produisent**, et non en fin de journée : une sortie saisie le soir laisse un lit occupé tout l'après-midi, alors que 60 % des sorties de médecine ont lieu après 15 h (annexe 2.3 A) ; c'est la condition qui remplace les appels de 9 h et de 15 h ;
- l'**état des lits à jour** : un lit fermé (travaux, manque de personnel) doit l'être aussi dans la base, sinon il apparaît libre ;
- une **identité unique par patient** : un patient enregistré sous deux numéros paraît avoir deux séjours (annexe 2.2) ;
- un **seul enregistrement pour les trois sites**, dans une application commune, au lieu de trois tableurs.

**Réponses tolérées**
- Service relié au site par une association plusieurs à plusieurs (« un service est présent sur un ou plusieurs sites »), en plus du lien par l'unité, si le candidat le justifie ; une table de plus.
- Mouvement relié au seul lit, avec une cardinalité 1,1, si le candidat pose l'hypothèse qu'un patient occupe toujours un lit ou une place ; la règle sur les patients en fauteuil est alors perdue (pénalité légère).
- Inscription reliée au patient plutôt qu'au séjour, si le candidat indique de quel séjour elle provient ou justifie le choix.
- Durées stockées dans le séjour ou le mouvement, si elles sont signalées comme calculées.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle logique non dérivé du modèle conceptuel.
- *Séjour relié directement au lit* — un séjour comprend plusieurs mouvements, donc plusieurs lits : la disponibilité d'un lit ne peut plus être connue.
- *Service relié au seul site* — un service présent sur deux sites devrait être créé deux fois.
- *Clé étrangère #code_lit déclarée obligatoire* — elle empêcherait d'enregistrer un patient installé en fauteuil.
- *Clé étrangère de l'inscription placée dans le séjour* — elle serait presque toujours vide ; la placer dans Inscription, unique, est plus juste.
- *Mode d'entrée ou spécialité traités en entités* — contraire à la consigne de l'annexe 2.1.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Clé étrangère facultative et association un-à-un | méthode | F07 § 3 et 4 | notion de cours |

---

### 2.2 – Les identités des patients (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », appliquée aux données d'identité des patients : défauts d'organisation, référentiel unique de données de référence, règles de création et de rapprochement, circulation vers les applications. Limites : aucun identifiant national, aucune réglementation de l'identité des patients, aucun fonctionnement technique des échanges ; pas de dictionnaire de données ni d'indicateurs de qualité détaillés.

**Annexes mobilisées** : annexe 2.2 (510 000 identités pour 260 000 habitants, échantillon de Lisseval, 4 % de doublons à Bramonde, applications alimentées par ressaisie, fusions non propagées, règles de saisie divergentes, 2 000 identités provisoires, 150 fusions par mois, 40 résultats rattachés à un autre patient, reprise prévue en 2028, projet de la DSI) ; annexe 2.6 (données de référence) ; annexe 1.1 (deux dossiers patients, trois logiciels de rendez-vous et d'admission, logiciels communs du laboratoire et de l'imagerie, plateforme DOMIVEILLE, logiciel unique en recette).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois défauts d'organisation tirés de l'annexe 2.2, chacun avec sa conséquence (sécurité des soins, double travail, données fausses pour le pilotage) | 0,5 |
| 2 | Référentiel unique des identités défini comme gestion de données de référence et appliqué : seule source, identifiant unique non signifiant, responsable désigné, traitement des doublons existants avant la reprise | 0,5 |
| 3 | Règles de création et de rapprochement (recherche avant création, traits obligatoires et format commun, pièce d'identité, identité provisoire, fusion validée) et circulation vers toutes les applications, fusions comprises | 0,5 |

**Réponse attendue**

**Trois défauts** (0,5 pt) parmi :
1. **Trois sources d'identités sans lien** : chaque site crée ses patients dans son logiciel, avec sa propre numérotation ; 510 000 identités pour un bassin de 260 000 habitants, 300 des 1 000 identités de l'échantillon de Lisseval déjà présentes à Bramonde sous un autre numéro. *Conséquence* : un patient suivi dans deux sites a deux dossiers ; ses antécédents et ses résultats ne le suivent pas ; aucun chiffre de patients n'est fiable.
2. **Aucune règle commune de création** : nom d'usage à Bramonde, nom de naissance ailleurs ; accents, tirets et prénoms composés variables ; jour et mois inversés ; pièce d'identité demandée à Bramonde seulement ; identités provisoires jamais rapprochées (2 000 en 2026). *Conséquence* : doublons (4 % à Bramonde) et homonymes confondus, donc 40 résultats de laboratoire rattachés à un autre patient en 2027 et deux examens refaits : un risque pour la sécurité des soins.
3. **Une circulation partielle, par ressaisie, sans propagation des fusions** : laboratoire et imagerie recréent les identités des autres sites ; bloc opératoire et DOMIVEILLE sont alimentés par ressaisie ; une fusion faite au bureau des admissions n'est reportée nulle part. *Conséquence* : une identité corrigée dans un logiciel reste fausse dans les autres, et 150 fusions manuelles par mois ne règlent rien en aval.
4. **Personne n'est responsable de l'identité** : « personne ne nous a jamais dit ce qu'est une identité correcte ni qui décide de fusionner ». *Conséquence* : chaque agent décide seul, et les doublons se transporteront dans le logiciel unique en 2028.

**L'organisation cible** (0,5 pt pour le référentiel, 0,5 pt pour les règles et la circulation) :
- **Un référentiel unique des identités** : les identités sont des **données de référence**, partagées par toutes les applications ; elles se gèrent une seule fois, dans un référentiel unique qui les diffuse (annexe 2.6 ; F07 § 1, gestion des données de référence, en anglais *Master Data Management*, à écrire en toutes lettres). Chaque patient y reçoit un **identifiant unique pour les trois sites**, non signifiant (il ne contient ni le site, ni la date de naissance) et stable (il ne change pas quand le nom change) ; les anciens numéros des trois logiciels y sont conservés comme correspondances. Le référentiel est la **seule source** : aucune application ne crée plus d'identité elle-même.
- **Un responsable** : la direction du numérique et des parcours des patients en est propriétaire (définition d'une identité correcte, règles, arbitrages) ; une cellule de gestion des identités, rattachée aux bureaux des admissions des trois sites, en est gestionnaire au quotidien (recherche des doublons, fusions, rapprochement des identités provisoires).
- **Le traitement de l'existant, avant la reprise de 2028** : rapprocher les 510 000 identités des trois logiciels selon les règles ci-dessous, fusionner les doublons certains, faire valider par la cellule les cas douteux ; ne reprendre dans le logiciel unique que des identités dédoublonnées, faute de quoi la reprise importerait les doublons.
- **Des règles de création** : rechercher le patient avant toute création (sur le nom de naissance, le prénom, la date de naissance et le sexe) ; traits obligatoires et format commun (nom de naissance toujours saisi, nom d'usage à part ; règles écrites pour les accents, les tirets, les prénoms composés ; date contrôlée) ; pièce d'identité demandée dans les trois sites ; identité provisoire signalée comme telle, à rapprocher de la vraie fiche dans un délai fixé (par exemple avant la sortie du patient).
- **Des règles de rapprochement** : un traitement régulier propose les doublons probables (mêmes traits, ou traits voisins : jour et mois inversés, nom d'usage et nom de naissance) ; la fusion est **décidée par la cellule**, jamais automatiquement pour les homonymes ; chaque fusion est tracée et réversible.
- **La circulation** : le référentiel diffuse chaque création, chaque modification et **chaque fusion** à toutes les applications (logiciel unique de rendez-vous et d'admission, deux dossiers patients, laboratoire, imagerie, bloc opératoire, plateforme de télésurveillance), automatiquement, sans ressaisie ; une application qui reçoit une fusion rattache les résultats et les documents à l'identité conservée. Le fonctionnement technique des échanges n'est pas à détailler.

**Réponses tolérées**
- Référentiel porté par le futur logiciel unique de rendez-vous et d'admission, plutôt que par un référentiel distinct, si le candidat prévoit le traitement des doublons avant la reprise et la diffusion aux autres applications.
- Propriétaire placé auprès de la direction des soins ou du président de la CME, si le choix est justifié.
- Indicateurs de qualité des identités (part de doublons, identités provisoires non rapprochées), en complément, sans bonus.

**Erreurs fréquentes**
- *Référentiel réduit à un outil* (`JUR-T03`) — « acheter un logiciel d'identités » sans règles, sans responsable ni traitement des doublons.
- *Fusion automatique de toutes les identités proches* — elle confondrait des homonymes, l'erreur même qui a rattaché des résultats à un autre patient.
- *Identifiant signifiant* — un numéro qui contient le site ou la date de naissance devrait changer avec eux.
- *Identifiant national ou réglementation de l'identité des patients* — hors du sujet, exclus par l'énoncé.
- *Gestion des données de référence confondue avec la gestion des terminaux mobiles* (`ET-13`) — le sigle doit être écrit en toutes lettres.
- *Interopérabilité seulement technique* (`ET-36`) — oublier la propagation des fusions et les responsabilités.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données de référence et référentiel unique | définitions | F07 § 1 et 6.2 ; annexe 2.6 | notion de cours |
| Qualité des données : unicité, exactitude, correction à la source | méthode | F07 § 8.3 ; F08 § 4 | notion de cours |
| Propriétaire et gestionnaire des données | rôles | F07 § 8.1 | notion de cours |

---

### 2.3 – Le passage aux urgences (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », choix justifié de la méthode adaptée à une question de décision ; `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », constats tirés du rapprochement des tableaux et appréciation critique d'une affirmation ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun algorithme, aucune approche prédictive construite ; aucun choix d'outil décisionnel ; aucune expertise médicale ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.3 (note du chef des urgences : lits déclarés à 9 h et à 15 h, sorties après 15 h, week-end, transferts vers Lisseval et Châtelvigne, 3 000 nuits sur un brancard, limites des données ; tableau des durées par heure d'arrivée, jour, âge et orientation ; décomposition de la durée moyenne ; position de M. MARQUENOT) ; annexe 1.1 (48 000 passages, objectif de « Parcours 2032 » : durée moyenne réduite d'un tiers) ; annexe 2.1 (gestion des lits par tableurs et téléphone).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyses descriptive, exploratoire et prédictive distinguées par leur objet | 0,5 |
| a-2 | Analyse exploratoire choisie, adossée à la description, et justifiée par la question (« pourquoi ») et par les données disponibles ; prédictive écartée pour ce besoin, utile ensuite | 0,5 |
| b-1 | Premier constat tiré du rapprochement d'au moins deux informations et interprété | 0,5 |
| b-2 | Deuxième constat argumenté de même | 0,5 |
| b-3 | Troisième constat argumenté de même | 0,5 |
| b-4 | Affirmation de M. MARQUENOT appréciée : non fondée par les données (premier examen la nuit aussi court que le matin, temps perdu à attendre un lit), limites des données, piste de décision | 0,5 |
| c-1 | Représentation choisie et justifiée (barres empilées décomposant la durée moyenne par étape et par groupe de patients, repère de l'objectif de 4 h) | 0,5 |
| c-2 | Diagnostic en cinq lignes au plus, chiffré et relié à « Parcours 2032 » | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – La méthode d'analyse*

**Trois méthodes** (0,5 pt) (F08 § 2) :
- l'**analyse descriptive** dit ce qui s'est passé : totaux, moyennes, répartitions, évolutions, écart à une cible (la durée moyenne de 6 h, la part des passages de plus de 4 h) ; c'est le niveau du tableau de bord ;
- l'**analyse exploratoire** cherche à comprendre pourquoi : elle croise les données selon plusieurs axes, compare des groupes, repère des profils, des valeurs extrêmes et des motifs inattendus, pour formuler des explications à vérifier ;
- l'**analyse prédictive** estime ce qui va se passer à partir des données passées : prévision des arrivées, des besoins en lits, score de risque ; elle suppose des données fiables et suffisamment longues, et l'on en interprète les résultats sans construire le modèle à l'examen.

**Le choix** (0,5 pt) : M. MARQUENOT demande **pourquoi** les passages sont longs : c'est une question d'explication, à laquelle répond une **analyse exploratoire**, adossée à une description préalable. La moyenne globale ne suffit pas (description seule) : il faut rapprocher les durées de l'heure d'arrivée, du jour, de l'âge, de l'orientation et des étapes du passage pour voir où le temps se perd, puis rapprocher ces durées des données des lits. Les données le permettent en partie : le logiciel des urgences et les tableurs des lits fournissent ces axes, mais ils ne sont pas reliés et l'heure de départ est saisie par lots, ce qui oblige à présenter les explications comme des hypothèses. L'**analyse prédictive** ne répond pas à la question posée (elle prévoit sans expliquer) ; elle deviendra utile ensuite, pour prévoir chaque matin le nombre de lits d'aval nécessaires, une fois les mouvements enregistrés en temps réel (question 2.1).

*2.3 b) – Trois constats et l'affirmation de M. MARQUENOT*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations rapprochées, leur interprétation, la conséquence) :

1. **Une minorité de passages très longs tire la moyenne : ceux des patients hospitalisés.** La durée moyenne (6 h) est le double de la médiane (3 h) : la moitié des passages dure moins de 3 h, mais une minorité dure beaucoup plus. Les patients hospitalisés font 22 % des passages, mais 48 % des heures passées aux urgences : 13 h en moyenne, dont **7 h d'attente d'un lit d'aval** une fois la décision prise, contre 4 h pour un retour à domicile. *Conséquence* : c'est l'aval, et non l'accueil, qui allonge le plus la durée moyenne.
2. **Les patients de 75 ans et plus concentrent les passages longs, parce qu'ils sont souvent hospitalisés.** Ils font 20 % des passages, mais restent 10 h en moyenne (7 h en médiane), et 70 % d'entre eux restent plus de 4 h ; la moitié est hospitalisée, contre 15 % des moins de 75 ans : ils représentent ainsi près de la moitié des patients hospitalisés. *Conséquence* : les lits de médecine et de médecine gériatrique, à Lisseval et à Châtelvigne, et le transfert en ambulance entre sites, sont au cœur du problème.
3. **Le temps se perd quand les lits ne se libèrent pas : l'après-midi, le soir et le week-end.** Les passages commencés entre 14 h et 20 h sont les plus longs (7 h, 50 % de plus de 4 h) ; ceux du samedi et du dimanche durent 8 h, contre 5 h en semaine, et l'attente d'un lit y passe de 4 h à 15 h. Or 60 % des sorties de médecine ont lieu après 15 h, peu de sorties sont organisées le week-end, et les lits libres ne sont connus qu'à 9 h et à 15 h. *Conséquence* : avancer les sorties dans la journée, organiser des sorties le week-end et connaître les lits en temps réel (question 2.1) sont les leviers les plus directs.
4. **L'attente avant le premier examen médical est courte et peu variable.** Elle va de 60 à 80 min selon l'heure d'arrivée, et 1 h 10 pour les retours à domicile : c'est une part modeste des 6 h. Les plus longues attentes de ce type sont l'après-midi (80 min), pas la nuit (60 min).

**L'affirmation de M. MARQUENOT** (0,5 pt) n'est pas fondée par les données :
- la **nuit n'est pas le moment critique de l'accueil** : les patients arrivés de 20 h à 8 h attendent le premier examen médical 60 min en moyenne, comme le matin et moins que l'après-midi (80 min) ; leur durée moyenne (6 h) est celle de l'ensemble, et 40 % de leurs passages dépassent 4 h, contre 50 % l'après-midi ;
- quand un passage de nuit est long, c'est surtout parce que le patient hospitalisé **attend les sorties de la journée suivante** (3 000 nuits sur un brancard) : un médecin de plus n'y changerait rien ;
- même s'il supprimait toute l'attente du premier examen la nuit, ce qui est irréaliste, il ne réduirait la durée moyenne que d'environ un quart d'heure (25 % des passages × 1 h), très loin des 2 h que demande « Parcours 2032 » (de 6 h à 4 h) ; à l'inverse, supprimer l'attente d'un lit d'aval la ramènerait vers 4 h 30 ;
- **prudence** : les données ont des limites (heure de départ saisie par lots, tableurs des lits non reliés aux urgences, gravité non enregistrée, aucune donnée sur l'effectif présent la nuit) ; les écarts sont assez nets pour écarter l'explication par la nuit, pas pour mesurer précisément l'effet de chaque levier. Croire d'emblée à la cause qu'on avait en tête est un **biais de confirmation** ; un lien entre deux chiffres n'est pas une preuve de cause (F08 § 5).

Conclusion : avant de recruter un médecin de nuit, agir sur l'aval (sorties plus tôt et le week-end, lits connus en temps réel, place des patients âgés), et mesurer de façon fiable les étapes du passage pour vérifier l'effet de ces mesures.

*2.3 c) – La représentation et le diagnostic*

**La représentation** (0,5 pt) : des **barres horizontales empilées** qui décomposent la durée moyenne de passage en étapes (attente avant le premier examen médical, examens et soins, attente d'un lit d'aval), une barre par groupe de patients (retour à domicile, hospitalisation ; éventuellement moins de 75 ans et 75 ans et plus, semaine et week-end), avec une **ligne verticale à 4 h**, l'objectif de « Parcours 2032 ». Elles montrent d'un coup d'œil où se perd le temps : le segment « attente d'un lit » des patients hospitalisés est le plus long, et le segment « premier examen » est court partout. Une note donne les limites des données. Une **carte de chaleur** croisant l'heure d'arrivée et le jour, colorée selon la durée moyenne ou la part des passages de plus de 4 h, est un complément acceptable. À éviter : la seule durée moyenne (elle masque l'écart avec la médiane), un secteur, de la 3D, un axe tronqué.

**Le diagnostic** (0,5 pt, cinq lignes au plus) :

<!-- note -->
En 2026, un passage aux urgences dure 6 h en moyenne, mais 3 h en médiane : la moyenne est tirée par les 22 % de patients hospitalisés (13 h, dont 7 h à attendre un lit d'aval, 15 h le week-end), souvent âgés de 75 ans et plus. L'attente du premier examen médical est courte, y compris la nuit (60 min). Le levier est l'aval : sorties plus tôt et le week-end, lits connus en temps réel, place des patients âgés.
<!-- /note -->

**Réponses tolérées**
- Analyse descriptive retenue comme méthode, si le candidat la prolonge par des croisements qui relèvent en fait de l'exploration et en tire des explications.
- Analyse diagnostique, ou descriptive puis exploratoire, nommée comme une étape distincte, si l'explication est recherchée.
- Autres constats (attente de 60 min seulement pour les hospitalisés, transferts en ambulance vers les autres sites, nuits sur un brancard), s'ils rapprochent au moins deux informations de l'annexe et débouchent sur une conséquence.
- Appréciation nuancée (un médecin de plus la nuit pourrait réduire un peu l'attente, mais n'est pas le levier principal), si elle s'appuie sur les chiffres.
- Barres groupées ou tableau à mise en forme conditionnelle, si le choix est justifié par le message.

**Erreurs fréquentes**
- *Analyse prédictive choisie pour expliquer* — prévoir les arrivées ne dit pas pourquoi les passages sont longs.
- *Moyenne lue sans la médiane ni les sous-groupes* (`JUR-D06`) — « 6 h pour tous les patients ».
- *Corrélation présentée comme causalité* (`ET-26`) — « les patients âgés allongent les passages » sans voir que leur hospitalisation, donc l'attente d'un lit, explique l'essentiel de l'écart.
- *Expertise médicale* — juger des soins, de la gravité ou des effectifs médicaux nécessaires : non demandé.
- *Calcul statistique, prévision ou algorithme* (`JUR-T07`) — non demandés.
- *Constat sans conséquence* (`JUR-T03`) — décrire le tableau sans dire ce qu'il implique pour la décision.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 | notion de cours |
| Choix d'une représentation, moyenne et sous-groupes, biais de confirmation, corrélation et causalité | méthode | F08 § 5 | notion de cours |
| Données passées extrapolées avec prudence | méthode | F08 § 5 et 7 | notion de cours |

---

### 2.4 – La gouvernance des données des patients (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée aux données de santé dispersées et à deux demandes de réutilisation pour la recherche ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) ». Limites : RGPD en principe d'après l'annexe 2.6, sans analyse juridique ni formalité ; aucune règle de la recherche en santé ni de l'hébergement des données de santé ; aucun calcul de valeur ; organisation de la gouvernance illustrative et non normative.

**Annexes mobilisées** : annexe 2.4 (données réparties et 300 tableurs, aucun responsable, définitions divergentes, accès sans règle ni revue, conservation sans limite, copie mensuelle de la cardiologie, DPO à mi-temps et registre incomplet, projet d'entrepôt sans pilote ; demandes des Laboratoires MERVOLAN et de l'équipe universitaire ; positions) ; annexe 2.6 (gouvernance des données, DAMA-DMBOK, cycle de vie, principes du RGPD) ; annexe 1.1 (organigramme, CME, directoire, DSI, plateforme DOMIVEILLE) ; annexe 2.5 (250 patients sortis du programme).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance stratégique définie ; principes de qualité et de cycle de vie appliqués aux faits (inventaire, définitions communes, durées de conservation, suppression des copies) | 0,5 |
| a-2 | Principes de conformité et de sécurité appliqués aux faits (finalités, minimisation, registre complet, DPO associé, accès selon le besoin, revue des droits) | 0,5 |
| a-3 | Valorisation pour la recherche : principe d'instruction des demandes ; réponse motivée et conditions pour la demande des Laboratoires MERVOLAN et pour celle de l'équipe universitaire | 0,5 |
| b-1 | Référentiel de gouvernance présenté (DAMA-DMBOK, référentiel et non norme) ; propriétaires et gestionnaires des données définis et désignés par domaine au Centre hospitalier de Bramonde | 0,5 |
| b-2 | Comité de gouvernance des données : composition, fréquence, décisions ; place du DPO, du RSSI et de la DSI | 0,5 |

**Réponse attendue**

*2.4 a) – Les principes de la gouvernance des données des patients*

La **gouvernance des données** est l'ensemble des règles, des rôles et des instances par lesquels l'établissement décide de ce que ses données doivent être (qualité), de ce qui peut en être fait (conformité, sécurité, valorisation) et de leur durée de vie (annexe 2.6 ; F07 § 8). Elle est **stratégique** parce que les données des patients servent les soins, le pilotage de « Parcours 2032 » et la recherche, et que leur mauvais usage engage la confiance des patients et la responsabilité de l'hôpital. Elle n'est ni un outil, ni l'affaire de la seule DSI.

**Qualité et cycle de vie** (0,5 pt) :
- dresser l'**inventaire** des données de santé par domaine (identités, séjours, résultats, images, mesures de la télésurveillance) et par application, tableurs compris ;
- fixer des **définitions communes** aux trois sites (« patient suivi », « réhospitalisation », « durée de séjour »), validées par le propriétaire du domaine ; corriger les données à la source, par celui qui les produit, et non par la DSI à la demande de chacun ;
- fixer pour chaque domaine une **durée de conservation** et un **sort final** (archivage ou suppression) : les mesures des 250 patients sortis du programme, conservées sans limite par DOMIVEILLE, sont à archiver ou à supprimer selon la règle fixée ; les tableurs contenant des données de patients sont recensés, remplacés par les applications quand c'est possible, et purgés ;
- conditionner l'**entrepôt de données** à cette gouvernance : un pilote désigné, des données entrées selon leurs définitions et leur qualité, des accès définis par finalité ; sinon il réunirait des données incohérentes et ouvertes à tous.

**Conformité et sécurité** (0,5 pt) :
- les données de santé bénéficient d'une **protection renforcée** (RGPD, annexe 2.6) : chaque usage a une **finalité** écrite (la copie mensuelle de la cardiologie, « pour une étude interne dont l'objet n'est écrit nulle part », n'en a pas) ; les données sont **limitées à ce qui est nécessaire** à cette finalité (minimisation) ; elles sont exactes et conservées pendant une durée limitée ;
- le **registre des traitements** est complété (tableurs, copie de la cardiologie, télésurveillance, entrepôt) et le **DPO** est consulté sur tout nouvel usage des données, et pas seulement sur les nouveaux projets (F15 § 1 et 2) ;
- la **sécurité** fait partie de la gouvernance : accès accordés selon le besoin d'en connaître, par profil (un soignant accède aux patients de son unité ou de son service), attribués selon une règle écrite par le propriétaire du domaine, et **revus** périodiquement ; copies dans des tableurs ouverts à tout un site supprimées ; les mesures techniques relèvent de la politique de sécurité et ne sont pas à détailler ici.

**Valorisation pour la recherche** (0,5 pt) : les données des patients ont une **valeur d'usage** pour la recherche et pour l'hôpital ; leur réutilisation est possible, mais **instruite** par le comité de gouvernance des données selon des critères écrits : finalité et intérêt pour les patients, données strictement nécessaires, pseudonymisation au minimum (des données pseudonymisées restent des données personnelles, annexe 2.6), durée et lieu de conservation, publication des résultats, convention écrite, avis du DPO. Aucune analyse juridique n'est attendue.
- **Laboratoires MERVOLAN** : **refus en l'état.** La finalité (l'usage d'un produit commercial) n'est pas celle pour laquelle les patients ont accepté la télésurveillance (« pour être mieux soignés », Dr SALVEDÈNE) ; la demande porte sur des données détaillées et identifiantes (mesures quotidiennes, âge, sexe, commune, hospitalisations) envoyées chaque trimestre hors de l'hôpital ; la contrepartie de 60 k€ par an, invoquée par la directrice des finances, crée un conflit d'intérêts et ferait des données des patients une marchandise. *Conditions* qui permettraient de la réexaminer : une question de recherche précise, des résultats agrégés ou des données rendues anonymes produits par l'hôpital lui-même, sans transmission des données détaillées, aucune contrepartie liée à l'accès aux données, avis du comité et du DPO.
- **Équipe universitaire** : **accord sous conditions.** La finalité (savoir si la télésurveillance réduit les réhospitalisations) sert les patients et le pilotage du programme (question 2.5) ; les cardiologues de l'hôpital y participent. *Conditions* : un protocole écrit qui fixe la finalité et les seules données nécessaires ; des données pseudonymisées, préparées par l'hôpital, et pour les patients non suivis, choisies selon des critères écrits ; une durée de conservation fixée et une suppression en fin d'étude ; une convention ; des résultats publiés sans aucune donnée individuelle ; inscription au registre et avis du DPO.

*2.4 b) – Les rôles et les responsabilités*

**Le référentiel** (0,5 pt avec les propriétaires et les gestionnaires) : le **DAMA-DMBOK** (DAMA International, 2e édition de 2017, révisée à partir de 2024) est un **référentiel de bonnes pratiques**, et non une norme ni un logiciel : il organise la gestion des données en onze domaines autour de la gouvernance (qualité, données de référence, sécurité, métadonnées…) et en décrit les rôles (F07 § 8.2). Les rôles qui suivent sont illustratifs : leur organisation n'est pas imposée.

- **Propriétaires des données** (responsables métier d'un domaine : ils en fixent les définitions, la qualité attendue, les règles d'accès et de conservation, et autorisent les usages) : un propriétaire par domaine, choisi parmi les responsables qui produisent ou utilisent ces données : les **identités** et les **séjours et mouvements** : la direction du numérique et des parcours des patients, avec la cadre supérieure chargée de la gestion des lits pour les mouvements ; les **données cliniques** des dossiers patients : le président de la CME, ou un médecin désigné par elle ; les **résultats d'examens** : les responsables du laboratoire et de l'imagerie ; les **mesures de la télésurveillance** : la cardiologue référente du programme.
- **Gestionnaires des données**, ou intendants (ils font appliquer les règles au quotidien : définitions, contrôles de qualité, corrections, réponses aux utilisateurs) : la cellule de gestion des identités des bureaux des admissions, les cadres de santé pour les mouvements, les infirmières de coordination pour la télésurveillance, un référent par service pour ses tableurs.
- **Dépositaire technique** : la **DSI** exploite les applications, applique les droits décidés par les propriétaires et assure les sauvegardes ; elle ne décide plus seule de l'usage des données.

**Le comité de gouvernance des données** (0,5 pt) :
- *Composition* : présidé par le (la) directeur (directrice) adjoint(e) chargé(e) du numérique et des parcours des patients ; le président de la CME ou son représentant, la directrice des soins, les propriétaires des domaines, la responsable de la DSI, le **DPO** (avis sur la conformité) et le **responsable de la sécurité des systèmes d'information** (avis sur la sécurité) ; un représentant des usagers peut y être associé pour la valorisation.
- *Fréquence* : chaque trimestre, et à la demande pour instruire une demande de réutilisation.
- *Décisions* : il adopte les définitions communes, les durées de conservation et les règles d'accès ; il désigne les propriétaires ; il instruit et décide les demandes de réutilisation (MERVOLAN, équipe universitaire) et le cadre de l'entrepôt de données ; il suit des indicateurs de qualité et de conformité et rend compte au directoire.
- Il répond à la question du Dr LOUSTRÉAC : c'est lui qui « décide de l'usage des données de nos patients », au nom de l'établissement.

**Réponses tolérées**
- Délégué ou administrateur général des données (Chief Data Officer) proposé pour animer la gouvernance, s'il est présenté comme un choix d'organisation et non comme une obligation.
- Accord conditionnel aussi pour les Laboratoires MERVOLAN, si les conditions excluent toute transmission de données détaillées et toute contrepartie liée à l'accès.
- Comité réuni chaque mois au démarrage, ou fusionné avec une instance existante, si ses décisions sont précisées.
- Autres répartitions des propriétaires, si elles sont justifiées par la production ou l'usage des données.

**Erreurs fréquentes**
- *Gouvernance confiée à la DSI* — la DSI est dépositaire, pas propriétaire des données des patients.
- *DPO présenté comme responsable des données ou confondu avec le RSSI* (`ET-29`).
- *DAMA-DMBOK présenté comme une norme ou un logiciel* (`ET-01`).
- *Valorisation présentée sans regard critique* — accepter l'offre de 60 k€ comme « une recette sans dépense ».
- *Analyse juridique* (bases légales, formalités, règles de la recherche en santé) — non demandée, exclue par l'énoncé.
- *Liste de principes sans application aux faits* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : protection renforcée des données de santé, finalités, minimisation, exactitude, conservation limitée, sécurité, registre ; pseudonymisation, en principe | `rgpd` ; F15 § 1, 2 et 4 ; F07 § 8.6 ; annexe 2.6 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de gestion des données, onze domaines, rôles | `dama_dmbok2` ; F07 § 8.2 | en vigueur |
| Propriétaire, intendant, CDO, DPO, RSSI | rôles illustratifs | F07 § 8.1 | notion de cours |
| Cycle de vie, valeur d'usage, réutilisation critique | définitions | F07 § 8.4 et 8.6 | notion de cours |

---

### 2.5 – Le pilotage du programme de télésurveillance (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », quatre indicateurs à cinq champs pour un programme numérique de soins ; `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », critique d'un reporting existant et démarche de revue. Limites : aucune analyse d'écarts, aucun coût complet ni coût caché, aucun calcul actualisé ni retour sur investissement ; aucune règle de financement de la télésurveillance ; aucune expertise médicale.

**Annexes mobilisées** : annexe 2.5 (reporting trimestriel limité aux patients inclus ; coûts de 280 k€ ; 1 200 alertes par mois, deux sur trois non pertinentes, un quart en attente du lundi ; 60 patients silencieux ; 650 inclus et 250 sortis ; réhospitalisations non comptées ; deux interruptions ; positions) ; annexe 1.1 (400 patients, objectif de 1 500, « Parcours 2032 ») ; annexe 2.4 (étude universitaire sur les réhospitalisations) ; annexe 2.2 (plateforme alimentée par ressaisie des identités).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux indicateurs de performance (observance des patients, réhospitalisations ou équivalents), chacun avec ses cinq champs et relié à un fait de l'annexe | 0,5 |
| a-2 | Un indicateur de risque (alertes traitées dans le délai fixé, ou patients silencieux, ou disponibilité de la plateforme) avec ses cinq champs | 0,5 |
| a-3 | Un indicateur de coût (coût annuel par patient suivi) avec ses cinq champs, cible reliée aux 700 € de 2027 et à l'extension | 0,5 |
| b-1 | Trois faiblesses du reporting actuel, tirées de l'annexe | 0,5 |
| b-2 | Démarche de revue et d'amélioration continue : cycle planifier, réaliser, vérifier, agir appliqué (revue périodique des indicateurs et des cibles, qualité des données, décisions, responsables) | 0,5 |

**Réponse attendue**

*2.5 a) – Le tableau de bord du programme*

Un **tableau de bord** réunit un petit nombre d'indicateurs reliés aux objectifs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe, pour décider et non pour décrire (F09 § 4 ; F08 § 3). Celui du programme répond à la question de M. MARQUENOT (« si le programme fonctionne, ce qu'il coûte et ce qu'il fait courir comme risques ») en équilibrant **performance**, **risques** et **coûts**. Quatre indicateurs (0,5 pt pour les deux indicateurs de performance, 0,5 pt pour l'indicateur de risque, 0,5 pt pour l'indicateur de coût) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Taux d'observance des patients** (performance : le programme fonctionne-t-il ?) | patients ayant transmis au moins une mesure au cours des sept derniers jours / patients inscrits × 100 | plateforme DOMIVEILLE (journal des transmissions) | hebdomadaire pour la cardiologie, trimestrielle pour le directoire | au moins 95 % fin 2028, contre au plus 85 % fin 2027 (60 patients sans mesure depuis plus de quinze jours sur 400) | client (patients) |
| **Taux de réhospitalisation à six mois des patients suivis** (performance : le programme est-il utile ?) | patients suivis réhospitalisés dans les six mois suivant leur inclusion / patients inclus depuis au moins six mois × 100, comparé au même taux pour des patients comparables non suivis | séjours des dossiers patients (date et mode d'entrée), rapprochés des inscriptions par le référentiel des identités ; étude universitaire pour la comparaison | trimestrielle | mesure de référence en 2028, puis un taux inférieur à celui des patients comparables non suivis | client (patients) |
| **Part des alertes traitées dans les 24 heures** (risque) | alertes examinées (patient rappelé ou mesure vérifiée, cardiologue prévenu si nécessaire) dans les 24 h suivant leur émission / alertes émises × 100, week-end compris : la pertinence d'une alerte n'est connue qu'une fois examinée | plateforme DOMIVEILLE (journal des alertes et de leur traitement) | hebdomadaire | 100 % des alertes examinées dans les 24 h, y compris celles du week-end, aujourd'hui traitées le lundi | processus |
| **Coût annuel par patient suivi** (coût) | (abonnement + objets connectés + temps des infirmières de coordination + support de la DSI) / nombre moyen de patients inscrits (l'abonnement est payé pour chaque patient inscrit) | coûts du programme suivis par le contrôle de gestion ; plateforme pour le nombre de patients | trimestrielle, en cumul annuel | au plus 700 € par patient en 2028 (280 k€ pour 400 patients en 2027), puis en baisse à mesure que le programme approche 1 500 patients | financier |

Ces quatre indicateurs se lisent ensemble : un coût par patient en baisse n'est un progrès que si l'observance et le traitement des alertes tiennent leur cible. Chaque indicateur a un **responsable** (cardiologue référente, infirmières de coordination, contrôleuse de gestion) et une **action** prévue en cas d'écart à la cible (relance des patients silencieux, permanence des alertes le week-end, renégociation de l'abonnement). Le taux de réhospitalisation dépend du rapprochement de la plateforme et des dossiers patients, donc du référentiel des identités (question 2.2) : il faut le dire au directoire, et l'étude universitaire (question 2.4) fournira la comparaison avec les patients non suivis.

*2.5 b) – Le reporting actuel et la démarche de revue*

**Trois faiblesses** (0,5 pt) parmi :
1. **Un seul indicateur, de volume** : le nombre de patients inclus ne dit ni si le programme fonctionne (observance, réhospitalisations), ni ce qu'il coûte, ni ce qu'il risque ; il compte même les 60 patients silencieux comme suivis : la « stabilité » affichée masque des patients qui décrochent.
2. **Aucune cible ni trajectoire** : l'objectif de 1 500 patients en 2032 est rappelé, mais aucune étape annuelle n'est fixée ; le tableau n'a « jamais donné lieu à une décision du directoire ».
3. **Aucun indicateur de coût ni de risque** : les 280 k€ ne figurent dans aucun reporting ; ni les alertes en attente (un quart attend le lundi), ni les interruptions de la plateforme, ni la dépendance à DOMIVEILLE ne sont suivies.
4. **Des données fragiles et manuelles** : une extraction trimestrielle de la plateforme, sans lien avec les dossiers patients, et des identités ressaisies.

**La démarche de revue et d'amélioration continue** (0,5 pt) applique la roue de Deming (planifier, réaliser, vérifier, agir) au dispositif de pilotage lui-même (F09 § 4.3 ; périmètre 3.1.e, notions incluses) :
- *Planifier* : relier chaque indicateur à un objectif de « Parcours 2032 » et à une décision ; fixer les cibles annuelles et les seuils d'alerte, les responsables, les sources et les définitions (avec le propriétaire des données de la télésurveillance, question 2.4).
- *Réaliser* : produire le tableau de bord à partir des sources, automatiquement quand la plateforme sera reliée aux dossiers patients ; le présenter au directoire chaque trimestre, avec un commentaire et des propositions de décision.
- *Vérifier* : une **revue annuelle** du tableau de bord par la contrôleuse de gestion, la cardiologue référente et la DSI : chaque indicateur a-t-il servi à décider ? les données sont-elles fiables ? les cibles sont-elles encore pertinentes ? le recueil des avis des utilisateurs (directoire, cardiologues, infirmières).
- *Agir* : supprimer les indicateurs inutiles, en ajouter quand le programme change (nouvelles maladies chroniques, extension à Lisseval et à Châtelvigne, outil de tri des alertes éventuel), relever les cibles, corriger les sources ; puis recommencer le cycle.
Aucune analyse d'écarts budgétaires n'est attendue : l'écart à la cible se lit et déclenche une action.

**Réponses tolérées**
- Part calculée sur les seules alertes jugées urgentes, si le candidat dit comment elles sont repérées avant leur traitement.
- Part des alertes non pertinentes, taux de patients silencieux ou disponibilité de la plateforme comme indicateur de risque, s'il porte ses cinq champs.
- Nombre de patients suivis rapporté à la trajectoire vers 1 500 comme indicateur de performance, en remplacement de l'un des deux, s'il est assorti d'une cible annuelle et s'il exclut les patients silencieux.
- Cible de coût exprimée autrement (stabilité à 700 € en 2028, puis baisse), si elle est justifiée.
- Axe « processus » pour l'observance, ou axe social pour les réhospitalisations, s'il est justifié.

**Erreurs fréquentes**
- *Indicateurs génériques ou sans cible ni source* (`ET-18`, `JUR-A02`) — « satisfaction » ou « qualité du programme » sans formule.
- *Tableau de bord réduit aux volumes ou aux coûts* — il doit équilibrer performance, risques et coûts.
- *Coût complet, coûts cachés ou retour sur investissement chiffré* — non demandés.
- *Analyse d'écarts ou procédure budgétaire* — hors programme de l'UE 5.
- *Indicateur médical* (valeurs de poids ou de tension des patients) — le tableau de bord pilote le programme, pas les soins.
- *Amélioration continue réduite à « mettre à jour le tableau »* (`JUR-T03`) — sans revue des cibles ni décisions.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord, indicateur à cinq champs, axes du tableau de bord équilibré | définitions et méthode | F09 § 4 ; F08 § 3 | notion de cours |
| Revue et amélioration continue, roue de Deming | méthode | F09 § 4.3 ; périmètre 3.1.e (notions incluses) | notion de cours |
