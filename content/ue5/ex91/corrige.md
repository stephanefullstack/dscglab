# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 91 — Dossier 1 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 0, veille ; § 2, chaîne de valeur et SI ; § 4, relations entre la DSI, la direction et les métiers), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 3, COBIT 2019 ; § 6, comitologie), F03 architecture (§ 1, urbanisation ; § 2, cartographies ; § 3, interopérabilité ; § 4, PGI), F04 contrats (§ 3, niveaux de service ; § 4, clauses ; § 6, risques de la relation), F06 connaissances (§ 1, tacite et explicite ; § 2.1, architecture fonctionnelle ; § 3, GED ; § 6, pièges), `glossaire.md` (veille technologique), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La veille technologique et l'impact des technologies sur le modèle de la coopérative | `1.1.d` Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques | 4 |
| 1.2 Les relations entre la DSI, la direction générale et les directions métiers | `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers | 3 |
| 1.3 Le processus de collecte et le rôle de l'architecture du système d'information | `1.3.f` Analyse des processus métiers et rôle des architectures SI dans leur rationalisation | 2,5 |
| 1.4 La négociation du renouvellement du contrat de maintenance du PGI | `1.4.d` Méthodologie de négociation contractuelle et analyse des risques | 1,5 |
| 1.5 Les outils de gestion des connaissances des techniciens-conseil | `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums | 2 |
| **Dossier 1 – Orienter le système d'information et sa gouvernance au service du projet coopératif** |  | **13** |

Répartition indicative : connaissances (veille technologique, modèle économique, enjeux des relations entre la DSI et les directions, processus métier et urbanisation, démarche de négociation, gestion des connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, 1.4 a-1 et 1.5 a-1, pour la part de définition qu'ils contiennent) ; analyse des annexes et recommandations environ 10 points, soit 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

Aucun droit coopératif, aucun droit des sociétés ni aucune réglementation agricole n'est attendu : les pouvoirs du conseil d'administration, la tacite reconduction du contrat et les règles de paiement des adhérents sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Le prix payé aux adhérents n'est jamais à calculer.

---

### 1.1 – La veille technologique et l'impact des technologies sur le modèle de la coopérative (4 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.d` « Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques ». Limite : « Ne pas se limiter à une veille passive : intégrer l'analyse prospective dans l'évaluation des opportunités SI. »

**Annexes mobilisées** : annexes 1.2 (note de la directrice générale, enquête auprès des adhérents, témoignages), 1.1 (activités et parts du chiffre d'affaires, organisation, « ORGELANDE 2032 ») et 1.7 (veille technologique, effets du système d'information sur la chaîne de valeur).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Veille technologique définie (active et prospective, tournée vers les décisions) et opposée à la veille passive et dispersée d'ORGELANDE ; cycle en étapes appliqué au cas (cibler à partir d'« ORGELANDE 2032 », collecter, analyser, diffuser, exploiter) | 0,5 |
| a-2 | Sources (formelles et de terrain, dont les itinérants et les adhérents) et outils (alertes, espace commun de fiches de veille, remontée depuis les tablettes) adaptés au cas | 0,5 |
| a-3 | Acteurs et rôles : commanditaire, animateur, référents par thème, capteurs du terrain, décideurs | 0,5 |
| a-4 | Diffusion jusqu'aux décisions : supports, rythme, destinataires (comité de direction, conseil d'administration), suite donnée et mémoire | 0,5 |
| b-1 | Agriculture de précision : effets sur les activités, les revenus et la relation avec l'adhérent, et orientation pour ORGELANDE (1 pt si les trois effets et l'orientation sont traités ; 0,5 si l'un manque) | 1 |
| b-2 | Plateformes en ligne de vente d'intrants : effets sur les activités, les revenus et la relation avec l'adhérent, et orientation pour ORGELANDE (1 pt si les trois effets et l'orientation sont traités ; 0,5 si l'un manque) | 1 |

**Réponse attendue**

*1.1 a) – Un dispositif de veille technologique pour ORGELANDE*

La **veille technologique** est la surveillance active et prospective de l'environnement technologique : elle repère tôt les technologies qui peuvent changer les activités, les offres ou le modèle économique de l'organisation, les analyse et les transmet à ceux qui décident (annexe 1.7 ; F01 § 0 ; glossaire). Elle s'oppose à la **veille passive**, qui attend que l'information arrive. C'est la situation d'ORGELANDE : l'information vient « au hasard » des salons, des revues et des visites des fournisseurs, personne n'en est chargé, rien n'est enregistré ni diffusé, et la directrice générale n'a pas pu répondre au conseil d'administration ; les vendeurs de machines informent les adhérents avant les techniciens-conseil (M. TREVEZAN).

Le dispositif proposé suit un **cycle en cinq étapes** (0,5 pt) :

| Étape | Application à ORGELANDE |
|---|---|
| 1. Cibler | fixer quatre axes de veille tirés d'« ORGELANDE 2032 » et des questions du conseil d'administration : agriculture de précision et réduction des intrants (objectif 2) ; traçabilité et qualité des lots (objectif 1) ; services numériques et canaux de vente en ligne aux adhérents (objectif 4) ; technologies du système d'information et des silos (objectif 3) |
| 2. Collecter | interroger les sources retenues pour chaque axe, selon un plan connu de tous |
| 3. Analyser | trier, recouper, qualifier chaque signal (maturité de la technologie, horizon, effet possible sur la coopérative, acteurs qui s'en emparent) dans une fiche de veille courte |
| 4. Diffuser | transmettre la bonne synthèse au bon destinataire, au bon rythme |
| 5. Exploiter | décider (surveiller, tester, écarter), suivre les décisions, archiver les fiches et réviser les axes chaque année |

**Les sources et les outils** (0,5 pt) :
- **Sources formelles** : revues agricoles et techniques, publications des organismes techniques agricoles, salons (avec un compte rendu type après chaque visite), offres des éditeurs, des fabricants de machines et des fournisseurs d'intrants.
- **Sources de terrain**, les plus précieuses pour une coopérative : les 120 itinérants (45 techniciens-conseil et 75 commerciaux), qui voient ce que les adhérents utilisent (cartes de modulation, achats en ligne) ; les responsables de silo ; un groupe d'adhérents volontaires, dont des jeunes installés comme Mme AUBRIGNAC ; l'enquête annuelle auprès des adhérents, à renouveler (celle de 2028 a montré la hausse des achats en ligne) ; l'observation des concurrents, la coopérative CORVAMBRE et les plateformes en ligne.
- **Outils** : alertes et abonnements thématiques par axe ; un **espace commun de veille** sur l'intranet, où chaque fiche est classée par axe et par mots-clés, datée et conservée, au lieu des carnets et des boîtes de courriel ; un **formulaire de remontée sur les tablettes** des itinérants, rempli en deux minutes après une visite ; une **lettre de veille**.

**Les acteurs et leurs rôles** (0,5 pt) :

| Acteur | Rôle |
|---|---|
| Directrice générale et conseil d'administration | commanditaires : posent les questions, valident les axes, reçoivent les synthèses et décident |
| Responsable de la transformation numérique (vous) | animateur de la veille : organise le cycle, consolide les fiches, rédige les synthèses, avec un veilleur de la DSI disposant d'un temps dédié (la DSI « n'a ni le temps ni la mission » aujourd'hui) |
| Référents par axe | Mme VAUDRIMONT ou un technicien désigné (agriculture de précision), M. LANGERAC (traçabilité), M. CORMASSE (vente en ligne), M. VERNAZOL (technologies du SI) : analysent les signaux de leur axe |
| Capteurs | techniciens-conseil, commerciaux, responsables de silo, directeurs qui visitent les salons, adhérents volontaires : signalent ce qu'ils voient |

**La diffusion jusqu'aux décisions** (0,5 pt) :
- une **lettre de veille mensuelle**, courte (quelques signaux qualifiés), publiée sur l'intranet et les tablettes, pour que les capteurs voient l'usage de leurs remontées ;
- une **alerte immédiate** au comité de direction pour un signal fort, comme l'annonce par une plateforme de l'achat de céréales en ligne en 2029 ;
- une **synthèse trimestrielle** au comité de direction, où le DSI est invité, avec pour chaque signal une recommandation (surveiller, tester par un projet pilote, écarter) ;
- un **point semestriel au conseil d'administration**, qui répond à sa question « ce que ces technologies changent pour la coopérative » ;
- le **suivi des décisions** et l'archivage des fiches dans l'espace commun, qui donnent une mémoire à la veille.

La veille devient active parce qu'elle part des objectifs de la coopérative et finit par une décision.

*1.1 b) – L'impact de deux technologies sur le modèle économique de la coopérative*

Le **modèle économique** décrit comment une organisation crée de la valeur pour ses clients et en retire des revenus : activités, offre, sources de revenus, relation avec le client. Celui d'ORGELANDE est particulier : l'adhérent en est à la fois le propriétaire, le fournisseur (collecte, 68 % du chiffre d'affaires) et le client (approvisionnement, 27 % ; magasins et services, 5 %). Le conseil des techniciens semble financé par la marge sur les intrants (hypothèse tirée du témoignage de Mme VAUDRIMONT : « il faudra bien que le conseil se paie »). Le système d'information peut ici **transformer** l'offre, et pas seulement automatiser (annexe 1.7 ; F01 § 2).

| | Agriculture de précision (1 pt) | Plateformes en ligne de vente d'intrants (1 pt) |
|---|---|---|
| **Activités** | le conseil devient un service fondé sur les données : images satellitaires, cartes de modulation transmises aux machines ; de nouvelles activités apparaissent (traitement des images, production des cartes, intégration à l'outil de préconisation, qui n'utilise pas d'images) ; la connaissance fine des cultures aide aussi à prévoir la qualité de la récolte et à préparer les filières (objectif 1) | la vente d'intrants se fait sans intermédiaire, avec des prix affichés et comparables et une livraison à la ferme ; l'approvisionnement de la coopérative est concurrencé sur le prix ; l'annonce de l'achat de céréales en ligne en 2029 menace l'activité principale, la collecte |
| **Revenus** | la modulation baisse les doses : les volumes d'engrais vendus diminuent (27 % du chiffre d'affaires, avec les autres intrants) ; en contrepartie, un revenu nouveau devient possible : un conseil vendu à l'hectare, comme le fait CORVAMBRE, et une meilleure valorisation de la récolte par la qualité | perte de volumes et de marge sur les intrants : un quart des adhérents ont déjà acheté en ligne, contre un sur dix deux ans plus tôt, et la moitié des moins de 40 ans ; à terme, risque sur la collecte et sur la fréquentation des magasins |
| **Relation avec l'adhérent** | la coopérative peut passer de vendeur d'intrants à partenaire agronomique ; mais si elle ne propose pas ce service, l'adhérent l'achète ailleurs : une quarantaine d'adhérents l'ont déjà fait chez CORVAMBRE, et le lien se distend ; 20 % des moins de 40 ans utilisent des cartes de modulation, contre 5 % des plus de 60 ans | la relation devient transactionnelle, fondée sur le prix ; l'adhérent client « volatil » s'éloigne de la coopérative dont il est propriétaire, ce que redoute le président (« que restera-t-il de ce qui nous lie ? ») ; l'écart entre générations s'accroît |
| **Orientation pour ORGELANDE** | intégrer l'imagerie et la modulation dans l'offre de conseil : cartes produites par la coopérative ou reprises de celles que les adhérents achètent déjà (Mme AUBRIGNAC), reliées à l'outil de préconisation et à l'extranet, d'abord dans un secteur pilote ; décider qui paie ce conseil, puisqu'il réduit les ventes d'engrais | offrir dans « Mon ORGELANDE » la commande en ligne des intrants, reliée au PGI (prix, disponibilités, suivi des livraisons) et à la préconisation : ce que la plateforme ne sait pas faire, c'est relier le conseil, la commande et la collecte ; garder le téléphone, les commerciaux et les magasins pour les adhérents moins équipés (objectif 4 ; 35 % des plus de 60 ans seulement utilisent l'extranet) |

Le troisième signal, les attentes des jeunes adhérents (90 % des moins de 40 ans attendent davantage de services numériques), traverse les deux : il rend urgent un extranet plus riche, sans laisser de côté les moins équipés. Chaque technologie est à la fois une menace et une occasion : la décision appartient au conseil d'administration, que le dispositif de veille doit éclairer.

**Réponses tolérées**
- Cycle en quatre étapes (expression des besoins, collecte, analyse, diffusion) si l'exploitation des résultats par une décision figure dans la diffusion.
- Veille élargie aux concurrents et aux clients (meuniers, malteurs), si la veille technologique reste au centre.
- Lecture de l'impact par les effets sur la chaîne de valeur (automatiser, informer, transformer), si les activités, les revenus et la relation avec l'adhérent sont traités.
- Orientations différentes (partenariat avec un prestataire d'imagerie, offre combinée conseil et intrants par abonnement) si elles sont justifiées par l'annexe 1.2 et ne sont pas chiffrées.

**Erreurs fréquentes**
- *Veille passive* : liste d'abonnements et de salons, sans analyse ni décision, contraire à la limite du programme (`JUR-T03` analyser, ne pas décrire).
- *Opportunités sans menaces, ou l'inverse* : l'agriculture de précision présentée comme un simple gain, sans la baisse des ventes d'engrais (ET-19).
- *Définition « catalogue » de la veille, sans lien avec ORGELANDE* (ET-39 ; `JUR-T01`).
- *Analyse stratégique générale de la coopérative, calcul de part de marché ou chiffrage des revenus* (`JUR-T07`) — non demandés ; *description technique des satellites ou des machines* (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Veille technologique | surveillance active et prospective ; veille passive à éviter | F01 § 0 ; glossaire | notion de cours |
| Effets du SI sur la chaîne de valeur | automatiser, informer, transformer | F01 § 2 | notion de cours |
| Diffusion des connaissances | lettre de veille, espace commun | F06 § 2.1 | notion de cours |

---

### 1.2 – Les relations entre la DSI, la direction générale et les directions métiers (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (compte rendu du comité de direction, note du directeur des systèmes d'information, témoignages), 1.1 (organisation, rattachement de la DSI, dépenses du système d'information) et 1.7 (relations entre la DSI, la direction générale et les métiers, informatique parallèle, comitologie).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Enjeux présentés : DSI fournisseur ou partenaire, place dans les décisions, arbitrage de ressources rares, maîtrise des coûts et des risques ; appliqués à ORGELANDE (rattachement au directeur administratif et financier, absence du comité de direction) | 0,5 |
| a-2 | Trois tensions analysées (manifestations tirées des annexes, causes, conséquences), dont l'outil de préconisation (1 pt pour trois tensions analysées, 0,5 pour deux) | 1 |
| b-1 | Première mesure, reliée à une tension : place de la DSI dans les décisions | 0,5 |
| b-2 | Deuxième mesure, reliée à une tension : instances et règles d'arbitrage des demandes | 0,5 |
| b-3 | Troisième mesure, reliée à une tension : partenariat avec les métiers et régularisation de l'outil de préconisation | 0,5 |

**Réponse attendue**

*Les enjeux des relations entre la DSI, la direction générale et les directions métiers*

La DSI peut être tenue pour un **fournisseur**, qui exécute les demandes dans une relation de client à fournisseur et que la direction regarde comme un centre de coûts, ou pour un **partenaire**, qui construit les projets avec les métiers et participe aux choix stratégiques (annexe 1.7 ; F01 § 4). Les enjeux sont l'**alignement** du système d'information sur la stratégie, l'**arbitrage** de ressources rares entre des demandes concurrentes, la **maîtrise des coûts et des risques** (y compris ceux de l'informatique parallèle) et la **légitimité** du DSI, qui dépend de son rattachement et de sa présence dans les instances de décision (0,5 pt). À ORGELANDE, la DSI est dans la position du fournisseur : rattachée au directeur administratif et financier, absente du comité de direction, « informée des décisions qui la concernent », alors que les quatre objectifs d'« ORGELANDE 2032 » reposent sur le système d'information.

*Trois tensions* (1 pt)

| Tension | Ce que montrent les annexes | Causes | Conséquences |
|---|---|---|---|
| **1. La direction agronomique et la DSI : l'outil de préconisation acheté sans elle** | outil acheté en 2026, 60 k€ par an payés sur le budget agronomique ; aucune interface avec le PGI ni avec l'extranet ; les 45 techniciens ressaisissent chaque printemps les parcelles et les cultures relevées dans le PGI ; préconisations envoyées par courriel, rubrique de l'extranet vide ; la DSI l'a appris par une demande d'export | la DSI est jugée lente (« un cahier des charges et un an de délai ») ; aucun circuit pour un besoin urgent ; chaque direction achète sur son budget | informatique parallèle : ressaisies, données incohérentes, coût réel du système d'information inconnu, données des adhérents confiées à un éditeur sans contrôle de la DSI (le RGPD protège pourtant, en principe, les données personnelles des exploitants) ; service aux adhérents dégradé (objectifs 2 et 4) ; mais le besoin du métier est légitime : l'outil est prêt en trois semaines et apprécié |
| **2. La direction de la collecte et la DSI : les délais de la moisson** | codes d'article et analyses des contrats de filière demandés en mai, prêts à la fin d'août ; « à chaque moisson, c'est la même chose » ; 120 demandes sur 300 adressées directement aux développeurs ; aucune liste, aucun arbitrage ; « celui qui insiste le plus » est servi | 70 % du temps de la DSI va à l'existant ; toutes les demandes arrivent en même temps, pendant la moisson, quand la DSI doit d'abord faire fonctionner les silos ; relation de client exigeant (« la DSI est là pour nous servir ») | priorités fixées par la pression et non par la stratégie ; les filières contractualisées (objectif 1) pâtissent des retards ; conflits entre directions servies et non servies |
| **3. La direction générale et la direction financière face à la DSI : un centre de coûts** | « la DSI nous coûte 5,5 M€ et je ne sais pas ce qu'elle rapporte » ; baisse de 10 % demandée ; arbitrage « sur le coût » sans savoir ce qui sert « ORGELANDE 2032 » ; DSI non invitée au comité de direction | rattachement au directeur administratif et financier ; aucune instance où la DSI explique ce que financent ses dépenses ; la DSI n'est appelée « que quand quelque chose ne marche pas » | paradoxe : la direction réduit le budget du système d'information pendant que les directions achètent en dehors ; la baisse risque de frapper les projets dont dépend le plan (traçabilité, extranet) ; la DSI se replie sur l'exploitation |

*Trois mesures pour apaiser ces tensions* (0,5 pt chacune)

1. **Donner à la DSI une place dans les décisions** (tension 3) : rattacher le DSI à la directrice générale, ou au moins le faire siéger au comité de direction ; y présenter avec vous ce que financent les dépenses du système d'information (services rendus, projets d'« ORGELANDE 2032 »), pour que la discussion porte sur la valeur et pas seulement sur le coût.
2. **Créer des instances et des règles d'arbitrage** (tensions 2 et 1) : un comité stratégique du système d'information, deux fois par an (directrice générale, cinq directeurs, DSI, vous, un administrateur invité), qui relie les projets à « ORGELANDE 2032 » ; un guichet unique où toute demande est enregistrée (fin des appels directs aux développeurs), examinée chaque mois par un comité d'arbitrage selon des critères connus (contribution aux objectifs, urgence, risques, coût) ; un calendrier adapté à la coopérative : les demandes liées à la collecte sont exprimées avant la fin de mars, et seules les urgences sont traitées pendant la moisson ; aucun logiciel n'est acheté sans avis de la DSI, avec une procédure rapide pour les petits besoins.
3. **Construire un partenariat avec les métiers** (tensions 1 et 2) : un correspondant du système d'information dans chaque direction (un technicien-conseil, un responsable de silo) et un interlocuteur attitré de la DSI pour chaque direction ; régulariser l'outil de préconisation au lieu de l'interdire : la DSI en reprend le contrat avec la direction agronomique et réalise les interfaces avec le PGI et l'extranet, qui suppriment les ressaisies et alimentent la rubrique « préconisations ».

Ces tensions tiennent moins aux personnes qu'à l'absence de règles et d'instances : la DSI ne peut devenir partenaire que si la direction lui donne une place et si les directions acceptent un arbitrage commun.

**Réponses tolérées**
- Référence au modèle « évaluer, orienter, surveiller » de COBIT 2019 (ISACA), référentiel de gouvernance, en principe, pour distinguer l'arbitrage (gouvernance) de l'exécution (management).
- « Informatique fantôme » ou « shadow IT » pour l'informatique parallèle.
- Autre découpage des tensions (les directions entre elles, en concurrence pour les développeurs ; la DSI et les silos pendant la moisson) s'il s'appuie sur l'annexe 1.3.
- Mesure de rattachement du DSI à vous-même, responsable de la transformation numérique, rattaché(e) à la directrice générale, si la DSI accède aux instances de décision.

**Erreurs fréquentes**
- *Tensions décrites sans causes ni conséquences, ou réduites à des conflits de personnes* (`JUR-T03` ; `JUR-T08` exploiter les témoignages).
- *Informatique parallèle confondue avec l'usage d'équipements personnels* (ET-16) ; *interdiction de l'outil sans alternative*, qui ignore le besoin légitime du métier.
- *Choix d'un modèle d'organisation de la DSI, organigramme ou tableau de bord du système d'information* (`JUR-T07`) — non demandés.
- *COBIT 2019 présenté comme une norme ou un logiciel* (ET-01 ; `JUR-S06`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Relations entre la DSI, la direction et les métiers | DSI fournisseur ou partenaire, rattachement, correspondants | F01 § 4 | notion de cours |
| Gouvernance et comitologie | comité stratégique, comité d'arbitrage | F02 § 2 et § 6 | notion de cours |
| COBIT 2019 (ISACA) | référentiel de gouvernance et de management, en principe | `cobit_2019` / F02 § 3 | en vigueur [V] |
| Informatique parallèle | services souscrits par les métiers hors DSI | F04 § 6 ; ET-16 | notion de cours |
| RGPD | protection des données personnelles des exploitants, en principe | `rgpd` | en vigueur [V] |

---

### 1.3 – Le processus de collecte et le rôle de l'architecture du système d'information (2,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.f` « Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (étapes du processus, chiffres de la campagne, témoignage), 1.1 (collecte, sites, système d'information, « ORGELANDE 2032 ») et 1.7 (processus métier et urbanisation, PGI).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Processus métier défini (événement déclencheur, enchaînement d'activités, acteurs, résultat pour un client) et appliqué à la collecte ; rationalisation expliquée | 0,5 |
| a-2 | Trois dysfonctionnements analysés (étapes concernées, causes, conséquences appuyées sur les constats de l'annexe 1.4) (1 pt pour trois, 0,5 pour deux) | 1 |
| b-1 | Rôle de l'architecture : saisie unique à la source, interfaces entre les logiciels des sites et le PGI, fin des clés USB et des ressaisies | 0,5 |
| b-2 | Référentiel unique des lots et des contrats dans le PGI, traçabilité, extranet alimenté sans délai ; conditions et limites (processus repensé d'abord, réseau des sites, dépendance envers l'éditeur) | 0,5 |

**Réponse attendue**

*Le processus de collecte et ses dysfonctionnements*

Un **processus métier** est un enchaînement d'activités, déclenché par un événement, qui fait intervenir plusieurs acteurs et applications et produit un résultat pour un client (annexe 1.7 ; F03 § 2). Le processus de collecte commence à l'arrivée d'une benne au silo et s'achève par deux résultats : l'adhérent payé et informé de ses apports, et des lots vendus aux meuniers et aux malteurs avec leur origine. Il traverse le site de collecte, le service de la collecte, les agents de saisie du siège et le service des comptes des adhérents. **Rationaliser** un processus, c'est en supprimer les tâches sans valeur (recopies, transport de papier), les ruptures et les attentes, et le rendre plus sûr et plus rapide ; l'architecture du système d'information y contribue en organisant les applications et leurs échanges (0,5 pt).

Trois dysfonctionnements (1 pt) :

1. **Des ruptures de flux et des ressaisies en chaîne** (étapes 1, 2, 4 et 8). La même information est écrite à la main sur le bon, recopiée depuis le ticket de pesée, transportée sur papier et sur clé USB, puis ressaisie par huit agents du siège. Conséquences : trois semaines en moyenne entre l'apport et son enregistrement pendant la moisson ; environ 900 apports (2 %) rectifiés après paiement, avec des réclamations ; l'adhérent ne voit pas ses apports le soir de la livraison, ce qu'attendent les jeunes adhérents.
2. **Aucune vision partagée des cellules et des lots** (étapes 5 et 6). L'affectation est notée sur un tableau blanc, l'allotissement suivi dans 62 tableurs présentés chacun à sa façon ; le siège doit téléphoner au silo pour savoir s'il dispose du blé demandé par un contrat (Mme MESNARDIÈRE). Conséquences : décisions de vente prises à l'aveugle, information éclatée entre 62 sites, dépendance envers la personne qui tient le tableur.
3. **Une traçabilité et un rattachement aux contrats de filière faits à la main** (étape 7). Le respect des exigences des contrats (variété, taux de protéines) est vérifié à la main ; des non-conformités ne sont découvertes qu'au chargement ; retrouver la composition d'un lot demande deux jours, alors que les clients exigent 24 heures. Conséquences : un malteur menace de ne plus contracter à partir de 2029, alors qu'« ORGELANDE 2032 » vise 50 % de la collecte de blé et d'orge sous contrat de filière, contre 30 % : le processus actuel bloque l'objectif 1.

*Le rôle de l'architecture du système d'information dans la rationalisation*

L'architecture, pensée selon les règles de l'urbanisation (annexe 1.7 ; F03 § 1), sert le processus :
- **Saisir une seule fois, à la source** (0,5 pt) : au pont-bascule, l'agent enregistre l'apport sur un poste ou une tablette relié au PGI ; l'adhérent et sa parcelle sont choisis dans le référentiel du PGI au lieu d'être écrits à la main ; le poids et les analyses arrivent automatiquement depuis les logiciels de pesée et d'analyse par des **interfaces**, qui remplacent les recopies et les clés USB ; le bon devient électronique et le chauffeur le valide à l'écran. Si la liaison avec le siège est coupée, le site enregistre et transmet dès son retour.
- **Un référentiel unique et des échanges maîtrisés** (0,5 pt) : le PGI devient la référence des adhérents, des parcelles, des cellules, des lots et des contrats de filière, chaque donnée ayant un seul propriétaire (les lots, la direction de la collecte) ; l'allotissement s'y fait au lieu de 62 tableurs, ce qui donne au siège une vue des lots sans téléphoner ; les exigences de chaque contrat y sont enregistrées, et l'affectation d'un lot non conforme est signalée avant le chargement ; la composition d'un lot (cellules, apports, adhérents, parcelles, analyses) s'obtient en quelques minutes ; l'extranet est alimenté automatiquement, et l'adhérent voit ses apports le soir même. Les échanges passent par une zone d'échange et des interfaces documentées plutôt que par des liens au cas par cas.

Conditions et limites : l'architecture ne rationalise rien seule. Il faut d'abord repenser le processus et le rôle de chacun pendant les pointes de la moisson (jusqu'à 100 bennes par jour au silo de la vallée), former les agents des 62 sites et prévoir un fonctionnement en cas de coupure du réseau. Le PGI actuel ne propose la traçabilité par lot qu'en option et l'éditeur facture chaque interface : la cible dépend de la négociation avec MOISSANDRE Logiciels (question 1.4) ou d'un choix futur de PGI. C'est une démarche au service de la stratégie, non un simple choix technique.

**Réponses tolérées**
- Processus présenté sous forme de tableau ou de liste ordonnée des étapes, avec les acteurs et les outils, au lieu d'une phrase de définition développée.
- Autre découpage des dysfonctionnements (la saisie papier au silo ; le délai de paiement et d'information de l'adhérent) s'il s'appuie sur l'annexe 1.4 et en tire les conséquences.
- Architecture cible fondée sur un nouveau PGI accessible en ligne, doté d'un module de traçabilité par lot et d'interfaces publiées, présentée comme une hypothèse, sans procédure de choix.
- Identification de l'adhérent par une carte ou un badge au pont-bascule.

**Erreurs fréquentes**
- *Urbanisation ou architecture réduite à des serveurs, des réseaux ou un logiciel à acheter* (ET-20 ; `JUR-G07` le pourquoi puis le comment).
- *Étapes recopiées sans analyse ni conséquences* (`JUR-T03` ; `JUR-T08`).
- *Règles de qualité des données des lots, contrôles des paiements des adhérents ou calcul du prix payé* (`JUR-T07`) — non demandés.
- *Interopérabilité réduite à sa dimension technique, sans référentiel commun ni responsabilités* (ET-36).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Processus métier et cartographie des processus | événement, activités, acteurs, applications, ruptures | F03 § 2 | notion de cours |
| Urbanisation | référentiel unique, saisie unique, zone d'échange | F03 § 1 ; ET-20 | notion de cours |
| Interopérabilité | interfaces, API, échanges maîtrisés | F03 § 3 ; ET-36 | notion de cours |
| Progiciel de gestion intégré | base unique, dépendance envers l'éditeur | F03 § 4 | notion de cours |

---

### 1.4 – La négociation du renouvellement du contrat de maintenance du PGI (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.d` « Méthodologie de négociation contractuelle et analyse des risques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du contrat, note du directeur des systèmes d'information), 1.1 (PGI, dépenses du système d'information), 1.4 (besoins de traçabilité et d'interfaces) et 1.7 (contrats informatiques et négociation, PGI).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Préparation : calendrier (dénonciation au plus tard le 30/12/2028, soit fin décembre 2028), diagnostic de la relation et des besoins, rapport de forces (dépendance, solution de repli), équipe et mandat, objectifs et marges fixés avant de négocier | 0,5 |
| a-2 | Trois points du contrat, chacun avec un objectif et une marge justifiés par l'annexe 1.5 | 0,5 |
| a-3 | Deux risques de la négociation, expliqués à partir de l'annexe 1.5, chacun avec sa parade, comme le demande la question | 0,5 |

**Réponse attendue**

Négocier un contrat, c'est rechercher un accord en préparant sa position : savoir ce que l'on veut obtenir (objectif), jusqu'où l'on peut céder (marge) et ce que l'on fera en cas d'échec (solution de repli), puis échanger des concessions contre des contreparties (connaissances professionnelles ; clauses et risques : annexe 1.7, F04 § 4 et § 6).

**La préparation** (0,5 pt) :
- **Le calendrier** : le contrat se renouvelle tacitement pour trois ans s'il n'est pas dénoncé au moins six mois avant le 30 juin 2029, soit au plus tard le 30 décembre 2028. Ne rien faire, comme le propose M. ESCARVILLE, reviendrait à accepter 460 k€ par an jusqu'en 2032 sans aucune amélioration. Il faut donc négocier dès l'automne 2028 et faire décider par la directrice générale, avant la fin de 2028, la dénonciation ou la signature d'un nouvel accord écrit.
- **Le diagnostic** : rassembler les faits sur la relation (incidents du 8 et du 24 juillet, niveaux de service sans délai de correction ni pénalité, développements facturés sur devis, documentation non remise) et sur les besoins de la coopérative (traçabilité par lot, interfaces avec les logiciels de pesée et d'analyse, l'outil de préconisation et l'extranet, fin du support de la version 7 le 31 décembre 2029).
- **Le rapport de forces** : ORGELANDE est dépendante (120 développements spécifiques, deux consultants de l'éditeur seuls à maîtriser le paramétrage) et ne peut pas changer de PGI avant 18 à 24 mois ; mais la redevance de 400 k€ par an est un revenu que l'éditeur ne veut pas perdre, et l'existence d'offres concurrentes (OSTRALINE, BLÉVIANCE Systèmes), simplement observées, rend crédible un départ à moyen terme. La solution de repli : un renouvellement court, le temps de décider de l'avenir du PGI.
- **L'équipe et le mandat** : M. VERNAZOL et vous-même conduisez la négociation, avec M. ESCARVILLE pour le prix et M. LANGERAC pour les besoins de la collecte ; la directrice générale fixe le mandat (« un contrat qui nous serve ») ; les objectifs, les marges et les points de rupture sont écrits avant la première réunion.

**Trois points, avec leurs objectifs et leurs marges** (0,5 pt) :

| Point | Situation actuelle | Objectif | Marge |
|---|---|---|---|
| **Prix** | redevance portée de 400 k€ à 460 k€ (+15 %), « compte tenu des développements réalisés » | maintien de la redevance à 400 k€, les développements ayant déjà été payés sur devis | hausse limitée (de l'ordre de 5 %) acceptée seulement contre des contreparties : niveaux de service de la moisson, module « lots » ou interfaces inclus |
| **Niveaux de service** | assistance du lundi au vendredi, de 9 h à 17 h ; aucun délai de correction ; aucune pénalité ; incident du samedi 8 juillet résolu le mardi, anomalie de l'extranet corrigée en neuf jours ouvrés | pendant la moisson, couverture sept jours sur sept de 6 h à 22 h ; délais de rétablissement et de correction selon la gravité (quelques heures pour un blocage de la pesée ou de la collecte) ; pénalités appliquées automatiquement | couverture étendue limitée à la période de juillet à la mi-août ; pénalités plafonnées |
| **Durée et réversibilité** | renouvellement pour trois ans ; aucune restitution des données ni assistance au changement ; documentation du paramétrage non remise | durée courte (un ou deux ans) pour préparer la décision sur l'avenir du PGI ; restitution complète des données dans un format exploitable et documenté ; remise de la documentation du paramétrage ; assistance à la transition | durée de deux ans au plus ; la réversibilité est un point de rupture, sans marge, car elle conditionne toute sortie future |

**Deux risques de la négociation** (0,5 pt) :
1. **Le risque de dépendance, qui affaiblit la position d'ORGELANDE** : l'éditeur sait que la coopérative ne peut pas changer de PGI avant l'échéance et peut refuser toute concession, voire menacer de ne plus maintenir le PGI pendant la moisson 2029. Parade : négocier tôt, montrer que la coopérative prépare une solution de repli (observation des offres concurrentes, réversibilité exigée), échanger les concessions sur le prix contre des engagements de service.
2. **Le risque de délai et de reconduction subie** : si la fin de décembre 2028 passe sans dénonciation ni accord, le contrat est reconduit pour trois ans à 460 k€, sans réversibilité, alors que le support de la version 7 s'arrête fin 2029 et que la migration sera facturée à part. Parade : un calendrier de négociation fixé dès septembre, une décision du comité de direction en novembre, une dénonciation conservatoire si l'accord tarde.

**Réponses tolérées**
- Autres points de négociation : les évolutions (module « lots » et interfaces à prix forfaitaire, calendrier du passage à la version 9), si un objectif et une marge sont donnés.
- Autres risques : dérive de périmètre et coûts cachés (développements et interfaces facturés au cas par cas, module en option), dégradation de la relation avec l'éditeur pendant la moisson.
- Date limite exprimée comme le 31/12/2028 ou « fin décembre 2028 », au lieu du 30/12/2028 que donne le décompte de six mois au quantième près.
- Vocabulaire de la négociation raisonnée (position de repli, point de rupture) sans auteur, s'il est appliqué au cas.

**Erreurs fréquentes**
- *Organiser une consultation ou une procédure de choix d'un nouvel éditeur, ou changer de type de contrat* (`JUR-T07` répondre à la seule question posée) — non demandé.
- *Analyse juridique de la tacite reconduction, de la propriété du paramétrage ou de la responsabilité de l'éditeur* (`JUR-T07`) — exclue du programme.
- *Niveaux de service sans mesure ni pénalité, ou confusion entre engagement du prestataire et accord interne* (ET-22).
- *Objectifs sans marge ni lien avec les constats de l'annexe 1.5* (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Niveaux de service et pénalités | engagements mesurables, délais, pénalités appliquées | F04 § 3 ; ET-22 | notion de cours |
| Clauses à négocier | prix et évolution, durée, réversibilité | F04 § 4 | notion de cours |
| Risques de la relation | dépendance, dérive de coûts, parades | F04 § 6 | notion de cours |

---

### 1.5 – Les outils de gestion des connaissances des techniciens-conseil (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. »

**Annexes mobilisées** : annexes 1.6 (note de la directrice agronomique, témoignages), 1.1 (techniciens-conseil, tablettes, extranet, PGI) et 1.7 (gestion des connaissances).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des connaissances distinguée d'un outil documentaire (connaissances tacites et explicites, outils, processus et culture) et appliquée au disque partagé et aux départs à la retraite | 0,5 |
| a-2 | Premier outil intégré : base de connaissances des fiches techniques (validation, version unique), consultable hors connexion sur les tablettes, reliée au PGI et publiée en partie sur l'extranet | 0,5 |
| a-3 | Deuxième outil intégré : base commune des essais en plein champ, saisie sur tablette hors connexion, reliée au référentiel du PGI | 0,5 |
| a-4 | Troisième outil intégré : forum professionnel des techniciens, en remplacement de la messagerie grand public, utilisable hors connexion, dont les meilleures réponses alimentent les fiches | 0,5 |

**Réponse attendue**

La **gestion des connaissances** est un dispositif qui organise la création, le partage, la réutilisation et la mise à jour des connaissances **tacites** (le savoir-faire des personnes, comme celui de M. GRASSOLAY sur les sols du plateau) et **explicites** (formalisées : fiches, résultats d'essais) ; il combine des outils, des processus (validation, mise à jour) et une culture du partage (annexe 1.7 ; F06 § 1 et § 2.1). Un **outil documentaire** se contente de stocker des documents : c'est le cas du disque partagé d'ORGELANDE, où 350 fiches existent en plusieurs versions, ne sont pas revues pour 40 % d'entre elles et restent inaccessibles au champ. Les outils proposés doivent donc s'insérer dans le travail quotidien des techniciens, qui se fait sur la tablette, souvent sans réseau (30 % des visites), et capter les savoirs des 12 techniciens qui partiront d'ici 2032 (0,5 pt).

Trois outils intégrés à l'environnement du système d'information (0,5 pt chacun) :

| Outil | Connaissances visées | Intégration aux tablettes, à l'extranet et au PGI | Travail hors connexion |
|---|---|---|---|
| **1. Base de connaissances agronomique** (wiki ou GED avec circuit de validation) | les 350 fiches techniques, réduites à une version validée par sujet, classées par culture, thème, stade et secteur, avec un référent qui les valide et une date de révision | consultée depuis l'application des tablettes ; reliée au module mobile du PGI : en ouvrant une parcelle de blé d'un adhérent, le technicien voit les fiches du blé et de son secteur ; une partie des fiches, validée pour les adhérents, alimente sur l'extranet la rubrique « préconisations », aujourd'hui vide, et des réponses aux vingt sujets récurrents (60 % des 6 000 questions annuelles) | les fiches de son secteur et de la saison sont copiées sur la tablette à chaque connexion, comme le fait déjà le module mobile du PGI ; consultation sans réseau ; mises à jour reçues au retour du réseau |
| **2. Base commune des essais en plein champ** | les résultats des 120 essais annuels, aujourd'hui dans des tableurs personnels et perdus au départ d'un technicien | saisie sur un formulaire commun de la tablette ; chaque essai est rattaché à l'adhérent, à la parcelle et à la culture du référentiel du PGI, sans ressaisie ; synthèse pluriannuelle produite automatiquement pour la réunion d'hiver ; résultats validés publiés dans la base de connaissances et, en résumé, sur l'extranet | saisie et photos enregistrées au champ sans réseau, transmises à la synchronisation |
| **3. Forum professionnel des techniciens** (questions et réponses par thème, avec photos) | les échanges et le savoir-faire tacite des techniciens expérimentés, aujourd'hui perdus dans le fil d'une messagerie grand public | dans l'application des tablettes, avec les comptes professionnels de la coopérative, ce qui retire des téléphones personnels les photos portant le nom des adhérents (données personnelles protégées, en principe, par le RGPD) ; les meilleures réponses, validées par un référent, deviennent des fiches de la base de connaissances : le savoir tacite devient explicite | question et photos rédigées sans réseau, envoyées au retour du réseau ; fils déjà consultés gardés sur la tablette |

Ces trois outils forment un ensemble : un contenu validé une seule fois est diffusé sur les tablettes, sur l'extranet et depuis le PGI, au lieu d'exister en plusieurs copies.

**Réponses tolérées**
- Foire aux questions des adhérents sur l'extranet « Mon ORGELANDE », alimentée par les fiches validées, comme troisième outil à la place de l'un des trois, si son intégration (extranet, PGI) est précisée ; le téléphone reste ouvert aux adhérents moins équipés.
- GED avec plan de classement et métadonnées à la place du wiki, si la validation et la version unique sont prévues.
- Assistant de recherche par IA générative sur la base de connaissances, en principe, si ses réponses s'appuient sur les seules fiches validées, restent vérifiées par le technicien et ne sont pas présentées comme infaillibles.
- Courtes vidéos des techniciens expérimentés, rattachées aux fiches, comme complément.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la numérisation des fiches sur un nouveau serveur* (ET-21 ; limite du programme).
- *Outils sans intégration aux tablettes, à l'extranet ou au PGI, ou sans réponse au travail hors connexion* (`JUR-T08` exploiter toutes les annexes).
- *Stratégie, gouvernance détaillée ou leviers d'appropriation développés, gestion des compétences, produits du marché nommés* (`JUR-T07`) — non demandés.
- *Assistant d'IA générative présenté comme infaillible ou confondu avec l'apprentissage automatique* (ET-09 ; ET-19).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Connaissances tacites et explicites | distinction appliquée aux techniciens | F06 § 1 | notion de cours |
| Outils de gestion des connaissances | base de connaissances, wiki, GED, forums, intégration au travail | F06 § 2.1 et § 3 ; ET-21 | notion de cours |
| RGPD | données personnelles des adhérents dans les échanges, en principe | `rgpd` | en vigueur [V] |
