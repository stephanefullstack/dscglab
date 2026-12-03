# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 32

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 03/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.10 | `exercices/ex91_consolidation_anc_contrat_long_terme_ecart_negatif_cession_interne_mee` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex92_fusion_envers_detention_prealable_mali_valeur_comptable_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.14 | `exercices/ex93_audit_immobilisations_expert_sa_hydroelectricite_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 a Obligation de consolider, premier franchissement des seuils, règles applicables | `2.1.b` Contexte réglementaire et légal de la consolidation | 1,5 |
| 1.1 b Définition des produits et des charges appliquée au contrat | `2.1.a` Cadre conceptuel de l'IASB | 1,5 |
| 1.2 Périmètre, pourcentages et influence notable | `2.1.c` Périmètre de consolidation | 2,5 |
| 1.3 Méthodes et ce qu'elles montrent ; entreprise associée en perte | `2.1.d` Conséquences des méthodes de consolidation | 1,5 |
| 1.4 Processus d'une première consolidation | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.5 a Amortissements dérogatoires de la ligne d'assemblage | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1 |
| 1.5 b Écritures d'élimination et incidence | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.6 a Groupe scolaire : avancement, chiffre d'affaires, résultat, incidences | `2.2.c` Retraitements d'homogénéisation (contrats à long terme) | 2 |
| 1.6 b Écritures de retraitement | `2.2.c` Retraitements d'homogénéisation (contrats à long terme) | 2,5 |
| 1.6 c Maison de santé : perte à terminaison | `2.2.c` Retraitements d'homogénéisation (contrats à long terme) | 1,5 |
| 1.7 a Coût d'acquisition, actif net évalué, écart d'acquisition | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.7 b Origine, vérification et traitement de l'écart négatif | `2.2.g` Écarts d'évaluation et d'acquisition | 1,5 |
| 1.7 c Écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 2 |
| 1.8 a Cession interne de la plateforme | `2.2.f` Comptes réciproques et résultats internes | 3,5 |
| 1.8 b Dividendes reçus | `2.2.f` Comptes réciproques et résultats internes | 1 |
| 1.8 c Opérations entre MODULÈNE et BASIVELLE | `2.2.f` Comptes réciproques et résultats internes | 0,5 |
| 1.9 a Partage de MODULÈNE | `2.2.h` Partage des capitaux propres | 3 |
| 1.9 b Partage de BASIVELLE | `2.2.h` Partage des capitaux propres | 3 |
| 1.9 c Mise en équivalence de PANÉVRE | `2.2.h` Partage des capitaux propres | 4 |
| 1.9 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 1 |
| 1.10 a Compte de résultat consolidé | `2.3.a` Documents de synthèse consolidés | 4 |
| 1.10 b Différences avec la présentation IFRS | `2.3.a` Documents de synthèse consolidés | 1 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA` = écart d'acquisition ; `AMO_EA` = amortissements de l'écart d'acquisition ; `EA_NEG` = écart d'acquisition négatif (passif) ; `REP_EA_NEG` = reprise de l'écart d'acquisition négatif (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.MODULENE` : réserves de MODULÈNE ; `261.TREMOVAL` : titres détenus par TRÉMOVAL). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Cadre légal et cadre conceptuel (3 pts)

#### a. Obligation de consolider et règles applicables (1,5 pt)

- **Principe (0,25).** Les sociétés commerciales établissent et publient chaque année des comptes consolidés et un rapport sur la gestion du groupe dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. TRÉMOVAL détient la majorité des droits de vote de MODULÈNE (80 %) et de BASIVELLE (70 %) : elle les contrôle de manière exclusive [V L. 233-16 II 1°]. M. DALLERY a raison sur ce point : le contrôle fait naître l'obligation, **sous réserve des exemptions**.
- **Exemption des ensembles qui ne forment pas un grand groupe (0,75).** Est un grand groupe l'ensemble formé par une société et les entreprises qu'elle contrôle qui, à la date de clôture, dépasse les seuils d'au moins deux des trois critères : 30 M€ de total du bilan, 60 M€ de chiffre d'affaires net, 250 salariés en moyenne [V L. 230-2 3° ; D. 230-2 2°]. Ces seuils sont réputés franchis à la clôture de **deux exercices consécutifs** [V D. 230-2, dernier alinéa ; F03 § 28.1].

| | 31/12/2025 | 31/12/2026 |
|---|---|---|
| Total du bilan (30 000 000) | 28 400 000 : non dépassé | 37 800 000 : dépassé |
| Chiffre d'affaires net (60 000 000) | 49 600 000 : non dépassé | 57 000 000 : non dépassé |
| Effectif moyen (250) | 590 : dépassé | 640 : dépassé |
| Seuils dépassés | **un seul** | **deux** |

  Le chiffre d'affaires de 2026 est celui du compte de résultat consolidé (question 1.10). L'ensemble dépasse deux seuils pour la première fois au 31/12/2026 : il n'est pas un grand groupe au titre de 2026, et aucune de ses sociétés n'appartient aux catégories (établissements de crédit, assurances, sociétés cotées…) pour lesquelles l'exemption est refusée [V L. 233-17 2°]. **TRÉMOVAL n'est pas tenue de consolider au titre de 2026.** Si deux seuils sont encore dépassés au 31/12/2027, l'ensemble sera un grand groupe et **l'obligation jouera pour les comptes de 2027**. (L'exemption de la société elle-même contrôlée par une entreprise qui la consolide ne se pose pas : TRÉMOVAL n'est incluse dans les comptes consolidés d'aucune entreprise.)
- **Règles applicables (0,5).** Une personne morale qui établit des comptes consolidés sans y être tenue, en se référant au règlement ANC n° 2020-01, **en applique l'intégralité des dispositions** [V ANC 2020-01, art. 111-2, p. 7 ; F03 § 28.2]. Le groupe a choisi ce règlement (annexe 1.3) : il ne peut pas en écarter une partie (impôts différés, retraitement des contrats, écarts d'acquisition…). La réponse à M. DALLERY est donc non : des comptes facultatifs ne sont pas des comptes « à la carte ». Ils doivent en outre donner une image fidèle de l'ensemble ; c'est ce qui en fait l'intérêt pour le fonds et les banques.

#### b. Définition des produits et des charges (1,5 pt)

- **Définition (0,5).** Selon le cadre conceptuel de 2018, les **produits** sont des augmentations d'actifs ou des diminutions de passifs qui ont pour résultat des augmentations des capitaux propres, autres que celles relatives aux apports des détenteurs de droits sur les capitaux propres ; les **charges** sont des diminutions d'actifs ou des augmentations de passifs qui ont pour résultat des diminutions des capitaux propres, autres que celles relatives aux distributions à ces détenteurs [V Project Summary, p. 9 ; F03 § 28.4]. Le produit naît d'une variation des actifs et des passifs, pas d'un événement juridique comme la livraison.
- **Application au groupe scolaire (0,75).** Le contrat transfère à la commune, au fur et à mesure de leur pose, les ouvrages construits sur son terrain, et MODULÈNE a droit au paiement des travaux exécutés, même si la commune résilie (annexe 1.5). À chaque étape de l'exécution, MODULÈNE acquiert donc un **droit à une contrepartie** : un actif qui augmente (créance, factures à établir) sans apport des associés. C'est un produit, à hauteur des travaux exécutés : 3 200 000 € en 2026 (question 1.6). Les coûts consommés pour exécuter ces travaux (matières, main-d'œuvre, sous-traitance : diminutions d'actifs ou dettes nouvelles) sont les charges correspondantes (2 590 000 €). La marge de 2026 traduit l'augmentation des capitaux propres que le groupe a obtenue en exécutant 50 % du contrat dans l'année. La réception de 2027 ne créera pas le produit : elle clôturera un transfert déjà réalisé. Le résultat à terminaison étant fiable, cette marge n'a rien d'imprudent.
- **Pourquoi s'y référer en ANC (0,25).** Le cadre conceptuel de l'IASB n'est pas une norme applicable aux comptes établis selon le règlement ANC : il sert seulement de cadre de réflexion, et il justifie ici le choix que le PCG laisse ouvert (méthode à l'achèvement ou à l'avancement [V PCG art. 622-2]) et que le manuel tranche en faveur de l'avancement [V F03 § 7.2 et § 28.4].

---

### 1.2 Périmètre (2,5 pts)

| Société | % de contrôle | Nature du lien | % d'intérêt | Minoritaires |
|---|---:|---|---:|---:|
| MODULÈNE | 80 % | Contrôle exclusif (majorité des droits de vote, président et majorité du comité de direction) | 80 % | 20 % |
| BASIVELLE (depuis le 01/01/2026) | 70 % | Contrôle exclusif | 70 % | 30 % |
| PANÉVRE (depuis le 01/01/2025) | 25 % | Influence notable | 25 % | — |

Tableau : 1 pt (0,25 par société et 0,25 pour les dates d'entrée). Toutes les participations sont directes : pourcentages de contrôle et d'intérêt égaux. Les entités entrent dans le périmètre à la date de prise de contrôle ou d'influence notable [V art. 211-10, p. 16 ; F03 § 2] : BASIVELLE au 01/01/2026, PANÉVRE au 01/01/2025.

**PANÉVRE (1,5).** L'influence notable est le pouvoir de participer aux politiques financière et opérationnelle d'une entité sans en détenir le contrôle ; elle est **présumée** à partir de 20 % des droits de vote et peut résulter notamment de la représentation dans les organes de direction, de la participation aux décisions stratégiques, de l'existence d'opérations importantes, de l'échange de personnels dirigeants ou de liens de dépendance technique [V art. 211-5, p. 13 ; F03 § 2] (0,5).
- Avec 25 %, la présomption joue ; les indices la **confirment** : TRÉMOVAL nomme deux des sept membres du comité de direction, qui arrête le budget, les investissements et la politique commerciale (participation aux décisions), et elle fournit 35 % des achats de PANÉVRE, les profilés de ses panneaux (opérations importantes, dépendance d'approvisionnement) (0,5).
- Il n'y a ni contrôle exclusif (la holding familiale détient 75 % des droits de vote et nomme cinq membres sur sept) ni contrôle conjoint, faute d'accord prévoyant des décisions à l'unanimité (0,5).

---

### 1.3 Méthodes et lecture de l'information (1,5 pt)

- **Intégration globale de MODULÈNE et de BASIVELLE (0,5)** : contrôle exclusif [V art. 221-1 ; F03 § 3]. Leurs actifs, passifs, produits et charges sont repris **à 100 %** ligne par ligne, après retraitements et éliminations ; la part des associés minoritaires (20 % et 30 %) apparaît dans une rubrique distincte des capitaux propres part du groupe, les **intérêts minoritaires**, et sur une ligne du compte de résultat qui sépare le résultat de l'ensemble de la part du groupe [V art. 221-2 ; F14 § 1.2-1.3].
- **Mise en équivalence de PANÉVRE (0,5)** : influence notable [V art. 221-1, 221-4]. Ni ses actifs ni son chiffre d'affaires n'entrent dans les comptes consolidés : au bilan, une seule ligne, les **titres mis en équivalence**, égale à la quote-part des capitaux propres retraités, et l'écart d'acquisition parmi les écarts d'acquisition [V art. 262-2 et 262-3, p. 49] ; au compte de résultat, une seule ligne, le **résultat net lié aux entités mises en équivalence**, placée après le résultat des entités intégrées.
- **PANÉVRE en perte (0,5)** : le lecteur verra une ligne négative au compte de résultat (– 179 000 €, quote-part de la perte et amortissement de l'écart d'acquisition, question 1.9) et une baisse de la valeur des titres mis en équivalence (730 000 €), sans voir le détail de l'activité ni l'endettement de PANÉVRE, que l'annexe doit décrire. La perte ne peut ramener cette valeur qu'à zéro ; au-delà, une provision n'est constatée que si le groupe est tenu de ne pas se désengager [V art. 262-3 ; F05 § 4] : ce n'est pas le cas en 2026.

---

### 1.4 Processus d'une première consolidation (2,5 pts)

| Étape | Traitements du dossier |
|---|---|
| 1. Instructions de consolidation et manuel : périmètre, méthodes, calendrier, informations à remonter | Périmètre et pourcentages (question 1.2) ; règles du manuel (annexe 1.3) |
| 2. Remontée des comptes individuels de 2026 et des informations sur les opérations internes | Comptes de TRÉMOVAL, MODULÈNE et BASIVELLE ; capitaux propres et résultats de PANÉVRE ; opérations de l'annexe 1.7 |
| 3. Retraitements des comptes individuels, société par société : provisions réglementées et homogénéisation | Dérogatoires (C1) et contrats de MODULÈNE (C2, C3) |
| 4. Évaluation à la date d'acquisition des actifs et passifs identifiables de BASIVELLE ; coût d'acquisition des titres | Frais d'acquisition (C4) ; parc et remise en état (C5) |
| 5. Cumul des comptes retraités des sociétés intégrées globalement | TRÉMOVAL, MODULÈNE, BASIVELLE à 100 % |
| 6. Éliminations des opérations internes | Plateforme (C7), dividendes (C8, C9), réparations et dette (C10, C11), ventes de modules |
| 7. Élimination des titres, écarts d'acquisition et partage | MODULÈNE (C12) ; BASIVELLE (C13) et écart négatif (C6) |
| 8. Mise en équivalence | PANÉVRE (C14, C15) |
| 9. États de synthèse et annexe | Compte de résultat (question 1.10), bilan, annexe |

Tableau : 1,5 pt. **Ordre (0,5)** : le partage porte sur des capitaux propres **retraités et après éliminations** ; l'écart d'acquisition se calcule sur les actifs et passifs évalués selon les méthodes du groupe à la date d'acquisition ; un résultat interne est rattaché à la société qui l'a réalisé avant le partage. Retraiter ou éliminer après le partage ferait partager entre le groupe et les minoritaires des montants faux.

**Ce qu'impose la première consolidation (0,5).** Le règlement s'applique de façon **rétrospective** : il faut reconstituer les capitaux propres consolidés d'ouverture au 01/01/2026, en y portant les effets des exercices antérieurs (dérogatoires de 2025, marge du groupe scolaire à fin 2025) [V art. 121-1, p. 9 ; F03 § 28.3]. Le manuel retraitant l'acquisition de PANÉVRE, il faut aussi reconstituer son **historique depuis le 01/01/2025** : actif net évalué et écart d'acquisition à cette date, quote-part du résultat de 2025, amortissements de 2025 [V art. 122-1 et 122-3, p. 10-11]. Enfin, le groupe, qui consolide volontairement pour la première fois, peut présenter ses comptes **sans comparatif** de 2025 [V art. 121-3, p. 10] ; les ajustements vont alors dans les capitaux propres d'ouverture de 2026, et l'annexe l'explique. Le calendrier doit prévoir le temps de rassembler ces données anciennes.

---

### 1.5 Amortissements dérogatoires de la ligne d'assemblage (2,5 pts)

#### a. Calcul (1 pt)

Plan des comptes individuels : 2 048 000 / 8 = **256 000 €** par an. Plan fiscal : taux dégressif 12,5 % × 2,25 = **28,125 %** appliqué à la valeur nette fiscale [V CGI art. 39 A ; F04 R1 et § 20.1].

| Exercice | Valeur nette fiscale au 1er janvier | Annuité fiscale | Annuité linéaire | Dérogatoire de l'exercice |
|---|---:|---:|---:|---:|
| 2025 | 2 048 000 | 576 000 | 256 000 | + 320 000 |
| 2026 | 1 472 000 | 414 000 | 256 000 | **+ 158 000** (dotation) |

Annuités 0,5 ; stock au **01/01/2026 : 320 000 €** (0,25) ; dotation de 2026 : 158 000 € ; stock au **31/12/2026 : 478 000 €** (0,25), égal à l'écart entre la valeur nette comptable (2 048 000 – 512 000 = 1 536 000) et la valeur nette fiscale (1 058 000).

#### b. Élimination et incidence (1,5 pt)

Les écritures passées pour la seule application de la législation fiscale sont éliminées ; la valeur fiscale de la ligne étant inférieure à sa valeur consolidée, il naît un impôt différé passif [V art. 272-1, p. 53 ; art. 272-8, p. 57 ; F04 R1]. MODULÈNE est intégrée globalement : le retraitement s'applique.

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (stock au 31/12/2026) | 478 000 | |
| RSV.MODULENE Réserves MODULÈNE (320 000 × 75 %) | | 240 000 |
| RST.MODULENE Résultat MODULÈNE (158 000 × 75 %) | | 118 500 |
| IDP Impôt différé passif (478 000 × 25 %) | | 119 500 |
| *C1 – Élimination des dérogatoires (bilan)* | **478 000** | **478 000** |
| CH_ID Charge d'impôt différé (158 000 × 25 %) | 39 500 | |
| RES_CR Résultat | 118 500 | |
| 68725 Dotations aux provisions réglementées – amortissements dérogatoires | | 158 000 |
| *C1R – Annulation de la dotation de 2026 (résultat exceptionnel)* | **158 000** | **158 000** |

Écritures : 1 pt. **Incidence (0,5)** : réserves consolidées + 240 000 €, dont 192 000 € pour le groupe et 48 000 € pour les minoritaires ; résultat + 118 500 €, dont 94 800 € pour le groupe et 23 700 € pour les minoritaires (80 / 20). MODULÈNE ayant été constituée par le groupe, le stock d'ouverture est une réserve consolidée, et non un élément de capitaux propres acquis.

---

### 1.6 Contrats de MODULÈNE (6 pts)

#### a. Groupe scolaire : avancement et incidences (2 pts)

Le manuel retient la méthode à l'avancement, mesurée par les coûts : chiffre d'affaires cumulé = prix × pourcentage ; résultat cumulé = résultat à terminaison × pourcentage [V PCG art. 622-2 et 622-3 ; ANC art. 271-5 ; F04 R9]. Le résultat à terminaison est estimé à chaque clôture : 6 400 000 – 5 000 000 = 1 400 000 € fin 2025 ; 6 400 000 – 5 120 000 = 1 280 000 € fin 2026.

| | 31/12/2025 | 31/12/2026 |
|---|---:|---:|
| Pourcentage d'avancement | 1 250 000 / 5 000 000 = **25 %** | 3 840 000 / 5 120 000 = **75 %** |
| Chiffre d'affaires cumulé | **1 600 000** | **4 800 000** |
| Résultat cumulé | 1 400 000 × 25 % = **350 000** | 1 280 000 × 75 % = **960 000** |

Pourcentages 0,25 ; chiffres d'affaires 0,25 ; résultats 0,5 (avec le résultat à terminaison révisé). Chiffre d'affaires de 2026 : 4 800 000 – 1 600 000 = **3 200 000 €** ; coûts de 2026 : 3 840 000 – 1 250 000 = **2 590 000 €**. La révision du coût total ne touche que 2026 : c'est un changement d'estimation, sans retour sur 2025. Comptes individuels à l'achèvement : aucun résultat.

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Avant impôt | + 350 000 | + 610 000 | 960 000 |
| Impôt différé passif (25 %) | – 87 500 | – 152 500 | IDP 240 000 |
| **Net** | **+ 262 500** | **+ 457 500** | **720 000** |

Tableau : 1 pt. La marge à l'avancement n'est imposée qu'à l'achèvement (hypothèse de l'énoncé) : la différence est temporaire et imposable [V art. 272-8 ; F04 R9]. Effets partagés 80 / 20 (question 1.9).

#### b. Écritures (2,5 pts)

| Compte | Débit | Crédit |
|---|---:|---:|
| 4191 Clients – avances et acomptes reçus sur commandes (situations facturées) | 4 500 000 | |
| 4181 Clients – factures à établir (4 800 000 – 4 500 000) | 300 000 | |
| 335 Travaux en cours (coûts engagés cumulés) | | 3 840 000 |
| IDP Impôt différé passif (960 000 × 25 %) | | 240 000 |
| RSV.MODULENE Réserves MODULÈNE (350 000 × 75 %) | | 262 500 |
| RST.MODULENE Résultat MODULÈNE (610 000 × 75 %) | | 457 500 |
| *C2 – Groupe scolaire à l'avancement (bilan), 1,5* | **4 800 000** | **4 800 000** |
| 7133 Variation des en-cours de production de biens (coûts de 2026) | 2 590 000 | |
| CH_ID Charge d'impôt différé (610 000 × 25 %) | 152 500 | |
| RES_CR Résultat | 457 500 | |
| 704 Travaux (4 800 000 – 1 600 000) | | 3 200 000 |
| *C2R – Chiffre d'affaires de 2026 à l'avancement (compte de résultat), 1* | **3 200 000** | **3 200 000** |

Le chiffre d'affaires cumulé (4 800 000) est couvert pour 4 500 000 par les situations, enregistrées en acomptes dans les comptes individuels, et pour le solde par une facture à établir. Le bilan consolidé ne montre plus d'en-cours pour ce contrat.

#### c. Maison de santé : perte à terminaison (1,5 pt)

- **Règle (0,5).** Quelle que soit la méthode, la perte globale probable est provisionnée, sous déduction des pertes déjà constatées [V PCG art. 622-6, p. 63-64 ; F04 R9 et § 20.2]. Perte à terminaison : 2 000 000 – 2 160 000 = **– 160 000 €**, entièrement constatée dès 2026 dans les deux méthodes.
- **Montants (0,75).** Avancement : 648 000 / 2 160 000 = 30 %.

| | Comptes individuels (achèvement) | Comptes consolidés (avancement) |
|---|---:|---:|
| Chiffre d'affaires | 0 | 2 000 000 × 30 % = 600 000 |
| Coûts de 2026 | 648 000 (en travaux en cours) | 648 000 (charges) |
| Perte dégagée par l'avancement | — | – 48 000 |
| Provision pour pertes sur contrats | 160 000 | 160 000 – 48 000 = 112 000 |
| **Résultat du contrat** | **– 160 000** | **– 160 000** |

- **Conséquence (0,25).** Le résultat est le même : le retraitement ne change que la présentation (chiffre d'affaires + 600 000, variation des en-cours – 648 000, dotation – 48 000) et ne crée **aucun impôt différé**. Facture à établir : 600 000 – 500 000 = 100 000 €.

| Compte | Débit | Crédit |
|---|---:|---:|
| 4191 Clients – avances et acomptes reçus sur commandes | 500 000 | |
| 4181 Clients – factures à établir | 100 000 | |
| 1516 Provisions pour pertes sur contrats (160 000 – 112 000) | 48 000 | |
| 335 Travaux en cours | | 648 000 |
| *C3 – Maison de santé à l'avancement (bilan)* | **648 000** | **648 000** |
| 7133 Variation des en-cours de production de biens | 648 000 | |
| 704 Travaux | | 600 000 |
| 6815 Dotations aux provisions d'exploitation | | 48 000 |
| *C3R – Maison de santé (compte de résultat)* | **648 000** | **648 000** |

Les écritures C3 et C3R ne sont pas exigées si les montants du tableau sont justes ; elles servent à la question 1.10.

---

### 1.7 Acquisition de BASIVELLE (6 pts)

#### a. Coût d'acquisition, actif net évalué et écart (2,5 pts)

**Coût d'acquisition (0,75).** Selon le règlement ANC, le coût d'acquisition comprend le prix et les coûts directement imputables, **nets de l'économie d'impôt** [V art. 231-2, p. 20 ; F05 § 1.1] : 3 660 000 + 80 000 × 75 % = **3 720 000 €** (`JUR-G02`). Les honoraires, passés en charges par TRÉMOVAL et déduits fiscalement, sont donc retirés du résultat consolidé et ajoutés au coût des titres pour 60 000 €.

**Actif net évalué au 01/01/2026 (1)** [V art. 231-9, 232-1, 272-13 ; F05 § 1.2]

| Élément | Montant |
|---|---:|
| Capital | 2 000 000 |
| Réserves et report à nouveau | 3 400 000 |
| Écart d'évaluation du parc de modules (4 800 000 – 3 840 000) | + 960 000 |
| Impôt différé passif (960 000 × 25 %) | – 240 000 |
| Provision pour remise en état (passif identifiable non comptabilisé) | – 160 000 |
| Impôt différé actif (160 000 × 25 %) | + 40 000 |
| **Actif net évalué** | **6 000 000** |

L'obligation de restituer les modules remis en état est une obligation envers le loueur, née des dommages de 2025, dont l'extinction entraînera une sortie de ressources estimée de façon fiable : c'est un passif identifiable de BASIVELLE à la date d'acquisition, même s'il n'est pas comptabilisé dans ses comptes.

**Écart d'acquisition (0,75)** : 3 720 000 – 70 % × 6 000 000 = 3 720 000 – 4 200 000 = **– 480 000 €**, un écart **négatif** [V art. 231-9 ; F05 § 1.3].

#### b. Origine, vérification et traitement (1,5 pt)

- **Origine (0,5).** Un écart négatif correspond généralement soit à un gain potentiel lié à une acquisition dans des **conditions avantageuses**, soit à une **rentabilité insuffisante** de l'entité acquise [V commentaire IR4 sous art. 231-12, p. 24 ; F05 § 8]. Ici, BASIVELLE est bénéficiaire et son plan prévoit des bénéfices : rien ne traduit une rentabilité insuffisante. En revanche, le vendeur était **contraint** de céder avant le 31/12/2025 par l'accord conclu avec ses banques, et faute de temps il n'a consulté qu'un acquéreur : TRÉMOVAL a profité de cette contrainte. L'écart provient d'une acquisition dans des conditions avantageuses.
- **Vérification (0,5).** Avant de le comptabiliser, il faut s'assurer qu'il ne vient pas d'une erreur : réexaminer l'identification et l'évaluation des actifs et passifs (un passif oublié, comme la remise en état, ou un actif surévalué fausserait l'écart). C'est ce qu'a fait l'expert en janvier 2027, qui a confirmé ses évaluations ; de plus, des actifs incorporels identifiés sans marché actif ne sont pas comptabilisés s'ils créent ou augmentent un écart négatif [V art. 231-12, p. 24] : l'expert n'en a relevé aucun.
- **Traitement (0,5).** L'écart négatif est inscrit au passif et rapporté au résultat ; s'il provient d'une acquisition dans des conditions avantageuses, la reprise est **immédiate** [V art. 231-12 et IR3, p. 24 ; manuel] : **480 000 €** en 2026, sur la ligne des reprises des écarts d'acquisition du résultat d'exploitation, **au seul groupe** (l'écart ne porte que sur la part de l'acquéreur). Il ne reste rien au passif au 31/12/2026.

#### c. Écritures (2 pts)

| Compte | Débit | Crédit |
|---|---:|---:|
| 261.TREMOVAL Titres de participation BASIVELLE (80 000 × 75 %) | 60 000 | |
| RST.TREMOVAL Résultat TRÉMOVAL | | 60 000 |
| *C4 – Frais incorporés au coût des titres (bilan)* | **60 000** | **60 000** |
| 695 Impôts sur les bénéfices (économie d'impôt incorporée au coût des titres) | 20 000 | |
| RES_CR Résultat | 60 000 | |
| 6226 Honoraires | | 80 000 |
| *C4R – Frais d'acquisition des titres (compte de résultat)* | **80 000** | **80 000** |

C4 et C4R : 0,5. Amortissement de l'écart d'évaluation du parc : 960 000 / 6 = 160 000 € en 2026 ; impôt différé 40 000 € ; net 120 000 €. La provision pour remise en état, inchangée et non utilisée en 2026, n'a pas d'effet sur le résultat de 2026.

| Compte | Débit | Crédit |
|---|---:|---:|
| 2154 Matériels industriels – parc de modules (4 800 000 – 3 840 000) | 960 000 | |
| IDA Impôt différé actif sur la provision pour remise en état (160 000 × 25 %) | 40 000 | |
| RST.BASIVELLE Résultat BASIVELLE (160 000 × 75 %) | 120 000 | |
| 2815 Amortissements des installations, matériel et outillage | | 160 000 |
| IDP Impôt différé passif ((960 000 – 160 000) × 25 %) | | 200 000 |
| 1526 Provisions pour remise en état | | 160 000 |
| RSV.BASIVELLE Réserves BASIVELLE (720 000 – 120 000) | | 600 000 |
| *C5 – Actifs et passifs identifiables de BASIVELLE (bilan), 0,75* | **1 120 000** | **1 120 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 160 000 | |
| CH_ID Produit d'impôt différé (160 000 × 25 %) | | 40 000 |
| RES_CR Résultat | | 120 000 |
| *C5R – Amortissement de l'écart d'évaluation (compte de résultat), 0,25* | **160 000** | **160 000** |

L'écart négatif est inscrit par l'élimination des titres (C13, question 1.9) ; sa reprise :

| Compte | Débit | Crédit |
|---|---:|---:|
| EA_NEG Écart d'acquisition négatif BASIVELLE | 480 000 | |
| RST_G Résultat consolidé – part du groupe | | 480 000 |
| *C6 – Reprise de l'écart négatif (bilan)* | **480 000** | **480 000** |
| RES_CR Résultat | 480 000 | |
| REP_EA_NEG Reprise de l'écart d'acquisition négatif | | 480 000 |
| *C6R – Reprise de l'écart négatif (compte de résultat)* | **480 000** | **480 000** |

C6 et C6R : 0,5.

---

### 1.8 Opérations internes (5 pts)

#### a. Cession de la plateforme (3,5 pts)

**Analyse (0,75).** Pour le groupe, la plateforme n'a pas été vendue : elle est seulement passée de TRÉMOVAL à BASIVELLE. Plus-value réalisée par TRÉMOVAL le 01/07/2026 : terrain 640 000 – 400 000 = **240 000 €** ; bâtiment 1 760 000 – (2 320 000 – 1 160 000) = **600 000 €** ; total **840 000 €**. Les biens sont ramenés à leur valeur pour le groupe [V art. 251-2, p. 45 ; F04 R14 et § 20.3]. Le terrain, non amortissable, garde sa plus-value éliminée tant qu'il reste dans le groupe ; celle du bâtiment se réalise au rythme de l'amortissement : BASIVELLE amortit 1 760 000 / 10 × 6/12 = 88 000 € en 2026, le groupe 1 160 000 / 10 × 6/12 = 58 000 €, soit un **excédent de 30 000 €** à annuler (600 000 / 10 × 6/12).

| | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---|
| Plus-value sur le terrain | – 240 000 | Terrain – 240 000 |
| Plus-value sur le bâtiment | – 600 000 | Bâtiment – 600 000 |
| Excédent d'amortissement | + 30 000 | Amortissements – 30 000 |
| Avant impôt | **– 810 000** | |
| Impôt différé actif (25 %) | + 202 500 | IDA 202 500 |
| **Net** | **– 607 500** | |

Tableau : 0,75. Tout l'effet est en résultat de 2026 (cession de l'exercice), aucun en réserves. La plus-value a été imposée chez TRÉMOVAL et la base fiscale des biens chez BASIVELLE est leur prix d'achat : la valeur consolidée, inférieure de 810 000 €, crée une différence temporaire **déductible**, donc un impôt différé actif [V art. 272-8 ; F04 R14].

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.TREMOVAL Résultat TRÉMOVAL (810 000 × 75 %) | 607 500 | |
| IDA Impôt différé actif (810 000 × 25 %) | 202 500 | |
| 2813 Amortissements des constructions (excédent de 2026) | 30 000 | |
| 2115 Terrains bâtis (640 000 – 400 000) | | 240 000 |
| 2131 Bâtiments (1 760 000 – 1 160 000) | | 600 000 |
| *C7 – Plus-value interne sur la plateforme (bilan), 1* | **840 000** | **840 000** |
| 757 Produits des cessions d'immobilisations incorporelles et corporelles (TRÉMOVAL) | 2 400 000 | |
| 657 Valeurs comptables des immobilisations incorporelles et corporelles cédées (TRÉMOVAL) | | 1 560 000 |
| 68112 Dotations aux amortissements des immobilisations corporelles (BASIVELLE) | | 30 000 |
| CH_ID Produit d'impôt différé | | 202 500 |
| RES_CR Résultat | | 607 500 |
| *C7R – Annulation de la cession interne (compte de résultat), 0,75* | **2 400 000** | **2 400 000** |

Pour le groupe, il n'y a eu ni produit de cession ni sortie d'immobilisation : le prix (757) et la valeur comptable (657) sont annulés pour leur montant brut.

**Imputation (0,25).** Un résultat interne est réparti entre le groupe et les minoritaires de la société **qui l'a réalisé** [V art. 251-2 ; manuel] : la plus-value a été réalisée par TRÉMOVAL, société consolidante ; son élimination est entièrement **à la charge du groupe**, de même que la reprise progressive par l'excédent d'amortissement, bien que le bâtiment et sa dotation figurent dans les comptes de BASIVELLE. Les minoritaires de BASIVELLE ne sont pas concernés : leur part des capitaux propres de BASIVELLE n'a pas été accrue par cette plus-value.

#### b. Dividendes (1 pt)

Les dividendes reçus de sociétés consolidées sont éliminés du résultat de la société qui les reçoit et portés en réserves [V art. 251-2 ; art. 262-3, p. 49 ; F04 R14].

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.TREMOVAL Résultat TRÉMOVAL | 400 000 | |
| RSV.TREMOVAL Réserves TRÉMOVAL | | 400 000 |
| *C8 – Dividende de MODULÈNE (bilan)* | **400 000** | **400 000** |
| 7611 Revenus des titres de participation (80 % × 500 000) | 400 000 | |
| RES_CR Résultat | | 400 000 |
| *C8R – Dividende de MODULÈNE (compte de résultat)* | **400 000** | **400 000** |
| RST.TREMOVAL Résultat TRÉMOVAL | 40 000 | |
| RSV.TREMOVAL Réserves TRÉMOVAL | | 40 000 |
| *C9 – Dividende de PANÉVRE (bilan)* | **40 000** | **40 000** |
| 7611 Revenus des titres de participation (25 % × 160 000) | 40 000 | |
| RES_CR Résultat | | 40 000 |
| *C9R – Dividende de PANÉVRE (compte de résultat)* | **40 000** | **40 000** |

MODULÈNE (0,5) : le dividende de 400 000 € n'est pas un produit du groupe, qui a déjà constaté en 2025 sa part du bénéfice distribué ; les 100 000 € versés à M. HAUDRICOURT sont sortis du groupe et ont réduit les capitaux propres de MODULÈNE, donc les intérêts minoritaires. PANÉVRE (0,5) : le dividende, versé malgré la perte de 2026 sur le bénéfice de 2025, est éliminé de même ; il réduit les capitaux propres de PANÉVRE, donc la **valeur des titres mis en équivalence** (question 1.9).

#### c. Opérations entre MODULÈNE et BASIVELLE (0,5 pt)

| Compte | Débit | Crédit |
|---|---:|---:|
| 706 Prestations de services (MODULÈNE) | 90 000 | |
| 6155 Entretien et réparations sur biens mobiliers (BASIVELLE) | | 90 000 |
| *C10 – Réparations internes (compte de résultat)* | **90 000** | **90 000** |
| 401 Fournisseurs (BASIVELLE) | 36 000 | |
| 411 Clients (MODULÈNE) | | 36 000 |
| *C11 – Dette de BASIVELLE envers MODULÈNE (bilan)* | **36 000** | **36 000** |

Les réparations étant facturées à leur coût et passées en charges, elles ne laissent aucun résultat interne [V art. 251-1, p. 45].

---

### 1.9 Partage et mise en équivalence (11 pts)

#### a. MODULÈNE (3 pts)

| | Total retraité | Groupe (80 %) | Minoritaires (20 %) |
|---|---:|---:|---:|
| Capital | 3 000 000 | 2 400 000 | 600 000 |
| Réserves et report à nouveau | 5 100 000 | 4 080 000 | 1 020 000 |
| Dérogatoires au 01/01/2026, nets d'impôt (C1) | 240 000 | 192 000 | 48 000 |
| Marge du groupe scolaire de 2025, nette d'impôt (C2) | 262 500 | 210 000 | 52 500 |
| **Capitaux propres retraités hors résultat** | **8 602 500** | **6 882 000** | **1 720 500** |
| Élimination des titres | | – 2 400 000 | |
| **Réserves consolidées** | | **4 482 000** | **1 720 500** |
| **Résultat retraité** (1 316 000 + 118 500 + 457 500) | **1 892 000** | **1 513 600** | **378 400** |

Tableau : 2 (capitaux propres retraités 0,75 ; titres et réserves 0,5 ; résultat retraité et partage 0,75). Les titres ont été souscrits au nominal à la constitution : ils égalent 80 % du capital, **aucun écart d'acquisition**. Le contrat de la maison de santé ne modifie pas le résultat. Intérêts minoritaires de MODULÈNE : 1 720 500 + 378 400 = **2 098 900 €**.

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.MODULENE Capital MODULÈNE | 3 000 000 | |
| RSV.MODULENE Réserves retraitées (5 100 000 + 240 000 + 262 500) | 5 602 500 | |
| RST.MODULENE Résultat retraité | 1 892 000 | |
| 261.TREMOVAL Titres de participation MODULÈNE | | 2 400 000 |
| RSV_G Réserves consolidées – part du groupe | | 4 482 000 |
| RSV_M Intérêts minoritaires – capital et réserves | | 1 720 500 |
| RST_G Résultat consolidé – part du groupe | | 1 513 600 |
| RST_M Intérêts minoritaires – résultat | | 378 400 |
| *C12 – Élimination des titres MODULÈNE et partage, 1* | **10 494 500** | **10 494 500** |

#### b. BASIVELLE (3 pts)

Résultat retraité de 2026 : 645 000 – 120 000 (amortissement net de l'écart sur le parc, C5) = **525 000 €**. La plus-value interne sur la plateforme et son excédent d'amortissement sont imputés à TRÉMOVAL (question 1.8) : ils n'entrent pas dans ce résultat.

| | Total retraité | Groupe (70 %) | Minoritaires (30 %) |
|---|---:|---:|---:|
| Capital | 2 000 000 | 1 400 000 | 600 000 |
| Réserves et report à nouveau | 3 400 000 | 2 380 000 | 1 020 000 |
| Écart d'évaluation du parc, net d'impôt | 720 000 | 504 000 | 216 000 |
| Provision pour remise en état, nette d'impôt | – 120 000 | – 84 000 | – 36 000 |
| **Capitaux propres retraités hors résultat (actif net évalué)** | **6 000 000** | **4 200 000** | **1 800 000** |
| Élimination des titres (coût d'acquisition) | | – 3 720 000 | |
| Écart d'acquisition négatif inscrit au passif | | – 480 000 | |
| **Réserves consolidées** | | **0** | **1 800 000** |
| **Résultat retraité de 2026** | **525 000** | **367 500** | **157 500** |
| Reprise de l'écart d'acquisition négatif (C6) | | + 480 000 | |
| **Résultat consolidé** | | **847 500** | **157 500** |

Tableau : 1,5. Acquise le 01/01/2026, BASIVELLE n'apporte aucune réserve consolidée au groupe : ses réserves retraitées sont des capitaux propres acquis. Les droits des minoritaires sont calculés sur l'**actif net évalué**, écarts d'évaluation compris [V art. 232-1, p. 24 ; manuel] : **intérêts minoritaires au 31/12/2026 = 1 800 000 + 157 500 = 1 957 500 €** (0,5).

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.BASIVELLE Capital BASIVELLE | 2 000 000 | |
| RSV.BASIVELLE Réserves retraitées (3 400 000 + 600 000) | 4 000 000 | |
| RST.BASIVELLE Résultat retraité | 525 000 | |
| 261.TREMOVAL Titres de participation BASIVELLE (3 660 000 + 60 000) | | 3 720 000 |
| EA_NEG Écart d'acquisition négatif | | 480 000 |
| RSV_M Intérêts minoritaires – capital et réserves (30 % × 6 000 000) | | 1 800 000 |
| RST_G Résultat consolidé – part du groupe (70 % × 525 000) | | 367 500 |
| RST_M Intérêts minoritaires – résultat (30 % × 525 000) | | 157 500 |
| *C13 – Élimination des titres BASIVELLE et partage, 1* | **6 525 000** | **6 525 000** |

#### c. Mise en équivalence de PANÉVRE (4 pts)

**Écart d'acquisition (1).** Actif net évalué au 01/01/2025 : 1 200 000 + 1 800 000 + (2 000 000 – 1 520 000) × 75 % = 3 000 000 + 360 000 = **3 360 000 €** ; quote-part de 25 % : 840 000 € ; écart d'acquisition : 1 080 000 – 840 000 = **240 000 €** [V art. 262-2, p. 49 ; F05 § 4], amorti sur dix ans (manuel) : 24 000 € en 2025 et en 2026 ; valeur nette au 31/12/2026 : **192 000 €**, présentée parmi les écarts d'acquisition.

**Valeur d'équivalence et quote-part (1,5).** Écart d'évaluation amorti sur six ans : 80 000 € par an, 60 000 € net d'impôt.

| PANÉVRE | Montant |
|---|---:|
| Capital | 1 200 000 |
| Réserves au 31/12/2026 (1 800 000 + 400 000 – 160 000 de dividende) | 2 040 000 |
| Écart d'évaluation net d'impôt au 31/12/2025 (360 000 – 60 000) | 300 000 |
| **Capitaux propres retraités hors résultat** | **3 540 000** |
| Résultat retraité de 2026 (– 560 000 – 60 000) | – 620 000 |
| **Capitaux propres retraités au 31/12/2026** | **2 920 000** |
| **Titres mis en équivalence (25 %)** | **730 000** |
| Quote-part du résultat de 2026 (25 % × – 620 000) | **– 155 000** |
| Amortissement de 2026 de l'écart d'acquisition | – 24 000 |
| **Résultat net lié aux entités mises en équivalence** | **– 179 000** |

La quote-part du résultat et l'amortissement de l'écart d'acquisition figurent sur la ligne des entités mises en équivalence [V art. 262-3, p. 49]. La valeur d'équivalence reste positive : la perte la réduit sans l'annuler (`JUR-G03` : écarts d'évaluation et d'acquisition pris en compte).

**Réserves consolidées (0,5).** 25 % × 3 540 000 – 1 080 000 + 240 000 – 24 000 = 885 000 – 864 000 = **+ 21 000 €**. Contrôle : quote-part du résultat retraité de 2025 (25 % × (400 000 – 60 000) = 85 000) – amortissement de l'écart d'acquisition de 2025 (24 000) – dividende de 2026 (40 000, réduction de la valeur des titres, porté dans les réserves de TRÉMOVAL par C9) = 21 000 €. Au total, PANÉVRE accroît les réserves consolidées de 61 000 € (21 000 + 40 000).

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence (25 % × 2 920 000) | 730 000 | |
| EA.PANEVRE Écart d'acquisition PANÉVRE | 240 000 | |
| RST_G Résultat consolidé – part du groupe (25 % × – 620 000) | 155 000 | |
| 261.TREMOVAL Titres de participation PANÉVRE | | 1 080 000 |
| AMO_EA.PANEVRE Amortissements de l'écart d'acquisition (2025) | | 24 000 |
| RSV_G Réserves consolidées – part du groupe | | 21 000 |
| *C14 – Mise en équivalence de PANÉVRE (bilan)* | **1 125 000** | **1 125 000** |
| QP_MEE Résultat net lié aux entités mises en équivalence | 155 000 | |
| RES_CR Résultat | | 155 000 |
| *C14R – Quote-part du résultat de PANÉVRE (compte de résultat)* | **155 000** | **155 000** |
| RST_G Résultat consolidé – part du groupe | 24 000 | |
| AMO_EA.PANEVRE Amortissements de l'écart d'acquisition | | 24 000 |
| *C15 – Amortissement de 2026 de l'écart d'acquisition (bilan)* | **24 000** | **24 000** |
| QP_MEE Résultat net lié aux entités mises en équivalence | 24 000 | |
| RES_CR Résultat | | 24 000 |
| *C15R – Amortissement de 2026 de l'écart d'acquisition (compte de résultat)* | **24 000** | **24 000** |

#### d. Capitaux propres consolidés au 31/12/2026 (1 pt)

| | Montant | Détail |
|---|---:|---|
| Capital (TRÉMOVAL) | 8 000 000 | le capital des filiales est éliminé avec les titres |
| Réserves consolidées | **7 543 000** | TRÉMOVAL 2 600 000 + dividendes reclassés 440 000 + MODULÈNE 4 482 000 + BASIVELLE 0 + PANÉVRE 21 000 |
| Résultat part du groupe | **3 454 600** | TRÉMOVAL 2 260 000 + 60 000 – 607 500 – 440 000 = 1 272 500 ; MODULÈNE 1 513 600 ; BASIVELLE 367 500 + 480 000 ; PANÉVRE – 179 000 |
| **Capitaux propres part du groupe** | **18 997 600** | |
| **Intérêts minoritaires** | **4 056 400** | MODULÈNE 2 098 900 + BASIVELLE 1 957 500, dont résultat 535 900 |
| Capitaux propres de l'ensemble | 23 054 000 | |

Réserves 0,25 ; résultat 0,25 ; intérêts minoritaires présentés hors des capitaux propres part du groupe 0,5 [V art. 281-1 ; F14 § 1.2].

---

### 1.10 Compte de résultat consolidé de 2026 (5 pts)

#### a. Compte de résultat consolidé par nature (4 pts)

| | Cumul des comptes individuels | Retraitements et éliminations | Consolidé | Justification |
|---|---:|---:|---:|---|
| Chiffre d'affaires | 65 690 000 | – 8 690 000 | **57 000 000** | – 12 400 000 ventes de modules ; – 90 000 réparations (C10) ; + 3 200 000 groupe scolaire (C2R) ; + 600 000 maison de santé (C3R) |
| Autres produits d'exploitation | 5 848 000 | – 5 638 000 | **210 000** | – 2 590 000 et – 648 000 variations des en-cours (C2R, C3R) ; – 2 400 000 prix de cession interne (C7R) |
| Achats consommés | – 36 738 000 | + 12 400 000 | **– 24 338 000** | achats de modules à MODULÈNE |
| Charges de personnel | – 16 800 000 | | **– 16 800 000** | |
| Autres charges d'exploitation | – 7 580 000 | + 1 730 000 | **– 5 850 000** | + 80 000 honoraires d'acquisition (C4R) ; + 1 560 000 valeur comptable cédée (C7R) ; + 90 000 réparations (C10) |
| Impôts et taxes | – 820 000 | | **– 820 000** | |
| Dotations aux amortissements, dépréciations et provisions | – 3 880 000 | – 82 000 | **– 3 962 000** | + 48 000 provision de la maison de santé (C3R) ; – 160 000 écart sur le parc (C5R) ; + 30 000 excédent d'amortissement (C7R) |
| **Résultat d'exploitation avant dotations et reprises des écarts d'acquisition** | 5 720 000 | | **5 440 000** | |
| Reprises des écarts d'acquisition négatifs | — | + 480 000 | **480 000** | BASIVELLE (C6R), ligne propre |
| **Résultat d'exploitation après dotations et reprises des écarts d'acquisition** | | | **5 920 000** | |
| Charges et produits financiers | – 30 000 | – 440 000 | **– 470 000** | dividendes internes (C8R, C9R) |
| Charges et produits exceptionnels | – 158 000 | + 158 000 | **0** | dotation aux dérogatoires annulée (C1R) |
| Impôts sur les résultats | – 1 311 000 | + 30 500 | **– 1 280 500** | exigibles – 1 331 000 (– 20 000, C4R) ; différés + 50 500 : – 39 500 (C1R), – 152 500 (C2R), + 40 000 (C5R), + 202 500 (C7R) |
| **Résultat net des entités intégrées** | 4 221 000 | | **4 169 500** | |
| Résultat net lié aux entités mises en équivalence | — | – 179 000 | **– 179 000** | PANÉVRE : quote-part – 155 000 et amortissement de l'écart d'acquisition – 24 000 |
| **Résultat net de l'ensemble consolidé** | **4 221 000** | **– 230 500** | **3 990 500** | |
| Intérêts minoritaires | | | **– 535 900** | MODULÈNE 378 400 ; BASIVELLE 157 500 |
| **Résultat net (part du groupe)** | | | **3 454 600** | |

Répartition : chiffre d'affaires et éliminations des ventes internes 1 ; autres produits, autres charges et dotations (cession interne annulée en brut, provision de la maison de santé) 1 ; reprise de l'écart négatif sur sa ligne et sous-totaux d'exploitation 0,5 ; financier et exceptionnel 0,5 ; impôts, différés distingués 0,5 ; ligne des entités mises en équivalence, intérêts minoritaires et part du groupe 0,5 [V art. 281-2, p. 67 ; F14 § 1.3].

Contrôle par les contributions au résultat part du groupe : TRÉMOVAL 1 272 500 ; MODULÈNE 1 513 600 ; BASIVELLE 367 500 ; reprise de l'écart négatif 480 000 ; PANÉVRE – 179 000 ; total **3 454 600 €**. Le chiffre d'affaires consolidé, 57 M€, est celui que publie le groupe.

#### b. Différences avec un état du résultat net et des autres éléments du résultat global en IFRS (1 pt)

Deux différences parmi les suivantes, 0,5 chacune [V F14 § 1.3, § 2.3 et § 4] :
- **Résultat global** : les IFRS (IAS 1 en 2026) présentent, après le résultat net, les autres éléments du résultat global (reclassables ou non) et le résultat global, attribués aux propriétaires de la société mère et aux participations ne donnant pas le contrôle ; le modèle ANC s'arrête au résultat net, sans aucun état du résultat global.
- **Entreprises associées** : le modèle ANC place le résultat net lié aux entités mises en équivalence après le résultat net des entités intégrées, avec l'amortissement de leur écart d'acquisition ; en IFRS, la quote-part du résultat net des entreprises associées est un poste de l'état, sans amortissement d'écart (le goodwill d'une entreprise associée n'est pas amorti).
- **Écarts d'acquisition et éléments exceptionnels** : le modèle ANC a une ligne pour les dotations et reprises des écarts d'acquisition dans le résultat d'exploitation et un résultat exceptionnel ; en IFRS, aucun élément extraordinaire n'est présenté et un écart négatif n'est pas repris par étapes : le profit d'une acquisition à des conditions avantageuses est comptabilisé en résultat à la date d'acquisition.
- **Vocabulaire** : intérêts minoritaires en ANC, participations ne donnant pas le contrôle en IFRS.

---

### Réponses tolérées
- **1.1 a** : seuils comparés sans le tableau, si le premier franchissement en 2026 et la règle des deux exercices consécutifs sont exposés ; mention de l'option pour les IFRS (que le groupe n'a pas retenue), si l'application intégrale du règlement choisi est relevée.
- **1.1 b** : définition du produit en termes d'« accroissement d'avantages économiques » (définition antérieure du cadre conceptuel), si l'augmentation d'actif liée aux travaux exécutés est identifiée.
- **1.3** : écart d'acquisition de PANÉVRE présenté dans la valeur des titres mis en équivalence (présentation IFRS), si la quote-part et l'amortissement sont justes : – 0,25.
- **1.4** : évaluation des actifs et passifs de BASIVELLE placée avant les retraitements de MODULÈNE (traitements indépendants), si l'ordre retraitements, cumul, éliminations, partage est respecté.
- **1.6 c** : retraitement présenté sans écritures, si le tableau des montants et l'absence d'impôt différé sont justes.
- **1.7 c** : provision pour remise en état et écart sur le parc enregistrés dans deux écritures distinctes.
- **1.8 a** : excédent d'amortissement imputé à BASIVELLE et partagé 70 / 30, si la plus-value elle-même est imputée au groupe : – 0,25.
- **1.9 c** : mise en équivalence présentée en une seule écriture (quote-part et amortissement de 2026 compris dans C14), si les montants et la ligne du compte de résultat sont justes.
- **1.9 c** : incidence sur les réserves présentée pour + 61 000 € (dividende de PANÉVRE compris), si la décomposition 85 000 – 24 000 est juste.
- **1.10 a** : présentation sans la colonne du cumul, si chaque écart est justifié ; intérêts minoritaires présentés avec un signe positif et la mention « à déduire ».
- **Tous** : montants cohérents avec les erreurs antérieures du candidat (erreur non sanctionnée deux fois).

### Erreurs fréquentes
- **Obligation de consolider** : obligation déduite du seul contrôle des filiales, sans examen de l'exemption ; seuils examinés sur la seule année 2026, ou deux critères dépassés en 2026 jugés suffisants ; règles des comptes volontaires jugées libres (`JUR-F06`).
- **Cadre conceptuel** : produit rattaché à la livraison ou à la facturation ; définition confondue avec celle d'un actif ; cadre conceptuel présenté comme obligatoire pour un groupe en ANC.
- **Périmètre** : PANÉVRE jugée sous contrôle conjoint à cause de ses deux sièges ; influence notable affirmée sans indice (`JUR-F07`).
- **Dérogatoires** : annuité fiscale calculée sur la valeur d'origine en 2026 ; impôt différé actif au lieu de passif ; stock d'ouverture porté en résultat (`JUR-F05`, `JUR-G06`).
- **Contrat à long terme** : résultat à terminaison de 2025 conservé en 2026 ; chiffre d'affaires de 2026 confondu avec le chiffre d'affaires cumulé ; effet de 2025 porté au résultat de 2026 ; impôt différé omis ; provision de la maison de santé laissée à 160 000 € à l'avancement, ce qui compte deux fois 48 000 € de perte (`JUR-G04`).
- **BASIVELLE** : coût d'acquisition sans les frais, ou frais ajoutés pour 80 000 € sans l'économie d'impôt (`JUR-G02`) ; passif de remise en état oublié dans l'actif net ; écart négatif repris sur plusieurs exercices malgré les conditions avantageuses ; reprise partagée avec les minoritaires ; écart négatif présenté en diminution des actifs (`JUR-G01`).
- **Cession interne** : plus-value du terrain reprise par amortissement ; excédent d'amortissement calculé sur douze mois ; impôt différé passif ; élimination partagée 70 / 30 ; 757 et 657 laissés au compte de résultat consolidé.
- **Dividendes et mise en équivalence** : dividende de PANÉVRE laissé en produit ; valeur d'équivalence calculée sans l'écart d'évaluation ou avec l'écart d'acquisition ; amortissement de l'écart d'acquisition de PANÉVRE placé sur la ligne des écarts d'acquisition des entités intégrées (`JUR-G03`).
- **Partage et compte de résultat** : partage sur des capitaux propres non retraités (`JUR-G04`) ; réserves de BASIVELLE à l'acquisition comptées en réserves consolidées ; intérêts minoritaires calculés sur les capitaux propres comptables ; quote-part négative de PANÉVRE placée dans le résultat financier ; montants sans justification (`JUR-F02`), écritures non équilibrées (`JUR-F04`).

### Références
- Code de commerce : L. 233-16 I et II, L. 233-17 2°, L. 230-2, D. 230-2 [V, F03 § 1.1 et § 28.1] ; L. 233-24 [V, F03 § 28.2].
- Code général des impôts : art. 39 A [V, F04 § 20.1] ; art. 39, 1, 5° [V, F04 § 20.2].
- Cadre conceptuel de l'IASB (2018) : définitions des produits et des charges [V Project Summary, p. 9, F03 § 28.4].
- PCG : art. 622-2, 622-3, 622-6 (contrats à long terme, perte à terminaison) [V, F04 R9 et § 20.2].
- Règlement ANC n° 2020-01 : art. 111-1, 111-2, 121-1, 121-3, 122-1 à 122-3 [V, F03 § 28.2 et § 28.3] ; art. 211-5, 211-10, 221-1, 221-2, 221-4 [V, F03 § 2 et § 3] ; art. 231-2, 231-9, 231-12 et commentaires IR3 et IR4, 232-1, 262-2, 262-3, 272-13 [V, F05 § 1, § 4 et § 8] ; art. 251-1, 251-2, 271-5, 272-1, 272-8 [V, F04 R1, R9, R14] ; art. 281-1, 281-2 [V, F14 § 1.2 et § 1.3].
- IAS 1 § 81A, 82, 82A, 87 [V, F14 § 2.3].

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification, effets, renonciation, différence avec un rachat des actions, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 1,5 |
| 2.2 Régime de faveur : conséquences pour les deux sociétés, sort fiscal du mali | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 1,5 |
| 2.3 Contrôle, sens de l'opération, mode d'évaluation, réponse à M. VERNOIS | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.4 Actif net comptable apporté, quote-parts rémunérée et non rémunérée | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 1 |
| 2.5 a) Parité, actions émises, augmentation de capital, prime, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2,5 |
| 2.5 b) Soulte, équité, limite légale, rémunération envisagée par M. VERNOIS | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.6 Mali, mali technique et vrai mali, affectation | `1.2.e` Calculer et analyser le boni ou mali de fusion | 4,5 |
| 2.7 a) SANIVÈRE : augmentation de capital, réalisation des apports, soulte | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2 |
| 2.7 b) SANIVÈRE : annulation des actions ROMBAUVIL, mali technique et vrai mali | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.7 c) ROMBAUVIL : transmission du patrimoine | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1 |
| 2.7 d) ROMBAUVIL : droits des associés, remise des actions et de la soulte, droits de SANIVÈRE | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 1 |
| 2.8 Amortissements dérogatoires, frais de fusion, créance réciproque | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.9 Note à M. VERNOIS | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Qualification, effets et référentiel (1,5 pt)

- *Qualification et effets (0,5 pt).* L'opération est une **fusion par absorption** : ROMBAUVIL transmet son patrimoine à SANIVÈRE, société qui existe déjà [V C. com. L. 236-1, al. 1, PCG art. 710-2, F01 § 1]. ROMBAUVIL est **dissoute sans liquidation** ; son patrimoine passe **à titre universel** à SANIVÈRE, dans l'état où il se trouve à la réalisation, et ses associés autres que SANIVÈRE (ROMBAUVIL Participations et Mme Élodie ROMBAUVIL) deviennent associés de SANIVÈRE ; ils reçoivent des actions nouvelles et une soulte en espèces limitée à 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, et L. 236-3, I, F01 § 1 et § 4]. Aucune société nouvelle n'étant créée, la fusion prend effet à la date des assemblées qui l'approuvent, le **1er avril 2027** [V C. com. L. 236-4, 2°, F01 § 1].
- *Renonciation (0,5 pt).* SANIVÈRE détient 3 000 actions ROMBAUVIL (15 %). Il n'est pas procédé à l'échange des actions de la société qui disparaît lorsqu'elles sont détenues par la société bénéficiaire [V C. com. L. 236-3, II, 1°, F01 § 5.1] : SANIVÈRE ne peut pas se remettre ses propres actions. Seules les **17 000 actions** des autres associés sont rémunérées. La part de l'apport qui correspond aux 3 000 actions n'est pas rémunérée : elle remplace dans le bilan de SANIVÈRE les titres ROMBAUVIL, qui sont annulés, ce qui fait apparaître un boni ou un mali (2.6).
- *Différence avec un rachat des actions, et référentiel (0,5 pt).*
  - Racheter les 17 000 actions qu'elle ne détient pas coûterait à SANIVÈRE **2 142 000 €** en numéraire aux valeurs d'échange (17 000 × 126). ROMBAUVIL deviendrait sa filiale et garderait son patrimoine, sans transmission. Dans la fusion, au contraire, ROMBAUVIL disparaît, ses associés sont payés en actions SANIVÈRE, et la trésorerie ne sert qu'à la soulte.
  - L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié), qui fixe le mode d'évaluation des apports, leur inscription chez l'absorbante et le traitement du mali [V PCG art. 710-1, 720-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur et sort fiscal du mali (1,5 pt)

- *Conséquences pour ROMBAUVIL (0,5 pt).*
  - Les **plus-values latentes** sur les éléments apportés **ne sont pas imposées** [V CGI art. 210 A-1, F02 § 2] : 240 000 € sur le terrain du dépôt de Nancy, 360 000 € sur le bâtiment, 160 000 € sur l'ensemble de Malzéville. La condition de la soulte est remplie : elle ne dépasse pas 10 % de la valeur nominale des actions attribuées (2.5 b) [V CGI art. 210-0 A, I, 1° a et 3°, F02 § 1].
  - Son **résultat du premier trimestre 2027** est en revanche imposé, quel que soit le régime [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] : l'impôt figure dans ses dettes fiscales, que SANIVÈRE paiera.
  - La reprise de ses **amortissements dérogatoires** (120 000 €) n'est pas imposée chez elle, puisque SANIVÈRE les reconstitue et les réintégrera dans les mêmes conditions [V BOI-IS-FUS-30-20 § 10, F02 § 2].
- *Conséquences pour SANIVÈRE (0,5 pt).* SANIVÈRE prend dans le traité les engagements de l'art. 210 A-3 [V CGI art. 210 A-3, F02 § 4] :
  - a) elle reprend à son passif les provisions dont l'imposition est différée : elle **reconstitue les amortissements dérogatoires** de ROMBAUVIL (2.8) et les reprendra au même rythme que ROMBAUVIL l'aurait fait ;
  - c) elle calculera la plus-value d'une cession future des **terrains** (Nancy et Malzéville) d'après leur valeur fiscale chez ROMBAUVIL (180 000 € et 40 000 €) ;
  - d) les apports étant repris à la **valeur comptable**, aucune plus-value n'est constatée sur les biens amortissables : SANIVÈRE poursuit leurs amortissements sur les valeurs de ROMBAUVIL ;
  - e) elle inscrit les fournitures consommables à leur valeur fiscale (24 000 €).
  - La **vente de l'ensemble de Malzéville** dégagera donc une plus-value imposable égale à la plus-value latente d'aujourd'hui, 160 000 € (280 000 – 40 000 – 80 000), soit **40 000 €** d'impôt à la charge de SANIVÈRE. C'est la raison pour laquelle cette plus-value est retenue nette d'impôt dans le mali (2.6).
- *Sort fiscal du mali (0,5 pt).*
  - **Mali technique** (108 000 €) : son inscription à l'actif ne peut donner lieu à **aucune déduction ultérieure** [V CGI art. 210 A-1, al. 3, F02 § 2 ter]. Il représente des plus-values qui n'ont pas été imposées chez ROMBAUVIL. La part affectée à l'ensemble de Malzéville (18 000 €) sera passée en charge lors de sa vente, mais elle sera **réintégrée** [V BOI-IS-FUS-10-50-20 § 130, F02 § 2 ter] (0,25).
  - **Vrai mali** (54 000 €) : il s'analyse en principe comme une **moins-value à long terme**, les actions ROMBAUVIL étant des titres de participation détenus depuis 2021, plus de deux ans [V BOI-IS-FUS-10-50-20 § 50, F02 § 2 ter]. Le montant net des moins-values à long terme de cette catégorie n'est ni imputable ni reportable [V CGI art. 219, I-a quinquies, F02 § 2 ter]. SANIVÈRE ne réalisant aucune plus-value de cette catégorie en 2027 (annexe 2.5), le vrai mali est **réintégré** : 13 500 € d'impôt ne sont pas économisés (0,25).

---

### 2.3 Contrôle, sens de l'opération et mode d'évaluation des apports (2 pts)

- *Situation de contrôle (0,75 pt).*
  - **SANIVÈRE** est contrôlée par M. VERNOIS, qui détient 55 % des droits de vote et désigne seul le président (avec Mme VERNOIS, le couple en détient 80 %).
  - **ROMBAUVIL** est contrôlée de manière exclusive par **ROMBAUVIL Participations** (75 %), qui en désigne seule les dirigeants.
  - Les **15 %** de SANIVÈRE ne lui donnent pas le contrôle de ROMBAUVIL : elle ne siège dans aucun organe, et aucun pacte ni aucune clause ne lui donne de droit particulier (annexe 2.1).
  - Aucune des deux sociétés ne contrôle l'autre, et aucune entité ne contrôle les deux : l'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1 et 741-2, F01 § 2.1].
- *Sens (0,75 pt).* Avec la rémunération du projet, ROMBAUVIL Participations reçoit 15 000 × 3 / 2 = 22 500 actions SANIVÈRE sur 37 500 : elle en détient **60 %**, la famille ROMBAUVIL 68 % avec Mme Élodie ROMBAUVIL, et M. VERNOIS 17,60 % (2.5 a). L'actionnaire principal de l'absorbée **prend le contrôle de l'absorbante** : la fusion est réalisée **à l'envers** [V PCG art. 742-2, F01 § 2.2]. SANIVÈRE est la société **cible** ; l'initiatrice est ROMBAUVIL, avec sa holding, qui prend le contrôle de SANIVÈRE.
- *Mode d'évaluation et réponse à M. VERNOIS (0,5 pt).*
  - Une fusion à l'envers sous contrôle distinct est évaluée à la **valeur comptable** [V PCG art. 743-1, tableau, cas (3), F01 § 2.3]. L'exception ne joue pas : la part rémunérée de l'actif net comptable (1 530 000 €, 2.4) suffit à libérer l'augmentation de capital (1 020 000 €) [V PCG art. 743-3, F01 § 2.4].
  - Juridiquement, SANIVÈRE absorbe ROMBAUVIL ; économiquement, ce n'est pas SANIVÈRE qui achète ROMBAUVIL, c'est la famille ROMBAUVIL qui prend le contrôle de SANIVÈRE. Les actifs apportés sont ceux de l'initiatrice, qui n'ont pas à être réévalués [V PCG art. 743-1, F01 § 2.3] : la demande de M. VERNOIS ne peut pas être suivie.
  - Les valeurs réelles de ROMBAUVIL servent seulement à fixer la parité [V PCG art. 740-1, F01 § 1].

---

### 2.4 Actif net comptable apporté (1 pt)

- *Actif net apporté (0,5 pt).* Actif net 2 920 000 € – provision pour indemnités de départ à la retraite 60 000 € – emprunts 520 000 € – fournisseurs 210 000 € – dettes sociales 140 000 € – dettes fiscales 190 000 € = **1 800 000 €**.
  - Il est égal aux capitaux propres de ROMBAUVIL (600 000 + 60 000 + 870 000 + 150 000 + 120 000).
  - Il comprend le **résultat du premier trimestre 2027** (150 000 €) et les **amortissements dérogatoires** (120 000 €), provisions réglementées classées dans les capitaux propres [V PCG art. 214-8 et 313-1, F01 § 8].
  - Chaque élément est repris pour sa valeur dans les comptes de ROMBAUVIL [V PCG art. 744-2, F01 § 3.2], valeurs d'origine et amortissements compris [V BOI-IS-FUS-10-20-40-20 § 170 à 180, F01 § 3.2]. Les plus-values latentes (760 000 €) n'y figurent pas.
- *Quote-parts (0,5 pt).*
  - **Rémunérée** : 17 000 / 20 000 = 85 % × 1 800 000 = **1 530 000 €**, qui donne l'augmentation de capital et la prime de fusion (0,25).
  - **Non rémunérée** : 3 000 / 20 000 = 15 % × 1 800 000 = **270 000 €**, qui correspond aux actions détenues par SANIVÈRE et se compare à leur valeur comptable (432 000 €) [V F01 § 5.1] (0,25).

---

### 2.5 Parité, rémunération et soulte (4,5 pts)

**a) Parité, actions émises et répartition du capital (2,5 pts)**
- *Parité exacte (0,5 pt).* Rapport des valeurs d'échange : 126 / 82 = **63 / 41**, fraction irréductible, soit 63 actions SANIVÈRE pour 41 actions ROMBAUVIL (1,5366).
- *Raison de l'arrondi (0,5 pt).* Appliquée aux 17 000 actions rémunérées, la parité exacte donnerait 26 121,95 actions. Il faudrait régler des **rompus** associé par associé : 15 000 × 63 / 41 = 23 048,78 actions pour ROMBAUVIL Participations ; 2 000 × 63 / 41 = 3 073,17 pour Mme Élodie ROMBAUVIL. Le projet retient une parité simple, **3 pour 2**, légèrement inférieure (1,5), complétée par une soulte.
- *Actions émises et augmentation de capital (0,5 pt).* 17 000 × 3 / 2 = **25 500 actions** nouvelles (22 500 pour ROMBAUVIL Participations, 3 000 pour Mme Élodie ROMBAUVIL), soit une **augmentation de capital de 1 020 000 €** (25 500 × 40). SANIVÈRE ne reçoit rien pour ses 3 000 actions.
- *Prime de fusion (0,5 pt).* Quote-part rémunérée de l'actif net comptable – augmentation de capital : 1 530 000 – 1 020 000 = **510 000 €** avant soulte. Après la soulte de 51 000 €, qui rémunère aussi une partie des actions ROMBAUVIL et se prélève sur la prime [F01 § 4] : **459 000 €**.
- *Répartition du capital et conclusion (0,5 pt).*

| Associé de SANIVÈRE | Avant (actions) | % avant | Après (actions) | % après |
|---|---:|---:|---:|---:|
| M. Laurent VERNOIS | 6 600 | 55,00 % | 6 600 | 17,60 % |
| Mme Nathalie VERNOIS | 3 000 | 25,00 % | 3 000 | 8,00 % |
| M. Julien THIÉBAUT | 2 400 | 20,00 % | 2 400 | 6,40 % |
| SAS ROMBAUVIL Participations | – | – | 22 500 | 60,00 % |
| Mme Élodie ROMBAUVIL | – | – | 3 000 | 8,00 % |
| **Total** | **12 000** | **100 %** | **37 500** | **100 %** |

  ROMBAUVIL Participations **contrôlera SANIVÈRE** (60 %), et la famille ROMBAUVIL en détiendra 68 %. M. et Mme VERNOIS passent de 80 % à **25,60 %** : ils deviennent minoritaires dans la société qu'ils ont fondée.

**b) Soulte, équité et rémunération envisagée par M. VERNOIS (2 pts)**
- *Montant (0,5 pt).* Par action ROMBAUVIL rémunérée : 126 – 1,5 × 82 = **3 €**. Au total : 17 000 × 3 = **51 000 €**, dont 45 000 € pour ROMBAUVIL Participations et 6 000 € pour Mme Élodie ROMBAUVIL. SANIVÈRE ne se verse rien à elle-même.
- *Équité (0,5 pt).*
  - Associés de ROMBAUVIL : 25 500 × 82 + 51 000 = 2 142 000 € = 17 000 × 126 €. Ils reçoivent exactement la valeur de leurs actions (ROMBAUVIL Participations : 22 500 × 82 + 45 000 = 1 890 000 € = 15 000 × 126 €) [F01 § 4].
  - Associés de SANIVÈRE : (984 000 – 3 000 × 126 + 2 520 000 – 51 000) / 37 500 = 3 075 000 / 37 500 = **82 €**. La valeur de leurs actions est inchangée : les actions ROMBAUVIL comprises dans la valeur de SANIVÈRE sont remplacées par la part correspondante du patrimoine reçu.
- *Limite légale (0,5 pt).* La soulte ne peut dépasser 10 % de la valeur nominale des actions **attribuées** [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 25 500 × 40 = **102 000 €**, soit 6 € par action ROMBAUVIL. La soulte de 51 000 € en représente la moitié : elle est **légale**, et respecte aussi la limite de la définition fiscale de la fusion [V CGI art. 210-0 A, I, 1° a et 3°, F02 § 1].
- *Rémunération envisagée par M. VERNOIS et ajustement (0,5 pt).*
  - Avec **1 action pour 1**, la soulte serait de 126 – 82 = **44 €** par action, soit **748 000 €**, pour un plafond de 10 % × 17 000 × 40 = **68 000 €** (4 € par action). Cette rémunération est **illégale**. Elle ferait aussi sortir l'opération de la définition fiscale de la fusion, ce qui rendrait imposables chez ROMBAUVIL ses 760 000 € de plus-values latentes [V C. com. L. 236-1 ; CGI art. 210-0 A, F01 § 4, F02 § 1]. Elle absorberait de plus toute la trésorerie des deux sociétés (210 000 + 400 000 = 610 000 €).
  - Elle ne servirait même pas l'objectif de M. VERNOIS : ROMBAUVIL Participations recevrait 15 000 actions sur 29 000, soit 51,72 %, et prendrait quand même le contrôle.
  - Pour respecter le plafond, il faut augmenter le nombre d'actions remises : à k actions SANIVÈRE par action ROMBAUVIL, la soulte 126 – 82 k ne doit pas dépasser 4 k, ce qui exige k ≥ 126 / 86 = 1,47. La parité du projet (1,5, avec 3 € de soulte pour un plafond de 6 €) est l'ajustement à conseiller.

---

### 2.6 Mali de fusion (4,5 pts)

- *Mali et origine (1 pt).*
  - Quote-part de l'actif net comptable reçu correspondant à la participation – valeur comptable de la participation : 270 000 – 432 000 = – 162 000 €, soit un **mali de 162 000 €** [V PCG art. 745-1 et 745-3, F01 § 5.3]. Il se calcule sur l'actif net **comptable**, puisque les apports sont évalués à la valeur comptable, et à hauteur des seuls 15 % détenus (0,5).
  - ROMBAUVIL vaut pourtant plus que son actif net comptable (126 € par action contre 90 €). Le mali naît de la différence entre les deux bases. Les apports sont repris à la valeur comptable, sans les plus-values latentes de ROMBAUVIL. Les titres, eux, ont été payés en 2021 à un prix de **144 €**, qui comprenait ces plus-values et la valeur du contrat avec la clinique (0,5).
- *Traitement des plus-values latentes (1 pt).*
  - **Terrain et bâtiment du dépôt de Nancy** : la société regroupée les conserve et les exploite. Leurs plus-values sont retenues pour leur **montant brut** (240 000 € et 360 000 €) [V PCG art. 745-4, F01 § 5.3] (0,5).
  - **Ensemble de Malzéville** : il sera vendu dans les six mois, à brève échéance. Sa plus-value est retenue **nette d'impôt** [V PCG art. 745-4, F01 § 5.3] : 160 000 × (1 – 25 %) = **120 000 €**. La vente sera imposée sur la totalité de cette plus-value (2.2) (0,5).
  - Aucun passif non comptabilisé n'est à déduire : les indemnités de départ à la retraite sont provisionnées, et l'annexe 2.4 écarte l'impôt attaché aux amortissements dérogatoires.
- *Mali technique et vrai mali (1 pt).*

| Élément | Plus-value latente (100 %) | Retenue | À hauteur de 15 % |
|---|---:|---:|---:|
| Terrain du dépôt de Nancy (420 000 – 180 000) | 240 000 | 240 000 | 36 000 |
| Bâtiment du dépôt de Nancy (900 000 – 540 000) | 360 000 | 360 000 | 54 000 |
| Ensemble de Malzéville (280 000 – 120 000), net d'impôt | 160 000 | 120 000 | 18 000 |
| **Total** | **760 000** | **720 000** | **108 000** |

  - **Mali technique** : 108 000 €, inférieur au mali, retenu en totalité [V PCG art. 745-4, F01 § 5.3] (0,5).
  - **Vrai mali** : 162 000 – 108 000 = **54 000 €**, comptabilisé **en résultat financier** [V PCG art. 745-4, F01 § 5.3]. Contrôle : 3 000 × (144 – 126) = 54 000 €. SANIVÈRE a payé ses actions 18 € de plus que leur valeur d'échange actuelle, qui comprend déjà toutes les plus-values latentes (0,5).
- *Ce que représente chaque composante (0,5 pt).*
  - Le **mali technique** est la part du prix de 2021 qui rémunérait des plus-values latentes. Ces plus-values existent toujours, dans les actifs reçus : ce n'est pas une perte, mais un complément de valeur de ces actifs, que la valeur comptable ne fait pas apparaître.
  - Le **vrai mali** est une perte de valeur : la part du prix que la valeur actuelle de ROMBAUVIL ne justifie plus, depuis la perte du contrat avec la clinique en 2025, que SANIVÈRE compensait, dans sa valeur d'utilité, par les effets attendus du rapprochement. C'est la dépréciation des titres qui n'avait pas été constatée [V PCG art. 745-4, F01 § 5.3].
- *Affectation du mali technique (1 pt).* Le mali technique est égal à la somme des plus-values latentes retenues sur les actifs identifiés, à hauteur de 15 % (108 000 €). Chaque actif reçoit donc sa quote-part de plus-value, et rien ne va au fonds commercial [V PCG art. 745-5, F01 § 5.4] (0,5).

| Actif | Calcul | Mali affecté | Compte |
|---|---|---:|---|
| Terrain du dépôt de Nancy | 15 % × 240 000 | 36 000 | 2187 Mali de fusion sur actifs corporels |
| Bâtiment du dépôt de Nancy | 15 % × 360 000 | 54 000 | 2187 Mali de fusion sur actifs corporels |
| Ensemble de Malzéville | 15 % × 120 000 | 18 000 | 2187 Mali de fusion sur actifs corporels |
| **Total** | | **108 000** | |

  Comptes [V PCG art. 745-6, F01 § 5.4] ; le mali affecté à l'ensemble de Malzéville sortira avec lui lors de sa vente [V PCG art. 745-10, F01 § 5.5] (0,5).

---

### 2.7 Écritures du 1er avril 2027 (6 pts)

**a) SANIVÈRE : augmentation de capital, apports et soulte (2 pts)**

**S1 — Augmentation de capital (0,5 pt).**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (85 % × 1 800 000) | 1 530 000 | |
| 101 Capital (25 500 × 40) | | 1 020 000 |
| 1042 Primes de fusion | | 510 000 |

**S2 — Réalisation des apports à la valeur comptable (1 pt).**
- Valeurs d'origine et amortissements repris (0,25).
- Tous les éléments du bilan de ROMBAUVIL, y compris la provision pour indemnités de départ à la retraite et la dette envers SANIVÈRE ; les amortissements dérogatoires restent hors de l'écriture (0,5).
- Compte d'apport crédité de la totalité de l'actif net, quote-part non rémunérée comprise (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 211 Terrains (dépôt de Nancy) | 180 000 | |
| 211 Terrains (Malzéville) | 40 000 | |
| 2131 Bâtiments (dépôt de Nancy) | 960 000 | |
| 2131 Bâtiments (construction de Malzéville) | 300 000 | |
| 2182 Matériel de transport (ambulances et véhicules sanitaires légers) | 2 100 000 | |
| 322 Fournitures consommables | 24 000 | |
| 411 Clients | 696 000 | |
| 512 Banques | 400 000 | |
| 2813 Amortissements des constructions (dépôt de Nancy) | | 420 000 |
| 2813 Amortissements des constructions (Malzéville) | | 220 000 |
| 2818 Amortissements des autres immobilisations corporelles (matériel de transport) | | 1 140 000 |
| 1521 Provisions pour pensions et obligations similaires | | 60 000 |
| 164 Emprunts bancaires | | 520 000 |
| 401 Fournisseurs (dont SANIVÈRE : 38 400) | | 210 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 140 000 |
| 44 État et autres collectivités publiques | | 190 000 |
| 4561 Associés – Comptes d'apport en société | | 1 800 000 |
| **Total** | **4 700 000** | **4 700 000** |

**S3 — Soulte (0,5 pt).** La soulte rémunère une partie des actions ROMBAUVIL : elle diminue la prime de fusion [F01 § 4].

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 51 000 | |
| 512 Banques (17 000 × 3) | | 51 000 |

Après S1 à S3, le compte 4561 présente un solde débiteur de 270 000 € (1 800 000 – 1 530 000) : la quote-part non rémunérée, soldée en b).

**b) SANIVÈRE : annulation des actions ROMBAUVIL et mali (2 pts)**

**S4.** Les 3 000 actions ROMBAUVIL sont annulées. Leur valeur comptable est remplacée par trois éléments [V PCG art. 745-4 à 745-6, F01 § 5 et § 9] :
- la quote-part non rémunérée de l'apport (0,5) ;
- le mali technique, affecté actif par actif au compte 2187 (0,75) ;
- le vrai mali, en dotation financière (0,5).

Écriture équilibrée (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (15 % × 1 800 000) | 270 000 | |
| 2187 Mali de fusion sur actifs corporels (terrain du dépôt de Nancy) | 36 000 | |
| 2187 Mali de fusion sur actifs corporels (bâtiment du dépôt de Nancy) | 54 000 | |
| 2187 Mali de fusion sur actifs corporels (ensemble de Malzéville) | 18 000 | |
| 6866 Dotations pour dépréciation des éléments financiers (vrai mali) | 54 000 | |
| 261 Titres de participation (3 000 actions ROMBAUVIL) | | 432 000 |
| **Total** | **432 000** | **432 000** |

**c) ROMBAUVIL : transmission du patrimoine (1 pt)**

**S5.** ROMBAUVIL constate sa créance sur SANIVÈRE et sort ses actifs, ses provisions et ses dettes pour leur valeur comptable (0,5 pour les actifs et leurs amortissements, 0,5 pour la provision, les dettes et la créance sur SANIVÈRE).

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – SANIVÈRE, compte d'apport | 1 800 000 | |
| 2813 Amortissements des constructions | 640 000 | |
| 2818 Amortissements des autres immobilisations corporelles | 1 140 000 | |
| 1521 Provisions pour pensions et obligations similaires | 60 000 | |
| 164 Emprunts bancaires | 520 000 | |
| 401 Fournisseurs | 210 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 140 000 | |
| 44 État et autres collectivités publiques | 190 000 | |
| 211 Terrains | | 220 000 |
| 2131 Bâtiments | | 1 260 000 |
| 2182 Matériel de transport | | 2 100 000 |
| 322 Fournitures consommables | | 24 000 |
| 411 Clients | | 696 000 |
| 512 Banques | | 400 000 |
| **Total** | **4 700 000** | **4 700 000** |

**d) ROMBAUVIL : droits des associés et leur règlement (1 pt)**

**S6 et S7 (0,5 pt chacune).** Les capitaux propres (1 800 000 €), amortissements dérogatoires compris, reviennent aux trois associés à proportion de leurs actions. SANIVÈRE remet directement les actions nouvelles et la soulte à ROMBAUVIL Participations et à Mme Élodie ROMBAUVIL. Elle ne reçoit rien pour ses propres droits, éteints par l'annulation de ses actions ROMBAUVIL.

| S6 — Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 600 000 | |
| 1061 Réserve légale | 60 000 | |
| 1068 Autres réserves | 870 000 | |
| 120 Résultat de l'exercice (période du 01/01 au 31/03/2027) | 150 000 | |
| 145 Amortissements dérogatoires | 120 000 | |
| 456 Associés – Opérations sur le capital (ROMBAUVIL Participations, 75 %) | | 1 350 000 |
| 456 Associés – Opérations sur le capital (Élodie ROMBAUVIL, 10 %) | | 180 000 |
| 456 Associés – Opérations sur le capital (SANIVÈRE, 15 %) | | 270 000 |

| S7 — Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (ROMBAUVIL Participations : 22 500 actions et 45 000 €) | 1 350 000 | |
| 456 Associés – Opérations sur le capital (Élodie ROMBAUVIL : 3 000 actions et 6 000 €) | 180 000 | |
| 456 Associés – Opérations sur le capital (SANIVÈRE : droits éteints par l'annulation de ses actions) | 270 000 | |
| 467 Divers comptes débiteurs – SANIVÈRE, compte d'apport | | 1 800 000 |

Tous les comptes de ROMBAUVIL sont soldés. Les comptes 456 et 467 de l'absorbée relèvent d'une convention de rédaction : le PCG ne donne pas d'écriture pour l'absorbée [F01 § 9]. Les droits des associés sont inscrits à la valeur comptable (1 350 000 €), alors que ROMBAUVIL Participations reçoit 1 890 000 € de valeur : l'écart est la plus-value latente que la valeur comptable ne fait pas apparaître.

---

### 2.8 Écritures complémentaires chez SANIVÈRE (2 pts)

**S8 — Amortissements dérogatoires (0,75 pt).**
- Le régime de faveur oblige SANIVÈRE à reprendre à son passif les provisions dont l'imposition est différée. Les amortissements dérogatoires de ROMBAUVIL sont donc **reconstitués**, puis seront repris au même rythme que chez ROMBAUVIL [V CGI art. 210 A-3 a, BOI-IS-FUS-30-20 § 10, F02 § 2 et § 4].
- Compris dans l'actif net apporté, ils sont prélevés sur la **prime de fusion** [V F01 § 8 ; corrigé du sujet zéro] (0,5). Écriture (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 120 000 | |
| 145 Amortissements dérogatoires | | 120 000 |

**S9 — Frais de fusion (0,75 pt).**
- Les frais de fusion peuvent être imputés sur la prime de fusion [V PCG art. 212-9, F01 § 7], pour leur montant **net d'impôt**, comme le prévoit l'annexe 2.5 [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7] : 44 000 × 75 % = **33 000 €** sur la prime (0,25).
- Économie d'impôt de 11 000 €, les frais étant déductibles (0,25). Écriture (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 33 000 | |
| 444 État – Impôts sur les bénéfices | 11 000 | |
| 512 Banques | | 44 000 |

Prime de fusion après l'opération : 510 000 – 51 000 – 120 000 – 33 000 = **306 000 €**. Elle suffit aux deux imputations.

**S10 — Créance réciproque (0,5 pt).**
- SANIVÈRE reçoit dans l'apport la dette de 38 400 € que ROMBAUVIL avait envers elle, et détient la créance correspondante. Elle devient créancière et débitrice d'une même obligation, **éteinte par confusion** [V C. civ. art. 1349, F01 § 8] (0,25).
- La dette et la créance sont soldées l'une par l'autre, sans effet sur le résultat ni sur la trésorerie (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de ROMBAUVIL envers SANIVÈRE) | 38 400 | |
| 411 Clients (ROMBAUVIL) | | 38 400 |

---

### 2.9 Note à M. VERNOIS, président de SANIVÈRE (2 pts)

*Objet : effets de l'absorption de ROMBAUVIL sur les comptes, le pouvoir et les partenaires de SANIVÈRE.*

- *Capitaux propres juste après l'opération (0,75 pt).*

| Poste (en €) | Avant | Fusion, soulte, dérogatoires, frais et vrai mali | Après |
|---|---:|---:|---:|
| Capital | 480 000 | + 1 020 000 | 1 500 000 |
| Primes de fusion | – | + 510 000 – 51 000 – 120 000 – 33 000 | 306 000 |
| Réserve légale | 48 000 | | 48 000 |
| Autres réserves | 230 000 | | 230 000 |
| Report à nouveau | 22 000 | | 22 000 |
| Amortissements dérogatoires | – | + 120 000 | 120 000 |
| Résultat de 2027 (vrai mali) | – | – 54 000 | – 54 000 |
| **Total** | **780 000** | **+ 1 392 000** | **2 172 000** |

  Les capitaux propres sont presque triplés. Ils augmentent de la part rémunérée de l'actif net comptable de ROMBAUVIL (1 530 000 €), moins la soulte (51 000 €), les frais nets d'impôt (33 000 €) et le vrai mali (54 000 €). La part de 15 % qui correspond aux actions déjà détenues ne les augmente pas : les titres de 432 000 € sont remplacés par 270 000 € d'actif net et 108 000 € de mali technique.
- *Actif et résultat (0,25 pt).* Le **mali technique** de 108 000 € apparaît à l'actif, au compte 2187, rattaché au terrain et au bâtiment du dépôt de Nancy et à l'ensemble de Malzéville. Il n'est pas déductible. Le **vrai mali** de 54 000 € réduit le résultat financier de 2027 sans économie d'impôt.
- *Pouvoir dans la société (0,5 pt).* ROMBAUVIL Participations détient **60 %** du capital et contrôle seule SANIVÈRE ; la famille ROMBAUVIL en détient 68 %. M. et Mme VERNOIS passent de 80 % à **25,60 %** et deviennent **minoritaires** : la nouvelle majorité pourra désigner le président. Ils conservent la valeur de leurs actions (9 600 × 82 = 787 200 €, avant comme après), mais plus le pouvoir de décider.
- *Enjeux pour les parties prenantes (0,5 pt).*
  - **M. et Mme VERNOIS** : leur influence dépendra désormais de leur place dans la direction, à négocier avec la famille ROMBAUVIL avant la signature, en dehors du traité ; leur patrimoine est préservé, mais il dépendra de la politique de dividendes de la nouvelle majorité.
  - **Famille ROMBAUVIL** : elle contrôle une société plus grande, qui conserve les contrats de SANIVÈRE avec les deux établissements de santé, et reçoit 51 000 € de soulte.
  - **Créanciers de ROMBAUVIL** : ils deviennent créanciers de SANIVÈRE, qui supporte aussi ses propres dettes, mais dont les capitaux propres atteignent 2 172 000 €. La banque des véhicules voit son débiteur changer ; les emprunts bancaires passent de 440 000 € à 960 000 €, soit 0,44 fois les capitaux propres (0,56 avant). La trésorerie passe de 210 000 € à 515 000 € (+ 400 000 – 51 000 – 44 000), avant la vente de l'ensemble de Malzéville.
  - **Administration fiscale** : le régime de faveur reporte l'imposition des plus-values sur SANIVÈRE. Elle reprend les amortissements dérogatoires (120 000 €) et calculera les plus-values futures des terrains sur leurs valeurs fiscales chez ROMBAUVIL : la vente de Malzéville portera un impôt d'environ 40 000 €. Le mali technique ne sera jamais déductible, et le vrai mali (54 000 €) est réintégré.

---

### Réponses tolérées
- **2.1** : effet de la fusion présenté sans la date ; distinction avec le rachat faite seulement sur la trésorerie, si le candidat indique que ROMBAUVIL subsisterait comme filiale.
- **2.2** : vrai mali présenté comme non déductible sans le détour par la moins-value à long terme, si l'hypothèse de l'annexe 2.5 est citée ; engagements énumérés sans distinguer ceux qui sont sans objet.
- **2.3** : sens démontré par le pourcentage de la famille ROMBAUVIL (68 %), si le candidat identifie ROMBAUVIL Participations comme actionnaire principal de l'absorbée ; contrôle de SANIVÈRE attribué au couple VERNOIS (80 %).
- **2.4** : composition présentée en valeurs nettes, si le candidat indique que les valeurs d'origine et les amortissements sont repris dans l'écriture.
- **2.5 a** : parité exprimée en nombre décimal (1,54 action SANIVÈRE par action ROMBAUVIL) ; prime donnée après soulte seulement (459 000 €), si le calcul est expliqué.
- **2.5 b** : plafond vérifié par action (3 € pour 6 €) ; ajustement exprimé par la seule condition générale (soulte au plus égale au dixième du nominal des actions remises), si le candidat vérifie que la parité de 3 pour 2 la respecte.
- **2.6** : affectation présentée directement à hauteur de 15 % ; vrai mali calculé par 3 000 × (144 – 126) ; remarque qu'une dépréciation des titres aurait pu être constatée dès 2025, si le vrai mali est bien calculé.
- **2.7 a et c** : dettes fiscales et sociales regroupées sur un compte de la classe 4 ; amortissements portés sur les sous-comptes 28131 et 28182 ; deux lignes de terrains et de bâtiments réunies.
- **2.7 b** : vrai mali en deux temps (6866 / 2961, puis 2961 au débit avec l'annulation des titres) ; mali technique sur une seule ligne 2187 de 108 000 €, si l'affectation par actif est donnée en 2.6.
- **2.7 d** : S6 et S7 réunies.
- **2.8** : frais passés d'abord en 6226 puis portés sur la prime.
- **2.9** : capitaux propres présentés avant le vrai mali (2 226 000 €), si le candidat en montre ensuite l'effet (– 54 000 €).

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime de fusion mal calculée : sur la valeur d'échange (2 142 000 – 1 020 000 = 1 122 000 €), sur la totalité de l'actif net (1 800 000 – 1 020 000 = 780 000 €), sans déduire la soulte ou les frais nets, ou frais imputés pour leur montant brut (44 000 €).
- `JUR-R02` Mali mal calculé ou non analysé :
  - calculé sur la valeur d'échange (432 000 – 3 000 × 126 = 54 000 €, tout en vrai mali) ;
  - plus-value de Malzéville retenue brute (mali technique de 114 000 € et vrai mali de 48 000 €) ;
  - toutes les plus-values retenues nettes d'impôt (mali technique de 85 500 € et vrai mali de 76 500 €) ;
  - mali technique affecté à un fonds commercial ;
  - mali présenté comme une perte en totalité.
- `JUR-R03` Imputation des amortissements dérogatoires sur la prime oubliée (prime de 426 000 € au lieu de 306 000 €), ou dérogatoires repris dans S2 avec un actif net apporté de 1 680 000 € sans le dire.
- `JUR-R05` Difficulté à s'adapter à la détention préalable : 20 000 actions ROMBAUVIL rémunérées (30 000 actions nouvelles et 60 000 € de soulte) ; SANIVÈRE inscrite parmi les bénéficiaires d'actions nouvelles ou de soulte ; titres ROMBAUVIL laissés à l'actif.
- `JUR-F07` Annexes mal exploitées : plafond de la soulte calculé sur le nominal des actions ROMBAUVIL (10 % × 17 000 × 30 = 51 000 €) ; créance réciproque oubliée ; résultat du premier trimestre de ROMBAUVIL exclu de l'actif net apporté.
- `JUR-F04` Absence de contrôle d'équilibre des écritures S2, S4 et S5.
- Erreurs propres à ce cas : valeur réelle retenue parce que SANIVÈRE est l'absorbante ou parce que les familles n'ont aucun lien ; opération jugée sous contrôle commun du fait des 15 % ; vrai mali porté en charge d'exploitation ou imputé sur la prime.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1, L. 236-3 I et II 1°, L. 236-4 | Fusion, soulte limitée à 10 % de la valeur nominale des actions attribuées, dissolution sans liquidation, transmission universelle, absence d'échange des actions détenues par la bénéficiaire, date d'effet | [V] | F01 § 1, § 4 et § 5.1 |
| C. civ. art. 1349 | Extinction de la créance réciproque par confusion | [V] | F01 § 8 |
| PCG art. 710-1, 710-2, 720-1, 740-1 | Champ du titre VII, définition de la fusion, inscription des apports, parité sur les valeurs d'échange | [V] p. 81-82 | F01 § 1 |
| PCG art. 741-1, 741-2, 742-2, 743-1, 743-3 | Contrôle distinct, fusion à l'envers, valeur comptable et son exception | [V] p. 82-85 | F01 § 2 |
| PCG art. 744-2, 214-8, 313-1 ; BOI-IS-FUS-10-20-40-20 § 170 à 180 | Valeurs comptables de l'absorbée, valeurs d'origine et amortissements repris ; amortissements dérogatoires dans les capitaux propres | [V] | F01 § 3.2 et § 8 |
| PCG art. 745-1, 745-3 à 745-6, 745-10 | Renonciation, mali, mali technique et vrai mali, plus-value nette d'impôt pour un actif revendu à brève échéance, affectation, compte 2187, sortie avec le sous-jacent | [V] p. 86-87 | F01 § 5 |
| Vrai mali au compte 6866 | Dotation pour dépréciation de la participation en résultat financier | [V] art. 745-4 ; compte : convention de rédaction | F01 § 9 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais de fusion imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| CGI art. 210-0 A (I, 1° a et 3°), 210 A-1 et A-3 ; BOI-IS-FUS-10-20-30 § 210 et 330 ; BOI-IS-FUS-30-20 § 10 | Définition fiscale de la fusion et condition de soulte, exonération des plus-values, dernier résultat de l'absorbée, engagements, amortissements dérogatoires reconstitués | [V] | F02 § 1, § 2 et § 4 |
| CGI art. 210 A-1, al. 3, 219 I-a quinquies ; BOI-IS-FUS-10-50-20 § 50 et 130 | Mali technique non déductible ; vrai mali en moins-value à long terme sur titres de participation | [V] | F02 § 2 ter |
| Comptes 456 et 467 (absorbée) | Droits des associés, compte d'apport | Convention de rédaction (le PCG ne donne pas d'écriture pour l'absorbée) | F01 § 9 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Professionnels habilités à certifier les informations de durabilité ; vérification confiée à un bureau d'études | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Mandat légal et mission contractuelle de vérification ; fin des deux missions | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Collaborateur qui détient des obligations de l'entité | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative à l'intervention d'un expert ; expert du cabinet et expert de la direction | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilités de l'auditeur de durabilité envers les souscripteurs | `3.1.e` Mise en cause de la responsabilité | 2 |
| 3.6 Audit d'acquisition et certification des comptes | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Droit de communication ; bureau d'études de la direction | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Immobilisations : risques et assertions ; procédures ; recalculs | `3.2.c` Approche par les risques ; `3.2.d` Démarche d'audit | 5 |
| 3.9 Anomalies, écritures, opinion sans réserve, réserve pour désaccord, limitation, structure du rapport | `3.2.e` Portée des opinions | 2 |
| 3.10 ISSB, IFRS S1 et S2, interopérabilité ; réponse à l'acheteur | `3.3.a` Contexte et normes de durabilité | 2 |
| 3.11 Périmètre de reporting : bien loué, chantier, fabricant | `3.3.b` Principes de construction du reporting | 3 |
| 3.12 Objectifs, assurance limitée, axe des informations publiées | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.13 Procédures sur la production d'électricité publiée ; recalculs | `3.4.b` Démarche | 3 |
| 3.14 Avis de conformité ; réserve motivée sur les informations | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Qui peut vérifier l'état de durabilité (1,5 pt)

**Les professionnels habilités (0,5 pt)** : lorsque la certification des informations en matière de durabilité est **légale**, elle est confiée [V L. 232-6-3 III ; L. 822-1 I] :
- soit à un **commissaire aux comptes** inscrit sur la **liste spéciale** tenue par la H2A [V L. 821-13 II] ; dans une société de commissaires aux comptes, le rapport est signé par un associé, actionnaire ou dirigeant personne physique inscrit sur cette liste, comme M. GÉRARDIN [V L. 821-26] ;
- soit à un **organisme tiers indépendant**, personne morale **accréditée** par le comité français d'accréditation et inscrite sur une liste de la H2A, par l'intermédiaire de ses **auditeurs des informations en matière de durabilité**, personnes physiques inscrites sur une autre liste de la H2A [V L. 822-1 II, L. 822-3, L. 822-4].

**Conditions d'exercice et contrôle (0,5 pt)**
- Commissaire aux comptes : être inscrit sur la liste des commissaires aux comptes, avoir accompli un **stage d'au moins huit mois** auprès d'un professionnel de la durabilité et réussi une **épreuve** sur la certification des informations en matière de durabilité [V L. 821-18 I].
- Auditeur d'un organisme tiers indépendant : appartenir à un organisme accrédité, honorabilité (aucune condamnation ni radiation pour des faits contraires à l'honneur ou à la probité, aucune faillite personnelle), **master**, **stage** d'au moins huit mois, même **épreuve** [V L. 822-4].
- Tous appliquent le **code de déontologie** des commissaires aux comptes (indépendance, impartialité, secret) [V L. 822-7 ; code de déontologie art. 1er II]. La **H2A** les inscrit, adopte les normes, contrôle leur activité et prononce les sanctions [V L. 820-1 I ; L. 822-30].

**Application à PRÉVERTIN Conseil (0,5 pt)**
- MOSÉRANE n'est pas tenue de publier ni de faire certifier ses informations : la règle qui réserve la mission à ces professionnels ne vise que la certification **légale** [V L. 232-6-3 I et III, lecture du texte]. La vérification volontaire étant une prestation définie par contrat, MOSÉRANE **peut** la confier à PRÉVERTIN Conseil [S].
- Mais PRÉVERTIN n'est ni accréditée ni inscrite : elle ne peut se présenter comme organisme tiers indépendant ou auditeur des informations en matière de durabilité, ni user d'une dénomination créant une confusion, sous peine de sanction pénale [V L. 822-41 1°]. Son « attestation » n'est pas une certification : elle n'est soumise ni au code de déontologie (indépendance, absence d'autorévision, alors qu'elle propose aussi des bilans d'énergie qui pourraient la conduire à vérifier ses propres travaux), ni au contrôle et aux sanctions de la H2A, ni à la démarche et aux avis des lignes directrices [S].
- Pour les **banques et les souscripteurs**, qui ont demandé la vérification, le rapport n'aurait donc **pas la même portée** : assurance moins crédible, comparabilité perdue avec 2025 et 2026. MOSÉRANE devrait s'assurer que ses banques acceptent ce changement [S].

**Réponses tolérées**
- La réponse selon laquelle aucune règle n'impose un commissaire aux comptes pour une vérification volontaire, accompagnée d'une analyse de la portée du rapport, sans citer l'interdiction d'usurper la dénomination : points complets pour l'application.

**Erreurs fréquentes**
- Affirmer que MOSÉRANE est légalement tenue de recourir à un commissaire aux comptes (`JUR-A01`).
- Décrire les formalités d'inscription ou le fonctionnement des instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 232-6-3 III, L. 821-13 II, L. 821-18, L. 821-26, L. 822-1, L. 822-3, L. 822-4, L. 822-7, L. 822-41, L. 820-1 | Professionnels habilités ; conditions ; déontologie ; usage de la dénomination ; H2A | [V] (relus le 03/12/2026) ; application à une vérification volontaire : [S] | F09 § 4.1, § 32 |

### 3.2 Le mandat et la mission de vérification (1,5 pt)

**Mandat de commissaire aux comptes (0,5 pt)** : mission **légale**, imposée par le dépassement des seuils ; désignation par l'**assemblée générale ordinaire** [V L. 821-40 I] pour **six exercices**, de 2025 à 2030 ; les fonctions expirent après l'assemblée qui statue sur les comptes de **2030** [V L. 821-44 al. 1]. Une fin anticipée n'est possible que dans les cas prévus par les textes : **relèvement par décision de justice**, en cas de **faute ou d'empêchement**, à la demande notamment du directoire ou d'actionnaires représentant au moins 5 % du capital [V L. 821-50] ; démission du commissaire aux comptes pour un motif légitime [V code de déontologie art. 28]. L'assemblée ne peut pas révoquer le commissaire aux comptes.

**Mission de vérification (0,5 pt)** : **prestation** au sens du Code de commerce, aucune loi ne l'imposant à MOSÉRANE [V L. 821-2 IV, L. 821-3 2°]. Elle repose sur une **lettre de mission** établie avant les travaux, qui précise les engagements des parties et les honoraires [V R. 821-195]. Sa **durée** est celle que les parties ont convenue (exercices 2025 et 2026, prolongation par avenant) et elle **prend fin** selon les clauses du contrat (préavis de trois mois, honoraires des travaux réalisés dus).

**Articulation (0,25 pt)** : deux engagements **distincts** (lettres, dossiers, rapports), confiés au même cabinet ; avant d'accepter la vérification, le cabinet s'est assuré qu'elle ne compromettait pas l'indépendance de sa mission de certification (il n'établit pas l'état qu'il vérifie) [V A. 821-55 § 15 ; L. 821-28 IV]. La fin de l'une n'emporte pas la fin de l'autre ; les deux équipes échangent sur la cohérence entre l'état et les comptes (baisse des débits, centrale ME-2) [V LD 2026 § 3.2, appliqué par analogie].

**Réponses au président (0,25 pt)**
- **Lettre de mission** : MOSÉRANE peut y mettre fin, mais en respectant le **préavis de trois mois** (fin au plus tôt à la mi-avril 2027) et en payant les travaux réalisés ; la vérification de l'état de 2026, presque achevée, sera menée à son terme. Rien ne l'oblige à renouveler la mission pour 2027 (sous les réserves de la question 3.1).
- **Mandat** : **non**, le commissariat aux comptes ne peut pas être confié à un autre cabinet dès 2027 : le mandat court jusqu'à l'assemblée qui statue sur les comptes de 2030, et le relèvement suppose une faute ou un empêchement constaté par le juge, ce que ne sont ni une question d'honoraires ni le changement de vérificateur de l'état de durabilité.

**Réponses tolérées**
- La vérification qualifiée de « mission contractuelle » sans le terme « prestation » : points complets.

**Erreurs fréquentes**
- Appliquer à la vérification volontaire la durée de six exercices du mandat légal, ou admettre la révocation du commissaire aux comptes par l'assemblée (`JUR-A01`).
- Développer la procédure de relèvement (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-40, L. 821-44, L. 821-50 ; code de déontologie art. 28 | Désignation ; durée ; relèvement ; démission | [V] | F09 § 3.4, § 3.5, § 3.7 |
| C. com. L. 821-2 IV, L. 821-3, R. 821-195 ; A. 821-55 § 15 ; L. 821-28 IV ; LD 2026 § 3.2 | Prestation ; lettre de mission ; acceptation ; articulation | [V] ; qualification de la vérification volontaire : [S] | F10 § 5, § 12 ; F13 § 10, § 11 |

### 3.3 La situation de M. FERRIÈRE (1,5 pt)

**Analyse (0,75 pt)**
- **Menace** : M. FERRIÈRE est **créancier** de MOSÉRANE ; le paiement de ses intérêts et le remboursement de ses obligations dépendent de la situation de la société et du succès de la rénovation de MO-4, qu'il contrôle lui-même : menace d'**intérêt personnel**, et doute d'un tiers objectif, raisonnable et informé sur l'indépendance de l'équipe [V code de déontologie art. 5 ; A. 821-55 § 03, § 11].
- **Règles** : les personnes qui participent à la mission ne peuvent **réaliser de transaction** portant sur un instrument financier **émis** par l'entité, sauf par l'intermédiaire d'organismes de placement collectif diversifiés [V L. 821-31 II] ; le code de déontologie déclare **incompatibles** avec la mission l'**acquisition ou la détention directe d'instruments financiers** de l'entité certifiée par les salariés qui participent à la mission [V code de déontologie art. 33 I 2°]. Les obligations sont des instruments financiers [S, code monétaire et financier L. 211-1, non relu].
- Aucun seuil n'est prévu : le caractère « modeste » du placement est **indifférent**. Souscrites directement, les obligations ne relèvent pas de l'exception des placements collectifs. La situation est **incompatible** depuis l'affectation de M. FERRIÈRE à l'équipe, en octobre 2026. L'indépendance du **cabinet** n'est pas atteinte : M. FERRIÈRE ne participe pas à sa direction.

**Mesures (0,75 pt)**
- Le cabinet en tire **sans délai** les conséquences [V code de déontologie art. 35] : **retrait immédiat** de M. FERRIÈRE de l'équipe de MOSÉRANE, pour les comptes comme pour l'état de durabilité, à moins qu'il ne cède immédiatement ses obligations, ce que leur absence de marché rend incertain [S].
- **Revue**, et si besoin **reprise**, par un autre membre de l'équipe, de ses travaux sur les immobilisations (dont les travaux de MO-4) et sur la production, précisément les domaines des anomalies relevées [V code de déontologie art. 5 ; S, sauvegarde].
- **Documentation** de l'analyse et des mesures [V A. 821-55 § 41-43] ; renforcement des déclarations d'indépendance **lors de l'affectation** à une mission, et non une fois par an [S].
- La mission se poursuit ; M. FERRIÈRE s'expose lui-même aux sanctions de la H2A pour manquement aux règles relatives aux liens financiers [V L. 821-70 II 1°].

**Réponses tolérées**
- Une analyse fondée sur la seule menace d'intérêt personnel, conduisant au retrait de l'équipe : 0,5 pt sur 0,75 pour l'analyse, points complets pour les mesures.

**Erreurs fréquentes**
- Admettre la situation en raison du faible montant, ou réciter une liste de principes sans l'appliquer (`JUR-A06`).
- Conclure à la démission du cabinet (`JUR-A05`) ; appliquer les règles d'indépendance de l'expert-comptable (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-31 II, L. 821-70 II 1° ; code de déontologie art. 5, 33 I 2°, 35 ; A. 821-55 § 03, § 11, § 41-43 | Transactions et détention d'instruments financiers ; incompatibilité ; conséquences ; sanctions | [V] (art. 33 relu le 03/12/2026) ; obligations instruments financiers : [S] | F10 § 4.1, § 12, § 26 ; F09 § 31 |

### 3.4 La norme relative à l'intervention d'un expert (1,5 pt)

**Norme (0,25 pt)** : la NEP relative à l'**intervention d'un expert** (annexe 3.3). L'état des turbines, les durées d'utilisation et la valeur d'usage d'une centrale relèvent d'un domaine autre que l'audit et la comptabilité (§ 01, 04) : valorisation d'outils de production, état physique d'actifs (§ 05). Le risque le justifie : estimation complexe, valeur nette comptable de ME-2 de 7 840 000 €, soit 52,27 fois le seuil de signification (§ 06).

**Choix de l'expert du cabinet (0,5 pt)**
- **M. HUSSENOT** n'est **pas indépendant de l'entité** (§ 07) : directeur technique de MOSÉRANE jusqu'en juin 2025, il a lui-même fixé ou validé les programmes d'entretien et les durées qu'il devrait apprécier. Sa compétence et son tarif n'y changent rien : il est écarté.
- **Mme BRACONNOT** est **indépendante** (aucun lien avec MOSÉRANE, GRAVELONNE ou le fabricant) et **compétente** (expérience, inscription sur une liste d'experts d'une juridiction) (§ 07-08) : le cabinet la retient, lui donne des instructions écrites et la fait connaître nommément à MOSÉRANE ; elle a les mêmes droits d'investigation que le commissaire aux comptes [V L. 821-60 al. 2].

**L'étude de GRAVELONNE, expert choisi par l'entité (0,5 pt)**
- S'assurer de son **indépendance** (aucun lien : satisfaisant), lire les **instructions écrites** du directoire (objet : éclairer le conseil de surveillance sur un remplacement de turbine) pour apprécier si les travaux répondent aux besoins de l'audit (une valeur d'usage au 31/12/2026 : oui), apprécier sa **compétence** (§ 09).
- Collecter des éléments sur le caractère approprié des **sources**, le caractère raisonnable des **hypothèses** (débits) et de la méthode, et la **cohérence** des résultats avec la connaissance de l'entité (production de 2026) ; vérifier que les **conclusions sont reflétées dans les comptes** : ici, aucune dépréciation n'est comptabilisée (§ 12). Faute d'hypothèses, s'entretenir avec la direction et l'expert, mettre en œuvre des procédures supplémentaires, faire intervenir Mme BRACONNOT (§ 13, question 3.7).

**Responsabilité (0,25 pt)** : les travaux des experts sont des **éléments collectés** à l'appui des conclusions du commissaire aux comptes (§ 14) ; les experts l'assistent **sous sa responsabilité** [V L. 821-60 al. 2] : le cabinet reste seul responsable de son opinion. L'expert du cabinet est choisi et instruit par lui ; celui de la direction travaille pour MOSÉRANE et son étude est une estimation de la direction, que le cabinet audite [V NEP estimations ; S].

**Réponses tolérées**
- M. HUSSENOT écarté au nom du risque d'autorévision ou de familiarité, sans viser le § 07 : points complets.

**Erreurs fréquentes**
- Retenir M. HUSSENOT pour sa connaissance des centrales (`JUR-A06`).
- Considérer que l'étude de GRAVELONNE dispense le cabinet de ses propres procédures, ou que l'expert partage la responsabilité de l'opinion (`JUR-A01`).
- Citer un numéro de norme au lieu d'appliquer l'extrait (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP expert (A. 821-90) § 01-14 ; C. com. L. 821-60 al. 2 | Recours à un expert ; indépendance ; compétence ; expert de l'entité ; évaluation des travaux ; responsabilité | [V] (texte relu le 03/12/2026) ; application : [S] | F11 § 25 |

### 3.5 La responsabilité du cabinet envers les souscripteurs (2 pts)

**Trois responsabilités (0,75 pt)**
- **Civile** : obligation de **réparer** le dommage par des dommages-intérêts. Les commissaires aux comptes sont responsables, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'**exercice de leur profession** [V L. 821-37 al. 1] ; il faut une **faute**, un **préjudice** et un **lien de causalité** [S]. Règle identique pour un organisme tiers indépendant [V L. 822-14].
- **Pénale** : **peines** pour une **infraction** définie par la loi, par exemple donner ou confirmer, en connaissance de cause, des **informations mensongères** sur la situation de la personne morale (cinq ans, 75 000 €) [V L. 821-9 ; même règle pour l'auditeur des informations en matière de durabilité, L. 822-43].
- **Professionnelle** : **sanctions professionnelles prononcées par la H2A** pour une **faute disciplinaire** (manquement aux conditions légales d'exercice, négligence grave, fait contraire à la probité ou à l'honneur) : avertissement, blâme, interdiction d'exercer pour trois ans au plus, radiation, sanction pécuniaire [V L. 821-70 I, L. 821-71 ; L. 822-30 pour l'organisme tiers indépendant].

**Application (1 pt)**
- **Faute** : la production de 2025 publiée est égale aux relevés du gestionnaire du réseau et le dossier est complet ; l'objectif de 2028 était présenté comme une **cible** avec ses hypothèses, dont le cabinet a vérifié la présentation, non la réalisation. La vérification, menée avec une assurance limitée, ne **garantit** ni les chiffres futurs ni la qualité de la gestion [V L. 821-55, par analogie ; LD 2026, « Niveau d'assurance »]. La baisse des débits et le retard du chantier sont des faits de 2026, postérieurs au rapport : aucune faute n'apparaît.
- **Préjudice** : aucun à ce jour : les intérêts du 20/03/2027 seront payés et le remboursement n'est dû qu'en 2031 ; un dommage seulement éventuel ne se répare pas [S].
- **Lien de causalité** : la décision d'investir reposait sur l'ensemble de la fiche d'information (projet, comptes certifiés, état) ; le rapport du cabinet n'en était qu'un élément et ne pouvait couvrir le risque du projet [S].
- **Pénale** : aucune information mensongère, aucune intention : pas d'infraction. **Professionnelle** : aucun manquement connu ; elle ne dépend pas d'un préjudice et pourrait être recherchée si les diligences s'avéraient insuffisantes. Conclusion : en l'état, une mise en cause n'a pas de chance d'aboutir. En revanche, laisser passer en 2026 la production surévaluée de MO-4 (question 3.14) constituerait une faute.

**Effet du caractère volontaire (0,25 pt)** : il **ne supprime pas** ces responsabilités : la responsabilité civile vise l'exercice de la **profession**, qui comprend missions et prestations [V L. 821-37, L. 821-3] ; le code de déontologie s'applique aux prestations [V code de déontologie art. 1er II 1°] et l'infraction pénale vise toute personne exerçant la profession [V L. 821-9]. Ce qui change : le contenu des obligations du cabinet résulte de la **lettre de mission** (démarche, assurance limitée, avis), et sa responsabilité envers MOSÉRANE est contractuelle [S]. Un bureau d'études non inscrit, comme PRÉVERTIN, ne répondrait que selon le droit commun, sans sanctions de la H2A [S].

**Réponses tolérées**
- Les conditions de la responsabilité civile exposées sans référence au texte du Code de commerce : points complets.

**Erreurs fréquentes**
- Confondre vérification et garantie de la performance future (`JUR-A01`).
- Annoncer une condamnation pénale sans élément intentionnel ; développer la procédure de mise en cause (`JUR-A05`).
- Considérer qu'une mission volontaire n'engage pas la responsabilité du cabinet (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-3, L. 821-9, L. 821-37, L. 821-55, L. 821-70, L. 821-71, L. 822-14, L. 822-30, L. 822-43 ; code de déontologie art. 1er II | Responsabilités civile, pénale, professionnelle ; prestations ; absence de garantie | [V] (relus le 03/12/2026) ; conditions et application : [S] | F09 § 7, § 32 |

### 3.6 « Auditer » OURCHAMBE Énergie (1,5 pt)

**Certification des comptes (0,5 pt)** : mission **légale** du commissaire aux comptes de MOSÉRANE, qui **certifie** que les comptes annuels **de MOSÉRANE** sont réguliers et sincères et donnent une image fidèle du résultat, de la situation financière et du patrimoine [V L. 821-53 al. 1] ; assurance raisonnable [V NEP principes § 08] ; rapport destiné à l'assemblée. Elle ne couvre **ni les comptes d'OURCHAMBE**, société ni contrôlée ni contrôlante, auprès de laquelle le cabinet n'a aucun droit d'investigation [V L. 821-61 al. 1], **ni le prix** d'une acquisition, ni la qualité des décisions de gestion [V L. 821-55].

**Audit demandé (0,5 pt)** : **audit contractuel**, **prestation** fournie à la demande de MOSÉRANE [V A. 821-55 § 08 ; L. 821-2 IV], sur **lettre de mission** préalable (objet, étendue, honoraires) [V R. 821-195]. **Objet** et **étendue** convenus : les comptes de 2026 d'OURCHAMBE, ou certains postes (centrales, contrats de vente, dettes). **Destinataire** : le directoire de MOSÉRANE, à titre confidentiel ; l'accès aux documents d'OURCHAMBE dépend de l'accord de son actionnaire, prévu dans la négociation [S].

**Ce qui est commun (0,25 pt)** : la **démarche** d'audit (prise de connaissance, approche par les risques, éléments probants suffisants et appropriés), l'**indépendance** du professionnel et, s'il s'agit d'un audit et non d'un examen limité, une **assurance raisonnable** exprimée sous forme positive [S, typologie des missions].

**Indépendance (0,25 pt)** : dire si le prix est « justifié » revient à **évaluer** les titres qu'OURCHAMBE représenterait dans les comptes de MOSÉRANE, que le cabinet certifie : risque d'**autorévision** ; le cabinet peut auditer les comptes de la cible, mais pas évaluer le prix sans mesure de sauvegarde appropriée [V L. 821-28 IV ; A. 821-55 § 15, § 23-30].

**Réponses tolérées**
- L'audit demandé qualifié de « mission contractuelle » ou d'« audit d'acquisition » : points complets s'il est distingué par son objet, son destinataire et son étendue.

**Erreurs fréquentes**
- Considérer que la certification de MOSÉRANE couvre la cible (`JUR-A01`).
- Accepter d'évaluer le prix sans examiner l'indépendance (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-55, L. 821-61, L. 821-2 IV, L. 821-28 IV, R. 821-195 ; NEP principes § 08 ; A. 821-55 § 08, § 15, § 23-30 | Certification ; audit contractuel ; assurance ; autorévision | [V] ; éléments communs : [S] | F11 § 1.2, § 13.2 ; F10 § 12 |

### 3.7 Le refus de GRAVELONNE Ingénierie (1,5 pt)

**Droit et limites (0,75 pt)**
- À toute époque, le commissaire aux comptes opère toutes vérifications et se fait communiquer **sur place** toutes les pièces utiles, notamment les **contrats** [V L. 821-60 al. 1] : la lettre de commande, l'étude et tout document que **MOSÉRANE** détient lui sont dus ; refuser de les communiquer exposerait les dirigeants au délit d'obstacle [V L. 821-6 3°].
- Les investigations s'étendent aux entités qui contrôlent MOSÉRANE ou qu'elle contrôle [V L. 821-61 al. 1].
- Auprès des **tiers qui ont accompli des opérations pour le compte** de l'entité, il peut **recueillir des informations**, mais pas obtenir leurs **pièces et documents** sans **décision de justice** [V L. 821-61 al. 2].

**Appréciation (0,25 pt)** : GRAVELONNE est un **tiers** (aucun lien en capital), prestataire de MOSÉRANE. Le cabinet ne peut exiger d'elle ses séries et son modèle : sur ce point, son refus est **fondé** ; mais l'affirmation selon laquelle elle « ne doit rien » au cabinet est inexacte, celui-ci pouvant lui demander des informations [S, qualification].

**Démarche (0,5 pt)**
- Passer par la **direction** : l'étude fonde une **estimation** dont la direction répond ; elle doit en justifier les hypothèses et obtenir de son prestataire qu'il les communique ou les présente [V NEP expert § 09, § 12-13 ; NEP estimations ; S]. C'est ce qu'a fait le directoire le 02/02/2027 (annexe 3.5).
- Entretien avec la direction et l'expert, revue par Mme BRACONNOT, rapprochement avec les données publiques de débits ; **déclaration écrite** du directoire sur les hypothèses retenues [V NEP expert § 13 ; NEP déclarations].
- **Refus persistant** : faute d'autre procédure, le cabinet ne pourrait conclure sur la valeur de ME-2 : **limitation** de ses travaux, à traduire dans l'opinion (question 3.9) [V NEP rapport § 11, § 14].

**Réponses tolérées**
- GRAVELONNE qualifiée de tiers sans examiner si elle a agi « pour le compte » de MOSÉRANE, si la limite relative aux documents est exacte : points complets.

**Erreurs fréquentes**
- Affirmer que le cabinet peut exiger les documents de GRAVELONNE, ou saisir le juge d'emblée (`JUR-A01`, `JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61, L. 821-6 3° | Investigations ; tiers ; décision de justice ; obstacle | [V] | F09 § 5, § 21 ; F11 § 2, § 13.3 |
| NEP expert § 09, § 12-13 ; NEP estimations ; NEP déclarations ; NEP rapport § 11, § 14 | Expert de l'entité ; hypothèses ; limitation | [V] ; démarche : [S] | F11 § 8.1, § 17.1, § 25 |

### 3.8 Immobilisations : risques et procédures (5 pts)

**a. Risques d'anomalies significatives et assertions (2 pts ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 2 pts)**

Facteurs de risque : actif très lourd (55 380 000 € d'immobilisations nettes pour un bilan de 61 500 000 €) ; nombreuses estimations (composants, durées, valeur d'usage) ; gros chantier mêlant des factures de natures différentes ; centrale louée ; baisse durable des débits ; direction attentive à l'image donnée aux souscripteurs et réticente à déprécier [S, application de la norme relative à l'évaluation des risques].

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Charges inscrites dans les immobilisations en cours de MO-4 | Factures de maintenance d'autres centrales, formation | Classification ; réalité de l'actif ; mesure |
| Dépréciation de ME-2 non comptabilisée | Débits en baisse, production inférieure aux prévisions, étude de GRAVELONNE | Évaluation (estimation, biais de la direction) |
| Durée d'amortissement des agencements de ME-3 trop longue | Bail jusqu'au 31/12/2033, retour gratuit à la commune | Évaluation |
| Droits sur la centrale ME-3 mal présentés | Bien appartenant à la commune | Droits et obligations ; présentation |
| Composant de la révision décennale mal identifié ou ancien composant non sorti | Révision de 2026 de MO-2 | Évaluation ; existence ; classification (gros entretien ou charge) |
| Ouvrages de MO-4 amortis trop tôt ou trop tard | Mise en service en mai 2027 | Classification (231 ou 21511) ; évaluation |
| Situations de travaux de décembre non comptabilisées | Chantier de MO-4 jusqu'en décembre | Exhaustivité ; séparation des exercices |
| Fichier des immobilisations différent de la comptabilité | Fichier non rapproché | Existence ; exhaustivité |
| Annexe incomplète (composants, durées, dépréciation, bail) | Méthodes et estimations | Présentation et intelligibilité |

**b. Procédures en réponse (3 pts : 0,25 pt par procédure reliée à son objectif, dans la limite de 2 pts ; 0,5 pt pour chacun des deux recalculs)**
- **Rapprochement** du fichier des immobilisations, par composant, avec la balance (21511, 21514, 231, 2815) — *existence, exhaustivité*.
- **Inspection physique** de centrales avec Mme BRACONNOT : turbine révisée de MO-2, chantier de MO-4, agencements de ME-3 — *existence, état, indices de perte de valeur*.
- **Examen des factures et situations** de la révision de MO-2 (nature de gros entretien, sans prolongation de la durée de vie) et de la rénovation de MO-4 (marchés, procès-verbaux) : il fait apparaître les **78 000 €** d'entretien d'autres centrales et les **34 000 €** de formation — *réalité, classification, mesure* (règles R1, R2 et manuel).
- **Recherche de factures non parvenues** et examen des règlements de janvier-février 2027 aux entreprises du chantier — *exhaustivité, séparation des exercices*.
- **Lecture du bail** et du courrier de la commune : échéance au 31/12/2033, retour gratuit, absence de renouvellement — *droits et obligations, durée d'utilisation* (règle R4).
- **Revue de la valeur d'usage** de ME-2 avec Mme BRACONNOT : hypothèses de débit, méthode, taux, cohérence avec la production de 2026 (14 000 MWh pour 13 900 attendus) — *évaluation* [V NEP expert § 12 ; NEP estimations].
- **Procédure analytique** : production et heures équivalentes par centrale, rapprochées des valeurs nettes ; contrôle que les autres centrales de la Meurthe ont une valeur d'usage supérieure à leur valeur nette — *évaluation*.
- **Lecture des procès-verbaux** du directoire et du conseil de surveillance (remplacement de la turbine de ME-2, acquisition) — *exhaustivité des indices*.
- **Déclarations écrites** du directoire sur les estimations et les hypothèses — *corroboration* [V NEP déclarations] ; **contrôle de l'annexe** — *présentation*.

**Recalcul de la dotation de 2026 de MO-2 (0,5 pt)**

| Composant | Calcul | Dotation 2026 |
|---|---|---:|
| Génie civil | 6 000 000 / 50 | 120 000 |
| Turbine et alternateur | 3 600 000 / 30 | 120 000 |
| Équipements électriques et contrôle-commande | 1 500 000 / 25 | 60 000 |
| Révision décennale de 2016 (du 01/01 au 30/09) | 360 000 / 10 × 9/12 | 27 000 |
| Révision décennale de 2026 (à compter du 01/10) | 420 000 / 10 × 3/12 | 10 500 |
| **Total** | | **337 500** |

Le montant du fichier (337 500 €) est **conforme**. Le composant de 2016, amorti en totalité au 30/09/2026 (360 000 / 10 × 10 ans), a une valeur nette nulle : sa sortie est sans incidence sur le résultat (règle R3).

**Recalcul des agencements de ME-3 (0,5 pt)** : la durée d'utilisation est limitée par le **critère juridique** (bail sans renouvellement, retour gratuit à la commune) et la durée la plus courte s'impose (règle R4) : du 01/01/2026 au 31/12/2033, soit **8 ans**. Dotation : 1 200 000 / 8 = **150 000 €**, contre 60 000 € comptabilisés (1 200 000 / 20) : écart de **90 000 €** ; valeur nette au 31/12/2026 : 1 050 000 € au lieu de 1 140 000 €.

**Réponses tolérées**
- D'autres risques ou procédures tirés des annexes, correctement reliés à des assertions ou à des objectifs.
- Les frais de formation analysés comme incorporables en vertu de l'option du PCG, si le candidat relève que le manuel de MOSÉRANE a retenu l'option des charges : points complets ; sans cette remarque : 0,25 pt de moins sur la procédure concernée.

**Erreurs fréquentes**
- Recalculer la dotation de MO-2 sur douze mois pour les deux révisions (`JUR-F07`).
- Retenir la durée de vie technique des agencements (`JUR-F07`).
- Proposer des procédures générales sans lien avec les annexes (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 213-8 (p. 17), 213-19 et 213-20 (p. 19), 214-1 (p. 22), 214-6 (p. 23), 214-9 et 214-10 (p. 24), 214-14 à 214-17 (p. 25) | Coût d'entrée ; charges ; composants et gros entretien ; durée d'utilisation ; valeur actuelle ; dépréciation | [V] | F11 § 16, § 37 |
| NEP expert § 12 ; NEP estimations ; NEP déclarations | Valeur d'usage ; hypothèses ; corroboration | [V] ; application : [S] | F11 § 17.1, § 25, § 27 |

### 3.9 Anomalies, écritures et opinion (2 pts)

**Anomalies et caractère significatif (0,5 pt)**
- **Anomalie 1 — rénovation de MO-4** : 78 000 € d'entretien courant d'autres centrales (règle R2) et 34 000 € de formation, que le manuel de MOSÉRANE porte en charges (règle R1), soit **112 000 €** de charges inscrites au compte 231 ; **0,75 fois** le seuil de signification.
- **Anomalie 2 — agencements de ME-3** : **90 000 €** d'amortissement manquant ; **0,60 fois** le seuil.
- **Anomalie 3 — centrale ME-2** : indice de perte de valeur (débits et production en baisse, règle R5) ; valeur actuelle = valeur d'usage, faute de valeur vénale supérieure : 7 840 000 – 6 900 000 = **940 000 €** ; **6,27 fois** le seuil.
- Les anomalies 1 et 2, chacune inférieure au seuil, sont **significatives ensemble** (202 000 €, 1,35 fois) ; l'anomalie 3 l'est **seule**. Total : **1 142 000 €** (7,61 fois le seuil), 46,0 % du résultat avant impôt de 2 480 000 €, ramené à **1 338 000 €** [V NEP anomalies § 14].

**Écritures de correction au 31/12/2026 (0,25 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6156 | Maintenance | 78 000 | |
| | 6228 | Divers | 34 000 | |
| | 231 | Immobilisations corporelles en cours | | 112 000 |

Libellé : charges d'entretien courant et frais externes de formation sortis des immobilisations en cours de MO-4 (écriture X1, équilibrée à 112 000 €).

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 68112 | Dotations aux amortissements des immobilisations corporelles | 90 000 | |
| | 2815 | Amortissements des installations, matériel et outillage industriels | | 90 000 |

Libellé : complément d'amortissement des agencements de ME-3, durée limitée au bail (écriture X2, équilibrée à 90 000 €).

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 68162 | Dotations pour dépréciations des immobilisations corporelles | 940 000 | |
| | 2915 | Dépréciations des installations techniques, matériels et outillages industriels | | 940 000 |

Libellé : dépréciation de la centrale ME-2 ramenée à sa valeur d'usage (écriture X3, équilibrée à 940 000 €). Les écritures sont présentées sans leur incidence d'impôt (hypothèse de l'énoncé). La dépréciation réduit la base amortissable de ME-2 à compter de 2027 (règle R5).

**Opinion si MOSÉRANE corrige les trois anomalies (0,25 pt)** : plus aucune anomalie significative : **certification sans réserve** [V NEP rapport § 08]. La dépréciation de ME-2 et le recours à un expert peuvent être traités dans la justification des appréciations [V NEP expert § 15 ; S].

**Opinion si MOSÉRANE s'en tient à la position du directoire (0,5 pt)** : les anomalies 1 et 2 sont corrigées ; reste l'anomalie 3, **significative et non corrigée** (940 000 €, 6,27 fois le seuil, 41,3 % du résultat avant impôt corrigé des deux autres, 2 278 000 €) : **désaccord** [V NEP anomalies § 14-16]. Son incidence est **clairement circonscrite** : un seul actif, une estimation documentée et validée par l'expert du cabinet, un montant chiffré ; les autres centrales ne sont pas dépréciées ; le résultat reste un bénéfice (1 338 000 € avant impôt après correction), soit 1,5 % du total du bilan et 4,0 % des capitaux propres ; la continuité d'exploitation n'est pas en cause. Une réserve qui décrit et chiffre l'anomalie suffit à l'utilisateur : **certification avec réserve pour désaccord** [V NEP rapport § 09-10]. Un **refus de certifier** ne se justifierait que si l'incidence ne pouvait être circonscrite (par exemple si la valeur de toutes les centrales était en cause et le résultat inversé) [V NEP rapport § 12-13 ; S].

**Hypothèses jamais communiquées (0,25 pt)** : le cabinet n'aurait pu conclure sur la valeur de ME-2 : **limitation** de ses travaux, circonscrite à cet actif : **certification avec réserve pour limitation** (impossibilité de certifier si l'incidence ne pouvait être circonscrite) [V NEP rapport § 11, § 14].

**Structure du rapport (0,25 pt)** : opinion ; fondement de l'opinion (référentiel d'audit, indépendance ; motifs de la réserve, chiffrés) ; justification des appréciations ; vérification du rapport de gestion et des autres documents adressés aux actionnaires ; responsabilités de la direction et du commissaire aux comptes ; date et signature de M. GÉRARDIN ; rapport destiné à l'assemblée générale qui statue sur les comptes [V NEP rapport § 18 ; R. 821-180].

**Réponses tolérées**
- L'entretien enregistré aux comptes 6152 ou 6155 (entretien et réparations) : points complets.
- Les frais de formation enregistrés dans un autre compte de services extérieurs, si le candidat le justifie : points complets.
- Un refus de certifier justifié par le poids de l'anomalie (41,3 % du résultat avant impôt) et par l'importance de la centrale pour l'activité, si la notion d'incidence circonscrite est discutée : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Juger les anomalies 1 et 2 non significatives isolément, sans les cumuler (`JUR-A02`).
- Écriture sans libellé ou sans numéro de compte, ou non équilibrée (`JUR-F03`, `JUR-F04`).
- Retenir un refus de certifier sans justifier le caractère diffus, ou une observation (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Liste des comptes du PCG 2026 ; PCG art. 213-19, 214-1, 214-6, 214-15 à 214-17 | Comptes 6156, 6228, 231, 68112, 2815, 68162, 2915 ; charges ; durée ; dépréciation | [V] | F11 § 16, § 37 |
| NEP anomalies § 14-16 ; NEP rapport § 08-14, 18 ; NEP expert § 15 ; R. 821-180 | Caractère significatif ; opinions ; structure du rapport | [V] ; qualification : [S] | F11 § 8, § 14.1, § 25 |

---

### Partie B – Durabilité (12 points)

### 3.10 L'ISSB et la demande de l'acheteur suisse (2 pts)

**L'ISSB et ses normes (0,5 pt)** : l'**ISSB** (International Sustainability Standards Board), créé en 2021 au sein de la **Fondation IFRS**, élabore des normes internationales d'information en matière de durabilité : **IFRS S1** (exigences générales) et **IFRS S2** (informations liées au **climat**), publiées en juin 2023, qui reprennent les recommandations de la TCFD ; leur application dépend de leur adoption par chaque pays [S, F12 § 1].

**Différence d'approche (0,5 pt)** : les normes de l'ISSB visent les **investisseurs** et se limitent aux risques et opportunités susceptibles d'affecter les flux de trésorerie, l'accès au financement ou le coût du capital : **matérialité financière** seule [S]. Les ESRS retiennent la **double matérialité** : impacts de l'entreprise sur la population et l'environnement, et risques et opportunités pour l'entreprise ; leurs utilisateurs sont les investisseurs et prêteurs, mais aussi les partenaires commerciaux, les partenaires sociaux et la société civile [V ESRS 1 (2026) § 2-4]. La matérialité financière des ESRS prolonge celle des états financiers [V § 46].

**Interopérabilité (0,5 pt)** : la Fondation IFRS et l'EFRAG ont publié le **02/05/2024** un guide d'interopérabilité : alignement des concepts (matérialité, présentation) et forte convergence sur le **climat**, une entreprise qui publie selon les ESRS pouvant aussi respecter les normes de l'ISSB sur le climat avec un nombre très limité de points supplémentaires [V page de la Fondation IFRS du 02/05/2024]. Les ESRS révisées tiennent compte, dans toute la mesure du possible, de cette interopérabilité [V règl. 2026/1563, considérant 2].

**Réponse de MOSÉRANE (0,5 pt)** : le changement climatique est matériel pour elle (baisse des débits, risque physique) : son état selon les ESRS contient déjà l'essentiel des informations climatiques demandées. Elle peut répondre **sans second document** en indiquant où elles figurent et en ajoutant les quelques éléments propres à IFRS S2 : ces informations supplémentaires, demandées par un utilisateur, peuvent figurer dans l'état si elles sont identifiées par une référence à la norme concernée, signalées comme ne résultant pas de l'évaluation de la matérialité et ne masquent pas les informations matérielles [V ESRS 1 (2026) § 107-109]. Elle ne peut affirmer que son état est « conforme à IFRS S2 » que si toutes les exigences de cette norme sont satisfaites ; la vérification du cabinet ne porte que sur la conformité aux ESRS [S].

**Réponses tolérées**
- Les dates de publication des normes de l'ISSB non citées : points complets si l'approche investisseurs est exacte.

**Erreurs fréquentes**
- Présenter l'ISSB comme le normalisateur des ESRS, ou les ESRS comme limités à la matérialité financière (`JUR-A01`).
- Détailler le contenu de la norme sur le climat (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 2-4, 46, 107-109 ; règl. 2026/1563 consid. 2 | Double matérialité ; utilisateurs ; informations supplémentaires ; interopérabilité | [V] | F12 § 1, § 2, § 33 |
| Guide d'interopérabilité Fondation IFRS-EFRAG du 02/05/2024 ; IFRS S1 et S2 | Interopérabilité climat ; normes de l'ISSB | Guide : [V] (page lue le 03/12/2026) ; ISSB et normes : [S] | F12 § 1, § 33 |

### 3.11 Le périmètre des informations publiées (3 pts)

**Principe (1 pt)**
- L'état porte sur la **même entreprise déclarante que les états financiers** : ici MOSÉRANE seule, qui n'a pas de filiale ; ses **propres activités** correspondent à ses actifs, passifs, produits et charges [V ESRS 1 (2026) § 60-61].
- Les informations vont **au-delà des propres activités** et couvrent les impacts, risques et opportunités matériels liés à l'entreprise par ses **relations d'affaires** directes et indirectes dans sa **chaîne de valeur amont et aval** (fournisseurs, prestataires, acheteurs), dans la mesure nécessaire à leur compréhension ; seules les informations **matérielles** sont requises, sans viser chaque acteur, au besoin par **estimation** [V § 62-65].
- Pour un **actif loué**, le preneur déclare dans ses propres activités les impacts de son utilisation, le bailleur dans sa chaîne de valeur aval [V § 71, § 73]. Le **contrôle opérationnel**, possibilité de diriger les activités opérationnelles d'un site ou d'un actif, permet de rattacher aux propres activités un site que l'entreprise exploite sans le posséder [S, F12 § 7].

**Classement (1,5 pt ; 0,5 pt par situation)**
- **Centrale ME-3** : MOSÉRANE l'**utilise** comme preneur, l'exploite avec ses salariés, en décide les arrêts et l'entretien et en vend la production : elle en a le **contrôle opérationnel** ; ses impacts relèvent des **propres activités** de MOSÉRANE, la commune les déclarant dans sa chaîne de valeur aval. La propriété est sans incidence. ME-3 représente 9 800 MWh, soit 8,7 % de la production de 2026 (112 750 MWh).
- **Rénovation de MO-4** : le chantier porte sur un actif de MOSÉRANE, sur son site, sous la direction de son maître d'œuvre : ses impacts sur la rivière sont liés à ses **propres activités** [S] ; l'entreprise de travaux publics est une **relation d'affaires amont** et ses salariés, des **travailleurs de la chaîne de valeur** (glossaire des ESRS) : l'accident de mai 2026 est un impact à prendre en compte s'il est matériel [V § 62-64 ; S, qualification].
- **Fabricant des turbines** : fournisseur direct, **chaîne de valeur amont** (fabrication, matières, transport, révisions) ; qu'il publie ses propres informations ne dispense pas MOSÉRANE d'inclure les impacts, risques et opportunités matériels qui lui sont liés, au besoin par estimation (dépendance à un fournisseur unique, par exemple) [V § 62-65].

**Appréciation de la note du 15/10/2026 (0,5 pt)** : le critère de la **propriété** ne détermine pas le périmètre ; exclure ME-3 aurait rendu l'état **incomplet** et incohérent avec les comptes (agencements au compte 21514, ventes) ; la chaîne de valeur ne peut être écartée par principe, puisque les ESRS exigent d'en couvrir les éléments matériels. La version du 20/02/2027 corrige le traitement de ME-3 ; le cabinet vérifiera que la base de préparation indique ce qui est couvert dans la chaîne de valeur [V ESRS 2 BP-1 ; LD 2026 § 8.1].

**Réponses tolérées**
- Le chantier de MO-4 classé entièrement dans la chaîne de valeur amont, si le candidat relève le rôle de MOSÉRANE sur son site : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Retenir le critère de la propriété ou de la responsabilité juridique au lieu de celui de l'utilisation et du contrôle opérationnel (`JUR-A01`).
- Exiger des informations sur chaque acteur de la chaîne de valeur (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 60-65, 71, 73 ; glossaire (travailleur de la chaîne de valeur) ; ESRS 2 BP-1 ; LD 2026 § 8.1 | Entreprise déclarante ; chaîne de valeur ; actif loué ; base de préparation | [V] ; contrôle opérationnel et classement : [S] | F12 § 7, § 14, § 27 ; F13 § 7 |

### 3.12 Objectifs de la vérification et axe des informations publiées (2 pts)

**Objectifs (0,75 pt)** : par analogie avec la mission légale, le cabinet exprime un **avis** sur la conformité aux ESRS, d'une part du **processus** de détermination des informations publiées, d'autre part des **informations** publiées [V L. 821-54 II ; LD 2026 § 2, appliqués par analogie selon la lettre de mission]. Les axes de la taxonomie et du balisage sont sans objet ; la consultation du comité social et économique n'entre pas dans la mission (annexe 3.1). La mission est **contractuelle** ; elle ne garantit ni la performance de MOSÉRANE ni la qualité de sa gestion [V L. 821-55, par analogie ; S].

**Assurance limitée (0,5 pt)** : travaux moins étendus en **nature**, en **étendue** et en **durée** qu'en assurance raisonnable ; conclusion de **forme négative** (le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes remettant en cause la conformité) ; quatre avis possibles par axe [V LD 2026, « Niveau d'assurance », § 17 ; F13 § 2.3, § 4.2].

**Ce que le cabinet vérifie au titre des informations publiées (0,75 pt)** [V LD 2026 § 8 à 8.3.2]
- **Modalités d'établissement** : la base de préparation décrit la démarche, le **périmètre** et ce qui est couvert dans la **chaîne de valeur** ; le périmètre est conforme aux ESRS (ME-3, question 3.11).
- **Présentation** : section distincte du rapport de gestion, structure en quatre parties, renvois, conditions d'incorporation d'informations issues d'autres normes (informations ajoutées pour l'acheteur suisse), liens avec les états financiers.
- **Informations vérifiées spécifiquement**, choisies pour leur **risque** de non-conformité ou les **attentes fortes** des utilisateurs : la **production d'électricité**, suivie par les banques et les souscripteurs.
- Qualités de l'information : pertinence, **représentation fidèle** (complète, neutre, exacte), comparabilité, vérifiabilité, compréhensibilité.

**Réponses tolérées**
- Une « assurance modérée » décrite par sa forme négative et ses travaux réduits : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Développer le processus de double matérialité au lieu de l'axe des informations (`JUR-A05`).
- Présenter la vérification comme une certification légale imposée à MOSÉRANE (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-54 II, L. 821-55 ; LD 2026 § 2, § 8 à 8.3.2, § 17, « Niveau d'assurance » | Objet de l'avis ; axes ; assurance limitée ; informations publiées | [V] ; application à une publication volontaire : [S] | F13 § 2, § 4, § 7 |

### 3.13 Procédures sur la production publiée (3 pts)

**Procédures (2 pts ; 0,25 pt par procédure reliée à son objectif)**
- **Prise de connaissance** du processus de collecte : automates, relevés du gestionnaire du réseau, saisies manuelles, contrôles de l'équipe d'exploitation — *identification des risques*.
- **Rapprochement**, centrale par centrale, de la production publiée avec les **relevés de comptage du gestionnaire du réseau**, source externe — *exactitude, réalité* : huit centrales concordent, MO-4 non.
- **Rapprochement** des relevés avec les **factures** aux acheteurs et au marché et avec les **ventes comptabilisées** (112 750 MWh ; 13 642 000 €, soit environ 121 € par MWh) — *cohérence avec les états financiers*.
- **Rapprochement** des **données des automates**, source de contrôle indépendante des compteurs, avec les relevés (écarts de 0,3 % au plus) — *fiabilité de la source* ; pour MO-4, la production publiée ne correspond ni aux relevés ni aux automates : le productible budgété a remplacé les relevés nuls d'avril à juin, et la méthode publiée n'a pas été respectée.
- **Procédure analytique** : heures équivalentes par centrale, comparées à 2025 et aux débits — *vraisemblance* (voir recalculs).
- **Contrôle du périmètre** : neuf centrales, puissance de 30,0 MW conforme au fichier des immobilisations, ME-3 incluse, MO-4 pour ses seuls mois de fonctionnement — *exhaustivité, périmètre*.
- **Inspection du registre d'exploitation** et entretien avec l'équipe d'exploitation sur les saisies manuelles — *réalité*.
- **Comparatif de 2025** (124 600 MWh, égal aux relevés) et lecture de la méthode publiée — *comparabilité, présentation*.
- **Lettre d'affirmation** du directoire ; **documentation** — *corroboration* [V LD 2026 § 4, § 16].

**Recalculs (1 pt)**
- Écart sur MO-4 : 20 650 – 14 750 = **5 900 MWh**, production des trois mois d'arrêt qui n'a pas existé ; production corrigée : 118 650 – 5 900 = **112 750 MWh**, égale aux relevés et aux factures (0,25 pt).
- Importance : 5 900 / 118 650 = **5,0 %** de la production publiée ; seuil du cabinet : 1 % × 118 650 = 1 186,5, soit **1 187 MWh** (demie arrondie au MWh supérieur) : l'écart représente **4,97 fois** le seuil ; il représente 28,6 % de la production publiée de MO-4. La baisse par rapport à 2025 est de **9,5 %** et non de 4,8 % (0,25 pt).
- Heures équivalentes de MO-4 : publiées 20 650 / 5,0 = **4 130 heures** ; réelles 14 750 / 5,0 = **2 950 heures** (2025 : 4 300). Une centrale arrêtée trois mois ne peut afficher presque autant d'heures que les autres (0,25 pt).
- Autres centrales de la Moselle : 59 500 / 14,0 = **4 250 heures** (2025 : 4 300 ; production – 1,2 % pour des débits – 1 %) ; Meurthe : 38 500 / 11,0 = **3 500 heures** (2025 : 3 900 ; production – 10,3 % pour des débits – 11 %) : variations cohérentes avec les débits, et avec l'indice de perte de valeur de ME-2 relevé dans l'audit des comptes (0,25 pt).

**Réponses tolérées**
- L'écart rapporté à la production corrigée (5,2 %) : points complets si la conclusion sur le seuil est la même.
- Un seuil de 1 186 MWh (rapport de 4,97) : points complets.

**Erreurs fréquentes**
- Recalculer la production sans la rapprocher des relevés et des factures (`JUR-A06`).
- Accepter le productible budgété comme une production (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 8.3.1, § 8.3.2, § 16 | Informations vérifiées spécifiquement ; techniques ; connectivité ; documentation | [V] ; procédures : [S] | F13 § 3, § 7, § 14 |

### 3.14 La conclusion sur les informations publiées (2 pts)

**Si MOSÉRANE corrige (0,5 pt)** : production publiée de **112 750 MWh**, conforme aux relevés et aux factures ; périmètre conforme ; aucune autre remarque : **avis de conformité** sur les informations, comme sur le processus [V LD 2026 § 17 ; F13 § 4.2]. MOSÉRANE a intérêt à expliquer la baisse (débits de la Meurthe, arrêt de MO-4).

**Si elle maintient le chiffre publié (1,5 pt)**
- **Erreur** : 5 900 MWh qui n'ont pas été produits figurent dans une information définie comme la production nette injectée ; l'information n'est ni **exacte** ni **neutre** et contredit la méthode publiée [V ESRS 1 (2026), appendice B, représentation fidèle ; LD 2026 § 8]. Un productible ne peut être présenté comme une production (0,5 pt).
- **Importance** : 4,97 fois le seuil du cabinet, sur l'information que les banques et les souscripteurs suivent en priorité ; la baisse affichée (– 4,8 %) masque la baisse réelle (– 9,5 %) : l'erreur remet en cause la conformité de l'information (0,25 pt).
- **Circonscrite** : une seule information, une centrale, trois mois, un montant chiffré ; le processus et les autres informations sont conformes : une réserve qui la décrit et la chiffre suffit à l'utilisateur. Conclusion : **avis de conformité assorti d'une réserve motivée** sur les informations publiées ; avis de conformité sur le processus. Ni non-conformité (incidence non diffuse), ni impossibilité (aucune limitation) [V LD 2026 § 17 ; F13 § 4.3] (0,75 pt).

**Réponses tolérées**
- Une non-conformité justifiée par l'importance de la production pour les utilisateurs, si la table de décision est appliquée : 0,5 pt sur 1,5.

**Erreurs fréquentes**
- Céder à la directrice financière et émettre un avis de conformité (`JUR-A02`).
- Formuler une observation au lieu d'une réserve, ou une réserve sur le processus (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) appendice B ; LD 2026 § 8, § 17 | Représentation fidèle ; avis par axe ; réserve motivée | [V] ; qualification : [S] | F12 § 17, § 27 ; F13 § 4.2-4.3, § 14 |
