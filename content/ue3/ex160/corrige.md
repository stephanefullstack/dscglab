# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 160 — Dossier 3 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F05 pilotage des projets (§ 0, compétences ; § 1, conventions ; § 2, triptyque qualité-coût-délai ; § 4, planification à partir d'un texte ; § 6, risques du projet ; § 7, tableau de bord et reporting), F08 gestion des risques (§ 0, compétences ; § 1, typologie ; § 2.1, démarche et traitement ; § 5, gabarit de réponse ; § 6, pièges), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (planning à durées normales ; plan d'accélération de coût total minimal avec échéance et coût par semaine de retard, et son pas à pas ; plans qui tiennent la semaine 23, avec et sans déménagement raccourci ; marges du plan retenu et du plan complété par les traitements ; options de calendrier, coûts attendus des risques et traitements en calculs divers recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Planning des tâches restantes tiré du compte rendu : antériorités, dates au plus tôt et au plus tard, marges totales et libres, chemin critique, durée ; fin du déménagement comparée à la date de libération du bâtiment ancien | `2.2.b` Élaborer la planification du projet | 1 |
| 3.2 Plan d'accélération de coût total minimal, pas à pas ; comparaison avec l'absence d'accélération et avec la tenue de la date ; ce que le calcul laisse de côté | `2.2.b` Élaborer la planification du projet ; `2.2.d` Analyser les résultats obtenus | 1,5 |
| 3.3 Nature des risques de la fin du projet, coût attendu dans le plan retenu, traitements retenus ou risques acceptés, effet sur le plan d'accélération, dispositif de suivi | `2.5.a` Identifier les risques ; `2.5.b` Analyser les risques ; `2.5.c` Mettre en œuvre les outils de gestion des risques ; `2.5.d` Élaborer des préconisations permettant de gérer les risques | 2 |
| 3.4 Note au comité de pilotage du projet (20 lignes au maximum) : calendrier, décision d'accélération, risques et leur traitement, lien avec le troisième axe du projet associatif | `2.2.e` Produire une synthèse rédigée et structurée concernant le pilotage du projet ; `2.5.e` Produire une synthèse rédigée et structurée sur la gestion des risques | 1,5 |
| **Dossier 3 – Réussir le regroupement des foyers : arbitrage coût-délai du chantier et traitement des risques de la fin du projet** | | **6** |

---

## DOSSIER 3 – RÉUSSIR LE REGROUPEMENT DES FOYERS : ARBITRAGE COÛT-DÉLAI DU CHANTIER ET TRAITEMENT DES RISQUES DE LA FIN DU PROJET (6 points)

### 3.1 Planifier les tâches restantes et situer la fin du déménagement (1 pt)

**Compétence visée :**
- `2.2.b` — Élaborer la planification du projet (réseau ou diagramme de Gantt construit à partir d'un texte, dates au plus tôt et au plus tard, marges, chemin critique, jalons)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Outil choisi et justifié, concepts présentés (tâche, antériorité, date au plus tôt et au plus tard, marge totale et libre, chemin critique, jalon) ; antériorités tirées du compte rendu, dont les antériorités multiples : **C après A et B** ; **F après C, D et E** ; **H après C et G** ; **J après F, H et I** ; dates et marges du tableau ci-dessous : marges totales A 1, B 5, C 3, D 1, E 5, F 1, I 3, G, H et J nulles ; marges libres B 2, C 2, E 4, F 1, I 3, les autres nulles | 0,5 |
| 3.1-02 | Durée restante **27 semaines**, chemin critique **G-H-J** (recrutement, formation, déménagement) ; déménagement achevé le **vendredi 7 septembre 2029**, **4 semaines** après le vendredi 10 août : le bâtiment ancien n'est pas libéré à temps ; lecture : le chemin critique passe par les équipes et non par le chantier ; le chemin A-D-F-J (second œuvre, cuisine, visite de conformité) n'a qu'**une semaine** de marge ; le second œuvre (A) a une marge totale d'une semaine mais aucune marge libre | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **réseau des antériorités** (tâches, durées, antériorités), parcouru en avant pour les dates au plus tôt et en arrière, depuis la durée totale, pour les dates au plus tard, complété par un **diagramme de Gantt** pour lire le calendrier et placer les jalons. Le compte rendu doit d'abord être transformé en tableau des antériorités : le programme demande de « construire des diagrammes à partir de données brutes (textes) ». L'outil est adapté parce que la question porte sur une date à tenir et sur les tâches qui la commandent.
- Alternatives acceptées : réseau en tâches sur les nœuds (méthode des potentiels) ou sur les flèches (avec des tâches fictives correctement placées) ; diagramme de Gantt seul s'il porte les dates au plus tard et les marges.

**Conventions rappelées** (annexe 3.4)

- Semaines entières, comptées sans interruption ; date 0 = lundi 5 mars 2029 (début de la semaine 1) ; une tâche commencée en *t* et de durée *d* finit en *t* + *d* (fin de la semaine *t* + *d*).
- Marge totale = début au plus tard − début au plus tôt ; marge libre = plus petit début au plus tôt des successeurs (ou fin du projet) − fin au plus tôt. Bâtiment libéré à temps si le déménagement finit au plus tard à la fin de la semaine 23.

**Réponse attendue**

*Concepts (3.1-01).* Le planning ordonne les tâches selon leurs antériorités. La **date au plus tôt** d'une tâche est la plus grande des fins au plus tôt de ses prédécesseurs ; sa **date au plus tard** est la date à laquelle elle doit commencer pour ne pas retarder la fin du projet. La **marge totale** mesure le retard qu'une tâche peut prendre sans retarder le projet, la **marge libre** celui qu'elle peut prendre sans retarder aucune des tâches qui la suivent. Le **chemin critique**, formé des tâches sans marge totale, fixe la durée du projet. Les **jalons** bornent les étapes et servent au suivi.

*Tableau des antériorités et planning (3.1-01).*

| Tâche | Durée | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale | Marge libre |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| A Second œuvre | 14 | — | 0 | 14 | 1 | 15 | 1 | 0 |
| B Fabrication et livraison des équipements de soins | 12 | — | 0 | 12 | 5 | 17 | 5 | 2 |
| C Pose des équipements de soins | 4 | A, B | 14 | 18 | 17 | 21 | 3 | 2 |
| D Équipement de la cuisine | 6 | A | 14 | 20 | 15 | 21 | 1 | 0 |
| E Aménagements extérieurs | 16 | — | 0 | 16 | 5 | 21 | 5 | 4 |
| F Visite de conformité | 4 | C, D, E | 20 | 24 | 21 | 25 | 1 | 1 |
| G Recrutement des équipes supplémentaires | 21 | — | 0 | 21 | 0 | 21 | **0** | 0 |
| H Formation des équipes | 4 | C, G | 21 | 25 | 21 | 25 | **0** | 0 |
| I Préparation des résidents et des familles | 8 | A | 14 | 22 | 17 | 25 | 3 | 3 |
| J Déménagement et installation des résidents | 2 | F, H, I | 25 | 27 | 25 | 27 | **0** | 0 |

| Chemin | Durée (semaines) |
|---|---:|
| G-H-J | **27** (critique) |
| A-D-F-J | 26 |
| A-C-F-J | 24 |
| A-C-H-J | 24 |
| A-I-J | 24 |
| B-C-F-J | 22 |
| B-C-H-J | 22 |
| E-F-J | 22 |

*Lecture (3.1-02).*
- Il reste **27 semaines** de travail : le déménagement s'achèverait le **vendredi 7 septembre 2029**, **4 semaines** après le vendredi 10 août, date à laquelle la commune doit récupérer le bâtiment ancien du foyer de vie. Sans action, les 50 résidents du foyer de vie devraient passer quatre semaines dans un hébergement provisoire.
- Le chemin critique n'est pas celui du chantier mais celui des **équipes** : recrutement des douze salariés supplémentaires (21 semaines), formation (4), déménagement (2). La difficulté de recrutement de l'association, relevée dans la présentation, commande la date d'installation des résidents.
- Le chantier suit de près : le chemin **A-D-F-J** (second œuvre, cuisine, visite de conformité, 26 semaines) n'a qu'**une semaine** de marge. Le second œuvre a une marge totale d'une semaine mais **aucune marge libre** : tout retard de A retarde aussitôt la cuisine et la préparation des résidents.
- Les extérieurs (E) et la livraison des équipements de soins (B) disposent de 5 semaines de marge totale : ce sont elles qu'un aléa de quelques semaines pourrait consommer sans retarder le projet.
- Jalons : second œuvre achevé (fin de la semaine 14, vendredi 8 juin 2029), recrutements achevés (semaine 21, 27 juillet), avis de conformité (semaine 24), équipes formées (semaine 25), résidents installés (semaine 27).

Conclusion : sans action, le foyer de vie ne quitte pas à temps son bâtiment ; il faut gagner 4 semaines, d'abord sur le recrutement ou la formation, puis sur le chantier dès que le chemin A-D-F-J devient critique.

**Réponses tolérées**
- Semaines numérotées de 1 à 27 au lieu des dates à partir de 0, si l'écriture est cohérente.
- Diagramme de Gantt présenté à la place du tableau, s'il fait apparaître dates au plus tard et marges.
- Marges libres justes mais non commentées : 3.1-01 accordé ; la lecture du chemin A-D-F-J suffit pour 3.1-02.

**Erreurs fréquentes**
- `JUR-T10` — Oublier une antériorité multiple (C après A **et** B ; F après C, D **et** E ; H après C **et** G ; J après F, H **et** I) ; calculer les dates au plus tard sans repartir de la durée totale ; confondre marge totale et marge libre (A : 1 et 0).
- `JUR-T02` — Ne pas convertir la durée en date (vendredi 7 septembre 2029) ni la comparer à la date de libération du bâtiment.
- `JUR-T03` — Recopier le compte rendu sans lecture : un chemin critique qui passe par le recrutement et non par les travaux, un chemin du chantier à une semaine de marge.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (« construire des diagrammes à partir de données brutes (textes) » ; Gantt, marges, jalons, chemin critique) | planning | [V] | F05 § 0, § 4 |
| `ue3/00_LISEZMOI.md`, conventions d'ordonnancement ; marge libre : formule de cours | dates, marges | [V] ; [S] marge libre | F05 § 1, § 4 |
| Diagramme de Gantt (Henry L. Gantt, années 1910) | lecture calendaire | [V] programme ; [S] origine | F13 § 8 |

---

### 3.2 Arbitrer entre le coût de l'accélération et le coût du retard (1,5 pt)

**Compétences visées :**
- `2.2.b` — Élaborer la planification du projet (replanification par l'accélération de tâches critiques)
- `2.2.d` — Analyser les résultats obtenus (arbitrage coût-délai, options comparées, limites du calcul, actions correctives)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Coût d'une semaine de retard : 11 + 7 + 2 = **20 k€** ; démarche pas à pas : à 27 semaines, G (5 k€) ; à 26 semaines, deux chemins critiques (G-H-J et A-D-F-J) : **G + A = 5 + 4 = 9 k€** ; à 25 semaines, G ne coûte plus que 18 k€ : **H + D = 9 + 6 = 15 k€** ; E (2 k€) et B (3 k€) écartées parce qu'elles ne sont pas critiques ; chaque semaine gagnée comparée aux 20 k€ qu'elle évite | 0,5 |
| 3.2-02 | Plan retenu : **G 2 semaines, A 1, D 1, H 1**, accélération **29 k€** ; fin le vendredi 17 août 2029 (semaine **24**), une semaine après la date de libération (**20 k€**) ; coût total **49 k€** contre **80 k€** sans accélération (économie **31 k€**) ; deux chemins critiques, G-H-J et A-D-F-J ; coût de la dernière semaine gagnée **15 k€** < 20 ; la semaine suivante coûterait **22 k€** (J) > 20 : on s'arrête | 0,5 |
| 3.2-03 | Tenir la date : **51 k€** en raccourcissant le déménagement (+ **2 k€**), ou **54 k€** sans y toucher (G 3e semaine et A 2e semaine, + **5 k€**) ; ce que le calcul laisse de côté : un passage par l'hébergement provisoire impose **deux déménagements** aux résidents du foyer de vie, un déménagement en une semaine est refusé par les familles, la deuxième semaine en deux postes menace les finitions et la visite de conformité, la fatigue des équipes, la qualité de la formation, la fragilité d'un plan à deux chemins critiques ; conclusion argumentée (plan de coût minimal, ou date tenue pour 5 k€ de plus) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : l'**arbitrage coût-délai**. On raccourcit le projet semaine après semaine par l'ensemble de tâches le moins cher qui raccourcit **tous** les chemins critiques, et l'on s'arrête quand la semaine suivante coûte plus que le retard qu'elle évite (20 k€) : le coût total (accélération + retard) est alors minimal.
- Alternatives acceptées : tableau du coût total pour chaque durée (27 : 80 ; 26 : 65 ; 25 : 54 ; 24 : 49 ; 23 : 51 k€), si le plan de chaque durée est justifié ; raisonnement par le coût marginal de chaque semaine gagnée comparé au coût d'une semaine de retard.

**Conventions rappelées** (annexes 3.2 et 3.4)

- Réduction par semaines entières jusqu'à la durée minimale ; coût d'une tâche = somme des coûts des semaines gagnées ; antériorités inchangées.
- Chaque semaine de retard du déménagement au-delà de la semaine 23 coûte 20 k€ ; aucune prime d'avance ; coût total = accélération + retard, à rendre minimal.

**Calculs détaillés et réponse attendue**

*Coût d'une semaine de retard (3.2-01).* Hébergement provisoire 11 k€ + double fonctionnement 7 k€ + transports 2 k€ = **20 k€** par semaine. Sans accélération, 4 semaines de retard : **80 k€**.

*Démarche pas à pas (3.2-01).*

| Étape | Chemins critiques | Possibilités (coût d'une semaine, k€) | Choix | Coût de l'étape (k€) | Durée | Accélération cumulée (k€) | Retard (k€) | Coût total (k€) |
|---|---|---|---|---:|---:|---:|---:|---:|
| 0 | G-H-J (27) | G 5, H 9, J 22 | — | — | 27 | 0 | 80 | 80 |
| 1 | G-H-J (27) | G 5, H 9, J 22 | G | 5 | 26 | 5 | 60 | 65 |
| 2 | G-H-J et A-D-F-J (26) | G + A 5 + 4 = 9, G + D 11, H + A 13, J 22 | G + A | 9 | 25 | 14 | 40 | 54 |
| 3 | les deux mêmes (25) | H + D 9 + 6 = 15, G + D 18 + 6 = 24, J 22 | H + D | 15 | 24 | **29** | 20 | **49** |
| 4 (non retenue) | les deux mêmes (24) | J 22, G + A 18 + 7 = 25 (H et D à leur minimum) | — | 22 > 20 | 23 | 51 | 0 | 51 |

Au départ, les tâches les moins chères sont les extérieurs (E, 2 k€) et la livraison des équipements de soins (B, 3 k€) : aucune n'est critique (5 semaines de marge), les raccourcir ne ferait rien gagner. Le recrutement (G, 5 k€) est sur le seul chemin critique : on le raccourcit d'une semaine. À 26 semaines, le chemin du chantier A-D-F-J devient critique à son tour : il faut raccourcir les deux chemins ensemble ; la deuxième semaine de G et la première de A coûtent 9 k€, moins que le déménagement (J, 22 k€), commun aux deux chemins. À 25 semaines, la troisième semaine de G coûte 18 k€ : la formation (H, 9 k€) et la cuisine (D, 6 k€) sont moins chères. Chacune de ces trois semaines coûte moins que les 20 k€ de retard qu'elle évite.

*Plan retenu (3.2-02).* Recrutement raccourci de **deux semaines** (cabinet de recrutement, 5 + 5 = 10 k€), second œuvre d'**une semaine** (deux postes, 4 k€), cuisine d'**une semaine** (6 k€), formation d'**une semaine** (sessions doublées, 9 k€) : **29 k€**. Le déménagement s'achève à la fin de la semaine **24**, le vendredi 17 août 2029 : une semaine de retard, soit **20 k€**. Coût total **49 k€**, contre **80 k€** sans accélération : l'accélération fait économiser **31 k€**. La dernière semaine gagnée a coûté **15 k€** ; la suivante coûterait **22 k€** (déménagement en une semaine) ou 25 k€ (troisième semaine de recrutement et deuxième semaine en deux postes), plus que les 20 k€ de retard qu'elle éviterait : le plan de coût total minimal s'arrête à 24 semaines. Il est unique. Le projet a désormais **deux chemins critiques** de 24 semaines (G-H-J et A-D-F-J) ; les chemins A-C-F-J et A-I-J n'ont plus qu'**une semaine** de marge.

| Option | Durée | Accélération (k€) | Retard (k€) | Coût total (k€) | Écart avec le plan retenu (k€) |
|---|---:|---:|---:|---:|---:|
| Ne rien accélérer | 27 | 0 | 80 | 80 | + 31 |
| Plan de coût total minimal (G 2, A 1, D 1, H 1) | 24 | 29 | 20 | **49** | — |
| Tenir la date au moindre coût (plan retenu + J 1) | 23 | 51 | 0 | 51 | + 2 |
| Tenir la date sans raccourcir le déménagement (G 3, A 2, D 1, H 1) | 23 | 54 | 0 | 54 | + 5 |

*Ce que le calcul laisse de côté (3.2-03).*
- **Les résidents.** Le calcul valorise une semaine de retard à 20 k€ de dépenses, mais une semaine d'hébergement provisoire impose aux 50 résidents du foyer de vie **deux déménagements** au lieu d'un, ce que le représentant des familles juge « pire encore ». Tenir la date au moindre coût suppose d'installer tous les résidents en une semaine, ce que les familles refusent : c'est la sécurité et les repères des personnes accompagnées qui sont en jeu.
- **La qualité et la sécurité du chantier.** La deuxième semaine en deux postes (option à 54 k€) est celle dont le conducteur de travaux « ne répond plus » : reprises des finitions, risque accru d'avis défavorable à la visite de conformité (risque R3 de la question 3.3).
- **Les équipes.** Un recrutement accéléré peut conduire à des recrues moins bien choisies ; les sessions de formation doublées ne sont acceptables que si chaque soignant garde ses heures de pratique (cadre de santé) ; fatigue des équipes qui préparent le déménagement pendant l'été.
- **La fragilité du plan.** Deux chemins critiques et deux chemins à une semaine de marge : le moindre aléa retarde le déménagement (question 3.3).

**Conclusion** : le plan de coût total minimal raccourcit le recrutement, le second œuvre, la cuisine et la formation pour 29 k€ et ramène le retard à une semaine (49 k€ au lieu de 80 k€). Mais cette semaine a un coût humain que le calcul ignore. Pour 5 k€ de plus, le comité peut tenir la date sans déménagement précipité, au prix d'une troisième semaine de recrutement et d'une deuxième semaine en deux postes à encadrer par un contrôle renforcé des finitions. Ce plan prolonge le plan de coût minimal (trois semaines gagnées sur G au lieu de deux, deux sur A au lieu d'une, D et H inchangées) : la décision peut donc se prendre en deux temps, le plan de coût minimal engagé tout de suite, les deux semaines supplémentaires (25 k€) décidées fin avril au vu de l'avancement du second œuvre et des recrutements. C'est une décision du comité, que le contrôleur de gestion éclaire par le chiffrage ; les deux conclusions sont acceptées si elles sont justifiées.

**Réponses tolérées**
- Étape 2 réalisée par G + D (11 k€) au lieu de G + A (9 k€), si le candidat retrouve ensuite un coût total cohérent : 3.2-01 accordé à moitié.
- Présentation par le tableau du coût total pour chaque durée, sans pas à pas détaillé, si le plan de chaque durée est juste et justifié : 3.2-01 accordé.
- Une seule des deux options qui tiennent la date, si la comparaison avec le plan retenu est faite et l'effet sur les résidents discuté : 3.2-03 accordé.
- Recommandation de tenir la date (54 k€) ou de s'en tenir au plan de coût minimal (49 k€), si elle est argumentée par les faits du cas.

**Erreurs fréquentes**
- `JUR-T10` — Raccourcir E ou B, les moins chères, alors qu'elles ne sont pas critiques ; à 26 semaines, ne raccourcir que G sans voir que le chemin A-D-F-J est devenu critique ; raccourcir C, F ou I, qui ne sont pas accélérables.
- `JUR-T10` — Chercher à tenir la date à tout prix sans comparer le coût de chaque semaine gagnée au coût d'une semaine de retard ; ou poursuivre l'accélération au-delà de 20 k€ la semaine.
- `JUR-T05` — Donner le plan de coût minimal sans dire ce qu'il coûte aux résidents et aux équipes : le calcul éclaire la décision, il ne la prend pas.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| `ue3/00_LISEZMOI.md`, arbitrage coût-délai (plan le moins cher, plusieurs chemins critiques à raccourcir ensemble, durée de coût total minimal avec pénalité par unité de retard) | pas à pas, coût total | [V] | F05 § 1 |
| Programme UE 3, partie 2.2 (triptyque qualité-coût-délai ; risques du projet ; tableau de bord du projet) | limites du calcul | [V] | F05 § 0, § 2, § 6 |

---

### 3.3 Identifier, apprécier et traiter les risques de la fin du projet (2 pts)

**Compétences visées :**
- `2.5.a` — Identifier les risques rencontrés par l'organisation (typologie)
- `2.5.b` — Analyser les risques (criticité mesurée ici par le coût attendu : probabilité × conséquences)
- `2.5.c` — Mettre en œuvre les outils de gestion des risques (plan de traitement : éviter, réduire, transférer, accepter)
- `2.5.d` — Élaborer des préconisations permettant de gérer les risques (responsables, revues, indicateurs d'alerte)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Concepts définis (risque, nature, coût attendu, traitements) ; chaque risque formulé comme un événement et classé : R1 et R2 **opérationnels** (entreprise du chantier, fournisseur), R3 **de conformité**, R4 **humain** (ressources humaines), R5 **humain et social** (acceptation par les résidents et les familles), R6 **financier**, R7 **environnemental** (climatique) ; chaque risque relié à la tâche qu'il touche et à sa marge dans le plan retenu (A 0, B 2, F 0, I 1, E 2) | 0,5 |
| 3.3-02 | Retard de la fin du projet : R1 5, R2 2, R3 3, R5 3, R7 1 semaine(s), R4 et R6 aucun ; coûts attendus **R1 14, R2 12, R3 20, R4 18, R5 15, R6 35, R7 8 k€**, total **122 k€** ; classement R6, R3, R4, R5, R1, R2, R7 ; lecture : R2 et R7 rendent critique une tâche qui ne l'était pas (B, E) | 0,5 |
| 3.3-03 | Traitements : économies nettes **T1 + 3, T2a + 6, T2b + 3, T3 + 9, T4 − 1, T5 + 11, T6 − 5, T7 + 6** ; retenus **T1, T2a (plutôt que T2b), T3, T5, T7** pour **21 k€** ; **R4 et R6 acceptés** par le calcul, avec justification (R6 = 0,15 % des produits, supportable ; R4 : écart faible, la qualité des soins peut justifier la mesure quand même) ; coût attendu résiduel **66 k€**, économie **35 k€** (122 contre 21 + 66) | 0,5 |
| 3.3-04 | Effet sur le plan d'accélération : T2a et T7 ajoutent **B 2 semaines** et **E 1 semaine**, tâches non critiques raccourcies pour protéger la date ; plan complété **37 k€**, durée inchangée (24 semaines) ; dispositif de suivi : un responsable par risque (M. GALMORDIN, Mme DERVELAINE, direction du pôle habitat et soins), revues du comité de pilotage datées, indicateurs d'alerte avec seuils, réserve pour aléas | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **démarche de gestion des risques** du programme (identifier, analyser, traiter, suivre) appliquée aux risques d'un projet. Les risques sont classés par nature ; leur criticité est mesurée par le **coût attendu** (probabilité × conséquence en k€), que l'annexe permet de calculer, plutôt que par des échelles cotées : c'est ce qui permet de comparer le coût d'un traitement à la baisse du risque qu'il procure. La conséquence d'un retard dépend de la **marge** de la tâche touchée dans le plan retenu : la gestion des risques prolonge ainsi l'arbitrage coût-délai.
- Alternatives acceptées : tableau par risque (nature, tâche, marge, retard du projet, coût attendu, traitement, coût attendu après) ; représentation des sept risques sur un graphique probabilité × conséquence, si la hiérarchie repose sur les montants calculés.

**Conventions rappelées** (annexe 3.4)

- Chaque risque est examiné seul, dans le plan de coût total minimal déterminé à la question 3.2 (24 semaines), quelle que soit la décision recommandée ; retard de la fin du projet = allongement de la tâche − marge totale de la tâche dans ce plan (zéro si négatif) ; 20 k€ par semaine de retard.
- Coût attendu = probabilité × (semaines de retard × 20 + surcoût) ; traitement justifié si son coût est inférieur à la baisse du coût attendu ; entre deux traitements d'un même risque, la plus grande économie nette.

**Calculs détaillés et réponse attendue**

*Concepts et nature des risques (3.3-01).* Un **risque** est un événement incertain qui, s'il survient, empêche d'atteindre un objectif : ici, installer les résidents à temps, dans de bonnes conditions et au coût prévu. Sa **criticité** combine sa probabilité et sa gravité ; le **coût attendu** (probabilité × conséquence chiffrée) en est la mesure monétaire. Le **traitement** consiste à éviter (renoncer à l'activité qui crée le risque), réduire (la probabilité ou la conséquence), transférer (à un tiers qui le supporte contre rémunération) ou accepter le risque. Le référentiel COSO ERM (2017) relie la gestion des risques à la stratégie et à la performance : les risques se lisent au regard de l'objectif du troisième axe.

*Coût attendu dans le plan retenu (3.3-02).* Marges totales du plan de coût total minimal (24 semaines) : A 0, B 2, C 1, D 0, E 2, F 0, G 0, H 0, I 1, J 0.

| Risque | Nature | Tâche touchée (marge) | Allongement | Retard de la fin du projet | Conséquence si le risque survient (k€) | Probabilité | Coût attendu (k€) |
|---|---|---|---:|---:|---:|---:|---:|
| R1 Défaillance de l'entreprise de second œuvre | opérationnel (entreprise du chantier) | A (0) | 5 | 5 | 5 × 20 + 40 = 140 | 10 % | **14** |
| R2 Retard de livraison des équipements de soins | opérationnel (fournisseur) | B (2) | 4 | 2 | 2 × 20 = 40 | 30 % | **12** |
| R3 Avis défavorable à la visite de conformité | de conformité | F (0) | 3 | 3 | 3 × 20 + 40 = 100 | 20 % | **20** |
| R4 Postes d'infirmiers non pourvus | humain (ressources humaines) | — | — | 0 | 45 | 40 % | **18** |
| R5 Refus ou inquiétude de résidents et de familles | humain et social (acceptation) | I (1) | 4 | 3 | 3 × 20 = 60 | 25 % | **15** |
| R6 Hausse des prix des matériaux | financier | — | — | 0 | 70 | 50 % | **35** |
| R7 Intempéries pendant les extérieurs | environnemental (climatique) | E (2) | 3 | 1 | 1 × 20 = 20 | 40 % | **8** |
| **Total** | | | | | | | **122** |

Classement par coût attendu : R6 (35), R3 (20), R4 (18), R5 (15), R1 (14), R2 (12), R7 (8). Lecture : la marge de la tâche touchée change le poids d'un risque ; R2 et R7 touchent des tâches **non critiques** (B et E, 2 semaines de marge) mais, s'ils surviennent, ils les rendent critiques et retardent le déménagement. Les trois risques les plus lourds relèvent de trois natures différentes (financier, conformité, ressources humaines) : la gestion des risques du projet ne se limite pas au chantier.

*Traitements (3.3-03).*

| Traitement | Type | Coût (k€) | Coût attendu après (k€) | Baisse du coût attendu (k€) | Économie nette (k€) | Décision |
|---|---|---:|---:|---:|---:|---|
| T1 Entreprise de remplacement repérée, suivi mensuel (R1) | réduire la conséquence | 3 | 0,10 × (2 × 20 + 40) = 8 | 6 | + 3 | retenu |
| T2a Livraison express, B raccourcie de 2 semaines (R2) | réduire la conséquence | 3 + 3 = 6 | 0 (marge de B portée à 4) | 12 | **+ 6** | retenu |
| T2b Second fabricant (R2) | réduire la probabilité | 5 | 0,10 × 40 = 4 | 8 | + 3 | écarté au profit de T2a |
| T3 Pré-visite par un cabinet d'ingénierie (R3) | réduire la probabilité | 6 | 0,05 × 100 = 5 | 15 | + 9 | retenu |
| T4 Campagne auprès des écoles d'infirmiers, tutorat (R4) | réduire la probabilité | 10 | 0,20 × 45 = 9 | 9 | **− 1** | risque accepté par le calcul |
| T5 Accompagnement individualisé renforcé (R5) | réduire la conséquence | 4 | 0 (allongement de 1 ≤ marge de 1) | 15 | + 11 | retenu |
| T6 Prix pris en charge par l'entreprise générale (R6) | transférer | 40 | 0 | 35 | **− 5** | risque accepté |
| T7 E raccourcie d'une semaine dès maintenant (R7) | réduire la conséquence | 2 | 0 (marge de E portée à 3) | 8 | + 6 | retenu |

- **Traitements retenus** : T1, T2a, T3, T5 et T7, pour **21 k€** ; le coût attendu résiduel tombe à 8 (R1) + 5 (R3) + 18 (R4) + 35 (R6) = **66 k€**. Sans traitement, le coût attendu est de 122 k€ ; avec, 21 + 66 = 87 k€ : les traitements font économiser **35 k€** en espérance.
- **R2** : la livraison express (économie nette 6 k€) l'emporte sur le second fabricant (3 k€) : elle supprime tout retard du déménagement au lieu de rendre le retard seulement moins probable.
- **R6 accepté** : transférer la hausse coûterait 40 k€ pour un coût attendu de 35 k€. Accepter suppose de pouvoir absorber la perte si elle survient : 70 k€ représentent **0,15 %** des produits de 2028 (46,0 M€), ce que l'association peut supporter ; le calcul suppose une association indifférente au risque, ce qui est raisonnable pour un montant de cet ordre.
- **R4 accepté par le calcul**, de justesse (− 1 k€). Mais le calcul ne retient que le surcoût de l'intérim : une unité de soins tenue par des intérimaires qui ne connaissent ni les résidents ni les protocoles (cadre de santé) dégrade la qualité des soins, et la campagne auprès des écoles sert aussi le deuxième axe du projet associatif (fidéliser les professionnels). Retenir T4 malgré le calcul est une réponse acceptée si elle est justifiée.
- **R5** est traité, avec une économie nette de 11 k€ ; son enjeu principal n'est d'ailleurs pas financier : c'est la qualité de la transition pour des résidents qui vivent au foyer depuis vingt ans.
- Aucun risque n'est **évité** : il faudrait renoncer à une tâche indispensable à l'installation des résidents.

*Effet sur le plan d'accélération et dispositif de suivi (3.3-04).*
- Deux traitements **modifient le plan d'accélération** : T2a raccourcit la livraison des équipements de soins de **2 semaines** (6 k€) et T7 les aménagements extérieurs d'**une semaine** (2 k€). Ces tâches ne sont pas critiques : les raccourcir ne fait gagner aucune semaine (le projet reste à 24 semaines) et le calcul de la question 3.2 les avait écartées à juste titre ; elles servent ici à **constituer une marge** qui protège la date contre un aléa probable. Le plan complété coûte **37 k€** (29 + 6 + 2) ; B dispose désormais de 4 semaines de marge et E de 3.
- **Responsables** : M. Julien GALMORDIN pour les risques du chantier (R1, R2, R3, R6, R7), Mme Élodie DERVELAINE pour le recrutement et R4, la direction du pôle habitat et soins et la cadre de santé pour la formation et R5 ; le contrôleur de gestion suit les coûts de l'accélération, des traitements et la réserve.
- **Revues** : comité de pilotage toutes les deux semaines jusqu'à fin juin, puis chaque semaine jusqu'au déménagement ; revue spécifique avant la demande de visite de conformité (semaine 18).
- **Indicateurs d'alerte** (exemples, avec seuil) : avancement du second œuvre par rapport au planning (alerte dès une semaine de retard, A étant critique) ; date de livraison confirmée par le fabricant des rails (alerte si elle dépasse la semaine 12, soit la moitié de la marge de B consommée) ; nombre de recrues ayant accepté leur poste sur 12 (alerte si moins de 8 fin mai), dont les deux infirmiers ; nombre de résidents et de familles ayant visité le bâtiment ; jours de chantier extérieur perdus ; réserves relevées lors de la pré-visite ; date de fin prévisionnelle du déménagement, revue à chaque comité.
- **Réserve pour aléas** : le coût attendu résiduel (66 k€) donne l'ordre de grandeur de la réserve à prévoir dans le budget du projet.

**Conclusion** : sur 122 k€ de coût attendu, 21 k€ de traitements en font disparaître 56 ; les deux risques acceptés, financier et humain, restent sous surveillance. La gestion des risques prolonge l'arbitrage coût-délai : deux tâches non critiques sont raccourcies non pour gagner du temps, mais pour ne pas en perdre.

**Réponses tolérées**
- Autre classement de la nature de certains risques (R7 opérationnel ; R5 humain ou de réputation ; R3 réglementaire), s'il est justifié.
- Coûts attendus calculés dans le plan qui tient le 10 août (23 semaines : marges A 0, B 1, E 1, F 0, I 1), si le candidat l'annonce : notés en cohérence (R2 0,30 × 3 × 20 = 18, R7 0,40 × 2 × 20 = 16, total 136 k€ ; économies nettes de T2a et de T7 : + 6 chacune, décisions inchangées).
- Coûts attendus calculés avec les marges du planning à durées normales, si le candidat l'annonce : notés en cohérence (R2 : aucun retard, marge 5 ; R7 : aucun ; R5 : 1 semaine), mais la lecture « les marges ont fondu avec l'accélération » est attendue pour 3.3-02.
- T4 retenu malgré le calcul, ou T6 retenu par prudence financière, si le candidat justifie l'écart au calcul par la qualité des soins ou par les moyens de l'association.
- Dispositif de suivi présenté sous forme de tableau (risque, responsable, indicateur, seuil, fréquence).

**Erreurs fréquentes**
- `JUR-T01` — Réciter la typologie des risques et les quatre traitements sans les appliquer aux sept risques du cas.
- `JUR-T10` — Multiplier la probabilité par l'allongement de la tâche sans retirer sa marge ; oublier le surcoût en k€ ; oublier que le coût d'un traitement est certain alors que la perte est probable.
- `JUR-T05` — Retenir ou accepter un risque sur le seul calcul, sans parler des résidents (R5), de la qualité des soins (R4) ou de la capacité financière de l'association (R6).
- Confondre une matrice de criticité cotée avec le calcul demandé : ici, la criticité se mesure en k€ par le coût attendu.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.5 (cartographie des risques, types de risques, notion de criticité) ; guide p. 123 | typologie, criticité | [V] | F08 § 0, § 1, § 2.1 |
| Traitement des risques : éviter, réduire, transférer, accepter ; propriétaire et indicateurs de risque | plan de traitement, suivi | [S] | F08 § 2.1, § 5 |
| COSO ERM, *Enterprise Risk Management—Integrating with Strategy and Performance*, 2017 | gestion des risques reliée à la stratégie | [V] titre et année ; [S] contenu | F08 § 3.3 ; F13 § 6 |
| Programme UE 3, partie 2.2 (risques du projet) | risques du projet et marges | [V] | F05 § 6 |

---

### 3.4 Note au comité de pilotage du projet (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.2.e` — Produire une synthèse rédigée et structurée concernant le pilotage du projet
- `2.5.e` — Produire une synthèse rédigée et structurée sur la gestion des risques

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Calendrier et décision : sans action, déménagement le 7 septembre (4 semaines de retard, 80 k€) ; plan de coût minimal (recrutement, second œuvre, cuisine, formation : **29 k€**, fin le 17 août, coût total **49 k€**) ; option de tenir le 10 août pour **5 k€** de plus, sans déménagement précipité, décidable plus tard parce qu'elle prolonge le plan de coût minimal ; décision recommandée et justifiée par les résidents | 0,5 |
| 3.4-02 | Risques : coût attendu **122 k€**, traitements retenus (**21 k€**, dont livraison express et extérieurs raccourcis, plan d'accélération porté à **37 k€**), R4 et R6 acceptés et justifiés, réserve pour aléas de l'ordre de **66 k€** ; dispositif de suivi (responsables, revues, indicateurs d'alerte) | 0,5 |
| 3.4-03 | Lien avec le **troisième axe** du projet « MORÉVANCE 2033 » (un bâtiment adapté à des résidents qui vieillissent, réussi sans rupture pour eux) et avec le deuxième (recrutement des infirmiers) ; note structurée, 20 lignes au maximum, destinataires et objet | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **note de reporting** au comité de pilotage, structurée en situation, décision proposée, risques et suivi, conclusion stratégique (F05 § 7 : situation → causes → projection → décisions).
- Alternatives acceptées : note qui recommande le plan de coût minimal (49 k€) en négociant l'organisation de la semaine d'hébergement provisoire, ou qui recommande de tenir la date (54 k€) ; note présentée en tableau de bord à feux par axe qualité, coût, délai et risques, si elle reste rédigée.

**Réponse attendue** (exemple de note, 20 lignes)

À : Mme SOLMARET, M. GALMORDIN, M. CASTRENAUD ; de : contrôleur de gestion ; mars 2029.

**Objet : fin du projet de regroupement des foyers, calendrier, accélération et risques.**

**1. Calendrier.** Sans action, les résidents seraient installés le 7 septembre, quatre semaines après la date à laquelle la commune reprend le bâtiment du foyer de vie : 80 k€ d'hébergement provisoire. Le chemin critique passe par le recrutement des douze salariés, puis la formation ; le chantier n'a qu'une semaine de marge.

**2. Décision d'accélération.** Le plan le moins coûteux raccourcit le recrutement (2 semaines), le second œuvre, la cuisine et la formation (1 semaine chacun) : 29 k€, installation le 17 août, coût total 49 k€. Cette semaine de retard imposerait deux déménagements aux 50 résidents du foyer de vie. Je recommande d'engager ce plan dès maintenant et de décider fin avril, au vu de l'avancement, d'y ajouter une troisième semaine de recrutement et une deuxième semaine en deux postes sous contrôle des finitions : le 10 août serait tenu pour 5 k€ de plus, sans déménagement précipité.

**3. Risques.** Sept risques pèsent 122 k€ en coût attendu. Cinq traitements (21 k€) en font disparaître 56 : entreprise de remplacement repérée, livraison express des rails, pré-visite de conformité, accompagnement renforcé des résidents, extérieurs raccourcis d'une semaine. La hausse des matériaux (0,15 % des produits) et l'intérim des infirmiers sont acceptés ; je propose néanmoins la campagne auprès des écoles d'infirmiers (10 k€) pour la qualité des soins. Réserve pour aléas : 66 k€.

**4. Suivi.** Responsables : M. GALMORDIN (chantier), Mme DERVELAINE (recrutement), direction du pôle (résidents). Comité toutes les deux semaines, chaque semaine dès juillet ; alertes : avancement du second œuvre, date de livraison des rails, recrues engagées sur 12, réserves de la pré-visite.

**5. Enjeu.** Le troisième axe de « MORÉVANCE 2033 » n'est pas de livrer un bâtiment mais d'y installer des résidents qui vieillissent, sans rupture pour eux : c'est ce critère qui doit trancher.

**Réponses tolérées**
- Note qui retient le plan de coût minimal (49 k€) et organise au mieux la semaine de transition, si le choix est argumenté.
- Note légèrement plus longue si elle reste structurée et lisible.

**Erreurs fréquentes**
- `JUR-T03` — Reprendre les chiffres des questions précédentes sans recommandation ni hiérarchie.
- `JUR-T05` — Séparer le calendrier et les risques sans voir que les traitements modifient le plan d'accélération et que l'enjeu est l'installation des résidents.
- `JUR-T06` — Note sans destinataires, sans objet ou au-delà de 20 lignes.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (« tableau de bord du projet et reporting ») | note au comité de pilotage | [V] | F05 § 7 |
| Programme UE 3, partie 2.5 (synthèse sur la gestion des risques) | risques, traitements, suivi | [V] | F08 § 0, § 5 |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex160_foyers_regroupement_acceleration_chantier_risques/corrige.yaml` : 0 erreur, 0 avertissement ; planning à durées normales, plan d'accélération de coût total minimal avec son pas à pas, plans qui tiennent la semaine 23 (avec et sans déménagement raccourci), marges du plan retenu et du plan complété recalculés ; options de calendrier, coûts attendus des risques et traitements en calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2369/calculs.py`) ; barème partiel sur 6 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 54 respectées : présentation commune reprise mot pour mot ; foyer de vie (50 places) et foyer d'accueil médicalisé (35 places), soit 85 places, comme au dossier 1 ; bâtiment du foyer de vie des années 1970 ; chantier commencé en 2028 et en retard ; troisième axe ; début mars 2029 ; montants retenus pour le cas, sans taxe ni impôt.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; outil non prescrit dans l'énoncé ; synthèse bornée (3.4, 20 lignes au maximum) ; plan de coût total minimal unique ; durées entières ; conventions de planification, d'accélération, de coût attendu et d'arrondi écrites dans l'annexe 3.4 ; coût d'une semaine de retard déduit de ses trois composantes.
- [x] Aucun budget par période, aucune courbe en S, aucune valeur acquise, aucune matrice de criticité cotée ; aucune actualisation ni critère de choix d'investissement ni financement du bâtiment ; aucune règle réelle (marchés de travaux, contrats, sécurité des bâtiments, ouverture d'un établissement, droit du travail) : visite de conformité, délais et suites sont des faits du cas ; probabilités données, coût attendu simple ; entités fictives (MORÉVANCE, Montcharvy, projet « MORÉVANCE 2033 ») et personnes du cas commun seulement, les autres désignées par leur fonction ; propos de l'annexe 3.4 fictifs et signalés comme tels.
