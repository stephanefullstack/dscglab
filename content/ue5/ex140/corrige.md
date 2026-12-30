# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 140 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire : dictionnaire, données de référence, métadonnées, entrepôt ; § 7, interopérabilité ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité ; § 8.4, cycle de vie et archivage ; § 8.5, Data Act ; § 8.6, monétisation et anonymisation ; § 10, pièges), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 3, tableau de bord et indicateurs ; § 6, outils décisionnels ; § 7, pièges), F09 performance du SI (§ 0 et § 1, ratios et repères fictifs ; § 2, contrôle de gestion appliqué aux SI ; § 4, indicateurs à cinq champs), F06 connaissances et documents (§ 4, cycle de vie documentaire et ISO 15489-1 ; § 5, archivage à valeur probante, NF Z42-013 et ISO 14641), F15 RGPD opérationnel (§ 2, registre des traitements), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le référentiel commun des animaux, des propriétaires, des actes et des produits | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes | 4 |
| 2.2 Les outils décisionnels du réseau | `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.3 Les deux demandes et la conservation des dossiers | `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 2,5 |
| 2.4 Le coût du système d'information du réseau | `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 2,5 |
| **Dossier 2 – Organiser, exploiter et valoriser les données et piloter les coûts du SI** |  | **13** |

Répartition indicative : connaissances (données de référence et référentiel commun, dictionnaire des données, dimensions de la qualité, interopérabilité, familles d'outils décisionnels et leurs limites, informatique décisionnelle comme démarche, conditions du libre-service, principes du RGPD, monétisation, anonymisation, Data Act, archivage et cycle de vie, dépenses par nature et par destination, ratios de cadrage) environ 3 points (items 2.1-1, 2.3-1 et 2.4-1, et la moitié des items 2.2-1 et 2.2-4) ; analyse des annexes et recommandations environ 10 points, soit 77 %. Durée conseillée : 13 points × 4,5 minutes = 58 minutes.

Aucun modèle de données, aucune requête, aucun schéma de données, aucun calcul statistique, aucune analyse juridique, aucune base légale à qualifier, aucune règle des assurances ni de la pharmacie vétérinaire au-delà des faits donnés, aucune refacturation, aucune analyse d'écarts, aucune règle comptable et aucun calcul actualisé ne sont demandés. Les durées de conservation de l'annexe 2.3 sont des faits fixés par la direction.

---

### 2.1 – Le référentiel commun des animaux, des propriétaires, des actes et des produits (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », principes d'organisation (référentiel commun et données de référence, dictionnaire, qualité, interopérabilité), diagnostic des données rattaché aux dimensions de la qualité, organisation d'un référentiel commun (identifiants, système maître, responsables, règles de qualité, circulation vers les cliniques et les partenaires), indicateur de qualité à cinq champs. Limites : aucun modèle de données, aucune requête, aucun schéma de données, aucun produit du marché ; ni règles d'urbanisation des échanges avec les partenaires, ni planification de la reprise des données dans le logiciel unique (fait donné).

**Annexes mobilisées** : annexe 2.1 (trois façons d'enregistrer un animal : espèce en liste ou en texte libre, race en texte libre, poids sans unité ; numéro d'identification absent de 18 % des fiches ; 300 000 fiches pour 260 000 propriétaires, soit environ 40 000 fiches en double ; animal recréé sans historique dans une autre clinique ; 900, 1 400 et 600 codes d'actes ; produits sans code commun avec la centrale, 20 % de lignes en « divers » ; 200 000 rappels, environ 10 % inutiles ; aucun dictionnaire ni responsable ; logiciel A généralisé en 2030 ; trois fiches de FILOU ; besoins de « Réseau 2032 ») ; annexe 2.5 (données de référence, dictionnaire, qualité des données, ISO/IEC 25012, DAMA-DMBOK, interopérabilité) ; annexe 1.1 (380 000 animaux, 260 000 propriétaires, 1 100 élevages, trois logiciels, plan « Réseau 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Principes présentés : référentiel commun et données de référence (référentiel unique, identifiant, responsable, diffusion) ; dictionnaire des données ; qualité des données et ses dimensions ; interopérabilité technique et organisationnelle | 1 |
| 2 | Quatre défauts relevés dans l'annexe 2.1, chacun appuyé sur un fait et rattaché à une dimension de la qualité, avec sa conséquence | 1 |
| 3 | Organisation du référentiel commun : identifiants de l'animal, du propriétaire, de l'acte et du produit ; système maître et responsables (propriétaire et gestionnaire des données) ; règles de qualité appliquées aux défauts relevés | 1 |
| 4 | Circulation des données depuis le référentiel vers les logiciels des cliniques, les services aux propriétaires, la centrale et les partenaires, sans ressaisie, avec des identifiants communs | 0,5 |
| 5 | Un indicateur de qualité des données complet (formule, source, fréquence, cible, axe), relié à un défaut de l'annexe 2.1 | 0,5 |

**Réponse attendue**

**Les principes d'organisation des données** (1 pt) (F07 § 1, 7, 8.2 et 8.3 ; annexe 2.5) :
- **référentiel commun et données de référence** : les données de référence sont des données partagées et stables, dont dépendent de nombreuses transactions (ici l'animal, le propriétaire, l'acte, le produit) ; elles sont gérées **une seule fois**, dans un référentiel unique, avec un **identifiant unique**, un **responsable**, des règles de création et de mise à jour, puis diffusées aux applications qui les utilisent. C'est l'objet de la gestion des données de référence (*Master Data Management*, à écrire en toutes lettres), l'un des domaines du DAMA-DMBOK, référentiel de bonnes pratiques ;
- **dictionnaire des données** : il décrit chaque donnée (nom, définition, format, valeurs admises, règle de saisie ou de calcul, source, responsable) ; il donne au réseau un langage commun (qu'est-ce qu'une « espèce », un « acte de vaccination », un « poids » ?) ;
- **qualité des données** : aptitude des données à servir l'usage qu'on en fait, mesurée selon des dimensions (exactitude, complétude, unicité, cohérence, actualité, accessibilité : ISO/IEC 25012, en principe) ; elle se construit par des contrôles à la saisie, la correction à la source et des responsables désignés, puis se suit par des indicateurs ;
- **interopérabilité** : capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle est **technique** (formats, interfaces), sémantique (mêmes codes, mêmes définitions) et **organisationnelle** (responsabilités, règles communes, mises à jour).

**Quatre défauts des données** (1 pt) parmi (annexe 2.1) :

| Défaut relevé | Dimension de la qualité | Conséquence |
|---|---|---|
| **Espèce, race et poids enregistrés sans règle commune** : espèce en texte libre dans le logiciel B (« chien », « canin », « CN »), deux listes différentes dans A et C, race en texte libre partout, poids sans unité (FILOU pèse 18,4, 18400 ou 18 selon la fiche) | **exactitude** (la valeur ne dit pas sûrement ce qu'elle représente) et **cohérence** entre logiciels | aucune statistique fiable par espèce ou par race ; une dose de médicament calculée sur un poids mal lu met l'animal en danger |
| **Numéro d'identification absent de 18 % des fiches**, ou noté dans le champ « remarques » du logiciel B | **complétude** (et accessibilité : l'information existe mais n'est pas exploitable) | impossible de rapprocher les fiches d'un même animal et d'échanger avec le fichier national d'identification des animaux |
| **Environ 40 000 fiches de propriétaires en double** (300 000 fiches pour 260 000 propriétaires) ; animal recréé sans historique aux urgences d'un centre hospitalier ; trois orthographes et deux téléphones pour M. VASTRELIN | **unicité** ; **actualité** (téléphone différent selon la fiche) | dossier de l'animal éclaté ; environ 10 % des 200 000 rappels de 2028 inutiles (environ 20 000) : FILOU, vacciné en avril 2028 au centre hospitalier, reçoit un rappel en mai 2028 de la clinique du logiciel B |
| **Actes codés différemment** (900, 1 400 et 600 codes ; trois codes pour la vaccination annuelle d'un chien) | **cohérence** | aucune comparaison de l'activité des cliniques par type d'acte, alors que « Réseau 2032 » vise la même qualité de soins partout |
| **Produits sans code commun avec la centrale** ; 20 % des lignes de vente en « divers » | **cohérence** et **complétude** | la centrale ne sait pas ce que vend chaque clinique ; les antibiotiques délivrés à chaque élevage ne peuvent pas être suivis (objectif 3 de « Réseau 2032 ») |
| **Aucun dictionnaire ni responsable** ; la DSI corrige quand on lui signale une erreur | cause commune des défauts (toutes dimensions) | la qualité dépend de chaque clinique ; personne ne corrige à la source |

**L'organisation du référentiel commun** (1 pt) (F07 § 1, 8.1 et 8.3) :
- **les identifiants** : pour l'**animal**, un identifiant réseau unique attribué à la première visite, associé au **numéro d'identification national** (obligatoire dans la fiche, contrôlé sur son format et rapproché du fichier national) ; pour le **propriétaire**, un identifiant réseau unique, après rapprochement des doublons (nom, téléphone, adresse) et désignation d'une fiche maîtresse ; pour l'**acte**, un **catalogue commun des actes** du réseau, avec une table de correspondance des anciens codes des trois logiciels ; pour le **produit**, un **code produit commun**, aligné sur celui qu'utilise la centrale d'achat, avec la correspondance des anciens codes ;
- **le système maître et les responsables** : chaque donnée de référence est créée et modifiée dans un seul système ; les autres la reçoivent sans pouvoir la modifier. Le logiciel A, qui sera généralisé en 2030, peut devenir le système maître des animaux et des propriétaires, le référentiel commun tenant la correspondance avec les logiciels B et C jusque-là ; le catalogue des actes et le catalogue des produits sont tenus dans le référentiel (ou, pour les produits, dans l'outil de la centrale d'achat). Un **propriétaire métier** est désigné pour chaque domaine (un vétérinaire associé référent désigné pour les actes ; la centrale d'achat pour les produits ; la direction des cliniques pour les propriétaires et les animaux) ; un **gestionnaire des données** (ici Mme ORVANDIER) tient le dictionnaire, contrôle la qualité, rapproche les doublons et anime les correspondants des cliniques ; la DSI administre les outils ;
- **les règles de qualité**, inscrites au dictionnaire et contrôlées à la saisie : espèce et race choisies dans des listes communes ; poids obligatoire en kilogrammes, avec un contrôle de vraisemblance selon l'espèce ; numéro d'identification obligatoire et contrôlé ; recherche d'un propriétaire ou d'un animal existant avant toute création ; interdiction des lignes « divers » ; date de dernière mise à jour des coordonnées ; correction à la source, et non dans les tableaux de suivi. La reprise des données des logiciels B et C dans le logiciel A est l'occasion de les nettoyer avant de les reprendre.

**La circulation des données** (0,5 pt) (F07 § 7) : le référentiel diffuse les données de référence, sans ressaisie, aux logiciels des cliniques, au service de prise de rendez-vous en ligne et à l'application des propriétaires (une seule fiche du propriétaire et de l'animal, donc des rappels justes), au portail des éleveurs, à la centrale d'achat et au progiciel de gestion (codes produits communs). Vers les **partenaires**, les échanges reposent sur des identifiants communs : numéro d'identification de l'animal avec le fichier national et les laboratoires d'analyses (rattachement sûr des résultats au bon animal), codes produits partagés avec le grossiste ; l'interopérabilité suppose aussi des règles organisationnelles (qui met à jour quoi, dans quel délai, qui traite les anomalies). Un animal reçu aux urgences d'un centre hospitalier y est retrouvé avec son dossier complet.

**Un indicateur de qualité des données** (0,5 pt) parmi (F07 § 8.3 ; F09 § 4) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de fiches d'animaux complètes | fiches d'animaux actives avec un numéro d'identification valide, une espèce de la liste commune et un poids en kilogrammes / fiches d'animaux actives | contrôles automatiques du référentiel commun | mensuelle | 98 % à la fin de 2030 (82 % des fiches seulement portent aujourd'hui un numéro d'identification) | processus |
| Taux de fiches de propriétaires en double | fiches de propriétaires en double / fiches de propriétaires | référentiel commun (rapprochement des doublons) | mensuelle | moins de 1 % à la fin de 2030 (environ 40 000 fiches sur 300 000 en 2029) | processus |
| Part des lignes de vente en « divers » | lignes de vente de produits saisies en « divers » / lignes de vente de produits | logiciels des cliniques, puis logiciel A | mensuelle | 0 % à la fin de 2030 (20 % en 2029) | processus |

**Réponses tolérées**
- Défaut non listé dans le tableau (par exemple les rappels inutiles ou l'animal recréé aux urgences présentés comme défauts distincts), s'il est tiré de l'annexe 2.1 et rattaché à une dimension de la qualité.
- Dimension nommée autrement (fraîcheur pour actualité, conformité pour exactitude), si elle est expliquée.
- Référentiel commun distinct du logiciel A désigné comme système maître de toutes les données de référence, si les logiciels le consultent sans le modifier et si des responsables sont désignés.
- Indicateur rattaché à un axe ESG (gouvernance), si l'axe est justifié.
- Niveaux d'interopérabilité (technique, syntaxique, sémantique, organisationnelle) présentés en plus des principes demandés.

**Erreurs fréquentes**
- *Gestion des données de référence désignée par son sigle seul* (`ET-13`) — le sigle désigne aussi la gestion des terminaux mobiles.
- *Interopérabilité réduite à sa dimension technique* (`ET-36`) — oublier les règles communes et les responsabilités.
- *Défauts non rattachés aux faits de l'annexe ou principes récités sans application* (`JUR-T01`) — morceau de cours.
- *Modèle de données, requête ou schéma de données construit* (`JUR-T07`) — non demandé.
- *Solution réduite à l'achat d'un outil* — le référentiel suppose des identifiants, des règles et des responsables.
- *Indicateur sans cible ni source* (`ET-18`) — un indicateur porte ses cinq champs.
- *Hors sujet vers les règles d'urbanisation des échanges avec les partenaires ou la planification du déploiement du logiciel unique* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012, modèle de qualité des données | dimensions de la qualité, en principe | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révisée en 2024 | domaines des données de référence, de la qualité, de l'intégration et de l'interopérabilité | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |
| Données de référence, dictionnaire, interopérabilité, propriétaire et gestionnaire des données | définitions et organisation | F07 § 1, 7 et 8.1 | notion de cours |

---

### 2.2 – Les outils décisionnels du réseau (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », rôle et limites des familles d'outils décisionnels (tableur avancé, outil de visualisation en libre-service, tableaux de bord intégrés), informatique décisionnelle comme démarche organisationnelle, choix d'un outil par profil d'utilisateurs, conditions du libre-service (modèle de données partagé, définitions communes, droits, accompagnement). Limites : aucun calcul statistique, aucune requête, aucune manipulation d'outil, aucun produit du marché ; ni conception détaillée d'un tableau de bord, ni instance de gouvernance du SI, ni audit de la délivrance des antibiotiques.

**Annexes mobilisées** : annexe 2.2 (300 fichiers de tableur : 120 d'activité, 60 de fréquentation, 70 de ventes, 50 de stocks ; extractions manuelles mensuelles ; une semaine par mois de consolidation, chiffres trois semaines après la fin du mois ; règles non écrites, versions multiples, macros d'un directeur parti ; 1 050 k€ contre 980 k€ pour le centre hospitalier de Brévillange ; noms et téléphones des propriétaires par messagerie ; aucun suivi des antibiotiques par élevage ; besoins de la direction, des directeurs de clinique et des vétérinaires référents ; trois familles d'outils) ; annexe 2.1 (aucun code commun pour les actes et les produits) ; annexe 2.5 (informatique décisionnelle et libre-service, RGPD) ; annexe 1.1 (62 cliniques, trois logiciels, plan « Réseau 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois familles d'outils présentées, avec une limite de chacune, appliquée au cas ; l'outil distingué de la démarche décisionnelle | 1 |
| 2 | Trois défauts du suivi actuel, chacun appuyé sur un fait de l'annexe 2.2 (collecte manuelle et tardive, définitions divergentes, prolifération et fragilité des fichiers, données personnelles qui circulent, besoins non couverts) | 1 |
| 3 | Un outil recommandé pour chacun des trois profils, justifié par ses besoins (fréquence, autonomie, sources, mobilité) | 1 |
| 4 | Quatre conditions du libre-service présentées et appliquées : modèle de données partagé, définitions communes, droits d'accès, accompagnement des utilisateurs | 1 |

**Réponse attendue**

**Les trois familles d'outils et leurs limites** (1 pt) (F08 § 1 et 6 ; annexe 2.5) : un outil décisionnel n'est que la couche de restitution d'une **démarche** décisionnelle, qui collecte, nettoie, intègre, stocke et restitue les données pour éclairer des décisions ; sans données intégrées et définies, aucun outil ne donnera les mêmes chiffres à tous.

| Famille | Ce qu'elle apporte | Limite principale, appliquée au cas |
|---|---|---|
| **Tableur avancé** (tableaux croisés dynamiques, filtres, graphiques) | outil connu de tous, souple, peu coûteux, adapté aux analyses ponctuelles | versions multiples, règles de calcul non tracées, erreurs de formule et dépendance à l'auteur : c'est la situation des 300 fichiers et du fichier à macros devenu inutilisable ; alimentation manuelle |
| **Outil de visualisation en libre-service** | relie plusieurs sources, s'appuie sur un modèle de données commun, offre des tableaux interactifs (filtrer, descendre jusqu'au détail), partagés avec des droits | n'a de valeur que si les données sont préparées et gouvernées (sinon il reproduit la dispersion des tableurs) ; exige une formation et des licences par utilisateur ; risque de multiplication des tableaux et des définitions |
| **Tableaux de bord intégrés aux logiciels** | prêts à l'emploi, mis à jour en continu, visibles dans l'outil de travail, sans compétence particulière | limités aux données d'un seul logiciel (aucune consolidation du réseau, aucune donnée des cliniques des logiciels B et C avant la généralisation du logiciel A) ; peu modifiables ; définitions fixées par l'éditeur |

**Trois défauts du suivi actuel** (1 pt) parmi (annexe 2.2) :
1. **Une collecte manuelle, lente et coûteuse** : extractions mensuelles des trois logiciels, recopie et consolidation des 62 cliniques ; le contrôleur de gestion y passe une semaine par mois, soit environ un quart de son temps, et les chiffres arrivent trois semaines après la fin du mois : la direction pilote avec un mois de retard, et le temps du contrôleur va à la recopie plutôt qu'à l'analyse.
2. **Des chiffres sans définition commune** : 1 050 k€ contre 980 k€ pour le même chiffre d'affaires de janvier, l'un avec les aliments et à la date des factures, l'autre sans les aliments et à la date des actes ; le comité discute du bon chiffre au lieu de décider. S'y ajoutent des données sources incohérentes (annexe 2.1 : actes et produits sans code commun).
3. **Des fichiers proliférants et fragiles** : 300 fichiers, règles rarement écrites, versions multiples par messagerie, fichier à macros inutilisable depuis le départ de son auteur : le pilotage dépend des personnes et n'est ni tracé ni contrôlé.
4. *Accepté en remplacement* : **des données personnelles qui circulent** (noms et téléphones des propriétaires dans des fichiers envoyés par messagerie), contraire à la minimisation et risqué pour la confidentialité ; ou **des besoins non couverts** (aucun suivi des antibiotiques par élevage, reconstitué à la main, alors que l'usage raisonné des antibiotiques est un objectif de « Réseau 2032 »).

**Un outil pour chacun des trois profils** (1 pt) :

| Profil | Besoin (annexe 2.2) | Outil recommandé | Justification |
|---|---|---|---|
| **Direction du réseau** | vue mensuelle du réseau, mêmes chiffres pour tous, comparaison des cliniques, descente jusqu'à une clinique | **outil de visualisation**, avec des tableaux préparés et validés par le contrôle de gestion, alimentés automatiquement par un entrepôt de données qui consolide les trois logiciels et le progiciel de gestion | seule famille qui consolide plusieurs sources et permet de passer du réseau à la clinique ; la direction consulte plus qu'elle ne construit |
| **Directeurs de clinique** | suivi hebdomadaire de leur site, sans attendre le siège, dans leur outil de travail, sans construire de tableaux | **tableaux de bord intégrés au logiciel A** (dès aujourd'hui dans les 34 cliniques qui l'utilisent, dans toutes après la généralisation), complétés par une page « ma clinique » de l'outil de visualisation pour se comparer au réseau | besoin opérationnel, fréquent, limité à leur site, sans compétence ni temps disponibles ; les cliniques des logiciels B et C se contentent de la page de l'outil de visualisation jusqu'à leur bascule |
| **Vétérinaires référents** | suivi de chaque élevage (visites, vaccinations, antibiotiques délivrés), comparaison aux autres élevages, nouvelles questions chaque mois, sur tablette | **outil de visualisation en libre-service**, sur un modèle de données des élevages préparé par la DSI | besoin d'exploration et de questions nouvelles, qui suppose de construire ses propres analyses ; plusieurs sources (actes, produits, élevages) ; consultation possible sur tablette |

Le tableur reste utile pour des analyses ponctuelles, à condition d'être alimenté par le modèle de données commun et de ne plus servir de source des chiffres officiels.

**Les quatre conditions d'un libre-service maîtrisé** (1 pt) (F08 § 1 et 3 ; F07 § 6) :
- **un modèle de données partagé** : un entrepôt de données (base intégrée et historisée) alimenté automatiquement depuis les logiciels, avec les identifiants du référentiel commun (question 2.1 : actes et produits codés de la même façon), et un modèle commun préparé et contrôlé par la DSI ; chacun construit ses analyses sur les mêmes données, et non sur ses propres extractions ;
- **des définitions communes** : chaque indicateur partagé a une définition écrite et validée par la direction (le chiffre d'affaires d'une clinique comprend-il les aliments ? retient-il la date de l'acte ou celle de la facture ? qu'est-ce qu'un rendez-vous non honoré ? un antibiotique délivré ?) ; on distingue les tableaux certifiés, qui font foi en comité, des analyses personnelles ;
- **des droits d'accès** : la direction voit tout le réseau, chaque directeur sa clinique et la moyenne du réseau, chaque référent les élevages qu'il suit ; les données personnelles des propriétaires et des éleveurs ne figurent dans les analyses que si elles sont nécessaires, et les fichiers cessent de circuler par messagerie (minimisation, annexe 2.5) ;
- **un accompagnement des utilisateurs** : formation adaptée à chaque profil, utilisateurs relais dans les cliniques et parmi les référents, assistance, catalogue des tableaux disponibles ; le temps libéré du contrôleur de gestion (une semaine par mois) sert à animer le dispositif et à analyser les résultats.

**Réponses tolérées**
- Outil de visualisation recommandé aussi aux directeurs de clinique, s'il leur propose des tableaux préparés, sans construction, et si la contrainte du temps est traitée.
- Restitution des données des élevages dans le portail des éleveurs proposée en complément pour les vétérinaires référents, si elle repose sur le même modèle de données.
- Tableurs avancés partagés retenus à titre transitoire, s'ils sont alimentés automatiquement et si leurs règles de calcul sont écrites.
- Chaîne décisionnelle (collecte, nettoyage, intégration, entrepôt, restitution) présentée à la place du modèle de données partagé, si elle est appliquée au cas.

**Erreurs fréquentes**
- *Informatique décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`) — recommander un outil sans données intégrées ni définitions communes.
- *Un seul outil pour tous les profils, sans justification par les besoins* (`JUR-T03`) — description plutôt qu'analyse.
- *Défauts génériques sans lien avec l'annexe* (`JUR-T01`) — ne pas citer les 1 050 et 980 k€, la semaine par mois ou les 300 fichiers.
- *Liste d'indicateurs ou conception détaillée d'un tableau de bord* (`JUR-T07`) — non demandées.
- *Calcul statistique, requête ou produit du marché cité comme solution* (`ET-01`) — non demandés.
- *Hors sujet vers une instance de gouvernance du SI ou vers l'audit de la délivrance des antibiotiques* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Informatique décisionnelle, chaîne de traitement, outils décisionnels et leurs limites | démarche, familles d'outils, libre-service | F08 § 1 et 6 ; annexe 2.5 | notion de cours |
| Entrepôt de données | modèle de données partagé | F07 § 1 et 6 | notion de cours |

---

### 2.3 – Les deux demandes et la conservation des dossiers (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », enjeux réglementaires (principes du RGPD, registre, recommandations de l'autorité de contrôle sur la monétisation et l'anonymisation, Data Act en principe) et économiques de la monétisation, monétisation analysée de façon critique, archivage et conservation des dossiers. Limites : RGPD et Data Act en principe d'après l'annexe 2.5, sans analyse juridique, sans base légale à qualifier, sans qualification des parties, sans formalité ni sanction ; aucune règle des assurances ni de la pharmacie vétérinaire ; durées de conservation données comme des faits ; ni sobriété numérique, ni conservation des images médicales.

**Annexes mobilisées** : annexe 2.3 (assureur : 30 000 animaux assurés, 90 k€ par an, accès permanent aux dossiers médicaux et aux factures pour ajuster les tarifs, invocation du Data Act ; fabricant d'aliments : coordonnées et poids des animaux contre un bon de 10 € et 1 € par propriétaire, aliments de plusieurs fabricants vendus sur conseil ; note de M. BERTILLAC : finalités de collecte, propriétaires jamais informés, registre sans durées, rien de supprimé depuis 2009, 25 % de fiches inactives depuis plus de cinq ans, archives de 16 des 22 cliniques rachetées sur des serveurs anciens, ordonnances et registres sur papier ou dans les logiciels, durées fixées par la direction) ; annexe 2.5 (RGPD, Data Act, monétisation, anonymisation, archivage, cycle de vie) ; annexe 1.1 (chiffre d'affaires de 128 M€ dont 44 M€ de ventes de médicaments et d'aliments, 260 000 propriétaires).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Enjeux présentés : réglementaires (données personnelles des propriétaires, finalité et réutilisation incompatible, minimisation, conservation limitée, registre ; pas de cession de propriété ; anonymisation et pseudonymisation ; Data Act limité aux produits connectés) et économiques (valeur faible et incertaine, coût de préparation, confiance et réputation, valeur d'usage interne) ; archivage (durées, sort final, intégrité et lisibilité dans le temps) | 0,5 |
| 2 | Réponse à chacune des deux demandes : risques, conditions éventuelles et recommandation argumentée (0,5 par demande) | 1 |
| 3 | Trois règles de conservation et d'archivage appliquées au cas (durées et sort final paramétrés, archives des cliniques rachetées, archivage électronique fiable des ordonnances, des registres et des factures, registre tenu à jour) | 1 |

**Réponse attendue**

**Les enjeux** (0,5 pt) (F07 § 8.4 à 8.6 ; F06 § 5 ; F15 § 2 ; annexe 2.5) :
- **réglementaires** : les dossiers médicaux des animaux et les factures, rattachés à l'identité et aux coordonnées des propriétaires, sont des **données personnelles des propriétaires** (les données médicales des animaux ne sont pas pour autant des données de santé de personnes). Elles ont été collectées pour soigner, délivrer et facturer : une transmission à un assureur pour tarifer, ou à un fabricant pour prospecter, est une **finalité nouvelle**, incompatible avec celle annoncée ; la **minimisation** et la **conservation limitée** s'imposent ; le **registre des traitements** décrit chaque traitement, sa finalité et sa durée de conservation. On ne cède pas un **droit de propriété** sur des données personnelles, et les personnes ne renoncent pas à leurs droits ; seules des données réellement **anonymisées** (plus d'individualisation, de corrélation ni d'inférence possibles) sortent de ce cadre, des données **pseudonymisées** restant personnelles. Le **Data Act** organise l'accès de l'utilisateur d'un produit connecté aux données générées par son utilisation et leur transmission au tiers qu'il choisit : il ne concerne pas des dossiers de soins et ne donne à l'assureur aucun droit d'accès propre : seul l'utilisateur d'un produit connecté peut demander que les données issues de son utilisation soient transmises au tiers de son choix ;
- **économiques** : la valeur des données est contextuelle et incertaine ; leur vente suppose un coût de préparation (tri, extraction, contrôle) et fait courir un risque de **confiance** et de **réputation** ; environ un tiers des personnes refusent de vendre leurs données (annexe 2.5) ; la **valeur d'usage** interne (prévention, suivi des élevages, pilotage) est souvent supérieure à un prix de cession ;
- **archivage** : chaque document a une durée de conservation, puis un sort final (destruction ou conservation définitive) ; l'archivage électronique doit garantir l'intégrité, la lisibilité dans le temps et la traçabilité (NF Z42-013 et ISO 14641, normes volontaires ; ISO 15489-1 pour la gestion des documents d'activité) ; conserver sans limite multiplie les risques (fuite, données inexactes, coût) sans créer de valeur.

**La réponse aux deux demandes** (1 pt) :

| | Assureur d'animaux | Fabricant d'aliments |
|---|---|---|
| **Risques** | finalité incompatible (tarifer au lieu de soigner) ; accès permanent et complet, contraire à la minimisation ; transmission contre l'intérêt des propriétaires, dont le tarif augmenterait selon les antécédents de leur animal, donc perte de confiance et risque que des propriétaires cachent des antécédents au vétérinaire ; argument du Data Act erroné ; gain dérisoire : 90 k€ par an, moins de 0,1 % du chiffre d'affaires de 128 M€, au regard des 84 M€ de consultations et d'actes qui reposent sur la confiance | vente de coordonnées et du poids des animaux, donc d'une information sur le surpoids, pour une prospection commerciale que les propriétaires n'ont pas acceptée ; le versement de 1 € par propriétaire en fait une cession de données personnelles ; atteinte à l'indépendance du conseil nutritionnel des vétérinaires et des auxiliaires, alors que la centrale référence plusieurs fabricants ; risque de détourner vers le fabricant des ventes d'aliments faites aujourd'hui en clinique ; gain limité : au plus 260 k€ si les 260 000 propriétaires étaient transmis, environ 0,2 % du chiffre d'affaires |
| **Conditions éventuelles** | seules des **statistiques agrégées et anonymisées** (fréquence de certaines opérations par espèce, race et âge, par exemple), qui ne permettent ni d'isoler un animal ni son propriétaire, sans exclusivité et sans accès aux dossiers ; transmission d'un document au cas par cas à la demande du propriétaire, pour son propre remboursement ; décision de la direction générale et mise à jour du registre | aucune transmission de données ; à la rigueur, bons de réduction remis en clinique aux propriétaires qui le souhaitent, sans transfert de leurs données, dans le respect de la liberté de conseil des vétérinaires |
| **Recommandation** | **refuser l'accès aux dossiers et aux factures** ; répondre que le Data Act ne fonde pas la demande ; étudier, si l'intérêt est réel, la fourniture de statistiques anonymisées | **refuser la transmission des coordonnées et des poids** ; valoriser en interne les données de poids, dans le respect de leur finalité de soin, par des conseils nutritionnels donnés en clinique |

**Trois règles de conservation et d'archivage** (1 pt) parmi (annexe 2.3 ; F07 § 8.4 ; F06 § 4 et 5) :
1. **Appliquer les durées fixées par la direction et un sort final** : inscrire les durées dans le registre des traitements et les paramétrer dans les logiciels (le logiciel A, une fois généralisé) ; à l'échéance, supprimer ou anonymiser le dossier médical (cinq ans après la dernière visite) et la fiche d'un propriétaire sans animal suivi (trois ans après le dernier contact), ce qui concerne d'emblée une grande partie des 25 % de fiches inactives depuis plus de cinq ans ; distinguer la base courante et les archives, d'accès restreint ; ne pas reprendre dans le logiciel A les données dont la durée est dépassée.
2. **Reprendre la maîtrise des archives des 16 cliniques rachetées** : inventaire, extraction dans des formats ouverts et pérennes, vérification de la lisibilité, versement dans le système d'archivage du réseau des seuls documents encore dans leur durée de conservation, destruction tracée des autres, puis arrêt des serveurs anciens ; fin de la dépendance à un ancien prestataire.
3. **Archiver électroniquement, de façon fiable, les ordonnances, les registres et les factures** : une règle unique pour toutes les cliniques (fin du mélange entre papier et logiciel), dans un système d'archivage qui garantit l'intégrité, l'horodatage, la traçabilité des accès et la lisibilité pendant cinq ou dix ans, en s'inspirant des normes NF Z42-013 et ISO 14641 (volontaires) ; un plan de classement inspiré d'ISO 15489-1 ; une destruction tracée à l'échéance.
4. *Accepté en remplacement* : **désigner les responsables et contrôler** : M. BERTILLAC tient le registre et les durées, la DSI exploite le système d'archivage, chaque directeur de clinique veille à l'application ; revue annuelle des purges et des archives.

**Réponses tolérées**
- Refus de toute statistique transmise à l'assureur, s'il est argumenté par la confiance des propriétaires.
- Partenariat avec le fabricant limité à des actions de prévention menées par les cliniques, sans transfert de données.
- Consentement des propriétaires évoqué comme condition, en principe et sans analyse juridique.
- Recours à M. BERTILLAC pour instruire les demandes, présenté comme un choix d'organisation.

**Erreurs fréquentes**
- *Monétisation présentée sans regard critique* — accepter 90 k€ ou 1 € par propriétaire comme une recette sans risque.
- *« Les données appartiennent au réseau »* — faux pour les données personnelles des propriétaires (F07 § 10).
- *Données médicales des animaux présentées comme des données de santé de personnes* — elles ne le sont pas ; c'est leur rattachement aux propriétaires qui en fait des données personnelles.
- *Pseudonymisation présentée comme une anonymisation* — des données pseudonymisées restent personnelles.
- *Data Act présenté comme un droit d'accès de l'assureur* — il organise l'accès de l'utilisateur d'un produit connecté et la transmission au tiers qu'il choisit.
- *Analyse juridique* (au-delà des principes attendus par `JUR-D04`) — base légale, droits des personnes, règles des assurances, sanctions : non demandés et relevant de l'UE 1.
- *Durées de conservation discutées ou remplacées par d'autres* — elles sont fixées par l'annexe.
- *Hors sujet vers la sobriété numérique ou la conservation des images médicales* — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | principes : finalités, compatibilité des réutilisations, minimisation, conservation limitée, registre des traitements, en principe | `rgpd` ; F15 § 2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2023/2854 (Data Act), applicable depuis le 12/09/2025 | accès de l'utilisateur d'un produit connecté aux données de son utilisation et transmission au tiers de son choix, en principe | `data_act` ; F07 § 8.5 ; annexe 2.5 | en vigueur |
| Autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? » (17/11/2025) | pas de cession de propriété ; environ un tiers des personnes refusent de vendre leurs données | `cnil_monetisation_2025` ; F07 § 8.6 ; annexe 2.5 | publié |
| Autorité de contrôle française, « L'anonymisation de données personnelles » (19/05/2020) | trois critères de l'anonymisation ; la pseudonymisation laisse des données personnelles | `cnil_anonymisation_2020` ; F07 § 8.6 ; annexe 2.5 | publié |
| NF Z42-013 et ISO 14641, archivage électronique | intégrité et conservation des documents, normes volontaires, en principe | `nf_z42_013`, `iso_14641` ; F06 § 5 ; annexe 2.5 | en vigueur |
| ISO 15489-1, gestion des documents d'activité | concepts et principes, plan de classement, sort final, en principe | `iso_15489_1` ; F06 § 4 ; annexe 2.5 | en vigueur |
| Cycle de vie des données et conservation | étapes, durée et sort final | F07 § 8.4 | notion de cours |

---

### 2.4 – Le coût du système d'information du réseau (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », dépenses du SI par nature et par destination (fonctionnement et projets), coûts cachés engagés hors de la DSI, ratios de cadrage lus et comparés à un repère de même périmètre, interprétation. Limites : additions et divisions simples en ordre de grandeur ; aucune refacturation, aucune analyse d'écarts, aucune règle comptable, aucun calcul actualisé, aucun coût de revient de produits ou de prestations ; ni coût total de possession, ni tableau de bord du SI, ni instance de gouvernance.

**Annexes mobilisées** : annexe 2.4 (dépenses de la DSI de 2028 par nature et par destination : 1 800, 1 400, 1 000, 600 et 400 k€ ; fonctionnement 4 300 k€, projets 900 k€, total 5 200 k€ ; dépenses des cliniques hors DSI : 400, 300 et 100 k€, soit 800 k€ de fonctionnement ; question des associés ; « environ 4 % » selon la directrice administrative et financière ; repères du panel : 3 % à 5 %, 25 % à 35 %, 60 à 90 k€ par site ; conventions) ; annexe 2.5 (contrôle de gestion du SI) ; annexe 1.1 (62 cliniques, chiffre d'affaires de 128 M€, dépenses du SI d'environ 5,2 M€, plan « Réseau 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Fondamentaux présentés et appliqués : dépenses par nature et par destination, fonctionnement et projets, coûts engagés hors de la DSI, ratios de cadrage lus à périmètre identique | 0,5 |
| 2 | Coût complet reconstitué : 5 200 + 800 = 6 000 k€, dont fonctionnement 4 300 + 800 = 5 100 k€ et projets 900 k€ | 0,5 |
| 3 | Trois ratios en ordre de grandeur : environ 97 k€ par clinique (près de 100 k€) ; environ 4,7 % du chiffre d'affaires (un peu moins de 5 %) ; 15 % de projets | 0,5 |
| 4 | Interprétation au regard du panel et réponse argumentée aux associés : niveau dans le haut de la fourchette, structure déséquilibrée vers le fonctionnement, coût par clinique au-dessus du repère et moyenne à nuancer, dépenses des cliniques à rendre visibles | 1 |

**Réponse attendue**

**Les fondamentaux** (0,5 pt) (F09 § 2 ; annexe 2.5) : le contrôle de gestion appliqué au SI rend la dépense lisible et la rapproche de ce qu'elle apporte. Il présente les dépenses **par nature** (personnel, licences et abonnements, prestations, matériels, télécommunications) et **par destination** : le **fonctionnement** fait tourner le SI existant, les **projets** le transforment ; l'équilibre entre les deux dit si le SI prépare l'avenir. Il recherche aussi les **coûts engagés hors de la DSI** (achats des sites, abonnements souscrits par les métiers), qui font partie du coût réel du SI. Les **ratios de cadrage** (dépenses du SI rapportées au chiffre d'affaires, part des projets, coût par site ou par utilisateur) se comparent à un repère **de même périmètre** ; ils mesurent un **effort**, non une performance (point valorisé, non exigé), et se complètent par la qualité du service rendu et la valeur créée. À TALVÉRANE, les 5,2 M€ annoncés ne couvrent que la DSI : les 0,8 M€ achetés par les cliniques ne sont suivis par personne.

**Le coût complet du SI de 2028** (0,5 pt) (annexe 2.4) :

| Destination | DSI (k€) | Cliniques (k€) | Coût complet (k€) |
|---|---|---|---|
| Fonctionnement | 4 300 | 800 (400 + 300 + 100) | **5 100** |
| Projets | 900 | 0 | **900** |
| **Total** | **5 200** | **800** | **6 000** |

**Les trois ratios** (0,5 pt), en ordre de grandeur :
- **coût du SI par clinique** : 6 000 k€ / 62 cliniques, **environ 97 k€**, soit près de 100 k€ (6 000 / 60 = 100) ;
- **part du chiffre d'affaires** : 6,0 M€ / 128 M€, **environ 4,7 %**, un peu moins de 5 % (5 % de 128 M€ représentent 6,4 M€) ; et non « environ 4 % », chiffre qui ne retient que la DSI ;
- **part des projets** : 900 / 6 000 = **15 %**.

**L'interprétation** (1 pt) :
- **le niveau** : avec 4,7 % du chiffre d'affaires, le réseau se situe **dans le haut de la fourchette du panel** (3 % à 5 %). Le chiffre de « 4 % » donné aux associés le place au milieu, mais il n'est pas comparable : le panel retient le coût complet, achats des sites compris ;
- **la structure** : les projets ne représentent que **15 %** du coût complet, contre 25 % à 35 % dans le panel : 85 % des dépenses servent à faire tourner un SI hérité des rachats (trois logiciels de gestion vétérinaire et leurs licences, maintenance des postes des cliniques, achats dispersés). Le réseau dépense beaucoup pour maintenir et peu pour transformer, alors que « Réseau 2032 » exige des projets (prévention et suivi à distance, accompagnement des élevages). La généralisation du logiciel A et la fin des achats en double doivent réduire le fonctionnement pour dégager des moyens de projets, à dépense totale comparable ;
- **le coût par clinique** : près de 100 k€, **au-dessus du repère** de 60 à 90 k€, ce qui confirme le poids de l'hétérogénéité ; mais cette moyenne est à nuancer : elle répartit aussi les dépenses du siège et des services communs, et un centre hospitalier ouvert jour et nuit, avec son imagerie, consomme bien plus qu'une petite clinique ; un ratio par site dépend de la taille des sites et se lit avec prudence ;
- **les dépenses des cliniques** : 0,8 M€, plus d'un dixième du coût complet, engagés hors de la DSI et suivis par personne : coûts cachés, doublons (agenda en ligne à côté du service de rendez-vous du réseau), matériels non inventoriés ; ils doivent être recensés chaque année et intégrés au budget du SI (catalogue d'achats, avis de la DSI) ;
- **la réponse aux associés** : « le SI coûte environ 6 M€, près de 100 k€ par clinique et un peu moins de 5 % du chiffre d'affaires : c'est dans la fourchette du panel rapporté au chiffre d'affaires, un peu au-dessus par clinique, mais c'est mal réparti, avec trop de fonctionnement, trop peu de projets et 0,8 M€ dépensés sans pilotage ». Un ratio mesure un effort : il se complète par la qualité du service rendu aux cliniques et par l'avancement de « Réseau 2032 ».

**Réponses tolérées**
- Coût par clinique arrondi à 100 k€, ou présenté comme compris entre 95 et 100 k€, si le calcul est expliqué.
- Part des projets calculée sur les seules dépenses de la DSI (900 / 5 200, environ 17 %), si le candidat signale que le panel porte sur le coût complet et conclut de même.
- Coût par personne employée (6 000 k€ pour 1 240 personnes, environ 5 k€) proposé en complément, s'il est présenté comme un autre repère et non comparé au panel.
- Distinction entre coûts directs, indirects et cachés présentée en plus des fondamentaux demandés.

**Erreurs fréquentes**
- *Ratio calculé sur les seules dépenses de la DSI et comparé au panel* — périmètres différents.
- *Ratio lu comme une performance* — « 4 % du chiffre d'affaires, donc le SI est bien géré ».
- *Moyenne par clinique présentée sans nuance* — un centre hospitalier et une petite clinique n'ont pas les mêmes besoins.
- *Indicateurs de coûts dans une logique fermée* (`JUR-A03`) — limiter la discussion au montant total sans examiner sa structure.
- *Refacturation aux cliniques, analyse d'écarts ou coût de revient des actes* — hors du sujet et, pour les deux derniers, de l'UE 3.
- *Règle comptable sur les achats informatiques des cliniques* — non demandée (UE 4).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué au SI : dépenses par nature et par destination, fonctionnement et projets, coûts cachés, ratios de cadrage comparés à un repère fictif de même périmètre | définitions, méthode et lecture | F09 § 0, 1 et 2 ; annexe 2.5 | notion de cours |
