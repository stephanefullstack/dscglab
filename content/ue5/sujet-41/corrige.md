# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 41

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Planifier, gouverner et faire évoluer le système d'information | 14 | 1.1 à 1.6 | `exercices/ex121_planification_maturite_engagement_surtitrage_infogerance_application_reprises` |
| 2 – Organiser, analyser et héberger les données et maîtriser les coûts du SI | 13 | 2.1 à 2.4 | `exercices/ex122_lac_publics_tarif_jeunes_captations_nuage_cout_billetterie` |
| 3 – Auditer, fiabiliser, sécuriser et mesurer l'empreinte du système d'information | 13 | 3.1 à 3.5 | `exercices/ex123_audit_donateurs_billets_jetons_recettes_acces_continuite_empreinte` |
| **Total** | **40** | | |

---

## DOSSIER 1 – PLANIFIER, GOUVERNER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)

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

---

## DOSSIER 2 – ORGANISER, ANALYSER ET HÉBERGER LES DONNÉES ET MAÎTRISER LES COÛTS DU SI (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le projet de lac de données et l'architecture des données des publics | `2.1.c` Architectures orientées données (datawarehouse, datalake, etc.) | 4 |
| 2.2 La chaîne de valeur des données au service de la question du conseil | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation | 4 |
| 2.3 Les captations, l'informatique en nuage et la souveraineté | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique | 2,5 |
| 2.4 Le coût total de possession des deux options de billetterie | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI | 2,5 |
| **Dossier 2 – Organiser, analyser et héberger les données et maîtriser les coûts du SI** |  | **13** |

---

### 2.1 – Le projet de lac de données et l'architecture des données des publics (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.c` « Architectures orientées données (datawarehouse, datalake, etc.) », appliquée au choix d'une architecture des données des publics proportionnée aux besoins et aux moyens d'une association. Limites : aucun modèle de données, aucune requête, aucun dimensionnement technique, aucun choix d'éditeur.

**Annexes mobilisées** : annexe 2.1 (note du responsable de la communication : lac « pour tout garder », sans tri ni limite de durée, captations comprises, analyses « ensuite » ; inventaire de sept sources sans identifiant commun ; acheteur seul enregistré, date de naissance renseignée par un acheteur sur trois ; quatre besoins des services ; pôle SI de cinq personnes sans spécialiste des données) ; annexe 2.5 (RGPD, DAMA-DMBOK) ; annexe 1.1 (objectifs 1 et 2 de « Lirandel 2032 », SI et pôle SI).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Entrepôt de données, lac de données et référentiel de données maîtres définis et distingués (finalité, état des données, moment où leur structure est fixée), présentés comme complémentaires | 1 |
| 2 | Projet de lac apprécié au regard de trois besoins de l'annexe 2.1 : pour chacun, ce dont il a besoin et ce que le lac n'apporte pas | 1 |
| 3 | Projet apprécié au regard des moyens et des principes : pôle SI sans spécialiste, risque de « marécage », outil qui ne « trouve » rien seul, « tout garder » contraire à la minimisation et à la conservation limitée | 0,5 |
| 4 | Architecture proportionnée : référentiel unique des publics, alimentation et nettoyage, entrepôt (ou magasin de données) des publics, restitution, avec le rôle de chaque composant et une gouvernance (propriétaire, dictionnaire) | 1 |
| 5 | Deux données à ne pas verser, justifiées (journaux de connexion bruts, montants nominatifs des dons, captations vidéo, commentaires libres nominatifs) | 0,5 |

**Réponse attendue**

**Les architectures orientées données** (item 1) organisent le stockage des données selon l'usage qu'on veut en faire (F07 § 1 et § 6.2) :
- l'**entrepôt de données** est une base orientée sujet, intégrée, historisée et non volatile : les données y arrivent nettoyées et rapprochées, selon une structure fixée à l'avance (des faits mesurés, comme les billets vendus, analysés selon des axes, comme la date, le tarif, la représentation, la personne). Il sert le pilotage : des indicateurs stables, calculés toujours de la même façon ;
- le **lac de données** stocke des données brutes et variées (tables, textes, journaux, images, vidéos), sans structure imposée à l'entrée : la structure est définie au moment de la lecture. Il sert l'exploration de grands volumes hétérogènes ; sans gouvernance (catalogue, propriétaires, règles), il devient un « marécage » de données inexploitables ;
- le **référentiel de données maîtres** (*Master Data Management*, à ne pas confondre avec la gestion des terminaux mobiles) gère dans un lieu unique les données de référence partagées par plusieurs applications, ici la **personne** (spectateur, acheteur, client de la boutique, abonné, donateur) : un identifiant unique, des règles de rapprochement des fiches, un propriétaire, une diffusion aux autres outils.

Ces architectures ne sont pas des substituts : le référentiel fournit l'identifiant commun que l'entrepôt utilise ; un lac peut alimenter un entrepôt. Le DAMA-DMBOK, référentiel de bonnes pratiques et non norme, en fait des domaines distincts de la gestion des données : architecture, données de référence et données maîtres, entrepôts et informatique décisionnelle, métadonnées, qualité (annexe 2.5).

**Le projet de lac au regard de trois besoins** (item 2), parmi :
- **compter les personnes différentes, leur âge et leur fidélité** (billetterie et publics) : le problème n'est pas de stocker, mais de **rapprocher** des fiches sans identifiant commun et de **collecter** une donnée absente (l'âge des spectateurs, la billetterie n'enregistrant que l'acheteur et une date de naissance sur trois). Un lac copierait les doublons tels quels, chaque nuit ; il ne crée ni l'identifiant ni la donnée manquante. Le besoin relève d'un référentiel de données maîtres ;
- **repérer les spectateurs fidèles qui ne sont pas donateurs** (mécénat) : c'est un croisement entre la billetterie et l'outil des donateurs, qui suppose de savoir qu'une fiche d'acheteur et une fiche de donateur désignent la même personne : de nouveau le référentiel. Verser les montants nominatifs des dons dans un lac ouvert à tous lèverait l'accès réservé au service du mécénat ;
- **présenter chaque mois les mêmes indicateurs, calculés de la même façon** (directeur général) : c'est exactement la fonction d'un **entrepôt**, où les définitions sont fixées une fois (dictionnaire) et l'historique conservé ; dans un lac, chaque analyse redéfinit ses calculs, et les chiffres changent d'une présentation à l'autre, ce qu'on cherche à éviter ;
- **segmenter la lettre d'information** (communication) : les centres d'intérêt se déduisent de l'historique d'achats et d'abonnements rattaché à une personne unique, avec son accord pour recevoir la lettre : référentiel et entrepôt, pas un stockage brut.

Ces besoins portent sur des données **structurées et peu volumineuses** (quelques dizaines de milliers de fiches) qu'il faut rapprocher et fiabiliser ; les seuls gros volumes (journaux du site, vidéos) ne répondent à aucun des besoins exprimés.

**Le projet au regard des moyens et des principes** (item 3) :
- le pôle SI compte cinq personnes, sans spécialiste des données, et son temps va au fonctionnement courant ; M. TERNAVAUX dit lui-même que personne ne saurait exploiter un lac de données brutes : sans catalogue, sans propriétaire ni règles, le lac deviendrait un marécage coûteux ;
- « un outil d'analyse trouvera seul ce qui fait venir les jeunes » : un outil ne remplace ni les questions, ni la qualité des données, ni les compétences ; l'informatique décisionnelle est une démarche, pas un outil (ET-05) ;
- « tout garder, sans limite de durée » se heurte aux principes du RGPD rappelés à l'annexe 2.5 (finalités déterminées, données limitées au nécessaire, conservation limitée) et multiplie les copies de données personnelles, donc les risques ; les données de la plateforme vidéo ne sont d'ailleurs pas exportables au-delà de la liste des abonnés ;
- y verser les captations ferait croître le stockage de plusieurs dizaines de téraoctets par an pour des données qui ne servent pas à connaître les publics.

**Une architecture proportionnée** (item 4), décrite par composant et par rôle :

| Composant | Rôle pour le Festival |
|---|---|
| **Référentiel unique des publics** (données maîtres) | une fiche par personne et un identifiant unique, rapprochant les fiches de la billetterie, de la boutique, de la liste des abonnés de la plateforme, de l'outil des donateurs et de la lettre d'information ; règles de rapprochement (nom, adresse postale, adresses de messagerie) avec validation des cas douteux ; renvoi de l'identifiant aux outils |
| **Alimentation et nettoyage** | extractions planifiées depuis les outils existants (chaque nuit ou chaque semaine), contrôles et dédoublonnage, journal des rejets ; collecte nouvelle de l'année de naissance du bénéficiaire du tarif jeune |
| **Entrepôt (ou magasin de données) des publics** | historique des billets, tarifs, représentations, achats de la boutique, abonnements et dons sous forme agrégée, rattachés à l'identifiant ; indicateurs définis une fois dans un dictionnaire (part des jeunes, renouvellement, primo-acheteurs, dons) |
| **Restitution** | tableau de bord mensuel du conseil d'administration, analyses ponctuelles (tarif jeunes), listes ciblées pour la lettre et le mécénat, dans le respect des accords donnés |
| **Gouvernance** | propriétaire des données des publics : la responsable de la billetterie et des publics ; un intendant des données (au pôle SI ou au service des publics) qui tient le dictionnaire et suit la qualité (taux de doublons) ; domaines prioritaires du DAMA-DMBOK : données de référence, qualité, entrepôts et informatique décisionnelle, métadonnées |

Le lac est écarté à ce stade ; une zone de stockage de données brutes pourra se discuter plus tard si un besoin d'exploration apparaît (par exemple les commentaires des questionnaires), avec un catalogue et des durées de conservation.

**Deux données à ne pas verser** (item 5), parmi :
- les **journaux de connexion bruts du site** : aucun besoin exprimé, des identifiants techniques rattachables à des personnes, 20 Go par an conservés depuis 2019 sans usage ; il faut plutôt en fixer la durée de conservation et les purger (minimisation, conservation limitée) ;
- les **montants nominatifs des dons** : ils restent dans l'outil des donateurs, à l'accès réservé ; l'entrepôt ne reçoit qu'une indication (donateur ou non) ou des totaux ;
- les **captations vidéo** : ce ne sont pas des données sur les publics ; leur conservation relève de l'archivage (question 2.3) ;
- les **commentaires libres nominatifs des questionnaires** : seules les notes, ou des commentaires dont les noms ont été retirés, sont utiles à l'analyse.

**Réponses tolérées**
- Architecture qui combine un petit lac (zone brute) et l'entrepôt, si le lac est gouverné, limité à des sources utiles et ne reçoit pas les données écartées ; mention d'une architecture qui réunit lac et entrepôt (*lakehouse*), si elle est jugée disproportionnée pour le Festival.
- Entrepôt fourni en service par un prestataire plutôt qu'hébergé par l'ESN, sans nommer de produit.
- Toute autre donnée écartée, si le refus est justifié par l'absence de besoin, la minimisation ou la confidentialité.
- Schéma de l'architecture à la place du tableau, s'il est légendé et commenté.

**Erreurs fréquentes**
- *Entrepôt et lac confondus, ou lac présenté comme un « entrepôt moderne » qui le remplace* (ET-24).
- *Sigle MDM non développé, ou confondu avec la gestion des terminaux mobiles* (ET-13).
- *Informatique décisionnelle réduite à un outil qui « trouverait seul »* (ET-05 ; `JUR-D02`).
- *Définitions récitées sans application aux besoins et aux moyens du Festival* (`JUR-T01`) ; modèle de données ou requêtes — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Entrepôt, lac, référentiel de données maîtres | définitions, comparaison, complémentarité | F07 § 1 et § 6.2 ; F03 § 1 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision 2024 | référentiel, onze domaines dont architecture, données maîtres, entrepôts, métadonnées, qualité | `dama_dmbok2` / F07 § 8.2 | en vigueur [V] |
| RGPD | finalités, minimisation, conservation limitée, en principe | `rgpd` / F15 | en vigueur [V] |

---

### 2.2 – La chaîne de valeur des données au service de la question du conseil (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ». Limites : « le développement d'algorithmes de machine learning n'est pas attendu » ; l'usage des outils ne dispense pas d'une lecture critique des corrélations et des biais ; l'interprétation est reliée à la stratégie. Aucun calcul statistique.

**Annexes mobilisées** : annexe 2.2 (tarif élèves et étudiants jusqu'en 2026, tarif « moins de 28 ans » depuis 2027 ; âge déclaré et contrôlé mais non enregistré, acheteur seul enregistré ; conventions scolaires ; concerts de musiques de films en 2028 ; tableau 2026-2028 : parts des billets jeunes, des achats en groupe, des achats par des adultes, des primo-acheteurs, taux de retour ; graphique décrit ; décision de juin 2029) ; annexe 2.1 (fiches en double, date de naissance renseignée par un acheteur sur trois) ; annexe 1.1 (objectif 1 de « Lirandel 2032 »).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de valeur des données définie (de la question à la décision) ; trois questions précises qui traduisent celle du conseil (personnes et non billets, renouvellement, part du tarif dans la hausse) | 0,5 |
| 2 | Données à mobiliser, dont celles qui manquent (âge du bénéficiaire, âge des spectateurs par une enquête annuelle), et nettoyage : doublons d'acheteurs, rupture de définition de 2026, groupes séparés des individuels, billets achetés par des adultes, dates de naissance manquantes | 1 |
| 3 | Analyses descriptives et exploratoires appliquées au tableau ; corrélation distinguée de la causalité (conventions scolaires, concerts de musiques de films, deux années seulement) ; conclusion prudente | 0,5 |
| 4 | Trois défauts du graphique, chacun expliqué (axe tronqué, billets présentés comme des spectateurs, rupture de définition, titre causal, contexte absent) | 1 |
| 5 | Deux visualisations adaptées et justifiées ; restitution au conseil (message, limites, proposition avant juin 2029) | 0,5 |
| 6 | Indicateur principal complet : formule, source, fréquence, cible, axe | 0,5 |

**Réponse attendue**

**La chaîne de valeur des données** (item 1) mène de la question posée à la décision : formuler les questions, collecter les données, les nettoyer et les préparer, les stocker, les analyser, les restituer (visualisations, note), puis décider et suivre (F08 § 1). Chaque maillon ajoute de la valeur ou en perd : des données mal préparées donnent une réponse fausse, même avec un bel outil. La question du conseil se traduit en trois questions précises :
- la **part des moins de 28 ans parmi les spectateurs**, comptés en personnes et non en billets, a-t-elle augmenté depuis la création du tarif en 2027 ?
- les jeunes venus grâce au tarif sont-ils **nouveaux**, et **reviennent-ils** l'année suivante ? (« rajeunir » suppose un renouvellement durable) ;
- quelle part de la hausse revient au **tarif**, et quelle part à d'autres causes : achats en groupe des établissements scolaires et des conservatoires, concerts de musiques de films de 2028 ?

**Les données et le nettoyage** (item 2) :
- **données** : billets par tarif, représentation, type de spectacle et canal (groupe ou individuel) ; acheteurs et leur historique (premier achat, retour) ; liste des conventions scolaires ; programme ; et une donnée **à créer** : l'année de naissance du bénéficiaire du tarif jeune, déjà déclarée et contrôlée à l'entrée mais non enregistrée (minimisation : l'année ou la tranche d'âge suffit). Pour compter les spectateurs, et non les acheteurs, une **enquête annuelle** auprès d'un échantillon de spectateurs, à l'entrée de représentations de chaque type (opéra, concert symphonique, auditorium), donne la part des moins de 28 ans dans le public ; sa représentativité (choix des représentations, taux de réponse) est à discuter ;
- **dédoublonner les acheteurs** : une personne qui achète sous plusieurs adresses compte pour plusieurs acheteurs, ce qui gonfle la part des primo-acheteurs et réduit le taux de retour (annexes 2.1 et 2.2) ;
- **traiter la rupture de définition** : 2026 mesure un tarif réservé aux élèves et aux étudiants de moins de 26 ans, 2027 et 2028 un tarif ouvert à tous les moins de 28 ans ; on compare 2027 et 2028 entre eux, ou l'on reconstitue une mesure comparable ;
- **séparer les groupes** (30 % à 40 % des billets jeunes) des achats individuels, car ils relèvent des conventions et non du tarif ;
- **traiter les billets achetés par des adultes** (25 % puis 30 %) : le bénéficiaire est jeune, mais l'acheteur enregistré ne l'est pas ; cette part repose elle-même sur l'âge déclaré par l'acheteur et sur des fiches en double, elle est donc incertaine ; et les **dates de naissance manquantes** (un acheteur sur trois seulement) : un âge moyen calculé sur ce tiers ne représente pas le public.

**Les analyses** (item 3) sont descriptives et exploratoires, sans calcul statistique (F08 § 2) :
- la part des billets jeunes passe de 10 % à 12 % entre 2027 et 2028, mais la part des achats en groupe passe de 35 % à 40 % : la part des billets jeunes achetés individuellement progresse beaucoup moins (de l'ordre de 6 à 7 % des billets) ; une partie de la hausse vient des conventions et des deux concerts de musiques de films, à isoler par type de spectacle ;
- le tarif **attire** des nouveaux venus (55 % à 60 % de primo-acheteurs, contre 25 % pour l'ensemble des acheteurs) mais **retient peu** : 20 % des acheteurs individuels de billets jeunes de 2027 sont revenus en 2028, contre 45 % de l'ensemble ;
- **corrélation n'est pas causalité** : le tarif, les conventions et la programmation de 2028 sont arrivés en même temps ; deux années ne suffisent pas à établir une tendance ; on ne peut attribuer la hausse au tarif qu'en comparant des représentations et des publics comparables, et en suivant les mêmes personnes d'une année à l'autre ;
- **conclusion prudente** : le nombre de billets vendus à des jeunes a augmenté ; le rajeunissement du public, compté en personnes, n'est pas démontré, faute de connaître l'âge des spectateurs ; la fidélisation des jeunes reste faible.

**Trois défauts du graphique** (item 4), parmi :
- **axe vertical tronqué** à 5 % : la part double (6 % à 12 %), mais la barre de 2028 paraît sept fois plus haute que celle de 2026 ; l'axe doit partir de zéro pour des barres ;
- **billets présentés comme des spectateurs** : la légende parle de « jeunes spectateurs », alors que la billetterie compte des billets, achetés par un acheteur qui n'est pas toujours le spectateur ; une même personne peut acheter plusieurs billets ;
- **rupture de définition masquée** : la barre de 2026 mesure un autre tarif, réservé aux élèves et aux étudiants de moins de 26 ans ; la comparaison avec 2027 et 2028 n'est pas homogène ;
- **titre causal** : « le tarif jeunes a doublé » attribue toute la hausse au tarif, sans tenir compte des groupes scolaires et des concerts de musiques de films ;
- **contexte absent** : ni le nombre total de billets, ni la part des groupes, ni les billets achetés par des adultes ne figurent.

**Deux visualisations adaptées** (item 5), parmi :
- des **barres empilées** pour 2026, 2027 et 2028, axe partant de zéro, décomposant la part des billets jeunes en achats en groupe et achats individuels, avec une note marquant le changement de tarif entre 2026 et 2027 : elles montrent d'où vient la hausse ;
- des **barres groupées** comparant, pour les jeunes et pour l'ensemble des acheteurs, la part des primo-acheteurs et le taux de retour l'année suivante : elles montrent que le tarif recrute mais fidélise peu ;
- à partir de 2029, une **courbe** de la part des moins de 28 ans parmi les spectateurs, mesurée par l'enquête annuelle, avec la cible, pour suivre l'indicateur dans le temps.

**La restitution** au conseil d'administration : une note courte, construite autour d'un message (« le tarif a fait venir de nouveaux jeunes, mais ils reviennent peu ; l'effet sur l'âge du public n'est pas encore mesurable »), avec les deux visualisations, les limites des données dites clairement, et une proposition pour la décision de juin 2029 : maintenir le tarif pour le festival 2029 en enregistrant l'âge du bénéficiaire et en suivant les mêmes personnes, puis décider sur des données fiables ; agir aussi sur la fidélisation des jeunes (objectif 1 de « Lirandel 2032 »).

**L'indicateur principal** (item 6) :

| Champ | Contenu |
|---|---|
| Nom | part des moins de 28 ans parmi les spectateurs |
| Formule | spectateurs de moins de 28 ans / ensemble des spectateurs interrogés × 100, hors groupes scolaires et conservatoires (suivis à part) |
| Source | enquête annuelle auprès d'un échantillon de spectateurs, à l'entrée de représentations de chaque type (opéra, concert symphonique, auditorium), complétée par les billets individuels au tarif « moins de 28 ans » de la billetterie |
| Fréquence | annuelle pour le conseil, après le festival ; suivi mensuel des ventes pendant la saison |
| Cible | fixée par le conseil après la première mesure de 2029, par exemple un point de plus chaque année jusqu'en 2032, avec au moins 30 % de ces jeunes revenus l'année suivante |
| Axe | client (BSC) |

**Réponses tolérées**
- Indicateur principal fondé sur le taux de retour des jeunes l'année suivante, s'il porte ses cinq champs et s'il est relié à « rajeunir » le public.
- Autres visualisations pertinentes (courbe, barres séparées par type de spectacle), si le choix est justifié par le message à porter.
- Lecture de tête des billets jeunes individuels (environ 4 %, 6,5 % et 7 % des billets), ou simple constat qualitatif que les groupes expliquent une part croissante de la hausse.
- Indicateur en personnes distinctes, si le candidat prévoit expressément une donnée à créer (billet nominatif avec l'année de naissance de chaque spectateur, rapproché par le référentiel des publics) et en discute la charge aux guichets et la minimisation.

**Erreurs fréquentes**
- *Conclure que le tarif a rajeuni le public parce que la part des billets jeunes a doublé* : corrélation prise pour une causalité (ET-26).
- *Chaîne réduite à l'outil de visualisation, sans nettoyage ni restitution* (ET-05 ; `JUR-D01`).
- *Comparer 2026 à 2028 sans signaler le changement de tarif, ou extrapoler deux années* (`JUR-D06`).
- *Indicateur sans formule, source, fréquence, cible ou axe* (ET-18) ; calcul statistique — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle | collecte, nettoyage, stockage, analyse, restitution, décision | F08 § 1 | notion de cours |
| Méthodes d'analyse | descriptive, exploratoire | F08 § 2 | notion de cours |
| Qualité d'un extrait | doublons, valeurs manquantes, ruptures de définition | F08 § 4 ; F07 § 8.3 | notion de cours |
| Visualisation et biais | axe tronqué, choix du graphique, corrélation et causalité | F08 § 5 | notion de cours |
| Indicateur à cinq champs | formule, source, fréquence, cible, axe | F08 § 3 | notion de cours |

---

### 2.3 – Les captations, l'informatique en nuage et la souveraineté (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ». Limites : « L'expertise technique des infrastructures (serveurs, réseaux) n'est pas attendue. » Aucune analyse juridique ; l'impact environnemental des captations n'est pas traité dans ce dossier.

**Annexes mobilisées** : annexe 2.3 (vingt spectacles filmés par an, environ 4 To chacun, 80 To par an ; 150 To sur des disques sans copie, deux disques illisibles ; 400 To chez un hébergeur établi en France ; plateforme fournie par une société établie hors de l'Union, centres de données inconnus, 3 000 personnes simultanées, 9 000 abonnés dans une quarantaine de pays, conditions modifiables, commission portée de 15 % à 20 %, données de visionnage réutilisables, export limité à la liste des abonnés ; offre d'une société européenne) ; annexe 2.5 (RGPD, SecNumCloud, Data Act) ; annexe 1.1 (diffusion numérique, objectif 2 de « Lirandel 2032 », pôle SI).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Enjeux de volume (Big Data) appliqués : 550 To en 2028, environ 80 To de plus par an, vidéos non structurées, direct, valeur patrimoniale et économique, archives sans copie | 0,5 |
| 2 | Informatique en nuage et centres de données : trois modes de stockage et de service distingués (disques sur place, stockage loué, plateforme fournie en service), apports et limites, responsabilité partagée | 0,5 |
| 3 | Souveraineté numérique définie et appliquée : fournisseur établi hors de l'Union, centres de données inconnus, conditions modifiables, données des abonnés, export limité ; repères de l'annexe 2.5 en principe | 0,5 |
| 4 | Trois critères de décision précis, justifiés par le cas (réversibilité, localisation et droit applicable, capacité du direct, conservation des archives, stabilité des conditions) | 1 |

**Réponse attendue**

**Les enjeux de volume** (item 1) : le Big Data se caractérise par le volume, la vitesse, la variété, auxquels on ajoute la véracité et la valeur (F07 § 0). Les captations en présentent plusieurs traits :
- **volume** : environ 550 To à la fin de 2028 (150 To sur disques et 400 To chez l'hébergeur), et environ 80 To de plus chaque année (vingt spectacles de 4 To) : de l'ordre de 950 To en 2033 si rien ne change ;
- **variété** : vidéos (données non structurées), données des abonnés, historiques de visionnage, paiements ;
- **vitesse** : le direct, jusqu'à 3 000 personnes en même temps ;
- **valeur** : un patrimoine artistique (rediffusions, expositions) et une ressource (diffusion numérique, objectif 2 de « Lirandel 2032 ») ;
- **véracité et intégrité** : deux disques de 2016 déjà illisibles, aucune copie de sauvegarde des archives de 2015 à 2023 : une partie du patrimoine peut être perdue à tout moment.

Le volume impose une politique de conservation : ce qu'on garde (versions montées, sélection de prises brutes), combien de copies, où, combien de temps.

**L'informatique en nuage et les centres de données** (item 2) : trois modes coexistent (F03 § 5.1) :
- des **disques sur place** (dans la réserve de l'auditorium) : aucune infrastructure louée, mais aucune copie, aucun contrôle, un risque de perte totale ;
- un **stockage loué** chez un hébergeur, dans son centre de données en France : capacité extensible, mais coût qui croît avec le volume, contrat annuel ;
- une **plateforme fournie en service** (SaaS) : le fournisseur exploite tout (diffusion, abonnés, paiements), ce qui convient à un pôle SI de cinq personnes et absorbe les pics du direct ; mais le Festival dépend d'un seul fournisseur et ignore où sont ses données.

Même en service, la **responsabilité est partagée** : le Festival reste responsable de ses vidéos, des données de ses abonnés et de l'usage qui en est fait, y compris quand il les confie à un prestataire (F03 § 5.2 ; RGPD, annexe 2.5, en principe).

**La souveraineté numérique** (item 3) est la capacité à garder la maîtrise de ses données : savoir où elles sont, quel droit s'applique à ceux qui les hébergent, qui peut y accéder et les utiliser, et pouvoir les récupérer ou changer de prestataire (F07 § 8.5). Elle ne se réduit pas à la localisation (ET-37). Pour le Festival :
- le fournisseur de la plateforme est établi hors de l'Union et les centres de données sont inconnus : le droit qui s'applique au fournisseur peut ne pas être celui de l'Union ; les données des 9 000 abonnés, dont beaucoup résident hors de France, sont des données personnelles dont le transfert hors de l'Union est encadré (annexe 2.5, en principe) ;
- le fournisseur fixe seul les règles : commission portée de 15 % à 20 %, réutilisation annoncée des données de visionnage ;
- l'export se limite à la liste des abonnés : sans abonnements ni historiques, changer de plateforme reviendrait à perdre la relation avec les abonnés (dépendance) ;
- repères (annexe 2.5) : une offre **qualifiée SecNumCloud** par l'ANSSI est protégée contre l'application de lois extra-européennes ; ce niveau n'est pas indispensable pour des captations et des abonnés, mais ses critères éclairent le choix ; le **Data Act** facilite le changement de fournisseur de services en nuage et la récupération des données par le client (en principe, sans analyse juridique).

**Trois critères de décision** (item 4), parmi :
- **réversibilité et portabilité** : pouvoir récupérer à tout moment, sans frais et dans des formats ouverts, les vidéos, les abonnés, leurs abonnements et leurs historiques ; c'est le critère qui manque aujourd'hui et qui conditionne tout changement futur ;
- **localisation et droit applicable** : centres de données connus et situés dans l'Union, prestataire soumis au droit de l'Union, engagement de ne pas réutiliser les données des abonnés pour ses propres besoins ;
- **capacité et continuité de la diffusion** : tenir un direct à 3 000 personnes simultanées, avec un engagement de disponibilité pendant le festival ; la société européenne n'a jamais dépassé 2 000 personnes : un essai sur des diffusions en différé, puis sur un direct de l'auditorium, s'impose avant de lui confier le festival ;
- **conservation des archives** : au moins deux copies dans des lieux distincts, contrôle régulier de leur lisibilité, contrat de stockage pluriannuel ; mettre d'abord à l'abri les 150 To sans copie, quelle que soit la décision sur la plateforme ;
- **stabilité des conditions et du coût** : conditions négociées et non modifiables unilatéralement, commission et prix du stockage encadrés sur plusieurs années.

**Réponses tolérées**
- Proposition de séparer les décisions : archives confiées à l'hébergeur établi en France (avec une seconde copie), plateforme gardée sous conditions ou changée après essai.
- Critère de coût total (commission, stockage), s'il est relié à la dépendance et à la croissance des volumes.
- Mention des modèles IaaS, PaaS et SaaS au-delà du cas, si le stockage loué est correctement situé.

**Erreurs fréquentes**
- *Souveraineté réduite à la localisation des serveurs* (ET-37).
- *« En SaaS, la responsabilité est celle du fournisseur »* (ET-30 ; `JUR-G11`).
- *SecNumCloud présenté comme une norme, un produit ou une obligation du Festival* (ET-01 ; `JUR-S06`).
- *Analyse juridique du transfert, des droits des artistes filmés ou de l'impact environnemental* — non demandée (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Big Data | volume, vitesse, variété, véracité, valeur | F07 § 0 | notion de cours |
| Informatique en nuage | modèles de service, responsabilité partagée, réversibilité | F03 § 5 | notion de cours |
| Souveraineté et portabilité | localisation, droit applicable, dépendance, récupération des données | F07 § 8.5 ; F03 § 5.3 | notion de cours |
| RGPD | responsabilité envers les prestataires, transferts hors de l'Union encadrés, en principe | `rgpd` / F15 § 7 | en vigueur [V] |
| SecNumCloud 3.2 | qualification d'une offre, protection contre les lois extra-européennes | `secnumcloud_3_2` / F03 § 5.3 | en vigueur [S] |
| Data Act | changement de fournisseur de services en nuage, en principe | `data_act` / F07 § 8.5 | en vigueur [V] |

---

### 2.4 – Le coût total de possession des deux options de billetterie (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », appliquée à la comparaison de deux options de billetterie : coûts sur cinq ans additionnés de tête, coûts directs, indirects et cachés distingués, retour annoncé apprécié. Limites : aucun calcul actualisé, aucune analyse d'écarts, aucune règle comptable ; ce n'est pas le coût complet d'un produit au sens du contrôle de gestion.

**Annexes mobilisées** : annexe 2.4 (option A : commission de 1 € par billet, frais de paiement, modules ; option B : licence, mise en place, maintenance, hébergement par l'ESN, formation ; argumentaire de KALVIRE Logiciels ; remarques de la comptable : frais de paiement, temps du pôle SI, évolutions hors contrat, reprise des données, double fonctionnement, renfort de l'ouverture des ventes, sensibilité au nombre de billets ; position du directeur général) ; annexe 1.1 (120 000 billets, dépenses du SI d'environ 1,4 M€, pôle SI de cinq personnes).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | TCO défini (tous les coûts sur la durée, y compris ceux que personne ne facture, sans actualisation) et opposé au prix des offres (750 et 580 k€) | 0,5 |
| 2 | Coûts directs, indirects et cachés distingués pour les deux options, avec les montants : A 825 k€ (750, 50, 25) ; B 950 k€ (680, 150, 120) | 1 |
| 3 | ROI et délai de récupération définis ; retour « en moins de deux ans » apprécié : coûts récurrents de l'option B oubliés, frais de paiement omis, coûts de départ réels de 300 k€ pour 35 k€ d'économies par an | 0,5 |
| 4 | Option recommandée et justifiée, avec ses conditions (négociation de la commission, sensibilité au nombre de billets, au-delà de cinq ans, risque de la bascule) | 0,5 |

**Réponse attendue**

**Le coût total de possession (TCO)** (item 1) est la somme de tous les coûts d'un logiciel ou d'un service sur sa durée d'utilisation : acquisition ou abonnement, mise en place, exploitation, maintenance, support, formation, évolutions, reprise des données et sortie, y compris les coûts que personne ne facture, comme le temps des équipes internes (F09 § 3.1). Il ne s'actualise pas ; il se compare entre options sur un même horizon, ici cinq ans. Les offres ne donnent que leur prix (750 k€ pour SCÉNALYS, 580 k€ pour KALVIRE Logiciels) : ce n'est pas ce que chaque option coûtera au Festival.

**Les trois catégories de coûts** (item 2), sur cinq ans, en milliers d'euros :

| Catégorie | Option A : renouveler SCÉNALYS | Option B : licence de KALVIRE Logiciels |
|---|---|---|
| **Coûts directs**, facturés pour la seule billetterie | commission 1 € × 120 000 × 5 = 600, frais de paiement 20 × 5 = 100, modules 10 × 5 = 50 : **750** | licence 150, mise en place 60, maintenance 30 × 5 = 150, hébergement et exploitation par l'ESN 40 × 5 = 200, formation 20, frais de paiement 20 × 5 = 100 : **680** |
| **Coûts indirects**, ressources partagées dont une part revient à la billetterie | temps du pôle SI 10 × 5 : **50** | temps du pôle SI 30 × 5 : **150** |
| **Coûts cachés**, absents des offres | évolutions hors contrat 5 × 5 : **25** | reprise des données 40, double fonctionnement 30, renfort de l'ouverture des ventes 10 × 5 = 50 : **120** |
| **Coût total sur cinq ans** | **825**, soit 165 par an | **950**, soit 190 par an |

Lecture : l'offre de KALVIRE Logiciels affiche 170 k€ de moins, mais l'option B coûte **125 k€ de plus** sur cinq ans. Elle omet les frais de paiement, qui restent dus (100), et reporte sur le Festival du temps du pôle SI (150, déjà très pris) et des coûts de bascule et de pointe (120). L'option A coûte environ 165 k€ par an, soit environ 12 % des dépenses du SI de 2028 (1,4 M€) : la décision relève du directeur général et du conseil.

**Le retour sur investissement** (item 3) rapporte le gain net au coût : ROI = (gains − coûts) / coûts ; le délai de récupération est le temps nécessaire pour que les économies cumulées couvrent les coûts de départ (F09 § 3.3). L'argumentaire de KALVIRE Logiciels ne résiste pas à l'examen :
- **il compte toute la commission comme une économie** (120 k€ par an), alors que l'option B crée ses propres coûts récurrents : maintenance 30, hébergement 40, frais de paiement 20, temps du pôle SI 30, renfort 10, soit 130 k€ par an, contre 165 k€ par an pour l'option A : l'économie réelle est de **35 k€ par an** ;
- **il sous-estime les coûts de départ** : 210 k€ annoncés, mais 300 k€ avec la formation (20), la reprise des données (40) et le double fonctionnement (30) ;
- en cinq ans, les économies (35 × 5 = 175 k€) ne couvrent pas les coûts de départ (300 k€) : le délai de récupération dépasse l'horizon de comparaison (plus de huit ans), au lieu de « moins de deux ans » ;
- **les risques ne sont pas chiffrés** : une bascule de billetterie à préparer en dehors de la période d'ouverture des ventes, la tenue de la charge de la mi-janvier par les serveurs de l'ESN, que SCÉNALYS absorbe aujourd'hui sur son infrastructure.

**La recommandation** (item 4) : **l'option A**, renouveler SCÉNALYS, sur l'horizon de cinq ans, parce qu'elle coûte 125 k€ de moins, sans coût de départ ni bascule, et qu'elle laisse la charge de l'ouverture des ventes à l'éditeur. Conditions :
- **négocier la commission**, que le conseil juge élevée, en s'appuyant sur l'offre de KALVIRE Logiciels : un tarif dégressif au-delà de 120 000 billets, des modules inclus ;
- **suivre le nombre de billets** : chaque tranche de 10 000 billets de plus par an coûte 10 k€ de commission par an dans l'option A ; l'écart de 125 k€ (25 k€ par an) disparaîtrait avec environ 25 000 billets de plus par an en moyenne, si « Lirandel 2032 » fait fortement croître les ventes ;
- **préparer la réversibilité** : export complet des acheteurs, de leur historique et des abonnements, pour garder la possibilité de changer en 2035 ; au-delà de cinq ans, l'option B, dont la licence est payée, économiserait environ 35 k€ par an.

**Réponses tolérées**
- Autre classement justifié : hébergement par l'ESN parmi les coûts indirects (ESN partagée), frais de paiement de l'option B parmi les coûts cachés (omis par l'offre), renfort de l'ouverture des ventes parmi les coûts indirects ; l'essentiel est le total de chaque option et la distinction argumentée.
- Recommandation de l'option B, si elle s'appuie sur une hypothèse explicite de forte croissance des billets ou sur un horizon plus long, et sur des conditions qui réduisent ses coûts cachés.
- Délai de récupération exprimé de façon approchée (« au-delà de cinq ans »), sans calcul exact.
- Mention qu'un ratio simple ne tient pas compte du moment où les coûts et les économies surviennent.

**Erreurs fréquentes**
- *TCO confondu avec le prix des offres* (ET-33) ; coûts cachés ou temps interne oubliés.
- *Retour annoncé par le vendeur accepté sans critique, ou commission comptée comme une économie nette* (`JUR-T03` ; F09 § 3.3).
- *Choix fondé sur le seul total, sans sensibilité au nombre de billets, sans horizon ni risque de bascule* (`JUR-A03`).
- *Calcul actualisé, analyse d'écarts ou traitement comptable de la licence* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TCO, coûts directs, indirects et cachés | définition, postes, horizon | F09 § 2 et § 3.1 | notion de cours |
| ROI et délai de récupération | définitions, calcul de tête, limites | F09 § 3.3 | notion de cours |

---

## DOSSIER 3 – AUDITER, FIABILISER, SÉCURISER ET MESURER L'EMPREINTE DU SYSTÈME D'INFORMATION (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La mission d'audit du SI des donateurs et des mécènes | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ; `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2 |
| 3.2 Des billets émis comme jetons non fongibles | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations | 1 |
| 3.3 La fiabilisation de la chaîne des recettes de billetterie | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 3,5 |
| 3.4 Les identités, les accès et la continuité de l'exploitation | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3 |
| 3.5 La mesure de l'impact environnemental du système d'information | `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, fiabiliser, sécuriser et mesurer l'empreinte du système d'information** |  | **13** |

Répartition indicative : connaissances (audit du SI, grille d'opportunité d'un registre distribué et cadre de MiCA et d'ISO 22739, fiabilisation d'un SI comptable, gestion des identités et des accès, plans de continuité et de reprise, démarche et outils de mesure : items 3.1 a-1, 3.2 a-2, 3.3 a-1, 3.4 a-1 et a-4, 3.5 a-3 et a-4, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 9,5 points, soit environ 73 %. Durée conseillée : 13 points × 4,5 minutes, soit environ 58 minutes.

---

### 3.1 – La mission d'audit du SI des donateurs et des mécènes (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » ; `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » (périmètre, objectifs, étapes, livrables, échéancier). Limites : aucun constat à rédiger ; aucune fiscalité des dons ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; RGPD en principe, sans analyse juridique ; aucun test technique.

**Annexes mobilisées** : annexe 3.1 (délibération du conseil, outil des donateurs, sept constats, deux possibilités pour la mission), annexe 3.6 (RGPD, COBIT 2019, ISO/IEC 27001:2022) et annexe 1.1 (mécénat et partenariats : 25 % des produits de 34 M€ ; objectif 2 de « Lirandel 2032 » ; pôle SI de cinq personnes).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique au regard d'un référentiel, recommandations), la distinction avec l'audit légal étant valorisée sans être exigée ; objectifs de performance, de conformité et de gouvernance, chacun appuyé sur un constat de l'annexe 3.1 | 0,5 |
| a-2 | Périmètre précis (outil, flux, exports et tableurs, rapprochement avec la comptabilité limité aux montants, acteurs, période, exclusions) et référentiels utilisés comme grilles (RGPD, COBIT 2019, annexe A d'ISO/IEC 27001:2022) | 0,5 |
| a-3 | Équipe et indépendance : choix argumenté entre le cabinet et l'équipe interne, au regard des faits de l'annexe (la responsable du mécénat et la comptable sont parties aux constats, absence d'audit interne, coût de 30 k€) ; mandat du conseil, rapport présenté au conseil | 0,5 |
| a-4 | Étapes datées, tenables entre le lundi 5 mars et le jeudi 31 mai 2029 pour la séance du jeudi 14 juin 2029, et livrables (lettre de mission, programme de travail, feuilles de constats, rapport et note de synthèse au conseil, plan d'action et suivi) | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel fixé à l'avance (COBIT 2019, ISO/IEC 27001:2022, principes du RGPD, règles internes, contrat), la gouvernance, la performance, la sécurité et la conformité d'un SI ou d'une partie de celui-ci, à partir de preuves, et débouche sur des recommandations hiérarchisées (F10 § 1.1). Il ne se confond pas avec l'audit légal des comptes : la mission demandée par le conseil porte sur l'outil, les données et l'organisation qui servent la relation avec les donateurs et les mécènes, et non sur la régularité des comptes ni sur la fiscalité des dons (a-1).

**Objectifs** (a-1) :

| Axe | Question posée par la mission | Constats de l'annexe 3.1 qui la justifient |
|---|---|---|
| Performance | L'outil fournit-il des données exactes, complètes et utiles au pilotage des dons ? | écart de 60 k€ entre l'outil (1,52 M€) et la comptabilité (1,46 M€) pour 2028 ; double saisie des chèques ; dons en ligne reçus par un fichier hebdomadaire ; statistiques recomposées chaque mois dans un tableur ; aucun suivi des dons pour la direction |
| Conformité | Les données des donateurs et des mécènes sont-elles traitées selon les principes du RGPD (annexe 3.6) ? | 140 donateurs relancés malgré leur demande, notée dans un champ libre ; accès de 110 salariés à toutes les fiches, alors qu'il devait être réservé au service du mécénat ; export de 1 000 donateurs vers un ordinateur et une messagerie personnels, transmis au traiteur et à l'agence ; aucune durée de conservation, 9 000 fiches sans don depuis 2015 ; outil absent du registre des traitements |
| Gouvernance | Les responsabilités, le choix et le suivi de l'outil et de son éditeur sont-ils organisés ? | outil choisi en 2019 sans le pôle SI ; aucun responsable désigné ; contrat de l'éditeur jamais relu ; profils de droits jamais définis |

**Périmètre** (a-2) : l'outil des donateurs et des mécènes et ses 25 000 fiches ; les flux qui l'alimentent (fichier hebdomadaire des dons en ligne venant du site, saisie des chèques, case « je souhaite soutenir le Festival » cochée lors d'un achat de billet) et ceux qui en sortent (extractions pour les appels aux dons, exports vers des tableurs, transmissions à des prestataires) ; les droits d'accès ; le rapprochement des montants de l'outil avec ceux de la comptabilité, limité à l'explication de l'écart et au circuit des données ; le contrat de l'éditeur, examiné en principe (niveaux de service, sécurité, sort des données), sans analyse juridique ; les acteurs (service du mécénat, pôle SI, comptabilité, éditeur, prestataires du gala). Période examinée : 2028. **Hors périmètre** : la fiscalité des dons et du mécénat ; la régularité des comptes et l'audit légal ; la stratégie de collecte de dons ; le choix d'un nouvel outil, la mission évaluant l'existant.

**Référentiels**, utilisés comme grilles et non comme démarches de certification (a-2) : les principes du RGPD (finalités déterminées, données limitées au nécessaire, durée de conservation limitée, sécurité, registre : annexe 3.6, F15 § 2) pour la conformité ; COBIT 2019 pour la gouvernance (responsabilités, gestion des fournisseurs, gestion des données, suivi de la performance) ; l'annexe A d'ISO/IEC 27001:2022 pour le contrôle des accès et la protection des données.

**Équipe et indépendance** (a-3) : l'indépendance suppose que les auditeurs ne contrôlent ni leur propre travail ni celui d'un service dont ils dépendent, qu'ils accèdent librement aux données et aux personnes et qu'ils rendent compte au mandant. Or l'équipe interne proposée réunit Mme QUERVANDE, responsable du service audité, et Mme BELCOURNE, qui saisit les dons par chèque en comptabilité et dont les chiffres font partie de l'écart à expliquer ; le pôle SI tient le registre des traitements où l'outil manque ; le Festival n'a pas de service d'audit interne. **Recommandation** : confier la mission au **cabinet extérieur** (30 k€, de mars à mai 2029), mandaté au nom du conseil par une lettre de mission signée par le directeur général, avec un rapport présenté directement au conseil ; Mme QUERVANDE, Mme BELCOURNE et le pôle SI en sont les interlocuteurs et fournissent les données, sans être auditeurs ; le directeur (la directrice) administratif(ve) et financier(ère) coordonne la mission. Le coût reste modéré au regard des 8,5 M€ de mécénat et de partenariats que la confiance des donateurs et des mécènes conditionne (25 % des produits).

**Étapes et livrables** (a-4) :

| Étape | Période | Contenu | Livrable |
|---|---|---|---|
| Cadrage | semaine du lundi 5 mars 2029 | objectifs, périmètre, référentiels, interlocuteurs, accès aux données, calendrier | lettre de mission |
| Prise de connaissance | jusqu'à la mi-mars | entretiens (mécénat, pôle SI, comptabilité, éditeur), description des flux, des profils et des exports, lecture du contrat | description du SI des donateurs ; cartographie des risques |
| Programme et travaux | de la mi-mars à la fin d'avril | points de contrôle par axe ; sondages sur les fiches (demandes de non-sollicitation, montants, fiches anciennes) ; revue des droits ; rapprochement des dons de 2028 entre l'outil et la comptabilité ; recherche des exports | programme de travail ; dossier de preuves |
| Constats et restitution | mai 2029, jusqu'au jeudi 31 mai | constats validés contradictoirement avec les audités ; recommandations hiérarchisées | feuilles de constats (constat, cause, risque, recommandation, priorité, responsable, échéance) ; rapport ; note de synthèse |
| Présentation et suivi | jeudi 14 juin 2029, puis à six mois | présentation au conseil, décisions ; point d'avancement à la fin de 2029 | plan d'action approuvé ; audit de suivi |

**Réponses tolérées**
- Équipe interne retenue, si l'indépendance est compensée et argumentée : Mme QUERVANDE et Mme BELCOURNE interlocutrices et non auditrices, mandat du conseil, rapport adressé directement au conseil, chaque constat fondé sur une preuve ; ou solution mixte (cabinet pour la conformité et les accès, équipe interne pour le rapprochement des montants).
- Autres référentiels pertinents s'ils sont distingués (ISO/IEC 27001:2022 pour la sécurité, COBIT 2019 pour la gouvernance) ; présentation des étapes sous forme de diagramme de Gantt.
- Autre découpage du calendrier, s'il permet une présentation au conseil du jeudi 14 juin 2029.

**Erreurs fréquentes**
- *Méthodologie incomplète* : oubli du périmètre, des livrables ou de l'échéancier (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes* ou avec un contrôle fiscal des dons (`ET-34`).
- *Responsable du service audité nommé auditrice* sans discussion de l'indépendance (F10 § 0, ligne 3.2.e).
- *COBIT 2019 et ISO/IEC 27001 confondus*, ou présentés comme des logiciels (`ET-11`, `JUR-G04`).
- *Constats rédigés ou recommandations développées* à la place de la conduite de la mission (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche, livrables, indépendance | F10 § 1.1, § 1.2 et § 7 | notion de cours |
| RGPD | finalités, minimisation, conservation limitée, sécurité, registre | `rgpd` ; F15 § 2 | applicable depuis le 25/05/2018 |
| COBIT 2019 | grille de gouvernance | `cobit_2019` ; F10 § 2 | version courante |
| ISO/IEC 27001:2022 | annexe A comme grille de contrôle des accès | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – Des billets émis comme jetons non fongibles (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ». Limites : aucun développement de registre ni de contrat intelligent ; aucune fiscalité ; MiCA et ISO 22739 en principe, sans analyse juridique ; aucune règle sur la revente de billets.

**Annexes mobilisées** : annexe 3.2 (revente illicite de 2028, proposition de SCELLIDA), annexe 3.6 (MiCA, ISO 22739:2024) et annexe 1.1 (120 000 billets, dont 70 % en ligne ; objectifs 1 et 4 de « Lirandel 2032 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Deux opportunités et deux risques appliqués à l'annexe 3.2, et question de la pertinence d'un registre distribué posée (un seul émetteur de confiance : une base centralisée de la billetterie pourrait suffire) | 0,5 |
| a-2 | Cadre : billets uniques et non fongibles en principe hors du champ de MiCA, ISO 22739 norme de vocabulaire non certifiable, donc deux affirmations de SCELLIDA erronées ; recommandation argumentée | 0,5 |

**Réponse attendue**

Un **jeton non fongible** est un actif numérique unique, inscrit sur un registre distribué et rattaché à l'adresse d'un portefeuille : il ne peut être échangé contre un autre jeton identique, chaque billet étant attaché à une date, un lieu et une place. Le registre distribué est partagé entre plusieurs nœuds et mis à jour par consensus ; il ne se confond pas avec une base de données partagée, qu'un administrateur unique peut modifier (F11 § 1).

**Opportunités** (a-1) :
1. **La fin des copies** : le code qui change toutes les trente secondes, lié au portefeuille, rend inopérantes les copies et les captures d'écran qui ont valu 180 refus à l'entrée et environ 250 réclamations en 2028.
2. **Une revente encadrée et une recette nouvelle** : la place de marché plafonne le prix à 110 % du prix d'origine, contre jusqu'à trois fois aujourd'hui sur des sites non autorisés, et reverse 5 % de chaque revente au Festival, qui ne perçoit rien sur les quelque 3 000 billets revendus aujourd'hui ; le Festival connaît en outre les reventes.

**Risques** (a-1) :
1. **L'exclusion d'une partie du public** : le portefeuille exige un smartphone, alors qu'environ un spectateur sur cinq n'en utilise pas et que 30 % des billets sont vendus aux guichets ou par les revendeurs ; un dispositif imposé à tous contredirait l'objectif d'élargir les publics.
2. **La dépendance et des promesses non vérifiées** : une jeune entreprise qui fait fonctionner elle-même les nœuds de la blockchain de consortium (gouvernance et pérennité incertaines, réversibilité à prévoir), environ 50 k€ de frais par an en plus de la commission de SCÉNALYS, une consommation d'énergie affirmée mais non mesurée (objectif 4), un contrôle à l'entrée dépendant d'une application et d'un réseau, et, sur la blockchain publique, des reventes visibles de tous et inscrites de façon pratiquement inaltérable, ce qui appelle la prudence au regard du RGPD.

**Pertinence** (a-1) : selon la grille d'opportunité d'un registre distribué (F11 § 2.2), celui-ci se justifie quand plusieurs acteurs qui ne se font pas confiance écrivent dans le même registre sans tiers de confiance. Ici, le Festival émet seul ses billets et dispose déjà d'un tiers de confiance, sa billetterie : un billet nominatif à code dynamique et une revente officielle plafonnée, gérés dans la base centralisée de la billetterie, procureraient l'essentiel des avantages. La blockchain de consortium proposée n'y change rien : SCELLIDA en fait fonctionner tous les nœuds, si bien qu'un seul acteur contrôle le registre, qui se rapproche d'une base de données partagée sans en avoir la simplicité (F11 § 1).

**Cadre** (a-2) :
- **MiCA** (règlement (UE) 2023/1114, applicable depuis le 30/12/2024) encadre l'offre au public de crypto-actifs, les jetons dits stables et les prestataires de services sur crypto-actifs ; les crypto-actifs **uniques et non fongibles** sont exclus de son champ (annexe 3.6). Les billets de SCELLIDA, chacun attaché à une représentation et à une place, n'en relèvent donc pas en principe : l'affirmation selon laquelle MiCA « protège les spectateurs » est inexacte, et la vigilance s'imposerait seulement si des jetons devenaient interchangeables ou étaient proposés comme placement. La revente de billets relève d'autres règles, à ne pas traiter ici.
- **ISO 22739:2024** est une norme de **vocabulaire** des chaînes de blocs et des registres distribués ; elle ne fixe pas d'exigences et ne donne lieu à aucune certification : une plateforme « certifiée conforme à ISO 22739 » n'a pas de sens. Ces deux erreurs justifient d'examiner la proposition avec prudence.

**Recommandation** (a-2) : ne pas adopter la proposition en l'état. Demander d'abord à SCÉNALYS un billet nominatif à code dynamique et une revente officielle à prix plafonné ; n'envisager les jetons non fongibles qu'en essai limité (par exemple les premières d'opéra au théâtre de plein air, les plus revendues), avec un billet sans smartphone maintenu, une mesure de la consommation d'énergie, un registre dont les nœuds seraient répartis entre les festivals du consortium, plutôt que tenus par SCELLIDA seule, et non la blockchain publique, où les reventes sont visibles de tous, des engagements de réversibilité et une décision fondée sur les résultats (copies refusées, recettes de revente, réclamations).

**Réponses tolérées**
- Autres opportunités appuyées sur l'annexe : connaissance des acheteurs successifs, souvenir numérique pour fidéliser le public.
- Autres risques appuyés sur l'annexe : fragilité du contrôle à l'entrée (application, batterie, réseau), coût pour les petites places, image auprès d'un public attaché au billet papier.
- Recommandation d'un essai plus large, si les conditions (public sans smartphone, énergie, réversibilité, coût, répartition des nœuds) sont posées.
- Rejet des jetons non fongibles, s'il est argumenté par la grille d'opportunité et accompagné d'une solution dans la billetterie actuelle (billet nominatif à code dynamique, revente officielle plafonnée).

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données partagée*, ou registre distribué présenté comme nécessaire sans grille d'opportunité (`ET-08`).
- *Billets non fongibles présentés comme régis par MiCA* (`ET-35`). Le champ de ce règlement se limite aux crypto-actifs, aux jetons dits stables et à leurs prestataires.
- *ISO 22739 présentée comme une norme certifiable* (F11 § 6) ; *référentiels et solutions confondus* (`JUR-S06`).
- *Opportunités sans risques*, ou l'inverse (`ET-19`) ; *consommation d'énergie oubliée* (F11 § 6).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués et jetons non fongibles | principes, grille d'opportunité, limites | F11 § 1 et § 2 | notion de cours |
| MiCA | champ ; exclusion des crypto-actifs uniques et non fongibles | `mica` ; F11 § 3.1 et § 3.2 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | prudence sur l'inscription de données dans un registre inaltérable | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – La fiabilisation de la chaîne des recettes de billetterie (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels » (contrôles applicatifs, intégrité des interfaces, séparation des tâches, piste d'audit). Limites : aucune écriture, aucune règle comptable, aucun audit légal ; aucune règle sur le remboursement des billets ; aucune comparaison des options de billetterie.

**Annexes mobilisées** : annexe 3.3 (chaîne des recettes, constats C1 à C7), annexe 3.4 (huit comptes communs des guichets) et annexe 1.1 (billetterie : 45 % des produits de 34 M€ ; PGI ; objectif 3 de « Lirandel 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Fiabilisation d'un SI comptable définie (exhaustivité, exactitude, autorisation, bonne période, traçabilité de l'information produite) et appliquée à la chaîne des recettes (15,3 M€, quatre sources, PGI) | 0,5 |
| a-2 | Contrôles applicatifs : invitations et exonérations encadrées (motif obligatoire, validation, droits) et remboursements traités dans la billetterie avec contrôle d'unicité, rattachés à C1 et C2 | 0,5 |
| a-3 | Interface billetterie – PGI fiabilisée (fin du retraitement manuel, table de correspondance, totaux de contrôle, rejets journalisés et corrigés à la source), rattachée à C4 | 0,5 |
| a-4 | Séparation des tâches (paramétrage, vente, annulation et remboursement, clôture des caisses ; calcul et exécution des remboursements ; administrateurs), rattachée à C5 et C2 | 0,5 |
| a-5 | Piste d'audit (annulations conservées avec auteur, date et motif ; avoirs suivis dans la billetterie de l'émission à l'utilisation ; lots d'import référencés), rattachée à C6 et C3 | 0,5 |
| a-6 | Rapprochement mensuel entre billetterie, prestataire de paiement, banque, relevés des revendeurs et PGI, avec un écart expliqué par nature et un écart résiduel suivi ; application à l'écart de 120 k€ de 2028 (C7) | 0,5 |
| a-7 | Ordre de mise en œuvre argumenté (rapidité, risque, festival de juillet 2029), responsables et indicateur de suivi | 0,5 |

**Réponse attendue**

La **fiabilisation d'un système d'information comptable** est l'ensemble des mesures d'organisation et de contrôle (contrôles généraux et contrôles applicatifs, séparation des tâches, interfaces maîtrisées, piste d'audit) qui garantissent que l'information transmise à la comptabilité est **exhaustive**, **exacte**, **autorisée**, rattachée à la **bonne période** et **traçable** de l'opération d'origine jusqu'au PGI, et inversement (F10 § 2 et § 3). Au Festival, la chaîne des recettes de billetterie (15,3 M€ en 2028, 45 % des produits) part de quatre sources (site, guichets, trois revendeurs, prestataire de paiement) et aboutit au PGI par un fichier retraité à la main : elle produit un écart de 120 k€ que personne n'explique (a-1).

**Quatre mesures de fiabilisation** :

| Mesure | Contenu | Constat |
|---|---|---|
| 1. Contrôles applicatifs (a-2) | dans la billetterie : motif obligatoire choisi dans une liste fermée pour toute invitation ou exonération (mécène, presse, artiste, élu…), validation par la responsable de la billetterie au-delà d'un nombre fixé par représentation, droit de créer une invitation réservé à quelques comptes nominatifs ; annulation d'une représentation traitée dans la billetterie, qui calcule le remboursement selon la règle décidée et refuse un second remboursement du même billet | C1 : 6 000 invitations contre 4 000 en 2026, dont 900 sans motif, créées par tous les comptes ; C2 : remboursements calculés dans un tableur, 40 spectateurs remboursés deux fois |
| 2. Interface entre la billetterie et le PGI (a-3) | remplacer le retraitement manuel par une interface automatisée ou un fichier normalisé, importé sans modification : table de correspondance des tarifs et des canaux tenue dans la billetterie, ventes des revendeurs déjà enregistrées dans leurs contingents, totaux de contrôle (nombre de billets, montant total par canal et par mode de paiement) comparés automatiquement avant et après l'import, rejets journalisés et corrigés dans la billetterie, à la source ; transmission hebdomadaire plutôt que mensuelle | C4 : deux jours de retraitement par mois, aucun total de contrôle, rejets corrigés dans le tableur sans trace |
| 3. Séparation des tâches (a-4) | séparer le paramétrage des tarifs (confié à une personne qui ne vend pas, avec le pôle SI), la vente, l'annulation et le remboursement (validés par une seconde personne), la clôture des caisses (contrôlée par un responsable qui ne l'a pas tenue, avec comptage contradictoire) ; la personne qui calcule les remboursements ne les exécute pas dans l'outil du prestataire de paiement ; droits d'administrateur réservés à un compte nominatif utilisé pour la seule administration ; dans une petite équipe, contrôle a posteriori des annulations et des invitations par la comptable | C5 : la responsable et ses deux adjoints cumulent paramétrage, vente, annulation, remboursement et clôture ; C2 : calcul et exécution des remboursements par la même agente |
| 4. Piste d'audit (a-5) | une annulation n'efface plus la vente : elle crée une opération liée à la vente d'origine, avec son auteur, sa date et son motif ; les avoirs sont émis et suivis dans la billetterie, numérotés, de leur émission à leur utilisation ; chaque import dans le PGI porte une référence de lot qui permet de remonter aux ventes, et inversement ; ces journaux sont conservés | C6 : une annulation efface la vente sans auteur ni motif ; C3 : avoirs suivis dans un tableur, 18 k€ d'avoirs utilisés introuvables |

**Expliquer l'écart chaque mois** (a-6) : un **rapprochement mensuel** confronte, par canal et par mode de paiement, les ventes nettes de la billetterie (ventes moins annulations et remboursements), les versements du prestataire de paiement (décalés de deux jours et nets de ses frais), les remises en banque des guichets, les relevés des revendeurs et les montants importés dans le PGI. Chaque écart est classé par nature (décalage de période, en fin de mois notamment ; frais du prestataire ; doubles remboursements ; avoirs ; lignes rejetées ou modifiées à l'import), puis corrigé à la source ; l'écart résiduel est suivi et doit tendre vers zéro. Pour 2028, la même démarche permettrait de chercher l'origine des 120 k€ (environ 0,8 % des recettes) parmi les pistes que révèlent les constats : 18 k€ d'avoirs introuvables, les doubles remboursements, les ventes de fin décembre versées en janvier, les lignes rejetées et corrigées à la main. La comptable en est responsable, avec la responsable de la billetterie ; le directeur (la directrice) administratif(ve) et financier(ère) le valide.

**Ordre de mise en œuvre** (a-7) :
1. **En mars 2029**, une fois passé le pic des ventes ouvertes à la mi-janvier : la séparation des tâches et la limitation des droits, la fin des comptes communs des guichets (annexe 3.4) et le motif obligatoire des invitations : ces mesures portent sur des droits et des règles, coûtent peu et réduisent aussitôt le risque de fraude et d'erreur.
2. **D'ici avril** : le rapprochement mensuel, pour expliquer l'écart de 2028 et suivre celui de 2029.
3. **Avant le festival de juillet 2029** : la piste d'audit des annulations et des avoirs et le traitement des annulations de représentation dans la billetterie, à demander à SCÉNALYS, pour qu'un orage de l'été 2029 ne soit plus géré dans un tableur ; puis l'interface avec le PGI, plus longue à construire.
Indicateur de suivi : écart non expliqué entre la billetterie et le PGI à la fin de chaque mois (cible : nul, ou au plus 0,1 % des recettes du mois), présenté au directeur général.

**Réponses tolérées**
- Autre rattachement d'un même constat à une autre mesure (par exemple C2 rattaché à la piste d'audit ou à la séparation des tâches), si la mesure le traite.
- Invitations encadrées par un nombre maximal par représentation et par motif plutôt que par une validation.
- Ordre différent, s'il est argumenté par le risque, la rapidité et l'échéance du festival.
- Mention d'un contrôle détectif complémentaire (revue mensuelle des invitations, des annulations et des remboursements par la comptable).

**Erreurs fréquentes**
- *Réponse sur la régularité des comptes ou les écritures* au lieu de la fiabilité du SI : hors programme (F10 § 7, `JUR-T07`).
- *Mesures génériques*, non rattachées à un constat de l'annexe (`JUR-T01`).
- *Séparation des tâches réduite à un changement de mot de passe*, ou comptes communs conservés (`JUR-S05`).
- *Rapprochement confondu avec une comparaison au budget* : il s'agit de vérifier la concordance entre les sources, sans comparaison à une prévision (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Fiabilisation des SI comptables | contrôles généraux et applicatifs, interfaces, séparation des tâches, piste d'audit | F10 § 2, § 3.1 et § 3.2 | notion de cours |

---

### 3.4 – Les identités, les accès et la continuité de l'exploitation (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucun test technique de sécurité, aucun paramétrage d'équipement, aucun produit du marché, aucune démarche de certification ; le contrat avec l'ESN n'est pas à traiter.

**Annexes mobilisées** : annexe 3.4 (inventaire des comptes, arrivées et départs, bénévoles, prestataire de captation, deux incidents), annexe 3.6 (ISO/IEC 27001:2022, ISO 22301:2019) et annexe 1.1 (110 salariés permanents, environ 1 100 contrats courts, 350 bénévoles, ouverture des ventes à la mi-janvier, théâtre de plein air de 2 000 places).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des identités et des accès définie (cycle de vie des identités et des droits, moindre privilège, identification, authentification et autorisation distinguées, imputabilité, revues) et appliquée aux populations du Festival | 0,5 |
| a-2 | Saisonniers et contrats courts : comptes nominatifs créés à partir du contrat, avec rôle type et date de fin ; fin des huit comptes communs des guichets ; désactivation des 260 comptes de 2027 et des 150 boîtes de messagerie ; revues après le festival et avant l'ouverture des ventes | 0,5 |
| a-3 | Bénévoles (identifiant personnel limité au contrôle des billets, créé en juin et expirant à la fin du festival, fin de l'usage du compte de Mme FRÉMONDAL) et prestataire de captation (comptes nominatifs, droits limités, accès ouvert à la demande, authentification à plusieurs facteurs, traces) | 0,5 |
| a-4 | Plan de continuité et plan de reprise distingués ; durée maximale d'interruption admissible et perte de données maximale admissible définies ; analyse des impacts identifiant les deux situations critiques | 0,5 |
| a-5 | Ouverture des ventes : durée maximale d'interruption, perte de données admissible et solution de repli justifiées par l'incident du 18 janvier 2028 | 0,5 |
| a-6 | Soir d'une représentation : durée maximale d'interruption, perte de données admissible et solution de repli justifiées par l'incident du 15 juillet 2028 ; exercices et retour d'expérience | 0,5 |

**Réponse attendue**

La **gestion des identités et des accès** organise le cycle de vie des identités numériques et de leurs droits (arrivée, mobilité, départ) pour que chaque personne n'accède qu'à ce dont sa fonction a besoin (**moindre privilège**), pendant la seule durée de cette fonction, et que chaque action lui soit **imputable**. Elle distingue l'**identification** (déclarer qui l'on est), l'**authentification** (le prouver) et l'**autorisation** (les droits accordés) ; elle s'appuie sur une source fiable des personnes, des rôles types, des circuits de demande et de validation et des revues périodiques (F12 § 3 ; F10 § 3.1). Au Festival, elle doit couvrir des populations très mobiles : 110 permanents, environ 1 100 artistes, techniciens et saisonniers par an, 30 agents saisonniers des guichets, 350 bénévoles renouvelés à 60 % chaque été et des prestataires comme la société de captation (a-1).

**Règles pour les saisonniers et les contrats courts** (a-2) :
- la source des identités est le contrat signé par l'administration de production : aucun compte n'est plus créé sur un simple courriel ; chaque compte est **nominatif**, reçoit les droits d'un **rôle type** (artiste ou technicien : consultation de son planning ; agent de guichet : vente, sans invitation, annulation ni remboursement) et porte une **date de fin** égale à celle du contrat ;
- les huit comptes communs « GUICHET-1 » à « GUICHET-8 » sont remplacés par des comptes nominatifs pour les 30 agents saisonniers, ce qui rend les ventes, les invitations et les clôtures de caisse imputables (lien avec la question 3.3) ;
- les 260 comptes d'artistes et de techniciens de 2027 et les 150 boîtes de messagerie des saisonniers de 2028 encore actives sont désactivés tout de suite ;
- une **revue des comptes et des droits** est faite par le responsable de chaque application deux fois par an : après le festival, à la fin d'août, et avant l'ouverture des ventes, en novembre.

**Règles pour les bénévoles et les prestataires** (a-3) :
- **bénévoles** : un identifiant personnel (code ou carte) pour chaque bénévole du contrôle, limité à la lecture des billets, sans accès aux données des acheteurs ; les comptes sont créés en juin par Mme FRÉMONDAL à partir de la liste des bénévoles retenus et expirent automatiquement à la fin du festival ; l'usage de son compte de salariée cesse et son mot de passe, écrit sur la mallette des lecteurs, est changé ;
- **prestataire de captation** : un compte nominatif par technicien, limité au dépôt et à la gestion des captations, sans droit d'administration de la plateforme ni accès aux données des abonnés ; un accès ouvert à la demande, pour la durée des tournages, et non plus permanent ; une authentification à plusieurs facteurs, comme pour tout accès à distance ; des traces de connexion conservées ; ces règles sont inscrites dans le contrat ; le compte d'administrateur partagé depuis 2024 est supprimé. ISO/IEC 27001:2022 (annexe 3.6) en fournit les mesures de référence (contrôle des accès, gestion des identités), sans démarche de certification.

**Continuité et reprise** (a-4) : le **plan de continuité d'activité** organise le maintien des activités critiques pendant la crise, éventuellement en **mode dégradé** ; le **plan de reprise d'activité** organise le rétablissement du SI et le **retour à la normale** après l'incident (F12 § 4). Deux notions fixent les objectifs : la **durée maximale d'interruption admissible** (en anglais RTO), au-delà de laquelle l'interruption n'est plus acceptable, et la **perte de données maximale admissible** (RPO), soit la quantité de données que l'on accepte de perdre, mesurée par l'âge des dernières données récupérables. Une analyse des impacts sur l'activité fait apparaître deux moments critiques, que les incidents de 2028 ont révélés faute de tout plan : l'ouverture des ventes et le soir d'une représentation. ISO 22301:2019 (annexe 3.6) en donne le cadre : analyse des impacts, stratégies, plans, exercices et amélioration.

| | Ouverture des ventes (a-5) | Soir d'une représentation (a-6) |
|---|---|---|
| Enjeu | le premier jour représente habituellement 15 % des ventes du festival ; 25 000 connexions en quelques minutes ; image du Festival | 2 000 spectateurs à faire entrer au théâtre de plein air avant le lever de rideau ; sécurité de l'entrée et lutte contre les billets copiés |
| Durée maximale d'interruption admissible | de l'ordre de trente minutes pour la vente en ligne, au lieu de trois heures en 2028 ; les guichets doivent pouvoir vendre ou réserver même si la vente en ligne est saturée | de l'ordre de quinze minutes : l'entrée ne doit pas retarder la représentation (40 minutes de retard en 2028) |
| Perte de données maximale admissible | nulle pour les commandes payées : aucun paiement sans billet (300 commandes reconstituées à la main en deux semaines en 2028) | quelques minutes : la liste de secours doit comprendre les billets vendus jusqu'à l'ouverture des portes, et non ceux de la veille (150 billets manquants en 2028) |
| Solution de repli et prévention | annoncer à SCÉNALYS la date, l'heure et le volume attendu, pour qu'elle dimensionne son service ; ouvrir les ventes par vagues (donateurs et abonnés, puis grand public) et étaler l'envoi des courriels ; file d'attente en ligne avec un message d'attente plutôt qu'une page d'erreur ; consignes d'information du public par le site et le standard ; mode dégradé des guichets (prise de réservations) | lecteurs capables de contrôler hors ligne, à partir de la liste des billets valides chargée avant l'ouverture des portes et mise à jour régulièrement ; connexion de secours indépendante du réseau sans fil du lieu ; liste de secours éditée à l'ouverture des portes sur un ordinateur portable ou sur papier ; procédure écrite et bénévoles formés |
| Reprise | rapprochement automatique des paiements du prestataire avec les commandes de la billetterie pour émettre les billets manquants le jour même ; retour d'expérience avec SCÉNALYS | synchronisation des contrôles faits hors ligne après la représentation pour repérer les billets présentés deux fois ; réparation du réseau ; retour d'expérience |

Les deux dispositifs sont écrits, confiés à des responsables (la responsable de la billetterie pour les ventes, le directeur technique et la chargée des bénévoles pour l'entrée, le responsable des SI pour les moyens techniques), exercés avant chaque échéance (en décembre pour l'ouverture des ventes, en juin pour le festival) et revus après chaque incident ; un plan qui n'a jamais été exercé ne protège pas (a-6).

**Réponses tolérées**
- Autres valeurs de durée maximale d'interruption et de perte de données admissible, si elles sont justifiées par les enjeux de l'annexe 3.4.
- Revue des habilitations annuelle, si une revue après le festival est prévue pour les saisonniers.
- Identification des bénévoles par le seul code du lecteur qu'on leur remet, si elle est nominative et limitée dans le temps.
- Mention de l'authentification à plusieurs facteurs pour les comptes de la billetterie ayant des droits d'administration.

**Erreurs fréquentes**
- *Plan de continuité et plan de reprise confondus* ; durée maximale d'interruption et perte de données admissible inversées ou omises (`ET-02`, `ET-03`, `JUR-S02`).
- *Identification, authentification et autorisation confondues* ; comptes communs conservés avec un mot de passe changé (`ET-28`, `JUR-S05`).
- *Réponse technique* (paramétrage du réseau sans fil, des lecteurs ou des serveurs) ou essais de résistance proposés : hors programme (`JUR-T12`).
- *Bénévoles ou prestataire oubliés*, alors que l'annexe 3.4 les cite (`JUR-T08`) ; *renégociation du contrat de l'ESN développée* : hors du dossier (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des identités et des accès | cycle de vie, rôles, moindre privilège, revues, authentification à plusieurs facteurs | F12 § 3 ; F10 § 3.1 | notion de cours |
| Plans de continuité et de reprise | mode dégradé, retour à la normale, durée maximale d'interruption et perte de données admissibles | F12 § 4 | notion de cours |
| ISO/IEC 27001:2022 | mesures de contrôle des accès | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |

---

### 3.5 – La mesure de l'impact environnemental du système d'information (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'émissions ; aucun chiffre d'étude nationale ; aucun assujettissement à un cadre de durabilité ; analyse du cycle de vie en principe ; hébergement et souveraineté des captations non traités.

**Annexes mobilisées** : annexe 3.5 (premier bilan, éléments non pris en compte, questions des administrateurs), annexe 3.6 (GHG Protocol, méthode Bilan Carbone, RGESN, EcoIndex) et annexe 1.1 (vingt spectacles filmés, plateforme vidéo, 70 % de billets en ligne, objectif 4 de « Lirandel 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Deux limites appuyées sur l'annexe 3.5 : périmètre réduit à la salle des serveurs ; usage seul, sans fabrication ni fin de vie | 0,5 |
| a-2 | Troisième limite (un seul critère, un ratio sans référence ni trajectoire, une conclusion « sobre » non fondée) et réponse argumentée aux deux premières questions des administrateurs | 0,5 |
| a-3 | Démarche : objectif et pilotage, périmètre par scopes, cycle de vie et plusieurs critères, données à collecter, incertitudes ; réponse argumentée sur les écrans des spectateurs | 0,5 |
| a-4 | Deux outils de mesure présentés et appliqués (méthode Bilan Carbone ou GHG Protocol ; EcoIndex), avec leurs limites | 0,5 |
| a-5 | Premier indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |
| a-6 | Deuxième indicateur complet, sur un autre levier | 0,5 |
| a-7 | Troisième indicateur complet, sur un autre levier, et présentation au conseil avec le tableau de bord de « Lirandel 2032 » | 0,5 |

**Réponse attendue**

**Trois limites du premier bilan** :
1. **Un périmètre réduit à la salle des serveurs** (a-1) : le bilan ignore l'essentiel du numérique du Festival, qui tient à la vidéo et aux équipements : vingt captations par an à huit caméras (80 To par an), la diffusion en direct et en différé à 9 000 abonnés, 550 To d'archives conservés sans tri, 40 écrans allumés jour et nuit pendant cinq semaines, 130 postes, 110 smartphones, 60 lecteurs, le site et sa boutique, les services en ligne (billetterie, plateforme vidéo, messagerie) et les réseaux.
2. **L'usage seul, sans fabrication ni fin de vie** (a-1) : seule l'électricité consommée est comptée, alors que la fabrication des équipements pèse le plus souvent davantage que leur usage pour les terminaux (F14 § 1) ; or les postes sont remplacés tous les trois ans, quel que soit leur état, et 90 postes retirés attendent dans la réserve, sans devenir connu.
3. **Une conclusion non fondée** (a-2) : un seul critère, l'énergie, sans émissions de gaz à effet de serre, ni ressources, ni déchets ; un ratio dont le dénominateur (la consommation de l'auditorium) ne dit rien de la sobriété du numérique ; aucune référence, aucune cible, aucune trajectoire. On ne peut donc pas répondre au conseil que le numérique « pèse si peu » ; on ne peut pas davantage comparer aujourd'hui les captations et les directs aux billets papier supprimés : la mesure le permettra, en sachant que la vidéo mobilise stockage, réseaux et écrans et que de nombreux billets dématérialisés sont encore imprimés par les spectateurs (a-2).

**La démarche de mesure** (a-3) :

| Étape | Contenu appliqué au cas |
|---|---|
| Objectif et pilotage | établir une mesure de référence de 2028, refaite chaque année, pour fixer une trajectoire dans l'objectif 4 de « Lirandel 2032 » ; pilotage par M. TERNAVAUX, sous la responsabilité du directeur (de la directrice) administratif(ve) et financier(ère), présentation au conseil |
| Périmètre | les équipements et services que le Festival possède ou achète pour son numérique, répartis selon les scopes du GHG Protocol ou de la méthode Bilan Carbone : électricité consommée par la salle des serveurs, les postes et les écrans (scope 2) ; fabrication des équipements achetés, services en ligne achetés (plateforme vidéo, stockage des archives, billetterie, messagerie), prestations de captation et fin de vie des équipements (scope 3) ; fluides de la climatisation de la salle (scope 1) |
| Cycle de vie | raisonner sur tout le cycle de vie, selon les principes de l'analyse du cycle de vie : fabrication, transport, usage, fin de vie ; suivre le climat et, autant que possible, les ressources et les déchets |
| Données à collecter | inventaire du parc (type, nombre, date d'achat, durée d'usage, devenir) ; consommation de la salle (sous-compteur) et estimation de celle des postes, des écrans (heures d'allumage) et des lecteurs ; volumes stockés et copies ; heures diffusées et nombre de spectateurs des directs ; données environnementales demandées aux fournisseurs (plateforme vidéo, hébergeur des archives, SCÉNALYS, ESN, société de captation) ; facteurs d'émission tirés d'une base reconnue |
| Incertitudes | hypothèses et estimations écrites, pour que la mesure soit refaite à l'identique chaque année et que les évolutions soient comparables |

**Les écrans des spectateurs** (a-3) : leur usage pour regarder les directs relève des autres émissions indirectes liées à l'utilisation des produits vendus (scope 3, annexe 3.6). Il est raisonnable de l'**estimer à part**, à partir des heures de visionnage et d'hypothèses écrites, sans l'ajouter à l'empreinte directe du Festival : le Festival ne maîtrise pas ces écrans, mais ses choix (qualité de diffusion par défaut, passage à l'ultra haute définition) en modifient l'empreinte, ce qui intéresse le conseil.

**Deux outils de mesure** (a-4) :
- **la méthode Bilan Carbone ou le GHG Protocol** : comptabilité des émissions de gaz à effet de serre par scope, chaque donnée d'activité (kWh, nombre d'équipements, téraoctets stockés, heures diffusées) étant multipliée par un facteur d'émission ; outil de référence pour l'empreinte annuelle, dont la qualité dépend des données des fournisseurs ;
- **EcoIndex** : note de A à G d'une page web, fondée sur sa complexité, le poids des données transférées et le nombre de requêtes ; elle s'applique à la page d'accueil du site (9 Mo, vidéo lancée dès l'ouverture) et aux pages de la boutique et de la billetterie ; c'est un indicateur relatif, qui n'est pas une analyse du cycle de vie. Le RGESN fournit ensuite les critères d'écoconception pour améliorer ces pages et la future application.

**Trois indicateurs** (a-5 à a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Empreinte carbone annuelle du numérique du Festival (a-5) | somme, en tonnes équivalent CO2, des émissions de fabrication des équipements achetés dans l'année, de l'électricité consommée par la salle des serveurs, les postes et les écrans, et des services en ligne et prestations de captation achetés, chaque donnée d'activité étant multipliée par son facteur d'émission | inventaire du parc et factures d'achat, sous-compteur de la salle, heures d'allumage des écrans, données des fournisseurs (plateforme vidéo, hébergeur, SCÉNALYS, ESN, société de captation), facteurs d'émission de la méthode retenue | annuelle | mesure de référence 2028 présentée au conseil en 2029, puis baisse d'au moins 20 % en 2032 | environnement |
| Durée d'usage moyenne des postes de travail retirés (a-6) | somme des durées d'usage des postes retirés dans l'année / nombre de postes retirés dans l'année | inventaire du parc (dates de mise en service et de retrait) | annuelle | au moins cinq ans dès 2030, au lieu de trois, et réemploi ou reconditionnement des 90 postes en réserve en 2029 | environnement |
| Score EcoIndex moyen des pages les plus consultées du site (a-7) | moyenne des scores EcoIndex (sur 100) des dix pages les plus consultées (accueil, programme, billetterie, boutique) | mesure EcoIndex et statistiques de fréquentation du site | trimestrielle | au moins C pour chaque page à la fin de 2029, page d'accueil sans vidéo lancée automatiquement | environnement |

Passer de trois à cinq ans de durée d'usage pour 130 postes réduirait d'environ 40 % les postes achetés chaque année (de l'ordre de 26 au lieu de 43), donc les émissions de fabrication. Les trois indicateurs rejoignent le tableau de bord de « Lirandel 2032 », sur l'axe environnemental, et sont présentés chaque année au conseil avec leur mesure de référence (a-7).

**Réponses tolérées**
- Autres outils : sous-compteurs ou mesures de consommation des équipements, analyse du cycle de vie en principe, efficacité énergétique du centre de données de l'hébergeur, si leur portée est expliquée.
- Autres indicateurs complets et appliqués au cas : volume de captations conservé (en téraoctets, copies comprises) avec une règle de tri ; part des équipements retirés réemployés ou reconditionnés ; consommation électrique des écrans pendant le festival ; part des billets présentés sur un écran plutôt qu'imprimés.
- Écrans des spectateurs exclus du périmètre, si l'exclusion est justifiée et signalée au conseil ; ou inclus dans le scope 3, s'ils sont présentés séparément.
- Cible de baisse différente, si elle est datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Empreinte du SI limitée à l'électricité*, oubli de la fabrication et de la fin de vie (`ET-38`).
- *Indicateurs génériques ou incomplets*, sans source, fréquence ou cible (`ET-18`, `JUR-A02`).
- *Chiffre d'étude nationale cité de mémoire* ou facteur d'émission inventé présenté comme réel (F14 § 8) ; *calcul d'émissions tenté*.
- *Assujettissement à un cadre de reporting de durabilité recherché*, hors sujet (`JUR-T07`) ; *hébergement ou souveraineté des captations traités* à la place de la mesure.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| GHG Protocol | scopes 1, 2 et 3, dont l'utilisation des produits vendus | `ghg_protocol` ; F14 § 4 | en vigueur |
| Méthode Bilan Carbone | comptabilité des émissions, facteurs d'émission | `methode_bilan_carbone` ; F14 § 4 | en vigueur |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | en vigueur |
| RGESN, version 2024 | critères d'écoconception des services numériques | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
| Empreinte du numérique et cycle de vie | fabrication, usage, fin de vie ; durée de vie des équipements | F14 § 1 et § 4 | notion de cours |
