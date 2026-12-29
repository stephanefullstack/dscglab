# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 142 — Dossier 3 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 pilotage stratégique et gestion prévisionnelle (§ 0, compétences ; § 2, boucle du pilotage ; § 5 et § 6, écarts sur quantités et sur coûts ; § 7, écarts conçus pour une situation atypique), F08 gestion des risques et contrôle interne (§ 0, compétences ; § 1, typologie des risques ; § 2, cartographie, criticité et traitement), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (écart total sur le coût du temps payé des conseillers recalculé par activité au coût budgété par contact : volume global et composition ; schéma conçu pour le cas en cinq sous-écarts, somme et sens vérifiés ; écart sur durée par activité ; lectures par origine ; coûts par minute, heures payées, cotations et criticités des dix risques : calculs divers recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Schéma d'écart conçu pour le centre : modèle de coût, formules des cinq sous-écarts dans l'ordre de l'annexe, calculs, contrôle de la somme, conclusion | `3.1.c` Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte | 2 |
| 3.2 Interprétation des sous-écarts, part des membres et part du centre, refacturation des écarts, réorientation du budget de 2028 et du troisième axe | `3.1.d` Interpréter les résultats obtenus ; `3.1.a` S'approprier la boucle du pilotage stratégique | 1,5 |
| 3.3 Typologie des risques d'exploitation, cotations manquantes, criticité, hiérarchie, traitement des risques majeurs relié aux écarts | `2.5.a` Identifier les risques rencontrés par l'organisation ; `2.5.b` Analyser les risques rencontrés par l'organisation ; `2.5.c` Mettre en œuvre les outils de gestion des risques ; `2.5.d` Élaborer des préconisations permettant de gérer les risques | 1,5 |
| 3.4 Note à M. Bertrand LOPIGNAC (20 lignes au maximum) : maîtrise du coût des contacts et priorités de 2028 | `3.1.f` Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle ; `2.5.e` Produire une synthèse rédigée et structurée sur la gestion des risques | 1 |
| **Dossier 3 – Piloter le coût des contacts et les risques : schéma d'écart conçu pour le centre et risques d'exploitation** | | **6** |

---

## DOSSIER 3 – PILOTER LE COÛT DES CONTACTS ET LES RISQUES : SCHÉMA D'ÉCART CONÇU POUR LE CENTRE ET RISQUES D'EXPLOITATION (6 points)

### 3.1 Concevoir et calculer l'écart sur le coût du temps payé des conseillers (2 pts)

**Compétences visées :**
- `3.1.c` — Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte (schéma d'écart propre à un centre de relation client : volume, composition, durée de traitement, taux d'occupation, coût horaire)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | **Modèle du coût** écrit : coût = Σ (contacts × durée) / 60 / taux d'occupation × coût horaire ; **formules des cinq sous-écarts** dans l'ordre de l'annexe 3.4 (facteurs précédents au réel, suivants au budget) | 0,5 |
| 3.1-02 | **Budget 5 832 000 €**, **réel 7 000 000 €**, **écart total + 1 168 000 € (défavorable)** ; coût moyen budgété par contact **4,05 €** ; **volume global + 162 000 €** ; **composition + 265 680 €** (coût préétabli des contacts réels 6 259 680 €) | 0,5 |
| 3.1-03 | **Durée + 220 320 €** (dépannage + 155 520 €, rendez-vous + 116 640 €, relance − 51 840 €) ; **taux d'occupation + 270 000 €** ; **coût horaire + 250 000 €** (coûts par minute 0,648 €, 0,675 € et 0,700 €, ou heures payées) | 0,5 |
| 3.1-04 | **Contrôle** : 162 000 + 265 680 + 220 320 + 270 000 + 250 000 = 1 168 000 € ; tableau de synthèse avec le sens de chaque écart ; **conclusion** : écart de 20,03 % du budget, cinq sous-écarts défavorables, la composition étant le plus lourd ; la part des membres et celle du centre sont acceptées ici ou en 3.2 | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : un **schéma d'analyse d'écart conçu pour le cas**. Les décompositions habituelles (coût et quantité, ou budget flexible) ne disent pas pourquoi le temps payé des conseillers a dérivé : le coût d'un centre de relation client dépend de cinq facteurs enchaînés, le nombre de contacts, leur répartition entre activités de durées différentes, la durée de traitement de chaque contact, la part du temps payé réellement consacrée aux contacts (taux d'occupation) et le coût d'une heure payée. On écrit d'abord la formule du coût, puis on fait varier un facteur à la fois, dans l'ordre fixé, pour obtenir des sous-écarts dont la somme est égale à l'écart total.
- Alternatives acceptées : un calcul par les heures (heures de traitement, heures payées) plutôt que par les coûts par minute ; un écart sur volume global et un écart sur composition calculés activité par activité (colonnes du tableau ci-dessous) ; un regroupement des écarts sur volume global et sur composition en un écart sur quantités, si la composition est ensuite isolée.

**Modèle du coût et formules** (notations : N contacts, d durée en minutes, τ taux d'occupation, h coût horaire ; b budget, r réel)

- Coût = Σ (N × d) / 60 / τ × h = minutes de traitement × h / (60 × τ).
- Coût par minute de traitement : budget **21,87 / (60 × 0,5625) = 0,648 €** ; réel **22,68 / (60 × 0,54) = 0,700 €** ; intermédiaire (coût horaire budgété, occupation réelle) **21,87 / (60 × 0,54) = 0,675 €**.
- (1) **Volume global** = (ΣNr − ΣNb) × coût moyen budgété par contact.
- (2) **Composition** = Σ (Nr × db) × 0,648 − ΣNr × coût moyen budgété par contact.
- (3) **Durée** = Σ Nr × (dr − db) × 0,648.
- (4) **Taux d'occupation** = Σ (Nr × dr) / 60 × hb × (1 / τr − 1 / τb) = minutes réelles × (0,675 − 0,648).
- (5) **Coût horaire** = heures payées réelles × (hr − hb) = minutes réelles × (0,700 − 0,675).

**Calculs**

| Activité | Contacts budget | Contacts réels | Durée budget | Durée réelle | Coût budgété par contact (€) | Budget (€) | Coût préétabli des contacts réels (€) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Commandes de livraison | 455 000 | 440 000 | 5 | 5 | 3,240 | 1 474 200 | 1 425 600 |
| Dépannage | 180 000 | 240 000 | 11 | 12 | 7,128 | 1 283 040 | 1 710 720 |
| Rendez-vous d'entretien | 340 000 | 360 000 | 6,5 | 7 | 4,212 | 1 432 080 | 1 516 320 |
| Relance amiable des impayés | 150 000 | 160 000 | 8,5 | 8 | 5,508 | 826 200 | 881 280 |
| Information | 315 000 | 280 000 | 4 | 4 | 2,592 | 816 480 | 725 760 |
| **Total** | **1 440 000** | **1 480 000** | | | | **5 832 000** | **6 259 680** |

- Minutes budgétées : 2 275 000 + 1 980 000 + 2 210 000 + 1 275 000 + 1 260 000 = **9 000 000** ; budget = 9 000 000 × 0,648 = **5 832 000 €** (150 000 heures de traitement, 266 666,67 heures payées × 21,87 €).
- Minutes réelles : 2 200 000 + 2 880 000 + 2 520 000 + 1 280 000 + 1 120 000 = **10 000 000** ; réel = 10 000 000 × 0,700 = **7 000 000 €** (166 666,67 heures de traitement, 308 641,98 heures payées × 22,68 €).
- **Écart total** = 7 000 000 − 5 832 000 = **+ 1 168 000 € (défavorable)**, soit 20,03 % du budget ; coût par contact 4,730 € contre 4,050 €.
- (1) **Volume global** = (1 480 000 − 1 440 000) × 4,05 = **+ 162 000 € (défavorable)**, avec 4,05 = 5 832 000 / 1 440 000.
- (2) **Composition** = 6 259 680 − 1 480 000 × 4,05 = 6 259 680 − 5 994 000 = **+ 265 680 € (défavorable)** ; par activité (Nr − ΣNr × part budgétée) × coût budgété par contact : livraison − 89 550 € ; dépannage + 392 040 € ; rendez-vous + 44 460 € ; relance + 32 130 € ; information − 113 400 €. Les contacts réels glissent vers le dépannage, le plus long.
- (3) **Durée** = (240 000 × 1 + 360 000 × 0,5 − 160 000 × 0,5) × 0,648 = 340 000 × 0,648 = **+ 220 320 € (défavorable)** : dépannage + 155 520 €, rendez-vous + 116 640 €, relance − 51 840 € (favorable), livraison et information 0.
- (4) **Taux d'occupation** = 10 000 000 × (0,675 − 0,648) = **+ 270 000 € (défavorable)** ; par les heures : (308 641,98 − 166 666,67 / 0,5625) × 21,87 = (308 641,98 − 296 296,30) × 21,87 = 12 345,68 × 21,87 = 270 000 €.
- (5) **Coût horaire** = 308 641,98 × (22,68 − 21,87) = 308 641,98 × 0,81 = **+ 250 000 € (défavorable)**.

**Synthèse**

| Sous-écart | Montant (€) | Sens | Origine selon l'annexe 3.4 |
|---|---:|---|---|
| Volume global des contacts | + 162 000 | défavorable | prévisions des membres |
| Composition des contacts | + 265 680 | défavorable | prévisions des membres |
| Durée moyenne de traitement | + 220 320 | défavorable | centre |
| Taux d'occupation | + 270 000 | défavorable | centre |
| Coût horaire chargé | + 250 000 | défavorable | centre |
| **Écart total** | **+ 1 168 000** | **défavorable** | membres 427 680 (36,62 %) ; centre 740 320 (63,38 %) |

**Conclusion** : la vague de froid et la hausse des dépannages n'expliquent qu'un bon tiers du dépassement (427 680 €). Près des deux tiers (740 320 €) viennent du fonctionnement du centre : des contacts plus longs, une part plus faible du temps payé consacrée aux contacts et une heure payée plus chère. Le schéma montre aussi que le coût par contact n'est pas une donnée fixe : il dépend de leviers que le centre peut piloter.

**Réponses tolérées**
- Ordre de chaînage différent (coût horaire avant occupation, par exemple) si le candidat l'annonce et l'applique de façon cohérente : la somme reste égale à 1 168 000 € ; seuls l'occupation et le coût horaire changent (occupation 280 000 €, coût horaire 240 000 € avec le coût horaire en quatrième position).
- Calcul par les heures avec des heures arrondies à l'heure : écarts de quelques euros acceptés si le contrôle de la somme est fait et l'écart d'arrondi signalé.
- Écart sur volume global calculé au coût budgété par minute sur les minutes à composition budgétée (9 000 000 × 40 000 / 1 440 000 = 250 000 minutes × 0,648 = 162 000 €) : même résultat.

**Erreurs fréquentes**
- `JUR-P01` — Appliquer une décomposition « coût et quantité » à deux facteurs sans concevoir de schéma : l'occupation et la composition disparaissent dans un écart global sur « rendement ».
- `JUR-P03` — Mélanger valeurs réelles et budgétées dans un même sous-écart sans ordre : la somme ne retombe pas sur 1 168 000 €.
- `JUR-T08` — Calculer sans écrire la formule du coût ni l'ordre suivi, ou omettre le contrôle de la somme.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme l. 874 : contrôle budgétaire, calculs et analyse d'écarts | cadre de la question | [V] | F10 § 0 |
| Guide p. 125 : concevoir un schéma d'analyse d'écart adapté à une situation spécifique | démarche | [V] | F10 § 7 |
| Volume global et composition | formules usuelles | [S] | F10 § 5 |
| Chaînage des sous-écarts (un facteur à la fois, ordre annoncé) | méthode | [S] | F10 § 6, § 7 |

---

### 3.2 Interpréter les écarts dans la boucle du pilotage (1,5 pt)

**Compétences visées :**
- `3.1.d` — Interpréter les résultats obtenus (sous-écarts reliés aux faits de 2027, aux clients des membres et au marché du travail)
- `3.1.a` — S'approprier la boucle du pilotage stratégique (refacturation, construction du budget de 2028, troisième axe du plan)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | **Interprétation** de chaque sous-écart par ses causes : vague de froid et prévisions des membres (volume) ; pompes à chaleur et recul du fioul (composition) ; équipement des clients, nouveaux conseillers, nouveau déroulé des relances (durée) ; absences, recrutements, planning (occupation) ; heures supplémentaires, prime, augmentation d'octobre (coût horaire) | 0,5 |
| 3.2-02 | **Membres ou centre** : lecture de l'annexe (427 680 € contre 740 320 €) **nuancée** : l'écart sur durée du dépannage (155 520 €) vient tout entier du passage d'un dépannage sur six à un sur trois pour les pompes à chaleur (10 et 16 minutes inchangées), soit 583 200 € liés aux membres et à leurs clients contre 584 800 € au centre ; part du centre qui dépend du marché du travail | 0,5 |
| 3.2-03 | **Refacturation** critiquée (écart total réparti au nombre de clients : aucun responsable, DAUMERAC Énergies paie les dépannages des autres) et **réorientation** : budget de 2028 par activité, dépannage scindé, standards révisés, scénario de froid, suivi mensuel, refacturation au coût budgété par contact et objectifs fixés au centre ; rejet de « 2027 + 2 % » ; lien avec les axes 1 et 2 ; valorisé : budget non rapproché de l'effectif (266 667 heures payées financées) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **boucle du pilotage stratégique**. Le budget décline la stratégie en moyens chiffrés ; le contrôle budgétaire mesure les écarts ; leur interprétation conduit soit à corriger l'action sans toucher aux hypothèses, soit à remettre en cause les standards et les choix. Au sens d'Argyris et Schön (1978), réviser les standards et la stratégie à partir des écarts relève de l'apprentissage en double boucle. Interpréter, c'est relier chaque écart à une cause et à un responsable, puis en tirer une décision.
- Alternatives acceptées : une lecture par responsabilité (membres, centre, environnement) ou par caractère pilotable ou subi des écarts ; un tableau qui croise sous-écarts, causes, responsables et actions.

**Réponse attendue**

*Interprétation des sous-écarts.*

- **Volume global (+ 162 000 €)** : 40 000 contacts de plus que les prévisions, à cause de la vague de froid que personne n'avait prévue. Le budget reposait sur l'addition, sans correction, des prévisions des membres ; un écart de volume dans un centre qui facture au coût réel est subi par le centre, mais il est créé par la demande des clients des membres.
- **Composition (+ 265 680 €)** : c'est l'écart le plus lourd. Les dépannages (+ 60 000) remplacent des commandes de fioul (− 15 000) et des demandes d'information (− 35 000) : chaque dépannage coûte 7,128 € au standard, une commande 3,24 €. Cet écart traduit la transition des clients vers les pompes à chaleur, que les prévisions des membres n'ont pas suivie ; il est structurel et non lié au seul hiver 2027.
- **Durée (+ 220 320 €)** : trois causes différentes. Le dépannage dure 12 minutes au lieu de 11, mais les durées de 10 minutes (chaudière) et de 16 minutes (pompe à chaleur) n'ont pas changé : avec un dépannage sur six pour une pompe à chaleur, la durée moyenne était 5/6 × 10 + 1/6 × 16 = 11 minutes ; avec un sur trois, 2/3 × 10 + 1/3 × 16 = 12 minutes. Ces 155 520 € sont donc un effet de composition à l'intérieur du dépannage, lié à l'équipement des clients des membres. Les 16 minutes d'une pompe à chaleur s'expliquent en revanche par le centre : 30 conseillers formés seulement, appels transférés. La durée des rendez-vous (+ 116 640 €) tient aux nouveaux conseillers, conséquence de la rotation ; la relance (− 51 840 €, favorable) montre qu'un travail sur le déroulé des appels réduit la durée.
- **Taux d'occupation (+ 270 000 €)** : 12 346 heures payées de plus que ne l'exigeait le temps de traitement au taux budgété. Ordres de grandeur : absences non prévues + 4 600 heures (environ 100 600 €), 14 recrutements de plus que prévu × 140 heures de formation initiale = 1 960 heures (environ 42 900 €), le reste, environ 5 800 heures (environ 126 500 €), tenant au planning : renforts maintenus après la vague de froid, conseillers expérimentés retirés des contacts pour accompagner les nouveaux. C'est le prix de la rotation des conseillers et d'un planning mensuel trop rigide.
- **Coût horaire (+ 250 000 € ; + 3,70 %)** : heures supplémentaires, payées plus cher que les heures normales, et prime de la vague de froid, augmentation d'octobre non budgétée. Une partie est subie (tension sur le recrutement, rémunérations), une partie découle des recrutements tardifs, qui ont obligé à payer en heures supplémentaires ce qui aurait dû l'être en heures normales.

*La construction du budget elle-même.* Le budget ne finançait que 9 000 000 / 60 / 0,5625 = 266 667 heures payées, soit environ 167 conseillers à 1 600 heures, alors que le centre comptait près de 200 conseillers à temps plein : calculé à partir des contacts prévus, des durées et d'un objectif d'occupation, il n'a jamais été rapproché de l'effectif en poste. Une partie de l'écart tient donc à un budget irréaliste dès l'origine, et non à une dérive de l'année : c'est un défaut de la boucle du pilotage (prévision non confrontée aux moyens).

*Ce qui relève des membres et ce qui relève du centre.* Selon la convention de l'annexe, les membres sont à l'origine de 427 680 € (36,62 %) et le centre de 740 320 € (63,38 %). Cette lecture est trop sévère pour le centre : en rattachant aux membres l'effet des pompes à chaleur sur la durée du dépannage, la part liée aux membres et à leurs clients passe à 583 200 € (49,93 %) et celle du centre à 584 800 € (50,07 %). Le centre doit néanmoins répondre de son occupation, de la durée des rendez-vous et des 16 minutes d'un dépannage de pompe à chaleur, qui dépendent de la formation et du planning ; le coût horaire dépend en partie du marché du travail local, qu'il ne maîtrise pas.

*La refacturation des écarts.* Répartir l'écart total au nombre de clients ne responsabilise personne : un membre aux prévisions prudentes et aux clients peu équipés de pompes à chaleur, comme DAUMERAC Énergies, paie un tiers d'un écart de composition causé surtout par les clients de RAVIGEAC & Fils et des Établissements FOURNEROL ; le centre, sans objectif sur la durée, l'occupation ou le coût horaire, n'a pas à rendre compte de 584 800 € à 740 320 €. Ce mode de refacturation alimente le doute de DAUMERAC Énergies face à un prestataire au prix par contact connu d'avance.

*Réorientation du budget de 2028 et du troisième axe.*
- Ne pas reconduire « 2027 + 2 % » : appliqué au budget de 2027, il donne 5 948 640 €, plus d'un million de moins que le coût réel de 2027, avec des prévisions et des standards que 2027 a démentis ; appliqué au réel, 7 140 000 €, il consolide les pertes d'occupation et les heures supplémentaires. Le budget doit être reconstruit par activité.
- **Moyens** : budget par activité rapproché de l'effectif en poste et du plan de recrutement (heures payées budgétées = heures disponibles des conseillers).
- **Volumes** : prévisions des membres par activité, discutées avec le centre et accompagnées d'un scénario d'hiver froid ; **dépannage scindé** en chaudière (10 minutes) et pompe à chaleur (16 minutes, puis moins à mesure que des conseillers sont formés).
- **Standards** : durées par activité, taux d'occupation cible (atteinte de l'objectif de 56,25 %), coût horaire intégrant les augmentations de 2028 et un volume d'heures supplémentaires pour l'hiver.
- **Refacturation** : chaque membre paie ses contacts réels au coût budgété par contact de chaque activité (il supporte ses écarts de volume et de composition) ; les écarts propres au centre (durée, occupation, coût horaire) sont analysés, expliqués aux membres et rattachés à des objectifs fixés à la responsable des opérations, avant d'être répartis.
- **Suivi** : écarts calculés chaque mois, et non en janvier de l'année suivante, avec des prévisions révisées en cours d'année (boucle courte).
- **Liens avec les autres axes** : l'axe 2 (fidéliser les conseillers, en former davantage aux pompes à chaleur) agit directement sur l'occupation, la durée et le coût horaire ; l'axe 1 (ce que le groupement fait pour ses membres et le partage de ses coûts) trouve dans la refacturation au coût par contact de chaque activité une réponse aux griefs de DAUMERAC Énergies.

**Conclusion** : l'écart de 2027 ne se corrige pas seulement par l'action (absorber mieux le prochain hiver) ; il oblige à réviser les standards (dépannage, occupation), la construction du budget et la règle de refacturation : c'est une remise en cause en double boucle.

**Réponses tolérées**
- Partage membres/centre différent (par exemple, coût horaire présenté comme subi), s'il est argumenté par les faits de l'annexe 3.2.
- Refacturation des écarts du centre plafonnée ou partagée selon d'autres règles, si le principe de responsabilité est respecté et la taille du groupement prise en compte (il n'a pas de bénéfice pour absorber un écart).
- Budget flexible par activité présenté comme outil de suivi mensuel, sans nommer la double boucle, si la révision des standards est proposée.

**Erreurs fréquentes**
- `JUR-T03` — Décrire les écarts (« l'écart sur durée est défavorable de 220 320 € ») sans en donner la cause ni le responsable.
- `JUR-G02` — Ne pas relier les écarts à la révision du budget et des choix : interpréter sans rien proposer pour 2028.
- `JUR-T05` — Traiter les écarts sans lien avec la situation des membres (offre du prestataire, transition vers les pompes à chaleur) ni avec la fidélisation des conseillers.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme l. 868 : boucle du pilotage stratégique | cadre | [V] | F10 § 2 |
| Guide p. 125 : interpréter et non décrire ; le contrôle budgétaire confirme ou réoriente les choix | démarche | [V] | F10 § 0, § 2 |
| Argyris et Schön (1978) | apprentissage en simple et en double boucle | [S] | F13 |

---

### 3.3 Identifier, coter et traiter les risques d'exploitation (1,5 pt)

**Compétences visées :**
- `2.5.a` — Identifier les risques rencontrés par l'organisation (typologie des dix événements)
- `2.5.b` — Analyser les risques rencontrés par l'organisation (cotations manquantes, criticité, hiérarchie, matrice)
- `2.5.c` — Mettre en œuvre les outils de gestion des risques (plan de traitement : éviter, réduire, transférer, accepter)
- `2.5.d` — Élaborer des préconisations permettant de gérer les risques (traitement des risques majeurs relié aux écarts)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | **Typologie** justifiée (stratégiques R3, R8 ; opérationnels R1, R2, R5, R6, R7 ; humain et social R4 ; financiers R9, R10) et **cotations complétées** : R1 probabilité 3 (f = 0,3) ; R5 gravité 2 (112 200 €) ; R9 gravité 3 (427 680 €) ; R10 gravité 4 (740 320 €) | 0,5 |
| 3.3-02 | **Criticités** et **hiérarchie** : R4 16 ; R3, R6, R10 12 (majeurs) ; R1, R8, R9 9 ; R5 8 ; R2 6 (importants) ; R7 4 (faible) ; matrice probabilité × gravité | 0,5 |
| 3.3-03 | **Traitement des quatre risques majeurs** (réduire, transférer, accepter, éviter) relié aux écarts de 3.1, avec un indicateur de suivi pour chacun ; traitement des autres risques valorisé, non exigé | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **cartographie des risques**. Un risque est un événement incertain (cause → conséquence) qui menace les objectifs ; on le classe par type, on cote sa probabilité et sa gravité sur des échelles communes, on calcule sa criticité (probabilité × gravité), on hiérarchise selon des seuils, puis on choisit un traitement : éviter (renoncer à l'activité qui crée le risque), réduire (prévention, contrôles), transférer (à un tiers qui le supporte mieux) ou accepter (risque faible, surveillé). Le référentiel COSO ERM (2017) relie la gestion des risques à la stratégie et à la performance : ici, au coût par contact et au maintien des membres.
- Alternatives acceptées : une matrice présentée en tableau à double entrée ; une typologie qui range R1 parmi les risques environnementaux (climatiques) ou R8 parmi les risques opérationnels (savoir-faire), si elle est justifiée.

**Cotations complétées**

- **R1** : trois vagues de froid en dix ans, f = 3 / 10 = 0,3 ; 0,2 ≤ 0,3 < 1 : **probabilité 3**.
- **R5** : 1 320 × 85 € = **112 200 €** par an, entre 50 000 € et 200 000 € : **gravité 2**.
- **R9** : 162 000 + 265 680 = **427 680 €**, entre 200 000 € et 500 000 € : **gravité 3**.
- **R10** : 220 320 + 270 000 + 250 000 = **740 320 €**, au moins 500 000 € : **gravité 4**.

**Cartographie**

| Rang | Risque | Type | Probabilité | Gravité | Criticité | Niveau |
|---:|---|---|---:|---:|---:|---|
| 1 | R4 Pénurie de conseillers | humain et social | 4 | 4 | **16** | majeur |
| 2 ex aequo | R3 Départ d'un membre | stratégique | 3 | 4 | **12** | majeur |
| 2 ex aequo | R6 Mauvaise orientation d'un dépannage urgent | opérationnel (sécurité des clients) | 3 | 4 | **12** | majeur |
| 2 ex aequo | R10 Dérive du coût de traitement propre au centre | financier | 3 | 4 | **12** | majeur |
| 5 ex aequo | R1 Pic d'appels lors d'une vague de froid | opérationnel, d'origine climatique | 3 | 3 | **9** | important |
| 5 ex aequo | R8 Perte de la connaissance des clients et des installations | stratégique (compétence distinctive) | 3 | 3 | **9** | important |
| 5 ex aequo | R9 Prévisions de contacts des membres erronées | financier (prévision) | 3 | 3 | **9** | important |
| 8 | R5 Erreur dans une commande de livraison | opérationnel | 4 | 2 | **8** | important |
| 9 | R2 Panne de la plateforme téléphonique | opérationnel | 2 | 3 | **6** | important |
| 10 | R7 Relance d'une facture déjà payée | opérationnel (image) | 4 | 1 | **4** | faible |

Matrice (probabilité en ligne, gravité en colonne) :

| Probabilité \ Gravité | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 4 | R7 | R5 | | R4 |
| 3 | | | R1, R8, R9 | R3, R6, R10 |
| 2 | | | R2 | |
| 1 | | | | |

**Réponse attendue : traitement des risques majeurs**

- **R4 Pénurie de conseillers (16) — réduire.** C'est la cause commune de trois sous-écarts : occupation (+ 270 000 €, formation des recrues et absences), coût horaire (+ 250 000 €, heures supplémentaires faute de recrues) et durée des rendez-vous (+ 116 640 €, nouveaux conseillers). Traitement : fidéliser (axe 2), recruter en septembre et en octobre pour que les recrues soient formées avant l'hiver, constituer un vivier de conseillers à temps partiel pour les pics. Transfert partiel acceptable : confier à un prestataire, pendant les seules vagues de froid, le débordement des commandes de livraison, les plus simples, en gardant les dépannages. Indicateurs : taux d'occupation mensuel, postes vacants au 1er novembre.
- **R3 Départ d'un membre (12) — réduire.** Le grief de DAUMERAC Énergies porte précisément sur l'écart de composition (265 680 €) réparti au nombre de clients. Traitement : refacturer à chaque membre ses contacts au coût budgété par contact de l'activité, rendre compte chaque mois des écarts propres au centre, montrer ce que le groupement apporte qu'un prestataire n'apporte pas (régulation des dépannages, connaissance des installations). Ce risque ne peut être évité, la décision appartenant au membre ; l'échéance du 30 juin 2028 laisse quatre mois pour agir. Indicateur : coût par contact de chaque membre comparé au prix du prestataire.
- **R6 Mauvaise orientation d'un dépannage urgent (12) — réduire.** La part des pompes à chaleur dans les dépannages a doublé (écart sur durée du dépannage, + 155 520 €) alors que 30 conseillers seulement sont formés et que la régulation repose sur 48 conseillers habilités. Traitement : questions obligatoires pour détecter l'urgence et la vulnérabilité du client, appels de pompes à chaleur orientés d'emblée vers un conseiller formé, validation par un régulateur pour les cas urgents, formation aux pompes à chaleur. Ni éviter (c'est le cœur du service) ni transférer (le prestataire ne régule pas). Indicateurs : cas graves, rappels du client sous 24 heures.
- **R10 Dérive du coût de traitement propre au centre (12) — réduire.** Traitement : fixer à la responsable des opérations des objectifs de durée par activité, de taux d'occupation et de coût horaire ; calculer les cinq sous-écarts chaque mois ; ajuster le planning chaque semaine aux contacts prévus. La part des écarts qui vient des prévisions des membres est **transférée** à ceux qui la créent par la refacturation au coût budgété par contact (traitement de R9). Indicateurs : coût par minute de traitement (0,648 € au budget de 2027), taux d'occupation.

*Autres risques.* R1 (9) : réduire par un plan hiver (renforts planifiés, priorité aux dépannages urgents) ; R8 (9) : réduire par des fiches communes sur les installations et le tutorat ; R9 (9) : transférer aux membres et réduire par des prévisions révisées chaque trimestre ; R5 (8) : réduire par un contrôle de cohérence de la commande avant transmission ; R2 (6) : transférer au fournisseur de la plateforme (engagement de disponibilité) et prévoir un renvoi des dépannages vers les permanences des membres ; R7 (4) : accepter et surveiller (rapprochement des paiements avant relance).

**Conclusion** : les risques majeurs du centre sont liés entre eux et à l'écart de 2027 : la pénurie de conseillers fait dériver le coût du centre, qui nourrit le risque de départ d'un membre, tandis que la hausse des dépannages de pompes à chaleur accroît le risque le plus grave pour les clients. Les traitements prioritaires portent sur les conseillers et la règle de refacturation.

**Réponses tolérées**
- Traitement de R3 par l'acceptation (le départ dépend d'une décision libre du membre), si des mesures de réduction des autres risques sont reliées à ce départ possible.
- Cotation de R1 en probabilité 4 si le candidat argumente que les pics d'appels, même sans vague de froid sévère, reviennent chaque hiver ; la criticité (12) et le traitement sont alors notés en cohérence.
- Typologie selon les catégories d'objectifs du COSO (opérations, reporting, conformité), si chaque risque est rattaché à un objectif du centre.

**Erreurs fréquentes**
- `JUR-T02` — Matrice remplie sans lien avec le cas : traitements génériques (« former le personnel ») sans relier les risques aux écarts de 3.1 ni aux faits de l'annexe 3.2.
- `JUR-T01` — Réciter les quatre traitements sans en choisir un par risque.
- `JUR-T10` — Additionner probabilité et gravité, ou classer en majeur un risque de criticité 9.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme l. 835 à 837 (texte `programme/annexe2-programme-dscg.txt`) : cartographie des risques, types de risques, notion de criticité | cadre | [V] | F08 § 0, § 1 |
| Guide p. 123 : cartographie et criticité ; lien avec les dysfonctionnements et les processus | démarche | [V] | F08 § 0 |
| Criticité = probabilité × gravité ; traitements éviter, réduire, transférer, accepter | formule et traitements usuels | [S] | F08 § 2 |
| COSO ERM (2017) | gestion des risques reliée à la stratégie et à la performance | [S] | F13 ; F08 § 3.3 |

---

### 3.4 Note à M. Bertrand LOPIGNAC (1 pt)

**Compétences visées :**
- `3.1.f` — Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle (budget de 2028, refacturation, suivi)
- `2.5.e` — Produire une synthèse rédigée et structurée sur la gestion des risques (risques majeurs et traitements)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | **Constat chiffré** : écart de 1 168 000 €, part des membres et part du centre (lecture nuancée), quatre risques majeurs reliés à l'écart | 0,5 |
| 3.4-02 | **Priorités de 2028** hiérarchisées et faisables pour un groupement de cette taille (budget par activité, refacturation, objectifs et suivi mensuel, conseillers, dépannages de pompes à chaleur), forme d'une note, **20 lignes au maximum** | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une **note de synthèse** structurée (objet, constat, analyse, priorités, suivi) qui croise contrôle budgétaire et gestion des risques. Elle part des résultats des questions 3.1 à 3.3 et prend position.
- Alternatives acceptées : un plan en deux parties (coût des contacts, risques) ou par priorités, si les chiffres clés et une position figurent.

**Réponse attendue pour la note** (modèle, 20 lignes au maximum)

> **À M. Bertrand LOPIGNAC — Objet : maîtrise du coût des contacts et priorités de 2028**
>
> **Constat.** Le temps payé des conseillers a coûté 7 000 000 € en 2027 pour un budget de 5 832 000 € (+ 1 168 000 €, + 20,03 %). Les prévisions des membres (vague de froid, dépannages) en expliquent 427 680 € ; le centre, 740 320 € (durées, occupation de 54 % contre 56,25 %, heure payée + 3,70 %). Avec l'effet des pompes à chaleur sur la durée des dépannages, les deux parts sont proches de 50 %.
>
> **Ce que cela révèle.** Un budget non rapproché de l'effectif, suivi une fois par an ; une régularisation au nombre de clients qui fait payer à chacun les écarts des autres. Risques majeurs : pénurie de conseillers (16), départ d'un membre, dépannage urgent mal orienté, dérive du coût du centre (12), liés à la rotation des conseillers.
>
> **Priorités de 2028.** 1. Budget par activité, dépannage de chaudière et de pompe à chaleur séparés, scénario d'hiver froid ; pas de reconduction à + 2 %. 2. Refacturation de chaque membre au coût budgété par contact de ses activités ; écarts du centre expliqués chaque mois. 3. Objectifs fixés à la responsable des opérations : durée par activité, taux d'occupation d'au moins 56,25 %, heures supplémentaires. 4. Recrutements avant l'hiver et formation aux pompes à chaleur, avec l'axe 2. 5. Contrôle des dépannages urgents par un régulateur.
>
> **Suivi mensuel.** Coût par minute de traitement, taux d'occupation, durée des dépannages de pompes à chaleur, cas graves de dépannage.

**Réponses tolérées**
- Note qui met en tête la refacturation pour retenir DAUMERAC Énergies, si les mesures sur les conseillers y figurent.
- Note qui propose un budget flexible par activité plutôt qu'un budget en deux scénarios, si la logique (coût budgété par contact appliqué aux contacts réels) est expliquée.

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans destinataire, sans objet ni structure.
- `JUR-T05` — Note qui traite les écarts sans les risques, ou les risques sans le budget de 2028.
- `JUR-T03` — Reprendre les tableaux de 3.1 et 3.3 sans hiérarchiser ni prendre position.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide p. 125 : synthèse croisant diagnostic et prévisions | forme et contenu | [V] | F10 § 0 |
| Guide p. 123 : synthèse sur la gestion des risques | forme et contenu | [V] | F08 § 0 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex142_gie_relation_client_ecart_cout_contacts_risques_exploitation/corrige.yaml` : 0 erreur, 0 avertissement ; écart total, volume global et composition recalculés par activité au coût budgété par contact ; schéma en cinq sous-écarts, écart sur durée par activité et lectures par origine : somme et sens vérifiés ; coûts par minute, heures payées, occupation détaillée, cotations et criticités des dix risques : calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2175/calculs.py`) ; barème partiel sur 6 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 48 respectées : présentation commune reprise mot pour mot ; 1 480 000 contacts réels de 2027 et durées réelles par activité identiques au dossier 1 (10 000 000 minutes) ; coût du temps payé des conseillers de 7 000 000 €, partie du coût total de 11,8 M€ (4 800 000 € d'autres coûts) ; 196 conseillers, 30 formés aux pompes à chaleur, 48 habilités à la régulation, 40 départs, 38 recrutements, absences de 29 944 et 25 344 heures, augmentation de 1 % au 1er octobre 2027, 61 % d'appels pris pendant la vague de froid : repris des dossiers 1 et 2 ; cohérence approchée avec le dossier 2 seulement pour le coût horaire (21,87 € budgétés contre environ 22,28 € déduits de la masse de décembre 2027 ramenée à mars) et pour les heures payées (308 642 contre 315 200 heures théoriques) ; troisième axe du plan ; mi-février 2028.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; outil non prescrit dans l'énoncé ; chaque question présente le concept, l'applique au cas et conclut ; synthèse bornée (3.4, 20 lignes au maximum) ; ni écart sur marge, ni budget flexible comme objet de calcul, ni risques d'un projet ; aucune règle réelle du droit du travail, du recouvrement ou de la protection des données ; aucun outil numérique à choisir ni aucune technique de sécurité informatique.
- [x] Entités fictives : conseillers anonymes ; prestataire et fournisseur de la plateforme téléphonique non nommés ; propos de l'annexe 3.2 fictifs et signalés comme tels ; aucun salaire réel ni aucune statistique réelle du secteur.
