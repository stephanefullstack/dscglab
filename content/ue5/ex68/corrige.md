# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 68 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 7, interopérabilité ; § 8.1, rôles ; § 8.4, cycle de vie ; § 8.6, valeur des données), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, indicateurs ; § 5, représentations et biais), F11 registres distribués (§ 1, fonctionnement ; § 2, usages, grille d'opportunité et limites ; § 3.4, ISO 22739), F14 numérique responsable (§ 1, empreinte et effet rebond ; § 3, Green IT, IT for green et sobriété), F15 RGPD opérationnel (délégué à la protection des données), glossaire, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle logique exécuté, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données des traversées et des réservations | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 Les données transmises au Département | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) ; `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes | 1,5 |
| 2.3 L'analyse des retards au départ | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 3 |
| 2.4 Les données des passagers | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 1,5 |
| 2.5 Un registre partagé pour le fret des îles | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) ; `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT ; `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 2 |
| 2.6 Les données de consommation des navires | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 2,5 |
| **Dossier 2 – Organiser et exploiter les données des traversées, du fret et des navires** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, interopérabilité, API et format ouvert, chaîne de traitement, analyses descriptive et prédictive, choix d'une représentation, cycle de vie des données, principes du RGPD, registre distribué à permission et typologie des applications, IT for green, effet rebond et sobriété) environ 3,5 points (les items 2.1-1 et 2.1-4, et la moitié des items 2.2 a-1, 2.3 a-1, 2.3 c, 2.4 a, 2.5 a-1, 2.5 a-2, 2.6 b-1, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit plus de 70 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les données des traversées et des réservations (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (sept entités, quatre associations hiérarchiques, deux associations plusieurs à plusieurs dont une porteuse d'un attribut, des cardinalités minimales nulles à lire dans le texte). Aucune requête ; modèle physique seulement nommé ; ni tarif, ni paiement, ni embarquement dans le modèle.

**Annexes mobilisées** : annexe 2.1 (constats de la DSI ; règles de gestion RG1 à RG7) ; annexe 1.1 (quatre lignes, neuf navires de trois types, quatre ports, carte de résident, plateforme ÉTRAVE).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Sept entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7, sans attribut répété ; heure réelle portée par la traversée, capacités par le navire, carte de résident en attributs du client, ports en attributs de la ligne (ou entité justifiée) | 0,5 |
| 2 | Associations desservir, assurer, effectuer et porter sur, avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles de RG3 et RG5 | 0,5 |
| 3 | Associations plusieurs à plusieurs comprendre (nombre de passagers, attribut d'association) et transporter, avec leurs cardinalités | 0,5 |
| 4 | Règles de passage énoncées | 0,5 |
| 5 | Modèle logique de neuf tables : clés primaires, clés étrangères (#), tables Composition et Transport à clé composée | 0,5 |

**Réponse attendue**

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour les associations plusieurs à plusieurs) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Ligne** (<u>code_ligne</u>, port_depart, port_arrivee, duree_prevue, regime) (RG1) ;
- **Navire** (<u>code_navire</u>, nom_navire, type_navire, capacite_passagers, capacite_vehicules) (RG2) ;
- **Traversée** (<u>num_traversee</u>, date_traversee, heure_prevue, heure_reelle) (RG3) ;
- **Client** (<u>num_client</u>, nom_client, prenom_client, adresse, commune, courriel, telephone, num_carte_resident, fin_validite_carte) (RG4) ;
- **Réservation** (<u>num_reservation</u>, date_reservation, canal) (RG5) ;
- **Catégorie** (<u>code_categorie</u>, libelle_categorie, justificatif) (RG6) ;
- **Véhicule** (<u>immatriculation</u>, type_vehicule, longueur) (RG7).

Quatre choix font la qualité du modèle :
- l'**heure réelle de départ** appartient à la traversée, et non à la ligne : c'est elle qui permettra de mesurer la ponctualité de chaque départ ; les **capacités** appartiennent au navire, et non à la traversée ;
- les **ports** restent des attributs de la ligne, puisque RG1 ne leur donne que leur nom ; port_depart et port_arrivee ont des noms distincts ;
- la **carte de résident** est portée par le client, par deux attributs facultatifs : c'est ce qui permettra au guichet de vérifier qu'une réservation au tarif des résidents est faite par un titulaire d'une carte valable, ce que la table à part du progiciel ne permet pas (annexe 2.1 A) ;
- le **véhicule** est identifié par son immatriculation : il existe indépendamment des réservations et peut revenir d'une réservation à l'autre.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| desservir | Traversée **1,1** — Ligne **0,n** | une traversée se fait sur une seule ligne ; une ligne saisonnière peut n'avoir encore aucune traversée (RG3) |
| assurer | Traversée **1,1** — Navire **0,n** | une traversée est assurée par un seul navire ; un caboteur de fret ou un navire en arrêt technique peut n'en assurer aucune (RG3) |
| effectuer | Réservation **1,1** — Client **1,n** | une réservation est faite par un seul client ; un client a fait au moins une réservation (RG5) |
| porter_sur | Réservation **1,1** — Traversée **0,n** | une réservation porte sur une seule traversée (un aller-retour fait deux réservations) ; une traversée peut n'avoir encore aucune réservation (RG5) |
| comprendre (nb_passagers) | Réservation **1,n** — Catégorie **0,n** | une réservation comprend des passagers d'au moins une catégorie ; une catégorie nouvelle peut n'avoir encore aucune réservation ; le nombre de passagers dépend du couple réservation-catégorie (RG6) |
| transporter | Réservation **0,n** — Véhicule **1,n** | une réservation comprend zéro, un ou plusieurs véhicules ; un véhicule figure dans au moins une réservation, et peut-être dans plusieurs (RG7) |

L'association **comprendre** répond au premier défaut du progiciel (une seule catégorie par réservation) : une famille de deux adultes et deux enfants fait une seule réservation, avec deux lignes de composition. L'association **transporter** répond au second (un seul véhicule par réservation) : une voiture et sa caravane tiennent dans la même réservation.

**Le modèle logique** (0,5 pt pour les règles, 0,5 pt pour les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (desservir, assurer, effectuer, porter_sur), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée, la cardinalité étant 1,1 ;
3. une association dont toutes les pattes ont une cardinalité maximale n (comprendre, transporter) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; ses attributs deviennent des colonnes de cette table.

- Ligne (<u>code_ligne</u>, port_depart, port_arrivee, duree_prevue, regime)
- Navire (<u>code_navire</u>, nom_navire, type_navire, capacite_passagers, capacite_vehicules)
- Traversee (<u>num_traversee</u>, date_traversee, heure_prevue, heure_reelle, #code_ligne, #code_navire)
- Client (<u>num_client</u>, nom_client, prenom_client, adresse, commune, courriel, telephone, num_carte_resident, fin_validite_carte)
- Reservation (<u>num_reservation</u>, date_reservation, canal, #num_client, #num_traversee)
- Categorie (<u>code_categorie</u>, libelle_categorie, justificatif)
- Vehicule (<u>immatriculation</u>, type_vehicule, longueur)
- Composition (<u>#num_reservation, #code_categorie</u>, nb_passagers)
- Transport (<u>#num_reservation, #immatriculation</u>)

Les cardinalités minimales 1 (un client a au moins une réservation, une réservation comprend au moins une catégorie) ne se traduisent pas par une clé : elles se contrôlent à la saisie. Les colonnes de la carte de résident restent vides pour les clients qui n'en ont pas. Le modèle physique (types, index sur les clés étrangères, contrôle que le total des passagers et des véhicules d'une traversée ne dépasse pas les capacités du navire) se déduirait du modèle logique ; il n'est pas demandé.

**Réponses tolérées**
- Port traité en entité (Port, avec son code et son nom), reliée deux fois à la ligne (partir de, arriver à : Ligne 1,1 — Port 0,n ou 1,n), si les deux clés étrangères de la ligne portent des noms distincts ; huit entités et dix tables.
- Carte de résident traitée en entité (CarteResident, reliée au client par une association Client 0,1 — Carte 1,1), avec une justification (historique des cartes, île de résidence) ; huit entités.
- Cardinalité 1,n pour la ligne dans desservir, ou pour le navire dans assurer, si le candidat la justifie par une hypothèse explicite.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou table d'association oubliée pour comprendre ou transporter.
- *Nombre de passagers placé dans la réservation ou dans la catégorie* — il ne peut alors prendre qu'une valeur, alors qu'il dépend du couple réservation-catégorie : c'est reproduire le défaut du progiciel.
- *Heure réelle ou capacité mal placée* — heure réelle dans la ligne, capacité dans la traversée.
- *Véhicule relié à la réservation par une association un à plusieurs* — un même véhicule ne pourrait figurer que dans une seule réservation, ce qui contredit RG7.
- *Tarifs, paiements ou embarquement modélisés* (`JUR-T07`) — exclus par l'annexe 2.1 ; requêtes écrites : aucune n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |

---

### 2.2 – Les données transmises au Département (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », rôle d'une API et d'un format ouvert sans détail des échanges techniques ; `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ». Limites : interopérabilité traitée sur les plans technique et organisationnel ; aucune analyse juridique de la délégation de service public ; les demandes du Département sont des faits donnés par l'annexe.

**Annexes mobilisées** : annexe 2.2 (tableurs mensuels, trois sources et trois chiffres, trois définitions du retard, courrier du Département) ; annexe 2.3 (définition du retard changée en mai 2026, heures notées à la main) ; annexe 2.7 (interopérabilité, API, format ouvert) ; annexe 1.1 (tableurs pour les rapports au Département, caisses à bord, plateforme ÉTRAVE).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Interopérabilité définie avec ses niveaux ; apports de l'API appliqués à la demande du Département | 0,5 |
| a-2 | Apports du format ouvert ; ce que ni l'API ni le format ne règlent (sens des données, qualité, responsabilités), illustré par les trois chiffres et les trois définitions | 0,5 |
| b | Deux mesures de cohérence, dont une définition commune du retard écrite précisément (événement, heure de référence, seuil, annulations, source, propriétaire, version) | 0,5 |

**Réponse attendue**

*2.2 a) – API et format ouvert*

**L'interopérabilité** (0,5 pt avec les apports de l'API) est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle. Elle se joue à plusieurs niveaux : technique (accès), syntaxique (format), sémantique (même sens des données) et organisationnel (responsabilités, règles d'échange) (F07 § 7 ; annexe 2.7). Aujourd'hui, l'échange avec le Département n'est interopérable à aucun niveau : quatre tableurs préparés à la main en deux jours, dont la présentation a changé trois fois.

**Une interface de programmation (API)** donne au système du Département un accès programmé et documenté aux données de la compagnie. Elle lui apporterait :
- des données **au jour le jour**, interrogées à tout moment, sans ressaisie ni courriel, ce que le Département demande ;
- un **contrat d'interface** stable et versionné : chaque donnée a un nom, un type et une description, et une évolution ne casse pas l'usage du Département ;
- des **droits d'accès** limités à ce qui est prévu (des nombres par île et par mois, aucune donnée nominative) et la trace des consultations ;
- pour la compagnie, la fin des deux jours de préparation à la main et des erreurs de copie.

**Un format ouvert** (0,5 pt avec ce qu'ils ne règlent pas) a une spécification publique, utilisable sans dépendre d'un éditeur (par exemple CSV ou JSON, cités sans détail) : le fichier mensuel serait réutilisable par le portail de données ouvertes du Département et par tout lecteur, durable et indépendant des outils de la compagnie, d'ÉTRAVE comme de ses successeurs.

**Ce qu'ils ne règlent pas** : l'API et le format ouvert transportent les données, ils ne leur donnent pas un sens commun. Transmis par une API, les trois chiffres de juillet 2026 (110 000, 118 000 et 125 000 passagers) resteraient trois chiffres, et la ponctualité resterait de 75 %, 82 % ou 85 % selon la définition. Il faut aussi :
- l'interopérabilité **sémantique** : une définition écrite de chaque donnée, que le Département demande lui-même ;
- la **qualité** à la source : une API qui diffuse des heures notées à la main diffuse leurs erreurs plus vite ;
- l'interopérabilité **organisationnelle** : qui publie, qui valide avant diffusion, comment une donnée corrigée est signalée, qui répond au Département ;
- une vérification : « ÉTRAVE dispose d'API » ne veut pas dire qu'elle expose ces données-là, agrégées et sans nom ; l'API attendue par le Département est à spécifier.

*2.2 b) – Deux mesures de cohérence*

**1. Une définition commune du retard** (0,5 pt avec la seconde mesure), écrite, validée par les directions de l'exploitation et de l'armement, datée et transmise au Département :

> Un départ est en retard lorsque l'heure de largage des amarres, enregistrée automatiquement par un système, et non notée à la main, est postérieure de plus de 10 minutes à l'heure de départ publiée dans l'horaire en vigueur. Les départs annulés ne sont ni à l'heure ni en retard : ils sont comptés à part, avec leur cause. Le taux de ponctualité rapporte les départs à l'heure aux départs programmés non annulés. Toute modification de la définition donne une nouvelle version, et les séries passées sont recalculées.

Elle tranche les trois points qui divisent aujourd'hui les directions : l'événement (largage des amarres, et non fermeture de la rampe), le seuil (10 minutes, celui de l'exploitation depuis mai 2026) et la source (heure enregistrée, et non recopiée). Elle traite aussi les annulations, absentes de tout calcul.

**2. Une source de référence par donnée, et un rapprochement des sources**, parmi les formulations possibles :
- la fréquentation est celle des **passagers embarqués, à la date du voyage**, un aller-retour comptant pour deux passages ; le progiciel reste la source des ventes, et non de la fréquentation ; les billets vendus à bord sont intégrés le jour même, et non ressaisis le lendemain ;
- un **rapprochement mensuel** automatique des ventes, des embarquements et des ventes à bord, avec un seuil d'écart au-delà duquel la direction de l'exploitation, propriétaire de la donnée, explique l'écart avant diffusion ;
- une **fiche de définition** pour chaque donnée transmise (ce qui est compté, unité, période, source, propriétaire), que le Département a demandée.

Un indicateur peut suivre la ponctualité ainsi définie (valorisé, non exigé) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de ponctualité au départ par ligne | départs partis au plus 10 minutes après l'heure prévue publiée (heure de largage des amarres enregistrée automatiquement) / départs programmés non annulés × 100, les départs annulés étant suivis à part | heures de départ enregistrées par la plateforme ou par le navire, horaires publiés | quotidienne pour l'API du Département, mensuelle pour le comité de direction | au moins 90 % sur chaque ligne en 2029, contre 75 % sur Port-Salvert – Quérel en juillet 2026 | client |

**Réponses tolérées**
- Autre seuil ou autre événement de référence (fermeture de la rampe), si la définition est unique, écrite, partagée par les directions et transmise au Département, et si elle traite les annulations.
- Seconde mesure différente (propriétaire de chaque donnée transmise, contrôles de cohérence avant diffusion, catalogue des données échangées), si elle est reliée aux écarts de l'annexe 2.2.
- XML cité comme format ouvert ; données ouvertes évoquées comme une réutilisation par des tiers.

**Erreurs fréquentes**
- *Interopérabilité seulement technique* (`ET-36`) — « il suffit d'une API » : les trois chiffres resteraient trois chiffres.
- *Détail technique des échanges* (`JUR-T07`) — méthodes d'appel, authentification, structure des messages : non demandés.
- *Définition du retard vague* — « un départ en retard est un départ qui ne part pas à l'heure » : sans événement, seuil, source ni traitement des annulations, elle ne règle rien.
- *Obligation légale prêtée à la demande du Département* — l'annexe décrit une demande ; aucune analyse de la délégation de service public n'est attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité (niveaux technique, syntaxique, sémantique, organisationnel), API, format ouvert | définitions | F07 § 7 ; annexe 2.7 | notion de cours |
| Indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.3 – L'analyse des retards au départ (3 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model » ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun développement d'algorithme, aucun outil décisionnel à choisir ; lecture critique des biais, reliée au plan « Cap 2031 ».

**Annexes mobilisées** : annexe 2.3 (départs et retards par ligne, par période et par cause ; durée d'embarquement ; samedis ; production des chiffres et limites ; affirmation de M. LOUVERGNE et proposition de Mme FOURCAILLE) ; annexe 2.6 (retard rattrapé en mer) ; annexe 2.7 (chaîne de traitement, analyses) ; annexe 1.1 (16 000 départs, objectifs du plan).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement définie ; collecte et nettoyage, chacun avec une limite de l'annexe 2.3 E (heure notée à la main, heures manquantes comptées à l'heure) | 0,5 |
| a-2 | Structuration, analyse et restitution, chacune avec une limite (définition changée en mai 2026, annulations absentes, affluence à quai non mesurée, présentation annuelle sans commentaire) | 0,5 |
| b-1 | Trois constats argumentés, appuyés sur des parts lues dans l'annexe, avec leur portée | 0,5 |
| b-2 | Affirmation appréciée : vraie l'hiver, fausse sur l'année ; causes maîtrisables ; biais de la mesure | 0,5 |
| c | Analyses descriptive et prédictive distinguées ; apports de la prévision des samedis d'été et conditions | 0,5 |
| d | Représentation choisie et justifiée ; diagnostic en cinq lignes au plus | 0,5 |

**Réponse attendue**

La question est dense pour 3 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – La chaîne de traitement des retards*

**La chaîne de traitement des données** (0,5 pt avec la collecte et le nettoyage) est la suite des étapes par lesquelles des données brutes deviennent une information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Une donnée mal collectée ou mal définie ne se rattrape pas à l'analyse. Pour les retards :

| Étape | Ce que fera la chaîne | Limite traitée |
|---|---|---|
| **Collecte** | heure de largage des amarres enregistrée automatiquement (par un système à bord ou par l'équipage sur un terminal, au moment même), cause choisie dans une liste à la passerelle, nombre de véhicules embarqués relié au départ | heure notée à la main dans le journal de bord, recopiée chaque semaine, arrondie aux cinq minutes |
| **Nettoyage** | contrôles à l'entrée : heure manquante signalée comme « inconnue », et non comptée à l'heure ; heure réelle incohérente (avant l'heure prévue de plus d'une minute, ou très tardive) vérifiée ; cause obligatoire ; journal des corrections | environ 5 % des départs sans heure réelle, comptés à l'heure ; 10 % de causes non renseignées |
| **Structuration** | définition écrite et datée du retard (question 2.2) ; recalcul de janvier à avril 2026 au seuil de 10 minutes ; départs annulés enregistrés comme des événements, avec leur cause ; chaque départ rattaché à sa ligne, sa date, son jour, sa période et son nombre de véhicules | définition changée en mai 2026 sans recalcul ; environ 300 départs annulés absents des tableaux |
| **Analyse** | taux de retard par ligne, période, jour, cause et tranche de véhicules ; mesure de l'affluence à quai (heure d'arrivée et nombre de véhicules à l'entrée du terre-plein) pour relier retards et affluence | l'affluence à quai n'est pas mesurée : on ne sait pas si l'embarquement est lent ou si les véhicules arrivent tard |
| **Restitution et décision** | tableau de bord mensuel de la ponctualité, saisonnier, commenté, annoté des ruptures de définition, présenté au comité de direction et transmis au Département | tableaux présentés une fois par an, sans commentaire : ils laissent place aux affirmations |

**Conclusion** (0,5 pt avec la structuration, l'analyse et la restitution) : les tableaux de 2026 sous-estiment les retards (heures manquantes comptées à l'heure, seuil de 15 minutes jusqu'en avril) et ignorent les annulations, qui dégradent le service sans entrer dans le taux ; ils ne permettent pas d'en expliquer la première cause. La chaîne doit être corrigée à la source, une fois pour toutes, plutôt que dans le tableur de l'assistante ; la direction de l'exploitation en est propriétaire, avec l'armement pour les heures et les causes.

*2.3 b) – Trois constats et l'affirmation de M. LOUVERGNE*

**Trois constats** parmi les suivants (0,5 pt : le fait chiffré, son interprétation et sa portée) :
1. **Les retards se concentrent sur une ligne et une saison.** 15 % des départs sont partis en retard en 2026, mais 25 % sur Port-Salvert – Quérel, qui fait près des deux tiers des retards (1 500 sur 2 400), contre 5 % entre Quérel et Sablonne, ligne des seules vedettes. L'été, 22,5 % des départs partent en retard : trois retards sur quatre (1 800 sur 2 400). La ponctualité, que le plan veut mesurer pour le renouvellement de 2031, se joue sur la ligne principale en été.
2. **La première cause est l'embarquement des véhicules, et elle est prévisible.** Elle explique environ 45 % des retards de l'année et 55 % des retards de l'été. Au-delà de 120 véhicules, l'embarquement dure 55 minutes pour 40 prévues : un départ très chargé part presque mécaniquement en retard d'un quart d'heure. Les samedis font 40 % des retards de l'été pour 15 % de ses départs : les jours de grande affluence sont connus à l'avance. La ligne sans véhicules (Quérel – Sablonne) est la plus ponctuelle.
3. **Les chiffres sous-estiment les retards et leur lecture est fragile.** Les départs sans heure réelle (environ 5 %) sont comptés à l'heure ; janvier à avril sont comptés au seuil de 15 minutes ; 10 % des causes ne sont pas renseignées, et la cause est choisie par le seul capitaine. Les vrais taux de retard sont plus élevés, surtout de janvier à avril ; et les 300 annulations, dont 240 l'hiver pour la météo, échappent à toute mesure de la qualité du service.
4. **Les retards ont un coût caché** : un départ en retard de 15 minutes, rattrapé en partie en mer, consomme environ 20 % de carburant de plus (annexe 2.6) ; la ponctualité et l'objectif de − 15 % de carburant sont liés.

**L'affirmation de M. LOUVERGNE** (0,5 pt) n'est vraie qu'en partie :
- elle est fondée **l'hiver** : la météo et la marée expliquent 60 % des retards d'hiver, et 240 des 300 annulations, absentes du tableau, sont dues à la météo l'hiver ; avec le seuil de 15 minutes de janvier à avril, le poids de l'hiver est même sous-estimé ;
- elle est fausse **sur l'année** : la météo n'explique qu'environ 20 % des retards (environ 500 sur 2 400), et seulement 10 % l'été, quand se produisent les trois quarts des retards ; l'embarquement des véhicules pèse plus du double ;
- « on n'y peut rien » est faux : l'embarquement, les correspondances (environ 15 %) et une partie des avaries relèvent de l'organisation de la compagnie (équipes à quai, ouverture plus tôt de l'embarquement, horaires coordonnés avec les trains et les cars, maintenance) ; même la météo s'anticipe en partie (horaires adaptés aux marées, information des passagers) ;
- la mesure elle-même porte un **biais** : la cause est choisie par le capitaine, qui relève de l'armement, dans une liste où une seule cause est possible ; un retard dû à un embarquement lent un jour de vent peut être classé en météo. C'est un biais de confirmation possible, que la saisie de plusieurs causes et le croisement avec le nombre de véhicules permettraient de contrôler (`ET-26`).

Conclusion : la météo explique l'hiver et les annulations ; l'été, les retards viennent surtout de l'embarquement des véhicules les jours de forte affluence, sur lequel la compagnie peut agir.

*2.3 c) – Analyse descriptive et prévision de l'affluence*

**L'analyse descriptive** dit ce qui s'est passé : nombres, parts, évolutions ; les tableaux de l'annexe 2.3 en relèvent. **L'analyse prédictive** estime ce qui se passera, à partir de l'historique et de facteurs explicatifs, avec une marge d'erreur (F08 § 2 ; annexe 2.7) : ici, le nombre de véhicules et de passagers attendus à chaque départ d'un samedi d'été, quelques jours à l'avance, à partir des réservations déjà enregistrées, du calendrier des vacances et des prévisions météo. L'une s'appuie sur l'autre : la prévision apprend sur l'historique, et en hérite les défauts.

**Apports** (0,5 pt avec les conditions), parmi : passer d'un renfort « au jugé » à un renfort décidé à l'avance, départ par départ (agents à quai, ouverture plus tôt de l'embarquement au-delà de 120 véhicules attendus) ; prévenir les passagers d'arriver plus tôt ; répartir les véhicules entre deux départs rapprochés ; vérifier ensuite l'effet des renforts sur les retards des samedis.

**Conditions**, parmi :
- des **données fiables** : heures de départ enregistrées automatiquement, définition stable du retard (l'historique comparable ne commence qu'en mai 2026), annulations enregistrées ;
- **mesurer l'affluence à quai**, qui manque aujourd'hui : sans les arrivées de véhicules, on ne peut ni apprendre ni vérifier la prévision ;
- des **réservations à jour** : avec le transfert de nuit du site, les réservations de la veille au soir manquent ; les réservations de dernière minute et les passagers sans réservation doivent être estimés ;
- un **historique suffisant**, sur plusieurs saisons, et des données externes datées (calendrier des vacances, prévisions météo) ;
- **mesurer l'erreur** de prévision chaque samedi, en comparant prévu et réel, et garder une décision humaine : la directrice de l'exploitation et les chefs d'escale décident du renfort ;
- s'en tenir à des **données agrégées** (nombres de véhicules et de passagers par départ) : aucune donnée personnelle n'est nécessaire (minimisation, annexe 2.7).

Une méthode simple (moyenne des samedis comparables, corrigée des réservations) peut suffire au départ ; le choix d'un outil n'est pas demandé.

*2.3 d) – La représentation et le diagnostic*

**La représentation** (0,5 pt avec le diagnostic) : des **barres empilées à 100 %**, une barre par période (hiver, intersaison, été), découpée par cause, avec des couleurs distinctes et une légende, et le nombre de retards de chaque période écrit au-dessus de la barre (400, 200, 1 800). Elles montrent d'un coup d'œil que la météo domine l'hiver et l'embarquement l'été, et l'étiquette rappelle que l'été pèse quatre fois plus que l'hiver. À éviter : un secteur par période, de la 3D, des parts sans le volume.

**Le diagnostic** (cinq lignes au plus) :

<!-- note -->
En 2026, 15 % des départs sont partis en retard, 25 % sur Port-Salvert – Quérel, trois retards sur quatre en été. La météo explique l'hiver, mais environ 20 % des retards de l'année ; la première cause, environ 45 %, est l'embarquement des véhicules : 55 minutes pour 40 prévues au-delà de 120 véhicules. Les samedis font 40 % des retards de l'été. Ces retards sont prévisibles : mieux mesurer et renforcer le quai ces jours-là.
<!-- /note -->

**Réponses tolérées**
- Autres étapes (stockage distinct de la structuration, décision en étape propre), si chacune porte une limite de l'annexe.
- Constats différents (correspondances, avaries, part des causes non renseignées), s'ils sont chiffrés et interprétés ; ordres de grandeur arrondis (« un quart », « deux tiers »).
- Appréciation plus ou moins sévère de l'affirmation, si elle distingue l'hiver et l'été et s'appuie sur les parts de l'annexe.
- Barres empilées en nombre de retards par période, ou barres groupées par cause et par période, si le choix est justifié.
- Analyse exploratoire évoquée (recherche des départs les plus exposés), si elle reste distinguée de la prévision.

**Erreurs fréquentes**
- *Chiffres lus sans leurs limites* (`JUR-D06`) — taux de 2026 pris tels quels, sans les heures manquantes comptées à l'heure ni le seuil de 15 minutes jusqu'en avril.
- *Corrélation présentée comme causalité, ou affirmation acceptée sans examen* (`ET-26`) — « la météo est la cause » sans regarder la saison ni le biais de déclaration.
- *Parts d'une période additionnées comme des parts de l'année* — les 60 % de météo de l'hiver ne valent pas pour l'année.
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) — « il suffit d'un logiciel de tableaux de bord ».
- *Calcul statistique ou algorithme* (`JUR-T07`) — modèle à construire, variables à programmer : hors attente.
- *Processus d'embarquement redessiné en détail* (`JUR-T07`) — la question demande un diagnostic, non la refonte de l'embarquement.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de traitement et chaîne décisionnelle (collecte, nettoyage, structuration, analyse, restitution) | définitions et méthode | F08 § 1 | notion de cours |
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 | notion de cours |
| Choix d'une représentation, corrélation et causalité, biais de confirmation | méthode | F08 § 5 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : minimisation, en principe | principe donné en annexe 2.7 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.4 – Les données des passagers (1,5 point)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression » ; `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », le délégué à la protection des données et la monétisation abordée de façon critique. Limites : RGPD en principe, sans bases légales, droits des personnes ni qualification des parties (UE 1) ; aucun calcul de valeur ; aucun droit maritime.

**Annexes mobilisées** : annexe 2.4 (données collectées, durées, copies, usages, demandes de l'office de tourisme et de VENDRALIS Audiences, comité de direction) ; annexe 2.7 (cycle de vie, principes du RGPD) ; annexe 1.1 (recettes passagers de 46 M€, habitants des îles, carte de résident, plan « Cap 2031 »).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a | Cycle de vie décrit étape par étape avec les faits de l'annexe 2.4 ; deux défaillances relevées et expliquées | 0,5 |
| b-1 | Demande de l'office de tourisme appréciée (finalité, minimisation, intérêt du partenariat) ; réponse : statistiques agrégées, pas de fichier nominatif | 0,5 |
| b-2 | Offre de VENDRALIS Audiences appréciée (finalité incompatible, confiance des clients et des habitants, valeur d'usage contre 80 k€) ; refus motivé | 0,5 |

**Réponse attendue**

*2.4 a) – Le cycle de vie des données des passagers*

**Le cycle de vie des données** (0,5 pt avec les défaillances) va de leur création à leur suppression : création, stockage, usage, archivage, suppression ; à chaque donnée correspondent une durée d'utilité, une durée de conservation et un sort final (F07 § 8.4 ; annexe 2.7). Pour les passagers :

| Étape | Chez ALCYRANE Traversées |
|---|---|
| Création | à la réservation (identité, coordonnées, commune, catégories, immatriculations), à la demande de carte de résident (justificatif de domicile), à l'embarquement (liste des passagers à bord) |
| Stockage | progiciel, copie du site de réservation, tableurs des quatre ports copiés sur des clés USB, justificatifs papier dans les guichets et numérisés depuis 2019, listes imprimées dans des cartons au siège |
| Usage | vente, embarquement, rapports au Département (sans nom), lettre d'information de la direction commerciale depuis 2024 |
| Archivage | aucun : les listes de 2009 ne sont pas archivées, elles sont seulement gardées |
| Suppression | aucune, depuis 2009 |

**Deux défaillances** parmi :
- **aucune durée de conservation, aucune suppression** : environ 400 000 clients depuis 2009, dont des clients qui ne voyagent plus depuis dix ans et des habitants partis des îles ; c'est contraire à la conservation limitée (annexe 2.7), cela accroît le volume exposé en cas de perte, et cela fausse les données utiles (cartes de résident d'habitants partis, coordonnées périmées) ;
- **des copies non maîtrisées** : tableurs des ports, clés USB, copie du site ; aucune suppression ne peut être garantie partout, les versions divergent, et une clé perdue expose les données ;
- **des données conservées au-delà du besoin** : justificatifs de domicile gardés après la délivrance de la carte, listes de passagers gardées depuis 2009 sans usage défini ;
- **un usage nouveau sans examen** : la lettre d'information envoyée à tous les clients depuis 2024 utilise les coordonnées pour une finalité autre que le voyage.

Le remède tient en une règle de gestion des données : pour chaque catégorie de données, une finalité, une durée de conservation fixée par la compagnie avec la déléguée à la protection des données, un propriétaire et une purge programmée ; un seul lieu de stockage, sans copies locales. La reprise des données dans ÉTRAVE est l'occasion de ne pas reprendre ce qui n'a plus d'utilité.

*2.4 b) – Les deux demandes*

**La demande de l'office de tourisme** (0,5 pt) a un intérêt réel : un partenaire de l'île, qui peut aider à remplir les navires hors saison (deuxième objectif du plan). Mais les clients ont donné leurs coordonnées pour voyager, non pour recevoir des courriels d'un tiers ; transmettre noms, adresses, courriels et dates de séjour irait au-delà de la finalité de la collecte et au-delà de ce qui est nécessaire au besoin exprimé (minimisation, annexe 2.7). Ce besoin, « mieux connaître nos visiteurs », se satisfait de **statistiques agrégées** : nombre de visiteurs par commune ou par département d'origine, par mois, sans aucun nom. Réponse : accepter de fournir ces statistiques ; pour le questionnaire, le diffuser à ses propres clients, en leur proposant de le remplir s'ils le souhaitent, ou ne transmettre que les coordonnées des clients qui l'auraient expressément accepté, après avis de la déléguée à la protection des données.

**L'offre de VENDRALIS Audiences** (0,5 pt) doit être refusée :
- la **finalité** est sans rapport avec le voyage : revendre à des loueurs, des concessionnaires et des assureurs l'historique des voyages et les véhicules des clients est un usage incompatible avec ce que les clients pouvaient attendre ; la déléguée à la protection des données le rappelle ;
- la **confiance** : beaucoup d'habitants des îles, qui n'ont pas d'autre moyen de rejoindre le continent, sont dans ce fichier ; un délégataire du service public qui vend leurs données s'exposerait à un écho dans la presse et à une perte de confiance du Département avant le renouvellement de 2031 ;
- la **valeur** : 80 k€, c'est moins de deux millièmes des 46 M€ de recettes passagers ; la valeur de ces données est dans leur usage par la compagnie (connaître ses clients, remplir les navires hors saison, mesurer la qualité du service), et une fois vendues, elles échappent à tout contrôle et sont revendues par segments ; un fichier de dix-huit ans, jamais nettoyé, vaut d'ailleurs moins qu'il n'y paraît (F07 § 8.6) ;
- l'argument de M. SAMBREVAL (« de l'argent facile ») ignore ces risques : la monétisation doit s'apprécier de façon critique (programme).

Conclusion : refuser la vente ; valoriser les données en interne, après les avoir nettoyées et dotées de durées de conservation.

**Réponses tolérées**
- Cycle de vie présenté en sept étapes (collecte, stockage, traitement, partage, archivage, destruction…), s'il est appliqué aux faits.
- Défaillances différentes (justificatifs papier dans les guichets, absence de propriétaire des données), si elles sont tirées de l'annexe.
- Refus pur et simple de la demande de l'office de tourisme, s'il est motivé et s'il propose une autre forme d'aide.
- Mention du registre des traitements ou de la protection des données dès la conception, en principe.

**Erreurs fréquentes**
- *Stockage et archivage confondus* — les cartons de listes de 2009 ne sont pas un archivage : rien ne fixe leur durée ni leur sort final.
- *Analyse juridique du RGPD* (`JUR-T07`) — bases légales, droits des personnes, sanctions : non attendus ; la question porte sur les principes et sur la décision.
- *Monétisation acceptée sans regard critique* — « 80 k€ sont toujours bons à prendre ».
- *Valeur des données calculée* — aucun calcul de valeur n'est demandé.
- *Délégué à la protection des données présenté comme responsable du traitement* (`ET-29`) — il conseille et contrôle ; la compagnie décide.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données, durées de conservation, purge | définitions | F07 § 8.4 | notion de cours |
| Valeur et monétisation des données (approche critique) | méthode | F07 § 8.6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : finalités déterminées, traitement ultérieur compatible, minimisation, conservation limitée, sécurité, délégué à la protection des données, en principe | principe donné en annexe 2.7 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.5 – Un registre partagé pour le fret des îles (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » ; `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT » ; `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain », avec l'alternative centralisée et les effets énergétiques. Limites : ni développement ni contrat intelligent ; aucun jeton ni cryptoactif ; aucun traitement comptable ou fiscal.

**Annexes mobilisées** : annexe 2.5 (fret, litiges, proposition du port, coûts, adhésion des acteurs) ; annexe 2.7 (ISO 22739) ; annexe 1.1 (140 000 tonnes de fret, deux caboteurs, chiffre d'affaires du fret de 9 M€).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Registre distribué à permission expliqué (registre répliqué entre nœuds identifiés, signatures, consensus, blocs chaînés, droits de lecture), distingué d'une base de données partagée | 0,5 |
| a-2 | Proposition située dans la typologie : traçabilité des envois et certification de la livraison, horodatée ; ni finance décentralisée ni jeton non fongible | 0,5 |
| b-1 | Valeur ajoutée, coûts et limites appréciés à partir de l'annexe 2.5 (litiges, 280 k€ contre 120 k€, adhésion, concurrence, données saisies, gouvernance, énergie), face à la base partagée | 0,5 |
| b-2 | Recommandation motivée, assortie de conditions | 0,5 |

**Réponse attendue**

*2.5 a) – Fonctionnement et typologie*

**Un registre distribué** (0,5 pt) est un registre d'opérations répliqué entre plusieurs participants (nœuds), mis à jour selon une règle de **consensus**, sans administrateur central unique ; dans une chaîne de blocs, les opérations sont regroupées en blocs chaînés par des empreintes, si bien que toute modification d'une inscription passée se voit (inaltérabilité pratique, et non absolue). Chaque participant signe ses inscriptions avec sa clé privée. Un registre **à permission** n'admet que des participants identifiés, ici les membres du groupement : seuls le port, la compagnie et deux transporteurs tiendraient un nœud et valideraient les inscriptions, les autres acteurs inscrivant ou consultant selon leurs droits. Le consensus entre quelques nœuds identifiés est économe en énergie, à la différence de la preuve de travail des chaînes publiques (F11 § 1 ; vocabulaire de l'ISO 22739:2024, annexe 2.7). Ce n'est pas une base de données partagée : dans la base hébergée par le port, le port administre les données et peut techniquement les modifier, même si un journal en garde la trace (`ET-08`).

**Dans la typologie** (0,5 pt), la proposition relève :
- de la **traçabilité** : suivre chaque envoi, de la prise en charge à la livraison, entre quatre types d'acteurs qui tiennent aujourd'hui chacun leurs documents ;
- et de la **certification** : une preuve horodatée, signée et non modifiable de chaque étape, en particulier de la livraison, au cœur des 450 livraisons contestées.

Elle ne relève ni de la finance décentralisée ni des jetons non fongibles : aucun actif numérique n'est créé ni échangé.

*2.5 b) – Valeur ajoutée, coûts, limites et recommandation*

**Valeur ajoutée, coûts et limites** (0,5 pt) :

| Critère | Registre distribué à permission | Base partagée hébergée par le port |
|---|---|---|
| Valeur ajoutée | une version unique et partagée de chaque envoi ; bordereaux papier supprimés ; preuve de livraison qu'aucun acteur seul ne peut modifier, utile contre les 900 litiges (1,5 % des envois), les 200 k€ de dédommagements et les deux heures de recherche par litige | les mêmes apports de suivi et de dématérialisation ; la preuve repose sur la confiance dans le port et sur son journal des modifications |
| Coûts pour la compagnie | 280 k€ sur cinq ans | 120 k€ sur cinq ans |
| Coûts pour les autres | 3 k€ par an et par transporteur : un frein pour les petits | 1 k€ par an et par transporteur |
| Confiance entre acteurs | utile si les acteurs ne se font pas confiance et refusent un tiers | le port est déjà l'arbitre accepté des litiges sur le terre-plein (« nous lui faisons confiance ») |
| Adhésion | 8 transporteurs favorables sur 25 ; les trois plus grands (environ 60 % des tonnes) hésitent ; un registre partiel ne trace qu'une partie des envois | même enjeu, mais coût d'entrée plus faible et droits par profil plus simples à expliquer |
| Confidentialité | les nœuds voient les inscriptions ; cloisonner les volumes et les clients de chaque transporteur complique le dispositif | droits par profil : chaque transporteur ne voit que ses envois |

Limites communes, que le registre ne lève pas :
- **la donnée saisie n'est pas garantie** (problème de l'« oracle ») : le registre prouve qu'une étape a été inscrite, non que la palette était là ou intacte ; les dépôts de nuit, sans agent du port, restent invérifiables ; c'est la photo, le scan et la confirmation du commerçant qui feront la preuve ;
- **la gouvernance du groupement** : qui admet un participant, qui paie, qui fait évoluer les règles, qui arbitre ;
- **les données personnelles** (chauffeurs, commerçants) ne doivent pas être inscrites en clair dans un registre inaltérable, puisqu'elles ont une durée de conservation limitée ;
- **l'intégration** avec les outils de chaque acteur et l'appropriation par des commerçants équipés d'un téléphone.

**Recommandation** (0,5 pt) : retenir la **base de données partagée hébergée par le port**. Les critères qui justifieraient un registre distribué ne sont pas réunis : les acteurs reconnaissent un tiers de confiance, le port ; l'adhésion est incertaine ; le registre coûte plus du double sur cinq ans et pèse sur les petits transporteurs. Conditions :
- une convention entre les participants : droits par profil (chaque transporteur ne voit que ses envois), journal des modifications non modifiable et consultable par les parties, horodatage de chaque étape, export des données et réversibilité si la compagnie en sort ;
- à chaque étape, un scan et une photo ; à la livraison, une confirmation du commerçant sur son téléphone ; pour les dépôts de nuit, une zone de dépôt équipée d'un scan ;
- un démarrage avec les transporteurs volontaires et les commerçants, puis un suivi des litiges (900 en 2026) pour vérifier le gain ;
- réexaminer le registre distribué si la confiance dans le port faiblissait ou si d'autres ports, sans tiers commun, rejoignaient le dispositif.

**Réponses tolérées**
- Recommandation d'un essai limité du registre (une ligne, les transporteurs volontaires), si le candidat traite l'adhésion, le coût et l'existence d'un tiers de confiance, et fixe un critère de décision.
- Proposition classée en traçabilité seulement, si la preuve de livraison est expliquée.
- Consensus nommé (tolérance aux pannes byzantines, preuve d'autorité) ou non, si son économie d'énergie est expliquée.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (`ET-08`) — ou présentée comme garante de la vérité des données saisies.
- *Opportunités sans risques* (`ET-19`) — « transparence et confiance » sans l'adhésion des transporteurs, la concurrence entre eux ni le coût.
- *Développement, contrat intelligent ou jeton décrit* (`JUR-T07`) — hors attente.
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* (`ET-01`) — c'est un vocabulaire.
- *Énergie oubliée ou exagérée* — un registre à permission n'utilise pas la preuve de travail.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués : fonctionnement, typologie, grille d'opportunité, limites (oracle, gouvernance, énergie, données personnelles) | définitions et méthode | F11 § 1 et 2 | notion de cours |
| ISO 22739:2024, vocabulaire des chaînes de blocs et des registres distribués | termes du domaine | `iso_22739_2024` / F11 § 3.4 | en vigueur (2e édition, 2024) |
| Règlement (UE) 2016/679 (RGPD) : conservation limitée, en principe | principe donné en annexe 2.7 | `rgpd` / F15 | applicable depuis le 25/05/2018 |

---

### 2.6 – Les données de consommation des navires (2,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ».
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude ADEME-Arcep, aucun cadre de durabilité appliqué à la compagnie ; la sécurité des capteurs et des navires connectés n'est pas l'objet de la question.

**Annexes mobilisées** : annexe 2.6 (capteurs, consommations, écarts entre capitaines, idée de tableau de bord, données envoyées et stockées, crainte d'effet rebond) ; annexe 2.3 (retards au départ) ; annexe 2.7 (numérique responsable, effet rebond, sobriété) ; annexe 1.1 (carburant de 15 M€, objectif de − 15 % par traversée d'ici 2031, connexion intermittente au large).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux usages des données de consommation (passerelle, armement), chacun relié à un fait de l'annexe 2.6 | 0,5 |
| a-2 | Troisième usage (comité de direction) ; lien avec la chaîne de valeur des données et avec les retards | 0,5 |
| a-3 | Restitution visuelle destinée aux capitaines, simple, comparée à une référence, non punitive | 0,5 |
| b-1 | Dispositif situé comme « IT for green » : gains attendus ; effet rebond possible, appliqué au cas | 0,5 |
| b-2 | Empreinte propre des données (fréquence, volume, réseau, stockage sans durée) et deux mesures pour la limiter, sobriété distinguée de la seule économie d'énergie | 0,5 |

**Réponse attendue**

*2.6 a) – Trois usages et la restitution pour les capitaines*

Les données des capteurs n'ont de valeur que si elles passent par toute la chaîne : collecte, mise en qualité, analyse, restitution, puis décision et action (F08 § 1). Pendant l'essai, la chaîne s'est arrêtée à la collecte : personne n'a consulté les mesures, et aucun capitaine ne connaît sa consommation. Les annexes montrent pourtant des leviers à la hauteur de l'objectif de − 15 % : − 25 % en passant de 14 à 12 nœuds, pour environ 8 minutes de traversée en plus ; un écart d'un tiers entre capitaines (de 300 à 400 litres) ; + 20 % quand un retard est rattrapé en partie en mer.

**Trois usages**, de la passerelle au comité de direction (0,5 pt pour deux usages, 0,5 pt pour le troisième et les liens) :

| Niveau | Usage | Décision éclairée |
|---|---|---|
| **Passerelle** (capitaine, en direct) | consommation instantanée et vitesse la plus économe compatible avec l'horaire | adapter la vitesse pendant la traversée, éviter les accélérations inutiles |
| **Armement** (après chaque traversée, chaque semaine) | consommation par traversée, comparée à une référence de la ligne et corrigée de la charge et de la météo ; comparaison des pratiques entre équipages ; dérive de consommation d'un navire dans le temps | partage des bonnes pratiques entre capitaines, formation à l'éco-navigation, alerte de maintenance quand un navire consomme plus à conditions égales |
| **Comité de direction** (chaque mois) | trajectoire de la consommation par traversée vers l'objectif de − 15 %, par ligne et par navire ; part de la surconsommation due aux retards rattrapés | horaires et vitesses commerciales qui laissent une marge à la vitesse économe ; lien avec la ponctualité : réduire les retards d'embarquement (question 2.3) réduit aussi la consommation |

Ces usages relient deux objectifs du plan, la ponctualité et le carburant, qui sont aujourd'hui suivis par deux directions différentes : c'est l'intérêt d'une exploitation transversale des données.

**La restitution pour les capitaines** (0,5 pt) doit être lisible d'un coup d'œil, en mer, et utile à la conduite du navire :
- à la passerelle, une **jauge** de la consommation instantanée, avec une zone verte autour de la vitesse économe et l'heure d'arrivée prévue à cette vitesse : le capitaine voit s'il peut ralentir sans retard ;
- après chaque traversée, une **barre** de la consommation de la traversée face à la référence de la ligne, corrigée de la charge et de la mer ; chaque semaine, une courbe de ses traversées ;
- une comparaison entre équipages présentée pour progresser ensemble, sans classement nominatif affiché, pour éviter le rejet par les marins ; peu d'informations, sans saisie demandée à l'équipage.

Deux indicateurs peuvent suivre le dispositif (valorisé, non exigé) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Consommation moyenne par traversée, par ligne et par navire | litres de carburant mesurés par les capteurs / traversées assurées, comparés à la consommation de référence de la ligne (mer calme, charge moyenne) | capteurs de débit de carburant, moyennes calculées à bord par traversée | après chaque traversée pour le capitaine ; mensuelle pour l'armement et le comité de direction | − 15 % par traversée d'ici 2031 par rapport à 2027 (par exemple de 400 à 340 litres sur Port-Salvert – Quérel) | environnement |
| Part des traversées conduites à la vitesse économe | traversées dont la vitesse moyenne n'a pas dépassé la vitesse économe compatible avec l'horaire / traversées assurées × 100 | capteurs (vitesse, débit) et horaires publiés | hebdomadaire, par équipage | au moins 80 % des traversées en 2029 | processus |

*2.6 b) – Un levier de transition numérique responsable*

**Les gains attendus** (0,5 pt avec l'effet rebond) : le dispositif relève de l'« IT for green », l'usage du numérique pour réduire l'empreinte d'une activité, à distinguer du « Green IT », qui réduit l'empreinte du numérique lui-même (F14 § 3 ; annexe 2.7). Le carburant est le premier poste d'impact de la compagnie (15 M€ en 2026) ; quelques pour cent de consommation en moins pèsent bien plus que l'empreinte des capteurs et des serveurs. Les leviers mis en évidence (vitesse, conduite, retards) peuvent contribuer à une part importante de l'objectif de − 15 %.

**L'effet rebond** : un gain d'efficacité peut accroître l'usage total (annexe 2.7). Ici, la crainte de la cheffe mécanicienne est fondée : le carburant économisé pourrait servir à ajouter des départs ou à aller plus vite pour rattraper les retards, ce qui annulerait le gain. Le comité de direction doit donc suivre la consommation totale et non seulement la consommation par traversée, et décider explicitement de l'usage des économies.

**L'empreinte propre des données** (0,5 pt avec les mesures) : le réglage proposé pour les capteurs définitifs, celui de l'essai, prévoit une cinquantaine de mesures par seconde et par navire, soit environ 2 Go par navire et par jour, envoyées par le réseau mobile et répétées quand la connexion tombe au large ; les données de l'essai sont encore stockées sans durée de conservation sur des disques achetés pour l'occasion, alors que personne n'a utilisé les mesures à la seconde. À l'échelle de neuf navires et de plusieurs années, ce volume, les envois répétés et le stockage (fabrication des disques, énergie des serveurs) deviennent une empreinte sans utilité.

**Deux mesures** parmi :
- **calculer à bord et envoyer moins** : agréger les mesures à bord (par minute pour la passerelle, par traversée pour l'armement) et ne transmettre que les agrégats, à quai ou près des côtes, quand la connexion est bonne, plutôt que chaque seconde au large par le réseau mobile ;
- **fixer une durée de conservation** : le détail quelques semaines, pour analyser un incident ou une dérive, puis les seuls agrégats par traversée jusqu'en 2031, pour mesurer l'objectif ; purge programmée (cycle de vie, F07 § 8.4) ;
- **ne mesurer que ce qui sert une décision** : revoir avec l'armement la cinquantaine de mesures et leur fréquence, avant toute extension aux autres navires ; c'est la sobriété, qui interroge le besoin avant l'efficacité (`ET-12`) ;
- **réutiliser les équipements existants** (écrans de passerelle, serveurs du siège) plutôt qu'en acheter, et allonger leur durée de vie.

Conclusion : le dispositif est un bon levier de transition numérique responsable s'il reste au service de la décision, s'il est sobre dans ses données et si le comité de direction se protège de l'effet rebond.

**Réponses tolérées**
- Usages différents (horaires construits à partir de la vitesse économe, choix du navire selon la charge, maintenance des carènes), s'ils sont reliés à l'annexe et à un niveau de décision.
- Restitution sous une autre forme lisible (indicateur coloré, puce avec ligne cible), si elle est justifiée pour des capitaines en mer.
- Autres effets rebond (multiplication des capteurs et des écrans, données envoyées en continu parce qu'elles « ne coûtent rien »), s'ils sont expliqués.
- Mesures sur l'hébergement (serveurs mutualisés, énergie bas carbone), si elles s'ajoutent à une mesure sur le volume des données.

**Erreurs fréquentes**
- *Sobriété confondue avec la seule économie d'énergie* (`ET-12`) — « des serveurs plus efficaces » sans interroger le volume et la fréquence des mesures.
- *Empreinte du numérique limitée à l'électricité* (`ET-38`) — la fabrication des disques et des capteurs compte aussi.
- *Effet rebond ignoré* (`ET-19`) — gains annoncés sans dire ce que deviendront les économies.
- *Tableau de bord punitif ou surchargé* — classement nominatif des capitaines, dizaines de mesures à la passerelle : le dispositif serait rejeté.
- *Calcul d'empreinte ou chiffre non sourcé* (`JUR-T07`) — aucun calcul ni chiffre de l'étude ADEME-Arcep n'est attendu.
- *Sécurité des capteurs analysée* — hors du champ de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de valeur des données, restitution, indicateur à cinq champs, choix d'une représentation | définitions et méthode | F08 § 1, 3 et 5 | notion de cours |
| Green IT, IT for green, sobriété, effet rebond, empreinte des données | définitions | F14 § 1 et 3 ; annexe 2.7 | notion de cours |
| Cycle de vie des données, durée de conservation, purge | méthode | F07 § 8.4 | notion de cours |
