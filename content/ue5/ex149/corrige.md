# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 149 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, dictionnaire de données et métadonnées ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données et indicateurs de qualité ; § 8.4, cycle de vie et archivage), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, tableau de bord et indicateurs ; § 7, pièges : corrélation et causalité, extrapolation), F09 performance du SI (§ 4.1, structure du tableau de bord du SI et axes ; § 4.2, indicateurs à cinq champs ; § 4.3, critique d'un suivi), F13 intelligence artificielle (§ 3, risques : biais, confidentialité, dépendance ; § 4, validation humaine et maîtrise de l'IA ; § 5, AI Act), F06 (ISO 15489-1), F02 § 1 (norme, référentiel et solution), F15 § 1 (personne chargée de la protection des données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 La qualité des observations des sciences participatives | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 4 |
| 2.2 Les méthodes d'analyse au service des publics | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model | 4 |
| 2.3 Le cycle de vie des fichiers de numérisation | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2 |
| 2.4 Le tableau de bord trimestriel du service du numérique | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| **Dossier 2 – Fiabiliser, analyser et gouverner les données et piloter le service du numérique** |  | **12** |

Répartition indicative : connaissances (gouvernance de la qualité des données ; méthodes d'analyse descriptive, exploratoire et prédictive et leur adaptation au modèle d'un établissement public ; étapes du cycle de vie et rôles selon le DAMA-DMBOK ; construction d'un tableau de bord du SI équilibré) environ 2,5 points (items 2.1-1, 2.2-1, 2.2-2, 2.3-1 et 2.4-1) ; analyse des annexes et recommandations environ 9,5 points, soit près de 80 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – La qualité des observations des sciences participatives (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », diagnostic d'observations transmises par deux canaux (application et formulaire) selon quatre dimensions de la qualité (ISO/IEC 25012), dictionnaire de trois attributs, trois règles de contrôle à la saisie ou à la validation, indicateur de qualité à cinq champs. Limites : aucune requête, aucun modèle de données, aucune règle de protection des espèces (la sensibilité d'une localisation est un fait) ; l'application de sciences participatives n'est pas ici un outil à situer dans une chaîne de valeur (dossier 1), et la demande de l'université est un usage des données, pas une relation à organiser.

**Annexes mobilisées** : annexe 2.1 (150 000 observations en 2028 : 105 000 par l'application, soit 70 %, avec date, heure et position relevées automatiquement et espèce choisie dans une liste ; 45 000 par le formulaire, soit 30 %, avec date et espèce en texte libre et point placé au centre de la commune quand seule la commune est indiquée ; photo facultative ; renvois de l'application quand le réseau est faible ; 20 validateurs, 12 bénévoles et 8 agents, sans règle écrite, observation validée jamais réexaminée ; au 31/12/2028, 90 000 validées (60 %), 6 000 refusées (4 %), 54 000 en attente (36 %) ; carte publique au mètre près, y compris pour la loutre d'Europe, la chouette chevêche et des orchidées rares, piétinement et cueillettes constatés en mars 2029 ; demande de l'équipe d'écologie de l'université sur quelque 11 000 observations d'amphibiens de 2021 à 2028 : validées, datées au jour près, localisées à moins de 100 m, sans doublon, décrites ; extrait : OBS-28-041207 et OBS-28-041208 identiques, « grenouille » au « début mai » au centre de la commune, Salamandre tachetée le « 09/06 » à 2 km près où un second validateur voit un triton palmé, validée, Loutre d'Europe à 5 m près affichée sur la carte publique, « crapaud » le « 03/09/28 » au centre de la commune, sans photo, validé ; contrôle de 1 000 observations : 6 % de doublons, 9 % d'espèces mal identifiées dont 40 sur 90 déjà validées, 18 % de localisations imprécises, 7 % de dates incomplètes, toutes du formulaire, 41 % sans photo) ; annexe 2.5 (ISO/IEC 25012, DAMA-DMBOK, RGPD) ; annexe 1.1 (7 000 observateurs majeurs, application développée en 2021 avec l'université, qui l'héberge, recherche et sciences participatives dans « Nature en partage 2033 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance de la qualité des données : dimensions (ISO/IEC 25012 ; unicité), dictionnaire de données, cycle de vie, rôles | 0,5 |
| 2 | Quatre dimensions diagnostiquées, chacune avec un constat de l'extrait ou du contrôle, sa cause et sa conséquence pour l'établissement | 1,5 |
| 3 | Entrée du dictionnaire de données pour trois attributs d'une observation : définition, format, règle de validité, source et propriétaire (caractère obligatoire, sensibilité ou diffusion en plus) | 1 |
| 4 | Trois règles de contrôle, à la saisie ou à la validation, reliées aux défauts constatés | 0,5 |
| 5 | Un indicateur de qualité des observations complet : formule, source, fréquence, cible, axe | 0,5 |

Quatre dimensions complètes (constat, cause, conséquence) donnent les 1,5 point de l'item 2 ; une dimension nommée sans cause ni conséquence vaut la moitié d'une dimension complète. Trois attributs décrits chacun par les cinq rubriques demandées (définition, format, règle de validité, source, propriétaire) donnent le point de l'item 3 ; deux attributs ainsi décrits, 0,5 point ; les autres rubriques du corrigé (caractère obligatoire, sensibilité ou diffusion) sont valorisées sans être exigées.

**Réponse attendue**

**La gouvernance de la qualité des données** (0,5 pt) : une donnée est de qualité si elle est apte à l'usage qu'on en attend ; une observation peut suffire à une carte de découverte et être inutilisable pour un article scientifique. ISO/IEC 25012, norme qui décrit un modèle de qualité des données (annexe 2.5), en retient notamment l'**exactitude** (la valeur correspond au réel : la bonne espèce, le bon lieu), la **complétude** (les valeurs attendues sont renseignées), la **cohérence** (mêmes formats et mêmes règles d'un canal à l'autre), l'**actualité** (la donnée est disponible et valable au moment de l'usage) et l'**accessibilité** (la donnée peut être obtenue par ceux qui en ont besoin, dans le contexte de leur usage) ; l'**unicité** (un fait du réel enregistré une seule fois) est une dimension usuelle (F07 § 8.3). La gouvernance de la qualité s'appuie sur :
- un **dictionnaire de données**, qui décrit chaque donnée (nom, définition, type et format, domaine de valeurs ou règle, source, propriétaire, sensibilité) et fixe une définition commune à tous les canaux (F07 § 1) ; il ne se confond pas avec un modèle de données ;
- la maîtrise du **cycle de vie** : la qualité se construit dès la création (contrôles à la saisie), se vérifie à l'usage (validation) et se maintient jusqu'à l'archivage ou à la suppression (F07 § 8.4) ;
- des **rôles** : un propriétaire qui décide des règles et du niveau de qualité attendu, un intendant qui les applique au quotidien, mesure et corrige (F07 § 8.1 ; DAMA-DMBOK, annexe 2.5) ;
- la **mesure** par des indicateurs et la correction à la source plutôt qu'un nettoyage ponctuel.
Les observations du Muséum n'ont ni dictionnaire, ni règle de validation écrite, ni responsable.

**Quatre dimensions de la qualité des observations** (1,5 pt), parmi les suivantes :

| Dimension | Constat (annexe 2.1) | Cause | Conséquence pour l'établissement |
|---|---|---|---|
| Unicité | 6 % de doublons au contrôle ; OBS-28-041207 et OBS-28-041208 identiques (même observateur, même espèce, même date et heure, même point), l'une validée, l'autre en attente | l'application renvoie une observation déjà partie quand le réseau est faible ; aucun contrôle des observations identiques à l'arrivée | effectifs et répartitions surestimés dans l'article de l'université ; temps des validateurs perdu alors que 54 000 observations attendent ; total de 150 000 observations gonflé |
| Exactitude (de l'espèce) | 9 % d'espèces mal identifiées, dont 40 observations sur 90 déjà validées ; Salamandre tachetée validée alors qu'un second validateur voit un triton palmé ; « crapaud » validé sans photo | espèce en texte libre dans le formulaire, photo facultative (41 % d'observations sans photo), critères propres à chaque validateur, observation validée jamais réexaminée | une observation « validée » ne garantit pas l'espèce : données inutilisables en l'état pour la recherche ; crédibilité du programme auprès de l'université et des réseaux de muséums atteinte |
| Exactitude et précision de la localisation (ou complétude) | 18 % de localisations imprécises (plus de 1 km, ou point au centre de la commune) ; « grenouille » et « crapaud » placés au centre de la commune ; Salamandre à 2 km près | le formulaire accepte la seule commune et place un point par défaut, sans signaler qu'il est fictif ; la précision n'est pas exigée | observations inutilisables pour l'université, qui demande moins de 100 m ; cartes faussées (faux regroupements au centre des communes) |
| Cohérence (formats entre canaux) et complétude de la date | 7 % de dates incomplètes ou en texte libre, toutes du formulaire : « début mai », « 09/06 » (9 juin ou 6 septembre ? année absente), « 03/09/28 », « hier » | date relevée automatiquement dans l'application, tapée librement dans le formulaire : deux canaux, deux règles | observations impossibles à dater au jour près, exclues de l'article et de toute analyse de l'évolution dans le temps |
| Actualité | 36 % des observations de 2028 (54 000) non encore examinées au 31/12/2028 | 20 validateurs pour 150 000 observations, sans ordre de priorité ; doublons et observations sans photo qui allongent l'examen | données validées disponibles avec retard ; observateurs découragés de ne pas voir leurs observations traitées |
| Confidentialité (diffusion selon la sensibilité), dimension usuelle liée à la sécurité des données | localisations au mètre près visibles par tous, y compris la Loutre d'Europe (OBS-28-071105, 5 m) et des orchidées rares ; piétinement et cueillettes autour d'une station signalée sur la carte | aucune règle ne distingue ce que voit le public, ce que voient les validateurs et ce que reçoivent les chercheurs | atteinte aux espèces que le Muséum veut faire connaître ; risque pour la réputation de l'établissement et de son programme |

La cause commune est **organisationnelle** : deux canaux aux règles différentes, aucune définition écrite d'une observation valide, « personne n'a jamais décrit nos données ».

**L'entrée du dictionnaire de données pour trois attributs** (1 pt). Exemple :

| Rubrique | Espèce observée | Date de l'observation | Localisation |
|---|---|---|---|
| Définition | espèce à laquelle l'observateur rattache l'individu vu ; elle est distinguée de l'**espèce validée**, attribut rempli par le validateur | jour, et si possible heure, où l'individu a été vu (et non jour de transmission) | point où l'individu a été vu, avec la précision de ce point |
| Type et format | code choisi dans la liste des espèces tenue par le Muséum, affiché avec le nom commun et le nom scientifique ; niveau d'identification précisé (espèce, genre) | date au format JJ/MM/AAAA, heure HH:MM facultative | coordonnées géographiques (latitude, longitude) et précision en mètres |
| Domaine de valeurs ou règle | uniquement les codes de la liste, dans l'application comme dans le formulaire ; une espèce inscrite sur la liste des espèces sensibles déclenche la règle de diffusion | date postérieure au lancement du programme et au plus tard égale à la date de transmission | précision renseignée ; une localisation réduite à la commune est marquée « communale » et n'est jamais présentée comme un point |
| Caractère obligatoire | obligatoire | obligatoire au jour près | obligatoire |
| Source | observateur (application, formulaire) ; espèce validée : validateur | relevée automatiquement par l'application ; choisie dans un calendrier dans le formulaire | position relevée par le téléphone, ou point placé par l'observateur sur la carte |
| Propriétaire | direction des collections et de la recherche | direction des collections et de la recherche | direction des collections et de la recherche |
| Sensibilité et diffusion | liste des espèces sensibles tenue par l'intendant | donnée liée à l'observateur, personne majeure : donnée personnelle (RGPD, annexe 2.5) | précise pour les validateurs et les chercheurs autorisés ; élargie à une maille de plusieurs kilomètres sur la carte publique pour les espèces sensibles ; donnée personnelle, car elle révèle les déplacements de l'observateur |

**Trois règles de contrôle** (0,5 pt), parmi :
- **à la saisie, les mêmes règles dans les deux canaux** : dans le formulaire, espèce choisie dans la liste, date choisie dans un calendrier et jamais postérieure à la transmission, point obligatoirement placé sur la carte avec sa précision ; la seule commune n'est plus acceptée, ou l'observation est marquée « communale » ;
- **à la saisie, un seul enregistrement par observation** : chaque observation reçoit dans le téléphone un identifiant unique, et un second envoi portant le même identifiant, ou le même observateur, la même espèce, la même date et heure et le même point, est écarté à l'arrivée ;
- **à la saisie, photo exigée** pour les espèces difficiles à identifier ou sensibles ; sans photo, l'observation reste une donnée de découverte, non validable pour la recherche ;
- **à la validation, une grille écrite commune** (ce qu'est une observation valide, niveau d'identification, photo nécessaire), une seconde validation pour les espèces sensibles ou sans photo, et un contrôle annuel d'un échantillon d'observations déjà validées ;
- **à la diffusion**, localisation élargie sur la carte publique pour les espèces de la liste sensible.

**Un indicateur de qualité des observations** (0,5 pt). Exemple :

| Nom | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'observations exploitables pour la recherche | observations validées, datées au jour près, localisées à moins de 100 m et sans doublon / observations transmises sur la période × 100 | export de l'application de sciences participatives ; contrôle annuel d'un échantillon par deux validateurs pour l'exactitude de l'espèce | trimestrielle, présentée au propriétaire ; contrôle d'échantillon annuel | au moins 80 % des observations transmises en 2030 | processus |

L'indicateur se lit avec les parts du contrôle (6 % de doublons, 18 % de localisations imprécises, 7 % de dates incomplètes, 36 % en attente) : chacune réduit la part des observations exploitables.

**Réponses tolérées**
- Autres attributs du dictionnaire (statut de validation, photo, observateur identifié par son pseudonyme), si les cinq rubriques demandées sont renseignées.
- Localisation imprécise rattachée à la complétude (la précision manque) plutôt qu'à l'exactitude, si la cause et la conséquence sont vues.
- Diffusion des espèces sensibles rattachée à l'accessibilité (qui voit quoi), si le constat de l'annexe est exploité.
- Indicateur de délai de validation (part des observations examinées dans les 30 jours) ou taux de doublons, s'il porte ses cinq champs et se relie à l'annexe.
- Chargée des sciences participatives proposée comme intendante des observations, un comité des validateurs tenant la grille commune, si la distinction entre décider et appliquer est respectée.

**Erreurs fréquentes**
- *Dimensions récitées sans les relier aux observations de l'extrait ni aux parts du contrôle* (`JUR-T01`, `JUR-T08`).
- *Dictionnaire de données confondu avec un modèle de données*, ou *requête de dédoublonnage, modèle de données* — exclus par l'énoncé (`JUR-T07`, `ET-23`).
- *Solution réduite à un nettoyage ponctuel des 150 000 observations* : sans contrôle à la saisie ni grille de validation, les défauts reviennent chaque année.
- *Indicateur sans formule, source, fréquence, cible ou axe*, ou générique (`ET-18`).
- *Analyse du droit de la protection des espèces* au lieu d'une règle de diffusion des données — hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012 (2008), modèle de qualité des données | exactitude, complétude, cohérence, actualité, accessibilité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| Dictionnaire de données ; unicité ; indicateurs de qualité | rubriques d'un dictionnaire ; dimension usuelle ; démarche de mesure | F07 § 1 et § 8.3 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | propriétaire et intendant ; qualité et métadonnées parmi les onze domaines | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | données personnelles des observateurs, exactes et protégées, en principe | `rgpd` ; annexe 2.5 | en vigueur |

---

### 2.2 – Les méthodes d'analyse au service des publics (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », trois questions de la directrice associées aux analyses descriptive, exploratoire et prédictive, avec données, limite et condition d'organisation, dans un établissement public dont environ un quart des produits sont des ressources propres ; appréciation critique d'une offre de prévision par l'IA. Limites : aucun calcul statistique, aucune requête, aucun nom de produit, aucune question de prix (la tarification relève de l'UE 3) ; aucune procédure de choix d'un prestataire ; ni chaîne décisionnelle à décrire, ni outils à comparer ; l'IA n'est pas présentée comme infaillible.

**Annexes mobilisées** : annexe 2.2 (billetterie, boutique et locations d'espaces : 5,3 M€, environ un quart des produits ; trois questions : évolution depuis 2023 par mois et par public et trajectoire des 450 000 entrées, profils des 9 500 titulaires du pass, séances du planétarium et classes refusées ; entrées de 300 000 en 2023 à 380 000 en 2028 : individuels de 185 000 à 235 000, élèves de 80 000 à 90 000, entrées des titulaires du pass de 35 000 à 55 000, planétarium de 92 000 à 110 000 ; entrées mensuelles de 2028, de 22 000 en janvier et en septembre à 40 000 en avril, aucun élève en juillet et en août ; 1 100 séances de 180 places remplies à environ 55 %, 260 complètes (mercredi, week-end, vacances), 420 à moins de la moitié (matins de semaine hors vacances) ; 350 demandes de classes refusées de mars à juin, séances du matin à moitié vides en janvier et en novembre ; billetterie depuis mars 2023, totaux mensuels avant, rouverture en 2022 ; refus téléphoniques enregistrés depuis septembre 2027 ; passages des titulaires depuis janvier 2025, ni âge ni composition du foyer, accompagnants non enregistrés ; météo jamais rapprochée ; calendrier scolaire ressaisi ; une chargée d'études, des chercheurs qui pratiquent la statistique sur leurs données, ni entrepôt ni outil ; offre : fiabilité de 98 % un an à l'avance, aucune préparation des données, copie de toutes les données, titulaires du pass compris, réutilisées pour tous les clients, modèle mis au point sur des parcs de loisirs et des sites touristiques, méthode confidentielle, abonnement de trois ans) ; annexe 2.5 (AI Act, RGPD) ; annexe 1.1 (produits de 22 M€ dont 15 M€ de contributions des membres, 450 000 entrées en 2033, offre pour les publics éloignés des musées, 90 000 élèves).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Analyses descriptive, exploratoire et prédictive définies par la question à laquelle chacune répond | 0,5 |
| 2 | Adaptation au modèle d'un établissement public dont environ un quart des produits sont propres : analyses au service de la mission et des ressources propres | 0,5 |
| 3 | Chacune des trois questions associée à une méthode, avec les données mobilisées et une limite tirée de l'annexe (0,5 par question) | 1,5 |
| 4 | Une condition d'organisation par question, appliquée au cas | 0,5 |
| 5 | Offre du prestataire appréciée : trois points de vigilance argumentés et suite proposée à la directrice | 1 |

**Réponse attendue**

**Les trois méthodes d'analyse** (0,5 pt) (F08 § 2) :
- l'analyse **descriptive** répond à « que s'est-il passé ? » : agrégats, évolutions, répartitions, comparaisons à une cible, présentés dans des tableaux de bord ;
- l'analyse **exploratoire** répond à « que montrent les données que l'on ne cherchait pas ? » : profils, groupes, motifs, valeurs inhabituelles, recherchés sans hypothèse arrêtée à l'avance ;
- l'analyse **prédictive** répond à « que va-t-il se passer ? » : estimation d'une valeur future ou d'une probabilité à partir de l'historique et de facteurs explicatifs, qui reste une estimation, à présenter en fourchette.
Elles se complètent et vont de la description à l'anticipation ; aucune ne décide à la place de la direction.

**L'adaptation au modèle de l'établissement** (0,5 pt) : le Muséum est un établissement public dont les contributions des membres (15 M€ sur 22 M€) financent l'essentiel de l'activité, mais dont la billetterie, la boutique et les locations d'espaces (5,3 M€) représentent environ un quart des produits. Les analyses ne servent donc pas d'abord à maximiser des recettes, comme dans une entreprise de loisirs : elles servent la **mission** (accueillir 450 000 entrées en 2033, ne plus refuser de classes, toucher des publics éloignés des musées, fidéliser les habitants) **et** les **ressources propres** (remplissage des séances, renouvellement des pass). Elles doivent aussi permettre de **rendre compte** aux membres de l'usage des moyens publics. Une séance du matin à moitié vide n'est pas seulement une recette perdue : c'est un créneau qui pourrait accueillir une classe refusée. Les indicateurs retenus mêlent donc fréquentation, diversité des publics et ressources, sans question de prix.

**Les trois questions de la directrice** (1,5 pt, 0,5 par question) :

| Question | Méthode | Données mobilisées | Une limite |
|---|---|---|---|
| 1. Évolution de la fréquentation depuis 2023, par mois et par public ; trajectoire des 450 000 entrées | **descriptive** : entrées par mois et par public, évolution, comparaison à la trajectoire. Lecture du tableau : de 300 000 à 380 000 entrées, mais la hausse de 2024 suit la réouverture et une année 2023 en partie reconstituée ; depuis 2024, le rythme est d'environ 12 000 à 13 000 entrées de plus par an (+ 15, + 10, + 15, + 10 milliers), moins que les 14 000 par an nécessaires pour atteindre 450 000 en 2033 : sans action, la trajectoire n'est pas tenue, d'autant que la hausse vient surtout des visiteurs individuels (+ 50 000) et des titulaires du pass (+ 20 000), les élèves ne progressant que de 10 000 | billets et entrées de la billetterie depuis mars 2023, réservations des groupes, passages des titulaires du pass, tableau de la chargée d'études | **rupture de la série** : avant mars 2023, seuls des totaux mensuels avec d'autres catégories de billets ; janvier et février 2023 sont reconstitués, et 2023 n'est donc pas comparable mois par mois ; les années d'avant la rénovation ne le sont pas du tout ; passages des titulaires enregistrés depuis 2025 seulement, leurs entrées de 2023 et 2024 étant des estimations de la direction des publics ; accompagnants des titulaires non comptés |
| 2. Qui sont les titulaires du pass, et existe-t-il des groupes aux habitudes différentes ? | **exploratoire** : regrouper les titulaires selon leurs habitudes (nombre de visites, jours et mois, séances du planétarium, ancienneté d'adhésion, code postal), sans groupes fixés à l'avance, puis interpréter les groupes avec la direction des publics | titulaires du pass (date d'adhésion, adresse) et passages au contrôle depuis janvier 2025, billets du planétarium | passages connus depuis 2025 seulement ; ni âge ni composition du foyer : « seul ou accompagné » ne peut pas être observé ; groupes décrits par des habitudes, non par des profils ; les données des titulaires sont des données personnelles (annexe 2.5) |
| 3. Séances pleines ou à moitié vides ; séances et créneaux des classes à prévoir, période par période | **prédictive** : estimer, par période (semaine, jour, demi-journée), la demande des séances et des classes à partir de l'historique des ventes et des demandes de classes, du calendrier scolaire et de la météo, pour ajuster le nombre de séances et les créneaux réservés aux classes ; la partie « pourquoi » est d'abord une analyse descriptive des séances | séances du planétarium (places vendues par séance depuis mars 2023), réservations des groupes avec les refus, calendrier scolaire, météo quotidienne | **la demande n'est pas observée** : une séance complète ou une classe refusée masque la demande non satisfaite, et les refus au téléphone ne sont enregistrés que depuis septembre 2027 ; historique court (depuis mars 2023) ; météo jamais rapprochée des entrées ; une corrélation (séances pleines pendant les vacances) n'est pas une explication certaine (F08 § 7) ; la prévision est une fourchette, pas une certitude |

**Une condition d'organisation par question** (0,5 pt), par exemple :
- **question 1** : des **définitions communes** (ce qu'est une entrée, un visiteur, un public), une table de correspondance entre les anciennes et les nouvelles catégories de billets, et un propriétaire des données de fréquentation (la direction des publics) ; les exports du tableur font place à une base commune aux analyses ;
- **question 2** : le **respect des données personnelles** des titulaires : finalité déterminée (proposer des activités), données limitées à ce qui est nécessaire, analyses conduites sur des données où les noms sont remplacés par un code, avis de la personne chargée de la protection des données ; et, pour connaître la composition des foyers, une question facultative au renouvellement du pass ;
- **question 3** : des **compétences d'analyse** que la direction des publics n'a pas : un binôme entre la chargée d'études, qui connaît les publics, et un chercheur de l'établissement ou de l'université, qui pratique l'analyse statistique ; l'enregistrement systématique de toutes les demandes de classes refusées ; la décision (nombre de séances, créneaux réservés aux classes) reste à la directrice des publics et au responsable du planétarium.

**L'offre du prestataire** (1 pt ; trois points de vigilance argumentés sans suite proposée à la directrice : 0,5 point), parmi :
- **une promesse de fiabilité invérifiable** : « 98 % un an à l'avance » ne dit ni ce qui est mesuré, ni sur quelles données ; avec un historique commencé en mars 2023 et une demande non observée (séances complètes, classes refusées), aucune prévision ne peut être garantie. Une IA n'est pas infaillible : ses prévisions sont des estimations à éprouver ;
- **un modèle mis au point ailleurs** : les parcs de loisirs et les sites touristiques n'ont ni groupes scolaires, ni planétarium, ni mission publique ; un modèle appris sur d'autres publics porte leurs **biais** et peut se tromper systématiquement (F13 § 3) ;
- **« aucune préparation des données »** : le modèle héritera de la rupture de 2023, des refus non enregistrés et de l'absence de profils ; la qualité des données conditionne celle des prévisions (F07 § 8.3) ;
- **les données personnelles** : copier toutes les données de la billetterie, titulaires du pass compris, et les réutiliser pour les autres clients du prestataire va contre les principes de finalité déterminée et de données limitées à ce qui est nécessaire (RGPD, annexe 2.5) ; seules les données utiles, sans identité, devraient être transmises, dans un cadre contractuel qui en fixe l'usage ;
- **une méthode confidentielle** : des prévisions livrées sans explication ne peuvent être ni comprises ni discutées ; le personnel qui les utilisera doit avoir un niveau suffisant de maîtrise de l'IA, exigé depuis le 2 février 2025 (AI Act, annexe 2.5), et la décision reste humaine (F13 § 4) ;
- **la dépendance** : abonnement de trois ans, modèle et prévisions qui restent chez le prestataire, rien sur la reprise des données à la fin.
**Suite proposée** : ne pas souscrire l'offre en l'état ; commencer par l'analyse descriptive et la fiabilisation des données (question 1, enregistrement des refus), puis, si la directrice le souhaite, un essai limité : prévoir la saison 2028 sans la connaître et comparer aux entrées réelles, avec des données réduites et sans identité, une méthode expliquée et des clauses sur l'usage et la restitution des données. Aucune procédure de choix d'un prestataire n'est à organiser.

**Réponses tolérées**
- Sur la trajectoire, conclusion inverse (établissement sur la trajectoire), si elle s'appuie sur la moyenne de 2023 à 2028 et en signale la fragilité.
- Question 1 rattachée à une analyse descriptive prolongée d'une analyse diagnostique (expliquer pourquoi les élèves progressent peu), si la description est d'abord vue.
- Question 3 traitée par une analyse descriptive des séances puis une analyse prédictive, ou par des scénarios (prudent, central, favorable), si la limite de la demande non observée est vue.
- Autres conditions d'organisation (entrepôt de données simple, démarche progressive, comité de pilotage des analyses), si elles sont appliquées au cas.
- Essai de l'offre présenté comme une preuve de concept, si ses conditions (données réduites, mesure de la fiabilité, décision humaine) sont données.

**Erreurs fréquentes**
- *IA présentée comme infaillible*, offre acceptée sur la foi des « 98 % » (`ET-19`) ; *IA générative confondue avec l'apprentissage automatique* (`ET-09`).
- *Corrélation présentée comme causalité* (`ET-26`) ; *données d'avant extrapolées sans précaution*, par exemple la série d'avant mars 2023 comparée telle quelle (`JUR-D06`).
- *Analyses réduites à la recherche de recettes*, sans la mission de l'établissement public, ou *grille de prix et tarification* — hors de la question.
- *Calcul statistique, modèle de prévision décrit techniquement* — exclus par l'énoncé (`JUR-T07`).
- *Méthodes récitées sans les données ni les limites de l'annexe* (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Méthodes d'analyse descriptive, exploratoire et prédictive | définitions et choix | F08 § 2 | notion de cours |
| Corrélation et causalité ; extrapolation | prudence d'interprétation | F08 § 7 ; `erreurs_types.md` (ET-26) | notion de cours |
| Risques et gouvernance de l'IA | biais, confidentialité, dépendance, validation humaine | F13 § 3 et § 4 | notion de cours |
| Règlement (UE) 2024/1689 (AI Act), modifié par le règlement (UE) 2026/1744 | maîtrise de l'IA du personnel depuis le 02/02/2025, application générale depuis le 02/08/2026, en principe | `ai_act` ; F13 § 5 ; annexe 2.5 | en vigueur, application échelonnée |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités déterminées, données limitées à ce qui est nécessaire, en principe | `rgpd` ; annexe 2.5 | en vigueur |

---

### 2.3 – Le cycle de vie des fichiers de numérisation (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », appliquées à deux catégories de fichiers de numérisation en suivant le projet de politique de conservation fourni ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) », rôles de propriétaire, d'intendant, de producteur et de dépositaire. Limites : durées fixées par l'établissement et données dans l'annexe ; aucune règle du code du patrimoine, aucune durée légale, aucune analyse juridique ; la numérisation est ici un cycle de vie de fichiers, sans cartographie du parcours d'une pièce (dossier 1) ; les versions conservées relèvent du cycle de vie, sans mesure d'empreinte (dossier 3).

**Annexes mobilisées** : annexe 2.3 (environ 120 000 spécimens photographiés et 600 modèles 3D depuis 2016 ; métadonnées des prises de vue dans un tableur à part ; fichiers bruts, 96 To, tous conservés depuis 2016 ; versions de travail des images, 40 To, sans usage après validation, conservées sans limite ; images de référence, 12 To, validées par le conservateur, dans la base d'images hébergée par un laboratoire de l'université ; modèles 3D, 24 To, 8 versions en moyenne par modèle, toutes conservées ; données des chercheurs associés, 28 To, sur les disques du laboratoire et chez l'université ; disques remplis à 90 %, achat annuel de disques ; personne ne décide de la suppression ; aucun rôle désigné ; projet de politique de 2028 jamais validé : bruts 1 an après validation, versions de travail 3 mois, images de référence et modèles finals conservés tant que le spécimen figure dans les collections avec copie d'archivage relue chaque année, données des chercheurs jusqu'à 2 ans après le programme, accord de la personne désignée avant toute suppression, métadonnées enregistrées avec le fichier) ; annexe 2.5 (DAMA-DMBOK, ISO 15489-1) ; annexe 1.1 (laboratoire de numérisation du centre de conservation, service du numérique de 7 personnes, portail des collections de « Nature en partage 2033 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Étapes du cycle de vie (création, stockage, usage, archivage, suppression) et rôles de la gouvernance de l'information selon le DAMA-DMBOK | 0,5 |
| 2 | Cycle de vie de deux catégories de fichiers, de la création à la suppression ou à l'archivage, avec les durées et le sort final du projet de politique (0,5 par catégorie) | 1 |
| 3 | Rôles de propriétaire, d'intendant, de producteur et de dépositaire attribués au sein de l'établissement, avec ce que fait chacun | 0,5 |

**Réponse attendue**

**Le cycle de vie et les rôles** (0,5 pt) : toute donnée passe par cinq étapes, **création, stockage, usage, archivage et suppression** (F07 § 8.4) ; pour chacune, on fixe la durée d'usage courant, l'archivage éventuel, le sort final et la personne qui en décide. ISO 15489-1 pose le même principe pour les documents d'activité : des règles écrites, de la création au sort final (annexe 2.5 ; F06). Le DAMA-DMBOK, référentiel de bonnes pratiques et non norme (annexe 2.5 ; F02 § 1), place la gouvernance des données au centre de ses onze domaines, dont la qualité, les métadonnées, le stockage et les documents et contenus (F07 § 8.2). Le DAMA-DMBOK décrit notamment le **propriétaire**, responsable métier qui **décide**, et l'**intendant**, qui **applique** au quotidien (annexe 2.5 ; F07 § 8.1). On y ajoute usuellement ceux qui **créent** les données (producteurs), ceux qui les **utilisent**, et celui qui les **garde** techniquement sans décider de leur usage (dépositaire).

**Le cycle de vie de deux catégories de fichiers** (1 pt, 0,5 par catégorie). Exemple :

| Étape | Fichiers bruts des prises de vue | Images de référence |
|---|---|---|
| Création | prise de vue par un technicien du laboratoire, plusieurs fichiers par spécimen ; métadonnées (numéro d'inventaire, date, technicien, appareil, réglages) enregistrées avec le fichier dès la prise de vue, et non plus dans un tableur à part | retouche d'un fichier brut par un technicien, puis validation par le conservateur du domaine ; métadonnées enregistrées avec l'image |
| Stockage | disques du laboratoire (96 To aujourd'hui) | base d'images des conservateurs, hébergée par un laboratoire de l'université |
| Usage | produire l'image de référence ou le modèle 3D ; usage courant **jusqu'à la validation, puis 1 an** | publications, prêts, médiation, futur portail des collections, **tant que le spécimen figure dans les collections** |
| Archivage | aucun | **copie d'archivage sur un second support, au centre de conservation, relue chaque année** |
| Suppression ou sort final | **suppression** au terme de l'année qui suit la validation, avec l'accord de la personne désignée ; les bruts des spécimens déjà validés depuis plus d'un an, l'essentiel des 96 To, sont à supprimer dès l'adoption de la politique | **conservation définitive** |

Autres catégories possibles : **versions de travail des images et versions intermédiaires des modèles 3D** (création par les retouches successives ; stockage sur les disques du laboratoire ; usage jusqu'à la validation de l'image ou du modèle final, puis 3 mois ; aucun archivage ; suppression : les 40 To de versions de travail des images, sans usage, et la plupart des 8 versions par modèle 3D) ; **données des chercheurs associés** (création par les chercheurs ; stockage sur les disques du laboratoire et chez l'université ; usage pendant le programme de recherche, puis 2 ans ; remise au chercheur et à son établissement, ou archivage au Muséum des données qui documentent des spécimens ; suppression des copies du laboratoire).

Appliquer la politique libère l'essentiel des disques du laboratoire, remplis à 90 %, sans rien perdre de ce qui doit durer : c'est l'image de référence et le modèle final, archivés, qui documentent le spécimen.

**Les quatre rôles pour les fichiers de numérisation** (0,5 pt). Exemple :

| Rôle | Qui | Ce qu'il fait |
|---|---|---|
| Propriétaire | la direction des collections et de la recherche | **décide** : fait valider la politique de conservation par la directrice, fixe les usages autorisés et les accès (portail, prêts, chercheurs), désigne la personne qui autorise les suppressions, arbitre avec les conservateurs qui veulent « tout garder » |
| Intendant | M. Corentin QUINTERAC, responsable de la numérisation | **applique** : tient l'inventaire des fichiers et de leurs métadonnées, propose chaque trimestre la liste des fichiers arrivés au terme de leur durée, fait appliquer la politique au laboratoire, suit les dépôts des chercheurs, signale les écarts au propriétaire |
| Producteurs | les techniciens du laboratoire (fichiers bruts, versions de travail, images et modèles) ; les conservateurs, qui valident les images de référence ; les chercheurs associés (données déposées) | **créent et décrivent** : enregistrent les métadonnées à la création, signalent la validation qui fait courir les durées, trient et décrivent leurs dépôts avant la fin de leur programme |
| Dépositaire | le service du numérique, M. Nicolas DERSANVAL (disques du laboratoire, copie d'archivage au centre de conservation) ; le laboratoire de l'université (base d'images et espace de stockage), avec des durées à convenir | **garde** : stocke, fait relire chaque année la copie d'archivage, exécute les suppressions décidées, sans décider de l'usage ni du sort des fichiers |

Le rôle qui manque aujourd'hui est celui du propriétaire : « personne ne décide de la suppression », et le service du numérique, simple dépositaire, a raison de ne pas décider à sa place.

**Réponses tolérées**
- Autres catégories traitées (versions de travail, modèles 3D, données des chercheurs), si les cinq étapes sont renseignées avec les durées du projet de politique.
- Directrice de l'établissement proposée comme propriétaire, ou chaque conservateur pour son domaine, si le rôle de décision est décrit.
- Rôle d'utilisateur (médiation, communication, futur portail, chercheurs) mentionné en plus des quatre rôles demandés.
- Rôles présentés sous la forme d'une matrice de responsabilités (réalise, rend compte, consulté, informé), si les quatre rôles y figurent.

**Erreurs fréquentes**
- *Cycle de vie réduit à l'archivage*, ou *durées inventées* au lieu de celles du projet de politique (`JUR-T08`).
- *Conservation sans limite défendue « au cas où »*, ou *achat de disques présenté comme la solution*.
- *Service du numérique présenté comme propriétaire des fichiers* : il en est dépositaire ; gouvernance confondue avec la gestion des disques.
- *Règles du code du patrimoine ou durées légales* — exclues par l'énoncé (`JUR-T07`).
- *Cartographie du parcours d'une pièce* ou *mesure de l'empreinte du stockage* — hors de la question (dossiers 1 et 3).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données | création, stockage, usage, archivage, suppression | F07 § 8.4 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| ISO 15489-1, gestion des documents d'activité (concepts et principes), édition de 2016 | règles écrites de la création au sort final | `iso_15489_1` ; F06 ; annexe 2.5 | en vigueur |
| Rôles de producteur et de dépositaire | création et garde des données, sans décision sur leur usage | notion de cours (non décrite dans F07 ; dépositaire déjà retenu dans ex134) | notion de cours |

---

### 2.4 – Le tableau de bord trimestriel du service du numérique (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », tableau de bord trimestriel du comité de direction en quatre axes (IT Balanced Scorecard), un indicateur par axe justifié par l'annexe, deux indicateurs complets. Limites : aucune analyse d'écarts, aucune refacturation, aucun coût complet, aucun calcul au-delà d'une lecture ; les sauvegardes non testées et les comptes actifs sont des indicateurs de risque, sans cadre de référence de sécurité (dossier 3) ; la panne de la billetterie est un indicateur, sans mission d'audit (dossier 3) ; les bornes hors service sont un constat, sans contrat (dossier 1).

**Annexes mobilisées** : annexe 2.4 (demande de la directrice : une page par trimestre sur ce qui fonctionne, ce qui menace, ce que coûte le numérique et ce qu'il prépare ; aucun tableau de bord ; 180 incidents notés au premier trimestre 2029 dans le tableur de M. DERSANVAL, sans ceux reçus par les autres agents ; 3 jours ouvrés en moyenne, 50 incidents sans date de résolution, aucun délai fixé ; billetterie en ligne : 99,9 %, 99,1 % et 100 %, panne de 6 heures un samedi des vacances d'hiver ; 7 séances annulées sur 280 ; 4 bornes sur 12 hors service depuis plus de deux mois ; sauvegardes jamais restaurées à l'essai ; 30 comptes de vacataires partis toujours actifs sur 45 ; dépenses de 2028 : 1 200 k€, dont personnel 420, abonnements 250, maintenance 180, matériel 150, site 90, dépannages urgents 70, études et projets nouveaux 40, soit un peu plus de 5 % des produits, et environ 3 % pour les études et projets) ; annexe 2.5 (IT Balanced Scorecard) ; annexe 1.1 (service du numérique de 7 personnes, dépenses du SI d'environ 1,2 M€, « Nature en partage 2033 » : portail en 2031, galerie « Vivant en mouvement »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Construction d'un tableau de bord du SI équilibré : objectifs, indicateurs restreints, axes, cibles et seuils, destinataire et fréquence, équilibre performance, risques et coûts | 0,5 |
| 2 | Quatre axes, un indicateur par axe justifié par un constat de l'annexe 2.4, performance, risques et coûts représentés (0,25 par indicateur) | 1 |
| 3 | Deux indicateurs complets : formule, source, fréquence, cible et axe (0,25 par indicateur) | 0,5 |

**Réponse attendue**

**La construction d'un tableau de bord du SI équilibré** (0,5 pt) : un tableau de bord est un ensemble **restreint** d'indicateurs reliés aux objectifs de son destinataire, avec des cibles, des seuils d'alerte, une tendance et un commentaire, pour décider (F08 § 3 ; F09 § 4.1). Il se construit à partir des objectifs (ici, ceux que fixe la directrice et « Nature en partage 2033 »), puis des questions de décision, des indicateurs, de leurs sources et de leur fréquence. L'IT Balanced Scorecard (annexe 2.5) l'organise en quatre axes : **contribution** à l'organisation (coûts), **utilisateurs** (service rendu aux équipes et aux publics), **excellence opérationnelle** (fonctionnement du service, continuité, sécurité) et **orientation future** (préparation de l'avenir). L'équilibre entre **performance, risques et coûts** évite les angles morts : un service disponible mais dont les sauvegardes n'ont jamais été testées, ou peu coûteux parce qu'il n'investit pas, ne sert pas l'établissement. Un tableau de bord **trimestriel** destiné au comité de direction est stratégique : une page, quelques indicateurs, et non l'inventaire des incidents (F09 § 4.1). Chaque indicateur porte une formule, une source, une fréquence, une cible et un axe, un responsable et, si possible, une action associée ; sa source doit être fiable, ce qui suppose d'enregistrer tous les incidents dans un même outil, au lieu du tableur actuel qui en ignore une partie.

**Quatre axes, un indicateur par axe, dont deux complets** (1 pt pour les quatre indicateurs justifiés, 0,5 pt pour deux indicateurs complets). Exemple :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Constat de l'annexe 2.4 |
|---|---|---|---|---|---|---|
| utilisateurs (client) : performance | Disponibilité de la billetterie en ligne | heures de disponibilité / heures du mois × 100, relevé mensuel, et nombre de pannes de plus d'une heure un jour d'ouverture | disponibilité publiée par l'éditeur, complétée par les signalements de la direction des publics | mensuelle, présentée chaque trimestre | au moins 99,5 % chaque mois et aucune panne de plus d'une heure un samedi ou pendant les vacances | 99,1 % en février 2029, panne de 6 heures un samedi des vacances d'hiver, aucune vente en ligne, file aux caisses |
| excellence opérationnelle (processus) : risques | Part des applications critiques dont la restauration a été testée avec succès | applications critiques restaurées avec succès lors d'un essai au cours du trimestre / applications critiques × 100 | comptes rendus des essais de restauration du service du numérique | trimestrielle | 100 % d'ici fin 2029, en commençant par le logiciel de gestion des collections | sauvegarde chaque nuit du serveur du logiciel de gestion des collections, aucune restauration d'essai jamais faite |
| contribution (financier) : coûts | Dépenses du SI rapportées aux produits de l'établissement | dépenses du SI cumulées depuis le 1er janvier / produits cumulés sur la même période × 100, avec le détail par poste | progiciel de gestion financière mis à disposition par la métropole | trimestrielle (cumul) | au plus 6 % des produits, avec la part des dépannages urgents en baisse | 1 200 k€ en 2028, un peu plus de 5 % des produits, dont 70 k€ de dépannages urgents par des prestataires |
| orientation future (apprentissage) | Part des dépenses du SI consacrées aux études et projets de « Nature en partage 2033 » | dépenses d'études et de projets nouveaux / dépenses du SI × 100 | progiciel de gestion financière, dépenses rattachées aux projets | trimestrielle (cumul) | au moins 10 % en 2030 (portail des collections en 2031, galerie « Vivant en mouvement ») | 40 k€ en 2028, environ 3 % des dépenses du SI |

Le corrigé donne les quatre indicateurs complets ; deux suffisent pour l'item 3. Le tableau de bord est présenté chaque trimestre au comité de direction par l'administrateur (l'administratrice) général(e) et M. DERSANVAL, avec pour chaque indicateur sa valeur, sa cible, sa tendance et l'action engagée.

**Réponses tolérées**
- Part des comptes de personnes parties désactivés dans les 48 heures (30 comptes de vacataires partis toujours actifs sur 45) à la place de l'indicateur de restauration, sur l'axe des risques.
- Part des séances du planétarium réalisées (7 annulées sur 280) ou part des bornes interactives en service (8 sur 12) sur l'axe des utilisateurs.
- Délai de résolution des incidents ou part des incidents résolus dans le délai fixé (3 jours en moyenne, 50 sans date, aucun délai) sur l'axe de l'excellence opérationnelle, si le tableau comporte par ailleurs un indicateur de risque.
- Axes nommés autrement (service rendu, fonctionnement et risques, coûts, préparation de l'avenir) ou indicateur environnemental, social ou de gouvernance intégré à un axe, si l'équilibre performance, risques et coûts est respecté.

**Erreurs fréquentes**
- *Indicateurs génériques*, *sans les cinq champs* ou *sans lien avec un constat de l'annexe* (`ET-18`) ; *tableau de bord limité aux indicateurs techniques*, sans coûts ni risques (`JUR-A02`).
- *Nombre d'incidents présenté comme une mesure de la performance*, ou *inventaire de tous les constats* au lieu d'une page pour le comité de direction.
- *Analyse d'écarts sur budget, refacturation aux directions ou coût complet* — exclus par l'énoncé (`JUR-T07`).
- *Sauvegardes et comptes traités comme une politique de sécurité à construire* — hors de la question (dossier 3).
- *Constats cités sans les chiffres de l'annexe* (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord du SI ; indicateurs à cinq champs ; niveaux stratégique et de pilotage | structure, équilibre, critique d'un suivi | F08 § 3 ; F09 § 4.1 à 4.3 | notion de cours |
| Tableau de bord prospectif appliqué aux SI (*IT Balanced Scorecard*), Van Grembergen, 2001 | quatre axes : contribution, utilisateurs, excellence opérationnelle, orientation future | `van_grembergen_it_bsc` ; F09 § 4.1 ; annexe 2.5 | publié (modèle théorique) |
