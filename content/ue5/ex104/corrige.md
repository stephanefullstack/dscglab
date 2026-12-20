# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 104 — Dossier 2 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire ; § 6, entrepôt, lac de données et données de référence ; § 7, interopérabilité ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 3, tableau de bord et indicateurs ; § 4, qualité d'un extrait ; § 5, choix et critique d'une représentation, biais, corrélation et causalité), F09 performance du SI (§ 4.1, structure du tableau de bord du SI et axes ; § 4.2, indicateurs à cinq champs), F01 § 6 (tableau de bord du SI et axe durabilité), F02 § 1 (norme, référentiel, modèle), F14 § 4 (indicateurs du numérique responsable), F15 § 1 et 2 (délégué à la protection des données, registre), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 L'architecture des données et l'interopérabilité des résultats | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) ; `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4 |
| 2.2 Les délais de rendu des résultats | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.3 Le cycle de vie et la gouvernance des données d'analyse | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2 |
| 2.4 Le tableau de bord du système d'information | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) ; `1.2.e` Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) | 4 |
| **Dossier 2 – Organiser, analyser et gouverner les données et piloter la performance du système d'information** |  | **14** |

Répartition indicative : connaissances (entrepôt de données, lac de données et données de référence ; interopérabilité et ses niveaux ; chaîne de traitement ; règles de représentation et biais de lecture ; étapes du cycle de vie ; rôles de la gouvernance des données et DAMA-DMBOK ; tableau de bord du SI, tableau de bord prospectif appliqué au SI, indicateur à cinq champs) environ 3 points (la moitié des items 2.1 a-1, 2.2 a-1, 2.2 b-1, 2.3-1, 2.3-2 et 2.4-1, l'item 2.1 b-1 et le tiers de l'item 2.4-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 2.1 – L'architecture des données et l'interopérabilité des résultats (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », appréciation d'un entrepôt existant au regard de trois besoins (tendances sur plusieurs années, alerte rapide, réutilisation de données brutes) et évolution vers une architecture combinant entrepôt, données de référence, lac de données et flux d'alerte ; `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », organisation des échanges de résultats avec les clients et avec les instruments, sur les plans technique et organisationnel. Limites : aucun modèle de données, aucune requête, aucun schéma XML, aucun choix de produit ; aucun détail technique des échanges ; les logiciels de gestion de laboratoire existants restent en place (leur remplacement, leur cartographie et le portefeuille de projets relèvent du dossier 1).

**Annexes mobilisées** : annexe 2.3 (historique conservé par les logiciels des laboratoires rachetés depuis leur mise en service) ; annexe 2.1 (entrepôt de 2019 alimenté par le seul logiciel des laboratoires historiques ; environ 500 000 des 1,4 million d'échantillons absents ; rechargement complet chaque nuit passé de deux à sept heures, inachevé à 8 h trois fois en janvier 2028 ; sites des clients décrits différemment ; environ 60 To de données brutes sur des disques locaux, 10 To de plus par an, fichiers mal nommés ; trois besoins ; PDF ressaisis, deux personnes à temps plein et une dizaine d'erreurs chez le groupe laitier ; deux demandes d'API ; libellés et unités différents ; une trentaine de fabricants et environ 150 interfaces) ; annexe 1.1 (trois logiciels de gestion de laboratoire, environ 400 instruments connectés, portail en PDF, entrepôt de 2019, DSI de 24 personnes, objectifs 1 et 2 de « VELMORANE 2031 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Entrepôt de données défini (orienté sujet, intégré, historisé, non volatile, structuré pour l'analyse) et apprécié au regard des trois besoins, avec les chiffres de l'annexe (intégration partielle, chargement complet de sept heures, aucune donnée brute) | 0,5 |
| a-2 | Architecture proposée, chaque composante justifiée par un besoin : entrepôt alimenté par les trois logiciels en chargement incrémental, avec reprise de l'historique des laboratoires rachetés, référentiel des données de référence (sites, paramètres, unités), lac de données des données brutes décrites par des métadonnées, flux d'alerte au fil de l'eau | 1 |
| a-3 | Deux limites de l'architecture proposée, appliquées au cas | 0,5 |
| b-1 | Interopérabilité définie, avec ses niveaux (technique, syntaxique, sémantique, organisationnel) | 0,5 |
| b-2 | Échanges avec les clients : API et fichier en format ouvert, nomenclature commune, rapport PDF maintenu, contrat d'interface, fin des ressaisies | 1 |
| b-3 | Échanges avec les instruments : passerelle d'acquisition commune et format commun ouvert, exigence de formats ouverts à l'achat, catalogue des interfaces et responsabilités | 0,5 |

**Réponse attendue**

*2.1 a) – L'entrepôt actuel et l'architecture orientée données*

**L'entrepôt de données et son appréciation** (0,5 pt) : un entrepôt de données est une base **orientée sujet, intégrée, historisée et non volatile**, alimentée par les logiciels de production et structurée pour l'analyse (faits et dimensions) ; il sert le pilotage et les indicateurs stables (F07 § 1 et 6). Celui de VELMORANE Analyses ne répond plus aux trois besoins :
- **il n'est plus intégré** : alimenté par le seul logiciel des laboratoires historiques, il ignore les quatre laboratoires rachetés, soit environ 500 000 des 1,4 million d'échantillons (plus d'un tiers) ; le groupe laitier, dont les 40 sites sont suivis par des laboratoires historiques et rachetés, ne peut pas obtenir ses tendances sur cinq ans ; de plus, faute de **données de référence** communes, un même site est décrit de plusieurs façons et ne peut pas être suivi dans le temps ;
- **il n'est pas fait pour l'alerte** : chargé une fois par nuit, et désormais en sept heures parce qu'il est vidé puis rechargé en totalité, il donne au mieux les données du lendemain matin (et pas toujours à 8 h), alors que l'industriel des plats cuisinés veut être alerté dans l'heure ;
- **il ne contient pas les données brutes** : courbes, spectres et images (environ 60 To, 10 To de plus par an) restent sur des disques locaux, mal rattachés aux échantillons, ce qui empêche le projet de comptage des colonies.
Conclusion : l'entrepôt reste utile au pilotage, mais il doit être étendu et complété ; il ne peut pas tout faire seul.

**L'architecture proposée** (1 pt), chaque composante répondant à un besoin :
1. **Un entrepôt alimenté par les trois logiciels de gestion de laboratoire**, par une couche d'intégration commune (extraction, transformation, chargement) et un **chargement incrémental** : seules les données nouvelles ou modifiées depuis la veille sont chargées, ce qui ramène le chargement à une durée courte malgré la croissance ; il historise les résultats des neuf laboratoires et répond au besoin de tendances par site sur plusieurs années (besoin 1). Une **reprise initiale de l'historique** conservé dans les deux logiciels des laboratoires rachetés depuis leur mise en service (annexe 2.3), rattaché aux codes de sites du référentiel, donne au groupe laitier ses cinq ans de tendances sans attendre 2033.
2. **Un référentiel de données de référence** (gestion des données de référence, *Master Data Management*, écrit en toutes lettres pour ne pas le confondre avec la gestion des terminaux mobiles) : un code unique pour chaque client et chaque site de prélèvement, une nomenclature commune des paramètres, des unités et des méthodes, avec les correspondances vers les codes des trois logiciels. C'est la condition des tendances par site (besoin 1) et des échanges avec les clients (question b).
3. **Un lac de données pour les données brutes** des instruments : stockage de données hétérogènes, au schéma défini à la lecture (F07 § 1 et 6.2), où chaque fichier est rattaché au numéro de l'échantillon et décrit par des **métadonnées** (instrument, méthode, laboratoire, date, résultat validé correspondant) dans un catalogue ; il rend possible la réutilisation des images pour le projet d'intelligence artificielle (besoin 3) et remplace les disques locaux. Le lac complète l'entrepôt, il ne le remplace pas.
4. **Un flux d'alerte au fil de l'eau** : au moment de la validation, le résultat est transmis à un service qui le compare au seuil contractuel du client et le prévient dans l'heure (besoin 2) ; l'alerte ne passe pas par l'entrepôt, qui reste le support de l'analyse.
Cette architecture sépare les usages des logiciels sources : si une source change, seule son alimentation est à reprendre.

**Deux limites** (0,5 pt) parmi :
- **sans gouvernance, le lac devient un « marécage »** de fichiers inutilisables : il exige des métadonnées, des propriétaires et des durées de conservation (question 2.3) ; conserver 10 To de plus chaque année « au cas où » a aussi un coût et une empreinte environnementale ;
- **la qualité dépend du référentiel** : tant que trois logiciels coexistent, les correspondances de codes des clients, des sites et des paramètres sont à maintenir ; un référentiel mal tenu propage ses erreurs dans l'entrepôt, le lac et les échanges ;
- **la charge et les compétences** : une DSI de 24 personnes doit acquérir des compétences d'architecture et d'ingénierie des données ; le projet se conduit par étapes (entrepôt et référentiel d'abord, lac ensuite) ;
- **les données brutes restent dans les formats des fabricants** : sans conversion, elles ne sont lisibles qu'avec leurs logiciels ;
- **l'alerte engage** : un seuil contractuel mal tenu à jour, ou une alerte manquée, nuirait à la confiance du client ; l'alerte suppose un résultat validé et une règle écrite avec le client.

*2.1 b) – Les échanges de résultats*

**L'interopérabilité** (0,5 pt) est la capacité de systèmes hétérogènes à échanger des données et à les utiliser sans intervention manuelle (F07 § 7). Elle se joue à quatre niveaux : **technique** (moyen d'échange, API), **syntaxique** (format : XML, JSON, CSV), **sémantique** (même sens des données : nomenclature des paramètres, des unités, des méthodes) et **organisationnel** (processus, responsabilités, engagements entre les parties). Le programme demande les plans technique et organisationnel.

**Les échanges avec les clients** (1 pt) :
- **une API** pour les clients qui la demandent (le groupe laitier, l'exploitant de réseaux d'eau) : une interface documentée par laquelle leur système reçoit ou récupère automatiquement leurs résultats validés, dans un **format ouvert et normalisé** (JSON ou XML), avec un accès réservé à chaque client et des versions annoncées à l'avance ;
- **un fichier structuré en format ouvert** (CSV, par exemple), téléchargeable sur le portail à côté du PDF, pour les clients plus petits qui veulent « au moins un fichier que l'on puisse ouvrir dans un tableur » ;
- **une même nomenclature** pour tous les laboratoires : codes des paramètres, unités, méthodes, expression d'un résultat inférieur au seuil de quantification, codes des sites, issus du référentiel de la question a ; sans elle, l'API transmet les ambiguïtés actuelles (un même paramètre sous plusieurs libellés et unités) ;
- **le rapport d'essais en PDF reste le document de référence**, émis à partir des mêmes résultats validés : les données échangées et le rapport doivent concorder ;
- **sur le plan organisationnel** : un **contrat d'interface** avec chaque client qui se raccorde (données transmises, délai, format et version, traitement des corrections et des incidents, interlocuteurs) ; un catalogue des API et un responsable désigné (direction commerciale pour la relation, DSI pour le service) ; la confidentialité des résultats de chaque client.
Effet attendu : la fin des ressaisies (deux personnes à temps plein et une dizaine d'erreurs par an chez le groupe laitier) et des résultats « directement exploitables », deuxième objectif de « VELMORANE 2031 ».

**Les échanges avec les instruments** (0,5 pt) :
- au lieu d'environ 150 interfaces particulières, une **passerelle d'acquisition commune** reçoit les fichiers des instruments, les convertit dans **un format commun, ouvert et documenté**, puis les transmet au bon logiciel de gestion de laboratoire et, pour les données brutes, au lac de données : un connecteur par modèle d'instrument, et non plus un par couple instrument-logiciel ;
- **à l'achat** de tout nouvel instrument, exiger un export dans un format ouvert et documenté, et associer la DSI au choix ;
- **sur le plan organisationnel** : un catalogue des interfaces avec, pour chacune, son responsable, et un test avant toute nouvelle version du logiciel d'un instrument, pour ne plus découvrir les ruptures en production.

**Réponses tolérées**
- Architecture présentée sous la forme d'une plateforme unique qui réunit lac et entrepôt (*lakehouse*), si les besoins d'historique, de données brutes et d'alerte sont tous traités.
- Alerte obtenue par des chargements très fréquents de l'entrepôt, si le candidat montre qu'ils tiennent le délai d'une heure et que le chargement incrémental est en place.
- Exemples de formats normalisés propres à un secteur, s'ils sont présentés en principe et sans détail technique.
- Référentiel des données de référence intégré à l'entrepôt plutôt que distinct, si son rôle de code commun est expliqué.

**Erreurs fréquentes**
- *Entrepôt de données confondu avec un lac de données* (`ET-24`), ou lac présenté comme un « entrepôt moderne » qui le remplace.
- *Architecture proposée sans lien avec les trois besoins*, ou *liste de technologies* (`JUR-T03`, `JUR-T08`).
- *Interopérabilité traitée sur le seul plan technique* (`ET-36`) — sans nomenclature commune ni contrat d'interface, une API transmet des données que le client ne peut pas utiliser.
- *Détail technique des échanges ou schéma XML* — exclus par l'énoncé (`JUR-T07`).
- *Abréviation « MDM » employée seule* (`ET-13`) — à écrire en toutes lettres.
- *Remplacement des trois logiciels proposé comme réponse* — hors de la question, qui fait évoluer l'architecture avec les logiciels existants.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt de données, lac de données, données de référence | définitions et choix d'une architecture | F07 § 1 et 6 | notion de cours |
| Interopérabilité : niveaux technique, syntaxique, sémantique, organisationnel ; API et formats ouverts | principes, sans détail technique | F07 § 7 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines de l'architecture, de l'intégration et de l'interopérabilité, des données de référence et des métadonnées | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |

---

### 2.2 – Les délais de rendu des résultats (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », appliquée aux délais de rendu des neuf laboratoires, avec le traitement de trois défauts de qualité (définitions différentes, horodatages manquants, doublons de réanalyses) décrit et non exécuté ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés », critique de quatre graphiques et choix d'une représentation pour trois publics. Limites : aucun calcul statistique, aucun nom de logiciel exigé ; l'intégrité des résultats et les modifications de résultats ne sont pas en cause (dossier 3) ; la planification des analyses dans les laboratoires non plus (dossier 1).

**Annexes mobilisées** : annexe 2.2 (trois façons de calculer le délai : point de départ, point d'arrivée, jours ouvrés ou calendaires ; enregistrement le lundi des échantillons du vendredi après-midi et du samedi ; 8 % de dates de réception manquantes ; 3 % de lignes de réanalyses ; extrait de six lignes ; quatre graphiques ; délais promis de 2 à 10 jours ouvrés selon l'analyse ; sondage : 70 % des rapports en trois jours ou moins, 18 % entre quatre et sept, 12 % au-delà ; réclamations passées d'environ 300 à environ 600 ; demande de M. CAMPERNOT ; trois publics) ; annexe 1.1 (neuf laboratoires, cinq historiques et quatre rachetés, trois logiciels de gestion de laboratoire, portail, objectifs 1 et 2 de « VELMORANE 2031 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement décrite étape par étape, appliquée aux délais (collecte des horodatages dans les trois logiciels, nettoyage, structuration selon une définition commune et un grain, analyse, restitution) ; les responsables sont appréciés en complément | 1 |
| a-2 | Traitement des trois défauts : définition commune documentée (de la réception à la mise à disposition, comparée au délai promis) ; horodatages manquants signalés, mesurés et corrigés à la source ; réanalyses rattachées à un seul échantillon | 1 |
| b-1 | Critique des quatre graphiques (camembert à douze parts, axe tronqué et comparaison de délais calculés différemment, moyenne unique qui masque les retards et objectif uniforme, courbes sans légende ni unité) | 0,5 |
| b-2 | Pour chacun des trois publics, une représentation adaptée et le diagnostic qu'elle permet (0,5 pt par public) | 1,5 |

**Réponse attendue**

*2.2 a) – La chaîne de traitement des données des délais*

**La chaîne de traitement** (1 pt) transforme des données de production en information pour décider : collecte, nettoyage, structuration, analyse, restitution (F08 § 1 ; `JUR-D01`). Appliquée aux délais :
1. **Collecte** : chaque jour, extraction depuis les trois logiciels de gestion de laboratoire des événements de chaque échantillon horodatés (réception, enregistrement, début d'analyse, validation, mise à disposition du rapport), avec le laboratoire, la famille d'analyses, le client et le **délai promis** ; la DSI construit l'alimentation, les laboratoires garantissent la saisie.
2. **Nettoyage** : traitement des défauts ci-dessous, avec un **journal des rejets et des corrections** et un taux de qualité suivi par laboratoire.
3. **Structuration** : application de la définition commune, calcul du délai et de chaque étape, stockage dans l'entrepôt au grain de l'**échantillon** (une ligne par échantillon), avec les axes d'analyse : laboratoire, famille d'analyses, client, date et jour de réception, étape.
4. **Analyse** : description (part des échantillons rendus dans le délai promis, répartition des délais) puis exploration des causes (étape où le temps se perd, jour de réception, analyses confiées à un autre laboratoire, réanalyses).
5. **Restitution** : un tableau par public (question b), rafraîchi chaque jour pour les laboratoires, chaque mois pour la direction.
Rôles : M. CAMPERNOT, propriétaire de la définition et des cibles ; un intendant par laboratoire pour la qualité de la saisie ; la responsable des données de la DSI pour le dictionnaire et la chaîne.

**Le traitement des trois défauts** (1 pt) :
- **Des définitions différentes** : on ne compare pas aujourd'hui des délais mesurés de l'enregistrement à la validation, en jours ouvrés, avec d'autres mesurés de la réception à la mise à disposition, en jours calendaires. Définition commune, écrite dans le dictionnaire : le délai de rendu court **de la réception de l'échantillon à la mise à disposition du rapport au client** (ce que vit le client), dans l'unité du délai promis (jours ouvrés), et le résultat principal est le **respect du délai promis** pour cette analyse. L'extrait le montre : l'échantillon 28-A-01245, reçu le vendredi 7 janvier à 16 h, affiche « 2 jours ouvrés » parce que le délai part de l'enregistrement du lundi ; le client, lui, a attendu jusqu'au mercredi, et jusqu'au vendredi 14 pour le rapport après réanalyse. Les délais déjà calculés sont recalculés à partir des dates, et non repris.
- **Des horodatages manquants** (8 % des échantillons) : ne pas les écarter en silence, ce qui biaise le délai (les échantillons de la boîte de dépôt et des transporteurs disparaissent du calcul), ni les inventer ; les **signaler**, mesurer leur part par laboratoire, utiliser à titre provisoire la date d'enregistrement en la marquant comme estimée, et surtout **corriger à la source** : date et heure de réception enregistrées automatiquement à l'arrivée de l'échantillon (lecture de l'étiquette, saisie obligatoire), y compris pour les dépôts de nuit (ligne 28-F-00311 : délai « non calculé »).
- **Des doublons** (3 % des lignes) : une réanalyse n'est pas un nouvel échantillon ; rattacher les lignes de même numéro à **un seul échantillon**, dont le délai va de la première réception au rapport final reçu par le client, et garder la réanalyse comme une information (part des échantillons réanalysés), sans la supprimer.

*2.2 b) – Les représentations visuelles et le diagnostic*

**Critique des quatre graphiques** (0,5 pt) — une représentation se choisit selon le message, et se lit avec ses biais (F08 § 5) :
1. **Le camembert à douze parts** est illisible au-delà de quelques parts, d'autant que sept parts font moins de 3 % avec des couleurs voisines ; et il montre des volumes, pas des délais : il ne répond pas à la question posée. Des barres triées suffiraient.
2. **Les barres à l'axe tronqué** : en commençant à 3,0 jours, l'axe transforme un écart de 0,3 jour en une barre quatre fois plus haute ; surtout, les deux groupes ne mesurent pas la même chose (de l'enregistrement à la validation, en jours ouvrés, d'un côté ; de la réception à la mise à disposition, en jours calendaires pour F, G et H mais en jours ouvrés pour I, de l'autre) : la comparaison n'a pas de sens, et la barre des laboratoires rachetés mêle déjà deux unités.
3. **La moyenne unique en vert** rassure à tort : la moyenne masque la dispersion (dans le sondage, 12 % des rapports au-delà de sept jours) ; l'objectif de cinq jours est le même pour toutes les analyses alors que les délais promis vont de 2 à 10 jours ouvrés ; les échantillons sans date sont écartés. Les réclamations, passées d'environ 300 à environ 600, contredisent le voyant vert : c'est le risque d'ancrage sur un chiffre flatteur.
4. **Les neuf courbes sans légende ni unité** ne permettent ni d'identifier un laboratoire ni de savoir ce qui est mesuré.

**Une représentation et un diagnostic par public** (1,5 pt, 0,5 par public) :

| Public | Représentation adaptée | Diagnostic qu'elle permet |
|---|---|---|
| Comité de direction (chaque mois) | **barres horizontales triées** de la part des rapports rendus dans le délai promis, par laboratoire, avec une **ligne de cible** ; à côté, une **courbe** de cette part sur douze mois pour le groupe, avec légende et unité | quels laboratoires et quelles familles d'analyses ne tiennent pas l'engagement, si la situation s'améliore, où décider (moyens, organisation de la réception en fin de semaine, analyses confiées à un autre laboratoire) |
| Directeurs de laboratoire (chaque jour) | **histogramme de la répartition des délais** (et non une moyenne) et **barres empilées par étape** (attente avant enregistrement, analyse, validation, mise à disposition), par famille d'analyses et par jour de réception ; liste des échantillons en passe de dépasser le délai promis | **où et pourquoi** le retard se forme : attente du week-end avant l'enregistrement, analyses de contaminants confiées à un autre laboratoire, réanalyses, validation en attente ; action le jour même sur les échantillons menacés |
| Clients (sur le portail) | **suivi de l'échantillon par étapes** (reçu, en analyse, validé, rapport disponible) avec la date de rendu prévue ; pour les grands clients, la part de leurs rapports rendus dans le délai promis, chaque mois | « où en est mon échantillon ? » : le client sait s'il sera servi à temps et le constate ; moins d'appels et de réclamations |

Le diagnostic reste prudent : un lien entre jour de réception et retard peut tenir à un facteur commun (les analyses longues arrivent peut-être plus souvent en fin de semaine) ; une corrélation n'est pas une causalité (F08 § 5) et se vérifie par famille d'analyses avant de décider.

**Réponses tolérées**
- Définition commune en jours calendaires, ou en heures, si elle est unique, documentée et comparée au délai promis exprimé dans la même unité.
- Jauges ou indicateurs « puces » pour le comité de direction, s'ils portent une cible et une référence.
- Diagramme en boîte pour la répartition des délais, présenté en principe, sans calcul.
- Traitement provisoire des horodatages manquants par exclusion, si elle est signalée, mesurée et accompagnée d'une correction à la source.

**Erreurs fréquentes**
- *Chaîne réduite à un outil de visualisation* (`ET-05`, `JUR-D02`) — sans définition commune ni nettoyage, le plus bel outil affiche des délais faux.
- *Doublons ou valeurs manquantes supprimés sans être signalés ni corrigés à la source* (F08 § 4 et § 7).
- *Moyenne présentée comme suffisante*, ou *nouvel objectif unique pour toutes les analyses*.
- *Corrélation présentée comme causalité* (`ET-26`).
- *Calcul statistique entrepris*, ou *recalcul de tous les délais de l'extrait* — non demandé ; l'extrait sert à illustrer.
- *Représentations proposées sans le diagnostic qu'elles permettent* (`JUR-T03`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle : collecte, nettoyage, structuration, analyse, restitution | étapes et rôles | F08 § 1 ; F07 § 6 | notion de cours |
| Qualité d'un extrait : doublons, valeurs manquantes, correction à la source | méthode | F08 § 4 ; F07 § 8.3 | notion de cours |
| Choix et critique d'une représentation ; biais de lecture ; corrélation et causalité | graphiques adaptés, axe tronqué, moyenne, ancrage | F08 § 5 | notion de cours |

---

### 2.3 – Le cycle de vie et la gouvernance des données d'analyse (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », appliquées aux résultats d'analyse et aux données brutes des instruments, avec des durées de conservation données comme des faits ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) », répartition des rôles de propriétaire, d'intendant et de comité. Limites : RGPD en principe d'après l'annexe 2.5, sans fondement des traitements, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucune exigence d'accréditation à analyser ; aucune donnée de santé ; l'intégrité des résultats et son audit relèvent du dossier 3.

**Annexes mobilisées** : annexe 2.3 (résultats et rapports conservés depuis 2008 ; cinq ans au moins pour l'accréditation, dix ans pour environ 300 clients ; données brutes conservées sans limite, environ 60 To ; contacts des clients, préleveurs ; aucune règle d'archivage ni de suppression, sauvegardes de tout chaque semaine ; aucun propriétaire ; « date du résultat » et seuil de quantification définis différemment ; données personnelles limitées, aucune donnée de santé) ; annexe 2.1 (10 To de plus par an, réutilisation des images pour un projet d'IA) ; annexe 2.5 (RGPD, DAMA-DMBOK, ISO/IEC 25012) ; annexe 1.1 (neuf laboratoires, accréditation, objectifs 3 et 4 de « VELMORANE 2031 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Étapes du cycle de vie rappelées ; règles appliquées aux résultats et rapports (durée de cinq ou dix ans selon le client, archivage en lecture seule, purge tracée) et aux données brutes (fin du « au cas où », rattachement au résultat, suppression avec lui, exception gouvernée pour le projet d'IA) | 1 |
| 2 | Rôles appliqués au cas d'après le DAMA-DMBOK : propriétaires par domaine, intendants coordonnés par la responsable des données, comité des données et ses décisions ; la place de la DSI dépositaire et du délégué à la protection des données est appréciée en complément | 1 |

Une règle par étape pour chacune des deux catégories (résultats et rapports, données brutes) et les trois rôles demandés suffisent pour la note entière ; les règles sur les données personnelles sont appréciées en complément.

**Réponse attendue**

**Le cycle de vie et ses règles** (1 pt) : les données passent par cinq étapes, **création, stockage, usage, archivage et suppression** (F07 § 8.4) ; pour chaque catégorie, on fixe une durée d'utilité courante, une durée de conservation, un sort final et un responsable. Aujourd'hui, le cycle s'arrête à l'usage : rien n'est archivé ni supprimé, et la sauvegarde copie tout chaque semaine. Règles proposées (durées illustratives, à arrêter par les propriétaires avec la direction qualité et le délégué à la protection des données) :

| Données | Création et stockage | Usage courant | Archivage | Suppression |
|---|---|---|---|---|
| Résultats validés, rapports d'essais et informations sur les échantillons | enregistrés dans les logiciels de gestion de laboratoire, rapports déposés sur le portail ; définitions communes (date du résultat, résultat inférieur au seuil de quantification) | en ligne pendant deux ans environ (consultation par les clients, réclamations, tendances) | archive en lecture seule, moins coûteuse, jusqu'au terme de la durée exigée : cinq ans, ou dix ans pour les quelque 300 clients dont le contrat le prévoit (la durée la plus longue applicable au client l'emporte) | purge programmée et tracée au terme de la durée, sauf conservation motivée et décidée (litige en cours) |
| Données brutes des instruments | versées au lac de données, rattachées au numéro d'échantillon et décrites par leurs métadonnées | accessibles pendant la période où un résultat peut être réexaminé (quelques mois) | archive compressée, liée au résultat, pendant la durée de conservation de ce résultat (cinq ans, ou dix ans pour les clients dont le contrat le prévoit) | supprimées avec le résultat auquel elles se rapportent ; fin de la conservation « au cas où » (60 To, 10 To de plus par an) ; exception : un jeu d'images retenu pour le projet d'IA, sur décision du propriétaire et du comité, avec sa finalité et sa durée |
| Données personnelles (contacts des clients, préleveurs, identifiants des techniciens) | collectées pour la relation avec le client et la traçabilité de l'échantillon | mises à jour (une partie des 9 000 contacts a quitté l'entreprise cliente) | le nom du préleveur et l'identifiant du technicien suivent le résultat, car ils servent sa traçabilité | contacts supprimés après la fin de la relation, dans un délai fixé ; données inutiles (téléphone personnel d'un préleveur) non collectées |

Le RGPD veut des données limitées à ce qui est nécessaire et une **conservation limitée** (annexe 2.5) : les règles s'appliquent aussi aux sauvegardes et aux tableurs extraits. Supprimer ce qui n'a plus d'utilité réduit aussi le stockage et son empreinte (objectif 4 du plan).

**Les rôles de la gouvernance de l'information** (1 pt) : le DAMA-DMBOK, référentiel de bonnes pratiques et non norme (annexe 2.5 ; F02 § 1), place la gouvernance au centre de la gestion des données et distingue celui qui décide des données de celui qui les tient au quotidien (F07 § 8.1 et 8.2). Répartition proposée, illustrative et non normative :
- **des propriétaires par domaine**, membres de la direction, qui fixent les définitions, la qualité attendue, les droits d'accès, les durées et autorisent les réutilisations : la **directrice qualité** (Mme VERDALIAC) pour les résultats, les méthodes et les données brutes ; le **directeur des opérations** (M. CAMPERNOT) pour les échantillons et les délais ; le **directeur commercial** pour les clients, les sites et les contacts. Ils répondent aux questions restées sans réponse : qui autorise l'extraction des résultats de 2018, qui autorise la réutilisation des images ;
- **des intendants des données**, un par laboratoire (un technicien ou un qualiticien référent), coordonnés par la **responsable des données** de la DSI (Mme CORVESANT) : ils tiennent le dictionnaire, appliquent les définitions communes, contrôlent la qualité (exactitude, complétude, cohérence : ISO/IEC 25012, annexe 2.5) et déclenchent les purges ;
- **la DSI**, dépositaire technique : stockage, sécurité, sauvegardes, exécution des archivages et des suppressions ;
- **le délégué à la protection des données** (M. LAMBRUSSEAU) : il conseille et contrôle la conformité des données personnelles et tient le registre ; il n'est pas propriétaire des données (F15 § 1 et 2) ;
- **un comité des données**, réuni chaque trimestre et présidé par un membre du comité de direction, qui réunit propriétaires, responsable des données, DSI et délégué : il arbitre les définitions communes, valide les durées de conservation et les demandes de réutilisation, suit les indicateurs de qualité.

**Réponses tolérées**
- Durées d'usage courant différentes, si elles sont justifiées par l'usage et respectent les durées données par l'annexe.
- Directrice qualité seule propriétaire de toutes les données d'analyse, si les clients et les délais ont aussi un propriétaire.
- Responsable des données de l'entreprise (*Chief Data Officer*) proposé pour présider le comité, à titre illustratif.
- Suppression des données brutes au bout de cinq ans même quand le résultat est gardé dix ans, si le candidat la justifie (sobriété, coût du stockage) et précise qu'il faut vérifier que le contrat du client ne vise que les résultats.

**Erreurs fréquentes**
- *Cycle de vie réduit à l'archivage*, ou *durées fixées sans tenir compte de celles de l'annexe*.
- *Conservation illimitée des données brutes défendue au nom d'un usage futur hypothétique* — contraire à une gestion du cycle de vie et à la sobriété ; une réutilisation se décide et se documente.
- *Délégué à la protection des données présenté comme propriétaire des données ou responsable de la sécurité* (`ET-29`).
- *Gouvernance réduite à un outil ou à la seule conformité au RGPD* — elle repose sur des rôles et des décisions.
- *Analyse juridique* (fondement des traitements, droits des personnes, sanctions) ou *exigences d'accréditation analysées* — exclues par l'énoncé.
- *Données de santé évoquées* — les laboratoires n'en traitent aucune.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, exactitude, conservation limitée, sécurité, délégué à la protection des données, en principe | `rgpd` ; F15 § 1 et 2 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| ISO/IEC 25012 (2008), modèle de qualité des données | caractéristiques de la qualité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| Cycle de vie des données | création, stockage, usage, archivage, suppression | F07 § 8.4 | notion de cours |

---

### 2.4 – Le tableau de bord du système d'information (4 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », tableau de bord unique pour le comité de direction et le comité stratégique ; §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.e` « Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) », indicateurs attendus par la charte du fonds, intégrés aux axes et non isolés. Limites : aucune analyse d'écarts, aucun coût complet, aucun calcul exigeant une calculatrice ; aucune règle de publication d'informations de durabilité (dossier 3) ; la politique de sécurité et l'IA de détection ne sont pas en cause (dossier 3).

**Annexes mobilisées** : annexe 2.4 (charte du fonds : indicateurs ESG chaque semestre, numérique : énergie et durée d'usage des équipements, cybersécurité, accessibilité, gouvernance des usages de l'IA ; premier tableau en juillet 2028 ; suivi actuel : dépenses une fois par an, environ 5,5 M€, environ 6 % du chiffre d'affaires et environ 4 € par échantillon ; environ 14 000 tickets ; trois arrêts du logiciel des laboratoires historiques dont neuf heures ; 75 % des rapports sur le portail dans l'heure ; incidents de sécurité non recensés ; 30 % des salariés sensibilisés ; environ 400 MWh pour la salle informatique ; postes remplacés tous les quatre ans ; portail jamais évalué pour l'accessibilité ; aucun inventaire des usages de l'IA ; demande de la présidente) ; annexe 2.5 (tableau de bord prospectif appliqué au SI) ; annexe 1.1 (1,4 million d'échantillons, 860 salariés, comité stratégique où siège le fonds, objectifs 2, 3 et 4 de « VELMORANE 2031 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Tableau de bord du SI défini (ensemble restreint d'indicateurs reliés aux objectifs, avec cibles et responsables, pour décider) ; suivi actuel apprécié avec les chiffres de l'annexe (moyens seulement, aucune performance, aucun risque, coûts connus une fois par an, rien de ce qu'attend le fonds) | 0,5 |
| 2 | Structure : quatre perspectives du tableau de bord prospectif appliqué au SI couvrant performance, risques et coûts ; indicateurs E, S et G intégrés aux perspectives, et non en liste séparée ; destinataires et rythmes (comité de direction chaque mois, comité stratégique chaque semestre) ; cibles, seuils d'alerte et responsables | 1,5 |
| 3 | Quatre indicateurs complets (formule, source, fréquence, cible, axe), dont au moins deux ESG, chacun relié à un constat de l'annexe (0,5 pt par indicateur) | 2 |

**Réponse attendue**

**Le tableau de bord du SI et le suivi actuel** (0,5 pt) : un tableau de bord du SI est un **ensemble restreint d'indicateurs**, reliés aux objectifs de l'entreprise, assortis de cibles, de seuils d'alerte et de responsables, présentés pour décider (F08 § 3 ; F09 § 4.1). Le suivi actuel de la DSI n'en est pas un :
- il ne mesure que des **moyens** : les dépenses (environ 5,5 M€), connues une fois par an et par nature, et le nombre de tickets (environ 14 000) ; aucun indicateur n'a de cible ;
- il ignore la **performance** qui compte pour les laboratoires et les clients : trois arrêts du logiciel des laboratoires historiques, dont neuf heures un lundi, et des rapports dont un quart n'arrive pas sur le portail dans l'heure ;
- il ignore les **risques** : incidents de sécurité non recensés, 30 % seulement des salariés sensibilisés, tous au siège ;
- il ne dit rien de ce qu'attend le **fonds** (énergie, durée d'usage, cybersécurité, accessibilité, usages de l'IA), alors que le premier tableau est attendu en juillet 2028.

**La structure du tableau de bord** (1,5 pt) : une page, douze indicateurs au plus (demande de la présidente), organisée selon les **quatre perspectives du tableau de bord prospectif appliqué au SI** (annexe 2.5 ; F09 § 4.1), qui équilibrent **coûts** (contribution), **performance** (utilisateurs et clients, excellence opérationnelle) et **risques** (excellence opérationnelle, futur) ; les indicateurs **E, S et G** sont placés dans ces perspectives, et non dans une liste à part (programme, partie 1.2), et sont repérés pour que l'extrait présenté au fonds soit tiré du même tableau.

| Perspective | Question à laquelle elle répond | Indicateurs (fiches détaillées ci-dessous) |
|---|---|---|
| Contribution à l'entreprise (coûts) | combien coûte le SI rapporté à l'activité ? | coût du SI par échantillon traité |
| Orientation vers les utilisateurs et les clients (performance) | les résultats arrivent-ils vite aux clients ? | part des rapports mis à disposition sur le portail dans l'heure suivant leur validation |
| Excellence opérationnelle (performance, risques, environnement) | les laboratoires peuvent-ils travailler, les risques sont-ils maîtrisés, l'empreinte baisse-t-elle ? | disponibilité des logiciels de gestion de laboratoire ; incidents de sécurité ; consommation électrique de la salle informatique (E) ; durée d'usage des postes de travail (E) |
| Orientation vers le futur (capacités et gouvernance) | l'entreprise se prépare-t-elle à ses risques et à ses nouveaux usages ? | salariés sensibilisés à la cybersécurité (S) ; usages de l'IA inventoriés et validés (G) |

Destinataires et rythmes : **chaque mois au comité de direction**, les indicateurs de performance et de risque, avec la tendance, la cible, le seuil d'alerte franchi ou non et l'action décidée ; **chaque semestre au comité stratégique**, la synthèse des quatre perspectives, dont les indicateurs ESG attendus par la charte du fonds (premier tableau en juillet 2028). Chaque indicateur a un **responsable** à la DSI ou dans les métiers ; les dépenses du SI sont suivies chaque trimestre, et non plus une fois par an ; le tableau est revu chaque année.

**Quatre indicateurs, dont au moins deux ESG** (2 pts, 0,5 par indicateur complet et justifié), parmi :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Constat de l'annexe 2.4 |
|---|---|---|---|---|---|---|
| processus | Disponibilité des logiciels de gestion de laboratoire pendant les heures d'ouverture | heures de fonctionnement de chacun des trois logiciels pendant les heures d'ouverture des laboratoires / heures d'ouverture × 100 | supervision des serveurs et journal des incidents de la DSI | mensuelle, synthèse semestrielle | au moins 99,5 % chaque mois pour chacun des trois logiciels et aucun arrêt de plus de deux heures | trois arrêts en 2027, dont neuf heures un lundi, échantillons enregistrés sur papier |
| client | Part des rapports mis à disposition sur le portail dans l'heure suivant leur validation | rapports disponibles sur le portail moins d'une heure après leur validation / rapports validés × 100 | horodatages de validation des logiciels de gestion de laboratoire et de publication du portail | mensuelle | au moins 95 % fin 2028 dans les neuf laboratoires, contre 75 % dans les laboratoires historiques en janvier 2028 | rapports validés après 18 h publiés le lendemain |
| financier | Coût du SI par échantillon traité | dépenses du SI du trimestre / échantillons traités au cours du trimestre | dépenses du SI suivies dans le progiciel de gestion intégré ; logiciels de gestion de laboratoire pour les échantillons | trimestrielle, cumul annuel | au plus 4 € par échantillon en 2028 et 2029, comme en 2027, pendant que l'activité croît | dépenses connues une fois par an seulement |
| processus | Nombre d'incidents de sécurité, dont ceux ayant interrompu un laboratoire ou exposé des données de clients | nombre d'incidents de sécurité recensés sur le mois, dont nombre d'incidents ayant interrompu un laboratoire ou exposé des données de clients | registre des incidents de sécurité, à créer par la DSI | mensuelle, synthèse semestrielle | tous les incidents recensés et analysés dès avril 2028 ; aucun incident ayant interrompu un laboratoire plus de quatre heures | incidents non recensés ; la charte attend un suivi des incidents |
| environnement | Consommation électrique de la salle informatique du siège | somme des MWh relevés au compteur dédié sur douze mois glissants | compteur dédié de la salle informatique | relevé mensuel, présentée chaque semestre | au plus 340 MWh en 2030, contre environ 400 MWh en 2027 (−15 %) | seule mesure d'énergie disponible |
| environnement | Durée moyenne d'usage des postes de travail | somme des durées d'usage des postes retirés du parc dans l'année / nombre de postes retirés | inventaire du parc de la DSI | annuelle, présentée au comité stratégique | au moins six ans pour les postes remplacés à partir de 2029, contre quatre ans aujourd'hui, et réemploi des postes retirés | postes remplacés tous les quatre ans |
| social | Taux de salariés sensibilisés à la cybersécurité | salariés ayant suivi la sensibilisation au cours des douze derniers mois / effectif × 100, par laboratoire | plateforme de sensibilisation ; effectifs de la direction des ressources humaines | trimestrielle, synthèse semestrielle | au moins 90 % dans chacun des neuf laboratoires fin 2028, contre 30 %, tous au siège | sensibilisation limitée au siège |
| gouvernance | Part des usages de l'IA inventoriés et validés | usages de l'IA validés par l'instance désignée / usages recensés dans l'inventaire × 100 | inventaire des usages de l'IA tenu par la DSI ; comptes rendus de l'instance | semestrielle | inventaire établi au 30 juin 2028 et 100 % des usages validés fin 2028 | aucun inventaire ; usages non validés |

La consommation électrique ne suffit pas à l'axe environnemental : la durée d'usage des équipements, dont la fabrication pèse lourd, compte autant (F14 § 4) ; l'objectif est de réduire l'empreinte, pas seulement la facture.

**Réponses tolérées**
- Autres indicateurs complets et reliés à l'annexe : part des pages du portail clients évaluées et conformes aux critères d'accessibilité retenus (axe social), délai de rétablissement des logiciels de gestion de laboratoire, satisfaction des directeurs de laboratoire, part des dépenses du SI consacrées aux projets de « VELMORANE 2031 ».
- Perspectives nommées comme les axes du tableau de bord prospectif (financier, clients, processus internes, apprentissage), ou cinquième axe « durabilité » qui regroupe les indicateurs ESG, si le candidat montre qu'ils sont reliés aux autres axes et aux objectifs du plan (F01 § 6).
- Indicateur de sensibilisation classé en gouvernance, ou indicateur d'incidents classé en gouvernance, si le choix est justifié.
- Rythme trimestriel pour le comité de direction, s'il reste compatible avec la présentation semestrielle au fonds.

**Erreurs fréquentes**
- *Indicateurs génériques ou seulement techniques* (`ET-18`), *sans les cinq champs ni justification* (`JUR-A02`).
- *Indicateurs ESG présentés en liste séparée*, sans lien avec les autres axes (exclusion du programme, partie 1.2).
- *Sobriété réduite aux économies d'énergie* (`ET-12`) ; *empreinte du SI limitée à l'électricité* (`ET-38`).
- *Tableau de bord sans destinataires ni rythme*, ou *plus de douze indicateurs*, contre la demande de la présidente.
- *Analyse d'écarts budgétaires* ou *règles de publication d'informations de durabilité* — exclues par l'énoncé.
- *Constats cités sans les chiffres de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord prospectif appliqué aux SI (*IT Balanced Scorecard*), Van Grembergen, 2001 | quatre perspectives : contribution à l'entreprise, orientation vers les utilisateurs, excellence opérationnelle, orientation vers le futur | `van_grembergen_it_bsc` ; F09 § 4.1 ; F01 § 6 ; annexe 2.5 | publié (modèle théorique) |
| Tableau de bord du SI, indicateurs à cinq champs, indicateurs ESG intégrés | structure, niveaux, destinataires | F09 § 4.1 et 4.2 ; F08 § 3 ; F01 § 6 | notion de cours |
| Indicateurs du numérique responsable | énergie, durée d'usage, fabrication | F14 § 4 | notion de cours |
