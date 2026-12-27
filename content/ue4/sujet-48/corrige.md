# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 48

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 27/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex139_consolidation_anc_sarl_influence_dominante_statutaire_contrat_long_terme_cours_historique_flux` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.11 | `exercices/ex140_fusion_filiale_75_valeur_comptable_mali_technique_prorata_vrai_mali_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex141_audit_tresorerie_association_gites_justification_appreciations_durabilite_biodiversite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider d'une SARL familiale et référentiel | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.2 Comptabilité d'engagement | `2.1.a` Normalisateurs et cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre : influence dominante statutaire, influence notable, participation non consolidée | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Conséquences de l'intégration globale sur l'information | `2.1.d` Conséquences du référentiel et des méthodes | 2,5 |
| 1.5 Processus : consolidation reprise chaque année depuis les comptes individuels | `2.2.a` Processus d'élaboration d'une consolidation | 3 |
| 1.6 Amortissements dérogatoires d'INJÉLIA | `2.2.b` Retraitements préparatoires (provisions réglementées) | 3 |
| 1.7 Contrat de moules à l'avancement | `2.2.c` Retraitements d'homogénéisation (contrats à long terme) | 4 |
| 1.8 Conversion des comptes d'HELVÉPRAL | `2.2.e` Conversion des comptes des entités étrangères | 2,5 |
| 1.9 a Actif net réévalué, écart d'acquisition et minoritaires de DOUVÉLINE | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.9 b Amortissements et écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.10 Opérations internes | `2.2.f` Comptes réciproques et résultats internes | 4 |
| 1.11 a PRALVEYS, INJÉLIA et HELVÉPRAL | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 b Partage de DOUVÉLINE | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 c Mise en équivalence de ROTÉLIA | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.11 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.12 a Tableau des flux de trésorerie consolidé | `2.3.a` Documents de synthèse consolidés | 4,5 |
| 1.12 b Résultat et trésorerie | `2.3.a` Documents de synthèse consolidés | 1,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `ECV` = écart de conversion de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `ECV_G` = écarts de conversion, part du groupe ; `EA` = écart d'acquisition ; `AMO_EA` = amortissements de l'écart d'acquisition ; `DOT_EA` = dotation aux amortissements de l'écart d'acquisition (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.INJELIA` : réserves d'INJÉLIA ; `261.PRALVEYS` : titres détenus par PRALVEYS). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Obligation de consolider et référentiel (2,5 pts)

- **Condition de l'obligation (0,5).** Les sociétés commerciales établissent et publient chaque année, à la diligence des gérants dans une SARL, des comptes consolidés et un rapport sur la gestion du groupe dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. La SARL est commerciale **par sa forme**, quel que soit son objet [V L. 210-1 ; F03 § 37] : son caractère familial et l'absence de cotation sont indifférents. PRALVEYS contrôle exclusivement INJÉLIA, HELVÉPRAL et DOUVÉLINE (question 1.3) : la condition est remplie ; l'exemption s'apprécie ensuite [S F03 § 28.1].
- **Exemption du 1° impossible (0,5).** Elle suppose que la société soit elle-même contrôlée par une **entreprise** qui l'inclut dans ses comptes consolidés publiés [V L. 233-17 1°] : PRALVEYS appartient à trois personnes physiques de la famille CHAZALON, qui ne sont pas une entreprise consolidante [S F03 § 23.1].
- **Exemption du 2° et date de l'obligation (1).** Est exempté l'ensemble formé par la société et les entreprises qu'elle contrôle qui ne constitue pas un **grand groupe** [V L. 233-17 2°], c'est-à-dire qui ne dépasse pas, à la date de clôture, deux des trois seuils [V L. 230-2 3°] : **30 000 000 €** de total du bilan, **60 000 000 €** de chiffre d'affaires net, **250** salariés en moyenne [V D. 230-2 2°] ; ces seuils sont réputés franchis à la date de clôture de **deux exercices consécutifs** [V D. 230-2, dernier alinéa ; F03 § 1.1, § 28.1].

| Clôture | Total du bilan | Chiffre d'affaires | Salariés | Seuils dépassés |
|---|---:|---:|---:|---:|
| 31/12/2024 | 27 600 000 | 57 900 000 | 296 | 1 (salariés) |
| 31/12/2025 | 31 800 000 | 63 400 000 | 322 | 3 |
| 31/12/2026 | 39 400 000 | 74 180 000 | 410 | 3 |

  Au 31/12/2025, l'ensemble dépasse les seuils pour la première fois : il n'est pas encore un grand groupe et les comptes consolidés de 2025 ne relevaient que du contrat de crédit. Au 31/12/2026, deuxième clôture consécutive au-dessus de deux seuils : PRALVEYS est **tenue d'établir et de publier des comptes consolidés à compter de l'exercice 2026** [S F03 § 28.1]. Aucune société de l'ensemble ne relève de L. 123-16-2 (aucun titre admis sur un marché réglementé, pas d'établissement de crédit ni d'assureur) : rien n'aurait imposé de consolider plus tôt [V L. 233-17 2° ; F03 § 1.1].
- **Référentiel (0,5).** Les IFRS adoptées ne sont obligatoires que pour les sociétés dont les titres sont admis sur un marché réglementé ; PRALVEYS, non cotée, applique le **règlement ANC n° 2020-01**, ou peut opter pour les **IFRS adoptées par l'Union européenne** [V règlement (CE) n° 1606/2002, art. 4 ; L. 233-24 ; F03 § 1.2]. Elle a retenu le règlement ANC, qu'elle appliquait déjà en 2025 dans son intégralité, comme l'impose ce règlement même à des comptes établis sans y être tenu [V art. 111-2, p. 7 ; F03 § 28.2].

**Réponses tolérées** : la mention de l'obligation de joindre un rapport sur la gestion du groupe ; l'analyse selon laquelle le contrôle de DOUVÉLINE n'est pas nécessaire à l'obligation (INJÉLIA et HELVÉPRAL suffisent).

**Erreurs fréquentes** : conclure à l'obligation dès 2025, premier dépassement ; retenir les seuils d'un ancien article réglementaire, abrogé depuis 2024 ; croire qu'une société non cotée ou une SARL n'est jamais tenue de consolider ; présenter les IFRS comme obligatoires (`JUR-F06`, `JUR-F07`).

**Références** : C. com. L. 210-1, L. 230-2, L. 233-16, L. 233-17, L. 233-24, D. 230-2 [V] ; règlement (CE) n° 1606/2002, art. 4 [V] ; ANC 2020-01, art. 111-2 [V p. 7] ; F03 § 1.1, § 1.2, § 23.1, § 28.1, § 28.2, § 37.

---

### 1.2 Comptabilité d'engagement (2 pts)

- **Notion (0,5).** Les états financiers, à l'exception des informations sur les flux de trésorerie, sont établis selon la comptabilité d'engagement : les éléments sont comptabilisés lorsqu'ils satisfont aux définitions et aux critères de comptabilisation du cadre conceptuel [V IAS 1 § 27, 28 ; F03 § 23.2]. Le cadre de 2018 la définit comme le rattachement des effets des transactions et des autres événements aux périodes au cours desquelles ils se produisent, même si les encaissements et décaissements correspondants interviennent au cours d'autres périodes [S F03 § 23.2].
- **Contrat de moules (0,5).** INJÉLIA fabrique les moules depuis 2025 : chaque année, elle exécute une part du contrat (80 % au 31/12/2026, mesurés par les coûts engagés). Le produit de 2026 est la part du prix correspondant au travail réalisé en 2026 (600 000 €, question 1.7), avec la marge correspondante, même si le client ne paiera qu'à la livraison, en 2027. Le groupe « gagne » bien 150 000 € avant impôt en 2026 sur ce contrat : il a acquis un droit sur le client, inscrit en créance (factures à établir), sans encaissement.
- **Trésorerie (0,5).** Le résultat mesure l'enrichissement de la période, la trésorerie ses encaissements et ses décaissements : les deux divergent par les produits non encaissés (le contrat), les investissements payés mais amortis sur plusieurs exercices, l'acquisition de DOUVÉLINE (aucune charge), les dividendes et les remboursements d'emprunts (sans effet sur le résultat). C'est le tableau des flux de trésorerie, établi hors comptabilité d'engagement, qui explique la baisse (question 1.12).
- **Place du cadre (0,5).** Le règlement ANC n° 2020-01 n'est pas fondé sur le cadre conceptuel de l'IASB, qui n'est ni une norme ni une interprétation et n'est pas adopté par l'Union européenne : il sert ici de référence de raisonnement, non de texte applicable [S F03 § 22.2, § 24.2]. Le droit français conduit au même résultat : la méthode à l'avancement est prévue par le PCG et retenue par le groupe (question 1.7).

**Réponses tolérées** : opposition de la comptabilité d'engagement et d'une comptabilité de caisse ; renvoi au principe d'indépendance des exercices du droit comptable français.

**Erreurs fréquentes** : répondre que le résultat du contrat est fictif tant que le client n'a pas payé ; confondre le résultat et la variation de trésorerie ; présenter le cadre de l'IASB comme applicable aux comptes ANC (`JUR-F01`).

**Références** : IAS 1 § 27, 28 [V] ; cadre conceptuel de 2018, définition de la comptabilité d'engagement [S] ; F03 § 22.2, § 23.2, § 24.2.

---

### 1.3 Périmètre (3 pts)

**Tableau (1)**

| Société | Contrôle | Nature | Méthode | Intérêt du groupe | Intérêts minoritaires |
|---|---:|---|---|---:|---:|
| INJÉLIA | 100 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 100 % | 0 % |
| DOUVÉLINE | 48 % | contrôle exclusif (influence dominante statutaire) | intégration globale depuis le 01/01/2026 | 48 % | 52 % |
| HELVÉPRAL | 100 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 100 % | 0 % |
| ROTÉLIA | 30 % | influence notable | mise en équivalence | 30 % | — |
| SAS de tissus techniques | 15 % | ni contrôle ni influence notable | non consolidée (titres de participation) | — | — |

- **DOUVÉLINE (1).** PRALVEYS n'a pas la majorité des droits de vote (48 %). Le contrôle exclusif résulte aussi du droit d'exercer une **influence dominante en vertu de clauses statutaires, lorsque le droit applicable le permet** [V L. 233-16 II 3° ; art. 211-3, p. 13 ; F03 § 2, § 23.1]. Le droit des SAS le permet : les statuts fixent librement les conditions dans lesquelles la société est dirigée et le président, désigné selon les statuts, a les pouvoirs les plus étendus [V L. 227-5, L. 227-6 ; F03 § 37]. Ici, PRALVEYS désigne et révoque seule le président, nomme trois des cinq membres du comité de direction, qui arrête le budget, les investissements, les emprunts, la politique commerciale et la proposition d'affectation du résultat, et ces clauses ne peuvent être modifiées sans son accord ; les autres associés, dispersés (aucun au-delà de 20 %) et sans pacte, ne peuvent s'y opposer. PRALVEYS dirige les politiques financière et opérationnelle : **contrôle exclusif, intégration globale** [V art. 211-3, 221-1], à compter du 01/01/2026, date de la prise de contrôle [V art. 211-10, p. 16]. Le contrôle de fait (désignation de la majorité des organes pendant **deux exercices successifs**, présumée au-delà de 40 % des voix) n'est pas encore établi, l'acquisition datant du 01/01/2026 : ce n'est pas le fondement retenu.
- **ROTÉLIA (0,5).** 30 % des droits de vote : l'influence notable est présumée à partir de 20 % [V art. 211-5, p. 13] ; elle est confirmée par la désignation de deux membres sur six de son comité. La famille du fondateur (70 %) la contrôle : **mise en équivalence** [V art. 221-1, 221-4].
- **SAS de tissus techniques (0,5).** 15 % des droits de vote, sous le seuil de présomption, sans représentation dans les organes ni opérations avec le groupe : aucun indice d'influence notable [V art. 211-5 ; F03 § 2]. Elle n'est pas consolidée ; ses titres restent dans les immobilisations financières, pour leur coût de 180 000 €.

**Réponses tolérées** : « sans objet » dans la colonne des minoritaires pour ROTÉLIA ; mention, en complément, de la présomption de contrôle de fait au-delà de 40 % à partir de 2027, si le candidat retient bien la clause statutaire comme fondement pour 2026.

**Erreurs fréquentes** : mettre DOUVÉLINE en équivalence parce que PRALVEYS n'a pas la majorité ; fonder le contrôle sur la seule présomption de 40 % ; retenir 100 % d'intérêt pour DOUVÉLINE ou 48 % d'intérêts minoritaires ; mettre en équivalence la SAS de tissus techniques (`JUR-F07`).

**Références** : C. com. L. 227-5, L. 227-6, L. 233-16 II [V] ; ANC 2020-01, art. 211-3, 211-5, 211-10, 221-1, 221-4 [V p. 12-19] ; F03 § 2, § 23.1, § 37.

---

### 1.4 Conséquences de l'intégration globale (2,5 pts)

- **Intégration globale (1).** DOUVÉLINE est reprise pour **100 %** de ses actifs, passifs, produits et charges, après élimination des opérations internes ; la part des associés minoritaires dans ses capitaux propres et son résultat est présentée dans les **intérêts minoritaires**, rubrique distincte des capitaux propres part du groupe [V art. 221-2 ; F03 § 3, § 21.2 ; F14 § 1.2] :
  - chiffre d'affaires consolidé : **9 600 000 €** (aucune vente au groupe) ;
  - emprunts et dettes financières : **2 400 000 €** d'emprunts bancaires ; le prêt de PRALVEYS (500 000 €) est éliminé (question 1.10) ;
  - intérêts minoritaires : **2 020 200 €** (52 % des capitaux propres retraités, dont 252 200 € de résultat, question 1.11 b).
- **Mise en équivalence (0,75).** Elle ne reprendrait ni le chiffre d'affaires ni l'endettement de DOUVÉLINE : une ligne d'actif, « titres mis en équivalence », pour 48 % des capitaux propres retraités, **1 864 800 €** (48 % × 3 885 000), l'écart d'acquisition net (216 000 €) parmi les écarts d'acquisition, et, au compte de résultat, une ligne « résultat net lié aux entités mises en équivalence » de **208 800 €** (232 800 – 24 000) ; aucun intérêt minoritaire [V art. 221-4, 262-2, 262-3 ; F03 § 30.2 ; F05 § 4]. Le résultat et les capitaux propres part du groupe seraient **pour l'essentiel** les mêmes : seule la marge d'INJÉLIA sur les coques en stock chez DOUVÉLINE ne serait plus éliminée qu'à hauteur de 48 % (résultat du groupe supérieur de 11 700 €), et les ventes d'INJÉLIA à DOUVÉLINE (840 000 €) resteraient dans le chiffre d'affaires consolidé ; ce sont surtout les agrégats qui changent.
- **Rôle des pourcentages (0,75).** Le **pourcentage de contrôle**, ici apprécié avec les clauses statutaires, détermine la nature du contrôle et donc la méthode : PRALVEYS dirige DOUVÉLINE et décide de l'emploi de tous ses actifs, l'endettement de DOUVÉLINE est celui d'une entité qu'elle gère, et le banquier doit le voir en entier. Le **pourcentage d'intérêt** (48 %) ne sert qu'au **partage** des capitaux propres et du résultat entre le groupe et les minoritaires. Reprendre 48 % des postes serait une intégration proportionnelle, réservée aux entités contrôlées conjointement par un nombre limité d'associés [V art. 221-1, 221-3 ; F03 § 3], ce qui n'est pas le cas.

**Réponses tolérées** : valeur des titres mis en équivalence calculée sur les capitaux propres individuels (48 % × 3 600 000 = 1 728 000 €) si le candidat signale l'absence des retraitements ; intérêts minoritaires présentés en renvoi à la question 1.11 ; affirmation que le résultat part du groupe est identique, sans mention de la marge interne.

**Erreurs fréquentes** : reprendre 48 % du chiffre d'affaires et des dettes ; croire que la mise en équivalence modifie le résultat part du groupe ; présenter les intérêts minoritaires comme une dette (`JUR-G04`).

**Références** : ANC 2020-01, art. 221-1 à 221-4, 262-2, 262-3 [V p. 18-19, 49] ; F03 § 3, § 21.2, § 30.2 ; F05 § 4 ; F14 § 1.2.

---

### 1.5 Processus : une consolidation reprise chaque année (3 pts)

- **Étapes (1).** Le manuel fixe les méthodes et le calendrier ; chaque année, les sociétés transmettent leurs **comptes individuels** de l'exercice (liasses) ; la direction financière :
  1. retraite ces comptes aux méthodes du groupe (homogénéisation, élimination des écritures fiscales, écarts d'évaluation des sociétés acquises) et calcule les impôts différés ;
  2. convertit en euros les comptes d'HELVÉPRAL ;
  3. cumule les comptes des sociétés intégrées globalement ;
  4. élimine les opérations internes (créances et dettes, ventes, résultats internes, dividendes) ;
  5. élimine les titres contre les capitaux propres, partage ceux-ci entre le groupe et les minoritaires, met en équivalence ROTÉLIA ;
  6. établit le bilan, le compte de résultat et l'annexe, dont le tableau des flux de trésorerie [V art. 221-2, 251-1, 251-2 ; S F04 § 1].
- **Pourquoi tout reprendre (1).** Les écritures de consolidation ne sont jamais passées dans les comptes individuels : elles n'existent que dans les comptes consolidés. Or la consolidation de 2026 repart des comptes individuels de 2026, qui contiennent encore le solde des amortissements dérogatoires d'INJÉLIA et le contrat de moules à l'achèvement (en-cours de 720 000 €, aucun produit). Partir des comptes consolidés de 2025 et n'y ajouter que les écritures de 2026 laisserait réapparaître, en cumulant les comptes individuels de 2026, l'incidence des exercices antérieurs : capitaux propres faux, et impossibilité de rapprocher les comptes consolidés des comptes individuels de l'exercice. Chaque retraitement est donc repassé chaque année **pour son montant cumulé** [S F04 § 1].
- **Réserves, résultat et impôts différés (1).** Dans l'écriture de bilan, l'incidence cumulée à l'ouverture (exercices antérieurs, déjà comptée dans le résultat consolidé de ces exercices) va en **réserves** ; l'incidence de l'exercice en **résultat** ; l'impôt différé est constaté pour son **solde de clôture**, dont la part d'ouverture diminue les réserves et la variation de l'exercice est une charge ou un produit d'impôt différé [V art. 272-8, p. 57 ; F04 § 1]. Exemples : pour les dérogatoires, le stock d'ouverture (240 000 €) en réserves, la reprise nette de 2026 en résultat ; pour le contrat, la marge de 2025 (90 000 €) en réserves, celle de 2026 en résultat (questions 1.6 et 1.7). Une écriture de compte de résultat redistribue l'incidence de l'exercice sur les lignes concernées.

**Réponses tolérées** : présentation en tableau (comptes individuels → retraitements → éliminations → partage) ; mention de l'écart de conversion recalculé chaque année sur le bilan converti.

**Erreurs fréquentes** : ne passer que la dotation ou la marge de l'exercice ; porter en résultat de 2026 l'incidence cumulée ; constater l'impôt différé sur la seule variation de l'exercice dans l'écriture de bilan (`JUR-G01`, `JUR-F05`).

**Références** : ANC 2020-01, art. 221-2, 251-1, 251-2, 272-8 [V p. 18, 45, 57] ; F04 § 1.

---

### 1.6 Amortissements dérogatoires d'INJÉLIA (3 pts)

L'incidence des écritures passées pour la seule application de la législation fiscale est éliminée [V art. 272-1, p. 53 ; F04 R1]. Les dérogatoires, déduits fiscalement, seront imposés à leur reprise : leur élimination fait naître un **impôt différé passif** [V art. 272-8, p. 57 ; F04 R1, § 21.1]. En 2026, la reprise (90 000 €) excède la dotation (30 000 €) : l'élimination **diminue** le résultat consolidé.

**Tableau des incidences (1,5)**

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Amortissements dérogatoires des comptes individuels | 240 000 | + 30 – 90 = – 60 000 | 180 000 |
| Élimination, avant impôt | + 240 000 | – 60 000 | + 180 000 |
| Impôt différé passif (25 %) | – 60 000 | + 15 000 (produit) | – 45 000 |
| **Net** | **+ 180 000 réserves** | **– 45 000 résultat** | + 135 000 |

Contrôle : 180 000 – 45 000 = 135 000 = 180 000 × 75 %.

**Écritures (1,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (solde au 31/12/2026) | 180 000 | |
| RST.INJELIA Résultat INJÉLIA ((90 000 – 30 000) × 75 %) | 45 000 | |
| RSV.INJELIA Réserves INJÉLIA (240 000 × 75 %) | | 180 000 |
| IDP Impôt différé passif (180 000 × 25 %) | | 45 000 |
| *C1 – Élimination des amortissements dérogatoires (bilan), 0,75* | **225 000** | **225 000** |
| 78725 Reprises sur provisions réglementées – amortissements dérogatoires | 90 000 | |
| 68725 Dotations aux provisions réglementées – amortissements dérogatoires | | 30 000 |
| CH_ID Produit d'impôt différé (60 000 × 25 %) | | 15 000 |
| RES_CR Résultat | | 45 000 |
| *C1R – Annulation de la dotation et de la reprise de 2026 (compte de résultat), 0,75* | **90 000** | **90 000** |

INJÉLIA étant détenue à 100 %, l'incidence revient en totalité au groupe.

**Réponses tolérées** : comptes 6872 et 7872 ; écriture de bilan présentée en deux écritures (ouverture, exercice).

**Erreurs fréquentes** : porter les 180 000 € de clôture en réserves et en impôt différé sans distinguer l'exercice ; augmenter le résultat de 60 000 € (sens de la reprise inversé) ; oublier l'impôt différé (`JUR-F05`, `JUR-G06`).

**Références** : ANC 2020-01, art. 272-1, 272-8 [V p. 53, 57] ; F04 R1, § 21.1.

---

### 1.7 Contrat de moules (4 pts)

**Justification (0,75).** Le PCG admet, pour les contrats à long terme, la méthode à l'achèvement ou la méthode à l'avancement ; à l'avancement, le résultat est constaté à proportion de l'avancement lorsque le résultat à terminaison peut être estimé de manière fiable [V PCG art. 622-2, 622-3, 622-5 ; F04 R9]. Les méthodes du groupe s'appliquent de manière homogène à toutes les sociétés consolidées [V art. 271-5, p. 52] : le manuel retient l'avancement, INJÉLIA l'achèvement, ses comptes sont retraités. Le coût total est estimé de manière fiable et le contrat est bénéficiaire (marge à terminaison 300 000 €), sans perte à provisionner. Le résultat fiscal suivant l'achèvement, la marge constatée d'avance par le groupe fait naître un **impôt différé passif** [V art. 272-8 ; F04 R9].

**Calculs (1)**

| | 31/12/2025 | 31/12/2026 |
|---|---:|---:|
| Coûts engagés cumulés | 270 000 | 720 000 |
| Avancement (coûts engagés / 900 000) | **30 %** | **80 %** |
| Chiffre d'affaires cumulé (1 200 000 × avancement) | 360 000 | 960 000 |
| Marge cumulée (chiffre d'affaires – coûts) | **90 000** | **240 000** |
| Chiffre d'affaires de l'exercice | 360 000 | **600 000** |

**Tableau des incidences (0,75)**

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Comptes individuels (achèvement) : en-cours | 270 000 | + 450 000 | 720 000 |
| Comptes consolidés (avancement) : factures à établir | 360 000 | + 600 000 | 960 000 |
| Écart avant impôt (marge à l'avancement) | + 90 000 | + 150 000 | + 240 000 |
| Impôt différé passif (25 %) | – 22 500 | – 37 500 | – 60 000 |
| **Net** | **+ 67 500 réserves** | **+ 112 500 résultat** | + 180 000 |

**Écritures (1,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4181 Clients – factures à établir (1 200 000 × 80 %) | 960 000 | |
| 331 Produits en cours (coûts engagés au 31/12/2026) | | 720 000 |
| RSV.INJELIA Réserves INJÉLIA (90 000 × 75 %) | | 67 500 |
| RST.INJELIA Résultat INJÉLIA (150 000 × 75 %) | | 112 500 |
| IDP Impôt différé passif (240 000 × 25 %) | | 60 000 |
| *C2 – Contrat de moules à l'avancement (bilan), 0,75* | **960 000** | **960 000** |
| 7133 Variation des en-cours de production de biens (720 000 – 270 000) | 450 000 | |
| CH_ID Charge d'impôt différé (150 000 × 25 %) | 37 500 | |
| RES_CR Résultat | 112 500 | |
| 701 Ventes de produits finis (960 000 – 360 000) | | 600 000 |
| *C2R – Chiffre d'affaires de 2026 à l'avancement (compte de résultat), 0,75* | **600 000** | **600 000** |

Aucune facture n'étant émise avant la livraison, tout le chiffre d'affaires cumulé est inscrit en factures à établir ; la production stockée de 2026, constatée dans les comptes individuels, est annulée.

**Réponses tolérées** : compte 706 ou compte de produits propre au contrat ; compte 335 si le candidat qualifie les moules de travaux ; écriture de bilan présentée en deux écritures (annulation des en-cours, constatation de la créance).

**Erreurs fréquentes** : porter en résultat de 2026 la marge cumulée (240 000 €) ; oublier d'annuler les en-cours ; calculer l'avancement sur le prix ; oublier l'impôt différé ou le calculer sur le chiffre d'affaires (`JUR-G04`, `JUR-G06`).

**Références** : PCG art. 622-2, 622-3, 622-5 [V p. 63] ; ANC 2020-01, art. 271-5, 272-8 [V p. 52, 57] ; F04 R9.

---

### 1.8 Conversion des comptes d'HELVÉPRAL (2,5 pts)

- **Méthode (0,75).** Une entité est **non autonome** lorsque son exploitation fait partie intégrante des activités d'une autre entité, notamment lorsque la monnaie de l'entité consolidante est prépondérante pour ses opérations ou son financement ou qu'elle a avec celle-ci des liens commerciaux ou financiers prépondérants ; c'est le cas d'une filiale qui vend uniquement des biens importés de l'entité consolidante et lui remet les produits correspondants [V art. 272-15, IR3 et IR4, p. 59 ; F04 R13]. HELVÉPRAL vend les seuls articles de PRALVEYS, aux prix fixés par PRALVEYS, les lui achète en euros et lui en reverse le prix chaque mois ; elle n'a ni emprunt ni décision propre. Sa monnaie de fonctionnement est l'euro : ses comptes sont convertis selon la **méthode du cours historique** [V art. 272-16, 272-18 ; F04 R13, § 25] : éléments non monétaires et capitaux propres au cours historique, éléments monétaires au cours de clôture, produits et charges au cours des transactions (cours moyen, manuel), dotations aux amortissements au cours historique des immobilisations.

**Conversion (1)**

| Bilan au 31/12/2026 | CHF | Cours | Euros |
|---|---:|---:|---:|
| Agencements et matériel (acquis le 01/01/2024) | 180 000 | 1,04 | 187 200 |
| Créances clients | 1 150 000 | 1,08 | 1 242 000 |
| Disponibilités | 420 000 | 1,08 | 453 600 |
| **Total de l'actif** | 1 750 000 | | **1 882 800** |
| Capital | 500 000 | 1,04 | 520 000 |
| Réserves | 600 000 | contrevaleur | 618 000 |
| Résultat de 2026 (compte de résultat converti) | 300 000 | | 319 200 |
| **Écart de conversion** (solde) | — | | **47 600** |
| Dettes d'exploitation | 350 000 | 1,08 | 378 000 |
| **Total du passif** | 1 750 000 | | **1 882 800** |

| Compte de résultat de 2026 | CHF | Cours | Euros |
|---|---:|---:|---:|
| Ventes de marchandises | 6 000 000 | 1,06 | 6 360 000 |
| Achats de marchandises | – 4 800 000 | 1,06 | – 5 088 000 |
| Charges de personnel et charges externes | – 750 000 | 1,06 | – 795 000 |
| Dotations aux amortissements | – 60 000 | 1,04 | – 62 400 |
| Impôt sur les bénéfices | – 90 000 | 1,06 | – 95 400 |
| **Résultat** | 300 000 | | **319 200** |

- **Présentation (0,25).** L'écart de conversion (**+ 47 600 €**), né de la position monétaire nette d'HELVÉPRAL en francs (créances et disponibilités supérieures aux dettes) pendant la hausse du franc, est inscrit dans les **capitaux propres consolidés**, au poste « Écarts de conversion », en totalité pour le groupe (HELVÉPRAL est détenue à 100 %) : le règlement place les écarts de conversion en capitaux propres sans distinguer les deux méthodes, et le manuel le retient [V art. 272-21, p. 61 ; F04 R13, § 6]. Aucun impôt différé (hypothèse de l'énoncé).
- **Méthode du cours de clôture (0,5).** Elle convient à une entité autonome [V art. 272-17] : tous les actifs, y compris les agencements, au cours de clôture (194 400 € au lieu de 187 200 €), tous les produits et charges, dotations comprises, au cours moyen (résultat de 318 000 € au lieu de 319 200 €), capitaux propres d'origine au cours historique ; l'écart, plus élevé (56 000 €), porterait alors sur tout l'actif net, et non sur la seule position monétaire. Elle traiterait HELVÉPRAL comme une société exposée au franc pour l'ensemble de son patrimoine, ce qu'elle n'est pas.

**Réponses tolérées** : écart présenté en résultat, si le candidat expose cette pratique **et** signale que le manuel et le règlement le placent en capitaux propres (0,25 non attribué) ; comparaison sans chiffres.

**Erreurs fréquentes** : retenir le cours de clôture au motif que la filiale est étrangère ; convertir les agencements au cours de clôture ou la dotation au cours moyen ; partager l'écart avec des minoritaires inexistants (`JUR-G01`).

**Références** : ANC 2020-01, art. 272-15 (IR3, IR4), 272-16, 272-17, 272-18, 272-21 [V p. 59-61] ; F04 R13, § 6, § 25.

---

### 1.9 Entrée de DOUVÉLINE (5 pts)

#### a. Actif net réévalué, écart d'acquisition et minoritaires (2,5 pts)

| | Montant |
|---|---:|
| Capital | 1 000 000 |
| Réserves (dont résultat de 2025) | 2 200 000 |
| **Capitaux propres au 01/01/2026** | **3 200 000** |
| Écart d'évaluation du bâtiment (1 500 000 – 1 100 000) | + 400 000 |
| Impôt différé passif (400 000 × 25 %) | – 100 000 |
| **Actif net réévalué au 01/01/2026 (1)** | **3 500 000** |
| Coût d'acquisition (prix ; aucun frais) *(0,25)* | 1 920 000 |
| Quote-part acquise (48 % × 3 500 000) | 1 680 000 |
| **Écart d'acquisition (0,75)** | **240 000** |
| **Intérêts minoritaires à l'entrée (52 % × 3 500 000) (0,5)** | **1 820 000** |

- Coût d'acquisition : rémunération remise au vendeur, augmentée des coûts directement imputables nets d'impôt [V art. 231-2, p. 20 ; F05 § 1.1] ; les honoraires ont été supportés par le cédant.
- Les actifs et passifs identifiables sont évalués **en totalité** à leur valeur d'entrée, impôts différés compris, même si PRALVEYS n'en acquiert que 48 % [V art. 231-7, 232-1, 272-13, p. 21-24, 59 ; F05 § 1.2] ; l'écart d'acquisition ne porte que sur la part de l'acquéreur [V art. 231-9, p. 22 ; F05 § 1.3] et les droits des minoritaires sont calculés sur l'actif net réévalué [V art. 232-1] : ils ne reçoivent aucune part de l'écart d'acquisition.

#### b. Amortissements et écritures (2,5 pts)

- **Écart d'acquisition (0,75).** Sa durée d'utilisation résulte d'une analyse documentée ; limitée, elle conduit à un amortissement linéaire sur cette durée [V art. 231-11 et IR3, p. 23 ; F05 § 1.3]. Les contrats-cadres avec les principales marques clientes expirent fin 2035 : durée **limitée à dix ans**, estimée de manière fiable. Dotation de 2026 : 240 000 / 10 = **24 000 €**, au **groupe seul** (l'écart ne porte que sur sa part), sans impôt différé (manuel ; écart positif non déductible [V art. 272-10, p. 58]), sur la ligne des dotations aux amortissements des écarts d'acquisition du résultat d'exploitation [V art. 281-2, p. 67].
- **Écart d'évaluation.** 400 000 / 20 = 20 000 € d'amortissement ; impôt différé repris 5 000 € ; incidence nette – 15 000 €, imputée à DOUVÉLINE et donc partagée : groupe 48 % (– 7 200 €), minoritaires 52 % (– 7 800 €).

**Écritures (1,75)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2131 Bâtiments (1 500 000 – 1 100 000) | 400 000 | |
| RST.DOUVELINE Résultat DOUVÉLINE (20 000 × 75 %) | 15 000 | |
| 2813 Amortissements des constructions (400 000 / 20) | | 20 000 |
| IDP Impôt différé passif (380 000 × 25 %) | | 95 000 |
| RSV.DOUVELINE Réserves DOUVÉLINE, à la date d'acquisition (400 000 × 75 %) | | 300 000 |
| *C3 – Écart d'évaluation du bâtiment (bilan), 0,5* | **415 000** | **415 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 20 000 | |
| CH_ID Produit d'impôt différé (20 000 × 25 %) | | 5 000 |
| RES_CR Résultat | | 15 000 |
| *C3R – Amortissement de l'écart d'évaluation (compte de résultat), 0,5* | **20 000** | **20 000** |
| RST_G Résultat consolidé – part du groupe | 24 000 | |
| AMO_EA Amortissements de l'écart d'acquisition de DOUVÉLINE | | 24 000 |
| *C4 – Amortissement de l'écart d'acquisition (bilan), 0,5* | **24 000** | **24 000** |
| DOT_EA Dotations aux amortissements des écarts d'acquisition | 24 000 | |
| RES_CR Résultat | | 24 000 |
| *C4R – Amortissement de l'écart d'acquisition (compte de résultat), 0,25* | **24 000** | **24 000** |

L'écart d'acquisition lui-même est inscrit par l'élimination des titres (C11, question 1.11 b).

**Réponses tolérées** : écart d'évaluation constaté à l'entrée par une écriture distincte de son amortissement ; amortissement de l'écart d'acquisition intégré à l'écriture d'élimination des titres.

**Erreurs fréquentes** : calculer l'écart sur les capitaux propres comptables (1 920 000 – 48 % × 3 200 000 = 384 000 €) ; ne réévaluer le bâtiment qu'à 48 % ; oublier l'impôt différé ; attribuer aux minoritaires une part de l'écart d'acquisition ou de son amortissement (`JUR-G02`, `JUR-G04`).

**Références** : ANC 2020-01, art. 211-10, 231-2, 231-7, 231-9, 231-11, 232-1, 272-10, 272-13, 281-2 [V p. 16-24, 58-59, 67] ; F05 § 1.1 à § 1.3.

---

### 1.10 Opérations internes (4 pts)

**Marge sur les coques en stock (calcul et imputation 0,75 ; écritures 0,75).** Marge comprise dans le stock de DOUVÉLINE : 120 000 × 25 % = **30 000 €** ; impôt différé actif 7 500 € ; incidence nette – 22 500 €. Elle est éliminée à 100 % puis imputée à la société qui l'a réalisée, INJÉLIA, détenue à 100 % : elle revient **au groupe seul**, alors même que le stock est chez DOUVÉLINE, détenue à 48 % [V art. 251-2, p. 45 ; F04 R14]. Aucun stock interne au 01/01/2026.

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.INJELIA Résultat INJÉLIA (30 000 × 75 %) | 22 500 | |
| IDA Impôt différé actif (30 000 × 25 %) | 7 500 | |
| 31 Matières premières – coques en stock chez DOUVÉLINE | | 30 000 |
| *C5 – Élimination de la marge en stock (bilan), 0,5* | **30 000** | **30 000** |
| 6031 Variation des stocks de matières premières (DOUVÉLINE) | 30 000 | |
| CH_ID Produit d'impôt différé | | 7 500 |
| RES_CR Résultat | | 22 500 |
| *C5R – Élimination de la marge en stock (compte de résultat), 0,25* | **30 000** | **30 000** |

**Ventes internes (0,5).** Sans incidence sur le résultat, éliminées en totalité [V art. 251-1, p. 45] : coques d'INJÉLIA à DOUVÉLINE (840 000 €) et articles de PRALVEYS à HELVÉPRAL (5 088 000 €, égaux aux achats convertis au cours moyen).

| Compte | Débit | Crédit |
|---|---:|---:|
| 701 Ventes de produits finis (INJÉLIA) | 840 000 | |
| 701 Ventes de produits finis (PRALVEYS) | 5 088 000 | |
| 601 Achats stockés – matières premières (DOUVÉLINE) | | 840 000 |
| 607 Achats de marchandises (HELVÉPRAL) | | 5 088 000 |
| *C6R – Élimination des ventes internes (compte de résultat)* | **5 928 000** | **5 928 000** |

**Créances, dettes et prêt (0,5) ; intérêts (0,25).**

| Compte | Débit | Crédit |
|---|---:|---:|
| 401.DOUVELINE Fournisseurs – dette envers INJÉLIA | 96 000 | |
| 171.DOUVELINE Dettes rattachées à des participations – groupe | 500 000 | |
| 411.INJELIA Clients – créance sur DOUVÉLINE | | 96 000 |
| 2671.PRALVEYS Créances rattachées à des participations – groupe | | 500 000 |
| *C7 – Élimination des réciproques et du prêt (bilan)* | **596 000** | **596 000** |
| 7617 Revenus des créances rattachées à des participations (PRALVEYS) | 15 000 | |
| 66117 Intérêts des dettes rattachées à des participations (DOUVÉLINE) | | 15 000 |
| *C7R – Élimination des intérêts (500 000 × 3 %) (compte de résultat)* | **15 000** | **15 000** |

Les intérêts, éliminés poste par poste, ne modifient ni le résultat consolidé ni son partage : les minoritaires de DOUVÉLINE supportent leur part d'une charge payée au groupe.

**Dividendes (analyse 0,5 ; écritures 0,75).** Les dividendes reçus des sociétés consolidées sont éliminés du résultat de PRALVEYS et reclassés en réserves [V art. 251-2, 262-3, p. 45, 49 ; F04 R14] : INJÉLIA 300 000 €, DOUVÉLINE 48 000 €, ROTÉLIA 18 000 €, soit **366 000 €**. Le dividende de ROTÉLIA est remplacé par la quote-part de son résultat (question 1.11 c) ; celui de DOUVÉLINE, prélevé sur le résultat de 2025, rémunère des réserves acquises : il compense la diminution correspondante des réserves de DOUVÉLINE revenant au groupe (question 1.11 b). Les 52 000 € versés aux minoritaires de DOUVÉLINE diminuent leurs droits.

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.PRALVEYS Résultat PRALVEYS (300 000 + 48 000 + 18 000) | 366 000 | |
| RSV.PRALVEYS Réserves PRALVEYS | | 366 000 |
| *C8 – Élimination des dividendes internes (bilan), 0,5* | **366 000** | **366 000** |
| 7611 Revenus des titres de participation | 366 000 | |
| RES_CR Résultat | | 366 000 |
| *C8R – Élimination des dividendes internes (compte de résultat), 0,25* | **366 000** | **366 000** |

**Réponses tolérées** : marge éliminée par le compte 603 ; créances et dettes, prêt et intérêts éliminés dans une seule écriture par couple de sociétés.

**Erreurs fréquentes** : partager la marge entre le groupe (48 %) et les minoritaires de DOUVÉLINE, ou l'éliminer à 48 % ; oublier les ventes à HELVÉPRAL ; laisser le dividende de ROTÉLIA dans le résultat (compté deux fois avec la quote-part) ; éliminer les 100 000 € de dividende de DOUVÉLINE (`JUR-G01`, `JUR-F04`).

**Références** : ANC 2020-01, art. 251-1, 251-2, 262-3 [V p. 45, 49] ; F04 R14.

---

### 1.11 Partage et capitaux propres consolidés (7,5 pts)

#### a. PRALVEYS, INJÉLIA et HELVÉPRAL (2 pts)

**PRALVEYS retraitée (0,5)**

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 9 400 000 | 2 100 000 |
| C8 Dividendes reçus d'INJÉLIA, de DOUVÉLINE et de ROTÉLIA | + 366 000 | – 366 000 |
| **PRALVEYS retraitée** | **9 766 000** | **1 734 000** |

Le capital de PRALVEYS (3 000 000 €) est le capital consolidé ; l'élimination des ventes et des intérêts internes (C6R, C7R) est sans incidence sur son résultat.

**INJÉLIA (0,5)** : réserves retraitées 4 200 000 + 180 000 (C1) + 67 500 (C2) = **4 447 500 €** ; résultat retraité 900 000 – 45 000 (C1) + 112 500 (C2) – 22 500 (C5) = **945 000 €**, entièrement au groupe ; réserves du groupe : 1 000 000 + 4 447 500 – 1 000 000 (titres) = 4 447 500 €.

**HELVÉPRAL (0,5)** : capitaux propres convertis : capital 520 000 €, réserves 618 000 €, écart de conversion 47 600 €, résultat 319 200 € ; après élimination des titres (520 000 €), le groupe retient 618 000 € de réserves, 47 600 € d'écart de conversion et 319 200 € de résultat.

**Écritures (0,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.INJELIA Capital INJÉLIA | 1 000 000 | |
| RSV.INJELIA Réserves INJÉLIA retraitées | 4 447 500 | |
| RST.INJELIA Résultat INJÉLIA retraité | 945 000 | |
| 261.PRALVEYS Titres de participation INJÉLIA | | 1 000 000 |
| RSV_G Réserves consolidées – part du groupe | | 4 447 500 |
| RST_G Résultat consolidé – part du groupe | | 945 000 |
| *C9 – Élimination des titres INJÉLIA (bilan)* | **6 392 500** | **6 392 500** |
| CAP_ELIM.HELVEPRAL Capital HELVÉPRAL (500 000 CHF × 1,04) | 520 000 | |
| RSV.HELVEPRAL Réserves HELVÉPRAL (contrevaleur historique) | 618 000 | |
| RST.HELVEPRAL Résultat HELVÉPRAL converti | 319 200 | |
| ECV.HELVEPRAL Écart de conversion d'HELVÉPRAL | 47 600 | |
| 261.PRALVEYS Titres de participation HELVÉPRAL | | 520 000 |
| RSV_G Réserves consolidées – part du groupe | | 618 000 |
| RST_G Résultat consolidé – part du groupe | | 319 200 |
| ECV_G Écarts de conversion – part du groupe | | 47 600 |
| *C10 – Élimination des titres HELVÉPRAL (bilan)* | **1 504 800** | **1 504 800** |

#### b. Partage de DOUVÉLINE (2 pts)

**Capitaux propres retraités au 31/12/2026** : réserves 2 100 000 + 300 000 (C3) = 2 400 000 € ; avec le capital, **3 400 000 €** (actif net réévalué d'entrée 3 500 000 € diminué du dividende de 100 000 €) ; résultat retraité 500 000 – 15 000 (C3) = **485 000 €**.

**Partage (0,75)**

| | Total | Groupe 48 % | Minoritaires 52 % |
|---|---:|---:|---:|
| Capital et réserves retraités | 3 400 000 | 1 632 000 | 1 768 000 |
| Élimination des titres | | – 1 920 000 | |
| Écart d'acquisition | | + 240 000 | |
| **Réserves** | | **– 48 000** | **1 768 000** |
| **Résultat retraité** | 485 000 | **232 800** | **252 200** |

Contribution de DOUVÉLINE au résultat du groupe après amortissement de l'écart d'acquisition : 232 800 – 24 000 = **208 800 €**. Intérêts minoritaires au 31/12/2026 : 1 768 000 + 252 200 = **2 020 200 €** (1 820 000 € à l'entrée – 52 000 € de dividende + 252 200 € de résultat).

**Réserves du groupe (0,75).** DOUVÉLINE ayant été acquise le 01/01/2026, le groupe ne peut retenir aucune réserve accumulée avant cette date. Les – 48 000 € correspondent au dividende de 2026 prélevé sur le résultat de 2025, donc sur des réserves acquises : la part du groupe dans les capitaux propres a diminué de 48 % × 100 000 €. Ce montant se retrouve dans les réserves de PRALVEYS, où le dividende reçu a été reclassé (C8) : au total, l'entrée de DOUVÉLINE n'apporte **aucune réserve** au groupe (– 48 000 + 48 000 = 0), ce qui est attendu pour une société entrée dans l'exercice.

**Écriture (0,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.DOUVELINE Capital DOUVÉLINE | 1 000 000 | |
| RSV.DOUVELINE Réserves DOUVÉLINE retraitées | 2 400 000 | |
| RST.DOUVELINE Résultat DOUVÉLINE retraité | 485 000 | |
| EA Écart d'acquisition de DOUVÉLINE | 240 000 | |
| RSV_G Réserves consolidées – part du groupe | 48 000 | |
| 261.PRALVEYS Titres de participation DOUVÉLINE | | 1 920 000 |
| RSV_M Intérêts minoritaires – capital et réserves (52 % × 3 400 000) | | 1 768 000 |
| RST_G Résultat consolidé – part du groupe (48 % × 485 000) | | 232 800 |
| RST_M Intérêts minoritaires – résultat (52 % × 485 000) | | 252 200 |
| *C11 – Élimination des titres DOUVÉLINE et partage (bilan)* | **4 173 000** | **4 173 000** |

#### c. Mise en équivalence de ROTÉLIA (1,5 pt)

- **Écart d'acquisition** (2021) : 600 000 – 30 % × 1 600 000 = **120 000 €**, amorti sur dix ans (12 000 € par an) : 72 000 € amortis au 31/12/2026, dont 12 000 € en 2026 ; valeur nette **48 000 €**, présentée parmi les écarts d'acquisition, non dans les titres mis en équivalence [V art. 262-2, 262-3, p. 49 ; F03 § 30.2].
- **Titres mis en équivalence** : 30 % × 2 400 000 = **720 000 €** (participation totale au bilan, écart compris : 768 000 €).
- **Quote-part de résultat** : 30 % × 300 000 – 12 000 = **78 000 €**, sur la ligne « résultat net lié aux entités mises en équivalence », qui comprend l'amortissement de l'écart [V art. 262-3 ; F14 § 1.3].
- **Réserves du groupe** : 30 % × (2 100 000 – 1 600 000) – 5 × 12 000 = **90 000 €** (soit 720 000 + 48 000 – 600 000 – 78 000) *(1 pour ces quatre montants)*.

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence (30 % × 2 400 000) | 720 000 | |
| EA Écart d'acquisition de ROTÉLIA | 120 000 | |
| AMO_EA Amortissements de l'écart d'acquisition (12 000 × 6) | | 72 000 |
| 261.PRALVEYS Titres de participation ROTÉLIA | | 600 000 |
| RSV_G Réserves consolidées – part du groupe | | 90 000 |
| RST_G Résultat consolidé – part du groupe | | 78 000 |
| *C12 – Mise en équivalence de ROTÉLIA (bilan), 0,25* | **840 000** | **840 000** |
| RES_CR Résultat | 78 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence | | 78 000 |
| *C12R – Quote-part de résultat de ROTÉLIA (compte de résultat), 0,25* | **78 000** | **78 000** |

#### d. Capitaux propres consolidés au 31/12/2026 (2 pts)

| | Réserves | Résultat | Écarts de conversion | Minoritaires (réserves + résultat) |
|---|---:|---:|---:|---:|
| PRALVEYS retraitée | 9 766 000 | 1 734 000 | | |
| INJÉLIA | 4 447 500 | 945 000 | | |
| DOUVÉLINE (après écart d'acquisition) | – 48 000 | 232 800 | | 1 768 000 + 252 200 |
| Amortissement de l'écart d'acquisition de DOUVÉLINE | | – 24 000 | | |
| HELVÉPRAL | 618 000 | 319 200 | 47 600 | |
| ROTÉLIA (écart d'acquisition compris) | 90 000 | 78 000 | | |
| **Total** | **14 873 500** *(0,5)* | **3 285 000** *(0,5)* | **47 600** *(0,25)* | **2 020 200** *(0,5)* |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital | 3 000 000 |
| Réserves consolidées | 14 873 500 |
| Résultat net part du groupe | 3 285 000 |
| Écarts de conversion | 47 600 |
| **Capitaux propres part du groupe** | **21 206 100** |
| **Intérêts minoritaires** (dont résultat 252 200) | **2 020 200** |
| Capitaux propres de l'ensemble | 23 226 300 |
| **Résultat net de l'ensemble consolidé** (3 285 000 + 252 200) *(0,25)* | **3 537 200** |

Contrôle par l'actif net : capitaux propres individuels (14 500 000 + 6 280 000 + 3 600 000) + capitaux propres convertis d'HELVÉPRAL 1 504 800 – impôt différé sur les dérogatoires 45 000 + marge nette du contrat 180 000 + écart d'évaluation net 285 000 – marge interne nette 22 500 – titres éliminés 4 040 000 + titres mis en équivalence 720 000 + écarts d'acquisition nets (216 000 + 48 000) = **23 226 300 €**.

**Réponses tolérées** : écart d'acquisition de ROTÉLIA compris dans la valeur d'équivalence (768 000 €), à condition de le signaler ; dividende de DOUVÉLINE présenté en déduction des réserves de DOUVÉLINE plutôt que dans celles de PRALVEYS, si le total des réserves est juste.

**Erreurs fréquentes** : partager le résultat de DOUVÉLINE avant retraitement ou attribuer aux minoritaires une part de l'amortissement de l'écart d'acquisition ; oublier le dividende versé aux minoritaires dans leurs réserves ; inclure l'écart de conversion dans les réserves ; présenter les intérêts minoritaires dans les capitaux propres part du groupe ; mettre ROTÉLIA en équivalence sans amortir l'écart (`JUR-G03`, `JUR-G04`).

**Références** : ANC 2020-01, art. 221-2, 232-1, 262-2, 262-3, 272-21, 281-1 [V p. 18, 24, 49, 61, 66] ; F03 § 30.2 ; F05 § 3, § 4 ; F14 § 1.2.

---

### 1.12 Tableau des flux de trésorerie (6 pts)

#### a. Tableau de 2026 (4,5 pts)

Modèle à partir du résultat net des entités intégrées [V art. 282-43, p. 92 ; F14 § 1.5, § 16].

| Flux de trésorerie liés à l'activité | Calcul | Montant |
|---|---|---:|
| Résultat net des entités intégrées *(0,5)* | 3 537 200 – quote-part de ROTÉLIA 78 000 | 3 459 200 |
| Dotations aux amortissements, dépréciations et provisions *(0,5)* | 2 540 000 + écart d'évaluation 20 000 + écart d'acquisition de DOUVÉLINE 24 000 | 2 584 000 |
| Variation des impôts différés *(0,5)* | charge nette : contrat + 37 500 ; dérogatoires – 15 000 ; écart d'évaluation – 5 000 ; marge – 7 500 | 10 000 |
| **Marge brute d'autofinancement des entités intégrées** | | **6 053 200** |
| Dividendes reçus des entités mises en équivalence *(0,5 avec la ligne précédente)* | ROTÉLIA | 18 000 |
| Variation du besoin en fonds de roulement *(0,75)* | – 1 180 000 – hausse des factures à établir du contrat (960 000 – 360 000) | – 1 780 000 |
| **Flux net de trésorerie généré par l'activité** | | **4 291 200** |
| **Flux liés aux opérations d'investissement** | | |
| Acquisitions d'immobilisations | | – 2 650 000 |
| Acquisition de DOUVÉLINE, nette de la trésorerie acquise *(0,75)* | – 1 920 000 + 380 000 | – 1 540 000 |
| **Flux net lié aux opérations d'investissement** | | **– 4 190 000** |
| **Flux liés aux opérations de financement** *(0,5)* | | |
| Dividendes versés aux associés de PRALVEYS | | – 900 000 |
| Dividendes versés aux minoritaires des sociétés intégrées | DOUVÉLINE : 100 000 – 48 000 | – 52 000 |
| Émissions d'emprunts | | 1 200 000 |
| Remboursements d'emprunts | | – 980 000 |
| **Flux net lié aux opérations de financement** | | **– 732 000** |
| **Variation de trésorerie** *(0,5 pour ces quatre lignes)* | | **– 630 800** |
| Trésorerie d'ouverture | | 3 420 000 |
| Incidence des variations de cours des devises | | + 9 000 |
| Trésorerie de clôture | 3 420 000 – 630 800 + 9 000 | 2 798 200 |

- La quote-part de résultat de ROTÉLIA n'est pas un flux : le modèle part du résultat des **entités intégrées** et retient le **dividende reçu** (18 000 €), en activité. Les dividendes reçus par PRALVEYS d'INJÉLIA et de DOUVÉLINE, le prêt à DOUVÉLINE et ses intérêts sont des flux internes, absents du tableau ; seule la part du dividende de DOUVÉLINE versée aux minoritaires (52 000 €) est un flux du groupe.
- L'amortissement de l'écart d'acquisition de DOUVÉLINE figure avec les dotations, comme le prévoit le modèle pour les entités intégrées [V art. 282-43, note (1)] ; celui de ROTÉLIA est déjà compris dans la quote-part.
- La ligne des acquisitions de filiales, nette de la trésorerie acquise, porte le prix payé diminué de la trésorerie de DOUVÉLINE au 01/01/2026 [V art. 282-43, note (3) ; F14 § 1.5, § 16] : les actifs et passifs de DOUVÉLINE entrent dans le bilan consolidé sans autre décaissement.
- La trésorerie de clôture retrouve le montant cité par Mme CHAZALON : le tableau est cohérent.

#### b. Pourquoi la trésorerie baisse alors que le résultat progresse (1,5 pt)

Le résultat de l'ensemble consolidé passe de 2 640 000 € à 3 537 200 €, et la marge brute d'autofinancement atteint 6 053 200 € ; la trésorerie baisse pourtant de 621 800 € (– 630 800 € de flux, + 9 000 € d'effet des cours) *(0,5)* :
- **le contrat de moules** contribue au résultat pour 150 000 € avant impôt (112 500 € nets), mais n'a rien encaissé : sa créance augmente de 600 000 €, alors que ses coûts de 2026 (450 000 €) sont des charges décaissables, dont le règlement relève du besoin en fonds de roulement hors contrat ; son incidence sur la trésorerie est donc de **– 450 000 €** (150 000 – 600 000) ; l'impôt différé de 37 500 € n'est pas décaissé *(0,5)* ;
- **l'acquisition de DOUVÉLINE** a coûté 1 540 000 € nets de trésorerie, sans charge ; les investissements (2 650 000 €) dépassent les dotations (2 584 000 €) ; le besoin en fonds de roulement hors contrat augmente de 1 180 000 € ; les dividendes (952 000 €) ne sont pas des charges, et les emprunts nets n'apportent que 220 000 € *(0,5)*.

C'est l'illustration de la comptabilité d'engagement (question 1.2) : le résultat rattache les produits et les charges à 2026, le tableau des flux montre quand l'argent entre et sort. La baisse n'est pas un signe de perte : elle traduit des investissements, une acquisition et un contrat dont le prix sera encaissé en 2027.

**Réponses tolérées** : point de départ sur le résultat de l'ensemble consolidé (3 537 200 €) avec une ligne de déduction de la quote-part de ROTÉLIA ; impôts différés présentés sur une ligne « autres retraitements » ; variation de trésorerie présentée après l'incidence des cours (– 621 800 €), si la trésorerie de clôture est juste.

**Erreurs fréquentes** : porter en investissement le prix total de 1 920 000 € et ignorer la trésorerie acquise ; garder les dividendes internes ou la quote-part de ROTÉLIA comme flux ; oublier la créance du contrat dans le besoin en fonds de roulement ; classer les dividendes versés aux minoritaires en activité (`JUR-F02`, `JUR-F07`).

**Références** : ANC 2020-01, art. 282-41, 282-42, 282-43 et ses notes [V p. 90-92] ; IAS 1 § 27 [V] ; F03 § 23.2 ; F14 § 1.5, § 16.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption et renonciation ; réunion préalable de toutes les actions ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2,5 |
| 2.2 Régime de faveur : conditions, PARQUELLE, engagements de LIGNAREL, impôt latent, mali, Mme ARSONNAZ | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2 |
| 2.3 Contrôle, sens, base d'évaluation ; hypothèse d'un contrôle distinct | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.4 Valeurs d'échange, parité, actions à rémunérer et à émettre, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2 |
| 2.5 Soulte, plafond légal, équité | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.6 Actif net apporté, composition, quotes-parts, prime ; rapprochement avec la valeur de PARQUELLE | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2 |
| 2.7 a) Mali | `1.2.e` Calculer et analyser le boni ou mali de fusion | 1 |
| 2.7 b) Mali technique et vrai mali | `1.2.e` | 1,5 |
| 2.7 c) Affectation au prorata | `1.2.e` | 1,25 |
| 2.7 d) Origine du mali, traitement de ses deux composantes | `1.2.e` | 0,75 |
| 2.8 a) LIGNAREL : capital, prime, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 1,75 |
| 2.8 b) PARQUELLE : transmission, droits et règlement | `1.3.a` | 1,25 |
| 2.9 Vrai mali et annulation des actions PARQUELLE | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.10 Frais ; suivi du mali technique au 31/12/2027 | `1.3.c` Passer les écritures complémentaires | 1,5 |
| 2.11 Note à M. TALLOBRE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1,5 |
| **Total** | | **25** |

---

### 2.1 L'opération proposée et la réunion préalable de toutes les actions (2,5 pts)

- *Fusion-absorption (0,75 pt).* LIGNAREL, société existante, reçoit tout le patrimoine de PARQUELLE [V C. com. L. 236-1, al. 1, F01 § 1]. PARQUELLE est dissoute sans liquidation ; son actif et son passif passent à LIGNAREL à titre universel, dans l'état où ils se trouvent le 1er juin 2027 [V C. com. L. 236-3, I, F01 § 1] : l'usine de Retournac, le matériel, les stocks de chêne et de parquets, les créances, la trésorerie, l'emprunt et les autres dettes sont transmis en bloc, sans être cédés un à un. Les associés de PARQUELLE deviennent, dans les conditions du traité, associés de LIGNAREL [V L. 236-3, I].
- *Renonciation et émission limitée (0,5 pt).* LIGNAREL ne peut pas recevoir ses propres actions en échange des 7 500 actions PARQUELLE qu'elle détient : ces actions ne sont pas échangées [V L. 236-3, II, 1°, F01 § 5.1] et seront annulées. Seules les 2 500 actions de Mme ARSONNAZ sont rémunérées, par 1 750 actions nouvelles (2.4) : l'augmentation de capital (175 000 €) ne rémunère que les 25 % de l'apport qui reviennent à Mme ARSONNAZ (fusion-renonciation).
- *Réunion sans augmentation de capital (0,75 pt).* Une société ne peut réunir le patrimoine de sa filiale sans émettre d'actions que si elle en détient **la totalité** : soit par la dissolution de la filiale dont toutes les actions sont réunies dans sa main, qui entraîne la transmission universelle du patrimoine à l'associé unique sans liquidation [V C. civ. art. 1844-5, F02 § 1 ; PCG art. 760-1 à 760-3, F01 § 1 et § 2.4], soit par une fusion simplifiée, réservée à l'absorbante qui détient en permanence toutes les actions de l'absorbée [V C. com. L. 236-11, F01 § 1]. LIGNAREL ne détient que 75 % du capital : tant que Mme ARSONNAZ reste associée, ses droits doivent être rémunérés, et la seule voie est la fusion avec émission d'actions.
- *Alternative (0,25 pt).* Pour éviter toute émission, LIGNAREL devrait d'abord racheter les 2 500 actions de Mme ARSONNAZ, qui quitterait alors le capital, contrairement à son souhait de rester associée de l'entreprise qu'elle a fondée. À titre d'illustration, au prix de la valeur retenue par le traité (2 500 × 230 = 575 000 €, prix qui resterait à négocier), le rachat dépasserait les 480 000 € de disponibilités de LIGNAREL (annexe 2.5).
- *Texte comptable (0,25 pt).* L'opération est enregistrée dans les comptes individuels des deux sociétés selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié) [V art. 710-1 et 710-2, F01 § 1]. Les aspects juridiques du traité (calendrier, décisions des associés) sont hors de la mission : aucun avis n'est attendu.

---

### 2.2 Régime fiscal de faveur (2 pts)

- *Conditions (0,5 pt).* Les deux sociétés sont passibles de l'IS [V CGI art. 210 C-1, F02 § 1]. PARQUELLE transmet tout son patrimoine, lors de sa dissolution sans liquidation, à une société préexistante, contre des actions de celle-ci et une **soulte qui ne dépasse pas 10 % de la valeur nominale des actions attribuées** (15 000 € pour un plafond de 17 500 €, voir 2.5) [V CGI art. 210-0 A, I, 1° a, F02 § 1] ; la renonciation de LIGNAREL à recevoir ses propres actions ne la fait pas sortir de la définition fiscale de la fusion [V même art., I, 3°]. Le motif économique (mise en commun des achats de chêne, du séchage et de la force de vente) écarte la présomption de fraude ou d'évasion fiscales [V même art., III].
- *PARQUELLE et engagements de LIGNAREL (0,5 pt).* Les plus-values latentes sur le terrain (160 000 €) et sur la construction (240 000 €) **ne sont pas imposées** chez PARQUELLE [V CGI art. 210 A-1, F02 § 2] ; son résultat du 1er janvier au 31 mai 2027 est imposé immédiatement, l'impôt figurant déjà dans ses dettes (annexe 2.3) [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] ; elle n'a ni provision à reprendre ni déficit à transférer. Engagements de LIGNAREL appliqués aux deux biens [V CGI art. 210 A-3, F02 § 4] :
  - **terrain** (non amortissable) : plus-value d'une cession future calculée d'après sa valeur fiscale chez PARQUELLE, 140 000 € [V 210 A-3 c] ;
  - **construction** (amortissable) : à la valeur comptable, aucune plus-value n'est constatée ; LIGNAREL poursuit les amortissements sur les valeurs de PARQUELLE (900 000 € bruts, 495 000 € amortis) : il n'y a rien à réintégrer [V F02 § 2 ter, F01 § 3.2].
- *Impôt latent (0,25 pt).* Les valeurs fiscales de PARQUELLE étant conservées, les 400 000 € de plus-values latentes restent imposables chez LIGNAREL : à la cession des biens (terrain) ou par des amortissements calculés sur les anciennes valeurs, inférieurs à ceux qu'autoriserait la valeur réelle (construction). Un acquéreur en tiendrait compte : la valeur de PARQUELLE et le mali technique se calculent sous déduction d'un impôt latent de 25 % (100 000 €) [V F01 § 5.3, F02 § 2 ter].
- *Mali (0,5 pt).* Le **mali technique** (225 000 €, 2.7) ne peut donner lieu à aucune déduction ultérieure : son amortissement de 2027 (8 750 €, 2.10), une dépréciation ou sa sortie avec le terrain seront réintégrés extra-comptablement [V CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 130, F02 § 2 ter]. Le **vrai mali** (225 000 €) porte sur des titres de participation détenus depuis plus de deux ans (2022) : c'est en principe une **moins-value à long terme**, qui ne s'impute que sur des plus-values à long terme de la même catégorie [V BOI-IS-FUS-10-50-20 § 50 ; CGI art. 219, I-a quinquies, F02 § 2 ter] ; LIGNAREL n'en réalisant aucune en 2027 (annexe 2.7), la charge est réintégrée, sans économie d'impôt.
- *Mme ARSONNAZ (0,25 pt).* L'échange de ses actions n'est pas imposé au titre de l'année de l'échange [V CGI art. 150-0 B, al. 1, F02 § 2 quater] ; la soulte n'excédant pas 10 % du nominal des titres reçus (15 000 € ≤ 17 500 €), ce traitement est maintenu, mais la plus-value est **imposée à concurrence de la soulte** [V même art., al. 3] : sa plus-value, 2 500 × (230 – 100) = 325 000 €, dépassant la soulte, **15 000 €** sont imposables en 2027.

---

### 2.3 Contrôle, sens et base d'évaluation (2 pts)

- *Contrôle commun (0,75 pt).* LIGNAREL détient 75 % du capital et des voix de PARQUELLE, sans droit particulier ni pacte au profit de Mme ARSONNAZ : elle contrôle PARQUELLE de manière exclusive [V PCG art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. L'une des sociétés participantes contrôlant l'autre avant l'opération, celle-ci est réalisée **sous contrôle commun** [V art. 741-1, F01 § 2.1, annexe 2.6].
- *Sens (0,5 pt).* L'actionnaire principal de PARQUELLE, LIGNAREL, l'absorbe ; la famille TALLOBRE garde 94,49 % du capital de LIGNAREL (2.4) et Mme ARSONNAZ, avec 5,51 %, ne prend aucun contrôle : l'opération est **à l'endroit**, la cible est PARQUELLE et l'initiatrice LIGNAREL [V art. 742-1, F01 § 2.2]. Sous contrôle commun, le sens est sans incidence sur la base d'évaluation.
- *Base d'évaluation (0,25 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable** [V art. 743-1, cas (1), F01 § 2.3] : LIGNAREL reprend chaque actif et chaque passif pour sa valeur dans les comptes de PARQUELLE [V art. 744-2, F01 § 3.2]. Les valeurs réelles ne servent qu'à la parité (2.4) et au mali technique (2.7).
- *Sous contrôle distinct (0,5 pt).* Une fusion à l'endroit serait traitée comme une prise de contrôle : apports à la **valeur réelle** (2 300 000 €) [V art. 743-1, cas (4)], avec le terrain pour 300 000 € et la construction pour 645 000 € sans reprise des amortissements de PARQUELLE, et une **provision pour impôts** de 100 000 € (1523) pour l'impôt différé passif [V art. 744-1, F01 § 3.1 et § 3.3] ; aucun fonds commercial (annexe 2.4). Les apports non rémunérés (75 % × 2 300 000 = 1 725 000 €) comprendraient déjà les plus-values : l'écart de 225 000 € avec les titres (1 950 000 €) serait en totalité un vrai mali, sans mali technique [V F01 § 5.3, mali d'une fusion évaluée à la valeur réelle].

---

### 2.4 Parité, actions émises et répartition du capital (2 pts)

- *Valeurs unitaires et parité exacte (0,75 pt).* LIGNAREL : 9 600 000 / 30 000 = **320 €** ; PARQUELLE : 2 300 000 / 10 000 = **230 €**. Parité exacte : 230 / 320 = **23 / 32**, soit 0,71875 action LIGNAREL par action PARQUELLE [V méthode du corrigé du sujet zéro, F01 § 4]. La parité se calcule sur les valeurs fournies, bien que les apports soient comptabilisés à la valeur comptable [V PCG art. 740-1, F01 § 1]. Le traité retient 7 pour 10 (0,7), un peu moins, compensé par une soulte.
- *Actions à rémunérer et à émettre (0,75 pt).* LIGNAREL renonçant pour ses 7 500 actions, **2 500** actions PARQUELLE sont à rémunérer, soit 250 lots de 10. Actions LIGNAREL à émettre : 2 500 × 7 / 10 = **1 750 actions** ; augmentation de capital : 1 750 × 100 = **175 000 €**, capital porté à 3 175 000 € [F01 § 4 et § 5.1].
- *Répartition du capital (0,5 pt).*

| Associé | Actions | Part du capital et des voix |
|---|---:|---:|
| Famille TALLOBRE | 30 000 | **94,49 %** |
| Mme ARSONNAZ | 1 750 | **5,51 %** |
| **Total** | **31 750** | **100 %** |

---

### 2.5 Soulte, plafond légal et équité (2 pts)

- *Montant (0,5 pt).* Par lot de 10 actions PARQUELLE : 10 × 230 – 7 × 320 = 2 300 – 2 240 = **60 €**, soit **6 € par action** PARQUELLE ; au total : 2 500 × 6 = **15 000 €**, versés à Mme ARSONNAZ.
- *Contrainte légale (0,5 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 1 750 × 100 = **17 500 €**. 15 000 € ≤ 17 500 € : la soulte est **légale** (et la condition fiscale de 2.2 est remplie). Le plafond se calcule sur les 1 750 actions LIGNAREL remises, non sur les actions PARQUELLE apportées.
- *Équité pour Mme ARSONNAZ (0,5 pt).* Par action PARQUELLE : 7/10 × 320 + 6 = 224 + 6 = **230 €** ; au total : 1 750 × 320 + 15 000 = 560 000 + 15 000 = **575 000 €** = 2 500 × 230 [V F01 § 4, équité].
- *Équité pour la famille TALLOBRE (0,5 pt).* Après l'opération, LIGNAREL vaut 9 600 000 – 1 725 000 (participation annulée, déjà comprise dans sa valeur pour 75 % × 2 300 000) + 2 300 000 (patrimoine reçu) – 15 000 (soulte) = **10 160 000 €** pour 31 750 actions, soit **320 €** par action : la valeur des 30 000 actions de la famille est inchangée.

---

### 2.6 Actif net apporté, quotes-parts et prime (2 pts)

- *Actif net et composition (0,75 pt).* À la valeur comptable, LIGNAREL reprend les valeurs brutes, les amortissements et les valeurs des autres éléments de PARQUELLE [V art. 744-2, F01 § 3.2] :

| Éléments apportés | Valeur brute | Amortissements | Valeur d'apport |
|---|---:|---:|---:|
| Terrain | 140 000 | | 140 000 |
| Construction | 900 000 | 495 000 | 405 000 |
| Matériel industriel | 760 000 | 430 000 | 330 000 |
| Stocks (matières premières 420 000 ; produits finis 310 000) | 730 000 | | 730 000 |
| Clients | 560 000 | | 560 000 |
| Disponibilités | 575 000 | | 575 000 |
| Total de l'actif apporté | 3 665 000 | 925 000 | 2 740 000 |
| Dettes prises en charge (emprunt 360 000, fournisseurs 230 000, dettes fiscales et sociales 150 000) | | | – 740 000 |
| **Actif net apporté** | | | **2 000 000** |

  L'actif net apporté égale les capitaux propres de PARQUELLE (1 000 000 + 100 000 + 780 000 + 120 000). Aucune plus-value n'est inscrite et aucune provision pour impôts n'est intégrée à l'apport.
- *Quotes-parts (0,5 pt).* Part rémunérée (Mme ARSONNAZ, 25 %) : 25 % × 2 000 000 = **500 000 €** ; part non rémunérée (LIGNAREL, 75 %) : **1 500 000 €**, qui sera comparée aux titres annulés (2.7) [V F01 § 5.1].
- *Prime de fusion (0,5 pt).* 500 000 – 175 000 (augmentation de capital) – 15 000 (soulte) = **310 000 €** [V F01 § 4].
- *Rapprochement (0,25 pt).* 2 000 000 (actif net comptable) + 160 000 (terrain) + 240 000 (construction) – 100 000 (impôt latent, 25 % × 400 000) = **2 300 000 €**, soit la valeur retenue par le traité ; aucun fonds commercial ne s'y ajoute (annexe 2.4).

---

### 2.7 Mali de fusion (4,5 pts)

**a) Mali (1 pt)**

| Élément | Montant |
|---|---:|
| Valeur comptable des 7 500 actions PARQUELLE (non dépréciées) | 1 950 000 |
| Quote-part de l'actif net comptable reçu (75 % × 2 000 000) | – 1 500 000 |
| **Mali** | **450 000** |

L'actif net reçu, à hauteur de la participation, est inférieur à la valeur comptable des titres : l'écart négatif est un mali [V PCG art. 745-3, F01 § 5.3 ; annexe 2.6].

**b) Mali technique et vrai mali (1,5 pt)**

- *Mali technique (0,75 pt).* Quote-part de LIGNAREL dans les plus-values latentes, déduction faite du passif non comptabilisé : 75 % × (160 000 + 240 000 – 100 000) = 75 % × 300 000 = **225 000 €** [V art. 745-4, F01 § 5.3 et § 5.4]. L'impôt latent est déduit comme un impôt différé passif que PARQUELLE n'a pas comptabilisé, faute d'obligation (annexe 2.4 ; 2.2).
- *Vrai mali (0,75 pt).* 450 000 – 225 000 = **225 000 €**. Vérification : 7 500 × (260 – 230) = **225 000 €** : c'est l'excédent du prix payé en 2022 sur la valeur actuelle des actions, qui comprend déjà toutes les plus-values latentes nettes d'impôt [V F01 § 5.3]. Il représente la dépréciation de la participation nécessaire au 1er juin 2027 et va dans le **résultat financier** de 2027 [V art. 745-4].

**c) Affectation du mali technique (1,25 pt)**

- *Méthode (0,5 pt).* Quotes-parts de LIGNAREL dans les plus-values latentes, avant impôt pour ces actifs conservés (annexe 2.6), des actifs identifiés : terrain 75 % × 160 000 = 120 000 € ; construction 75 % × 240 000 = 180 000 € ; total **300 000 €**. Le mali technique (225 000 €) est **inférieur** à ce total, parce que l'impôt latent a été déduit et qu'aucun fonds commercial n'est reconnu : il est réparti **au prorata des plus-values latentes** [V art. 745-5, F01 § 5.4]. Coefficient : 225 000 / 300 000 = **0,75** ; le terrain et la construction, conservés durablement, reçoivent une quote-part calculée sur leur plus-value brute [V F01 § 5.4, assiette de l'affectation].
- *Montants et comptes (0,75 pt).*

| Actif | Quote-part de plus-value | Mali affecté (× 0,75) | Compte |
|---|---:|---:|---|
| Terrain | 120 000 | **90 000** | 2187 Mali de fusion sur actifs corporels |
| Construction | 180 000 | **135 000** | 2187 Mali de fusion sur actifs corporels |
| **Total** | **300 000** | **225 000** | |

  Le compte 2187 est suivi par actif (sous-comptes ou fiches distinctes), le mali de la construction étant amorti et celui du terrain non [V art. 745-6 et 838-14, F01 § 5.4 et § 5.5].

**d) Explication à M. TALLOBRE (0,75 pt)**

- *Origine (0,25 pt).* LIGNAREL a payé en 2022 260 € par action PARQUELLE ; les apports étant repris à la valeur comptable, sa part de l'actif net reçu (150 € par action) ne comprend ni les plus-values du terrain et de la construction, ni le reste du prix.
- *Mali technique (0,25 pt).* 225 000 € représentent les plus-values latentes nettes d'impôt que LIGNAREL avait payées et qu'elle reçoit effectivement, mais que la valeur comptable ne laisse pas apparaître : ce n'est **pas une charge**, mais un complément de valeur du terrain et de la construction, inscrit à l'actif et suivi avec eux.
- *Vrai mali (0,25 pt).* Les 225 000 € restants correspondent à une perte réelle : le prix de 2022 (260 €) dépasse la valeur actuelle de PARQUELLE (230 €), après la perte de son principal client et sans fonds commercial ; cette perte, qui n'avait pas été constatée par une dépréciation, est une **charge financière** de 2027.

---

### 2.8 Écritures de base au 1er juin 2027 (3 pts)

**a) LIGNAREL (1,75 pt)**

**F1 — Augmentation de capital et soulte (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (25 % × 2 000 000) | 500 000 | |
| 101 Capital (1 750 actions × 100 €) | | 175 000 |
| 1042 Primes de fusion | | 310 000 |
| 512 Banques (soulte versée à Mme ARSONNAZ) | | 15 000 |

**F2 — Réalisation des apports à la valeur comptable (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2115 Terrains bâtis | 140 000 | |
| 2131 Bâtiments (atelier et séchoirs) | 900 000 | |
| 2154 Matériels industriels | 760 000 | |
| 31 Matières premières et fournitures | 420 000 | |
| 355 Produits finis | 310 000 | |
| 411 Clients | 560 000 | |
| 512 Banques | 575 000 | |
| 2813 Amortissements des constructions | | 495 000 |
| 2815 Amortissements des installations, matériel et outillage industriels | | 430 000 |
| 164 Emprunts auprès des établissements de crédit | | 360 000 |
| 401 Fournisseurs | | 230 000 |
| 44 État et autres collectivités publiques (dettes fiscales et sociales) | | 150 000 |
| 4561 Associés – Comptes d'apport en société | | 2 000 000 |
| **Total** | **3 665 000** | **3 665 000** |

Après F1, F2 et l'annulation des titres (F7, en 2.9), le compte 4561 est soldé.

**b) PARQUELLE (1,25 pt)**

**F3 — Transmission de l'actif et du passif (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – LIGNAREL (apport) | 2 000 000 | |
| 2813 Amortissements des constructions | 495 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 430 000 | |
| 164 Emprunts auprès des établissements de crédit | 360 000 | |
| 401 Fournisseurs | 230 000 | |
| 44 État et autres collectivités publiques | 150 000 | |
| 2115 Terrains bâtis | | 140 000 |
| 2131 Bâtiments | | 900 000 |
| 2154 Matériels industriels | | 760 000 |
| 31 Matières premières et fournitures | | 420 000 |
| 355 Produits finis | | 310 000 |
| 411 Clients | | 560 000 |
| 512 Banques | | 575 000 |
| **Total** | **3 665 000** | **3 665 000** |

À la valeur comptable, la créance sur LIGNAREL égale l'actif net transmis : PARQUELLE ne constate aucun résultat de transmission.

**F4 — Droits des associés (0,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 1 000 000 | |
| 1061 Réserve légale | 100 000 | |
| 1068 Autres réserves | 780 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 31/05/2027) | 120 000 | |
| 456 Associés – Opérations sur le capital (LIGNAREL, 75 %) | | 1 500 000 |
| 456 Associés – Opérations sur le capital (Mme ARSONNAZ, 25 %) | | 500 000 |

**F5 — Règlement des droits par LIGNAREL (0,25 pt).** Mme ARSONNAZ reçoit directement 1 750 actions et 15 000 € ; LIGNAREL renonce à recevoir des actions pour sa part.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (LIGNAREL) | 1 500 000 | |
| 456 Associés – Opérations sur le capital (Mme ARSONNAZ) | 500 000 | |
| 467 Divers comptes débiteurs et produits à recevoir – LIGNAREL (apport) | | 2 000 000 |

Après F3 à F5, aucun compte de PARQUELLE ne présente de solde.

---

### 2.9 Vrai mali et annulation des actions PARQUELLE chez LIGNAREL (2 pts)

*Justification (0,25 pt).* Le vrai mali étant une dépréciation de la participation, il est d'abord constaté comme tel (convention de l'annexe 2.7) ; les titres sont ensuite annulés pour leur valeur nette contre la quote-part non rémunérée de l'apport, le mali technique étant inscrit à l'actif [V art. 745-4 et 745-6, F01 § 9].

**F6 — Dépréciation des titres à la date de la fusion (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 6866 Dotations pour dépréciation des éléments financiers (7 500 × 30) | 225 000 | |
| 2961 Dépréciations des titres de participation (PARQUELLE) | | 225 000 |

**F7 — Annulation des 7 500 actions PARQUELLE et mali technique (1,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (75 % × 2 000 000) | 1 500 000 | |
| 2961 Dépréciations des titres de participation (PARQUELLE) | 225 000 | |
| 2187 Mali de fusion sur actifs corporels (terrain) | 90 000 | |
| 2187 Mali de fusion sur actifs corporels (construction) | 135 000 | |
| 261 Titres de participation (7 500 actions PARQUELLE) | | 1 950 000 |
| **Total** | **1 950 000** | **1 950 000** |

Le compte 4561 est soldé (débit 500 000 + 1 500 000 ; crédit 2 000 000) ; le compte 2961 aussi.

---

### 2.10 Écritures complémentaires chez LIGNAREL (1,5 pt)

- *Frais (0,5 pt).* Les frais de fusion peuvent être inscrits en frais d'établissement ou imputés sur les primes de fusion ; LIGNAREL les impute sur la prime, pour leur montant net d'impôt (annexe 2.7) [V PCG art. 212-9, F01 § 7] : 20 000 × 75 % = **15 000 €** imputés ; l'économie d'impôt de 5 000 € diminue l'IS dû. La prime (310 000 €) suffit.

**F8 — Honoraires de l'opération (1er juin 2027)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (20 000 × 75 %) | 15 000 | |
| 444 État – Impôts sur les bénéfices (20 000 × 25 %) | 5 000 | |
| 512 Banques | | 20 000 |

- *Suivi du mali affecté à la construction (0,75 pt).* Le mali technique suit les règles de l'actif auquel il est affecté [V art. 745-7, F01 § 5.5 ; annexe 2.6] : la quote-part de la construction est amortie au même rythme qu'elle, sur sa durée d'utilisation restante de 9 ans, du 1er juin au 31 décembre 2027 (7 mois) : 135 000 / 9 × 7/12 = **8 750 €**.

**F9 — Amortissement du mali (31 décembre 2027)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 6811 Dotations aux amortissements sur immobilisations incorporelles et corporelles | 8 750 | |
| 28187 Amortissement du mali de fusion sur actifs corporels (construction) | | 8 750 |

- *Terrain (0,25 pt).* Le terrain n'est pas amorti : la quote-part de mali qui lui est affectée (90 000 €) ne l'est pas non plus. Sa valeur actuelle excédant sa valeur nette comptable augmentée du mali au 31 décembre 2027 (annexe 2.7), aucune dépréciation n'est à constater [V art. 745-8, F01 § 5.5] ; aucune écriture. Fiscalement, la dotation de 8 750 € est réintégrée (2.2).

---

### 2.11 Note à M. TALLOBRE, président de LIGNAREL (1,5 pt)

**Capitaux propres (0,75 pt)**

| Poste | 31/05/2027 | Effet de l'opération | 01/06/2027 |
|---|---:|---:|---:|
| Capital (actions de 100 €) | 3 000 000 | + 175 000 | 3 175 000 |
| Primes de fusion | 0 | + 310 000 – 15 000 | 295 000 |
| Réserve légale | 300 000 | | 300 000 |
| Autres réserves | 3 400 000 | | 3 400 000 |
| Résultat de l'exercice en cours | 220 000 | – 225 000 | – 5 000 |
| **Capitaux propres** | **6 920 000** | **+ 245 000** | **7 165 000** |

Rapprochement : 500 000 (apport rémunéré) – 15 000 (soulte) – 15 000 (frais nets) – 225 000 (vrai mali) = **+ 245 000 €**. Barème : tableau (0,5), rapprochement (0,25).

**Résultat, trésorerie et capital (0,75 pt)**
- *Résultat de 2027 (0,25 pt).* Le vrai mali de 225 000 € est une charge financière, sans sortie de trésorerie et sans économie d'impôt (2.2) : il constate la perte de valeur de PARQUELLE depuis 2022. Le mali technique (225 000 €) entre à l'actif avec le terrain et la construction ; seule la part de la construction est amortie, 8 750 € en 2027, non déductibles.
- *Trésorerie (0,25 pt).* LIGNAREL reçoit les 575 000 € de disponibilités de PARQUELLE et paie 15 000 € de soulte et 20 000 € d'honoraires : 480 000 + 575 000 – 15 000 – 20 000 = **1 020 000 €** au 1er juin 2027 (l'économie d'impôt de 5 000 € réduira l'IS à payer sur 2027) ; l'emprunt de PARQUELLE (360 000 €) s'ajoute à ses propres emprunts.
- *Capital (0,25 pt).* Mme ARSONNAZ détient **5,51 %** du capital et des voix (1 750 actions valant 560 000 €) et a reçu 15 000 € en espèces ; la famille TALLOBRE garde **94,49 %** et le contrôle de LIGNAREL, et la valeur de son action reste de 320 € (2.5).

---

### Réponses tolérées
- **2.1** : réponse fondée sur la seule dissolution d'une filiale détenue en totalité, sans la fusion simplifiée (ou l'inverse) : item accordé ; alternative du rachat préalable, avec le souhait de Mme ARSONNAZ de rester associée, sans chiffrage : accordée.
- **2.2** : engagement de réintégration présenté pour la construction sans préciser qu'il est sans objet à la valeur comptable : item accordé pour moitié ; vrai mali présenté comme une moins-value à long terme non déductible sans le détail de la règle d'imputation : accordé.
- **2.3** : hypothèse du contrôle distinct limitée à la base d'évaluation (valeur réelle, plus-values et provision pour impôts inscrites), sans l'analyse du mali : item accordé pour moitié ; mali sous contrôle distinct chiffré sans la qualification de vrai mali : accordé.
- **2.4** : parité exacte donnée en décimal (0,71875) si la parité retenue et les 1 750 actions sont exactes ; pourcentages arrondis à une décimale (94,5 % / 5,5 %).
- **2.5** : équité vérifiée par lot (2 300 € = 2 240 + 60) sans le calcul de la valeur de LIGNAREL après l'opération : item « famille TALLOBRE » accordé pour moitié.
- **2.7 c** : comparaison aux quotes-parts nettes d'impôt (225 000 €), égales au mali technique, et affectation de chaque quote-part nette (terrain 90 000 €, construction 135 000 €) sans prorata : item accordé si les montants et les comptes sont exacts ; affectation calculée directement par la répartition du mali technique entre les plus-values brutes à 100 % (225 000 × 160 / 400 et 225 000 × 240 / 400) : accordée ; mali technique inscrit dans un compte unique 2187 sans distinction des deux actifs, si le suivi distinct est mentionné en 2.10 : accordé.
- **2.8** : F1 présentée sans la soulte, puis 4561 / 512 pour 15 000 € ; terrain en 211 ou 2111 ; stocks de produits finis en 35 ; dettes fiscales et sociales réparties entre 43 et 44 ; F4 et F5 réunies ; autres comptes de tiers cohérents chez PARQUELLE.
- **2.9** : vrai mali passé directement en 6866 dans l'écriture d'annulation (4561 1 500 000, 6866 225 000, 2187 225 000 au débit, 261 1 950 000 au crédit), présentation abrégée admise par la fiche : F6 et F7 accordées si le candidat indique que la charge est une dépréciation financière.
- **2.10** : frais inscrits en frais d'établissement (2013) avec justification : item accordé pour moitié, l'annexe 2.7 fixant l'imputation sur la prime.
- **2.11** : capitaux propres présentés avant l'imputation des frais (7 180 000 €) si la variation est expliquée ; toute autre présentation exacte et cohérente.

### Erreurs fréquentes (rapports du jury)
- `JUR-R02` Mali mal analysé : 450 000 € traités en totalité comme un mali technique, ou en totalité comme une charge ; mali technique calculé sans déduire l'impôt latent (300 000 €, vrai mali 150 000 €) ; affectation de 120 000 € au terrain et de 180 000 € à la construction, qui dépasse le mali technique.
- `JUR-R04` Suivi du mali technique mal traité alors que l'annexe 2.6 donnait la règle : amortissement sur 12 mois (15 000 €), amortissement du mali du terrain, ou absence d'amortissement du mali de la construction.
- `JUR-R01` Prime fausse : calculée sur 2 000 000 € (1 810 000 €), sans déduire la soulte (325 000 €), ou en oubliant que la quote-part de 1 500 000 € n'est pas rémunérée.
- `JUR-R05` Adaptation insuffisante à la renonciation : 7 000 actions émises pour les 10 000 actions PARQUELLE, répartition calculée sur 37 000 actions, plafond de la soulte calculé sur le nominal des actions PARQUELLE (10 % × 250 000 = 25 000 €).
- `JUR-F04` F2, F3 et F7 non vérifiées (égalité des débits et des crédits).
- Propres au cas : valeur réelle retenue parce que les valeurs réelles sont connues ; plus-values du terrain et de la construction inscrites dans l'écriture d'apport ; construction reprise pour sa valeur nette (405 000 €) sans ses amortissements ; vrai mali inscrit à l'actif ; frais imputés pour leur montant brut ; réponse à M. TALLOBRE qui retient la fusion simplifiée malgré la détention de 75 %.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I et II 1°), L. 236-11 ; PCG art. 710-1, 710-2, 740-1 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, pas d'échange des actions détenues par l'absorbante, fusion simplifiée réservée à la détention de toutes les actions, champ du titre VII, parité calculée sur les valeurs fournies | [V] relus le 27/12/2026 ; PCG p. 81-82 | F01 § 1, § 4 et § 5.1 |
| C. civ. art. 1844-5 ; PCG art. 760-1 à 760-3 | Dissolution d'une société dont toutes les parts sont réunies en une seule main, transmission universelle du patrimoine à l'associé unique | [V] PCG p. 90-91 | F01 § 1 et § 2.4 ; F02 § 1 |
| PCG art. 741-1, 741-2, 742-1, 743-1, 744-1, 744-2 | Contrôle commun, sens, valeur comptable ; valeur réelle et impôt différé sous contrôle distinct | [V] p. 82-85 | F01 § 2 et § 3 |
| PCG art. 745-1, 745-3 à 745-8, 838-14 ; recueil ANC p. 397-399 | Mali, mali technique déduction faite des passifs non comptabilisés, vrai mali en résultat financier, affectation au prorata, comptes 2187 et 28187, suivi | [V] p. 86-87 et 125 | F01 § 5.1, § 5.3 à § 5.5 et § 9 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais de fusion imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| CGI art. 210 C-1, 210-0 A (I 1° a, I 3° et III), 210 A-1 et 210 A-3 ; BOI-IS-FUS-10-20-30 § 210 et 330 | Conditions du régime de faveur, soulte, fusion-renonciation, plus-values non imposées, résultat de la période imposé, engagements | [V] | F02 § 1, § 2 et § 4 |
| CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 50 et 130 ; CGI art. 219, I-a quinquies | Mali technique sans déduction ultérieure ; vrai mali : moins-value à long terme sur titres de participation | [V] | F02 § 2 ter |
| CGI art. 150-0 B | Échange de titres d'un associé personne physique lors d'une fusion, condition de soulte et imposition à concurrence de la soulte | [V] | F02 § 2 quater |
| Corrigé du sujet zéro | Parité en fraction irréductible, équité | [V] p. imprimées 213-214 | F01 § 4 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Association subventionnée : obligation, organe, six exercices ; baisse de la subvention du département | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Expert-comptable et commissaire aux comptes de la même association ; établissement des comptes refusé ; vérificateur de la durabilité | `3.1.a` Cadres d'exercice professionnel | 2 |
| 3.3 Collaboratrice administratrice bénévole de l'association : risques et sauvegardes | `3.1.c` Principes déontologiques | 2 |
| 3.4 Lettre de mission : moment, contenu, accord ; prestation de durabilité ; désaccord | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Secret professionnel envers la Région ; responsabilités ; ce que la Région peut obtenir | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif, assurance raisonnable et seuil ; utilisateurs ; responsabilité des dirigeants sur les caisses | `3.2.a` Notion d'audit | 2 |
| 3.7 Collaborateurs nommément désignés et comptages simultanés ; écologue de la prestation | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Nuitées et trésorerie : risques, assertions, risque inhérent et risque lié au contrôle | `3.2.c` Approche par les risques | 1,5 |
| 3.9 Procédures ; rapprochement bancaire ; procédure analytique sur les nuitées ; arrhes de 2027 | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Certification sans réserve ; justification des appréciations ; réserve pour désaccord à défaut de correction | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Structure de la norme volontaire, principe du « si applicable », place par rapport aux ESRS | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Caractéristiques qualitatives ; information sur les sites proches d'une zone sensible | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectif et assurance limitée d'une vérification demandée par un financeur public | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures sur les sites ; recalcul des sites et des superficies ; conclusion | `3.4.b` Démarche | 3 |
| 3.15 Avis de conformité assorti d'une réserve motivée ; comparaison avec l'opinion | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 La désignation du commissaire aux comptes de l'association (1,5 pt)

**Pourquoi un commissaire aux comptes (0,75 pt)**
- **Règle** : toute association qui a reçu **annuellement** des autorités administratives une ou plusieurs **subventions en numéraire** dont le **montant global** dépasse **153 000 €** établit des comptes annuels, en assure la publicité ainsi que celle du rapport du commissaire aux comptes, et nomme au moins un commissaire aux comptes [V L. 612-4 al. 1-2 ; D. 612-5]. Le critère est l'argent public reçu, non la recherche d'un profit ni l'effectif.
- **Application** : 280 000 + 150 000 = **430 000 €** en 2025 et 260 000 + 160 000 = **420 000 €** attribués au titre de 2026, dont 380 000 € encaissés en 2026 : dans tous les cas au-delà de 153 000 €, l'association y est tenue. La mise à disposition gratuite du bâtiment du gîte n° 1 par la commune est une aide en nature : elle n'entre pas dans le calcul [S, F09 § 14].
- **Pas une entreprise ?** Une personne morale de droit privé non commerçante qui a une activité économique (l'hébergement et la restauration en sont une) doit aussi désigner un commissaire aux comptes si elle dépasse deux des trois critères : **50** salariés en contrat à durée indéterminée, **3 100 000 €** de ressources, **1 550 000 €** de total du bilan [V L. 612-1 ; R. 612-1]. L'association n'en dépasse aucun (31 ; 1 896 000 € ; 1 240 000 €) : son obligation vient de la seule subvention publique.

**Qui et pour combien de temps (0,25 pt)** : l'assemblée générale, organe compétent selon les statuts [V L. 821-40 I al. 2] ; mandat de **six exercices** (2026 à 2031), qui expire après l'assemblée qui statue sur les comptes de 2031 [V L. 821-44 al. 1]. La limitation à trois exercices n'est ouverte qu'à une société, qui désigne volontairement ou dans les cas particuliers prévus par la loi (tête ou filiale d'un petit groupe) : l'association n'est pas une société et sa désignation est légale [V L. 821-46]. Société à plusieurs associés : pas de suppléant [V L. 821-40 I al. 3].

**Et en 2027 ? (0,5 pt)**
- Le seuil s'apprécie sur le **montant global** des subventions : 110 000 + 160 000 = **270 000 €** annoncés pour 2027 (au moins 270 000 € reçus en 2027, avec le solde de 40 000 € de 2026 versé en février), toujours au-delà de 153 000 €. La baisse de la seule subvention du département ne change rien.
- Même si le total passait sous le seuil, le mandat de six exercices irait à son terme : L. 612-4 ne prévoit aucune règle de sortie, et le commissaire aux comptes n'est relevé de ses fonctions, par décision de justice, qu'en cas de faute ou d'empêchement ; une baisse des subventions n'est ni l'une ni l'autre [V L. 821-44, L. 821-50 ; S, F09 § 22]. À l'expiration du mandat, l'association appréciera si une obligation subsiste.

**Réponses tolérées**
- Une réponse qui n'examine pas les critères de L. 612-1 : points complets si la règle de L. 612-4 est correctement appliquée.
- Un calcul sur les montants encaissés (380 000 € en 2026) : points complets.

**Erreurs fréquentes**
- Apprécier le seuil sur la seule subvention du département, ou appliquer à l'association les seuils des sociétés commerciales (`JUR-A01`).
- Admettre un mandat de trois exercices ou une fin du mandat dès que les subventions baissent (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 612-4, D. 612-5, L. 612-1, R. 612-1 | Seuil de 153 000 € ; critères des personnes morales non commerçantes | [V] (L. 612-4 relu le 27/12/2026) ; aide en nature hors seuil : [S] | F09 § 14, § 22, § 35 |
| C. com. L. 821-40 I, L. 821-44, L. 821-46, L. 821-50 | Organe ; six exercices ; pas de trois exercices ; relèvement | [V] (relus le 27/12/2026) ; sort du mandat : [S] | F09 § 3.4, § 3.5, § 22 |

### 3.2 Deux cabinets, deux métiers (2 pts)

**Le cadre de chacun (1 pt)**

| | Expert-comptable de l'association | Commissaire aux comptes (cabinet AUZONNE) |
|---|---|---|
| Nature | Mission **contractuelle** : tenir, centraliser, arrêter les comptabilités, établir et présenter les comptes | Mission **légale** de certification des comptes, d'intérêt général |
| Fondement | Lettre de mission (contrat écrit), honoraires convenus | Loi (L. 612-4) et désignation par l'assemblée générale |
| Exercice | Membre de l'ordre inscrit au tableau | Personne ou société inscrite sur la liste tenue par la H2A |
| Instances | Conseil national et conseils régionaux de l'ordre | H2A (normes, contrôles, sanctions) ; CNCC et compagnies régionales |
| Assurance donnée | Présentation des comptes : assurance de niveau modéré sur leur cohérence et leur vraisemblance | Assurance raisonnable : opinion sur la régularité, la sincérité et l'image fidèle |

[V ord. 45-2138 art. 2, 3, 22 ; décret 2012-432 art. 151 ; NP présentation § 2-3 ; L. 821-2 III, L. 821-13, L. 820-1, L. 821-12 ; F09 § 1-3 ; F11 § 32]. Les deux interventions sont complémentaires, non redondantes : l'un produit les comptes, l'autre se prononce sur eux pour les financeurs et les adhérents.

**La proposition du président (0,5 pt)** : le cabinet AUZONNE est inscrit aux deux titres, mais il ne peut pas établir les comptes qu'il certifie : il se prononcerait sur des éléments résultant de ses propres prestations (**risque d'autorévision**) ; hors entité d'intérêt public, il ne peut accepter ou poursuivre la certification en cas de risque d'autorévision sans mesure de sauvegarde possible, et aucune sauvegarde ne supprime ce risque pour l'établissement des comptes [V L. 821-28 IV ; code de déontologie art. 5 II ; S, F10 § 3, § 21]. Il refuse ; l'association garde un expert-comptable distinct. L'indépendance de l'expert-comptable, elle, est compatible avec l'établissement des comptes : c'est sa mission [V F10 § 3].

**La vérification des informations de durabilité (0,5 pt)**
- La certification légale de ces informations est réservée à un commissaire aux comptes inscrit sur la liste de la durabilité ou à un organisme tiers indépendant ; elle ne vise que les entités **tenues** de publier [V L. 232-6-3 III ; L. 822-1 I].
- La vérification demandée par la Région est **contractuelle** : la convention exige un « professionnel indépendant choisi par l'association ». Un bureau d'études en environnement pouvait en être chargé, mais il ne peut se présenter comme organisme tiers indépendant ou auditeur de durabilité sans être inscrit, n'est soumis ni à la H2A ni au code de déontologie, et son rapport n'a pas la même portée [V L. 822-41 1° ; S, F09 § 32]. Le cabinet AUZONNE peut la fournir comme **prestation**, s'il n'établit pas les informations qu'il vérifie [V L. 821-2 IV ; A. 821-55 § 15].

**Réponses tolérées**
- Une présentation sans tableau qui couvre la nature, le fondement, l'inscription et les instances : points complets.

**Erreurs fréquentes**
- Admettre que le commissaire aux comptes peut établir les comptes qu'il certifie, en confondant l'indépendance du commissaire aux comptes et celle de l'expert-comptable (`JUR-A03`).
- Affirmer que seule une personne inscrite peut vérifier une publication volontaire (`JUR-A01`).
- Développer les formalités d'inscription ou l'organisation interne des instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Ord. 45-2138 art. 2, 3, 22 ; décret 2012-432 art. 151 ; NP présentation § 2-3 | Missions de l'expert-comptable ; lettre de mission ; assurance modérée | [V] | F09 § 2 ; F11 § 32 |
| C. com. L. 821-2, L. 821-13, L. 820-1, L. 821-12, L. 821-28 IV ; code de déontologie art. 5 II | Mission légale ; inscription ; instances ; autorévision | [V] ; application à l'établissement des comptes : [S] | F09 § 3 ; F10 § 3, § 21 |
| C. com. L. 232-6-3 III, L. 822-1, L. 822-41 ; A. 821-55 § 15 | Certification légale ; dénominations réservées ; prestation | [V] ; vérification volontaire par un prestataire non inscrit : [S] | F09 § 32 ; F13 § 11 |

### 3.3 La collaboratrice administratrice de l'association (2 pts)

**Analyse (1 pt)**
- Les exigences d'indépendance s'appliquent à **toute personne en mesure d'influer** sur le résultat de la mission, donc à une assistante de l'équipe ; l'indépendance garantit des conclusions exemptes d'influence liée à des liens **directs ou indirects**, y compris entre les **salariés** du cabinet et l'entité ; elle s'apprécie en réalité et **en apparence** [V code de déontologie art. 5 I-II].
- Administratrice élue, membre du conseil qui **arrête les comptes** et de la commission des finances, Mme BARTAVEL occupe dans l'association une **fonction sensible** (mandataire social) [V code de déontologie art. 31 al. 2 a) ; S pour l'administrateur d'association, F10 § 18]. Elle voterait l'arrêté des comptes que son équipe audite : un tiers objectif, raisonnable et informé douterait de l'objectivité de ses travaux, que son bénévolat ne supprime pas [V A. 821-55 § 03, § 11].
- Risques identifiés [V code de déontologie art. 19 I 2°] :
  - **intérêt personnel** : elle est engagée dans la gestion de l'association et dans ses décisions ;
  - **familiarité** (terme doctrinal) avec les responsables de gîte et les dirigeants qu'elle côtoie au conseil [S, F10 § 28] ;
  - **autorévision** : elle a construit le budget de 2027 à partir des réservations en ligne, que l'équipe examine pour la séparation des exercices (arrhes), et a décrit les procédures d'encaissement dont elle est, comme administratrice, co-responsable [S, code de déontologie art. 5 II].
- Ses arguments sont inopérants : la connaissance des gîtes est précisément la source du risque ; le bénévolat ne change rien à la fonction.

**Mesures (1 pt)**
- **Retrait immédiat** de Mme BARTAVEL de l'équipe de certification et de la vérification des informations de durabilité, et fin de son accès au dossier [V code de déontologie art. 5 III, art. 35 ; A. 821-55 § 23-30].
- **Revue** par un autre membre de l'équipe, et au besoin reprise, des entretiens et des descriptions des procédures d'encaissement qu'elle a réalisés du 2 au 13 novembre [S, F10 § 25].
- **Appréciation de l'apparence au niveau du cabinet** : une salariée du cabinet siège au conseil qui arrête les comptes certifiés. Retirée de la mission, sans fonction de direction au cabinet, sans lien familial avec les dirigeants, sa présence au conseil peut être jugée compatible avec la poursuite de la mission si ces sauvegardes la rendent sans influence aux yeux du tiers objectif ; si elle restait dans l'équipe, ou accédait à une fonction de direction du cabinet ou à la présidence ou à la trésorerie de l'association, elle devrait quitter le conseil, à défaut de quoi le cabinet mettrait fin à sa mission [V code de déontologie art. 5 III, art. 31, art. 32 III par analogie ; S, F10 § 14, § 18].
- **Documentation** de la situation et des mesures ; information du président et du conseil s'il l'estime utile ; **avis de la H2A** en cas de doute sérieux [V A. 821-55 § 38-39, § 41-43 ; code de déontologie art. 19 II].

**Réponses tolérées**
- Une conclusion qui exige d'emblée la démission de Mme BARTAVEL du conseil comme condition de la poursuite de la mission, si elle est justifiée par l'apparence d'indépendance : points complets.

**Erreurs fréquentes**
- Écarter tout risque parce que la collaboratrice n'est ni associée ni signataire, ou parce qu'elle est bénévole (`JUR-A06`).
- Invoquer l'incompatibilité des liens personnels, qui vise les liens familiaux, sans analyser la fonction exercée (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 5, 19, 31, 32, 35 ; A. 821-55 § 03, § 11, § 23-30, § 38-43 | Personnes en mesure d'influer ; liens des salariés ; fonction sensible ; sauvegardes ; avis de la H2A | [V] (art. 5, 31, 32 et 35 relus le 27/12/2026) ; administratrice d'association comme fonction sensible, qualification des risques : [S] | F10 § 12-14, § 18, § 25, § 28, § 40 |

### 3.4 La lettre de mission (2 pts)

**La norme pertinente (0,25 pt)** : la NEP relative à la **lettre de mission**.

**Ce qu'elle impose (1 pt)**
- **Moment** : la lettre de mission est établie par le commissaire aux comptes la **première année de son mandat** et communiquée à l'entité **préalablement** à la mise en œuvre de ses travaux [V NEP lettre de mission § 3]. Le mandat a commencé en 2026 : le cabinet ne peut commencer le 2 novembre sans l'avoir adressée.
- **Contenu** (éléments utiles au cas) : objectif et étendue de la mission ; calendrier ; **nom des signataires** ; recours à des **collaborateurs externes ou à des experts** ; devoir de l'association de communiquer les documents prévus par les textes et de laisser au cabinet libre accès aux personnes et aux pièces ; demande d'une confirmation écrite du représentant légal ; rappel de la communication avec le conseil d'administration ; **budget d'honoraires** et conditions de facturation [V NEP lettre de mission § 6]. Le barème des heures ne s'applique pas aux associations : les honoraires sont fixés d'un commun accord, eu égard à l'importance effective du travail ; « nous verrons le prix plus tard » ne convient pas [V R. 821-194 7° ; F11 § 43].
- **Accord** : le cabinet demande à l'association d'accuser réception et de **confirmer son accord** ; il consigne tout désaccord ; une lettre révisée ou un avenant suit toute modification importante (par exemple le retrait de Mme BARTAVEL de l'équipe annoncée) [V NEP lettre de mission § 7-8].

**La vérification demandée par la Région (0,25 pt)** : ce n'est pas une mission légale mais une **prestation** ; elle suppose une **lettre de mission distincte et préalable** qui précise les engagements des parties et les honoraires [V L. 821-2 IV ; R. 821-195]. Elle ne peut être « ajoutée » à la certification ; c'est la lettre du 20/10/2026 (annexe 3.4).

**Désaccord persistant (0,5 pt)** : la lettre de mission n'est pas une formalité entre « gens de confiance » ; elle protège l'association autant que le cabinet. Si le désaccord remettait en cause le bon déroulement de la mission, le cabinet appliquerait les mesures prévues par les textes et en tirerait les conséquences sur son opinion et sur le maintien de son mandat [V NEP lettre de mission § 8] : limitation si l'accès aux pièces était refusé, démission pour motif légitime en dernier recours (difficultés auxquelles il ne peut être remédié) [V code de déontologie art. 28 ; S]. Pour la prestation, sans lettre de mission, le cabinet n'intervient pas.

**Réponses tolérées**
- La lettre de mission présentée sans le nom de la norme, si son régime est exact : 1,75 pt.

**Erreurs fréquentes**
- Faire de la lettre de mission une formalité facultative, ou le document qui désigne le commissaire aux comptes (`JUR-A01`).
- Réciter le contenu de la lettre sans l'appliquer à la demande du président (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP lettre de mission (A. 821-62) § 3, § 6-8 | Moment ; contenu ; révision ; accord et désaccord | [V] (texte intégral relu le 27/12/2026) | F11 § 7, § 51 |
| C. com. L. 821-2 IV, R. 821-195, R. 821-194 7° ; code de déontologie art. 28 | Prestation ; honoraires d'une association ; démission | [V] ; conséquences d'un désaccord : [S] | F11 § 35, § 43 ; F09 § 3.7 |

### 3.5 Le secret professionnel opposé à la Région (1,5 pt)

**L'obligation (0,75 pt)**
- Les commissaires aux comptes, leurs collaborateurs et leurs experts sont **astreints au secret professionnel** pour les faits, actes et renseignements connus dans l'exercice de leur profession [V L. 821-35 al. 1 ; code de déontologie art. 9].
- Les **levées** sont prévues par la loi, notamment : président du tribunal dans le cadre de la prévention des difficultés, certificateurs entre eux (comptes et durabilité, groupes), Commission nationale des comptes de campagne et juge de l'élection ; **aucune ne vise un financeur** [V L. 821-35 ; F09 § 14].
- **Application** : les notes sur les caisses font partie du dossier de travail du cabinet ; les anomalies relevées sont communiquées au conseil d'administration, organe d'administration de l'association [V L. 821-63 I], non à la Région. Le cabinet refuse, par écrit, et en informe le président. Le financement public ne crée aucun droit d'accès au dossier.

**La responsabilité encourue (0,5 pt)** : une violation du secret exposerait le cabinet et ses membres à :
- une responsabilité **pénale** : peines de l'atteinte au secret professionnel du Code pénal [V L. 821-7 dernier al.] ;
- une responsabilité **civile** envers l'association si elle en subissait un préjudice (faute, préjudice, lien de causalité) [V L. 821-37 al. 1] ;
- des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction temporaire, radiation, sanction pécuniaire) pour manquement aux règles de la profession [V L. 821-70, L. 821-71].

**Ce que la Région peut obtenir (0,25 pt)** : les comptes annuels et le **rapport du commissaire aux comptes**, que l'association doit publier [V L. 612-4 al. 1] ; une copie certifiée des budgets et comptes, et le **contrôle de ses délégués** sur l'emploi de la subvention [V CGCT L. 1611-4] ; le cas échéant, un contrôle de la chambre régionale des comptes [V CJF L. 211-8]. Elle peut aussi demander directement à l'association les informations qu'elle souhaite ; le rapport du cabinet sur la durabilité lui est transmis par l'association (annexe 3.4).

**Réponses tolérées**
- La responsabilité pénale décrite sans le numéro de l'article du Code pénal : points complets.

**Erreurs fréquentes**
- Admettre que la subvention délie le cabinet du secret envers la Région (`JUR-A01`).
- Confondre la responsabilité civile et les sanctions professionnelles prononcées par la H2A (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-35, L. 821-7, L. 821-37, L. 821-63 I, L. 821-70, L. 821-71 ; code de déontologie art. 9 | Secret ; levées ; peines ; responsabilités | [V] (L. 821-35 et L. 821-7 relus le 27/12/2026) | F09 § 7, § 14 ; F10 § 7 |
| C. com. L. 612-4 ; CGCT L. 1611-4 ; CJF L. 211-8 | Publicité ; contrôle des collectivités ; chambre régionale | [V] | F09 § 22 |

### 3.6 La certification ne garantit pas chaque euro des caisses (2 pts)

**Objectif et assurance (0,75 pt)**
- Le commissaire aux comptes certifie, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine ; il exprime une **opinion** au terme d'un audit [V L. 821-53 al. 1 ; NEP principes § 01].
- **Assurance raisonnable** : élevée, mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives ; limites : sondages, limites des procédures de l'entité, éléments qui conduisent davantage à des présomptions qu'à des certitudes [V NEP principes § 08-09]. Un détournement dissimulé est plus difficile à détecter qu'une erreur [V NEP fraudes § 04-06].

**Le seuil de signification (0,5 pt)** : montant au-delà duquel le jugement fondé sur les comptes est susceptible d'être influencé [V NEP caractère significatif § 6], fixé ici à **28 000 €**. Le cabinet ne vérifie pas les caisses « au dernier centime » : il recherche les anomalies significatives, par leur montant ou par leur nature (un détournement, même modeste, peut l'être) [V NEP caractère significatif § 9]. Le comptage du 31/12/2026 établit l'existence des 3 180 € en caisse à cette date, non l'absence de toute perte dans l'année.

**Utilisateurs (0,25 pt)** : les adhérents réunis en assemblée générale, le département et la Région, qui fondent leurs subventions sur ces comptes, la banque, les salariés et les fournisseurs ; d'où la publication des comptes et du rapport [V L. 612-4 al. 1 ; S].

**Responsabilité des dirigeants (0,5 pt)** : l'association, par ses dirigeants (président, trésorier, conseil d'administration), établit et arrête ses comptes et organise la garde des caisses ; la direction est responsable des procédures de l'entité et de la préparation des comptes [V NEP fraudes § 13-15]. Le cabinet ne tient pas les caisses à leur place et ne s'immisce pas dans la gestion [V L. 821-54 I] ; la certification ne garantit pas la viabilité ou la qualité de la gestion [V L. 821-55] ; elle ne garantit pas non plus l'absence de tout détournement, l'assurance n'étant pas absolue [V NEP principes § 08-09 ; NEP fraudes § 04-06]. « Les caisses, c'est l'affaire des responsables de gîte » est donc inexact : le trésorier et le conseil doivent organiser leur surveillance (question 3.8).

**Réponses tolérées**
- Une présentation qui illustre les limites par l'absence de contrôle des caisses par une autre personne que leur responsable : points complets.

**Erreurs fréquentes**
- Présenter la certification comme une garantie de l'exactitude de chaque opération ou comme un contrôle de la gestion (`JUR-A01`).
- Réciter l'objectif de l'audit sans répondre au trésorier (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55, L. 612-4 ; NEP principes § 01, § 08-09 ; NEP caractère significatif § 6, § 9 ; NEP fraudes § 04-06, § 13-15 | Objectif ; assurance raisonnable ; seuil ; fraude ; rôle de la direction | [V] ; utilisateurs : [S] | F11 § 1.1, § 4.2, § 20.1 ; F09 § 6 |

### 3.7 Les collaborateurs, les caisses et l'écologue (1,5 pt)

**Les moyens d'action (0,5 pt)** : à **toute époque de l'année**, le commissaire aux comptes opère toutes vérifications et tous contrôles qu'il juge opportuns et se fait communiquer **sur place** toutes les pièces utiles ; pour ses contrôles, il peut, sous sa responsabilité, se faire **assister ou représenter** par des **experts ou collaborateurs de son choix**, qu'il fait **connaître nommément** à l'entité ; ils ont les **mêmes droits d'investigation** que lui [V L. 821-60 al. 1-2].

**Les caisses des six gîtes (0,5 pt)**
- Les trois collaborateurs sont nommés dans la lettre de mission signée le 26/10/2026 : ils représentent le cabinet dans les gîtes sans la présence de Mme MORGADIER, qui reste responsable de leurs travaux. Aucun texte n'impose de prévenir l'association.
- Les comptages doivent être **simultanés et inopinés** : compter les six caisses le même jour empêche de couvrir un manquant d'une caisse par les espèces d'une autre ; l'imprévisibilité est une réponse au risque de détournement [V NEP fraudes § 20 ; S]. Le comptage relève de l'inspection et de l'observation physique [V NEP éléments probants § 10].
- La position du président est sans fondement ; un refus maintenu aurait pu constituer un obstacle aux vérifications de la mission de certification des comptes [V L. 821-6 3°], qui n'est pas à développer. Mme BARTAVEL, retirée de l'équipe (question 3.3), ne participe pas aux comptages ; si elle figurait parmi les collaborateurs nommés, la liste est mise à jour par avenant à la lettre de mission (question 3.4).

**L'écologue (0,5 pt)** : M. ROUMÈZE intervient pour la **vérification des informations de durabilité**, prestation contractuelle : les droits de L. 821-60 appartiennent au commissaire aux comptes dans sa mission de certification et ne fondent pas cette intervention [S, F13 § 16]. Son accès repose sur la **lettre de mission du 20/10/2026**, signée par le président, qui le désigne nommément et engage l'association à lui ouvrir ses sites. Un refus serait un manquement contractuel et une **limitation** des travaux de vérification, à traduire dans la conclusion (impossibilité ou réserve selon son étendue) ; il n'entre pas dans le délit d'obstacle, qui vise la certification des comptes [V L. 821-6 3° ; S, F09 § 14].

**Réponses tolérées**
- Une réponse qui fonde l'accès de l'écologue sur L. 821-60 en le qualifiant d'expert du commissaire aux comptes : 0,25 pt sur 0,5 si la lettre de mission est aussi invoquée.

**Erreurs fréquentes**
- Réserver le droit de vérification au seul signataire désigné par l'assemblée (`JUR-A01`).
- Développer la procédure pénale (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-6 3° ; NEP éléments probants § 10 ; NEP fraudes § 20 | Vérifications ; assistance ou représentation ; collaborateurs nommément désignés ; obstacle ; imprévisibilité | [V] (L. 821-60 relu le 27/12/2026) ; application : [S] | F09 § 5, § 14, § 47 ; F11 § 2, § 6.2, § 20.1 |
| Lettre de mission de la prestation ; LD 2026 § 4 | Accès de l'expert à une vérification contractuelle | [S] | F13 § 3, § 16 |

### 3.8 Nuitées et trésorerie : risques et assertions (1,5 pt)

**Risques d'anomalies significatives et assertions (1 pt ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Nuitées payées en espèces non enregistrées, ou détournées | 18 % d'espèces ; caisse tenue et comptée par la même personne ; brouillards non rapprochés du registre | Exhaustivité des produits ; existence de la caisse |
| Arrhes de séjours futurs enregistrées en produits | Plateforme ouverte en mars 2026 ; arrhes portées au compte 706 dès leur réception | Séparation des exercices ; réalité des produits de l'exercice |
| Produits mal évalués (tarif, double saisie d'une nuitée payée en partie en ligne et en partie au gîte) | Arrhes puis solde réglé au gîte | Mesure |
| Trésorerie inexacte à la clôture | Dépôts hebdomadaires, remises en cours et chèques non débités au 31/12 | Existence, exhaustivité (banque, caisse) |
| Subvention de la Région mal rattachée | Solde de 40 000 € versé en février 2027 | Séparation des exercices ; existence de la créance |

**Risque inhérent et risque lié au contrôle (0,5 pt)**
- **Risque inhérent élevé** sur les encaissements : espèces, six lieux éloignés, personnel saisonnier, forte volumétrie de petites opérations, **changement** de mode de réservation en cours d'année [V NEP principes § 10-13 ; F11 § 4.1] ; présomption de risque de fraude dans la comptabilisation des produits [V NEP fraudes § 19].
- **Risque lié au contrôle élevé** : aucune séparation des tâches dans les gîtes, comptage par le responsable lui-même, pas de rapprochement entre registre, brouillards et comptabilité, comptabilisation des arrhes en produits. Le cabinet ne s'appuie pas sur ces procédures : risque de non-détection à maintenir faible par des procédures de substance (question 3.9).

**Réponses tolérées**
- D'autres risques tirés des annexes, correctement reliés à des assertions.

**Erreurs fréquentes**
- Relier les arrhes à l'exhaustivité plutôt qu'à la séparation des exercices (`JUR-A01`).
- Énumérer des assertions sans lien avec le cas (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP éléments probants § 9 ; NEP fraudes § 19 | Composantes du risque ; assertions ; risque de fraude dans les produits | [V] ; application : [S] | F11 § 4.1, § 4.3, § 20.1 |

### 3.9 Procédures, rapprochement bancaire, nuitées et arrhes (2,5 pts)

**Procédures (0,75 pt : 0,25 pt par procédure reliée à son assertion, dans la limite de 0,75 pt)**
- **Comptages inopinés et simultanés** des six caisses à la clôture, rapprochés des brouillards et du compte 53 — *existence*.
- **Rapprochement** du registre de fréquentation et des fiches d'accueil avec les brouillards et les produits — *exhaustivité, réalité*.
- **Procédure analytique de substance** sur les nuitées (ci-dessous) — *exhaustivité, réalité, mesure*.
- **Examen du relevé de la plateforme** (date de réservation, date du séjour) et des encaissements de janvier 2027 — *séparation des exercices*.
- **Confirmation de la banque** et **vérification du rapprochement bancaire** au moyen du relevé de janvier 2027 — *existence, exhaustivité*.
- **Lecture de la convention** de la Région et du compte rendu d'activité ; encaissement de février 2027 — *existence de la créance, séparation des exercices*.

**Rapprochement bancaire (0,25 pt)** : 71 360 + 2 840 + 1 960 – 6 400 = **69 760 €**, égal au solde du compte 512. Les trois éléments en suspens sont dénoués par le relevé de janvier 2027 (crédits des 02/01 et 04/01, débit du 08/01) et la banque confirme le solde : **aucune anomalie**.

**Procédure analytique sur les nuitées (0,75 pt)**

| Étape | Calcul | Résultat |
|---|---|---:|
| Attente | 21 400 nuitées × 24 € | 513 600 |
| Écart sur le projet de comptes | 549 600 – 513 600 | + 36 000 (+ 7,0 %) |
| Rapport à l'écart acceptable | 36 000 / 5 000 | 7,20 |
| Équivalent en nuitées | 36 000 / 24 | 1 500 |
| Arrhes de séjours de 2027 | 5 000 × 24 × 30 % | 36 000 |
| Écart après correction | 513 600 – 513 600 | 0 |

L'écart, plus de sept fois l'écart acceptable, ne corrobore pas les produits : le cabinet doit l'élucider [V NEP procédures analytiques § 05, § 09]. Le relevé de la plateforme l'explique entièrement : les arrhes de 2026 pour des séjours de 2027 ont été prises en produits. Après correction, l'attente est corroborée.

**Anomalie et écriture (0,75 pt)**
- **Analyse** : sont rattachés à l'exercice les produits **acquis** à l'exercice ; les arrhes rémunèrent des nuitées qui seront fournies en 2027 : produits perçus avant la prestation, à reporter au compte 487 [V PCG art. 512-4, 1214-48]. Erreur de rattachement, non fraude.

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 706 | Prestations de services | 36 000 | |
| | 487 | Produits constatés d'avance | | 36 000 |

Libellé : arrhes encaissées en 2026 pour des séjours de 2027, reportées à l'exercice suivant (écriture X1, équilibrée à 36 000 €).

- **Appréciation** : 36 000 / 28 000 = **1,29 fois** le seuil de signification : anomalie **significative**. Le résultat passe de 66 000 € à **30 000 €** (– 54,5 %) ; les produits des nuitées sont ramenés à 513 600 €. L'anomalie porte sur un poste identifié et chiffré.

**Réponses tolérées**
- Une correction au crédit du compte 4191 « Clients - Avances et acomptes reçus sur commandes » plutôt que du compte 487, justifiée : points complets [V PCG art. 1214-41 ; F11 § 35].

**Erreurs fréquentes**
- Conclure à une fraude ou à une anomalie de la trésorerie, alors que les encaissements sont réels (`JUR-A06`).
- Écriture sans libellé ou non équilibrée (`JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 10 ; NEP procédures analytiques (A. 821-77) § 03-05, § 09 | Techniques ; attente ; écart acceptable ; élucidation | [V] ; application : [S] | F11 § 6.2, § 18.1, § 43 |
| PCG art. 512-4, 1214-41, 1214-48 ; liste des comptes du PCG 2026 | Produits acquis ; acomptes reçus ; produits constatés d'avance ; comptes 706, 487, 4191 | [V] | F11 § 18.2, § 35, § 39 |

### 3.10 L'opinion et la justification des appréciations (1,5 pt)

**Opinion (0,5 pt)** : l'anomalie a été **corrigée** dans les comptes arrêtés le 16/03/2027 ; le rapprochement bancaire, les caisses et la subvention n'appellent pas de remarque, aucune limitation ne subsiste : le cabinet a obtenu l'assurance raisonnable que les comptes ne comportent pas d'anomalies significatives. **Certification sans réserve** [V NEP rapport § 08 ; R. 821-180].

**Justification des appréciations (0,75 pt)**
- **Objet** : obligatoire pour toutes les entités dont les comptes sont certifiés, y compris l'association, qui n'est pas d'intérêt public ; elle permet au destinataire de **mieux comprendre l'opinion** ; elle consiste à **expliciter** les appréciations les plus importantes et à **motiver** l'opinion [V L. 821-53 al. 1 ; NEP justification hors EIP § 1-2, § 4-5].
- **Place** : une **partie distincte** du rapport ; en introduction, le cabinet précise que ces appréciations sont, selon son jugement, les plus importantes, qu'elles s'inscrivent dans l'audit des comptes pris dans leur ensemble et qu'il n'exprime **pas d'opinion sur des éléments pris isolément** [V NEP justification hors EIP § 6, § 10-12].
- **Contenu** : pour chaque appréciation, la description du sujet, avec un renvoi à l'annexe, et un **résumé des diligences** [V § 13]. Appréciations proposées, qui portent sur des règles de rattachement aux incidences majeures sur le résultat de l'association [V § 9] :
  - le **rattachement des produits des nuitées** et des arrhes reçues pour des séjours futurs (règle décrite dans l'annexe ; examen du relevé de la plateforme, procédure analytique, encaissements de janvier 2027) ;
  - le **rattachement des subventions d'exploitation**, dont le solde de la Région à recevoir (convention, compte rendu d'activité, encaissement de février 2027).
- Elle ne remplace pas une réserve et ne rend pas le cabinet dispensateur d'informations qui relèvent des dirigeants [V § 7-8].

**Sans correction (0,25 pt)** : anomalie significative non corrigée, aux incidences **clairement circonscrites** (produits des nuitées, produits constatés d'avance, résultat surévalué de 36 000 €) : **certification avec réserve pour désaccord**, dont le motif figure dans la partie « Fondement de l'opinion avec réserve », après communication au conseil d'administration [V NEP rapport § 06, § 09-10].

**Réponses tolérées**
- D'autres appréciations justifiées par le cas (estimation de la subvention à recevoir, présentation des produits) : points complets si la forme est respectée.

**Erreurs fréquentes**
- Formuler une observation, ou une réserve, sur des comptes corrigés (`JUR-A02`).
- Présenter la justification des appréciations comme réservée aux entités d'intérêt public, ou comme une opinion sur un poste isolé (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 08-10 ; C. com. R. 821-180 | Opinions ; réserve pour désaccord | [V] | F11 § 8.1-8.3 |
| C. com. L. 821-53 ; NEP justification hors EIP (A. 821-93) § 1-2, § 4-13 | Objet ; partie distincte ; formulation ; limites | [V] (texte relu le 27/12/2026) | F11 § 8.1, § 52 |

---

### Partie B – Durabilité (12 points)

### 3.11 La norme volontaire (2,5 pts)

**Ce qu'elle est et sa place par rapport aux ESRS (0,75 pt)**
- Adoptée par la Commission (règlement délégué (UE) 2026/1560), elle permet aux entreprises **non soumises** à la publication obligatoire, de **1 000 salariés au plus**, de publier volontairement des informations en matière de durabilité, notamment pour répondre aux besoins des banques, des investisseurs, des grandes entreprises clientes et pour mieux gérer leurs questions de durabilité [V règl. 2026/1560 art. 2 ; norme volontaire § 1-2].
- Elle couvre les **mêmes questions** que les ESRS, de façon **proportionnée**, en cohérence avec eux ; contrairement aux ESRS, elle **n'impose aucune obligation légale** de publication [V norme volontaire § 3-4] et ne repose pas sur une analyse de double matérialité [S, F12 § 29].
- « Volontaire » qualifie la norme ; c'est la **convention** de la Région qui oblige l'association à l'appliquer, à titre contractuel [S]. Les ESRS ne sont pas exigés d'une association non soumise ; ils seraient disproportionnés.

**Structure (1 pt)**
- **Module de base** : rubriques **B1** (base de préparation) et **B2** (pratiques, politiques et initiatives), indicateurs **B3 à B11** (énergie et émissions, pollution, biodiversité, eau, ressources et déchets, personnel, santé et sécurité, rémunération et formation, corruption) ; exigence minimale [V norme volontaire § 6 a) ; F12 § 42].
- **Module complet** : points de données s'ajoutant à B1-B11 (C1 à C9), susceptibles d'être demandés par les banques, les investisseurs et les clients ; le module de base est un **préalable** [V § 6 b), § 7].
- **Option** : B1 indique l'option retenue (A : module de base ; B : module de base et module complet) et une déclaration explicite de conformité ; un module s'applique **dans son intégralité** [V § 27 a)].
- **« Si applicable »** : certaines informations ne sont à publier que dans des circonstances particulières décrites par la rubrique ; si elles sont omises, leur publication est **présumée non applicable** [V § 8, § 15, § 27 a)].

**Application aux deux interrogations du président (0,75 pt)**
- **Pollution** : la rubrique B4 ne s'applique que si l'entreprise est tenue de déclarer ses émissions de polluants aux autorités ou les déclare dans un système de management environnemental [V § 34] ; l'association n'est dans aucun de ces cas : son silence est conforme, l'omission étant présumée « non applicable ».
- **Module complet** : l'option A suffit à la convention de la Région ; le module complet est facultatif. L'association doit en revanche publier **toutes** les informations du module de base qui la concernent, en particulier, au titre de B5, ses sites situés à l'intérieur ou à proximité d'une zone sensible (questions 3.12 et 3.14) [V § 27 a), § 35].

**Réponses tolérées**
- Une présentation de la place de la norme volontaire qui mentionne l'EFRAG et le sigle « VSME » : points complets.

**Erreurs fréquentes**
- Présenter la norme volontaire comme une version allégée obligatoire des ESRS, ou calculer l'assujettissement de l'association (`JUR-A05`).
- Confondre le principe du « si applicable » avec une faculté de ne pas publier une information qui concerne l'entité (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. délégué 2026/1560 art. 2 ; norme volontaire § 1-8, § 15, § 27, § 34-35 | Objectifs ; place ; modules ; option ; « si applicable » ; pollution ; biodiversité | [V] (§ 6-8, § 15, § 27, § 34-35 relus le 27/12/2026) ; caractère contractuel de l'obligation : [S] | F12 § 4, § 29, § 42, § 44, § 47 |

### 3.12 Caractéristiques qualitatives et information sur les sites (2,5 pts)

**Les caractéristiques (1 pt)** : l'entreprise communique des informations **pertinentes, fidèles, comparables, compréhensibles et vérifiables** [V norme volontaire § 11]. Leur contenu, défini par les ESRS et repris par les lignes directrices de la H2A [V ESRS 1 (2026) appendice B, QC1, QC5-QC10, QC13, QC16 ; LD 2026 § 2 ; F12 § 5, § 17, § 27] :
- **pertinence** : l'information est susceptible d'influer sur les décisions des utilisateurs ;
- **représentation fidèle** : description **complète**, **neutre** (ni orientée, ni minimisée) et exacte ;
- **comparabilité** : comparaison possible avec les périodes précédentes et avec d'autres entités, en particulier du même secteur, ce qui suppose des définitions communes ;
- **vérifiabilité** : possibilité de corroborer l'information ou les sources utilisées ;
- **compréhensibilité** : information claire et concise, qu'un utilisateur raisonnablement averti peut assimiler.

**L'exigence relative à la biodiversité (0,5 pt)** : si l'entreprise a des sites **à l'intérieur ou à proximité** d'une zone sensible sur le plan de la biodiversité, elle les indique avec le **nom de la zone** [V norme volontaire § 35]. La norme définit la **zone sensible** (zones protégées, dont Natura 2000 et les zones protégées par le droit national) et la **proximité** : un site qui **chevauche** partiellement une telle zone **ou qui lui est adjacent** ; pour un site qui n'est ni dedans ni adjacent, l'entreprise **peut** définir une zone d'influence [V norme volontaire, appendice A]. La superficie n'est pas exigée : c'est une **information complémentaire**, admise si elle est elle-même fidèle [V § 13].

**Appréciation (1 pt)**
- **Note de méthode** : elle ne retient que les parcelles situées « au moins en partie à l'intérieur » d'une zone, ce qui exclut les sites **adjacents** que la définition inclut ; elle substitue une définition propre à celle de la norme : l'information n'est **ni complète ni neutre** (elle minimise la présence de l'association près des zones), et elle n'est **pas comparable** avec celle des entités qui appliquent la définition.
- **Pertinence** : pour la Région, financeur public, et pour les marcheurs, la présence de gîtes près des tourbières et des gorges est une information utile ; le principe du « si applicable » joue contre l'association : le lecteur **présume** que les autres gîtes ne sont pas concernés.
- **Vérifiabilité** : la position des sites se vérifie sur les cartes publiques et par une visite ; c'est ce qui permet au cabinet de relever l'omission (question 3.14).
- **Compréhensibilité** : l'information complémentaire (2,90 ha, 32,2 %) est claire, mais, calculée sur deux sites seulement, elle donne une image trompeuse et doit suivre la même définition.
- La biodiversité est ici une **information à vérifier** ; l'association n'a pas à concevoir d'indicateur nouveau.

**Réponses tolérées**
- Les caractéristiques présentées dans les termes de la norme volontaire seuls (pertinentes, fidèles, comparables, compréhensibles, vérifiables), si leur application est juste : points complets.

**Erreurs fréquentes**
- Valider la note de méthode parce que l'association est libre de définir ses critères (`JUR-A01`).
- Proposer de mesurer la biodiversité des parcelles ou de concevoir un indicateur (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Norme volontaire § 11, § 13, § 15, § 35 ; appendice A (zone sensible, « à proximité ») | Caractéristiques ; informations complémentaires ; B5 ; définitions | [V] (§ 35 et appendice A relus le 27/12/2026) ; application : [S] | F12 § 29, § 42, § 45, § 47 |
| ESRS 1 (2026) appendice B ; LD 2026 § 2 | Contenu des caractéristiques qualitatives | [V] ; application par analogie à la norme volontaire : [S] | F12 § 5, § 17, § 27 |

### 3.13 La vérification demandée par la Région (2 pts)

**Objectif (0,75 pt)**
- La vérification est une **prestation** du cabinet [V L. 821-2 IV], définie par la lettre de mission du 20/10/2026 [V R. 821-195] : le cabinet conclut sur la **conformité** des informations environnementales (B3 à B7 et superficie complémentaire) à la norme volontaire et à la note de méthode ; les autres informations ne sont pas vérifiées. La norme volontaire n'exige aucune assurance : c'est la convention de la Région qui la demande [V règl. 2026/1560 considérant 5].
- Les lignes directrices de la H2A, appliquées par analogie, ne laissent ici qu'un axe pertinent, celui des **informations** : pas d'analyse de double matérialité, ni taxonomie, ni balisage [V LD 2026 § 2 ; S, F13 § 11].
- Le rapport est adressé au **président** ; l'association le transmet à la Région, qui en est l'utilisatrice sans être partie au contrat.

**Assurance limitée et audit des comptes (0,75 pt)**

| | Audit des comptes | Vérification des informations environnementales |
|---|---|---|
| Assurance | **Raisonnable** : élevée, non absolue | **Limitée** : moins élevée |
| Travaux | Procédures étendues en réponse aux risques | Vérifications moindres en nature, en étendue et en durée |
| Conclusion | Forme **positive** (comptes réguliers et sincères, image fidèle) | Forme **négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… ») |

[V NEP principes § 08 ; LD 2026, « Niveau d'assurance » ; F13 § 2.3]. Le rapport ne « garantit » ni l'exactitude de toutes les informations du rapport ni le **respect de la biodiversité** : il ne porte que sur la conformité des informations vérifiées, non sur la performance de l'association [V L. 821-55 ; S].

**La certification légale (0,5 pt)** : la loi impose la certification aux seules entités **tenues de publier** : désignation par l'organe compétent pour six exercices, professionnel inscrit sur la liste de la durabilité ou organisme tiers indépendant, avis sur le processus, les informations, la taxonomie et, à terme, le balisage, rapport adressé à l'organe appelé à statuer sur les comptes [V L. 232-6-3 III ; L. 821-40, L. 821-44 ; L. 821-54 II ; LD 2026 § 2, § 17]. Ici : un contrat, un professionnel choisi par l'association, des informations limitées, un rapport au président. Ce n'est pas « la même chose » [S].

**Réponses tolérées**
- Une présentation sans tableau couvrant la nature de l'assurance, l'étendue des travaux et la forme de la conclusion : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une garantie ou comme une assurance raisonnable (`JUR-A01`).
- Qualifier la vérification de certification légale (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195, L. 821-55 ; règl. 2026/1560 considérant 5 ; LD 2026 § 2, « Niveau d'assurance » ; NEP principes § 08 | Prestation ; assurance limitée ; forme négative | [V] ; application à une vérification demandée par un financeur : [S] | F13 § 2, § 11 ; F12 § 29 |
| C. com. L. 232-6-3 III, L. 821-40, L. 821-44, L. 821-54 II ; LD 2026 § 17 | Certification légale : champ, désignation, axes, rapport | [V] | F13 § 1, § 2.1-2.2, § 4 |

### 3.14 Procédures sur les sites et constats (3 pts)

**Procédures (1,5 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,5 pt)**
- **Prise de connaissance** de l'association et de ses sites (activités, localisation, bâtiments détenus ou mis à disposition) — *identifier les informations à risque* [V LD 2026 § 5-6].
- **Lecture de la note de méthode** et comparaison avec la définition de la norme volontaire — *apprécier si le critère retenu est conforme au référentiel*.
- **Rapprochement** de la liste des six gîtes et de leurs superficies avec les **actes et le cadastre**, et avec la liste de B1 — *exhaustivité des sites et exactitude des superficies*.
- **Superposition** de la géolocalisation des gîtes et des **cartes publiques des zones protégées** — *exhaustivité de l'information B5*.
- **Visite des sites avec l'écologue** — *corroborer par l'observation la situation des parcelles (chevauchement, limite commune)* [V LD 2026 § 3, § 12 ; S].
- **Entretiens** avec la directrice et le président — *comprendre la méthode et les motifs de l'exclusion*.
- **Recalcul** du nombre de sites, des superficies et des pourcentages publiés — *exactitude*.
- **Cohérence** avec les comptes (terrains et bâtiments des cinq gîtes détenus ; bâtiment du gîte n° 1 mis à disposition) et lecture d'ensemble du rapport — *connectivité* [V norme volontaire § 23 ; LD 2026 § 11].
- **Lettre d'affirmation** du président — *déclarations sur l'exhaustivité des sites*.

**Recalcul (1 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Sites publiés | gîtes n° 2 et n° 5 | 2 sur 6 |
| Superficie publiée | 1,80 + 1,10 | 2,90 ha (32,2 % de 9,00 ha) |
| Sites à publier | gîtes n° 2, 3, 5 et 6 | 4 sur 6 (66,7 %) |
| Superficie à publier | 1,80 + 2,60 + 1,10 + 2,20 | 7,70 ha |
| Part de la superficie totale | 7,70 / 9,00 | 85,6 % |
| Superficie omise | 2,60 + 2,20 | 4,80 ha |
| Part de la superficie omise par rapport à la superficie publiée | 4,80 / 2,90 | 165,5 % |

**Constats et conclusion (0,5 pt)**
- Les superficies de la liste concordent avec les actes et le cadastre (9,00 ha) ; les gîtes n° 2 et n° 5 sont correctement déclarés.
- Les gîtes n° 3 et n° 6, **limitrophes** du site Natura 2000 des gorges, sont « à proximité » au sens de la norme : leur omission est une **erreur d'application de la définition**, non une question d'appréciation.
- Le gîte n° 4, à 1,2 km et séparé de la zone, n'est ni dedans ni adjacent ; l'association n'a défini aucune zone d'influence, ce que la norme permet sans l'imposer : il n'est pas à déclarer.
- L'omission porte sur **deux sites** et modifie la superficie publiée de **165,5 %**, au-delà du seuil de 5 % : elle est **importante** au sens de la lettre de mission. Le président refuse de corriger (question 3.15).

**Réponses tolérées**
- Une part omise exprimée par rapport à la superficie à publier (4,80 / 7,70 = 62,3 %), si la base est indiquée : points complets.
- L'ajout du gîte n° 4 par prudence : 0,25 pt de moins au plus, la norme n'imposant pas de zone d'influence.

**Erreurs fréquentes**
- Refaire l'inventaire écologique des sites au lieu de vérifier l'information publiée (`JUR-A05`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3, § 5-6, § 8, § 11-12 ; norme volontaire § 23, § 35, appendice A | Démarche ; informations à risque ; éléments suffisants et appropriés ; cohérence ; définitions | [V] ; application : [S] | F13 § 3, § 8, § 27 ; F12 § 47 |

### 3.15 La conclusion sur les informations vérifiées (2 pts)

**Conclusion (1 pt)** : l'omission de deux sites, **non corrigée**, est d'une importance telle qu'elle remet en cause la conformité de l'information B5 et de la superficie complémentaire ; ses incidences sont **clairement circonscrites** (une rubrique, deux sites identifiés, 4,80 ha chiffrés), les autres informations vérifiées (B3, B6, B7) étant conformes ; une réserve suffit à éclairer la Région. **Avis de conformité assorti d'une réserve motivée** : « sous la réserve décrite ci-après, nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes de nature à remettre en cause la conformité des informations vérifiées… », la réserve exposant l'omission des gîtes n° 3 et n° 6 et la superficie corrigée [V LD 2026 § 17, annexe 2 ; F13 § 4.2-4.3].

**Pourquoi pas les autres (0,5 pt)**
- **Avis de conformité** : impossible, une omission importante n'est pas corrigée.
- **Avis de non-conformité** : il supposerait des incidences non circonscrites (une erreur qui commanderait l'ensemble des informations) ; ici, l'erreur est isolée.
- **Impossibilité d'émettre un avis** : elle suppose une limitation ; le cabinet et l'écologue ont eu accès à tout.
- L'argument du président (« en bordure ») est contredit par la définition, qui inclut les sites adjacents.

**Comparaison avec l'opinion sur les comptes (0,5 pt)** : sur les comptes, l'anomalie des arrhes a été **corrigée** : **certification sans réserve**, avec la justification des appréciations (question 3.10) ; sur les informations environnementales, l'omission ne l'est pas : **réserve motivée**. Les deux conclusions suivent la même grille (erreur corrigée ou non, importance, caractère circonscrit), avec des assurances différentes (raisonnable, limitée), des référentiels différents (règles comptables, norme volontaire), des fondements différents (loi, contrat) et deux rapports distincts (assemblée générale ; président, puis Région). La réserve ne se reporte pas sur les comptes ; il appartient à la Région d'en tirer les conséquences pour sa subvention de 2027.

**Réponses tolérées**
- Une réserve qualifiée « pour désaccord », si le vocabulaire officiel de l'avis est par ailleurs repris : points complets.

**Erreurs fréquentes**
- Retenir une impossibilité d'émettre un avis, qui suppose une limitation (`JUR-A02`).
- Formuler une observation, qui ne modifie pas la conclusion, à la place d'une réserve (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; réserve motivée ; forme négative | [V] ; qualification : [S] | F13 § 4.2-4.4, § 11, § 27 |
| NEP rapport § 08 ; NEP justification hors EIP | Certification sans réserve ; justification des appréciations | [V] | F11 § 8.1, § 52 |
