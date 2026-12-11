# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 90 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F05 pilotage des projets, F10 gestion prévisionnelle, F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (ordonnancement initial et après l'événement de mars 2027, budget mensuel contrôlé à la fin de chaque trimestre, plans de financement trimestriels recalculés ; échéances, effets sur la subvention et la trésorerie finale, lectures valorisées : calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Ordonnancement tiré du compte rendu : antériorités, dates au plus tôt et au plus tard, marges totales et libres, chemin critique, durée ; marges sur les deux échéances ; période du déménagement | `2.2.b` Élaborer la planification du projet | 2 |
| 2.2 Budget par tâche et par trimestre, budget cumulé ; plan de financement trimestriel, trimestres de trésorerie négative, besoin maximal et couverture | `2.2.a` Concevoir le plan de financement d'un projet ; `3.1.b` Élaborer des documents prévisionnels | 2 |
| 2.3 Effet des deux retards sur la durée, les échéances, la subvention et la trésorerie finale ; désamiantage en deux zones ; risques et actions correctives | `2.2.d` Analyser les résultats obtenus ; `3.1.d` Interpréter les résultats obtenus | 1,5 |
| 2.4 Note au comité de pilotage du projet (20 lignes au maximum) | `2.2.e` Produire une synthèse rédigée et structurée concernant le pilotage du projet | 1,5 |
| **Dossier 2 – Rénover la halle technologique pour la rentrée 2029 : ordonnancement, budget par trimestre et plan de financement du projet, analyse d'un retard** | | **7** |

---

## DOSSIER 2 – RÉNOVER LA HALLE TECHNOLOGIQUE POUR LA RENTRÉE 2029 : ORDONNANCEMENT, BUDGET PAR TRIMESTRE ET PLAN DE FINANCEMENT DU PROJET, ANALYSE D'UN RETARD (7 points)

### 2.1 Établir l'ordonnancement du projet, vérifier les deux échéances et programmer le déménagement (2 pts)

**Compétence visée :**
- `2.2.b` — Élaborer la planification du projet (diagramme construit à partir d'un texte, dates au plus tôt et au plus tard, marges, chemin critique, jalons ; triptyque qualité, coûts, délais)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Concepts présentés (tâche, antériorité, dates au plus tôt et au plus tard, marges totale et libre, chemin critique, jalon) ; antériorités tirées du texte : B et D après A ; C et I après B ; **E après C et D** ; F et G après E ; **H après F et G** ; **J après H et I** ; K et L après J ; réseau ou diagramme de Gantt cohérent | 0,5 |
| 2.1-02 | Dates de début et de fin au plus tôt et au plus tard de chaque tâche (tableau ci-dessous), dates au plus tard calculées en repartant de la fin du projet | 0,5 |
| 2.1-03 | Marges totales et libres : D (6 et 6), G (1 et 1), I (7 et 7), L (1 et 1), les autres nulles ; durée **28 mois**, chemin critique **A-B-C-E-F-H-J-K** | 0,5 |
| 2.1-04 | Réception des travaux le **31 mars 2029** (date 24) : **1 mois de marge** sur le 30 avril 2029 ; mise en service le **31 juillet 2029** (date 28) : **1 mois de marge** sur le 31 août 2029 ; les deux échéances sont tenues, de justesse. Déménagement : le programmer plus tard que sa date au plus tôt (la halle fermerait dès juin 2027), par exemple en novembre et décembre 2027 (début à la date 7, un mois de marge gardé) ou au plus tard en décembre 2027 et janvier 2028, pour garder la halle ouverte au premier semestre 2027-2028 | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **réseau des antécédents** (tâches, durées, antériorités), parcouru en avant pour les dates au plus tôt et en arrière, depuis la fin du projet, pour les dates au plus tard, puis le **diagramme de Gantt**, qui place les tâches sur le calendrier des mois et fait voir les jalons, les échéances et les marges. Le compte rendu de l'annexe 2.1 doit d'abord être transformé en tableau des antériorités : le programme attend des diagrammes construits « à partir de données brutes (textes) ».
- Alternatives acceptées : réseau en tâches sur les nœuds (méthode des potentiels) ou sur les flèches (avec des tâches fictives correctement placées) ; Gantt seul s'il porte les dates au plus tôt et au plus tard et les marges ; mois numérotés de 1 à 28 au lieu des dates à partir de 0, si l'écriture est cohérente.

**Conventions rappelées** (annexe 2.5)

- Mois entiers ; date 0 = 1er avril 2027 ; une tâche commencée à la date *t* et de durée *d* occupe les mois *t* + 1 à *t* + *d* et finit le dernier jour du mois *t* + *d* ; pas d'interruption.
- Marge totale = début au plus tard − début au plus tôt ; marge libre = plus petit début au plus tôt des successeurs (ou fin du projet) − fin au plus tôt ; chemin critique = tâches de marge totale nulle ; échéances : réception au plus tard à la date 25 (30 avril 2029), mise en service au plus tard à la date 29 (31 août 2029).

**Réponse attendue**

*Concepts (2.1-01).* Ordonnancer un projet, c'est fixer les dates de ses tâches compte tenu de leurs antériorités. La **date au plus tôt** d'une tâche est la plus grande des fins au plus tôt de ses prédécesseurs ; sa **date au plus tard** est la date à laquelle elle doit commencer pour ne pas retarder la fin du projet. La **marge totale** mesure le retard qu'une tâche peut prendre sans retarder le projet ; la **marge libre**, celui qu'elle peut prendre sans retarder aucun de ses successeurs. Le **chemin critique**, formé des tâches sans marge totale, fixe la durée du projet. Un **jalon** marque une étape clé (ici, des jalons déclenchent les versements des financeurs) ; une **échéance** est une date à ne pas dépasser.

*Application (2.1-02 et 2.1-03).*

| Tâche | Durée (mois) | Antériorités | Début au plus tôt | Fin au plus tôt | Début au plus tard | Fin au plus tard | Marge totale | Marge libre |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| A Programmation des besoins | 2 | — | 0 | 2 | 0 | 2 | **0** | 0 |
| B Études de conception | 5 | A | 2 | 7 | 2 | 7 | **0** | 0 |
| C Consultation et signature des marchés | 3 | B | 7 | 10 | 7 | 10 | **0** | 0 |
| D Déménagement des équipements conservés | 2 | A | 2 | 4 | 8 | 10 | 6 | 6 |
| E Désamiantage et démolition partielle | 3 | C, D | 10 | 13 | 10 | 13 | **0** | 0 |
| F Gros œuvre de l'extension | 7 | E | 13 | 20 | 13 | 20 | **0** | 0 |
| G Rénovation de l'atelier existant | 6 | E | 13 | 19 | 14 | 20 | 1 | 1 |
| H Réseaux et fluides | 4 | F, G | 20 | 24 | 20 | 24 | **0** | 0 |
| I Fabrication et livraison des équipements neufs | 10 | B | 7 | 17 | 14 | 24 | 7 | 7 |
| J Installation des équipements | 2 | H, I | 24 | 26 | 24 | 26 | **0** | 0 |
| K Essais et réglages | 2 | J | 26 | 28 | 26 | 28 | **0** | 0 |
| L Formation des utilisateurs | 1 | J | 26 | 27 | 27 | 28 | 1 | 1 |

Le projet dure **28 mois** ; le chemin critique est **A → B → C → E → F → H → J → K** (2 + 5 + 3 + 3 + 7 + 4 + 2 + 2 = 28). Les équipements neufs (I) disposent de 7 mois de marge, le déménagement (D) de 6, la rénovation de l'atelier (G) et la formation (L) d'un seul mois. Les marges libres égalent ici les marges totales : un retard de D, G, I ou L, dans la limite de sa marge, ne gêne aucune autre tâche.

*Échéances et déménagement (2.1-04).* Jalons au plus tôt : études terminées le 31 octobre 2027 (date 7), marchés signés le 31 janvier 2028 (date 10), gros œuvre achevé le 30 novembre 2028 (date 20), **réception le 31 mars 2029** (date 24), **mise en service le 31 juillet 2029** (date 28). La réception précède d'**un mois** la limite du 30 avril 2029 qui conditionne le solde de la Région ; la mise en service précède d'**un mois** la limite du 31 août 2029. Les deux échéances sont tenues, mais un mois de retard sur l'une des huit tâches critiques suffit à consommer chacune de ces marges ; le gros œuvre (7 mois) et le désamiantage, confiés à des entreprises extérieures, en sont les maillons les plus exposés.

Au plus tôt, le déménagement occuperait juin et juillet 2027 : la halle fermerait dès le 1er juin 2027, soit **six mois plus tôt que nécessaire**, alors que le désamiantage ne peut pas commencer avant février 2028. Ses 6 mois de marge permettent de le programmer plus tard et de garder la halle ouverte pour les travaux pratiques de l'automne 2027, les essais de l'unité de recherche et les fabrications des entreprises partenaires (une partie des ventes de la halle). Au plus tard (décembre 2027 et janvier 2028), la tâche devient critique ; un début en novembre 2027 garde un mois de sécurité. Conclusion : le calendrier tient les deux échéances avec un mois de marge chacune ; il faut décaler le déménagement et surveiller le chemin critique dès les études.

**Calculs détaillés**

| Chemin | Durée (mois) | Écart à la durée du projet |
|---|---:|---:|
| A-B-C-E-F-H-J-K | 28 | 0 (critique) |
| A-B-C-E-G-H-J-K | 27 | 1 |
| A-B-C-E-F-H-J-L | 27 | 1 |
| A-D-E-F-H-J-K | 22 | 6 |
| A-B-I-J-K | 21 | 7 |

Contrôle : la marge totale d'une tâche est l'écart entre la durée du projet et le plus long chemin qui passe par elle (G et L : 28 − 27 = 1 ; D : 28 − 22 = 6 ; I : 28 − 21 = 7).

**Réponses tolérées**
- Mois numérotés de 1 à 28 (A en mois 1 et 2, K en mois 27 et 28) au lieu des dates à partir de 0, si l'écriture est cohérente.
- Toute période de déménagement comprise entre sa date au plus tôt et sa date au plus tard, si elle est justifiée par l'arbitrage entre l'activité de la halle et la marge gardée.

**Erreurs fréquentes**
- `JUR-T10` — Oublier une antériorité multiple (E après C **et** D ; H après F **et** G ; J après H **et** I) et trouver un autre chemin critique ; calculer les dates au plus tard sans repartir de la fin du projet ; confondre marge totale et marge libre.
- `JUR-T07` — Dessiner un Gantt sans dates au plus tard ni marges, ou conclure sans confronter la réception et la mise en service aux deux échéances.
- `JUR-T02` — Laisser le déménagement à sa date au plus tôt sans voir qu'il ferme la halle six mois plus tôt que nécessaire.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-801 : « construire des diagrammes à partir de données brutes (textes) » ; Gantt, marges, jalons, chemin critique ; triptyque qualité, coûts, délais) | ordonnancement | [V] | F05 § 0, § 4 |
| `ue3/00_LISEZMOI.md`, convention d'ordonnancement ; marge libre : formule de cours | dates, marges | [V] ; [S] marge libre | F05 § 1 |
| Diagramme de Gantt (Henry L. Gantt, années 1910) | lecture calendaire | [V] programme ; [S] origine | F13 § 8 |

---

### 2.2 Établir le budget du projet par trimestre et son plan de financement, repérer le besoin de trésorerie (2 pts)

**Compétences visées :**
- `2.2.a` — Concevoir le plan de financement d'un projet (budget du projet : coûts par tâche et par période, ressources, jalons)
- `3.1.b` — Élaborer des documents prévisionnels (budget de trésorerie)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Concepts présentés (budget du projet, courbe en S, plan de financement) ; coût par tâche : coût mensuel × durée, ou quantité × coût unitaire pour D (160 × 0,25 + 40 = **80 k€**), K (40 × 1 + 40 = **80 k€**) et L (15 × 4 = **60 k€**) ; budget total **9 710 k€** | 0,5 |
| 2.2-02 | Budget par trimestre aux dates au plus tôt : 190 ; 310 ; 610 ; 1 340 ; 2 320 ; 2 430 ; 1 350 ; 900 ; 220 ; 40 k€ ; budget cumulé (courbe en S) : 190 ; 500 ; 1 110 ; 2 450 ; 4 770 ; 7 200 ; 8 550 ; 9 450 ; 9 670 ; 9 710 k€, soit 1,96 % ; 5,15 % ; 11,43 % ; 25,23 % ; 49,12 % ; 74,15 % ; 88,05 % ; 97,32 % ; 99,59 % ; 100 % ; lecture : près de la moitié du budget (48,92 %) aux T5 et T6 | 0,5 |
| 2.2-03 | Plan de financement : ressources placées au trimestre de leur jalon (Région 1 200 au T3, 1 600 au T7, 1 200 au T8 ; État 800 au T4 et au T8 ; mécénat 300 aux T1, T5, T9 ; réserves 1 200 aux T1 et T5) ; soldes : 1 310 ; −310 ; 590 ; −540 ; −820 ; −2 430 ; 250 ; 1 100 ; 80 ; −40 ; trésorerie de fin de trimestre : 2 210 ; 1 900 ; 2 490 ; 1 950 ; 1 130 ; **−1 300** ; **−1 050** ; 50 ; 130 ; **90 k€** | 0,5 |
| 2.2-04 | Trésorerie négative aux **T6** (juillet à septembre 2028) et **T7** (octobre à décembre 2028) ; **besoin maximal 1 300 k€** à la fin du T6 ; couverture par l'avance de la trésorerie de l'Institut (2 000 k€ au plus : 700 k€ de marge), remboursée au T8 grâce aux versements de la réception ; lecture : le remboursement dépend de la réception au plus tard en mars ou avril 2029, et l'excédent final de 90 k€ (moins de 1 % du budget) ne laisse aucune place à un aléa | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **budget du projet par tâche et par période**, qui répartit le coût de chaque tâche sur ses mois puis les regroupe par trimestre, et sa **courbe en S** (budget cumulé) ; puis le **plan de financement** du projet, tableau trimestriel des ressources (versements des financeurs) et des emplois (coûts décaissés), dont la trésorerie cumulée révèle le besoin à financer. Le programme range le plan de financement du projet sous son budget : c'est la déclinaison financière du calendrier de la question 2.1.
- Alternatives acceptées : budget établi mois par mois, puis regroupé par trimestre ; tableau présenté tâches en colonnes et trimestres en lignes ; plan de financement présenté en trésorerie de début et de fin de trimestre ; courbe en S tracée plutôt que tabulée, si les valeurs cumulées sont lisibles.

**Conventions rappelées** (annexes 2.2, 2.3 et 2.5)

- Coût d'une tâche réparti uniformément sur ses mois ; coût d'une tâche dans un trimestre = coût mensuel × nombre de ses mois compris dans le trimestre ; trimestres civils T1 (avril à juin 2027) à T10 (juillet à septembre 2029) ; heures des agents hors budget.
- Versement encaissé à la date de son jalon, ou à la date fixée, et compté dans le trimestre qui la contient ; trésorerie de fin = trésorerie de début + ressources − emplois ; trésorerie initiale 900 k€ ; montants en k€ entiers, pourcentages à deux décimales.

**Réponse attendue**

*Concepts (2.2-01).* Le **budget du projet** chiffre le coût de chaque tâche et le répartit dans le temps selon l'ordonnancement retenu ; son cumul, la **courbe en S**, montre que les dépenses sont faibles pendant les études, fortes pendant le chantier, faibles à nouveau pendant la mise en service. Il servira de référence pour suivre l'avancement. Le **plan de financement** rapproche, période par période, les ressources et les emplois du projet : la trésorerie cumulée du projet montre si les versements des financeurs arrivent à temps.

*Coûts par tâche.* A : 30 × 2 = 60 ; B : 90 × 5 = 450 ; C : 20 × 3 = 60 ; D : 160 h × 0,25 k€ + 40 = 80 ; E : 300 × 3 = 900 ; F : 400 × 7 = 2 800 ; G : 250 × 6 = 1 500 ; H : 300 × 4 = 1 200 ; I : 2 400 ; J : 60 × 2 = 120 ; K : 40 × 1 + 40 = 80 ; L : 15 × 4 = 60. **Budget total : 9 710 k€.**

*Budget par trimestre, dates au plus tôt (2.2-02)* (k€)

| Tâche (mois occupés) | Coût | Coût mensuel | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A (1-2) | 60 | 30 | 60 | | | | | | | | | |
| B (3-7) | 450 | 90 | 90 | 270 | 90 | | | | | | | |
| C (8-10) | 60 | 20 | | | 40 | 20 | | | | | | |
| D (3-4) | 80 | 40 | 40 | 40 | | | | | | | | |
| E (11-13) | 900 | 300 | | | | 600 | 300 | | | | | |
| F (14-20) | 2 800 | 400 | | | | | 800 | 1 200 | 800 | | | |
| G (14-19) | 1 500 | 250 | | | | | 500 | 750 | 250 | | | |
| H (21-24) | 1 200 | 300 | | | | | | | 300 | 900 | | |
| I (8-17) | 2 400 | 240 | | | 480 | 720 | 720 | 480 | | | | |
| J (25-26) | 120 | 60 | | | | | | | | | 120 | |
| K (27-28) | 80 | 40 | | | | | | | | | 40 | 40 |
| L (27) | 60 | 60 | | | | | | | | | 60 | |
| **Total du trimestre** | **9 710** | | **190** | **310** | **610** | **1 340** | **2 320** | **2 430** | **1 350** | **900** | **220** | **40** |
| Budget cumulé | | | 190 | 500 | 1 110 | 2 450 | 4 770 | 7 200 | 8 550 | 9 450 | 9 670 | 9 710 |
| Budget cumulé en % | | | 1,96 % | 5,15 % | 11,43 % | 25,23 % | 49,12 % | 74,15 % | 88,05 % | 97,32 % | 99,59 % | 100,00 % |

La courbe en S est très marquée : 11,43 % du budget au cours des trois premiers trimestres, puis **4 750 k€ (48,92 %) aux seuls T5 et T6**, quand le gros œuvre, la rénovation et la fabrication des équipements se superposent.

*Plan de financement trimestriel (2.2-03)* (k€)

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Région | | | 1 200 | | | | 1 600 | 1 200 | | |
| État | | | | 800 | | | | 800 | | |
| Mécénat | 300 | | | | 300 | | | | 300 | |
| Réserves de l'Institut | 1 200 | | | | 1 200 | | | | | |
| **Ressources** | **1 500** | **0** | **1 200** | **800** | **1 500** | **0** | **1 600** | **2 000** | **300** | **0** |
| **Emplois** (coûts du projet) | 190 | 310 | 610 | 1 340 | 2 320 | 2 430 | 1 350 | 900 | 220 | 40 |
| Solde du trimestre | 1 310 | −310 | 590 | −540 | −820 | −2 430 | 250 | 1 100 | 80 | −40 |
| Trésorerie de début | 900 | 2 210 | 1 900 | 2 490 | 1 950 | 1 130 | −1 300 | −1 050 | 50 | 130 |
| **Trésorerie de fin** | 2 210 | 1 900 | 2 490 | 1 950 | 1 130 | **−1 300** | **−1 050** | 50 | 130 | **90** |

Jalons placés : fin des études le 31 octobre 2027 (T3) ; marchés signés le 31 janvier 2028 (T4) ; fin du gros œuvre le 30 novembre 2028 (T7) ; réception le 31 mars 2029 (T8). Contrôle : 900 + 8 900 de ressources − 9 710 d'emplois = 90 k€.

*Besoin et couverture (2.2-04).* La trésorerie du projet devient **négative aux T6 et T7** : le chantier bat son plein alors que la deuxième tranche de la Région n'arrive qu'à la fin du gros œuvre et que le solde de la Région et la seconde moitié de l'État n'arrivent qu'à la réception. Le **besoin maximal est de 1 300 k€ à la fin du T6** (septembre 2028). L'avance de la trésorerie de l'Institut (2 000 k€ au plus) le couvre avec 700 k€ de marge ; elle est remboursée au T8, quand la réception déclenche 2 000 k€ de versements, bien avant la limite du 31 décembre 2029. Deux fragilités : le remboursement de l'avance repose sur une réception à temps, qui n'a qu'un mois de marge ; et le projet ne dégage que **90 k€** d'excédent final, moins de 1 % du budget, sans réserve pour aléas. Conclusion : le projet est financé, mais il n'a pas de marge financière, comme il n'a guère de marge de délai.

**Calculs détaillés et lectures valorisées**

- Réordonnancement possible : commander les équipements neufs à leur date au plus tard (fabrication de juin 2028 à mars 2029, mois 15 à 24) reporte 1 440 k€ de décaissements après septembre 2028 et ramène le besoin maximal à **330 k€** (fin du T7), au prix de la marge de I (7 mois), qui deviendrait nulle.
- Limite du plan trimestriel : mois par mois, la trésorerie du projet descend à **−1 950 k€ fin octobre 2028**. Le versement de 1 600 k€ de la Région n'arrive que le 30 novembre, à la fin du gros œuvre, alors que les 400 k€ de novembre sont décaissés au cours du mois : juste avant ce versement, la trésorerie atteint **−2 350 k€**, au-delà du plafond de l'avance (2 000 k€). Commander les équipements à leur date au plus tard ramène ce creux à −1 390 k€. Un candidat qui relève ce dépassement et propose d'y parer est valorisé.

**Réponses tolérées**
- Budget mensuel complet, puis regroupé par trimestre.
- Plan noté en cohérence si un versement est mal rattaché à son trimestre (une erreur n'est sanctionnée qu'une fois).

**Erreurs fréquentes**
- `JUR-P02` — Mal appliquer les bases de coût de l'annexe 2.2 (oublier les caisses de D, compter 40 journées à 1 000 € comme 40 k€ par mois) ou répartir le coût d'une tâche sur ses trimestres au lieu de ses mois (I à 2 400 / 4 trimestres).
- `JUR-T10` — Placer les ressources à des dates sans rapport avec les jalons calculés à la question 2.1, ou oublier la trésorerie initiale.
- `JUR-T03` — Calculer le plan sans repérer les trimestres négatifs, le besoin maximal et la façon de le couvrir.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 791-794 : plan de financement (budget) du projet) ; guide p. 121 | budget par tâche et par période, plan de financement | [V] | F05 § 0, § 3 |
| `ue3/00_LISEZMOI.md`, convention « budget d'un projet » ; courbe en S | répartition uniforme, cumul | [V] | F05 § 1, § 5 |
| Programme UE 3, partie 3.1 (l. 872-873 : budgets financiers, budget de trésorerie) | trésorerie cumulée | [V] | F10 § 2, § 4 |

---

### 2.3 Analyser l'effet des retards de mars 2027 et la proposition de désamiantage en deux zones, proposer des actions correctives (1,5 pt)

**Compétences visées :**
- `2.2.d` — Analyser les résultats obtenus (risques du projet, actions correctives)
- `3.1.d` — Interpréter les résultats obtenus (évolution de la trésorerie prévisionnelle)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Désamiantage seul : E est **critique**, ses 2 mois de plus allongent le projet à **30 mois** ; réception le 31 mai 2029, un mois après le 30 avril : **solde de la Région (1 200 k€) perdu** ; mise en service le 30 septembre 2029, **après la rentrée** ; surcoût 600 k€. Équipements seuls : I n'est **pas critique**, ses 4 mois de plus sont absorbés par ses 7 mois de marge, qui tombent à 3 ; aucun effet sur la durée. Ensemble : 30 mois ; trésorerie finale **90 − 600 − 1 200 = −1 710 k€** | 0,5 |
| 2.3-02 | Désamiantage en deux zones : chemin critique A-B-C-E1-E2-G-H-J-K, durée **29 mois** ; réception le **30 avril 2029** et mise en service le **31 août 2029**, les deux échéances tenues **sans aucune marge** ; budget 10 350 k€ ; trésorerie finale **90 − 600 − 40 = −550 k€** au lieu de −1 710 : 40 k€ dépensés sauvent 1 200 k€ de subvention ; il reste 550 k€ à financer | 0,5 |
| 2.3-03 | Risques au regard de la qualité (coactivité sur un chantier amianté, essais à ne pas raccourcir), des coûts (640 k€ de plus, besoin non financé, avance plafonnée) et des délais (aucune marge, I réduite à 4 mois de marge) ; actions correctives hiérarchisées : adopter les deux zones, suivre le chemin critique chaque mois, trouver 550 k€ de ressources durables ou réduire le périmètre, préparer la solution transitoire des travaux pratiques, ne pas comprimer les essais | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outils retenus : le **réseau de la question 2.1 recalculé** avec les nouvelles durées, qui montre qu'un retard ne touche la durée du projet que s'il dépasse la marge totale de la tâche, puis le **plan de financement**, qui traduit le décalage des jalons en décalage ou en perte de ressources ; enfin une lecture des **risques du projet** selon le triptyque qualité, coûts, délais, débouchant sur des actions correctives.
- Alternatives acceptées : raisonnement par les marges sans recalculer tout le réseau (« E est critique : +2 mois sur le projet ; I a 7 mois de marge : +4 mois absorbés »), si les dates des deux échéances sont données ; effet sur la trésorerie présenté par différence avec le plan initial.

**Conventions rappelées** (annexes 2.3 à 2.5)

- Désamiantage : 5 mois au lieu de 3, à 300 k€ par mois ; équipements : 14 mois au lieu de 10 (4 mois d'attente), 2 400 k€ payés pendant les 10 mois de fabrication ; deux zones : E1 (3 mois) puis E2 (2 mois), F après E1, G après E2, 40 k€ payés en février 2028.
- Solde de la Région (30 % de 4 000 k€) versé seulement si la réception intervient au plus tard le 30 avril 2029 (date 25) ; avance de l'Institut de 2 000 k€ au plus, remboursée au plus tard le 31 décembre 2029.

**Réponse attendue**

*Effet des retards (2.3-01).* Un retard sur une tâche **critique** retarde le projet d'autant ; un retard sur une tâche **non critique** est absorbé tant qu'il ne dépasse pas sa marge totale, mais il consomme cette marge.

| | Plan initial | Désamiantage seul | Équipements seuls | Les deux, sans mesure | Les deux, deux zones |
|---|---:|---:|---:|---:|---:|
| Durée du projet (mois) | 28 | 30 | 28 | 30 | 29 |
| Réception des travaux | 31 mars 2029 | 31 mai 2029 | 31 mars 2029 | 31 mai 2029 | 30 avril 2029 |
| Marge (+) ou retard (−) sur le 30 avril 2029 | +1 | −1 | +1 | −1 | 0 |
| Mise en service | 31 juillet 2029 | 30 septembre 2029 | 31 juillet 2029 | 30 septembre 2029 | 31 août 2029 |
| Marge (+) ou retard (−) sur le 31 août 2029 | +1 | −1 | +1 | −1 | 0 |
| Marge totale de I (mois) | 7 | 9 | 3 | 5 | 4 |
| Solde de la Région (1 200 k€) | versé | perdu | versé | perdu | versé |
| Budget (k€) | 9 710 | 10 310 | 9 710 | 10 310 | 10 350 |
| Trésorerie du projet à la fin (k€) | 90 | −1 710 | 90 | −1 710 | −550 |

Le désamiantage est sur le chemin critique : ses deux mois supplémentaires reportent la réception au 31 mai 2029, ce qui **fait perdre 1 200 k€** de subvention, et la mise en service au 30 septembre 2029, ce qui prive les élèves de la halle au premier mois de l'année. Le retard des équipements, lui, ne coûte rien en durée ; il réduit la marge de I à 3 mois (5 mois avec le retard du désamiantage, qui repousse l'installation), et il décale même les paiements, ce qui allège la trésorerie au milieu du projet. Sans mesure, le projet finit avec **−1 710 k€** : 600 k€ de surcoût et 1 200 k€ de subvention perdue, que ni le prélèvement plafonné ni l'avance (à rembourser fin 2029) ne peuvent absorber.

*Désamiantage en deux zones (2.3-02).* Le gros œuvre de l'extension commence dès la fin de E1 (date 13) au lieu d'attendre la fin du désamiantage de l'atelier : c'est un **recouvrement** de tâches. Le chemin critique devient A → B → C → E1 → E2 → G → H → J → K (2 + 5 + 3 + 3 + 2 + 6 + 4 + 2 + 2 = **29 mois**) ; F garde 1 mois de marge, I 4 mois. La réception tombe le **30 avril 2029**, le jour même de la limite, et la mise en service le **31 août 2029**, juste avant la rentrée. Pour 40 k€, la mesure sauve 1 200 k€ de subvention : la trésorerie finale passe de −1 710 à **−550 k€** (économie nette 1 160 k€). Mais le projet n'a **plus aucune marge** sur ses deux échéances, et il reste 550 k€ à financer durablement.

*Risques et actions correctives (2.3-03).*
- **Délais** : aucune marge sur les deux échéances ; tout nouveau retard du désamiantage ou des réseaux fait perdre le solde de la Région ; la fabrication des équipements ne garde que 4 mois de marge chez un fournisseur saturé.
- **Coûts** : 640 k€ de plus (+6,59 % du budget), un projet sans réserve pour aléas, 550 k€ sans financement alors que le prélèvement sur les réserves est plafonné et que l'Institut sort d'un déficit de 0,3 M€ ; l'avance ne peut pas servir de ressource durable. Lecture valorisée : avec les deux zones, la réception d'avril 2029 repousse 2 000 k€ de versements au T9 et la trésorerie de fin de T8 (−2 290 k€) dépasse le plafond de l'avance ; 550 k€ trouvés dès 2027 la ramènent à −1 740 k€.
- **Qualité** : deux entreprises en même temps sur un chantier amianté pendant deux mois (sécurité des intervenants, risque de pollution de la zone de l'extension) ; tentation de comprimer les essais pour rattraper un retard, alors qu'une ligne de pasteurisation mal réglée est un risque sanitaire ; travaux pratiques perdus si la rentrée glisse.
- **Actions correctives**, par ordre de priorité : (1) **adopter le désamiantage en deux zones**, avec un plan de coactivité et des contrôles d'air entre les zones ; (2) **suivre le chemin critique chaque mois** (E1, E2, G, H) et anticiper les commandes de I ; (3) **trouver 550 k€ de ressources durables** : mécénat complémentaire des entreprises qui utiliseront la halle, ou report d'un équipement neuf non indispensable à la rentrée (réduction du périmètre) ; un relèvement du prélèvement irait contre le plafond fixé par les instances et le refus du comité de direction ; (4) **préparer la solution transitoire** des travaux pratiques chez l'entreprise partenaire (25 k€ par mois) comme parade si la mise en service glissait : un mois de retard sur la rentrée coûte bien moins qu'un mois de retard sur la réception ; (5) **ne pas raccourcir les essais** (qualité et sécurité sanitaire avant le délai).

**Calculs détaillés et lectures valorisées**

- Avec les deux zones, la réception d'avril 2029 tombe au T9 : les 2 000 k€ qu'elle déclenche quittent le T8. Par différence avec le plan initial, la trésorerie de fin de T8 vaut 50 − 2 000 − (9 790 − 9 450) = **−2 290 k€** : elle dépasse de **290 k€** le plafond de l'avance. Leviers : commander les équipements 4 mois plus tard, dans leur marge (−2 050 k€) ; obtenir que les mécènes versent en janvier 2029 la tranche d'avril 2029 (−1 990 k€) ; les deux ensemble ramènent le besoin à **1 750 k€**, sous le plafond.
- Emplois trimestriels avec les deux zones (k€) : 190 ; 310 ; 130 ; 900 ; 2 420 ; 2 670 ; 2 270 ; 900 ; 420 ; 140 ; trésorerie de fin : 2 210 ; 1 900 ; 2 970 ; 2 870 ; 1 950 ; −720 ; −1 390 ; −2 290 ; −410 ; −550.

**Réponses tolérées**
- Effet sur la trésorerie présenté par différence (surcoût, subvention perdue, coût de la mesure) sans refaire tout le plan.
- Autre ordre de priorité des actions, ou autre mesure de financement, si elle est chiffrée ou argumentée et respecte le plafond du prélèvement et de l'avance.

**Erreurs fréquentes**
- `JUR-T10` — Ajouter les deux retards (2 + 4 = 6 mois) sans tenir compte de la marge de I, ou conclure que le retard des équipements retarde le projet.
- `JUR-G02` — Constater le retard sans en tirer les conséquences sur la subvention et la trésorerie, ni proposer d'action corrective.
- `JUR-T05` — Traiter le délai, le coût et la qualité séparément, sans arbitrage (par exemple raccourcir les essais pour tenir la rentrée).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 794-796 : revues d'avancement ; triptyque qualité, coûts, délais ; risques du projet) ; guide p. 121 | retard, risques, actions correctives | [V] | F05 § 2, § 6 |
| Guide p. 125 et 146-147 (interpréter l'évolution de la trésorerie prévisionnelle) | effet sur la trésorerie du projet | [V] | F10 § 2 |

---

### 2.4 Note au comité de pilotage du projet (20 lignes au maximum) (1,5 pt)

**Compétence visée :**
- `2.2.e` — Produire une synthèse rédigée et structurée concernant le pilotage du projet (reporting au comité de pilotage : avancement, dérives, décisions proposées)

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui résume les calculs sans prise de position, ou qui dépasse nettement les 20 lignes |
| 1 | Calendrier, chemin critique, budget et financement présentés avec leurs chiffres clés, mais sans effet chiffré du diagnostic de mars 2027 ou sans décisions proposées au comité |
| 1,5 | Six critères satisfaits : note structurée (objet, calendrier, budget et financement, effet du diagnostic, décisions, conclusion) ; chiffres clés repris sans recalcul (28 mois, deux marges d'un mois, 9 710 k€, besoin de 1 300 k€ couvert par l'avance, 30 mois et 1 200 k€ perdus sans mesure, 29 mois et −550 k€ avec les deux zones) ; décisions hiérarchisées et argumentées ; 20 lignes au maximum |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **reporting de projet** au comité de pilotage, organisée selon le triptyque **qualité, coûts, délais** : situation, effet de l'événement, décisions demandées, suivi.
- Alternatives acceptées : présentation par feux (vert, orange, rouge) sur les axes qualité, coûts et délais, si les phrases de liaison et la conclusion existent ; autre combinaison de décisions de financement, si elle couvre les 550 k€ et respecte les plafonds.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

**Objet : projet « Halle 2029 », calendrier, financement et diagnostic de mars 2027.**

**1. Calendrier.** Le projet dure 28 mois : réception le 31 mars 2029, mise en service le 31 juillet 2029, un mois avant chacune des deux échéances. Huit tâches sont critiques, du programme aux essais ; le déménagement, qui a 6 mois de marge, sera programmé fin 2027 pour garder la halle ouverte à l'automne.

**2. Budget et financement.** Budget de 9 710 k€, dont près de la moitié aux deux trimestres de 2028 où le chantier culmine. Les ressources (8 900 k€ et 900 k€ de trésorerie initiale) couvrent le budget avec 90 k€ d'excédent ; le besoin de 1 300 k€ de septembre 2028 est couvert par l'avance de l'Institut.

**3. Diagnostic de mars 2027.** Le désamiantage, critique, dure 2 mois de plus : sans mesure, le projet passe à 30 mois, la rentrée est manquée et le solde de la Région (1 200 k€) perdu ; trésorerie finale −1 710 k€. Le retard des équipements est absorbé par leur marge.

**4. Décisions proposées.** (1) Désamianter en deux zones (40 k€) : 29 mois, réception le 30 avril, mise en service le 31 août 2029, subvention préservée. (2) Trouver 550 k€ dès 2027 (mécénat complémentaire ou report d'un équipement), ce qui allège aussi le creux de trésorerie de début 2029. (3) Garder deux mois d'essais. (4) Préparer l'accueil des travaux pratiques chez l'entreprise partenaire en cas de glissement.

**5. Suivi.** Revue mensuelle du chemin critique, revues aux jalons (marchés, fin de E1 et E2, gros œuvre, réception), bilan de fin de projet.

**Conclusion.** Le projet reste tenable pour la rentrée 2029, mais sans marge : il doit être piloté au mois près et son financement complété dès 2027.

*Éléments attendus dans la note.*
- **Lien avec la stratégie.** La halle est la ressource qui distingue l'Institut des écoles concurrentes (travaux pratiques, recherche partenariale, fabrications pour les entreprises) : la rentrée 2029 et le soutien de la Région en dépendent ; c'est pourquoi la subvention de la Région prime sur un coût de 40 k€.
- **Arbitrages entre qualité, coûts et délais.** Dépenser 40 k€ pour sauver 1 200 k€ ; ne pas comprimer les essais pour gagner un mois ; accepter, si besoin, une solution transitoire coûteuse plutôt qu'une mise en service mal préparée.

**Réponses tolérées**
- Décisions de financement différentes, si elles sont chiffrées et compatibles avec les plafonds du prélèvement et de l'avance.
- Calendrier des revues différent, s'il suit les jalons du projet et se termine par un bilan de fin de projet.

**Erreurs fréquentes**
- `JUR-T05` — Traiter le délai et le financement séparément, sans arbitrage entre qualité, coûts et délais.
- `JUR-T06` — Dépasser les 20 lignes ; absence de structure ou de conclusion.
- `JUR-T03` — Résumer les calculs sans décision demandée au comité.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.2 (l. 794 : revues d'avancement ; l. 797-798 : cycle de vie, post-mortem ; l. 806 : tableau de bord du projet et reporting) ; guide p. 121 | note de reporting, revues, bilan de fin de projet | [V] | F05 § 2, § 7 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex90_halle_technologique_ordonnancement_plan_financement/corrige.yaml` : 0 erreur, 0 avertissement ; ordonnancements (initial, désamiantage seul, équipements seuls, les deux sans mesure, deux zones), budgets mensuels contrôlés à la fin de chaque trimestre et plans de financement trimestriels recalculés ; échéances, effets sur la subvention et la trésorerie finale, lectures valorisées (creux mensuel, équipements au plus tard, trésorerie de fin de T8 avec deux zones) : calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-1613/chiffres.py`, assertions comprises) ; barème partiel sur 7 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 31 respectées : halle de 1994, rentrée de septembre 2029, soutien de la Région, déficit de 0,3 M€ en 2026, deuxième axe du plan ; présentation commune reprise mot pour mot.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; aucun outil prescrit dans l'énoncé ; chaque question présente le concept, l'applique au cas, conclut ; synthèse bornée (2.4, 20 lignes au maximum).
- [x] Entités et personnes fictives (Institut ORVÉLIANE, Brévignac, M. Bastien COURTEVAL, M. Paul ESTIVAREL, Mme Hélène MARTAVEZ ; Région, mécènes, entreprises et fournisseurs non nommés) ; attribution limitée à F13 (Gantt) ; aucune règle réelle de la commande publique, de l'urbanisme, du désamiantage, des subventions ou de la comptabilité publique : délais, conditions de versement et montants sont des faits du cas ; ni accélération au moindre coût, ni valeur acquise, ni actualisation ou critère de choix d'investissement, ni TVA.
