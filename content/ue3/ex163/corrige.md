# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 163 — Dossier 3 (6 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 gestion prévisionnelle (§ 0, compétences ; § 1, conventions ; § 5, écarts sur chiffre d'affaires et sur marge ; § 6, écarts sur coûts ; § 7, écarts conçus pour une situation atypique), F06 approvisionnements (§ 0, compétences ; § 1, conventions ; § 2, modèle de Wilson ; § 4, tarifs dégressifs ; § 7, processus support ; § 8, pièges), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (marge et résultat budgétés et réels ; écart total sur la marge et ses six sous-écarts, somme et sens ; chaque sous-écart recalculé par un bloc d'écarts ; regroupement pour la lecture ; barème dégressif à trois tranches, quantités économiques avant le seuil, politique actuelle et tranche à 1 200 pompes à quantité imposée ; marges par poste, sous-écarts chaînés et comparaisons des politiques en calculs divers recalculés par script ; barème partiel sur 6 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Marge et résultat de l'atelier, budgétés et réels ; schéma d'écart sur la marge conçu pour l'atelier (six sous-écarts chaînés dans l'ordre de l'annexe), calcul et contrôle de la somme | `3.1.c` Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte | 2 |
| 3.2 Interprétation des écarts (part subie, part qui relève du fonctionnement de VERNÉLIA) et préconisations sur les leviers qui pèsent le plus | `3.1.d` Interpréter les résultats obtenus ; `3.1.e` Élaborer des préconisations | 1 |
| 3.3 Politique d'approvisionnement des pompes de vidange à tarifs dégressifs : quantité par tranche ramenée au seuil, coût total de chaque tranche et de la politique actuelle, conséquences, actions de pilotage des achats de pièces | `2.3.b` Sélectionner des outils de gestion adaptés à l'organisation ; `2.3.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte ; `2.3.e` Évaluer les résultats obtenus ; `2.3.f` Élaborer des préconisations afin de mieux piloter la performance des activités hors production | 1,5 |
| 3.4 Note à la directrice administrative et financière et au responsable de l'atelier (20 lignes au maximum) : causes de la perte, actions préconisées, politique d'approvisionnement, lien avec le troisième axe du plan | `2.3.g` Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support ; `3.1.f` Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle | 1,5 |
| **Dossier 3 – Rendre l'atelier de reconditionnement rentable : écarts sur la marge et approvisionnement d'une pièce à tarifs dégressifs** | | **6** |

---

## DOSSIER 3 – RENDRE L'ATELIER DE RECONDITIONNEMENT RENTABLE : ÉCARTS SUR LA MARGE ET APPROVISIONNEMENT D'UNE PIÈCE À TARIFS DÉGRESSIFS (6 points)

### 3.1 Concevoir et calculer l'analyse de l'écart sur la marge de l'atelier (2 pts)

**Compétence visée :**
- `3.1.c` — Concevoir et mettre en œuvre des outils de contrôle budgétaire adaptés au contexte (schéma d'analyse d'écart conçu pour une situation spécifique)

**Barème (2 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Marge et résultat par poste, budget et réel : appareils remis en état **38 400** et **37 000**, ventes **16 128 000** et **14 800 000 €** (les 14,8 M€ de la présentation sont reconstitués), cessions pour recyclage 240 000 et 325 000, collecte 2 880 000 et 3 000 000, heures 4 377 600 et 4 558 400, pièces 4 992 000 et 5 254 000 ; marge **4 118 400** et **2 312 600 €** ; résultat **+ 218 400** et **− 1 587 400 €** ; écart total sur la marge **− 1 805 800 €**, défavorable | 0,5 |
| 3.1-02 | Outil choisi et justifié (contrôle budgétaire par un schéma d'écart conçu pour le cas, à partir de la formule de la marge) ; formule de la marge écrite en fonction des six facteurs : marge = collectés × [taux × (prix − heures × coût horaire − pièces) + (1 − taux) × 25 − 60] ; formules des six sous-écarts cohérentes avec l'ordre imposé (facteurs précédents au réel, suivants au budget) ; marges unitaires budgétées **176 €** par appareil remis en état et **85,80 €** par appareil collecté | 0,5 |
| 3.1-03 | Sous-écarts sur l'activité et le prix : appareils collectés **+ 171 600** (favorable) ; taux de remise en état **− 453 000** ; prix de vente **− 740 000** (défavorables) | 0,5 |
| 3.1-04 | Sous-écarts sur les coûts de remise en état : heures par appareil **− 281 200** ; coût horaire **− 59 200** ; pièces par appareil **− 444 000** (défavorables) ; tableau récapitulatif et contrôle : somme des six sous-écarts = **− 1 805 800 €** = marge réelle − marge budgétée ; conclusion (le prix pèse 0,74 M€ et les coûts de remise en état 0,78 M€) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **contrôle budgétaire** par un **schéma d'écart conçu pour le cas**. La marge de l'atelier ne se lit pas comme un chiffre d'affaires à plusieurs produits : elle dépend d'une chaîne de facteurs propres au processus (appareils collectés, part remise en état, prix, temps, coût horaire, pièces), que le schéma isole un à un. Écrire d'abord la **formule** de la grandeur étudiée, puis un sous-écart par facteur, dans l'ordre donné, est la démarche attendue pour une situation atypique (écart sur redevance ou sur abonnement, guide p. 125).
- Alternatives acceptées : présentation par étapes de « marges intermédiaires » (marge budgétée, puis marge recalculée après chaque facteur, les différences successives donnant les sous-écarts) ; écarts sur coûts présentés comme des écarts sur charges (positifs, défavorables) s'ils sont clairement signés et si leur effet sur la marge est retrouvé ; écarts sur la main-d'œuvre présentés par la décomposition classique (écart sur temps = (118 400 − 111 000) × 38 ; écart sur taux = (38,50 − 38) × 118 400), qui donne les mêmes montants.

**Conventions rappelées** (annexes 3.2 et 3.4)

- Remis en état = collectés × taux ; recyclés = collectés − remis en état ; tous les appareils remis en état sont vendus dans l'année. Marge = ventes + cessions (25 €) − collecte (60 € par appareil collecté) − heures × coût horaire − pièces ; résultat = marge − 3 900 000 €.
- Écart = réel − budget, positif favorable sur la marge ; ordre : collectés, taux, prix, heures, coût horaire, pièces ; facteurs précédents au réel, suivants au budget. Totaux calculés à partir des postes, non des marges par appareil arrondies.

**Calculs détaillés et réponse attendue**

*Marge et résultat de l'atelier (3.1-01).*

| Poste | Budget 2028 | Réel 2028 | Écart (réel − budget) |
|---|---:|---:|---:|
| Appareils collectés | 48 000 | 50 000 | + 2 000 |
| Appareils remis en état et vendus | 48 000 × 80 % = 38 400 | 50 000 × 74 % = 37 000 | − 1 400 |
| Appareils cédés pour recyclage | 9 600 | 13 000 | + 3 400 |
| Ventes d'appareils reconditionnés | 38 400 × 420 = 16 128 000 | 37 000 × 400 = **14 800 000** | − 1 328 000 |
| Cessions pour recyclage (25 €) | 240 000 | 325 000 | + 85 000 |
| Coût de collecte (60 € par appareil collecté) | − 2 880 000 | − 3 000 000 | − 120 000 |
| Heures de remise en état | 38 400 × 3,0 × 38 = − 4 377 600 | 37 000 × 3,2 × 38,50 = − 4 558 400 | − 180 800 |
| Pièces détachées | 38 400 × 130 = − 4 992 000 | 37 000 × 142 = − 5 254 000 | − 262 000 |
| **Marge de l'atelier** | **4 118 400** | **2 312 600** | **− 1 805 800** |
| Charges fixes | − 3 900 000 | − 3 900 000 | 0 |
| **Résultat de l'atelier** | **+ 218 400** | **− 1 587 400** | **− 1 805 800** |
| Marge par appareil remis en état (prix − heures × coût horaire − pièces) | 420 − 114 − 130 = 176,00 | 400 − 123,20 − 142 = 134,80 | − 41,20 |
| Marge par appareil collecté | 4 118 400 / 48 000 = 85,80 | 2 312 600 / 50 000 = 46,25 | − 39,55 |

Les ventes réelles reconstituent les 14,8 M€ de la présentation. Le budget prévoyait un léger bénéfice ; l'atelier perd 1,59 M€, soit 10,73 % de ses ventes. La marge couvrait les charges fixes à 105,60 % au budget, à 59,30 % au réel.

*Schéma d'écart conçu pour l'atelier (3.1-02).* Notons *C* les appareils collectés, *t* le taux de remise en état, *P* le prix de vente moyen, *h* les heures par appareil, *w* le coût horaire, *k* les pièces par appareil, *r* = 25 € le prix de cession et *c* = 60 € le coût de collecte :

marge = *C* × [*t* × (*P* − *h* × *w* − *k*) + (1 − *t*) × *r* − *c*].

En faisant varier les facteurs un à un dans l'ordre de l'annexe 3.4 (ceux qui précèdent au réel, ceux qui suivent au budget) :

| Sous-écart | Formule | Calcul | Montant (€) | Sens |
|---|---|---|---:|---|
| (1) Appareils collectés | (*C*r − *C*b) × marge budgétée par appareil collecté | (50 000 − 48 000) × 85,80 | **+ 171 600** | favorable |
| (2) Taux de remise en état | *C*r × (*t*r − *t*b) × (marge budgétée par appareil remis en état − *r*) | 50 000 × (− 0,06) × (176 − 25) = − 3 000 × 151 | **− 453 000** | défavorable |
| (3) Prix de vente | appareils vendus réels × (*P*r − *P*b) | 37 000 × (400 − 420) | **− 740 000** | défavorable |
| (4) Heures par appareil | − appareils vendus réels × (*h*r − *h*b) × *w*b | − 37 000 × 0,2 × 38 | **− 281 200** | défavorable |
| (5) Coût horaire | − appareils vendus réels × *h*r × (*w*r − *w*b) | − 37 000 × 3,2 × 0,50 | **− 59 200** | défavorable |
| (6) Pièces par appareil | − appareils vendus réels × (*k*r − *k*b) | − 37 000 × 12 | **− 444 000** | défavorable |
| **Total** | marge réelle − marge budgétée | 2 312 600 − 4 118 400 | **− 1 805 800** | défavorable |

*Lecture du sous-écart sur le taux (3.1-02).* Un appareil collecté qui n'est pas remis en état fait perdre la marge d'un appareil remis en état (176 €) mais rapporte son prix de cession (25 €) : chaque point de taux perdu coûte 500 appareils × 151 €, soit 75 500 €. Le coût de collecte, supporté par tous les appareils collectés, ne dépend pas du taux.

*Contrôle (3.1-04).* 171 600 − 453 000 − 740 000 − 281 200 − 59 200 − 444 000 = **− 1 805 800 €**, égal à l'écart total. Les cinq sous-écarts défavorables totalisent 1 977 400 € : prix 37,42 %, taux 22,91 %, pièces 22,45 %, heures 14,22 %, coût horaire 2,99 %.

**Conclusion** : la perte de 2028 ne vient pas du volume, qui est favorable, mais de la valeur tirée de chaque appareil collecté, tombée de 85,80 € à 46,25 € : le prix de vente pèse 0,74 M€, les coûts de remise en état (temps, coût horaire, pièces) 0,78 M€ et la baisse du taux de remise en état 0,45 M€.

**Réponses tolérées**
- Autre ordre de décomposition annoncé et appliqué de façon cohérente (par exemple prix avant taux) : 3.1-02 accordé à moitié (ordre imposé non respecté) ; 3.1-03 et 3.1-04 notés en cohérence si la somme est vérifiée.
- Marge réelle calculée à partir de 46,25 € arrondis (2 312 500 €) : accepté sans pénalité si le candidat le signale ; sinon écart de 100 € toléré.
- Sous-écart sur les heures et sur le coût horaire réunis en un écart sur main-d'œuvre de − 340 400 €, s'il est ensuite décomposé dans 3.2.

**Erreurs fréquentes**
- `JUR-P01` — Appliquer mécaniquement un écart sur chiffre d'affaires (prix et quantité vendue) sans concevoir de schéma adapté à la chaîne collecte → remise en état → vente : le taux de remise en état n'apparaît pas, l'écart sur volume est calculé sur les appareils vendus ((37 000 − 38 400) × 176 = − 246 400) et mélange volume collecté et taux.
- `JUR-P03` — Sous-écarts dont la somme ne redonne pas l'écart total : valoriser l'écart sur le taux à 176 € (en oubliant le prix de cession), ou l'écart sur le prix et sur les coûts aux 38 400 appareils budgétés au lieu des 37 000 réels.
- `JUR-P02` — Ne pas appliquer la convention de l'annexe : écarts sur coûts laissés avec le signe des charges sans lecture, coût de collecte oublié dans la marge par appareil collecté.
- `JUR-T04` — Calculer sans présenter le concept d'écart ni le principe de la décomposition chaînée.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 3.1 (« contrôle budgétaire : calculs et analyse d'écarts » ; techniques d'écarts appliquées à des situations complexes) ; guide p. 125 (schémas d'analyse adaptés à des situations spécifiques) | schéma conçu pour l'atelier | [V] | F10 § 0, § 7 |
| `ue3/00_LISEZMOI.md`, conventions des écarts (signe, lecture, écart conçu pour le cas) ; décomposition sur coûts (temps et taux) | signe, sous-écarts | [V] ; [S] décomposition chaînée | F10 § 1, § 5, § 6 |

---

### 3.2 Interpréter les écarts et préconiser (1 pt)

**Compétences visées :**
- `3.1.d` — Interpréter les résultats obtenus (en les reliant au micro-environnement et au fonctionnement interne)
- `3.1.e` — Élaborer des préconisations

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Interprétation, et non description : le volume favorable et le taux défavorable ont **la même origine** (partenariat avec le distributeur : 3 000 appareils de plus, âgés de 12 ans en moyenne, qui expliquent aussi une partie des pièces et des heures supplémentaires) ; tri fait après le transport (**13 000** appareils recyclés ont coûté **35 €** chacun, **455 000 €** au total) ; prix : menace des substituts (appareils neufs d'entrée de gamme, cinq forces de Porter), donc en partie subi ; heures : apprentissage des neuf nouveaux techniciens (transitoire) et appareils plus anciens ; pièces : appareils plus anciens et commandes en urgence ; coût horaire : heures supplémentaires et intérim, faible ; **part subie** (prix, − 0,74 M€, pour l'essentiel) et **part qui relève du fonctionnement** (collecte sans critère, tri tardif, pièces, temps : environ − 1,07 M€) | 0,5 |
| 3.2-02 | Préconisations hiérarchisées sur les leviers qui pèsent le plus, faisables pour VERNÉLIA : **tri avant le transport** et critères de reprise dans le partenariat (âge, état), plutôt que d'étendre la collecte à un second distributeur ; **positionnement et prix** (garantie, livraison et installation par un technicien, classement des appareils par état et prix différenciés, lien avec l'abonnement) ; **pièces** (récupération des pièces sur les appareils écartés, barèmes négociés, approvisionnement fiabilisé) ; **temps** (tutorat des nouveaux, temps de référence par type d'appareil) ; indicateurs de suivi (taux de remise en état par origine, marge par appareil collecté, heures et pièces par appareil) ; révision des hypothèses du budget (boucle du pilotage) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **lecture des écarts** par facteur, reliée aux faits du cas et à l'environnement, puis qualifiée (subi ou pilotable, durable ou transitoire). Les cinq forces (+ 1) de Porter (1979) éclairent le prix : les appareils neufs d'entrée de gamme sont un **produit de substitution** qui plafonne le prix d'un appareil reconditionné. La boucle du pilotage conduit à réviser les hypothèses du budget et pas seulement l'action : au sens d'Argyris et Schön (1978), remettre en cause l'objectif de volume de collecte relève de l'apprentissage en double boucle.
- Alternatives acceptées : tableau par sous-écart (cause, interne ou externe, pilotable ou non, action, indicateur) ; regroupement des sous-écarts en trois blocs (activité − 281 400, prix − 740 000, coûts − 784 400).

**Réponse attendue**

*Interprétation (3.2-01).*
- **Volume et taux : un même fait lu deux fois.** Le sous-écart sur le nombre d'appareils collectés (+ 171 600 €) valorise les 2 000 appareils supplémentaires à la marge **budgétée** par appareil collecté, comme s'ils avaient la qualité prévue. Or le surcroît vient du distributeur partenaire (9 000 appareils au lieu de 6 000, en moyenne 12 ans contre 8 pour ceux des agences) : ce sont eux qui font baisser le taux de remise en état (− 453 000 €). L'effet net de l'activité est **− 281 400 €**. La position de la responsable de la collecte (« plus nous collectons, plus l'atelier a de travail ») confond volume et valeur.
- **Le tri arrive trop tard.** Aucun tri n'est fait avant le transport : les 13 000 appareils écartés ont coûté 60 € de collecte pour 25 € de cession, soit **35 € chacun et 455 000 €** au total, contre 336 000 € prévus (9 600 appareils). Le taux de remise en état dépend de la qualité de la collecte, pas seulement du travail de l'atelier.
- **Prix : pour l'essentiel subi.** La baisse de 20 € (− 740 000 €, le premier poste) suit le recul des prix des appareils neufs d'entrée de gamme chez les distributeurs de la région : c'est la menace des substituts. Elle n'est pas entièrement subie : l'atelier a choisi de suivre les prix du neuf au lieu de défendre ce qui le distingue (bonne marque, garantie, livraison et installation, que la responsable du magasin juge décisifs), et des appareils de 12 ans se vendent moins cher.
- **Coûts de remise en état : le fonctionnement interne.** Les pièces (+ 12 € par appareil, − 444 000 €) et les heures (+ 0,2 h, − 281 200 €) s'expliquent par des appareils plus anciens (« joints, roulements, cartes, il faut tout changer ») et par l'**apprentissage** des neuf techniciens recrutés en 2028, qui devrait se résorber ; les commandes de pièces en urgence, au prix fort, et les appareils en attente relèvent d'un approvisionnement mal piloté. Le coût horaire (− 59 200 €) traduit les heures supplémentaires et l'intérim de l'automne, conséquence des heures en plus et des difficultés de recrutement.
- **Synthèse.** Environ 0,74 M€ de l'écart tient au marché ; environ 1,07 M€ (activité − 0,28, coûts − 0,78) tient à des décisions et au fonctionnement de VERNÉLIA : partenariat sans critère de reprise, tri tardif, achats de pièces, intégration des nouveaux. Ramenés au budget, ces leviers réduiraient la perte à 0,52 M€ (− 1 587 400 + 1 065 800 = − 521 600 €) ; le budget complet ne prévoyait lui-même qu'un bénéfice de 0,22 M€ : il faut aussi agir sur le prix.

*Préconisations (3.2-02), par ordre d'enjeu.*
1. **Trier avant le transport** : grille de reprise simple (âge, marque, état, panne constatée) appliquée par les techniciens en agence et par le distributeur partenaire ; appareils hors grille orientés directement vers le recyclage local. Renégocier le partenariat (critères de reprise, ou participation du distributeur au transport des appareils les plus anciens) avant toute extension à un deuxième distributeur. Objectif : revenir vers 80 % de remise en état (3 000 appareils de plus = 453 000 €).
2. **Prix et positionnement** : ne pas suivre le neuf d'entrée de gamme sur le prix mais se différencier (appareils de bonne marque, garantie, livraison et installation par un technicien de VERNÉLIA) ; classer les appareils par état avec des prix différenciés ; étudier avec la direction du marketing la vente d'appareils reconditionnés associée à l'abonnement (premier axe du plan).
3. **Pièces** : récupérer les pièces réutilisables sur les appareils écartés au tri ; négocier des barèmes sur les pièces les plus consommées (question 3.3) ; réduire les commandes en urgence.
4. **Temps** : tutorat des nouveaux techniciens par les plus anciens, temps de référence par type d'appareil, suivi mensuel des heures par appareil.
5. **Pilotage** : suivre chaque mois la marge par appareil collecté, le taux de remise en état par origine (agences, distributeur), les heures et les pièces par appareil ; fonder le budget de 2030 sur un objectif d'appareils remis en état et non de volume collecté.

**Conclusion** : l'atelier ne souffre pas d'un manque d'appareils mais d'appareils trop nombreux à ne pas valoir une remise en état ; les leviers internes (collecte, tri, pièces, temps) pèsent davantage que le marché, et c'est sur eux que VERNÉLIA a prise.

**Réponses tolérées**
- Prix présenté comme entièrement subi, si le candidat propose une action de positionnement.
- Appareils neufs d'entrée de gamme lus comme des concurrents directs (intensité concurrentielle) plutôt que comme des substituts, si la lecture est justifiée.
- Autres préconisations pertinentes et faisables (tri confié à un technicien référent par agence, prime liée au taux de remise en état, réduction des collectes en période de surcharge de l'atelier), si elles visent les leviers qui pèsent le plus.
- Recommandation de refuser l'extension de la collecte ou de l'accepter sous condition d'un tri préalable.

**Erreurs fréquentes**
- `JUR-T03` — Paraphraser le tableau des écarts (« l'écart sur prix est défavorable de 740 000 € ») sans l'expliquer.
- `JUR-G02` — Ne pas relier les écarts à l'environnement (appareils neufs d'entrée de gamme) ni au fonctionnement (partenariat, tri, apprentissage).
- `JUR-T05` — Rester sur le calcul sans remettre en cause l'objectif de volume de collecte ni le positionnement de l'offre de reconditionné.
- Lire l'écart favorable sur le volume comme une bonne nouvelle sans voir qu'il est lié à la baisse du taux.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 3.1 ; guide p. 125 (interpréter les résultats obtenus, préconisations) | interprétation et préconisations | [V] | F10 § 0, § 7 |
| Porter, « How Competitive Forces Shape Strategy », *HBR*, 1979 (cinq forces : menace des substituts) | prix plafonné par le neuf d'entrée de gamme | [V] | F13 § 1 |
| Argyris et Schön, *Organizational Learning*, 1978 (simple et double boucle) | révision des hypothèses du budget | [S] | F13 § 5 |

---

### 3.3 Choisir et mettre en œuvre une politique d'approvisionnement des pompes de vidange (1,5 pt)

**Compétences visées :**
- `2.3.b` — Sélectionner des outils de gestion adaptés à l'organisation (modèle enrichi des tarifs dégressifs, choisi sans prescription)
- `2.3.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte (quantité économique par tranche, ramenée au seuil)
- `2.3.e` — Évaluer les résultats obtenus (coût total des politiques, trésorerie, place, risques)
- `2.3.f` — Élaborer des préconisations afin de mieux piloter la performance des activités hors production (achats de pièces de l'atelier)

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Modèle choisi et justifié : **modèle de Wilson avec tarifs dégressifs** (consommation régulière et connue, coûts de passation et de possession donnés, prix qui dépend de la quantité commandée ; aucun coût de pénurie ni consommation par période : ni modèle avec pénurie ni planning) ; coût de possession par tranche (5 ; 4,75 ; 4,70 €) ; quantités économiques **480**, **492,47** → ramenée au seuil de **1 200**, **495,08** → ramenée au seuil de **2 000** | 0,5 |
| 3.3-02 | Coûts totaux annuels (achats + passation + possession) : tranche à 25 € **182 400** ; à 23,75 € **174 330** ; à 23,50 € **174 188 €** ; politique actuelle (12 commandes de 600 à 25 €) **182 460 €** ; politique la moins coûteuse : **2 000 pompes par commande, 3,6 commandes par an, une tous les 100 jours** ; économie **8 272 €** par an (4,53 %) sur la politique actuelle, dont **142 €** seulement par rapport à la tranche à 1 200 pompes | 0,5 |
| 3.3-03 | Conséquences : stock moyen **23 500 €** contre 7 500 € (trésorerie), **20 palettes** par livraison pour une réserve de **12**, risque d'obsolescence limité (3,3 mois de consommation), dépendance envers un seul distributeur ; choix argumenté (tranche à 1 200 pompes acceptée : 98 % de l'économie, 12 palettes) ; deux actions de pilotage des achats de pièces (par exemple contrat annuel avec livraisons échelonnées au prix de la tranche haute, barèmes négociés sur les autres pièces, qui font 96,6 % des achats, regroupement avec les achats des agences, suivi des commandes en urgence et de la disponibilité des pièces) ; enjeu relativisé : 8 272 € contre 444 000 € d'écart sur les pièces | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **modèle de Wilson** enrichi des **tarifs dégressifs**. La consommation de pompes est régulière et connue (7 200 par an), les coûts de passation et de possession sont donnés ; le prix dépend de la quantité commandée, ce qui déplace l'optimum. Pour chaque tranche, on recalcule la quantité économique avec le coût de possession de la tranche, on la ramène au seuil si elle est en dessous, puis on compare les coûts totaux **achats compris**. L'annexe ne donne ni coût de pénurie ni consommation par période : le modèle avec pénurie et le planning d'approvisionnement ne sont pas adaptés.
- Alternatives acceptées : calcul du coût total aux seuils seulement (1 200 et 2 000), si le candidat justifie que les quantités économiques des tranches 2 et 3 sont inférieures à leur seuil ; présentation graphique du coût total par tranche.

**Conventions rappelées** (annexes 3.3 et 3.4)

- 360 jours ; consommation régulière ; pas de stock de sécurité ; stock moyen = quantité commandée / 2, valorisé au prix de la commande ; possession 20 % par an ; passation 80 € ; prix de la tranche appliqué à toute la commande ; coût total = achats + passation + possession.

**Calculs détaillés et réponse attendue**

*Quantités économiques (3.3-01).* Q* = √(2 × D × coût de passation / coût de possession unitaire) = √(2 × 7 200 × 80 / p), soit √(1 152 000 / p).

| Tranche | Prix | Coût de possession p (20 %) | Q* | Quantité retenue | Commandes par an | Périodicité (jours) |
|---|---:|---:|---:|---:|---:|---:|
| 1 à 1 199 | 25,00 | 5,00 | 480,00 | 480 | 15 | 24 |
| 1 200 à 1 999 | 23,75 | 4,75 | 492,47 | **1 200** (seuil) | 6 | 60 |
| 2 000 et plus | 23,50 | 4,70 | 495,08 | **2 000** (seuil) | 3,60 | 100 |

*Coûts totaux (3.3-02).*

| Politique | Quantité | Achats | Passation | Possession | Coût total annuel | Écart avec la politique actuelle |
|---|---:|---:|---:|---:|---:|---:|
| Actuelle (une commande par mois, 25 €) | 600 | 180 000 | 12 × 80 = 960 | 300 × 5 = 1 500 | **182 460** | — |
| Tranche à 25 € | 480 | 180 000 | 15 × 80 = 1 200 | 240 × 5 = 1 200 | **182 400** | − 60 |
| Tranche à 23,75 € | 1 200 | 171 000 | 6 × 80 = 480 | 600 × 4,75 = 2 850 | **174 330** | − 8 130 |
| Tranche à 23,50 € | 2 000 | 169 200 | 3,6 × 80 = 288 | 1 000 × 4,70 = 4 700 | **174 188** | **− 8 272** |

La politique la moins coûteuse consiste à commander **2 000 pompes** à 23,50 €, **3,6 fois par an**, soit une commande **tous les 100 jours** : **174 188 €**, 8 272 € de moins que la politique actuelle (4,53 %). La politique actuelle est presque à l'optimum de la tranche à 25 € (60 € d'écart) : tout le gain vient de la remise, qui l'emporte sur la hausse du coût de possession (4 700 € contre 1 500 €).

*Conséquences et choix (3.3-03).*
- **Trésorerie** : le stock moyen passe de 300 pompes (7 500 €) à 1 000 pompes (**23 500 €**), 16 000 € immobilisés de plus ; le coût de cette immobilisation est déjà compté dans les 20 % de possession.
- **Place** : une livraison de 2 000 pompes occupe **20 palettes** ; la réserve n'en reçoit que **12** sans réaménagement. Le coût d'un réaménagement ou d'un conteneur, non chiffré, n'est pas dans le calcul : il suffit qu'il dépasse **142 € par an** pour que la tranche à 1 200 pompes (12 palettes, exactement la capacité) devienne la moins coûteuse. Le chef d'équipe confirme qu'il n'y a pas de place au-delà de ces 12 palettes.
- **Obsolescence** : 2 000 pompes couvrent 3,3 mois de consommation ; le renouvellement des gammes tous les trois ou quatre ans, évoqué par le commercial du distributeur (qui a intérêt aux grosses commandes), ne menace pas un tel stock, mais il faut suivre la part des appareils reçus qui utilisent ce modèle.
- **Fiabilité** : des livraisons plus espacées n'évitent pas les ruptures de fin de période si la consommation varie ; la question des pompes qui « manquent en fin de mois » tient davantage au suivi du stock qu'à la taille des commandes.
- **Choix** : le calcul désigne la tranche à 2 000 pompes ; la tranche à 1 200 pompes procure 98 % de l'économie (8 130 €) sans réaménager la réserve et avec un stock moyen de 14 250 € : c'est un choix raisonnable, accepté s'il est justifié par la place.

*Actions de pilotage des achats de pièces (3.3-03).*
- **Contrat annuel** avec le distributeur : engagement sur 7 200 pompes au prix de la tranche à 23,50 € et livraisons échelonnées (par exemple 600 par mois), pour obtenir le prix sans le stock ni la place ; la menace de consulter un second distributeur renforce le pouvoir de négociation de VERNÉLIA.
- **Étendre la démarche aux autres pièces**, qui font 96,6 % des achats de pièces de l'atelier, et **regrouper** les achats de pièces de l'atelier avec ceux des agences, dont les 860 techniciens consomment les mêmes références : c'est là qu'est l'enjeu (l'économie sur les pompes ne représente que 1,86 % de l'écart de 444 000 € sur les pièces).
- **Indicateurs** : commandes en urgence et surcoût payé, appareils en attente de pièces, disponibilité des références les plus consommées, prix moyen payé par pièce.

**Conclusion** : commander par lots plus gros fait gagner environ 8 000 € par an ; le choix entre 1 200 et 2 000 pompes dépend de la place, et le vrai levier des achats est la négociation globale des pièces et la fin des commandes en urgence.

**Réponses tolérées**
- Tranche à 1 200 pompes retenue, si la place ou le stock immobilisé justifie de renoncer à 142 €.
- Nombre de commandes arrondi à 4 par an pour la tranche à 2 000 pompes (commandes de 1 800 ou 2 000 selon l'hypothèse), si l'hypothèse est annoncée et le coût recalculé en cohérence.
- Conséquences chiffrées en mois de consommation ou en palettes plutôt qu'en valeur.

**Erreurs fréquentes**
- `JUR-T07` — Appliquer Wilson au seul prix de 25 € et conclure à 480 pompes, sans tenir compte du barème.
- Calculer la quantité économique avec le coût de possession de la première tranche pour toutes les tranches, ou comparer des coûts de gestion hors achats.
- Retenir 492,47 ou 495,08 pompes au prix de la tranche supérieure, alors qu'elles sont sous le seuil.
- `JUR-T07` — Négliger les conséquences pour l'atelier (place, trésorerie, fournisseur unique) et la portée limitée de l'économie.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 (« outils classiques de gestion des approvisionnements », exploitation dans les processus support) ; guide p. 122 (Wilson enrichi des tarifs dégressifs) | choix du modèle | [V] | F06 § 0, § 1 |
| `ue3/00_LISEZMOI.md`, tarifs dégressifs (Q* par tranche ramené au seuil, coût total achats compris) | calcul | [V] | F06 § 2, § 4 |
| Modèle de Wilson (formule attribuée à R. H. Wilson) | quantité économique | [S] | F13 § 8 |
| Application aux processus support ; pièges (achats dans le coût total, conclusion qui dépasse le coût minimal) | conséquences, pilotage des achats | [V] programme ; [S] | F06 § 7, § 8 |

---

### 3.4 Note à Mme Sandrine TORMELAY et à M. Hervé CALMONTIER (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.3.g` — Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support
- `3.1.f` — Produire une synthèse rédigée et structurée portant sur la gestion prévisionnelle

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Causes de la perte : résultat **− 1,59 M€** au lieu de **+ 0,22 M€** budgétés, écart de **1,81 M€** sur la marge ; prix **− 0,74 M€** (concurrence du neuf d'entrée de gamme), coûts de remise en état **− 0,78 M€** (pièces, temps), taux de remise en état **− 0,45 M€** ; volume favorable trompeur, lié aux appareils anciens du partenaire ; part interne prépondérante | 0,5 |
| 3.4-02 | Actions préconisées hiérarchisées (tri avant transport et critères de reprise, positionnement et prix, pièces, tutorat) et indicateurs ; politique d'approvisionnement des pompes retenue et justifiée (2 000 ou 1 200 pompes, économie d'environ **8 000 €**, place et stock) ; contrat annuel et négociation de l'ensemble des pièces | 0,5 |
| 3.4-03 | Lien avec le **troisième axe** du plan « VERNÉLIA 2032 » (rentabilité de l'atelier et approvisionnements fiabilisés) ; enjeu au-delà du résultat (intérêt environnemental du reconditionnement, emploi de 95 personnes, lien possible avec l'abonnement) ; note structurée, 20 lignes au maximum, destinataires et objet | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la **note de synthèse** structurée en constat, causes, actions, approvisionnements, enjeu, qui boucle le contrôle budgétaire (écarts → causes → actions → révision des prévisions).
- Alternatives acceptées : note qui retient la tranche à 1 200 pompes ; note organisée par leviers (collecte, prix, atelier, achats) si elle reste rédigée et chiffrée.

**Réponse attendue** (exemple de note, 20 lignes)

À : Mme TORMELAY, M. CALMONTIER ; de : contrôleur de gestion ; fin avril 2029.

**Objet : causes de la perte de l'atelier en 2028, actions et approvisionnement des pompes de vidange.**

**1. Constat.** L'atelier perd 1,59 M€ en 2028, au lieu du bénéfice de 0,22 M€ prévu : sa marge est inférieure de 1,81 M€ au budget, alors qu'il a reçu 2 000 appareils de plus.

**2. Causes.** Le prix de vente (− 20 € par appareil, − 0,74 M€) subit la concurrence des appareils neufs d'entrée de gamme. Le reste vient de notre fonctionnement : appareils du distributeur partenaire trop anciens, tri fait après le transport (le taux de remise en état tombe à 74 %, − 0,45 M€ ; 13 000 appareils écartés ont coûté 35 € chacun), pièces (− 0,44 M€) et heures (− 0,28 M€) en hausse sur des appareils plus vieux et avec neuf techniciens en formation.

**3. Actions.** Trier avant le transport et renégocier les critères du partenariat ; vendre la garantie et l'installation plutôt que suivre le prix du neuf ; récupérer les pièces des appareils écartés ; tutorer les nouveaux. Suivi mensuel : marge par appareil collecté, taux de remise en état par origine.

**4. Pompes de vidange.** Commander 2 000 pompes à 23,50 € tous les 100 jours économise 8 272 € par an ; 1 200 pompes en procurent 8 130 € sans déborder la réserve : je recommande 1 200 pompes, puis un contrat annuel au meilleur prix avec livraisons mensuelles, étendu aux autres pièces et aux achats des agences.

**5. Enjeu.** Le troisième axe de « VERNÉLIA 2032 » demande un atelier rentable et des approvisionnements fiables : cela passe par la valeur de chaque appareil collecté plus que par leur nombre. Un atelier rentable préserve aussi 95 emplois et une activité utile à l'environnement, qui prolonge la vie des appareils.

**Réponses tolérées**
- Note qui recommande la tranche à 2 000 pompes en prévoyant l'aménagement de la réserve.
- Note légèrement plus longue si elle reste structurée et lisible.

**Erreurs fréquentes**
- `JUR-T03` — Recopier les montants des écarts sans hiérarchie ni cause.
- `JUR-T05` — Séparer l'analyse des écarts et l'approvisionnement, sans voir que les pièces et leurs achats sont une cause de la perte.
- `JUR-T06` — Note sans destinataires, sans objet ou au-delà de 20 lignes.
- Chiffrer un bilan environnemental ou citer des règles réelles de collecte, de recyclage ou de garantie : ni demandé ni au programme.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 (synthèse sur les processus support) ; guide p. 113 | approvisionnement relié à la stratégie | [V] | F06 § 0 |
| Programme UE 3, partie 3.1 ; sujet zéro q. 1.3 (synthèse sur la gestion prévisionnelle) | constat, causes, actions | [V] | F10 § 0 |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex163_atelier_reconditionnement_ecarts_remise_en_etat_tarifs_degressifs/corrige.yaml` : 0 erreur, 0 avertissement ; marge et résultat budgétés et réels, écart total et somme des six sous-écarts, chaque sous-écart recalculé par un bloc d'écarts, barème dégressif et politique actuelle recalculés ; marges par poste, sous-écarts chaînés facteur par facteur et comparaisons des politiques en calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-2410/calculs.py`) ; barème partiel sur 6 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 55 respectées : présentation commune reprise mot pour mot ; 95 personnes à l'atelier ; 14,8 M€ de ventes d'appareils reconditionnés en 2028 reconstitués (37 000 × 400 €) ; atelier en perte en 2027 et en 2028 ; troisième axe ; fin avril 2029 ; montants hors taxes retenus pour le cas, sans taxe ni impôt.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; outil non prescrit dans l'énoncé ; synthèse bornée (3.4, 20 lignes au maximum) ; convention de signe, ordre de décomposition, conventions d'approvisionnement et d'arrondi écrits dans l'annexe 3.4 ; part des pompes dans les pièces (3,4 %) déductible des données (180 000 / 5 254 000).
- [x] Aucun écart de composition (produit moyen), aucun budget flexible des charges indirectes ni écart de rendement décomposé par causes (charges fixes identiques au budget et au réel), aucun modèle avec pénurie, aucun planning d'approvisionnement, aucune analyse des défauts par Pareto ; aucune difficulté comptable (tous les appareils remis en état vendus dans l'année) ; aucune actualisation ; aucune règle réelle de collecte, de recyclage, de garantie ou d'aide à la réparation : prix de cession et conditions de vente sont des faits du cas ; aucun bilan environnemental chiffré ; entités fictives (VERNÉLIA, Sarvandeville, plan « VERNÉLIA 2032 ») et personnes du cas commun seulement, les autres désignées par leur fonction ; propos de l'annexe 3.4 fictifs et signalés comme tels.
