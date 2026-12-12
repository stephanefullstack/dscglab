# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 82 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement ; § 4, relations entre la DSI, la direction et les métiers ; § 5, maturité ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 3, COBIT 2019 ; § 5, CMMI ; § 6, comitologie), F03 architecture (§ 1, urbanisation ; § 3, interopérabilité ; § 6, architecture cible ; § 7, pièges), F04 contrats (§ 1, typologie ; § 4, clauses ; § 5, gouvernance de la relation ; § 6, risques), F05 projets (§ 1, acteurs ; § 2, méthodes ; § 4, planification ; § 6, qualité et recette), F11 registres distribués (§ 1, principes ; § 2, usages, grille d'opportunité et limites ; § 3, MiCA ; § 3.4, ISO 22739), F13 intelligence artificielle (§ 1, typologie ; § 5, AI Act), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 L'IA générative, les registres distribués et « Cap Écoute 2031 » | `1.1.d` Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3,5 |
| 1.2 Les relations révélées par la répartition de décembre et la maturité des processus | `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers ; `1.2.d` Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) | 3 |
| 1.3 L'architecture cible et les propositions de TRAMÉLYS | `1.3.a` Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes (blockchain, IA, registres distribués,…) ; `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT ; `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), normes ISO | 4 |
| 1.4 La refonte du moteur de répartition | `1.5.b` Méthodologies de gestion de projet (cycle en V, agile, hybride) ; `1.5.d` Planification des ressources, délais, coûts et qualité ; `1.4.b` Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle | 3,5 |
| **Dossier 1 – Aligner le système d'information sur « Cap Écoute 2031 » et conduire la refonte de la répartition** |  | **14** |

Répartition indicative : connaissances (IA générative et apprentissage automatique, modèle économique, maturité et grille, urbanisation, registres distribués et MiCA, méthodes de projet, types de contrats) environ 3 points (items 1.1 a-1, 1.2 b-1, 1.3 a-1, b-1, 1.4 a-1 et c-1, pour la part de définition qu'ils contiennent) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit de la propriété intellectuelle n'est attendu : les règles de répartition, les pouvoirs de l'assemblée générale et du conseil d'administration et les demandes des entreprises d'IA sont des faits donnés par l'énoncé et ne s'analysent pas juridiquement. Aucune règle comptable, aucun régime fiscal et aucune analyse financière de VOXARIANE ne sont attendus.

---

### 1.1 – L'IA générative, les registres distribués et « Cap Écoute 2031 » (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.d` « Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limites : « Ne pas confondre alignement stratégique et simple adéquation technique. » « Ne pas se limiter à une veille passive : intégrer l'analyse prospective dans l'évaluation des opportunités SI. »

**Annexes mobilisées** : annexes 1.2 (évolutions de l'écoute, note du directeur des perceptions), 1.1 (gestion collective, activité 2027, « Cap Écoute 2031 ») et 1.6 (modèle économique, apprentissage automatique et IA générative, AI Act, alignement stratégique).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | IA générative distinguée de l'apprentissage automatique, avec un exemple du cas pour chacune ; modèle économique de VOXARIANE rappelé (percevoir, identifier, répartir, se financer par les frais de gestion) | 0,5 |
| a-2 | IA générative : une opportunité (licences d'entraînement, outil au service des auteurs) et une menace (dilution des droits, coût de traitement, imitation des voix) tirées de l'annexe 1.2 | 0,5 |
| a-3 | Registres distribués : une opportunité (certification partagée, transparence) et une menace (désintermédiation par les jeunes pousses) tirées de l'annexe 1.2 | 0,5 |
| a-4 | Conclusion : ce qui change pour la gestion collective (valeur de VOXARIANE fondée sur la rapidité, la transparence et le coût ; objectif de 8 % menacé si les coûts suivent les volumes) | 0,5 |
| b-1 | Trois orientations du SI, chacune reliée à un objectif de « Cap Écoute 2031 » et à un fait de l'annexe 1.2 (0,5 par orientation complète) | 1,5 |

**Réponse attendue**

*1.1 a) – L'impact de l'IA générative et des registres distribués sur le modèle économique*

L'**apprentissage automatique** produit, à partir de données passées, un modèle qui prédit, classe ou attribue un score : chez VOXARIANE, il pourrait aider le moteur d'identification à rapprocher une ligne d'écoute d'une œuvre du répertoire en proposant un score de correspondance. L'**IA générative**, une famille de ces techniques, **produit des contenus nouveaux** : ici, des fictions générées et des voix de synthèse mises en ligne par d'autres, mais aussi, en interne, des explications rédigées pour les auteurs (annexe 1.6 ; F13 § 1). Le **modèle économique** de VOXARIANE consiste à autoriser l'exploitation du répertoire, à percevoir les droits (220 M€ en 2027), à identifier les œuvres écoutées, à répartir les sommes et à financer son fonctionnement par les frais de gestion (10 %, environ 22 M€) (0,5 pt).

| Technologie | Opportunité | Menace |
|---|---|---|
| **IA générative** (0,5 pt) | **Une nouvelle source de perception** : trois entreprises d'IA demandent à utiliser le répertoire pour entraîner leurs modèles ; l'une propose 2 M€, de l'ordre de 1 % des droits perçus en 2027. Encore faut-il une offre, un tarif et la capacité de savoir quelles œuvres sont utilisées pour répartir ces sommes : le résumé des données d'entraînement que l'AI Act impose, en principe, aux fournisseurs de modèles d'IA à usage général depuis le 2 août 2025 devient une donnée à exploiter. En interne, l'IA générative peut aussi expliquer leurs relevés aux auteurs (60 % ne les comprennent pas), sous contrôle humain. | **La dilution des droits et la hausse des coûts** : des catalogues de milliers d'épisodes générés captent une part croissante des écoutes, donc des droits répartis, au détriment des auteurs ; ils multiplient les lignes à faible valeur (une nouvelle œuvre sur dix signalée comme générée ; montant moyen par ligne divisé par deux). VOXARIANE ne sait pas distinguer ces contenus, alors que le marquage des contenus générés, obligatoire en principe depuis le 2 août 2026 (le 2 décembre 2026 pour les systèmes déjà mis sur le marché), pourrait l'y aider. Les voix de synthèse qui imitent des auteurs menacent enfin leur confiance. |
| **Registres distribués** (0,5 pt) | **Une preuve partagée** : un registre commun aux sociétés sœurs permettrait d'horodater et de certifier les déclarations d'œuvres et de faire apparaître les conflits de déclaration, aujourd'hui réglés par courriel en plusieurs mois ; il peut aussi rendre plus transparent, pour l'auteur, le chemin de ses droits. VOXARIANE peut y tenir le rôle de tiers de confiance qui fonde son modèle. | **La désintermédiation** : quatre jeunes pousses proposent aux auteurs d'horodater leurs œuvres et de les payer directement chaque mois ; 25 % des auteurs de podcasts se disent prêts à confier leurs écoutes à un tel intermédiaire. Chaque départ réduit les droits perçus et la base qui finance des coûts largement fixes. La menace tient moins à la technologie, qui n'identifie aucune écoute par elle-même, qu'à la promesse de rapidité et de transparence que VOXARIANE ne tient pas (neuf mois de délai). |

**Conclusion** (0,5 pt) : les deux technologies ne remplacent pas la gestion collective, mais elles déplacent ce qui fait sa valeur. VOXARIANE ne sera choisie par les auteurs que si elle identifie mieux, verse plus vite et explique mieux que les intermédiaires numériques, et ne restera finançable que si ses coûts cessent de suivre les volumes : avec trois fois plus de lignes qu'en 2023 pour une valeur moyenne divisée par deux, l'objectif de 8 % de frais de gestion est hors d'atteinte sans automatisation. Le système d'information passe d'une fonction de traitement de fichiers à une composante du modèle économique : c'est un enjeu d'alignement, et non un simple choix technique.

*1.1 b) – Trois orientations du système d'information*

Trois orientations (0,5 pt chacune, si l'objectif et le fait de l'annexe 1.2 sont indiqués) :

| Orientation | Objectif de « Cap Écoute 2031 » | Fait de l'annexe 1.2 |
|---|---|---|
| **1. Une chaîne de traitement des écoutes en continu** : réception des déclarations par API au lieu de fichiers mensuels, identification automatique enrichie (score de correspondance par apprentissage automatique, repérage des contenus marqués comme générés), traitement des lignes au fil de l'eau | objectif 1 (95 % d'écoutes identifiées automatiquement, versement à trois mois) | deux plateformes, 35 % des droits perçus, proposent de déclarer en continu par API et attendent une réponse avant la fin de 2028 ; lignes multipliées par trois depuis 2023 |
| **2. Un portail unique et des relevés transparents** : déclaration des œuvres, suivi des écoutes et relevés détaillés par œuvre et par source au même endroit, avec une aide rédigée par IA générative pour expliquer les relevés, validée et supervisée par la direction des relations avec les auteurs | objectif 3 (portail unique) | 60 % des auteurs ne comprennent pas leurs relevés ; 25 % des auteurs de podcasts prêts à partir chez un intermédiaire qui paie chaque mois |
| **3. Une gestion des droits industrialisée et paramétrable** : moteur de répartition dont les règles sont paramétrées et non programmées, contrats et licences (y compris ceux des entreprises d'IA) gérés dans le SI et non dans des tableurs, coût de traitement par ligne suivi | objectif 2 (frais de gestion ramenés à 8 %) | « si nos coûts suivent les volumes, l'objectif de 8 % est hors d'atteinte » ; contrats avec les entreprises d'IA suivis dans un tableur |

Priorité : l'orientation 3 conditionne les deux autres (un versement à trois mois et des relevés détaillés supposent un calcul fiable et rapide) ; l'orientation 1 a une échéance externe (fin de 2028).

**Réponses tolérées**
- Orientation tournée vers l'objectif 4 (traitements de masse plus sobres, versements mieux protégés), si elle est reliée à un fait de l'annexe 1.2 (multiplication des lignes à traiter).
- Orientation fondée sur une expérimentation d'un registre partagé avec les sociétés sœurs, reliée à l'objectif 1 ou 3, si elle est présentée avec ses conditions (question 1.3).
- Opportunité de l'IA générative présentée comme un outil interne (assistance aux auteurs, aide à la documentation) plutôt que comme une source de perception, si elle est appliquée au cas.
- Référence au modèle d'alignement stratégique de Henderson et Venkatraman (1993), en lisant le cas comme une perspective de potentiel concurrentiel (la technologie modifie l'offre), si elle sert l'analyse.

**Erreurs fréquentes**
- *IA générative confondue avec l'apprentissage automatique* (ET-09) ; *opportunités sans menaces, ou l'inverse* (ET-19).
- *Registre distribué présenté comme la solution à tout problème de confiance*, ou comme capable d'identifier les écoutes (ET-08) ; la donnée inscrite dépend toujours de la déclaration des utilisateurs.
- *Analyse juridique des droits des auteurs face à l'IA* (protection des œuvres, autorisation d'entraînement) ou de l'AI Act au-delà du principe (`JUR-T07` répondre à la seule question posée) — non demandée.
- *Analyse concurrentielle au sens de la stratégie générale* (forces concurrentielles, stratégie de croissance) — relève de l'UE 3.
- *Orientations sans objectif ni fait de l'annexe, ou chiffrées* ; *alignement réduit au remplacement de l'application de 2003* (`JUR-G02` ; ET-06 ; `JUR-T08` exploiter toutes les annexes).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Apprentissage automatique et IA générative | distinction, exemples du cas | F13 § 1 ; ET-09 | notion de cours |
| AI Act, modifié par le règlement (UE) 2026/1744 | documentation des modèles d'IA à usage général depuis le 02/08/2025 ; transparence et marquage depuis le 02/08/2026 (02/12/2026 pour les systèmes déjà mis sur le marché), en principe | `ai_act`, `omnibus_numerique_ia` / F13 § 5 | en vigueur, application échelonnée [V] |
| Analyse de l'impact des technologies sur le modèle économique ; alignement | veille prospective, orientations reliées aux objectifs | F01 § 0, § 1 et § 8 | notion de cours |

---

### 1.2 – Les relations révélées par la répartition de décembre et la maturité des processus (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers » ; `1.2.d` « Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (note du responsable de la DSI, compte rendu du conseil d'administration, grille et constats), 1.1 (instances, organigramme, effectif de la DSI) et 1.6 (relations entre la DSI et les métiers, maturité, CMMI, COBIT 2019).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois enjeux relationnels, chacun tiré de l'annexe 1.3 et situé entre des acteurs nommés (1 pt pour trois enjeux analysés, 0,5 pour deux) | 1 |
| a-2 | Deux mesures reliées aux enjeux (instances et procédure de la règle votée à sa mise en œuvre ; DSI partenaire et règles d'association) | 0,5 |
| b-1 | Maturité d'un processus définie (niveaux différenciés, indépendance à l'égard des personnes, cible et progression) ; CMMI et COBIT 2019 cités à bon escient | 0,5 |
| b-2 | Trois processus situés et justifiés : déclaration des œuvres au niveau 3, identification des écoutes au niveau 4, calcul de la répartition au niveau 1 | 0,5 |
| b-3 | Deux priorités, chacune avec le niveau visé, une action et un indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*1.2 a) – Trois enjeux relationnels et deux mesures*

La répartition de décembre est un **révélateur** : son retard de cinq semaines (prévue le 15 décembre 2027, versée le 19 janvier 2028) ne vient pas d'une panne, mais de relations où chacun décide sans les autres (F01 § 4 ; F02 § 6).

Trois enjeux (1 pt) :

| Enjeu | Acteurs | Ce que montre l'annexe 1.3 |
|---|---|---|
| **1. Relier les décisions des instances aux travaux de la DSI** | conseil d'administration, assemblée générale, direction générale, DSI | une règle votée le 22 juin 2027 n'est parvenue à la DSI que le 8 novembre ; « qui décide de l'informatique ? » ; le conseil n'a « jamais vu un plan du système d'information ni un indicateur » ; aucune instance ne fait le lien ; le SI n'apparaît en comité de direction qu'en « questions diverses » ; pas de schéma directeur depuis 2022 |
| **2. Sortir d'une DSI « atelier » face aux directions métiers** | direction de la documentation et des répartitions, DSI | la DSI est vue comme « un atelier qui exécute » ; 180 demandes en 2027 sans priorisation, 70 % du temps à maintenir l'existant ; la direction des répartitions corrige des montants dans des tableurs sans informer la DSI : « les tableurs sont notre filet de sécurité » ; défiance réciproque et informatique parallèle |
| **3. Associer la DSI aux engagements pris envers les partenaires** | direction des perceptions, DSI, plateformes | engagement pris en octobre 2027 de recevoir les déclarations par API dès juillet 2028, sans la DSI, qui l'apprend par une plateforme ; « les plateformes n'attendent pas » : l'urgence commerciale prime sur la faisabilité, au risque d'un engagement intenable |

Deux mesures (0,5 pt) :
1. **Des instances et une procédure qui relient les décisions au SI** : un comité stratégique du numérique présidé par la directrice générale, réunissant les directeurs, vous-même et le responsable de la DSI, chaque trimestre, qui valide un schéma directeur aligné sur « Cap Écoute 2031 » et arbitre les demandes ; une information du conseil d'administration deux fois par an, comme il le demande ; une procédure « de la règle votée à sa mise en œuvre » : tout projet de règle est soumis à une analyse d'impact de la DSI avant son vote en juin, et sa date d'effet tient compte du délai de réalisation.
2. **Une DSI partenaire des directions** : un correspondant de la DSI pour chaque direction, un guichet unique des demandes arbitrées selon les objectifs de « Cap Écoute 2031 », et une règle simple : aucun engagement à incidence sur le SI envers un utilisateur ou un partenaire sans avis de la DSI ; les tableurs de correction sont recensés et remplacés par des fonctions du nouveau moteur.

*1.2 b) – La maturité des trois processus*

La **maturité d'un processus** est le degré auquel il est défini, maîtrisé, mesuré et amélioré, de sorte que son résultat ne dépende plus de quelques personnes ; une grille la situe sur des **niveaux différenciés** pour fixer une cible et une progression (annexe 1.6 ; F01 § 5). Le **CMMI** (version 3.0, 2023), référentiel et non norme, décrit cinq niveaux de maturité, de l'initial à l'optimisation ; **COBIT 2019** évalue la capacité des processus de 0 à 5 ; la grille de l'annexe 1.3 s'en inspire (0,5 pt).

Positionnement (0,5 pt) :

| Processus | Niveau | Justification |
|---|---|---|
| Déclaration des œuvres | **3 – Défini** | procédure écrite et commune depuis 2024, revue chaque année, outillée (contrôles automatiques du portail) ; le délai est mesuré mais sans cible ni analyse des écarts : le niveau 4 n'est pas atteint |
| Identification des écoutes | **4 – Mesuré** | cible annuelle (78 % pour 2027, 80 % atteints), mesure mensuelle par utilisateur, écarts analysés chaque trimestre et suivis d'actions ; mais les règles de rapprochement changent au cas par cas, sans démarche organisée d'amélioration : pas de niveau 5 |
| Calcul de la répartition | **1 – Initial** | règles connues de deux développeurs, rien d'écrit, aucun calendrier de prise en compte des règles votées, corrections à la main, aucun indicateur : le résultat dépend des personnes, comme l'a montré décembre 2027 |

Deux priorités de progrès (0,5 pt) :

| Priorité | Niveau visé | Action | Indicateur |
|---|---|---|---|
| **1. Le calcul de la répartition**, le processus le plus critique et le plus faible | niveau 2 dès la fin de 2028 (calendrier de prise en compte des règles, responsabilités désignées), niveau 3 à la bascule du nouveau moteur en décembre 2029 | documenter les règles effectivement programmées avant le départ des deux développeurs (lot 1 de la refonte), adopter la procédure « de la règle votée à sa mise en œuvre », supprimer les corrections dans des tableurs | **Part des répartitions versées à la date prévue** = répartitions versées à la date prévue / répartitions prévues × 100 ; source : calendrier des répartitions et dates de versement du progiciel de gestion financière ; fréquence : à chaque répartition, soit trimestrielle ; cible : 100 % ; axe : processus |
| **2. La déclaration des œuvres**, qui alimente l'identification : une œuvre mal ou tardivement déclarée ne peut pas être identifiée | niveau 4 en 2029 | fixer une cible de délai de traitement, analyser les écarts chaque mois et orienter les déclarations vers le portail unique (objectif 3) | **Délai moyen de traitement des déclarations d'œuvres** = somme des durées entre la réception et l'enregistrement de chaque déclaration / nombre de déclarations enregistrées ; source : dates de réception du portail et d'enregistrement de l'application de gestion des droits ; fréquence : mensuelle ; cible : 10 jours au plus en 2029 ; axe : client |

L'identification des écoutes, déjà au niveau 4, n'est pas prioritaire au regard de la grille ; son progrès relève de l'orientation 1 de la question 1.1.

**Réponses tolérées**
- Enjeu relationnel entre la direction générale et la DSI (DSI absente des décisions, SI en « questions diverses ») présenté à la place de l'un des trois, s'il est tiré de l'annexe.
- Mesure de rattachement du responsable de la DSI ou de sa participation au comité de direction, si elle est justifiée par l'annexe 1.3.
- Deuxième priorité portant sur l'identification des écoutes (niveau 5 visé), si elle est reliée à l'objectif de 95 % et assortie d'un indicateur complet.
- Indicateurs admis s'ils sont complets : part des montants versés sans correction manuelle hors du moteur (axe processus) ; part des déclarations d'œuvres reçues par le portail (axe client).
- Positionnement de la déclaration des œuvres au niveau 2 ou 3, si le candidat justifie le niveau 2 par les 40 % de déclarations reçues hors du portail ; le niveau 3 reste la lecture attendue (la procédure s'applique à tous les canaux).

**Erreurs fréquentes**
- *Retard de décembre analysé comme un incident technique ou un risque à traiter* (`JUR-T07`) — la question porte sur les relations qu'il révèle.
- *Analyse juridique des pouvoirs de l'assemblée générale ou du conseil d'administration* — non demandée.
- *Grille appliquée sans justification par les constats, ou niveaux non différenciés* (F01 § 8 ; `JUR-T03` analyser, ne pas décrire).
- *CMMI présenté comme une certification obligatoire, COBIT 2019 comme une norme ou un logiciel* (ET-01 ; `JUR-S06`).
- *Indicateurs génériques ou incomplets* (ET-18 ; `JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Relations entre la DSI, la direction et les métiers | DSI fournisseur ou partenaire, comitologie | F01 § 4 ; F02 § 6 | notion de cours |
| CMMI, version 3.0 (2023) | cinq niveaux de maturité, en principe | `cmmi_v3` / F01 § 5 ; F02 § 5 | en vigueur [S] |
| COBIT 2019 (ISACA) | capacité des processus de 0 à 5, en principe | `cobit_2019` / F02 § 3 | en vigueur [V] |

---

### 1.3 – L'architecture cible et les propositions de TRAMÉLYS (4 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.a` « Concevoir, cartographier et évaluer l'architecture des systèmes d'information dans une logique d'urbanisation cohérente, en intégrant les technologies émergentes (blockchain, IA, registres distribués,…) ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT » ; `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations » ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), normes ISO ». Limites : « La régulation est en évolution rapide, d'où l'importance d'une veille juridique régulière. » « Les effets environnementaux et énergétiques doivent être intégrés dans l'analyse. »

**Annexes mobilisées** : annexes 1.4 (architecture actuelle, remarques de la DSI, note de TRAMÉLYS), 1.1 (système d'information, « Cap Écoute 2031 ») et 1.6 (urbanisation, registre distribué, ISO 22739:2024, MiCA, RGPD).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Urbanisation définie (zones, quartiers, îlots, couplage faible, échanges maîtrisés, démarche au service de la stratégie) et règles d'urbanisme appliquées aux défauts de l'existant | 0,5 |
| a-2 | Architecture cible en quatre à six zones et leurs quartiers, avec des référentiels uniques (auteurs, œuvres), un quartier de la répartition séparé, une zone d'échange à la place des fichiers et des exports nocturnes, et un commentaire (trajectoire) ; quatre zones pertinentes comprenant les référentiels uniques et la zone d'échange suffisent pour la note entière | 1 |
| a-3 | Place du registre distribué : îlot périphérique de la zone d'échange, alimenté par le référentiel des œuvres, limité aux empreintes, sans remplacer le référentiel | 0,5 |
| b-1 | Registre distribué défini et distingué d'une base de données partagée ; chaque proposition rattachée à un type d'application (certification et horodatage ; NFT avec contrat autoexécutable en principe ; finance décentralisée (paiement en jeton stable, émetteur identifié)) | 0,5 |
| b-2 | Opportunités et risques de chacune des trois propositions, dont l'énergie et les données personnelles | 0,5 |
| b-3 | MiCA appliqué en principe : il ne concerne pas le registre de la proposition 1 ; les jetons de la proposition 2 relèvent de l'exclusion des crypto-actifs uniques et non fongibles (la réserve sur une série de 1 000 jetons numérotés est valorisée, non exigée) ; émetteur agréé et agrément de PSCA pour la conservation (proposition 3) ; ni comptabilité ni fiscalité | 0,5 |
| b-4 | Une suite recommandée et justifiée pour chacune (pilote, refus, report) | 0,5 |

**Réponse attendue**

*1.3 a) – Une architecture cible urbanisée et la place d'un registre distribué*

L'**urbanisation** découpe le système d'information, comme une ville, en **zones** (grands domaines), **quartiers** (sous-domaines) et **îlots** (ensembles de fonctions portés par une application), faiblement couplés et reliés par des échanges maîtrisés, pour le faire évoluer avec la stratégie sans tout reconstruire (annexe 1.6 ; F03 § 1). Ses règles contredisent l'existant de VOXARIANE : une donnée de référence n'a qu'un propriétaire (les auteurs existent dans trois fichiers, certains en double) ; une fonction n'est implantée qu'une fois ; les échanges passent par une zone d'échange et non par des fichiers et des exports nocturnes ; chaque îlot est remplaçable sans toucher les autres (toute règle nouvelle oblige à modifier le cœur de l'application de 2003, qui mêle membres, œuvres, contrats et calcul) (0,5 pt).

L'architecture cible (1 pt) :

| Zone | Quartiers et îlots | Ce qui change par rapport à l'existant |
|---|---|---|
| **Pilotage** | tableaux de bord de « Cap Écoute 2031 » (taux d'identification, délai de versement, taux de frais de gestion) ; pilotage des répartitions | des indicateurs alimentés par les référentiels, non par des tableurs |
| **Relations** | quartier *auteurs* : portail unique et application mobile (déclarations, suivi des écoutes, relevés, coordonnées bancaires) ; quartier *utilisateurs* : espace de dépôt des déclarations d'écoute et des licences | le portail n'a plus de base propre : il lit et écrit dans les référentiels |
| **Opérations métier** | quartier *perception* : contrats et licences des utilisateurs, y compris des entreprises d'IA, facturation des droits ; quartier *identification* : réception des déclarations, moteur d'identification, traitement des écoutes non identifiées ; quartier *répartition* : référentiel des règles, moteur de calcul, relevés | le calcul sort de l'application de 2003 et devient un quartier à part, paramétré (refonte, question 1.4) ; les contrats des entreprises d'IA quittent le tableur |
| **Référentiels** | référentiel unique des auteurs et des ayants droit ; référentiel des œuvres ; référentiel des utilisateurs et des contrats | une seule source pour chaque donnée de référence, consommée par le portail, le moteur et le progiciel |
| **Support** | gestion financière (versements, comptabilité) ; autres fonctions de gestion | le progiciel reçoit les montants et les coordonnées bancaires par la zone d'échange, plus par fichier importé à la main |
| **Échanges** | plateforme d'échange : API ouvertes aux plateformes qui déclarent en continu, échanges internes entre quartiers, échanges avec les radios, les éditeurs et les sociétés sœurs ; îlot *registre partagé des déclarations* (voir ci-dessous) | fin des exports nocturnes et des fichiers propres à chaque utilisateur |

Commentaire : la cible sépare ce que l'application de 2003 mêlait et donne à chaque donnée un propriétaire. La trajectoire commence par le quartier de la répartition (refonte, avant le départ des développeurs en 2029) et par le référentiel des auteurs, puis par la zone d'échange (API des plateformes attendues avant la fin de 2028) ; le reste de l'application de 2003 est décommissionné ensuite. Un comité d'architecture veille au respect des règles.

**Le registre distribué** (0,5 pt) : un îlot **périphérique** de la zone d'échange, partagé avec les sociétés sœurs, qui reçoit du référentiel des œuvres, par API, l'empreinte horodatée de chaque déclaration. Il **ne remplace pas** le référentiel des œuvres, qui reste la source de vérité de VOXARIANE, ni le moteur d'identification ; il n'y figure aucune donnée personnelle en clair. Il n'a de sens qu'une fois le référentiel unique en place : un registre alimenté par des fiches en double inscrirait durablement des erreurs.

*1.3 b) – Les trois propositions de TRAMÉLYS*

Un **registre distribué** est partagé entre plusieurs participants, répliqué entre leurs nœuds et mis à jour par consensus, sans administrateur central unique ; il permet à des acteurs qui ne se font pas mutuellement confiance de partager une information horodatée et pratiquement inaltérable. Il se distingue d'une **base de données partagée**, que son administrateur peut modifier (annexe 1.6 ; F11 § 1 ; ET-08). ISO 22739:2024 n'en fixe que le vocabulaire (0,5 pt avec le rattachement ci-dessous).

| Proposition | Type d'application | Opportunités | Risques | MiCA et autres cadres (en principe) | Suite recommandée |
|---|---|---|---|---|---|
| **1. Registre partagé des déclarations avec quatre sociétés sœurs** | **certification et horodatage** des déclarations, avec une dimension de **traçabilité** entre sociétés | plusieurs acteurs écrivent dans le même registre sans tiers de confiance commun et ont besoin d'un horodatage opposable : la grille d'opportunité est favorable ; conflits de déclaration visibles aussitôt au lieu de plusieurs mois de courriels ; consortium à validateurs identifiés, peu consommateur d'énergie ; données gardées par chaque société | qualité des déclarations inscrites (le registre garantit l'inscription, pas la vérité de la donnée) ; gouvernance du consortium (admission, règles, partage des coûts) ; dépendance à TRAMÉLYS ; intégration à un SI dont les auteurs sont en double ; 250 000 € puis 80 000 € par an pour un gain non mesuré | **hors du champ de MiCA** : aucun crypto-actif n'est émis ni offert ; MiCA ne régit pas toute application d'une chaîne de blocs ; seules des empreintes sont inscrites, ce qui ménage le RGPD | **pilote limité** avec deux ou trois sociétés sœurs, après la mise en place du référentiel unique, avec une charte du consortium, une clause de réversibilité et un indicateur de délai de résolution des conflits ; décision de généralisation à l'issue |
| **2. Jetons non fongibles d'œuvres vendus aux auditeurs** | **NFT**, avec un **contrat autoexécutable** de reversement (en principe) et une vente en crypto-actifs sur une place de marché | revenu complémentaire pour certains auteurs ; lien direct avec leur public | hors de la mission de VOXARIANE (gérer les droits d'écoute) et d'aucun objectif de « Cap Écoute 2031 » ; marché spéculatif et revenu incertain ; erreur du contrat autoexécutable irréversible ; chaîne publique : consommation d'énergie selon le consensus, contraire à l'objectif 4 ; adresses et transactions des auteurs publiques ; risque d'image | les crypto-actifs **uniques et non fongibles** sont exclus de MiCA (annexe 1.6) : les jetons de la proposition 2 en relèvent ; réserve valorisée, non exigée : une collection de 1 000 jetons numérotés d'une même œuvre n'est pas forcément unique, ce qu'une analyse spécialisée devrait vérifier ; MiCA ne règle ni le traitement comptable ni la fiscalité | **ne pas s'engager** : VOXARIANE ne porte pas ce service ; elle informe les auteurs qui le souhaitent qu'ils peuvent agir à titre individuel, et reste en veille |
| **3. Paiement des droits en jeton de monnaie électronique** | **finance décentralisée**, au sens de la typologie du programme (paiement en crypto-actif stable adossé à l'euro), avec une nuance : l'émetteur est un établissement identifié et agréé, et non un protocole sans intermédiaire | versement en quelques minutes, sept jours sur sept ; intérêt pour des auteurs étrangers | le délai de neuf mois vient de l'identification et du calendrier des répartitions, non du virement : la proposition ne sert pas l'objectif 1 ; perte de la clé privée = perte des droits ; adresses des portefeuilles = données personnelles ; nouvelle chaîne de versement à sécuriser et à relier au progiciel ; conversion en euros à la charge des auteurs | le jeton de monnaie électronique entre dans le champ de MiCA : son émetteur doit être un **établissement de crédit ou de monnaie électronique** ; la **conservation** des jetons pour le compte des auteurs est un service sur crypto-actifs qui exige l'**agrément de PSCA** : la demande de TRAMÉLYS est en cours et, depuis le 02/07/2026, seuls les PSCA agréés peuvent exercer ; ni comptabilité ni fiscalité dans MiCA | **reporter** : ne rien lancer en 2028 ; réexaminer après la refonte si la demande des auteurs se confirme, uniquement avec des prestataires agréés et en option, VOXARIANE continuant de verser en euros |

Synthèse (0,5 pt pour les opportunités et les risques, 0,5 pt pour MiCA, 0,5 pt pour les suites) : seule la proposition 1 répond à un problème réel de VOXARIANE, entre acteurs qui ont besoin d'une preuve commune ; les deux autres répondent à une offre technologique plus qu'à un besoin et exposent VOXARIANE à des risques financiers, énergétiques et réglementaires. Comme la réglementation évolue vite, la veille sur MiCA est confiée à la direction générale (service juridique).

**Réponses tolérées**
- Proposition 1 rattachée à la seule traçabilité, si l'horodatage des déclarations est expliqué.
- Proposition 3 rattachée à la tokenisation ou aux applications financières des crypto-actifs, si le paiement en jeton stable est expliqué.
- Jetons de la proposition 2 présentés comme exclus de MiCA d'après l'annexe 1.6, sans réserve sur la série : réponse admise.
- Refus de la proposition 1 dans l'immédiat, si le candidat le justifie par la qualité des données (auteurs en double) et propose de la réexaminer après la mise en place du référentiel.
- Schéma par couches (relations, applications, données, échanges, hébergement) au lieu d'un tableau, s'il est légendé, commenté, et fait apparaître les référentiels uniques et la zone d'échange.

**Erreurs fréquentes**
- *Urbanisation réduite à une liste de serveurs ou d'outils* (ET-20 ; `JUR-G07`) ; *architecture cible sans commentaire ni trajectoire* (`JUR-T10`).
- *Registre distribué confondu avec une base de données partagée, ou placé au cœur du SI à la place du référentiel* (ET-08).
- *MiCA présenté comme régissant toute chaîne de blocs, ou les NFT sans réserve* (ET-35) ; *MiCA présenté comme fixant les règles comptables ou fiscales* — il n'en fixe aucune.
- *Oubli de l'énergie et des données personnelles* (limite du programme 3.3 ; F11 § 2.3).
- *Développement technique du registre ou du contrat autoexécutable* — hors programme ; *analyse du référentiel des œuvres ou des doublons* — non demandée ici.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Urbanisation et architecture cible | zones, quartiers, îlots, règles, trajectoire | F03 § 1, § 3 et § 6 ; ET-20 | notion de cours |
| Registres distribués : principes, usages, grille d'opportunité, limites | consortium, oracle, énergie, RGPD | F11 § 1 et § 2 ; ET-08 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués | `iso_22739_2024` / F11 § 3.4 | en vigueur [S] |
| MiCA, règlement (UE) 2023/1114 | champ, exclusion des NFT uniques, émetteur de jetons de monnaie électronique, agrément des PSCA, fin de la période transitoire le 01/07/2026 | `mica` / F11 § 3 | en vigueur [V] |
| RGPD | données des auteurs protégées, en principe | `rgpd` / F11 § 2.3 | en vigueur [V] |

---

### 1.4 – La refonte du moteur de répartition (3,5 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.b` « Méthodologies de gestion de projet (cycle en V, agile, hybride) » ; `1.5.d` « Planification des ressources, délais, coûts et qualité ».
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.b` « Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (note de cadrage, lots, exigences de qualité, propositions de QUERVANT Numérique), 1.1 (application de 2003, répartitions, organigramme) et 1.6 (méthodes de conduite de projet, *The Scrum Guide*, contrats de prestation).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cycle en V, agile et hybride distingués ; méthode hybride recommandée, avec la part de chaque approche (prédictive pour la reprise, le socle et la bascule ; itérative pour le calcul et les relevés) | 0,5 |
| a-2 | Quatre caractéristiques du projet tirées de l'annexe 1.5 qui justifient le choix (règles qui changent, dates intangibles et calcul en parallèle, reprise dépendante des développeurs, disponibilité des experts, exigence de traçabilité) | 0,5 |
| b-1 | Enchaînement des lots et jalons : lot 4 lancé d'emblée, lot 1 puis lot 2 par incréments, lot 3 sur le format des résultats, jalons des deux calculs en parallèle et de la bascule | 0,5 |
| b-2 | Ressources : départs des développeurs, indisponibilité des experts avant chaque répartition, responsable de produit dédié, double charge de la règle de juin 2028 | 0,5 |
| b-3 | Coûts (enveloppe de 2 M€, offres de 1,6 à 1,9 M€, suivi par incrément, sans chiffrage) et qualité (critères d'acceptation, historique repris servant de jeux d'essai) | 0,5 |
| c-1 | Trois formules caractérisées (forfait : engagement sur un résultat ; régie : engagement sur les moyens, risque porté par le client) et forfait par lots courts choisi, justifié par le cas | 0,5 |
| c-2 | Intégration dans la gouvernance du projet : comités et rôles, décision à chaque incrément, critères d'acceptation, clauses en principe (propriété, réversibilité, transfert de compétences, données personnelles) | 0,5 |

**Réponse attendue**

*1.4 a) – Une méthode hybride*

Le **cycle en V** enchaîne l'expression du besoin, les spécifications, la conception et la réalisation, puis des tests en miroir jusqu'à la recette : il convient à un besoin stable et documenté, au prix d'un effet tunnel. Les **méthodes agiles**, comme Scrum, livrent le produit par itérations courtes (sprints d'un mois au plus) à partir d'un carnet de produit priorisé par un responsable de produit : elles absorbent le changement, mais exigent des métiers disponibles. Une démarche **hybride** combine un cadrage, un socle et une bascule pilotés de façon prédictive avec des modules réalisés par itérations (annexe 1.6 ; F05 § 2). **Elle est recommandée ici** : la reprise de l'historique, le référentiel des règles existantes, les deux calculs en parallèle et la bascule sont conduits de façon prédictive, avec des jalons fixes ; le calcul (par source de droits) et les relevés sont réalisés par incréments, avec Mme Nadège VILLORAUX comme responsable de produit (0,5 pt).

Quatre caractéristiques qui justifient ce choix (0,5 pt) :
1. **Des règles qui changent** : l'assemblée générale vote chaque année en juin ; une règle nouvelle est attendue en juin 2028, une autre à l'étude pour juin 2029. Un cycle en V figé en 2028 serait dépassé avant la fin : un carnet de produit priorisé intègre les règles au fil de leur vote.
2. **Des dates intangibles et une bascule sûre** : quatre répartitions qui ne bougent pas, deux calculs en parallèle (juin et septembre 2029) et une bascule en décembre 2029 imposent des jalons fixes et une recette formelle, en miroir des exigences : c'est la part prédictive.
3. **Une reprise de l'historique liée à deux personnes** : la connaissance de l'application de 2003 part avec deux développeurs (juin et décembre 2029) ; ce lot, au contenu stable, se planifie tôt et se conduit de façon prédictive.
4. **Des experts disponibles à mi-temps, jamais dans les quatre semaines qui précèdent une répartition** : les itérations et leurs revues sont calées hors de ces périodes ; un responsable de produit métier tranche les priorités.

L'exigence de traçabilité (chaque montant relié à la règle et à la date de son vote) impose en outre une documentation des règles que l'agile seul négligerait.

*1.4 b) – La planification des quatre lots*

**Enchaînement et jalons** (0,5 pt) :
- **Lot 4 (reprise de l'historique) lancé dès le démarrage**, en juin 2028, en parallèle du lot 1 : ses six mois doivent s'achever bien avant le départ du premier développeur en juin 2029, et l'historique repris sert ensuite de jeux d'essai.
- **Lot 1 (référentiel des règles)**, trois mois, condition du lot 2 ; il décrit d'abord les règles des familles de droits traitées en premier, pour que le lot 2 commence sans attendre la fin du lot.
- **Lot 2 (calcul)**, huit mois, par incréments successifs, une famille de droits à la fois (par exemple radios, puis éditeurs et sociétés sœurs, puis plateformes, la plus volumineuse) ; il doit être prêt avant le premier calcul en parallèle de juin 2029 : le calendrier ne laisse presque aucune marge, d'où l'intérêt de chevaucher les lots 1 et 2.
- **Lot 3 (relevés des auteurs)**, cinq mois, lancé dès que le format des résultats du lot 2 est stable ; maquettes soumises tôt au panel de 30 auteurs ; mise en ligne à la bascule.
- **Jalons** : fin de la reprise (avant juin 2029) ; décision d'engager le premier calcul en parallèle (juin 2029) ; bilan des deux calculs en parallèle et décision de bascule (après septembre 2029) ; bascule (répartition de décembre 2029).

**Ressources** (0,5 pt) : les deux développeurs sont la ressource critique : priorité à la reprise et au transfert de leur connaissance des règles programmées, qui alimente le lot 1, alors qu'ils doivent aussi programmer dans l'application de 2003 la règle des livres audio votée en juin 2028 (double charge). Les experts des règles, à mi-temps et absents quatre semaines avant chaque répartition, perdent près d'un mois par trimestre : les revues d'incrément sont planifiées en conséquence. Mme VILLORAUX doit être dégagée de ses autres tâches. L'ESN apporte environ 1 500 des 2 200 jours de travail, l'équipe interne 700 : la connaissance des règles doit rester chez VOXARIANE.

**Coûts et qualité** (0,5 pt) : les offres (1,6 à 1,9 M€) laissent peu de place, dans l'enveloppe de 2 M€, aux avenants ou aux dépassements : la consommation est suivie à chaque incrément en comité de pilotage, sans autre chiffrage. Les exigences de qualité deviennent des **critères d'acceptation** : aucun écart inexpliqué entre les deux moteurs pendant les calculs en parallèle (condition de la bascule) ; traçabilité de chaque montant jusqu'à la règle et à sa date de vote ; calcul en deux jours au plus ; relevés validés par le panel. Le plan qualité prévoit une recette par les experts sur les répartitions passées reprises au lot 4, une gestion des anomalies et une procédure d'intégration des règles nouvelles dans le carnet de produit.

*1.4 c) – Le type de contrat et son intégration dans la gouvernance*

Au **forfait**, le prestataire s'engage sur un résultat défini, pour un prix et un délai fixés : il s'engage sur le résultat ; en **régie**, il met à disposition des compétences facturées au temps passé, sous la direction du client, qui porte le risque sur le délai et le résultat : le prestataire ne s'engage que sur les moyens (annexe 1.6 ; F04 § 1 ; ET-31).
- La **formule A (forfait global)** suppose un besoin figé : le cahier des charges arrêté en septembre 2028 ignorera les règles votées ensuite, chacune donnant lieu à un avenant ; la protection contre les dépassements est donc en partie illusoire, et l'effet tunnel menace les dates intangibles.
- La **formule B (régie)** laisse le risque à VOXARIANE, qui devrait diriger six à huit consultants alors que la DSI consacre 70 % de son temps à l'existant et que les experts ne sont disponibles qu'à mi-temps ; aucun engagement ne garantit la bascule de décembre 2029.
- **La formule C (forfait par lots courts) est retenue** (0,5 pt) : chaque incrément engage l'ESN sur un résultat, tandis que le périmètre fixé au début de chaque incrément intègre les règles nouvelles sans avenant ; VOXARIANE peut réorienter ou arrêter le projet ; la formule épouse la méthode hybride. Sa condition, la disponibilité des experts pour valider chaque incrément, est traitée par la planification.

**Intégration dans la gouvernance** (0,5 pt ; F02 § 6 ; F04 § 5) :
- un **comité de pilotage** mensuel, présidé par vous-même, avec Mme BRESSOLIAC, Mme VILLORAUX, M. CASTELBRUNE et M. OSTRALDE, qui accepte ou refuse chaque incrément au vu des critères d'acceptation, fixe le périmètre du suivant et rend compte au comité stratégique du numérique, donc au conseil d'administration ;
- un **comité de projet** hebdomadaire et les revues d'itération, où les experts valident les résultats ;
- des **clauses**, en principe : critères d'acceptation de chaque incrément tirés des exigences de qualité ; pénalités en cas de retard sur les jalons des calculs en parallèle ; propriété de VOXARIANE sur les paramétrages et la documentation des règles ; transfert de compétences vers l'équipe interne et réversibilité, pour ne pas recréer la dépendance à quelques personnes de l'application de 2003 ; engagements de l'ESN sur les données des auteurs qu'elle traite pour le compte de VOXARIANE (RGPD, en principe).

**Réponses tolérées**
- Méthode agile de bout en bout, si le candidat traite les dates intangibles par des jalons fixes, la reprise par un lot planifié et la bascule par une recette formelle : la démarche décrite est alors hybride.
- Cycle en V pour l'ensemble, si le candidat prévoit une procédure d'intégration des règles votées en cours de projet et en mesure le coût ; la note est limitée pour l'item a-1.
- Formule B (régie) retenue si le candidat prévoit un renforcement du pilotage interne (chef de projet dédié, responsable de produit à plein temps) et en mesure le risque ; la note est limitée pour l'item c-1.
- Planification présentée sous la forme d'un tableau des lots, des jalons et des ressources, sans dates précises.

**Erreurs fréquentes**
- *Régie présentée comme transférant le risque au prestataire*, ou forfait et régie inversés (ET-31).
- *Agile présenté comme une absence de cahier des charges ou de documentation* (ET-32) ; *rôles Scrum mal nommés* (F05 § 9).
- *Calcul de dates, de marges ou de chemin critique, diagramme non demandé, ou chiffrage du projet* (`JUR-T07`) — non demandés.
- *Méthode récitée sans lien avec les caractéristiques du projet* (`JUR-T01` ; `JUR-P02` comparer les méthodes dans le contexte).
- *Analyse juridique du contrat, procédure de choix d'un prestataire ou négociation avec l'ESN* — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle en V, agile, hybride | critères de choix appliqués au cas | F05 § 2 ; ET-32 | notion de cours |
| *The Scrum Guide* (novembre 2020) | responsable de produit, sprint d'un mois au plus, carnet de produit | `scrum_guide_2020` / F05 § 2.2 | en vigueur [V] |
| Planification et qualité | lots, jalons, ressources, critères d'acceptation, recette | F05 § 4 et § 6 | notion de cours |
| Types de contrats et gouvernance de la relation | régie, forfait, comités, clauses en principe | F04 § 1, § 4 et § 5 ; ET-31 | notion de cours |
