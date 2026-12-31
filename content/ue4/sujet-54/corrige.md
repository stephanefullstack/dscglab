# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 54

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 31/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex157_consolidation_anc_premiers_comptes_filiale_indirecte_mee_directe_indirecte_developpement_conversion_mad_ecart_acquisition` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.11 | `exercices/ex158_fusion_filiale_90_valeur_comptable_renonciation_partielle_boni_decompose_soulte_reconstitution` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex159_audit_ventes_sas_emballages_suppleant_fraude_remises_observation_durabilite_chaine_valeur_recycle` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Prudence et neutralité : provision pour hausse des prix, provision pour années difficiles | `2.1.a` Cadre conceptuel de l'IASB | 2,5 |
| 1.2 Premier exercice d'obligation, référentiel, comparatif | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Périmètre : filiale d'une filiale, entité détenue par la mère et par une filiale | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 TUBRAVEL : intégration globale ou mise en équivalence | `2.1.d` Conséquences des méthodes de consolidation sur l'information | 2,5 |
| 1.5 Rapprochement des comptes réciproques | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 Dérogatoires et provision pour hausse des prix de FUMÉLIOR | `2.2.b` Retraitements préparatoires (provisions réglementées) | 2,5 |
| 1.7 Coûts de développement de CALDORNE | `2.2.c` Retraitements d'homogénéisation | 4,5 |
| 1.8 Conversion des comptes de CALDORNE Maroc | `2.2.e` Conversion des comptes des entités étrangères | 4,5 |
| 1.9 Marge sur stocks vendue par TUBRAVEL, dividende, réciproques | `2.2.f` Comptes réciproques et résultats internes | 4 |
| 1.10 a Coût d'acquisition, actif net réévalué, écart d'acquisition, minoritaires | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.10 b Traitement de l'écart d'acquisition ; écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 2 |
| 1.11 a CALDORNE retraitée ; partage des quatre filiales | `2.2.h` Partage des capitaux propres | 4 |
| 1.11 b Mise en équivalence de POSÉLIA | `2.2.h` Partage des capitaux propres | 1 |
| 1.11 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.12 Compte de résultat consolidé selon le modèle de l'ANC | `2.3.a` Documents de synthèse consolidés | 4,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `ECV` = écart de conversion de l'entité ; `ECV_G` / `ECV_M` = écarts de conversion, part du groupe / des minoritaires ; `EA` = écart d'acquisition ; `AMO_EA` = amortissements de l'écart d'acquisition ; `DOT_EA` = dotations aux amortissements des écarts d'acquisition (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.FUMELIOR` : réserves de FUMÉLIOR ; `261.FUMELIOR` : titres détenus par FUMÉLIOR). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Prudence et neutralité (2,5 pts)

- **Notion (0,75).** Selon le cadre conceptuel de l'IASB de 2018, une image fidèle suppose une information, dans toute la mesure du possible, **complète, neutre et exempte d'erreurs**. La **neutralité**, absence de parti pris dans le choix ou la présentation de l'information, est **soutenue par la prudence**, définie comme **l'exercice de la précaution lorsque des jugements sont portés dans des conditions d'incertitude**. La prudence **ne permet ni la surévaluation ni la sous-évaluation** des actifs, des passifs, des produits ou des charges [V cadre de 2018, résumé officiel, p. 6 ; F03 § 20.2 ; neutralité : IAS 8 § 10 b) iii), F03 § 12]. Elle guide une estimation incertaine ; elle n'autorise pas à se constituer des réserves.
- **Provision pour hausse des prix (0,75).** Elle est dotée parce que la législation fiscale permet de déduire une partie de la hausse du coût des stocks, non parce qu'un passif existe : aucune obligation envers un tiers, aucune perte sur les tôles en stock. La garder minorerait délibérément le résultat et les capitaux propres consolidés : c'est un parti pris, contraire à la neutralité [application S de F03 § 20.2]. Le règlement de l'ANC tire la même conséquence : l'incidence des écritures passées pour la seule application des législations fiscales, dont les provisions réglementées, est **éliminée** [V art. 272-1, p. 53 ; F04 R1]. Seul subsiste l'**impôt différé passif** né de l'élimination (impôt dû lors de la reprise), qui est une obligation réelle (question 1.6).
- **Provision « pour les années difficiles » (0,75).** Un passif est une obligation envers un tiers, née d'un événement passé, dont il est probable ou certain qu'elle provoquera une sortie de ressources sans contrepartie [V PCG art. 321-1, p. 34] ; le cadre de 2018 retient une obligation actuelle que l'entité n'a pas la capacité pratique d'éviter [V résumé, p. 8]. Une baisse attendue des commandes ne crée aucune obligation : rien n'oblige CALDORNE à payer qui que ce soit en 2027. **Les pertes d'exploitation futures ne sont pas provisionnées** [V PCG art. 322-12, p. 36 ; F03 § 35.2]. Doter 300 000 € surévaluerait les passifs et les charges de 2026 et reporterait du résultat sur 2027, au moment de la reprise : la prudence ne l'autorise pas, IAS 37 § 43 exclut aussi les provisions excessives [V ; F03 § 12].
- **Réponse (0,25).** Refuser les deux propositions. Le risque de ralentissement se décrit dans le rapport sur la gestion du groupe ou dans l'annexe ; la confiance des lecteurs, dont le fonds lui-même, repose sur des comptes neutres.

**Réponses tolérées** : référence à la seule définition du passif pour la seconde proposition, si le lien avec la prudence est fait ; mention des pertes futures « non provisionnables » sans l'article.

**Erreurs fréquentes** : approuver les provisions « par prudence » ; confondre prudence et pessimisme ; oublier que l'élimination de la provision fait naître un impôt différé passif ; réponse théorique sans application aux deux propositions (`JUR-F06`, `JUR-F07`).

**Références** : cadre conceptuel de 2018, résumé officiel, p. 6 et 8 [V pour ce qu'il énonce] ; IAS 8 § 10, IAS 37 § 43 [V] ; PCG art. 321-1, 322-12 [V p. 34-36] ; ANC 2020-01, art. 272-1 [V p. 53] ; F03 § 12, § 20.2, § 35.2 ; F04 R1.

---

### 1.2 Premier exercice d'obligation (2,5 pts)

- **Condition (0,5).** Les sociétés commerciales établissent et publient des comptes consolidés dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V L. 233-16 I ; F03 § 1.1]. CALDORNE, SAS, est une société commerciale [V L. 210-1 ; F03 § 37.1] ; elle contrôle FUMÉLIOR, CALDORNE Maroc et PELLONDE (majorité des droits de vote), et TUBRAVEL par l'intermédiaire de FUMÉLIOR (question 1.3). Le contrôle est la **condition** de l'obligation ; l'exemption s'apprécie ensuite.
- **Exemptions et seuils (1).**
  - CALDORNE n'est incluse dans les comptes consolidés d'aucune entreprise (famille sans membre au-delà de 30 %, fonds à 18 %, cadres) : l'exemption du 1° de L. 233-17 ne joue pas.
  - Reste l'exemption du 2° : l'ensemble est exempté s'il **n'est pas un grand groupe**, c'est-à-dire s'il ne dépasse pas, à la clôture, deux des trois seuils (total du bilan **30 000 000 €**, chiffre d'affaires net **60 000 000 €**, **250** salariés en moyenne) [V L. 230-2, D. 230-2 ; F03 § 1.1]. Aucune société du groupe ne relève de L. 123-16-2, qui ferait tomber l'exemption. Surtout, **les seuils sont réputés franchis à la date de clôture de deux exercices consécutifs** [V D. 230-2, dernier alinéa ; F03 § 28.1] :

| Clôture | Total du bilan | Chiffre d'affaires | Salariés | Seuils dépassés |
|---|---:|---:|---:|---:|
| 31/12/2024 | 49 100 000 | 58 700 000 | 244 | 1 (bilan) |
| 31/12/2025 | 52 400 000 | 63 800 000 | 296 | 3 |
| 31/12/2026 | 58 900 000 | 71 240 000 | 360 | 3 |

  En 2025, l'ensemble franchit les seuils pour la première fois : il n'est pas encore un grand groupe et reste exempté. En 2026, deuxième clôture consécutive au-dessus de deux seuils : l'exemption tombe. Le président a raison sur la taille, pas sur la conséquence : **l'obligation commence avec les comptes de 2026** [application S, F03 § 28.1, § 37.1].
- **Référentiel (0,5).** Non cotée, CALDORNE n'est pas tenue d'appliquer les IFRS adoptées par l'Union, réservées aux sociétés dont les titres sont admis sur un marché réglementé [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2]. Elle applique le **règlement ANC n° 2020-01** ou peut **opter** pour les normes internationales adoptées par règlement de la Commission européenne [V L. 233-24 ; F03 § 1.2]. Elle a retenu le règlement de l'ANC.
- **Comparatif et premiers comptes (0,5).** Un groupe préexistant nouvellement soumis à l'obligation peut présenter ses premiers comptes consolidés **sans comparatif** [V art. 121-3, p. 10 ; F03 § 28.3] : il n'est pas nécessaire de reconstituer des comptes consolidés de 2025, et le manuel ne le fait pas. En revanche, le règlement s'applique **de façon rétrospective** : les ajustements des exercices antérieurs sont comptabilisés dans les capitaux propres du bilan d'ouverture de 2026 [V art. 121-1, p. 9 ; F03 § 28.3]. C'est pourquoi les retraitements portent sur les réserves pour leur part antérieure à 2026 (questions 1.6, 1.7, 1.9).

**Réponses tolérées** : comparatif présenté comme facultatif sans citer l'article ; mention de l'obligation de publier un rapport sur la gestion du groupe.

**Erreurs fréquentes** : conclure à l'obligation dès 2025 (un seul exercice examiné) ; croire qu'une SAS familiale non cotée échappe à l'obligation ; présenter les IFRS comme obligatoires ; utiliser les seuils périmés (24, 48, 250) (`JUR-F06`, `JUR-F07`).

**Références** : C. com. L. 210-1, L. 230-2, L. 233-16, L. 233-17, L. 233-24, D. 230-2 [V] ; règlement (CE) n° 1606/2002, art. 4 [V] ; ANC 2020-01, art. 121-1, 121-3 [V p. 9-10] ; F03 § 1.1, § 1.2, § 28.1, § 28.3, § 37.1.

---

### 1.3 Périmètre (3 pts)

**Tableau (1,5)**

| Société | Contrôle | Nature | Méthode | Intérêt du groupe | Intérêts minoritaires |
|---|---:|---|---|---:|---:|
| FUMÉLIOR | 70 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 70 % | 30 % |
| TUBRAVEL | 60 % | contrôle exclusif (par FUMÉLIOR) | intégration globale | 42 % | 58 % |
| CALDORNE Maroc | 85 % | contrôle exclusif | intégration globale | 85 % | 15 % |
| PELLONDE | 80 % | contrôle exclusif, depuis le 01/01/2026 | intégration globale | 80 % | 20 % |
| POSÉLIA | 35 % | influence notable | mise en équivalence | 29 % | 6 % |

- **TUBRAVEL (0,75).** Le pourcentage de contrôle additionne les droits de vote détenus directement par la consolidante et par les entités qu'elle contrôle exclusivement, **sans multiplication** [V art. 211-6, p. 14 ; F03 § 4.1] : CALDORNE contrôle FUMÉLIOR, qui détient 60 % de TUBRAVEL et nomme son président : contrôle 60 %, contrôle exclusif du groupe [V L. 233-16 II 1°, détention directe ou indirecte de la majorité des droits de vote]. Le pourcentage d'intérêt mesure les droits du groupe sur les capitaux propres et le résultat : **70 % × 60 % = 42 %** ; les minoritaires détiennent 58 % (40 % des associés directs et 30 % × 60 % = 18 % des minoritaires de FUMÉLIOR) [S F03 § 4.1, § 31.3].
- **POSÉLIA (0,75).** Contrôle : 15 % (CALDORNE) + 20 % (FUMÉLIOR, contrôlée) = **35 %**. L'influence notable est présumée à partir de 20 % des droits de vote [V art. 211-5, p. 13 ; F03 § 2] ; elle est confirmée par les deux sièges sur six au comité stratégique, qui arrête budget et tarifs. Le groupe n'a ni la majorité des voix (les fondateurs détiennent 65 %) ni celle du comité, et aucun pacte n'organise de contrôle partagé : **mise en équivalence** [V art. 221-1, 221-4 ; F03 § 3]. Intérêt : 15 % + 70 % × 20 % = **29 %** ; les 6 % restants (35 – 29) reviennent aux minoritaires de FUMÉLIOR [S F03 § 4.1, § 26.3]. La valeur d'équivalence porte sur 35 % des capitaux propres de POSÉLIA, partagés 29 / 6 (question 1.11 b) : le règlement exige que les titres mis en équivalence, les capitaux propres, le résultat et les intérêts minoritaires ne dépendent pas de la méthode de consolidation retenue [V art. 262-2, p. 49 ; F03 § 26.3].

**Réponses tolérées** : pour POSÉLIA, « sans objet », 65 % (associés extérieurs au groupe) ou 71 % (100 – 29) dans la colonne des intérêts minoritaires, si le partage 29 / 6 de la quote-part de 35 % apparaît à la question 1.11 b ; contrôle de TUBRAVEL présenté comme « indirect ».

**Erreurs fréquentes** : multiplier les pourcentages pour mesurer le contrôle (42 % au lieu de 60 %) et en déduire une mise en équivalence de TUBRAVEL ; calculer l'intérêt de POSÉLIA à 35 % ; mettre en équivalence POSÉLIA pour les seuls 15 % détenus par CALDORNE (`JUR-F07`, `JUR-G04`).

**Références** : C. com. L. 233-16 II [V] ; ANC 2020-01, art. 211-5, 211-6, 221-1, 221-4, 262-2 [V p. 13-19, 49] ; F03 § 2, § 3, § 4.1, § 26.3, § 31.3.

---

### 1.4 TUBRAVEL : intégration globale ou mise en équivalence (2,5 pts)

- **Pourquoi l'emprunt figure en totalité (1).** La méthode dépend du **contrôle**, non du pourcentage d'intérêt. Le groupe contrôle TUBRAVEL (60 % des voix, par FUMÉLIOR) : il décide de son activité et de son financement. L'intégration globale cumule **100 %** de ses actifs, de ses dettes, de ses produits et de ses charges, puis attribue aux intérêts minoritaires leur part (58 %) des capitaux propres et du résultat [V art. 221-2, p. 18-19 ; F03 § 3, § 21.2]. Les 42 % mesurent la part du groupe dans l'actif net de TUBRAVEL, pas son pouvoir : l'emprunt de 1 600 000 € est une dette d'une société que le groupe dirige. La mise en équivalence est réservée à l'influence notable [V art. 221-1] : elle n'est pas un choix ouvert pour une filiale contrôlée.
- **Chiffrage d'une mise en équivalence (1).** Elle remplacerait les actifs et les passifs de TUBRAVEL par une ligne « titres mis en équivalence » (60 % des capitaux propres retraités, 60 % × 1 755 000 = 1 053 000 €) [V art. 221-4 ; F03 § 3] :

| Indicateur 2026 | Intégration globale (comptes du groupe) | Mise en équivalence | Variation |
|---|---:|---:|---:|
| Chiffre d'affaires consolidé | 71 240 000 | 66 120 000 | – 5 120 000 (– 7,2 %) |
| Dettes financières consolidées | 11 840 000 | 10 240 000 | – 1 600 000 (– 13,5 %) |

  Le chiffre d'affaires de TUBRAVEL est de 6 400 000 €, mais ses ventes à CALDORNE (1 280 000 €) sont déjà éliminées : seules ses ventes à des tiers, 5 120 000 €, disparaîtraient ; les conduits revendus par CALDORNE restent dans son chiffre d'affaires.
- **Résultat (0,5).** Le **résultat part du groupe ne changerait pas** : 42 % × 385 000 = 161 700 € dans les deux méthodes (la quote-part de 60 % × 385 000 = 231 000 € reviendrait pour 161 700 € au groupe et pour 69 300 € aux minoritaires de FUMÉLIOR). Le résultat de l'ensemble consolidé baisserait de la part des associés directs de TUBRAVEL (40 % × 385 000 = 154 000 €). Lecture pour la banque : l'intégration globale montre tout l'endettement que le groupe pilote ; une mise en équivalence le masquerait.

**Réponses tolérées** : variation du chiffre d'affaires calculée sur 6 400 000 € si le candidat signale l'élimination des ventes internes (0,25 retenu) ; quote-part calculée sans la ventiler.

**Erreurs fréquentes** : accepter le raisonnement de la banque (42 % des dettes) ; confondre pourcentage d'intérêt et méthode ; affirmer que la mise en équivalence diminuerait le résultat part du groupe (`JUR-F02`, `JUR-F07`).

**Références** : ANC 2020-01, art. 221-1, 221-2, 221-4 [V p. 18-19] ; F03 § 3, § 21.2.

---

### 1.5 Rapprochement des comptes réciproques (2,5 pts)

- **Analyse des écarts (0,75).**
  - **TUBRAVEL (24 000 €)** : les conduits ont quitté l'usine le 30/12/2026 ; selon les conditions de vente, la propriété et les risques sont transférés au départ de l'usine. La vente de TUBRAVEL et sa créance sont exactes ; **CALDORNE a omis** l'achat, la dette et le stock en cours d'acheminement. L'écart sur les ventes et l'écart sur les soldes sont le même fait.
  - **PELLONDE (6 000 €)** : facture émise le 29/12/2026 pour un transport réalisé en décembre ; la charge et la dette sont de 2026. **CALDORNE a omis** une facture non parvenue.
- **Qui corrige et comment (1).** Les réciproques sont éliminés **en totalité** [V art. 251-1, p. 45] ; le règlement ne prévoit pas d'éliminer une différence en résultat. Avant l'élimination, l'écart est analysé sur pièces et **la société qui n'a pas enregistré l'opération corrige** [S F04 § 27.2 ; manuel]. Les comptes de CALDORNE n'étant pas arrêtés, elle enregistre les corrections dans ses comptes de 2026, puis transmet sa liasse définitive :

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C1 – 31/12/2026 – Conduits en cours d'acheminement (journal de CALDORNE) | 607 Achats de marchandises | 24 000 | |
| | 38 Stocks en voie d'acheminement | 24 000 | |
| | 401 Fournisseurs – TUBRAVEL | | 24 000 |
| | 6037 Variation des stocks de marchandises | | 24 000 |
| C2 – 31/12/2026 – Transport refacturé par PELLONDE (journal de CALDORNE) | 6242 Transports sur ventes | 6 000 | |
| | 408 Fournisseurs – Factures non parvenues | | 6 000 |

  La première correction est sans effet sur le résultat (l'achat est compensé par le stock) ; la seconde diminue le résultat de CALDORNE de 6 000 € avant impôt, déductible en 2026 (les montants de l'annexe 1.10 en tiennent compte). Les soldes concordent ensuite : 1 280 000 € de ventes de conduits et 184 000 € de dette envers TUBRAVEL ; 426 000 € d'opérations et 42 000 € de dettes (401 et 408) envers PELLONDE. Le lot en transit entre dans le stock de conduits de CALDORNE (240 000 €) et donc dans la marge interne (question 1.9).
- **Réponse à Mme BESSIÈRE (0,25).** Sa proposition laisserait 24 000 € de créance sans dette en face et 6 000 € de produit de PELLONDE sans charge chez CALDORNE ; porter la différence en résultat consolidé fausserait le résultat, les stocks et les dettes. Les écarts s'expliquent et se corrigent, ils ne s'éliminent pas.
- **Place dans le processus (0,5).** Collecte des liasses à la même date, selon les méthodes du groupe ; **rapprochement et ajustement des réciproques** ; retraitements d'homogénéisation et élimination des écritures fiscales (questions 1.6 et 1.7) ; conversion des comptes de CALDORNE Maroc (question 1.8) ; cumul ; élimination des opérations internes, dont les réciproques rapprochés et les marges (question 1.9) ; élimination des titres et partage (questions 1.10 et 1.11) ; états de synthèse (question 1.12) [S F04 § 1]. Le rapprochement intervient tôt : une liasse corrigée après coup obligerait à refaire les étapes suivantes.

**Réponses tolérées** : correction présentée comme un ajustement de la liasse en consolidation (et non dans les comptes individuels), avec impôt différé actif de 1 500 € sur la facture si le candidat suppose les comptes de CALDORNE arrêtés ; stock en transit inscrit au compte 37.

**Erreurs fréquentes** : éliminer les montants déclarés par la seule société créancière ou débitrice ; passer les écarts en résultat ; oublier le stock en transit et donc la marge qu'il contient (`JUR-G01`, `JUR-F07`).

**Références** : ANC 2020-01, art. 251-1 [V p. 45] ; F04 § 1, R14, § 27.2.

---

### 1.6 Provisions réglementées de FUMÉLIOR (2,5 pts)

**Tableau des incidences (1)** : les provisions sont éliminées (art. 272-1) ; leur solde de clôture fait naître un impôt différé passif, l'impôt économisé lors des dotations étant dû lors des reprises [V art. 272-8 ; F04 R1].

| | Ouverture (réserves) | Exercice (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Amortissements dérogatoires | + 200 000 | + 30 000 (40 000 – 10 000) | 230 000 |
| Provision pour hausse des prix | + 120 000 | + 10 000 (30 000 – 20 000) | 130 000 |
| Avant impôt | + 320 000 | + 40 000 | 360 000 |
| Impôt différé passif (25 %) | – 80 000 | – 10 000 | 90 000 |
| **Net** | **+ 240 000** | **+ 30 000** | |

**Écritures (1,5)**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C3 – Bilan – Élimination des provisions réglementées de FUMÉLIOR | 145 Amortissements dérogatoires | 230 000 | |
| | 143 Provisions réglementées pour hausse des prix | 130 000 | |
| | RSV.FUMELIOR Réserves FUMÉLIOR (320 000 × 75 %) | | 240 000 |
| | RST.FUMELIOR Résultat FUMÉLIOR (40 000 × 75 %) | | 30 000 |
| | IDP Impôt différé passif (360 000 × 25 %) | | 90 000 |
| C3R – Compte de résultat – Annulation des dotations et reprises de 2026 | 78725 Reprises sur amortissements dérogatoires | 10 000 | |
| | 7873 Reprises sur provisions réglementées (stocks) | 20 000 | |
| | CH_ID Charge d'impôt différé (40 000 × 25 %) | 10 000 | |
| | RES_CR Résultat | 30 000 | |
| | 68725 Dotations aux amortissements dérogatoires | | 40 000 |
| | 6873 Dotations aux provisions réglementées (stocks) | | 30 000 |

FUMÉLIOR étant détenue à 70 %, ces montants se partagent 70 / 30 avec ses capitaux propres (question 1.11 a). Premiers comptes : les 240 000 € d'ouverture entrent dans les capitaux propres du bilan d'ouverture de 2026 (art. 121-1, question 1.2).

**Réponses tolérées** : écritures distinctes pour les deux provisions ; compte 1431 pour la provision pour hausse des prix.

**Erreurs fréquentes** : porter tout le solde en résultat ; oublier l'impôt différé ou le comptabiliser à l'actif ; éliminer la seule dotation (`JUR-F05`, `JUR-G01`).

**Références** : ANC 2020-01, art. 272-1, 272-8 [V p. 53, 57] ; PCG, liste des comptes [V] ; F04 R1.

---

### 1.7 Coûts de développement de CALDORNE (4,5 pts)

- **Justification (1).** Les dépenses de développement qui remplissent les conditions d'inscription à l'actif du PCG y sont inscrites : c'est la **méthode de référence** du PCG [V PCG art. 121-5, 212-3 ; F04 § 1], retenue par le manuel. Surtout, dans les comptes consolidés établis selon le règlement de l'ANC, l'inscription à l'actif est **obligatoire** dans ces conditions [V art. 272-6, p. 54 ; F04 R7] : CALDORNE a usé dans ses comptes individuels d'une faculté que les comptes consolidés n'ont pas. Les conditions étaient réunies dès le début du projet (annexe 1.6) : toutes les dépenses, 2025 comprise, sont activées. Premiers comptes consolidés : le règlement s'applique rétrospectivement, la part de 2025 corrige les capitaux propres d'ouverture (art. 121-1).
- **Calculs (1).** Coût : 160 000 + 240 000 = **400 000 €** ; amortissement linéaire sur cinq ans à compter du 01/07/2026 : 400 000 / 5 × 6 / 12 = **40 000 €** ; valeur nette au 31/12/2026 : 360 000 €. Base fiscale nulle (dépenses déjà déduites) : **impôt différé passif** de 360 000 × 25 % = **90 000 €** [V art. 272-8 ; F04 R7].

| | Ouverture (réserves) | Exercice (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Dépenses activées (charges annulées) | + 160 000 | + 240 000 | 400 000 |
| Amortissement | — | – 40 000 | – 40 000 |
| Avant impôt | + 160 000 | + 200 000 | 360 000 |
| Impôt différé passif (25 %) | – 40 000 | – 50 000 | 90 000 |
| **Net** | **+ 120 000** | **+ 150 000** | |

**Écritures (1,5)**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C4 – Bilan – Activation des coûts de développement des fours électriques | 203 Frais de développement | 400 000 | |
| | 2803 Amortissements des frais de développement | | 40 000 |
| | IDP Impôt différé passif (360 000 × 25 %) | | 90 000 |
| | RSV.CALDORNE Réserves CALDORNE (160 000 × 75 %) | | 120 000 |
| | RST.CALDORNE Résultat CALDORNE (200 000 × 75 %) | | 150 000 |
| C4R – Compte de résultat – Production immobilisée, amortissement, impôt différé | 68111 Dotations aux amortissements des immobilisations incorporelles | 40 000 | |
| | CH_ID Charge d'impôt différé (200 000 × 25 %) | 50 000 | |
| | RES_CR Résultat | 150 000 | |
| | 721 Production immobilisée – immobilisations incorporelles | | 240 000 |

Les charges de 2026 restent présentées par nature (salaires, matières, essais) ; la production immobilisée, parmi les autres produits d'exploitation, les compense (annexe 1.6).

- **Effet sur le résultat d'exploitation consolidé (0,5)** : + 240 000 (production immobilisée) – 40 000 (dotation) = **+ 200 000 €** ; effet sur le résultat net : + 150 000 € après 50 000 € d'impôt différé.
- **Lecture (0,5).** L'actif de 400 000 € traduit des avantages futurs attendus de la gamme nouvelle ; l'amortissement rattache ensuite ce coût aux ventes des fours électriques. L'impôt différé passif rappelle que l'impôt économisé en 2025 et 2026 sera, en substance, compensé par des amortissements non déductibles.

**Réponses tolérées** : annulation des charges par nature (comptes 64, 60, 62) au lieu de la production immobilisée, si le montant net est juste (1 point sur 1,5 pour les écritures) ; amortissement sur une année pleine signalé comme hypothèse contraire à l'annexe : non retenu.

**Erreurs fréquentes** : n'activer que les dépenses de 2026 ; porter les dépenses de 2025 en résultat de 2026 ; amortir dès 2025 ; oublier l'impôt différé ou le placer à l'actif (`JUR-G06`, `JUR-F05`).

**Références** : PCG art. 121-5, 212-3 [V p. 10-14] ; ANC 2020-01, art. 121-1, 272-6, 272-8 [V p. 9, 54, 57] ; F04 § 1, R7 ; F03 § 28.3.

---

### 1.8 Conversion des comptes de CALDORNE Maroc (4,5 pts)

- **Méthode (1).** La méthode dépend de la **monnaie de fonctionnement** : celle d'une entité autonome est sa monnaie locale ; celle d'une entité non autonome, dont l'exploitation fait partie intégrante des activités d'une autre entité, est la monnaie de cette entité [V IR3 et IR4 sous art. 272-15, p. 59 ; F04 R13]. CALDORNE Maroc achète à des fournisseurs extérieurs au groupe, vend au Maghreb à des prix en dirhams, paie ses salariés, emprunte localement en dirhams, décide seule de ses investissements et ne réalise aucune opération avec le groupe : elle est **autonome**, sa monnaie de fonctionnement est le dirham. Ses comptes sont convertis selon la **méthode du cours de clôture** : actifs et passifs au cours de clôture, produits et charges au cours moyen, capitaux propres au cours historique, l'écart allant en capitaux propres [V art. 272-17, 272-21, p. 60-61 ; F04 R13 ; manuel].
- **Conversion (1,5).**

| Actif | MAD | Cours | € | Passif | MAD | Cours | € |
|---|---:|---:|---:|---|---:|---:|---:|
| Immobilisations | 5 220 000 | 11,60 | 450 000 | Capital | 4 400 000 | 11,00 | 400 000 |
| Stocks | 2 610 000 | 11,60 | 225 000 | Réserves | 3 300 000 | historiques | 290 000 |
| Clients | 2 320 000 | 11,60 | 200 000 | Résultat | 1 145 000 | 11,45 | 100 000 |
| Disponibilités | 580 000 | 11,60 | 50 000 | Écart de conversion | | | **– 27 500** |
| | | | | Emprunt bancaire | 1 160 000 | 11,60 | 100 000 |
| | | | | Fournisseurs et autres dettes | 725 000 | 11,60 | 62 500 |
| **Total** | **10 730 000** | | **925 000** | **Total** | **10 730 000** | | **925 000** |

  Résultat converti au cours moyen : 1 145 000 / 11,45 = **100 000 €**. Actif net au 31/12/2026 : 8 845 000 / 11,60 = **762 500 €**.
- **Écarts (1,5).**
  - **Au 01/01/2026** : actif net d'ouverture 7 700 000 MAD / 11,00 = 700 000 € ; capitaux propres aux cours historiques 400 000 + 290 000 = 690 000 € ; écart **+ 10 000 €**. Premiers comptes : il entre dans les capitaux propres d'ouverture (art. 121-1).
  - **Cumulé au 31/12/2026** : 762 500 – (400 000 + 290 000 + 100 000) = **– 27 500 €**.
  - **Né en 2026** : – 27 500 – 10 000 = **– 37 500 €**. Il provient de la baisse du dirham (11,00 puis 11,60) sur l'actif net d'ouverture, 7 700 000 / 11,60 – 700 000 ≈ – 36 207 €, et sur le résultat, converti à 11,45 puis porté au bilan à 11,60, 1 145 000 / 11,60 – 100 000 ≈ – 1 293 €.
- **Répartition (0,5).** L'écart est inscrit en capitaux propres, au poste « Écarts de conversion » pour la part du groupe, **85 % × – 27 500 = – 23 375 €**, et dans les intérêts minoritaires pour la part des tiers, **15 % × – 27 500 = – 4 125 €** [V art. 272-21 ; F04 R13]. Il n'est pas un résultat : il ne serait réintégré en résultat qu'en cas de cession ou de liquidation de la filiale.

**Réponses tolérées** : écart de 2026 décomposé avec des arrondis différents, si le total – 37 500 € est juste ; réserves de 290 000 € présentées avec l'écart d'ouverture séparé (capitaux propres d'ouverture convertis 700 000 €).

**Erreurs fréquentes** : convertir le résultat au cours de clôture ; convertir le capital au cours de clôture ; présenter l'écart en résultat ; attribuer tout l'écart au groupe ; justifier la méthode par la seule localisation à l'étranger (`JUR-F02`, `JUR-F07`).

**Références** : ANC 2020-01, art. 121-1, 272-15 (IR3, IR4), 272-17, 272-21 [V p. 9, 59-61] ; F04 R13, § 25.1 (comparaison avec une entité non autonome).

---

### 1.9 Opérations internes (4 pts)

- **Marge sur les conduits (1,5).** Le groupe ne réalise un profit que lorsque CALDORNE revend les conduits à ses clients : la marge de TUBRAVEL incluse dans le stock de CALDORNE est éliminée **à 100 %** [V art. 251-2, p. 45 ; F04 R14]. Taux de marge : 25 % du prix de vente.

| | Ouverture (réserves) | Exercice (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Stock interne | 160 000 | | 240 000 (dont 24 000 en transit) |
| Marge éliminée (25 %) | – 40 000 | – 20 000 (60 000 – 40 000) | – 60 000 |
| Impôt différé actif (25 %) | + 10 000 | + 5 000 | 15 000 |
| **Net** | **– 30 000** | **– 15 000** | |

  La marge d'ouverture, éliminée des réserves, se réalise en 2026 (conduits installés) ; seule la variation de la marge touche le résultat de 2026.

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C5 – Bilan – Marge de TUBRAVEL sur les conduits en stock | RSV.TUBRAVEL Réserves TUBRAVEL (40 000 × 75 %) | 30 000 | |
| | RST.TUBRAVEL Résultat TUBRAVEL (20 000 × 75 %) | 15 000 | |
| | IDA Impôt différé actif (60 000 × 25 %) | 15 000 | |
| | 37 Stocks de marchandises (216 000 × 25 %) | | 54 000 |
| | 38 Stocks en voie d'acheminement (24 000 × 25 %) | | 6 000 |
| C5R – Compte de résultat – Variation de la marge interne | 6037 Variation des stocks de marchandises | 20 000 | |
| | CH_ID Produit d'impôt différé (20 000 × 25 %) | | 5 000 |
| | RES_CR Résultat | | 15 000 |

- **Partage (0,5).** La vendeuse est **TUBRAVEL** (marge **montante**, de la filiale indirecte vers la mère) : l'élimination est imputée à TUBRAVEL et partagée selon les intérêts détenus dans celle-ci [V art. 251-2 ; manuel], **42 % pour le groupe et 58 % pour les minoritaires** : réserves – 12 600 € groupe et – 17 400 € minoritaires ; résultat – 6 300 € groupe et – 8 700 € minoritaires. Les minoritaires de TUBRAVEL comprennent ceux de FUMÉLIOR, qui supportent leur part à travers FUMÉLIOR.
- **Dividende de FUMÉLIOR (0,75).** Les dividendes versés par les sociétés consolidées sont éliminés [V art. 251-2 ; F04 R14]. CALDORNE a reçu 70 % × 300 000 = 210 000 € : ils proviennent de résultats de FUMÉLIOR déjà compris dans les réserves consolidées ; ils sont reclassés du résultat de CALDORNE dans ses réserves. Les 90 000 € versés aux minoritaires sont sortis des réserves de FUMÉLIOR, déjà diminuées du dividende : rien à écrire pour eux.

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C6 – Bilan – Dividende reçu de FUMÉLIOR | RST.CALDORNE Résultat CALDORNE | 210 000 | |
| | RSV.CALDORNE Réserves CALDORNE | | 210 000 |
| C6R – Compte de résultat – Élimination du dividende | 7611 Revenus des titres de participation | 210 000 | |
| | RES_CR Résultat | | 210 000 |

- **Réciproques (1,25)**, après les corrections de la question 1.5, sans incidence sur le résultat [V art. 251-1] :

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C7 – Compte de résultat – Ventes de conduits | 701 Ventes de produits finis (TUBRAVEL) | 1 280 000 | |
| | 607 Achats de marchandises (CALDORNE) | | 1 280 000 |
| C8 – Bilan – Créance de TUBRAVEL et dette de CALDORNE | 401 Fournisseurs (CALDORNE) | 184 000 | |
| | 411 Clients (TUBRAVEL) | | 184 000 |
| C9 – Compte de résultat – Ventes et transport refacturé par PELLONDE | 701 Ventes de produits finis (PELLONDE) | 420 000 | |
| | 7085 Ports et frais accessoires facturés (PELLONDE) | 6 000 | |
| | 607 Achats de marchandises (CALDORNE) | | 420 000 |
| | 6242 Transports sur ventes (CALDORNE) | | 6 000 |
| C10 – Bilan – Créance de PELLONDE et dettes de CALDORNE | 401 Fournisseurs (CALDORNE) | 36 000 | |
| | 408 Fournisseurs – Factures non parvenues (CALDORNE) | 6 000 | |
| | 411 Clients (PELLONDE) | | 42 000 |

  Les pelles de PELLONDE ont toutes été revendues avec les fours : aucune marge à éliminer sur ces ventes.

**Réponses tolérées** : élimination de la marge d'ouverture en contrepartie des réserves du groupe seul, si le partage 42 / 58 est expliqué à la question 1.11 ; dividende éliminé par une écriture unique au compte de résultat.

**Erreurs fréquentes** : lire le taux comme un taux sur le coût (160 000 × 25 / 125 = 32 000 € au lieu de 40 000 €) ; éliminer la marge au pourcentage d'intérêt (42 %) au lieu de 100 % ; imputer la marge à CALDORNE, acheteuse ; oublier le stock en transit ; éliminer le dividende pour 300 000 € (`JUR-G01`, `JUR-G04`).

**Références** : ANC 2020-01, art. 251-1, 251-2 [V p. 45] ; F04 R14.

---

### 1.10 Entrée de PELLONDE

#### a. Coût d'acquisition, actif net réévalué, écart d'acquisition, minoritaires (3 pts)

- **Coût d'acquisition (1).** Il comprend le prix et les **coûts directement imputables, nets de l'économie d'impôt** [V art. 231-2, p. 20 ; F05 § 1.1] : 3 200 000 + 80 000 × (1 – 25 %) = **3 260 000 €**. CALDORNE a passé les honoraires en charges et les a déduits en 2026 : en consolidation, ils sont retirés des charges, et l'économie d'impôt correspondante (20 000 €) retirée de l'impôt de l'exercice, pour être incorporés aux titres (écriture C11).
- **Actif net réévalué au 01/01/2026 (1).** Les actifs et passifs identifiables sont inscrits à leur valeur d'entrée ; les **engagements de retraite sont comptabilisés** même s'ils ne l'étaient pas chez l'acquise ; les écarts d'évaluation donnent lieu à impôt différé [V art. 232-1, p. 24 ; 272-13 ; F05 § 1.2] :

| | Montant |
|---|---:|
| Capitaux propres de PELLONDE (800 000 + 2 200 000) | 3 000 000 |
| Écart d'évaluation de l'atelier de Prémery, net d'impôt (400 000 × 75 %) | + 300 000 |
| Engagement de retraite, net d'impôt (120 000 × 75 %) | – 90 000 |
| **Actif net réévalué** | **3 210 000** |

- **Écart d'acquisition (0,5)** : 3 260 000 – 80 % × 3 210 000 = 3 260 000 – 2 568 000 = **692 000 €** [V art. 231-9, p. 22 ; F05 § 1.3].
- **Intérêts minoritaires au 01/01/2026 (0,5)** : 20 % × 3 210 000 = **642 000 €**, calculés sur l'actif net réévalué, sans part d'écart d'acquisition (le règlement de l'ANC ne connaît que l'écart sur la part de l'acquéreur) [V art. 232-1 ; F05 § 1.3].

**Réponses tolérées** : écart d'évaluation et retraite présentés en montants bruts avec un impôt différé net de 70 000 € sur une ligne séparée.

**Erreurs fréquentes** : coût limité au prix (3 200 000 €) ou frais ajoutés pour 80 000 € ; écart d'évaluation retenu sans impôt différé ; engagement de retraite oublié ; minoritaires calculés sur les capitaux propres comptables (`JUR-G02`, `JUR-G03`).

#### b. Traitement de l'écart d'acquisition ; écritures (2 pts)

- **Traitement (0,5).** L'écart positif est inscrit à l'actif immobilisé, parmi les immobilisations incorporelles. Sa **durée d'utilisation**, déterminée par une analyse documentée, n'est pas un choix : non limitée, il ne serait pas amorti ; **limitée**, il est amorti linéairement sur cette durée (dix ans à défaut de durée fiable) [V art. 231-11 et IR3, p. 23 ; F05 § 1.3]. L'analyse de la direction (annexe 1.9) retient dix ans : amortissement de 692 000 / 10 = **69 200 €** en 2026, à la charge du seul groupe (l'écart ne concerne que sa part), présenté sur la ligne dédiée du résultat d'exploitation. Aucune perte de valeur n'est à calculer ici.
- **Écritures (1,5).**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C11 – Bilan – Frais d'acquisition incorporés au coût des titres | 261.CALDORNE Titres de participation PELLONDE (80 000 × 75 %) | 60 000 | |
| | RST.CALDORNE Résultat CALDORNE | | 60 000 |
| C11R – Compte de résultat – Annulation des frais et de l'économie d'impôt | 695 Impôts sur les bénéfices | 20 000 | |
| | RES_CR Résultat | 60 000 | |
| | 6226 Honoraires | | 80 000 |
| C12 – Bilan – Écart d'évaluation et engagement de retraite de PELLONDE | 213 Constructions | 400 000 | |
| | IDA Impôt différé actif (120 000 × 25 %) | 30 000 | |
| | RST.PELLONDE Résultat PELLONDE (20 000 × 75 %) | 15 000 | |
| | 2813 Amortissements des constructions (400 000 / 20) | | 20 000 |
| | IDP Impôt différé passif (380 000 × 25 %) | | 95 000 |
| | 1521 Provisions pour pensions et obligations similaires | | 120 000 |
| | RSV.PELLONDE Réserves PELLONDE à l'acquisition (280 000 × 75 %) | | 210 000 |
| C12R – Compte de résultat – Amortissement de l'écart d'évaluation | 68112 Dotations aux amortissements des immobilisations corporelles | 20 000 | |
| | CH_ID Produit d'impôt différé (20 000 × 25 %) | | 5 000 |
| | RES_CR Résultat | | 15 000 |
| C13 – Bilan – Amortissement de l'écart d'acquisition | RST_G Résultat consolidé – part du groupe | 69 200 | |
| | AMO_EA Amortissements de l'écart d'acquisition | | 69 200 |
| C13R – Compte de résultat – Dotation de 2026 | DOT_EA Dotations aux amortissements des écarts d'acquisition | 69 200 | |
| | RES_CR Résultat | | 69 200 |

  L'engagement de retraite, inchangé en 2026, n'a aucun effet sur le résultat de l'exercice. L'amortissement de l'écart d'évaluation diminue le résultat de PELLONDE de 15 000 € net d'impôt, partagé 80 / 20.

**Réponses tolérées** : écart d'acquisition inscrit avec l'élimination des titres (C17) ; écart d'évaluation et retraite en deux écritures ; impôts différés de PELLONDE présentés pour leur solde net (impôt différé passif de 65 000 €), comme le prévoit le manuel (annexe 1.3).

**Erreurs fréquentes** : amortir l'écart d'acquisition sur la durée de l'atelier ; imputer une part de l'amortissement aux minoritaires ; laisser les frais en charges (`JUR-G02`, `JUR-F03`).

**Références** : ANC 2020-01, art. 231-2, 231-9, 231-11 (IR3), 232-1, 272-13 [V p. 20-24, 59] ; F05 § 1.1 à § 1.3.

---

### 1.11 Partage et capitaux propres consolidés

#### a. CALDORNE retraitée ; partage des filiales intégrées (4 pts)

**CALDORNE retraitée (0,75)**

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 18 200 000 | 1 800 000 |
| Dividende de FUMÉLIOR (C6) | + 210 000 | – 210 000 |
| Coûts de développement (C4) | + 120 000 | + 150 000 |
| Frais d'acquisition des titres PELLONDE (C11) | — | + 60 000 |
| **Retraité** | **18 530 000** | **1 800 000** |

**Partage (2)** : approche directe, capitaux propres retraités au pourcentage d'intérêt ; les titres détenus par une filiale sont éliminés selon les intérêts dans cette filiale [F05 § 3 ; F03 § 31.3].

| | FUMÉLIOR | TUBRAVEL | CALDORNE Maroc | PELLONDE |
|---|---:|---:|---:|---:|
| Capital | 1 000 000 | 500 000 | 400 000 | 800 000 |
| Réserves retraitées | 2 840 000 (2 600 000 + 240 000) | 870 000 (900 000 – 30 000) | 290 000 | 2 410 000 (2 200 000 + 300 000 – 90 000) |
| Capitaux propres hors résultat (et hors écart de conversion) | 3 840 000 | 1 370 000 | 690 000 | 3 210 000 |
| Résultat retraité | 630 000 (600 000 + 30 000) | 385 000 (400 000 – 15 000) | 100 000 | 485 000 (500 000 – 15 000) |
| % d'intérêt groupe / minoritaires | 70 / 30 | 42 / 58 | 85 / 15 | 80 / 20 |
| Titres éliminés, part du groupe | 700 000 | 210 000 (70 % × 300 000) | 340 000 | 3 260 000 |
| Titres éliminés, part des minoritaires | — | 90 000 (30 % × 300 000) | — | — |
| **Réserves consolidées (groupe)** | **1 988 000** | **365 400** | **246 500** | **– 692 000 + 692 000 = 0** |
| **Résultat (groupe)** | **441 000** | **161 700** | **85 000** | **388 000** |
| Réserves des minoritaires | 1 152 000 | 704 600 | 103 500 | 642 000 |
| Résultat des minoritaires | 189 000 | 223 300 | 15 000 | 97 000 |
| Écart de conversion groupe / minoritaires | | | – 23 375 / – 4 125 | |

Pour PELLONDE, la part du groupe dans l'actif net réévalué diminuée du coût des titres (– 692 000 €) est l'écart d'acquisition : les réserves consolidées issues de PELLONDE sont nulles ; seul son résultat depuis l'acquisition revient au groupe, diminué de l'amortissement de l'écart (388 000 – 69 200 = 318 800 €).

**Écritures (1,25)**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C14 – Titres FUMÉLIOR (70 / 30) | CAP_ELIM.FUMELIOR Capital | 1 000 000 | |
| | RSV.FUMELIOR Réserves retraitées | 2 840 000 | |
| | RST.FUMELIOR Résultat retraité | 630 000 | |
| | 261.CALDORNE Titres FUMÉLIOR | | 700 000 |
| | RSV_G Réserves consolidées (70 % × 3 840 000 – 700 000) | | 1 988 000 |
| | RSV_M Intérêts minoritaires – réserves (30 % × 3 840 000) | | 1 152 000 |
| | RST_G Résultat – groupe (70 % × 630 000) | | 441 000 |
| | RST_M Intérêts minoritaires – résultat (30 % × 630 000) | | 189 000 |
| C15 – Titres TUBRAVEL détenus par FUMÉLIOR (42 / 58) | CAP_ELIM.TUBRAVEL Capital | 500 000 | |
| | RSV.TUBRAVEL Réserves retraitées | 870 000 | |
| | RST.TUBRAVEL Résultat retraité | 385 000 | |
| | 261.FUMELIOR Titres TUBRAVEL | | 300 000 |
| | RSV_G Réserves consolidées (42 % × 1 370 000 – 210 000) | | 365 400 |
| | RSV_M Intérêts minoritaires – réserves (58 % × 1 370 000 – 90 000) | | 704 600 |
| | RST_G Résultat – groupe (42 % × 385 000) | | 161 700 |
| | RST_M Intérêts minoritaires – résultat (58 % × 385 000) | | 223 300 |
| C16 – Titres CALDORNE Maroc (85 / 15) | CAP_ELIM.MAROC Capital | 400 000 | |
| | RSV.MAROC Réserves aux cours historiques | 290 000 | |
| | RST.MAROC Résultat converti | 100 000 | |
| | ECV_G Écarts de conversion – groupe | 23 375 | |
| | ECV_M Intérêts minoritaires – écart de conversion | 4 125 | |
| | ECV.MAROC Écart de conversion de la filiale | | 27 500 |
| | 261.CALDORNE Titres CALDORNE Maroc | | 340 000 |
| | RSV_G Réserves consolidées (85 % × 690 000 – 340 000) | | 246 500 |
| | RSV_M Intérêts minoritaires – réserves (15 % × 690 000) | | 103 500 |
| | RST_G Résultat – groupe (85 % × 100 000) | | 85 000 |
| | RST_M Intérêts minoritaires – résultat (15 % × 100 000) | | 15 000 |
| C17 – Titres PELLONDE et écart d'acquisition (80 / 20) | CAP_ELIM.PELLONDE Capital | 800 000 | |
| | RSV.PELLONDE Réserves retraitées | 2 410 000 | |
| | RST.PELLONDE Résultat retraité | 485 000 | |
| | EA Écart d'acquisition | 692 000 | |
| | 261.CALDORNE Titres PELLONDE (3 200 000 + 60 000) | | 3 260 000 |
| | RSV_M Intérêts minoritaires – réserves (20 % × 3 210 000) | | 642 000 |
| | RST_G Résultat – groupe (80 % × 485 000) | | 388 000 |
| | RST_M Intérêts minoritaires – résultat (20 % × 485 000) | | 97 000 |

**Réponses tolérées** : écart de conversion laissé dans les réserves de CALDORNE Maroc puis partagé (réserves du groupe 223 125 € écart compris), si la ligne « écarts de conversion » est ensuite isolée ; titres de TUBRAVEL éliminés en totalité contre la part du groupe, puis correction des minoritaires de FUMÉLIOR, si les montants finaux sont justes.

**Erreurs fréquentes** : partager TUBRAVEL à 60 / 40 ; éliminer les titres de TUBRAVEL contre la seule part du groupe ; oublier les retraitements dans les capitaux propres partagés ; partager le résultat de CALDORNE (`JUR-G04`, `JUR-G01`).

#### b. Mise en équivalence de POSÉLIA (1 pt)

Les titres (60 000 € chez CALDORNE et 80 000 € chez FUMÉLIOR) sont remplacés par **35 %** des capitaux propres de POSÉLIA : 35 % × 1 200 000 = **420 000 €** [V art. 221-4, 262-2 ; F05 § 4 ; F03 § 26.3]. Aucun écart n'est apparu à la création.

| | Groupe (29 %) | Minoritaires de FUMÉLIOR (6 %) | Total (35 %) |
|---|---:|---:|---:|
| Quote-part des capitaux propres hors résultat (1 000 000) | 290 000 | 60 000 | 350 000 |
| Titres éliminés (60 000 + 70 % × 80 000 ; 30 % × 80 000) | – 116 000 | – 24 000 | – 140 000 |
| **Réserves** | **174 000** | **36 000** | 210 000 |
| **Résultat** (× 200 000) | **58 000** | **12 000** | 70 000 |

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C18 – Bilan – Mise en équivalence de POSÉLIA | TME Titres mis en équivalence | 420 000 | |
| | 261.CALDORNE Titres POSÉLIA | | 60 000 |
| | 261.FUMELIOR Titres POSÉLIA | | 80 000 |
| | RSV_G Réserves consolidées – groupe | | 174 000 |
| | RSV_M Intérêts minoritaires – réserves | | 36 000 |
| | RST_G Résultat – groupe | | 58 000 |
| | RST_M Intérêts minoritaires – résultat | | 12 000 |
| C18R – Compte de résultat – Quote-part de résultat | RES_CR Résultat | 70 000 | |
| | QP_MEE Résultat net lié aux entités mises en équivalence | | 70 000 |

**Erreurs fréquentes** : mise en équivalence à 29 % (valeur d'équivalence 348 000 €) ; quote-part de FUMÉLIOR attribuée en totalité au groupe ; titres de FUMÉLIOR non éliminés (`JUR-G03`).

#### c. Capitaux propres consolidés au 31/12/2026 (2 pts)

| | Montant |
|---|---:|
| Capital (celui de CALDORNE) | 6 000 000 |
| Réserves consolidées (18 530 000 + 1 988 000 + 365 400 + 246 500 + 0 + 174 000) | 21 303 900 |
| Résultat part du groupe (1 800 000 + 441 000 + 161 700 + 85 000 + 388 000 – 69 200 + 58 000) | 2 864 500 |
| Écarts de conversion (part du groupe) | – 23 375 |
| **Capitaux propres part du groupe** | **30 145 025** |
| Intérêts minoritaires (FUMÉLIOR 1 341 000 ; TUBRAVEL 927 900 ; CALDORNE Maroc 114 375 ; PELLONDE 739 000 ; POSÉLIA 48 000) | 3 170 275 |
| *dont résultat des minoritaires (189 000 + 223 300 + 15 000 + 97 000 + 12 000)* | *536 300* |
| **Capitaux propres de l'ensemble** | **33 315 300** |
| **Résultat net de l'ensemble consolidé** (2 864 500 + 536 300) | **3 400 800** |

**Contrôle par l'actif net** : capitaux propres individuels (26 000 000 + 4 560 000 + 1 800 000 + 762 500 + 3 500 000 = 36 622 500), impôt différé sur les provisions réglementées (– 90 000), développement net (+ 270 000), marge nette (– 45 000), frais incorporés (+ 60 000), écarts de PELLONDE nets (+ 195 000), titres éliminés (– 4 740 000), titres mis en équivalence (+ 420 000), écart d'acquisition net (+ 622 800) : **33 315 300 €**.

**Erreurs fréquentes** : additionner le capital des filiales ; inclure les intérêts minoritaires dans les capitaux propres part du groupe ; oublier l'écart d'acquisition dans les réserves de PELLONDE ou son amortissement dans le résultat (`JUR-G04`).

**Références** : ANC 2020-01, art. 221-2, 221-4, 262-2 [V p. 18-19, 49] ; F05 § 3, § 4 ; F03 § 26.3, § 31.3.

---

### 1.12 Compte de résultat consolidé de 2026 (4,5 pts)

**Compte de résultat consolidé par nature (3,5)** [V art. 281-2, p. 67 ; F14 § 1.3] : modifications des lignes de l'annexe 1.11 (1,5), lignes propres aux comptes consolidés et sous-totaux (2).

| Poste | Annexe 1.11 | Ajustements | 2026 |
|---|---:|---|---:|
| Chiffre d'affaires | 71 240 000 | | 71 240 000 |
| Autres produits d'exploitation | 610 000 | | 610 000 |
| Achats consommés | – 33 960 000 | | – 33 960 000 |
| Charges de personnel | – 18 400 000 | | – 18 400 000 |
| Autres charges d'exploitation | – 9 760 000 | + 80 000 frais d'acquisition annulés (C11R) | – 9 680 000 |
| Impôts et taxes | – 1 060 000 | | – 1 060 000 |
| Dotations aux amortissements, dépréciations et provisions | – 3 730 000 | – 20 000 écart d'évaluation (C12R) | – 3 750 000 |
| **Résultat d'exploitation avant dotations aux amortissements et dépréciations des écarts d'acquisition** | | | **5 000 000** |
| Dotations aux amortissements et dépréciations des écarts d'acquisition | | – 69 200 (C13R) | – 69 200 |
| **Résultat d'exploitation après dotations aux amortissements et dépréciations des écarts d'acquisition** | | | **4 930 800** |
| Charges et produits financiers | – 380 000 | | – 380 000 |
| Charges et produits exceptionnels | – 20 000 | | – 20 000 |
| Impôts sur les résultats | – 1 185 000 | – 20 000 (C11R) + 5 000 (C12R) | – 1 200 000 |
| **Résultat net des entités intégrées** | | | **3 330 800** |
| Résultat net lié aux entités mises en équivalence | | + 70 000 (C18R) | 70 000 |
| **Résultat net de l'ensemble consolidé** | | | **3 400 800** |
| Intérêts minoritaires | | | – 536 300 |
| **Résultat net (part du groupe)** | | | **2 864 500** |

- La dotation de l'écart d'acquisition des entités intégrées a sa **ligne propre**, entre les deux sous-totaux du résultat d'exploitation [V IR3 sous art. 231-12, p. 24 ; F05 § 1.3]. Celle d'une entité mise en équivalence serait comprise dans le « résultat net lié aux entités mises en équivalence » [V art. 262-3, p. 49], qui figure **après** le résultat net des entités intégrées : la quote-part de POSÉLIA (70 000 €, dont 58 000 € pour le groupe et 12 000 € pour les minoritaires de FUMÉLIOR) n'est pas un produit d'exploitation.
- Les intérêts minoritaires (536 300 €) se déduisent du résultat de l'ensemble pour donner la part du groupe, rapprochée de la question 1.11 c.
- **Premiers comptes** : une seule colonne ; le groupe ne présente pas de comparatif, comme l'art. 121-3 le permet (question 1.2). Les lignes de résultat par action sont facultatives pour une société dont aucun instrument n'est négocié sur un marché [V art. 281-2, note 4 ; F14 § 1.4].
- *Contrôle* : somme des résultats individuels (1 800 000 + 600 000 + 400 000 + 100 000 + 500 000 = 3 400 000), effets des retraitements et éliminations (+ 30 000 + 150 000 – 15 000 – 210 000 + 60 000 – 15 000 – 69 200 = – 69 200), quote-part de POSÉLIA (+ 70 000) : 3 400 800 €.

**Différences avec la présentation IFRS (1)** : selon les IFRS, il n'y aurait **ni charges et produits exceptionnels** (aucun élément extraordinaire, IAS 1 § 87) **ni ligne d'amortissement des écarts d'acquisition** (le goodwill n'est pas amorti) ; le résultat net serait réparti entre les propriétaires de la société mère et les **participations ne donnant pas le contrôle**, et suivi des autres éléments du résultat global, où figurerait l'écart de conversion de 2026 (– 37 500 €), absent du compte de résultat ANC [V IAS 1 § 81A, 87 ; F14 § 4].

**Réponses tolérées** : impôts présentés en deux lignes (exigibles – 1 150 000 €, différés – 50 000 €) ; ligne des intérêts minoritaires présentée en positif avec la mention « à déduire ».

**Erreurs fréquentes** : placer la dotation de l'écart d'acquisition après le résultat net des entités intégrées, ou la quote-part de POSÉLIA dans le résultat d'exploitation ; oublier les ajustements de la question 1.10 ; présenter un comparatif de 2025 reconstitué ; ajouter les intérêts minoritaires au lieu de les déduire (`JUR-G01`, `JUR-F07`).

**Références** : ANC 2020-01, art. 121-3, 231-12 (IR3), 262-3, 281-2 [V p. 10, 24, 49, 67] ; IAS 1 § 81A, 87 [V] ; F05 § 1.3 ; F14 § 1.3, § 1.4, § 4.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Rachat puis dissolution sans liquidation, ou fusion-absorption ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Contrôle commun, valeur comptable, rôle des valeurs du traité, sens | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 1,5 |
| 2.3 Valeurs d'échange, parité, actions à rémunérer et à émettre, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2,5 |
| 2.4 Soulte, plafond légal, équité, parité exacte | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.5 Apports aux valeurs comptables, provisions réglementées et subvention, quotes-parts, prime | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2,5 |
| 2.6 Boni, résultats accumulés non distribués, ventilation et analyse | `1.2.e` Calculer et analyser le boni ou mali de fusion | 4 |
| 2.7 Régime de faveur : conditions, NICHÉLIA, engagements de PERCHAVAL, sort fiscal du boni | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2 |
| 2.8 a) PERCHAVAL : capital, prime, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 1,75 |
| 2.8 b) NICHÉLIA : transmission, droits et règlement | `1.3.a` | 1,25 |
| 2.9 Annulation des actions NICHÉLIA et boni | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2,5 |
| 2.10 Dérogatoires, subvention, honoraires, créance réciproque ; prime finale | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.11 Note à Mme MÉZIRAC | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1 |
| **Total** | | **25** |

---

### 2.1 Rachat puis dissolution sans liquidation, ou fusion-absorption (2 pts)

- *Première voie : rachat des 1 000 actions, puis dissolution sans liquidation (0,75 pt).* Une fois toutes les actions NICHÉLIA réunies entre ses mains, PERCHAVAL, **associé unique** et personne morale, pourrait décider la dissolution de NICHÉLIA : son patrimoine lui serait transmis **à titre universel, sans liquidation**, sans émission d'aucune action [V C. civ. art. 1844-5, F01 § 1, F02 § 1]. Cette dissolution par confusion de patrimoine est toujours réalisée sous contrôle commun et évaluée à la valeur comptable [V PCG art. 760-1, F01 § 2.4]. Mais elle suppose que PERCHAVAL détienne **100 %** du capital : il faudrait d'abord acheter les actions de M. SAULDRAC, à leur valeur d'environ 1 000 × 308 = **308 000 €** payés en trésorerie. Or M. SAULDRAC refuse de vendre (annexe 2.2) : cette voie est fermée.
- *Seconde voie : fusion-absorption (0,75 pt).* PERCHAVAL, société existante, reçoit tout le patrimoine de NICHÉLIA [V C. com. L. 236-1, al. 1, F01 § 1]. NICHÉLIA est **dissoute sans liquidation** et son patrimoine (terrain, atelier, machines, stocks, créances, trésorerie, emprunt et dettes) passe à PERCHAVAL **à titre universel**, dans l'état où il se trouve le 1er mai 2027 ; ses associés deviennent associés de PERCHAVAL [V C. com. L. 236-3, I, F01 § 1]. PERCHAVAL **augmente son capital** pour rémunérer le seul associé autre qu'elle-même : M. SAULDRAC reçoit des actions PERCHAVAL et une soulte. PERCHAVAL ne reçoit pas ses propres actions pour les 9 000 actions NICHÉLIA qu'elle détient : elles sont annulées (**renonciation**) [V C. com. L. 236-3, II, 1°, F01 § 5.1].
- *Conclusion (0,25 pt).* La fusion est la seule voie compatible avec la volonté de M. SAULDRAC de rester associé ; elle ne coûte que 8 000 € de soulte (2.4), au lieu d'environ 308 000 € de rachat, mais fait entrer M. SAULDRAC au capital de PERCHAVAL (3,23 %, 2.3).
- *Texte comptable (0,25 pt).* L'opération est enregistrée dans les comptes individuels des deux sociétés selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui régit aussi la dissolution par confusion de patrimoine (art. 760-1 à 760-3) [V art. 710-1 et 710-2, F01 § 1]. Les aspects juridiques du traité n'entrent pas dans la mission.

---

### 2.2 Contrôle, base d'évaluation et rôle des valeurs du traité (1,5 pt)

- *Contrôle (0,5 pt).* PERCHAVAL détient 90 % des actions et des voix de NICHÉLIA, sans pacte ni droit particulier de M. SAULDRAC (annexe 2.1) : elle la **contrôle de manière exclusive** [V PCG art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. L'une des sociétés contrôlant l'autre avant l'opération, celle-ci est réalisée **sous contrôle commun** [V art. 741-1, F01 § 2.1 ; annexe 2.6].
- *Base d'évaluation (0,5 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable** [V art. 743-1, F01 § 2.3] : PERCHAVAL reprend chaque actif et chaque passif pour sa valeur dans les comptes de NICHÉLIA [V art. 744-2, F01 § 3.2]. Il ne s'agit pas d'une prise de contrôle : PERCHAVAL contrôle déjà NICHÉLIA depuis 2019 et réunit seulement deux patrimoines qu'elle dirige ; réévaluer les apports ferait apparaître des plus-values sur une entité déjà contrôlée. L'actif net comptable apporté (2 360 000 €, 2.5) couvre largement l'augmentation de capital (100 000 €) : l'exception de l'actif net insuffisant ne joue pas [V art. 743-3, F01 § 2.4].
- *Rôle des valeurs du traité (0,25 pt).* Les valeurs de 9 000 000 € et de 3 080 000 € servent seulement au **calcul de la parité** et de la soulte ; elles ne sont pas comptabilisées [V art. 740-1, F01 § 1]. La marque de NICHÉLIA et la plus-value latente sur son terrain et son bâtiment n'entrent pas dans les comptes de PERCHAVAL.
- *Sens (0,25 pt).* Sous contrôle commun, la valeur comptable s'applique à l'endroit comme à l'envers [V art. 743-1, cas (1) et (2), F01 § 2.3] : déterminer le sens est **sans incidence**. Pour mémoire, l'opération est à l'endroit : PERCHAVAL, initiatrice, absorbe sa filiale, la cible, et son capital reste détenu à 96,77 % par la famille MÉZIRAC (2.3).

---

### 2.3 Parité, actions émises et répartition du capital (2,5 pts)

- *Valeurs unitaires (0,5 pt).* PERCHAVAL : 9 000 000 / 30 000 = **300 €** ; NICHÉLIA : 3 080 000 / 10 000 = **308 €**.
- *Parité exacte (0,5 pt).* 308 / 300 = **77 / 75**, soit 1,0267 action PERCHAVAL par action NICHÉLIA [V méthode du corrigé du sujet zéro, F01 § 4]. Le traité retient **1 pour 1**, un peu moins, et compense l'écart par une soulte (2.4).
- *Actions à rémunérer (0,5 pt).* PERCHAVAL renonçant pour ses 9 000 actions, seules les **1 000** actions de M. SAULDRAC sont rémunérées [V F01 § 5.1].
- *Actions à émettre et augmentation de capital (0,5 pt).* 1 000 × 1 = **1 000 actions** PERCHAVAL ; augmentation de capital : 1 000 × 100 = **100 000 €** ; capital porté à **3 100 000 €** (31 000 actions) [V F01 § 4].
- *Répartition du capital (0,5 pt).*

| Associé | Avant : actions | Avant : part | Après : actions | Après : part du capital et des voix |
|---|---:|---:|---:|---:|
| Famille MÉZIRAC | 30 000 | 100 % | 30 000 | **96,77 %** |
| M. Jérôme SAULDRAC | – | – | 1 000 | **3,23 %** |
| **Total** | **30 000** | **100 %** | **31 000** | **100 %** |

---

### 2.4 Soulte, plafond légal, équité et parité exacte (2 pts)

- *Montant (0,5 pt).* Par action NICHÉLIA rémunérée : 308 – 1 × 300 = **8 €** ; au total : 1 000 × 8 = **8 000 €**, versés à M. SAULDRAC.
- *Contrainte légale (0,5 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 1 000 × 100 = **10 000 €**. 8 000 € ≤ 10 000 € : la soulte est **légale**. Le plafond se calcule sur les actions PERCHAVAL remises, non sur les actions NICHÉLIA apportées.
- *Équité (0,5 pt).* M. SAULDRAC reçoit 1 000 × 300 + 8 000 = **308 000 €** = 1 000 × 308 [V F01 § 4, équité]. Après l'opération, PERCHAVAL vaut 9 000 000 – 2 772 000 (participation annulée, comprise dans sa valeur pour 90 % × 3 080 000) + 3 080 000 (patrimoine reçu) – 8 000 (soulte) = **9 300 000 €** pour 31 000 actions, soit **300 €** par action : la valeur des actions de la famille MÉZIRAC est inchangée.
- *Parité exacte (0,5 pt).* Appliquée aux 1 000 actions, elle donnerait 1 000 × 77 / 75 = **1 026,67 actions** : on ne peut émettre une fraction d'action. Il faudrait émettre **1 026 actions** et payer les 2/3 d'action restants en espèces : 2/3 × 300 = **200 €** de soulte (plafond 10 % × 102 600 = 10 260 €), ou faire acheter ou vendre des actions NICHÉLIA pour former des lots de 75. Le traité préfère une parité simple de 1 pour 1 avec une soulte un peu plus forte, mais légale ; les deux solutions sont équitables.

---

### 2.5 Apports, quotes-parts et prime de fusion (2,5 pts)

- *Composition et actif net apporté (1 pt).* À la valeur comptable, PERCHAVAL reprend les valeurs brutes, les amortissements et les dépréciations de NICHÉLIA [V art. 744-2, F01 § 3.2] :

| Éléments apportés | Valeur brute | Amortissements et dépréciations | Valeur d'apport |
|---|---:|---:|---:|
| Terrain | 120 000 | | 120 000 |
| Bâtiment | 900 000 | 420 000 | 480 000 |
| Machines | 1 100 000 | 560 000 | 540 000 |
| Stocks de bois et de fournitures | 260 000 | | 260 000 |
| Stocks de nichoirs et de mangeoires | 420 000 | 20 000 | 400 000 |
| Clients | 610 000 | 10 000 | 600 000 |
| Disponibilités | 480 000 | | 480 000 |
| Total de l'actif apporté | 3 890 000 | 1 010 000 | 2 880 000 |
| Dettes prises en charge (emprunt 180 000, fournisseurs 230 000, organismes sociaux 45 000, dettes fiscales 65 000) | | | – 520 000 |
| **Actif net apporté** | | | **2 360 000** |

  L'actif net apporté égale les capitaux propres de NICHÉLIA : 1 000 000 + 100 000 + 980 000 + 120 000 + 60 000 + 100 000 = 2 360 000 €. La marque et les plus-values latentes ne sont pas apportées pour une valeur. Barème : tableau (0,5), reprise des valeurs brutes, amortissements et dépréciations (0,25), égalité avec les capitaux propres (0,25).
- *Amortissements dérogatoires et subvention (0,5 pt).* Ce sont des **capitaux propres** de NICHÉLIA, non des dettes [V PCG art. 214-8 et 313-1, F01 § 8] : ils **ne sont pas déduits** de l'actif net apporté et ne figurent pas dans l'écriture de prise en charge des apports. Ils seront **reconstitués** chez PERCHAVAL par prélèvement sur la prime de fusion (2.10).
- *Quotes-parts (0,5 pt).* Part rémunérée (M. SAULDRAC, 10 %) : 10 % × 2 360 000 = **236 000 €** ; part non rémunérée (PERCHAVAL, 90 %) : **2 124 000 €**, comparée aux titres annulés (2.6) [V F01 § 5.1].
- *Prime de fusion (0,5 pt).* 236 000 – 100 000 (augmentation de capital) – 8 000 (soulte) = **128 000 €** [V F01 § 4].

---

### 2.6 Boni de fusion (4 pts)

- *Boni (0,75 pt).*

| Élément | Montant |
|---|---:|
| Quote-part de l'actif net comptable reçu correspondant à la participation (90 % × 2 360 000) | 2 124 000 |
| Valeur comptable des 9 000 actions NICHÉLIA (non dépréciées) | – 1 080 000 |
| **Boni** | **1 044 000** |

  L'actif net reçu, à hauteur de la participation, dépasse la valeur comptable des titres : l'écart positif est un boni [V PCG art. 745-1 et 745-2, F01 § 5.2 ; annexe 2.6]. Il n'y a ni mali, ni mali technique.
- *Résultats accumulés non distribués (1 pt).* NICHÉLIA n'a rien distribué depuis le 1er janvier 2019, son capital est inchangé et ses associés ne lui ont fait aucun apport (annexe 2.3) : ses bénéfices conservés se lisent dans l'augmentation de ses **réserves** et dans le **résultat** de la période en cours [V méthode de BOI-IS-FUS-10-50-20 § 20, F02 § 2 bis] :
  (100 000 + 980 000 + 120 000) – (100 000 + 300 000) = **800 000 €** ; quote-part de PERCHAVAL : 90 % × 800 000 = **720 000 €**.
  La variation totale des capitaux propres, 2 360 000 – 1 400 000 = 960 000 €, ne peut pas être retenue telle quelle : elle comprend **160 000 €** qui ne sont pas des résultats, les amortissements dérogatoires (100 000 €), dont les dotations ont au contraire diminué les résultats, et la subvention restant à rapporter (60 000 €), reçue directement en capitaux propres ; seules ses reprises, déjà virées au résultat (15 000 €), figurent dans les réserves et le résultat [V art. 745-2, F01 § 5.2 ; annexe 2.3]. Barème : calcul (0,5), exclusion justifiée des 160 000 € (0,5).
- *Ventilation (0,75 pt).* Résultat financier (compte 768) : **720 000 €**, quote-part des résultats accumulés et non distribués, inférieure au boni ; capitaux propres (compte 1042) : 1 044 000 – 720 000 = **324 000 €** [V art. 745-2, F01 § 5.2 ; conventions de l'annexe 2.7].
- *Origine de la part en capitaux propres (0,75 pt).* Les 324 000 € se décomposent ainsi :

| Origine | Calcul | Montant |
|---|---|---:|
| Prix payé en 2019 inférieur à la quote-part des capitaux propres de NICHÉLIA, consenti par des vendeurs pressés de se retirer | 90 % × 1 400 000 – 1 080 000 | 180 000 |
| Quote-part des amortissements dérogatoires | 90 % × 100 000 | 90 000 |
| Quote-part de la subvention restant à rapporter | 90 % × 60 000 | 54 000 |
| **Total** | | **324 000** |

  Les deux dernières lignes (144 000 €) reviennent ensuite, avec la part de M. SAULDRAC, aux postes de provisions réglementées et de subvention reconstitués par prélèvement sur la prime (2.10).
- *Pourquoi le boni n'est pas inscrit en totalité au résultat (0,75 pt).* Les **720 000 €** sont la part de PERCHAVAL dans les bénéfices que NICHÉLIA a réalisés depuis 2019 et conservés : PERCHAVAL ne les a jamais comptabilisés, puisqu'elle n'enregistre que les dividendes reçus, et elle n'en a reçu aucun ; ils deviennent un produit financier de 2027. L'art. 745-2 ne porte en résultat que les résultats **non distribués** pour ne pas compter deux fois un bénéfice déjà inscrit en dividendes [V F01 § 5.2]. Le surplus, lui, n'est pas un bénéfice dégagé par NICHÉLIA sous le contrôle de PERCHAVAL : un gain sur le prix d'achat et des capitaux propres (dérogatoires, subvention) qui seront rapportés plus tard au résultat de PERCHAVAL, à mesure de leur reprise ; les inscrire dès maintenant en résultat les compterait deux fois. Le boni, calculé sur l'actif net **comptable**, ne mesure pas non plus la plus-value réelle de la participation (2 772 000 € de valeur pour un coût de 1 080 000 €).

---

### 2.7 Régime fiscal de faveur (2 pts)

- *Conditions (0,5 pt).* Les deux sociétés relèvent de l'IS [V CGI art. 210 C-1, F02 § 1]. NICHÉLIA transmet tout son patrimoine, lors de sa dissolution sans liquidation, à une société préexistante, contre des actions de celle-ci et une **soulte qui ne dépasse pas 10 % de la valeur nominale des actions attribuées** (8 000 € pour un plafond de 10 000 €) ; la renonciation de PERCHAVAL à recevoir ses propres actions ne fait pas sortir l'opération de la définition fiscale de la fusion [V CGI art. 210-0 A, I, 1° a et 3°, F02 § 1]. Le motif économique (fabrication, distribution et catalogue communs) écarte la présomption de fraude ou d'évasion fiscales [V même art., III]. Le régime s'applique sans agrément, le traité comportant les engagements requis [V BOI-IS-FUS-10-10-10 § 10 et 20, F02 § 1].
- *Conséquences pour NICHÉLIA (0,5 pt).* Les plus-values latentes sur ses éléments apportés (marque non inscrite à son bilan, terrain et bâtiment ; annexe 2.4) **ne sont pas imposées** [V CGI art. 210 A-1, F02 § 2] ; son résultat du 1er janvier au 30 avril 2027 est imposé, l'impôt figurant dans ses dettes fiscales [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2]. Ses amortissements dérogatoires ne sont pas imposés, à condition d'être reconstitués chez PERCHAVAL et réintégrés dans les mêmes conditions [V BOI-IS-FUS-30-20 § 10, F02 § 2] ; grâce à l'**option** du traité, le solde de la subvention (60 000 €) n'est pas rapporté à son dernier résultat [V CGI art. 42 septies ; BOI-IS-FUS-10-20-30 § 360 et 380, F02 § 2].
- *Engagements de PERCHAVAL (0,5 pt).* Reprendre à son passif les provisions dont l'imposition est différée : les dépréciations des stocks et des créances, reprises avec les apports, et les **amortissements dérogatoires** (100 000 €), reconstitués (2.10) et réintégrés comme NICHÉLIA l'aurait fait [V CGI art. 210 A-3 a, F02 § 2] ; rapporter à ses résultats le **solde de la subvention** selon le plan d'amortissement de la ligne de découpe, comme NICHÉLIA l'aurait fait : 75 000 / 10 = **7 500 € par an**, soit 7 500 × 8 / 12 = **5 000 €** pour 2027 et la fin en avril 2035 [V BOI-IS-FUS-10-20-40-10 § 180, F02 § 2] ; calculer la plus-value d'une cession future du terrain d'après sa valeur fiscale chez NICHÉLIA [V 210 A-3 c]. À la valeur comptable, aucune plus-value n'est constatée sur les biens amortissables : **rien à réintégrer** au titre du 210 A-3 d ; PERCHAVAL poursuit les amortissements sur les valeurs de NICHÉLIA [V F02 § 2 ter, F01 § 3.2].
- *Sort fiscal du boni (0,5 pt).* La plus-value dégagée par PERCHAVAL à l'annulation des actions NICHÉLIA (le boni) **n'est pas soumise à l'IS** [V CGI art. 210 A-1, al. 2, F02 § 2 bis]. La part comptabilisée en résultat financier, **720 000 €**, est **déduite extra-comptablement** du résultat fiscal de 2027 [V BOI-IS-FUS-10-50-20 § 1, F02 § 2 bis] ; la part inscrite en capitaux propres (324 000 €) ne passe pas par le résultat : aucun retraitement.

---

### 2.8 Écritures de base au 1er mai 2027 (3 pts)

**a) Chez PERCHAVAL (1,75 pt)**

**F1 — Augmentation de capital rémunérant M. SAULDRAC et soulte (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (10 % × 2 360 000) | 236 000 | |
| 101 Capital (1 000 actions × 100 €) | | 100 000 |
| 1042 Primes de fusion | | 128 000 |
| 512 Banques (soulte versée à M. SAULDRAC) | | 8 000 |

**F2 — Prise en charge du patrimoine de NICHÉLIA aux valeurs comptables (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2115 Terrains bâtis (terrain de l'atelier de Donzy) | 120 000 | |
| 2131 Bâtiments (atelier et entrepôt) | 900 000 | |
| 2154 Matériels industriels (scies, ligne de découpe et d'impression) | 1 100 000 | |
| 31 Matières premières et fournitures (bois et fournitures) | 260 000 | |
| 355 Produits finis (nichoirs et mangeoires) | 420 000 | |
| 411 Clients | 610 000 | |
| 512 Banques | 480 000 | |
| 2813 Amortissements des constructions | | 420 000 |
| 2815 Amortissements des installations, matériel et outillage industriels | | 560 000 |
| 395 Dépréciations des stocks de produits | | 20 000 |
| 491 Dépréciations des comptes de clients | | 10 000 |
| 164 Emprunts auprès des établissements de crédit | | 180 000 |
| 401 Fournisseurs | | 230 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 45 000 |
| 44 État et autres collectivités publiques (dettes fiscales) | | 65 000 |
| 4561 Associés – Comptes d'apport en société | | 2 360 000 |
| **Totaux** | **3 890 000** | **3 890 000** |

Barème F2 : actifs aux valeurs brutes (0,25), amortissements et dépréciations repris (0,25), dettes (0,25), crédit de 4561 pour l'actif net et équilibre (0,25). Ni amortissements dérogatoires ni subvention dans cette écriture (2.5).

**b) Chez NICHÉLIA (1,25 pt)**

**F3 — Transmission de l'actif et du passif à PERCHAVAL (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – PERCHAVAL, créance née de l'apport | 2 360 000 | |
| 2813 Amortissements des constructions | 420 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 560 000 | |
| 395 Dépréciations des stocks de produits | 20 000 | |
| 491 Dépréciations des comptes de clients | 10 000 | |
| 164 Emprunts auprès des établissements de crédit | 180 000 | |
| 401 Fournisseurs | 230 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 45 000 | |
| 44 État et autres collectivités publiques (dettes fiscales) | 65 000 | |
| 2115 Terrains bâtis | | 120 000 |
| 2131 Bâtiments | | 900 000 |
| 2154 Matériels industriels | | 1 100 000 |
| 31 Matières premières et fournitures | | 260 000 |
| 355 Produits finis | | 420 000 |
| 411 Clients | | 610 000 |
| 512 Banques | | 480 000 |
| **Totaux** | **3 890 000** | **3 890 000** |

**F4 — Droits des associés sur l'actif net transmis (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 1 000 000 | |
| 1061 Réserve légale | 100 000 | |
| 1068 Autres réserves | 980 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 30/04/2027) | 120 000 | |
| 131 Subventions d'investissement octroyées | 75 000 | |
| 145 Amortissements dérogatoires | 100 000 | |
| 139 Subventions d'investissement inscrites au compte de résultat | | 15 000 |
| 456 Associés – Opérations sur le capital (PERCHAVAL, 90 %) | | 2 124 000 |
| 456 Associés – Opérations sur le capital (M. SAULDRAC, 10 %) | | 236 000 |
| **Totaux** | **2 375 000** | **2 375 000** |

**F5 — Règlement des droits des associés (0,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (PERCHAVAL : renonciation) | 2 124 000 | |
| 456 Associés – Opérations sur le capital (M. SAULDRAC : 1 000 actions PERCHAVAL et soulte de 8 000 €) | 236 000 | |
| 467 Divers comptes débiteurs – PERCHAVAL, créance née de l'apport | | 2 360 000 |

PERCHAVAL remet directement à M. SAULDRAC les actions nouvelles et la soulte ; sa propre part est éteinte par la renonciation. Tous les comptes de NICHÉLIA sont soldés.

---

### 2.9 Annulation des actions NICHÉLIA et boni (2,5 pts)

**F6 — Annulation des 9 000 actions NICHÉLIA et constatation du boni**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (90 % × 2 360 000) | 2 124 000 | |
| 261 Titres de participation (9 000 actions NICHÉLIA) | | 1 080 000 |
| 768 Autres produits financiers (boni : 90 % × 800 000) | | 720 000 |
| 1042 Primes de fusion (boni, surplus) | | 324 000 |

- *Annulation (0,75 pt).* La part non rémunérée de l'apport (2 124 000 €) solde le compte 4561 (236 000 + 2 124 000 = 2 360 000 €) ; elle remplace dans le bilan de PERCHAVAL les titres NICHÉLIA, qui sortent pour leur valeur comptable de 1 080 000 € : PERCHAVAL ne peut recevoir ses propres actions [V C. com. L. 236-3, II, 1°, F01 § 5.1 et § 9].
- *Boni (1 pt).* 720 000 € au compte 768 et 324 000 € au compte 1042, selon la ventilation de 2.6 [V art. 745-2, F01 § 5.2 ; comptes : convention de l'annexe 2.7].
- *Justification (0,5 pt).* Aucun mali, donc ni mali technique ni dépréciation des titres ; les titres ne sont pas échangés et ne donnent lieu à aucune augmentation de capital ; le boni ne relève pas du compte 761 Produits de participations, réservé aux dividendes reçus.
- *Prime de fusion après F6 (0,25 pt).* 128 000 + 324 000 = **452 000 €**.

---

### 2.10 Écritures complémentaires et prime finale (2 pts)

**F7 — Reconstitution des amortissements dérogatoires (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 100 000 | |
| 145 Amortissements dérogatoires | | 100 000 |

Engagement du régime de faveur : PERCHAVAL reprend les dérogatoires de NICHÉLIA pour les réintégrer dans les mêmes conditions ; compris dans l'actif net apporté, donc dans la prime, ils sont reconstitués par prélèvement sur celle-ci [V corrigé du sujet zéro, Q 2.6 ; BOI-IS-FUS-30-20 § 10, F01 § 8].

**F8 — Reconstitution de la subvention d'investissement (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 60 000 | |
| 139 Subventions d'investissement inscrites au compte de résultat | 15 000 | |
| 131 Subventions d'investissement octroyées | | 75 000 |

Le traité exerce l'option qui transfère à PERCHAVAL l'imposition du solde de la subvention : PERCHAVAL la reconstitue, pour son montant d'origine et le montant déjà viré, et en virera 7 500 € par an au compte 747 au rythme de l'amortissement de la ligne de découpe (5 000 € en 2027) [V CGI art. 42 septies ; BOI-IS-FUS-10-20-40-10 § 180, F01 § 8 ; écriture : convention de rédaction, annexe 2.7]. Barème : prélèvement de 60 000 € (0,25), comptes 131 et 139 (0,25).

**F9 — Honoraires imputés sur la prime de fusion (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (30 000 × 75 %) | 22 500 | |
| 444 État – Impôts sur les bénéfices (30 000 × 25 %) | 7 500 | |
| 44566 TVA sur autres biens et services (30 000 × 20 %) | 6 000 | |
| 512 Banques | | 36 000 |

Les frais de fusion peuvent être imputés sur la prime de fusion [V PCG art. 212-9, F01 § 7] ; ils le sont pour leur montant net d'impôt, l'économie d'impôt de 7 500 € venant en déduction de l'IS de PERCHAVAL (annexe 2.7) [V avis CU CNC n° 2000-D, recueil p. 103, F01 § 7].

**F10 — Créance et dette réciproques (0,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de NICHÉLIA envers PERCHAVAL, reçue avec les apports) | 50 000 | |
| 411 Clients (créance de PERCHAVAL sur NICHÉLIA) | | 50 000 |

PERCHAVAL est devenue à la fois créancière et débitrice de la même somme : la créance et la dette s'éteignent par **confusion** [V C. civ. art. 1349, F01 § 8]. L'écriture ne change ni l'actif net apporté ni la prime.

- *Prime de fusion finale (0,25 pt).*

| Mouvement | Montant |
|---|---:|
| Prime sur la part rémunérée (F1) | 128 000 |
| Boni inscrit en capitaux propres (F6) | + 324 000 |
| Prime après l'annulation des titres | 452 000 |
| Reconstitution des amortissements dérogatoires (F7) | – 100 000 |
| Reconstitution de la subvention (F8) | – 60 000 |
| Honoraires nets d'impôt (F9) | – 22 500 |
| **Prime de fusion finale** | **269 500** |

---

### 2.11 Note à Mme MÉZIRAC, présidente de PERCHAVAL (1 pt)

**Capitaux propres de PERCHAVAL (0,5 pt)**

| Poste | 30/04/2027 | Effet de l'opération | 01/05/2027 |
|---|---:|---:|---:|
| Capital (actions de 100 €) | 3 000 000 | + 100 000 | 3 100 000 |
| Primes de fusion | 0 | + 269 500 | 269 500 |
| Réserve légale | 300 000 | | 300 000 |
| Autres réserves | 2 900 000 | | 2 900 000 |
| Résultat de l'exercice en cours | 180 000 | + 720 000 | 900 000 |
| Subvention d'investissement (75 000 – 15 000) | 0 | + 60 000 | 60 000 |
| Amortissements dérogatoires | 0 | + 100 000 | 100 000 |
| **Capitaux propres** | **6 380 000** | **+ 1 249 500** | **7 629 500** |

Rapprochement : 2 360 000 (actif net reçu) – 1 080 000 (titres annulés) – 8 000 (soulte) – 22 500 (honoraires nets d'impôt) = **+ 1 249 500 €**.

**Effets et conséquences (0,5 pt)**
- *Résultat de 2027.* Il augmente de **720 000 €** (boni inscrit en produit financier), sans impôt, ce produit étant déduit du résultat fiscal (2.7). Il comprendra ensuite chaque année les résultats de l'activité des nichoirs et le virement de 7 500 € de subvention (5 000 € en 2027).
- *Place de M. SAULDRAC.* Il devient associé de PERCHAVAL avec 1 000 actions sur 31 000, soit **3,23 %** du capital et des voix, et reçoit 8 000 € ; la famille MÉZIRAC garde **96,77 %** et la valeur de ses actions (300 € chacune, 2.4).
- *Lecture du boni par la banque.* Le boni est un produit **non récurrent** et **sans trésorerie** : il traduit des bénéfices que NICHÉLIA a déjà dégagés et conservés, et ne rapporte aucun encaissement à PERCHAVAL. La banque le retirera du résultat pour apprécier la capacité de remboursement ; elle regardera plutôt les capitaux propres renforcés (7 629 500 €), la trésorerie reçue de NICHÉLIA (480 000 €, diminuée de la soulte et des honoraires) et l'emprunt de 180 000 € repris par PERCHAVAL.

---

### Réponses tolérées
- **2.1** : première voie présentée sans le chiffrage du rachat (308 000 €) : item accordé si le refus de M. SAULDRAC et l'exigence de 100 % sont relevés ; fusion simplifiée citée comme impossible faute de détention de toutes les actions : acceptée, sans point supplémentaire ; mention de la procédure allégée ouverte à partir de 90 % des droits de vote : acceptée, sans point supplémentaire (aspects juridiques hors mission).
- **2.2** : sens non discuté, si le candidat écrit que la valeur comptable s'impose sous contrôle commun quel que soit le sens : item « sens » accordé.
- **2.3** : parité exacte donnée en décimal (1,0267) ; pourcentages arrondis à une décimale (96,8 % / 3,2 %).
- **2.4** : parité exacte traitée par lots (13 lots de 75 actions, soit 1 001 actions PERCHAVAL, et 25 actions NICHÉLIA formant des rompus) : accordée si la conclusion (fraction d'action payée en espèces ou achat de rompus) est juste.
- **2.5** : dettes fiscales et sociales regroupées ; actif net calculé par les capitaux propres de NICHÉLIA, avec la composition présentée en valeurs nettes : item « tableau » accordé pour moitié.
- **2.6** : résultats accumulés calculés par la variation des seules autres réserves et du résultat de la période (980 000 – 300 000 + 120 000 = 800 000) : accordé. Origine du surplus présentée sans le détail chiffré, si les trois causes sont citées : 0,5 sur 0,75.
- **2.7** : subvention traitée sans le calcul annuel de 7 500 € : item accordé pour moitié.
- **2.8** : F1 présentée sans la soulte, puis 4561 / 512 pour 8 000 € ; terrain en 211 ou 2111 ; dépréciation des stocks en 3955 ; dettes sociales en 431 ; F4 et F5 réunies ; autres comptes de tiers cohérents chez NICHÉLIA.
- **2.9** : boni passé en une seule ligne puis ventilé par une seconde écriture : accordé si les montants finaux sont exacts.
- **2.10** : subvention reconstituée pour son montant net (crédit du compte 131 pour 60 000 €, sans mouvement du compte 139), si le prélèvement sur la prime (60 000 €) est juste : 0,25 de moins ; TVA des honoraires non traitée (1042 22 500, 444 7 500 / 512 30 000) : accordée.
- **2.11** : toute présentation exacte et cohérente des capitaux propres.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : calculée sur 2 360 000 € (2 252 000 €), sans déduire la soulte (136 000 €), ou en oubliant que la quote-part de 2 124 000 € n'est pas rémunérée.
- `JUR-R03` Reconstitution des amortissements dérogatoires ou de la subvention oubliée ; ou dérogatoires et subvention déduits de l'actif net apporté **et** reconstitués ensuite (double prélèvement sur la prime).
- `JUR-R02` Boni mal analysé : calculé sur la valeur réelle de NICHÉLIA ; porté en totalité en résultat, ou en totalité en capitaux propres ; résultats accumulés comptés à 100 % (800 000 €) au lieu de la quote-part de 90 %, ou égalés à la variation totale des capitaux propres (960 000 €, soit 864 000 € en résultat financier).
- `JUR-R05` Adaptation insuffisante à la renonciation : 10 000 actions émises pour toutes les actions NICHÉLIA, plafond de la soulte calculé sur le nominal des actions NICHÉLIA ; valeur réelle retenue parce que les valeurs réelles sont connues.
- `JUR-F04` F2, F3 et F4 non vérifiées (égalité des débits et des crédits).
- `JUR-F07` Annexes mal exploitées : absence de distribution depuis 2019 ignorée, dette de 50 000 € envers PERCHAVAL laissée dans les dettes reprises après l'opération.
- Propres au cas : dissolution sans liquidation proposée sans relever qu'elle exige 100 % du capital ; immobilisations reprises pour leur valeur nette sans leurs amortissements ; boni inscrit en 761 Produits de participations ; part du boni en résultat financier laissée dans le résultat fiscal ; honoraires imputés pour leur montant brut.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I et II 1°) ; C. civ. art. 1844-5 ; PCG art. 710-1, 710-2, 740-1, 760-1 à 760-3 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, pas d'échange des actions détenues par l'absorbante, dissolution par confusion de patrimoine réservée à l'associé unique, champ du titre VII, parité calculée sur les valeurs fournies | [V] L. 236-1 et L. 236-3 relus le 31/12/2026 ; PCG p. 81-82 et 90-91 | F01 § 1, § 4 et § 5.1 ; F02 § 1 |
| PCG art. 741-1, 741-2, 743-1, 743-3, 744-2 | Contrôle commun, valeur comptable quel que soit le sens, actif net suffisant, reprise des valeurs de l'absorbée | [V] p. 82-85 | F01 § 2 et § 3 |
| PCG art. 745-1, 745-2 ; BOI-IS-FUS-10-50-20 § 20 | Boni, part en résultat financier (résultats accumulés non distribués) et en capitaux propres ; calcul des résultats par la variation des réserves | [V] p. 86 ; BOI relu le 31/12/2026 | F01 § 5.2 et § 9 ; F02 § 2 bis |
| Résultats accumulés hors provisions réglementées et subvention | Exclusion des amortissements dérogatoires et du solde de la subvention | Conséquence directe de l'art. 745-2 | F01 § 5.2 (complément du 31/12/2026) |
| PCG art. 214-8, 313-1 ; corrigé du sujet zéro | Provisions réglementées et subvention comprises dans l'actif net apporté, reconstituées par prélèvement sur la prime | [V] | F01 § 8 |
| CGI art. 210 C-1, 210-0 A (I 1° a, I 3° et III), 210 A-1 et 210 A-3 ; BOI-IS-FUS-10-10-10 § 10 et 20 ; BOI-IS-FUS-10-20-30 § 210, 330, 360 et 380 ; BOI-IS-FUS-30-20 § 10 | Conditions du régime de faveur, soulte, fusion-renonciation, plus-values non imposées, résultat de la période imposé, dérogatoires reconstitués, engagements | [V] | F02 § 1 et § 2 |
| CGI art. 42 septies, 1, al. 5 ; BOI-IS-FUS-10-20-40-10 § 180 | Option du traité pour la subvention, réintégration selon le plan de l'absorbée en valeur comptable | [V] | F02 § 1 et § 2 ; F01 § 8 |
| Reconstitution de la subvention (1042 et 139 / 131) | Écriture | Convention de rédaction | F01 § 8 |
| CGI art. 210 A-1, al. 2 ; BOI-IS-FUS-10-50-20 § 1 | Boni non imposé et déduction extra-comptable de la part en résultat financier | [V] | F02 § 2 bis |
| PCG art. 212-9 ; avis CU CNC n° 2000-D (recueil p. 103) | Frais de fusion imputés sur la prime, nets d'impôt | [V] | F01 § 7 |
| C. civ. art. 1349 | Extinction par confusion de la créance et de la dette réciproques | [V] | F01 § 8 |
| Comptes 768 et 1042 pour le boni | Choix des comptes | Convention de rédaction | F01 § 5.2 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 H2A, CNCC, compagnie régionale ; ordre des experts-comptables ; à qui s'adresser | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Suppléant ; remplacement jusqu'à l'expiration du mandat ; succession ; échéance | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Familiarité ; esprit critique ; mesures de sauvegarde | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative à la possibilité de fraudes ; présomption sur les produits ; application | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile ; prescription et point de départ ; assurance | `3.1.e` Mise en cause de la responsabilité | 1 |
| 3.6 Régularité, sincérité, image fidèle ; remise du Client ; assurance raisonnable | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Vérifications à toute époque ; intervention avant la clôture ; refus maintenu | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Ventes et clients : risques et assertions ; risque inhérent et risque lié au contrôle ; seuil | `3.2.c` Approche par les risques | 2,5 |
| 3.9 Procédures ; recalcul des remises ; écritures ; rapports au seuil ; résultat arrêté | `3.2.d` Démarche d'audit | 3,5 |
| 3.10 Certification sans réserve ; observation sur le changement de méthode ; réserve | `3.2.e` Portée des opinions | 2 |
| 3.11 Norme volontaire ; plafond de la chaîne de valeur en 2026 et à partir de 2027 ; étendue et limites | `3.3.a` Contexte et normes de durabilité | 3 |
| 3.12 Double matérialité ; impacts, risques et opportunités ; comparabilité et vérifiabilité | `3.3.b` Principes de construction du reporting | 3,5 |
| 3.13 Vérification contractuelle et axes de la mission légale ; assurance limitée ; indépendance | `3.4.a` Objectifs de la mission et nature de l'assurance | 1,5 |
| 3.14 Procédures ; recalcul du taux et des pertes ; rapport au seuil | `3.4.b` Démarche | 2,5 |
| 3.15 Avis de conformité assorti d'une réserve motivée ; non-conformité ; comparaison avec l'opinion sur les comptes | `3.4.c` Portée des avis | 1,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 « Qui contrôle votre cabinet ? » (1,5 pt)

**Les instances de la profession de commissaire aux comptes (0,75 pt)**
- La **Haute autorité de l'audit (H2A)**, autorité publique indépendante, régule la profession : elle inscrit les commissaires aux comptes et tient la liste, adopte les **normes** (déontologie, exercice professionnel), définit le cadre et les orientations des **contrôles** de l'activité des professionnels, mène les **enquêtes** et prononce les **sanctions** par sa commission des sanctions [V L. 820-1 I, L. 820-2 I]. Pour les commissaires aux comptes qui, comme TALVENCE ici, n'ont pas de mandat d'entité d'intérêt public, elle peut déléguer à la CNCC l'inscription, le suivi de la formation continue et les contrôles [V L. 820-1 II, L. 820-14 al. 2].
- La **Compagnie nationale des commissaires aux comptes (CNCC)**, établissement d'utilité publique, **représente** la profession auprès des pouvoirs publics, concourt à son bon exercice, à sa surveillance et à la défense de l'honneur et de l'indépendance de ses membres ; elle rend un avis sur les projets de normes [V L. 821-12, L. 820-23 IV].
- Les **compagnies régionales**, une par ressort de cour d'appel, auxquelles chaque commissaire aux comptes est rattaché ; le cabinet notifie ses nominations à sa compagnie régionale [V L. 821-12, R. 821-44, D. 821-173].

**L'ordre des experts-comptables (0,25 pt)** : le conseil national de l'ordre et les conseils régionaux encadrent l'**expertise comptable** (tableau de l'ordre, surveillance de l'exercice de cette profession, conciliation des différends professionnels et des différends d'honoraires des experts-comptables) [V ord. 45-2138 art. 1, 28, 31, 33 ; décret 2012-432 art. 159-160]. L'inscription de TALVENCE au tableau couvre ses missions d'expertise comptable (par exemple auprès de CALDORNE) ; l'ordre n'a **aucune compétence** sur la mission de commissaire aux comptes de POTALVÈNE [S, F09 § 28, § 47].

**À qui s'adresser (0,5 pt)**
- **Contestation des honoraires** : le litige sur la rémunération du commissaire aux comptes relève de la **conciliation du président de la compagnie régionale** [V R. 821-196], non de l'ordre.
- **Travail jugé défaillant** : la H2A est l'autorité des contrôles, des enquêtes et des **sanctions professionnelles prononcées par la H2A** ; Mme BOURDELLE peut lui signaler les faits [S, voie de signalement]. Si elle estime avoir subi un préjudice, la réparation relève de la responsabilité civile du cabinet devant le juge (question 3.5) [V L. 821-37 ; S]. Les aspects de procédure ne sont pas attendus.

**Réponses tolérées**
- Une présentation en tableau (instance, nature, rôle) : points complets.

**Erreurs fréquentes**
- Renvoyer la présidente vers l'ordre des experts-comptables pour la mission de commissaire aux comptes (`JUR-A01`).
- Présenter la CNCC comme l'autorité qui adopte les normes ou prononce les sanctions (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 820-1 I-II, L. 820-2, L. 820-14, L. 820-23 IV, L. 821-12, R. 821-44, D. 821-173, R. 821-196 | H2A ; délégation à la CNCC ; CNCC et compagnies régionales ; conciliation des honoraires | [V] | F09 § 1, § 3.2, § 28, § 30 |
| Ord. 45-2138 art. 1, 28, 31, 33 ; décret 2012-432 art. 159-160 | Ordre des experts-comptables ; conciliation | [V] ; incompétence sur la mission de commissaire aux comptes : [S] | F09 § 2.2, § 2.3, § 47 |

### 3.2 « Votre intervention n'est qu'un intérim » (1,5 pt)

**Le rôle du suppléant (0,5 pt)**
- Lorsque le commissaire aux comptes désigné est une **personne physique** ou une société unipersonnelle, un ou plusieurs **suppléants** sont désignés dans les mêmes conditions ; ils sont appelés à remplacer le titulaire en cas de refus, d'empêchement, de **démission**, de **retrait de la liste** ou de décès [V L. 821-40 I al. 3].
- La mission du suppléant appelé à remplacer le titulaire **prend fin à la date d'expiration du mandat** de ce dernier, sauf empêchement temporaire [V L. 821-40 I al. 4] ; le commissaire aux comptes nommé en remplacement ne demeure en fonction que jusqu'à l'expiration du mandat de son prédécesseur [V L. 821-44 al. 2].

**Application à POTALVÈNE (0,75 pt)**
- M. LACHAUME, personne physique, a démissionné pour un **motif légitime**, la cessation définitive d'activité [V code de déontologie art. 28 I a)], et a demandé son retrait de la liste : deux cas de remplacement. TALVENCE lui a **succédé de plein droit** le 01/10/2026, sans nouvelle décision des associés.
- Le mandat de M. LACHAUME couvre les exercices **2023 à 2028** : TALVENCE est **titulaire** jusqu'à la décision collective des associés qui statuera, en 2029, sur les comptes de 2028 [V L. 821-44 al. 1]. Ce n'est pas un intérim : il certifie les comptes de 2026, 2027 et 2028.
- Le projet de Mme BOURDELLE est **impossible** : il n'y a ni mandat « tombé » ni poste vacant ; les associés ne peuvent pas révoquer le commissaire aux comptes ; seul le juge peut le relever de ses fonctions, en cas de **faute ou d'empêchement** [V L. 821-50] ; la récusation devait être demandée dans les trente jours de la désignation [V L. 821-49, R. 821-176]. La présidente ne « choisit » pas : la désignation relève de la **décision collective des associés** [V L. 227-9 al. 2].
- Démarche du cabinet : avant de succéder, le suppléant s'assure auprès du titulaire démissionnaire que son départ n'est pas motivé par une volonté de l'entité de **contourner les obligations légales** [V code de déontologie art. 26 I al. 2] ; il obtient l'accès aux informations et documents pertinents du prédécesseur [V L. 821-44 al. 3]. TALVENCE, société à plusieurs associés, n'appelle pas de nouveau suppléant [V L. 821-40 I al. 3 ; S, application].

**À l'échéance du mandat (0,25 pt)** : en 2029, les associés désigneront un commissaire aux comptes pour **six exercices** (2029 à 2034), POTALVÈNE dépassant les seuils (hypothèse) : la limitation à trois exercices, réservée aux désignations volontaires, ne s'applique pas [V L. 821-44, L. 821-46 ; L. 227-9-1 al. 2]. Ils pourront renouveler TALVENCE ou choisir un autre cabinet ; si le cabinet n'est pas renouvelé, il est entendu s'il le demande [V L. 821-51]. Un suppléant ne sera à désigner que si le nouveau titulaire est une personne physique ou une société unipersonnelle [V L. 821-40 I al. 3].

**Réponses tolérées**
- Une réponse qui ne mentionne pas la récusation : points complets.

**Erreurs fréquentes**
- Présenter le suppléant comme désigné pour un nouveau mandat de six exercices (`JUR-A01`).
- Admettre une révocation par les associés ou une désignation par la seule présidente (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-40 I al. 3-4, L. 821-44 al. 1-3, L. 821-46, L. 821-49, L. 821-50, L. 821-51, R. 821-176, L. 227-9, L. 227-9-1 | Suppléant ; durée ; relèvement ; récusation ; décision collective ; six exercices | [V] (L. 821-40 relu le 31/12/2026) ; application : [S] | F09 § 3.4, § 3.5, § 3.7, § 19, § 21, § 51 |
| Code de déontologie art. 26 I al. 2, art. 28 I | Contact du prédécesseur ; démission pour cessation définitive d'activité | [V] | F09 § 3.7, § 19 |

### 3.3 « Je connais la maison » (1,5 pt)

**Analyse (1 pt)**
- Le commissaire aux comptes exerce avec **impartialité** et **indépendance**, en réalité et en apparence, sans liens personnels de nature à influencer ses conclusions, et avec **esprit critique** [V code de déontologie art. 4, 5 I, 6]. Il identifie les risques qui pèsent sur ces principes, notamment ceux qui résultent de liens personnels, et ne poursuit la mission que si son jugement n'est pas affecté [V code de déontologie art. 19 I].
- La situation de M. VARENNOT présente une menace dite de **familiarité** (terme doctrinal, absent des textes) : **huit ans** sur le même dossier, dont il a dirigé chaque année les tests sur les ventes, relation amicale régulière avec la présidente, tutoiement [S, F10 § 28]. L'amitié n'est pas un lien personnel interdit, limité par le code à la famille proche et au conjoint : ce n'est **pas une incompatibilité**, mais une **situation à risque** [V code de déontologie art. 32].
- La note du 02/11/2026 montre que la menace **affecte déjà son jugement** : renoncer aux confirmations et au recalcul des remises sur la seule confiance (« ne m'a jamais caché quoi que ce soit ») méconnaît l'esprit critique et la réponse aux risques, alors que les remises sont un poste exposé (question 3.4). Le cabinet aurait d'ailleurs manqué la remise de 260 000 €.
- POTALVÈNE n'est ni une entité d'intérêt public ni une entité de L. 612-1 : aucune **rotation** légale du signataire ne s'impose [V L. 821-34 I ; S, F10 § 6]. La réponse relève donc des sauvegardes.

**Mesures (0,5 pt)**
- **Rejeter** la proposition : maintenir les confirmations et le recalcul des remises, décidés selon l'évaluation des risques [V NEP procédures § 03-13].
- **Sauvegardes** : revue des travaux et des conclusions sur les ventes par **Mme MOUTHIER**, associée extérieure au dossier ; travaux sur les ventes confiés à un autre membre de l'équipe ; échanges avec la présidente conduits par écrit et documentés ; envisager un changement d'associé signataire au cours du mandat [V A. 821-55 § 23-30 ; S].
- **Documenter** l'analyse et les mesures [V A. 821-55 § 41-43] ; en cas de doute sérieux, demander l'avis de la H2A [V code de déontologie art. 19 II].

**Réponses tolérées**
- Une analyse en termes de risque pour l'**apparence** d'indépendance ou d'atteinte à l'esprit critique, sans le mot « familiarité » : points complets si les sauvegardes sont proposées.

**Erreurs fréquentes**
- Qualifier l'amitié d'incompatibilité imposant la démission (`JUR-A03`).
- Imposer une rotation légale à une SAS qui n'est pas une entité d'intérêt public (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 6, 19, 32 ; A. 821-55 § 23-30, § 41-43 ; L. 821-34 I | Impartialité ; indépendance ; esprit critique ; lien personnel ; sauvegardes ; rotation | [V] ; qualification de familiarité : [S] | F10 § 2.1, § 6, § 12, § 28 |
| NEP procédures § 03-13 | Procédures en réponse aux risques | [V] | F11 § 5 |

### 3.4 La norme relative à la possibilité de fraudes (1,5 pt)

**La norme (0,25 pt)** : la NEP relative à la **prise en considération de la possibilité de fraudes lors de l'audit des comptes** ; une fraude est un acte **intentionnel** portant atteinte à l'image fidèle et de nature à induire en erreur l'utilisateur des comptes, ou un détournement d'actifs [V NEP fraudes § 01-04].

**Les principes qu'elle impose (0,75 pt)**
- **Esprit critique** tout au long de l'audit, la fraude s'accompagnant de procédés destinés à la dissimuler [§ 04-06] ; **échanges au sein de l'équipe** sur les éléments exposés et sur les **incitations, pressions et opportunités** [§ 07-11].
- Demandes d'information à la direction et aux personnes utiles ; analyse des facteurs de risque [§ 12-18].
- **Présomption** de risque de fraude dans la **comptabilisation des produits** : le commissaire aux comptes qui l'écarte justifie ce choix dans son dossier ; pour tout risque de fraude identifié, il évalue la conception et la mise en œuvre des contrôles de l'entité [§ 19].
- Réponses adaptées : affectation de l'équipe, élément d'**imprévisibilité**, procédures complémentaires, examen des écritures d'inventaire [§ 20-22] ; **déclarations écrites** de la direction et communication des fraudes relevées [§ 27-30].

**Application à POTALVÈNE (0,5 pt)**
- La présomption ne peut pas être écartée : les remises de fin d'année sont **négociées et signées par la présidente seule**, enregistrées d'après un fichier tenu par son assistante, **sans rapprochement** avec les contrats (**opportunité**) ; la clause de l'emprunt majore le taux si le résultat avant impôt passe sous 1 800 000 € (**pression**) : sans la remise, il atteint 2 000 000 € ; avec, 1 740 000 €.
- Le cabinet inscrit ce risque au plan de mission, refuse l'allègement proposé (question 3.3), recalcule les remises **contrat par contrat** à partir des contrats signés, demande une **confirmation** au Client, examine les **avoirs** de janvier 2027 et obtient une déclaration écrite de la présidente.
- L'omission constatée **n'établit pas** une fraude : l'intention n'est pas démontrée (la présidente invoque un oubli). Elle est corrigée ; le cabinet la communique à la présidente, réévalue son analyse et en tient compte dans ses autres travaux [§ 23-26, § 28].

**Réponses tolérées**
- Le « triangle de la fraude » (pression, opportunité, justification), présenté comme une grille d'analyse : points complets.

**Erreurs fréquentes**
- Qualifier l'omission de fraude sans élément sur l'intention, ou en conclure que le cabinet doit démissionner (`JUR-A01`).
- Citer la norme sans l'appliquer aux remises et au contrat du Client (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP fraudes § 01-30 | Définition ; esprit critique ; facteurs ; présomption sur les produits ; réponses ; déclarations ; communication | [V] ; application : [S] | F11 § 20.1 |

### 3.5 « Jusqu'à quand aurais-je pu agir ? » (1 pt)

**Conditions (0,5 pt)**
- Le commissaire aux comptes est responsable, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de ses fonctions [V L. 821-37 al. 1]. M. BLANCHARDOT devrait établir une **faute**, un **préjudice** et un **lien de causalité** [S, F09 § 7.1].
- La certification repose sur une assurance raisonnable : le cabinet n'est pas garant de l'absence de toute anomalie [S]. Il aurait commis une faute s'il n'avait pas mis en œuvre les diligences des normes, par exemple en suivant la proposition du 02/11/2026 (ni confirmation ni recalcul). Le préjudice serait le prix payé en trop pour des actions évaluées sur un résultat surévalué de 260 000 € ; il n'y a pas d'indemnisation sans préjudice.

**Délai et point de départ (0,25 pt)** : l'action se prescrit par **trois ans à compter du fait dommageable** ou, s'il a été **dissimulé**, de sa **révélation** [V L. 821-38, L. 225-254 al. 1]. Le fait dommageable s'entend de la certification : avec un rapport daté du 26/03/2027, jusqu'au 26/03/2030 ; si une dissimulation était imputable au cabinet, le délai ne courrait qu'à partir de sa révélation [S, point de départ].

**Garantie (0,25 pt)** : tout commissaire aux comptes inscrit est couvert par une **assurance obligatoire** de la responsabilité civile ; l'obligation vise aussi la société de commissaires aux comptes, sans préjudice de l'obligation des associés de s'assurer personnellement [V R. 821-85, R. 821-109].

**Réponses tolérées**
- La mention de la responsabilité disciplinaire, qui ne répare pas le préjudice : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Confondre la responsabilité civile avec les sanctions professionnelles, ou appliquer la prescription de droit commun de cinq ans (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37 al. 1, L. 821-38, L. 225-254 al. 1, R. 821-85, R. 821-109 | Responsabilité envers les tiers ; trois ans ; dissimulation ; assurance | [V] ; point de départ : [S] | F09 § 7.1, § 13, § 30, § 44 |

### 3.6 « Vous ne pouvez pas exiger mieux que la régularité » (1,5 pt)

**Définitions (0,5 pt)**
- **Régularité** : conformité aux règles et procédures en vigueur ; **sincérité** : application de bonne foi de ces règles, pour traduire la connaissance que les responsables de l'établissement des comptes ont de la réalité et de l'importance relative des événements enregistrés [V PCG art. 121-3].
- **Image fidèle** : les états reflètent une image fidèle du patrimoine, de la situation financière et du résultat à la clôture [V PCG art. 121-1]. Le commissaire aux comptes certifie les trois [V L. 821-53 al. 1].

**Application à la remise du Client (0,75 pt)**
- L'argument de la présidente échoue **dès la régularité** : la remise est acquise par le Client sur les ventes de **2026**, en application du contrat signé le 02/02/2026 ; c'est un passif né au cours de l'exercice, qui doit être rattaché à 2026 même s'il est connu ou facturé après la clôture [V PCG art. 513-4]. La date de l'avoir est sans portée : le compte 4198 sert précisément aux avoirs à établir [V PCG art. 1222-70 ; liste des comptes].
- La **sincérité** n'est pas davantage respectée : la présidente, qui a négocié et signé le contrat, connaissait la remise ; les comptes ne traduisent pas cette connaissance.
- L'**image fidèle** du résultat est faussée : chiffre d'affaires surévalué de 260 000 €, résultat avant impôt de 2 000 000 € au lieu de 1 740 000 € (surévalué de 260 000 €, soit 13,0 % du résultat présenté), au-dessus du seuil de 1 800 000 € de la clause bancaire, alors qu'il est en dessous ; créance sur le Client présentée sans la dette d'avoir.

**Assurance raisonnable (0,25 pt)** : le cabinet exprime une opinion fondée sur une **assurance raisonnable**, élevée mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives ; il ne garantit ni l'exactitude de chaque écriture ni la qualité de la gestion [V NEP principes § 08-09 ; L. 821-55].

**Réponses tolérées**
- Une analyse qui situe l'anomalie sur la seule sincérité ou la seule image fidèle, si la séparation des exercices est justifiée : 0,25 pt de moins.

**Erreurs fréquentes**
- Admettre que la date de l'avoir rattache la remise à 2027 (`JUR-A01`).
- Réciter les définitions sans les appliquer à la remise (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 121-1, 121-3, 513-4, 1222-70 ; liste des comptes (4198, 7091) ; C. com. L. 821-53 al. 1, L. 821-55 ; NEP principes § 08-09 | Image fidèle ; régularité et sincérité ; passifs nés dans l'exercice ; remises ; assurance raisonnable | [V] ; application : [S] | F11 § 1.1, § 20.2, § 39, § 54 |

### 3.7 « Venez après l'arrêté des comptes » (1,5 pt)

**Les droits du commissaire aux comptes (0,5 pt)** : **à toute époque de l'année**, il opère toutes vérifications et tous contrôles qu'il juge opportuns et peut se faire communiquer **sur place** toutes les pièces utiles, notamment contrats, livres et documents comptables ; il peut se faire assister de collaborateurs qu'il fait connaître nommément [V L. 821-60]. Le calendrier des travaux relève de lui, non de la direction ; la présidente peut seulement en discuter l'organisation pratique [S].

**Intérêt d'une intervention avant la clôture pour POTALVÈNE (0,5 pt)**
- Premier exercice certifié par TALVENCE : prendre connaissance de l'entité, des procédures de vente et de remise, et évaluer les risques avant la clôture [V NEP risques § 21-44 ; NEP planification § 10-14].
- Identifier tôt les **contrats annuels** et le circuit des remises, préparer les **demandes de confirmation** (envoyées le 11/01/2027) et la séparation des exercices ; répartir les travaux pour tenir le délai du rapport [V NEP procédures : travaux en cours d'exercice possibles ; S].
- L'intervention de décembre a révélé l'absence de rapprochement entre contrats et remises, qui a orienté les travaux de janvier.

**Si le refus avait été maintenu (0,5 pt)**
- Le refus de laisser opérer les vérifications ou de communiquer les pièces est un **délit d'obstacle** pour le dirigeant (cinq ans d'emprisonnement et 75 000 € d'amende) [V L. 821-6 3°].
- Le cabinet aurait informé la présidente par écrit, en rattachant le refus aux irrégularités qu'il porte à la connaissance de l'organe de direction [V L. 821-63 I ; S, rattachement] et adapté son approche (travaux plus étendus après la clôture). S'il n'avait pas pu réunir des éléments suffisants, la **limitation** aurait conduit à une certification avec réserve pour limitation, ou à une impossibilité de certifier si ses incidences n'étaient pas circonscrites [V NEP rapport § 11, § 14].

**Réponses tolérées**
- Une réponse qui ne chiffre pas la sanction du délit d'obstacle : points complets.

**Erreurs fréquentes**
- Admettre que le commissaire aux comptes n'intervient qu'après l'arrêté des comptes (`JUR-A01`).
- Faire d'un refus d'accès une cause de réserve pour désaccord (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-6 3°, L. 821-63 I | Vérifications à toute époque ; communication sur place ; obstacle ; communication | [V] (L. 821-60 relu le 31/12/2026) | F09 § 5 ; F11 § 2 |
| NEP risques § 21-44 ; NEP planification § 10-14 ; NEP procédures ; NEP rapport § 11, § 14 | Prise de connaissance ; plan de mission ; travaux en cours d'exercice ; limitation | [V] ; application : [S] | F11 § 5, § 8.1, § 39 |

### 3.8 Le cycle ventes et clients : risques, assertions et seuil (2,5 pts)

**Risques et assertions (1,25 pt : 0,25 pt par risque relié à ses assertions et justifié par les annexes, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Remises de fin d'année omises ou sous-évaluées | Contrats signés par la présidente seule, fichier des contrats non rapproché ; premier contrat du Client | Exhaustivité et mesure (remises) ; exhaustivité (avoirs à établir) |
| Remises de 2026 rattachées à 2027 | Avoirs émis en janvier | Séparation des exercices |
| Ventes de décembre non livrées ou retournées | Retour de barquettes livrées le 18/12/2026 | Réalité et séparation des exercices (ventes) ; exhaustivité (avoirs) |
| Créances surévaluées | Créance de 2 480 000 € sur le Client, sans la remise ; barquettes défectueuses | Existence ; évaluation et imputation (créances) |
| Information insuffisante sur la dépendance au Client | 44,3 % des ventes | Exhaustivité ; présentation et intelligibilité |

**Risque inhérent et risque lié au contrôle (0,75 pt)**
- **Risque inhérent élevé** : remises calculées sur un barème avec un saut de taux à 8 000 000 € ; premier contrat du Client, 44,3 % des ventes ; **présomption de risque de fraude** dans la comptabilisation des produits, renforcée par la clause bancaire (question 3.4) [V NEP risques § 02, § 39-40 ; NEP fraudes § 19].
- **Risque lié au contrôle élevé** : contrats négociés et signés par une seule personne ; aucun rapprochement entre contrats, fichier et remises comptabilisées ; comptable unique [V NEP principes § 11].
- **Conséquence** : procédures de substance étendues, sans appui sur les procédures de l'entité, avec un élément d'imprévisibilité (question 3.9) [V NEP procédures § 03-13 ; NEP fraudes § 20].

**Le seuil de signification (0,5 pt)**
- Montant au-delà duquel les décisions économiques ou le jugement fondé sur les comptes sont susceptibles d'être influencés ; il relève du **jugement professionnel**, à partir de critères pertinents, sans pourcentage fixé par les normes [V NEP caractère significatif § 6, § 10, § 17-18].
- **Justification** : 150 000 € représentent **7,5 %** du résultat avant impôt de 2026 avant corrections (2 000 000 €) et **8,1 %** du résultat moyen de 2024 à 2026 (1 860 000 €), **0,64 %** du chiffre d'affaires net (23 431 000 €) et **2,0 %** des capitaux propres au 31/12/2025 (7 500 000 €). Le résultat est le critère pertinent pour des associés et une banque attentifs au résultat (clause de l'emprunt), et ces rapports sont dans des ordres de grandeur usuels [S].

**Réponses tolérées**
- Une justification fondée sur le chiffre d'affaires ou les capitaux propres, si le choix est argumenté : points complets.
- Un seuil plus bas pour les remises, présenté comme une faculté : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Confondre la réalité (flux) et l'existence (solde) (`JUR-A01`).
- Présenter le pourcentage retenu comme imposé par une norme (`JUR-A01`).
- Lister des risques génériques sans les rattacher aux annexes (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 9 ; NEP risques § 02, § 39-40 ; NEP principes § 11 ; NEP procédures § 03-13 ; NEP fraudes § 19-20 | Assertions ; risque inhérent et lié au contrôle ; présomption de fraude ; réponses | [V] ; application : [S] | F11 § 4.1, § 4.3, § 5, § 20.1 |
| NEP caractère significatif § 6, § 10, § 17-18 | Seuil ; critères ; jugement | [V] ; ordres de grandeur : [S] | F11 § 4.2 |

### 3.9 Procédures, recalcul des remises et écritures de correction (3,5 pts)

**Les procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Inventaire des contrats annuels** : demande à la présidente de tous les contrats signés en 2026, rapprochement avec le fichier des contrats et avec les ventes par client — *exhaustivité des remises*.
- **Recalcul des remises** client par client, à partir des contrats signés et des ventes de l'année, en appliquant la tranche atteinte — *mesure, exhaustivité* ; il peut prendre la forme d'une procédure analytique de substance, dont l'écart appelle des tests de détail [V NEP procédures analytiques § 06-10].
- **Demande de confirmation** au Client (et aux principaux clients) du solde et des remises dues — *existence, droits et obligations, exhaustivité des remises* [V NEP confirmations].
- **Examen des avoirs émis après la clôture** et des retours de janvier — *séparation des exercices, exhaustivité des avoirs à établir* [V NEP événements postérieurs § 05, § 08-09].
- **Tests de séparation des exercices** sur les livraisons et factures de fin décembre et de début janvier — *séparation des exercices, réalité des ventes*.
- **Examen des règlements postérieurs** et des litiges sur les créances — *évaluation des créances*.
- **Déclaration écrite** de la présidente : exhaustivité des contrats communiqués, anomalies non corrigées — *exhaustivité* [V NEP déclarations ; NEP fraudes § 27].

**Recalcul des remises (1 pt)**

| Client | Ventes de 2026 | Tranche atteinte | Remise due | Remise comptabilisée | Écart |
|---|---:|---|---:|---:|---:|
| Le Client | 10 400 000 | à partir de 8 000 000 : 2,5 % | **260 000** | 0 | − 260 000 |
| Crèmerie B | 4 600 000 | 4 000 000 à 8 000 000 : 1,5 % | 69 000 | 69 000 | 0 |
| Fromagerie C | 3 500 000 | moins de 4 000 000 : 0 % | 0 | 0 | 0 |
| **Total** | 18 500 000 | | **329 000** | **69 000** | **− 260 000** |

- Le taux de la tranche atteinte s'applique à **la totalité** des ventes (barème de l'annexe 3.3) : 10 400 000 × 2,5 % = 260 000 €, non (8 000 000 − 4 000 000) × 1,5 % + (10 400 000 − 8 000 000) × 2,5 %.
- Les remises comptabilisées ne représentent que 21,0 % des remises dues : l'écart de 260 000 € (79,0 % de l'attente, **1,73 fois** le seuil) n'est pas expliqué par la comptabilité ; il correspond exactement au contrat absent du fichier, à la réponse du Client et à l'avoir du 22/01/2027.

**Écritures de correction (0,75 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 7091 | Rabais, remises et ristournes accordés sur ventes de produits finis | 260 000 | |
| | 4198 | Rabais, remises, ristournes à accorder et autres avoirs à établir | | 260 000 |
| 31/12/2026 | 701 | Ventes de produits finis | 12 600 | |
| | 4198 | Rabais, remises, ristournes à accorder et autres avoirs à établir | | 12 600 |

  Libellés : remise de fin d'année 2026 due au Client, 2,5 % de 10 400 000 € (écriture X1, équilibrée à 260 000 €, enregistrée par la présidente) ; avoir à établir pour les barquettes défectueuses livrées le 18/12/2026 et retournées par la fromagerie C (écriture X2, équilibrée à 12 600 €, refusée). L'avoir de retour annule une vente : il se passe au débit du compte de ventes, le compte 709 étant réservé aux réductions accordées hors facture. Les barquettes ayant été détruites, aucun stock n'est à réintégrer.

**Rapports au seuil et résultat (0,75 pt)**

| Anomalie | Calcul | Rapport au seuil |
|---|---|---:|
| Remise du Client non comptabilisée (corrigée) | 260 000 / 150 000 | **1,73** |
| Avoir de la fromagerie C non comptabilisé (non corrigé) | 12 600 / 150 000 | 0,08 |
| Cumul avant correction | 272 600 / 150 000 | 1,82 |

- Résultat avant impôt arrêté par la présidente : 2 000 000 − 260 000 = **1 740 000 €** ; selon le cabinet : 1 740 000 − 12 600 = **1 727 400 €** (incidence fiscale ignorée, par convention). Chiffre d'affaires net : 23 431 000 − 260 000 = 23 171 000 €.
- La remise, significative, est corrigée ; l'avoir non corrigé, **0,08 fois** le seuil, n'est significatif ni par son montant ni par sa nature : il est récapitulé, communiqué à la présidente et mentionné dans sa déclaration écrite [V NEP anomalies § 14-17].

**Réponses tolérées**
- La remise imputée au compte 709 « Rabais, remises et ristournes accordés » : points complets.
- Un recalcul limité au Client, si l'absence d'écart sur les deux autres contrats est indiquée : points complets.
- L'avoir de retour imputé au compte 709 ou 7091 : points complets.

**Erreurs fréquentes**
- Appliquer les taux par tranches successives (120 000 € au lieu de 260 000 €) (`JUR-F07`).
- Écriture sans libellé ou non équilibrée (`JUR-F04`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP confirmations ; NEP procédures analytiques § 06-10 ; NEP événements postérieurs § 05, § 08-09 ; NEP déclarations ; NEP anomalies § 14-17 | Confirmation ; procédure analytique ; avoirs postérieurs ; déclaration ; anomalies non corrigées | [V] | F11 § 6.3, § 12.1, § 12.3, § 14.1, § 18.1, § 26 |
| PCG art. 513-4, 1222-70 et fonctionnement du compte 411 ; liste des comptes du PCG 2026 (7091, 709, 701, 4198) | Passif né dans l'exercice ; remises hors facture ; avoirs de retour au débit du compte de ventes ; comptes | [V] ; application : [S] | F11 § 20.2, § 26.4, § 39 |

### 3.10 L'opinion sur les comptes annuels de 2026 (2 pts)

**Opinion (1 pt)**
- La remise de 260 000 € est corrigée ; l'avoir de 12 600 € non corrigé (0,08 fois le seuil) n'est pas significatif ; aucune limitation (intervention de décembre acceptée, pièces communiquées). Les travaux procurent une assurance raisonnable que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives.
- Le cabinet exprime une **certification sans réserve** [V NEP rapport § 08 ; R. 821-180], avec la justification des appréciations [V NEP rapport § 15].

**Observation sur le changement de méthode (0,75 pt)**
- Le provisionnement des indemnités de départ à la retraite est la **méthode de référence** ; l'adopter **n'a pas à être justifié** et le choix est irréversible [V PCG art. 121-5, 324-1]. L'effet à l'ouverture (360 000 €, **2,40 fois** le seuil) est imputé sur le report à nouveau, ce qui est conforme [V PCG art. 122-3] ; l'annexe décrit le changement et donne l'information comparative [V L. 123-17].
- Le changement étant correctement traduit et décrit, le cabinet **formule une observation** qui attire l'attention du lecteur sur cette note de l'annexe [V NEP changements comptables § 07 ; NEP rapport § 07]. Une observation **n'est pas une réserve** : elle ne modifie pas l'opinion et ne peut suppléer une information absente.

**Ce qui aurait conduit à une réserve (0,25 pt)** : le refus de corriger la remise, anomalie significative (1,73 fois le seuil) dont les incidences sont circonscrites à un poste chiffré, aurait conduit à une **certification avec réserve pour désaccord**, motivée dans le fondement de l'opinion ; de même, une annexe muette sur le changement de méthode [V NEP rapport § 09-10 ; NEP changements comptables § 06].

**Réponses tolérées**
- La mention que le cumul des anomalies non corrigées reste sous le seuil : points complets.

**Erreurs fréquentes**
- Émettre une réserve pour une anomalie corrigée, ou présenter l'observation comme une réserve (`JUR-A02`).
- Omettre l'observation obligatoire sur le changement de méthode (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 07-10, § 15 ; R. 821-180 ; NEP changements comptables § 06-07 | Sans réserve ; observation ; réserve pour désaccord | [V] ; qualification : [S] | F11 § 8.1, § 12.2, § 34 |
| PCG art. 121-5, 122-3, 324-1 ; C. com. L. 123-17 | Méthode de référence ; effet à l'ouverture en report à nouveau ; annexe | [V] | F11 § 34 |

---

### Partie B – Durabilité (12 points)

### 3.11 « Sommes-nous obligés de répondre ? » (3 pts)

**POTALVÈNE et la norme volontaire (0,75 pt)**
- POTALVÈNE n'est pas tenue de publier des informations en matière de durabilité (hypothèse) ; elle n'a donc ni état de durabilité à établir ni obligation d'en faire vérifier [S].
- La **norme volontaire** permet aux entreprises non soumises, comptant jusqu'à 1 000 salariés, de publier volontairement des informations de durabilité, selon un **module de base** et, le cas échéant, un **module complet** ; elle vise notamment à répondre aux demandes des entreprises soumises sur leur chaîne de valeur, des banques et des investisseurs ; elle n'impose ni publication ni avis d'assurance [V norme volontaire § 1-7 ; règl. 2026/1560 consid. 5].

**Ce que le Client peut exiger (1,25 pt)**
- Avec 110 salariés, POTALVÈNE est une **entreprise protégée** de la chaîne de valeur du Client [V F12 § 31].
- **Pour 2026** : le plafond ne s'applique qu'aux exercices du Client commençant à compter du 01/01/2027. Aucune règle de durabilité n'oblige POTALVÈNE à répondre : la transmission des deux chiffres de 2026 est **volontaire** ; le Client ne peut l'imposer qu'en vertu du contrat ou des conditions commerciales qu'il négocie [S].
- **À partir de 2027** : le Client ne peut exiger que les informations de l'**annexe II** (énergie et émissions estimées, prélèvements d'eau, application des principes de l'économie circulaire, déchets et part recyclée ou réemployée, effectif, accidents comptabilisables, salaire minimum, conventions collectives, formation, et quelques informations du module complet) [V règl. 2026/1560 art. 1, 3-4, annexe II].
  - Au-delà, POTALVÈNE peut **refuser** : émissions de ses propres fournisseurs, plan de transition chiffré, audits sociaux de ses fournisseurs, mais aussi **ses deux informations** : la part de matière recyclée dans les achats relève au mieux du flux massique des matières (point c) du paragraphe 39), et les pertes de granulés de la rubrique B4, absents de l'annexe II.
  - La clause imposant de répondre à « l'intégralité » du questionnaire **n'est pas contraignante** au-delà de l'annexe II, sans effet sur le reste du contrat ; le Client doit indiquer à POTALVÈNE les questions qui dépassent le plafond et son droit de refus [V dir. 2013/34 art. 19 bis § 3, 29 bis § 3, rédaction de 2026 ; F12 § 31].
  - Le plafond n'interdit pas le **partage volontaire** : POTALVÈNE peut choisir de transmettre ses deux informations, compte tenu de l'enjeu commercial (critère de sélection de 2028) [S].

**Étendue et limites des deux informations (1 pt)**
- Elles renseignent deux aspects pertinents pour un fabricant d'emballages : la **ressource entrante** (part de matière recyclée) et une **pollution** propre à l'activité (granulés perdus). Elles s'accompagnent de la note de méthode, ce qui permet au Client de les comprendre et de les reprendre.
- Elles restent **deux chiffres isolés** : ni l'énergie, ni les émissions, ni les déchets, ni l'effectif ; elles ne constituent pas un rapport selon la norme volontaire, et POTALVÈNE ne peut pas s'en dire conforme [S, F12 § 43]. Un taux ne montre pas à lui seul des « efforts » : la progression publiée (34,5 % à 42,0 %) dépend d'un comparatif **non vérifié** et, en 2026, d'un lot sans certificat (question 3.14).
- Une information transmise doit être fidèle : en exagérant la part recyclée, POTALVÈNE exposerait le Client à reprendre une information inexacte dans son propre état [S].

**Réponses tolérées**
- Une analyse qui rattache la part de matière recyclée au principe général de l'économie circulaire (paragraphe 38, première phrase) pour admettre que le Client peut demander si POTALVÈNE applique ce principe, mais non le taux : points complets.

**Erreurs fréquentes**
- Appliquer le plafond aux informations de 2026 (`JUR-F07`).
- Présenter la clause « intégralité » comme opposable, ou au contraire interdire à POTALVÈNE de répondre au-delà du plafond (`JUR-A05`).
- Proposer à POTALVÈNE de concevoir de nouveaux indicateurs ou de se fixer des objectifs (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. 2026/1560 art. 1-4, consid. 4-5, annexe I § 1-7, B4 § 34, B7 § 38-39, annexe II ; dir. 2013/34 art. 19 bis § 3, 29 bis § 3 (rédaction de 2026) | Norme volontaire ; entreprise protégée ; plafond ; droit de refus ; date d'application | [V] (annexe II relue le 31/12/2026) ; application : [S] | F12 § 4, § 29, § 31, § 45 |

### 3.12 Double matérialité et caractéristiques des informations (3,5 pts)

**Les deux dimensions (0,75 pt)**
- **Matérialité d'impact** : impacts positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement, liés à ses activités propres et à sa **chaîne de valeur** amont et aval ; un impact négatif s'apprécie par sa **gravité** (ampleur, étendue, caractère irrémédiable) et, s'il est potentiel, par sa **probabilité** [V ESRS 1 (2026) § 39-40].
- **Matérialité financière** : effets financiers, actuels ou raisonnablement attendus, sur la situation, les performances, les flux de trésorerie, l'accès au financement ou le coût du capital, selon leur probabilité et leur ampleur ; les risques peuvent naître des impacts et des **dépendances** [V ESRS 1 (2026) § 47-48, § 50]. Un thème est matériel au titre de l'une, de l'autre ou des deux [V § 35].

**Impacts, risques et opportunités pour POTALVÈNE (1,25 pt)** (analyse qualitative, sans notation)
- **Impact positif réel** : la matière recyclée réduit le recours à la matière vierge et réemploie des déchets plastiques ; son ampleur dépend de la part réelle (36,0 % selon la méthode, question 3.14).
- **Impact négatif réel** : 0,3 t de granulés perdus dans l'environnement en 2026, sur une aire dont le fossé rejoint un ruisseau ; ampleur faible, mais pollution diffuse difficile à récupérer une fois dispersée [S]. **Impact négatif potentiel** : un déversement important au déchargement, plus probable avec onze incidents dans l'année.
- **Chaîne de valeur amont** : l'origine inconnue du lot du négociant ne permet pas de savoir s'il s'agit de matière recyclée.
- **Risques** : dépendance au Client (44,3 % des ventes), qui fera de la part recyclée un **critère de sélection** en 2028 ; surcoût de la matière recyclée (1 340 € contre 1 150 € la tonne, **16,5 %**) ; risque de réputation et de litige si une part recyclée transmise se révèle inexacte ; prix payé au prix du recyclé pour un lot non certifié.
- **Opportunités** : gagner des parts de marché auprès des laiteries qui recherchent des emballages recyclés, si la part certifiée progresse.

**Pourquoi le Client s'y intéresse (0,5 pt)** : POTALVÈNE est un fournisseur de sa **chaîne de valeur amont** ; les emballages de ses produits et la pollution liée à leur fabrication sont des impacts liés à cette chaîne, qu'il doit apprécier pour sa propre double matérialité et, s'ils sont matériels, décrire au moyen de données collectées ou d'estimations [V ESRS 1 (2026) § 39, § 62-65].

**Comparabilité et vérifiabilité (1 pt)**
- **Comparabilité** : même note de méthode en 2025 et en 2026, ce qui permet la comparaison dans le temps [V ESRS 1 (2026) appendice B, QC10-QC12 ; norme volontaire § 11] ; mais le taux de 2025 n'est pas vérifié, et le lot non certifié gonfle la progression (7,5 points publiés, 1,5 point selon la méthode). La définition par certificat tiers rend le taux comparable à celui d'autres fournisseurs qui retiennent la même définition, d'où l'intérêt de transmettre la note.
- **Vérifiabilité** : le taux repose sur des pièces externes (bons de réception, factures, certificats) et les pertes sur le registre et les bons de pesée, ce qui permet de les vérifier [V QC13-QC15] ; le caractère recyclé des 480 t, sans certificat ni origine connue, ne l'est pas : le taux de 42,0 % n'est ni vérifiable ni fidèle. Les pertes ne couvrent que les incidents consignés : leur fiabilité dépend de l'exhaustivité du registre, corroborée par les relevés des filtres.

**Réponses tolérées**
- La mention de la neutralité (le lot non certifié joue dans le sens favorable) : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Ne retenir que la matérialité d'impact et ignorer la dépendance au Client (`JUR-A06`).
- Évaluer la matérialité par une note chiffrée (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 35, § 39-40, § 47-48, § 50, § 62-65, appendice B (QC10-QC15) ; norme volontaire § 10-11 | Double matérialité ; gravité ; dépendances ; chaîne de valeur ; comparabilité ; vérifiabilité | [V] ; qualification : [S] | F12 § 6, § 7, § 27, § 29, § 32 |

### 3.13 La vérification confiée au cabinet et son indépendance (1,5 pt)

**Ce que couvre la vérification et l'assurance (0,75 pt)**
- C'est une **prestation**, non une mission légale : POTALVÈNE n'est tenue ni de publier ni de faire vérifier ; la vérification est définie par une **lettre de mission** [V L. 821-2 IV ; R. 821-195 ; S, F13 § 11].
- La mission légale s'organise en **quatre axes** : processus de double matérialité (et consultation du comité social et économique), conformité des informations, exigences relatives à la taxonomie, balisage à terme [V LD 2026 § 2 ; F13 § 2.2]. Ici, seul l'axe des **informations** a un objet, réduit à **deux informations** appréciées au regard de la **note de méthode** : aucune analyse de double matérialité (la norme volontaire n'en prévoit pas), aucune publication relative à la taxonomie, aucun balisage.
- **Assurance limitée** : vérifications moindres en nature, en étendue et en durée ; conclusion sous une **forme négative**, à la différence de la certification des comptes [V LD 2026, « Niveau d'assurance »].

**Indépendance (0,75 pt)**
- Avant d'accepter, le cabinet vérifie qu'il peut réaliser la prestation en toute indépendance et impartialité **et poursuivre** la certification des comptes [V A. 821-55 § 15].
- Il ne participe **ni à la collecte des données ni aux calculs**, faute de quoi il créerait un risque d'**autorévision**, interdit sans sauvegarde possible [V code de déontologie art. 5 II ; L. 821-28 IV].
- Honoraires fixés d'après le temps passé, **sans lien avec la conclusion** [V code de déontologie art. 13].
- La prestation est signée par **Mme MOUTHIER**, extérieure au dossier, ce qui écarte la menace de familiarité de M. VARENNOT (question 3.3) ; le cabinet documente cette analyse [V A. 821-55 § 41-43 ; S].

**Réponses tolérées**
- Une présentation en tableau comparatif avec la certification des comptes : points complets pour la comparaison.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou une assurance raisonnable (`JUR-A01`).
- Ne pas examiner l'indépendance du cabinet qui certifie déjà les comptes (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195 ; LD 2026 § 2, « Niveau d'assurance » | Prestation ; lettre de mission ; quatre axes ; assurance limitée | [V] ; application par analogie : [S] | F13 § 2, § 11 |
| A. 821-55 § 15, § 41-43 ; code de déontologie art. 5 II, 13 ; L. 821-28 IV | Indépendance ; autorévision ; honoraires | [V] | F10 § 12 ; F13 § 16 |

### 3.14 Les deux informations transmises (2,5 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Lecture de la note de méthode** et prise de connaissance du processus (extraction, mention des factures, registre) — *identifier les critères et les risques d'erreur* [V LD 2026 § 5-6, § 8].
- **Rapprochement de l'extraction des réceptions** avec les bons de réception, les factures, les achats comptabilisés et l'inventaire des silos — *exhaustivité et exactitude des quantités ; cohérence avec les comptes* [V LD 2026 § 3.2, § 11].
- **Inspection des certificats** de contenu recyclé, lot par lot — *conformité au critère de la note de méthode*.
- **Demande d'information écrite au négociant** — *obtenir une source externe sur l'origine du lot* [V LD 2026 § 8.3.2].
- **Rapprochement du registre des incidents** avec les bons de pesée, incident par incident — *exactitude des pertes*.
- **Observation de l'aire de déchargement** et examen des relevés des filtres du fossé, entretien avec le responsable de la production — *exhaustivité du registre*.
- **Recalcul** et **lecture du texte transmis** (comparatif, commentaire) ; **déclaration écrite** de la présidente — *conformité du calcul, cohérence de l'ensemble* [V LD 2026 § 4, § 12].

**Recalculs (1 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Granulés transmis comme recyclés | 1 900,0 + 980,0 + 480,0 | 3 360,0 t |
| Taux transmis | 3 360,0 / 8 000,0 × 100 | 42,0 % |
| Granulés recyclés selon la note de méthode (lots certifiés) | 1 900,0 + 980,0 | **2 880,0 t** |
| **Taux selon la note de méthode** | 2 880,0 / 8 000,0 × 100 | **36,0 %** |
| Pertes de granulés selon le registre | 3,4 − 3,1 | **0,3 t** |

- Le lot du négociant, sans certificat (480,0 t, 14,3 % de la matière transmise comme recyclée), ne peut être compté comme recyclé : la note de méthode exige un certificat d'un organisme tiers, que le négociant ne fournira pas. La mention de la facture et le prix payé ne remplacent pas le certificat.
- Les pertes transmises (0,3 t) sont conformes au registre et aux bons de pesée.

**Rapports au seuil (0,5 pt)**
- Taux : 42,0 − 36,0 = **6,0 points**, soit **3,00 fois** le seuil de 2,0 points de la lettre de mission : erreur **importante** (16,7 % de la valeur conforme). Elle triple la progression transmise : 7,5 points (34,5 % à 42,0 %) au lieu de 1,5 point (34,5 % à 36,0 %).
- Pertes : différence nulle, sous le seuil de 0,1 t : aucune erreur.
- Le cabinet demande de transmettre **36,0 %**, avec une progression de 1,5 point, et peut suggérer de mentionner à part le lot non certifié [S].

**Réponses tolérées**
- Un écart rapporté à la valeur transmise (6,0 / 42,0 = 14,3 %), si la base est indiquée : points complets pour le rapport au seuil, le seuil restant exprimé en points.

**Erreurs fréquentes**
- Compter le lot comme recyclé parce que la facture le mentionne (`JUR-F07`).
- Calculer le taux sur la seule matière recyclée ou retirer le lot du total des réceptions (3 360,0 − 480,0 sur 7 520,0 t) (`JUR-A01`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 5-6, § 8, § 8.3.2, § 11-12 | Démarche ; techniques ; sources externes ; cohérence avec les comptes | [V] ; application par analogie : [S] | F13 § 3, § 7, § 28 |

### 3.15 La conclusion sur les informations transmises (1,5 pt)

**Conclusion (0,75 pt)**
- Le taux de 42,0 % contient une **erreur importante non corrigée** (6,0 points, 3,00 fois le seuil), que la présidente refuse de modifier. Ce n'est pas une limitation : le cabinet a obtenu les éléments, dont la réponse écrite du négociant ; selon la note de méthode, l'absence de certificat **exclut** le lot.
- Ses incidences sont **clairement circonscrites** : une information, un lot identifié, une valeur conforme chiffrée (36,0 %) ; les pertes de granulés sont conformes.
- Conclusion : **avis de conformité assorti d'une réserve motivée** (erreur non corrigée), sous une forme négative : à l'exception de l'erreur décrite sur le taux de matière recyclée, le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes de nature à remettre en cause la conformité des informations à la note de méthode [V LD 2026 § 17 ; F13 § 4.2-4.3]. Une observation ne peut corriger une erreur.

**Ce qui aurait conduit à un avis de non-conformité (0,25 pt)** : des erreurs non corrigées dont les incidences ne peuvent être circonscrites, par exemple si aucun lot n'était certifié, si le taux était calculé selon une autre règle que la note de méthode pour tous les fournisseurs, ou si les pertes de granulés étaient aussi erronées, de sorte que les deux informations transmises seraient faussées [V LD 2026 § 17 ; F13 § 4.3].

**Comparaison avec l'opinion sur les comptes (0,5 pt)**
- **Comptes** : mission légale, assurance raisonnable ; **certification sans réserve**, avec une observation sur le changement de méthode : la remise a été **corrigée**, l'avoir non corrigé n'est pas significatif (question 3.10).
- **Informations transmises** : prestation, assurance limitée ; **avis de conformité assorti d'une réserve motivée**, parce que l'erreur sur le taux n'a **pas été corrigée**.
- Deux rapports, deux objets : le lot du négociant est un achat réel, réceptionné, facturé et consommé en 2026, sans anomalie dans les comptes ; son caractère recyclé n'intéresse que l'information transmise [S].

**Réponses tolérées**
- Le vocabulaire « réserve pour désaccord », si l'avis de conformité assorti d'une réserve motivée est bien identifié : points complets.

**Erreurs fréquentes**
- Traiter l'absence de certificat comme une limitation, ou formuler une simple observation (`JUR-A02`).
- Étendre la réserve aux comptes, ou l'observation sur les comptes aux informations transmises (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; réserve motivée ; non-conformité ; forme négative | [V] ; qualification : [S] | F13 § 4.2-4.4, § 27, § 28 |
| NEP rapport § 07-08 | Certification sans réserve ; observation | [V] | F11 § 8.1 |
