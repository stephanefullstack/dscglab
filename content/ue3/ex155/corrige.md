# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 155 — Dossier 1 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F04 pilotage des processus de production (§ 5, goulots d'étranglement et facteur rare ; § 8, coûts pertinents et coûts irrécupérables ; § 9, qualité, dysfonctionnements et cartographie des processus ; § 10, pièges), F03 organisation et frontières (§ 2, théorie des coûts de transaction ; § 3, politiques de gestion du périmètre et gabarit d'argumentation), F13 registre des auteurs (§ 4 et § 8) (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (Pareto des défauts par heures de vernissage et par nombre, recalculés ; coût pertinent des trois solutions, recalculé ; charge des ateliers, valeur d'une heure de vernissage, capacité récupérable et comparaisons par heure : calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Cartographie du processus ; charge et taux de charge des trois ateliers en 2029, déficit du vernissage ; rôle du goulot et valeur d'une heure de vernissage perdue | `2.1.a` Analyser la situation de gestion ; `2.1.d` Évaluer les résultats obtenus | 1,5 |
| 1.2 Classement des défauts de vernissage par heures de goulot consommées, causes du défaut principal, capacité récupérable en 2029 | `2.1.b` Sélectionner des outils de gestion adaptés au contexte | 1,5 |
| 1.3 Caractérisation des trois solutions (externalisation, maintien en interne, coopération), coût pertinent de chacune contre la marge perdue, évaluation au regard du contexte | `1.4.c` Distinguer les choix de politique de gestion du périmètre de l'entité ; `1.4.d` Évaluer ces choix au regard du contexte étudié | 1,5 |
| 1.4 Choix argumenté de la frontière de l'opération de vernissage, conséquences pour le contrôle de gestion, actions sur le processus | `1.4.e` Argumenter des décisions relatives à la gestion du périmètre ; `2.1.e` Élaborer des préconisations en matière de gestion des processus de production | 1 |
| 1.5 Note au directeur industriel et à la directrice administrative et financière (20 lignes au maximum) | `2.1.f` Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production ; `1.4.i` Produire une synthèse rédigée et structurée concernant les choix en matière de gestion du périmètre | 1,5 |
| **Dossier 1 – Lever le goulot du vernissage : charge des ateliers, défauts de vernissage et choix entre faire, faire faire et coopérer** | | **7** |

---

## DOSSIER 1 – LEVER LE GOULOT DU VERNISSAGE : CHARGE DES ATELIERS, DÉFAUTS DE VERNISSAGE ET CHOIX ENTRE FAIRE, FAIRE FAIRE ET COOPÉRER (7 points)

### 1.1 Processus de production, charge des ateliers et goulot d'étranglement (1,5 pt)

**Compétences visées :**
- `2.1.a` — Analyser la situation de gestion (cartographie du processus de production : étapes, acteurs, flux, points de contrôle)
- `2.1.d` — Évaluer les résultats obtenus (gestion des goulots d'étranglement : charge, taux de charge, déficit, valeur d'une heure de goulot)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 1.1-01 | Cartographie présentée comme un outil de représentation du processus, puis construite : sept étapes dans l'ordre, acteur de chaque étape (magasin et méthodes ; opérateurs de ligne ; poste de reprise ; opérateurs de vernissage ; contrôleur qualité ; techniciens de test ; logistique), **deux flux** (cartes vernies : 520 000 en 2029 ; cartes non vernies : médicales et une carte d'énergie sur deux, directement du contrôle optique au test), **points de contrôle** (réception, contrôle optique, contrôle du vernis, test) et **boucles de reprise** (reprise des soudures, retouche de vernissage qui revient dans l'atelier), stock d'attente devant le vernissage | 0,5 |
| 1.1-02 | Charges 2029 : pose **14 850 h** (5 400 + 2 600 + 5 250 + 1 600), taux **82,50 %** ; vernissage **6 000 h** hors retouches (1 800 + 2 600 + 1 600) + **750 h** de retouches = **6 750 h**, taux **107,14 %** ; test **15 000 h** (3 600 + 3 900 + 6 300 + 1 200), taux **93,75 %** ; **déficit du vernissage : 450 h** | 0,5 |
| 1.1-03 | Le vernissage est le **goulot d'étranglement** (seul atelier au-delà de 100 %, déjà à 100 % en 2028) : il fixe le débit de l'usine ; 450 h = **30 000 cartes agricoles** (54 s par carte, retouches comprises) non livrées, alors que la pose (3 150 h) et le test (1 000 h) gardent de la capacité inemployée ; une heure perdue au vernissage coûte **1 600 €** de marge (24 € / 0,015 h), une heure perdue à la pose ou au test ne coûte rien tant que ces ateliers ne sont pas saturés ; application aux arrêts (maintenance 48 h, pauses 230 h) ; le test, à 93,75 %, est le prochain goulot | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Représentation : une **cartographie du processus** (logigramme ou schéma en couloirs par acteur), qui fait apparaître les étapes, les acteurs, les flux et les contrôles. Elle situe le goulot dans le flux et montre où naissent les retouches.
- Calcul : la **charge** de chaque atelier (heures nécessaires pour servir la demande) comparée à sa **capacité** (heures disponibles). Le taux de charge le plus élevé, au-delà de 100 %, désigne le goulot d'étranglement.
- Alternative acceptée : une représentation sous forme de tableau (étape, acteur, entrée, sortie, contrôle), si les deux flux et les boucles de reprise y figurent.
- Alternative acceptée : des charges exprimées en minutes ou en cartes par heure, si les taux de charge sont justes.
- Non accepté : un programme de production qui choisirait les familles de cartes à servir selon leur marge par heure de goulot : l'annexe 1.4 indique quelles cartes ne seraient pas livrées, et le dossier demande d'identifier et de lever le goulot, pas d'optimiser la production sous contrainte.

**Conventions rappelées** (annexes 1.1 et 1.5)

- Charge = Σ cartes × temps unitaire (secondes) / 3 600 ; retouches de vernissage = 12,5 % des heures de vernissage hors retouches ; taux de charge = charge / capacité ; déficit = charge − capacité.
- Valeur d'une heure de vernissage = marge sur coûts variables d'une carte agricole / temps de vernissage de cette carte, retouches comprises.

**Réponse attendue**

*Concepts.* La **cartographie des processus** représente l'enchaînement des activités qui transforment des entrées en sorties, avec les acteurs, les flux et les contrôles ; elle sert à comprendre le processus et à repérer ses points de blocage et ses sources de non-qualité. Un **goulot d'étranglement** est la ressource dont la capacité est inférieure à la charge que la demande lui impose : il fixe le débit de tout le processus. Une heure perdue au goulot est une heure perdue pour toute l'usine ; une heure gagnée ailleurs ne sert à rien.

*Cartographie (1.1-01).*

| Étape | Acteur | Entrée → sortie | Contrôle et boucle |
|---|---|---|---|
| 1. Réception et préparation | magasin (logistique) ; méthodes (programmes, instructions) | composants et circuits nus → lot complet par ordre de fabrication | contrôle des quantités et des références à réception |
| 2. Pose automatique (trois lignes) | opérateurs de ligne | lot → carte assemblée (crème à braser, placement, refusion) | — |
| 3. Contrôle optique | caméra en fin de ligne ; poste de reprise | carte assemblée → carte acceptée | **point de contrôle** ; boucle : reprise des soudures puis nouveau contrôle |
| 4. Vernissage et séchage | opérateurs de vernissage (nettoyage, masquage, démasquage), machine, four | carte à protéger → carte vernie | stock d'attente en amont (environ quatre jours) |
| 5. Contrôle du vernis | contrôleur du service qualité | carte vernie → carte conforme | **point de contrôle** ; boucle : retouche **dans l'atelier de vernissage**, puis nouveau contrôle |
| 6. Test | techniciens de test (bancs) | carte → carte testée | **point de contrôle** ; reprise ou rebut |
| 7. Conditionnement et expédition | logistique | carte testée → livraison au client | — |

Deux flux traversent l'usine : les **cartes vernies** (ferroviaires, agricoles, une carte d'énergie sur deux : 270 000 + 130 000 + 120 000 = 520 000 cartes en 2029) passent par les étapes 4 et 5 ; les **cartes non vernies** (médicales et autres cartes d'énergie : 480 000) vont du contrôle optique au test. Les retouches reviennent dans l'atelier de vernissage : elles consomment la ressource la plus rare.

*Charge des ateliers en 2029 (1.1-02).*

| Famille | Cartes 2029 | Pose (h) | Cartes vernies | Vernissage hors retouches (h) | Test (h) |
|---|---:|---:|---:|---:|---:|
| Énergie | 540 000 | 540 000 × 36 / 3 600 = 5 400 | 270 000 | 270 000 × 24 / 3 600 = 1 800 | 540 000 × 24 / 3 600 = 3 600 |
| Ferroviaire | 130 000 | 2 600 | 130 000 | 2 600 | 3 900 |
| Médical | 210 000 | 5 250 | — | — | 6 300 |
| Machinisme agricole | 120 000 | 1 600 | 120 000 | 1 600 | 1 200 |
| **Total** | 1 000 000 | **14 850** | 520 000 | **6 000** | **15 000** |

| Atelier | Charge 2029 (h) | Capacité (h) | Taux de charge | Écart (h) |
|---|---:|---:|---:|---:|
| Pose | 14 850 | 18 000 | **82,50 %** | 3 150 inemployées |
| Vernissage | 6 000 + 6 000 × 12,5 % = 6 000 + 750 = **6 750** | 6 300 | **107,14 %** | **déficit de 450** |
| Test | 15 000 | 16 000 | **93,75 %** | 1 000 inemployées |

Contrôle sur 2028 : 480 000 cartes vernies demandaient 5 600 h, plus 700 h de retouches (annexe 1.2) : 6 300 h, soit **100,00 %** de la capacité. L'atelier était déjà saturé ; toute la croissance de 2029 bute sur lui.

*Le goulot commande le débit de l'usine (1.1-03).* Une carte d'énergie vernie, ferroviaire ou agricole ne peut être livrée sans passer par le vernissage. Avec 450 h manquantes, l'usine ne peut pas livrer toute la demande, alors que la pose et le test disposent encore de 3 150 h et de 1 000 h : poser plus de cartes ne ferait qu'allonger la file d'attente devant le vernissage. Selon l'annexe 1.4, les cartes non livrées seraient des cartes agricoles. Une carte agricole occupe l'atelier 48 × 1,125 = **54 secondes**, soit 0,015 h, retouches comprises : le déficit représente 450 / 0,015 = **30 000 cartes** (90 000 cartes agricoles seulement seraient vernies sur 120 000).

Une heure de vernissage perdue coûte donc 24 / 0,015 = **1 600 €** de marge sur coûts variables : c'est la valeur d'une heure de goulot tant que la demande dépasse la capacité. Une heure perdue à la pose ou au test ne coûte rien, puisque ces ateliers ont de la capacité inemployée. Les arrêts de la machine prennent alors leur vrai prix : les 48 h de maintenance préventive faite pendant les heures d'ouverture valent 76 800 € de marge, les 230 h d'arrêts pendant les pauses 368 000 €.

Conclusion : le vernissage est le goulot d'étranglement de 2029 ; il manque 450 heures, soit 30 000 cartes agricoles et 720 000 € de marge. Le test, à 93,75 %, sera le prochain goulot : toute solution qui le charge davantage doit être surveillée.

**Réponses tolérées**
- Retouches calculées famille par famille (225 + 325 + 200 = 750 h) : même résultat.
- Valeur d'une heure calculée sans les retouches (24 / (48 / 3 600) = 1 800 €), si le candidat le dit : réponse partielle, la convention demande le temps retouches comprises.
- Cartographie sans le contrôle à réception, si les trois autres contrôles et les deux boucles y figurent.

**Erreurs fréquentes**
- `JUR-T10` — Oublier les retouches dans la charge du vernissage (6 000 h, 95,24 % : pas de goulot), ou appliquer le temps de vernissage à toutes les cartes, médicales comprises.
- `JUR-T03` — Recopier la description de l'annexe 1.1 sans faire apparaître les flux, les contrôles et les boucles de reprise.
- `JUR-T07` — Classer les familles par marge par heure de vernissage pour bâtir un programme de production, au lieu d'identifier le goulot et de chiffrer ce qu'il coûte.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.1 (cartographie de processus ; optimisation des capacités : gestion des goulots d'étranglement) ; guide p. 120 | cartographie, goulot, charge et capacité | [V] | F04 § 0, § 5, § 9 |
| Approche marginale « qui devra servir à l'ensemble de l'UE » (guide p. 120) | valeur d'une heure de goulot en marge sur coûts variables | [V] | F04 § 8 |

---

### 1.2 Défauts de vernissage : classement, causes et capacité récupérable (1,5 pt)

**Compétence visée :**
- `2.1.b` — Sélectionner des outils de gestion adaptés au contexte (diagramme de Pareto et diagramme causes-effets appliqués aux dysfonctionnements du goulot)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 1.2-01 | Outil présenté et critère justifié : **diagramme de Pareto** des défauts classés par **heures de vernissage consommées** par leurs retouches (nombre × minutes / 60), parce que la ressource rare est l'heure de goulot ; heures calculées : débordement **308**, zones non couvertes **196**, bulles **126**, épaisseur **42**, poussières **17**, autres **11** ; total **700 h** (12,5 % des 5 600 h) ; le classement par nombre placerait les bulles en tête (50,23 % des défauts, 18,00 % des heures) | 0,5 |
| 1.2-02 | Pareto construit : parts **44,00 / 28,00 / 18,00 / 6,00 / 2,43 / 1,57 %**, cumuls **44,00 / 72,00 / 90,00 / 96,00 / 98,43 / 100,00 %** ; classe **A** = débordement, zones non couvertes, bulles (la moitié des types, **90,00 %** des heures) ; **B** = épaisseur hors tolérance ; **C** = poussières, autres ; lecture : le débordement, troisième en nombre (15,35 %), pèse 44,00 % des heures | 0,5 |
| 1.2-03 | Causes du débordement organisées par familles (diagramme causes-effets) et tirées de l'annexe : méthode (masquage manuel sans gabarit pour les connecteurs coudés, pas de fiche de réglage, séries dans l'ordre d'arrivée, quatorze changements par jour), main-d'œuvre (13 opérateurs non formés, 60 % des débordements), matière (ruban moins cher qui se décolle), matériel (buses réglées à l'expérience, nettoyées chaque semaine) ; l'humidité relève des bulles, pas du débordement ; capacité récupérable : 750 × 90 % = **675 h** de retouches de classe A en 2029 × 40 % = **270 h**, soit **60 %** du déficit (432 000 € de marge pour 40 500 € de charges, **150 €** par heure récupérée) ; il reste **180 h** à couvrir | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Classement : le **diagramme de Pareto** hiérarchise les défauts pour concentrer l'effort sur ceux qui pèsent le plus. Le critère doit refléter l'enjeu : ici, la capacité du goulot. Un défaut fréquent mais vite retouché (bulles, 1 minute) pèse moins qu'un défaut rare mais long à reprendre (débordement, 8 minutes).
- Causes : le **diagramme causes-effets** (diagramme d'Ishikawa), qui range les causes du défaut principal par familles (méthode, main-d'œuvre, matière, matériel, milieu), à partir des faits de l'annexe 1.2.
- Alternative acceptée : un classement par coût (heures × 1 600 € de marge), qui donne le même ordre et les mêmes classes.
- Alternative acceptée : un arbre des causes ou une analyse des « 5 pourquoi » sur le débordement, si les causes sont tirées des faits du cas.
- Non accepté : un classement par nombre présenté comme la priorité d'action, sans discussion du critère ; un diagramme causes-effets générique, sans les faits de l'annexe.

**Conventions rappelées** (annexe 1.5)

- Défauts classés par valeur décroissante du critère, « autres défauts » en dernier ; classe A tant que le cumul précédent est strictement inférieur à 80 %, B tant qu'il est strictement inférieur à 95 %, C au-delà.
- Capacité récupérable = heures de retouche de 2029 de la classe A (répartition de 2028) × taux de réduction visé.

**Réponse attendue**

*Concepts (1.2-01).* La gestion stratégique de la qualité traite les dysfonctionnements comme des sources d'amélioration du processus. Le **diagramme de Pareto** (Vilfredo Pareto pour la loi de répartition, usage en qualité popularisé par Joseph Juran) classe les causes par ordre décroissant d'importance et montre qu'un petit nombre de causes concentre l'essentiel des effets. Le **diagramme causes-effets** de Kaoru Ishikawa organise ensuite les causes possibles d'un défaut par familles. Le critère de classement n'est pas neutre : ici, chaque minute de retouche est une minute de goulot, qui vaut 1 600 € l'heure.

*Heures consommées et classement (1.2-01 et 1.2-02).*

| Rang | Défaut | Nombre | Minutes par retouche | Heures (nombre × minutes / 60) | Part | Cumul | Classe |
|---:|---|---:|---:|---:|---:|---:|:---:|
| 1 | Débordement sur les connecteurs | 2 310 | 8 | **308** | 44,00 % | 44,00 % | A |
| 2 | Zones non couvertes | 3 920 | 3 | **196** | 28,00 % | 72,00 % | A |
| 3 | Bulles | 7 560 | 1 | **126** | 18,00 % | 90,00 % | A |
| 4 | Épaisseur hors tolérance | 252 | 10 | **42** | 6,00 % | 96,00 % | B |
| 5 | Poussières incrustées | 680 | 1,5 | **17** | 2,43 % | 98,43 % | C |
| 6 | Autres défauts | 330 | 2 | **11** | 1,57 % | 100,00 % | C |
| | **Total** | **15 052** | | **700** | 100 % | | |

Les 700 h de retouches de 2028 représentent 12,5 % des 5 600 h de vernissage : le taux retenu pour 2029 en découle. Les 15 052 défauts touchent 3,14 % des 480 000 cartes vernies.

Lecture : trois types de défauts sur six (50 %) consomment 90,00 % des heures de retouche. Classés par nombre, les défauts auraient mis les **bulles** en tête (7 560, soit 50,23 % des défauts) et le débordement au troisième rang (15,35 %) ; classés par heures de goulot, le **débordement sur les connecteurs** arrive en tête avec 44,00 % des heures. La priorité est donc le débordement, puis les zones non couvertes ; les bulles, nombreuses mais vite reprises, viennent après.

*Causes du débordement (1.2-03).*

| Famille | Causes tirées de l'annexe 1.2 |
|---|---|
| Méthode | masquage à la main avec un ruban découpé par l'opérateur ; aucun gabarit pour les connecteurs coudés des cartes ferroviaires et agricoles (deux débordements sur trois) ; pas de fiche de réglage des buses par référence ; séries lancées dans l'ordre d'arrivée des commandes, quatorze changements de série par jour, débordements surtout dans l'heure qui suit |
| Main-d'œuvre | 13 opérateurs sur 22 non formés au masquage, dont 7 intérimaires ; 60 % des débordements sur des cartes qu'ils ont masquées ; fatigue des équipes évoquée par la responsable de l'atelier |
| Matière | ruban acheté depuis mars 2028, moins cher, qui se décolle des connecteurs coudés pendant la pulvérisation |
| Matériel | buses réglées à l'expérience à chaque changement de série, nettoyées une seule fois par semaine |
| Milieu | pression du retard (le nettoyage et le soin du masquage passent après la cadence) ; l'humidité et l'allée du magasin expliquent les bulles et les poussières, pas le débordement |

Le débordement a une cause dominante : un **masquage manuel non standardisé**, aggravé par un ruban moins cher et des opérateurs non formés. L'économie faite sur le ruban se paie en heures de goulot.

*Capacité récupérable en 2029 (1.2-03).* Les retouches de 2029 (750 h) se répartissent comme en 2028 : la classe A en consomme 750 × 90 % = **675 h**. Une réduction de 40 % rendrait 675 × 40 % = **270 h** à l'atelier, soit **60 %** du déficit de 450 h et 270 × 1 600 = **432 000 €** de marge préservée, pour 40 500 € de charges : **150 €** par heure récupérée. Le débordement seul en apporterait 330 × 40 % = 132 h. Il resterait **180 h** à couvrir par une autre solution.

Conclusion : les retouches ne sont pas un aléa marginal mais 750 heures de goulot en 2029. Agir à la source sur le débordement, les zones non couvertes et les bulles est la façon la moins chère de lever une partie du goulot ; elle ne suffit pas seule.

**Réponses tolérées**
- Classes établies avec la règle du cumul inclus (« en A tant que son propre cumul ne dépasse pas 80 % ») : débordement et zones non couvertes en A, si le candidat le dit ; la règle de l'annexe met les bulles en A.
- Capacité récupérable calculée sur les heures de 2028 (630 × 40 % = 252 h), si l'hypothèse est écrite : réponse partielle.
- Fatigue et pression de la cadence rangées en main-d'œuvre plutôt qu'en milieu.

**Erreurs fréquentes**
- `JUR-T07` — Classer par nombre sans justifier le critère, et conclure que les bulles sont la priorité.
- `JUR-T01` — Dessiner un diagramme causes-effets générique (« matière, matériel… ») sans les faits du cas, ou y mettre l'humidité comme cause du débordement.
- `JUR-T10` — Oublier « autres défauts » en dernier, ou appliquer la réduction de 40 % à toutes les retouches (750 × 40 % = 300 h).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.1 (gestion stratégique de la qualité et analyse des dysfonctionnements) ; guide p. 120 (diagramme de Pareto, diagramme d'Ishikawa) | outils de la qualité | [V] | F04 § 9 ; F13 § 8 |
| Diagramme de Pareto (Vilfredo Pareto ; usage en qualité popularisé par J. M. Juran) ; diagramme d'Ishikawa (années 1960) | attribution | [S] | F13 § 8 |

---

### 1.3 Trois politiques de périmètre comparées par leur coût pertinent (1,5 pt)

**Compétences visées :**
- `1.4.c` — Distinguer les choix de politique de gestion du périmètre de l'entité (externalisation, maintien en interne, coopération entre entreprises ; théorie des coûts de transaction)
- `1.4.d` — Évaluer ces choix au regard du contexte étudié (coûts pertinents, coûts de transaction, dépendance, confidentialité, qualité, flexibilité, délais)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 1.3-01 | Politiques distinguées, avec la théorie des coûts de transaction présentée (Coase, 1937 ; Williamson, 1975 et 1985, dans des phrases distinctes) : A = **externalisation** (réduction du périmètre, « faire faire » par un spécialiste, relation de marché encadrée par un contrat d'un an) ; B = **maintien en interne** avec adaptation de la capacité (« faire », hiérarchie) ; C = **coopération entre entreprises** (dépassement du périmètre, forme hybride, coopétition avec un assembleur de la même région, échange de prestations) | 0,5 |
| 1.3-02 | Coûts pertinents pour 30 000 cartes (450 h) : A = 114 000 + 15 000 + 9 000 + 6 000 − 18 000 = **126 000 €** ; B = 68 400 + 22 500 + 13 500 + 9 000 = **113 400 €** ; C = 103 500 + 6 000 + 9 000 + 9 000 − 18 000 − 28 800 = **80 700 €** ; tous très inférieurs à la marge perdue de **720 000 €** (gains de 594 000, 606 600 et 639 300 €) ; coûts écartés et pourquoi : amortissement de la machine (90 000 €), charges de structure (160 000 €), essais de janvier (8 000 €, irrécupérables), salaires mensuels, vernis déjà compris dans la marge pour B ; vernis évité et marge sur le test vendu déduits | 0,5 |
| 1.3-03 | Évaluation au regard du contexte : A, qualité du spécialiste (aucun défaut sur 200) et flexibilité au-delà de 25 000 cartes, mais la plus chère (280 €/h), délai allongé de quatre jours, essais et contrôle à réception (coûts de transaction) ; B, maîtrise et confidentialité, coût variable (252 €/h), mais 30 samedis sur la même machine, volontariat fragile et fatigue qui crée des défauts ; C, la moins chère (179,33 €/h) grâce à la capacité inemployée du test, mais réservation payée même si non utilisée (270 h × 230 = 62 100 € perdus si le plan qualité réussit), test porté à 95,75 %, partenaire qui travaille pour un concurrent du client agricole (confidentialité), qualité moindre (3 défauts sur 200), offre limitée à 2029 ; conclusion argumentée | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Calcul : le **coût pertinent** de chaque solution, c'est-à-dire les seuls coûts futurs qu'elle fait apparaître, diminués des coûts qu'elle fait disparaître et des recettes qu'elle procure, comparé à la marge perdue si rien n'est fait. Les coûts qui ne varient pas avec la décision, dont le coût irrécupérable des essais déjà payés, sont écartés.
- Analyse : la **théorie des coûts de transaction**, qui ajoute aux coûts de production les coûts de recherche, de négociation, de contrôle et le risque de comportement opportuniste du partenaire.
- Alternative acceptée : la comparaison par heure couverte (280,00 / 252,00 / 179,33 €) ou par carte (4,20 / 3,78 / 2,69 €).
- Alternative acceptée : un résultat différentiel par rapport à la situation sans couverture (720 000 − coût pertinent), présenté pour chaque solution.
- Non accepté : un coût complet qui charge chaque solution d'une part de l'amortissement de la machine ou des charges de structure ; un critère de choix d'investissement ou une actualisation (la deuxième machine est hors du dossier) ; un développement sur le droit des contrats ou sur les règles du travail le samedi.

**Conventions rappelées** (annexes 1.3 à 1.5)

- Chaque solution couvre à elle seule tout le déficit : 30 000 cartes agricoles, soit 450 h.
- Coût pertinent = coûts futurs qui apparaissent − coûts évités − recettes ; marge perdue = 30 000 × 24 € = 720 000 €.

**Réponse attendue**

*Concepts (1.3-01).* Une politique de gestion du périmètre fixe ce que l'entreprise fait elle-même et ce qu'elle confie à d'autres. Elle peut **étendre** le périmètre (intégration), le **réduire ou le réorganiser** (externalisation, recentrage) ou le **dépasser** par la coopération et la coordination avec d'autres entreprises. La théorie des coûts de transaction éclaire ce choix. Selon Coase (1937), internaliser une activité se justifie quand les coûts de transaction du marché dépassent les coûts d'organisation interne. Williamson (1975, 1985) précise que le choix entre le marché, la hiérarchie et les formes hybrides dépend de la spécificité des actifs, de l'incertitude et de la fréquence des transactions, sous rationalité limitée et risque d'opportunisme.

| Solution | Politique de périmètre | Lecture par les coûts de transaction |
|---|---|---|
| A – ARVÉNOR | **externalisation** d'une opération (faire faire) auprès d'un spécialiste : sous-traitance de capacité pour une partie des cartes agricoles | marché encadré par un contrat d'un an ; coûts de recherche déjà engagés (essais de janvier), qualification à payer, contrôle de chaque lot à réception |
| B – samedis | **maintien en interne** (faire) avec adaptation de la capacité | hiérarchie : aucun coût de transaction externe, mais un coût de coordination interne (volontaires, encadrement, ouverture du site) |
| C – MESLANCE | **coopération entre entreprises** (dépassement du périmètre) : mise en commun de capacités entre deux assembleurs, échange de prestations (vernissage contre test), alliance entre concurrents (coopétition) | forme hybride : engagement réciproque, coordination (9 000 €), accord de confidentialité ; risque d'opportunisme d'un partenaire qui sert un concurrent du client agricole |

*Coûts pertinents (1.3-02).*

| Élément (€) | A – ARVÉNOR | B – samedis | C – MESLANCE |
|---|---:|---:|---:|
| Prestation | prix : 30 000 × 3,80 = 114 000 | opérateurs : 30 × 7,5 h × 8 × 38 = 68 400 | réservation : 5 blocs × 90 h × 230 = 103 500 |
| Logistique | navette : 30 000 × 0,50 = 15 000 | chefs d'équipe : 30 × 7,5 h × 2 × 50 = 22 500 | navette : 30 000 × 0,20 = 6 000 |
| Contrôle et coordination | contrôle à réception : 30 000 × 0,30 = 9 000 ; qualification : 6 000 | énergie et fluides : 450 heures de cabine × 30 = 13 500 ; ouverture : 30 × 300 = 9 000 | contrôle à réception : 9 000 ; coordination : 9 000 |
| Coûts évités | vernis : − 30 000 × 0,60 = − 18 000 | — (le vernis est consommé comme en semaine) | vernis : − 18 000 |
| Recette | — | — | test vendu : − 320 × (110 − 20) = − 28 800 |
| **Coût pertinent** | **126 000** | **113 400** | **80 700** |
| Par heure couverte (450 h) | 280,00 | 252,00 | 179,33 |
| Marge préservée − coût pertinent | 720 000 − 126 000 = **594 000** | **606 600** | **639 300** |

Coûts écartés : l'amortissement de la machine achetée en 2024 (90 000 €) et les charges de structure de l'atelier (160 000 €) restent les mêmes quelle que soit la solution ; les essais de janvier (8 000 €) sont **irrécupérables** ; les salaires mensuels des opérateurs et des techniciens de test sont versés quoi qu'il arrive, de sorte que les heures de test vendues à MESLANCE ne coûtent que leur coût variable (20 €) : elles utilisent une capacité inemployée. Pour B, ajouter le vernis (18 000 €) serait un double compte : il est déjà déduit de la marge de 24 €. Inversement, pour A et C, le vernis qu'ÉLIDRANE n'achète plus est une économie.

Les trois solutions coûtent de 11,21 % (C) à 17,50 % (A) de la marge en jeu : **couvrir le déficit est rentable dans tous les cas**. Une heure couverte coûte de 179,33 à 280,00 €, pour 1 600 € de marge préservée. Le risque dépasse d'ailleurs la marge de 2029 : faute de capacité, le client agricole ferait assembler ses cartes en Europe de l'Est et pourrait ne pas revenir.

*Évaluation au regard du contexte (1.3-03).*
- **A – externaliser chez ARVÉNOR.** Atouts : savoir-faire d'un spécialiste (aucun défaut sur 200 cartes d'essai), aucune charge fixe pour ÉLIDRANE au-delà du minimum, libération du goulot sans fatigue des équipes. Limites : la solution la plus chère ; délai de fabrication allongé de quatre jours, alors que les clients exigent des délais courts ; volume minimal de 25 000 cartes, qui réduit la flexibilité si le plan qualité réussit ; coûts de transaction (qualification, contrôle de chaque lot, navette) ; dossier du client confié à un tiers, sous clause de confidentialité. L'actif en jeu (savoir-faire de vernissage) est peu spécifique pour un spécialiste qui sert une centaine d'industriels : l'externalisation est cohérente avec l'analyse des coûts de transaction, mais pour une opération qu'ÉLIDRANE présente comme un de ses trois métiers.
- **B – samedis.** Atouts : maîtrise complète de la qualité et des délais, aucune carte ne quitte le site (exigence du client ferroviaire respectée pour tous), coût uniquement variable, qu'on peut arrêter dès que la capacité suffit. Limites : 30 samedis, c'est presque chaque semaine ; les 16 volontaires de l'atelier (huit par samedi) ne sont pas assurés dans la durée ; des équipes fatiguées font plus de débordements, le défaut qui coûte le plus d'heures ; la machine n'a plus de plage libre pour sa maintenance.
- **C – coopérer avec MESLANCE.** Atouts : la moins chère, grâce à l'échange de prestations qui valorise 320 h de test inemployées ; relation de proximité entre deux assembleurs de la région. Limites : réservation **payée même si elle n'est pas utilisée** (si le plan qualité rend 270 h, 270 × 230 = 62 100 € de réservation sont payés pour rien) ; offre limitée à 2029 (dépendance à la capacité d'un tiers, qui en aura besoin en 2030) ; MESLANCE assemble pour un concurrent du client agricole : risque sur la **confidentialité** des dossiers, à encadrer ; qualité moindre (3 défauts sur 200 essais) ; le test passe à (15 000 + 320) / 16 000 = **95,75 %** : la coopération rapproche le test de la saturation.

Conclusion : C est la solution la moins coûteuse, B la plus maîtrisée, A la plus sûre en qualité mais la plus chère et la plus lente. Aucune n'est à retenir seule pour tout le déficit : la réservation de C et le minimum de A rigidifient la solution alors que le plan qualité peut rendre 270 h, et B use les équipes. Le choix dépend de ce que l'entreprise attend des actions sur la qualité (question 1.4).

**Réponses tolérées**
- Coût de B présenté par samedi (15 heures de cabine × 252 = 3 780 €) puis multiplié par 30.
- Essais de qualification d'avril (6 000 €) écartés au motif qu'ils seraient exigés quelle que soit la solution externe, si le candidat l'argumente : A = 120 000 €.
- Coopétition qualifiée d'alliance complémentaire (ressources différentes échangées : vernissage contre test).

**Erreurs fréquentes**
- `JUR-T10` — Intégrer l'amortissement de la machine, les charges de structure ou les essais de janvier dans le coût des solutions ; ajouter le vernis au coût de B ; oublier de déduire le vernis évité ou la marge des heures de test.
- `JUR-T07` — Citer la théorie des coûts de transaction sans l'appliquer aux faits (qualification, contrôle, confidentialité, réservation ferme), ou retenir la solution la moins chère sans évaluer ses risques.
- `JUR-T05` — Évaluer les solutions sur les seuls arguments qualitatifs, sans les comparer à la marge perdue.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Coase, « The Nature of the Firm », *Economica*, 1937 | coûts de transaction, frontière de la firme | [S] ; [V] programme l. 757 | F03 § 2 ; F13 § 4 |
| Williamson, *Markets and Hierarchies*, 1975 ; *The Economic Institutions of Capitalism*, 1985 | spécificité des actifs, incertitude, fréquence, formes hybrides | [S] | F03 § 2 ; F13 § 4 |
| Programme UE 3, partie 1.4 (organisation et frontières ; politiques de gestion du périmètre ; coopération et coordination entre entreprises) ; guide p. 118 | extension, réduction, dépassement | [V] | F03 § 3.1 |
| Coûts pertinents et coûts irrécupérables (guide p. 120) | coûts écartés, approche marginale | [V] | F04 § 8 |

---

### 1.4 Frontière de l'opération de vernissage et actions sur le processus (1 pt)

**Compétences visées :**
- `1.4.e` — Argumenter des décisions relatives à la gestion du périmètre (objectifs, risques, conséquences pour le contrôle de gestion)
- `2.1.e` — Élaborer des préconisations en matière de gestion des processus de production (réorganiser le processus, adapter la capacité)

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 1.4-01 | Choix argumenté par ses objectifs (capacité, maîtrise de la qualité, coût, risques) : garder le vernissage comme métier d'ÉLIDRANE et ne confier à un partenaire que le reste du déficit après le plan qualité (180 h, par exemple deux blocs de 90 h chez MESLANCE, 41 400 € de réservation au lieu de 103 500 €), avec les samedis comme réserve variable si le plan prend du retard ; A écartée (la plus chère, délai, minimum de 25 000 cartes supérieur au besoin restant) ; conséquences pour le contrôle de gestion : suivi du partenaire (défauts à réception, délais, heures réservées utilisées, confidentialité) et indicateurs mensuels (taux de charge du vernissage et du test, heures de retouche par défaut, coût par heure couverte) | 0,5 |
| 1.4-02 | Actions sur le goulot, reliées à la valeur de 1 600 € par heure : réduire les défauts à la source (gabarits, ruban, fiches de réglage, nettoyage, formation : 150 € par heure récupérée) ; regrouper les séries par référence pour réduire les quatorze changements par jour ; ne jamais laisser la machine sans cartes (stock tampon géré devant elle, relais aux pauses : 230 h en jeu) ; maintenance préventive hors des heures d'ouverture (48 h, 76 800 €) ; contrôler avant le vernissage pour ne pas vernir des cartes que le test rejettera ; caler la pose sur le rythme du vernissage ; au-delà du déficit, une heure gagnée ne vaut plus rien : ne pas suréquiper | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Argumentation : le gabarit de la fiche F03 (coûts comparés, coûts de transaction, effet sur la structure de coûts, compétences conservées, parties prenantes, risques), appliqué à la frontière d'une opération et non de toute l'entreprise.
- Préconisations : la gestion du goulot d'étranglement (exploiter pleinement la ressource rare, lui subordonner le reste du flux, n'augmenter sa capacité qu'ensuite).
- Alternative acceptée : plan qualité + 12 samedis pour les 180 h restantes (180 × 252 = 45 360 €), si le candidat invoque l'absence d'engagement fixe souhaitée par l'actionnaire principal, la confidentialité et un rythme de samedis supportable ; la coopération est alors gardée en réserve.
- Alternative acceptée : coopération pour tout le déficit (C, 80 700 €) si le candidat encadre la confidentialité, la qualité et la charge du test, et mesure le risque de payer des heures inutiles.
- Non accepté : préconiser l'achat de la deuxième machine pour 2029 (impossible avant le milieu de 2030) ou l'évaluer par un critère de choix d'investissement ; un outil numérique d'ordonnancement à choisir ; des préconisations génériques sans lien avec le goulot.

**Réponse attendue**

*Choix de la frontière (1.4-01).* Les objectifs d'une politique de périmètre sont ici de livrer toute la demande de 2029, de maîtriser la qualité, de limiter les coûts et les risques. Le vernissage est un des trois métiers d'ÉLIDRANE, que ses clients achètent ; le client ferroviaire refuse que ses cartes sortent du site. L'entreprise a donc intérêt à **garder l'opération en interne** et à ne faire appel à un partenaire que pour le complément, le temps de lever le goulot. Le plan qualité est la solution la moins chère (150 € par heure récupérée contre 179 à 280 €) et traite la cause. Mais il est incertain : la combinaison préconisée est donc :
1. lancer le plan qualité tout de suite (270 h attendues) ;
2. couvrir les **180 h restantes** par la coopération avec MESLANCE, en réservant **deux blocs de 90 h** (41 400 € de réservation au lieu de 103 500 €), avec l'échange d'heures de test, un accord de confidentialité et un contrôle de chaque lot à réception, pour les seules cartes agricoles ;
3. garder les **samedis comme réserve variable** (3 780 € par samedi de 15 heures de cabine), à ouvrir si les heures de retouche ne baissent pas comme prévu.

La solution A est écartée : la plus chère, elle allonge les délais, et son minimum de 25 000 cartes dépasse le besoin qui reste après le plan qualité. Cette combinaison n'engage pas de charge fixe importante, conformément à la demande de l'actionnaire principal.

Conséquences pour le contrôle de gestion : la frontière devient mouvante et doit être pilotée.
- **Suivi du partenaire** : taux de défauts constatés à réception, délai d'aller et retour, heures réservées réellement utilisées, respect de la confidentialité.
- **Indicateurs mensuels du goulot** : taux de charge du vernissage et du test (le test passe à 95,75 % avec l'échange) ; heures de retouche par type de défaut, comparées à l'objectif de − 40 % pour la classe A ; heures d'arrêt de la machine ; coût par heure de vernissage couverte ; cartes livrées par rapport à la demande.
- **Décision de fin d'année** : les données de 2029 serviront à l'étude de la deuxième machine pour 2030.

*Actions sur le processus (1.4-02).* Tant que la demande dépasse la capacité, chaque heure gagnée au vernissage vaut 1 600 € de marge ; une heure gagnée ailleurs ne vaut rien. Les actions portent donc d'abord sur le goulot :
- **réduire les défauts à la source** : gabarits de masquage pour les connecteurs coudés, retour à l'ancien ruban, fiches de réglage des buses par référence et nettoyage plus fréquent, nettoyage systématique des cartes, formation de tous les opérateurs ;
- **organiser l'ordonnancement** : regrouper les séries par référence et par famille pour réduire les quatorze changements de série par jour, qui sont suivis de débordements ;
- **ne jamais laisser la machine inactive** : un stock tampon de cartes prêtes devant elle, des relais d'opérateurs pendant les pauses (230 h d'arrêt, 368 000 € de marge en jeu), la maintenance préventive hors des heures d'ouverture (48 h, 76 800 €) ;
- **ne pas gaspiller le goulot** : déplacer des contrôles avant le vernissage, pour ne pas vernir des cartes que le test rejettera ;
- **subordonner le reste du flux** : caler le lancement à la pose sur le rythme du vernissage, plutôt que d'accumuler des en-cours ;
- **ne pas aller au-delà du besoin** : quand le déficit est couvert, une heure de plus au vernissage ne rapporte plus rien ; le prochain goulot est le test.

Ces actions sont à la portée d'une entreprise de 540 salariés : elles reposent sur les méthodes, la qualité et la formation, pas sur un investissement.

**Réponses tolérées**
- Plan qualité + samedis seuls, ou coopération pour tout le déficit, argumentés (voir les alternatives).
- Actions présentées sous la forme d'un plan en cinq étapes (identifier, exploiter, subordonner, augmenter la capacité, recommencer), si elles sont appliquées au cas.

**Erreurs fréquentes**
- `JUR-T05` — Argumenter la frontière sans en tirer de conséquence pour le contrôle de gestion (indicateurs, suivi du partenaire).
- `JUR-S02` — Préconiser des moyens hors de portée en 2029 (deuxième machine, réorganisation de toute l'usine).
- `JUR-T03` — Énumérer des actions de qualité sans les relier à la valeur d'une heure de goulot ni au déficit.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide p. 118 (« chaque décision prise devra être argumentée ») ; gabarit d'argumentation | objectifs, risques, conséquences | [V] guide ; [S] gabarit | F03 § 3.3 |
| Programme UE 3, partie 2.1 ; guide p. 120 (goulots d'étranglement, impact des variations d'activité, lien avec les stocks ; préconisations : réorganiser un processus, adapter la capacité) | actions sur le goulot | [V] | F04 § 0, § 5 |

---

### 1.5 Note au directeur industriel et à la directrice administrative et financière (1,5 pt)

**Compétences visées :**
- `2.1.f` — Produire une synthèse rédigée et structurée portant sur les décisions concernant les processus de production
- `1.4.i` — Produire une synthèse rédigée et structurée concernant les choix en matière de gestion du périmètre

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 1.5-01 | Constat chiffré : vernissage goulot de l'usine (107,14 %, 450 h, 30 000 cartes, 720 000 € de marge) ; 1 600 € par heure ; 750 h de retouches dont 90 % pour trois défauts, le débordement en tête | 0,5 |
| 1.5-02 | Combinaison préconisée et chiffrée (plan qualité, complément par un partenaire ou par les samedis, A écartée), conditions (confidentialité, qualité à réception, charge du test, rythme des samedis, suivi mensuel) | 0,5 |
| 1.5-03 | Forme : note structurée, adressée, 20 lignes au maximum ; chiffres repris sans recalcul ; prise de position ; lien avec le premier axe du plan « ÉLIDRANE 2032 » | 0,5 |

Grille de la note (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur) :

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui résume les calculs sans prendre position, ou qui omet les conditions, ou qui dépasse nettement les 20 lignes |
| 1 | Note structurée qui prend position, mais dont les conditions ou le lien avec le plan restent vagues |
| 1,5 | Six critères satisfaits : note structurée (objet, diagnostic, préconisation, conditions et suivi, lien avec le plan) ; chiffres clés repris ; préconisation faisable pour une entreprise de 540 salariés ; 20 lignes au maximum |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **synthèse et de recommandation**, qui part du goulot, prend position sur la frontière de l'opération et sur les actions, fixe leurs conditions et leur suivi, et les relie au plan.
- Alternative acceptée : une autre combinaison argumentée et chiffrée (plan qualité + samedis ; coopération pour tout le déficit sous conditions).
- Non accepté : une note qui préconise l'achat de la deuxième machine pour 2029, qui discute de son financement, ou qui ne tranche pas.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

> **À M. Yannick LORANSEAU et Mme Céline BROUTAVIN — Objet : lever le goulot du vernissage en 2029 (premier axe du plan « ÉLIDRANE 2032 »)**
>
> **1. Le vernissage fixe le débit de l'usine.** Pour servir le million de cartes demandé, il faudrait 6 750 heures de vernissage, retouches comprises, pour 6 300 disponibles (107,14 %), alors que la pose (82,50 %) et le test (93,75 %) ont de la marge. Il manque 450 heures, soit 30 000 cartes agricoles et 720 000 € de marge : chaque heure perdue au vernissage coûte 1 600 €.
>
> **2. Nos retouches consomment 750 heures de ce goulot.** Trois défauts en font 90 %, le débordement sur les connecteurs en tête (44 %) : masquage manuel sans gabarit, ruban moins cher, opérateurs non formés. Le plan qualité rendrait 270 heures pour 40 500 €, soit 150 € l'heure.
>
> **3. Je préconise de garder le vernissage en interne et de compléter.** (a) Lancer le plan qualité dès avril et regrouper les séries ; maintenance hors des heures d'ouverture et relais aux pauses. (b) Réserver deux blocs de 90 heures chez MESLANCE pour les cartes agricoles, échangés en partie contre des heures de test. (c) Garder les samedis en réserve si les retouches ne baissent pas. Je déconseille ARVÉNOR : la plus chère (126 000 €), quatre jours de délai en plus, un minimum de 25 000 cartes.
>
> **4. Conditions et suivi.** Accord de confidentialité et contrôle de chaque lot chez MESLANCE ; surveillance du test (95,75 %) ; tableau mensuel : taux de charge, heures de retouche par défaut, heures réservées utilisées. Le bilan de 2029 fondera la décision sur une deuxième machine en 2030.

**Réponses tolérées**
- Plan en trois parties (constat, préconisation, conditions et suivi).
- Autre combinaison argumentée (samedis à la place de la réservation, ou coopération pour tout le déficit sous conditions).

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans structure ni conclusion.
- `JUR-T03` — Paraphraser les annexes sans reprendre les chiffres clés ni prendre position.
- `JUR-S02` — Préconiser sans tenir compte des moyens (volontaires, délai de la deuxième machine, charge du test).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, parties 1.4 (synthèse sur les frontières de l'organisation) et 2.1 (synthèse sur les décisions concernant les processus de production) ; sujet 2025, note de 20 lignes au maximum | périmètre de la note | [V] programme ; [S] sujet 2025 | F03 § 0 ; F04 § 0 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex155_cartes_electroniques_vernissage_goulot_defauts_sous_traitance/corrige.yaml` : 0 erreur, 0 avertissement ; Pareto des défauts par heures et par nombre et coûts pertinents des trois solutions recalculés ; charge des ateliers, contrôle de 2028, valeur d'une heure de vernissage, capacité récupérable et comparaisons par heure : calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2316/calculs.py`) ; barème partiel sur 7 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 53 respectées : présentation commune reprise mot pour mot ; demande 2029 de 1 000 000 de cartes (540 000 ; 130 000 ; 210 000 ; 120 000) ; trois lignes de pose, un atelier de vernissage, un atelier de test ; cartes ferroviaires et agricoles toutes vernies, une carte d'énergie sur deux (proportion fixée par le dossier) ; 2028 cohérent avec les quantités du réel 2028 (480 000 ; 120 000 ; 200 000 ; 120 000) ; premier axe du plan.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; outil non prescrit dans l'énoncé ; chaque question présente le concept, l'applique au cas et conclut ; synthèse bornée (1.5, 20 lignes au maximum) ; goulot identifié par la charge, sans programme de production optimal ; deuxième machine écartée par un fait du cas, ni actualisation ni critère de choix d'investissement ; coûts du samedi retenus pour le cas, sans règle du droit du travail ; aucune règle de droit des contrats ; aucune question sur le fonds, ses organes ou ses pouvoirs ; aucune taxe ni aucun impôt.
- [x] Entités fictives (ÉLIDRANE, Montbrévaux, VAUBRIANT Capital, ARVÉNOR, MESLANCE Électronique, Mme Nadège FOURVELLE, M. Pascal MÉRIGNOLE, M. Arnaud LÉCHAMBRE : absentes du dépôt et des tâches en cours, aucun résultat réel connu, recherche du 31/12/2026) ; client ferroviaire, client agricole et assembleur d'Europe de l'Est non nommés ; propos fictifs et signalés comme tels ; aucun prix, temps, volume ni taux de défaut réels : données présentées comme retenues pour le cas.
