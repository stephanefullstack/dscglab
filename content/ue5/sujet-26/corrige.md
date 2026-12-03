# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 26

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner le système d'information sur « Parcours 2032 » et conduire ses premiers projets | 14 | 1.1 à 1.5 | `exercices/ex76_alignement_gouvernance_telesurveillance_admissions` |
| 2 – Organiser, analyser et gouverner les données des patients, et piloter la télésurveillance | 13 | 2.1 à 2.5 | `exercices/ex77_mouvements_identites_urgences_telesurveillance` |
| 3 – Auditer, sécuriser et rendre plus responsable le système d'information de l'hôpital | 13 | 3.1 à 3.4 | `exercices/ex78_medicament_biomedical_mode_degrade_ecoconception` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « PARCOURS 2032 » ET CONDUIRE SES PREMIERS PROJETS (14 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES PATIENTS, ET PILOTER LA TÉLÉSURVEILLANCE (13 points)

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

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DE L'HÔPITAL (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit du circuit informatisé du médicament | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ; `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 3 |
| 3.2 Les risques des équipements biomédicaux connectés et l'outil d'IA de détection | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3 |
| 3.3 La politique de sécurité et la gouvernance des systèmes critiques | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3,5 |
| 3.4 La stratégie du système d'information responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ; `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre plus responsable le système d'information de l'hôpital** |  | **13** |

Répartition indicative : connaissances (audit du SI, typologie des risques et apprentissage automatique, politique de sécurité et résilience organisationnelle, Green IT, IT for green et sobriété : items 3.1 a-1, 3.2 b-1, 3.3 a-1 et 3.4 a-1, chacun en partie appliqué au cas) environ 2 points ; analyse des annexes et recommandations environ 11 points, soit environ 85 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – L'audit du circuit informatisé du médicament (3 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » ; `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI ». Limites : aucune réglementation du médicament ni de la pharmacie, aucune expertise médicale ni appréciation des pratiques de soins ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun essai technique de sécurité ; aucune note de synthèse ni fiche de constat à rédiger.

**Annexes mobilisées** : annexe 3.1 (demande du directeur, circuit et constats de la pharmacienne cheffe, erreurs déclarées, mission), annexe 3.5 (RGPD) et annexe 1.1 (trois sites, 620 lits et places dont 170 à Lisseval et 120 à Châtelvigne, deux dossiers patients, logiciel de la pharmacie commun, directoire, organigramme).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations) ; étapes de la mission (cadrage et lettre de mission, prise de connaissance, analyse des risques, programme de travail, tests, restitution, suivi), livrables et échéancier tenus de février à fin avril 2028, pour le directoire de mai | 0,5 |
| a-2 | Cartographie du processus en quatre à six étapes, de la prescription à l'enregistrement de l'administration, avec les acteurs, les applications et les deux interfaces, et le risque principal de chaque étape | 0,5 |
| a-3 | Évaluation des risques qui oriente les travaux, appuyée sur les chiffres de l'annexe (Lisseval et Châtelvigne, administration, prescriptions sur papier, interface sans alerte, comptes communs et droits non revus) | 0,5 |
| a-4 | Trois contrôles à tester, chacun rattaché à une étape, avec sa nature (préventif ou détectif, automatisé ou manuel) et la façon de le tester (sondage, rapprochement refait, observation) | 0,5 |
| b-1 | Trois facteurs de succès propres à la mission (mandat et accès, compétences complémentaires, adhésion des soignants et des pharmaciens) | 0,5 |
| b-2 | Trois points de vigilance propres à la mission (indépendance du cabinet, données de santé, périmètre et délai, nuit et trois sites) | 0,5 |

**Réponse attendue**

*3.1 a) – La démarche de la mission*

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (règles internes, bonnes pratiques, référentiel), la gouvernance, la performance, la sécurité et la conformité d'une partie du SI, et qui formule des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne**, demandé par le directeur et conduit par une auditrice qui lui est rattachée : il porte sur le système d'information qui soutient le circuit du médicament (applications, interfaces, accès, traçabilité), et non sur les pratiques médicales ni sur la réglementation du médicament.

**Étapes, livrables et échéancier** (a-1), en trois mois :

| Étape | Période | Contenu appliqué | Livrable |
|---|---|---|---|
| Cadrage | début février 2028 | objectifs (fiabilité du circuit informatisé, respect des règles internes, sécurité des accès, responsabilités), périmètre (trois sites, 38 unités de soins, deux dossiers patients, logiciel de la pharmacie, deux interfaces, droits d'accès, prescriptions sur papier), critères à faire valider faute de règles écrites, équipe, calendrier | lettre de mission signée par le directeur |
| Prise de connaissance | février | entretiens (pharmacie, cadres de santé, médecins, DSI), déclarations d'erreurs de 2027, visite d'unités dans les trois sites | cartographie du processus et des risques |
| Programme de travail | fin février | contrôles à tester, unités et périodes à sonder, de jour, de nuit et le week-end | programme de travail |
| Tests | mars à mi-avril | sondages, rapprochements, observations dans les unités | feuilles de constats |
| Restitution | fin avril | constats validés avec les audités, recommandations hiérarchisées | rapport et présentation au directoire de mai 2028 |
| Suivi | à partir de mai | responsables et échéances, audit de suivi fin 2028 | plan d'action |

**Cartographie du processus** (a-2) :

| Étape | Acteurs | Applications | Risque principal (annexe 3.1) |
|---|---|---|---|
| 1. Prescription | médecin, médecin remplaçant, interne ; infirmier qui recopie | dossier patient de Bramonde ; dossier patient de Lisseval et de Châtelvigne ; papier (environ 40 % à Lisseval et à Châtelvigne) | prescription sur papier mal lue ou mal recopiée (40 des 60 erreurs de prescription) ; prescription par un interne dont le droit n'a pas de fin, ou sous le compte d'un agent parti |
| 2. Transmission et relecture | pharmacien | deux interfaces vers le logiciel de la pharmacie | prescription non transmise (interface arrêtée deux jours en octobre 2027 sans alerte) ; prescriptions sur papier jamais relues |
| 3. Préparation et livraison | pharmacie centrale, navette | logiciel de la pharmacie | livraison incomplète ou erronée (20 erreurs) |
| 4. Administration au patient | infirmier | dossier patient sur l'ordinateur du chariot | médicament oublié, donné deux fois ou à une mauvaise heure (100 erreurs) |
| 5. Enregistrement de l'administration | infirmier | dossier patient, compte nominatif ou compte commun | enregistrement en fin de poste (une administration sur trois) : le dossier est faux pendant le poste, l'équipe suivante peut redonner un médicament ; compte commun dans 9 unités : on ne sait pas qui a administré |
| Transversal : gestion des accès | DSI, services | deux dossiers patients | environ 120 comptes d'agents partis encore actifs, aucune revue des droits depuis la fusion |

**Évaluation des risques qui oriente les travaux** (a-3) : l'auditrice classe les risques par probabilité et par gravité, en s'appuyant sur les faits de l'annexe, pour concentrer ses quinze jours d'appui extérieur sur ce qui compte :
- *Lisseval et Châtelvigne d'abord* : ces deux sites réunissent 290 des 620 lits et places, moins de la moitié, mais déclarent 110 des 180 erreurs, plus de la moitié ; c'est là que se cumulent les prescriptions sur papier non relues, l'interface qui s'est arrêtée, les comptes communs et les comptes d'agents partis.
- *L'administration et sa traçabilité* : 100 erreurs sur 180, plus de la moitié ; un enregistrement sur trois en fin de poste ; c'est l'étape la plus risquée et la moins tracée.
- *Les interfaces* : un arrêt de deux jours non détecté montre l'absence de contrôle des échanges entre applications.
- *Les accès* : comptes communs, comptes non fermés et droits sans fin rendent toute action non imputable.
La préparation à la pharmacie (20 erreurs, application commune, relecture des prescriptions informatisées) est un risque plus faible, revu plus légèrement.

**Trois contrôles internes à tester** (a-4) :

| Contrôle attendu | Étape | Nature | Comment le tester |
|---|---|---|---|
| Rapprochement quotidien, pour chaque interface, du nombre de prescriptions émises par le dossier patient et reçues par le logiciel de la pharmacie, avec une alerte à la DSI et à la pharmacie en cas d'écart ou d'arrêt | 2 | détectif, automatisé | demander la preuve du contrôle ; refaire le rapprochement sur un échantillon de jours, dont ceux d'octobre 2027, pour les deux interfaces |
| Revue des droits d'accès des deux dossiers patients chaque semestre par les chefs de service et les cadres de santé, et fermeture des comptes à chaque départ ; droits de prescrire des internes limités à leur stage | 1 et transversal | détectif (revue) et préventif (fermeture) ; manuels | rapprocher la liste des comptes actifs de la liste des agents présents tenue par la direction des ressources humaines ; sondage sur les départs de 2027 et sur les droits des internes |
| Enregistrement de chaque administration au moment du soin, sous un compte nominatif, sur le chariot | 4 et 5 | préventif, automatisé (identification de l'infirmier, heure enregistrée par le système) | observation dans des unités des trois sites, de jour et de nuit ; analyse, sur un échantillon de patients, de l'écart entre l'heure prévue et l'heure d'enregistrement ; recherche des comptes communs dans les journaux du dossier patient |

Aujourd'hui, ces contrôles n'existent pas ou ne sont pas formalisés : la mission en constate d'abord l'absence ou la faiblesse (conception), puis mesure l'étendue des écarts par les sondages (fonctionnement). Elle ne corrige pas elle-même les droits ni les interfaces.

*3.1 b) – Facteurs de succès et points de vigilance*

**Trois facteurs de succès** (b-1) :
1. **Un mandat fort et des accès garantis** : lettre de mission signée par le directeur et présentée au directoire, soutenue par le président de la CME et la directrice des soins, qui ouvre à l'équipe les trois sites, les unités de nuit, les applications et les journaux.
2. **Des compétences complémentaires** : l'auditrice apporte la méthode et la connaissance de l'établissement, le consultant l'audit des SI ; il faut y ajouter la connaissance du circuit (un pharmacien ou un cadre de santé d'un site non audité, comme personne-ressource), sans juger les pratiques médicales.
3. **L'adhésion des audités** : présenter la mission comme une démarche d'amélioration et non comme la recherche de coupables (crainte du Dr MORVEZAC), valider chaque constat avec les équipes, confier chaque recommandation à un responsable.

**Trois points de vigilance** (b-2) :
1. **L'indépendance du consultant** : CORVALDE Conseil a accompagné en 2025 le paramétrage de l'interface entre le dossier patient de Lisseval et de Châtelvigne et le logiciel de la pharmacie ; le consultant ne peut pas auditer ce travail. Il faut le déclarer dans la lettre de mission et confier l'examen de cette interface à l'auditrice, avec un autre appui si besoin.
2. **Les données de santé** : l'extraction complète et nominative des prescriptions et des administrations de 2027, analysée dans les locaux du cabinet, va au-delà du nécessaire. En principe (RGPD, annexe 3.5 ; secret médical en principe), l'analyse se fait dans l'établissement, sur les seuls champs utiles (unité, dates et heures, étape, compte utilisé), sans le nom des patients, avec des accès tracés ; le délégué à la protection des données est consulté.
3. **Un périmètre réaliste et représentatif** : une auditrice seule, quinze jours de consultant et trois mois pour trois sites ; il faut hiérarchiser (Lisseval et Châtelvigne, administration, interfaces, accès), aller voir les équipes de nuit et du week-end, qui portent une grande part des prescriptions sur papier, et ne pas dériver vers l'évaluation des pratiques de soins ou de la réglementation du médicament.

**Réponses tolérées**
- Démarche en cinq à sept étapes autrement nommées, si le périmètre, les livrables et l'échéancier y figurent et si l'échéance du directoire de mai est tenue.
- Cartographie en quatre étapes (administration et enregistrement réunis), ou sous forme de schéma ou de diagramme de flux.
- Autres contrôles justes : double vérification de la recopie d'une prescription sur papier et transmission à la pharmacie ; contrôle par la pharmacie des livraisons à Lisseval et à Châtelvigne ; alerte du dossier patient quand une administration prévue n'est pas enregistrée dans un délai donné.
- Autres facteurs ou points de vigilance justes : sponsor désigné au directoire ; suites données aux recommandations ; charge des unités pendant la mission ; risque de découvrir des faits graves à remonter aussitôt au directeur.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, livrables ou échéancier oubliés (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers des normes d'exercice professionnel (`ET-34`).
- *Essais techniques de sécurité* proposés comme diligences — non attendus (`JUR-T12`).
- *Évaluation des pratiques médicales ou exposé de la réglementation du médicament* — non attendus.
- *Contrôles cités sans dire comment les tester*, ou contrôles sans lien avec les constats de l'annexe (`JUR-T08`).
- *Facteurs de succès génériques* (« bonne communication ») sans lien avec le cabinet, les données de santé et les équipes de nuit (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Démarche d'audit du SI | définition, étapes, livrables, échéancier | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles préventifs et détectifs, contrôles d'interface, habilitations et revue des droits, traçabilité | F10 § 2, § 3.1 et § 3.2 | notion de cours |
| Facteurs de succès de l'audit | indépendance, compétences, accès aux données, adhésion, suites | F10 § 0 | notion de cours |
| RGPD | données de santé, minimisation | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.2 – Les risques des équipements biomédicaux connectés et l'outil d'IA de détection (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » ; `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : aucune réglementation des dispositifs médicaux, aucun paramétrage d'équipement, aucune analyse de sécurité technique détaillée ; AI Act en principe, sans classement du système ; aucune analyse d'impact chiffrée d'une panne.

**Annexes mobilisées** : annexe 3.2 (parc, incidents et alertes de 2027, projet d'outil d'IA, échelle d'évaluation), annexe 3.5 (RGPD, AI Act) et annexe 1.1 (environ 4 800 équipements biomédicaux, dont 900 reliés au réseau sans inventaire complet ; DSI de 24 agents).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux risques formulés comme des événements redoutés, rattachés chacun à sa catégorie de la typologie, appuyés sur des faits de l'annexe | 0,5 |
| a-2 | Deux autres risques, de deux autres catégories, les quatre catégories étant couvertes | 0,5 |
| a-3 | Évaluation avec l'échelle fournie (probabilité et gravité justifiées par un fait, criticité, hiérarchie des risques) | 0,5 |
| a-4 | Un traitement par risque (réduire, transférer, éviter, accepter), concret et proportionné, sans paramétrage | 0,5 |
| b-1 | Apport et limites de l'outil : apprentissage automatique et détection d'écarts, surveillance d'équipements qu'on ne peut pas mettre à jour, aide à l'inventaire ; faux positifs (1 200 alertes, une trentaine utiles), alertes non traitées la nuit, comportement « habituel » déjà risqué, outil qui ne remplace pas les mesures de base | 0,5 |
| b-2 | Dimension éthique (pas de blocage automatique d'un équipement de soins, décision humaine ; surveillance de l'activité des agents écartée ou strictement encadrée ; données de santé ; AI Act en principe) et conditions pour retenir l'outil | 0,5 |

**Réponse attendue**

*3.2 a) – Quatre risques, leur évaluation et leur traitement*

Un **risque du SI** est un événement redouté, dont la survenue est incertaine, qui affecterait les objectifs de l'établissement ; on le décrit par sa cause, l'événement et ses conséquences, puis on l'évalue par sa probabilité et sa gravité. La typologie du programme distingue les **cybermenaces** (actes malveillants), les **défaillances opérationnelles** (pannes, erreurs, fournisseurs), les **risques réglementaires** (manquement à une obligation, comme la protection des données) et les **risques métiers** (atteinte à l'activité elle-même, ici les soins) (F12 § 0 et § 5).

**Quatre risques** (a-1, a-2), **évalués avec l'échelle de l'annexe 3.2 D** (a-3) :

| Événement redouté | Catégorie | Faits de l'annexe | Probabilité | Gravité | Criticité |
|---|---|---|---|---|---|
| **Un logiciel malveillant, entré par l'accès à distance permanent d'un fabricant ou par un équipement sans mises à jour, bloque les moniteurs de plusieurs unités** | cybermenace | 150 équipements sans mises à jour, dont 120 moniteurs ; accès des fabricants ouverts en permanence et non tracés ; même réseau que les postes ; alerte de septembre 2027 | 3 : toutes les causes sont présentes dans l'établissement | 3 : surveillance des patients interrompue dans plusieurs unités | **9, prioritaire** |
| **Une intervention à distance non annoncée d'un fabricant ou une coupure du réseau rend inutilisable un équipement critique** | défaillance opérationnelle | scanner arrêté 36 heures en mars 2027, 25 patients des urgences transportés ; 60 pompes effacées en juin 2027 | 3 : survenu dans l'établissement en 2027 | 2 : examens ou soins retardés dans un service | **6, prioritaire** |
| **Une pompe reprogrammée à la main pendant une panne délivre une mauvaise dose à un patient** | risque métier (les soins) | reprogrammation de 60 pompes pendant deux jours, sans procédure écrite ; bibliothèque des médicaments chargée par le réseau | 2 : aucune erreur déclarée, une partie des causes seulement est présente (les infirmiers ont vérifié à deux) | 3 : erreur de traitement possible dans plusieurs unités | **6, prioritaire** |
| **Les mesures de patients conservées dans des moniteurs repris par un fabricant, ou consultées par un accès à distance non tracé, sont divulguées** | risque réglementaire (protection des données de santé) | 40 moniteurs repris en 2027 sans effacement ; accès des fabricants sans trace | 2 : aucune divulgation constatée, une partie des causes est présente ; la reprise de 2027 reste à éclaircir (une probabilité 3 est défendable) | 2 : données de quelques patients par appareil | **4, à traiter** |

Hiérarchie : la cybermenace sur les moniteurs passe en premier ; la défaillance après une intervention à distance et l'erreur de dose en fonctionnement manuel suivent ; le risque sur les données est à traiter dans l'année.

**Traitements** (a-4) :
- *Cybermenace* — **réduire** : un inventaire commun à l'ingénierie biomédicale et à la DSI des équipements reliés au réseau (type, version de logiciel, service, criticité) ; des accès des fabricants fermés par défaut, ouverts à la demande pour une intervention, nominatifs et tracés ; les équipements biomédicaux séparés des postes de travail sur le réseau (principe, sans paramétrage) ; un plan de remplacement des 150 équipements sans mises à jour, en commençant par les moniteurs ; la garantie de mises à jour pendant la durée d'usage comme critère de choix des futurs équipements. Le risque résiduel est surveillé (question b).
- *Défaillance opérationnelle* — **réduire** et **transférer en partie** : toute intervention à distance planifiée, annoncée et validée par l'ingénierie biomédicale et la DSI, hors des heures de forte activité, avec un retour en arrière prévu ; des engagements de délai et de prévenance demandés aux fabricants dans les contrats de maintenance, sans analyse juridique ; une solution d'examen de secours organisée à l'avance pour le scanner.
- *Risque métier* — **réduire** : une copie de la bibliothèque des médicaments rechargeable rapidement ; une procédure écrite de fonctionnement manuel des pompes, avec double vérification, intégrée aux procédures dégradées (question 3.3) et connue des équipes ; le risque résiduel, faible une fois la procédure en place, est **accepté** par la direction.
- *Risque réglementaire* — **traiter l'événement de 2027, puis réduire** : analyser aussitôt avec le délégué à la protection des données la reprise des 40 moniteurs (le fabricant a-t-il effacé les données ? peut-il l'attester ?), consigner l'événement dans le registre des violations et apprécier s'il faut le notifier à l'autorité de contrôle, en principe ; ensuite, effacement attesté des données de tout équipement qui sort de l'établissement (reprise, réparation, mise au rebut) ; accès à distance tracés ; délégué à la protection des données associé ; toute divulgation constatée est consignée dans le registre des violations et notifiée à l'autorité de contrôle si elle présente un risque pour les personnes (annexe 3.5).

*3.2 b) – L'outil d'IA de détection*

L'outil relève de l'**apprentissage automatique**, et non de l'IA générative : il construit à partir des échanges observés un modèle du comportement habituel de chaque équipement, puis attribue aux nouveaux échanges un degré d'anomalie (F13 § 1 et § 2).

**Apport** (b-1) :
- Il surveille des équipements qu'on ne peut ni mettre à jour ni équiper d'un logiciel de sécurité (150 équipements) : c'est une des rares protections possibles pour eux.
- Il détecte ce que personne ne voyait : deux connexions d'un fabricant un dimanche à 3 h, un moniteur qui envoie des données vers une adresse à l'étranger (à analyser aussitôt comme une possible violation de données).
- Il dresse la liste des équipements vus sur le réseau : une aide à l'inventaire qui manque aujourd'hui.

**Limites** (b-1) :
- *Trop d'alertes* : 1 200 en quatre semaines, soit environ 300 par semaine, pour une trentaine d'utiles ; une RSSI seule ne peut pas les traiter, et une alerte utile se perd dans le bruit.
- *Personne pour répondre* : aucune alerte n'est traitée la nuit ni le week-end ; une détection sans réponse ne protège pas.
- *Un « habituel » déjà risqué* : l'outil apprend un mois de comportement d'un parc où les accès des fabricants sont ouverts en permanence ; il peut tenir pour normal ce qui ne l'est pas.
- *Un complément, pas un remède* : il ne remplace ni l'inventaire, ni la fermeture des accès, ni le remplacement des équipements ; ses résultats sont difficiles à expliquer, et l'hôpital dépend de son prestataire.

**Dimension éthique** (b-2) :
- *Le blocage automatique* : bloquer automatiquement une pompe ou un moniteur en cours de soin peut mettre un patient en danger, plus que l'attaque elle-même ; toute mesure sur un équipement de soins doit rester une décision humaine, prise avec le service et l'ingénierie biomédicale.
- *La surveillance des agents* : analyser l'activité de chaque agent (heures de connexion, dossiers patients consultés) dépasse le but poursuivi, la sécurité des équipements, et installerait une surveillance générale des soignants ; cette option est à écarter, ou à limiter à des règles connues de tous, définies avec le délégué à la protection des données et appliquées sous contrôle humain.
- *Les données de santé* : l'outil observe des échanges qui contiennent des données de patients ; il ne doit traiter que ce qui est nécessaire à la détection, conserver ses traces une durée limitée et être protégé (RGPD en principe, annexe 3.5).
- *L'AI Act*, en principe : son approche par les risques fait dépendre les obligations du niveau de risque du système ; l'établissement qui utilise l'outil doit assurer un niveau suffisant de maîtrise de l'IA de son personnel, ici la RSSI et ceux qui traiteront les alertes. Aucun classement juridique de l'outil n'est attendu.

**Conditions pour le retenir** (b-2) : le retenir comme un complément, après les mesures de base (inventaire, accès des fabricants fermés par défaut) ; refaire l'apprentissage une fois ces accès maîtrisés ; organiser le traitement des alertes en permanence (astreinte de la DSI ou prestataire de surveillance) avant de l'étendre ; réduire les fausses alertes et mesurer le résultat lors d'un second essai, sur les trois sites ; exclure le blocage automatique des équipements de soins et l'analyse de l'activité des agents ; associer le délégué à la protection des données ; former les personnes qui l'utilisent.

**Réponses tolérées**
- Autres rattachements cohérents : perte de la bibliothèque des pompes en défaillance opérationnelle et dépendance aux fabricants (équipements arrêtés, support abandonné) en risque métier ; atteinte à la confiance des patients en risque métier.
- Autres évaluations justifiées par l'échelle : probabilité 3 pour l'erreur de dose (la panne de juin 2027 a réuni toutes les causes), criticité 9 ; gravité 3 pour l'arrêt du scanner (patients des urgences transportés), criticité 9 ; gravité 3 pour les données (40 moniteurs, nombreux patients), criticité 6 ; probabilité 3 pour les données (40 moniteurs repris en 2027 sans effacement : les données sont déjà sorties de l'établissement), criticité 6, ou 9 avec une gravité 3 ; probabilité 2 pour la cybermenace si le candidat retient que l'attaque n'est survenue qu'ailleurs, criticité 6.
- Refus argumenté de l'outil à ce stade (moyens insuffisants pour traiter les alertes), si l'apport est reconnu et les conditions d'une adoption ultérieure indiquées.
- Mention d'un centre de supervision de la sécurité ou d'une surveillance des événements de sécurité, cités en principe.

**Erreurs fréquentes**
- *Risque formulé comme un manque* (« pas d'inventaire ») et non comme un événement redouté ; *évaluation qui ne suit pas l'échelle fournie* (`JUR-T08`).
- *Typologie non appliquée* : quatre cybermenaces, ou catégories citées sans faits de l'annexe (`JUR-T01`).
- *Traitements techniques détaillés* (paramétrage d'équipements de réseau, outils nommés) — non attendus (`JUR-T12`).
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`) ; *opportunités sans risques* ou *éthique ignorée* (`ET-19`).
- *Réglementation des dispositifs médicaux exposée*, ou *classement de l'outil au regard de l'AI Act* — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie et traitement des risques | événement redouté, probabilité et gravité, réduire, transférer, éviter, accepter | F12 § 0 et § 5 | notion de cours |
| IA de détection | apprentissage automatique, détection d'anomalies, faux positifs, biais, explicabilité, gouvernance | F13 § 1 à § 4 | notion de cours |
| AI Act | approche par les risques, maîtrise de l'IA du personnel | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | en vigueur ; application générale depuis le 02/08/2026 |
| RGPD | données de santé, minimisation, violation de données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.3 – La politique de sécurité et la gouvernance des systèmes critiques (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : aucun plan de continuité détaillé ni durée maximale d'interruption chiffrée ; aucune architecture de confiance, aucune gestion détaillée des identités ; aucun paramétrage d'équipement, aucune démarche de reconnaissance formelle d'une norme ; aucun droit de la fonction publique ni du travail ; aucune réglementation de la gestion des crises sanitaires.

**Annexes mobilisées** : annexe 3.3 (exercice des 23 et 24 novembre 2027, note de la RSSI), annexe 3.5 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (trois sites, directoire, CME, équipe de direction, DSI de 24 agents avec un correspondant à Lisseval et un à Châtelvigne, organigramme).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction : objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle) et résilience organisationnelle définie, appliquées à l'hôpital (disponibilité et intégrité des données de soins au premier plan) | 0,5 |
| a-2 | Axe des procédures dégradées : communes aux trois sites, par système critique, disponibles et connues des équipes de nuit, avec les règles de décision et de retour à la normale ; justifié par l'exercice | 0,5 |
| a-3 | Axe des exercices : programme régulier par site et par système, de nuit et le week-end, retour d'expérience et mise à jour, sensibilisation des équipes ; justifié par l'exercice | 0,5 |
| a-4 | Axe de la gouvernance des systèmes critiques (liste, responsable de chaque système, astreintes, engagements des prestataires) et quatrième axe (socle unique approuvé par le directoire ou accès et prestataires), chacun justifié | 0,5 |
| b-1 | Tableau : trois acteurs avec des rôles et des responsabilités précis et appliqués | 0,5 |
| b-2 | Tableau : trois autres acteurs, dont les acteurs métiers (soins, pharmacie, biomédical) ou les prestataires | 0,5 |
| b-3 | Rattachement de la RSSI hors de la DSI, avec un accès direct au directoire, justifié (indépendance, transversalité des systèmes critiques) ; moyens | 0,5 |

**Réponse attendue**

*3.3 a) – Quatre axes de la politique de sécurité du système d'information*

La **politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité (confidentialité, intégrité, disponibilité et traçabilité), son périmètre, ses principes, l'organisation et les rôles, les règles et le dispositif de contrôle ; elle se décline en charte d'usage et en procédures (F12 § 1). La **résilience organisationnelle** est la capacité de l'établissement, et pas seulement de son informatique, à continuer ses activités essentielles pendant une crise, en mode dégradé, puis à revenir à la normale : elle repose sur des procédures, des personnes formées, des décisions claires et des exercices (F12 § 4 ; ISO 22301:2019 en principe, annexe 3.5). Pour un hôpital, la **disponibilité** et l'**intégrité** des informations de soins passent au premier plan, car elles conditionnent la sécurité des patients, avec la **confidentialité** des données de santé et la **traçabilité** des actes.

**Quatre axes** (a-2 à a-4) :

1. **Un socle commun, approuvé par le directoire, fondé sur les risques** : une seule politique pour les trois sites, qui remplace la charte de Bramonde de 2018 et l'absence de règles à Lisseval et à Châtelvigne ; elle couvre les applications, les équipements biomédicaux reliés au réseau et les prestataires ; ses règles de base (accès nominatifs, accès des prestataires ouverts à la demande et tracés, équipements suivis) découlent des risques évalués ; elle est revue chaque année à partir des incidents et des exercices. *Constat* : « aucune politique de sécurité du système d'information n'a été écrite depuis la fusion ».
2. **Des procédures dégradées pour chaque système critique** : des procédures communes aux trois sites, écrites avec les soignants, les médecins, la pharmacie et l'ingénierie biomédicale (prescription, administration, demandes d'examens, délivrance des médicaments, surveillance des patients sans moniteurs reliés) ; des formulaires présents dans chaque unité, vérifiés chaque année ; une règle de décision (qui déclenche le mode dégradé, qui y met fin) et une procédure de retour à la normale (ressaisie, contrôle de ce qui a été ressaisi). *Constats* : 12 soignants de nuit sur 40 savaient où se trouvait le classeur de Bramonde ; procédure de Lisseval de 2016 qui renvoie à un logiciel disparu ; aucun formulaire à Châtelvigne ; personne ne savait qui décide ; feuilles perdues et huit heures de soins ressaisies.
3. **Des exercices réguliers et une sensibilisation des équipes** : un programme d'exercices, au moins un par site et par an, alterné entre les systèmes critiques (dossiers patients, pharmacie, réseau, équipements biomédicaux), souvent la nuit ou le week-end, avec des observateurs et un retour d'expérience qui met à jour les procédures ; une formation aux procédures dégradées à l'arrivée des soignants, des intérimaires et des cadres de garde. *Constats* : un seul exercice depuis la fusion ; équipes de nuit qui ignorent les procédures.
4. **Une gouvernance des systèmes critiques** : une liste des systèmes critiques approuvée par le directoire (à partir de celle de la RSSI) ; pour chacun, un responsable métier et un responsable technique désignés ; une astreinte de la DSI fiable, joignable par un numéro tenu à jour dans les trois sites et capable d'intervenir sur les deux dossiers patients (plus un seul agent qui sait le faire) ; une joignabilité de l'ingénierie biomédicale ; des engagements d'intervention la nuit demandés aux éditeurs et aux fabricants des systèmes critiques ; un comité de sécurité des systèmes critiques qui suit les risques, les incidents et les exercices. *Constats* : aucune liste ; astreinte jointe après une heure quarante, numéro périmé à Lisseval et à Châtelvigne ; ingénieur biomédical sans astreinte ; éditeurs sans intervention la nuit ; responsabilités dispersées entre directions.

*3.3 b) – Rôles et responsabilités dans la gouvernance des systèmes critiques*

| Acteur | Rôle | Responsabilités appliquées aux systèmes critiques |
|---|---|---|
| **Directeur et directoire** (b-1) | approuvent et arbitrent | approuvent la politique de sécurité et la liste des systèmes critiques ; fixent le niveau de risque accepté et donnent les moyens ; reçoivent chaque année le bilan des risques, des incidents et des exercices ; le directeur, ou l'administrateur de garde la nuit, dirige la cellule de crise |
| **Directeur (directrice) adjoint(e) chargé(e) du numérique et des parcours des patients** (vous) (b-1) | porte la politique | pilote sa mise en œuvre, préside le comité de sécurité des systèmes critiques, rend compte au directoire, coordonne les directions concernées |
| **RSSI** (b-1) | définit et contrôle | rédige et fait vivre la politique, tient la liste des systèmes critiques et la cartographie de leurs risques, organise les exercices et leurs retours d'expérience, suit les incidents, conseille les responsables ; elle n'exploite pas les systèmes |
| **Responsable de la DSI et ses équipes** (b-2) | mettent en œuvre et exploitent | astreinte fiable sur les trois sites et sur les deux dossiers patients, sauvegardes et reprise, accès des prestataires ouverts à la demande et tracés, relation technique avec les éditeurs ; deux agents au moins formés à chaque système critique |
| **Responsables métiers : président de la CME et chefs de service, directrice des soins et cadres de santé** (b-2) | propriétaires des usages | valident les procédures dégradées de soins, décident avec l'administrateur de garde du passage en mode dégradé dans les unités, forment les équipes de jour et de nuit, revoient les droits d'accès de leur service |
| **Pharmacienne cheffe** (b-2) | propriétaire du circuit du médicament et du logiciel de la pharmacie | procédure dégradée du circuit du médicament (dont l'accès aux traitements en cours de Lisseval et de Châtelvigne), participation aux exercices, garde formée |
| **Direction des travaux et de l'ingénierie biomédicale, ingénieur biomédical** (b-2) | propriétaire des équipements biomédicaux | inventaire commun avec la DSI, comportement des équipements en mode dégradé, accès des fabricants, joignabilité en dehors des heures ouvrables |
| **Délégué à la protection des données** | conseille et contrôle sur les données personnelles | associé aux exercices et aux incidents ; tenue du registre des violations, préparation de la notification à l'autorité de contrôle |
| **Direction des achats et de la logistique, prestataires (éditeurs, fabricants)** | engagements des fournisseurs | la direction des achats inscrit les exigences de sécurité et d'intervention dans les contrats ; les prestataires interviennent selon leurs engagements, annoncent leurs interventions et signalent leurs incidents |
| **Agents utilisateurs** | appliquent | connaissent les procédures dégradées de leur unité, utilisent des comptes nominatifs, signalent les incidents |

**Le rattachement de la RSSI** (b-3) : la RSSI est aujourd'hui rattachée à la responsable de la DSI, qui exploite les systèmes qu'elle doit contrôler, et elle n'a jamais présenté la sécurité au directoire. Il est proposé de la rattacher **hors de la DSI**, au directeur de l'établissement, avec une présentation annuelle au directoire et une place de secrétaire du comité de sécurité : les systèmes critiques relèvent de plusieurs directions (numérique, ingénierie biomédicale, soins, pharmacie, achats), et seule une RSSI indépendante de l'exploitation et placée haut peut les faire travailler ensemble et signaler un risque sans conflit d'intérêts (F12 § 1). Elle reçoit des moyens à la mesure de trois sites : un correspondant sécurité par site (les correspondants de la DSI de Lisseval et de Châtelvigne, formés), et l'appui d'un prestataire pour la surveillance.

**Réponses tolérées**
- Rattachement de la RSSI au directeur (à la directrice) adjoint(e) chargé(e) du numérique, à côté de la responsable de la DSI et non sous son autorité, avec un accès direct au directoire : accepté si l'indépendance vis-à-vis de l'exploitation est justifiée.
- Autres axes justes : sécurité des prestataires et des accès à distance ; sensibilisation présentée comme un axe distinct ; continuité d'activité organisée en principe selon ISO 22301:2019, sans durées chiffrées ; référence à ISO/IEC 27001:2022 pour structurer la politique, sans démarche de reconnaissance formelle.
- Tableau qui regroupe autrement les acteurs (direction des soins et cadres de santé distincts de la CME ; correspondants de site présentés comme un acteur), si six acteurs au moins ont des responsabilités précises.

**Erreurs fréquentes**
- *PSSI confondue avec la charte informatique* (`ET-27`) ; *RSSI présentée comme une technicienne subordonnée au DSI* (`ET-15`).
- *Sécurité réduite à la technique*, sans les procédures, les personnes et les décisions (`JUR-S08`, `JUR-T11`).
- *Plan de continuité détaillé avec des durées chiffrées* — non demandé (`JUR-T07`) ; *PCA et PRA confondus* s'ils sont cités (`ET-02`).
- *Rôles génériques* (« la direction est responsable ») sans lien avec les constats de l'exercice (`JUR-T01`).
- *Démarche de reconnaissance formelle d'une norme décrite*, *droit de la fonction publique* ou *réglementation des crises sanitaires* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| PSSI, CID et traçabilité, acteurs | contenu de la politique, rôles de la direction, du RSSI, du DPO, de la DSI | F12 § 1 | notion de cours |
| Résilience et continuité | mode dégradé, retour à la normale, exercices | F12 § 4 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | délégué à la protection des données, violation de données | `rgpd` ; F15 § 1 et § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – La stratégie du système d'information responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale » ; `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun cadre de durabilité appliqué à l'établissement ; aucun chiffrage ; aucune règle propre à l'hébergement des données de santé ; ni instance de gouvernance RSE ni indicateurs d'impact à proposer.

**Annexes mobilisées** : annexe 3.4 (note du directeur des travaux et de l'ingénierie biomédicale, demande de la commission de développement durable), annexe 3.5 (RGESN, loi REEN) et annexe 1.1 (quatrième objectif de « Parcours 2032 », 2 300 postes de travail et terminaux, deux salles informatiques, portail des patients, DOMIVEILLE, 400 patients suivis et objectif de 1 500).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Green IT, IT for green et sobriété numérique distingués et appliqués au cas ; sobriété qui questionne le besoin et ne se réduit pas à éteindre les écrans | 0,5 |
| a-2 | Ambition et principes de la stratégie, reliés à « Parcours 2032 » et à la gouvernance du SI ; réponse à la crainte des soignants (le juste besoin, les soins d'abord) | 0,5 |
| a-3 | Étapes datées jusqu'en 2032 (diagnostic et premières mesures en 2028, achats et écoconception, décision sur l'hébergement, généralisation et bilan), loi REEN en principe | 0,5 |
| b-1 | Deux bonnes pratiques justifiées par l'annexe (écoconception du portail avec le RGESN ; durée de vie, réparation et réemploi des équipements) | 0,5 |
| b-2 | Deux autres bonnes pratiques justifiées par l'annexe (mutualisation des impressions ; récupération et reconditionnement des objets connectés avec DOMIVEILLE) | 0,5 |
| c-1 | Apport et limites de l'hébergement externe au regard de l'empreinte (PUE annoncé de 1,3 contre 2,0, électricité, chaleur ; chiffres annoncés et non mesurés, empreinte déplacée, liaisons réseau, volume des données) | 0,5 |
| c-2 | Comparaison avec la modernisation des salles et recommandation conditionnée, qui commence par la sobriété des données (durées de conservation, archivage distinct du stockage) | 0,5 |

**Réponse attendue**

*3.4 a) – La stratégie du système d'information responsable*

Le **Green IT** réduit l'empreinte environnementale du système d'information lui-même (équipements, salles informatiques, logiciels, usages) ; l'**IT for green** met le numérique au service de la réduction de l'empreinte de toute l'organisation ; la **sobriété numérique** questionne d'abord le besoin, avant de chercher l'efficacité : renoncer à ce qui n'est pas utile, dimensionner au juste besoin, faire durer (F14 § 3) (a-1). À Bramonde, le Green IT, c'est allonger la vie des 2 300 postes et terminaux ou alléger le portail ; l'IT for green, c'est par exemple remplacer les dossiers imprimés pour passer d'un site à l'autre par des échanges numériques, et éviter des transports ; la sobriété, c'est se demander si 1 100 imprimantes, des pages de 8 Mo ou une durée de conservation illimitée des fichiers sont nécessaires. La commission a raison : éteindre les écrans est utile, mais ne suffit pas, car l'empreinte des équipements tient surtout à leur fabrication.

**L'ambition** (a-2) : un numérique au service des soins, plus sobre et plus durable, qui contribue au quatrième objectif de « Parcours 2032 » sans réduire la qualité ni la sécurité des soins. La stratégie est intégrée à la gouvernance du SI et aux projets (portail, système d'information unique, télésurveillance), et non ajoutée à côté.

**Les principes** (a-2) :
1. *Le juste besoin, les soins d'abord* : la sobriété porte sur ce qui est inutile (postes des bureaux allumés la nuit, imprimantes individuelles, renouvellement par lots, données jamais relues, pages trop lourdes) ; les postes des unités de soins restent disponibles jour et nuit et sont réparés ou remplacés dès que les soins l'exigent. C'est la réponse à la crainte des soignants : la sobriété ne leur retire rien d'utile, elle libère des moyens.
2. *Faire durer avant d'acheter* : la fabrication pesant le plus dans l'empreinte des équipements, l'allongement de leur durée de vie est le premier levier.
3. *Concevoir sobre* : tout nouveau service numérique (portail étendu, applications) respecte les critères d'écoconception du RGESN.
4. *Mesurer et associer* : partir d'un état des lieux mesuré (parc, consommation des salles, volume des données) et rendre compte chaque année à la commission de développement durable, qui est associée aux choix.
5. *Acheter responsable* : critères de durée de vie, de réparabilité et de reprise dans le choix des équipements, et exigences environnementales demandées aux prestataires (hébergeur, DOMIVEILLE).

**Les étapes jusqu'en 2032** (a-3) :
- *2028* : état des lieux (inventaire du parc, état des 900 postes et écrans stockés, consommation des salles, volume et âge des données) ; premières mesures (extinction des postes des bureaux et des consultations la nuit et le week-end, impression partagée dans un premier bâtiment) ; présentation de la stratégie à la commission avant l'été.
- *2029* : nouvelle règle de renouvellement selon l'état, critères d'achat, filière de réemploi et de reconditionnement ; écoconception du portail avant son extension aux trois sites ; récupération des objets connectés avec DOMIVEILLE.
- *2030* : décision sur l'hébergement et sur les deux salles, dont la climatisation est à remplacer ; durées de conservation des fichiers appliquées.
- *2031-2032* : généralisation dans les trois sites, bilan présenté à la commission et au directoire, ajustement des engagements.
La loi REEN, en principe, va dans le même sens : sensibilisation au numérique responsable, limitation du renouvellement des terminaux, écoconception des services numériques et centres de données moins énergivores (annexe 3.5).

*3.4 b) – Quatre bonnes pratiques Green IT*

1. **Écoconcevoir le portail des patients** (b-1) : la page de prise de rendez-vous pèse environ 8 Mo et charge plus de 150 éléments ; elle s'affiche mal sur les téléphones de plus de cinq ans, et seuls 10 % des rendez-vous de Bramonde sont pris en ligne. Il faut l'alléger (vidéo et carte supprimées, images réduites, parcours de rendez-vous court) et la rendre utilisable sur des téléphones anciens, comme le prévoit le RGESN, avant de l'étendre aux trois sites. Le gain est double : moins de données transférées et un portail utilisable par des patients âgés ou modestement équipés.
2. **Allonger la durée de vie des équipements** (b-1) : renouveler les 2 300 postes et terminaux selon leur état et non tous les quatre ans par lots ; viser six ans quand c'est possible, ce qui réduirait d'environ un tiers les achats annuels (environ 575 aujourd'hui) ; réparer ; réemployer ou faire reconditionner par une filière tracée les 900 postes et écrans stockés à Lisseval, au lieu de les laisser sans décision ; choisir les nouveaux équipements aussi sur leur durée de vie, leur réparabilité et leur reprise.
3. **Mutualiser les impressions** (b-2) : remplacer une grande partie des 1 100 imprimantes, dont neuf sur dix sont individuelles, par des appareils partagés par étage ou par unité, avec impression déclenchée par l'agent à l'appareil, ce qui protège aussi la confidentialité des documents des patients ; réduire les 20 millions de pages par an en supprimant les dossiers imprimés pour passer d'un site à l'autre.
4. **Faire vivre plus longtemps les objets connectés de la télésurveillance** (b-2) : aujourd'hui, chaque patient reçoit une balance, un tensiomètre et un boîtier neufs, que les familles jettent le plus souvent ; une vingtaine de lots seulement ont été rapportés en 2027, puis jetés. Avec DOMIVEILLE, organiser la récupération à la fin du suivi (retour simple pour la famille, collecte lors d'une visite), le contrôle, le nettoyage et la réattribution des objets en état, et le recyclage par une filière des autres ; en faire une exigence demandée à DOMIVEILLE. L'enjeu grandit : « Parcours 2032 » prévoit 1 500 patients suivis.

*3.4 c) – L'hébergement externe chez NIVÉLIA Data*

**Apport au regard de l'empreinte** (c-1) : un centre de données récent et mutualisé est plus efficace : un PUE annoncé de 1,3 contre environ 2,0 pour les salles de l'hôpital, soit, pour chaque kilowattheure consommé par les serveurs, environ 0,3 kWh de plus pour le refroidissement et l'alimentation au lieu d'environ 1 ; une électricité annoncée d'origine renouvelable ; la chaleur récupérée ; l'hôpital n'aurait pas à remplacer la climatisation de deux salles.

**Limites** (c-1) :
- *Des chiffres annoncés, non mesurés* : NIVÉLIA Data ne publie ni la consommation réelle ni les émissions de chaque client ; l'hôpital ne pourrait pas vérifier le gain.
- *Une empreinte déplacée, non supprimée* : les serveurs et leur fabrication restent dans l'empreinte de l'hôpital, comptée chez l'hébergeur ; le PUE ne mesure ni la fabrication ni l'origine de l'électricité.
- *Le réseau* : tous les échanges passeraient par des liaisons vers un centre situé à 120 km ; il faudrait des liaisons doublées vers chaque site, qui ont aussi une empreinte ; et les six coupures de 2027 à Lisseval et à Châtelvigne y arrêteraient l'accès aux dossiers patients, ce qui pèse plus lourd, pour un hôpital, que le gain d'énergie.
- *Le volume des données* : environ 600 To, qui doublent tous les cinq ans ; les déplacer ne réduit pas ce volume, et une capacité qui paraît illimitée peut l'accroître encore (effet rebond).

**Comparaison et recommandation** (c-2) : moderniser les deux salles garde la maîtrise et le fonctionnement local en cas de coupure des liaisons, mais oblige à remplacer deux climatisations et laisse deux petites salles moins efficaces qu'un grand centre. Dans les deux cas, il faut commencer par la **sobriété des données** : appliquer des durées de conservation aux fichiers bureautiques et aux copies (40 % des fichiers n'ont pas été ouverts depuis trois ans), supprimer les doublons, et **archiver**, c'est-à-dire conserver à part, sur un support moins coûteux en énergie, les données rarement consultées, comme les images anciennes, selon des règles fixées avec les responsables médicaux ; l'archivage n'est pas le stockage courant. Ensuite, l'hébergement externe est à retenir **sous conditions** : mesures réelles de consommation et d'émissions publiées pour l'hôpital, liaisons doublées vers les trois sites, maintien d'un fonctionnement local de secours pour les systèmes critiques, possibilité de reprendre ses données. Si ces conditions ne sont pas réunies d'ici 2030, la modernisation des salles, sur un volume de données réduit, reste préférable. La protection des données de santé chez un hébergeur relève d'autres règles, qui ne sont pas à traiter ici.

**Réponses tolérées**
- Autres bonnes pratiques justes, si les quatre thèmes demandés sont couverts : achats responsables présentés avec la durée de vie ; extinction des postes des bureaux la nuit présentée avec la mutualisation, si le candidat la distingue de la sobriété.
- Durée de vie cible de cinq ans, ou renouvellement seulement selon l'état, si l'effet sur les achats est expliqué.
- Recommandation inverse (modernisation des salles d'abord, ou hébergement externe dès 2030), si elle est argumentée sur l'empreinte, les liaisons réseau et la sobriété des données.
- Mention de l'EcoIndex comme moyen d'apprécier l'allègement des pages du portail, sans indicateur détaillé.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou *Green IT, IT for green et sobriété confondus* (`ET-12`).
- *Empreinte du SI réduite à l'électricité*, sans la fabrication et la durée de vie des équipements ; *PUE présenté comme la mesure de l'empreinte totale* (`ET-38`).
- *Hébergement externe présenté comme sans empreinte* (« le cloud est vert »), sans les liaisons ni le volume des données ; *stockage et archivage confondus*.
- *Chiffres de l'empreinte du numérique cités sans source datée*, ou *calcul d'empreinte* — non attendus.
- *Durabilité traitée comme un ajout marginal*, hors des projets et de la gouvernance du SI (`JUR-T11`).
- *Règles propres à l'hébergement des données de santé exposées* — hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT, IT for green, sobriété | distinction et application, actions par domaine | F14 § 3 | notion de cours |
| Empreinte du numérique | fabrication des équipements, centres de données, effet rebond | F14 § 1 | notion de cours |
| Cloud et centres de données | mutualisation, PUE, empreinte déplacée, transparence | F14 § 4 et § 5 | notion de cours |
| RGESN, version 2 (2024) | écoconception des services numériques, usage sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| Loi REEN | sensibilisation, limitation du renouvellement des terminaux, écoconception, centres de données | `loi_reen` ; F14 § 2 | en vigueur |
