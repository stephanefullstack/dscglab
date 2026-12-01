# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 30

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 01/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.10 | `exercices/ex85_consolidation_anc_actions_demembrees_mee_indirecte_frais_titres` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex86_fusion_simplifiee_rachat_minorite_mali_technique_suivi` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.14 | `exercices/ex87_audit_emprunts_tresorerie_snc_chapiteaux_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 a Obligation de consolider et référentiel | `2.1.b` Contexte réglementaire et légal de la consolidation | 1,5 |
| 1.1 b Contrôle, pouvoir et caractéristiques qualitatives de l'information | `2.1.a` Cadre conceptuel de l'IASB | 1,5 |
| 1.2 Périmètre, actions démembrées et pourcentages | `2.1.c` Périmètre de consolidation | 2,5 |
| 1.3 Ce que montrent les méthodes ; statuts modifiés | `2.1.d` Conséquences des méthodes de consolidation | 1,5 |
| 1.4 Processus de consolidation | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.5 a Origine et montant des amortissements dérogatoires | `2.2.b` Retraitements préparatoires (provisions réglementées) | 0,75 |
| 1.5 b Élimination des dérogatoires et incidence | `2.2.b` Retraitements préparatoires (provisions réglementées) | 2 |
| 1.5 c Frais d'acquisition des titres et économie d'impôt | `2.2.b` Retraitements préparatoires (provisions réglementées) | 0,75 |
| 1.6 a Tableaux des incidences des deux retraitements de GAVERDIS | `2.2.c` Retraitements d'homogénéisation | 3 |
| 1.6 b Écritures de retraitement | `2.2.c` Retraitements d'homogénéisation | 2 |
| 1.6 c Incidence sur les capitaux propres et le résultat, groupe et minoritaires | `2.2.c` Retraitements d'homogénéisation | 1 |
| 1.7 a Loyers des salles de gavage | `2.2.f` Comptes réciproques et résultats internes | 1,5 |
| 1.7 b Marge d'ARRALDE en stock | `2.2.f` Comptes réciproques et résultats internes | 3 |
| 1.8 a Coût d'acquisition des titres SAVELINE | `2.2.g` Écarts d'évaluation et d'acquisition | 1,5 |
| 1.8 b Actif net réévalué, écart d'acquisition, part des minoritaires | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.8 c Amortissements et écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.9 a Partage de GAVERDIS | `2.2.h` Partage des capitaux propres | 3 |
| 1.9 b Partage de SAVELINE | `2.2.h` Partage des capitaux propres | 3 |
| 1.9 c Mise en équivalence d'ARRALDE | `2.2.h` Partage des capitaux propres | 3 |
| 1.9 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 1 |
| 1.10 a Bilan consolidé | `2.3.a` Documents de synthèse consolidés | 3 |
| 1.10 b Annexe : périmètre et actions démembrées | `2.3.a` Documents de synthèse consolidés | 2 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA` = écart d'acquisition ; `AMO_EA` = amortissements de l'écart d'acquisition ; `DOT_EA` = dotations aux amortissements des écarts d'acquisition (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`261.ARTIGANE` : titres détenus par ARTIGANE ; `RSV.GAVERDIS` : réserves de GAVERDIS). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Obligation de consolider ; contrôle de GAVERDIS (3 pts)

#### a. Obligation et référentiel (1,5 pt)

- **Principe (0,5).** Les sociétés commerciales établissent et publient chaque année des comptes consolidés et un rapport sur la gestion du groupe dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. ARTIGANE est une SAS, société commerciale par la forme ; elle détient la majorité des droits de vote de GAVERDIS (60 %, question 1.2) et de SAVELINE (80 %) : elle les contrôle de manière exclusive [V L. 233-16 II 1°]. L'absence de cotation est sans effet sur cette obligation, qui tient au contrôle et non à l'admission des titres sur un marché.
- **Aucune exemption (0,75).** ARTIGANE n'est contrôlée par aucune entreprise (trois branches familiales sous 30 % chacune, sans pacte ni holding ; fonds 22 % ; cadres 16 %) : l'exemption de la société incluse dans les comptes consolidés d'une entreprise qui la contrôle ne peut jouer [V L. 233-17 1°] (0,25). L'ensemble formé par ARTIGANE et les entreprises qu'elle contrôle (GAVERDIS ; SAVELINE depuis 2026 ; non ARRALDE, seulement sous influence notable) est un **grand groupe** : il dépasse à la clôture d'au moins deux des trois critères les seuils de 30 000 000 € de total du bilan, 60 000 000 € de chiffre d'affaires net et 250 salariés, et ce **à la clôture de deux exercices consécutifs** ; il les dépasse tous les trois en 2025 (96 M€, 171 M€, 705 salariés) et en 2026 (111 M€, 186 M€, 760 salariés) [V L. 233-17 2°, L. 230-2 3°, D. 230-2 2° et dernier alinéa ; F03 § 1.1] (0,5). L'exemption pour intérêt négligeable ne vise pas des filiales de cette taille [V L. 233-17-1].
- **Référentiel (0,25).** Aucun titre d'ARTIGANE n'est admis aux négociations sur un marché réglementé : les normes IFRS adoptées par l'Union ne sont pas obligatoires ; le groupe applique le règlement ANC n° 2020-01 et pourrait opter pour les IFRS adoptées [V règlement (CE) n° 1606/2002, art. 4 ; L. 233-24 ; F03 § 1.2].

#### b. Pourquoi le groupe contrôle GAVERDIS (1,5 pt)

- **Le contrôle est un pouvoir (0,5).** Le règlement ANC définit le contrôle exclusif comme le **pouvoir de diriger les politiques financière et opérationnelle** d'une entité afin de tirer avantage de ses activités ; il résulte notamment de la détention, directe ou indirecte, de la **majorité des droits de vote** [V ANC 2020-01, art. 211-3, p. 12-13 ; L. 233-16 II 1° ; F03 § 2]. Le critère est donc le **vote** dans les décisions qui désignent les dirigeants et fixent les politiques, non la propriété économique des titres ni le droit aux dividendes.
- **Application aux actions démembrées (0,5).** Les statuts de GAVERDIS attribuent le vote au nu-propriétaire, sauf pour l'affectation des bénéfices, réservée à l'usufruitier (annexe 1.2), règle conforme à la loi [V C. civ. art. 1844, al. 3 et 4 ; F03 § 26]. Dans les décisions qui désignent et révoquent le président et approuvent le budget, ARTIGANE vote donc avec ses 40 % de pleine propriété **et** ses 20 % de nue-propriété : 60 % des voix, contre 40 % dispersés entre quatorze éleveurs. Elle nomme le président qui dirige GAVERDIS : c'est un **contrôle exclusif de droit**. Que l'usufruitier perçoive les dividendes éventuels des 20 % jusqu'en 2033 ne lui donne aucun pouvoir sur la gestion. Dans la seule décision d'affectation des bénéfices, ARTIGANE ne dispose que de 40 % des voix : ce droit protège l'usufruitier, titulaire des fruits, mais ne lui donne pas le pouvoir de diriger l'exploitation, les investissements ni le financement ; le manuel ne retient d'ailleurs pas ce vote pour le pourcentage de contrôle (annexe 1.3).
- **Cadre conceptuel : pertinence et image fidèle (0,5).** Selon le cadre conceptuel de l'IASB, une information financière utile doit être **pertinente** et donner une **image fidèle** (représentation fidèle) de ce qu'elle prétend représenter : ce sont les deux caractéristiques fondamentales ; en 2018, l'IASB y a précisé le rôle de la **prééminence de la substance** [V Project Summary, p. 6 ; F03 § 7.2 et § 17]. Représenter fidèlement GAVERDIS, c'est montrer ce que le groupe dirige en substance (le pouvoir de désigner le président et d'approuver le budget), non la seule forme juridique des droits sur les actions ; c'est aussi l'information pertinente pour le fonds, qui apprécie les ressources que la direction du groupe pilote. En droit français, les comptes consolidés doivent de même donner une **image fidèle** du patrimoine, de la situation financière et du résultat de l'ensemble constitué par les entreprises comprises dans la consolidation [V L. 233-21 ; F03 § 18.1]. Ils décrivent les ressources que le groupe **dirige**, quelle que soit la forme juridique de ses droits : c'est la traduction de la réalité économique de l'ensemble plutôt que de l'apparence juridique de la propriété (le règlement ANC n'énonce pas ce principe en termes généraux, mais le met en œuvre par sa définition du contrôle ; en IFRS, les méthodes doivent traduire la réalité économique des transactions [V IAS 8 § 10 b) ii) ; F03 § 12 et § 26, application S]). Il n'y a donc pas d'« habillage » : l'intégration globale reprend 100 % des actifs, des dettes et du chiffre d'affaires de GAVERDIS parce que le groupe les dirige, et elle montre séparément la part des intérêts minoritaires (40 %). Le pourcentage d'intérêt retenu (60 %) suit la même logique : la nue-propriété donne vocation aux réserves, que GAVERDIS ne distribue pas, et à la pleine propriété en 2033 (règle du manuel, annexe 1.3).

---

### 1.2 Périmètre et pourcentages au 31/12/2026 (2,5 pts)

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe | % des intérêts minoritaires |
|---|---:|---|---|---:|---:|
| GAVERDIS | 40 + 20 = 60 % | Contrôle exclusif (majorité des droits de vote) | Intégration globale | 40 + 20 = 60 % | 40 % |
| ARRALDE | 10 + 25 = 35 % | Influence notable | Mise en équivalence | 10 + 60 % × 25 = 25 % | 35 – 25 = 10 % |
| SAVELINE | 80 % | Contrôle exclusif | Intégration globale | 80 % | 20 % |

Tableau : 1 (0,25 par ligne et 0,25 pour la colonne des minoritaires).

- **Actions démembrées (0,75).** Le règlement ANC ne traite pas des actions démembrées [V absence vérifiée, F03 § 6 point 3] : le groupe applique la règle de son manuel (annexe 1.3). **Contrôle** : droits de vote exercés dans les décisions qui désignent les dirigeants, soit les 20 % de nue-propriété, puisque les statuts y donnent le vote au nu-propriétaire (0,25). **Intérêt** : actions détenues en pleine propriété et en nue-propriété, soit 60 % ; l'usufruitier n'a droit qu'aux bénéfices distribués pendant l'usufruit, et GAVERDIS n'en distribue aucun en 2026 (0,25). Ce n'est pas une règle de l'ANC, mais une convention du groupe, à décrire dans l'annexe (question 1.10 b) ; un dividende de GAVERDIS ferait apparaître la part de l'usufruitier comme une distribution à un associé extérieur (0,25).
- **ARRALDE (0,75).** Pour le **contrôle**, on fait masse des droits de vote détenus par ARTIGANE et par les entités qu'elle contrôle exclusivement : 10 % + 25 % (GAVERDIS est contrôlée) = 35 % ; on additionne sans multiplier [V art. 211-6, p. 14 ; F03 § 4.1] (0,25). Avec 35 % des voix et deux sièges sur six au comité de direction (désignés par GAVERDIS), le groupe participe aux décisions sans les imposer : ADOURÈNE Éleveurs détient 65 % et désigne la majorité. Influence notable, présumée dès 20 % [V art. 211-5 ; F03 § 2] ; mise en équivalence [V art. 221-1, 221-4] (0,25). Pour l'**intérêt**, on multiplie les pourcentages de capital le long de chaque chaîne : 10 % + 60 % × 25 % = 25 % ; les 10 % restants de la participation (40 % × 25 %) reviennent aux minoritaires de GAVERDIS (0,25).

---

### 1.3 Ce que montrent les méthodes ; réponse à la troisième question (1,5 pt)

**Les trois méthodes (0,75).**
- **Intégration globale (GAVERDIS, SAVELINE)** : leurs actifs, dettes, produits et charges sont repris à 100 %, après retraitements et éliminations ; la part des autres associés figure en **intérêts minoritaires**, dans les capitaux propres (40 % de GAVERDIS, 20 % de SAVELINE) et dans le résultat [V art. 221-2 ; F03 § 3] (0,5).
- **Mise en équivalence (ARRALDE)** : ni son chiffre d'affaires ni ses dettes ne sont repris ; ses titres sont remplacés par une **ligne d'actif** (titres mis en équivalence, 1 470 000 €) et sa quote-part de résultat figure sur **une ligne** du compte de résultat (225 400 €, question 1.9 c) [V art. 221-4, 262-3 ; F14 § 1.2-1.3] (0,25).

**Réponse à M. LAFFITEAU (0,75), sans calcul.**
- Si les statuts donnaient à l'usufruitier le vote dans toutes les décisions ordinaires (dérogation que la loi permet [V C. civ. art. 1844, al. 4]), ARTIGANE ne disposerait plus que de **40 %** des voix pour désigner le président : pas de majorité, et la présomption de contrôle par la désignation des dirigeants exige une fraction **supérieure** à 40 % [V art. 211-3, p. 13]. Faute d'autre élément, le groupe aurait une **influence notable** sur GAVERDIS, mise en équivalence (0,25).
- GAVERDIS n'étant plus contrôlée, ses 25 % de voix dans ARRALDE ne s'ajouteraient plus à ceux d'ARTIGANE [V art. 211-6] : 10 % seulement, sans siège ni dirigeant commun, avec des achats inférieurs à 4 % du chiffre d'affaires d'ARRALDE : ni influence notable ni contrôle ; ARRALDE **sortirait du périmètre**, ses titres resteraient au coût (240 000 €) (0,25).
- Conséquences : le chiffre d'affaires consolidé perdrait les ventes de GAVERDIS aux tiers (ses ventes au groupe sont déjà éliminées) ; ses emprunts et ses autres dettes disparaîtraient du bilan consolidé ; les intérêts minoritaires de GAVERDIS disparaîtraient ; une ligne de titres mis en équivalence et une quote-part de résultat la représenteraient. La part du groupe dans ses capitaux propres et dans son résultat serait pour l'essentiel la même (même pourcentage d'intérêt), mais les opérations avec ARTIGANE ne seraient plus éliminées comme entre sociétés intégrées. ARTIGANE resterait tenue de consolider, puisqu'elle contrôle SAVELINE (0,25).

---

### 1.4 Processus de consolidation (2 pts)

| Étape | Contenu pour 2026 |
|---|---|
| 1. Instructions et calendrier | Périmètre, pourcentages et méthodes arrêtés (question 1.2) ; manuel, liasses et dates de remise transmis aux sociétés |
| 2. Remontée des comptes | Liasses d'ARTIGANE, de GAVERDIS et de SAVELINE ; liasse d'ARRALDE, dont les comptes sont **retraités selon les méthodes du groupe** avant la mise en équivalence |
| 3. Retraitements des comptes individuels | Élimination des dérogatoires d'ARTIGANE (C1) ; homogénéisation des comptes de GAVERDIS (C2, C3) |
| 4. Évaluation à l'entrée de SAVELINE | Coût d'acquisition des titres (C6) ; actifs et passifs identifiables à leur valeur d'entrée au 01/01/2026, écarts d'évaluation et leur amortissement (C7) |
| 5. Cumul et éliminations des opérations internes | Cumul des comptes retraités d'ARTIGANE, de GAVERDIS et de SAVELINE ; loyers (C4) ; marge d'ARRALDE en stock (C5) |
| 6. Élimination des titres, partage et mise en équivalence | GAVERDIS (C10), SAVELINE et son écart d'acquisition (C8, C9), ARRALDE (C11) |
| 7. États et annexe | Bilan, compte de résultat, annexe (question 1.10) |

Tableau : 1 (ordre des sept étapes 0,5 ; traitements des questions 1.5 à 1.9 correctement situés 0,5).

**Comptes d'ARRALDE homogénéisés (0,5)** : les règles de l'intégration globale servent à évaluer les capitaux propres et les résultats des entités mises en équivalence [V art. 262-1, p. 49] ; la valeur d'équivalence est la quote-part des capitaux propres **retraités** [V art. 262-3]. **Évaluation de SAVELINE avant le partage (0,5)** : le partage et l'écart d'acquisition reposent sur l'actif net réévalué à la date d'acquisition [V art. 231-9, 232-1 ; F05 § 1.2] ; l'entrée au 1er janvier ne laisse aucun résultat antérieur à isoler. Chaque société est consolidée directement dans les comptes d'ARTIGANE, avec ses pourcentages d'intérêt [V art. 222-1 ; F03 § 3].

---

### 1.5 Amortissements dérogatoires et frais d'acquisition des titres SAVELINE (3,5 pts)

#### a. Origine et montant (0,75 pt)

Les frais d'acquisition de titres de participation (droits de mutation, honoraires, commissions, frais d'actes) ne sont pas déductibles l'année où ils sont engagés : ils sont incorporés au prix de revient des titres, et cette fraction peut être **amortie sur cinq ans** à compter de l'acquisition [V CGI art. 209, VII ; F04 § 15 ; annexe 1.5]. Les titres de participation ne sont pas amortis dans les comptes : cette déduction purement fiscale prend la forme d'**amortissements dérogatoires**, provision réglementée [V PCG art. 214-8 ; F04 § 15] (0,5). Dotation de 2026 : 200 000 / 5 = **40 000 €**, année entière (acquisition le 01/01/2026) ; stock au 31/12/2026 : 40 000 € (0,25).

#### b. Élimination et incidence (2 pts)

Les écritures passées pour la seule application de la législation fiscale sont éliminées [V ANC 2020-01, art. 272-1, p. 53 ; F04 R1]. La dotation, déduite fiscalement, n'est pas une charge pour le groupe : différence temporaire imposable, **impôt différé passif** de 25 % [V art. 272-8, p. 57] (0,25).

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Avant impôt | 0 | + 40 000 | 40 000 (provision annulée) |
| Impôt différé passif | 0 | – 10 000 | IDP 10 000 |
| **Net** | **0** | **+ 30 000** | **30 000** |

**C1 (bilan) et C1R (compte de résultat), 1,25 pt**

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires | 40 000 | |
| RST.ARTIGANE Résultat ARTIGANE (40 000 × 75 %) | | 30 000 |
| IDP Impôt différé passif (40 000 × 25 %) | | 10 000 |
| *C1 – Élimination des dérogatoires* | **40 000** | **40 000** |
| CH_ID Charge d'impôt différé | 10 000 | |
| RES_CR Résultat | 30 000 | |
| 68725 Dotations aux provisions réglementées – amortissements dérogatoires | | 40 000 |
| *C1R – Annulation de la dotation de 2026* | **40 000** | **40 000** |

**Incidence (0,5).** Résultat consolidé : **+ 30 000 €**, entièrement au groupe (ARTIGANE est la société mère). Capitaux propres : la provision de 40 000 €, comprise dans les capitaux propres individuels d'ARTIGANE, est remplacée par 30 000 € de résultat et 10 000 € d'impôt différé passif ; les capitaux propres consolidés sont inférieurs de 10 000 € aux capitaux propres individuels provisions réglementées comprises. Le retraitement est réservé aux sociétés intégrées globalement ; ARTIGANE en est la mère.

#### c. Frais d'acquisition des titres et économie d'impôt (0,75 pt)

Dans les comptes consolidés, les frais entrent dans le **coût d'acquisition des titres pour leur montant net de l'économie d'impôt** : 6 400 000 + 200 000 × 75 % = 6 550 000 € [V art. 231-2, p. 20 ; F05 § 1.1 ; montant noté en 1.8 a]. L'économie de 50 000 € n'est pas obtenue en 2026 mais sur cinq ans, au rythme de la déduction fiscale ; le manuel l'inscrit en **impôt différé actif** à l'acquisition (C6) (0,25 pour le principe des frais nets d'impôt et de l'économie étalée). Le lien avec la question 1.5 b est direct : la déduction de 2026 (40 000 €) a procuré une économie d'impôt exigible de 10 000 €, et l'impôt différé passif de 10 000 € constaté sur les dérogatoires représente cette part de l'économie déjà obtenue. Pour ARTIGANE, les deux se compensent : impôt différé actif net de 50 000 – 10 000 = **40 000 €** = 25 % × (200 000 – 40 000), économie restant à obtenir ; et les frais n'ont aucun effet sur le résultat consolidé de 2026 (charge de 40 000 et économie de 10 000 dans les comptes individuels, annulées par C1) (0,5 pour le lien entre l'économie d'impôt et l'impôt différé passif des dérogatoires) [F04 § 18, convention du manuel].

---

### 1.6 Homogénéisation des comptes de GAVERDIS (6 pts)

#### a. Tableaux des incidences (3 pts)

**Frais de premier établissement (1,5).** Le groupe comptabilise en charges les frais de constitution, de transformation et de premier établissement [V art. 272-5, p. 54 ; PCG art. 212-9 ; F04 R5] ; les frais de prospection et de publicité de GAVERDIS, inscrits à l'actif, sont annulés. Amortissements : 180 000 / 5 = 36 000 € par an ; 2025 : 36 000 × 6/12 = 18 000 € ; valeur nette au 31/12/2025 : 162 000 € ; au 31/12/2026 : 126 000 €.

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Avant impôt | – 162 000 | + 36 000 (dotation annulée) | – 126 000 |
| Impôt différé (actif) | + 40 500 | – 9 000 | IDA 31 500 |
| **Net** | **– 121 500** | **+ 27 000** | **– 94 500** |

Sens de l'impôt différé : les frais restent déductibles au rythme de l'amortissement des comptes individuels (base fiscale : 126 000 €) alors que leur valeur consolidée est nulle : différence temporaire déductible, **impôt différé actif** [V art. 272-8, p. 57 ; hypothèse de l'annexe 1.4].

**Frais d'acquisition du bâtiment (1,5).** Le groupe inclut les droits de mutation, honoraires, commissions et frais d'actes dans le coût de l'immobilisation [V art. 272-6, p. 54-55 ; PCG art. 213-8 ; F04 R4] : 68 000 + 22 000 + 30 000 = 120 000 €, amortis sur 20 ans depuis le 01/07/2025 : 6 000 € par an ; 2025 : 3 000 € ; valeur nette au 31/12/2025 : 117 000 € ; au 31/12/2026 : 111 000 €.

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Avant impôt | + 117 000 | – 6 000 (dotation) | + 111 000 |
| Impôt différé (passif) | – 29 250 | + 1 500 | IDP 27 750 |
| **Net** | **+ 87 750** | **– 4 500** | **+ 83 250** |

Sens de l'impôt différé : les frais ont été déduits en 2025 (base fiscale nulle) alors que le groupe les porte à l'actif pour 111 000 € : différence temporaire imposable, **impôt différé passif** (dépense immobilisée immédiatement déductible) [V art. 272-8 ; F04 R4].

Barème de chaque tableau : dotations et valeurs nettes 0,5 ; répartition réserves / résultat 0,5 ; impôt différé et son sens 0,5.

#### b. Écritures (2 pts)

**C2 et C2R – frais de premier établissement (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2801 Amortissements des frais d'établissement (18 000 + 36 000) | 54 000 | |
| IDA Impôt différé actif (126 000 × 25 %) | 31 500 | |
| RSV.GAVERDIS Réserves GAVERDIS (162 000 – 40 500) | 121 500 | |
| 2012 Frais de premier établissement | | 180 000 |
| RST.GAVERDIS Résultat GAVERDIS (36 000 – 9 000) | | 27 000 |
| *C2 – Annulation des frais de premier établissement* | **207 000** | **207 000** |
| CH_ID Charge d'impôt différé (36 000 × 25 %) | 9 000 | |
| RES_CR Résultat | 27 000 | |
| 68111 Dotations aux amortissements des immobilisations incorporelles et frais d'établissement | | 36 000 |
| *C2R – Annulation de la dotation de 2026* | **36 000** | **36 000** |

**C3 et C3R – frais d'acquisition du bâtiment (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2131 Bâtiments (frais d'acquisition) | 120 000 | |
| RST.GAVERDIS Résultat GAVERDIS (6 000 – 1 500) | 4 500 | |
| 2813 Amortissements des constructions (3 000 + 6 000) | | 9 000 |
| IDP Impôt différé passif (111 000 × 25 %) | | 27 750 |
| RSV.GAVERDIS Réserves GAVERDIS (117 000 – 29 250) | | 87 750 |
| *C3 – Frais d'acquisition du bâtiment incorporés au coût* | **124 500** | **124 500** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 6 000 | |
| CH_ID Produit d'impôt différé (6 000 × 25 %) | | 1 500 |
| RES_CR Résultat | | 4 500 |
| *C3R – Amortissement de 2026 des frais incorporés* | **6 000** | **6 000** |

Les frais comptabilisés en charges en 2025 l'ont été dans le résultat de 2025, aujourd'hui dans les réserves : aucune écriture ne touche les charges de 2026, hormis la dotation.

#### c. Incidence globale (1 pt)

| | Réserves | Résultat | Capitaux propres |
|---|---:|---:|---:|
| Frais de premier établissement | – 121 500 | + 27 000 | – 94 500 |
| Frais du bâtiment | + 87 750 | – 4 500 | + 83 250 |
| **Total GAVERDIS** | **– 33 750** | **+ 22 500** | **– 11 250** |
| Part du groupe (60 %) | – 20 250 | + 13 500 | – 6 750 |
| Intérêts minoritaires (40 %) | – 13 500 | + 9 000 | – 4 500 |

Les retraitements modifient les capitaux propres **de GAVERDIS** avant leur partage : ils sont répartis au pourcentage d'intérêt (60 / 40), non imputés au seul groupe (0,5 pour les totaux, 0,5 pour le partage).

---

### 1.7 Opérations internes (4,5 pts)

#### a. Loyers des salles de gavage (1,5 pt)

Les produits et charges réciproques entre sociétés intégrées globalement sont éliminés en totalité [V art. 251-1, p. 45 ; F04 R14].

| Compte | Débit | Crédit |
|---|---:|---:|
| 7083 Locations diverses (ARTIGANE) | 216 000 | |
| 6132 Locations immobilières (GAVERDIS) | | 216 000 |
| *C4 – Élimination des loyers de 2026* | **216 000** | **216 000** |

Écriture : 0,75. **Incidence (0,75)** : aucune sur le résultat consolidé, le produit et la charge disparaissant ensemble (opération sans incidence sur le résultat, art. 251-1) ; aucune sur sa répartition : l'élimination porte sur des postes du compte de résultat sans modifier les résultats partagés, et le résultat de GAVERDIS partagé à 60 / 40 reste celui qui supporte le loyer ; les minoritaires de GAVERDIS supportent 40 % d'un loyer réellement payé à la société mère. Aucun solde n'étant dû au 31/12/2026, le bilan n'est pas touché.

#### b. Marge d'ARRALDE en stock (3 pts)

**Marges (0,5).** Taux de marge de 20 % du prix de vente, appliqué au stock évalué au prix d'achat par ARTIGANE : au 31/12/2025, 480 000 × 20 % = **96 000 €** ; au 31/12/2026, 720 000 × 20 % = **144 000 €**.

**Pourcentage (0,5).** Les résultats internes compris dans les stocks et provenant d'opérations entre une entité mise en équivalence et une entité intégrée globalement sont éliminés **à hauteur du pourcentage de participation détenu par le groupe dans le capital de l'entité mise en équivalence** [V art. 262-4, p. 49-50 ; F04 R14] : 35 % (10 % par ARTIGANE, 25 % par GAVERDIS, société intégrée) ; les 65 % d'ADOURÈNE Éleveurs sont une marge réalisée avec un associé extérieur. La part du groupe dans cette élimination est de 25 % (pourcentage d'intérêt), celle des minoritaires de GAVERDIS de 10 %, comme pour la valeur d'équivalence (question 1.9 c). Le manuel impute l'élimination sur les **stocks d'ARTIGANE**, qui contiennent le résultat, et son effet net d'impôt sur la ligne du résultat des entités mises en équivalence, puisque la marge est un résultat d'ARRALDE (annexe 1.3 ; F04 § 18).

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Marge éliminée (35 %) | – 33 600 | – 16 800 | stock – 50 400 |
| Impôt différé actif (25 %) | + 8 400 | + 4 200 | IDA 12 600 |
| **Net** | **– 25 200** | **– 12 600** | **– 37 800** |
| dont part du groupe (25 %) | – 18 000 | – 9 000 | – 27 000 |
| dont intérêts minoritaires (10 %) | – 7 200 | – 3 600 | – 10 800 |

Tableau : 0,75. La valeur consolidée du stock (720 000 – 50 400) est inférieure à sa base fiscale chez ARTIGANE (720 000) : différence déductible, impôt différé actif [V art. 272-8]. La marge du stock d'ouverture, éliminée en 2025, est réalisée en 2026 (stock consommé) : elle est retirée des réserves et rendue au résultat de 2026, d'où une variation nette de 48 000 × 35 % = 16 800 €.

**C5 (bilan) et C5R (compte de résultat), 0,75 pt**

| Compte | Débit | Crédit |
|---|---:|---:|
| IDA Impôt différé actif (50 400 × 25 %) | 12 600 | |
| RSV_G Réserves consolidées – part du groupe (96 000 × 25 % × 75 %) | 18 000 | |
| RST_G Résultat consolidé – part du groupe (48 000 × 25 % × 75 %) | 9 000 | |
| RSV_M Intérêts minoritaires – réserves (96 000 × 10 % × 75 %) | 7 200 | |
| RST_M Intérêts minoritaires – résultat (48 000 × 10 % × 75 %) | 3 600 | |
| 31 Matières premières et fournitures (ARTIGANE, 144 000 × 35 %) | | 50 400 |
| *C5 – Marge d'ARRALDE comprise dans les stocks* | **50 400** | **50 400** |
| QP_MEE Résultat net lié aux entités mises en équivalence | 12 600 | |
| RES_CR Résultat | | 12 600 |
| *C5R – Marge de l'exercice, nette d'impôt* | **12 600** | **12 600** |

**Incidence (0,5).** Réserves consolidées – 18 000 € et intérêts minoritaires (réserves) – 7 200 € ; résultat part du groupe – 9 000 € et résultat des minoritaires – 3 600 € ; la ligne du résultat des entités mises en équivalence passe de 238 000 à **225 400 €**. Les achats de foie gras cru (charge d'ARTIGANE) et les ventes d'ARRALDE (non cumulées) ne sont pas éliminés : seule la marge comprise dans un actif du groupe l'est.

---

### 1.8 SAVELINE : coût d'acquisition et écarts (7 pts)

#### a. Coût d'acquisition (1,5 pt)

Rémunération remise au vendeur augmentée des coûts directement imputables (droits d'enregistrement, honoraires de conseils externes), nets de l'économie d'impôt [V art. 231-2, 231-3, p. 20 ; F05 § 1.1 ; manuel] : 6 400 000 + 200 000 × (1 – 25 %) = **6 550 000 €** (0,75 ; `JUR-G02` : ni 6 400 000, frais omis, ni 6 600 000, frais bruts).

| Compte | Débit | Crédit |
|---|---:|---:|
| IDA Impôt différé actif – économie d'impôt sur les frais (200 000 × 25 %) | 50 000 | |
| 261.ARTIGANE Titres de participation SAVELINE | | 50 000 |
| *C6 – Titres ramenés à 6 550 000 €, 0,75* | **50 000** | **50 000** |

Les frais sont déjà dans le coût des titres des comptes individuels : seule l'économie d'impôt, à obtenir sur cinq ans, est reclassée en impôt différé actif (question 1.5 c). L'écriture n'a d'effet ni sur les réserves ni sur le résultat.

#### b. Actif net réévalué et écart d'acquisition (2,5 pts)

| Élément au 01/01/2026 | Montant |
|---|---:|
| Capital | 1 500 000 |
| Réserves | 3 900 000 |
| **Capitaux propres à la date d'acquisition** | **5 400 000** |
| Écart d'évaluation du terrain (700 000 – 300 000) | + 400 000 |
| Écart d'évaluation de l'atelier de cuisson (2 760 000 – 1 800 000) | + 960 000 |
| Impôt différé passif ((400 000 + 960 000) × 25 %) | – 340 000 |
| **Actif net réévalué** | **6 420 000** |

Tableau : 1,5 (dont impôt différé, terrain compris selon le manuel, 0,5) [V art. 231-9, 232-1, 272-13 ; F05 § 1.2]. **Écart d'acquisition (0,5)** : 6 550 000 – 80 % × 6 420 000 = 6 550 000 – 5 136 000 = **1 414 000 €** [V art. 231-9, p. 22]. **Répartition des écarts (0,5)** : les actifs identifiables sont inscrits pour la totalité de leur valeur d'entrée et les droits des minoritaires sont calculés sur l'actif net réévalué [V art. 232-1, p. 24] : les écarts nets d'impôt (1 020 000 €) reviennent pour 816 000 € au groupe et pour 204 000 € aux minoritaires ; l'écart d'acquisition, lui, ne concerne que la part du groupe (pas de goodwill des minoritaires en ANC, F05 § 1.3).

#### c. Amortissements et écritures (3 pts)

**Écart d'acquisition (0,5).** L'analyse documentée conclut à une durée d'utilisation **limitée**, estimée de manière fiable à 7 ans (contrats jusqu'au 31/12/2032) : l'écart est amorti linéairement sur cette durée ; ce n'est pas une option [V art. 231-11 et IR3, p. 23 ; F05 § 1.3]. Dotation de 2026 : 1 414 000 / 7 = **202 000 €**, au seul groupe, sur la ligne dédiée du résultat d'exploitation ; aucun impôt différé sur l'écart d'acquisition [V art. 272-10].

**Atelier de cuisson (0,5).** 960 000 / 12 = **80 000 €** ; impôt différé 20 000 € ; net 60 000 €, partagé avec le résultat de SAVELINE (48 000 € groupe, 12 000 € minoritaires). Le terrain n'est pas amorti : son impôt différé passif (100 000 €) reste entier.

**C7 et C7R – écarts d'évaluation (1,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2115 Terrains bâtis (700 000 – 300 000) | 400 000 | |
| 2131 Bâtiments – atelier de cuisson (2 760 000 – 1 800 000) | 960 000 | |
| RST.SAVELINE Résultat SAVELINE (80 000 × 75 %) | 60 000 | |
| 2813 Amortissements des constructions | | 80 000 |
| IDP Impôt différé passif ((400 000 + 880 000) × 25 %) | | 320 000 |
| RSV.SAVELINE Réserves SAVELINE (1 360 000 – 340 000) | | 1 020 000 |
| *C7 – Écarts d'évaluation de SAVELINE* | **1 420 000** | **1 420 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 80 000 | |
| CH_ID Produit d'impôt différé (80 000 × 25 %) | | 20 000 |
| RES_CR Résultat | | 60 000 |
| *C7R – Amortissement de 2026 de l'écart sur l'atelier* | **80 000** | **80 000** |

**C9 et C9R – amortissement de l'écart d'acquisition (0,75 pt).** L'écart est inscrit par l'écriture d'élimination des titres (C8, question 1.9 b).

| Compte | Débit | Crédit |
|---|---:|---:|
| RST_G Résultat consolidé – part du groupe | 202 000 | |
| AMO_EA Amortissements de l'écart d'acquisition SAVELINE | | 202 000 |
| *C9 – Amortissement de 2026* | **202 000** | **202 000** |
| DOT_EA Dotations aux amortissements des écarts d'acquisition | 202 000 | |
| RES_CR Résultat | | 202 000 |
| *C9R – Dotation de 2026* | **202 000** | **202 000** |

Acquisition au 1er janvier : ni prorata, ni résultat antérieur à l'entrée, ni amortissement antérieur.

---

### 1.9 Partage des capitaux propres et mise en équivalence (10 pts)

#### a. GAVERDIS (3 pts)

Capitaux propres retraités : réserves 1 260 000 – 33 750 = 1 226 250 € ; résultat 840 000 + 22 500 = 862 500 € (question 1.6).

| | Total retraité | Groupe (60 %) | Minoritaires (40 %) |
|---|---:|---:|---:|
| Capital | 3 000 000 | 1 800 000 | 1 200 000 |
| Pertes à la prise de contrôle (01/07/2023) | – 300 000 | – 180 000 | – 120 000 |
| Réserves postérieures (1 260 000 + 300 000) | 1 560 000 | 936 000 | 624 000 |
| Retraitements, nets d'impôt (question 1.6) | – 33 750 | – 20 250 | – 13 500 |
| **Capitaux propres retraités hors résultat** | **4 226 250** | **2 535 750** | **1 690 500** |
| Élimination des titres (pleine propriété 1 200 000 + nue-propriété 420 000) | | – 1 620 000 | |
| **Réserves consolidées** | | **915 750** | **1 690 500** |
| **Résultat retraité de 2026** | **862 500** | **517 500** | **345 000** |

Tableau : 1,5. Aucun écart d'acquisition : le coût total des titres (1 620 000 €) égale 60 % des capitaux propres du 01/07/2023 (2 700 000 €), sans écart d'évaluation (annexe 1.7). Contrôle : 60 % × (4 226 250 – 2 700 000) = 915 750 €. Les titres en **nue-propriété** sont éliminés comme ceux en pleine propriété : ils représentent 20 % du capital compris dans le pourcentage d'intérêt. Intérêts minoritaires : 1 690 500 + 345 000 = **2 035 500 €**.

**C10 – Élimination des titres et partage (1,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM Capital GAVERDIS | 3 000 000 | |
| RSV.GAVERDIS Réserves GAVERDIS retraitées | 1 226 250 | |
| RST.GAVERDIS Résultat GAVERDIS retraité | 862 500 | |
| 261.ARTIGANE Titres GAVERDIS – pleine propriété | | 1 200 000 |
| 261.ARTIGANE Titres GAVERDIS – nue-propriété | | 420 000 |
| RSV_G Réserves consolidées – part du groupe (2 535 750 – 1 620 000) | | 915 750 |
| RSV_M Intérêts minoritaires – capital et réserves | | 1 690 500 |
| RST_G Résultat consolidé – part du groupe | | 517 500 |
| RST_M Intérêts minoritaires – résultat | | 345 000 |
| *C10* | **5 088 750** | **5 088 750** |

#### b. SAVELINE (3 pts)

Résultat retraité de 2026 : 720 000 – 60 000 = **660 000 €**.

| | Total retraité | Groupe (80 %) | Minoritaires (20 %) |
|---|---:|---:|---:|
| Capital | 1 500 000 | 1 200 000 | 300 000 |
| Réserves | 3 900 000 | 3 120 000 | 780 000 |
| Écarts d'évaluation nets d'impôt à l'entrée | 1 020 000 | 816 000 | 204 000 |
| **Capitaux propres retraités hors résultat** | **6 420 000** | **5 136 000** | **1 284 000** |
| Élimination des titres (coût d'acquisition) | | – 6 550 000 | |
| Écart d'acquisition inscrit à l'actif | | + 1 414 000 | |
| **Réserves consolidées** | | **0** | **1 284 000** |
| **Résultat retraité** | **660 000** | **528 000** | **132 000** |
| Amortissement de 2026 de l'écart d'acquisition | | – 202 000 | |
| **Résultat consolidé** | | **326 000** | **132 000** |

Tableau : 1,5. Les réserves de SAVELINE n'ont pas varié depuis l'acquisition : aucune réserve consolidée n'en provient. Intérêts minoritaires : 1 284 000 + 132 000 = **1 416 000 €**, écarts d'évaluation compris.

**C8 – Élimination des titres, écart d'acquisition et partage (1,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM Capital SAVELINE | 1 500 000 | |
| RSV.SAVELINE Réserves SAVELINE retraitées (3 900 000 + 1 020 000) | 4 920 000 | |
| RST.SAVELINE Résultat SAVELINE retraité | 660 000 | |
| EA Écart d'acquisition SAVELINE | 1 414 000 | |
| 261.ARTIGANE Titres SAVELINE (6 600 000 – 50 000) | | 6 550 000 |
| RSV_M Intérêts minoritaires – capital et réserves | | 1 284 000 |
| RST_G Résultat consolidé – part du groupe | | 528 000 |
| RST_M Intérêts minoritaires – résultat | | 132 000 |
| *C8* | **8 494 000** | **8 494 000** |

Avec C9, le résultat part du groupe issu de SAVELINE est de 528 000 – 202 000 = 326 000 €.

#### c. ARRALDE (3 pts)

**Valeur d'équivalence (0,75 : règle et montant 0,5, titres éliminés 0,25).** Les capitaux propres d'ARRALDE au 31/12/2026, retraités selon les méthodes du groupe, s'élèvent à 2 400 000 + 1 120 000 + 680 000 = 4 200 000 €. La consolidation directe doit donner les mêmes montants de capitaux propres, de résultat, de titres mis en équivalence et d'intérêts minoritaires qu'une consolidation conduite d'abord au niveau de GAVERDIS [V art. 262-2, p. 49] : les titres d'ARRALDE détenus par GAVERDIS sont mis en équivalence en totalité, et la part qui revient aux minoritaires de GAVERDIS figure en intérêts minoritaires. Valeur d'équivalence : 35 % × 4 200 000 = **1 470 000 €**, en remplacement des titres d'ARTIGANE (240 000 €) et de GAVERDIS (600 000 €), soit 840 000 € (0,25). Aucun écart d'évaluation ni d'acquisition (entrée au 01/07/2023 avec des capitaux propres égaux au capital, titres souscrits au nominal) [V art. 262-2 ; F05 § 4].

| | 100 % | Groupe (25 %) | Minoritaires (10 %) | Total (35 %) |
|---|---:|---:|---:|---:|
| Capital et réserves | 3 520 000 | 880 000 | 352 000 | 1 232 000 |
| Titres éliminés (ARTIGANE 240 000 ; GAVERDIS 600 000 × 60 % / 40 %) | | – 600 000 | – 240 000 | – 840 000 |
| **Réserves** | | **280 000** | **112 000** | **392 000** |
| **Résultat de 2026** | 680 000 | **170 000** | **68 000** | **238 000** |
| **Valeur d'équivalence** | 4 200 000 | | | **1 470 000** |

Tableau : 1. Contrôle : 1 470 000 – 840 000 = 630 000 = 392 000 + 238 000 €.

**C11 (bilan) et C11R (compte de résultat), 0,75 pt**

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence (35 % × 4 200 000) | 1 470 000 | |
| 261.ARTIGANE Titres ARRALDE | | 240 000 |
| 261.GAVERDIS Titres ARRALDE | | 600 000 |
| RSV_G Réserves consolidées – part du groupe | | 280 000 |
| RSV_M Intérêts minoritaires – réserves | | 112 000 |
| RST_G Résultat consolidé – part du groupe | | 170 000 |
| RST_M Intérêts minoritaires – résultat | | 68 000 |
| *C11 – Mise en équivalence d'ARRALDE* | **1 470 000** | **1 470 000** |
| RES_CR Résultat | 238 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence | | 238 000 |
| *C11R – Quote-part du résultat* | **238 000** | **238 000** |

**Ligne du compte de résultat (0,5).** 238 000 – 12 600 (marge de l'exercice, nette d'impôt, C5R) = **225 400 €**, dont 170 000 – 9 000 = 161 000 € pour le groupe et 68 000 – 3 600 = 64 400 € pour les minoritaires. La marge n'affecte pas la valeur d'équivalence : le manuel l'impute sur les stocks (question 1.7 b) [V art. 262-3, 262-4].

#### d. Capitaux propres consolidés (1 pt)

| | Réserves | Résultat |
|---|---:|---:|
| ARTIGANE, comptes individuels | 31 500 000 | 4 260 000 |
| Dérogatoires éliminés (C1) | | + 30 000 |
| GAVERDIS (C10) | + 915 750 | + 517 500 |
| SAVELINE (C8, C9 ; écart d'acquisition à l'actif) | 0 | + 326 000 |
| ARRALDE (C11) | + 280 000 | + 170 000 |
| Marge d'ARRALDE éliminée (C5) | – 18 000 | – 9 000 |
| **Part du groupe** | **32 677 750** | **5 294 500** |

Capitaux propres part du groupe : 9 000 000 + 32 677 750 + 5 294 500 = **46 972 250 €** (0,5). Intérêts minoritaires : GAVERDIS 2 035 500 + SAVELINE 1 416 000 + ARRALDE 180 000 – marge 10 800 = **3 620 700 €**, dont résultat 345 000 + 132 000 + 68 000 – 3 600 = 541 400 € (0,5). Capitaux propres de l'ensemble : 50 592 950 € ; résultat de l'ensemble : 5 835 900 €. Les loyers éliminés (C4) n'ont aucun effet. Le capital consolidé est celui d'ARTIGANE, celui des filiales étant éliminé avec les titres.

---

### 1.10 Bilan consolidé et annexe (5 pts)

#### a. Bilan consolidé simplifié au 31/12/2026 (3 pts)

| Actif | Montant | Justification |
|---|---:|---|
| Immobilisations incorporelles (dont écart d'acquisition 1 212 000) | 1 916 000 | 830 000 – frais de premier établissement 126 000 (C2) + écart d'acquisition 1 414 000 – 202 000 |
| Immobilisations corporelles | 39 391 000 | 38 000 000 + frais du bâtiment 120 000 – 9 000 (C3) + terrain 400 000 + atelier 960 000 – 80 000 (C7) |
| Titres de participation | 0 | 9 060 000 éliminés : GAVERDIS 1 620 000, SAVELINE 6 600 000 (– 50 000 en C6, puis 6 550 000 en C8), ARRALDE 840 000 |
| Autres immobilisations financières | 310 000 | donné |
| Titres mis en équivalence | 1 470 000 | ARRALDE (C11) |
| Stocks et en-cours | 23 349 600 | 23 400 000 – marge d'ARRALDE 50 400 (C5) |
| Clients et comptes rattachés | 27 000 000 | donné |
| Autres créances (dont impôts différés actifs 56 350) | 3 556 350 | 3 500 000 + IDA nets : ARTIGANE 50 000 + 12 600 – 10 000 = 52 600 ; GAVERDIS 31 500 – 27 750 = 3 750 |
| Disponibilités | 8 900 000 | donné |
| **Total** | **105 892 950** | |

| Passif | Montant | Justification |
|---|---:|---|
| Capital | 9 000 000 | celui d'ARTIGANE |
| Réserves consolidées | 32 677 750 | question 1.9 d |
| Résultat consolidé – part du groupe | 5 294 500 | question 1.9 d |
| **Capitaux propres – part du groupe** | **46 972 250** | |
| Provisions réglementées | — | éliminées (C1) |
| Intérêts minoritaires | 3 620 700 | question 1.9 d (dont résultat 541 400) |
| Provisions | 1 580 000 | donné |
| Emprunts et dettes financières | 32 100 000 | donné |
| Fournisseurs et comptes rattachés | 14 200 000 | donné |
| Autres dettes (dont impôts différés passifs 320 000) | 7 420 000 | 7 100 000 + IDP de SAVELINE (terrain 100 000 + atelier 220 000) |
| **Total** | **105 892 950** | |

Répartition : écart d'acquisition et immobilisations incorporelles 0,5 ; immobilisations corporelles 0,5 ; titres de participation et titres mis en équivalence 0,5 ; stocks 0,25 ; impôts différés compensés par société [V art. 272-14, p. 59] 0,5 ; capitaux propres part du groupe et intérêts minoritaires, présentés dans une rubrique distincte [V art. 281-1, p. 66 ; F14 § 1.2], 0,5 ; équilibre 0,25.

#### b. Informations de l'annexe (2 pts)

Aucune liste exhaustive n'est attendue.
- **Périmètre (0,75).** Nom et siège des entités consolidées, fraction de leur capital détenue directement et indirectement, méthode de consolidation : GAVERDIS (Mirande ; 60 %, dont 20 % en nue-propriété ; intégration globale), SAVELINE (Lectoure ; 80 % ; intégration globale), ARRALDE (Masseube ; 10 % directement et 25 % par GAVERDIS ; mise en équivalence) [V art. 282-3, p. 75 ; F14 § 10] ; critères retenus pour définir le périmètre [V art. 282-4] ; entrée de SAVELINE : coût d'acquisition, écart d'acquisition, modalités de détermination de sa durée d'utilisation (7 ans) et des valeurs d'entrée, incidence de l'acquisition sur les postes des états [V art. 282-7, p. 76-77 ; F14 § 17].
- **Actions démembrées (0,75).** Parmi les méthodes comptables [V art. 282-2, p. 75] : la règle du groupe (contrôle selon les droits de vote dans les décisions qui désignent les dirigeants ; intérêt sur les actions en pleine propriété et en nue-propriété ; traitement d'un éventuel dividende revenant à l'usufruitier). Le **jugement sur le contrôle** : clause des statuts de GAVERDIS donnant le vote au nu-propriétaire hors affectation des bénéfices, 60 % des voix pour désigner le président, usufruit jusqu'au 30/06/2033, absence de distribution ; l'écart entre la fraction du capital en pleine propriété (40 %) et la méthode retenue gagne à être expliqué [F14 § 10, application S ; voir aussi, en IFRS, les jugements importants sur le contrôle, IFRS 12 § 7-9, F03 § 25.3].
- **Notes liées (0,5).** Écarts d'acquisition : montant brut 1 414 000, amortissements 202 000, valeur nette 1 212 000, durée de 7 ans [V art. 282-22, p. 83 ; F14 § 13] ; titres mis en équivalence : activité d'ARRALDE et sa contribution aux postes consolidés et au résultat [V art. 282-24, p. 84].

---

### Réponses tolérées
- **1.1 a** : seuils comparés sur deux critères seulement, si les deux exercices consécutifs sont cités ; ensemble chiffré avec ARRALDE si le candidat conclut au dépassement : – 0,25.
- **1.1 b** : réponse fondée sur la représentation fidèle et la définition du contrôle sans employer l'expression « prééminence de la substance », ou sur l'image fidèle du Code de commerce plutôt que sur le cadre conceptuel (– 0,25), si le lien entre le vote du nu-propriétaire et la désignation du président est fait.
- **1.2** : minoritaires d'ARRALDE non indiqués (colonne laissée vide), si le pourcentage d'intérêt de 25 % est juste : – 0,25.
- **1.3** : influence notable sur GAVERDIS justifiée par le seul seuil de 20 %, sans examen de la présomption de l'art. 211-3 : – 0,25.
- **1.4** : autre découpage en étapes, si l'ordre retraitements, évaluation à l'entrée, cumul, éliminations, partage et mise en équivalence est justifié.
- **1.5 b, 1.5 c et 1.8 a** : impôt différé actif de 40 000 € (25 % × 160 000) inscrit directement à la clôture, sans impôt différé passif sur les dérogatoires, si le solde net est juste et le raisonnement donné : sans pénalité.
- **1.5 c et 1.8 a** : économie d'impôt sur les frais supposée obtenue en totalité en 2026 (pas d'impôt différé actif de 50 000), si le coût de 6 550 000 € est juste et l'hypothèse écrite : – 0,25 dans chaque question concernée.
- **1.6** : un seul tableau pour les deux retraitements, s'il distingue les deux impôts différés et leur sens.
- **1.7 b** : élimination calculée à 25 % (pourcentage d'intérêt) et imputée au seul groupe (stock – 36 000, IDA 9 000, réserves – 18 000, résultat – 9 000), si le pourcentage est justifié par l'art. 262-4 : – 0,5 ; contrepartie portée sur les titres mis en équivalence au lieu des stocks, si l'impôt différé et la répartition réserves / résultat sont justes : – 0,25 (le texte ne fixe pas le compte ; le manuel le fait).
- **1.9 c** : mise en équivalence au seul pourcentage d'intérêt (valeur d'équivalence 1 050 000 €, titres de GAVERDIS éliminés pour 60 % seulement), si le candidat explique le sort de la part des minoritaires de GAVERDIS : – 0,75.
- **1.10 a** : impôts différés présentés sur des lignes distinctes, sans compensation, si les montants sont justes : – 0,25.
- **Tous** : montants cohérents avec les erreurs antérieures du candidat (erreur non sanctionnée deux fois).

### Erreurs fréquentes
- **Obligation et contrôle** : obligation niée parce que la société n'est pas cotée ; seuils examinés sur un seul exercice ; IFRS jugées obligatoires (`JUR-F06`) ; contrôle apprécié sur le capital en pleine propriété (40 %) ou sur le droit aux dividendes ; usufruitier présenté comme associé de contrôle (`JUR-F07`).
- **Périmètre** : ARRALDE à 35 % d'intérêt, ou voix de GAVERDIS multipliées par 60 % pour le contrôle ; ARRALDE intégrée globalement « parce que le groupe détient plus du tiers » ; nue-propriété exclue du pourcentage d'intérêt alors que le manuel l'y inclut.
- **Dérogatoires et frais de titres** : dérogatoires maintenus « par prudence » ; impôt différé actif au lieu de passif sur leur élimination ; coût d'acquisition à 6 400 000 ou 6 600 000 € (`JUR-G02`) ; économie d'impôt comptée deux fois (impôt différé actif de 50 000 sans l'impôt différé passif sur les dérogatoires, ou l'inverse).
- **Homogénéisation** : frais de premier établissement annulés pour leur seul montant brut ; amortissement de 2025 sans prorata ; impôt différé passif sur les frais d'établissement ou actif sur les frais du bâtiment ; retraitements imputés au seul groupe au lieu de modifier les capitaux propres de GAVERDIS avant partage (`JUR-G04`, `JUR-G06`).
- **Opérations internes** : loyers « éliminés » pour 60 % ; marge d'ARRALDE éliminée à 100 % comme entre sociétés intégrées ; achats et ventes de foie gras éliminés alors qu'ARRALDE n'est pas cumulée ; marge du stock d'ouverture oubliée ou laissée en réserves ; impôt différé omis.
- **SAVELINE** : impôt différé oublié sur le terrain malgré le manuel ; écart d'acquisition partagé avec les minoritaires ; minoritaires calculés sans les écarts d'évaluation ; amortissement de l'écart d'acquisition au prorata ou passé en réserves ; impôt différé calculé sur l'écart d'acquisition.
- **Partage et mise en équivalence** : partage sur des capitaux propres non retraités (`JUR-G01`) ; titres en nue-propriété oubliés dans l'élimination ; écart d'acquisition « négatif » calculé sur GAVERDIS ; titres d'ARRALDE détenus par GAVERDIS laissés au bilan ; capital des filiales ajouté au capital consolidé.
- **Bilan** : intérêts minoritaires inclus dans les capitaux propres part du groupe ; provisions réglementées maintenues ; titres de participation laissés pour leur montant cumulé ; montants sans justification (`JUR-F02`) ; écritures non équilibrées (`JUR-F04`).

### Références
- Code de commerce : L. 230-2, D. 230-2, L. 233-16 I et II, L. 233-17, L. 233-17-1, L. 233-21, L. 233-24 [V, F03 § 1.1, § 1.2, § 18.1 et § 26] ; règlement (CE) n° 1606/2002, art. 4 [V, F03 § 1.2] ; Code civil, art. 1844 [V, F03 § 26] ; IAS 8 § 10 b) [V, F03 § 12].
- Code général des impôts : art. 209, VII [V, F04 § 15] ; PCG : art. 212-9, 213-8, 214-8 [V, F04 R4, R5 et § 15].
- Règlement ANC n° 2020-01 : art. 211-3, 211-5, 211-6, 221-1, 221-2, 221-4, 222-1 [V, F03 § 2 à § 4] ; art. 231-2, 231-3, 231-9, 231-11, 232-1, 262-1 à 262-3, 272-10, 272-13 [V, F05] ; art. 251-1, 262-4, 271-3, 271-5, 272-1, 272-5, 272-6, 272-8, 272-14 [V, F04] ; art. 281-1, 282-2 à 282-4, 282-7, 282-22, 282-24 [V, F14 § 1.2, § 10, § 13 et § 17].

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification des deux voies, absence d'échange et d'augmentation de capital, comparaison avec la dissolution par réunion des actions, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 a) Voie A : parité, actions émises, augmentation de capital, part de M. ARRÉDOU | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2 |
| 2.2 b) Voie A : soulte demandée, limite légale, rémunération ajustée, conseil, choix de la voie B | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 1,5 |
| 2.3 Régime de faveur : conséquences pour les deux sociétés, sort fiscal du mali par actif | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2 |
| 2.4 a) Contrôle, sens et mode d'évaluation des apports | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 1 |
| 2.4 b) Actif net comptable apporté et composition | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 1 |
| 2.5 Mali, origine, mali technique, affectation | `1.2.e` Calculer et analyser le boni ou mali de fusion | 4 |
| 2.6 a) LAPRADÈRE : transmission du patrimoine, droits de l'associée unique | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1 |
| 2.6 b) BRESCOLLE : réception des apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2 |
| 2.6 c) BRESCOLLE : annulation des actions LAPRADÈRE, mali technique | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2,5 |
| 2.7 BRESCOLLE au 31/12/2027 : suivi du mali technique | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.8 Frais de fusion et compte courant | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.9 Note à Mme BRESCOLLE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Qualification des deux voies et référentiel (2 pts)

- *Voie A (0,5 pt).* C'est une **fusion par absorption** : LAPRADÈRE transmet l'ensemble de son patrimoine à BRESCOLLE, société existante ; elle est **dissoute sans liquidation** et son patrimoine passe **à titre universel** à BRESCOLLE, dans l'état où il se trouve à la réalisation ; M. ARRÉDOU devient associé de BRESCOLLE [V C. com. L. 236-1 et L. 236-3 I, PCG art. 710-2, F01 § 1]. BRESCOLLE détenant 85 % de LAPRADÈRE, il n'est pas procédé à l'échange des 5 100 actions qu'elle détient [V C. com. L. 236-3 II 1°, F01 § 5.1] : seules les **900 actions** de M. ARRÉDOU sont rémunérées par des actions nouvelles, la quote-part de l'apport qui correspond aux 85 % n'étant pas rémunérée : c'est une **fusion-renonciation**.
- *Voie B (0,5 pt).* Elle se déroule en deux temps :
  - le **rachat** du 15 février 2027 est une simple **acquisition de titres** en numéraire (360 000 €) : ce n'est pas une restructuration ; il porte la participation de BRESCOLLE à 100 % ;
  - l'absorption du 1er avril 2027 est une **fusion simplifiée** : BRESCOLLE détient en permanence la totalité des actions de LAPRADÈRE depuis le dépôt du projet au greffe jusqu'à la réalisation ; la fusion n'a pas à être approuvée par les assemblées extraordinaires des deux sociétés et les rapports sur le projet ne sont pas établis [V C. com. L. 236-11, F01 § 1]. C'est pourquoi le rachat doit précéder le projet de traité.
- *Ni échange d'actions ni augmentation de capital (0,5 pt).* Les actions de la société qui disparaît détenues par la société bénéficiaire ne sont pas échangées [V C. com. L. 236-3 II 1°, F01 § 1 et § 5.1] ; or BRESCOLLE les détient **toutes** : il n'existe aucun autre associé à rémunérer. BRESCOLLE n'émet donc aucune action, n'augmente pas son capital et ne constate aucune prime de fusion ; la totalité de l'actif net reçu **remplace les titres LAPRADÈRE annulés**, d'où un boni ou un mali (2.5).
- *Comparaison avec une dissolution par réunion des actions, et référentiel (0,5 pt).*
  - Après le rachat, BRESCOLLE, **associée unique personne morale**, pourrait aussi décider la dissolution de LAPRADÈRE : la **transmission universelle de patrimoine** se ferait sans liquidation, mais seulement à l'issue du **délai d'opposition des créanciers** (trente jours) ou du règlement des oppositions, et sans traité [V C. civ. art. 1844-5, F01 § 1, F02 § 1]. La fusion simplifiée, elle, repose sur un traité qui fixe la date de réalisation et d'effet (1er avril 2027). Dans les deux cas, l'opération est faite sous contrôle commun, à la valeur comptable, et les écritures de BRESCOLLE sont les mêmes (annulation des titres, mali) [V PCG art. 760-1 et 760-2, F01 § 1].
  - L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié) : mode d'évaluation des apports, inscription chez l'absorbante, traitement du mali [V PCG art. 710-1, 720-1, F01 § 1].

---

### 2.2 Voie A : parité, rémunération et soulte (3,5 pts)

**a) Parité, actions émises et part de M. ARRÉDOU (2 pts)**
- *Parité (0,5 pt).* Rapport des valeurs réelles fournies : 400 / 90 = **40 / 9**, fraction irréductible : 40 actions BRESCOLLE pour 9 actions LAPRADÈRE [F01 § 4]. Les règles d'évaluation des apports ne s'appliquent pas à la parité [V PCG art. 740-1, F01 § 1].
- *Actions émises (0,5 pt).* Seules les 900 actions de M. ARRÉDOU sont rémunérées : 900 × 40 / 9 = **4 000 actions** nouvelles, nombre entier : aucune soulte n'est nécessaire pour respecter la parité. Contrôle : 4 000 × 90 = 360 000 € = 900 × 400.
- *Augmentation de capital (0,5 pt).* 4 000 × 10 = **40 000 €**. Pour information, à la valeur comptable (contrôle commun), la quote-part rémunérée de l'actif net (15 % × 1 040 000 = 156 000 €) donnerait une prime de fusion de 116 000 €.
- *Part de M. ARRÉDOU (0,5 pt).* 4 000 / (100 000 + 4 000) = **3,85 %** du capital et des droits de vote ; la famille BRESCOLLE détiendrait 96,15 %. La valeur de l'action BRESCOLLE est inchangée : (100 000 × 90 – 5 100 × 400 + 6 000 × 400) / 104 000 = 9 360 000 / 104 000 = 90 €.

**b) Soulte demandée, rémunération ajustée et conseil (1,5 pt)**
- *Demande de M. ARRÉDOU (0,5 pt).* Soulte de 36 000 € et actions pour le reste : (360 000 – 36 000) / 90 = 3 600 actions. La soulte ne peut dépasser **10 % de la valeur nominale des actions attribuées** [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 3 600 × 10 = **3 600 €**. La demande dépasse dix fois la limite : elle est **illégale** ; elle ferait aussi sortir l'opération de la définition fiscale de la fusion, qui retient la même limite [V CGI art. 210-0 A, I, 1° a et 3°, F02 § 1], et les plus-values latentes de LAPRADÈRE (1 360 000 €, 2.5) deviendraient imposables.
- *Rémunération ajustée (0,5 pt).* Ramener la soulte à 3 600 € en gardant 3 600 actions léserait M. ARRÉDOU de 32 400 € (3 600 × 90 + 3 600 = 327 600 € pour 360 000 €). Il faut respecter à la fois l'égalité des valeurs, 90 × n + s = 360 000, et la limite, s ≤ 10 % × 10 × n = n : n ≥ 360 000 / 91 = 3 956,04, soit **3 957 actions** et une soulte de 360 000 – 3 957 × 90 = **3 870 €** (limite : 3 957 €). Le plus simple reste la **parité exacte sans soulte** (4 000 actions, a). Dans les deux cas, M. ARRÉDOU ne peut recevoir en numéraire qu'un peu plus de 1 % de la valeur de ses actions (3 870 / 360 000 = 1,08 %).
- *Conseil et choix de la voie B (0,5 pt).* La soulte ne peut pas répondre au besoin de liquidité de M. ARRÉDOU : il faut le payer **en dehors de l'échange**, en lui rachetant ses actions. C'est la voie B : M. ARRÉDOU reçoit 360 000 € en numéraire, et la famille BRESCOLLE **garde 100 % du capital** de BRESCOLLE, sans faire entrer un salarié de la société absorbée au capital de la société familiale.

**Pour la suite, la voie B est retenue.**

---

### 2.3 Régime fiscal de faveur et sort fiscal du mali (2 pts)

- *Champ du régime (0,25 pt).* Les deux sociétés sont soumises à l'IS [V CGI art. 210 C-1, F02 § 1] ; l'opération est une **fusion au sens fiscal**, l'absence d'échange des actions détenues par l'absorbante ne l'en faisant pas sortir [V CGI art. 210-0 A, I, 1° a et 3°, F02 § 1] ; elle repose sur des motifs économiques (stocks et chais gérés ensemble, simplification) [V même art., III]. LAPRADÈRE n'ayant aucun déficit, aucun agrément n'est nécessaire [V CGI art. 209 II, F02 § 3].
- *Conséquences pour LAPRADÈRE (0,5 pt).* Les **plus-values latentes** sur les éléments apportés (1 360 000 € : eaux-de-vie 600 000 €, chai 400 000 €, terrain 60 000 €, marque 300 000 €) **ne sont pas imposées** [V CGI art. 210 A-1, F02 § 2]. Son **résultat du 1er janvier au 31 mars 2027** est imposé, quel que soit le régime [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] : l'impôt figure dans ses dettes fiscales, que BRESCOLLE reprend.
- *Conséquences pour BRESCOLLE (0,5 pt).* Elle s'engage, dans le traité, à calculer les plus-values de cession futures du **terrain** et de la **marque**, immobilisations non amortissables, d'après leurs valeurs fiscales chez LAPRADÈRE (70 000 € et 40 000 €), et à inscrire les **eaux-de-vie** à leur valeur fiscale (1 150 000 €) : le profit de leur vente sera imposé chez elle sur cette base [V CGI art. 210 A-3 c et e, F02 § 4]. Les apports étant repris à la valeur comptable, aucune plus-value n'est constatée sur le chai et le matériel : BRESCOLLE poursuit leurs amortissements sur les valeurs de LAPRADÈRE (210 A-3 d sans objet) ; il n'existe ni provision ni résultat dont l'imposition aurait été différée (210 A-3 a et b sans objet).
- *Sort fiscal du mali (0,75 pt).* L'inscription du mali technique (952 000 €, 2.5) à l'actif de BRESCOLLE ne peut donner lieu à **aucune déduction ultérieure** : il représente des plus-values qui n'ont pas été imposées chez LAPRADÈRE, et il n'est pas, fiscalement, un élément d'actif [V CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 130 et 150, F02 § 2 ter] (0,25). Selon l'actif auquel il est affecté [V même BOI § 130, F02 § 2 ter] (0,5) :
  - **eaux-de-vie** : la quote-part du mali rapportée au résultat lorsque les eaux-de-vie sont vendues (63 000 € en 2027, 2.7) est **réintégrée** ;
  - **chai** (bien amortissable) : l'amortissement de la quote-part du mali (21 000 € en 2027) est **réintégré** chaque exercice ;
  - **terrain** et **marque** (non amortis) : aucune charge en 2027 ; lors d'une cession, la sortie du mali ne sera pas déductible et la plus-value sera calculée sur la valeur fiscale chez LAPRADÈRE.
  Au total, 84 000 € de charges de 2027 ne diminuent pas le résultat imposable : 21 000 € d'impôt ne sont pas économisés.

---

### 2.4 Mode d'évaluation et actif net apporté (2 pts)

**a) Mode d'évaluation des apports (1 pt)**
- *Contrôle (0,5 pt).* BRESCOLLE détenait 85 % des droits de vote de LAPRADÈRE et en désignait seule le président (annexe 2.1) : elle la contrôlait **de manière exclusive** avant l'opération, et en détient 100 % depuis le 15 février 2027 [V PCG art. 741-2, F01 § 2.1]. Une des sociétés participantes contrôle l'autre : l'opération est réalisée **sous contrôle commun** [V PCG art. 741-1, annexe 2.7].
- *Sens et conclusion (0,5 pt).* Aucune action n'est émise : les associés de BRESCOLLE gardent la totalité de son capital ; l'absorbante, initiatrice, absorbe sa filiale, la fusion est **à l'endroit** [V PCG art. 742-1, F01 § 2.2]. Sous contrôle commun, les apports sont évalués à la **valeur comptable**, quel que soit le sens [V PCG art. 743-1, cas (1), F01 § 2.3]. L'exception de l'actif net insuffisant ne peut jouer : il n'y a aucun capital à libérer [V PCG art. 743-3, F01 § 2.4].

**b) Actif net comptable apporté (1 pt)**
- *Montant (0,5 pt).* Actif 2 070 000 € – dettes 1 030 000 € = **1 040 000 €**, égal aux capitaux propres de LAPRADÈRE (300 000 + 30 000 + 650 000 + 60 000) : il **comprend le bénéfice du premier trimestre 2027** (60 000 €), la fusion prenant effet le jour de sa réalisation. LAPRADÈRE n'ayant ni provisions réglementées ni subvention d'investissement, rien n'est à reconstituer. La totalité de l'actif net correspond aux actions détenues par BRESCOLLE : elle n'est pas rémunérée.
- *Composition (0,5 pt).* Chaque élément est repris pour sa valeur dans les comptes de LAPRADÈRE [V PCG art. 744-2, F01 § 3.2], valeurs d'origine et amortissements compris [V BOI-IS-FUS-10-20-40-20 § 170 à 180, F01 § 3.2] : terrain 70 000 € ; chai 1 440 000 € amorti de 960 000 € ; fûts et matériel 380 000 € amortis de 250 000 € ; marque 40 000 € ; eaux-de-vie en vieillissement 1 150 000 € ; clients 135 000 € ; disponibilités 65 000 € ; compte courant de BRESCOLLE 320 000 €, emprunt 520 000 €, fournisseurs 110 000 €, dettes sociales 30 000 € et fiscales 50 000 €. Les plus-values latentes n'y figurent pas.

---

### 2.5 Mali de fusion (4 pts)

- *Valeur comptable des titres (0,75 pt).* 1 632 000 € (5 100 actions achetées en 2019) + 360 000 € (900 actions rachetées en 2027) = **1 992 000 €**. Les frais d'acquisition (52 000 € et 9 000 €) ont été comptabilisés **en charges**, selon l'option suivie par BRESCOLLE (annexe 2.2) : ils ne font pas partie du coût des titres. Les titres n'ont jamais été dépréciés.
- *Mali (0,5 pt).* Actif net comptable reçu, à hauteur de la participation (100 %), – valeur comptable des titres : 1 040 000 – 1 992 000 = **– 952 000 €**, soit un **mali de 952 000 €** [V PCG art. 745-3, F01 § 5.3].
- *Origine (0,5 pt).* BRESCOLLE a payé les actions LAPRADÈRE à leur valeur réelle (320 € en 2019, 400 € en 2027), qui comprend les plus-values latentes des eaux-de-vie vieillies, du chai, du terrain et de la marque, absentes de l'actif net comptable. Le mali (70 % des plus-values latentes) est inférieur à ces plus-values : une partie de la valeur actuelle a été créée depuis 2019, en particulier par les résultats accumulés et non distribués par LAPRADÈRE, que BRESCOLLE n'a pas payés.
- *Plus-values latentes retenues (0,75 pt).* Les eaux-de-vie seront vendues progressivement sur une douzaine d'années : elles ne sont pas destinées à être revendues à brève échéance ; le terrain, le chai et la marque sont conservés (annexe 2.4) : les plus-values latentes sont retenues pour leur **montant brut** [V PCG art. 745-4, annexe 2.7, F01 § 5.3]. LAPRADÈRE n'a aucun passif non comptabilisé à déduire (engagements de retraite négligeables).

| Élément | Valeur réelle | Valeur nette comptable | Plus-value latente |
|---|---:|---:|---:|
| Eaux-de-vie en vieillissement | 1 750 000 | 1 150 000 | 600 000 |
| Chai de vieillissement | 880 000 | 480 000 | 400 000 |
| Terrain du chai | 130 000 | 70 000 | 60 000 |
| Marque LAPRADÈRE | 340 000 | 40 000 | 300 000 |
| **Total** | | | **1 360 000** |

- *Mali technique et vrai mali (0,5 pt).* Le mali (952 000 €) est inférieur aux plus-values latentes (1 360 000 €) : il est **entièrement technique** ; il n'y a **aucun vrai mali** [V PCG art. 745-4, F01 § 5.3]. Contrôle : la valeur réelle de LAPRADÈRE (6 000 × 400 = 2 400 000 €) dépasse la valeur comptable des titres (1 992 000 €) : la participation n'a pas à être dépréciée.
- *Affectation (1 pt).* Le mali technique est inférieur au total des plus-values latentes sur les actifs identifiés : il leur est affecté **au prorata** de ces plus-values, soit 952 000 / 1 360 000 = **70 %** de chacune, sans fonds commercial [V PCG art. 745-5, F01 § 5.4] (0,5). Comptes par catégorie d'actifs [V PCG art. 745-6, F01 § 5.4] (0,5).

| Actif | Calcul | Mali affecté | Compte |
|---|---|---:|---|
| Eaux-de-vie en vieillissement | 600 000 × 70 % | 420 000 | 4781 Mali de fusion sur actif circulant |
| Chai de vieillissement | 400 000 × 70 % | 280 000 | 2187 Mali de fusion sur actifs corporels |
| Terrain du chai | 60 000 × 70 % | 42 000 | 2187 Mali de fusion sur actifs corporels |
| Marque LAPRADÈRE | 300 000 × 70 % | 210 000 | 2081 Mali de fusion sur actifs incorporels |
| **Total** | | **952 000** | |

---

### 2.6 Écritures du 1er avril 2027 (5,5 pts)

**a) LAPRADÈRE (1 pt)**

**A1 — Transmission du patrimoine (0,5 pt).** LAPRADÈRE constate une créance sur BRESCOLLE et sort ses actifs et ses dettes pour leur valeur comptable.

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – BRESCOLLE, compte d'apport | 1 040 000 | |
| 2813 Amortissements des constructions (chai) | 960 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 250 000 | |
| 4551 Associés – Comptes courants – Principal (BRESCOLLE) | 320 000 | |
| 164 Emprunts auprès des établissements de crédit | 520 000 | |
| 401 Fournisseurs | 110 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 30 000 | |
| 44 État et autres collectivités publiques | 50 000 | |
| 211 Terrains | | 70 000 |
| 2131 Bâtiments (chai de vieillissement) | | 1 440 000 |
| 2154 Matériels industriels (fûts et matériel de chai) | | 380 000 |
| 205 Concessions et droits similaires, brevets, licences, marques | | 40 000 |
| 331 Produits en cours (eaux-de-vie en vieillissement) | | 1 150 000 |
| 411 Clients | | 135 000 |
| 512 Banques | | 65 000 |
| **Total** | **3 280 000** | **3 280 000** |

**A2 et A3 — Droits de l'associée unique (0,5 pt).** Les capitaux propres reviennent à BRESCOLLE, seule associée ; ses droits s'éteignent par l'annulation de ses actions : elle ne reçoit aucune action en échange.

| A2 — Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 300 000 | |
| 1061 Réserve légale | 30 000 | |
| 1068 Autres réserves | 650 000 | |
| 120 Résultat de l'exercice (période du 01/01 au 31/03/2027) | 60 000 | |
| 456 Associés – Opérations sur le capital (BRESCOLLE, 100 %) | | 1 040 000 |

| A3 — Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (BRESCOLLE) | 1 040 000 | |
| 467 Divers comptes débiteurs – BRESCOLLE, compte d'apport | | 1 040 000 |

Tous les comptes de LAPRADÈRE sont soldés. Les comptes 456 et 467 de l'absorbée relèvent d'une convention de rédaction : le PCG ne donne pas d'écriture pour l'absorbée [F01 § 9].

**b) BRESCOLLE : réception des apports (2 pts)**

**A4.** Valeurs d'origine et amortissements repris (0,5) ; tous les éléments de l'actif, dont les eaux-de-vie, la marque et le terrain (0,5) ; toutes les dettes, y compris le compte courant dû à BRESCOLLE elle-même, soldé en 2.8 (0,5) ; crédit du compte d'apport pour l'actif net comptable (0,5).

| Compte | Débit | Crédit |
|---|---:|---:|
| 211 Terrains | 70 000 | |
| 2131 Bâtiments (chai de vieillissement), valeur d'origine | 1 440 000 | |
| 2154 Matériels industriels (fûts et matériel de chai), valeur d'origine | 380 000 | |
| 205 Concessions et droits similaires, brevets, licences, marques (marque LAPRADÈRE) | 40 000 | |
| 331 Produits en cours (eaux-de-vie en vieillissement) | 1 150 000 | |
| 411 Clients | 135 000 | |
| 512 Banques | 65 000 | |
| 2813 Amortissements des constructions | | 960 000 |
| 2815 Amortissements des installations, matériel et outillage industriels | | 250 000 |
| 4551 Associés – Comptes courants – Principal (dette reçue de LAPRADÈRE) | | 320 000 |
| 164 Emprunts auprès des établissements de crédit | | 520 000 |
| 401 Fournisseurs | | 110 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 30 000 |
| 44 État et autres collectivités publiques | | 50 000 |
| 4561 Associés – Comptes d'apport en société (actif net comptable apporté) | | 1 040 000 |
| **Total** | **3 280 000** | **3 280 000** |

**c) BRESCOLLE : annulation des actions LAPRADÈRE et mali (2,5 pts)**

**A5.** Aucune augmentation de capital : la totalité de l'apport, non rémunérée, solde le compte d'apport (0,5) ; le mali technique est inscrit par catégorie d'actifs (1,5 : 0,5 pour le compte d'actif circulant, 0,5 pour les deux lignes d'actifs corporels, 0,5 pour l'actif incorporel) ; les titres sont annulés pour leur valeur comptable totale, achats de 2019 et de 2027 (0,5) [V PCG art. 745-3 à 745-6, F01 § 5 et § 9].

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société | 1 040 000 | |
| 4781 Mali de fusion sur actif circulant (eaux-de-vie) | 420 000 | |
| 2187 Mali de fusion sur actifs corporels (chai) | 280 000 | |
| 2187 Mali de fusion sur actifs corporels (terrain) | 42 000 | |
| 2081 Mali de fusion sur actifs incorporels (marque) | 210 000 | |
| 261 Titres de participation (6 000 actions LAPRADÈRE) | | 1 992 000 |
| **Total** | **1 992 000** | **1 992 000** |

La détention de la totalité des actions change la structure des écritures d'une absorption : ni compte 101 ni compte 1042, et un compte d'apport soldé uniquement par l'annulation des titres.

---

### 2.7 Suivi du mali technique au 31 décembre 2027 (2 pts)

Chaque quote-part du mali suit l'actif auquel elle est affectée : amortie à son rythme, rapportée au résultat quand il est vendu, dépréciée si sa valeur actuelle devient inférieure à sa valeur nette comptable augmentée du mali [V PCG art. 745-7, 745-8 et 745-10, F01 § 5.5 ; annexe 2.7]. Le programme limite ce suivi à la clôture de l'exercice de l'opération.

**A6 — Mali affecté aux eaux-de-vie vendues (0,75 pt).** 15 % des eaux-de-vie reçues sont vendues en 2027 : 420 000 × 15 % = **63 000 €** de mali sortent avec elles, par le compte qui enregistre la sortie des eaux-de-vie (annexe 2.5).

| Compte | Débit | Crédit |
|---|---:|---:|
| 7133 Variation des en-cours de production de biens | 63 000 | |
| 4781 Mali de fusion sur actif circulant | | 63 000 |

**A7 — Mali affecté au chai (0,75 pt).** Le chai, mis en service le 1er avril 2007 pour 30 ans, a encore **10 ans** à courir au 1er avril 2027 (960 000 = 1 440 000 × 20 / 30). La quote-part du mali s'amortit au même rythme : 280 000 / 10 × 9 / 12 = **21 000 €** pour les neuf mois d'avril à décembre 2027.

| Compte | Débit | Crédit |
|---|---:|---:|
| 68112 Dotations aux amortissements des immobilisations corporelles | 21 000 | |
| 28187 Amortissement du mali de fusion sur actifs corporels | | 21 000 |

- *Absence d'écriture pour le terrain et la marque (0,5 pt).* Le terrain n'est pas amortissable, la marque n'est pas amortie (durée d'utilisation non limitée) : le mali qui leur est affecté (42 000 € et 210 000 €) ne l'est pas non plus. Leurs valeurs actuelles restent supérieures à leur valeur nette comptable augmentée du mali et la marque ne présente aucun indice de perte de valeur (annexe 2.6) : aucune dépréciation. Ce mali ne sortira qu'avec le terrain ou la marque.

Au 31 décembre 2027, le mali technique net s'élève à **868 000 €** : eaux-de-vie 357 000 €, chai 259 000 €, terrain 42 000 €, marque 210 000 €. Les 84 000 € de A6 et A7 sont réintégrés au résultat fiscal (2.3). BRESCOLLE amortit par ailleurs le chai lui-même (1 440 000 / 30 × 9 / 12 = 36 000 € pour 2027), écriture courante qui n'est pas demandée.

---

### 2.8 Frais de fusion et compte courant (2 pts)

**A8 — Frais de fusion (1 pt).** Les frais de fusion peuvent être inscrits en frais d'établissement ou imputés sur les primes d'émission et de fusion ; à défaut, ils sont comptabilisés en charges [V PCG art. 212-9, F01 § 7]. La fusion simplifiée ne crée **aucune prime de fusion**, BRESCOLLE n'a aucune autre prime et n'inscrit pas de frais d'établissement (annexe 2.5) : les 30 000 € sont des **charges** de 2027 (0,5). Déductibles, ils réduisent l'impôt de 7 500 € : effet net sur le résultat de 22 500 € (0,25) ; écriture (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 6226 Honoraires | 30 000 | |
| 512 Banques | | 30 000 |

**A9 — Compte courant (1 pt).** BRESCOLLE reçoit dans l'apport la dette de 320 000 € que LAPRADÈRE avait envers elle (A4) et détient la créance correspondante (compte 2671) : elle devient à la fois créancière et débitrice de la même obligation, qui est **éteinte par confusion** [V C. civ. art. 1349, F01 § 8] (0,5). La créance et la dette sont soldées l'une par l'autre, sans effet sur le résultat ni sur la trésorerie ; aucun intérêt n'est couru (0,25) ; écriture (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4551 Associés – Comptes courants – Principal (dette reçue de LAPRADÈRE) | 320 000 | |
| 2671 Créances rattachées à des participations – groupe (LAPRADÈRE) | | 320 000 |

---

### 2.9 Note à Mme BRESCOLLE, présidente de BRESCOLLE (2 pts)

*Objet : effets de l'absorption de LAPRADÈRE sur les comptes de BRESCOLLE et sur ses partenaires.*

- *Capitaux propres et bilan (0,75 pt).*
  - Les capitaux propres de BRESCOLLE restent de **5 260 000 €** juste après la fusion (capital 1 000 000 €, réserve légale 100 000 €, autres réserves 4 100 000 €, report à nouveau 60 000 €) : aucune action n'est émise, et les titres LAPRADÈRE (1 992 000 €) sont remplacés par l'actif net de LAPRADÈRE (1 040 000 €) et par le mali technique (952 000 €), inscrit à l'actif. Seuls les frais de fusion, en charges, les diminueront (30 000 € avant impôt).
  - Le total du bilan passe de 9 640 000 € à **10 350 000 €** (10 320 000 € après paiement des frais) : les titres et le compte courant (320 000 €) disparaissent ; apparaissent le chai, le terrain et le matériel (680 000 € nets), la marque (40 000 €), les eaux-de-vie (1 150 000 €, les stocks passant à 3 710 000 €) et le mali (532 000 € en immobilisations, 420 000 € en actif circulant) ; les dettes augmentent de 710 000 €, dont l'emprunt de LAPRADÈRE (520 000 €). Les emprunts passent de 3 150 000 € à 3 670 000 €, soit 0,70 fois les capitaux propres (0,60 avant).
- *Résultat de 2027 (0,5 pt).* Frais de fusion : – 30 000 €, dont 7 500 € d'impôt économisé (– 22 500 € nets) ; suivi du mali : – 84 000 € (63 000 € sur les eaux-de-vie vendues, 21 000 € d'amortissement sur le chai), **non déductibles**. Incidence prévue : **– 106 500 €** après impôt, sans effet sur la trésorerie autre que le paiement des frais. Le mali des eaux-de-vie sortira au rythme des ventes ; celui du terrain et de la marque restera à l'actif tant que ces actifs seront conservés et ne perdront pas de valeur.
- *Enjeux pour les partenaires (0,75 pt).*
  - **Famille BRESCOLLE** : elle garde **100 %** du capital, sans dilution, et réunit dans une seule société les stocks et les deux chais ; en contrepartie, BRESCOLLE a décaissé 360 000 € pour le rachat et porte seule les risques des stocks en vieillissement.
  - **M. ARRÉDOU** : il quitte le capital, payé **en numéraire** (360 000 €, à la valeur réelle) ; il reste maître de chai, désormais salarié de BRESCOLLE, sans part dans la valeur future de l'entreprise.
  - **Banques** : la banque de LAPRADÈRE a désormais pour débitrice BRESCOLLE, dont le patrimoine est plus large ; les banques de BRESCOLLE voient l'endettement et les stocks augmenter, et suivront la capacité des ventes d'armagnac à financer des stocks qui tournent lentement.
  - **Administration fiscale** : le régime de faveur reporte sur BRESCOLLE l'imposition des plus-values de LAPRADÈRE (1 360 000 €) : à la vente des eaux-de-vie, sur leur valeur fiscale (1 150 000 €), et à la cession du terrain ou de la marque, sur leurs valeurs fiscales (70 000 € et 40 000 €) ; BRESCOLLE doit respecter les engagements du traité, et les charges liées au mali (84 000 € en 2027) sont réintégrées.

---

### Réponses tolérées
- **2.1** : fusion simplifiée qualifiée par la seule détention de 100 % des actions, sans les effets sur l'approbation de l'opération ; comparaison avec la dissolution limitée au délai d'opposition des créanciers, si l'identité des écritures de BRESCOLLE est mentionnée.
- **2.2 a** : parité exprimée en nombre décimal (4,44 actions BRESCOLLE par action LAPRADÈRE) ; prime de fusion non calculée.
- **2.2 b** : limite vérifiée par action LAPRADÈRE (4 € de soulte possible pour 40 € demandés) ; seule la parité exacte sans soulte proposée comme rémunération légale, si le candidat conclut que la soulte ne peut pas répondre au besoin de M. ARRÉDOU ; soulte maximale calculée en arrondissant différemment le nombre d'actions, si l'égalité des valeurs et la limite sont vérifiées.
- **2.3** : sort du mali présenté globalement (aucune déduction), si le candidat cite au moins le cas d'une charge constatée en 2027.
- **2.4 a** : sens de l'opération non traité, si le candidat indique que la valeur comptable s'applique sous contrôle commun quel que soit le sens.
- **2.4 b** : composition présentée en valeurs nettes, si les valeurs d'origine et les amortissements sont repris dans l'écriture.
- **2.6 a** : A2 et A3 réunies (débit des capitaux propres, crédit 467).
- **2.6 b et c** : A4 et A5 réunies, sans le compte 4561 ; dette de compte courant reprise au compte 451 ou 1687 avec un intitulé explicite ; amortissements portés sur les sous-comptes 28131 et 28154 ; eaux-de-vie inscrites dans un autre compte de stocks ou d'en-cours, avec un intitulé explicite.
- **2.7** : mali des eaux-de-vie vendues porté au débit d'un compte de variation de stocks cohérent avec le compte de stocks choisi.
- **2.8** : compte courant éteint dans l'écriture de réception des apports (dette de LAPRADÈRE non reprise et créance 2671 soldée), si l'extinction par confusion est expliquée.

### Erreurs fréquentes (rapports du jury)
- `JUR-R02` Mali mal calculé ou non analysé : frais d'acquisition ajoutés au coût des titres (2 053 000 €, mali de 1 013 000 €) alors que BRESCOLLE les comptabilise en charges ; mali calculé sur les seuls titres de 2019 (1 632 000 – 1 040 000 = 592 000 €) ou sur 85 % de l'actif net ; plus-values des eaux-de-vie retenues nettes d'impôt (450 000 €, total 1 210 000 €, d'où une affectation à 78,68 %) alors que l'annexe exclut une revente à brève échéance ; mali affecté plus-value par plus-value jusqu'à épuisement au lieu du prorata ; vrai mali constaté sans justification.
- `JUR-R04` Suivi du mali mal traité alors que l'annexe donne la règle : mali du chai amorti sur 30 ans, sur douze mois ou à partir du 1er janvier ; mali des eaux-de-vie laissé à l'actif malgré la vente ou repris en totalité ; mali du terrain ou de la marque amorti ; charges présentées comme déductibles.
- `JUR-R05` Difficulté à s'adapter à la détention de la totalité des actions : augmentation de capital ou prime de fusion constatée dans la voie B ; actions BRESCOLLE remises à BRESCOLLE ; titres LAPRADÈRE laissés à l'actif.
- `JUR-F07` Annexes mal exploitées : plafond de la soulte calculé sur le nominal des actions LAPRADÈRE (10 % × 900 × 50 = 4 500 €) ; compte courant oublié ; bénéfice du premier trimestre exclu de l'actif net apporté.
- `JUR-F04` Absence de contrôle d'équilibre des écritures A1, A4 et A5.
- Erreurs propres à ce cas : valeur réelle retenue au motif que la fusion fait suite à un rachat à la valeur réelle ; frais de fusion imputés sur une prime inexistante ou sur les réserves ; soulte de la voie A ramenée au plafond sans ajouter d'actions, ce qui lèse M. ARRÉDOU.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1, L. 236-3 I et II 1°, L. 236-4, L. 236-11 | Fusion, dissolution sans liquidation, transmission universelle, absence d'échange des actions détenues par l'absorbante, soulte limitée à 10 % de la valeur nominale des actions attribuées, date d'effet, fusion simplifiée | [V] | F01 § 1, § 4 et § 5.1 |
| C. civ. art. 1844-5 | Dissolution par réunion de toutes les actions en une seule main, transmission à l'issue du délai d'opposition | [V] | F01 § 1 ; F02 § 1 |
| C. civ. art. 1349 | Extinction du compte courant par confusion | [V] | F01 § 8 |
| PCG art. 710-1, 710-2, 720-1, 740-1, 760-1 et 760-2 | Champ du titre VII, définitions, inscription des apports, parité sur les valeurs réelles, confusion de patrimoine | [V] p. 81-82 et 90-91 | F01 § 1 |
| PCG art. 741-1, 741-2, 742-1, 743-1, 743-3 | Contrôle commun, fusion à l'endroit, valeur comptable et son exception | [V] p. 82-85 | F01 § 2 |
| PCG art. 744-2 ; BOI-IS-FUS-10-20-40-20 § 170 à 180 | Valeurs comptables de l'absorbée ; reprise des valeurs d'origine et des amortissements | [V] p. 85 | F01 § 3.2 |
| PCG art. 745-3 à 745-8, 745-10 | Mali, mali technique, plus-values brutes hors revente à brève échéance, affectation au prorata, comptes 2081, 2187 et 4781, amortissement, sortie avec le sous-jacent | [V] p. 86-87 | F01 § 5 |
| PCG art. 212-9 | Frais de fusion : frais d'établissement, imputation sur une prime ou charges | [V] p. 15-16 | F01 § 7 |
| CGI art. 210-0 A (I, 1° a et 3° ; III), 210 A-1 et A-3, 210 C, 209 II ; BOI-IS-FUS-10-20-30 § 210 et 330 | Définition fiscale de la fusion et limite de la soulte, motif économique, exonération des plus-values, dernier résultat de l'absorbée, engagements, déficits | [V] | F02 § 1 à § 4 |
| CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 130 et 150 | Mali technique non déductible : charges sur les stocks vendus, amortissement, sortie du terrain ou de la marque | [V] | F02 § 2 ter |
| Comptes 456 et 467 (absorbée) | Droits de l'associée unique, compte d'apport | Convention de rédaction (le PCG ne donne pas d'écriture pour l'absorbée) | F01 § 9 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Assurance de responsabilité civile, formation continue et contrôle des deux professions | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Second commissaire aux comptes demandé par le pool bancaire | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Chapiteau offert pour la réception du cabinet | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative à la sélection des éléments à contrôler ; acomptes et mouvements de décembre | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile envers une banque ; ratio de 2024 ; responsabilités pénale et professionnelle | `3.1.e` Mise en cause de la responsabilité | 2 |
| 3.6 Objectif de la certification ; « garantie » demandée par les banques | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Informations auprès des tiers ; secret bancaire ; confirmation directe | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Emprunts, trésorerie et acomptes : risques et assertions ; procédures ; ratio de 2026 | `3.2.c` Approche par les risques ; `3.2.d` Démarche d'audit | 5 |
| 3.9 Anomalies, écritures, opinion sans réserve, réserve pour désaccord, structure du rapport | `3.2.e` Portée des opinions | 2 |
| 3.10 Plafond de la chaîne de valeur ; ESRS et norme volontaire | `3.3.a` Contexte et normes de durabilité | 2 |
| 3.11 Donnée estimée ; connectivité avec les comptes | `3.3.b` Principes de construction du reporting | 3 |
| 3.12 Objectifs de la vérification, assurance limitée, forme de la conclusion, apport aux banques et aux clients | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.13 Procédures et recalculs sur le taux de fréquence et les émissions du transport | `3.4.b` Démarche | 3 |
| 3.14 Impossibilité d'émettre un avis ; réserve pour limitation | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Ce qui garantit que le cabinet peut répondre d'une erreur (1,5 pt)

**Répondre d'une erreur : l'assurance obligatoire (0,5 pt)**
- **Expert-comptable** : les membres de l'ordre sont tenus de souscrire un **contrat d'assurance** de responsabilité civile professionnelle [V ord. art. 17 al. 1] ; la garantie minimale est fixée par décret (500 000 € par sinistre et 1 000 000 € par année d'assurance et par assuré) et l'attestation d'assurance est produite chaque année [V décret n° 2012-432 art. 135, 138, relus le 22/10/2026, F09 § 7.1]. Les montants ne sont pas attendus.
- **Commissaire aux comptes** : tout commissaire aux comptes inscrit doit être couvert par une **assurance** garantissant sa responsabilité civile envers l'entité et les tiers, dans les limites fixées par arrêté [V R. 821-85 ; L. 821-37] ; l'obligation s'applique aussi aux **sociétés** de commissaires aux comptes, sans préjudice de celle de leurs associés [V R. 821-109]. Le cabinet LECTAVAL, qui exerce les deux professions, est donc couvert pour chacune.

**Rester à jour : la formation continue (0,5 pt)**
- Les commissaires aux comptes inscrits sur la liste sont **tenus de suivre une formation professionnelle continue** qui entretient et perfectionne leurs connaissances ; celui qui n'a exercé aucune mission ni respecté cette obligation pendant trois ans suit une formation particulière avant d'accepter une mission [V L. 821-24]. La **H2A** définit les orientations générales de cette obligation et veille à son respect ; elle peut déléguer à la **CNCC** le suivi de son respect [V L. 820-1 I 3°, II 2°].
- Les experts-comptables sont soumis, par les règles de leur ordre, à une obligation de formation continue dont le conseil de l'ordre suit le respect [S, texte non relu].
- Les collaborateurs non inscrits ne sont pas visés par ces textes : leur formation relève de l'organisation du cabinet, au titre de la **compétence** que le code de déontologie impose au commissaire aux comptes pour ses missions [V code de déontologie art. 7 ; S, application].

**Instances qui contrôlent (0,5 pt)**
- **Commissaire aux comptes** : la **H2A** définit le cadre et les orientations des **contrôles** de l'activité professionnelle et les réalise directement ou, pour les commissaires aux comptes qui n'interviennent pas auprès d'entités d'intérêt public, comme LECTAVAL, par délégation à la **CNCC** ; elle prononce les sanctions [V L. 820-1 I 5° et 7°, L. 820-14].
- **Expert-comptable** : le **conseil régional de l'ordre** surveille l'exercice de la profession dans sa circonscription ; le conseil national représente l'ordre [V ord. art. 31, 33 ; F09 § 2.2].

**Réponses tolérées**
- Le contrôle de qualité de l'expert-comptable présenté comme organisé par l'ordre, sans référence : points complets.
- L'omission de R. 821-109 (assurance de la société), si l'assurance du commissaire aux comptes est exacte : points complets.

**Erreurs fréquentes**
- Présenter l'assurance comme facultative, ou comme une garantie de l'exactitude des comptes certifiés (`JUR-A01`).
- Confondre les instances : contrôle des commissaires aux comptes par l'ordre, ou de l'expert-comptable par la H2A (`JUR-A01`).
- Détailler l'organisation des instances ou les formalités, non attendues (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Ord. art. 17, 31, 33 ; décret n° 2012-432 art. 135, 138 | Assurance de l'expert-comptable ; conseil régional | [V] (relus le 22/10/2026) ; formation continue de l'expert-comptable : [S] | F09 § 2.2, § 7.1 |
| C. com. L. 820-1 I et II, L. 820-14, L. 821-24, L. 821-37, R. 821-85, R. 821-109 ; code de déontologie art. 7 | Assurance du commissaire aux comptes ; formation continue ; contrôles | [V] ; application : [S] | F09 § 3.1, § 3.2, § 13, § 30 |

### 3.2 Le second commissaire aux comptes demandé par le pool bancaire (1,5 pt)

**Pas d'obligation (0,5 pt)** : la SNC doit avoir **au moins un** commissaire aux comptes, puisqu'elle dépasse deux des trois seuils (total du bilan de 5 000 000 €, chiffre d'affaires de 10 000 000 €, 50 salariés) : 21 200 000 € de total du bilan, 17 400 000 € de chiffre d'affaires suffisent ; l'effectif moyen (93 salariés en 2026, annexe 3.6) dépasse aussi 50 [V L. 221-9 al. 2 ; D. 221-5]. Au moins **deux** commissaires aux comptes ne sont imposés qu'aux personnes et entités **astreintes à publier des comptes consolidés** [V L. 821-41 al. 1] ; la SNC ne contrôle aucune société : rien ne l'oblige à en désigner un second.

**Désignation volontaire et durée (0,5 pt)**
- Les associés d'une SNC **peuvent nommer un ou plusieurs** commissaires aux comptes, par décision collective [V L. 221-9 al. 1] : la banque ne peut que le demander ; si elle en fait une condition de ses prochains financements, la décision reste celle des deux associés. Le second commissaire aux comptes appartient à une **structure distincte** de LECTAVAL (pas de dirigeants communs, de liens capitalistiques ou financiers, de réseau commun) [V code de déontologie art. 24 I].
- **Durée** : six exercices, soit 2027 à 2032, ses fonctions expirant après la décision qui statue sur les comptes du sixième exercice [V L. 821-44 al. 1]. Sa désignation allant au-delà de l'obligation légale, elle peut être regardée comme **volontaire** : les associés pourraient alors la limiter à **trois exercices**, soit 2027 à 2029 [V L. 821-46 ; application à un second commissaire aux comptes désigné au-delà de l'obligation : S]. Aucune règle n'aligne son mandat sur celui de LECTAVAL (2024 à 2029) : la règle de L. 821-44 al. 2 ne vise que le commissaire aux comptes nommé **en remplacement** d'un autre ; c'est le choix d'un mandat de trois exercices qui ferait coïncider les deux échéances [V lecture des textes ; S, application].

**Ce que change le co-commissariat (0,5 pt)** : les deux commissaires aux comptes procèdent à un **examen contradictoire** des conditions et modalités d'établissement des comptes, se **répartissent les travaux** de façon équilibrée et concertée, **revoient** chacun les travaux de l'autre et signent un **rapport commun**, qui indique leurs opinions si elles divergent [V L. 821-62 ; D. 821-184 ; NEP plusieurs commissaires § 05-14, 19-21].

**Réponses tolérées**
- La seule durée de six exercices (2027 à 2032), justifiée : points complets ; la faculté de limiter le mandat à trois exercices, présentée comme une lecture de la règle de la désignation volontaire, est valorisée dans la même limite.
- Le terme « co-commissariat volontaire » : points complets.

**Erreurs fréquentes**
- Affirmer que la présence d'emprunts ou la demande d'une banque rend le co-commissariat obligatoire (`JUR-A01`).
- Faire coïncider d'office le mandat du second commissaire aux comptes avec celui de LECTAVAL (`JUR-A05`).
- Décrire les formalités de la désignation, non attendues (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 221-9, D. 221-5, L. 821-41, L. 821-44, L. 821-46 | Désignation dans une SNC ; seuils ; deux commissaires aux comptes ; durée | [V] ; application à un second commissaire aux comptes volontaire : [S] | F09 § 3.3, § 3.5, § 11, § 24 |
| C. com. L. 821-62, D. 821-184 ; code de déontologie art. 24 ; NEP plusieurs commissaires (A. 821-65) § 05-14, 19-21 | Structures distinctes ; examen contradictoire ; répartition ; revue ; rapport commun | [V] | F09 § 3.6, § 10 |

### 3.3 Le chapiteau offert pour la réception du cabinet (1,5 pt)

**Analyse (0,75 pt)**
- **Règle** : le commissaire aux comptes, la société de commissaires aux comptes, les membres de sa direction et les personnes qui participent à la mission ne peuvent **solliciter ni accepter de cadeaux**, sous forme pécuniaire ou non pécuniaire, **ni de faveurs** de l'entité dont ils certifient les comptes, au-delà d'un plafond fixé par arrêté [V code de déontologie art. 14]. Le prêt gratuit d'un chapiteau monté par les équipes de la SNC, d'une valeur de **14 800 €** au tarif public, est une faveur en nature dont la valeur dépasse ce plafond (hypothèse de l'annexe 3.1).
- **Menaces** : **intérêt personnel** (le cabinet obtiendrait un avantage de son client) et **familiarité** (« vous nous suivez depuis trois ans ») ; la proposition est faite pendant l'audit, alors que les acomptes sont en discussion, et le gérant la relie lui-même à la « sévérité » du cabinet : elle tend à influencer son jugement. Un tiers objectif, raisonnable et informé douterait de l'impartialité du cabinet : l'**indépendance en apparence** serait atteinte [V code de déontologie art. 4, 5 I-II ; norme de déontologie A. 821-55 § 11 ; S, application].

**Conduite (0,75 pt)**
- **Refuser** par écrit la mise à disposition gratuite, en rappelant la règle, et documenter la proposition et la réponse dans le dossier [V code de déontologie art. 14, 19 I ; A. 821-55 § 41-43].
- Une **location au tarif public**, facturée et payée, n'est pas une faveur ; elle ne crée pas de lien incompatible si elle constitue une **opération courante conclue aux conditions habituelles du marché** [V code de déontologie art. 34 I]. Le cabinet peut donc louer le chapiteau aux conditions de la clientèle, en le documentant ; il peut aussi, par prudence, s'adresser à un autre loueur pour éviter toute apparence de familiarité au moment où il doit se prononcer sur les comptes [S, jugement professionnel].
- Rappeler au gérant que l'opinion ne dépend pas de la relation commerciale : les acomptes sont traités selon les règles comptables (question 3.9) [V A. 821-54 § 14 ; S].

**Réponses tolérées**
- Un refus pur et simple, sans envisager la location aux conditions du marché, s'il est justifié par l'apparence d'indépendance : points complets.

**Erreurs fréquentes**
- Accepter au motif que l'avantage profite au cabinet et non au signataire, ou parce qu'il ne s'agit pas d'argent (`JUR-A03`).
- Réciter une liste de principes sans l'appliquer à la proposition (`JUR-A06`).
- Conclure à une démission du cabinet (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 14, 19, 34 ; normes de déontologie A. 821-54 § 14, A. 821-55 § 11, 41-43 | Cadeaux et faveurs ; impartialité et indépendance ; relation d'affaires aux conditions du marché ; documentation | [V] ; plafond de l'arrêté : [?] (hypothèse de l'énoncé) ; application : [S] | F10 § 12, § 15, § 22, § 24 |

### 3.4 La sélection des éléments à contrôler (1,5 pt)

**Norme et méthodes (0,5 pt)** : la NEP relative à la **sélection des éléments à contrôler** (annexe 3.3). Le commissaire aux comptes choisit, par **jugement professionnel** et selon les caractéristiques de la **population**, une ou plusieurs méthodes : sélection de **tous les éléments**, principalement pour une population d'un **petit nombre** d'éléments ; sélection d'**éléments spécifiques**, pour couvrir en valeur une large proportion de la population (éléments au-delà d'un montant qu'il fixe) ou contrôler des éléments **inhabituels** ; **sondages**, statistiques ou non, qui donnent à tous les éléments une chance d'être sélectionnés [V NEP sélection § 03-07]. Le choix tient compte de sa connaissance de l'entité et de l'**évaluation du risque** [§ 06].

**Réponse à M. VIDALENC (0,75 pt)**
- « Tout vérifier » ne convient pas : les acomptes (**1 962** éléments) et les mouvements de décembre (**1 418**) sont des populations nombreuses ; la norme réserve la sélection de tous les éléments aux petites populations, et l'assurance raisonnable ne suppose pas un examen exhaustif [V § 05 ; NEP principes § 08-09]. Contrôler des milliers d'éléments de faible montant n'apporte pas d'éléments plus probants qu'une sélection adaptée au risque.
- **Acomptes** : sélectionner **tous les acomptes de 20 000 € ou plus** (41 acomptes, 1 476 000 €, soit **33,7 %** du montant encaissé), voire ceux de 5 000 € ou plus (72,5 %) ; y ajouter les **éléments inhabituels** au regard du risque de séparation des exercices : acomptes encaissés en **décembre** pour des événements de 2027, acomptes remboursés après annulation, acomptes sans contrat ; contrôler le **reste par sondage**, en rapprochant l'acompte du contrat, de la date de l'événement et du compte 4191 [V § 06-07 ; S, application]. Tout montant de sélection justifié par le risque et le seuil de planification (112 500 €) est accepté.
- **Mouvements de décembre** : les **9 mouvements de plus de 100 000 €** (2 310 000 €, 37,0 %), les mouvements inhabituels (virements vers un bénéficiaire nouveau, opérations des derniers jours, écritures de rapprochement anciennes), et un sondage sur les autres [V § 06-07].

**Exploitation des résultats (0,25 pt)** : le cabinet apprécie si l'évaluation du risque reste appropriée et conclut sur le caractère suffisant des éléments ; en cas d'anomalie relevée par sondage, il en apprécie la **nature** et la **cause**, et dit si elle est **ponctuelle** ou **représentative** de la population [V § 08-09]. Les acomptes de décembre enregistrés en chiffre d'affaires (annexe 3.5) révèlent une faiblesse de la procédure de fin d'année : le cabinet étend le contrôle à **tous** les acomptes de décembre, ce qu'il a fait (« les autres acomptes de décembre contrôlés sont correctement enregistrés »).

**Réponses tolérées**
- Un autre montant de sélection, s'il est justifié par le risque ou le seuil : points complets.
- La seule sélection d'éléments spécifiques et de sondages, sans la méthode des éléments inhabituels : 0,5 pt sur 0,75.

**Erreurs fréquentes**
- Approuver le contrôle exhaustif ou, à l'inverse, ne retenir qu'un sondage sans couvrir les montants élevés (`JUR-A06`).
- Calculer une taille d'échantillon, non demandée (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP sélection (A. 821-78) § 03-09 ; NEP principes § 08-09 | Population ; méthodes ; exploitation des résultats ; assurance raisonnable | [V] ; application : [S] | F11 § 1.1, § 21 |

### 3.5 La mise en cause annoncée par la Banque SAUZÉRIC (2 pts)

**Conditions (0,5 pt)** : le commissaire aux comptes est responsable, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de sa profession [V L. 821-37 al. 1]. La banque, tiers, doit prouver une **faute**, un **préjudice** et un **lien de causalité** [S, droit commun]. Le commissaire aux comptes est tenu d'une **obligation de moyens** : l'audit procure une assurance raisonnable, non absolue, et la certification ne garantit ni la viabilité de l'entité ni la qualité de sa gestion [V NEP principes § 08-09 ; L. 821-55 ; S].

**Appréciation (1,25 pt)**
- **Recalcul du ratio de 2024** selon le contrat : dettes financières nettes = 4 200 000 – 1 150 000 = **3 050 000 €** ; ratio = 3 050 000 / 1 500 000 = **2,03**, **inférieur à 2,50** : le ratio était **respecté**. La banque obtient 2,63 en ajoutant les 900 000 € d'acomptes reçus des clients, que la définition contractuelle **exclut** expressément.
- **Pas de faute** : les comptes de 2024 étaient réguliers (aucune anomalie relevée depuis) ; le calcul d'un ratio contractuel n'est pas l'objet de la certification, qui porte sur les comptes pris dans leur ensemble ; le commissaire aux comptes n'avait pas à « relever » le non-respect d'un ratio qui, de surcroît, était respecté [V L. 821-53 ; NEP principes § 01, 08 ; S, application].
- **Pas de préjudice** : la ligne de trésorerie a été remboursée intégralement, intérêts compris, aux échéances de 2025 et de 2026.
- **Pas de lien de causalité** : la banque disposait des comptes, où les acomptes figuraient au passif, et des contrats de prêt : sa décision reposait sur sa propre analyse ; son calcul, fait selon une définition qui n'est pas celle des contrats, ne découle pas de la certification [S, application].
- **Conclusion** : la responsabilité civile du cabinet n'est pas engagée. Le cabinet répond par écrit sans révéler d'information couverte par le secret professionnel et, si une action était engagée, déclare le sinistre à son **assureur** (question 3.1) [V L. 821-35 al. 1 ; R. 821-85 ; S].

**Responsabilités pénale et professionnelle (0,25 pt)** : la responsabilité **pénale** expose à des **peines** (amende, emprisonnement) pour une infraction, par exemple la confirmation d'informations mensongères sur la situation de l'entité [V L. 821-9] ; la responsabilité **professionnelle** expose à des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction temporaire, radiation, sanction pécuniaire) pour un manquement aux règles de la profession [V L. 821-70 I, L. 821-71].

**Réponses tolérées**
- Une appréciation fondée sur l'absence de faute et de lien de causalité, sans le préjudice : 1 pt sur 1,25 si le ratio est recalculé.
- Un ratio de 2024 non recalculé, si l'analyse juridique est exacte : 0,75 pt sur 1,25.

**Erreurs fréquentes**
- Admettre la responsabilité au motif que la banque s'est fondée sur les comptes certifiés, sans examiner la faute et le lien de causalité (`JUR-A05`).
- Inclure les acomptes dans les dettes financières nettes, contrairement à la définition du contrat (`JUR-A05`).
- Confondre responsabilité civile (réparation), pénale (peine) et professionnelle (sanction de la H2A) (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-53, L. 821-55, L. 821-35, R. 821-85 ; NEP principes § 01, 08-09 | Responsabilité civile ; objet de la certification ; assurance raisonnable ; secret ; assurance | [V] ; conditions et application : [S] | F09 § 6, § 7.1, § 13 ; F11 § 1.1 |
| C. com. L. 821-9, L. 821-70, L. 821-71 | Responsabilité pénale ; sanctions professionnelles | [V] | F09 § 7.2-7.3 |

### 3.6 La « garantie » demandée par le pool bancaire (1,5 pt)

**Objectif et nature de l'assurance (1 pt)**
- Le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine ; il exprime une **opinion** après un audit [V L. 821-53 al. 1 ; NEP principes § 01].
- L'audit procure une **assurance raisonnable**, élevée mais non absolue, que les comptes **pris dans leur ensemble** ne comportent pas d'anomalies significatives ; ses limites tiennent aux sondages, aux procédures de l'entité et à des éléments qui conduisent davantage à des présomptions qu'à des certitudes [V NEP principes § 08-09].
- La certification ne consiste **pas à garantir la viabilité** ou la **qualité de la gestion** de l'entité [V L. 821-55] ; la mission s'exerce **sans immixtion dans la gestion** [V L. 821-54 I].
- **Réponse au pool** : le cabinet ne peut « garantir » ni le respect du ratio ni la capacité de remboursement : le ratio relève des contrats et de la gestion de la SNC, la capacité future de remboursement de ses prévisions. L'opinion porte sur les comptes clos ; le cabinet vérifie seulement que les comptes traduisent correctement les emprunts et que l'annexe donne l'information sur la clause et sur la renonciation (questions 3.8 et 3.9).

**Ce que la banque peut obtenir par ailleurs (0,5 pt)** : une **attestation** du cabinet sur le calcul du ratio à partir des comptes certifiés, **prestation** distincte de la certification, réalisée à la demande de la SNC sous une lettre de mission propre, qui ne garantit pas davantage la solvabilité [V L. 821-2 IV ; R. 821-195 ; S].

**Réponses tolérées**
- La mention d'une prestation convenue avec la SNC sans le mot « attestation » : points complets pour le second point.

**Erreurs fréquentes**
- Présenter la certification comme une garantie de solvabilité ou de respect des engagements contractuels (`JUR-A01`).
- Développer longuement l'attestation ou l'audit contractuel au lieu de l'objectif de la certification (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55, L. 821-2 IV, R. 821-195 ; NEP principes § 01, 08-09 | Certification ; assurance raisonnable ; non-immixtion ; prestation | [V] ; application : [S] | F09 § 6 ; F11 § 1.1, § 1.2, § 13.2 |

### 3.7 Le refus de la Caisse BRÉMONTAL (1,5 pt)

**Le droit d'information auprès des tiers et ses limites (0,75 pt)**
- Le commissaire aux comptes peut recueillir **toutes informations utiles** à sa mission auprès des **tiers qui ont accompli des opérations pour le compte** de l'entité ; ce droit ne s'étend pas à la communication des **pièces, contrats et documents** détenus par ces tiers, sauf **décision de justice** (président du tribunal de commerce statuant en référé) [V L. 821-61 al. 2 ; D. 821-175].
- Le **secret professionnel** ne peut lui être opposé dans le cadre de sa mission, **sauf par les auxiliaires de justice** [V L. 821-61 al. 3].

**Appréciation du refus (0,25 pt)** : la Caisse BRÉMONTAL, qui a prêté à la SNC et tient l'un de ses comptes, accomplit des opérations pour son compte. Le secret bancaire est un **secret professionnel** [V CMF L. 511-33 I al. 1], qui ne peut être opposé à certaines autorités « outre les cas où la loi le prévoit » [V même al. 2] ; L. 821-61 est l'un de ces cas, et une banque n'est pas un auxiliaire de justice : elle ne peut opposer son secret aux **demandes d'informations** du cabinet (capital restant dû, intérêts courus, comptes, garanties) [S, combinaison des deux textes]. En revanche, elle n'est pas tenue de lui remettre une **copie du contrat** sans décision de justice : ce refus est fondé [V L. 821-61 al. 2].

**Comment obtenir les informations (0,5 pt)**
- La **demande de confirmation** est une déclaration écrite d'un tiers **adressée directement** au commissaire aux comptes ; il en **maîtrise** la sélection, la rédaction, l'envoi et la réception [V NEP confirmations § 3-4, 9 ; F11 § 6.3]. En pratique, la demande est **signée par le gérant**, qui autorise la banque à répondre directement au cabinet : la banque peut communiquer des informations couvertes par le secret lorsque la personne concernée le lui a expressément permis [V CMF L. 511-33 I, avant-dernier al.]. La demande à laquelle la Caisse a répondu le 14/01/2027 n'était pas signée par le gérant : le cabinet la renouvelle avec cette autorisation.
- Le **contrat de prêt** est obtenu auprès de la SNC, qui doit communiquer sur place toutes les pièces utiles [V L. 821-60].
- À défaut de réponse : **procédures alternatives** (contrat, tableau d'amortissement, avis d'échéance, relevés bancaires, paiement du 01/07/2027) ; si les éléments restaient insuffisants, le cabinet en tirerait les conséquences sur son opinion (limitation) [V NEP confirmations § 13 ; NEP rapport § 11].

**Réponses tolérées**
- Une réponse fondée sur la seule confirmation autorisée par la SNC, sans trancher l'opposabilité du secret bancaire : 1 pt sur 1,5 si les limites de L. 821-61 sont exactes.

**Erreurs fréquentes**
- Affirmer que le cabinet peut exiger de la banque la copie du contrat (`JUR-A01`).
- Saisir le juge ou invoquer un délit d'obstacle contre la banque au lieu de faire signer la demande par le gérant (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61, D. 821-175 | Informations auprès des tiers ; pièces ; secret inopposable | [V] | F11 § 2, § 23.2 |
| CMF L. 511-33 I (rédaction de la loi n° 2024-317) | Secret bancaire ; cas prévus par la loi ; autorisation expresse du client | [V] ; combinaison avec L. 821-61 : [S] | F11 § 35 |
| NEP confirmations § 3-4, 9, 13 ; NEP rapport § 11 | Confirmation directe ; procédures alternatives ; limitation | [V] | F11 § 6.3, § 8.1, § 29 |

### 3.8 Emprunts, trésorerie et acomptes : risques et procédures (5 pts)

**a. Risques d'anomalies significatives et assertions (2 pts ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 2 pts)**

Facteurs de risque inhérent : nouveaux emprunts en 2026 ; échéances et modalités d'intérêts différentes selon les prêts ; clause de ratio non respectée ; activité saisonnière, avec des acomptes encaissés longtemps avant les événements et un pic de fin d'année ; gérant qui conteste les corrections (risque de biais de la direction) [V norme relative à l'identification et à l'évaluation des risques, F11 § 4.1 ; S, application].

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Emprunt ou ligne de trésorerie non comptabilisé, concours bancaire utilisé à la clôture omis | Trois banques ; ligne utilisable chaque année | Exhaustivité ; droits et obligations |
| Capital restant dû inexact (échéances payées mal imputées) | Échéances semestrielles et annuelles | Évaluation et imputation |
| Intérêts courus omis ou mal calculés | Trois modalités de paiement des intérêts ; prêt P3 sans paiement en 2026 | Séparation des exercices ; exhaustivité ; mesure |
| Acomptes de 2027 enregistrés en chiffre d'affaires de 2026 | Acomptes de fin d'année ; procédure de fin d'exercice | Séparation des exercices ; réalité du chiffre d'affaires ; exhaustivité du compte 4191 |
| Acomptes de 2026 laissés au compte 4191 après l'événement, ou acomptes remboursés non sortis | Volume des réservations ; annulations | Existence ; exhaustivité du chiffre d'affaires |
| Disponibilités inexistantes ou mal rapprochées | Trois comptes bancaires | Existence ; évaluation |
| Emprunts présentés à tort selon leurs échéances, ou annexe muette sur la clause, son non-respect et la renonciation | Ratio non respecté ; lettre du 20/12/2026 | Présentation et intelligibilité ; exhaustivité de l'information ; classification |
| Charges d'intérêts mal classées | Intérêts des prêts et de la ligne | Classification |

**b. Procédures en réponse (3 pts : 0,25 pt par procédure reliée à son objectif, dans la limite de 2,5 pts ; 0,5 pt pour le recalcul du ratio)**
- **Demandes de confirmation** aux trois banques, signées par le gérant : soldes des comptes, capital restant dû, intérêts courus, lignes autorisées et utilisées, garanties — *exhaustivité, existence, droits et obligations* [V NEP confirmations].
- **Rapprochement des contrats et des tableaux d'amortissement** avec les comptes 164 et 512 : versements de 2026, échéances payées (P1 : 600 000 € ; P2 : 360 000 €), capital restant dû de **9 100 000 €** — *évaluation, exhaustivité*.
- **Recalcul des intérêts courus** : P2 = 3 960 000 × 4,0 % × 3/12 = **39 600 €** (conforme) ; P3 = 2 140 000 × 3,6 % × 6/12 = **38 520 €** (non comptabilisés) ; P1 : intérêts payés le 31/12, rien à constater — *séparation des exercices* ; il révèle l'anomalie 1.
- **Procédure analytique** sur la charge d'intérêts : P1 3 600 000 × 3 % = 108 000 € ; P2 86 400 + 39 600 = 126 000 € ; P3 : 38 520 € attendus, absents du compte 6611 — *exhaustivité*.
- **Recalcul de l'état des échéances** de l'annexe (1 748 000 € ; 6 992 000 € ; 360 000 €) — *présentation*.
- **Recalcul du ratio selon la définition contractuelle (0,5 pt)** : dettes financières nettes = 9 100 000 + 0 – 1 280 000 = **7 820 000 €** ; excédent brut d'exploitation = 1 420 000 + 1 610 000 – 70 000 = **2 960 000 €** ; ratio = **2,64** > 2,50 (calcul du service comptable confirmé). Après correction des acomptes (question 3.9), l'excédent brut d'exploitation est de 2 774 000 € et le ratio de **2,82** : non respecté dans les deux cas — *présentation* ; les intérêts courus n'entrent ni dans les dettes financières nettes ni dans l'excédent brut d'exploitation.
- **Lecture de la lettre de renonciation** du 20/12/2026 : antérieure à la clôture, écrite, irrévocable, limitée à 2026, quel que soit le niveau du ratio ; d'où le maintien des échéances contractuelles (règle R5) et une information de l'annexe sur la clause, son non-respect et la renonciation — *présentation, classification* ; obtention de l'original ou confirmation par la Banque VERDALHAC.
- **Ligne de trésorerie** : confirmation de l'absence d'utilisation au 31/12/2026 et rapprochement des intérêts (31 200 €) avec les relevés — *exhaustivité*.
- **Rapprochements bancaires** des trois comptes au 31/12/2026 : contrôle des suspens et de leur dénouement en janvier 2027 — *existence, évaluation des disponibilités*.
- **Acomptes** : sélection selon la question 3.4 ; rapprochement avec le contrat et la **date de l'événement** ; contrôle que les acomptes de 2027 sont au compte 4191 et que ceux des événements de 2026 ont été soldés par la facture ; contrôle renforcé des acomptes de décembre — *séparation des exercices, exhaustivité* ; il révèle l'anomalie 2.
- **Événements postérieurs** : paiement des échéances de 2027, courrier des banques, annulations de réservations, jusqu'à la date du rapport — *évaluation, présentation* [V NEP événements postérieurs].
- **Déclarations écrites** du gérant sur l'exhaustivité des emprunts, des garanties et des accords avec les banques, et sur les anomalies non corrigées — *corroboration* [V NEP déclarations].

**Réponses tolérées**
- D'autres risques ou procédures tirés des annexes, correctement reliés à des assertions ou à des objectifs.
- Le ratio calculé sur le seul projet de comptes (2,64), sans le calcul après correction : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Inclure les intérêts courus ou les acomptes dans les dettes financières nettes, contrairement au contrat (`JUR-A05`).
- Classer tous les emprunts à moins d'un an malgré la renonciation antérieure à la clôture, ou ignorer l'information de l'annexe (`JUR-A05`).
- Proposer des procédures génériques sans lien avec les annexes (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Norme relative à l'identification et à l'évaluation des risques ; NEP éléments probants ; NEP confirmations ; NEP sélection ; NEP événements postérieurs ; NEP déclarations | Risques ; assertions ; techniques ; confirmation ; sélection ; fin de mission | [V] ; application : [S] | F11 § 4, § 6, § 12.1, § 12.3, § 21, § 29 |
| PCG art. 511-3, 512-4, 832-15, 831-1, 1211-16, 1214-41 ; règle R5 du cas | Rattachement ; échéances ; information significative ; intérêts courus ; acomptes ; classement après renonciation | [V] ; R5 : hypothèse de l'énoncé | F11 § 13.4, § 28, § 35 |

### 3.9 Anomalies, écritures et opinion (2 pts)

**Anomalies et caractère significatif (0,5 pt)**
- **Anomalie 1 — intérêts courus du prêt P3** : 2 140 000 × 3,6 % × 6/12 = **38 520 €**, charge de 2026 (du 01/07 au 31/12/2026) même si elle sera payée le 01/07/2027 : la position du gérant méconnaît le rattachement des charges à l'exercice (règle R1). Soit **0,26 fois** le seuil de signification (150 000 €).
- **Anomalie 2 — acomptes** : **186 000 €** d'acomptes pour des événements de 2027, inscrits en chiffre d'affaires de 2026 au lieu du compte 4191 (règles R1 et R2), soit **1,24 fois** le seuil : significative à elle seule.
- Ensemble : **224 520 €**, soit **1,50 fois** le seuil et 19,0 % du résultat du projet (1 180 000 €). Résultat après correction des acomptes : 994 000 € ; après les deux corrections : 955 480 €.

**Écritures de correction au 31/12/2026 (0,25 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6611 | Intérêts des emprunts et dettes | 38 520 | |
| | 1648 | Intérêts courus sur emprunts auprès des établissements de crédit | | 38 520 |

Libellé : intérêts courus du prêt P3 du 01/07 au 31/12/2026 (écriture X1, équilibrée à 38 520 €).

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 706 | Prestations de services | 186 000 | |
| | 4191 | Clients - Avances et acomptes reçus sur commandes | | 186 000 |

Libellé : acomptes encaissés en décembre 2026 pour des événements de 2027 (écriture X2, équilibrée à 186 000 €). La SNC n'étant pas soumise à l'impôt sur les sociétés, les écritures sont sans incidence d'impôt dans ses comptes. Après X2, le compte 4191 s'élève à 1 426 000 € et le chiffre d'affaires à 17 214 000 €.

**Opinion si la SNC corrige les seuls acomptes (0,5 pt)** : l'anomalie non corrigée de 38 520 € est inférieure au seuil (0,26 fois) ; elle ne touche ni le sens du résultat ni le respect du ratio, déjà non respecté et couvert par la renonciation (les intérêts courus en sont exclus) ; elle n'est significative ni par son montant ni par sa nature [V NEP anomalies § 14]. **Certification sans réserve** [V NEP rapport § 08]. Le cabinet demande néanmoins la correction, communique l'anomalie au gérant et aux associés et l'inscrit dans l'état des anomalies non corrigées joint aux déclarations écrites [V NEP anomalies § 11, § 15-17]. La renonciation de la banque écarte toute incertitude sur la continuité d'exploitation (annexe 3.5) : aucune mention n'est à ajouter à ce titre.

**Opinion si la SNC n'avait rien corrigé (0,5 pt)** : anomalies cumulées de 224 520 € (1,50 fois le seuil), dont l'une est significative seule et touche le chiffre d'affaires, le résultat et les dettes : **anomalies significatives non corrigées** → **désaccord**. Leurs incidences sont **clairement circonscrites** (deux montants identifiés, chiffrés, sans effet diffus sur les autres postes) et une réserve qui les décrit et les quantifie suffit au lecteur : **certification avec réserve pour désaccord** [V NEP rapport § 09-10]. Le cabinet aurait **refusé de certifier** si les anomalies non corrigées avaient eu des incidences qu'on ne pouvait circonscrire ou si une réserve n'avait pas suffi à éclairer le lecteur, par exemple si l'erreur sur les acomptes s'étendait à toute l'année et faussait le chiffre d'affaires et les dettes dans leur ensemble [V NEP rapport § 12-13 ; S, appréciation].

**Structure du rapport (0,25 pt)** : opinion ; fondement de l'opinion (référentiel d'audit, indépendance ; motifs de la réserve le cas échéant) ; justification des appréciations ; vérification du rapport de gestion et des autres documents adressés aux associés ; responsabilités de la direction et du commissaire aux comptes ; date et signature de Mme LOUBERSAN ; rapport destiné aux associés qui statuent sur les comptes [V NEP rapport § 18 ; R. 821-180].

**Réponses tolérées**
- Le cumul apprécié au regard du résultat plutôt que du seuil, si la conclusion est la même : points complets.
- Les acomptes inscrits en produits constatés d'avance (487) plutôt qu'au compte 4191, si le candidat suppose et écrit que des factures d'acompte ont été émises : points complets.

**Erreurs fréquentes**
- Accepter que les intérêts payés en 2027 soient une charge de 2027 (`JUR-F07`).
- Écriture sans libellé ou sans numéro de compte, ou non équilibrée (`JUR-F03`, `JUR-F04`).
- Retenir une réserve pour limitation ou une observation sur la continuité d'exploitation (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Liste des comptes du PCG 2026 ; PCG art. 511-3, 512-4, 1211-16, 1214-41 | Comptes 6611, 1648, 706, 4191 ; rattachement ; intérêts courus ; acomptes | [V] | F11 § 35 |
| NEP anomalies § 11, 14-17 ; NEP rapport § 08-13, 18 ; R. 821-180 | Caractère significatif ; opinions ; structure du rapport | [V] ; qualification : [S] | F11 § 8, § 14.1 |

---

### Partie B – Durabilité (12 points)

### 3.10 Le plafond de la chaîne de valeur (2 pts)

**La règle (0,75 pt)**
- La directive comptable, modifiée en 2026, protège les entreprises de la chaîne de valeur d'une entreprise soumise qui ne dépassent pas, à la clôture, un nombre moyen de **1 000 salariés** au cours de l'exercice précédent (**entreprises protégées**) : l'entreprise soumise ne peut **exiger** d'elles, pour son information en matière de durabilité, que les informations précisées dans la **norme volontaire** ; l'entreprise protégée a le **droit de refuser** de communiquer davantage ; une clause contractuelle contraire **n'est pas contraignante**, le reste du contrat demeurant ; l'entreprise soumise qui demande davantage doit indiquer les informations qui dépassent la norme et le droit de refus ; elle peut se fonder sur une autodéclaration de la taille de l'entreprise [V dir. 2013/34 art. 19 bis § 3 et 29 bis § 3, rédaction 2026/470].
- Le règlement délégué de la Commission du 03/07/2026 fixe ce **plafond de la chaîne de valeur** : seuls les points de données de son **annexe II** ; il s'applique aux **exercices commençant le 01/01/2027** ou après [V règl. 2026/1560 art. 1, 3, 4, annexe II]. Le plafond ne concerne que les demandes faites pour l'information en matière de durabilité : il n'interdit ni le partage volontaire d'informations, ni les demandes fondées sur d'autres obligations légales [V règl. 2026/1560 considérant 4 ; dir. 2026/470, considérants].

**Application (0,75 pt)**
- La SNC (93 salariés en moyenne en 2026, annoncés par écrit) est une **entreprise protégée** ; le questionnaire sert à l'état de durabilité de GALMÉRANE pour **2027**, exercice ouvert le 01/01/2027 : le plafond s'applique.
- **Q4** (effectif par type de contrat et par sexe), **Q11** (nombre et taux d'accidents comptabilisables) et **Q17** (estimation des émissions brutes) figurent dans l'annexe II : GALMÉRANE peut les exiger.
- **Q38** (émissions de chaque sous-traitant, trajet par trajet), **Q52** (plan de transition chiffré) et **Q71** (audits sociaux des fournisseurs et des agences d'intérim) dépassent le plafond : la SNC peut **refuser** d'y répondre, ou y répondre volontairement ; GALMÉRANE devait lui signaler ces questions et son droit de refus.
- Le **projet de clause** imposant de répondre à « l'intégralité » du questionnaire, sous peine de résiliation, n'est **pas contraignant** pour ce qui dépasse le plafond ; le contrat de location reste valable pour le reste.

**ESRS et norme volontaire (0,5 pt)** : l'**EFRAG**, conseiller technique de la Commission, a élaboré les deux référentiels ; la **Commission européenne** les adopte par **actes délégués** : les ESRS révisées (règlement délégué 2026/1563), applicables aux **entreprises soumises** à la publication, et la **norme volontaire** (règlement délégué 2026/1560), que peuvent appliquer les entreprises **non soumises** de 1 000 salariés au plus, en module de base ou en module complet ; elle aide ces entreprises à répondre aux demandes de leurs clients soumis, des banques et des investisseurs, et sert de plafond aux demandes de leurs clients [V règl. 2026/1560 art. 2, annexe I § 1-7 ; F12 § 1, § 4]. Les banques sont seulement **encouragées** à limiter leurs propres demandes à la norme volontaire [V règl. 2026/1560 considérant 5].

**Réponses tolérées**
- Une analyse qui ne distingue pas la directive du règlement délégué, si le contenu du plafond, son application à 2027 et le droit de refus sont exacts : points complets.

**Erreurs fréquentes**
- Présenter le plafond comme une interdiction faite à la SNC de répondre au-delà (`JUR-A01`).
- Appliquer le plafond aux exercices 2026 de GALMÉRANE, ou à toute demande d'information quel qu'en soit l'objet (`JUR-A05`).
- Détailler le contenu des normes thématiques (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Dir. 2013/34 art. 19 bis § 3, 29 bis § 3 (rédaction 2026/470) ; règl. 2026/1560 considérants 4-5, art. 1-4, annexe I § 1-7, annexe II | Entreprise protégée ; droit de refus ; clause non contraignante ; plafond ; date d'application ; norme volontaire | [V] ; application : [S] | F12 § 4, § 29, § 31 |
| Règl. 2026/1563 ; ESRS 1 (2026) § 66 | ESRS révisées ; renvoi au plafond | [V] | F12 § 1, § 4 |

### 3.11 Donnée estimée et connectivité (3 pts)

**a. La donnée estimée (1,75 pt)**

*Exigences (1 pt)* :
- La norme volontaire exige des informations **pertinentes, fidèles, comparables, compréhensibles et vérifiables** ; elle demande elle-même une **estimation** des émissions brutes de gaz à effet de serre [V règl. 2026/1560 annexe I § 11 et § 33].
- Les principes de préparation des ESRS, qui l'éclairent, précisent qu'une information peut être **exacte sans être parfaitement précise** : une estimation est **signalée comme telle**, présentée avec ses **limites** et l'**incertitude** qui l'entoure, sans erreur matérielle dans le processus d'estimation [V ESRS 1 (2026) appendice B, QC9] ; l'entreprise publie les principales **hypothèses**, les sources d'**incertitude de mesure** et les limites des estimations, des estimations raisonnables expliquées restant utiles [V ESRS 1 (2026) § 88, AR 42-43] ; elle facilite la **vérification** en indiquant les **ressources et méthodes de calcul** [V QC14 b)]. Application à la norme volontaire : par analogie [S].

*Appréciation de la note de méthode (0,75 pt)* :
- **Points conformes** : la donnée est présentée comme estimée ; la méthode (chantiers × distance moyenne × facteur) et le facteur retenu (0,90 kg éq. CO2 par kilomètre, avec sa nature) sont décrits ; le nombre de chantiers est vérifiable.
- **Insuffisances** : la note ne dit rien de l'**incertitude** : des tournées **planifiées** ne sont pas des tournées réelles (détours, retours à vide, chantiers groupés), la distance moyenne de 500 km n'est pas justifiée ; elle n'indique ni la **source** de cette distance, ni l'ampleur possible de l'écart, ni les actions prévues (relevés kilométriques) ; le transport pèse **30,0 %** des émissions publiées (558 / 1 860 t). La SNC devrait compléter la note (limites, fourchette, sources, calendrier des relevés).

**b. La connectivité avec les comptes (1,25 pt)**
- **Montants concernés (0,5 pt)** : l'**effectif** (96 au 31/12/2026 ; la concordance suppose la même mesure, effectif à la clôture ou effectif moyen comme dans l'annexe des comptes, ce qui justifie un renvoi précis), le **chiffre d'affaires** et les **investissements** dans des camions (1 180 000 €, quatre camions inscrits en immobilisations) doivent concorder avec les comptes annuels ; un montant présent dans les deux documents appelle un **renvoi** aux comptes, une partie d'un montant des comptes une **explication** ; les données et hypothèses sont cohérentes avec celles des comptes dans la mesure du possible [V ESRS 1 (2026) § 112-116 ; F12 § 9 ; application à la norme volontaire : S].
- **Ce qu'apporte la cohérence (0,25 pt)** : elle relie l'information de durabilité aux comptes, rend crédibles les montants publiés et permet au lecteur (banques, clients) de rapprocher l'effort annoncé (camions moins émetteurs) de sa traduction financière ; elle facilite la vérification [S ; LD 2026 § 3.2, § 11].
- **Appréciation (0,5 pt)** : l'effectif et l'investissement concordent ; le **chiffre d'affaires** publié (17 400 000 €) est celui du **projet** : après la correction des acomptes (question 3.9), les comptes présenteront **17 214 000 €**. Le rapport du 26/02/2027 doit être mis à jour avant publication, faute de quoi il serait **incohérent** avec les comptes.

**Réponses tolérées**
- Une réponse fondée sur la seule norme volontaire (informations fidèles et vérifiables), si l'incertitude et les limites de l'estimation sont discutées : points complets pour le a.

**Erreurs fréquentes**
- Calculer de nouvelles émissions au lieu d'apprécier l'information publiée (`JUR-A05`).
- Ignorer l'effet de la correction des acomptes sur le chiffre d'affaires publié (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. 2026/1560 annexe I § 11, § 33 ; ESRS 1 (2026) § 88, AR 42-43, appendice B QC9, QC14 | Caractéristiques qualitatives ; estimation ; incertitude ; vérifiabilité | [V] ; application à la norme volontaire : [S] | F12 § 24, § 29, § 31 |
| ESRS 1 (2026) § 112-116 ; LD 2026 § 3.2, § 11 | Connectivité ; renvois ; cohérence avec les comptes | [V] ; application : [S] | F12 § 9 ; F13 § 3 |

### 3.12 Objectifs de la vérification (2 pts)

**Objectifs (0,75 pt)** : la norme volontaire n'impose **aucun avis d'assurance** [V règl. 2026/1560 considérant 5] ; la vérification est une **prestation** du cabinet, définie par sa **lettre de mission** [V L. 821-2 IV ; R. 821-195]. Par analogie avec la mission légale, le cabinet exprime une conclusion sur la **conformité** des informations publiées à la norme volontaire [V LD 2026 § 2, § 17, appliquées par analogie ; S]. Les axes du processus de double matérialité (la norme n'en prévoit pas), de la taxonomie et du balisage sont sans objet (annexe 3.6) [F13 § 11]. La vérification ne garantit ni la performance sociale ou environnementale de la SNC ni la qualité de sa gestion [S ; L. 821-55 par analogie].

**Assurance limitée et forme de la conclusion (0,75 pt)** : les travaux sont moins étendus en **nature**, en **étendue** et en **durée** que pour une assurance raisonnable (entretiens, procédures analytiques, travaux sur les informations sélectionnées) ; la conclusion est exprimée sous une **forme négative** : le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes remettant en cause la conformité des informations ; il formule l'un des quatre avis : conformité, conformité avec réserve, non-conformité, impossibilité d'émettre un avis [V LD 2026, « Niveau d'assurance », § 17 ; F13 § 2.3, § 4.2].

**Apport aux banques et aux clients (0,5 pt)** : une vérification par un professionnel indépendant accroît la **crédibilité** des informations que les banques (conditions de financement, suivi des engagements) et les grands clients (leur propre chaîne de valeur) utilisent ; elle réduit l'asymétrie d'information et évite à la SNC des audits répétés de chaque client ; elle porte aussi sur des données sensibles pour eux : accidents du travail, intérimaires, émissions du transport [S].

**Réponses tolérées**
- Une conclusion présentée comme une « assurance modérée », si la forme négative et l'étendue réduite des travaux sont exposées : 0,5 pt sur 0,75.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale imposée à la SNC (`JUR-A01`).
- Développer les axes sans objet au lieu des objectifs de la mission (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. 2026/1560 considérant 5 ; C. com. L. 821-2 IV, R. 821-195 ; LD 2026 § 2, § 17, « Niveau d'assurance » | Pas d'assurance exigée ; prestation ; objet ; assurance limitée ; avis | [V] ; application à une vérification contractuelle : [S] | F12 § 29 ; F13 § 2, § 4, § 11 |

### 3.13 Procédures sur les accidents du travail et les émissions du transport (3 pts)

**Taux de fréquence (1,25 pt ; 0,25 pt par procédure reliée à son objectif, recalcul compris)**
- **Lecture des définitions** du rapport et comparaison avec la norme volontaire — *conformité de la définition et du périmètre* : l'accident comptabilisable (décès ou plus de trois jours d'absence) est celui de la norme ; la norme vise les **salariés**, les intérimaires mis à disposition étant des non-salariés : le taux des salariés est l'information de la norme, le taux élargi aux intérimaires une **information complémentaire**, correctement signalée comme telle [V règl. 2026/1560 annexe I § 41, appendice A et glossaire ; S, application].
- **Heures** : rapprochement des heures des salariés (151 200) avec la **paie** ; pour l'information complémentaire, des heures des intérimaires avec les **relevés d'heures et les factures** des agences (agence B : 16 200 heures justifiées ; agence A : 12 600 heures sans justificatif) — *exhaustivité et exactitude du dénominateur*.
- **Accidents** : rapprochement des accidents publiés avec le **registre** des accidents et les **déclarations d'accident du travail**, contrôle des jours d'absence (plus de trois jours), recherche d'accidents non retenus (arrêts de travail de la paie, relevés des agences d'intérim, échanges avec le chef d'équipe) — *exhaustivité et exactitude du numérateur*.
- **Procédure analytique** : évolution 2025-2026 (salariés 42,9 → 46,3 ; taux élargi 41,7 → 50,0) et par mois, au regard de la saison (juin-juillet) — *vraisemblance*.
- **Recalcul** : salariés 7 × 1 000 000 / 151 200 = **46,3** ; taux élargi 9 × 1 000 000 / 180 000 = **50,0**, conformes aux taux publiés ; sur les seules heures justifiées, le taux élargi serait de 9 × 1 000 000 / 167 400 = 53,8 : l'information complémentaire dépend des heures non vérifiables.

**Émissions du transport (1,25 pt ; 0,25 pt par procédure reliée à son objectif, recalcul compris)**
- **Lecture de la note de méthode** et appréciation de son caractère raisonnable (tournées planifiées, distance moyenne, facteur) — *méthode et présentation*.
- **Rapprochement** du nombre de chantiers (1 240) avec le **logiciel de réservation** et les contrats ; de la distance moyenne avec les adresses des chantiers — *exactitude des données*.
- **Rapprochement des kilomètres** avec les **relevés des véhicules** (compteurs, cartes de carburant, contrôles techniques) et les tournées réellement effectuées — *réalité des kilomètres* : impossible, aucun relevé n'existant pour 2026, et les achats de gazole, non suivis par véhicule, mêlent le carburant des groupes électrogènes.
- **Contrôle du facteur** : cohérence avec le type de camions (porteurs), justification de la source retenue par la SNC, permanence avec 2025 — *pertinence du facteur*.
- **Recalcul** : 1 240 × 500 = 620 000 km ; 620 000 × 0,90 = 558 000 kg, soit **558 t éq. CO2**, conforme ; part du transport : 30,0 % des émissions publiées.

**Procédures communes (0,5 pt)** : entretiens avec le gérant et le responsable du parc ; **lecture d'ensemble** du rapport et cohérence avec les comptes (question 3.11) ; **déclaration écrite** du gérant ; le cabinet contrôle les données de la SNC, il ne les construit pas à sa place [V LD 2026 § 8.3, § 11-12 ; F13 § 3, § 7].

**Réponses tolérées**
- Les procédures présentées sans distinguer numérateur et dénominateur, si les sources (paie, relevés d'intérim, registre, déclarations) sont citées : points complets.

**Erreurs fréquentes**
- Recalculer les données sans contrôler les sources (`JUR-A06`).
- Remplacer les kilomètres estimés par une estimation du cabinet (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 8.3, § 11-12 | Informations vérifiées spécifiquement ; techniques ; lecture d'ensemble | [V] ; procédures : [S] | F13 § 3, § 7 |
| Règl. 2026/1560 annexe I § 12-13, § 41, appendice A, glossaire « Personnel de l'entreprise » | Accidents comptabilisables des salariés ; intérimaires non salariés ; information supplémentaire | [V] ; application : [S] | F12 § 29, § 31 |

### 3.14 La conclusion du cabinet (2 pts)

**Impossibilité d'émettre un avis (1,25 pt)**
- Les vérifications nécessaires n'ont pas pu être mises en œuvre : **limitations** qui portent sur les accidents de juin et de juillet (2 des 7 accidents des salariés, donc l'information même de la norme, et 3 des 9 accidents du taux élargi ; deux mois de pleine saison et 41 400 heures), sur la **totalité** des kilomètres du transport, sans procédure de substitution, et, pour l'information complémentaire, sur les heures des intérimaires de l'agence A (12 600 heures, 7,0 % du dénominateur).
- Ces limitations touchent **plusieurs informations significatives** de deux volets du rapport, social et climat, y compris des informations que les banques et les clients attendent et que GALMÉRANE peut exiger ; leurs incidences **ne peuvent être circonscrites** : on ne peut dire de combien le taux de fréquence ou les émissions seraient modifiés, et une réserve ne suffirait pas à éclairer le lecteur [V LD 2026 § 17 ; F13 § 4.2-4.3, § 10 ; S, application].
- Conclusion : **impossibilité d'émettre un avis, motivée**, exposant les limitations ; la forme de l'avis prévu par les lignes directrices est reprise par la lettre de mission [V LD 2026 § 17, appliquées par analogie]. Ce n'est pas une non-conformité : aucune erreur n'a été établie, la limitation empêche seulement de conclure.
- **Réponse au gérant** : le cabinet ne peut écrire que « tout est conforme » ; les attentes des banques et des clients rendent au contraire une conclusion exacte indispensable ; la SNC peut, pour 2027, mettre en place les relevés kilométriques, tenir le registre et conserver les relevés des agences [S ; A. 821-54 § 14].

**Si seules les heures de l'agence A n'avaient pas pu être vérifiées (0,75 pt)** : la limitation serait **circonscrite** à une information complémentaire (le taux élargi aux intérimaires), le taux des salariés exigé par la norme restant vérifié, et à un élément identifié (12 600 heures, 7,0 % du dénominateur) ; si ces heures étaient surévaluées, voire inexistantes, le taux élargi pourrait atteindre 53,8 : l'incidence est identifiable et bornée dans le sens défavorable : **avis de conformité assorti d'une réserve motivée** (limitation) sur les informations [V LD 2026 § 17 ; F13 § 4.3, § 10].

**Réponses tolérées**
- Une impossibilité limitée aux volets social et climat, avec une conformité sur les autres informations, si elle est justifiée par l'étendue des limitations : points complets.
- Un avis de non-conformité justifié par l'absence de données : 0,5 pt sur 1,25.

**Erreurs fréquentes**
- Formuler une réserve sur chaque information, comme si les limitations étaient circonscrites (`JUR-A02`).
- Confondre limitation et désaccord, ou conclure à la non-conformité sans erreur établie (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17 ; normes de déontologie A. 821-54 § 14 | Avis ; limitation ; impossibilité ; réserve ; pressions | [V] ; qualification : [S] | F13 § 4.2-4.3, § 10, § 11 ; F10 § 22 |
