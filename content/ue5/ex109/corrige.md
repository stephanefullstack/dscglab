# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 109 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 3.1, schéma directeur ; § 3.2, portefeuille de projets), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 3, COBIT 2019 ; § 4, ISO/IEC 38500 ; § 6, comitologie), F03 architecture et urbanisation (§ 1, urbanisation ; § 3, interopérabilité et cohérence inter-organisationnelle ; § 5, SaaS et réversibilité), F04 ESN et contrats (§ 1, typologie des contrats ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 6, risques de la relation), F05 projets et changement (§ 1, acteurs ; § 2, méthodes ; § 2.2, Scrum), F06 connaissances (§ 2.1, architecture fonctionnelle ; § 2.2, gouvernance), F09 performance du SI (indicateurs à cinq champs), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La planification stratégique du système d'information | `1.1.c` Méthodologies de planification stratégique du SI | 3,5 |
| 1.2 La gouvernance du système d'information | `1.2.a` Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité | 3 |
| 1.3 La cohérence des échanges avec les partenaires | `1.3.c` Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle | 2 |
| 1.4 Le portefeuille des contrats informatiques | `1.4.b` Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle | 2 |
| 1.5 La conduite du projet de nouvelle application d'enchères | `1.5.b` Méthodologies de gestion de projet (cycle en V, agile, hybride) ; `1.5.d` Planification des ressources, délais, coûts et qualité | 2 |
| 1.6 La base de l'expertise | `1.6.b` Architecture fonctionnelle des systèmes de knowledge management | 1,5 |
| **Dossier 1 – Orienter, gouverner et conduire l'évolution du système d'information** |  | **14** |

Répartition indicative : connaissances (planification stratégique, gouvernance, urbanisation et interopérabilité, types de contrats, méthode agile, gestion des connaissances) environ 3,5 points (items 1.1 b-1, 1.2 a-1, 1.3 a-1, 1.5 a-1, et la part de définition des items 1.4 a-1 et 1.6 a-1) ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des sociétés n'est attendu : l'égalité des sept associés, leur réunion mensuelle et le comité de direction sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Aucune réglementation des ventes aux enchères ni de la profession, aucune analyse juridique des contrats, aucun chiffrage des projets et aucune analyse stratégique générale du secteur ne sont demandés.

---

### 1.1 – La planification stratégique du système d'information (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (projet d'ALDERVANCE Conseil, réactions des associés, note du prédécesseur), 1.1 (plan « CORMAVEL 2032 », DSI, dépenses du système d'information), 1.3 (achats des départements), 1.5 et 1.6 (échéances et dates qui pèsent sur les priorités) et 1.8 (planification stratégique du système d'information).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Première insuffisance étayée par l'annexe 1.2 : une liste de projets sans état des lieux, sans cible et sans lien avec « CORMAVEL 2032 » | 0,5 |
| a-2 | Deuxième insuffisance : ni priorité, ni trajectoire, ni estimation de la charge et des dépenses, au regard de la capacité de la DSI et de l'enveloppe (réactions de M. VERNOSSAC, de Mme BRAMEVILLE et de Mme LORVANDE) | 0,5 |
| a-3 | Troisième insuffisance : une démarche fermée (associés et départements non consultés), sans pilotage ni révision organisée | 0,5 |
| b-1 | Planification stratégique du système d'information définie (horizon pluriannuel, stratégie, cible, portefeuille priorisé, trajectoire, pilotage), distinguée d'une liste de projets ou d'un plan de projet | 0,5 |
| b-2 | Étapes de la démarche, ce que chacune produit et acteurs associés à chacune (associés, départements, DSI, secrétaire générale, prestataires) | 0,5 |
| b-3 | Horizon relié à « CORMAVEL 2032 » et révision (revue annuelle, révision sur événement, indicateurs de suivi) | 0,5 |
| b-4 | Trois critères de priorité des projets, appliqués au cas (contribution aux objectifs, urgence et risque, faisabilité au regard de la capacité et de l'enveloppe, dépendances), qui répondent aux positions des associés | 0,5 |

**Réponse attendue**

*1.1 a) – Trois insuffisances du projet d'ALDERVANCE Conseil*

| Insuffisance | Faits (annexe 1.2) | Conséquence |
|---|---|---|
| **1. Une liste d'outils, pas une stratégie du système d'information** (0,5 pt) | douze projets énumérés sans état des lieux, sans description du système d'information visé et sans lien avec les quatre objectifs de « CORMAVEL 2032 » ; plusieurs projets portent sur des équipements ou des outils (postes, couverture sans fil, intranet) ; le renouvellement des postes est inscrit sans être relié au quatrième objectif (numérique responsable), qu'il pourrait contredire ; rien ne dit en quoi le projet 9 sert la confiance (deuxième objectif) | le système d'information risque d'être modernisé sans être aligné : personne ne peut dire ce que chaque projet apporte aux ventes en ligne, à la confiance ou à la sobriété |
| **2. Ni priorités, ni trajectoire, ni réalisme** (0,5 pt) | aucun ordre de priorité ni étape intermédiaire ; sept projets prévus en 2028 alors que l'exploitation et l'assistance occupent environ les deux tiers du temps des six personnes de la DSI et que le fonctionnement courant absorbe l'essentiel de l'enveloppe de 2,2 M€ votée pour 2028 ; aucune estimation de la charge ni des dépenses | le document ne permet pas de trancher entre M. VERNOSSAC (« faisons tout en 2028 ») et Mme BRAMEVILLE (« d'abord l'application d'enchères ») ; Mme LORVANDE ne peut ni financer ni ordonner les projets |
| **3. Une démarche fermée et sans pilotage** (0,5 pt) | seuls le président et le prédécesseur ont été rencontrés ; aucun autre associé, aucun responsable de département, alors que chaque associé achète ses propres outils (annexe 1.3) ; « révisée si besoin » : ni date de revue, ni indicateur, ni instance qui la suive ; « la DSI conduira » tous les projets, seule | la feuille de route n'a pas l'adhésion des associés égaux qui devraient la porter ; elle sera débordée par les demandes et les achats des départements et deviendra vite caduque |

*1.1 b) – La démarche proposée aux associés*

**Définition** (0,5 pt). La **planification stratégique du système d'information** est la démarche par laquelle la direction fixe, pour plusieurs années (trois à cinq ans en général) et à partir de la stratégie de l'organisation, les orientations du système d'information, le système visé (la cible), un **portefeuille de projets priorisé** et la **trajectoire** pour y parvenir, puis en pilote la réalisation et la révise ; elle prend la forme d'un schéma directeur ou d'une feuille de route (annexe 1.8 ; F01 § 3.1). Elle se distingue d'une **liste de projets**, comme celle d'ALDERVANCE Conseil, et d'un **plan de projet**, qui organise un seul projet (ET-07).

**Étapes, productions et acteurs** (0,5 pt) :

| Étape (2028) | Ce qu'elle produit | Acteurs associés |
|---|---|---|
| **1. Cadrage** (avril) | mandat, calendrier, comité de pilotage de la démarche | le président et la réunion des associés, qui mandatent ; la secrétaire générale ; vous (DSI), qui conduisez la démarche |
| **2. État des lieux** (mai-juin) | inventaire des applications et des outils achetés par les départements, des contrats et de leurs échéances, des dépenses (environ 2,1 M€) et de la capacité de la DSI ; besoins et difficultés recueillis | les sept associés et les responsables des douze départements, en entretiens ; des experts ; la secrétaire générale (contrats, dépenses) ; TERMOLYS et les éditeurs pour l'existant technique |
| **3. Orientations** (juillet) | quatre orientations du système d'information, chacune reliée à un objectif de « CORMAVEL 2032 » | la réunion des associés, sur proposition de la DSI |
| **4. Cible et portefeuille** (septembre) | système visé (comptes et lots tenus une seule fois et partagés avec les partenaires, nouvelle application d'enchères, base de l'expertise, sobriété des équipements) ; une fiche par projet candidat, y compris les douze projets d'ALDERVANCE Conseil et les demandes des départements, avec son objectif, sa charge et ses dépenses en ordre de grandeur | la DSI, avec les correspondants des départements ; ALDERVANCE Conseil peut apporter un appui |
| **5. Trajectoire** (octobre-novembre) | projets classés selon les critères ci-dessous, répartis en vagues dans la limite de l'enveloppe annuelle et de la capacité de la DSI, avec leurs jalons | proposée par la DSI et la secrétaire générale, validée par la réunion des associés en décembre 2028, un an après l'adoption de « CORMAVEL 2032 » |
| **6. Pilotage** (en continu) | indicateurs de suivi par orientation, état d'avancement des projets | instances de gouvernance du système d'information (question 1.2) |

**Horizon et révision** (0,5 pt). L'horizon est celui de « CORMAVEL 2032 » : **2029-2032**, soit quatre ans, la première vague (2029-2030) étant détaillée et les suivantes indicatives. Le plan est **revu chaque année** par les associés, en décembre, à partir des indicateurs de suivi (avancement des projets, contribution aux objectifs) ; il est **révisé** sans attendre si un événement le remet en cause (évolution de la stratégie, défaillance d'un prestataire, échec d'un projet). « Révisée si besoin » devient une révision datée, préparée et décidée. Sans attendre la validation du plan en décembre 2028, quelques mesures immédiates sont décidées par les associés en 2028 : la nouvelle application d'enchères, attendue pour la vente de prestige, et les échéances contractuelles de PIXORANE (30/06/2028) et de la photothèque (30/09/2028) ; elles sont ensuite reprises dans le plan.

**Trois critères de priorité** (0,5 pt) :
1. **La contribution à un objectif de « CORMAVEL 2032 »** : un projet qui n'en sert aucun ne passe pas ; la nouvelle application d'enchères sert le premier objectif (ventes en ligne, enchérisseurs de 95 pays) et le deuxième (paiement rattaché au compte de l'acheteur).
2. **L'urgence et le risque** : échéances proches (contrat de PIXORANE au 30/06/2028, maintenance de la photothèque au 30/09/2028), départs des experts en 2029 et 2030, vente de prestige du 9 décembre 2028, lots adjugés deux fois.
3. **La faisabilité au regard des ressources et des dépendances** : charge rapportée au tiers du temps de la DSI disponible pour les projets, dépenses compatibles avec l'enveloppe annuelle, ordre imposé par les dépendances (les comptes et les lots tenus une seule fois avant le raccordement automatique aux plateformes).

Ces critères répondent aux associés : « tout faire en 2028 » est impossible au regard de la capacité et de l'enveloppe ; « d'abord l'application d'enchères » est fondé, car elle sert deux objectifs et une date imposée, mais ce doit être le résultat d'un classement partagé, non d'une préférence.

**Réponses tolérées**
- Démarche en cinq ou sept étapes, ou présentée comme celle d'un schéma directeur, si chaque étape produit un livrable pour CORMAVEL Enchères et associe des acteurs du cas.
- Horizon de trois à cinq ans s'il est justifié (cinq ans glissants, 2028-2032).
- Autres critères de priorité pertinents et appliqués : obligations à respecter, effet sur la durabilité, satisfaction des départements, rapport entre la valeur et la charge.
- Insuffisances formulées autrement (horizon trop court, aucun indicateur, la DSI seule chargée de tout), si elles sont étayées par l'annexe 1.2.

**Erreurs fréquentes**
- *Stratégie du système d'information réduite à une liste d'outils* ou à leur ordre de réalisation (ET-06 ; `JUR-G02`).
- *Planification confondue avec un plan de projet* : tâches et durées de projets présentées comme une démarche de planification (ET-07).
- *Réponse récitée*, étapes génériques sans acteurs ni faits du cas (`JUR-T01` ; `JUR-T08`).
- *Grille de classement chiffrée appliquée aux douze projets, chiffrage des projets ou analyse stratégique générale du marché des ventes aux enchères* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Planification stratégique du système d'information, schéma directeur | horizon de trois à cinq ans, état des lieux, orientations, cible, portefeuille, pilotage et révision ; distinction avec le plan de projet | F01 § 3.1 et § 3.2 ; ET-07 | notion de cours |

---

### 1.2 – La gouvernance du système d'information (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.a` « Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (associés et départements, constats, témoignages), 1.1 (comité de direction, DSI, ESN, photothèque) et 1.8 (gouvernance du système d'information).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du système d'information définie (la direction évalue, oriente et surveille ; distincte du management) et appliquée au cas : achats découverts à la facture, aucune instance commune, demandes traitées à l'ordre d'arrivée ou selon l'insistance, aucun indicateur | 0,5 |
| a-2 | Instances : composition, rôle et fréquence ; place des sept associés, des départements (correspondants) et de la DSI ; pas de réunion de plus chaque semaine (1 pt si les trois parties prenantes sont associées avec rôle et fréquence ; 0,5 si l'une manque) | 1 |
| a-3 | Trois règles de décision précises et applicables sur les achats d'outils et sur les projets | 0,5 |
| a-4 | Premier indicateur de pilotage complet (formule, source, fréquence, cible, axe), relié à un constat de l'annexe 1.3 | 0,5 |
| a-5 | Indicateur de durabilité complet, intégré à la gouvernance (décision qui le fait évoluer), relié au constat sur les postes ou les images | 0,5 |

**Réponse attendue**

*La gouvernance du système d'information et la situation de CORMAVEL Enchères* (0,5 pt)

La **gouvernance du système d'information** est l'ensemble des instances, des rôles, des règles de décision et des indicateurs par lesquels la direction **évalue** les besoins et les options, **oriente** l'usage du système d'information par ses décisions et **surveille** ses résultats, au service de la stratégie ; le **management** (la DSI, les chefs de projet) planifie et exécute dans ce cadre. COBIT 2019, référentiel de l'ISACA, distingue ainsi gouvernance et management ; ISO/IEC 38500:2024, norme de lignes directrices, en donne les principes pour la direction (annexe 1.8 ; F02 § 2 à § 4). Elle associe les parties prenantes clés et suit des indicateurs de performance et de durabilité.

À CORMAVEL Enchères, la gouvernance est éclatée entre sept associés égaux : chacun achète les outils de ses départements (14 outils ou abonnements en 2027, pour environ 150 k€, découverts par la DSI à la facture ; 2 des 5 abonnements à des bases de prix couvrent les mêmes objets ; une base de données sur le poste d'une assistante) ; aucune instance commune ne décide des projets et des achats ; la DSI traite les demandes dans l'ordre d'arrivée, « sauf quand un associé insiste » ; aucun indicateur n'est présenté aux associés ; les questions de durabilité ne leur ont jamais été posées. Le président veut que chacun soit entendu, sans réunion de plus chaque semaine ; M. QUESSIGNAC veut des règles claires et équitables.

*Les instances* (1 pt)

| Instance | Composition | Rôle | Fréquence |
|---|---|---|---|
| **Comité stratégique du système d'information** : une réunion des associés consacrée au système d'information | les sept associés, sous la présidence de M. SALVATIER ; la secrétaire générale ; vous (DSI), qui préparez les dossiers | valide le plan du système d'information et sa révision annuelle ; répartit l'enveloppe annuelle entre les orientations et les départements ; décide des projets importants et des achats au-delà du seuil fixé ; fixe les règles communes (achats, données des acheteurs et des lots, sécurité, restitution des données par les prestataires) ; suit les indicateurs | deux fois par an, en janvier et en juillet, hors des grandes ventes, en prolongement de la réunion mensuelle des associés : pas de réunion supplémentaire |
| **Comité des demandes et des projets** | vous (animation) ; la secrétaire générale ; un **correspondant numérique par associé**, choisi parmi les responsables ou les experts de ses départements (sept au total) ; le responsable des ventes en ligne | reçoit toutes les demandes et tous les projets d'achat d'outils ; les classe selon les critères publiés (question 1.1) ; décide dans la limite de la part d'enveloppe déléguée ; suit l'avancement des projets ; renvoie au comité stratégique les décisions importantes ou contestées ; publie ses décisions à tous les associés | mensuelle |
| **Comités de pilotage des projets** | le sponsor (un associé), le responsable métier, le chef de projet de la DSI, le prestataire | suivent délais, jalons et risques de chaque projet important (nouvelle application d'enchères, base de l'expertise) | mensuelle, pendant le projet |

Les **correspondants numériques** relaient les besoins des départements, testent les solutions et diffusent les décisions ; ils donnent à chaque associé une voix égale au comité mensuel, ce qui répond au président et à M. QUESSIGNAC. Le comité de direction reçoit, chaque trimestre, l'état des indicateurs.

*Trois règles de décision* (0,5 pt)

1. **Aucun achat d'outil ou d'abonnement numérique sans demande préalable à la DSI**, quel qu'en soit le montant : la secrétaire générale n'engage aucune commande sans le visa de la DSI. Les demandes courantes et peu coûteuses (par exemple moins de 10 k€ par an, sans données partagées) sont visées par la DSI sous quinze jours, ce qui préserve la réactivité que demande M. VERNOSSAC ; au-delà, ou si l'outil touche aux données des acheteurs ou des lots, le comité mensuel décide ; au-delà d'un second seuil, le comité stratégique.
2. **Tout projet entre au portefeuille par une fiche** (objectif de « CORMAVEL 2032 » servi, charge, dépenses en ordre de grandeur, risques, effet sur la durabilité) et il est **classé selon les critères publiés** ; le classement et les décisions sont communiqués à tous les associés ; aucune demande ne passe devant les autres parce qu'un associé insiste.
3. **Avant toute souscription, les conditions communes sont vérifiées** : absence de doublon avec un outil existant (les deux bases de prix en double), comptes et lots repris des référentiels communs, sécurité des accès, restitution des données en fin de contrat ; les outils validés forment un catalogue où les départements choisissent librement.

*Deux indicateurs de pilotage* (0,5 pt chacun)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Part des dépenses numériques engagées après décision de la gouvernance** (0,5 pt) | montant des achats d'outils, d'abonnements et de prestations numériques engagés après visa de la DSI ou décision d'un comité / montant total des dépenses numériques facturées × 100 | factures du PGI rapprochées du relevé des décisions du comité des demandes et des projets | trimestrielle ; présentée au comité de direction chaque trimestre et au comité stratégique en janvier et en juillet | 100 % à fin 2029 (en 2027, les 14 outils et abonnements, environ 150 k€, ont été découverts à la facture) | processus |
| **Durée moyenne d'usage des postes de travail retirés du parc** (0,5 pt) | somme des durées d'usage des postes retirés dans l'année / nombre de postes retirés dans l'année | inventaire du parc tenu par TERMOLYS, contrôlé par la DSI | annuelle ; présentée au comité stratégique de janvier | au moins 5 ans à partir de 2032 (aujourd'hui 3 ans pour chacun des 180 postes, par contrat, qu'ils fonctionnent ou non) | environnement |

Le second indicateur est intégré à la gouvernance : il suppose une **décision** du comité stratégique, qui fixe une règle de renouvellement fondée sur l'état des postes et la fait inscrire dans le contrat de TERMOLYS à son échéance du 31/03/2029 (question 1.4).

**Réponses tolérées**
- Une seule instance de décision (le comité mensuel) assortie d'une revue annuelle par les associés, si les trois parties prenantes y ont un rôle et si les fréquences sont réalistes ; comité stratégique trimestriel accepté.
- Seuils de délégation différents, ou règles formulées autrement (catalogue d'outils validés, revue mensuelle des factures numériques), s'ils sont précis et applicables.
- Autre indicateur de pilotage complet : part des demandes ayant reçu une décision dans le mois, part des projets du portefeuille reliés à un objectif de « CORMAVEL 2032 ».
- Autre indicateur de durabilité complet et relié à la gouvernance : part des décisions d'achat et de projet assorties d'une évaluation de durabilité ; part des images de la photothèque dont la durée de conservation en haute définition est fixée.
- Axe « gouvernance » (ESG) pour le premier indicateur, s'il est justifié.

**Erreurs fréquentes**
- *Gouvernance confondue avec le management de la DSI* ou réduite à un organigramme (F02 § 8 ; `JUR-G06`).
- *Indicateur incomplet ou générique* (« satisfaction des utilisateurs » sans formule ni cible), ou *indicateur de durabilité isolé*, sans décision qui le fasse évoluer (ET-18 ; `JUR-A02` ; limite du programme).
- *Instances sans les associés ou sans les départements*, ou réunions hebdomadaires de tous les associés, contraires au témoignage du président (`JUR-T08`).
- *Pouvoirs des associés, statuts de la société ou droit des sociétés analysés*, maturité de la gouvernance évaluée (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| COBIT 2019 (ISACA) | référentiel de gouvernance et de management : la gouvernance évalue, oriente et surveille ; le management exécute | `cobit_2019` ; F02 § 3 | en vigueur [V] |
| ISO/IEC 38500:2024 | norme de lignes directrices pour la gouvernance des technologies de l'information par la direction | `iso_38500_2024` ; F02 § 4 | en vigueur [S] |
| Comitologie du système d'information | comité stratégique, comité d'arbitrage, comités de pilotage | F02 § 6 | notion de cours |
| Indicateur à cinq champs | formule, source, fréquence, cible, axe | F09 ; 00_LISEZMOI | notion de cours |

---

### 1.3 – La cohérence des échanges avec les partenaires (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.c` « Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle ». Limites : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. » « En UE 8 du DCG : interopérabilité fonctionnelle et en UE 5 du DSCG : urbanisation stratégique et architecturale. »

**Annexes mobilisées** : annexes 1.4 (échanges et constats), 1.1 (applications, plateformes, « CORMAVEL 2032 ») et 1.8 (urbanisation et interopérabilité).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Urbanisation et interopérabilité définies (blocs faiblement couplés, donnée de référence à un seul propriétaire, échanges maîtrisés ; interopérabilité technique, sémantique et organisationnelle, entre organisations) | 0,5 |
| a-2 | Trois défauts de cohérence étayés par l'annexe 1.4 et reliés à leurs conséquences (0,5 pour trois défauts ; 0 en deçà) | 0,5 |
| b-1 | Trois principes d'urbanisation et d'interopérabilité entre organisations, chacun relié à un défaut (0,5 pour deux principes, 1 pour trois) | 1 |

**Réponse attendue**

*Définitions* (0,5 pt)

**Urbaniser** le système d'information, c'est l'organiser, par analogie avec l'urbanisme d'une ville, en blocs fonctionnels (zones, quartiers, îlots) faiblement couplés et reliés par des échanges maîtrisés, de sorte qu'il évolue avec la stratégie sans tout reconstruire ; une donnée de référence y a **un seul propriétaire** et une fonction n'y est assurée qu'une fois (annexe 1.8 ; F03 § 1). L'**interopérabilité** est la capacité de systèmes différents, ici ceux de plusieurs organisations, à échanger des données et à les utiliser ; elle est **technique** (échanges automatisés), **sémantique** (même sens des données : un lot, une catégorie, un acheteur) et **organisationnelle** (responsabilités et processus partagés) (F03 § 3 ; F07 § 7 ; ET-36). La **cohérence inter-organisationnelle** suppose que la maison et ses partenaires partagent les mêmes références.

*Trois défauts de cohérence* (0,5 pt)

| Défaut | Faits (annexe 1.4) | Conséquences |
|---|---|---|
| **1. Le lot n'a pas d'identité commune** | le logiciel de gestion des ventes classe les lots dans ses rubriques, ORBALOT et VENDAVIO dans leurs propres catégories et sous leurs propres numéros ; exports manuels, reclassement à la main (une journée pour deux personnes par vente retransmise) ; aucune mise à jour quand le lot est adjugé ailleurs | 9 lots adjugés deux fois en octobre 2027, adjudications reprises et acheteurs dédommagés : atteinte directe à la confiance (deuxième objectif) |
| **2. L'acheteur n'a pas de compte unique, et le paiement n'y est pas rattaché** | comptes distincts dans le logiciel de gestion des ventes, l'application et chaque plateforme ; environ un compte sur dix est un doublon ; PAYVERANE verse les paiements avec sa propre référence, rapprochés à la main chaque matin ; environ 1 200 paiements restés plus d'une semaine sans compte en 2027 | comptes des acheteurs peu fiables (deuxième objectif), connaissance incomplète des collectionneurs (premier objectif) |
| **3. Des échanges point à point, manuels et sans retour** | ressaisie des enchères gagnées (une demi-journée par vente) ; transporteurs prévenus par courriel, sans retour sur l'état des livraisons ; personne n'est chargé de mettre à jour à temps les plateformes quand un lot est adjugé en salle | temps perdu, erreurs de ressaisie, acheteurs qui appellent pour savoir où est leur lot : la relation personnelle promise par le premier objectif se dégrade |

*Trois principes* (1 pt)

1. **Une donnée de référence, un propriétaire, un identifiant** (répond aux défauts 1 et 2) : le logiciel de gestion des ventes est le **référentiel** des lots et des acheteurs ; chaque lot porte un identifiant CORMAVEL unique, transmis aux plateformes et repris dans leurs retours ; la correspondance entre les rubriques de la maison et les catégories de chaque plateforme est établie et tenue une seule fois (interopérabilité sémantique) ; l'application d'enchères et le paiement s'appuient sur le compte unique de l'acheteur.
2. **Des échanges automatisés et découplés, par une zone d'échange, plutôt que des exports et des ressaisies** (répond aux défauts 1 et 3) : chaque partenaire est raccordé une seule fois à une zone d'échange du système d'information, et non par des liens point à point ; un changement d'état (lot adjugé, paiement reçu, lot livré) est transmis automatiquement à tous ceux qui en ont besoin, ce qui supprime les doubles adjudications et les rapprochements manuels ; changer de plateforme ou de transporteur ne touche pas le reste du système d'information.
3. **Une interopérabilité organisationnelle convenue avec chaque partenaire** (répond aux défauts 2 et 3) : pour ORBALOT, VENDAVIO, PAYVERANE et les transporteurs, une convention d'échange précise ce qui est échangé, quand, qui corrige une erreur et dans quel délai, et quels retours sont dus (référence du compte de l'acheteur dans chaque paiement, état de chaque livraison) ; les données personnelles des acheteurs transmises aux partenaires sont limitées à ce qui est nécessaire et protégées, comme l'exige en principe le RGPD.

Ces principes s'inscrivent dans la stratégie : ils servent la confiance et la relation avec les collectionneurs, et non une simple modernisation technique (limite du programme).

**Réponses tolérées**
- Défauts regroupés autrement (absence de référentiel commun, ruptures de la chaîne de la vente, partenaires sans responsabilités définies), s'ils sont étayés par l'annexe 1.4.
- Découpage en zones (référentiels, ventes, paiements, logistique, échanges avec les partenaires) présenté à l'appui des principes, sans cartographie détaillée.
- Mention d'interfaces de programmation (API) ou d'un bus d'échange en principe, sans détail technique.

**Erreurs fréquentes**
- *Urbanisation réduite à une vision technique* ou à une liste de connecteurs (ET-20 ; `JUR-G07`).
- *Interopérabilité réduite à sa dimension technique*, sans le sens partagé des catégories ni les responsabilités des partenaires (ET-36).
- *Formats ou détail technique des échanges avec les plateformes, schéma technique* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Urbanisation du système d'information | zones, quartiers, îlots ; donnée de référence à un seul propriétaire ; zone d'échange plutôt que liens point à point | F03 § 1 | notion de cours |
| Interopérabilité et cohérence inter-organisationnelle | niveaux technique, sémantique, organisationnel ; référentiels partagés entre organisations | F03 § 3 ; F07 § 7 ; ET-36 | notion de cours |
| RGPD | protection des données personnelles des acheteurs, en principe | `rgpd` ; F15 | en vigueur depuis le 25/05/2018 [V] |

---

### 1.4 – Le portefeuille des contrats informatiques (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.b` « Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle ». Limites : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. » ; aucune procédure de choix d'un prestataire n'est à organiser.

**Annexes mobilisées** : annexes 1.5 (tableau des contrats), 1.1 (DSI, dépenses du système d'information) et 1.8 (contrats de prestation informatique).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Six contrats ou groupes de contrats rattachés chacun à son type, avec une justification tirée de l'annexe 1.5 (1 pt pour six rattachements justes, 0,5 pour quatre ou cinq) | 1 |
| b-1 | Deux risques du portefeuille actuel, étayés par l'annexe 1.5 | 0,5 |
| c-1 | Trois mesures de gouvernance contractuelle, précises et reliées aux risques | 0,5 |

**Réponse attendue**

*Le rattachement des contrats* (1 pt)

| Contrat | Type | Justification (annexe 1.5) |
|---|---|---|
| Éditeur du logiciel de gestion des ventes | **logiciel en ligne loué (SaaS)** | logiciel standard hébergé et mis à jour par l'éditeur, abonnement annuel par utilisateur ; la maison reste responsable de ses données et de leurs conditions de restitution, aujourd'hui inconnues |
| Agence PIXORANE | **régie** | jours de développeurs facturés au temps passé, à la demande, sans engagement sur un résultat ni sur un délai : le client dirige les travaux et porte le risque du résultat |
| ESN TERMOLYS | **infogérance** (partielle : infrastructure, postes, assistance) | prise en charge durable d'une partie du système d'information contre une redevance fixe, avec des niveaux de service |
| Éditeur de la photothèque | **licence d'un progiciel installé sur site, avec contrat de maintenance** | logiciel acheté en 2016, installé sur les serveurs du siège ; l'éditeur assure corrections et mises à jour contre une redevance annuelle |
| Société KODARINE | **forfait** | livrable défini (module de prise de rendez-vous), prix (60 k€) et délai (septembre 2027) fixés : le prestataire s'engage sur le résultat, à condition que le besoin soit précisément décrit, ce qui n'a pas été le cas (une page) |
| Plateformes ORBALOT et VENDAVIO | **services en ligne standard rémunérés à la commission** (de la famille du SaaS) | service standard, conditions générales des plateformes non négociées, commission sur chaque lot adjugé |

*Deux risques du portefeuille actuel* (0,5 pt)

1. **Dépendance et dérive de la régie de PIXORANE** : c'est le plus gros montant (420 k€ en 2027) ; les départements s'adressent directement aux développeurs ; personne ne contrôle le temps facturé ; l'agence connaît seule l'application ; le contrat se reconduit tacitement le 30/06/2028, dans deux mois, sans que les conditions de la nouvelle application aient été pensées.
2. **Un portefeuille que personne ne pilote** : échéances dispersées et reconductions tacites (30/06/2028, 30/09/2028, 31/03/2029, 31/12/2029) ; niveaux de service de TERMOLYS mesurés mais jamais lus ; conditions de restitution des données du logiciel de gestion des ventes inconnues ; deux tiers du prix de KODARINE payés pour un module incomplet, sans réception ; Mme LORVANDE n'a « aucune vue d'ensemble ».

*Trois mesures de gouvernance contractuelle* (0,5 pt)

1. **Un registre unique des contrats et un calendrier des échéances**, tenus par la secrétaire générale avec la DSI : pour chaque contrat, un responsable côté CORMAVEL, l'objet, le montant, l'échéance et le préavis, les niveaux de service, les données confiées et leurs conditions de restitution ; les échéances sont examinées par le comité des demandes et des projets au moins six mois à l'avance. Première application : la reconduction de PIXORANE au 30/06/2028 est limitée à une courte durée, couvrant au moins le projet jusqu'à la mise en service de la fin de novembre 2028, le temps de redéfinir le cadre ; la maintenance de la photothèque au 30/09/2028 est décidée au regard du plan du système d'information.
2. **Un suivi régulier des contrats importants** (TERMOLYS, éditeur du logiciel de gestion des ventes, PIXORANE) : un comité de suivi trimestriel avec chaque prestataire, la lecture des niveaux de service et des indicateurs de suivi ; pour la régie, les demandes passent par le seul responsable du produit et une liste priorisée, et le temps facturé est rapproché de ce qui est livré.
3. **Des contrats décidés dans la stratégie et la gouvernance du système d'information** : tout renouvellement ou nouveau contrat est décidé par les instances de la question 1.2, selon le type adapté au besoin (régie pilotée pour un besoin mouvant, forfait seulement pour un besoin décrit précisément), avec en principe des niveaux de service mesurables, la restitution des données et la remise du code et de la documentation des développements ; pour KODARINE, le solde n'est payé qu'après une recette sur des critères écrits ; la règle de renouvellement des postes est revue à l'échéance de TERMOLYS (question 1.2).

**Réponses tolérées**
- Plateformes rattachées au SaaS, ou qualifiées de « service en ligne à la commission », si la justification tient au caractère standard et non négocié du service.
- Plateformes présentées comme un contrat commercial d'intermédiation plutôt que comme une prestation informatique, reposant sur un service en ligne standard non négocié : rattachement accepté s'il est justifié.
- Photothèque qualifiée de logiciel installé sur site (on premise) avec maintenance par l'éditeur ; rapprochement de la maintenance avec la tierce maintenance applicative accepté s'il est expliqué (maintenance assurée par l'éditeur et non par un tiers).
- Autres risques étayés : données personnelles confiées aux prestataires sans conditions connues ; dépendance envers les conditions générales des plateformes ; défaillance du forfait faute de description du besoin.
- Mesures formulées autrement (gestionnaire des contrats, revue annuelle du portefeuille par les associés), si elles sont précises et reliées aux risques.

**Erreurs fréquentes**
- *Régie et forfait inversés* (« la régie engage le prestataire sur le résultat ») ; infogérance confondue avec la régie (ET-31).
- *SaaS présenté comme un transfert total de responsabilité* au fournisseur : la maison reste responsable de ses données et de leur restitution (ET-30 ; F03 § 5.2).
- *Analyse juridique des clauses, de la responsabilité ou du litige avec KODARINE ; procédure de choix d'un nouveau prestataire* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des contrats de prestation informatique | régie, forfait, infogérance, tierce maintenance applicative, SaaS ; critères de choix | F04 § 1 ; ET-31 | notion de cours |
| Gouvernance de la relation et risques | comités, responsable du contrat, dépendance, réversibilité | F04 § 4 à § 6 ; F03 § 5.3 | notion de cours |

---

### 1.5 – La conduite du projet de nouvelle application d'enchères (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.b` « Méthodologies de gestion de projet (cycle en V, agile, hybride) » ; `1.5.d` « Planification des ressources, délais, coûts et qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (note de la cheffe de projet, ensembles de fonctionnalités, capacité de l'équipe), 1.1 (enchérisseurs en ligne de 95 pays), 1.4 (paiements non rattachés) et 1.8 (méthodes de conduite de projet).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Principe d'une méthode agile présenté (itérations courtes d'un mois au plus, incréments essayés par les utilisateurs, liste des besoins ordonnée par la valeur, adaptation), distingué du cycle en V | 0,5 |
| a-2 | Choix justifié par l'annexe 1.6 (besoins mouvants, enchérisseurs étrangers à associer, date et capacité fixées, périmètre ajustable) et rôles des acteurs du cas (responsable du produit et sa suppléance, cheffe de projet, équipe de réalisation, sponsor, utilisateurs) | 0,5 |
| b-1 | Ordre retenu et justifié (socle d'abord, puis ensembles classés par la valeur) et mois d'achèvement de chaque ensemble : socle en juillet, paiement intégré en septembre, troisième ensemble en octobre ou en novembre | 0,5 |
| b-2 | Effet de juin (20 jours perdus) et conséquence : 280 jours de charge pour 260 jours de capacité, il manque 20 jours ; le dernier ensemble n'est pas complet à la fin de novembre ; réduction de son périmètre pour la vente de prestige, le reste après la vente | 0,5 |

**Réponse attendue**

*1.5 a) – Une méthode agile*

Une **méthode agile** conduit le projet par **itérations courtes** (d'un mois au plus pour un Sprint selon The Scrum Guide de novembre 2020), chacune livrant un **incrément** utilisable, présenté aux utilisateurs et ajusté selon leurs retours ; les besoins sont tenus dans une **liste ordonnée par la valeur** par un **responsable du produit**, et l'équipe s'adapte aux besoins qui évoluent (transparence, inspection, adaptation). Elle s'oppose au **cycle en V**, qui enchaîne des phases planifiées à partir d'un besoin figé et découvre tard les écarts (annexe 1.8 ; F05 § 2) (0,5 pt).

Elle convient à la nouvelle application d'enchères (0,5 pt avec les rôles) :
- **des besoins qui bougent** : le parcours de paiement, les langues et l'ordre des besoins ne sont pas arrêtés ; figer un cahier des charges maintenant reviendrait à figer des hypothèses ;
- **des utilisateurs à associer en chemin** : les enchérisseurs étrangers, qui font une large part des ventes en ligne (six lots sur dix, 95 pays), n'ont jamais été consultés ; un panel d'enchérisseurs essaie chaque incrément ;
- **une date et une capacité fixées, un périmètre ajustable** : la vente de prestige du 9 décembre 2028 ne se déplace pas ; l'agilité livre d'abord ce qui a le plus de valeur et ajuste le contenu, plutôt que la date ;
- **un contrat de régie** avec PIXORANE, compatible avec des itérations, à condition que la maison pilote réellement le travail (question 1.4).

| Rôle | Titulaire | Responsabilités |
|---|---|---|
| Sponsor | M. Grégoire SALVATIER, président, ou un associé désigné | porte le projet devant les associés, arbitre ce qui dépasse l'équipe |
| Responsable du produit | M. Thibault ARNESSAC, responsable des ventes en ligne, avec un suppléant désigné pour juin et décembre | tient et ordonne la liste des besoins, recueille les attentes des départements et des enchérisseurs, accepte les incréments |
| Animatrice de l'équipe (rôle de Scrum Master) | Mme Maëlle TOURNIVAL, cheffe de projet de la DSI | veille au cadre, organise les itérations, lève les obstacles, suit la capacité |
| Équipe de réalisation | les deux personnes de la DSI et les développeurs de PIXORANE | conçoivent, réalisent et testent chaque incrément |
| Utilisateurs | départements, panel d'enchérisseurs français et étrangers | essaient les incréments lors des revues |

*1.5 b) – La planification des quatre ensembles*

Capacité cumulée à la fin de chaque mois : mai 40 jours, juin 60, juillet 100, août 140, septembre 180, octobre 220, novembre 260.

| Ordre | Ensemble | Charge | Charge cumulée | Achèvement | Justification |
|---|---|---|---|---|---|
| 1 | Socle | 100 jours | 100 | fin juillet 2028 (40 + 20 + 40) | les trois autres ensembles s'appuient sur lui ; il porte les comptes uniques des enchérisseurs |
| 2 | Paiement intégré | 60 jours | 160 | septembre 2028 | fiabilité des comptes des acheteurs (deuxième objectif ; environ 1 200 paiements restés plus d'une semaine sans compte en 2027) |
| 3 | Enchères automatiques | 40 jours | 200 | octobre 2028 | permettent aux collectionneurs qui ne peuvent suivre la vente de prestige en direct de déposer un ordre à l'avance |
| 4 | Application mobile en plusieurs langues | 80 jours | 280 | 60 jours réalisés à la fin de novembre ; 20 jours manquent | clientèle internationale ; commencée en octobre |

(0,5 pt)

**L'effet de juin et la conséquence pour la vente de prestige** (0,5 pt). En juin, la capacité tombe à 20 jours, faute de responsable métier : le socle s'achève fin juillet au lieu de la mi-juillet (40 + 40 + 20), et toute la suite est décalée. Sur mai à novembre, la charge est de 280 jours pour une capacité de 260 jours : **il manque 20 jours**, exactement ceux perdus en juin. Le socle, le paiement intégré et les enchères automatiques seront en service à la fin de novembre ; **l'application mobile en plusieurs langues ne sera pas complète**. Comme aucune mise en service n'est autorisée en décembre, la réponse agile est de **réduire son périmètre** pour la vente de prestige (par exemple l'application mobile en français et en anglais seulement, ou la consultation du catalogue et les enchères sans les autres fonctions), décidée par le responsable du produit, et de mettre en service le reste **après la vente**. Ni la date ni la qualité ne sont sacrifiées. Désigner dès maintenant un suppléant du responsable métier pour juin pourrait limiter la perte de ces 20 jours.

**Réponses tolérées**
- Application mobile en plusieurs langues placée avant les enchères automatiques, au regard de la clientèle internationale : elle s'achève alors en novembre et ce sont les enchères automatiques qui manquent de 20 jours ; la conclusion (un ensemble incomplet, périmètre réduit, reste après la vente) est la même.
- Approche hybride proposée si elle garde des itérations pour les besoins mouvants et si elle est justifiée par le cas.
- Itérations de deux semaines ou d'un mois ; capacité présentée par itération plutôt que par mois.
- Renfort de développeurs de PIXORANE proposé, s'il est noté que la contrainte de juin tient à la disponibilité du responsable métier et non au nombre de développeurs.

**Erreurs fréquentes**
- *Agile présenté comme l'absence de méthode ou de planification* ; rôles de Scrum inventés ou responsable du produit confondu avec le chef de projet (ET-32 ; F05 § 9).
- *Méthodes récitées sans lien avec les besoins du projet* (`JUR-P02` ; `JUR-T01`).
- *Oubli de la baisse de juin ou du socle à réaliser en premier* ; conclusion que tout tiendra avant la vente, ou report de la mise en service en décembre.
- *Diagramme de Gantt, calcul de marge ou chiffrage du projet* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| The Scrum Guide (novembre 2020) | Sprint d'un mois au plus ; responsable du produit, Scrum Master, développeurs ; liste ordonnée des besoins ; incrément | `scrum_guide_2020` ; F05 § 2.2 | en vigueur [V] |
| Cycle en V, méthodes agiles, critères de choix | stabilité du besoin, disponibilité des métiers, date imposée | F05 § 2.1 et § 2.3 | notion de cours |
| Acteurs du projet | sponsor, maîtrise d'ouvrage, maîtrise d'œuvre, comité de pilotage | F05 § 1 | notion de cours |

---

### 1.6 – La base de l'expertise (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.b` « Architecture fonctionnelle des systèmes de knowledge management ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.7 (note de Mme FONTMORIN), 1.1 (douze départements, logiciel de gestion des ventes, photothèque, inventaires chez les particuliers), 1.3 (abonnements à des bases de prix) et 1.8 (gestion des connaissances, données personnelles).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Contenus de la base, tirés de l'annexe 1.7, qui couvrent les connaissances des experts (provenances, faux, ateliers, comparables, prix) et pas seulement des documents | 0,5 |
| a-2 | Fonctions de capture, d'organisation, de recherche et de partage, chacune appliquée au cas | 0,5 |
| a-3 | Liens avec le logiciel de gestion des ventes et la photothèque (par identifiant, sans copie), et accès lors des inventaires (consultation hors connexion, saisie synchronisée, accès protégé) | 0,5 |

**Réponse attendue**

Une base de l'expertise est un **système de gestion des connaissances** : elle organise l'identification, la capture, l'organisation, la recherche, le partage et la mise à jour de ce que savent les experts, et pas seulement le stockage de documents (annexe 1.8 ; F06 § 2.1 ; ET-21).

*Les contenus* (0,5 pt) : les **fiches d'expertise**, reprises des quelque 60 000 fiches des tableurs personnels dans une présentation commune ; les **objets comparables** et les **résultats des ventes passées** (prix d'adjudication, date, vente) ; les **références de prix** des 5 abonnements, accessibles depuis la fiche ; les **provenances déjà rencontrées**, les **faux repérés** et les **« mains » d'ateliers**, aujourd'hui connus des seuls experts ; les **catalogues** imprimés depuis 1984, numérisés en commençant par les départements les plus demandés ; les **retours d'expérience** de Mme DARMANGES (départ en 2029) et de M. CAVERIAC (départ en 2030), recueillis avant leur départ.

*Les fonctions* (0,5 pt) :

| Fonction | Application à CORMAVEL Enchères |
|---|---|
| **Capture** | fiche saisie au fil de l'inventaire et du catalogage, selon un modèle commun aux douze départements ; reprise des fiches des tableurs ; alimentation automatique par les résultats des ventes ; entretiens avec les deux experts proches de la retraite, mis par écrit ; signalement d'un faux ou d'une provenance par l'expert qui les a vus |
| **Organisation** | classement commun (départements, époques, matières, ateliers, provenances) et mots-clés partagés ; liens entre l'objet, ses images, ses ventes et ses comparables ; un expert référent par département valide les fiches et les alertes et veille à leur mise à jour |
| **Recherche** | recherche par critères et en texte libre, qui retrouve en quelques minutes un objet comparable, sa provenance et son prix, comme le demandent les experts |
| **Partage** | consultation par tous les experts, quel que soit leur département, alors que personne ne voit aujourd'hui les fiches d'un collègue ; alertes sur les faux diffusées à tous ; commentaires entre experts ; droits d'accès selon le profil |

*Les liens et l'accès en inventaire* (0,5 pt) :
- **Logiciel de gestion des ventes** : il reste la source des descriptions et des résultats ; la base s'y relie par l'identifiant du lot, sans copie, et la fiche s'enrichit automatiquement quand l'objet est vendu ; les experts n'ont plus à savoir interroger le logiciel.
- **Photothèque** : les images restent dans la photothèque ; la fiche y renvoie par l'identifiant de l'objet, sans dupliquer les images en haute définition, ce qui évite de multiplier les copies ; on ne cherche plus les images à partir du seul numéro de la vente.
- **Inventaire chez un particulier** : application sur tablette ou téléphone, avec une sélection de fiches et de comparables du département consultable **hors connexion**, saisie sur place synchronisée au retour ; accès protégé par une authentification, car les fiches contiennent des **données personnelles** (anciens propriétaires dans les provenances, vendeurs), protégées en principe par le RGPD : accès limité aux experts qui en ont besoin, données réduites au nécessaire.

**Réponses tolérées**
- Architecture présentée en couches (contenus, fonctions, accès) ou en schéma lisible, si les quatre fonctions, les deux liens et l'accès en inventaire y figurent.
- Fonction de mise à jour et de retrait ajoutée (revue périodique des fiches, propriétaire de chaque contenu), valorisée.
- Recherche à partir d'une photographie mentionnée comme une possibilité future, sans développement.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à une GED ou à la numérisation des catalogues* (ET-21 ; limite du programme).
- *Copie des images en haute définition dans la base* ou liste d'outils sans fonctions (`JUR-T03`).
- *Produit du marché cité, gestion des compétences des experts, modèle de conversion des connaissances développé pour lui-même, organisation des données de la photothèque ou des documents de provenance* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Architecture fonctionnelle d'un dispositif de gestion des connaissances | identifier, capter, organiser, diffuser, utiliser, mettre à jour ; intégration au flux de travail | F06 § 2.1 et § 2.2 ; ET-21 | notion de cours |
| RGPD | protection des données personnelles contenues dans les fiches, en principe | `rgpd` ; F15 | en vigueur depuis le 25/05/2018 [V] |
