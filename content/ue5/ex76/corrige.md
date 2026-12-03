# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 76 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement ; § 4, relations entre la DSI, la direction et les métiers ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 2, gouvernance et management ; § 3, COBIT 2019 ; § 6, comitologie), F03 architecture (§ 2, cartographies ; § 3, interopérabilité ; § 7, pièges), F05 projets (§ 3, cahier des charges ; § 5, risques ; § 6, qualité, recette et maintenance), F06 connaissances (§ 1, tacite et explicite ; § 2.1, architecture fonctionnelle ; § 2.2, gouvernance ; § 2.3, appropriation), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 5, AI Act), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 L'alignement du système d'information sur « Parcours 2032 » | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3 |
| 1.2 La gouvernance du système d'information | `1.2.a` Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité ; `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 3 |
| 1.3 La télésurveillance, l'outil d'IA de tri des alertes et la cartographie des trois sites | `1.3.d` Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … ; `1.3.b` Cartographie applicative et fonctionnelle des SI | 3 |
| 1.4 Le projet PASSAVIA : cahier des charges, risques et plan qualité | `1.5.c` Élaboration d'un cahier des charges fonctionnel et technique ; `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) ; `1.5.f` Mise en œuvre et contrôle du plan qualité | 2,5 |
| 1.5 Le partage des connaissances entre les soignants des trois sites | `1.6.a` Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle ; `1.6.c` Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) | 2,5 |
| **Dossier 1 – Aligner le système d'information sur « Parcours 2032 » et conduire ses premiers projets** |  | **14** |

Répartition indicative : connaissances (alignement et matrice d'alignement, gouvernance du SI, apprentissage automatique et IA générative, cartographie applicative, cahier des charges, risques et plan qualité, connaissances tacites et explicites) environ 3,5 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, b-1, 1.4 a-1, c-1, 1.5 a-1, pour la part de définition qu'ils contiennent) ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucune réglementation de la santé ni des hôpitaux n'est attendue : les faits relatifs au directoire, à la CME, à la télésurveillance et aux événements indésirables sont donnés par l'énoncé et ne s'analysent pas juridiquement.

---

### 1.1 – L'alignement du système d'information sur « Parcours 2032 » (3 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (objectifs déclinés en processus, matrice ébauchée, demandes des services), 1.1 (sites, activité, système d'information, « Parcours 2032 ») et 1.7 (alignement stratégique, matrice d'alignement).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Alignement stratégique défini (cohérence permanente et dynamique, non réduite à un choix technique) ; principe de la matrice expliqué (des objectifs aux processus, puis aux applications) et appliqué au cas | 0,5 |
| a-2 | Matrice complétée : gestion des lits reliée aux objectifs 2 et 1, rendez-vous et admission reliés aussi aux objectifs 1 et 2, ruptures rattachées à l'objectif 3, ligne de l'objectif 4 construite | 0,5 |
| a-3 | Trois constats commentés : objectifs mal servis (objectif 4 sans application, objectif 2 servi par des tableurs), fragmentation (trois applications pour un processus, doubles saisies), matrice construite par la DSI seule à partir des applications | 0,5 |
| b-1 | Trois orientations, chacune reliée à un objectif, à une technologie ou à un usage et aux demandes reprises (0,5 par orientation complète) | 1,5 |

**Réponse attendue**

*1.1 a) – La matrice d'alignement*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation (annexe 1.7 ; F01 § 1). Il est dynamique : l'adoption de « Parcours 2032 » en novembre 2027 oblige à le refaire. Il ne se réduit pas à un choix technique : un logiciel unique de rendez-vous ne vaut que par ce qu'il apporte aux parcours des patients. Une **matrice d'alignement** traduit ce principe en partant de la stratégie : chaque objectif est décliné en processus, puis chaque processus est rapproché des applications qui le soutiennent ; les cases vides montrent les objectifs mal servis, les cases multiples les doublons, les tableurs et les ressaisies les ruptures (0,5 pt).

La matrice corrigée (en gras, les corrections ; 0,5 pt) :

| Processus | Applications actuelles | Objectif 1 | Objectif 2 | Objectif 3 | Objectif 4 |
|---|---|---|---|---|---|
| Programmation du bloc opératoire | logiciel du bloc ; tableur de l'unité ambulatoire | X | | **X** : le programme est saisi deux fois et l'identité ressaisie depuis l'admission | |
| Rendez-vous et admission | trois logiciels ; portail de Bramonde | **X** : rendez-vous et préadmission avant l'opération ambulatoire | **X** : enregistrement à l'arrivée aux urgences, admission du patient qui monte dans un lit | X : trois applications pour un même processus | |
| Sortie et suivi à domicile | DOMIVEILLE ; deux dossiers patients ; papier | X | | **X** : plateforme isolée, comptes rendus ressaisis | **X** : le suivi à domicile évite des déplacements des patients |
| Accueil aux urgences | module urgences du dossier de Bramonde | | X | | |
| Gestion des lits | un tableur par site | **X** : places de chirurgie ambulatoire et d'hospitalisation à prévoir | **X** : les patients des urgences qui doivent être hospitalisés attendent un lit (demande D2) ; la gestion des lits est l'un des leviers de l'objectif 2 | **X** : rupture, aucun lien avec les admissions et les urgences | |
| **Suivi de l'empreinte environnementale** (énergie des bâtiments, équipements et usages numériques) | **aucune application ; demande D7 non traitée** | | | | **X** : objectif sans application ni donnée |

**Trois constats** (0,5 pt) :
1. **Deux objectifs sont mal servis.** L'objectif 4 n'a ni processus, ni application, ni donnée : il ne peut être ni piloté ni mesuré. L'objectif 2 repose en partie sur la gestion des lits (demande D2), que la DSI juge hors de toute stratégie parce qu'elle « n'est qu'un tableur » : un processus utile à la stratégie repose sur trois tableurs tenus par téléphone.
2. **Le système d'information est fragmenté.** Un même processus est couvert par trois applications (rendez-vous et admission), deux dossiers patients se partagent les sites, la télésurveillance est isolée, le programme du bloc est saisi deux fois : chaque rupture ralentit l'ambulatoire et les urgences et contredit l'objectif 3.
3. **La matrice est une vue technique, construite par la DSI seule à partir de la liste des applications.** Elle ne met une croix que là où une application existe et ignore les processus que la stratégie rend prioritaires ; ni les médecins, ni les soignants, ni les directions n'y ont contribué, et les demandes des services ne lui sont pas rattachées. C'est l'alignement réduit à l'inventaire des outils (F01 § 8) : la matrice doit être refaite avec les métiers, puis tenue à jour par la gouvernance (question 1.2).

*1.1 b) – Trois orientations du système d'information*

Trois orientations (0,5 pt chacune, si l'objectif, la technologie ou l'usage, et les demandes reprises sont indiqués) :

| Orientation | Objectif servi | Technologie ou usage à saisir | Demandes reprises |
|---|---|---|---|
| **1. Un parcours ambulatoire numérique de bout en bout** : rendez-vous et préadmission en ligne pour les trois sites, rappel la veille et questionnaire le lendemain, programme du bloc relié à l'admission | objectif 1 (60 % de chirurgie ambulatoire), objectif 3 | portail des patients étendu aux trois sites, messages automatiques sur téléphone, PASSAVIA comme socle unique de l'admission | D1, D6 |
| **2. Une télésurveillance prête à changer d'échelle** : plateforme reliée à l'admission et aux dossiers patients, ouverte à d'autres maladies chroniques et aux patients de Lisseval et de Châtelvigne, tri des alertes assisté par l'apprentissage automatique, sous contrôle des infirmières | objectif 1 (1 500 patients suivis), objectif 3 | objets connectés au domicile ; IA de tri des alertes (question 1.3) | D3 |
| **3. Une gestion des lits en temps réel pour les trois sites** : lits occupés et libres mis à jour par les admissions et les sorties, visibles par les urgences et les cadres de santé | objectif 2 (durée de passage réduite d'un tiers), objectif 3 | tableau de bord partagé en temps réel, alimenté automatiquement au lieu du téléphone | D2 |

Les demandes D4, D5, D7 et D8 ne sont pas écartées : elles passent par les règles d'arbitrage de la question 1.2, qui les situent au regard de « Parcours 2032 » (D7 sert l'objectif 4). Priorité : l'orientation 1 repose sur PASSAVIA, déjà en recette ; l'orientation 3 répond à l'objectif le moins outillé.

**Réponses tolérées**
- Référence au modèle d'alignement stratégique (Henderson et Venkatraman, 1993), en lisant la matrice comme une perspective d'exécution de la stratégie, si elle sert l'analyse et ne remplace pas la matrice.
- Croix discutées autrement si elles sont justifiées par l'annexe 1.2 A (rendez-vous et admission reliés à l'objectif 4 par la prise de rendez-vous en ligne qui évite des déplacements).
- Orientation tournée vers la **mesure de l'empreinte environnementale** (objectif 4, demande D7 et inventaire des équipements numériques), ou vers **un dossier patient unique** (objectif 3), à la place de l'une des trois.
- Matrice présentée sous la forme d'une liste des corrections, si chaque correction est justifiée.

**Erreurs fréquentes**
- *Alignement réduit au remplacement des logiciels* ou à la convergence technique des deux dossiers patients (`JUR-G02` ; ET-06).
- *Matrice recopiée sans correction ni commentaire* (`JUR-T03` analyser, ne pas décrire ; `JUR-T08` exploiter toutes les annexes).
- *Orientations sans objectif ni demande des services, ou chiffrées* (`JUR-T07` répondre à la seule question posée).
- *Développement sur le financement de l'hôpital ou la réglementation de la télésurveillance* — non demandé.
- *Schéma directeur ou portefeuille de projets construits* (ET-07) — non demandés.
- *Analyse des causes de la durée de passage aux urgences* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique | cohérence permanente et dynamique ; erreur de l'adéquation technique | F01 § 1 et § 8 ; ET-06 | notion de cours |
| Matrice d'alignement | objectifs, processus, applications ; doublons et ruptures | F01 § 1 et § 7 ; F03 § 2 | notion de cours |

---

### 1.2 – La gouvernance du système d'information (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.a` « Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité » ; `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (note de la responsable de la DSI, témoignages), 1.1 (gouvernance de l'établissement, effectif, DSI, organigramme), 1.2 (demandes des services) et 1.7 (gouvernance du SI, COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI définie (évaluer, orienter, surveiller ; distincte du management) ; instances associant la direction, la communauté médicale, les soignants des trois sites et la DSI, avec composition, fréquence et rôle | 0,5 |
| a-2 | Règles d'arbitrage des demandes : guichet unique, critères reliés à « Parcours 2032 », niveaux de décision, aucun achat sans la DSI, réponse motivée | 0,5 |
| a-3 | Deux indicateurs complets (formule, source, fréquence, cible, axe) et un critère de durabilité intégré à la grille d'arbitrage | 0,5 |
| b-1 | Trois tensions tirées des témoignages, chacune avec un levier (0,5 par tension analysée avec son levier) | 1,5 |

**Réponse attendue**

*1.2 a) – Une gouvernance du système d'information pour les trois sites*

La **gouvernance du système d'information** est l'ensemble des instances, des règles et des responsabilités par lesquelles la direction **évalue** les besoins, **oriente** les choix et **surveille** la performance et les risques du système d'information ; le **management** exécute ces choix (annexe 1.7 ; F02 § 2). COBIT 2019, référentiel de l'ISACA et non une norme, distingue ainsi gouvernance et management (F02 § 1 et § 3). Au Centre hospitalier de Bramonde, cette gouvernance n'existe pas : aucune instance commune depuis la fusion, 140 demandes reçues en 2027 par trois canaux sans être enregistrées, deux applications achetées hors de la DSI, aucun indicateur.

**Les instances** (0,5 pt ; F02 § 6) :

| Instance | Composition | Fréquence | Rôle |
|---|---|---|---|
| **Comité stratégique du numérique** | M. MARQUENOT (président) ; Dr LOUSTRÉAC, président de la CME ; Mme GARDEBOSC, directrice des soins ; Mme FONTAREUIL, directrice des finances ; vous-même (rapporteur) ; Mme VAURAGNE, responsable de la DSI ; un cadre de santé de chaque site | semestrielle ; compte rendu au directoire | relier le système d'information à « Parcours 2032 », valider les orientations et la matrice d'alignement, arbitrer les projets importants ou communs aux trois sites, suivre les indicateurs |
| **Comité d'arbitrage des demandes** | vous-même (président) ; Mme VAURAGNE ; un médecin référent du SI désigné par la CME ; un cadre de santé de Bramonde, de Lisseval et de Châtelvigne ; un représentant des finances | mensuelle, à distance pour éviter les déplacements | examiner toutes les demandes enregistrées, appliquer la grille, accepter, reporter ou refuser, et répondre à chaque demandeur |
| **Réseau des référents** | un référent médical et un référent soignant par grand secteur et par site ; les correspondants de la DSI à Lisseval et à Châtelvigne | réunion trimestrielle ; échanges continus | faire remonter et préciser les besoins, participer aux cahiers des charges et aux recettes, relayer les décisions |

**Les règles d'arbitrage** (0,5 pt) :
1. **Un guichet unique** : toute demande d'application ou d'évolution est saisie dans un formulaire et enregistrée ; le dépannage reste au support. Fin du « premier qui appelle est servi ».
2. **Une grille de critères connue de tous** : contribution à un objectif de « Parcours 2032 » ; bénéfice pour les patients et la sécurité des soins ; nombre de sites concernés ; risques (sécurité, données des patients) ; charge de la DSI et coût en ordre de grandeur ; critère de durabilité (ci-dessous).
3. **Des niveaux de décision** : petites évolutions décidées par la DSI ; demandes ordinaires par le comité d'arbitrage ; projets importants ou communs aux trois sites par le comité stratégique.
4. **Aucun achat d'application sans avis de la DSI** : la direction des finances et celle des achats ne paient aucun abonnement sans cet avis ; les deux applications achetées en 2027 sont examinées et régularisées ou remplacées.
5. **Une réponse motivée dans un délai annoncé** et des décisions publiées, pour que chaque site voie où en sont ses demandes.

**Deux indicateurs** (0,5 pt avec le critère de durabilité) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Délai moyen de réponse aux demandes | somme des durées entre l'enregistrement et la décision communiquée au demandeur / nombre de demandes décidées | outil d'enregistrement des demandes de la DSI | mensuelle | 30 jours au plus | processus |
| Taux de satisfaction des utilisateurs, par site | utilisateurs satisfaits ou très satisfaits du système d'information / répondants × 100, calculé pour chaque site | enquête auprès des agents des trois sites | semestrielle | 70 % au moins dans chacun des trois sites | client |

Le premier mesure la fin de l'arbitrage « au premier appel » ; le second, calculé site par site, rend visible le sentiment que « tout se décide à Bramonde ».

**Le critère de durabilité** : toute demande est évaluée, dans la grille d'arbitrage, sur son **impact environnemental**, en privilégiant la réutilisation d'une application déjà en place plutôt qu'un nouvel outil, des équipements dont on prévoit une longue durée d'usage et des déplacements évités entre les sites. Il est intégré aux autres critères, non suivi à part (limite du programme), et sert l'objectif 4 de « Parcours 2032 ».

*1.2 b) – Trois tensions et leurs leviers*

Trois tensions (0,5 pt chacune, avec son levier ; F01 § 4) :

| Tension | Ce que montrent les annexes | Levier |
|---|---|---|
| **1. La DSI et les médecins et soignants** | les médecins « ne sont jamais consultés » et découvrent les logiciels à la formation ou à la recette ; les soignants veulent « avoir leur mot à dire » ; faute de réponse, deux services ont acheté seuls une application ; la DSI se sent réduite à un « guichet de dépannage » | associer la communauté médicale et les soignants dès l'expression des besoins : médecin référent du SI désigné par la CME, référents soignants, utilisateurs clés des trois sites dans chaque projet ; la DSI passe d'une logique de fournisseur à une logique de partenaire |
| **2. Le site de Bramonde et ceux de Lisseval et de Châtelvigne** | « tout se décide à Bramonde » ; demandes de Lisseval sans réponse pendant des mois ; un correspondant seul à Châtelvigne, sans remplaçant ; outils et intranet issus de l'ancien hôpital de Bramonde | représenter chaque site dans les instances ; publier les demandes et les décisions par site ; organiser le remplacement des correspondants et leur rattachement effectif à la DSI ; suivre la satisfaction site par site |
| **3. La DSI et la direction** | la DSI n'est jamais invitée au directoire ; la direction des finances finance « ce qui arrive à échéance » ; la DSI passe 60 % de son temps à l'exploitation et mène vingt projets dont la moitié en retard : elle est vue comme « un poste de dépenses » | relier chaque dépense à un objectif de « Parcours 2032 » dans le comité stratégique, où siègent le directeur et la directrice des finances ; limiter le nombre de projets menés en même temps pour en terminer davantage ; rendre compte au directoire par les indicateurs |

Conclusion : ces tensions viennent moins des personnes que de l'absence de règles communes après la fusion ; la gouvernance proposée les traite en donnant une place à chacun et en rendant les arbitrages visibles.

**Réponses tolérées**
- Deux instances au lieu de trois, si la communauté médicale et les soignants des trois sites y siègent et si l'arbitrage des demandes est confié à l'une d'elles.
- Critère de durabilité social (accessibilité des outils aux patients âgés et aux personnes handicapées, inclusion numérique) à la place du critère environnemental, s'il est intégré à la grille.
- Indicateurs admis s'ils sont complets et reliés aux constats : part des demandes enregistrées passées par le guichet unique (axe gouvernance) ; part des projets en cours rattachés à un objectif de « Parcours 2032 » (axe gouvernance).
- Référence aux relations DSI « fournisseur » et DSI « partenaire », ou au modèle « évaluer, diriger, surveiller » de COBIT 2019, en principe.

**Erreurs fréquentes**
- *Gouvernance confondue avec l'organisation de la DSI* ou avec un choix de modèle centralisé ou fédéral (F01 § 4 ; F02 § 8) — la question porte sur les instances et les règles.
- *Instances sans les médecins ni les sites de Lisseval et de Châtelvigne* (`JUR-G05` analyser les déséquilibres organisationnels et recommander de façon réaliste ; `JUR-T08`).
- *Indicateurs génériques ou incomplets* (ET-18 ; `JUR-A02`) ; *critère de durabilité isolé de la grille* (limite du programme 1.2).
- *Analyse des attributions légales de la CME ou du directoire, droit de la fonction publique* (`JUR-T07`) — non demandés.
- *COBIT 2019 présenté comme une norme ou un logiciel* (ET-01 ; `JUR-S06`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance et management du SI | évaluer, orienter, surveiller ; comitologie | F02 § 2 et § 6 | notion de cours |
| COBIT 2019 (ISACA) | référentiel de gouvernance et de management, en principe | `cobit_2019` / F02 § 3 | en vigueur [V] |
| Relations entre la DSI, la direction et les métiers | DSI fournisseur ou partenaire, correspondants | F01 § 4 | notion de cours |

---

### 1.3 – La télésurveillance, l'outil d'IA de tri des alertes et la cartographie des trois sites (3 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des SI : `1.3.d` « Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … » ; `1.3.b` « Cartographie applicative et fonctionnelle des SI ». Limites : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. » « Ne pas réduire l'urbanisation à une vision strictement technique. »

**Annexes mobilisées** : annexes 1.4 (projet pilote, outil de tri, cartographie), 1.1 (activité, système d'information, « Parcours 2032 ») et 1.7 (apprentissage automatique et IA générative, AI Act, RGPD, cartographie applicative).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Apprentissage automatique distingué de l'IA générative ; fonctionnement de la télésurveillance (objets, transmission, plateforme, seuils fixés par le médecin, infirmières, cardiologue, compte rendu) et usages | 0,5 |
| a-2 | Fonctionnement et usage de l'outil de tri (apprentissage sur l'historique des alertes et des décisions, score, trois classes, priorisation face à la hausse des alertes) | 0,5 |
| a-3 | Trois limites du dispositif tirées de l'annexe (erreur de tri et contrôle humain, biais d'apprentissage, données des patients, organisation, couverture et usage par les patients, dépendance, ressaisie) | 0,5 |
| b-1 | Cartographie applicative définie ; plateforme et outil de tri situés, flux à créer (identité depuis l'admission, comptes rendus vers les dossiers patients) | 0,5 |
| b-2 | Trois défauts de la cartographie, chacun avec sa correction (1 pt pour trois défauts corrigés, 0,5 pour deux) | 1 |

**Réponse attendue**

*1.3 a) – La télésurveillance et l'outil de tri des alertes*

L'**apprentissage automatique** produit, à partir de données passées, un modèle qui prédit, classe ou attribue un score à un cas nouveau ; l'**IA générative**, l'une de ses familles, produit des contenus nouveaux (textes, images) en langage naturel (annexe 1.7 ; F13 § 1). L'outil de DOMIVEILLE relève de la première : il classe des alertes, il ne rédige rien.

**Le fonctionnement de la télésurveillance** : une balance et un tensiomètre connectés au domicile mesurent chaque matin le poids et la tension ; un boîtier transmet les mesures par le réseau mobile à la plateforme de DOMIVEILLE, utilisée par navigateur ; la plateforme compare chaque mesure aux **seuils fixés par le cardiologue** pour chaque patient et affiche une alerte en cas de dépassement ou d'absence de mesure (ce déclenchement repose sur des règles, pas sur de l'IA) ; deux infirmières de coordination appellent le patient, vérifient et préviennent le cardiologue ; un compte rendu mensuel est ressaisi dans le dossier patient. **Usages** : suivre à domicile, après une hospitalisation, des patients atteints d'une maladie chronique, repérer tôt une dégradation et intervenir avant un retour aux urgences ; c'est le second volet de l'objectif 1 (400 patients, 1 500 visés), et il évite des déplacements (objectif 4) (0,5 pt).

**L'outil de tri** : un modèle d'apprentissage **supervisé** a été entraîné sur les alertes de 2026 et de 2027 et sur la décision prise par les infirmières pour chacune ; il attribue à chaque nouvelle alerte un score et la classe « à traiter en priorité », « à vérifier » ou « probablement non pertinente ». Son usage est de **prioriser** : environ deux alertes sur trois sont non pertinentes (environ 800 sur 1 200 par mois) et le volume passerait à environ 4 500 alertes par mois avec 1 500 patients, pour deux infirmières qui ne travaillent qu'en semaine et en journée ; l'outil oriente leur temps vers les alertes graves. Il change le métier des infirmières, qui passent du traitement de chaque alerte à la supervision d'un tri (0,5 pt).

**Trois limites** (0,5 pt) :
1. **L'erreur de tri et la responsabilité** : une vraie alerte classée « probablement non pertinente » peut retarder une prise en charge (« qui en répond ? »). L'outil doit rester une aide : aucune alerte n'est écartée sans contrôle humain (les alertes classées non pertinentes restent visibles et sont vérifiées, au moins par sondage), les erreurs sont suivies et le personnel est formé ; l'AI Act, en principe, fonde ses obligations sur le niveau de risque du système et impose depuis le 2 février 2025 un niveau suffisant de maîtrise de l'IA aux organisations qui l'utilisent (annexe 1.7).
2. **Le biais d'apprentissage** : le modèle n'a appris que sur 400 patients cardiaques, presque tous suivis à Bramonde ; il n'est pas valable, sans nouvel apprentissage et sans mesure de ses erreurs, pour des patients diabétiques ou pour les patients âgés de Châtelvigne, alors que « Parcours 2032 » étend la télésurveillance à d'autres maladies chroniques.
3. **Les données des patients** : DOMIVEILLE veut réutiliser les données des patients de l'hôpital pour d'autres clients ; les données de santé bénéficient d'une protection renforcée par le RGPD et l'hôpital, qui détermine les finalités du traitement, en reste responsable ; DOMIVEILLE, qui agit sur ses instructions, ne peut pas réutiliser ces données pour un produit vendu à d'autres clients : l'hôpital refuse en l'état cette réutilisation et l'exclut par écrit, en principe (annexe 1.7 ; F13 § 3). Aucune analyse juridique n'est attendue.

*1.3 b) – La place de la télésurveillance dans la cartographie*

La **cartographie applicative** représente les applications, leurs domaines et les flux qui les relient ; elle fait apparaître doublons, ressaisies, applications isolées et flux manquants, et se complète d'une vue des processus et des fonctions (annexe 1.7 ; F03 § 2). La plateforme DOMIVEILLE se situe dans le domaine du **parcours du patient**, entre l'accueil (admission) et les soins (dossiers patients) ; l'outil de tri en est un **module**, interne à la plateforme. Aujourd'hui, elle n'a qu'un flux entrant, les mesures des objets connectés. Flux à créer (0,5 pt) :

| Flux | De → vers | Contenu |
|---|---|---|
| Inscription du patient | logiciel d'admission (PASSAVIA demain) → plateforme | identité du patient et inscription au suivi, sans saisie à la main |
| Comptes rendus et alertes traitées | plateforme → dossier patient du site (puis dossier unique) | compte rendu de suivi, alertes et décisions, sans ressaisie |
| Seuils et prescription du suivi | dossier patient → plateforme | seuils fixés par le cardiologue, mis à jour à chaque consultation |
| Mesures | objets connectés → plateforme → module de tri | flux existant ; les décisions des infirmières reviennent au module, pour en mesurer les erreurs |

**Trois défauts de la cartographie et leurs corrections** (1 pt) :
1. **Des doublons** : trois logiciels de rendez-vous et d'admission sans échange (un patient venu dans deux sites y est créé deux fois) et deux dossiers patients. Correction : une seule application de rendez-vous et d'admission (PASSAVIA) pour les trois sites, source des admissions pour les autres applications ; l'organisation des identités des patients n'est pas à développer ici.
2. **Des ruptures et des flux manquants** : résultats du laboratoire envoyés par messagerie au dossier de Lisseval et Châtelvigne puis classés à la main, programme du bloc ressaisi, gestion des lits sans lien avec les admissions et les urgences, télésurveillance isolée. Correction : des échanges automatisés passant par une zone d'échange commune plutôt que des liens au cas par cas, en commençant par ceux qui servent l'ambulatoire et les urgences (F03 § 3).
3. **Une cartographie incomplète et sans responsable** : tableurs et applications achetées par les services absents ou inconnus, flux de la pharmacie non décrits, équipements biomédicaux reliés au réseau hors champ, aucune vue des processus ni des fonctions, personne pour la tenir à jour. Correction : inventaire complet, vues des processus et des fonctions reliées à la matrice d'alignement, un responsable de la cartographie à la DSI et une mise à jour à chaque projet validé par la gouvernance.

**Réponses tolérées**
- Cartographie présentée sous forme de schéma (boîtes et flèches légendées), si les flux à créer y figurent.
- Autres limites tirées de l'annexe : alertes du week-end traitées le lundi (organisation), patients en zone mal couverte ou gênés par les objets connectés, dépendance à une jeune entreprise (pérennité, réversibilité), comptes rendus ressaisis.
- Défaut relatif aux applications de gestion, communes mais non reliées au reste, s'il est justifié.

**Erreurs fréquentes**
- *Outil de tri présenté comme une IA générative* (ET-09) ou *IA décrite comme un outil technique sans ses effets sur le travail des infirmières* (limite du programme 1.3 ; ET-19 opportunités sans risques).
- *Classement juridique du système au regard de l'AI Act, réglementation de la télésurveillance ou expertise médicale* (`JUR-T07`) — non demandés.
- *Cartographie réduite à une liste de serveurs* (ET-20 ; `JUR-G07`) ; *schéma sans légende ni commentaire* (`JUR-T10`).
- *Pilotage de la télésurveillance par des indicateurs* — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Apprentissage automatique et IA générative | typologie, apprentissage supervisé, effets métiers | F13 § 1 et § 2 ; ET-09 | notion de cours |
| Règlement (UE) 2024/1689 (AI Act), modifié par le règlement (UE) 2026/1744 | approche par les risques, maîtrise de l'IA depuis le 02/02/2025, en principe | `ai_act`, `omnibus_numerique_ia` / F13 § 5 | en vigueur ; application échelonnée [V] |
| Règlement (UE) 2016/679 (RGPD) | données de santé protégées ; responsable du traitement, en principe | `rgpd` / F13 § 3 | en vigueur depuis le 25/05/2018 [V] |
| Cartographie applicative, interopérabilité | doublons, ruptures, zone d'échange | F03 § 2 et § 3 ; ET-20 | notion de cours |

---

### 1.4 – Le projet PASSAVIA : cahier des charges, risques et plan qualité (2,5 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de SI : `1.5.c` « Élaboration d'un cahier des charges fonctionnel et technique » ; `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) » ; `1.5.f` « Mise en œuvre et contrôle du plan qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (fiche du projet, cahier des charges, registre des risques, plan qualité, constats de la recette), 1.1 (sites, activité, système d'information) et 1.7 (cahier des charges, risques, plan qualité et recette, ISO 9001, RGPD).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Besoins fonctionnels et exigences techniques distingués ; quatre exigences techniques manquantes, chacune justifiée par un fait du cas | 0,5 |
| b-1 | Risque de maintenance et risque d'évolutivité tirés du cas, chacun avec une mesure | 0,5 |
| b-2 | Risque de sécurité tiré du cas, avec une mesure ; registre limité aux délais relevé | 0,5 |
| c-1 | Plan qualité défini ; application appréciée au regard de chaque engagement (revues, anomalies, cahier de recette, évolutions, critères d'acceptation non atteints) | 0,5 |
| c-2 | Trois actions correctives réalistes et reliées aux constats | 0,5 |

**Réponse attendue**

*1.4 a) – Quatre exigences techniques manquantes*

Le cahier des charges exprime les **besoins fonctionnels** (ce que le logiciel doit faire) et les **exigences techniques** (les conditions dans lesquelles il doit le faire), chacune vérifiable par un critère de recette (annexe 1.7 ; F05 § 3). Celui de PASSAVIA consacre 42 pages aux premiers et une page aux secondes. Quatre exigences manquantes (0,5 pt pour quatre exigences justifiées) :

| Exigence | Pourquoi elle est nécessaire au Centre hospitalier de Bramonde |
|---|---|
| **Disponibilité et délais de rétablissement** | les urgences enregistrent des patients jour et nuit (48 000 passages par an) : l'admission ne peut pas s'interrompre ; il faut un engagement de disponibilité, des interventions de maintenance hors des heures de forte activité et des délais de rétablissement |
| **Temps de réponse et montée en charge** | l'objectif est « un accueil plus rapide » ; 210 000 consultations externes et trois sites connectés en même temps : temps de réponse maximal par opération et nombre d'utilisateurs simultanés à tenir |
| **Reprise des données** | les identités, les rendez-vous à venir et les historiques des trois logiciels actuels doivent être repris : contenu à reprendre, règles de transformation, contrôles et essais de reprise avant la bascule |
| **Interfaces** | PASSAVIA doit alimenter les deux dossiers patients, le bloc, la gestion des lits, la plateforme de télésurveillance et le portail des patients ; le cahier des charges n'en cite aucune |
| **Sécurité** | données de santé (RGPD, en principe) : comptes individuels, habilitations par profil et par site, traçabilité des accès, sauvegardes, conditions d'accès à distance de l'éditeur |
| **Accès des patients et évolutivité** | prise de rendez-vous en ligne pour les trois sites (demande D6 et objectif 1), absente de la version installée ; capacité à suivre « Parcours 2032 » (dossier patient unique à terme) |

*1.4 b) – Trois risques du projet et leurs mesures*

Un risque se cote en probabilité et en impact, puis se traite et se suit (F05 § 5). Le registre du projet ne contient que des risques de délai, traités par des « relances de l'éditeur » : il ignore la maintenance, l'évolutivité et la sécurité.

| Risque | Ce qui le révèle | Mesure de traitement |
|---|---|---|
| **Maintenance** : chaque nouvelle version de PASSAVIA peut dégrader les 35 développements spécifiques ; la maintenance corrective et évolutive dépend de l'éditeur et d'un seul agent de la DSI | 35 développements pour garder les habitudes des sites ; deux versions par an ; M. SORBÈZE seul à connaître le produit | réduire les développements spécifiques en harmonisant les pratiques d'accueil des trois sites ; tests de non-régression à chaque version ; un second agent de la DSI formé et une documentation du paramétrage |
| **Évolutivité** : le logiciel pourrait ne pas suivre « Parcours 2032 » | version sans prise de rendez-vous en ligne ; interfaces non prévues avec la télésurveillance et un futur dossier patient unique ; hausse attendue de l'ambulatoire et du suivi à domicile | obtenir de l'éditeur sa feuille de route ; inclure le module de rendez-vous en ligne et les interfaces dans le périmètre ; vérifier la montée en charge avant la mise en service |
| **Sécurité** : fuite ou usage non tracé des données de santé | recette sur une copie complète des données réelles des patients de Bramonde ; identifiant partagé par les testeurs ; connexion à distance de l'éditeur | recette sur des données rendues anonymes ou fictives ; comptes nominatifs ; accès à distance de l'éditeur ouvert à la demande et tracé |

(0,5 pt pour les risques de maintenance et d'évolutivité avec leurs mesures ; 0,5 pt pour le risque de sécurité avec sa mesure et la critique du registre.)

*1.4 c) – L'application du plan qualité et trois actions correctives*

Le **plan qualité** d'un projet fixe l'organisation, les revues, le plan de tests, les critères d'acceptation et la gestion des anomalies et des changements, pour maîtriser la qualité du livrable ; il s'inscrit dans la logique de management de la qualité d'ISO 9001 (6e édition, 2026), citée en principe (annexe 1.7 ; F05 § 6). Celui de PASSAVIA est bien conçu, mais il n'est pas appliqué (0,5 pt) :

| Engagement du plan qualité | Constat de la recette | Appréciation |
|---|---|---|
| Revue à chaque jalon, procès-verbal signé | jalon de décembre 2027 franchi sans revue ; comité de pilotage absent depuis septembre 2027 | non appliqué : personne n'a décidé de passer à la recette |
| Gestion des anomalies | 7 anomalies bloquantes sur 12 sans responsable depuis plus de trois semaines ; anomalies signalées par courriel sans être enregistrées | non appliquée : le suivi est incomplet |
| Cahier de recette par site | 300 cas de test pour Bramonde, 20 pour Lisseval, aucun pour Châtelvigne ; utilisateurs clés tous de Bramonde | partiellement appliqué : deux sites sur trois ne sont pas testés |
| Procédure des demandes d'évolution | 25 demandes hors procédure, 10 développées, qui modifient des écrans déjà testés | contournée : les tests déjà faits ne valent plus |
| Critères d'acceptation | 12 anomalies bloquantes (cible : aucune) ; 85 % de cas réussis (cible : 95 %) | non atteints : la recette ne peut pas être prononcée |

Conclusion : maintenir la mise en service de juin 2028 sans corriger ces écarts ferait entrer à l'accueil des patients un logiciel non conforme.

**Trois actions correctives** (0,5 pt) :
1. **Réunir sans délai le comité de pilotage**, présidé par M. MARQUENOT : revue du jalon franchi, rétablissement des revues, décision de mise en service subordonnée aux critères d'acceptation.
2. **Reprendre la gestion des anomalies** : toutes enregistrées dans l'outil de suivi, un responsable et une date pour chaque anomalie bloquante, un point hebdomadaire avec ORLÉVANCE Informatique.
3. **Compléter la recette et geler les évolutions** : cahiers de recette de Lisseval et de Châtelvigne écrits et joués avec leurs utilisateurs clés (agendas à plusieurs professionnels de Châtelvigne), nouveaux tests des écrans modifiés ; aucune évolution acceptée par l'éditeur sans décision du comité de pilotage.

**Réponses tolérées**
- Autres exigences techniques justifiées par le cas : exploitabilité (supervision, sauvegardes), réversibilité, accessibilité des écrans.
- Mise en service par site décalée (Bramonde d'abord, si ses critères sont atteints) au lieu d'un report global, si la décision revient au comité de pilotage.
- Risque de reprise des données ou de conduite du changement cité en plus des trois risques demandés.
- Référence au cycle de la recette (procès-verbal avec ou sans réserves) ou à la maintenance corrective, évolutive et adaptative.

**Erreurs fréquentes**
- *Exigences techniques confondues avec des besoins fonctionnels* (une fonction de plus) ou *non justifiées par le cas* (`JUR-T01` ; `JUR-T08`).
- *Risques génériques sans mesure* (`JUR-P02` risques et facteurs clés de succès dans le contexte) ; *risques limités au délai*, comme le registre du projet.
- *Nouveau plan qualité rédigé au lieu d'apprécier son application* (`JUR-T07`) ; *diagnostic sans lien avec les constats* (`JUR-P03` diagnostiquer les erreurs de gestion de projet par étapes).
- *Planning, chiffrage, procédure de choix d'un autre éditeur ou analyse du contrat* — non demandés.
- *ISO 9001 présentée comme une méthode de projet ou un logiciel* (ET-01).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cahier des charges fonctionnel et technique | besoins, exigences, critères de recette | F05 § 3 | notion de cours |
| Risques du projet | probabilité, impact, traitement ; maintenance, évolutivité, sécurité | F05 § 5 et § 6 | notion de cours |
| Plan qualité, recette, anomalies | revues, plan de tests, critères d'acceptation, changements | F05 § 6 | notion de cours |
| ISO 9001 — Systèmes de management de la qualité — Exigences, 6e édition (2026) | norme de management de la qualité, en principe | `iso_9001_2026` / F05 § 6 | en vigueur [S] |
| Règlement (UE) 2016/679 (RGPD) | données de santé protégées, en principe | `rgpd` | en vigueur depuis le 25/05/2018 [V] |

---

### 1.5 – Le partage des connaissances entre les soignants des trois sites (2,5 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du SI : `1.6.a` « Mettre en œuvre une stratégie de gestion des connaissances soutenue par les systèmes d'information, en assurant son pilotage, sa gouvernance et son appropriation organisationnelle » ; `1.6.c` « Méthodes de gouvernance des dispositifs (rôles, responsabilités, indicateurs) ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.6 (constats et témoignages), 1.1 (sites, effectif, soignants, système d'information) et 1.7 (gestion des connaissances).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Connaissances tacites et explicites distinguées et illustrées par le cas (protocoles, retours d'expérience, savoir-faire des soignants expérimentés) | 0,5 |
| a-2 | Stratégie : objectifs et connaissances visées en priorité, reliés aux constats de l'annexe 1.6 | 0,5 |
| a-3 | Dispositif soutenu par le SI (base commune des protocoles, partage des retours d'expérience, intranet et GED repensés pour les trois sites, transmission du savoir-faire) et conditions d'appropriation | 0,5 |
| b-1 | Quatre rôles et leurs responsabilités, avec une règle de mise à jour (la DSI, en soutien, peut remplacer l'un des quatre rôles ; quatre rôles avec leurs responsabilités suffisent) | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux objectifs | 0,5 |

**Réponse attendue**

*1.5 a) – Une stratégie de partage des connaissances*

Les **connaissances explicites** sont formalisées et transmissibles : les près de 700 protocoles de soins, les analyses d'événements indésirables. Les **connaissances tacites** sont incorporées dans les personnes : ce que l'infirmière de Bramonde a « appris des anciennes, au lit du patient » (annexe 1.7 ; F06 § 1). Au Centre hospitalier de Bramonde, les connaissances explicites existent mais sont dispersées, en double ou triple version, et non revues pour 40 % d'entre elles ; les enseignements des 900 événements indésirables de 2027 restent dans chaque service (la même cause de chute découverte six mois plus tard dans un autre site) ; le savoir-faire tacite ne se transmet que de personne à personne ; et environ 150 infirmiers recrutés par an et une trentaine d'intérimaires par semaine arrivent sans repères (0,5 pt).

**Objectifs et connaissances visées en priorité** (0,5 pt) :
- **un protocole par sujet pour tout l'hôpital**, validé une fois et tenu à jour, en commençant par les sujets les plus fréquents ou les plus sensibles (prévention des chutes, surveillance d'une perfusion, préparation avant une opération, accueil d'un patient âgé) ;
- **des retours d'expérience partagés entre services et sites** : chaque analyse d'événement indésirable produit un enseignement court, diffusé aux unités concernées ;
- **des repères immédiats pour les nouveaux venus et les intérimaires** : où trouver les consignes, quelles différences entre les sites ;
- **la transmission du savoir-faire des soignants expérimentés**.

**Le dispositif, soutenu par le système d'information** (0,5 pt avec l'appropriation ; F06 § 2.1) :

| Fonction | Pratiques et outils |
|---|---|
| Harmoniser et valider | groupes de travail par sujet, réunissant des infirmiers des trois sites et un médecin, qui fusionnent les versions en un protocole commun ; validation unique, comme le demande le président de la CME |
| Stocker et organiser | une **base commune des protocoles** dans la GED : une version en vigueur par sujet, classée par thème et non plus par service de l'ancien hôpital de Bramonde, avec son auteur, son valideur et sa date de révision ; retrait des classeurs et des anciennes versions |
| Diffuser et rechercher | l'**intranet**, réorganisé pour les trois sites, devient la porte d'entrée unique, avec un moteur de recherche, accessible depuis tous les postes des unités, jour et nuit ; lien direct depuis le poste de soins |
| Partager les retours d'expérience | une fiche courte (événement, cause, mesure prise) publiée dans un espace commun après chaque analyse ; une revue mensuelle entre les cadres de santé des trois sites, à distance |
| Transmettre le tacite | binômes entre soignants expérimentés et nouveaux venus, courtes démonstrations filmées au lit du patient ; un tiers rédige ce que l'expert montre |
| Accueillir | un parcours « premiers repères » pour chaque nouvel infirmier et chaque intérimaire : protocoles essentiels, différences entre les sites |

**Les conditions d'appropriation** : des contenus courts et utiles tout de suite (la nuit, le bon protocole en une recherche) ; du temps prévu pour les groupes de travail ; la reconnaissance des auteurs ; l'exemple des cadres de santé et des médecins ; de premiers résultats rapides sur un sujet visible, comme les chutes (F06 § 2.3).

*1.5 b) – La gouvernance du dispositif*

**Quatre rôles et leurs responsabilités** (0,5 pt ; F06 § 2.2) :

| Rôle | Titulaire | Responsabilités |
|---|---|---|
| **Sponsor** | Mme GARDEBOSC, directrice des soins, avec le Dr LOUSTRÉAC pour la communauté médicale | fixe les priorités, donne le temps et les moyens, arbitre entre les sites |
| **Responsable du dispositif** | un cadre de santé chargé de mission auprès de la directrice des soins, avec la cellule qualité | anime les groupes de travail et la revue des retours d'expérience, tient le calendrier des révisions, suit les indicateurs |
| **Référents de sujet** | un binôme infirmier et médecin par sujet, issus de sites différents | rédigent et mettent à jour le protocole commun ; le médecin le valide ; chaque protocole a un propriétaire nommé |
| **Cadres de santé des unités** | les cadres de santé des trois sites | font utiliser la base, publient les retours d'expérience de leur unité, signalent les protocoles à revoir |
| **DSI** (rôle de soutien) | Mme VAURAGNE | GED, intranet, accès depuis tous les postes, moteur de recherche |

Règle de mise à jour : chaque protocole est revu au moins tous les trois ans ou après un événement indésirable qui le met en cause ; une version périmée est retirée.

**Deux indicateurs** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des protocoles communs à jour | protocoles communs validés et revus depuis moins de trois ans / protocoles en usage × 100 | base commune des protocoles (dates de validation et de révision) | trimestrielle | 80 % à la fin de 2028, 100 % à la fin de 2029 | processus |
| Part des retours d'expérience partagés | analyses d'événements indésirables publiées dans l'espace commun / analyses d'événements indésirables réalisées × 100 | espace commun des retours d'expérience et recensement de la cellule qualité | trimestrielle | 90 % au moins | apprentissage |

Le premier mesure la fin des versions multiples et périmées ; le second, la circulation des enseignements entre services et sites.

**Réponses tolérées**
- Référence au modèle SECI (Nonaka et Takeuchi) en appui, si elle ne remplace pas la stratégie demandée.
- Communauté de pratique des soignants par spécialité, entre les trois sites, comme pratique principale.
- Assistant de recherche par IA générative sur la base des protocoles, en principe, avec validation des contenus et sans données des patients.
- Indicateurs admis s'ils sont complets et reliés aux objectifs : délai entre l'analyse d'un événement indésirable et la publication de son enseignement (axe processus) ; part des nouveaux infirmiers et intérimaires ayant suivi le parcours « premiers repères » (axe apprentissage).

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la numérisation des classeurs dans la GED* (ET-21 ; limite du programme).
- *Liste d'outils sans stratégie ni lien avec les constats de l'annexe 1.6* (`JUR-T01` ; `JUR-T08`).
- *Rôles sans responsabilités ni règle de mise à jour ; indicateurs incomplets* (ET-18 ; `JUR-A02`).
- *Développement sur la gestion des compétences, la formation des infirmiers ou la réglementation de la qualité des soins* (`JUR-T07`) — non demandés ; *produits du marché nommés*.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Connaissances tacites et explicites | distinction appliquée au cas | F06 § 1 | notion de cours |
| Dispositif de gestion des connaissances | fonctions, GED, intranet, retours d'expérience | F06 § 2.1 et § 3 ; ET-21 | notion de cours |
| Gouvernance du dispositif | rôles, règles de mise à jour, indicateurs | F06 § 2.2 | notion de cours |
| Appropriation | culture, temps, reconnaissance, intégration au travail | F06 § 2.3 | notion de cours |
