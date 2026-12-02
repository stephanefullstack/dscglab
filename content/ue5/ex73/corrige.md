# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 73 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 0, veille ; § 1, alignement ; § 4, organisation de la DSI ; § 5, maturité numérique ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 3, COBIT 2019 ; § 6, comitologie), F03 architecture et cloud (§ 5.1, modèles de service ; § 5.2, responsabilité partagée ; § 5.3, réversibilité), F04 ESN et contrats (§ 1, SaaS ; § 3, niveaux de service et pénalités ; § 4, clauses critiques ; § 5, gouvernance de la relation ; § 6, risques et informatique fantôme), F06 connaissances (§ 1, tacite et explicite ; § 2.1, architecture fonctionnelle ; § 2.3, appropriation ; § 3, GED), F13 intelligence artificielle (§ 1, typologie), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La veille, les nouveaux usages et les orientations du système d'information | `1.1.d` Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 4 |
| 1.2 La maturité numérique des cinémas et l'organisation de la fonction système d'information | `1.2.d` Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) ; `1.2.b` Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) | 3 |
| 1.3 Les impacts du passage à la billetterie unique en mode SaaS | `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 2 |
| 1.4 Le contrat de GUICHÈNE et la relation avec MORVELIA Solutions | `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD ; `1.4.e` Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) | 2 |
| 1.5 La base de connaissances de l'exploitation des cinémas | `1.6.b` Architecture fonctionnelle des systèmes de knowledge management ; `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ; `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 3 |
| **Dossier 1 – Aligner le système d'information sur « Écrans 2030 » et préparer le passage à la billetterie unique** |  | **14** |

Répartition indicative : connaissances (veille, modèle économique, alignement, maturité, modèles d'organisation, SaaS, clauses et gouvernance d'un contrat de service, connaissances tacites et explicites) environ 3,5 points (items 1.1 a-1, b-1, 1.2 a-1, b-1, 1.3-1 et 1.5 a-1, et les définitions incluses dans les autres items) ; analyse des annexes et recommandations environ 10,5 points, soit 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 1.1 – La veille, les nouveaux usages et les orientations du système d'information (4 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.d` « Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limites : « Ne pas confondre alignement stratégique et simple adéquation technique. » « Ne pas se limiter à une veille passive : intégrer l'analyse prospective dans l'évaluation des opportunités SI. »

**Annexes mobilisées** : annexes 1.2 (constats, veille actuelle, écho dans la presse), 1.1 (activité, chiffre d'affaires, système d'information ; plan « Écrans 2030 » dans la présentation) et 1.6 (veille et analyse d'impact, alignement).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Veille active définie (collecte organisée, analyse, diffusion, décision), opposée à la situation actuelle ; thèmes et sources adaptés au cas | 0,5 |
| a-2 | Acteurs (pilote, capteurs, instance d'analyse) et diffusion (supports, rythme, destinataires, alerte) adaptés au cas | 0,5 |
| a-3 | Modèle économique défini ; impact des plateformes de vidéo à la demande et des formats premium (menace sur la séance ordinaire, réponse par l'expérience et l'événement) sur la valeur, les ressources et les revenus | 0,5 |
| a-4 | Impact de la tarification dynamique (et de la recommandation) : revenus fondés sur la demande, données et billetterie unique comme préalables, position face à CINÉLIANE | 0,5 |
| b-1 | Alignement stratégique défini (cohérence permanente, dynamique, non réduite à un choix technique) et appliqué au cas | 0,5 |
| b-2 | Trois orientations, chacune reliée à un objectif d'« Écrans 2030 » et à un risque à maîtriser (0,5 par orientation complète ; la mesure qui maîtrise le risque est valorisée sans être exigée) | 1,5 |

**Réponse attendue**

*1.1 a) – Le dispositif de veille*

La **veille technologique active** ne consiste pas à lire « ce qui passe » : elle choisit des thèmes et des sources, organise la collecte, fait analyser les signaux et les diffuse à ceux qui décident, pour anticiper les effets d'une technologie ou d'un usage nouveau sur l'entreprise (annexe 1.6 ; F01 § 0). Chez CINÉMAS ALVERDAN, la veille est passive et dispersée : aucune source recensée, rien n'est partagé, personne n'en tire de conséquences, et la tarification dynamique de CINÉLIANE a été connue par la plainte d'un spectateur, six mois après son lancement (annexe 1.2 B) (0,5 pt avec les thèmes et les sources).

| Composante | Proposition pour CINÉMAS ALVERDAN |
|---|---|
| **Thèmes** (quatre) | usages des spectateurs et concurrence des plateformes de vidéo à la demande (perception de la sortie en ligne, jeunes en semaine) ; pratiques des réseaux concurrents (prix, recommandation, applications, offres d'abonnement) ; expérience en salle et événements (formats premium, retransmissions, avant-premières) ; technologies de la vente et de la relation avec les spectateurs (billetteries en service, billets électroniques, bornes, recommandation par apprentissage automatique) et offre des éditeurs |
| **Sources** | externes : lettres et salons professionnels, études publiées sur la fréquentation, sites et applications des concurrents (CINÉLIANE dans les deux villes communes), réseaux sociaux, annonces des éditeurs ; internes : remarques des spectateurs aux caisses et réclamations, observations des directeurs de cinéma sur la concurrence locale, enquête annuelle auprès des spectateurs ; les sources sont recensées dans un plan de veille |
| **Acteurs** | un pilote de la veille (la direction du numérique et des données, avec une personne de la direction du marketing) ; des capteurs désignés par thème : programmation, marketing, DSI, et les dix-huit directeurs de cinéma, qui font remonter ce qu'ils voient et ce qu'entendent leurs caissiers ; une instance d'analyse trimestrielle (marketing, programmation, DSI, directeur général délégué) qui qualifie les signaux et propose des décisions |
| **Diffusion** | une lettre de veille mensuelle courte, déposée sur l'intranet ; une alerte immédiate pour un signal fort (un concurrent qui change ses prix dans une ville commune) ; une synthèse trimestrielle au comité de direction, avec les conséquences proposées ; un moyen simple pour les cinémas de signaler un fait (formulaire sur téléphone) |

(0,5 pt pour les acteurs et la diffusion.) Avec ce dispositif, la tarification dynamique de CINÉLIANE aurait été signalée par le directeur de l'un des deux cinémas ALVERDAN situés dans une ville où CINÉLIANE est présent, dès le printemps 2027, et analysée au trimestre suivant.

*1.1 a) – L'impact des nouveaux usages sur le modèle économique*

Le **modèle économique** décrit la valeur que l'entreprise apporte à ses clients, les ressources et les partenaires dont elle dépend pour la produire, et la façon dont elle en tire ses revenus (annexe 1.6). Celui de CINÉMAS ALVERDAN repose sur la vente de places à prix fixe (billetterie 54 M€, dont une part de l'ordre de la moitié reversée aux distributeurs), sur la confiserie (16 M€) et la publicité (8 M€), qui dépendent toutes deux du nombre de spectateurs (annexe 1.1).

| Phénomène | Valeur apportée aux spectateurs | Ressources et partenaires | Revenus et position concurrentielle |
|---|---|---|---|
| **Plateformes de vidéo à la demande** (0,5 pt avec les formats premium) | la séance « ordinaire » perd sa valeur : deux spectateurs sur trois sont abonnés à une plateforme et un sur deux préfère attendre la sortie en ligne pour les films qui ne sont pas des événements ; les 15-24 ans désertent les séances de semaine (− 20 % environ) | les salles et les équipes, coûts largement fixes, sont sous-employées en semaine | moins d'entrées, donc moins de recettes de billetterie, de confiserie et de publicité ; l'objectif de 7 millions de spectateurs (contre 6,2) ne peut pas reposer sur la séance ordinaire |
| **Formats premium et événements** | la valeur se déplace vers la **sortie** et l'**expérience**, impossibles à domicile : salles premium complètes le samedi soir malgré le supplément, retransmissions et avant-premières qui remplissent un soir de semaine | 12 salles premium seulement ; événements décidés cinéma par cinéma, sans données communes pour les programmer et les promouvoir dans le réseau | revenu plus élevé par spectateur, séances creuses remplies ; c'est la réponse d'« Écrans 2030 » aux plateformes, mais elle suppose de connaître et de cibler les spectateurs |
| **Tarification dynamique et recommandation** (CINÉLIANE) (0,5 pt) | prix adapté au moment (« le mardi après-midi, c'est 5 € ») et films proposés à chaque abonné | suppose une billetterie unique, des données de remplissage en temps réel et un historique des abonnés : CINÉMAS ALVERDAN a quatre logiciels et quatre fichiers d'abonnés ; la recommandation repose sur un outil d'apprentissage automatique entraîné sur l'historique | le revenu ne dépend plus seulement du nombre d'entrées mais du prix adapté à la demande : remplir les creux, mieux valoriser les pics ; CINÉLIANE a une avance dans deux villes communes ; la presse rappelle un risque d'image auprès des familles, à surveiller (l'appréciation éthique n'est pas demandée) |

Conclusion : le modèle passe de la vente de places à la vente d'expériences et d'une relation suivie avec les spectateurs ; les **données des spectateurs** et une **billetterie unique** en sont la condition. La veille montre que l'enjeu n'est pas d'imiter CINÉLIANE, mais d'acquérir la capacité de choisir.

*1.1 b) – L'alignement et trois orientations du système d'information*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation (annexe 1.6 ; F01 § 1). Il est dynamique : « Écrans 2030 » oblige à le refaire ; il ne se réduit pas à un choix technique, comme l'achat de GUICHÈNE. Chez CINÉMAS ALVERDAN, un système d'information « construit cinéma par cinéma » sert chaque cinéma, pas le réseau ni la relation avec les spectateurs : c'est un désalignement (0,5 pt).

Trois orientations (0,5 pt chacune, si l'objectif et le risque sont reliés) :

| Orientation | Objectif d'« Écrans 2030 » servi | Risque à maîtriser et mesure |
|---|---|---|
| **1. Unifier la vente et la relation avec les spectateurs** : GUICHÈNE dans les dix-huit cinémas, une application unique, un seul fichier des abonnés à « ALVERDAN Illimité », la billetterie reliée aux bornes et à la confiserie | objectif 2 (60 % des billets en ligne ou sur borne) ; objectif 1 (carte d'abonnement) | **dépendance à l'éditeur** et **indisponibilité aux heures d'affluence** : contrat renforcé et gouvernance de la relation (question 1.4), second accès à internet dans chaque cinéma |
| **2. Faire des données des séances et des spectateurs un outil de décision** : connaître les abonnés, leur proposer des films et des événements, programmer les formats premium et les événements à l'échelle du réseau, tester des prix adaptés aux créneaux creux | objectif 1 (7 millions de spectateurs par an) | **confiance des spectateurs et image** (données personnelles, prix perçus comme injustes par les familles) : règles d'usage des données en principe, tests limités et mesurés avant toute généralisation |
| **3. Intégrer les cinq cinémas rachetés dans un système d'information et une organisation communs** : mêmes outils, mêmes règles, un support de proximité animé par la DSI | objectif 3 (intégration des cinémas rachetés, sécurité des ventes) | **perte de réactivité** et **rejet par les équipes** des cinémas rachetés, départ de leurs informaticiens : organisation fédérale et référents (question 1.2), accompagnement du déploiement |

Priorité : l'orientation 1 conditionne les deux autres ; elle a l'échéance la plus proche (déploiement de GUICHÈNE de mars à décembre 2028).

**Réponses tolérées**
- Autres thèmes ou sources pertinents (pratiques des cinémas indépendants, attentes des étudiants), si le dispositif reste organisé (acteurs et diffusion).
- Veille confiée à une cellule de la direction du marketing, si la DSI et les cinémas y contribuent.
- Orientation tournée vers la **mesure de l'énergie consommée par cinéma** (objectif 4 ; risque : objectif non mesurable) ou vers la **sécurité des ventes et des paiements** (objectif 3), à la place de l'une des trois, sans analyse détaillée des risques.
- Référence au modèle d'alignement stratégique (Henderson et Venkatraman, 1993) ou à la chaîne de valeur, si elle sert l'analyse et ne remplace pas l'application au cas.

**Erreurs fréquentes**
- *Veille réduite à une liste de sources, sans acteurs, sans analyse ni diffusion* (`JUR-T03` analyser, ne pas décrire ; limite du programme « veille passive »).
- *Impact décrit sans le modèle économique* (valeur, ressources, revenus) ou *sans les faits de l'annexe 1.2* (`JUR-T01` contextualiser ; `JUR-T08` exploiter toutes les annexes).
- *Alignement réduit à l'achat de GUICHÈNE* (`JUR-G02` ; ET-06) — il s'agit d'orienter le système d'information vers les objectifs du plan.
- *Recommandation par apprentissage automatique présentée comme une IA générative* (ET-09) — elle prédit des préférences à partir d'un historique.
- *Orientations sans objectif ni risque, ou chiffrées* (`JUR-T07` répondre à la seule question posée ; ET-19 opportunités sans risques).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Veille technologique et effets sur le modèle économique | veille active et prospective | F01 § 0 (1.1.d) | notion de cours |
| Alignement stratégique | cohérence permanente et dynamique ; erreur de la standardisation technique | F01 § 1 et § 8 ; ET-06 | notion de cours |
| Apprentissage automatique et IA générative | distinction des deux familles | F13 § 1 ; ET-09 | notion de cours |

---

### 1.2 – La maturité numérique des cinémas et l'organisation de la fonction système d'information (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.d` « Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) » ; `1.2.b` « Modèles organisationnels de la DSI (centralisée, décentralisée, bimodale, etc.) ».

**Annexes mobilisées** : annexes 1.3 (grille, résultats, constats, deux options), 1.1 (cinémas, effectif, DSI, horaires d'ouverture) et 1.6 (maturité numérique, CMMI, COBIT 2019, organisation de la fonction système d'information).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Maturité numérique définie (niveaux différenciés par dimension, cible, progression) ; CMMI ou COBIT 2019 cité en principe, sans confusion avec une norme ; lecture de la grille | 0,5 |
| a-2 | Positionnement des deux groupes sur les cinq dimensions, chaque niveau justifié par un fait | 0,5 |
| a-3 | Deux écarts prioritaires, chacun relié à un objectif d'« Écrans 2030 » | 0,5 |
| b-1 | Organisations centralisée, décentralisée et fédérale définies ; situation actuelle qualifiée (centralisée pour les historiques, décentralisée de fait pour les rachetés, informatique fantôme) | 0,5 |
| b-2 | Comparaison des deux options selon des critères tirés du cas (cohérence et sécurité, proximité aux heures d'ouverture, intégration des rachetés, informatique fantôme, charge de la DSI) | 0,5 |
| b-3 | Recommandation argumentée (option B, organisation fédérale, ou option A avec ses conditions) et trois missions du référent numérique de cinéma | 0,5 |

**Réponse attendue**

*1.2 a) – La maturité numérique des cinémas*

La **maturité numérique** se mesure en situant une organisation, dimension par dimension, sur des niveaux différenciés et décrits concrètement, pour fixer une cible et un plan de progression (annexe 1.6 ; F01 § 5). La grille de la DSI s'inspire de cette logique : le CMMI décrit cinq niveaux de maturité, COBIT 2019 évalue la capacité des processus de 0 à 5 ; ce sont des référentiels, pas des normes ni des outils (F02 § 1). Ici, quatre niveaux, cinq dimensions, et un niveau n'est atteint que si tous ses éléments sont réunis (0,5 pt).

| Dimension | Cinémas historiques | Cinémas rachetés |
|---|---|---|
| Outils | **2** : un même logiciel, mais installé sur place (un serveur et une base par cinéma) et non relié à la confiserie ; quatre outils souscrits par des directeurs | **1** : trois logiciels différents, postes et logiciels achetés par chaque cinéma |
| Données | **2** : ventes envoyées chaque nuit, mais tarifs et catégories propres à chaque cinéma (pas de mêmes définitions), tableurs personnels | **1** : chiffres envoyés à la demande, sur trois modèles ; trois fichiers d'abonnés |
| Sécurité | **2** : règles écrites en 2023, appliquées de façon inégale (identifiants partagés dans la moitié des cinémas) | **1** : aucune règle écrite ; accès administrateur connus du seul informaticien local |
| Compétences | **2** : formation d'une demi-journée par un caissier expérimenté, à sa façon, sans support commun | **2** : formation par l'informaticien local, sans support commun ; tout dépend d'une personne à temps partiel |
| Usages | **2** : vente en ligne proposée partout, bornes dans huit cinémas sur treize ; encouragée par certains cinémas seulement | **1** : vente en ligne peu proposée, trois cinémas sur cinq sans borne |

(0,5 pt pour les deux groupes correctement situés et justifiés.) Les cinémas historiques sont au niveau 2 partout : outillés, mais sans outils reliés ni données communes ; les cinémas rachetés sont au niveau 1 dans quatre dimensions sur cinq. Même au niveau 2, les compétences sont fragiles de deux façons : les historiques dépendent de caissiers expérimentés, les rachetés d'un informaticien à temps partiel.

**Deux écarts prioritaires** (0,5 pt, item a-3) :
1. **Outils et données dans les dix-huit cinémas** (niveaux 1 et 2, contre 3 au moins) : sans outils reliés ni données aux mêmes définitions, ni l'application unique, ni le fichier unique des abonnés, ni les 60 % de ventes en ligne ou sur borne ne sont possibles (objectifs 1 et 2) ; GUICHÈNE, bien déployée et paramétrée avec des tarifs et des catégories communs, porte ces deux dimensions au niveau 3.
2. **Le retard des cinémas rachetés en sécurité et en usages** (niveau 1) : l'objectif 3 demande de les intégrer et de sécuriser les ventes ; il faut des règles communes appliquées et des équipes qui proposent la vente en ligne, appuyées par un support de proximité.

*1.2 b) – L'organisation de la fonction système d'information*

Une organisation **centralisée** confie à une DSI unique les décisions et l'exploitation pour toute l'organisation : cohérence, économies, sécurité homogène, mais éloignement et lenteur. Une organisation **décentralisée** laisse chaque entité gérer son informatique : proximité et réactivité, mais redondances, hétérogénéité et sécurité inégale. Une organisation **fédérale** garde au centre la gouvernance, l'architecture, la sécurité et les contrats, et confie la proximité à des correspondants ou à des équipes locales (annexe 1.6 ; F01 § 4). CINÉMAS ALVERDAN cumule aujourd'hui les défauts des deux premières : centralisation lente pour les historiques (support de 9 h à 18 h en semaine pour des cinémas ouverts jusqu'à minuit tous les jours, trois semaines pour un poste de caisse), décentralisation de fait pour les rachetés, et **informatique fantôme** (outils souscrits par des directeurs) (0,5 pt).

**Comparaison** (0,5 pt) :

| Critère | Option A – tout centraliser | Option B – référents animés par la DSI |
|---|---|---|
| Cohérence et sécurité | forte : un seul support, aucun achat local | forte si la DSI garde les outils, l'architecture, la sécurité et les contrats |
| Proximité aux heures d'ouverture (soirs, week-end) | faible : support au siège, déplacement seulement en cas de panne grave ; le reproche du samedi soir demeure | forte : un référent sur place, relais de la DSI |
| Intégration des cinémas rachetés | brutale : perte des informaticiens locaux, « nous perdons notre réactivité » | progressive : leurs compétences sont conservées et mises au service de plusieurs cinémas |
| Informatique fantôme | interdite, mais elle renaît si le siège reste lent | réduite si les besoins remontent par les référents et reçoivent une réponse |
| Charge de la DSI (14 personnes, environ 400 postes et terminaux) | très forte, surtout pendant le déploiement de GUICHÈNE | partagée, mais animation du réseau et coordination à assurer ; chaque référent y consacre environ 10 % de son temps, à préserver dans l'organisation du cinéma |

**Recommandation** (0,5 pt) : l'**option B**, qui met en place une organisation **fédérale**, à trois conditions : des rôles écrits (ce que décide la DSI, ce que fait le référent) ; un catalogue des outils autorisés et une règle simple, aucun outil souscrit sans la DSI ; un support de la DSI élargi aux soirs et au week-end, au moins pendant le déploiement. Trois missions du référent numérique de cinéma :
1. **premier niveau d'assistance sur place** pendant les heures d'ouverture (caisses, bornes, GUICHÈNE), et relais vers la DSI pour ce qu'il ne peut pas résoudre ;
2. **relais du déploiement de GUICHÈNE et de l'accueil numérique des équipes** : il fait appliquer les consignes, accompagne chaque nouvel étudiant dans ses premiers usages et fait remonter les difficultés ;
3. **garant local des règles communes** : comptes ouverts et fermés avec le directeur de cinéma, identifiants individuels, besoins d'outils remontés à la DSI au lieu d'achats locaux, signaux de veille de la ville transmis au pilote de la veille.

**Réponses tolérées**
- Option A recommandée, si le candidat traite la proximité aux heures d'ouverture (astreinte, support étendu) et l'avenir des informaticiens locaux.
- Grille lue avec un niveau intermédiaire justifié (« entre 1 et 2 ») si la règle du niveau atteint est discutée.
- Mention de MAGNum 2026 (CIGREF, ISACA France, IFACI) comme modèle de maturité de la gouvernance du numérique, en principe.
- Autres missions du référent (remontée des incidents, participation à une communauté des référents), si elles restent de proximité et ne relèvent pas de la gestion des compétences.

**Erreurs fréquentes**
- *Grille récitée ou positionnement sans fait de l'annexe* (`JUR-T01` contextualiser ; ET-39) ; *CMMI ou COBIT présentés comme une norme ou une certification* (ET-01 ; `JUR-S06`).
- *Organisation fédérale confondue avec une organisation décentralisée* ou *bimodale invoquée à contresens* (F01 § 8) — la fédérale garde la gouvernance au centre.
- *Recommandation sans conditions ni rôle du référent* (`JUR-G05` analyser les déséquilibres organisationnels et recommander de façon réaliste).
- *Développement sur la gestion des compétences ou le droit du travail* (`JUR-T07`) — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Maturité numérique ; grille à niveaux différenciés | positionnement par dimension, cible | F01 § 5 | notion de cours |
| CMMI, CMMI Institute (ISACA), version 3.0 (2023) | cinq niveaux de maturité | `cmmi_v3` / F01 § 5 | en vigueur [S] |
| COBIT 2019 (ISACA) | référentiel de gouvernance, capacité des processus de 0 à 5 | `cobit_2019` / F02 § 3 | en vigueur [V] |
| Organisation de la DSI | centralisée, décentralisée, fédérale ; informatique fantôme | F01 § 4 ; F04 § 6 | notion de cours |

---

### 1.3 – Les impacts du passage à la billetterie unique en mode SaaS (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »
- Lien avec §1.4 (`1.4.c`) : les impacts juridiques sont repris, clause par clause, à la question 1.4.

**Annexes mobilisées** : annexes 1.4 (note de la DSI, projet de contrat, positions internes), 1.1 (système d'information, effectif, horaires) et 1.6 (mode SaaS, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Mode SaaS défini (application fournie en service, abonnement, mises à jour par l'éditeur) ; responsabilité partagée : le client garde ses données, ses accès, son paramétrage et ses usages | 0,5 |
| 2 | Impacts organisationnels sur les métiers : DSI, programmation, directeurs de cinéma, caissiers, cinémas rachetés ; dépendance à la connexion internet | 0,5 |
| 3 | Impacts juridiques, en principe : contrat de service au lieu d'une licence, données des spectateurs hébergées par l'éditeur (responsable du traitement et sous-traitant), hébergeurs non précisés, réversibilité | 0,5 |
| 4 | Impacts comptables, en principe : dépenses d'investissement remplacées par un abonnement récurrent et variable ; conclusion | 0,5 |

**Réponse attendue**

Le **mode SaaS** fournit une application complète en service : l'éditeur l'exploite sur son infrastructure et la met à jour pour tous ses clients ; le client l'utilise par navigateur et paie un abonnement. Il ne transfère pas tout : CINÉMAS ALVERDAN reste responsable de ses données, des accès de ses utilisateurs, du paramétrage et des usages (annexe 1.6 ; F03 § 5.1 et § 5.2). Avec GUICHÈNE, les dix-huit serveurs de billetterie disparaissent, les serveurs de projection restent (0,5 pt).

**Impacts organisationnels** (0,5 pt) :

| Acteur | Ce qui change |
|---|---|
| DSI | elle n'installe plus les mises à jour cinéma par cinéma ni ne remplace les serveurs ; elle pilote le contrat et les niveaux de service, paramètre GUICHÈNE, assure ses liaisons avec le site, l'application, les bornes et la confiserie, et organise le support : son métier passe de l'exploitation au pilotage |
| Programmation (siège) | elle saisit les séances une seule fois pour les dix-huit cinémas |
| Directeurs de cinéma | nouvelles responsabilités : comptes de leurs équipes ouverts et fermés à chaque arrivée et départ, tarifs locaux dans un cadre fixé par le siège, ventes suivies en temps réel ; ils doivent être formés et encadrés par des règles communes |
| Caissiers, surtout étudiants | vente des billets et de la confiserie sur un même écran, contrôle des billets électroniques, inscription des abonnés : formation à chaque arrivée (environ 170 étudiants par an) |
| Cinémas rachetés | perte d'autonomie : les mises à jour sont décidées par l'éditeur pour tous ses clients (« qui décidera ? ») ; le rôle des informaticiens locaux change |
| Tous les cinémas | **dépendance à la connexion** : sans internet, plus de vente qu'en mode de secours limité ; un seul accès par cinéma et trois coupures de plus d'une heure en 2026 : second accès et consignes de secours à prévoir, sans expertise réseau |

**Impacts juridiques, en principe** (0,5 pt) : CINÉMAS ALVERDAN n'utilise plus un logiciel acheté sous licence, elle consomme un **service** ; ses garanties ne tiennent plus qu'au **contrat** (disponibilité, responsabilité, réversibilité : question 1.4). Les données des spectateurs (comptes, 38 000 abonnés, historiques d'achat) sont hébergées et traitées par l'éditeur : CINÉMAS ALVERDAN reste **responsable du traitement**, MORVELIA Solutions est **sous-traitant** au sens du RGPD et doit être lié par un contrat qui encadre ses obligations, y compris le recours à d'autres sous-traitants, alors que l'article 10 lui laisse choisir librement ses hébergeurs. La sortie du contrat n'est pas organisée (article 12) : risque de dépendance.

**Impacts comptables, en principe** (0,5 pt) : les licences (achetées en 2016) et les serveurs remplacés tous les cinq ans étaient des **dépenses d'investissement**, par à-coups ; GUICHÈNE est une **dépense d'exploitation** récurrente, facturée par billet vendu avec un minimum mensuel. La dépense est lissée et proportionnée à l'activité, mais elle devient permanente et augmente avec les ventes, comme le relève M. MAUGENDRE : la comparaison doit porter sur le coût complet sur la durée du contrat, pas sur la seule disparition des achats de serveurs.

Conclusion : GUICHÈNE transforme moins la technique que les métiers (DSI pilote, directeurs gestionnaires des accès et des tarifs, caissiers polyvalents) ; elle déplace la maîtrise du système d'information vers le contrat, ce qui rend la question 1.4 décisive.

**Réponses tolérées**
- Impacts comptables formulés comme un passage de dépenses d'investissement (CAPEX) à des dépenses d'exploitation (OPEX), sans règle comptable.
- Mention de la souveraineté ou de la localisation des données (hébergement déclaré dans l'Union européenne, hébergeurs inconnus), sans analyse juridique.
- Impacts sur la direction du marketing (fichier unique des abonnés) ou sur la direction administrative et financière (suivi de l'abonnement), valorisés dans la limite de l'item.

**Erreurs fréquentes**
- *« En SaaS, la sécurité et les données sont l'affaire de l'éditeur »* (ET-30 ; F03 § 7) — le client reste responsable de ses données et de ses accès.
- *Impacts réduits à la technique* (serveurs, réseau) *sans les métiers* (`JUR-G11` forces et faiblesses juridiques, organisationnelles et sécuritaires du SaaS ; `JUR-T03`).
- *Écritures, règles comptables détaillées ou analyse juridique du contrat* (`JUR-T07`) — le principe suffit.
- *CAPEX et OPEX inversés* (ET-33).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèles de service et responsabilité partagée | SaaS, dépense d'exploitation, responsabilité du client | F03 § 5.1 et § 5.2 ; ET-30 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | responsable du traitement et sous-traitant, en principe | `rgpd` / F04 § 4 | en vigueur depuis le 25/05/2018 [V] |
| Réversibilité | reprise des données en fin de contrat | F03 § 5.3 ; F04 § 4 | notion de cours |

---

### 1.4 – Le contrat de GUICHÈNE et la relation avec MORVELIA Solutions (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD » ; `1.4.e` « Gouvernance de la relation client-prestataire (pilotage de la prestation, indicateurs de suivi, clauses d'audit) ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.4 (projet de contrat, positions internes), 1.1 (horaires, pics d'affluence, abonnés) et 1.6 (contrats de service, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Niveaux de service et responsabilité : faiblesses des articles 4 et 7 tirées du cas (affluence, maintenance le soir et le week-end, mesure par l'éditeur, pénalités plafonnées et exclusives) et améliorations attendues | 0,5 |
| a-2 | Confidentialité et données des spectateurs, réversibilité : faiblesses des articles 9, 10 et 12 et améliorations attendues | 0,5 |
| b-1 | Instances de la relation (trois niveaux, composition, fréquence, objet) et responsable du contrat | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe) et contenu d'une clause d'audit | 0,5 |

**Réponse attendue**

*1.4 a) – Quatre clauses à renforcer*

Un contrat de service ne protège que ce qu'il rend mesurable et exigible : niveaux de service, responsabilité, confidentialité et données, réversibilité (annexe 1.6 ; F04 § 3 et § 4).

| Clause | Faiblesse du projet | Amélioration attendue |
|---|---|---|
| **Niveaux de service** (article 4) | 99,5 % sur l'ensemble du mois, mesurés par l'éditeur : environ trois heures et demie d'interruption tolérées, qui peuvent tomber un samedi soir ; la maintenance a lieu « en dehors des jours et heures ouvrés », c'est-à-dire les soirs et le week-end, aux heures de plus forte affluence, et elle n'est pas décomptée | un engagement plus élevé sur les créneaux d'affluence (mercredi, soirs, week-end, vacances), distinct de l'engagement général ; maintenance planifiée seulement pendant la fermeture des cinémas (de minuit à 10 h), avec préavis ; délais de prise en charge et de rétablissement par niveau de gravité, avec un support joignable de 10 h à minuit, tous les jours ; mesure contradictoire par CINÉMAS ALVERDAN |
| **Responsabilité** (article 7) | avoir plafonné à un mois d'abonnement par an, présenté comme « l'indemnisation forfaitaire et exclusive de tout préjudice » : une panne un samedi soir (files d'attente, spectateurs remboursés) coûte plus que l'avoir, et l'éditeur n'a guère d'intérêt à l'éviter | pénalités plus fortes pour les interruptions aux heures d'affluence, plafond relevé, pénalités qui n'éteignent pas la réparation d'un préjudice en cas de manquement grave ou répété ; possibilité de sortir du contrat après des manquements répétés |
| **Confidentialité et données des spectateurs** (articles 9 et 10) | clause générale, sans engagement sur les données des spectateurs ; l'éditeur choisit librement ses hébergeurs, sans les nommer | données des spectateurs propriété de CINÉMAS ALVERDAN, traitées seulement sur ses instructions et pour son compte, sans réutilisation par l'éditeur (pour d'autres clients, dont des réseaux concurrents) ; engagements de sécurité et information rapide en cas d'incident ; liste des hébergeurs et accord préalable avant tout changement ; hébergement maintenu dans l'Union européenne ; contrat de sous-traitance au sens du RGPD, en principe |
| **Réversibilité** (article 12) | « convenue le moment venu » : aucune garantie de pouvoir changer de billetterie dans cinq ans | plan de réversibilité annexé dès la signature : restitution de toutes les données (séances, ventes, comptes, abonnés, historiques) dans un format ouvert et documenté, délais, assistance de l'éditeur, maintien du service pendant la transition, prix connu, test de restitution périodique |

(0,5 pt pour les deux premières clauses ; 0,5 pt pour les deux dernières.)

*1.4 b) – La gouvernance de la relation avec MORVELIA Solutions*

Le projet ne prévoit qu'un rapport annuel de disponibilité et aucune clause d'audit (article 14) : la relation ne serait pas pilotée. **Les instances** (0,5 pt ; F04 § 5) :

| Instance | Composition | Fréquence | Objet |
|---|---|---|---|
| **Comité stratégique** | vous-même, M. MAUGENDRE, Mme BRONVILLE ; direction de MORVELIA Solutions | annuelle | bilan, évolution du service et du prix, feuille de route du produit, renouvellement ou sortie |
| **Comité de pilotage** | M. LESTOURNEL, responsable du contrat ; M. CALMONDE ou un directeur de cinéma ; responsable de compte de l'éditeur | mensuelle pendant le déploiement, trimestrielle ensuite | niveaux de service mesurés, incidents, pénalités, calendrier des mises à jour, plan d'amélioration, résultats des audits |
| **Comité opérationnel** | DSI, référents numériques, équipe de l'éditeur | hebdomadaire pendant le déploiement | incidents en cours, demandes, préparation des mises en service |

Un **responsable du contrat** à la DSI garde la compétence de contrôler ; les mesures viennent des outils de CINÉMAS ALVERDAN, pas seulement des rapports de l'éditeur.

**Deux indicateurs de suivi** (0,5 pt avec la clause d'audit) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Disponibilité de GUICHÈNE aux heures d'affluence | minutes de service disponible pendant les créneaux d'affluence / minutes des créneaux d'affluence × 100 | supervision de CINÉMAS ALVERDAN (tests automatiques depuis chaque cinéma) et journaux des caisses | mensuelle | 99,9 % au moins | processus |
| Délai moyen de rétablissement d'un incident bloquant | somme des durées entre le signalement et le rétablissement des incidents bloquants / nombre d'incidents bloquants | outil de suivi des incidents de la DSI, alimenté par les référents | mensuelle | 1 heure au plus | processus |

Le premier mesure ce qui compte pour les cinémas, l'affluence, que l'article 4 ignore ; le second mesure la réactivité du support, que le projet ne traite pas.

**La clause d'audit** : droit pour CINÉMAS ALVERDAN, ou pour un auditeur qu'elle mandate, de vérifier une fois par an et après tout incident grave, avec un préavis, la mesure de la disponibilité, la sécurité du service, le respect des engagements sur les données des spectateurs et leur localisation, y compris chez les hébergeurs de l'éditeur ; accès aux preuves (journaux, rapports) ; remise des rapports d'audit indépendants dont dispose l'éditeur ; plan d'action à présenter en comité de pilotage en cas d'écart.

**Réponses tolérées**
- Autres améliorations pertinentes : durée du contrat ramenée ou clause de sortie anticipée, évolution du prix encadrée, calendrier des mises à jour validé par le client.
- Instances à deux niveaux, si le pilotage et le suivi opérationnel sont distingués et si la mesure par le client est prévue.
- Indicateurs admis s'ils sont complets et reliés au contrat : part des engagements de niveau de service respectés (axe processus) ; délai de restitution d'un export complet lors du test de réversibilité (axe gouvernance).

**Erreurs fréquentes**
- *Rédaction juridique complète des clauses ou analyse du régime de la responsabilité* (`JUR-T07` ; limite du programme) — seule l'amélioration attendue est demandée.
- *Niveaux de service sans mesure ni lien avec les pics d'affluence* (`JUR-T08` exploiter les annexes) ; *SLA et OLA confondus* (ET-22).
- *Données « propriété de l'éditeur » ou sous-traitance oubliée* (F04 § 7) ; *externalisation présentée comme un transfert de responsabilité* (`JUR-A05`).
- *Indicateurs génériques ou incomplets* (ET-18 ; `JUR-A02` justifier chaque indicateur).
- *Procédure de choix d'un autre éditeur* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Niveaux de service, pénalités, clauses critiques | SLA, responsabilité, confidentialité, sous-traitance, réversibilité, audit | F04 § 3 et § 4 ; ET-22 | notion de cours |
| Gouvernance de la relation client-prestataire | comités à trois niveaux, responsable du contrat, mesure par le client | F04 § 5 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | sous-traitant et recours à d'autres sous-traitants, en principe | `rgpd` / F04 § 4 | en vigueur depuis le 25/05/2018 [V] |

---

### 1.5 – La base de connaissances de l'exploitation des cinémas (3 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.b` « Architecture fonctionnelle des systèmes de knowledge management » ; `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums » ; `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.5 (constats et témoignages), 1.1 (effectif, étudiants à temps partiel, équipes des cinémas) et 1.6 (gestion des connaissances).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Connaissances tacites et explicites distinguées et illustrées par le cas ; connaissances critiques de l'exploitation repérées (projection, sécurité, caisse, pannes, soirées d'affluence) | 0,5 |
| a-2 | Architecture fonctionnelle de la base : fonctions (identifier, formaliser, organiser, diffuser, utiliser, mettre à jour) et contenus appliqués au cas | 0,5 |
| a-3 | Intégration à l'intranet, à la GED et au wiki : rôle de chacun, point d'entrée unique, accès depuis le téléphone et la cabine | 0,5 |
| b-1 | Trois leviers d'appropriation, un par public, chacun relié à un fait de l'annexe 1.5 (0,5 par levier) | 1,5 |

**Réponse attendue**

*1.5 a) – Les connaissances et l'architecture fonctionnelle de la base*

Les **connaissances tacites** sont incorporées dans les personnes et difficiles à formaliser : les « manies de chaque serveur de projection » que connaît M. FOUGERAN, ou la façon dont une équipe gère une soirée d'affluence. Les **connaissances explicites** sont formalisées et transmissibles : procédures de projection, de sécurité et de clôture de caisse rangées dans les classeurs (annexe 1.6 ; F06 § 1). Chez CINÉMAS ALVERDAN, les connaissances critiques sont soit tacites et menacées (deux départs à la retraite en 2028), soit explicites mais dispersées dans dix-huit classeurs ; les pannes résolues et les retours d'expérience ne circulent pas (trois heures perdues et 180 spectateurs remboursés pour une panne déjà résolue à Varendol), et 40 % des étudiants arrivent chaque année sans consigne (0,5 pt).

**Architecture fonctionnelle** (0,5 pt ; F06 § 2.1) :

| Fonction | Contenu et moyens | Application aux cinémas |
|---|---|---|
| **Identifier** | cartographie des connaissances critiques par domaine (projection, sécurité, caisse et vente, soirées d'affluence) et de leurs détenteurs | priorité aux savoirs de M. FOUGERAN et du projectionniste du cinéma racheté, avant 2028 |
| **Formaliser** | fiches courtes et gabarits communs : procédure, « symptôme, cause, solution » pour chaque panne, retour d'expérience de dix lignes après une soirée d'affluence ; vidéos courtes tournées en cabine | M. FOUGERAN montre, un collègue filme et rédige |
| **Organiser** | base unique pour les dix-huit cinémas, classée par domaine et par équipement, avec des mots-clés (symptôme, équipement, cinéma) ; une fiche commune et ses variantes locales | fin des dix-huit classeurs différents |
| **Diffuser et rechercher** | moteur de recherche ; accès depuis le téléphone, le poste de cabine et les caisses ; codes à flasher près des équipements | l'étudiante trouve la consigne quand l'imprimante se bloque |
| **Utiliser et enrichir** | commentaires, questions posées aux projectionnistes expérimentés (forum), fiche complétée après chaque nouvel incident | une panne résolue dans un cinéma profite le jour même aux dix-sept autres |
| **Mettre à jour** | date de validité et auteur de chaque fiche, retrait des fiches périmées | la base reste fiable |

**Intégration à l'environnement du système d'information** (0,5 pt ; F06 § 3) :
- l'**intranet** devient la **porte d'entrée unique** : accessible depuis le téléphone (et non plus seulement depuis les postes de bureau), il donne accès à la base, aux actualités et à la recherche ;
- le **wiki** porte les contenus vivants et collaboratifs : fiches de panne, retours d'expérience, astuces, modifiables par les projectionnistes, les référents et les directeurs ;
- la **GED** conserve les documents de référence validés et versionnés (procédures de sécurité et d'évacuation, consignes officielles), ouverte en lecture aux cinémas avec des droits par profil ; le wiki y renvoie au lieu de les recopier ;
- un **moteur de recherche commun** interroge les trois, pour qu'un utilisateur ne cherche qu'à un seul endroit.

*1.5 b) – Trois leviers d'appropriation*

Un outil sans culture du partage, sans temps et sans intégration au travail reste vide, comme l'intranet aujourd'hui (une centaine de consultations par mois pour 830 salariés) (F06 § 2.3). Un levier par public (0,5 pt chacun) :

| Public | Levier | Pourquoi |
|---|---|---|
| **Directeurs de cinéma** | **intégrer le partage à leur travail et le reconnaître** : un retour d'expérience de dix lignes après chaque soirée d'affluence, présenté lors d'une réunion mensuelle des directeurs, animée par M. CALMONDE ; les bonnes idées reprises par d'autres cinémas sont citées avec leur auteur | « court et utile tout de suite » (M. PORVELLEC) ; les équipes de Mme TRÉGAVEN ont des idées que « personne ne leur demande » ; l'exemple des directeurs entraîne les équipes |
| **Projectionnistes-techniciens** | **transmettre en montrant** : binômes avec les plus jeunes avant les départs de 2028, vidéos tournées pendant les gestes, rédaction confiée à un autre ; communauté des projectionnistes des dix-huit cinémas, qui se réunit à distance chaque mois ; reconnaissance comme experts | « je n'écris pas de romans : montrez-moi » (M. FOUGERAN) ; la transmission par l'exemple respecte leur façon d'apprendre |
| **Étudiants à temps partiel** | **des contenus courts sur leur téléphone, intégrés à leur arrivée** : fiches « que faire si… » pour les incidents fréquents, codes à flasher à la caisse, découverte de la base pendant la demi-journée d'accueil, bouton « cette fiche m'a aidé » | environ 170 arrivées par an ; « je n'ai pas accès à l'intranet ; j'ai juste mon téléphone » |

**Réponses tolérées**
- Architecture présentée sous forme de schéma (fonctions et outils reliés), si les fonctions et le cas y figurent.
- Référence au modèle SECI (Nonaka et Takeuchi) en appui, si elle ne remplace pas l'architecture demandée.
- Assistant de recherche par IA générative sur la base, en principe, avec validation des réponses et sans données personnelles.
- Autres leviers adaptés (temps dédié prévu dans l'organisation du cinéma, jeu-questionnaire court pour les étudiants), s'ils sont reliés à un public et à un fait.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la GED ou à la numérisation des classeurs* (ET-21 ; limite du programme).
- *Liste d'outils sans fonctions ni lien avec les faits de l'annexe* (`JUR-T01` ; `JUR-T08`).
- *Leviers génériques, identiques pour les trois publics* (`JUR-P04` conduite du changement adaptée) ; *produits du marché nommés* — non demandés.
- *Gouvernance détaillée (rôles, indicateurs) ou gestion des compétences* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Connaissances tacites et explicites | distinction appliquée au cas | F06 § 1 | notion de cours |
| Architecture fonctionnelle d'un dispositif de gestion des connaissances | fonctions et outils | F06 § 2.1 ; ET-21 | notion de cours |
| GED, intranet, wiki | rôle de chaque outil, intégration | F06 § 2.1 et § 3 | notion de cours |
| Appropriation | culture, temps, reconnaissance, intégration au travail | F06 § 2.3 | notion de cours |
