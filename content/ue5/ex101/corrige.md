# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 101 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire ; § 2 à 4, modèle conceptuel, cardinalités, règles de passage ; § 6, entrepôt de données ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie ; § 8.6, valeur des données et approche critique de la monétisation), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 5, corrélation et causalité ; § 6, outils décisionnels en principe), F09 performance du SI (§ 4.1, tableau de bord du SI et axes ; § 4.2, indicateurs à cinq champs ; § 4.3, revue et amélioration continue), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre des traitements ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle de données exécuté, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données de la production de neige de culture | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 4 |
| 2.2 La prévision de l'affluence journalière | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4,5 |
| 2.3 La gouvernance des données des forfaits | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 2,5 |
| 2.4 La revue du tableau de bord du système d'information | `3.1.e` Revue et amélioration continue des dispositifs de pilotage | 2 |
| **Dossier 2 – Modéliser, analyser et gouverner les données et piloter la performance du système d'information** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel, cardinalités, règles de passage, modèle relationnel ; analyses descriptive et prédictive ; outils décisionnels et entrepôt de données ; gouvernance des données, propriétaire et intendant, dimensions de la qualité, anonymisation et pseudonymisation, cycle de vie ; tableau de bord du SI, indicateur à cinq champs, amélioration continue) environ 3,5 points (la moitié des items 2.1-1, 2.1-2, 2.1-4, 2.2-1, 2.2-2, 2.3-1, 2.3-2 et 2.4-2, le tiers des items 2.2-6 et 2.4-3, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit 73 %. Durée conseillée : 13 points × 4,5 minutes = 58 minutes.

---

### 2.1 – Les données de la production de neige de culture (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle relationnel faits à la main à partir de sept règles de gestion écrites (six entités, cinq associations hiérarchiques dont une à cardinalité 0,1 qui donne une clé étrangère facultative, une association plusieurs à plusieurs porteuse de données), puis usage du modèle pour un besoin de pilotage de l'eau. Limites : aucune requête ; modèle physique seulement nommé ; ni station, ni niveau de difficulté, ni type d'enneigeur, ni statut en entités ; aucun détail technique des échanges avec le logiciel de supervision ; aucun droit de l'eau ni de l'environnement ; la mesure de la hauteur de neige par les engins de damage n'est pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (5 retenues pour 1,2 million de m³, 14 secteurs dont 2 sans enneigeur, 900 enneigeurs sur 70 pistes, 30 nivoculteurs, 75 nuits et 1,5 million de m³ en 2027-2028, logiciel de supervision qui ne garde que trente jours, tableur et feuilles ; besoin de Mme PRAVOZIN ; règles de gestion RG1 à RG7) ; annexe 1.1 (deux stations, 900 enneigeurs, logiciel de supervision fourni par l'intégrateur, objectif 4 d'« ALTEVANE 2032 » : réduire les consommations d'eau).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Six entités avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7, sans attribut répété ni calculé ; la nuit de production comme nuit d'un secteur (température du secteur) ; station, niveau, type et statut en attributs | 1 |
| 2 | Cinq associations hiérarchiques (alimenter, rattacher, installer, concerner, confier) avec leurs cardinalités lues dans les deux sens, dont alimenter (secteur 0,1, retenue 1,n) et les cardinalités minimales nulles | 1 |
| 3 | Association fonctionner (enneigeur 0,n, nuit de production 1,n) porteuse de l'heure de mise en route, de l'heure d'arrêt et du volume d'eau | 0,5 |
| 4 | Règles de passage énoncées ; modèle relationnel de sept tables : clés primaires, clés étrangères (#), #code_retenue facultative dans Secteur, table Fonctionnement à clé composée portant les trois attributs | 1 |
| 5 | Chemin du volume d'eau par retenue et par hiver (Fonctionnement → Nuit_production → Secteur → Retenue, filtré sur les dates de l'hiver) ; une règle de cohérence non garantie par le modèle, avec son contrôle | 0,5 |

**Réponse attendue**

**Le modèle conceptuel** (1 pt pour les entités, 1 pt pour les associations hiérarchiques, 0,5 pt pour l'association fonctionner) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Retenue** (<u>code_retenue</u>, nom_retenue, capacite_m3) (RG1) ;
- **Secteur** (<u>code_secteur</u>, nom_secteur, station) (RG2) ;
- **Piste** (<u>code_piste</u>, nom_piste, niveau, longueur_m) (RG3) ;
- **Enneigeur** (<u>num_enneigeur</u>, type_enneigeur, annee_mise_service) (RG4) ;
- **Nivoculteur** (<u>matricule</u>, nom, prenom, statut) (RG5) ;
- **Nuit de production** (<u>num_nuit</u>, date_nuit, temperature_relevee) (RG6).

Quatre choix font la qualité du modèle :
- la **nuit de production est celle d'un secteur** (RG6) : la température est relevée par la station météorologique du secteur, et le nivoculteur est désigné secteur par secteur ; une entité « nuit » commune aux deux stations ne pourrait porter ni la température de chaque secteur, ni le nivoculteur responsable de chacun ;
- le **fonctionnement est une association**, et non une entité : il n'existe que pour un couple (enneigeur, nuit de production), qui l'identifie ; ses trois données dépendent de ce couple et de lui seul (RG7) ;
- la **retenue est reliée au secteur**, et non à la piste ou à l'enneigeur : c'est la règle RG2 ; l'eau consommée par une retenue se déduit alors de ses secteurs ;
- **aucune donnée calculée n'est stockée** : la durée de fonctionnement se déduit des heures de mise en route et d'arrêt, les volumes par nuit, par piste, par secteur ou par retenue se déduisent des volumes enregistrés pour chaque enneigeur (consigne de l'annexe 2.1).

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| alimenter | Secteur **0,1** — Retenue **1,n** | un secteur équipé est alimenté par une seule retenue, un secteur sans enneigeur par aucune ; une retenue alimente au moins un secteur, le plus souvent plusieurs (RG1, RG2) |
| rattacher | Piste **1,1** — Secteur **1,n** | une piste est rattachée à un seul secteur ; un secteur compte au moins une piste (RG3) |
| installer | Enneigeur **1,1** — Piste **0,n** | un enneigeur est installé sur une seule piste ; une piste peut n'en compter aucun (RG4) |
| concerner | Nuit de production **1,1** — Secteur **0,n** | une nuit de production concerne un seul secteur ; un secteur peut n'en avoir connu aucune, ou en connaître une par nuit enneigée (RG6) |
| confier | Nuit de production **1,1** — Nivoculteur **0,n** | une nuit de production est confiée à un seul nivoculteur ; un nivoculteur peut en avoir plusieurs, même deux la même nuit, ou aucune s'il vient d'être recruté (RG6) |
| fonctionner (heure_mise_en_route, heure_arret, volume_eau_m3) | Enneigeur **0,n** — Nuit de production **1,n** | un enneigeur fonctionne au cours de plusieurs nuits de production, ou d'aucune s'il est neuf ou en panne ; au cours d'une nuit de production, au moins un enneigeur fonctionne (RG7) |

**Le modèle relationnel** (1 pt) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1, l'identifiant de l'entité de l'autre côté migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est obligatoire si la cardinalité est 1,1, facultative (valeur nulle admise) si elle est 0,1 : c'est le cas de #code_retenue dans Secteur, vide pour les deux secteurs de haute altitude ;
3. pour une association dont les deux pattes ont une cardinalité maximale n, une table est créée ; sa clé primaire est composée des identifiants des deux entités, qui sont aussi des clés étrangères, et elle porte les attributs de l'association : c'est la table Fonctionnement, dont la clé interdit d'enregistrer deux fois le même enneigeur pour la même nuit (RG7).

- Retenue (<u>code_retenue</u>, nom_retenue, capacite_m3)
- Secteur (<u>code_secteur</u>, nom_secteur, station, #code_retenue)
- Piste (<u>code_piste</u>, nom_piste, niveau, longueur_m, #code_secteur)
- Enneigeur (<u>num_enneigeur</u>, type_enneigeur, annee_mise_service, #code_piste)
- Nivoculteur (<u>matricule</u>, nom, prenom, statut)
- Nuit_production (<u>num_nuit</u>, date_nuit, temperature_relevee, #code_secteur, #matricule)
- Fonctionnement (<u>#num_enneigeur, #num_nuit</u>, heure_mise_en_route, heure_arret, volume_eau_m3)

Le modèle physique (types des colonnes, index sur les clés étrangères de Fonctionnement, qui comptera plusieurs milliers de lignes par hiver) se déduirait du modèle relationnel ; il n'est pas demandé.

**Le chemin du volume d'eau par retenue** (0,5 pt avec la règle de cohérence) : on part des volumes de la table **Fonctionnement** ; chaque ligne mène, par #num_nuit, à la **nuit de production** (sa date permet de ne garder que les nuits de l'hiver, du début de la production à sa fin), puis, par #code_secteur, au **secteur**, puis, par #code_retenue, à la **retenue** ; on additionne les volumes par retenue. Le même chemin donne l'eau consommée par secteur et par nuit ; l'eau reçue par une piste passe, elle, par l'enneigeur (Fonctionnement → Enneigeur → Piste). Rapportés à la capacité de la retenue (Retenue, capacite_m3), ces volumes montrent quelle retenue est la plus sollicitée, question que personne ne sait trancher aujourd'hui.

**Une règle de cohérence** que le modèle ne garantit pas à lui seul, parmi :
- l'**enneigeur d'un fonctionnement doit être installé sur une piste du secteur de la nuit de production** : le modèle offre deux chemins vers le secteur (par la nuit, par l'enneigeur et sa piste) que rien n'oblige à concorder ; sinon, l'eau d'un enneigeur serait imputée à une autre retenue ;
- **une seule nuit de production par secteur et par date** : la clé num_nuit n'empêche pas d'ouvrir deux fois la même nuit pour le même secteur ; il faut une contrainte d'unicité sur le couple (date_nuit, #code_secteur) ;
- un **secteur qui a des nuits de production doit être alimenté par une retenue** : la clé étrangère facultative ne l'impose pas ;
- les **cardinalités minimales 1** (une retenue alimente au moins un secteur, une nuit de production compte au moins un fonctionnement) ;
- l'**heure d'arrêt est postérieure à l'heure de mise en route**, en tenant compte du passage de minuit (une nuit commencée à 20 h 30 s'achève le lendemain).

Ces règles se contrôlent à l'enregistrement, lors de l'alimentation quotidienne par le logiciel de supervision, ou par un contrôle de cohérence chaque matin.

**Réponses tolérées**
- Entité « Nuit » commune (date, température) et association ternaire Nuit – Secteur – Nivoculteur porteuse de la règle « un seul nivoculteur par secteur et par nuit », si le candidat signale que la clé de la table issue de cette ternaire se réduit au couple (date, secteur), et s'il place la température dans la nuit en posant l'hypothèse d'une température unique pour le domaine ; la table Fonctionnement est alors identifiée par (#num_enneigeur, #date_nuit).
- Identifiant composé (date et secteur) pour la nuit de production, présenté comme une hypothèse.
- Association alimenter notée 1,1 du côté du secteur, si le candidat ignore les deux secteurs sans enneigeur en le disant (pénalité légère : la clé étrangère devient obligatoire, ce que contredit RG2).
- Station modélisée en entité, si le candidat le justifie par un besoin ; contraire à la consigne de l'annexe 2.1 (pénalité légère).
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle relationnel confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou modèle relationnel non dérivé du modèle conceptuel.
- *Fonctionnement traité en entité sans lien avec le couple enneigeur – nuit*, ou *heures et volume placés dans l'enneigeur* — un enneigeur fonctionne plusieurs nuits : ses heures et son volume changent chaque nuit.
- *Volumes cumulés ou durées stockés* (volume par secteur dans la nuit, durée dans le fonctionnement) — contraire à la consigne ; risque d'incohérence avec les volumes enregistrés.
- *Retenue reliée à l'enneigeur ou à la piste* — contraire à RG2 ; l'information serait répétée sur chaque enneigeur.
- *Clé étrangère #code_retenue déclarée obligatoire* — elle empêcherait d'enregistrer les deux secteurs de haute altitude.
- *Table Fonctionnement oubliée* — l'association plusieurs à plusieurs ne se traduit pas par une clé étrangère.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée : le chemin se décrit.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle relationnel | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Clé étrangère facultative ; association porteuse de données | méthode | F07 § 3 et 4 | notion de cours |

---

### 2.2 – La prévision de l'affluence journalière (4,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », appliquée à la prévision de la fréquentation journalière de deux stations dont l'activité dépend du calendrier et de la météo ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », comparaison de trois options d'outil décisionnel décrites par catégorie. Limites : aucun calcul statistique, aucun développement d'apprentissage automatique, aucune manipulation d'outil, aucun nom de logiciel exigé ; aucun choix de prestataire à organiser ; l'attente aux remontées et les caméras de comptage ne sont pas en cause (dossier 3), ni les recettes.

**Annexes mobilisées** : annexe 2.2 (fréquentation de l'hiver 2027-2028 par type de journée : 130 jours, de 1 500 à 17 000 journées-skieur, 63 % de la fréquentation pendant les 56 jours de vacances, samedis de 3 000 à 15 000, neige fraîche qui double la fréquentation d'une journée de beau temps hors vacances ; deux samedis mal prévus ; décisions et leurs échéances ; prévision au jugé ; deux tableurs qui ne concordent pas ; six sources de données ; trois options d'outil) ; annexe 1.1 (1,1 million de journées-skieur, 45 % des forfaits vendus en ligne, 650 saisonniers, 50 remontées, logiciel de billetterie de 2014, DSI de 11 personnes, objectifs 1 et 4 d'« ALTEVANE 2032 »).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | a) Analyse descriptive (ce qui s'est passé : le tableau A) et analyse prédictive (ce qui va se passer, avec une marge) distinguées et appliquées au cas | 0,5 |
| 2 | a) Variable à prévoir (journées-skieur par jour et par station, horizon de deux à neuf jours) et quatre variables explicatives tirées de l'annexe | 0,5 |
| 3 | a) Données mobilisées avec leurs défauts (passages à transformer en journées-skieur, prévisions météorologiques non conservées, remplissage hebdomadaire) et étapes de la démarche (cadrage, collecte et préparation, analyse exploratoire, construction et test sur un hiver passé, mise en service, suivi de la précision) | 1 |
| 4 | a) Deux limites (passé moins représentatif avec le changement climatique, incertitude de la météo, ventes aux caisses inconnues à l'avance, corrélation et causalité, prévision qui ne remplace pas le jugement) | 0,5 |
| 5 | a) Trois décisions éclairées, chacune reliée à son échéance (planning des saisonniers le jeudi, remontées à ouvrir, secteurs à enneiger, commandes des restaurants le mercredi) | 0,5 |
| 6 | b) Comparaison des trois options selon quatre critères appliqués aux données de l'annexe (données couvertes, capacité de prévision, délai, coût, compétences, dépendance, autonomie des utilisateurs) ; recommandation argumentée, avec ses conditions | 1,5 |

**Réponse attendue**

*2.2 a) – Une démarche d'analyse prédictive de l'affluence*

**Descriptive et prédictive** (0,5 pt) : l'**analyse descriptive** dit ce qui s'est passé, à partir de données agrégées (totaux, moyennes, répartitions, évolutions) ; l'**analyse prédictive** estime ce qui va se passer, à partir des régularités observées dans l'historique et de données connues à l'avance, avec une marge d'erreur (F08 § 2). Entre les deux, l'**analyse exploratoire** cherche pourquoi (facteurs, anomalies). Le tableau A de l'annexe 2.2 est descriptif : il montre que la fréquentation dépend des vacances, du jour et du temps, mais il ne dit pas combien de skieurs viendront samedi prochain. Le directeur de l'exploitation a besoin d'une prévision : « savoir le jeudi, avec une marge, combien nous aurons de skieurs ».

**La variable à prévoir et quatre variables explicatives** (0,5 pt) :
- *variable à prévoir* : le nombre de **journées-skieur par jour et par station** (et non le nombre de forfaits vendus, qui ne dit pas combien de skieurs sont présents un jour donné), à un horizon de deux à neuf jours (du jeudi au samedi, et à la semaine suivante), mis à jour chaque jour ;
- *variables explicatives*, parmi : les **vacances scolaires** (et le nombre de zones en vacances), le **jour de la semaine** (samedi ou non), le **temps prévu** (beau ou mauvais), les **chutes de neige récentes** et la hauteur de neige, les **forfaits déjà vendus en ligne** pour la date (45 % des forfaits), le **taux de remplissage des hébergements** transmis par l'office de tourisme, et, en complément, la période de l'hiver ou les remontées et pistes ouvertes. L'annexe montre déjà leur poids : 63 % de la fréquentation en 56 jours de vacances ; un rapport de un à cinq entre samedis ; deux fois plus de skieurs après une chute de neige.

**Les données mobilisées et les étapes** (1 pt) :
- *Données* : l'historique des **passages aux bornes depuis 2014**, transformé en journées-skieur (un forfait passé au moins une fois dans la journée), plus fiable que le tableur saisi à la main ; les **ventes en ligne** (date d'achat, premier jour et durée du forfait), qui donnent, pour chaque date future, les forfaits déjà vendus ; la **météo** : les prévisions à cinq jours pour prévoir, et le temps observé par les pisteurs pour l'historique, puisque les prévisions passées n'ont pas été conservées (à conserver désormais) ; la **hauteur de neige** ; le **remplissage des hébergements**, disponible depuis 2020 seulement et chaque lundi ; le **calendrier des vacances**. Les données sont agrégées par jour et par station : aucune donnée nominative n'est nécessaire.
- *Étapes* :
  1. **cadrer** avec M. CASTELVOIX et le service commercial : les décisions à éclairer, l'horizon, la précision utile, la définition commune de la journée-skieur (les deux tableurs ne concordent pas) ;
  2. **collecter et préparer** les données : une ligne par jour et par station depuis 2014, avec les variables explicatives ; nettoyer (jours de fermeture, hivers atypiques à écarter ou à signaler) ;
  3. **explorer** : vérifier et mesurer le poids de chaque facteur, repérer les journées exceptionnelles ;
  4. **construire et tester** la prévision sur un hiver passé : prévoir l'hiver 2027-2028 avec les seules données antérieures, puis comparer aux journées réelles pour mesurer l'erreur (par exemple sur les samedis) ;
  5. **mettre en service** : prévision publiée le mercredi et le jeudi, avec une fourchette basse et haute, puis mise à jour chaque matin avec les nouvelles ventes et la nouvelle météo ;
  6. **suivre** la précision chaque semaine et revoir la méthode à chaque fin d'hiver.
  Les rôles : la DSI organise les données, un analyste de données construit et suit la prévision, l'exploitation et le service commercial valident et décident.

**Deux limites** (0,5 pt) parmi :
- le **passé est de moins en moins représentatif** : avec le changement climatique, l'enneigement de Combrelaz diminue (objectif 1 du plan) ; une prévision apprise sur les hivers 2014 à 2028 peut se tromper ;
- la **météo prévue est incertaine** au-delà de deux ou trois jours, alors que le planning des saisonniers est fixé le jeudi pour la semaine suivante ;
- les **forfaits vendus aux caisses** (plus de la moitié) ne sont connus que le jour même : la prévision repose sur les ventes en ligne et le remplissage des hébergements, qui ne disent rien des skieurs de la région venus pour la journée, à l'origine des grands samedis ;
- une **corrélation n'est pas une causalité** (F08 § 5) : un lien observé peut tenir à un facteur commun (les vacances amènent à la fois plus de skieurs et plus d'hébergements remplis) ;
- les **ruptures** (nouvelle offre, nouveaux tarifs, remontée fermée, événement) ne figurent pas dans l'historique ;
- la prévision donne une **fourchette, pas une certitude** : elle aide la décision humaine, elle ne la remplace pas (`JUR-D06`).

**Trois décisions éclairées** (0,5 pt), parmi :
- le **planning des saisonniers** aux caisses et aux remontées, fixé le jeudi : appeler davantage de saisonniers pour un grand samedi, moins pour un samedi de pluie ;
- les **remontées à ouvrir** et leurs horaires : ne pas ouvrir toutes les remontées pour 3 000 skieurs, ce qui économise de l'énergie (objectif 4) ;
- les **secteurs où produire de la neige** avant un week-end : enneiger d'abord les secteurs qui recevront le plus de skieurs, au lieu de produire partout, ce qui ménage l'eau ;
- les **commandes des restaurants d'altitude**, passées le mercredi : éviter les ruptures (trois restaurants sans repas à 13 h) et le gaspillage.

*2.2 b) – Le choix de l'outil décisionnel*

Un outil décisionnel n'est qu'une partie d'une démarche : collecte, préparation, stockage, restitution et décision (F08 § 1 ; `JUR-D02`). Les trois options se comparent selon quatre critères appliqués au cas (1 pt), par exemple :

| Critère | Option 1 : tableurs améliorés | Option 2 : module de l'éditeur de billetterie | Option 3 : entrepôt et visualisation en libre-service |
|---|---|---|---|
| Données couvertes | celles que l'on extrait ou saisit : risques d'erreur et de versions multiples, comme aujourd'hui | billetterie seulement : ni météo, ni neige, ni remplissage des hébergements, qui expliquent les écarts entre samedis | toutes les sources de l'annexe, historisées, et d'autres demain (production de neige, tableau de bord du SI) |
| Capacité de prévision | aucune : prévision faite à la main | comparaison avec l'hiver précédent : une simple description, pas une prévision | fonctions de prévision mises en œuvre par un analyste, croisant toutes les variables |
| Délai et coût | 1 mois, 10 k€ par an : prêt pour l'hiver 2028-2029 | 3 mois, 40 k€ | 9 mois, 90 k€ : prêt pour l'hiver 2029-2030 ; moins de 3 % des dépenses du SI |
| Compétences et organisation | à la portée de tous, mais dépend de chacun | paramétrage par l'éditeur : dépendance à GLACERNE Solutions et à son logiciel | un analyste de données à recruter ou à former ; entrepôt à administrer par une DSI de 11 personnes |
| Autonomie des utilisateurs et définitions communes | chacun garde ses chiffres | tableaux prédéfinis, peu adaptables | libre-service : chaque service construit ses tableaux sur des définitions communes, à condition de les gouverner |

**Recommandation** (0,5 pt) : l'**option 3**, conduite par étapes, est la seule qui permette une vraie prévision, car l'affluence dépend de données que la billetterie ne contient pas (météo, neige, hébergements) ; elle sert aussi d'autres besoins (suivi de l'eau de la question 2.1, tableau de bord du SI). Conditions : commencer par un périmètre réduit (passages, ventes en ligne, météo, vacances) ; fixer une définition commune de la journée-skieur entre l'exploitation et le service commercial ; désigner un propriétaire des données de fréquentation ; disposer d'un analyste de données ; former les utilisateurs. Pour l'hiver 2028-2029, l'**option 1** sert de transition : un tableur commun, alimenté par une extraction automatique des passages et des ventes, et une prévision faite le jeudi selon une méthode écrite, dont on mesure l'erreur. L'option 2 n'est pas retenue : elle décrit le passé de la seule billetterie et accroît la dépendance à l'éditeur.

**Réponses tolérées**
- Variable à prévoir exprimée en nombre de skieurs présents par station et par demi-journée, ou en passages par secteur, si elle est reliée aux décisions.
- Distinction entre analyses descriptive, exploratoire, prédictive et prescriptive (recommandation d'action), si la prédictive est bien distinguée.
- Option 2 recommandée pour l'hiver 2028-2029, si le candidat la justifie par la taille de la DSI et le délai, et indique qu'elle ne couvre ni la météo ni les hébergements.
- Option 3 recommandée sans étape de transition, si les conditions (analyste, définitions, gouvernance) sont posées.
- Exemples de logiciels cités par le programme (tableur avancé, outil de visualisation), s'ils ne tiennent pas lieu de démarche.

**Erreurs fréquentes**
- *Analyse prédictive confondue avec une simple description* (`ET-25`) — reprendre le tableau A ou comparer à l'hiver précédent n'est pas prévoir.
- *Méthode statistique développée ou calcul attendu* — exclus par l'énoncé ; la démarche se décrit.
- *Corrélation présentée comme causalité* (`ET-26`), *prévision présentée comme certaine* (`JUR-D06`).
- *Outil décisionnel recommandé sans démarche* (`ET-05`, `JUR-D02`) — sans données, définitions communes ni compétences, un outil ne prévoit rien.
- *Données nominatives des skieurs mobilisées* pour prévoir une affluence — inutile : des données agrégées par jour suffisent (minimisation).
- *Critères génériques* sans les chiffres de l'annexe (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive, prescriptive | définitions | F08 § 2 | notion de cours |
| Chaîne décisionnelle, entrepôt de données | collecte, préparation, stockage, restitution | F08 § 1 ; F07 § 6 | notion de cours |
| Outils décisionnels en principe | tableur avancé, outils de visualisation, critères de choix | F08 § 6 | notion de cours |
| Corrélation et causalité | prudence d'interprétation | F08 § 5 | notion de cours |

---

### 2.3 – La gouvernance des données des forfaits (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques », appliquée aux données des skieurs, des forfaits et des passages, quel que soit leur hébergement. Limites : RGPD et guide d'anonymisation en principe d'après l'annexe 2.5, sans fondement des traitements, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucune analyse juridique de la cession de données ; aucune valorisation financière ni aucun traitement comptable ; aucune donnée de santé ni biométrique ; la billetterie en mode SaaS et la réversibilité ne sont pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.3 (note de M. SALVENTAZ : 180 000 skieurs identifiés, un forfait nominatif sur quatre pour un enfant, 9 000 photos contrôlées à l'œil et conservées depuis 2015, 15 millions de passages par hiver conservés depuis 2014, 15 % de comptes en double, 10 % d'adresses invalides, aucun responsable, une quarantaine de tableurs par courriel, registre incomplet, aucune durée de conservation ; trois demandes) ; annexe 2.5 (RGPD, anonymisation, ISO/IEC 25012, DAMA-DMBOK) ; annexe 1.1 (87 % du chiffre d'affaires en forfaits, 45 % des ventes en ligne, objectif 2 d'« ALTEVANE 2032 » : vendre directement avec les partenaires).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance des données définie (organisation des responsabilités, des règles et des décisions sur les données, au service de la stratégie) ; rôles appliqués au cas : propriétaire, intendant, délégué à la protection des données, DSI, instance de décision | 0,5 |
| 2 | Qualité : dimensions de la qualité appliquées (unicité : 15 % de doublons ; exactitude : 10 % d'adresses invalides), compte unique, contrôles à la saisie, indicateur suivi | 0,5 |
| 3 | Conformité et sécurité : registre complété, finalités et minimisation, prudence sur les données d'enfants et les passages ; accès limités, fin des extractions par courriel, données des passages pseudonymisées pour l'analyse | 0,5 |
| 4 | Valorisation, réponse à chacune des trois demandes : oui pour des statistiques agrégées et anonymisées (office de tourisme) ; non à la cession de la liste nominative (groupe de résidences), alternative possible ; offres ciblées sous conditions (service commercial) | 0,5 |
| 5 | Cycle de vie : durées de conservation par catégorie (comptes, photos, passages nominatifs, données agrégées), purge et archivage, depuis la collecte jusqu'à la suppression | 0,5 |

**Réponse attendue**

**La gouvernance des données et les rôles** (0,5 pt) : la gouvernance des données est l'organisation des **responsabilités, des règles et des décisions** qui font des données un actif maîtrisé au service de la stratégie : qui décide de leur définition, de leur qualité, de leurs usages, de leur protection et de leur durée de vie (F07 § 8 ; le DAMA-DMBOK la place au centre de ses onze domaines, annexe 2.5). Elle est stratégique ici : 87 % du chiffre d'affaires vient des forfaits et le plan veut vendre directement toute l'offre avec les partenaires (objectif 2). Or « personne n'est responsable de ces données ». Rôles à attribuer (illustratifs, F07 § 8.1) :
- un **propriétaire des données des clients et des forfaits** : le directeur commercial et marketing, qui fixe les définitions, les usages autorisés et la qualité attendue ; un propriétaire des **données des passages** : le directeur de l'exploitation ;
- un **intendant des données** (par exemple le responsable de la billetterie), qui tient le dictionnaire, les contrôles et les corrections au quotidien ;
- le **délégué à la protection des données**, qui conseille et contrôle la conformité et tient le registre avec les métiers (F15 § 1 et 2) ;
- la **DSI**, qui met en œuvre les accès, la sécurité, les purges et l'entrepôt ;
- une **instance de décision** : un comité des données réuni chaque trimestre (propriétaires, délégué, DSI), qui arbitre les demandes comme celles de l'annexe B.

**Les cinq enjeux** (une mesure appliquée par enjeu au moins) :
- **Qualité** (0,5 pt) : la qualité se mesure selon des caractéristiques comme l'exactitude, la complétude, la cohérence, l'actualité et l'unicité (ISO/IEC 25012, annexe 2.5). Ici, l'unicité fait défaut (15 % des comptes en double, parce qu'un skieur achète en ligne puis aux caisses) et l'exactitude aussi (10 % d'adresses invalides). Mesures : un **compte client unique** partagé par le site, l'application et les caisses (recherche du compte existant à la caisse), une **fusion des doublons** selon une règle de rapprochement, des **contrôles à la saisie** (adresse vérifiée par un message de confirmation), un indicateur suivi chaque mois (part des comptes en double, cible inférieure à 2 %), et la fin des corrections faites par chacun dans son tableur.
- **Conformité** (0,5 pt avec la sécurité) : les données des skieurs sont des données personnelles protégées par le RGPD (annexe 2.5). Mesures : **compléter le registre** (contrôle des passages, photos, extractions), fixer pour chaque traitement sa **finalité** et les seules données nécessaires (minimisation), associer le délégué à tout nouvel usage dès sa conception (F15 § 4) ; une **prudence particulière pour les forfaits d'enfants** (un sur quatre) et pour les **passages nominatifs**, qui retracent les déplacements d'une personne sur le domaine. La photo des forfaits saison, comparée à l'œil par un agent, ne sert qu'au contrôle du titulaire : elle n'a pas d'autre usage.
- **Sécurité** : des **accès limités** selon le besoin de chaque fonction, la **fin des extractions envoyées par courriel** (une quarantaine de tableurs avec des noms), remplacées par des accès contrôlés et journalisés, et des **données des passages pseudonymisées** (le numéro de forfait remplacé par un code) pour les analyses de fréquentation, qui n'ont pas besoin des noms.
- **Valorisation** (0,5 pt) : la valeur des données tient à leur usage, et leur monétisation s'apprécie de façon critique : les données personnelles ne sont pas une marchandise et la confiance des skieurs est un actif (F07 § 8.6). Réponses aux trois demandes :
  1. **Office de tourisme intercommunal** : **oui**, sous forme de **statistiques agrégées et anonymisées** (fréquentation par station, par jour et par grande zone de résidence, sans case de trop petit effectif qui permettrait de reconnaître un skieur) ; aucune donnée personnelle n'est transmise ; un partenaire du plan « ALTEVANE 2032 » (objectif 2) en tire une promotion mieux ciblée.
  2. **Groupe de résidences de tourisme** : **non** à la remise de la liste nominative, même rémunérée : les adresses ont été collectées pour vendre des forfaits, non pour être cédées à un tiers ; la cession heurterait la finalité de la collecte et la confiance des clients. Une alternative : ALTEVANE Montagne adresse elle-même une offre commune aux seuls clients qui ont accepté de recevoir des offres de partenaires, sans transmettre leurs données.
  3. **Service commercial (M. ROCHEBRAZ)** : **oui sous conditions** : offres envoyées aux seuls clients qui ont accepté de recevoir des offres ; segments simples et compréhensibles (fidèles, familles) plutôt que le suivi détaillé des remontées empruntées ; aucun ciblage fondé sur les passages des enfants ; finalité et données validées avec le délégué et inscrites au registre.
- **Cycle de vie** (0,5 pt) : les données suivent un cycle de création, stockage, usage, archivage et suppression (F07 § 8.4) ; le RGPD veut une conservation limitée (annexe 2.5). Mesures : fixer une **durée par catégorie**, avec le délégué et les propriétaires, par exemple : passages nominatifs conservés le temps de l'hiver et du traitement des réclamations, puis **anonymisés** ou agrégés par jour (la série depuis 2014 garde alors sa valeur pour la prévision, sans données personnelles) ; photos des forfaits saison supprimées à la fin de la validité du forfait ou au départ du client, et non conservées depuis 2015 ; comptes inactifs depuis plusieurs hivers supprimés après information ; **purges programmées** et tracées par la DSI.

**Réponses tolérées**
- Rôle de responsable des données de l'entreprise (*Chief Data Officer*) confié au directeur des systèmes d'information et du numérique ou à un cadre du comité de direction, présenté comme illustratif.
- Durées de conservation différentes, si elles sont justifiées par la finalité et non par une règle juridique précise.
- Demande du service commercial refusée en l'état, si le candidat propose une version minimisée.
- Demande de l'office de tourisme satisfaite par un accès à un tableau de bord agrégé plutôt que par un envoi.

**Erreurs fréquentes**
- *Gouvernance réduite à la conformité au RGPD*, ou *à un outil* — elle couvre aussi la qualité, la valeur et la durée de vie, et elle repose sur des rôles.
- *Délégué à la protection des données présenté comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Pseudonymisation présentée comme anonymisation* — un numéro remplacé par un code reste une donnée personnelle (annexe 2.5).
- *Vente de la liste nominative acceptée sans regard critique*, ou *analyse juridique développée* (base légale, droits des personnes, sanctions) — hors du champ de l'UE 5 et exclue par l'énoncé.
- *Photo présentée comme donnée biométrique* — elle est comparée à l'œil, sans reconnaissance automatique (annexe 2.3).
- *Mesures sans lien avec les chiffres de l'annexe* (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, exactitude, conservation limitée, sécurité, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 1, 2 et 4 ; annexe 2.5 | en vigueur |
| Autorité de contrôle française, « L'anonymisation de données personnelles », 19/05/2020 | anonymisation et pseudonymisation | `cnil_anonymisation_2020` ; F07 § 8.6 ; annexe 2.5 | publié |
| ISO/IEC 25012 (2008), modèle de qualité des données | caractéristiques de la qualité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Cycle de vie des données ; valeur et monétisation critique | création, stockage, usage, archivage, suppression | F07 § 8.4 et 8.6 | notion de cours |

---

### 2.4 – La revue du tableau de bord du système d'information (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.e` « Revue et amélioration continue des dispositifs de pilotage », appliquée à la critique d'un tableau de bord mensuel existant et à sa revue, avec deux indicateurs à cinq champs. Limites : aucune analyse d'écarts, aucun coût complet, aucun calcul exigeant une calculatrice ; pas de construction d'un tableau de bord complet ; l'audit des remontées et la sécurité des bornes ne sont pas en cause (dossier 3).

**Annexes mobilisées** : annexe 2.4 (24 indicateurs mensuels sans cible ni responsable, présentés de la même façon toute l'année, jamais revus ; diffusion par courriel, deux lecteurs sur neuf ; deux jours de production par mois ; disponibilité de 99,6 % sur douze mois, soit environ 35 heures d'arrêt, dont trois heures de vente en ligne un samedi de vacances ; 70 % du chiffre d'affaires de décembre à mars ; rien sur la vente en ligne, les 420 bornes et leurs 300 pannes, les samedis ; dépenses connues une fois par an ; demande du directeur général) ; annexe 2.5 (tableau de bord prospectif appliqué au SI) ; annexe 1.1 (45 % des forfaits vendus en ligne, 420 bornes, dépenses du SI d'environ 3,6 M€, objectifs 2 et 3 d'« ALTEVANE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois insuffisances tirées de l'annexe 2.4 (indicateurs de moyens et de volumes, sans cible ni responsable ; disponibilité annuelle qui masque les arrêts de la saison et des samedis ; aucun indicateur sur la vente en ligne, les bornes, les samedis ni les coûts ; diffusion sans examen, jamais revu) | 0,5 |
| 2 | Revue et amélioration continue définies (cycle planifier, faire, vérifier, agir) et trois améliorations appliquées : réduire et relier aux objectifs du plan, cibles et responsables, axes du tableau de bord prospectif appliqué au SI, saisonnalité, présentation en comité | 0,5 |
| 3 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats de l'annexe | 0,5 |
| 4 | Rythme de revue adapté à la saison : suivi hebdomadaire pendant l'hiver, revue mensuelle en comité de direction, bilan de fin de saison, revue complète avant l'hiver | 0,5 |

**Réponse attendue**

**Trois insuffisances** (0,5 pt) parmi :
1. **Un tableau de moyens et de volumes, sans cible ni responsable** : postes, stockage, processeurs, courriels, pages vues ; 24 indicateurs, aucun relié aux objectifs d'« ALTEVANE 2032 » ni aux skieurs ; sans cible, aucun chiffre ne dit si la situation est bonne ou mauvaise ; sans responsable, aucun n'appelle d'action.
2. **Une disponibilité qui masque l'essentiel** : 99,6 % sur douze mois, calculée sur l'année, paraît excellent, mais ces 35 heures d'arrêt pèsent très différemment selon le moment : trois heures de vente en ligne un samedi de vacances, six heures de billetterie aux caisses de Combrelaz à Noël, alors que 70 % du chiffre d'affaires se fait de décembre à mars ; la moyenne annuelle et la présentation identique toute l'année ignorent la saison.
3. **Les risques majeurs absents** : rien sur la vente en ligne (45 % des forfaits), sur les 420 bornes (300 pannes notées dans un cahier) ni sur les samedis ; les dépenses du SI ne sont connues qu'une fois par an.
4. **Un dispositif qui ne vit pas** : envoyé par courriel, ouvert par deux destinataires sur neuf, jamais examiné en comité ni revu depuis 2026, et qui coûte deux jours de travail par mois.

**La revue et trois améliorations** (0,5 pt) : un dispositif de pilotage s'améliore par une **boucle continue** : planifier (objectifs, indicateurs, cibles), faire (mesurer, diffuser), vérifier (examiner les résultats et l'utilité des indicateurs), agir (décider des actions, supprimer ou ajouter des indicateurs, revoir les cibles) ; la critique d'un reporting et le plan de revue suivent F09 § 4.3. Trois améliorations, parmi :
- **réduire et relier** : garder une douzaine d'indicateurs au plus, chacun relié à un objectif du plan (vendre en ligne, fiabilité, sobriété) et à une décision ; supprimer les volumes sans usage (courriels, processeurs), qui restent dans les outils de l'exploitation de la DSI ;
- **donner à chaque indicateur une cible, un seuil d'alerte et un responsable**, et un commentaire d'action quand le seuil est franchi ;
- **équilibrer les axes** selon le tableau de bord prospectif appliqué au SI (annexe 2.5) : contribution à l'entreprise (dépenses du SI suivies chaque trimestre et non une fois par an), orientation vers les utilisateurs et les skieurs (vente en ligne, bornes), excellence opérationnelle (incidents et délais de rétablissement), orientation vers le futur (avancement des projets du plan) ;
- **tenir compte de la saison** : mesurer la disponibilité sur les heures et les jours qui comptent (matinées de saison, samedis, vacances) plutôt que sur l'année ; un tableau d'hiver et un tableau d'intersaison ;
- **le présenter en comité** au lieu de l'envoyer : une page, quelques minutes en comité de direction, des décisions notées ; production automatisée, qui libère les deux jours mensuels.

**Deux indicateurs** (0,5 pt), chacun avec ses cinq champs :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Justification |
|---|---|---|---|---|---|---|
| client (orientation vers les utilisateurs) | Disponibilité de la vente en ligne aux heures de pointe de la saison | minutes de disponibilité du site et de l'application de 7 h à 11 h pendant la saison / minutes de ces plages horaires × 100 | supervision du site et de l'application (agence web) ; journal des incidents de la DSI | hebdomadaire pendant la saison, présentée le lundi ; mensuelle hors saison | au moins 99,5 % chaque semaine de la saison 2028-2029 (environ 8 minutes d'arrêt) et aucun arrêt de plus de 15 minutes un samedi, à toute heure | trois heures d'arrêt un samedi de vacances ; 45 % des forfaits vendus en ligne |
| processus (excellence opérationnelle) | Taux de bornes en service à l'ouverture des remontées | bornes en état de fonctionner à l'ouverture / 420 bornes × 100, moyenne de la semaine et valeur du samedi | état des bornes dans le logiciel de billetterie et de contrôle d'accès ; cahier de l'exploitation, puis outil commun de suivi des incidents | quotidienne pendant la saison, consolidée chaque semaine | au moins 99 % chaque jour (quatre bornes hors service au plus), 100 % le samedi | 300 pannes l'hiver dernier, notées hors de tout tableau de bord |

**Le rythme de revue adapté à la saison** (0,5 pt) :
- **pendant l'hiver** (de décembre à avril) : un point **chaque lundi** sur le week-end écoulé (vente en ligne, bornes, incidents du samedi), avec l'exploitation et le service commercial, comme le demande M. SEVRANDIER ; une **revue mensuelle** en comité de direction ;
- **à la fin de l'hiver** (mai) : un **bilan de saison** : cibles atteintes ou non, indicateurs utiles ou inutiles, actions pour l'hiver suivant ;
- **avant l'hiver** (octobre) : la **revue complète** du tableau de bord (indicateurs, cibles, responsables) en comité de direction, pour qu'il soit prêt à l'ouverture ;
- **hors saison** : un suivi mensuel allégé, tourné vers les activités d'été de Combrelaz et l'avancement des projets.

**Réponses tolérées**
- Autres indicateurs complets et justifiés par l'annexe : nombre d'incidents majeurs un samedi ou un jour de vacances, délai moyen de rétablissement des bornes, part des paiements en ligne refusés, dépenses du SI suivies chaque trimestre par rapport au budget de l'exercice (sans analyse d'écarts).
- Axe « processus » pour la vente en ligne, ou axe « client » pour les bornes, si le choix est justifié.
- Rythme de revue différent (tous les quinze jours pendant l'hiver), s'il est relié à la saison et aux samedis.
- Cycle d'amélioration continue présenté sous un autre nom, s'il comporte la mesure, l'examen, la décision et la mise à jour des indicateurs.

**Erreurs fréquentes**
- *Indicateurs génériques ou techniques* (`ET-18`), *sans les cinq champs* (`JUR-A02`).
- *Disponibilité annuelle reprise comme une preuve de performance* — 99,6 % sur l'année cache les heures qui comptent.
- *Construction d'un tableau de bord complet* au lieu de la revue demandée (`JUR-T07`).
- *Analyse d'écarts budgétaires* — exclue par l'énoncé.
- *Insuffisances citées sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord prospectif appliqué aux SI (*IT Balanced Scorecard*), Van Grembergen, 2001 | quatre perspectives : contribution à l'entreprise, orientation vers les utilisateurs, excellence opérationnelle, orientation vers le futur | `van_grembergen_it_bsc` ; F09 § 4.1 ; F01 ; annexe 2.5 | publié (modèle théorique) |
| Tableau de bord du SI, indicateurs à cinq champs, revue et amélioration continue | structure, critique d'un reporting, plan de revue | F09 § 4.1 à 4.3 ; F08 § 3 | notion de cours |
