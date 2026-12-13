# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 88 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et modèle SAM ; § 4, organisation de la DSI et relations avec les métiers ; § 8, pièges), F04 ESN et contrats (§ 1, typologie ; § 3, niveaux de service et pénalités ; § 4, clauses critiques ; § 6, risques de la relation), F05 projets (§ 1, acteurs ; § 5, risques ; § 6, qualité, recette et maintenance ; § 8, erreurs de gestion de projet), F06 connaissances (§ 1, tacite et explicite ; § 2.3, appropriation ; § 6, pièges), F09 performance du SI (§ 4, tableau de bord du SI ; § 7, pièges), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 5, AI Act), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 L'alignement du système d'information sur la stratégie de services | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) | 4 |
| 1.2 Le tableau de bord du système d'information | `1.2.e` Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) | 2,5 |
| 1.3 La vision artificielle au contrôle des coques | `1.3.d` Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … | 2 |
| 1.4 Le pilotage du projet « Portail 2 » | `1.5.a` Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable ; `1.5.e` Identification et gestion des risques (maintenance, évolutivité, sécurité) ; `1.5.f` Mise en œuvre et contrôle du plan qualité | 2,5 |
| 1.5 La relation avec KORALDIS Numérique | `1.4.a` Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques | 1,5 |
| 1.6 L'appropriation de la base de connaissances techniques | `1.6.e` Leviers d'appropriation et de transformation des pratiques professionnelles | 1,5 |
| **Dossier 1 – Aligner le système d'information sur la stratégie de services et piloter ses projets** |  | **14** |

Répartition indicative : connaissances (modèle d'alignement stratégique, intégration des dimensions ESG à un tableau de bord, apprentissage automatique, pilotage de projet et plan qualité, clauses d'un contrat au forfait, gestion des connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, 1.6 a-1, et la part de définition des autres items) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

Aucune règle de droit n'est attendue : les pouvoirs du conseil d'administration, les garanties accordées aux propriétaires et les clauses du contrat avec KORALDIS Numérique sont des faits donnés par l'énoncé ; aucun droit des sociétés, du travail, de la consommation ou de la propriété intellectuelle, aucune procédure de choix d'un prestataire, aucun chiffrage et aucun calcul ne sont demandés.

---

### 1.1 – L'alignement du système d'information sur la stratégie de services (4 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (services dans « VORTANEL 2031 », note de la directrice des services, note de la DSI, témoignages), 1.1 (groupe, réseau, système d'information, « VORTANEL 2031 ») et 1.7 (modèle d'alignement stratégique).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèle présenté avec ses mots : deux axes (ajustement stratégique entre l'externe et l'interne, intégration fonctionnelle entre le métier et les TI), quatre domaines, chemins d'alignement ; alignement permanent, non réduit à un choix technique | 1 |
| a-2 | Défauts d'alignement analysés dans chacun des quatre domaines à partir de l'annexe 1.2, avec une conclusion sur la cohérence d'ensemble (0,5 pour deux domaines analysés, 1 pour trois, 1,5 pour quatre avec la conclusion) | 1,5 |
| b-1 | Trois évolutions du SI, chacune rattachée à un domaine du modèle et à un objectif de « VORTANEL 2031 » et justifiée par l'annexe (0,5 par évolution complète) | 1,5 |

**Réponse attendue**

*1.1 a) – Le modèle d'alignement et les défauts d'alignement*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation (F01 § 1). Le modèle de **Henderson et Venkatraman** (1993, *Strategic Alignment Model*) l'analyse selon **deux axes** (annexe 1.7) : l'**ajustement stratégique**, entre les choix tournés vers l'extérieur (positionnement sur le marché) et l'organisation interne qui les met en œuvre ; l'**intégration fonctionnelle**, entre le domaine du métier et celui des technologies de l'information. Leur croisement donne **quatre domaines** : la stratégie de l'entreprise, la stratégie des technologies de l'information, l'organisation et les processus métier, les infrastructures et les processus du SI. L'alignement exige que les quatre restent cohérents ; il peut suivre plusieurs chemins : la stratégie de l'entreprise entraîne l'organisation puis le SI (exécution de la stratégie), ou la technologie ouvre une stratégie nouvelle (potentiel concurrentiel). Il ne se réduit pas à l'achat d'un logiciel (1 pt).

**Les défauts d'alignement, domaine par domaine** (1,5 pt) :

| Domaine | Ce que montre l'annexe 1.2 | Défaut d'alignement |
|---|---|---|
| **Stratégie de l'entreprise** (externe, métier) | « VORTANEL 2031 » change de métier : passer « de la vente d'un bateau à une relation suivie avec chaque bateau et son propriétaire » ; services de 8 % à 20 % du chiffre d'affaires ; une concurrente, OSTRAMER Yachts, vend déjà un abonnement connecté | la stratégie est claire, mais elle a été arrêtée sans sa dimension numérique : le président-directeur général demande après coup « ce que le système d'information fait pour cela » |
| **Stratégie des technologies de l'information** (externe, TI) | aucune orientation du SI liée au plan ; investissements décidés au coup par coup lors du budget, aucun relié à « VORTANEL 2031 » ; données des 5 000 bateaux connectés vues comme un sujet technique ; « personne ne nous a demandé ce que nos données […] pourraient rapporter » | ce domaine est vide : le SI n'a pas de stratégie propre ; la seule ressource numérique qui distingue CHANTIERS VORTANEL (les bateaux connectés) n'est pas mise au service de l'offre, alors qu'OSTRAMER Yachts en fait son argument |
| **Organisation et processus métier** (interne, métier) | abonnements vendus par une quarantaine de concessionnaires, chacun avec son contrat, ses prix et son tableur ; location sur les logiciels d'une trentaine de concessionnaires ; historique des bateaux d'occasion dispersé ; le siège ne sait pas combien de bateaux sont sous contrat | les processus de services n'existent pas à l'échelle du groupe : la stratégie n'a pas été traduite en processus communs au siège et au réseau (défaut d'ajustement côté métier) |
| **Infrastructures et processus du SI** (interne, TI) | PGI de 2012 conçu pour produire et livrer : le bateau « disparaît » après la livraison ; portail centré sur les commandes de bateaux neufs ; données des boîtiers réservées à l'application des propriétaires ; tableurs ; DSI rattachée au directeur administratif et financier, hors du comité de direction, occupée à 70 % par l'existant des usines | le SI soutient l'ancien métier et ne connaît ni le propriétaire, ni l'entretien, ni l'abonnement, ni la location : il ne peut pas soutenir les nouveaux processus (défaut d'intégration fonctionnelle) |

**Conclusion** : seul le domaine de la stratégie de l'entreprise a changé ; les trois autres restent dans la logique « produire et livrer ». Aucun chemin d'alignement ne fonctionne : ni l'exécution de la stratégie (la stratégie de services n'est déclinée ni dans les processus ni dans le SI), ni le potentiel concurrentiel (les données des bateaux connectés n'inspirent pas l'offre). Le désalignement est stratégique et organisationnel avant d'être technique : imposer un logiciel de location aux concessionnaires, sans processus commun, ne suffirait pas, comme le rappelle le concessionnaire d'Europe du Sud.

*1.1 b) – Trois évolutions du système d'information*

Trois évolutions (0,5 pt chacune, si le domaine, l'objectif et la justification sont indiqués) :

| Évolution | Domaine du modèle | Objectif de « VORTANEL 2031 » | Justification tirée de l'annexe 1.2 |
|---|---|---|---|
| **1. Suivre chaque bateau et son propriétaire après la livraison** : le SI enregistre le propriétaire actuel, le concessionnaire, les entretiens, les réparations et l'abonnement de chaque bateau, et partage ces informations avec les concessionnaires | infrastructures et processus du SI, au service de l'organisation et des processus métier | objectif 1 (services), et objectif 2 (les réparations suivies éclairent les retours sous garantie) | le bateau « disparaît » après la livraison ; le siège ne connaît ni les contrats ni l'historique ; c'est la condition de la « relation suivie » voulue par le plan |
| **2. Faire des données des bateaux connectés une ressource des services** : décider quelles données des boîtiers sont mises à la disposition de la direction des services et des concessionnaires pour proposer les visites de l'abonnement d'entretien, en informant les propriétaires et dans le respect du RGPD, en principe | stratégie des technologies de l'information (chemin du potentiel concurrentiel) | objectif 1 (abonnements d'entretien) | données de 5 000 bateaux inexploitées par les services ; OSTRAMER Yachts vend déjà un abonnement fondé sur les données du bateau ; l'organisation technique de ces données n'est pas à détailler ici |
| **3. Doter le réseau d'outils communs pour les services, dans le portail des concessionnaires** : vente et suivi des abonnements selon un contrat unique, réservation des locations dans tous les pays, en tenant compte des logiciels déjà utilisés par les concessionnaires | organisation et processus métier, soutenus par les infrastructures du SI | objectif 1 (abonnements et location) | une quarantaine de contrats et de tableurs différents ; une trentaine de logiciels de location ; le projet « Portail 2 » doit être recadré en ce sens (question 1.4) |

Ces évolutions supposent que la DSI participe à la stratégie : associer la directrice des systèmes d'information au comité de direction et arbitrer les investissements du SI au regard des objectifs de « VORTANEL 2031 », plutôt qu'au coup par coup. Priorité : l'évolution 1, qui conditionne les deux autres et la revente certifiée d'occasion.

**Réponses tolérées**
- Désignation des domaines par les termes anglais du modèle, ou présentation des quatre chemins d'alignement (exécution de la stratégie, transformation technologique, potentiel concurrentiel, niveau de service), si le chemin retenu est appliqué au cas.
- Évolution portant sur la place de la DSI (rattachement à la direction générale, présence au comité de direction, arbitrage des investissements par les objectifs), rattachée au domaine de la stratégie des TI, à la place de l'une des trois.
- Évolution qui prépare la revente certifiée d'occasion par un historique fiable du bateau, si elle reste au niveau de l'alignement, sans solution technique détaillée.
- Analyse présentée sous forme de schéma des quatre domaines, annoté par les constats.

**Erreurs fréquentes**
- *Modèle récité sans application aux annexes* (`JUR-T01` ; `JUR-T03`) ou *modèle absent* (`JUR-T02` ; `JUR-G03` avis motivé fondé sur la théorie).
- *Alignement réduit au remplacement du PGI ou à l'achat d'un logiciel de location* (`JUR-G02` ; ET-06).
- *Modèle mal attribué ou daté de 1999* (réimpression), *présenté comme une norme* (F01 § 8).
- *Chaîne de valeur, analyse stratégique générale du marché de la plaisance ou schéma directeur construit* — non demandés (`JUR-T07`).
- *Évolutions chiffrées ou sans lien avec un domaine et un objectif*.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle d'alignement stratégique (Henderson et Venkatraman, 1993) | deux axes, quatre domaines, chemins d'alignement | `henderson_venkatraman_1993` / F01 § 1 | publié [V pour la référence, S pour le contenu] |
| Alignement stratégique | cohérence permanente ; erreur de l'adéquation technique | F01 § 1 et § 8 ; ET-06 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | données des propriétaires protégées, en principe | `rgpd` | en vigueur depuis le 25/05/2018 [V] |

---

### 1.2 – Le tableau de bord du système d'information (2,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.e` « Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (tableau de bord actuel, demande du conseil d'administration, données disponibles, attentes), 1.1 (effectif, DSI, système d'information, « VORTANEL 2031 ») et 1.7 (tableau de bord du SI, RGPD).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Apport de l'intégration des dimensions ESG : un seul tableau de bord, indicateurs reliés aux objectifs et aux autres axes, non isolés ; appliqué à la demande du conseil et au constat d'un tableau limité au budget | 0,5 |
| a-2 | Quatre indicateurs complets (formule, source, fréquence, cible, axe), au moins un par dimension E, S et G, justifiés par l'annexe 1.3 (0,5 pour deux indicateurs complets, 1 pour trois, 1,5 pour quatre) | 1,5 |
| a-3 | Deux règles de pilotage applicables (intégration au tableau unique et calendrier, responsable, seuil d'alerte et décision, mesure de référence pour un indicateur sans données) | 0,5 |

**Réponse attendue**

Un **tableau de bord du SI** est une sélection limitée d'indicateurs reliés aux objectifs, chacun défini par une formule, une source, une fréquence, une cible et un axe (annexe 1.7 ; F09 § 4). **Intégrer les dimensions environnementale, sociale et de gouvernance** consiste à placer, à côté des indicateurs financiers et de service, des indicateurs qui mesurent les effets du SI sur l'environnement et sur les personnes et la qualité de sa gouvernance, reliés aux mêmes objectifs et suivis par les mêmes instances, au lieu d'un rapport séparé (limite du programme). Chez CHANTIERS VORTANEL, le comité de direction ne voit qu'une page budgétaire ; le conseil demande de suivre aussi l'énergie, le renouvellement des équipements, l'accessibilité, la protection des données et la place des femmes ; le directeur administratif et financier refuse « un second tableau de bord à côté du budget ». L'intégration répond aux deux : un seul tableau, qui sert l'objectif 3 de « VORTANEL 2031 » et la confiance des propriétaires (0,5 pt).

**Quatre indicateurs** (1,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Durée moyenne d'usage des équipements retirés du parc | somme des durées entre l'achat et le retrait des équipements retirés sur la période / nombre d'équipements retirés | outil de gestion du parc (dates d'achat et de retrait) | trimestrielle pour le comité de direction, annuelle pour le conseil | au moins 6 ans pour les équipements retirés à partir de 2030, contre 4 ans aujourd'hui | environnement |
| Consommation d'électricité du SI | électricité de la salle informatique (compteur) + électricité de la plateforme en nuage (déclaration de l'hébergeur), en MWh | relevé mensuel du compteur de la salle ; estimation de NIMBARELLE, à obtenir chaque trimestre | trimestrielle | baisse de 20 % en 2031 par rapport aux 500 MWh de 2027 (environ 400 MWh pour la salle et 100 MWh pour le nuage) | environnement |
| Part des parcours essentiels de l'application des propriétaires jugés accessibles | parcours essentiels (connexion, position du bateau, lecture des alarmes, prise de rendez-vous) conformes à la grille d'accessibilité lors de l'audit / parcours essentiels × 100 | audit annuel d'accessibilité, complété par l'avis d'un panel de propriétaires âgés ou malvoyants | annuelle | mesure de référence à la fin de 2028, puis 100 % à la fin de 2029 | social |
| Part des traitements de données des plaisanciers revus dans l'année | traitements revus au cours des douze derniers mois (finalité, données, durée de conservation, accès) / traitements de données des plaisanciers inscrits au registre × 100 | registre des traitements tenu par la déléguée à la protection des données | semestrielle | 100 % à la fin de 2028 (aujourd'hui, seuls 5 traitements sur 12 ont été revus depuis 2025) | gouvernance |

Justification : la durée d'usage mesure le premier levier environnemental du SI, la fabrication des équipements, aujourd'hui renouvelés tous les quatre ans quel que soit leur état (330 en 2027) ; la consommation d'électricité complète la mesure sans s'y substituer, car la sobriété ne se réduit pas aux économies d'énergie ; l'accessibilité répond aux plaintes des propriétaires âgés ou malvoyants, que rien ne mesure ; la revue des traitements montre que les données des plaisanciers, protégées par le RGPD, sont tenues sous contrôle.

**Deux règles de pilotage** (0,5 pt) :
1. **Un tableau unique et intégré** : les indicateurs ESG figurent sur la même page que le budget du SI, chacun relié à un objectif de « VORTANEL 2031 » et à un axe ; le comité de direction les examine chaque trimestre, le conseil reçoit la synthèse annuelle, avec la même définition d'un exercice à l'autre.
2. **Un responsable, un seuil et une décision** : chaque indicateur a un responsable (la DSI pour le parc et l'énergie, la déléguée à la protection des données pour les traitements, la DSI avec la direction des services pour l'accessibilité), une cible et un seuil d'alerte ; un indicateur sous son seuil appelle une action présentée au comité suivant ; un indicateur sans données, comme l'accessibilité, commence par une mesure de référence avant de recevoir une cible.

**Réponses tolérées**
- Indicateur social sur la place des femmes, s'il est complet et justifié par l'annexe 1.3 : part des femmes dans les recrutements de la DSI = femmes recrutées / personnes recrutées × 100, source direction des ressources humaines, annuelle, cible 40 % des recrutements d'ici 2031 (7 femmes sur 38 aujourd'hui, aucune parmi les 6 responsables d'équipe), axe social.
- Part des équipements retirés réemployés ou reconditionnés plutôt que détruits (axe environnement), si le suivi de leur devenir est d'abord organisé.
- Tableau présenté selon les axes d'un tableau de bord prospectif du SI (contribution, utilisateurs, processus, avenir), si les indicateurs ESG y sont intégrés.
- Cibles différentes, si elles sont datées et cohérentes avec les données de l'annexe.

**Erreurs fréquentes**
- *Indicateurs génériques, sans cible ni source, ou cinq champs incomplets* (ET-18 ; `JUR-A02` justifier chaque indicateur).
- *Indicateurs ESG présentés dans un tableau séparé du budget* (limite du programme 1.2 ; refus du directeur administratif et financier).
- *Seule l'énergie suivie, ou sobriété confondue avec les économies d'énergie* (ET-12 ; ET-38).
- *Indicateurs de l'état de durabilité du groupe, codes ESRS ou chiffres d'études nationales sur le numérique* — non demandés (`JUR-T07`).
- *Analyse des écarts du budget du SI* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord du SI intégrant l'ESG | cinq champs, indicateurs intégrés, axes | F09 § 4 et § 7 ; F01 § 6 ; ET-18 | notion de cours |
| Sobriété et empreinte du SI | fabrication des équipements, durée d'usage | ET-12 ; ET-38 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | données des plaisanciers protégées ; registre des traitements, en principe | `rgpd` | en vigueur depuis le 25/05/2018 [V] |

---

### 1.3 – La vision artificielle au contrôle des coques (2 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des SI : `1.3.d` « Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … ». Limite : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (note du directeur de la qualité, proposition de LUMIVIRE Vision), 1.1 (sites, gammes, « VORTANEL 2031 ») et 1.7 (apprentissage automatique, AI Act).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Fonctionnement expliqué : apprentissage supervisé sur des photos annotées, modèle, détection avec type et niveau de confiance, décision du contrôleur, deux erreurs possibles (défaut manqué, fausse alerte) ; distinction avec l'IA générative | 0,5 |
| a-2 | Usages appréciés au regard du cas : contrôle systématique et plus précoce, effet sur les retours sous garantie, traçabilité, contrôleur recentré sur les cas douteux | 0,5 |
| a-3 | Trois limites tirées de l'annexe, chacune avec sa conséquence ou sa parade (faillibilité contre l'argument commercial, représentativité des exemples, place des contrôleurs ; 0,5 pour deux limites, 1 pour trois) | 1 |

**Réponse attendue**

**Le fonctionnement** (0,5 pt ; annexe 1.7 ; F13 § 1) : la solution relève de l'**apprentissage automatique supervisé**, appliqué à des images (apprentissage profond), et non de l'IA générative, qui produit des contenus nouveaux : elle détecte et classe, elle ne crée rien.
1. **L'apprentissage** : le modèle reçoit environ 40 000 photos de coques sur lesquelles des contrôleurs ont entouré les défauts et noté leur type (bulle, zone sèche, fissure) ; à partir de ces exemples dont la bonne réponse est connue, il apprend à associer des caractéristiques de l'image à chaque type de défaut.
2. **Le modèle** : c'est le résultat de cet apprentissage, une règle de décision qui s'applique ensuite à des images qu'il n'a jamais vues.
3. **La détection** : à chaque démoulage, les caméras photographient la coque ; le logiciel entoure les zones suspectes, propose un type de défaut et un niveau de confiance ; le contrôleur confirme ou écarte chaque signalement, et sa décision, enregistrée, peut servir à réentraîner le modèle.
4. **Les erreurs possibles** : un **défaut manqué** (le modèle laisse passer environ un défaut sur vingt sur le jeu d'essai) et une **fausse alerte** (environ une zone signalée sur dix est sans défaut) ; régler le niveau de confiance à partir duquel une zone est signalée déplace le compromis entre les deux.

**Les usages** (0,5 pt) : un contrôle **systématique**, avec la même attention pour chaque coque, dans les deux usines ; une détection **plus précoce**, à la sortie du moule plutôt qu'à l'assemblage ou chez le propriétaire, alors que les défauts de stratification causent environ un retour sous garantie sur quatre : la solution sert directement l'objectif 2 de « VORTANEL 2031 » ; une **traçabilité** (les images de chaque coque conservées permettent de rechercher les causes par moule ou par équipe) ; un contrôleur **recentré** sur les zones douteuses et sur la décision. C'est un outil d'aide au contrôle : il change le métier des contrôleurs, de l'inspection de toute la surface vers la vérification et l'analyse des causes.

**Trois limites** (1 pt ; F13 § 3) :
1. **La solution n'est pas infaillible** : environ un défaut sur vingt passerait, ce qui dément l'argument « plus aucun défaut ne sortira de vos usines » ; les fausses alertes, environ une sur dix, prennent du temps aux contrôleurs. Parade : garder une décision humaine sur chaque coque et des contrôles en aval, mesurer les deux erreurs sur les coques de CHANTIERS VORTANEL avant de réduire le contrôle à l'œil.
2. **Des exemples peu représentatifs** : un tiers des photos d'apprentissage vient d'un autre constructeur, avec d'autres moules et d'autres couleurs de coque ; les coques des vedettes électriques, plus légères et faites d'une autre résine, sont produites en petit nombre (15 % des vedettes livrées) et les contrôleurs, qui les connaissent encore mal, risquent de les annoter de façon moins fiable : le modèle apprendra peu et mal sur cette gamme et risque de se tromper davantage sur ces coques (biais d'apprentissage). Parade : enrichir l'apprentissage avec des photos annotées de chaque gamme et de chaque usine, puis mesurer les erreurs par gamme avant le déploiement.
3. **La place des contrôleurs** : ils craignent d'être remplacés, alors que leur savoir-faire est la source des annotations dont le modèle apprend ; sans leur adhésion, les annotations et les décisions seront de mauvaise qualité. Parade : présenter la solution comme un assistant, confier aux contrôleurs l'annotation, la validation des signalements et le suivi des erreurs, et les former ; en principe, l'AI Act, fondé sur une approche par les risques, impose depuis le 2 février 2025 aux organisations qui utilisent un système d'IA d'assurer à leur personnel un niveau suffisant de maîtrise de l'IA (annexe 1.7). Aucune analyse du droit du travail n'est attendue.

**Réponses tolérées**
- Termes « faux négatif » et « faux positif » pour le défaut manqué et la fausse alerte.
- Limite tenant à la dépendance à l'éditeur (évolutions du modèle, réversibilité, réutilisation des images), ou au coût et à la maintenance du modèle, à la place de l'une des trois.
- Mise en œuvre progressive (une usine ou une gamme d'abord, en parallèle du contrôle actuel) proposée comme parade.

**Erreurs fréquentes**
- *Solution présentée comme une IA générative* (ET-09) ou *comme infaillible*, en reprenant l'argument commercial (ET-19 opportunités sans risques).
- *Description purement technique du modèle, sans effet sur le métier des contrôleurs ni sur les retours sous garantie* (limite du programme 1.3 ; `JUR-T03`).
- *Calcul de taux d'erreur ou explication du fonctionnement interne du modèle* — non demandés (hors programme).
- *Classement du système au regard de l'AI Act, analyse du droit du travail* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Apprentissage automatique supervisé et IA générative | typologie, erreurs, biais, effets métiers | F13 § 1 et § 3 ; ET-09 ; ET-19 | notion de cours |
| Règlement (UE) 2024/1689 (AI Act), modifié par le règlement (UE) 2026/1744 | approche par les risques, maîtrise de l'IA depuis le 02/02/2025, en principe | `ai_act`, `omnibus_numerique_ia` / F13 § 5 | en vigueur ; application échelonnée [V] |

---

### 1.4 – Le pilotage du projet « Portail 2 » (2,5 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de SI : `1.5.a` « Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable » ; `1.5.e` « Identification et gestion des risques (maintenance, évolutivité, sécurité) » ; `1.5.f` « Mise en œuvre et contrôle du plan qualité ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (compte rendu du comité de pilotage, contrat, constats du chef de projet, échelle de cotation), 1.1 (réseau, export, système d'information) et 1.7 (pilotage d'un projet, plan qualité et recette, RGPD).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois erreurs de pilotage tirées de l'annexe, situées dans le déroulement du projet, chacune avec sa conséquence (périmètre modifié sans décision, comité et risques non pilotés, recette et utilisateurs délaissés) | 1 |
| b-1 | Registre : trois risques (maintenance, évolutivité, sécurité) tirés du cas, cotés avec l'échelle de l'annexe et une criticité cohérente, chacun avec une mesure de traitement (0,5 pour les risques cotés, 0,5 pour les mesures) | 1 |
| c-1 | Plan qualité de la recette : tests (fonctionnels, échanges avec le PGI, performances, exigences de sécurité, données fictives), critères d'acceptation mesurables, procès-verbal prononcé par CHANTIERS VORTANEL, concessionnaires représentatifs associés | 0,5 |

**Réponse attendue**

*1.4 a) – Trois erreurs de pilotage*

Piloter un projet, c'est tenir ensemble son périmètre, son calendrier, ses risques et sa qualité par des décisions prises aux jalons par un comité de pilotage (annexe 1.7 ; F05 § 1 et § 8). Trois erreurs (1 pt) :

| Étape | Erreur | Conséquence |
|---|---|---|
| **Périmètre et cadrage** | la location et les abonnements ont été ajoutés en janvier 2028 par un simple courriel de la directrice des services, sans analyse d'impact, sans décision du comité de pilotage, sans nouveau calendrier ni avenant, alors que le cahier des charges date de juin 2027, avant « VORTANEL 2031 » | trois mois de retard (avril → juillet 2028), une « facture complémentaire » annoncée, un forfait dont le contenu n'est plus défini, et des fonctions ajoutées sans exigences ni tests |
| **Organisation et suivi** | comité de pilotage réuni deux fois en huit mois, chef de projet à mi-temps, aucun registre des risques | aucune décision aux jalons ; des risques majeurs (fin de la maintenance du PGI en 2029, montée en charge, comptes partagés) découverts tard ou pas traités |
| **Recette et utilisateurs** | recette confiée à KORALDIS Numérique seule, sans critères d'acceptation ni cas de test écrits par CHANTIERS VORTANEL ; six concessionnaires français consultés, aucun étranger alors que 72 % du chiffre d'affaires est réalisé à l'export ; traductions « à la fin » | risque d'accepter un portail non conforme (la livraison vaut acceptation après huit jours sans réserve) et de le voir rejeté par le réseau étranger |

*1.4 b) – Le registre des risques*

Un risque se cote en probabilité et en impact, puis se traite et se suit (F05 § 5). Registre selon l'échelle de l'annexe 1.5 (1 pt) :

| Risque | Ce qui le révèle | Probabilité | Impact | Criticité | Mesure de traitement |
|---|---|---|---|---|---|
| **Maintenance** : les échanges avec le PGI de 2012 cessent de fonctionner ou ne peuvent plus être corrigés | fichiers échangés chaque nuit, écrits pour une version du PGI que son éditeur cessera de maintenir à la fin de 2029 ; seuls deux développeurs de KORALDIS Numérique les connaissent ; maintenance garantie trois mois seulement | 3 (probable) | 4 (commandes et garanties du réseau bloquées) | 12 : prioritaire | documenter les échanges et les isoler du reste du portail pour pouvoir changer de PGI sans tout réécrire ; tester ces échanges à chaque évolution ; prévoir la maintenance au-delà des trois mois (question 1.5) |
| **Évolutivité** : le portail ne supporte pas l'élargissement aux services et la saison des réservations | connexions qui pourraient tripler d'avril à juin ; portail dimensionné pour les volumes de 2019 ; location et abonnements ajoutés en cours de route | 3 (probable) | 3 (service aux concessionnaires dégradé, objectif 1 retardé) | 9 : prioritaire | inscrire les volumes de la saison haute dans les exigences et vérifier les performances avant la mise en service ; livrer d'abord le socle (commandes, garanties), puis les services par étapes décidées par le comité |
| **Sécurité** : accès non maîtrisé aux données du réseau et des plaisanciers | un seul identifiant par concession, partagé par tous ses vendeurs et mécaniciens ; coordonnées des plaisanciers dans le portail avec les abonnements | 3 (probable : l'identifiant partagé existe déjà, et les coordonnées des plaisanciers arriveront avec les abonnements) | 4 (coordonnées des plaisanciers exposées, données protégées par le RGPD en principe) | 12 : prioritaire | inscrire dans les exigences du projet des comptes individuels et un accès des concessions limité à leurs propres clients, et le vérifier en recette ; ne reprendre que les données des plaisanciers nécessaires ; la politique d'accès du réseau n'est pas à détailler ici |

Les trois risques dépassent le seuil de 9 : ils sont suivis à chaque comité de pilotage, avec un responsable et une date.

*1.4 c) – Le plan qualité de la recette*

Le **plan qualité** fixe les rôles, les revues, le plan de tests, les critères d'acceptation et la gestion des anomalies ; la recette est conduite par le client (annexe 1.7 ; F05 § 6). Pour « Portail 2 » (0,5 pt) :
- **Les tests** : un cahier de recette écrit par CHANTIERS VORTANEL, dont chaque cas de test est relié à une exigence, y compris pour la location et les abonnements, la tablette et chaque langue ; des tests de bout en bout des échanges avec le PGI (une commande saisie dans le portail arrive complète dans le PGI) ; une vérification des performances avec les volumes de la saison haute ; la vérification des exigences de sécurité (comptes individuels, accès limité aux clients de la concession) ; des données de test fictives ou rendues anonymes ; les anomalies enregistrées et classées (bloquante, majeure, mineure).
- **Les critères d'acceptation** : aucune anomalie bloquante ; au plus cinq anomalies majeures, chacune avec une date de correction ; au moins 95 % des cas de test réussis ; des temps de réponse respectés aux volumes de la saison haute ; aucune commande perdue dans les échanges avec le PGI. Le procès-verbal est prononcé par CHANTIERS VORTANEL, sur décision du comité de pilotage, et non par l'ESN.
- **Le rôle des concessionnaires** : un panel d'utilisateurs clés représentatif du réseau (France et chaque filiale, plusieurs langues, vendeurs, mécaniciens et loueurs) écrit des scénarios réels, conduit la recette utilisateurs et donne un avis formel ; un pilote sur quelques concessions, en France et à l'étranger, précède la généralisation.

**Réponses tolérées**
- Autres erreurs justifiées par l'annexe : cahier des charges non revu après « VORTANEL 2031 », traductions repoussées à la fin, chef de projet à mi-temps sur un projet critique, comité présidé par le directeur du réseau sans la DSI ni la direction des services.
- Cotations différentes d'un niveau, si elles sont justifiées par l'échelle et la criticité recalculée en cohérence.
- Mise en service par étapes (socle puis services) ou maintien temporaire du portail de 2019 présentés comme mesures.
- Référence à la maintenance corrective et évolutive, ou à la revue de projet aux jalons.

**Erreurs fréquentes**
- *Erreurs listées sans conséquence ni lien avec les constats* (`JUR-P03` diagnostiquer les erreurs de gestion de projet par étapes ; `JUR-T08`).
- *Risques génériques ou sans mesure, ou cotation incohérente avec l'échelle fournie* (`JUR-P02` ; F05 § 5).
- *Recette laissée au prestataire ou critères d'acceptation non mesurables* (F05 § 6).
- *Choix d'une méthode de projet, planning, diagramme de Gantt, cahier des charges complet ou chiffrage du projet* — non demandés (`JUR-T07`).
- *Politique de gestion des accès du réseau détaillée* — non demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Pilotage de projet et erreurs de gestion de projet | comité, jalons, périmètre, changements | F05 § 1 et § 8 | notion de cours |
| Risques du projet | probabilité, impact, criticité, traitement ; maintenance, évolutivité, sécurité | F05 § 5 | notion de cours |
| Plan qualité et recette | plan de tests, critères d'acceptation, procès-verbal, données de test | F05 § 6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | coordonnées des plaisanciers protégées, en principe | `rgpd` | en vigueur depuis le 25/05/2018 [V] |

---

### 1.5 – La relation avec KORALDIS Numérique (1,5 point)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.a` « Concevoir, négocier et sécuriser des relations contractuelles avec des prestataires de services numériques (ESN), en tenant compte des enjeux opérationnels et juridiques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (compte rendu du comité de pilotage, extraits du contrat, constats du chef de projet), 1.1 (portail des concessionnaires, KORALDIS Numérique) et 1.7 (contrat au forfait avec une ESN).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois points du contrat à compléter par avenant, chacun justifié par un enjeu opérationnel et un enjeu juridique tirés de l'annexe (0,5 par point justifié) | 1,5 |

**Réponse attendue**

Le contrat est un **forfait** : KORALDIS Numérique s'engage sur un livrable défini par le cahier des charges de juin 2027, un prix et un délai ; c'est le cahier des charges qui fixe ce qui est dû, et le contrat qui organise les modifications, la recette, les pénalités, la maintenance et la fin de la relation (annexe 1.7 ; F04 § 1 et § 4). Plusieurs de ces points sont absents ou trop vagues pour être appliqués. Trois points à compléter par un avenant (0,5 pt chacun) :

| Point de l'avenant | Contenu | Enjeu opérationnel | Enjeu juridique |
|---|---|---|---|
| **1. Périmètre, calendrier et procédure de changement** | intégrer la location et les abonnements avec leurs exigences, un nouveau calendrier et un prix arrêté ; pour l'avenir, toute demande de modification passe par une analyse d'impact, une décision du comité de pilotage et un avenant | arrêter la dérive (trois mois de retard) et redonner au projet un contenu stable et testable | les ajouts demandés par courriel sont hors du forfait, qui ne couvre que le cahier des charges de juin 2027 : sans avenant, le délai et la « facture complémentaire » annoncée sont discutables, et la clause « toute modification fait l'objet d'un avenant » n'a pas été respectée |
| **2. Recette, pénalités et maintenance** | recette prononcée par CHANTIERS VORTANEL sur des critères d'acceptation, à la place de l'acceptation tacite après huit jours ; pénalités de retard définies (montant par semaine, plafond) et applicables sans nouvel accord ; maintenance au-delà des trois mois avec des délais de correction selon la gravité des anomalies | le portail porte les commandes et les garanties de tout le réseau : un défaut ou un retard bloque les ventes | une pénalité qui « pourra être appliquée après accord des parties » n'est pas exigible ; l'acceptation tacite limiterait les recours sur les défauts qu'une recette aurait révélés |
| **3. Réversibilité, documentation et accès au code** | remise de la documentation (dont celle des échanges avec le PGI), accès au code source ou dépôt chez un tiers, transfert de compétences et assistance de KORALDIS Numérique en cas de changement de prestataire ou de reprise par la DSI | seuls deux développeurs de l'ESN connaissent les échanges avec le PGI, dont la version cessera d'être maintenue à la fin de 2029 : l'entreprise doit pouvoir faire évoluer le portail sans dépendre d'eux | le contrat ne prévoit ni remise de la documentation, ni conditions de fin de contrat, et le code reste sur les serveurs du prestataire : sans clause, l'entreprise ne dispose d'aucun engagement écrit de restitution |

Priorité : le point 1, qui conditionne le calendrier et le contenu de la recette ; l'avenant se négocie maintenant, avant la mise en service, tant que l'entreprise peut encore refuser la livraison.

**Réponses tolérées**
- Clause relative aux données des plaisanciers que l'ESN traitera pour le compte de CHANTIERS VORTANEL (instructions, sécurité, sort des données), citée en principe au regard du RGPD, à la place de l'un des trois points.
- Clause d'audit ou de comité de suivi de la prestation, si elle est reliée aux constats.
- Points 2 et 3 séparés autrement (recette d'un côté, pénalités et maintenance de l'autre), si chaque point est justifié.

**Erreurs fréquentes**
- *Analyse juridique détaillée* (qualification du contrat, régime de responsabilité, droit de la propriété intellectuelle sur le code) — non demandée (limite du programme 1.4 ; `JUR-T07`).
- *Proposition de changer d'ESN ou d'organiser une consultation* — non demandée.
- *Points sans lien avec les clauses citées* ou *sans enjeu opérationnel* (`JUR-T08`).
- *Régie et forfait confondus* (ET-31) ; *données présentées comme propriété du prestataire* (F04 § 7).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrat au forfait | engagement sur un livrable, un prix et un délai ; périmètre, avenants | F04 § 1 ; ET-31 | notion de cours |
| Clauses critiques | niveaux de service, pénalités, recette, réversibilité, documentation | F04 § 3 et § 4 | notion de cours |
| Risques de la relation | dépendance, dérive de qualité et de coûts | F04 § 6 | notion de cours |

---

### 1.6 – L'appropriation de la base de connaissances techniques (1,5 point)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du SI : `1.6.e` « Leviers d'appropriation et de transformation des pratiques professionnelles ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le pilotage nécessite une approche systémique : outils, processus, culture. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.6 (note du responsable du service après-vente, témoignages), 1.1 (réseau, gammes, base de connaissances) et 1.7 (gestion des connaissances et appropriation).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des connaissances définie comme un dispositif d'outils, de pratiques et de culture, avec connaissances tacites et explicites ; application : base existante mais non adoptée, savoir des ateliers non capté | 0,5 |
| b-1 | Trois leviers d'appropriation, chacun justifié par l'annexe 1.6 et précis (0,5 pour deux leviers, 1 pour trois) | 1 |

**Réponse attendue**

La **gestion des connaissances** organise la création, le partage et la réutilisation des connaissances **explicites** (formalisées : les 900 fiches) et **tacites** (savoir-faire des personnes : la solution trouvée par l'atelier d'Europe du Sud) ; c'est un dispositif qui combine des outils, des pratiques et une culture du partage, et non un outil documentaire (annexe 1.7 ; F06 § 1 ; ET-21). Le cas le montre : la base existe, mais seuls 20 % des ateliers la consultent chaque mois, environ 60 % des 9 000 appels à la hotline portent sur une panne déjà décrite, et le savoir des ateliers ne remonte pas (150 interventions sur la même panne du chargeur, solution connue du siège huit mois après sa découverte). Le problème n'est pas l'absence de contenu mais son appropriation (0,5 pt).

**Trois leviers d'appropriation** (1 pt ; F06 § 2.3) :

| Levier | Ce qu'il change | Constat de l'annexe 1.6 |
|---|---|---|
| **1. Rendre la base utile dans le travail des mécaniciens** : fiches courtes par symptôme ou par code d'alarme, avec photos et vidéos, lisibles sur téléphone à bord, traduites dans les principales langues du réseau, recherche dans tout le texte ; la hotline répond en renvoyant vers la fiche, et écrit la fiche quand une question revient | la base devient le chemin le plus rapide vers la réparation, intégré au geste du mécanicien | documents de 10 à 20 pages, en français seulement, recherche sur le titre ; le mécanicien « répare à bord, au ponton, avec [son] téléphone » ; la même question « dix fois par jour » |
| **2. Faire contribuer les ateliers et reconnaître leur apport** : chaque mécanicien peut commenter une fiche ou en proposer une, validée par un technicien du siège ; l'auteur et son atelier sont cités ; les ateliers qui trouvent une solution, comme celui d'Europe du Sud, deviennent référents de leur domaine (moteurs électriques) | le réseau passe de lecteur à coauteur ; le savoir tacite des ateliers devient explicite et circule vite | aucune contribution possible ; « personne ne nous a demandé comment » ; les rédacteurs « ne savent pas ce que les mécaniciens cherchent » |
| **3. Animer le réseau et montrer des résultats rapides** : un référent par filiale qui fait connaître la base aux ateliers de sa zone, une courte prise en main lors des visites et des réunions du réseau, une première fiche commune sur la panne du chargeur des vedettes électriques diffusée à tous, des nouvelles régulières des fiches créées à partir des ateliers ; temps reconnu aux techniciens du siège pour écrire avec les mécaniciens | l'exemple et les premiers gains créent l'habitude ; la base devient la référence commune du réseau | hors des 20 % d'ateliers qui la consultent chaque mois, les ateliers n'ouvrent presque jamais la base ; une panne répétée 150 fois ; techniciens de la hotline sans temps pour écrire |

Priorité : le levier 1, sans lequel les deux autres n'ont pas de support adopté ; la fiche du chargeur sert de premier résultat visible.

**Réponses tolérées**
- Référence au modèle SECI (Nonaka et Takeuchi) : externalisation du savoir des ateliers, combinaison dans la base, internalisation par l'usage, si elle sert les leviers.
- Communauté de pratique des chefs d'atelier par gamme (voiliers, vedettes thermiques, vedettes électriques), comme levier.
- Référence aux étapes d'une démarche de conduite du changement (ADKAR, en principe), si elle est appliquée aux ateliers.
- Assistant de recherche par IA générative sur la base, en principe, avec validation des contenus, présenté comme un moyen du levier 1 et non comme un levier à lui seul.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à un outil documentaire* ou à une nouvelle GED (ET-21 ; limite du programme 1.6).
- *Leviers génériques (« communiquer », « former ») sans lien avec les constats* (`JUR-T01` ; `JUR-T08`).
- *Gouvernance complète du dispositif (rôles, indicateurs) ou intégration technique des outils* — non demandées (`JUR-T07`).
- *Gestion des compétences des mécaniciens* — hors du dossier (limite du programme 1.6).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Connaissances tacites et explicites | distinction appliquée au réseau | F06 § 1 | notion de cours |
| Appropriation | utilité, intégration au travail, contribution, reconnaissance, animation | F06 § 2.3 ; ET-21 | notion de cours |
