# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 25

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner le système d'information sur « Écrans 2030 » et préparer le passage à la billetterie unique | 14 | 1.1 à 1.5 | `exercices/ex73_ecrans_maturite_saas_connaissances` |
| 2 – Organiser, exploiter et valoriser les données des séances et des spectateurs, et maîtriser les coûts de la vente | 13 | 2.1 à 2.5 | `exercices/ex74_seances_distributeurs_occupation_bornes` |
| 3 – Auditer, sécuriser et rendre plus responsable le système d'information des cinémas | 13 | 3.1 à 3.4 | `exercices/ex75_projection_panne_reseaux_accessibilite` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « ÉCRANS 2030 » ET PRÉPARER LE PASSAGE À LA BILLETTERIE UNIQUE (14 points)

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

---

## DOSSIER 2 – ORGANISER, EXPLOITER ET VALORISER LES DONNÉES DES SÉANCES ET DES SPECTATEURS, ET MAÎTRISER LES COÛTS DE LA VENTE (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les séances et les ventes | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 Les échanges avec les distributeurs et les plateformes | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 1,5 |
| 2.3 L'occupation des salles | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.4 Les données des abonnés | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 2 |
| 2.5 Le coût des bornes et le contrôle de gestion du système d'information | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI ; `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 3 |
| **Dossier 2 – Organiser, exploiter et valoriser les données des séances et des spectateurs, et maîtriser les coûts de la vente** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, interopérabilité et ses plans, chaîne de traitement et nettoyage, choix d'une représentation, cycle de vie, principes du RGPD, valeur d'usage et valeur d'échange, coût complet et coûts cachés, centres de responsabilité et imputation, indicateur à cinq champs) environ 3,5 points (les items 2.1-1 et 2.1-4, et la moitié des items 2.2-1, 2.3 a-1, 2.3 c-1, 2.4 a-1, 2.4 a-2, 2.5 a-1, 2.5 b-1 et 2.5 b-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit environ 73 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les séances et les ventes (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (neuf entités, sept associations hiérarchiques dont une à cardinalité minimale nulle du côté 1, une association plusieurs à plusieurs porteuse d'un attribut), puis usage du modèle pour répondre à un besoin de pilotage. Aucune requête ; modèle physique seulement nommé ; ni tarif, ni canal, ni plateforme, ni confiserie en entités.

**Annexes mobilisées** : annexe 2.1 (besoin de Mme MARCASSOL ; règles de gestion RG1 à RG8) ; annexe 1.1 (dix-huit cinémas, 150 salles dont 12 premium, carte « ALVERDAN Illimité », billetterie unique GUICHÈNE) ; annexe 2.3 A (capacités des salles non mises à jour, invitations et annulations comptées différemment).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Neuf entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG8, sans attribut répété ni calculé ; version dans la séance et non dans le film, format et capacité dans la salle, statut et tarif dans le billet, canal dans la vente | 0,5 |
| 2 | Six associations hiérarchiques à cardinalité 1,1 (distribuer, appartenir, projeter, avoir lieu, comprendre, donner accès), avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles | 0,5 |
| 3 | Association régler (billet 0,1, abonné 0,n) et association plusieurs à plusieurs réserver, porteuse du montant facturé, avec leurs cardinalités | 0,5 |
| 4 | Règles de passage énoncées ; modèle logique de dix tables : clés primaires, clés étrangères (#), clé étrangère facultative #num_carte dans Billet, table Reservation à clé composée | 0,5 |
| b | Chemin du taux d'occupation dans le modèle (billets valides d'une séance rapportés à la capacité de sa salle, puis regroupement par film, format, créneau, type de jour et cinéma) ; une condition de fiabilité | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour les associations régler et réserver) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Distributeur** (<u>code_distributeur</u>, raison_sociale, courriel_declarations) (RG1) ;
- **Film** (<u>code_film</u>, titre, type_film, duree_minutes, date_sortie) (RG2) ;
- **Cinéma** (<u>code_cinema</u>, nom_cinema, ville, statut_cinema) (RG3) ;
- **Salle** (<u>code_salle</u>, numero_salle, capacite, format) (RG3) ;
- **Séance** (<u>num_seance</u>, date_seance, heure_seance, version) (RG4) ;
- **Vente** (<u>num_vente</u>, date_heure_vente, canal) (RG5) ;
- **Billet** (<u>num_billet</u>, tarif, prix, statut_billet) (RG6) ;
- **Abonné** (<u>num_carte</u>, nom, prenom, courriel, date_adhesion, date_resiliation) (RG7) ;
- **Privatisation** (<u>num_privatisation</u>, date_privatisation, heure_debut, heure_fin, client, objet) (RG8).

Quatre choix font la qualité du modèle :
- la **version** appartient à la séance, et non au film : un même film est projeté en version française dans une séance et en version originale sous-titrée dans une autre (RG4) ; placée dans le film, elle obligerait à créer deux films ;
- le **format** et la **capacité** appartiennent à la salle : ce sont eux qui donnent le format d'une séance et le nombre de fauteuils offerts ;
- le **créneau** (matin, après-midi, début ou fin de soirée) et le **type de jour** ne sont pas stockés : ils se déduisent de l'heure et de la date de la séance ; de même, le montant d'une vente se déduit des prix de ses billets ;
- le **montant facturé** d'une privatisation n'appartient ni à la privatisation ni à la salle : il dépend du couple privatisation-salle, c'est un attribut d'association.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| distribuer | Film **1,1** — Distributeur **1,n** | un film est distribué par un seul distributeur ; un distributeur n'est enregistré qu'avec son premier film (RG1, RG2) |
| appartenir | Salle **1,1** — Cinéma **1,n** | une salle appartient à un seul cinéma ; un cinéma comprend plusieurs salles (RG3) |
| projeter | Séance **1,1** — Film **0,n** | une séance projette un seul film ; un film annoncé peut n'avoir encore aucune séance (RG4) |
| avoir_lieu | Séance **1,1** — Salle **0,n** | une séance a lieu dans une seule salle ; une salle fermée pour travaux peut n'en avoir aucune (RG4) |
| comprendre | Billet **1,1** — Vente **1,n** | un billet appartient à une seule vente ; une vente comprend au moins un billet (RG5, RG6) |
| donner_acces | Billet **1,1** — Séance **0,n** | un billet donne accès à une seule séance ; une séance peut n'avoir vendu aucun billet (RG6) |
| regler | Billet **0,1** — Abonné **0,n** | un billet au tarif abonné est réglé par une seule carte, les autres par aucune ; un nouvel abonné peut n'avoir encore réglé aucun billet (RG7) |
| reserver (montant_facture) | Privatisation **1,n** — Salle **0,n** | une privatisation réserve une ou plusieurs salles ; une salle peut être privatisée plusieurs fois, ou jamais ; le montant dépend du couple (RG8) |

**Le modèle logique** (0,5 pt pour les règles et les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (distribuer, appartenir, projeter, avoir_lieu, comprendre, donner_acces, regler), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est obligatoire si la cardinalité est 1,1, facultative (valeur nulle admise) si elle est 0,1 : c'est le cas de #num_carte dans Billet ;
3. une association dont toutes les pattes ont une cardinalité maximale n (reserver) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; son attribut devient une colonne de cette table.

- Distributeur (<u>code_distributeur</u>, raison_sociale, courriel_declarations)
- Film (<u>code_film</u>, titre, type_film, duree_minutes, date_sortie, #code_distributeur)
- Cinema (<u>code_cinema</u>, nom_cinema, ville, statut_cinema)
- Salle (<u>code_salle</u>, numero_salle, capacite, format, #code_cinema)
- Seance (<u>num_seance</u>, date_seance, heure_seance, version, #code_film, #code_salle)
- Vente (<u>num_vente</u>, date_heure_vente, canal)
- Billet (<u>num_billet</u>, tarif, prix, statut_billet, #num_vente, #num_seance, #num_carte)
- Abonne (<u>num_carte</u>, nom, prenom, courriel, date_adhesion, date_resiliation)
- Privatisation (<u>num_privatisation</u>, date_privatisation, heure_debut, heure_fin, client, objet)
- Reservation (<u>#num_privatisation, #code_salle</u>, montant_facture)

Les cardinalités minimales 1 (une vente comprend au moins un billet, un cinéma au moins une salle, une privatisation au moins une salle) ne se traduisent pas par une clé : elles se contrôlent à la saisie. La règle « les salles d'une même privatisation appartiennent au même cinéma » se contrôle aussi à la saisie. Le modèle physique (types, index sur les clés étrangères, dont #num_seance dans Billet, que le calcul de l'occupation sollicite à chaque séance) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – La réponse au besoin de Mme MARCASSOL*

**Le chemin** (0,5 pt avec la condition) : pour chaque séance, on compte les billets dont le statut est « valide » (table Billet, #num_seance), et on les rapporte à la capacité de la salle où elle a eu lieu (Seance, #code_salle, puis Salle, capacite) : c'est le taux d'occupation de la séance, fauteuils occupés sur fauteuils offerts. On regroupe ensuite les séances par **film** (Seance, #code_film), par **format** (Salle, format), par **créneau** et par **type de jour** (déduits de heure_seance et de date_seance) et par **cinéma** (Salle, #code_cinema) : le taux d'un regroupement rapporte la somme des billets valides à la somme des capacités de ses séances, et non la moyenne des taux. Le même modèle donne le type de film (Film, type_film), la version (Seance) et le canal de vente (Vente), utiles pour les décisions de programmation.

**Une condition** de fiabilité parmi :
- une **définition commune du billet compté** : les billets annulés sont exclus, les invitations comptées comme fauteuils occupés mais distinguées par leur tarif, une vente en ligne retirée en caisse ne crée pas de second billet (annexe 2.3 A) ;
- des **capacités à jour** : la capacité d'une salle rénovée doit être modifiée dans la table Salle le jour de sa réouverture (neuf salles ne le sont pas, annexe 2.3 A) ;
- **toutes les ventes enregistrées dans la même base, en temps réel**, y compris celles des plateformes de réservation, avec leur canal : c'est ce que permettra GUICHÈNE, à condition que la programmation valide le modèle avant son paramétrage ;
- les **privatisations** tenues à part : une salle privatisée n'offre pas de fauteuils au public sur ce créneau ; elle ne doit pas apparaître comme une séance vide.

**Réponses tolérées**
- Entité Carte distincte de l'entité Abonné, reliée par une association 1,1 – 1,1, si le candidat justifie le choix (une carte remplacée en cas de perte) ; dix entités et onze tables.
- Créneau stocké comme attribut de la séance, si le candidat indique qu'il est déduit de l'heure.
- Attribut montant_total dans Vente, s'il est signalé comme calculé et conservé pour la rapidité.
- Plateforme de réservation traitée en entité reliée à la vente, malgré la consigne, si elle est justifiée par les déclarations des ventes de chaque plateforme ; aucune pénalité, aucun bonus.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou table d'association oubliée pour reserver.
- *Version placée dans le film* — le même film devrait être créé deux fois, et ses entrées seraient éclatées.
- *Billet relié directement à la salle ou au film* — la séance est le pivot : sans elle, ni l'heure, ni la date, ni le format ne sont connus pour un billet.
- *Clé étrangère #num_carte déclarée obligatoire* — elle empêcherait d'enregistrer les billets payés sans carte, soit la grande majorité.
- *Montant facturé placé dans la privatisation* — il ne peut alors prendre qu'une valeur pour plusieurs salles.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Taux d'occupation : indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.2 – Les échanges avec les distributeurs et les plateformes (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », interopérabilité sur les plans technique, syntaxique, sémantique et organisationnel, rôle d'une API et d'un format ouvert et normalisé, sans détail de protocole. Limites : le programme exclut l'approfondissement technique des échanges et veut l'interopérabilité traitée « à la fois sur le plan technique et sur le plan organisationnel » ; aucun format réel de la profession, aucune réglementation des déclarations d'entrées, aucun code.

**Annexes mobilisées** : annexe 2.2 (déclarations hebdomadaires ressaisies, 60 distributeurs, 350 déclarations par semaine, écarts réclamés par MORLAVINE Films et ESTRELON Distribution, demande de MORLAVINE Films ; contingents et fichiers de SORTÉLIA et TICKORAL, 45 séances survendues ; API de GUICHÈNE) ; annexe 2.6 (plans de l'interopérabilité, API, format ouvert) ; annexe 1.1 (part des recettes reversée aux distributeurs, quatre logiciels de billetterie).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Interopérabilité définie ; trois défauts tirés de l'annexe 2.2, chacun rattaché à un plan (syntaxique, sémantique, technique ou organisationnel) et à sa conséquence | 0,5 |
| 2 | Solution pour les distributeurs : déclarations produites par la billetterie unique, format ouvert et commun, définitions communes, transmission automatique au moins quotidienne par API ou dépôt automatique, contrôle avant envoi | 0,5 |
| 3 | Solution pour les plateformes : disponibilités et ventes échangées en temps réel par API, contingent remplacé par les places réellement libres ; organisation : propriétaires des flux, contrat d'interface, traitement des écarts | 0,5 |

**Réponse attendue**

L'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans ressaisie (annexe 2.6 ; F07 § 7). Elle se joue sur quatre plans : technique (la façon d'échanger, par exemple une API), syntaxique (un format commun), sémantique (des données qui ont le même sens pour tous) et organisationnel (qui transmet quoi, quand, et qui traite les écarts). Pour CINÉMAS ALVERDAN, l'enjeu est financier (la moitié des recettes de billetterie revient aux distributeurs) et commercial (des spectateurs refusés en salle).

**Trois défauts** (0,5 pt), parmi :
1. **Une ressaisie dans autant de modèles de tableurs que de distributeurs** — plan **syntaxique** et **technique** : environ 350 déclarations par semaine, préparées à la main et envoyées par courriel, soit une demi-journée par cinéma et par semaine ; chaque ressaisie est une source d'erreur, et le distributeur doit à son tour ressaisir ce qu'il reçoit.
2. **Des données qui n'ont pas le même sens** — plan **sémantique** : entrées par séance ou par jour, invitations comptées ou omises, billets en ligne comptés deux fois dans un cinéma racheté ; d'où les 800 entrées d'écart réclamées par MORLAVINE Films et trois semaines de rapprochement, et la contestation d'ESTRELON Distribution. Un écart sur les entrées est un écart sur les sommes reversées, et il entame la confiance des distributeurs.
3. **Des ventes des plateformes connues le lendemain** — plan **technique** et **organisationnel** : un fichier par jour, dans le format de chaque plateforme, ressaisi en caisse ; la billetterie ignore pendant une journée les places vendues par SORTÉLIA et TICKORAL : 45 séances survendues et environ 300 spectateurs replacés ou remboursés, les soirs de forte affluence. À l'inverse, le contingent fixe de 20 places fait afficher « complet » alors que la salle a des places : des ventes perdues. La ressaisie en caisse fausse en outre la part des canaux (annexe 2.3 D).

**Pour les distributeurs** (0,5 pt) :
- **source unique** : les déclarations sont produites automatiquement par GUICHÈNE à partir des billets, et non plus ressaisies par les cinémas ;
- **format ouvert, normalisé et commun** à tous les distributeurs (une même structure : cinéma, salle, séance, film, entrées par tarif, invitations à part, annulations déduites, recettes), plutôt qu'un modèle par distributeur, de préférence un format déjà partagé par la profession s'il existe, sans dépendre d'un éditeur ;
- **définitions communes** écrites dans un dictionnaire de données et convenues avec les distributeurs : ce qu'est une entrée, une invitation, une annulation ; c'est le plan sémantique, que la technique ne règle pas ;
- **transmission automatique, au moins quotidienne**, par une API que le distributeur interroge ou par un dépôt automatique de fichier, comme le demande MORLAVINE Films ; un relevé hebdomadaire validé reste la référence pour les reversements ;
- **contrôle avant envoi** (cohérence entre billets vendus et entrées déclarées) et journal des envois.

**Pour les plateformes de réservation** (0,5 pt avec l'organisation) :
- **échange en temps réel par API** : la plateforme interroge les places réellement disponibles avant chaque vente, et la vente est enregistrée immédiatement dans GUICHÈNE, avec le canal « plateforme » et le nom de la plateforme ; plus de fichier du lendemain ni de ressaisie, donc plus de survente ;
- le **contingent fixe disparaît** au profit des places libres, éventuellement plafonnées par séance : la plateforme ne refuse plus de vendre une salle à moitié vide.

**L'organisation** (plan organisationnel) : un propriétaire de chaque flux (la direction de la programmation pour les déclarations, la direction du marketing et de la relation avec les spectateurs pour les plateformes), la DSI qui exploite les interfaces ; avec chaque partenaire, un **contrat d'interface** (données échangées, format, fréquence, disponibilité, sécurité des accès, procédure de traitement des écarts et des réclamations, interlocuteurs) ; un catalogue des flux. La mise en œuvre suit le déploiement de GUICHÈNE en 2028, ce qui permet de répondre à MORLAVINE Films avant 2029.

**Réponses tolérées**
- Trois plans seulement (technique, sémantique, organisationnel), si le format est traité avec la technique.
- XML ou JSON cités comme exemples de formats ouverts, sans détail.
- Échange de données informatisé (EDI) proposé pour les distributeurs, si la normalisation et la fréquence sont traitées.
- Portail mis à disposition des distributeurs, en complément de l'API, pour qu'ils consultent leurs entrées.
- Défaut « pas de responsable des échanges » retenu à la place d'un autre, s'il est tiré de l'annexe.

**Erreurs fréquentes**
- *Interopérabilité seulement technique* (`ET-36`) — « il suffit d'une API » : sans définitions communes, l'API transmettrait plus vite les mêmes écarts.
- *Détail technique des échanges* (`JUR-T07`) — authentification, méthodes d'appel, schémas : non demandés.
- *Réglementation des déclarations d'entrées ou partage des recettes analysé* — hors attente ; les demandes des distributeurs sont des faits.
- *Format propre à CINÉMAS ALVERDAN imposé aux 60 distributeurs* — il reproduit le défaut inverse ; le format doit être commun et ouvert.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité : plans technique, syntaxique, sémantique, organisationnel ; API ; formats ouverts ; contrat d'interface | définitions | F07 § 7 ; annexe 2.6 | notion de cours |
| Dictionnaire de données | définition | F07 § 1 | notion de cours |

---

### 2.3 – L'occupation des salles (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », nettoyage décrit et non exécuté ; `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », constats reliés aux décisions de programmation ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun algorithme, aucune approche prédictive ; aucun choix d'outil décisionnel ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.3 (production des chiffres et trois défauts ; taux d'occupation par créneau et type de jour, par format, par type de film ; canaux ; position de M. CALMONDE) ; annexe 2.6 (chaîne de traitement, moyenne et sous-groupes, corrélation et causalité) ; annexe 1.1 (« Écrans 2030 » : 7 millions de spectateurs, formats premium, événements ; horaires de 10 h à minuit) ; annexe 2.1 (besoin de la programmation).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne décrite de la collecte à la restitution, appliquée au cas (sources, nettoyage, entrepôt, analyse, restitution, fréquence, rôles) | 0,5 |
| a-2 | Règles de nettoyage pour deux défauts, appliquées aux faits de l'annexe | 0,5 |
| a-3 | Règle de nettoyage pour le troisième défaut ; correction à la source plutôt qu'en aval | 0,5 |
| b-1 | Premier constat argumenté par croisement et relié à une décision de programmation | 0,5 |
| b-2 | Deuxième et troisième constats argumentés par croisement et reliés à une décision | 0,5 |
| b-3 | Affirmation de M. CALMONDE appréciée : vraie pour les matins de semaine hors vacances, fausse pour ceux du mercredi, du week-end et des vacances ; après-midi et fins de soirée de semaine ; prudence sur les chiffres | 0,5 |
| c-1 | Représentation choisie et justifiée (carte de chaleur créneau × jour, ou barres groupées avec repère du réseau) | 0,5 |
| c-2 | Diagnostic en cinq lignes au plus, chiffré et relié à « Écrans 2030 » | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – La chaîne de traitement et le nettoyage*

**La chaîne de traitement** (0,5 pt) transforme des données brutes en information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (annexe 2.6 ; F08 § 1). Elle est une démarche, avec des règles et des responsables, et non un outil. Appliquée à la fréquentation :

| Étape | Aujourd'hui | Demain |
|---|---|---|
| Collecte | dix-huit extractions de quatre logiciels, fichiers de l'agence et du fabricant des bornes, une fois par mois | extraction automatique, chaque nuit, des billets, des séances et des salles de GUICHÈNE (dès 2028 ; d'ici là, des quatre billetteries), avec le canal et le statut de chaque billet |
| Nettoyage | à la main, dans un tableur, environ quatre jours par mois | règles écrites et automatisées (ci-dessous), journal des lignes rejetées ou corrigées, renvoyé aux cinémas |
| Structuration | un tableur | un entrepôt de données organisé en faits (billets valides et fauteuils offerts par séance) et en dimensions (film, salle et format, cinéma, date et type de jour, créneau, canal), historisé |
| Analyse | consolidation de totaux | taux d'occupation par croisement de dimensions, comparaison avec la semaine précédente et avec le réseau |
| Restitution | un tableau vers le 20 du mois suivant | tableau de bord mis à jour chaque matin pour la programmation (décisions du mardi) et les directeurs de cinéma, synthèse mensuelle pour le comité de direction |

Les rôles : la direction de la programmation est propriétaire des définitions (séance, billet compté, taux d'occupation), le contrôleur de gestion en est l'intendant, la DSI exploite la chaîne.

**Trois règles de nettoyage** (0,5 pt pour deux règles justes, 0,5 pt pour la troisième et la correction à la source) :
1. **Doublons** : un billet est identifié par son numéro unique ; un billet vendu en ligne puis retiré en caisse reste un seul billet, dont seul le statut change (« retiré ») ; à la consolidation, les lignes qui portent le même numéro de billet, ou la même vente pour la même séance, ne sont comptées qu'une fois, et le fichier de l'agence ne sert plus qu'au contrôle. Environ 30 000 billets en 2026, de l'ordre de 0,5 % du réseau, mais concentrés dans cinq cinémas, dont ils gonflent l'occupation et les déclarations.
2. **Invitations et annulations** : une règle unique pour les dix-huit cinémas : les billets annulés et remboursés sont exclus de l'occupation et des recettes ; les invitations comptent comme fauteuils occupés, mais restent identifiées par leur tarif et à prix nul, pour être isolées dans les recettes et dans les déclarations.
3. **Films et séances codés différemment** : un référentiel unique des films (un code par film, la version portée par la séance, et non par le titre) et des salles ; une table de correspondance entre les codes des quatre logiciels et ce code unique, le temps de la transition ; l'heure des séances convertie dans un format horaire unique, puis rattachée à un créneau par une règle écrite (matin : 10 h – 13 h, etc.). Les 3 000 lignes recodées à la main disparaissent.

Quatrième défaut acceptable à la place d'un des trois : **capacités des salles** périmées : une liste des salles tenue par la direction du patrimoine et des travaux, mise à jour à chaque réouverture, seule source de la capacité.

Dans tous les cas, la correction se fait **à la source** (une saisie unique dans GUICHÈNE, un référentiel commun des films et des salles) plutôt qu'en aval, dans le tableur : nettoyer chaque mois les mêmes erreurs coûte plus cher que les empêcher.

*2.3 b) – Trois constats et l'affirmation de M. CALMONDE*

**Trois constats** parmi les suivants (0,5 pt pour le premier, 0,5 pt pour les deux autres : les informations croisées, leur interprétation et la décision de programmation) :

1. **Les fauteuils vides sont surtout en semaine, l'après-midi et en fin de soirée, bien plus que le matin.** La semaine porte 56 % des séances à 11 % d'occupation, contre 29 % le week-end. Au sein de la semaine, les matins sont les plus vides (3 %), mais ils ne font que 6 % des séances ; les après-midi de semaine, à 10 %, en font 24 %, quatre fois plus, et les fins de soirée de semaine, à 9 %, 11 %. *Décision* : réduire d'abord le nombre de séances l'après-midi et en fin de soirée en semaine (moins de films projetés en même temps, moins de salles ouvertes), et réserver une partie de ces créneaux à des propositions ciblées (séances pour les seniors, ciné-clubs, événements).

2. **Le premium et les événements remplissent, mais l'offre est trop rare.** Les salles premium font 8 % des séances et 19 % des spectateurs, à 43 % d'occupation, et 85 % le samedi en début de soirée : la demande y dépasse presque l'offre. Les événements font 2 % des séances pour 6 % des spectateurs, à 55 %, mais sept cinémas n'en ont organisé aucun : ils se décident cinéma par cinéma. *Décision* : plus de séances premium aux heures fortes, et un programme d'événements construit par la programmation pour les dix-huit cinémas, placé sur les soirs creux de la semaine, conformément au premier objectif d'« Écrans 2030 » (formats premium, événements).

3. **Le film d'auteur occupe beaucoup de séances pour peu de spectateurs.** Il fait 33 % des séances et 16 % des spectateurs, à 9 % d'occupation, contre 25 % pour le grand film populaire (40 % des séances, 55 % des spectateurs). *Décision* : moins de séances par film d'auteur, dans des salles plus petites, à des horaires choisis selon son public, plutôt que la suppression, qui priverait le réseau d'un public fidèle ; à vérifier par cinéma, car la moyenne peut masquer des écarts.

4. **Le film pour enfants dépend du calendrier.** 30 % d'occupation le mercredi et le week-end, 6 % en semaine hors vacances scolaires : *décision* : concentrer les films pour enfants sur le mercredi, le week-end et les vacances scolaires.

**L'affirmation de M. CALMONDE** (0,5 pt) n'est vraie qu'en partie :
- **vraie pour les matins de semaine hors vacances** : 2 % d'occupation (3 % sur l'année), quelques spectateurs par séance ; les supprimer, ou les réserver à des propositions ciblées (séances scolaires, séances pour les seniors), est fondé ;
- **fausse pour les matins du mercredi et du week-end** : 16 % et 20 %, autour du taux du réseau (18 %), avec les films pour enfants ; ils attirent plusieurs fois plus de spectateurs que les matins de semaine ; et pendant les vacances scolaires, les matins de semaine montent à environ 6 %, le triple, avec les films pour enfants ;
- le chiffre « matin : 11 % » est une **moyenne qui masque des écarts** entre sous-groupes (annexe 2.6) : c'est elle qui fonde l'affirmation ; supprimer tous les matins ferait perdre le public familial, que « Écrans 2030 » veut reconquérir ;
- les **créneaux faibles qui pèsent le plus** ne sont pas les matins (6 % des séances), mais l'après-midi et la fin de soirée en semaine (24 % et 11 % des séances, à 10 % et 9 %) ;
- les chiffres eux-mêmes sont **fragiles** (doublons, invitations et annulations, capacités de 2019) : les écarts entre créneaux sont assez nets pour conclure, pas pour trancher cinéma par cinéma ;
- l'économie d'énergie et de personnel invoquée n'est pas chiffrée par l'annexe : à vérifier avant de décider.

Conclusion : supprimer ou transformer les matins de semaine hors vacances, garder ceux du mercredi, du week-end et des vacances, qui accueillent les familles et les films pour enfants, et revoir d'abord les après-midi et les fins de soirée de semaine.

*2.3 c) – La représentation et le diagnostic*

**La représentation** (0,5 pt) : une **carte de chaleur** (matrice colorée) croisant les quatre créneaux et les trois types de jour, chaque case colorée selon son taux d'occupation, avec la valeur inscrite et la part des séances en étiquette ; elle montre d'un coup d'œil où sont les fauteuils vides (semaine : matins, après-midi et fins de soirée) et où sont les fauteuils pleins (week-end, début de soirée). Des **barres groupées** du taux par créneau, une barre par type de jour, avec une ligne horizontale au taux du réseau (18 %), sont équivalentes. Une note signale les limites des chiffres. À éviter : un secteur, de la 3D, des valeurs sans le taux du réseau, ou les seules moyennes par créneau, qui reproduisent l'erreur de M. CALMONDE.

**Le diagnostic** (0,5 pt, cinq lignes au plus) :

<!-- note -->
En 2026, 18 % des fauteuils offerts ont été occupés. La semaine pèse 56 % des séances à 11 % ; après-midi (24 % des séances, 10 %) et fins de soirée (11 %, 9 %) de semaine sont les créneaux faibles qui pèsent le plus, loin devant les matins de semaine (6 %, 3 %). Les matins du mercredi et du week-end (16 % et 20 %) sont à garder. Premium (43 %) et événements (55 %) sont trop rares. Réduire l'offre de semaine, développer premium et événements.
<!-- /note -->

**Réponses tolérées**
- Chaîne présentée sous la forme collecte, ETL, entrepôt, restitution, si le nettoyage y figure.
- Règles de nettoyage plus simples (« dédoublonner sur le numéro de billet »), si elles sont précises et appliquées aux faits.
- Autres constats (part des ventes en ligne le samedi soir, poids du début de soirée), s'ils croisent au moins deux informations de l'annexe et débouchent sur une décision.
- Appréciation plus favorable à M. CALMONDE, si elle se limite aux matins de semaine et s'appuie sur les chiffres.
- Barres empilées ou tableau à mise en forme conditionnelle, si le choix est justifié par le message.

**Erreurs fréquentes**
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) — « il faut un logiciel de tableaux de bord » sans définitions communes ni nettoyage à la source.
- *Nettoyage par suppression* — supprimer les invitations ou les lignes douteuses sans règle ni journal.
- *Moyenne lue sans les sous-groupes* (`JUR-D06`) — accepter « matin : 10 %, donc tous les matins sont vides ».
- *Corrélation présentée comme causalité* (`ET-26`) — « le film d'auteur vide les salles » : il est aussi programmé sur des créneaux faibles.
- *Calcul statistique, prévision ou algorithme* (`JUR-T07`) — non demandés.
- *Constat sans décision* (`JUR-T03`) — décrire le tableau sans dire ce que la programmation doit changer.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle : collecte, nettoyage, structuration, analyse, restitution ; entrepôt en faits et dimensions | définitions | F08 § 1 ; F07 § 6 | notion de cours |
| Qualité d'un extrait : doublons, incohérences, correction à la source | méthode | F08 § 4 | notion de cours |
| Choix d'une représentation, moyenne et sous-groupes, corrélation et causalité | méthode | F08 § 5 ; annexe 2.6 | notion de cours |

---

### 2.4 – Les données des abonnés (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression » ; `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », monétisation abordée de façon critique (modèle économique, éthique). Limites : RGPD en principe, d'après l'annexe 2.6, sans analyse juridique, sans bases légales ni qualification des parties (UE 1) ; aucun calcul de valeur ; aucun droit de la consommation.

**Annexes mobilisées** : annexe 2.4 (données recueillies, conservation, copies, désinscriptions, registre de 2019, propositions de MORLAVINE Films et d'AUDIVANE Médias, positions) ; annexe 2.6 (cycle de vie, principes du RGPD, valeur et monétisation) ; annexe 1.1 (38 000 abonnés, chiffre d'affaires de 78 M€, « Écrans 2030 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cycle de vie décrit étape par étape avec les faits de l'annexe 2.4, archivage distingué du stockage | 0,5 |
| a-2 | Trois manquements aux principes du RGPD, chacun rattaché à un principe de l'annexe 2.6 et à un fait | 0,5 |
| b-1 | Proposition de MORLAVINE Films appréciée (valeur d'usage contre 76 k€, finalité, confiance) ; refus, ou statistiques agrégées sans données nominatives | 0,5 |
| b-2 | Proposition d'AUDIVANE Médias appréciée (suivi des utilisateurs, données chez la régie, image) ; conditions d'acceptabilité ou refus motivé | 0,5 |

**Réponse attendue**

*2.4 a) – Le cycle de vie et les manquements*

**Le cycle de vie des données** (0,5 pt) va de leur création à leur suppression : création, stockage, usage, archivage, suppression ; à chaque donnée correspondent une durée de conservation et un sort final (annexe 2.6 ; F07 § 8.4). Pour les abonnés :

| Étape | Chez CINÉMAS ALVERDAN |
|---|---|
| Création | à l'adhésion (identité, date de naissance, coordonnées, photo, coordonnées bancaires, questionnaire sur les enfants, la profession et les goûts) ; à chaque passage (film, cinéma, date et heure) ; achats de confiserie copiés chaque mois |
| Stockage | quatre fichiers dans quatre billetteries, une copie complète dans l'outil d'envoi de courriels, des tableurs de trois directeurs de cinéma |
| Usage | contrôle de la carte, prélèvement, lettre mensuelle identique pour tous ; les historiques ne sont pas exploités |
| Archivage | aucun : les données des anciens abonnés restent dans les fichiers en service, ce qui est du stockage, non de l'archivage |
| Suppression | aucune : 25 000 anciens abonnés, certains depuis 2012, avec leurs coordonnées bancaires |

**Trois manquements** (0,5 pt), parmi :
- **conservation illimitée** (durée limitée) : les données des abonnés résiliés, dont leurs coordonnées bancaires, sont gardées jusqu'à quinze ans après la résiliation ; aucune durée n'est fixée, aucune purge n'est faite ;
- **minimisation** : l'outil d'envoi de courriels ne sert qu'à la lettre, mais reçoit chaque mois tous les fichiers, historiques compris ; le questionnaire (enfants, profession) et les achats de confiserie sont recueillis sans usage défini ; la date de naissance n'est utile que si un tarif dépend de l'âge ;
- **finalités et respect des choix des personnes** : un abonné désinscrit est réinscrit à la copie suivante, alors qu'il peut s'opposer à tout moment à la prospection (40 réclamations en 2027) ;
- **sécurité et maîtrise des copies** : copies dans un outil souscrit sans la DSI et dans des tableurs de directeurs de cinéma ; aucun responsable désigné ; un registre des traitements de 2019 qui ignore l'outil d'envoi et la confiserie (F15 § 2).

Le remède tient en une règle de gestion : pour chaque catégorie de données, une finalité, une durée de conservation (par exemple, effacement des coordonnées bancaires à la fin du dernier prélèvement et de l'historique quelques années après la résiliation, durées à fixer par l'entreprise), un propriétaire (la direction du marketing et de la relation avec les spectateurs), une purge programmée, une seule base de référence, et une mise à jour du registre ; la reprise des données dans GUICHÈNE est l'occasion de ne pas reprendre ce qui n'a plus d'utilité.

*2.4 b) – Les deux propositions*

Une donnée a une **valeur d'usage** (ce qu'elle permet à l'entreprise de décider ou de produire) et une **valeur d'échange** (ce qu'un tiers paierait pour l'obtenir) ; la monétisation s'apprécie au regard du modèle économique, de l'éthique et de la confiance (annexe 2.6 ; F07 § 8.6). Les deux offres réunies, 76 k€ et au moins 150 k€ par an, pèsent environ 0,3 % du chiffre d'affaires de 78 M€ ; la valeur d'usage des données des abonnés, qui doivent aider à retrouver 7 millions de spectateurs, est bien supérieure, comme le dit Mme BRONVILLE.

**La proposition de MORLAVINE Films** (0,5 pt) doit être refusée sous cette forme :
- la **finalité** : les abonnés ont donné leurs données pour leur carte et leurs séances, non pour être ciblés sur les réseaux sociaux par un distributeur ; vendre leurs profils nominatifs, avec leur adresse électronique, chaque mois, est un usage incompatible avec ce qu'ils pouvaient attendre ;
- la **confiance** : une revente découverte par les abonnés, par exemple par un écho dans la presse, ferait fuir le meilleur atout du réseau face aux plateformes ; et une fois vendues, les données échappent à tout contrôle ;
- le **modèle économique** : 2 € par abonné et par an, c'est peu face à ce que rapporte un abonné fidèle ; et le fichier, non nettoyé, avec 25 000 anciens abonnés, vaut moins qu'il n'y paraît ;
- *ce qui serait acceptable* : des **statistiques agrégées** (fréquentation d'un type de film par cinéma, par tranche d'âge, sans aucune donnée nominative), éventuellement intégrées à un partenariat de lancement : CINÉMAS ALVERDAN informe lui-même ses abonnés qui l'ont accepté des sorties de MORLAVINE Films, sans transmettre leurs données.

**La proposition d'AUDIVANE Médias** (0,5 pt) n'est acceptable qu'à des conditions strictes, sinon à refuser :
- les **risques** : un module de suivi installé dans l'application, qui observe chaque utilisateur et rapproche ses écrans de l'historique des abonnés, avec des données conservées par la régie : CINÉMAS ALVERDAN ne maîtriserait plus ni les données, ni leur durée, ni leurs usages ; des publicités pour des automobiles ou des opérateurs dans l'application de réservation dégraderaient l'expérience que « Écrans 2030 » veut améliorer ; l'image d'une entreprise familiale ancrée dans ses villes en souffrirait ;
- les **conditions** qui la rendraient acceptable : des publicités **contextuelles** (liées au film ou au cinéma choisi, restaurants du quartier), sans profil individuel ni rapprochement avec l'historique des abonnés ; à défaut, un ciblage seulement pour les utilisateurs qui y ont **consenti** au préalable, librement et en connaissance de cause, avec un retrait aussi simple que l'accord ; aucune conservation des données par la régie au-delà de la diffusion, un contrat qui l'encadre et une durée limitée ; des annonceurs choisis, un volume limité ; un avis du responsable des données et la mise à jour du registre avant tout lancement ;
- sinon, refuser : 150 k€ garantis ne compensent pas une perte de confiance.

Conclusion : valoriser d'abord les données en interne, une fois nettoyées (recommandations de films aux abonnés, programmation), et n'envisager une monétisation externe que sous forme agrégée ou consentie.

**Réponses tolérées**
- Cycle de vie présenté en sept étapes (collecte, stockage, traitement, partage, archivage, destruction…), s'il est appliqué aux faits.
- Manquements différents (exactitude des quatre fichiers non rapprochés, photo conservée après la résiliation), s'ils sont rattachés à un principe de l'annexe 2.6.
- Refus pur et simple de la proposition d'AUDIVANE Médias, s'il est motivé.
- Acceptation d'un partenariat agrégé avec MORLAVINE Films contre rémunération, si aucune donnée nominative n'est transmise.
- Mention du registre des traitements, de la protection des données dès la conception, ou de la désignation d'un délégué à la protection des données, en principe.

**Erreurs fréquentes**
- *Stockage et archivage confondus* — garder les anciens abonnés dans les fichiers en service n'est pas archiver.
- *Analyse juridique du RGPD* (`JUR-T07`) — bases légales, droits des personnes en détail, sanctions : non attendus ; la question porte sur les principes et sur la décision.
- *Monétisation acceptée sans regard critique* — « 226 k€ sans dépense » ; ou refusée sans examen de la valeur d'usage.
- *Valeur des données calculée* — aucun calcul de valeur n'est demandé.
- *Droit de la consommation mobilisé* — hors attente.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données, durées de conservation, purge, archivage | définitions | F07 § 8.4 | notion de cours |
| Valeur et monétisation des données (approche critique) | méthode | F07 § 8.6 ; annexe 2.6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : finalités déterminées, traitement ultérieur compatible, minimisation, exactitude, conservation limitée, sécurité, consentement, opposition à la prospection, registre des traitements, en principe | principe donné en annexe 2.6 | `rgpd` / F15 § 2 et 4 | applicable depuis le 25/05/2018 |

---

### 2.5 – Le coût des bornes et le contrôle de gestion du système d'information (3 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », coût complet annuel par addition de sommes rondes et coûts cachés ; `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », centres de responsabilité, imputation des coûts du SI par inducteurs, en principe. Limites : aucune analyse d'écarts, aucun calcul actualisé, aucun retour sur investissement chiffré, aucune écriture ; le calcul des coûts de revient relève de l'UE 3.

**Annexes mobilisées** : annexe 2.5 (parc, coûts suivis, coûts cachés, ventes par borne, budget unique du SI, projet d'extension, positions) ; annexe 2.3 D (10 % des billets vendus sur borne, 50 % en ligne ou sur borne le samedi soir) ; annexe 2.6 (coût complet, centres de responsabilité, imputation et inducteurs) ; annexe 1.1 (dépenses du SI de 2,3 M€, 60 % des billets en ligne ou sur borne visés en 2030, GUICHÈNE reliée aux bornes).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Coût complet défini ; coûts suivis : 200 k€ par an, dont l'achat ramené à 80 k€ par an | 0,5 |
| a-2 | Coûts cachés : 40 k€ chiffrés (30 + 10), soit 240 k€ par an et 6 k€ par borne ; coûts non chiffrés (ventes perdues, temps des projectionnistes) | 0,5 |
| a-3 | Ce qu'il faut prendre en compte avant l'extension (usage par borne, cinémas plus petits, GUICHÈNE et l'application, coûts cachés) et avis motivé | 0,5 |
| b-1 | Centres de responsabilité : DSI centre de coûts ou de services, cinémas centres de profit (ou de coûts, si le choix est justifié) | 0,5 |
| b-2 | Imputation des coûts du SI par inducteurs (bornes, billets vendus, postes, demandes de support), coûts propres au siège non imputés ; intérêt et réponse à M. LESTOURNEL | 0,5 |
| b-3 | Indicateur du coût de la vente sur borne complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*2.5 a) – Le coût complet des quarante bornes et le projet d'extension*

**Le coût complet** (0,5 pt) d'un équipement réunit ses coûts directs, ses coûts indirects et ses coûts cachés, qui ne figurent dans aucun budget (annexe 2.6 ; F09 § 2 et 3.1). C'est la logique du coût total de possession, ramenée ici à une année.

| Composante | Poste | k€ par an |
|---|---|---|
| Coûts suivis | achat (400 k€ sur cinq ans) | 80 |
| | logiciel des bornes | 40 |
| | maintenance du fabricant | 30 |
| | papier, terminaux de paiement | 20 |
| | connexion | 10 |
| | support de la DSI | 20 |
| | **sous-total** | **200** |
| Coûts cachés chiffrés (0,5 pt) | temps des agents d'accueil (environ 2 000 heures) | 30 |
| | caisses ouvertes en plus pendant les pannes | 10 |
| | **sous-total** | **40** |
| **Coût complet** | | **240 k€ par an** |

Soit **6 k€ par borne et par an**, ou 24 k€ par cinéma équipé de quatre bornes, et environ **0,40 € par billet** vendu sur borne (240 k€ pour environ 620 000 billets). Les coûts cachés chiffrés ajoutent un cinquième aux coûts suivis, et d'autres ne sont pas chiffrés : les ventes perdues quand des spectateurs repartent pendant une panne un soir d'affluence, le temps des projectionnistes-techniciens qui redémarrent les bornes, et l'image donnée par une borne en panne. Les 200 k€ suivis représentent moins d'un dixième des 2,3 M€ du système d'information, mais ils sont aujourd'hui invisibles pour les cinémas.

**Avant d'équiper les huit autres cinémas** (0,5 pt) :
- **l'usage réel** : les ventes par borne vont de 5 000 à 30 000 billets par an ; les huit cinémas restants, plus petits, vendraient sans doute peu par borne : quatre bornes par cinéma n'y sont pas justifiées d'office ; au même coût complet par borne, 32 bornes coûteraient près de 200 k€ par an (32 × 6 = 192 k€), pour moins de billets, donc un coût par billet plus élevé ;
- **les coûts cachés** croissent avec le parc : aide des agents d'accueil, pannes les soirs d'affluence, support de la DSI (déjà 20 k€ par an pour quarante bornes), redémarrages par les projectionnistes-techniciens, non comptés (annexe 2.5 B) ;
- **la cohérence avec « Écrans 2030 » et GUICHÈNE** : l'objectif de 60 % des billets vendus en ligne ou sur borne peut être atteint en partie par l'application et le billet sur téléphone, qui ne demandent pas de matériel dans le cinéma ; les bornes devront en outre être reliées à GUICHÈNE en 2028, adaptation dont le coût n'est pas connu ;
- **l'affluence** : les bornes sont utiles là où les files se forment (le samedi soir, la moitié des billets sont vendus en ligne ou sur borne).

**Avis** : ne pas décider l'extension en bloc. Mesurer d'abord l'usage et le coût complet par borne et par cinéma ; attendre la mise en service de GUICHÈNE pour choisir des bornes compatibles ; équiper d'abord les cinémas où les files sont les plus longues, avec deux bornes plutôt que quatre, et reporter des bornes peu utilisées vers ces cinémas ; pousser en parallèle la vente dans l'application.

*2.5 b) – Le contrôle de gestion du système d'information*

**Les centres de responsabilité** (0,5 pt) :
- la **DSI** est un **centre de coûts** (son responsable répond du coût des services qu'elle maîtrise : support, infrastructures, contrats des éditeurs et des fabricants) ; elle peut devenir un **centre de services**, qui « facture » ses services aux cinémas au coût complet ;
- chaque **cinéma** peut être érigé en **centre de profit** : son directeur répondrait de ses recettes (billetterie, confiserie, privatisations) et de ses coûts, avec la limite que la programmation (films, salles, horaires) est décidée au siège (annexe 2.1 A) ; il doit voir aussi les coûts du système d'information qu'il consomme et sur lesquels il agit (nombre de bornes et de postes, usage du support) ;
- le **siège** garde les coûts communs qu'aucun cinéma ne commande (comptabilité, paie, sécurité, projets du réseau).

**L'imputation** (0,5 pt avec l'intérêt) : les coûts du SI sont imputés aux cinémas au moyen d'**inducteurs** simples et compris :

| Coût du SI | Inducteur |
|---|---|
| bornes (achat, logiciel, maintenance, consommables) | nombre de bornes, ou billets vendus sur borne |
| billetterie (demain, GUICHÈNE) | billets vendus |
| postes de travail et terminaux de caisse | nombre de postes et de terminaux |
| support de la DSI | nombre de demandes de support |
| applications et projets communs du siège | non imputés, ou répartis par une clé simple (nombre de spectateurs) |

**L'intérêt** : rendre visibles des coûts aujourd'hui « gratuits » pour les cinémas (« les bornes ne coûtent rien à mon cinéma », dit M. PORVELLEC) et responsabiliser leurs demandes ; répondre à M. MAUGENDRE sur le coût d'un billet vendu selon le canal ; éclairer la décision d'extension des bornes et les arbitrages du comité de direction. **Réponse à M. LESTOURNEL** : l'imputation n'est pas une facturation détaillée ; elle se fait une fois par trimestre ou par an, sur des inducteurs tirés automatiquement des outils (nombre de bornes, billets vendus, demandes de support), sans écriture ni négociation, et ne porte que sur les coûts que les cinémas peuvent influencer ; elle protège aussi la DSI, en montrant d'où viennent ses coûts. Aucune analyse d'écarts n'est nécessaire.

**Un indicateur** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Coût complet de la vente sur borne par billet | (coûts suivis des bornes + coûts cachés estimés) / billets vendus sur borne, par cinéma et pour le réseau | budget du SI (coûts imputés aux bornes), estimations des directeurs de cinéma (temps d'accueil, caisses ouvertes), billets par canal de la billetterie | trimestrielle | maintenu sous 0,40 € malgré une éventuelle extension, puis 0,35 € en 2030, à mesure que la vente sur borne progresse vers l'objectif de 60 % en ligne ou sur borne | financier |

Un indicateur du taux d'occupation des séances (billets valides / fauteuils offerts, billetterie, hebdomadaire, environ 20 % en 2030 pour 7 millions de spectateurs à offre égale, axe client ou processus) peut compléter le pilotage (valorisé, non exigé).

**Réponses tolérées**
- Coût complet présenté sur cinq ans (1 200 k€), s'il est ramené à l'année ou si le raisonnement reste juste.
- Coûts cachés non chiffrés seulement cités, si les 40 k€ chiffrés sont retenus.
- Avis favorable à une extension limitée et progressive, ou défavorable, s'il est motivé par l'usage, le coût par billet et GUICHÈNE.
- DSI présentée comme centre de services d'emblée, avec une refacturation au coût complet.
- Cinéma traité en centre de coûts, si le choix est justifié par la programmation et les tarifs décidés au siège.
- Indicateur de coût par borne (coût complet / nombre de bornes) ou de part des billets vendus sur borne, s'il porte ses cinq champs.

**Erreurs fréquentes**
- *Coût complet limité au prix d'achat* (`ET-33`) — 400 k€ présentés comme le coût des bornes.
- *Calcul actualisé ou retour sur investissement chiffré* — non demandés.
- *Analyse d'écarts ou procédure budgétaire détaillée* — hors programme de l'UE 5.
- *Imputation détaillée transformée en facturation ligne à ligne* — elle donnerait raison à M. LESTOURNEL.
- *Indicateur sans cible ni source* (`ET-18`, `JUR-A02`).
- *Coût de revient d'un billet calculé selon une méthode de comptabilité de gestion* — relève de l'UE 3.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Coût complet, coûts cachés, coût total de possession | définitions et méthode | F09 § 2 et 3.1 ; annexe 2.6 | notion de cours |
| Centres de coûts, de services, de profit ; imputation par inducteurs | définitions | F09 § 2 ; annexe 2.6 | notion de cours |
| Indicateur à cinq champs | méthode | F09 § 4 ; F08 § 3 | notion de cours |

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DES CINÉMAS (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la projection numérique | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ; `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 La panne du 23 octobre 2027 et les référentiels de maîtrise des risques | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3,5 |
| 3.3 La politique de cybersécurité et l'architecture de confiance des cinémas | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 4 |
| 3.4 Une gouvernance du système d'information orientée RSE et ses indicateurs | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre plus responsable le système d'information des cinémas** |  | **13** |

Répartition indicative : connaissances (audit du SI, analyse d'impact sur l'activité, nature des référentiels, politique de sécurité, Zero Trust : items 3.1 a-1, 3.2 a-1, 3.2 b-3, 3.3 a-3 et 3.3 b-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – L'audit de la projection numérique (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » ; `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ». Limites : aucune norme technique de la projection ; aucune écriture, aucune règle comptable, aucun audit légal ; ni audit des licences, ni audit des recettes, ni fiches de constat détaillées.

**Annexes mobilisées** : annexe 3.1 (demande du comité stratégique, mission, constats de la prise de connaissance) et annexe 1.1 (150 salles, treize cinémas historiques et cinq rachetés, environ 250 000 séances, organigramme, comité stratégique).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations) ; objectifs déclinés en performance, conformité et gouvernance, appliqués à la projection ; périmètre (dix-huit cinémas, 150 serveurs, chaîne des films et des clés, maintenance, accès) | 0,5 |
| a-2 | Démarche en étapes (cadrage et lettre de mission, prise de connaissance, analyse des risques, programme de travail, travaux dans les cinémas, restitution, suivi), livrables et échéancier tenus entre décembre 2027 et avril 2028 ; adaptation à une équipe sans spécialiste de la projection | 0,5 |
| b-1 | Diagnostic de trois constats prioritaires, chacun avec son risque, sa recommandation, sa priorité et son échéance, appuyés sur les chiffres de l'annexe | 0,5 |
| b-2 | Note de synthèse adressée au comité stratégique, bornée à 15 lignes, hiérarchisée : appréciation globale, constats prioritaires et recommandations, suite de la mission | 0,5 |

**Réponse attendue**

*3.1 a) – Objectifs, périmètre et démarche de la mission*

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel ou de critères définis à l'avance (règles internes, contrats, bonnes pratiques), la gouvernance, la performance, la sécurité et la conformité d'une partie du SI, et qui formule des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne**, demandé par le comité stratégique et conduit par un service rattaché à la présidente, ce qui en garantit l'indépendance vis-à-vis de l'exploitation et de la DSI.

**Objectifs** (a-1) :
- *Performance* : la projection rend-elle le service attendu ? Taux de séances annulées et leurs causes (300 séances en 2026, dont 120 faute de clé et 180 après une panne), délais d'intervention (30 heures en moyenne), coût de la maintenance (environ 180 k€ en 2026) au regard du service obtenu, âge et homogénéité du parc.
- *Conformité* : la projection respecte-t-elle les règles et les engagements qui s'imposent à elle ? Contrat de maintenance (contenu, exécution, contrôle des factures), demandes des distributeurs sur les disques et les clés de diffusion, règles de sécurité de base (mots de passe, mises à jour, accès du prestataire). Comme il n'existe presque aucune règle écrite, les critères sont à faire valider par le comité stratégique dans la lettre de mission.
- *Gouvernance* : qui décide, qui exécute, qui contrôle ? Aucun responsable au siège, des achats décidés par chaque directeur de cinéma, une frontière floue entre la DSI et l'exploitation.

**Périmètre** (a-1) : les dix-huit cinémas, historiques et rachetés ; les 150 serveurs de projection et leur environnement (projecteurs pour les pannes) ; le processus de bout en bout, de la réception des fichiers des films et des clés de diffusion à la fin de l'exploitation du film (renvoi ou effacement des disques) ; la maintenance (SCÉNOVALD Maintenance et les dépannages des cinémas rachetés) ; les accès aux serveurs. Hors périmètre : la programmation des films, les recettes et les déclarations aux distributeurs.

**Démarche** (a-2) :

| Étape | Contenu appliqué | Livrable | Échéance |
|---|---|---|---|
| Cadrage | demande du comité du 28 septembre 2027 traduite en lettre de mission : objectifs, périmètre, critères, équipe, calendrier ; à compléter à la séance du 13 décembre par la validation des critères et par l'appui d'une compétence de la projection (un projectionniste-technicien expérimenté d'un autre cinéma que celui audité, ou un expert extérieur) et de la RSSI pour les accès | lettre de mission | octobre 2027 (à formaliser si elle n'existe pas), complétée le 13 décembre 2027 |
| Prise de connaissance | entretiens au siège et dans six cinémas, contrat de maintenance, factures (fait) | note de synthèse des premiers constats | 13 décembre 2027 |
| Analyse des risques | risques par étape du processus (réception, chargement des clés, projection, maintenance, accès, fin d'exploitation), classés par probabilité et gravité | cartographie des risques | décembre 2027 |
| Programme de travail | points de contrôle : inventaire, suivi des clés, exécution du contrat, mots de passe et mises à jour, sort des disques ; nature des diligences : entretiens, revue documentaire, observation en cabine, sondage sur les séances annulées et sur les serveurs | programme de travail | janvier 2028 |
| Travaux dans les cinémas | visite d'un échantillon de cinémas, dont des cinémas rachetés, les jours d'affluence compris | dossier de travail, constats validés avec les cinémas | janvier à mars 2028 |
| Restitution et suivi | rapport et plan d'action (responsable, échéance), audit de suivi | rapport, plan d'action | avril 2028, puis fin 2028 |

L'équipe, venue de la comptabilité et du contrôle de gestion, sait sonder et rapprocher (factures, séances annulées, contrat), mais ne peut pas juger seule une situation technique : l'appui d'une compétence de la projection est une condition de réussite, à choisir pour ne pas auditer son propre cinéma.

*3.1 b) – Le diagnostic et la note de synthèse*

**Le diagnostic** (b-1) :

| Constat | Risque | Recommandation | Priorité | Échéance |
|---|---|---|---|---|
| **Personne ne pilote la projection** : aucun responsable au siège, aucun inventaire des 150 serveurs (trois fabricants, sept versions), achats décidés par chaque directeur de cinéma (deux serveurs achetés en 2026 sans le siège) | pannes répétées faute de renouvellement planifié, dépenses et choix incohérents, aucune décision possible sur des faits | désigner un responsable de la projection au siège, rattaché à l'exploitation et travaillant avec la DSI ; tenir un inventaire commun ; décider les achats de serveurs au siège | 1 | premier trimestre 2028 |
| **Un service dégradé et mal suivi** : 300 séances annulées en 2026 et environ 7 500 spectateurs remboursés ou replacés, dont 40 séances aux heures de pointe ; 80 des 120 clés manquantes étaient arrivées mais non chargées ; intervention en 30 heures, contrat sans délai, sans indicateur ni rapport, factures payées sur le seul visa du directeur | séances perdues aux moments qui comptent, image auprès des spectateurs et des distributeurs, coût de maintenance payé sans contrepartie mesurée | procédure commune de réception et de chargement des clés (adresse commune, liste des clés attendues, vérification deux jours avant la première séance) ; contrat de maintenance unique pour les dix-huit cinémas avec délais d'intervention, y compris le week-end, rapport mensuel et indicateurs ; contrôle des factures par le responsable de la projection | 1 | deuxième trimestre 2028 |
| **Une sécurité et des engagements non tenus** : 10 serveurs sur 30 examinés gardent le mot de passe d'origine ; 45 serveurs sans mise à jour depuis plus de trois ans ; disques de films sortis depuis plus de six mois en cabine dans quatre cinémas sur six | prise de contrôle d'un serveur et séances bloquées ; copie d'un film non sorti ou encore exploité ; perte de confiance des distributeurs | changer tout de suite les mots de passe d'origine ; plan de mises à jour suivi par le responsable de la projection ; renvoi ou effacement des disques à la fin de l'exploitation, tracé | 1 pour les mots de passe, 2 pour le reste | janvier 2028, puis deuxième trimestre 2028 |

**La note de synthèse** (b-2) :

<!-- note -->
À : comité stratégique, séance du 13 décembre 2027. Objet : audit de la projection numérique, premiers constats.
Appréciation : la projection fonctionne, mais elle n'est ni pilotée, ni suivie, ni protégée.
1. Gouvernance : aucun responsable au siège, aucun inventaire des 150 serveurs, achats décidés par chaque cinéma. Nommer un responsable de la projection et tenir un inventaire commun (1er trimestre 2028).
2. Performance : 300 séances annulées en 2026, 7 500 spectateurs touchés, dont 40 séances aux heures de pointe ; deux clés manquantes sur trois étaient arrivées mais non chargées ; dépannage en 30 heures, contrat sans engagement. Procédure commune des clés, contrat unique avec délais et rapports (2e trimestre 2028).
3. Sécurité et engagements : un tiers des serveurs examinés gardent le mot de passe d'origine, 45 serveurs sans mise à jour depuis trois ans, disques de films non rendus. Changer les mots de passe en janvier, planifier les mises à jour, renvoyer ou effacer les disques.
Suite : travaux dans les cinémas de janvier à mars 2028, avec l'appui d'un projectionniste d'un autre cinéma ; rapport en avril 2028.
<!-- /note -->

**Réponses tolérées**
- Objectifs ou critères formulés autrement (disponibilité, sécurité, efficience), si la performance, la conformité et la gouvernance sont toutes trois couvertes et appliquées à la projection.
- Démarche en cinq à sept étapes, ou appui d'un prestataire extérieur spécialisé, si le défaut de compétence de l'équipe est traité et l'échéance d'avril 2028 tenue.
- Autre choix de constats prioritaires : l'âge du parc (60 serveurs installés entre 2012 et 2016) ; les cinémas rachetés sans contrat de maintenance ; le partage flou des rôles entre la DSI et l'exploitation, présenté comme un constat distinct.
- Note légèrement plus longue, si elle reste hiérarchisée, adressée au comité et sans dépasser nettement 15 lignes.

**Erreurs fréquentes**
- *Méthodologie sans périmètre, sans livrables ou sans échéancier* (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers les recettes et les écritures (`ET-34`).
- *Constat sans risque ni recommandation*, ou recommandations non hiérarchisées et sans échéance (`JUR-T03`).
- *Note de synthèse qui recopie l'annexe*, sans appréciation globale ni destinataire (`JUR-S07`).
- *Taux d'annulation jugé négligeable (une pour mille) sans voir sa concentration aux heures de pointe ni que deux tiers des clés manquantes étaient arrivées* (`JUR-T08`).
- *Exposé technique des normes de la projection numérique* — non attendu (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche, livrables, échéancier | F10 § 1.1 et § 1.2 | notion de cours |
| Diagnostic et note de synthèse | constat, risque, recommandation, priorité, échéance ; note bornée et hiérarchisée | F10 § 1.2 et § 5 | notion de cours |

---

### 3.2 – La panne du 23 octobre 2027 et les référentiels de maîtrise des risques (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. ». Limites : aucune écriture, aucune règle comptable, aucun audit légal ; aucun plan de continuité détaillé ni aucune durée maximale d'interruption à chiffrer ; aucune démarche de certification ; aucune analyse des clauses du futur contrat de la billetterie unique.

**Annexes mobilisées** : annexe 3.2 (récit de la panne, note du directeur administratif et financier), annexe 3.5 (ISO/IEC 27001:2022, ISO 22301:2019, COBIT 2019, RGPD) et annexe 1.1 (billetterie de 54 M€, 35 % des billets vendus en ligne ou sur borne, quatre logiciels de billetterie, projet GUICHÈNE, dépenses du SI de 2,3 M€).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (processus critiques, impacts d'une interruption dans le temps, durée tolérable, priorités) ; processus touchés le 23 octobre (vente en ligne et en caisse, contrôle d'accès, gestion des places, relation avec les spectateurs, rapprochement et clôture) | 0,5 |
| a-2 | Continuité de service : un seul serveur, un prestataire absent le week-end, aucun mode dégradé ni procédure, des places bloquées et un contrôle d'accès impossible, une indisponibilité qui touche les dix-huit cinémas | 0,5 |
| a-3 | États financiers : recettes perdues et pertes directes (environ 160 k€ de sommes données), remboursements qui ne sont pas des pertes, invitations qui réduisent des recettes futures, écarts de rapprochement et clôture retardée qui atteignent l'exhaustivité et l'exactitude des ventes et de la trésorerie | 0,5 |
| a-4 | Ce que change GUICHÈNE (concentration de tous les canaux, de la caisse comprise, sur une seule application ; objectif de 60 % en ligne ou sur borne) ; conclusion : la vente est le processus critique, les jours de pointe la période critique, et une analyse d'impact est à mener avant le déploiement | 0,5 |
| b-1 | ISO 22301:2019 : norme d'exigences de la continuité d'activité ; apport appliqué (analyse d'impact, stratégie de continuité de la vente, exercices) | 0,5 |
| b-2 | ISO/IEC 27001:2022 : norme d'exigences de la sécurité de l'information ; apport appliqué (disponibilité et intégrité des ventes, appréciation des risques, mesures sur les fournisseurs) | 0,5 |
| b-3 | COBIT 2019 (référentiel de gouvernance) ou le RGPD (texte réglementaire) avec son apport appliqué ; nature des référentiels distinguée (norme, référentiel, texte, et non solution) | 0,5 |

**Réponse attendue**

*3.2 a) – L'impact de la panne*

L'**analyse d'impact sur l'activité** (en anglais *business impact analysis*) identifie les processus critiques d'une organisation et mesure, dans le temps, les conséquences de leur interruption (financières, commerciales, d'image, réglementaires) ; elle en déduit la durée d'interruption tolérable de chaque processus et les priorités de reprise, qui fondent ensuite le plan de continuité (F12 § 4). CINÉMAS ALVERDAN n'en a jamais réalisé (annexe 3.2 B).

**Impact sur les processus** (a-1) :
- *Vente* : la vente en ligne s'arrête de 14 h à 18 h, au moment où elle devait porter l'essentiel de la journée (25 000 billets déjà vendus à 14 h, 60 000 spectateurs attendus) ; la vente en caisse, débordée, laisse repartir des familles après plus d'une heure d'attente.
- *Gestion des places* : les places des paniers interrompus restent bloquées ; 35 séances sont affichées complètes alors qu'environ la moitié des fauteuils restent vides : la panne d'un canal fausse l'état des autres.
- *Contrôle d'accès* : les billets électroniques ne s'affichent plus ; les équipes laissent entrer sur capture d'écran ou courriel, sans contrôle ; 200 places sont vendues deux fois.
- *Relation avec les spectateurs* : 2 000 invitations, environ 500 remboursements à traiter, une note de l'application tombée de 4,3 à 2,6 sur 5, un écho dans la presse régionale, au moment où « Écrans 2030 » veut reconquérir des spectateurs.
- *Fonctions support* : deux personnes de la comptabilité mobilisées deux semaines ; clôture d'octobre retardée d'une semaine.

**Impact sur la continuité de service** (a-2) : la panne révèle une chaîne sans redondance ni secours. Un seul serveur, loué par l'agence, sans capacité supplémentaire pour un pic connu à l'avance ; un prestataire qui n'intervient qu'en semaine, aux heures de bureau, joint par hasard après deux heures et demie ; aucune procédure de mode dégradé dans les cinémas (vente en caisse prioritaire, libération des places bloquées, contrôle des billets sur une liste des ventes) ; personne au siège chargé de la crise ni de la communication aux spectateurs. Comme le site est relié aux quatre billetteries, une seule défaillance touche les dix-huit cinémas.

**Impact sur les états financiers** (a-3), en principe et sans écriture :
- *Recettes* : 100 k€ de recettes de billetterie perdues (520 k€ attendus, 420 k€ réalisés), dont environ la moitié serait revenue aux distributeurs, et 30 k€ de confiserie ; s'y ajoutent 10 k€ de renforts et 20 k€ d'invitations, qui réduiront des recettes futures. Les pertes directes s'élèvent à environ **160 k€** pour quatre heures, soit l'ordre de 7 % des dépenses annuelles du SI (2,3 M€) ; l'atteinte à l'image et aux abonnements futurs n'est pas chiffrée.
- *Remboursements* : les 15 k€ de paiements débités sans billet ne sont pas une perte supplémentaire : ce sont des sommes encaissées sans vente, à rendre ; tant qu'ils ne sont pas remboursés, ce sont des dettes envers les spectateurs et non des recettes.
- *Fiabilité des comptes* : les ventes du site, les paiements reçus et les ventes des billetteries ne concordent plus (paiements sans billet, places vendues deux fois, entrées sans contrôle) ; l'**exhaustivité** et l'**exactitude** des recettes et de la trésorerie d'octobre sont atteintes, le rapprochement manuel retarde la clôture d'une semaine et laisse environ 5 k€ d'écarts inexpliqués. Un risque du SI devient ainsi un risque sur la fiabilité des comptes, sur les recettes et sur les sommes reversées aux distributeurs (F10 § 4).

**Ce que change la billetterie unique** (a-4) : en 2028, GUICHÈNE portera toutes les ventes des dix-huit cinémas, en caisse comme sur borne, sur le site et sur l'application ; une panne du même ordre n'arrêterait plus seulement la vente en ligne, mais toute la vente du réseau, la caisse n'ayant qu'un mode de secours limité. Avec 60 % des billets vendus en ligne ou sur borne en 2030, l'impact d'une heure d'interruption grandit encore. Conclusion : la vente, tous canaux confondus, est le processus le plus critique, et les mercredis de sortie et les samedis en sont les périodes critiques ; une analyse d'impact doit être conduite avant le déploiement de GUICHÈNE pour fixer la durée d'interruption tolérable, les modes dégradés et les exigences à porter dans le projet.

*3.2 b) – Trois référentiels pour maîtriser ces risques*

Une **norme** fixe des exigences publiées par un organisme de normalisation, qui peuvent faire l'objet d'une reconnaissance formelle ; un **référentiel de bonnes pratiques** est un cadre que l'on adapte ; un **texte réglementaire** s'impose ; aucun n'est une **solution** technique (F02 § 1 ; F12 § 2).

| Référentiel | Nature | Ce qu'il apporterait à CINÉMAS ALVERDAN, en principe |
|---|---|---|
| **ISO 22301:2019** (b-1) | norme d'exigences d'un système de management de la continuité d'activité | une démarche structurée : analyse d'impact sur l'activité (la vente un samedi, la projection), stratégies de continuité (capacité doublée, mode dégradé des caisses, libération des places), plans écrits, exercices avant les grandes sorties, amélioration après chaque incident ; utile pour préparer GUICHÈNE, sans viser une reconnaissance formelle |
| **ISO/IEC 27001:2022** (b-2) | norme d'exigences d'un système de management de la sécurité de l'information | une appréciation des risques sur la disponibilité et l'intégrité des ventes et des paiements, et le choix de mesures dans l'annexe A, dont la sécurité dans les relations avec les fournisseurs (l'agence, le prestataire de paiement, l'éditeur de GUICHÈNE) et la gestion des incidents |
| **COBIT 2019** (b-3) | référentiel de gouvernance et de management du SI (ISACA) | qui décide et qui rend compte : niveaux de service attendus des prestataires, gestion des incidents et de la continuité (domaine délivrer, servir et soutenir), suivi par des indicateurs ; il comble l'absence de responsable au siège révélée par la panne |

Le **RGPD** est accepté comme troisième réponse (b-3) : texte réglementaire, il rappelle que les comptes des spectateurs et leurs paiements sont des données personnelles à protéger ; une indisponibilité ou une altération de ces données est une violation de données à consigner dans le registre, et à notifier à l'autorité de contrôle si elle présente un risque pour les personnes.

**Réponses tolérées**
- Analyse d'impact présentée sous le sigle BIA, ou analyse des processus présentée par canal de vente, si les trois impacts demandés sont traités.
- Pertes additionnées à 175 k€ en comptant les remboursements, si le candidat précise ensuite que ces 15 k€ sont restitués et non perdus ; pertes nettes de la part des distributeurs (environ 50 k€ de billetterie), si le raisonnement est expliqué.
- Autres référentiels justes : EBIOS Risk Manager, version 1.5 (2024), méthode d'analyse des risques, pour construire les scénarios de défaillance de la vente ; ISO/IEC 27002:2022, guide des mesures ; NIST CSF 2.0, cadre organisé en six fonctions, dont la reprise.
- Tout ensemble de trois référentiels justes (ISO 22301:2019, ISO/IEC 27001:2022, COBIT 2019, RGPD, ou l'un des référentiels tolérés ci-dessus) : chacun vaut 0,5 point s'il est correctement qualifié (norme, référentiel, texte) et appliqué au cas ; l'absence d'ISO 22301 n'est pas pénalisée si la continuité de la vente apparaît dans l'apport de l'un des trois.
- Mention de la durée d'interruption tolérable sans chiffre, ou ordre de grandeur justifié par les quatre heures du 23 octobre, si aucun plan détaillé n'est développé.

**Erreurs fréquentes**
- *Impact réduit au coût de la panne*, sans les processus, la continuité ni la fiabilité des comptes (`JUR-T01`).
- *Remboursements comptés comme une perte*, ou *écritures comptables proposées* — hors sujet.
- *Plan de continuité détaillé avec des durées chiffrées*, non demandé (`JUR-T07`).
- *Norme, référentiel et solution confondus* (« installer ISO 27001 ») ; *COBIT présenté comme un référentiel de sécurité* (`ET-01`, `ET-11`, `JUR-G04`, `JUR-S06`).
- *Démarche de certification décrite* — non attendue.
- *Analyse des clauses du contrat de GUICHÈNE* — hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité | processus critiques, impacts dans le temps, durée tolérable | F12 § 4 | notion de cours |
| Impact des risques SI sur les états financiers | recettes, exhaustivité, exactitude, clôture | F10 § 4 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| COBIT 2019 | gouvernance et management du SI, cinq domaines | `cobit_2019` ; F02 § 3 | en vigueur |
| RGPD | violation de données, registre, notification | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |
| EBIOS Risk Manager | méthode d'analyse des risques (réponse tolérée) | `ebios_rm_1_5` ; F12 § 2 | en vigueur |

---

### 3.3 – La politique de cybersécurité et l'architecture de confiance des cinémas (4 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » ; `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) ». Limites : aucun paramétrage d'équipement, aucune expertise des réseaux, aucun essai technique de sécurité, aucune démarche de certification ; aucune norme de sécurité des paiements à nommer ; ni gestion détaillée des identités, ni plan de continuité.

**Annexes mobilisées** : annexe 3.3 (constats de la RSSI, échelle d'évaluation), annexe 3.1 (mots de passe d'origine, prestataire de projection), annexe 3.5 (ISO/IEC 27001:2022, RGPD) et annexe 1.1 (équipements d'un cinéma, objectif de sécuriser les ventes et les paiements, GUICHÈNE).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux risques formulés comme des événements redoutés, évalués avec l'échelle (probabilité et gravité justifiées par un fait, criticité) | 0,5 |
| a-2 | Troisième risque évalué ; hiérarchie qui en découle (risques prioritaires, risque à traiter) | 0,5 |
| a-3 | Politique de sécurité définie (document approuvé par la direction : objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle) ; deux principes justifiés par les risques | 0,5 |
| a-4 | Deux autres principes justifiés par un risque ou un constat ; l'organisation de la sécurité (RSSI rattachée à la direction, correspondants dans les cinémas, prestataires) est valorisée, qu'elle soit présentée comme un principe ou intégrée à l'un d'eux | 0,5 |
| b-1 | Architecture de confiance et Zero Trust présentés comme un cadre, et non un produit ; zones du réseau d'un cinéma selon la sensibilité | 0,5 |
| b-2 | Échanges autorisés entre zones, limités au nécessaire : Wi-Fi des spectateurs isolé, paiement et projection protégés, accès du prestataire par un point unique | 0,5 |
| b-3 | Authentification adaptée à chaque population (caissiers, prestataires, administrateurs, spectateurs), avec plusieurs facteurs pour les accès sensibles | 0,5 |
| b-4 | Ce qui est chiffré (paiements, connexions à distance, échanges avec le siège et la billetterie, Wi-Fi des bureaux, images et sauvegardes) | 0,5 |

**Réponse attendue**

*3.3 a) – Trois risques évalués et quatre principes*

**Trois risques** (a-1 et a-2), évalués avec l'échelle de l'annexe 3.3 B :

| Événement redouté | Probabilité | Gravité | Criticité |
|---|---|---|---|
| **Une attaque partie du Wi-Fi des spectateurs atteint les caisses, les paiements et les serveurs de projection d'un ou de plusieurs cinémas** | 3 : toutes les causes sont présentes (réseau unique, mot de passe du Wi-Fi affiché et inchangé depuis 2022), et une tentative a eu lieu en juillet 2027 | 3 : ventes et séances interrompues, données de paiement exposées ; le même schéma existe dans les dix-huit cinémas | **9, prioritaire** |
| **Les serveurs de projection des cinémas historiques sont bloqués ou détournés par un tiers qui utilise l'accès à distance du prestataire** | 2 : survenu chez un autre exploitant en 2026 ; une partie des causes est présente (compte unique connu de huit techniciens, aucune trace, mots de passe d'origine) | 3 : séances interrompues dans treize cinémas à la fois | **6, prioritaire** |
| **Des fraudeurs paient avec des cartes volées et des robots accaparent les billets des avant-premières** | 3 : survenu en 2027 (400 paiements frauduleux aboutis, 40 avant-premières visées, 600 spectateurs refoulés) | 2 : pertes de quelques milliers d'euros (environ 5 k€), confiance du prestataire de paiement entamée (menace sur ses frais), spectateurs déçus | **6, prioritaire** |

Les trois risques sont prioritaires ; le premier passe avant les autres parce qu'il touche à la fois la vente, le paiement et la projection, dans tous les cinémas.

**La politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité (confidentialité, intégrité, disponibilité et traçabilité), son périmètre, ses principes, l'organisation et les rôles, les règles et le dispositif de contrôle ; elle se décline en charte d'usage et en procédures (F12 § 1). Pour un cinéma, la **disponibilité** de la vente et de la projection, l'**intégrité** des ventes et la **confidentialité** des données de paiement passent au premier plan ; la **traçabilité** manque aujourd'hui partout (comptes partagés, accès du prestataire sans trace).

**Quatre principes**, déduits de l'analyse (a-3 et a-4) :
1. **Une politique unique, approuvée par la présidente, fondée sur les risques et portée par une organisation claire** : elle s'applique aux dix-huit cinémas, rachetés compris, et à tous les prestataires ; elle remplace les règles d'accès de 2023 appliquées inégalement et l'absence de règles dans les cinémas rachetés ; la RSSI, rattachée à la direction du numérique et des données et déchargée du support, la pilote avec un correspondant dans chaque cinéma ; elle est revue chaque année à partir des incidents.
2. **Cloisonner par niveau de sensibilité** : le paiement, la projection, les bureaux, la vidéoprotection, l'affichage et le Wi-Fi des spectateurs ne partagent plus le même réseau (risques 1 et 2).
3. **Des accès nominatifs, au moindre privilège et tracés** pour tous, caissiers, prestataires et administrateurs : plus de compte partagé aux caisses (annulations de 40 k€ que personne ne peut attribuer), plus de compte unique du prestataire, plus de mot de passe d'origine (risque 2, annexe 3.1).
4. **Protéger la vente en ligne et les spectateurs** : vérification renforcée des paiements, détection et freinage des robots, billets électroniques impossibles à dupliquer ; images de vidéoprotection limitées aux personnes habilitées et conservées une durée définie, toute violation de données consignée dans le registre et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle (risque 3, annexe 3.5).

*Organisation (développement du principe 1)* : la RSSI est rattachée à la direction du numérique et des données, et non au responsable de la DSI, pour garder son indépendance vis-à-vis de l'exploitation informatique ; elle est déchargée du support ; un correspondant sécurité est désigné dans chaque cinéma (directeur ou projectionniste-technicien) ; les équipes de caisse, renouvelées chaque année, sont sensibilisées à leur arrivée.

*3.3 b) – L'architecture de confiance d'un cinéma*

Une **architecture de confiance** organise le système pour qu'aucun accès ne soit accordé par défaut. Le modèle **Zero Trust** en donne le cadre : « ne jamais faire confiance, toujours vérifier » ; être branché sur le réseau du cinéma ne donne aucun droit ; chaque accès est authentifié, autorisé selon le besoin et tracé, et le réseau est découpé pour empêcher une attaque de passer d'un équipement à l'autre. Ce n'est pas un produit que l'on achète, mais une démarche progressive (F12 § 3) (b-1).

**Les zones et les échanges autorisés** (b-1 et b-2) :

| Zone | Équipements | Échanges autorisés |
|---|---|---|
| Vente et paiement | caisses, terminaux de paiement, bornes, serveur de billetterie (puis accès à GUICHÈNE) | vers la billetterie et le prestataire de paiement seulement ; aucun échange avec les autres zones du cinéma, sauf la consultation des ventes en lecture depuis les bureaux |
| Projection | serveurs de projection et projecteurs | réception des fichiers des films et des clés de diffusion par un poste de dépôt dédié ; accès du prestataire par un point d'accès unique, ouvert à la demande par la DSI, pour une durée limitée et tracé ; aucun accès depuis les bureaux ni le Wi-Fi |
| Bureaux | postes du directeur et de l'administration | applications du siège, messagerie et bureautique en ligne, consultation des ventes en lecture, par l'application de billetterie |
| Sûreté | enregistreurs de vidéoprotection | consultation depuis un seul poste désigné, par des personnes habilitées |
| Affichage | écrans d'affichage dynamique | réception des contenus programmés par le siège, rien d'autre |
| Spectateurs | Wi-Fi des spectateurs | accès à internet seulement, totalement séparé des autres zones |
| Administration | comptes et postes de la DSI | seule zone qui peut intervenir sur les autres, depuis des postes dédiés |

**L'authentification** (b-3) :
- *Caissiers* : un identifiant personnel par caissier, avec un moyen rapide adapté aux files d'attente (badge ou code personnel) ; annulations et remboursements validés par un responsable ; comptes créés et fermés à chaque arrivée et départ.
- *Prestataires* : un compte nominatif par technicien de SCÉNOVALD Maintenance, une authentification à plusieurs facteurs, un accès ouvert seulement pendant l'intervention et tracé ; mot de passe d'origine changé sur tous les serveurs.
- *Administrateurs* : comptes d'administration distincts des comptes courants, authentification à plusieurs facteurs, revue régulière des droits.
- *Spectateurs* : vérification renforcée du titulaire de la carte au paiement, vérification qu'un humain est à l'origine d'un achat pour les avant-premières, nombre de billets limité par compte, mots de passe plus robustes et seconde vérification proposée.

**Le chiffrement** (b-4) : les données de paiement, du terminal jusqu'au prestataire de paiement ; les connexions à distance (prestataire, DSI) ; les échanges entre chaque cinéma, le siège et la billetterie (GUICHÈNE comprise) ; le Wi-Fi des bureaux ; les images de vidéoprotection stockées et les sauvegardes. Les billets électroniques portent un code infalsifiable, contrôlé une seule fois à l'entrée.

**Réponses tolérées**
- Autres risques évalués de façon cohérente : fraude en caisse sous un identifiant partagé (probabilité 3, gravité 2, criticité 6) ; images de vidéoprotection divulguées à un tiers (probabilité 2 ou 3, gravité 2, criticité 4 ou 6) ; probabilité 3 pour l'accès du prestataire, si le candidat retient que toutes les causes sont présentes (criticité 9) ; gravité 3 pour la fraude au paiement, si le candidat retient la menace du prestataire de paiement.
- Fraude au paiement et achats par des robots évalués séparément (probabilité 3, gravité 2, criticité 6 chacun) ; gravité 2 pour l'attaque par le Wi-Fi, si le candidat la limite à un cinéma (criticité 6).
- Zones regroupées autrement (vidéoprotection et affichage dans une même zone technique ; bornes dans une zone propre), si le Wi-Fi des spectateurs est isolé et si le paiement et la projection sont protégés.
- Micro-segmentation, accès conditionnel, gestion des identités et des accès cités comme composantes de l'architecture, sans paramétrage.

**Erreurs fréquentes**
- *Risque formulé comme un manque* (« pas de politique de sécurité ») et non comme un événement redouté ; *évaluation qui ne suit pas l'échelle fournie* (`JUR-T08`).
- *PSSI confondue avec la charte informatique* ; *RSSI présentée comme une technicienne subordonnée au DSI* (`ET-27`, `ET-15`).
- *Zero Trust présenté comme un produit à acheter* (`ET-04`, `JUR-S03`).
- *Identification, authentification et autorisation confondues* ; authentification à plusieurs facteurs réduite à un mot de passe complexe (`ET-28`).
- *Paramétrage d'équipements, adresses réseau ou essais techniques* — non attendus (`JUR-T12`).
- *Analyse juridique de la revente de billets ou de la vidéoprotection* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CID et traçabilité, PSSI, RSSI | objectifs, contenu de la politique, rôles | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Architecture de confiance, Zero Trust | cadre, segmentation, authentification à plusieurs facteurs, chiffrement | F12 § 3 | notion de cours |
| RGPD | sécurité des données, durée de conservation, violation de données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – Une gouvernance du système d'information orientée RSE et ses indicateurs (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » ; `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun cadre de durabilité appliqué à la société ; aucun droit de la consommation ni de la concurrence ; aucun référentiel d'accessibilité à citer ; intérêt économique de la tarification dynamique non traité.

**Annexes mobilisées** : annexe 3.4 (note du directeur du patrimoine et des travaux, courrier de l'association CLAIRSÉANCE, commentaire de la présidente), annexe 3.5 (RGESN, loi REEN) et annexe 1.1 (comité de direction, objectif de − 20 % d'énergie, 400 postes et terminaux, bornes dans dix cinémas).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Instance définie (comité du numérique responsable : composition, rattachement au comité de direction, missions, place des spectateurs), intégrée à la gouvernance du SI | 0,5 |
| a-2 | Inclusion et accessibilité : propositions appuyées sur le courrier (application et bornes accessibles, essais avec les personnes concernées, caisse ouverte, mêmes offres et mêmes prix dans tous les canaux) | 0,5 |
| a-3 | Éthique de la tarification dynamique : transparence, équité (plafond, tarifs réduits maintenus), prix qui ne dépend pas de la personne, décision humaine, suivi des effets | 0,5 |
| a-4 | Sobriété distinguée de l'économie d'énergie : besoin questionné (écrans de façade, écrans des couloirs), extinction plutôt que veille, durée de vie des terminaux, écoconception ; levier du numérique sur le chauffage et la climatisation | 0,5 |
| b-1 | Deux indicateurs complets (formule, source, fréquence, cible, axe), dont un sur l'énergie | 0,5 |
| b-2 | Deux autres indicateurs complets, dont un sur la durée de vie ou la fin de vie des équipements | 0,5 |
| b-3 | Valeurs de départ tirées de l'annexe (1 600 MWh, deux heures sur seize, trois ans, réemploi inconnu) et cibles cohérentes avec « Écrans 2030 » ; mesure à créer (sous-compteurs, inventaire), sources réalistes | 0,5 |

**Réponse attendue**

*3.4 a) – Une gouvernance du SI orientée RSE*

Une gouvernance du système d'information **orientée RSE** intègre aux décisions sur le SI leurs effets sociaux (inclusion, accessibilité), éthiques (usage loyal des données et des algorithmes) et environnementaux (sobriété), avec une instance, des règles, des indicateurs et une place pour les parties prenantes ; elle ne se réduit pas à des gestes ajoutés après coup (F14 § 0 et § 3).

**L'instance** (a-1) : un **comité du numérique responsable**, présidé par le directeur (la directrice) du numérique et des données, rattaché au comité de direction, auquel il rend compte chaque trimestre, et au comité stratégique une fois par an. Membres : le responsable de la DSI, la directrice du marketing et de la relation avec les spectateurs, le directeur du patrimoine et des travaux, un directeur de cinéma historique et un directeur de cinéma racheté, la direction des ressources humaines pour la sensibilisation des équipes ; l'association CLAIRSÉANCE et des spectateurs sont invités deux fois par an. Missions : adopter une charte du numérique responsable ; valider les règles d'accessibilité et d'éthique des projets (GUICHÈNE, application, bornes, tarification) ; arbitrer les projets au regard de la sobriété (écrans de façade) ; suivre les indicateurs de la question b dans le tableau de bord du SI ; répondre aux parties prenantes, ce qui n'a pas été fait depuis mars 2027.

**Inclusion et accessibilité** (a-2) :
- Rendre l'application et les bornes accessibles : textes agrandissables et contrastés, compatibilité avec la lecture vocale des téléphones, parcours d'achat raccourci (huit écrans aujourd'hui), bornes accessibles à une personne en fauteuil roulant ; en faire une exigence du paramétrage de GUICHÈNE et des futures bornes, vérifiée par des essais avec des personnes malvoyantes et âgées.
- Garder un accueil humain : au moins une caisse ou un agent d'accueil disponible pendant les heures d'ouverture, et une aide aux bornes.
- Ne pas désavantager les spectateurs sans téléphone : mêmes offres dans tous les canaux (une part des billets des avant-premières vendue en caisse), écart de prix entre la caisse et le site justifié ou supprimé.

**Éthique de la tarification dynamique** (a-3) : si la société la retient, l'instance en fixe les règles avant le lancement :
- *transparence* : règles publiées, prix affiché et expliqué avant l'achat, dans tous les canaux ;
- *équité* : prix plafond pour chaque séance, tarifs réduits et tarifs des abonnés maintenus, baisses de prix aux heures creuses mises en avant ;
- *pas de prix personnalisé* : le prix dépend de la séance et de son remplissage, jamais du profil, de l'historique ou des données d'un spectateur ;
- *décision humaine* : l'outil automatique propose, des personnes désignées valident les règles et peuvent les suspendre ;
- *suivi des effets* : prix moyens payés par les familles et par catégorie de spectateurs, réclamations, revue par l'instance avec l'association.

**Sobriété numérique** (a-4) : la sobriété questionne d'abord le besoin, avant l'efficacité ; elle ne se réduit pas à économiser l'énergie (F14 § 3).
- *Questionner le besoin* : n'installer les trente écrans géants de façade que si l'instance juge leur utilité supérieure à leur impact, et les éteindre à la fermeture ; ne pas diffuser de bandes-annonces dans les couloirs quand aucune séance ne commence.
- *Éteindre plutôt que laisser en veille* : écrans calés sur les horaires d'ouverture (de 10 h à minuit au lieu de 9 h à 1 h) ; serveurs de projection et projecteurs éteints la nuit et dans les salles sans séance (environ 250 MWh de veille par an).
- *Faire durer les équipements* : renouveler les 400 terminaux et postes selon leur état et non tous les trois ans par lots, réemployer ou faire reconditionner par une filière tracée (loi REEN : limitation du renouvellement des terminaux).
- *Écoconcevoir l'application* : RGESN, dont un service utilisable sur des téléphones anciens, ce qui sert aussi l'inclusion.
- *Le numérique au service de l'objectif de − 20 %* (IT for green) : le chauffage, la ventilation et la climatisation pèsent 50 % de l'électricité ; transmettre la programmation des séances à la gestion technique des bâtiments pour ne chauffer et climatiser que les salles où une séance est prévue. Les équipements numériques hors projection ne pèsent qu'environ 8 % : le SI contribue à l'objectif surtout par ce levier.

*3.4 b) – Quatre indicateurs de l'impact environnemental du SI*

Un indicateur d'impact environnemental du SI mesure une grandeur physique liée au numérique (énergie, durée de vie, fin de vie), à partir d'une source fiable, et se compare à une valeur de départ et à une cible ; ici, la mesure est d'abord à construire, puisqu'aucun sous-compteur n'existe (F14 § 4).

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Énergie consommée par les équipements numériques hors projection** (b-1) | somme des consommations mesurées par les sous-compteurs des équipements numériques hors projection des dix-huit cinémas, en MWh | sous-compteurs à installer en 2028, relevés par la gestion technique des bâtiments | mensuelle | − 20 % en 2030 par rapport à la première année mesurée (environ 1 600 MWh estimés en 2026) | environnement |
| **Part des heures d'allumage des écrans d'affichage dynamique hors présence du public** (b-1) | heures d'allumage en dehors des heures d'ouverture au public / heures d'allumage totales × 100 | outil de diffusion des contenus des écrans | mensuelle | 0 % fin 2028 (deux heures sur seize, environ 13 %, en 2026) | environnement |
| **Durée de vie moyenne des terminaux de caisse et des postes de travail** (b-2) | somme des âges des équipements retirés du parc dans l'année / nombre d'équipements retirés | inventaire du parc tenu par la DSI | annuelle | au moins 5 ans en 2029 (3 ans en 2026) | environnement |
| **Taux de réemploi ou de reconditionnement des équipements retirés du parc** (b-2) | (équipements réemployés dans le réseau + équipements reconditionnés par une filière tracée) / équipements retirés du parc × 100 | registre des sorties du parc et justificatifs de la filière | semestrielle | au moins 80 % en 2029 (inconnu en 2026 : les terminaux repris par le fournisseur ne sont pas suivis) | environnement |

Les valeurs de départ (b-3) sont celles de l'annexe 3.4 : environ 1 600 MWh pour les équipements numériques hors projection (une estimation du bureau d'études, à remplacer par une mesure), écrans allumés deux heures sur seize hors présence du public, renouvellement tous les trois ans, devenir des terminaux inconnu. Faire passer la durée de vie de trois à cinq ans réduit d'environ 40 % le nombre de terminaux achetés chaque année (environ 80 au lieu d'environ 130), et donc l'impact de leur fabrication, sans calcul d'empreinte. Les indicateurs entrent dans le tableau de bord du SI suivi par le comité du numérique responsable.

**Réponses tolérées**
- Instance différente (comité RSE du SI présidé par la présidente, ou comité élargi à tous les sujets de RSE), si sa composition, son rattachement et ses missions sont précisés et si les parties prenantes y ont une place.
- Refus de la tarification dynamique pour des raisons éthiques, s'il est argumenté ; règles d'éthique formulées autrement, si transparence, équité et décision humaine y figurent.
- Autres indicateurs complets : part des serveurs de projection éteints la nuit ; énergie de veille de la projection (250 MWh en 2026, cible proche de zéro) ; score d'écoconception des pages du site ou de l'application ; part des achats de terminaux assortis de critères de durée de vie et de réparabilité ; part des salles dont le chauffage suit la programmation des séances (indicateur d'IT for green).
- Axe ESG « environnement » remplacé par un axe processus d'un tableau de bord prospectif, si l'indicateur reste environnemental.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou *Green IT, IT for green et sobriété confondus* (`ET-12`).
- *Empreinte du SI réduite à l'électricité*, sans la fabrication et la durée de vie des équipements (`ET-38`).
- *Indicateurs sans source ni cible*, ou génériques, sans lien avec les annexes (`ET-18`).
- *Indicateur d'efficacité énergétique d'un centre de données* proposé pour des cinémas qui n'en ont pas.
- *Analyse juridique de la tarification dynamique ou de l'accessibilité* — hors sujet ; *intérêt économique de la tarification* — non demandé.
- *Durabilité traitée comme un ajout marginal*, hors de la gouvernance du SI (`JUR-T11`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance SI orientée RSE | comité du numérique responsable, accessibilité, éthique, charte | F14 § 0 et § 3 | notion de cours |
| Green IT, IT for green, sobriété | distinction et application | F14 § 3 | notion de cours |
| Indicateurs d'impact du SI | énergie, durée de vie, réemploi et reconditionnement | F14 § 4 | notion de cours |
| Loi REEN | limitation du renouvellement des terminaux, écoconception | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | écoconception des services numériques, usage sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
