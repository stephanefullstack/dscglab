# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 121 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 3, schéma directeur et portefeuille ; § 5, maturité numérique ; § 8, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 3, COBIT 2019 ; § 5, ITIL et CMMI ; § 6, comitologie), F03 architecture (§ 1, urbanisation ; § 2, cartographies ; § 3, intégration), F04 ESN et contrats (§ 1, typologie, infogérance ; § 3, niveaux de service et pénalités ; § 5, gouvernance de la relation ; § 6, risques de la relation), F05 projets et changement (§ 1, acteurs ; § 2, cycle en V, agile, hybride ; § 9, pièges), F06 connaissances (§ 1, tacite et explicite ; § 2.1, architecture fonctionnelle ; § 2.2, gouvernance ; § 3, GED et plan de classement ; § 6, pièges), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 5, AI Act), F15 RGPD opérationnel (principes), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La planification du système d'information et la priorisation des six projets | `1.1.c` Méthodologies de planification stratégique du SI | 3,5 |
| 1.2 Le diagnostic de la maturité numérique | `1.2.d` Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) | 3 |
| 1.3 Le processus d'engagement d'un artiste et le surtitrage automatique | `1.3.f` Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ; `1.3.d` Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … | 2 |
| 1.4 La négociation du renouvellement du contrat avec VELDRASSE Services | `1.4.d` Méthodologie de négociation contractuelle et analyse des risques | 2 |
| 1.5 La méthode du projet « Lirandel en poche » | `1.5.b` Méthodologies de gestion de projet (cycle en V, agile, hybride) | 2 |
| 1.6 Les outils de gestion des connaissances au service des reprises et des bénévoles | `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums | 1,5 |
| **Dossier 1 – Planifier, gouverner et faire évoluer le système d'information** |  | **14** |

Répartition indicative : connaissances (démarche de planification, apport d'un référentiel de maturité, architecture et saisie unique, fonctionnement de l'apprentissage automatique, préparation d'une négociation, trois méthodes de projet, outils de gestion des connaissances) environ 4 points (items 1.1 a-1, 1.2 a-2, la part de définition de 1.3 a-2 et b-1, 1.4 a-1, 1.5 a-1 et la part de définition de 1.6) ; analyse des annexes et recommandations environ 10 points, soit 71 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucun droit des associations n'est attendu : le conseil d'administration, sa présidente bénévole et le vote annuel du budget sont des faits donnés par l'énoncé. Aucun chiffrage de projet, aucun calcul de rentabilité, aucune analyse stratégique générale du secteur, aucune gestion des compétences, aucun droit du travail ni règle de paie, aucun droit des contrats au-delà du principe, aucune procédure de choix d'un prestataire, aucun droit de la propriété intellectuelle et aucune règle de sécurité des lieux ne sont demandés.

---

### 1.1 – La planification du système d'information et la priorisation des six projets (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.c` « Méthodologies de planification stratégique du SI ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (note du directeur général, six demandes, contraintes), 1.1 (« Lirandel 2032 », système d'information, ouverture des ventes), 1.3 (constats), 1.7 (date de l'application) et 1.9 (planification stratégique du SI).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Démarche de planification présentée par ses étapes et ses productions (cadrage, diagnostic, orientations et cible, portefeuille et feuille de route, pilotage et révision) ; schéma directeur distingué d'un plan de projet | 0,5 |
| a-2 | Démarche adaptée au Festival : acteurs nommés avec leur rôle (conseil d'administration, directeur général, comité de pilotage, responsable des SI, responsables des services), horizon 2029-2032 calé sur « Lirandel 2032 », calendrier qui évite la période de mai à août, révision annuelle articulée au vote du budget en décembre (1 pt si les acteurs, l'horizon et les deux adaptations sont présents ; 0,5 si l'une des deux adaptations manque) | 1 |
| a-3 | Grille à quatre critères définis et justifiés par l'annexe 1.2 (contribution à « Lirandel 2032 », urgence ou échéance, faisabilité pour le pôle SI, effet sur les autres projets), avec une échelle de notation | 0,5 |
| a-4 | Grille appliquée aux six projets, chaque note justifiée par un fait des annexes (1 pt pour six projets notés et justifiés ; 0,5 pour quatre ou cinq, ou sans justification) | 1 |
| a-5 | Ordre de réalisation proposé et compatible avec les contraintes : deux projets importants à la fois, mises en service entre septembre et avril, billetterie hors décembre-février, application en service avant mai 2030, billetterie remplacée avant la fin du contrat | 0,5 |

**Réponse attendue**

*La démarche de planification* (0,5 + 1 pt)

La **planification stratégique du SI** traduit la stratégie de l'organisation en orientations pour le système d'information, en une cible et en un **portefeuille de projets priorisé**, sur un horizon de trois à cinq ans ; son document de référence est le **schéma directeur** du SI, qui ne se confond pas avec un plan de projet : il dit quoi faire, pourquoi et dans quel ordre, pas comment conduire chaque projet (annexe 1.9 ; F01 § 3 ; ET-07). Le Festival n'en a jamais établi : ses projets naissent de courriels adressés au directeur général (annexe 1.2).

| Étape | Contenu pour le Festival | Production |
|---|---|---|
| **1. Cadrage** (mars 2029) | mandat du conseil d'administration, sponsor, comité de pilotage, périmètre (tout le SI, y compris les tableurs), calendrier | note de cadrage |
| **2. Diagnostic** (mars-avril 2029, puis analyse pendant l'été par le pôle SI et la direction administrative et financière) | entretiens avec les services avant la préparation du festival ; inventaire des applications et des échanges ; diagnostic de maturité (question 1.2) ; contrats en cours (ESN jusqu'en septembre 2029, billetterie jusqu'à fin 2030) ; dépenses du SI (environ 1,4 M€) | rapport de diagnostic |
| **3. Orientations et cible** (septembre 2029) | traduction des quatre objectifs de « Lirandel 2032 » en orientations du SI : connaître les publics (objectifs 1 et 2), fiabiliser la gestion et l'exploitation, notamment les soirs de festival (objectif 3), sobriété numérique (objectif 4) ; cible : référentiel unique des publics, billetterie, outil des engagements, échanges automatiques | orientations et cible du SI |
| **4. Portefeuille et feuille de route** (octobre-novembre 2029) | grille de priorisation, ordre de réalisation, découpage en tranches annuelles qui tiennent dans les périodes de mise en service | portefeuille priorisé et feuille de route 2030-2032, présentés au conseil avec le budget 2030 |
| **5. Pilotage et révision** (chaque année) | suivi trimestriel ; bilan après chaque festival, en septembre ; révision de la feuille de route en octobre-novembre, avant le vote du budget | tableau de suivi, feuille de route révisée |

**Acteurs** : le **conseil d'administration** (Mme AUDRESSAC) mandate la démarche, valide les orientations et vote chaque tranche annuelle ; le **directeur général**, sponsor, arbitre entre les services ; un **comité de pilotage** (directeur général, direction administrative et financière, responsable des SI, directrice artistique, directeur technique, administratrice de production, responsables de la billetterie et des publics, du mécénat et de la communication) priorise ; la **direction administrative et financière**, à laquelle le pôle SI est rattaché, conduit la démarche avec **M. TERNAVAUX** ; les services expriment leurs besoins et valident la cible.

**Horizon** : 2029-2032, celui de « Lirandel 2032 », avec une révision chaque année.

**Adaptations au Festival** :
- **saisonnalité** : les ateliers avec les services se tiennent entre septembre et avril, jamais pendant la préparation et l'exploitation du festival ; la feuille de route est découpée en lots qui se mettent en service entre septembre et avril, et jamais autour de l'ouverture des ventes pour la billetterie ;
- **budget annuel** : la feuille de route pluriannuelle donne la trajectoire, mais chaque année le conseil vote la tranche suivante en décembre ; la révision d'automne, nourrie par le bilan du festival, précède ce vote ;
- **projets déjà engagés** : l'application, dont la date est fixée par son mécène, s'impose comme une contrainte du schéma directeur et non comme une décision à rouvrir.

*La grille de priorisation* (0,5 pt)

| Critère | Ce qu'il mesure | Échelle |
|---|---|---|
| **C1 – Contribution à « Lirandel 2032 »** | nombre et importance des objectifs servis | 1 : un objectif, indirectement ; 2 : un objectif, directement ; 3 : plusieurs objectifs, directement |
| **C2 – Urgence et échéance** | date imposée, fin de contrat, dysfonctionnement coûteux | 1 : ni échéance ni dysfonctionnement coûteux constaté ; 2 : dysfonctionnement qui produit déjà des erreurs ou des pertes, sans échéance ; 3 : échéance imposée (date du mécène, fin de contrat) |
| **C3 – Faisabilité pour le pôle SI** | charge estimée par M. TERNAVAUX, maturité, dépendance à un tiers | 1 : charge forte ; 2 : charge moyenne ; 3 : charge faible |
| **C4 – Effet sur les autres projets** | le projet est-il un prérequis ? | 1 : aucun projet n'en dépend ; 2 : d'autres projets devront s'y raccorder, sans l'attendre ; 3 : prérequis de plusieurs projets, qui ne peuvent aboutir sans lui |

*Application aux six projets* (1 pt)

| Projet | C1 | C2 | C3 | C4 | Total | Justification tirée des annexes |
|---|---|---|---|---|---|---|
| **P3 – Référentiel unique des publics** | 3 | 2 | 1 | 3 | **9** | publics, jeunes et dons (objectifs 1 et 2) ; environ 300 doublons sur 1 000 fiches, aucun indicateur sur les publics ; charge forte ; prérequis de l'application et du site |
| **P1 – Application « Lirandel en poche »** | 3 | 3 | 1 | 1 | **8** | jeunes et publics, mécénat (objectifs 1 et 2) ; date intangible fixée par le mécène ; charge forte avec l'agence ; dépend de P3 et de la billetterie |
| **P6 – Remplacement de la billetterie** | 2 | 3 | 1 | 2 | **8** | sécurise l'exploitation et la première ressource, 45 % des produits (objectif 3) ; contrat terminé le 31 décembre 2030 ; charge forte ; l'application et le site devront se raccorder à la nouvelle billetterie, mais fonctionnent avec l'actuelle |
| **P5 – Outil des engagements d'artistes** | 2 | 2 | 2 | 1 | **7** | professionnaliser la gestion (objectif 3) ; 40 contrats aux dates fausses, 25 artistes payés avec plus d'un mois de retard ; charge moyenne |
| **P2 – Refonte du site et de sa boutique** | 2 | 1 | 2 | 1 | **6** | publics (65 % des visites sur téléphone) ; aucune échéance ; charge moyenne ; dépend de P3 et de P6 |
| **P4 – Surtitrage automatique** | 1 | 1 | 3 | 1 | **6** | apport indirect aux publics ; aucune urgence ; essai peu chargé ; technologie non mûre pour l'opéra (question 1.3) |

*Ordre de réalisation proposé* (0,5 pt)

| Période | Projets importants (deux au plus) | Autres actions |
|---|---|---|
| 2029 (février à août) | — (cadrage, diagnostic) | lancement du projet d'application avec l'agence (spécifications du billet à valider en octobre 2029, question 1.5) ; renégociation du contrat de l'ESN (question 1.4) |
| Septembre 2029 – avril 2030 | **P3** (préparation à l'automne 2029 avec les moyens courants du pôle SI : règles de saisie, dédoublonnage de la billetterie ; réalisation du premier lot, billetterie et outil des donateurs, après le vote du budget 2030 en décembre 2029, mise en service en mars-avril 2030, hors gel de la billetterie) et **P1** (mise en service avant le 30 avril 2030) | choix de la future billetterie, avec l'exigence de lire les mêmes billets que l'application et les lecteurs |
| Septembre 2030 – avril 2031 | **P6** (préparé dès mai 2030, une fois l'application et le premier lot du référentiel en service ; mise en service entre septembre et fin novembre 2030, avant la fin du contrat et avant l'ouverture des ventes de janvier 2031) et **P5** (avant les engagements du festival 2031) | essai limité de surtitrage (P4) à l'auditorium |
| Septembre 2031 – avril 2032 | **P2**, relié au référentiel des publics et à la nouvelle billetterie | décision sur le surtitrage selon l'essai |

Le référentiel des publics passe en tête parce qu'il conditionne l'application, le site et la connaissance des publics que demande « Lirandel 2032 » ; l'application suit, parce que sa date est imposée ; P1 est financé par son mécène, ce qui permet de l'engager dès 2029, avant le vote du budget 2030 ; la billetterie se décide dès 2029-2030 mais se remplace à l'automne 2030, seule fenêtre possible avant la fin du contrat.

**Réponses tolérées**
- Autres critères pertinents (risque de ne rien faire, conformité, sobriété numérique, adhésion des utilisateurs) et autres notes, si chacune est justifiée par l'annexe 1.2 ; pondération simple des critères acceptée.
- Outil des engagements avancé en 2029-2030 avant le référentiel des publics, si la réponse justifie ce choix par la gravité des erreurs et respecte la limite de deux projets importants.
- Schéma directeur présenté sous la forme d'une feuille de route pluriannuelle révisée chaque année, si les étapes et les productions sont présentes.
- Mention d'un comité stratégique du SI permanent, qui prolonge le comité de pilotage de la démarche.

**Erreurs fréquentes**
- *Schéma directeur confondu avec un plan de projet* ou réduit à la liste des six projets (ET-07 ; F01 § 8).
- *Stratégie du SI réduite à une liste d'outils*, sans lien avec les objectifs de « Lirandel 2032 » (ET-06 ; `JUR-G02`).
- *Démarche récitée sans adaptation* à la saisonnalité ni au vote annuel du budget (`JUR-T01`).
- *Ordre incompatible avec les contraintes* : mise en service en juin, billetterie changée en janvier, trois projets importants menés de front (`JUR-T08`).
- *Chiffrage des projets, calcul de rentabilité ou analyse stratégique du secteur du spectacle* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Schéma directeur et portefeuille de projets | démarche, horizon, arbitrage valeur / risque / charge | F01 § 3 ; ET-07 | notion de cours |
| Comitologie du SI | comité de pilotage, comité stratégique | F02 § 6 | notion de cours |

---

### 1.2 – Le diagnostic de la maturité numérique (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.d` « Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) ».

**Annexes mobilisées** : annexes 1.3 (auto-évaluation, constats du responsable des SI, demande de la présidente) et 1.9 (maturité numérique, CMMI, COBIT 2019, MAGNum 2026).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois limites de l'auto-évaluation, chacune appuyée sur un fait de l'annexe 1.3 (1 pt pour trois ; 0,5 pour deux) | 1 |
| a-2 | Apport d'un référentiel de maturité (niveaux décrits, preuves, comparabilité, cible) et choix de CMMI ou de COBIT 2019 justifié par la situation du Festival ; référentiel distingué d'une norme | 0,5 |
| a-3 | Grille à quatre niveaux différenciés pour les deux domaines : descripteurs concrets et propres à chaque domaine, progression lisible d'un niveau à l'autre (1 pt si les huit cases sont différenciées ; 0,5 si les descripteurs sont génériques ou communs aux deux domaines) | 1 |
| a-4 | Festival situé sur la grille pour chaque domaine, niveau justifié par les constats de l'annexe 1.3 et écart avec le « niveau 4 » déclaré | 0,5 |

**Réponse attendue**

*Trois limites de l'auto-évaluation* (1 pt)

| Limite | Faits de l'annexe 1.3 | Conséquence |
|---|---|---|
| **1. Une évaluation déclarative, sans preuve** | notes données « en une heure », sans pièce ; les constats les contredisent : quatre fichiers de spectateurs non reliés et environ 300 doublons sur 1 000 fiches pour une note de 4 ; plannings techniques dans des tableurs personnels et trois conflits découverts le jour même pour une autre note de 4 | le conseil prendrait ses décisions sur une impression, ce que refuse la présidente (« un vrai diagnostic ») |
| **2. Des évaluateurs juges et parties** | chaque chef de service note son propre domaine ; aucun regard extérieur ni croisé | biais favorable : aucune note sous 3 |
| **3. Une échelle sans définition des niveaux ni référentiel** | seuls « débutant » et « excellent » sont définis ; aucun référentiel cité ; un « niveau 4 » global sans règle de calcul | les notes ne sont ni comparables entre domaines ni d'une année à l'autre ; aucune cible ne peut en être tirée |
| Autre limite admise : **la possession d'outils confondue avec la maturité** | « une billetterie en ligne, un site, une plateforme vidéo… : nous sommes très numériques » ; « toutes les répétitions sont saisies » | la maturité porte sur des processus maîtrisés et mesurés, pas sur le nombre d'outils |

*Ce qu'apporte un référentiel de maturité* (0,5 pt)

Évaluer la **maturité**, c'est situer chaque domaine, preuves à l'appui, sur une échelle de **niveaux décrits**, pour fixer une **cible** et des priorités (annexe 1.9 ; F01 § 5). Un **référentiel** apporte une échelle commune et définie, des critères observables pour chaque niveau, une règle de preuve, une comparaison possible dans le temps et avec d'autres organisations, et la crédibilité que demande le conseil. Ce n'est pas une norme : CMMI et COBIT 2019 sont des référentiels publiés par l'ISACA et sa filiale, que l'on adapte (F02 § 1 ; ET-01).

**Choix recommandé : CMMI**, dont les cinq niveaux de maturité (initial, géré, défini, géré quantitativement, en optimisation) décrivent la façon dont les processus sont définis, partagés puis mesurés : c'est exactement ce qui manque au Festival, dont les outils existent mais dont les pratiques dépendent des personnes. Il s'adapte à une petite structure et à quelques domaines. **COBIT 2019**, qui évalue la capacité de processus de gouvernance et de management de 0 à 5 sur un ensemble de 40 objectifs, est plus complet mais lourd pour un pôle SI de cinq personnes ; il se justifierait si le conseil voulait d'abord évaluer la gouvernance du SI.

*La grille de maturité* (1 pt)

| Niveau | Relation avec les publics | Exploitation des productions |
|---|---|---|
| **1 – Dispersé** | chaque fichier vit seul ; aucune vue d'ensemble d'un spectateur ; doublons inconnus ; les actions vers les publics se décident sans données | chacun planifie dans ses propres outils ; chaque production se prépare selon les habitudes de son régisseur ; les conflits de salle ou d'équipe se découvrent le jour même |
| **2 – Outillé par service** | chaque canal (billetterie, boutique, dons, vidéo) a son outil et ses règles ; les fichiers sont rapprochés à la main, ponctuellement, pour une action | un outil commun pour une partie de l'activité (les répétitions) ; les plannings techniques, même tenus à part, sont rapprochés avant chaque production, si bien que les conflits de salle ou d'équipe sont repérés à l'avance ; pratiques répétées mais non écrites |
| **3 – Défini et partagé** | un référentiel unique des publics : chaque spectateur une seule fois, règles de saisie communes, un responsable des données ; les canaux l'alimentent automatiquement | toutes les ressources sont planifiées dans l'outil commun ; une procédure écrite et commune de préparation d'une production ; rôles fixés |
| **4 – Piloté par la mesure** | la qualité des fichiers, le renouvellement, la fidélité et la part des jeunes sont mesurés et servent à décider des actions et à suivre « Lirandel 2032 » | le respect des plannings et les conflits sont mesurés ; un retour d'expérience après chaque festival améliore la procédure |

Un niveau n'est atteint que si toutes ses exigences sont satisfaites, comme dans les modèles de maturité.

*Le Festival sur la grille* (0,5 pt)

- **Relation avec les publics : niveau 2.** Chaque canal est outillé et la lettre d'information est préparée par une fusion manuelle de tableurs deux fois par an ; le niveau 3 n'est pas atteint : aucun référentiel, environ 30 % de doublons dans l'échantillon, aucun indicateur.
- **Exploitation des productions : niveau 1**, avec un acquis du niveau 2 : les répétitions sont dans le logiciel de planification, mais les plannings techniques restent dans des tableurs personnels jamais rapprochés (trois conflits découverts le jour même en 2028) et les productions se préparent sans procédure.

L'écart avec le « niveau 4 » déclaré est de deux niveaux pour les publics et de trois pour les productions. Le diagnostic confirme la priorité du référentiel des publics (question 1.1) et montre une action rapide sans nouveau projet : saisir tous les plannings techniques dans le logiciel de planification existant et écrire la procédure de préparation d'une production.

**Réponses tolérées**
- COBIT 2019 retenu, s'il est justifié (par exemple par la demande de la présidente, qui porte sur la gouvernance) et si sa lourdeur est reconnue ; MAGNum 2026 mentionné en complément, comme modèle de maturité de la gouvernance du numérique.
- Intitulés de niveaux repris de CMMI (initial, géré, défini, géré quantitativement), si les descripteurs sont propres à chaque domaine.
- Relation avec les publics située au niveau 1, si la réponse s'appuie sur l'absence de toute vue d'ensemble et sur les doublons ; exploitation située « entre 1 et 2 », si la règle de positionnement est expliquée ; exploitation située au niveau 2, si le candidat a construit un niveau 2 que le Festival atteint.

**Erreurs fréquentes**
- *Grille sans niveaux différenciés* (descriptif plat) ou identique pour les deux domaines (F01 § 5 et § 8).
- *CMMI présenté comme une certification* ou référentiel confondu avec une norme (ET-01 ; `JUR-S06`).
- *Confusion entre maturité et équipement* : « le Festival a beaucoup d'outils, il est donc mature » (`JUR-T03`).
- *Positionnement sans preuve* tirée des constats (`JUR-T08`).
- *Gestion des compétences des équipes ou démarche de certification* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CMMI | cinq niveaux de maturité, en principe | `cmmi_v3` ; F01 § 5 ; F02 § 5 | en vigueur [S pour la version] |
| COBIT 2019 | capacité des processus de 0 à 5, 40 objectifs, en principe | `cobit_2019` ; F02 § 3 | en vigueur [V] |
| MAGNum 2026 | modèle de maturité de la gouvernance du numérique, 13 vecteurs, en appui | `magnum_2026` ; F01 § 5 | en vigueur [S] |

---

### 1.3 – Le processus d'engagement d'un artiste et le surtitrage automatique (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.f` « Analyse des processus métiers et rôle des architectures SI dans leur rationalisation » ; `1.3.d` « Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (étapes, faits de 2028), 1.5 (surtitres actuels, proposition de LYRÉVIA, essais, réserves), 1.1 (système d'information) et 1.9 (processus et architecture, intelligence artificielle, RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois dysfonctionnements du processus d'engagement, chacun avec sa cause et sa conséquence chiffrée par l'annexe 1.4 (0,5 pour trois ; 0 pour moins) | 0,5 |
| a-2 | Rôle de l'architecture : saisie unique d'un dossier d'engagement de référence, outil qui le porte, échanges automatiques vers la planification, la paie et le PGI, suivi de l'avancement | 0,5 |
| b-1 | Fonctionnement expliqué : chaîne captation – reconnaissance de la parole – traduction – affichage ; modèles d'apprentissage automatique entraînés sur des exemples ; résultat probable, non garanti exact | 0,5 |
| b-2 | Deux limites pour un opéra, appuyées sur les essais et les réserves de l'annexe 1.5 (0,5 pour deux limites justifiées ; 0 pour une seule, le barème n'admettant pas le quart de point) | 0,5 |

**Réponse attendue**

*Trois dysfonctionnements du processus d'engagement* (0,5 pt)

Un **processus** est un enchaînement d'activités déclenché par un événement (ici, la proposition artistique) et qui produit un résultat (un artiste présent, logé et payé) (annexe 1.9 ; F03 § 2).

| Dysfonctionnement | Cause | Conséquences (annexe 1.4) |
|---|---|---|
| **1. Des ressaisies à chaque étape** | aucune donnée de référence : dates, cachet et identité sont recopiés environ cinq fois (contrat, planning, réservation, tableur, paie) | 40 contrats aux dates différentes du planning ; un hôtel réservé pour la mauvaise semaine |
| **2. Une fin de chaîne manuelle et tardive** | paie alimentée en fin de mois par ressaisie du contrat et du tableur ; notes de frais sur papier remises après le départ | 25 artistes payés plus d'un mois après leur dernière représentation ; environ 600 notes de frais saisies à la main dans le PGI |
| **3. Aucun suivi partagé** | l'information est dans des messageries et des tableurs individuels (confirmations d'hôtel dans la messagerie de l'assistante) | personne ne sait où en est un engagement (« interroger trois personnes ») ; dépendance aux personnes ; données personnelles des artistes copiées dans plusieurs messageries et tableurs, plus difficiles à protéger et à tenir à jour (RGPD, en principe) |

*Le rôle de l'architecture du SI* (0,5 pt)

L'architecture du SI organise les applications et leurs échanges : une donnée de référence a **un seul propriétaire**, elle est **saisie une fois** et circule par des **échanges automatiques** (annexe 1.9 ; F03 § 1 et § 3). Pour l'engagement d'un artiste :
- un **dossier d'engagement de référence** (artiste, dates, cachet, hébergement, défraiements), saisi une seule fois par l'administratrice de production dès l'accord, porté par l'outil des engagements (projet P5) ;
- des **échanges automatiques** : les dates vers le logiciel de planification, le cachet et les défraiements vers le logiciel de paie, les frais vers le PGI ; plus aucune ressaisie ;
- un **circuit de validation et des états suivis** (proposé, accepté, contrat signé, hébergement réservé, payé), visibles par la direction artistique, la production, la paie et la comptabilité ;
- la **dématérialisation** des réservations et des justificatifs de frais, rattachés au dossier.

La rationalisation porte sur le processus autant que sur l'outil : supprimer les étapes de recopie avant d'informatiser. Aucun détail technique des échanges n'est attendu.

*Le fonctionnement du surtitrage automatique* (0,5 pt)

Le dispositif de LYRÉVIA enchaîne trois traitements : (1) la **captation** du chant ; (2) la **reconnaissance de la parole** : un modèle d'**apprentissage automatique**, entraîné par l'éditeur sur des enregistrements de voix, associe au son la suite de mots la plus probable ; (3) la **traduction automatique** : un second modèle, entraîné sur de grands volumes de textes et de leurs traductions, produit la traduction la plus probable en anglais, en allemand et en espagnol ; puis l'**affichage**, environ trois secondes après le chant, sur l'écran et, en option, sur les téléphones (annexe 1.5 ; F13 § 1). Ces modèles ne suivent pas des règles écrites : leur résultat est **probable, non garanti exact**, et d'autant plus fiable que la situation ressemble aux exemples d'entraînement (annexe 1.9).

*Deux limites pour un opéra* (0,5 pt)

- **Une fiabilité insuffisante sur la voix chantée** : environ 95 % de phrases correctes sur un texte parlé, mais environ 55 % sur les airs rapides et les ensembles, et la moitié sur un italien ancien ; la voix lyrique (voyelles tenues, orchestre, plusieurs chanteurs, langue ancienne) s'éloigne des voix parlées sur lesquelles les modèles ont été entraînés ; en direct, aucune relecture humaine n'est possible, et un contresens s'affiche devant 2 000 spectateurs.
- **Un dispositif qui ignore ce que l'on sait déjà** : le livret est connu à l'avance, mais LYRÉVIA ne le demande pas ; deviner le texte ajoute des erreurs là où la surtitreuse travaille sur un texte sûr.
- Autres limites admises : le **décalage d'environ trois secondes**, gênant dans les passages rapides ou comiques ; la traduction d'un texte poétique et dramatique, qui demande des choix d'interprète ; la dépendance à un jeune éditeur.

Recommandation : pas de surtitrage automatique en direct pour l'opéra ; un essai limité aux concerts-lectures de l'auditorium, ou une machine utilisée pour préparer un premier jet de traduction du livret, validé par la surtitreuse. Les personnes qui utilisent le dispositif doivent en connaître les limites (maîtrise de l'IA, AI Act, en principe).

**Réponses tolérées**
- Dysfonctionnements regroupés autrement (absence de propriétaire du processus, dépendance à l'assistante de production), s'ils s'appuient sur l'annexe 1.4.
- Cartographie du processus en couloirs (format libre, BPMN admis) en appui de l'analyse, non exigée.
- Traduction automatique rapprochée des modèles qui produisent du texte, si la réponse ne présente pas le dispositif comme infaillible et distingue reconnaissance et traduction.

**Erreurs fréquentes**
- *Dysfonctionnements décrits sans cause ni conséquence* (`JUR-T03`).
- *Architecture réduite à l'achat d'un logiciel*, sans saisie unique ni échanges (ET-20).
- *IA présentée comme infaillible* ou opportunités sans limites (ET-19) ; *apprentissage automatique confondu avec l'IA générative* ou avec un système à règles (ET-09).
- *Règles du droit du travail ou de la paie des artistes, droits sur les livrets ou les traductions* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Processus, cartographies, urbanisation | saisie unique, propriétaire de la donnée, échanges | F03 § 1 à § 3 | notion de cours |
| BPMN | notation des processus, en appui | `bpmn_2_0_2` ; F03 § 2 | en vigueur [V] |
| Apprentissage automatique | modèle entraîné, résultat probable | F13 § 1 et § 3 | notion de cours |
| AI Act | maîtrise de l'IA, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | en vigueur, application échelonnée [V] |
| RGPD | données des artistes, en principe | `rgpd` ; F15 | en vigueur [V] |

---

### 1.4 – La négociation du renouvellement du contrat avec VELDRASSE Services (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.d` « Méthodologie de négociation contractuelle et analyse des risques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.6 (extraits du contrat, notes du responsable des SI, incidents de 2028, offre « premium »), 1.1 (calendrier du festival et des ventes) et 1.9 (contrats avec une ESN et négociation, ITIL).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois objectifs du Festival, hiérarchisés et appuyés sur l'annexe 1.6, chacun avec sa marge de négociation (position idéale, position acceptable, point de rupture) (1 pt pour trois objectifs avec leur marge ; 0,5 pour trois objectifs sans marge ou deux avec marge) | 1 |
| a-2 | Deux risques de la négociation, propres au cas (dépendance et faible poids du Festival, calendrier, engagement sans mesure), avec la parade | 0,5 |
| a-3 | Solution de repli réaliste en cas d'échec, préparée avant la négociation | 0,5 |

**Réponse attendue**

Le contrat est un contrat d'**infogérance** : VELDRASSE Services prend en charge durablement le support et l'exploitation des serveurs et du réseau ; sa valeur tient aux **niveaux de service** qu'il garantit (F04 § 1 et § 3). Or ces niveaux s'arrêtent à 18 h et le vendredi, alors que presque toutes les représentations ont lieu le soir ou le week-end : les deux incidents graves de juillet 2028 n'ont été traités que le lundi. Préparer la négociation, c'est fixer des **objectifs hiérarchisés**, la **marge** de chacun, les **contreparties** possibles, les **risques** et la **solution de repli** (annexe 1.9).

*Trois objectifs et leur marge* (1 pt)

| Priorité | Objectif | Position idéale | Position acceptable | Point de rupture |
|---|---|---|---|---|
| 1 | **Un service renforcé pendant les périodes critiques seulement** (les cinq semaines du festival et une semaine autour de l'ouverture des ventes) : astreinte les soirs et les week-ends sur les applications critiques (contrôle des billets, guichets, réseau des lieux) | prise en charge d'un incident bloquant en 15 minutes et contournement avant l'ouverture des portes | prise en charge en 30 minutes, de 18 h à minuit et le week-end, pendant le festival seulement | aucun engagement les soirs de festival : c'est la situation de 2028 |
| 2 | **Un coût maîtrisé** : un renfort saisonnier ajouté au forfait plutôt que le « premium » toute l'année | renfort compris dans un forfait d'environ 180 000 € par an, en échange d'une durée de trois ans | jusqu'à 200 000 € par an, plafond fixé par M. BROSSELIN | « premium » à 300 000 € par an, ou tout montant au-delà de 200 000 € |
| 3 | **Une prestation pilotée** : indicateurs mesurés, comité de suivi, bilan après chaque festival, pénalités sur le délai de prise en charge pendant les périodes critiques, documentation et réversibilité | indicateurs mensuels, comité trimestriel, bilan en septembre, pénalités appliquées | indicateurs et bilan après le festival, pénalités différées à la deuxième année | aucun engagement mesurable : un nouvel « au mieux » |

L'argument central est l'intérêt commun : VELDRASSE Services est peu sollicitée par ses autres clients en juillet et en août, le renfort utilise donc des capacités disponibles ; le Festival peut offrir en contrepartie une durée de trois ans et un calendrier des périodes renforcées connu un an à l'avance.

Indicateurs de suivi proposés pour l'objectif 3 :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Taux de prise en charge dans le délai des incidents bloquants des périodes renforcées** | incidents bloquants pris en charge en 30 minutes au plus / incidents bloquants des périodes renforcées × 100 | outil de suivi des demandes de l'ESN, contre-vérifié par le journal des incidents du pôle SI | hebdomadaire pendant le festival et autour de l'ouverture des ventes ; bilan en septembre | au moins 95 % | processus |
| **Nombre de représentations perturbées par un incident du SI** | nombre de représentations retardées ou dont l'accueil a été perturbé par un incident du SI | rapports de soirée de la régie et journal des incidents du pôle SI | après chaque représentation ; bilan en septembre | 0, contre 2 soirées perturbées en juillet 2028 | client |

*Deux risques de la négociation* (0,5 pt)

- **Un rapport de force défavorable** : peu d'alternatives (deux ESN sans expérience du spectacle, six mois pour changer) et un Festival qui pèse environ 3 % du chiffre d'affaires de l'ESN ; VELDRASSE Services peut refuser la modulation et maintenir son « premium ». Parade : montrer l'intérêt de l'ESN (capacités libres l'été), offrir des contreparties (durée, visibilité) et préparer une solution de repli crédible avant d'ouvrir la négociation.
- **Un calendrier serré** : le renouvellement s'examine au plus tard fin juin 2029, en pleine préparation du festival, et le festival 2029 se déroule encore sous l'ancien contrat ; une négociation tardive obligerait à accepter n'importe quelle offre. Parade : ouvrir la négociation dès mars 2029 et demander un avenant couvrant déjà l'été 2029.
- Autre risque admis : **obtenir un engagement sans substance** (un horaire élargi sans délai mesuré ni pénalité), ou négocier le seul prix ; les incidents de 2028 se reproduiraient.

*La solution de repli* (0,5 pt)

Si la négociation échoue, le Festival **reconduit pour un an le contrat de base**, qui suffit le reste de l'année, et **organise lui-même la couverture des soirées critiques** : astreinte du pôle SI pendant les cinq semaines du festival, procédures de contournement préparées (vérification manuelle des billets, guichet de secours), contacts directs avec l'éditeur de la billetterie ; il prépare en parallèle, pour 2030, l'arrivée d'un autre prestataire, sans procédure de choix à détailler. Si l'ESN refuse même cette reconduction, le Festival achète un renfort ponctuel pour le festival 2030 à un autre prestataire et prépare le changement, sans procédure de choix à détailler : la solution reste entre ses mains. Cette solution doit être prête avant de négocier : c'est elle qui rend crédible le point de rupture. Le « premium » à 300 000 € n'est pas une solution de repli : il dépasse le plafond fixé par le directeur général.

**Réponses tolérées**
- Autres objectifs pertinents (réversibilité et documentation, avenant pour l'été 2029, surveillance des serveurs pendant les captations du soir), si chacun porte une marge.
- Marges exprimées autrement (délais, horaires, montants), si la position idéale, la position acceptable et le point de rupture sont distingués.
- Solution de repli fondée sur un renfort ponctuel acheté pour le seul festival à un autre prestataire, sans procédure de choix détaillée.

**Erreurs fréquentes**
- *Négociation réduite au prix* ou acceptation du « premium » toute l'année, contraire au plafond du directeur général (F04 § 6).
- *Objectifs sans marge* ou sans point de rupture (`JUR-T03`).
- *SLA sans mesure ni conséquence*, ou confondu avec un accord interne entre équipes (ET-22 ; F04 § 7).
- *Régie, forfait et infogérance confondus* (ET-31).
- *Analyse juridique des clauses, procédure de choix d'un nouveau prestataire, plan de continuité complet* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Infogérance ; typologie des contrats | prise en charge durable, niveaux de service | F04 § 1 ; ET-31 | notion de cours |
| Niveaux de service, pénalités, gouvernance de la relation | SLA mesurables, comités, indicateurs | F04 § 3 et § 5 ; ET-22 | notion de cours |
| Risques de la relation | dépendance, dérive de qualité | F04 § 6 | notion de cours |
| ITIL | gestion des services et des niveaux de service, en principe | `itil` ; F02 § 5 | en vigueur [V] |

---

### 1.5 – La méthode du projet « Lirandel en poche » (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.b` « Méthodologies de gestion de projet (cycle en V, agile, hybride) ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.7 (fiche de lancement), 1.2 (contraintes de mise en service, dépendances), 1.1 (académie au printemps) et 1.9 (méthodes de projet, Scrum).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Les trois approches comparées au regard du cas : besoins flous côté publics, exigences fixes côté contrôle des billets, date intangible, agence qui livre toutes les deux semaines, demandeur peu disponible | 0,5 |
| a-2 | Approche recommandée et justifiée (hybride attendue), avec la date effective de mise en service avant le 1er mai 2030 | 0,5 |
| a-3 | Deux rôles du projet, attribués aux acteurs du cas avec leur responsabilité | 0,5 |
| a-4 | Deux jalons datés, chacun avec la décision qu'il porte | 0,5 |

**Réponse attendue**

*Comparaison des trois approches* (0,5 pt)

| Approche | Principe (annexe 1.9 ; F05 § 2) | Atouts pour « Lirandel en poche » | Limites pour « Lirandel en poche » |
|---|---|---|---|
| **Cycle en V** | phases successives (besoin, spécifications, conception, réalisation), tests en miroir, recette finale | convient aux exigences fixes du contrôle des billets (format imposé, lecture sans réseau, aucune erreur), qui se spécifient et se recettent formellement | les besoins des publics sont flous : spécifier tout dès 2029 figerait de mauvais choix ; recette tardive, sans temps pour corriger avant la date intangible (effet tunnel) |
| **Méthode agile** (Scrum) | livraisons courtes et fréquentes, priorités revues avec le métier, périmètre ajusté | l'agence livre déjà toutes les deux semaines ; les jeunes de l'académie et les bénévoles peuvent tester chaque version ; à date fixe, on livre ce qui a le plus de valeur | exige un Product Owner disponible, alors que la responsable de la billetterie est très prise de la mi-janvier à fin août, en pleine période de réalisation ; le billet ne peut pas être « découvert » au fil des itérations |
| **Approche hybride** | parties stables en V, parties évolutives en itérations | sécurise le billet et le contrôle, laisse évoluer programme, plan et alertes | demande de coordonner deux rythmes et de fixer tôt la frontière entre les deux |

*Recommandation : l'approche hybride* (0,5 pt)

- **Socle « billet et contrôle » en V** : spécifié avec l'éditeur de la billetterie et le contrôle des billets, recetté sur les lecteurs réels, sans réseau ; ce socle doit être reconduit sans changement quand la billetterie sera remplacée fin 2030 (question 1.1).
- **Fonctions destinées aux publics en itérations de deux semaines** : programme, plan des lieux, alertes, puis surtitres en option si l'essai de la question 1.3 le justifie ; les priorités sont revues à chaque livraison, les jeunes de l'académie et les bénévoles testent.
- **Date fixe, périmètre ajustable** : aucune mise en service n'étant possible de mai à août (annexe 1.2), l'application doit être en service **avant le 1er mai 2030** ; ce qui n'est pas prêt est reporté à une version de l'automne 2030, sauf le socle billet, qui n'est pas négociable.

*Deux rôles* (0,5 pt)

- **Sponsor : M. Antoine BROSSELIN**, directeur général : arbitre le périmètre, porte l'engagement envers le mécène, décide de la mise en service.
- **Product Owner (maîtrise d'ouvrage) : la responsable de la billetterie et des publics**, qui fixe et ordonne les fonctions attendues, avec un suppléant désigné (par exemple à la communication) pour sa période chargée de la mi-janvier à fin août.
- Autres rôles admis : **chef de projet côté Festival : M. Julien TERNAVAUX** (coordination avec la billetterie, le contrôle des billets et le référentiel des publics) ; **maîtrise d'œuvre : l'agence**, avec ses développeurs et son Scrum Master ; **utilisateurs testeurs** : jeunes de l'académie et bénévoles.

*Deux jalons* (0,5 pt)

| Jalon | Date | Décision |
|---|---|---|
| **J1 – Spécifications du billet et du contrôle validées** | octobre 2029 | format du code et lecture sans réseau arrêtés avec l'éditeur de la billetterie ; l'agence peut réaliser le socle |
| **J2 – Recette du billet sur les lecteurs du contrôle** | début mars 2030, après le gel de la billetterie (1er décembre – 28 février) | essai réel lors d'un concert à l'auditorium, réseau coupé ; le socle est accepté ou corrigé |
| **J3 – Tests par les jeunes de l'académie et décision de mise en service** | début avril 2030 | périmètre de la première version arrêté ; mise en service décidée ou fonctions reportées |
| **J4 – Mise en service** | au plus tard le 30 avril 2030 | application disponible pour le festival de juillet 2030 |
| **J5 – Bilan** | septembre 2030 | retours des spectateurs et des bénévoles, contenu de la version d'automne |

**Réponses tolérées**
- Méthode agile recommandée, si la réponse traite le socle du billet par des critères d'acceptation stricts et un Product Owner suppléé pendant sa période chargée.
- Rôles nommés maîtrise d'ouvrage et maîtrise d'œuvre plutôt que Product Owner et équipe de développement.
- Autres jalons pertinents (choix du contrat avec l'agence, mise en service d'une version d'essai pour les bénévoles), s'ils sont datés et portent une décision.

**Erreurs fréquentes**
- *Récitation des phases du cycle en V* sans lien avec le cas (`JUR-T01` ; F05 § 9).
- *Agile présentée comme l'absence de méthode ou de spécification* (ET-32).
- *Rôles Scrum faux* (Scrum Master présenté comme chef hiérarchique) (F05 § 9).
- *Mise en service prévue en juillet 2030*, au mépris de l'interdiction de mise en service de mai à août (`JUR-T08`).
- *Diagramme de Gantt, chiffrage ou liste des risques du projet* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle en V, agile, hybride ; critères de choix | stabilité du besoin, criticité, disponibilité des métiers | F05 § 2 | notion de cours |
| The Scrum Guide | Product Owner, Scrum Master, Developers, sprints | `scrum_guide_2020` ; F05 § 2.2 | en vigueur [V] |
| Acteurs du projet | sponsor, maîtrise d'ouvrage, maîtrise d'œuvre | F05 § 1 ; ET-32 | notion de cours |
| RGPD | identité, billets et position des spectateurs, en principe | `rgpd` ; F15 | en vigueur [V] |

---

### 1.6 – Les outils de gestion des connaissances au service des reprises et des bénévoles (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.8 (témoignages, intranet et espace de stockage), 1.1 (système d'information, bénévoles) et 1.9 (outils de gestion des connaissances, RGPD).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Premier outil (GED des dossiers de production attendue) : savoirs conservés, utilisateurs, raccordement aux applications existantes, tirés de l'annexe 1.8 | 0,5 |
| a-2 | Deuxième outil (wiki de l'accueil et des bénévoles attendu) : savoirs, utilisateurs, raccordement | 0,5 |
| a-3 | Troisième outil (forum ou intranet refondu) : savoirs, utilisateurs, raccordement ; règles de mise à jour qui montrent que la gestion des connaissances ne se réduit pas à un outil | 0,5 |

**Réponse attendue**

La **gestion des connaissances** organise la conservation et le partage des savoirs de l'organisation ; elle combine des **outils**, des **processus** (qui verse, qui valide, quand) et une **culture du partage**, et ne se réduit pas à un outil documentaire (annexe 1.9 ; F06 § 2 ; ET-21). Au Festival, deux savoirs se perdent : les **dossiers des productions**, explicites mais dispersés (clés USB, messageries, groupes personnels), et les **savoir-faire de l'accueil**, tacites et transmis oralement à des bénévoles renouvelés à 60 % chaque été.

| Outil | Savoirs conservés | Utilisateurs | Raccordement aux applications existantes |
|---|---|---|---|
| **1. GED des dossiers de production** | plans de lumière, conduites, notes de mise en scène, plans d'implantation et photos de plateau de chaque production, avec leurs versions ; plan de classement par production, année et lieu, métadonnées (œuvre, metteur en scène, date de création, reprises) | directeur technique, régisseurs, régie de production ; metteurs en scène invités en lecture ; droits d'accès par profil | organisée dans l'espace de stockage de la suite bureautique en ligne, aujourd'hui inorganisé ; chaque production du logiciel de planification renvoie à son dossier ; les photos sont versées depuis les téléphones dans le dossier de la production, et non plus dans un groupe de messagerie personnel ; le versement du dossier complet devient une étape obligatoire de la clôture d'une production, contrôlée par le directeur technique. Les deux reprises annuelles ne demandent plus trois semaines de reconstitution |
| **2. Wiki de l'accueil et des bénévoles** | consignes d'accueil et de placement par lieu, conduite à tenir quand un billet ne passe pas, astuces des anciens mises par écrit (passage du tacite à l'explicite) | 350 bénévoles, dont environ 60 % nouveaux chaque été, chargée des bénévoles, bénévoles référents qui rédigent et mettent à jour | consultable sur téléphone pendant le festival, avec un compte bénévole créé chaque printemps dans la suite bureautique en ligne (à prévoir) ; lien depuis l'intranet ; la page « billet illisible » reprend la procédure du contrôle des billets ; relecture des pages chaque printemps par la chargée des bénévoles et les référents |
| **3. Forum de questions et réponses** | questions posées pendant le festival et réponses des anciens et de la chargée des bénévoles ; questions des techniciens sur les reprises | bénévoles, chargée des bénévoles, techniciens | accessible depuis l'intranet et le téléphone ; les réponses les plus fréquentes sont versées dans le wiki après chaque festival ; il remplace les appels répétés à la chargée des bénévoles et le groupe de messagerie personnel des techniciens |

Autre troisième outil admis : **l'intranet refondu en portail unique**, avec un responsable et une règle de mise à jour, qui donne accès à la GED, au wiki et aux informations du festival, et dont les 120 pages non tenues depuis 2023 sont triées (supprimées ou reprises dans le wiki).

Les photos et les documents où figurent des artistes, des techniciens ou des bénévoles sont des données personnelles : les droits d'accès les réservent aux équipes concernées (RGPD, en principe).

**Réponses tolérées**
- Choix de trois outils différents (par exemple GED, wiki et intranet, ou GED, forum et intranet), si chacun traite un savoir de l'annexe 1.8 avec ses utilisateurs et son raccordement.
- Mention du modèle SECI (externalisation des astuces des anciens, combinaison dans la GED et le wiki), en appui.
- Mention d'un responsable de chaque outil et d'indicateurs d'usage, si la réponse reste centrée sur l'intégration au SI.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil documentaire*, sans règle de versement ni de mise à jour (ET-21 ; limite du programme).
- *Outils sans raccordement* au logiciel de planification, à la suite bureautique ou à l'intranet (`JUR-T08`).
- *Produit du marché nommé* au lieu d'une catégorie d'outil (ET-01).
- *Gestion des compétences des bénévoles ou règles de sécurité des lieux* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Outils de gestion des connaissances | GED, wiki, forum, intranet ; architecture fonctionnelle | F06 § 2.1 et § 3 ; ET-21 | notion de cours |
| Gouvernance du dispositif | rôles, règles de mise à jour | F06 § 2.2 | notion de cours |
| Modèle SECI (Nonaka et Takeuchi) | savoirs tacites et explicites, en appui | `nonaka_takeuchi_seci` ; F06 § 1 | publié [V pour les quatre modes] |
| RGPD | photos et documents montrant des personnes, en principe | `rgpd` ; F15 | en vigueur [V] |
