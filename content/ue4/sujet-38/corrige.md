# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 38

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 13/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.11 | `exercices/ex109_consolidation_anc_scop_integration_proportionnelle_frais_etablissement_ecart_negatif` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex110_scission_controle_commun_actif_net_insuffisant_rafting_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex111_audit_tresorerie_fondation_gouffre_procedures_analytiques_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider et contexte légal | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Critères de comptabilisation et actif éventuel | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre et contrôle conjoint | `2.1.c` Périmètre de consolidation | 1,5 |
| 1.4 Méthodes ; contenu de l'intégration proportionnelle | `2.1.d` Conséquences des méthodes de consolidation | 2 |
| 1.5 Passage des comptes individuels aux comptes consolidés | `2.2.a` Processus d'élaboration d'une consolidation | 3 |
| 1.6 a Nature et calcul des amortissements dérogatoires | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.6 b Écritures d'élimination | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.7 a Engagements de retraite | `2.2.c` Retraitements d'homogénéisation | 2,5 |
| 1.7 b Durée d'amortissement des presses | `2.2.c` Retraitements d'homogénéisation | 2 |
| 1.7 c Frais de premier établissement | `2.2.c` Retraitements d'homogénéisation | 2,5 |
| 1.8 a Plus-value interne sur le banc d'essai | `2.2.f` Comptes réciproques et résultats internes | 2,5 |
| 1.8 b Dividende, ventes de lames, créances et dettes | `2.2.f` Comptes réciproques et résultats internes | 2 |
| 1.9 a Actif net identifiable et écart d'acquisition | `2.2.g` Écarts d'évaluation et d'acquisition | 2 |
| 1.9 b Brevet ; durée et montant de la reprise | `2.2.g` Écarts d'évaluation et d'acquisition | 1,5 |
| 1.9 c Écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 1,5 |
| 1.10 a Partage de RIBALDE | `2.2.h` Partage des capitaux propres | 6 |
| 1.10 b Partage de GIVROSENSE | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.10 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.11 Bilan consolidé | `2.3.a` Documents de synthèse consolidés | 5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA_NEG` = écart d'acquisition négatif (passif) ; `REP_EA_NEG` = reprise de l'écart d'acquisition négatif (compte de résultat) ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.RIBALDE` : réserves de RIBALDE ; `261.NIVERDES` : titres détenus par NIVERDÈS). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Obligation de consolider et contexte légal (2 pts)

- **Principe (0,5).** Les sociétés commerciales établissent et publient chaque année des comptes consolidés et un rapport sur la gestion du groupe dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1 et § 20.1]. NIVERDÈS est une société anonyme : son statut de SCOP n'en change pas la forme, et elle est une société commerciale par sa forme (annexe, fait). Elle contrôle RIBALDE de manière exclusive (70 % des droits de vote) et GIVROSENSE de manière conjointe (question 1.3) : elle entre dans le champ de l'obligation, sous réserve des exemptions.
- **Aucune exemption (0,75).**
  - L'exemption de la société elle-même contrôlée par une entreprise qui l'inclut dans ses comptes consolidés publiés ne joue pas : le capital de NIVERDÈS est réparti entre ses salariés associés, d'anciens salariés et des associés extérieurs, aucun ne détenant plus de 2 %, et aucune entreprise ne la contrôle [V L. 233-17 1° ; F03 § 1.1 et § 22.1]. Ne pas être contrôlée ne dispense donc pas : c'est le contrôle qu'elle exerce sur ses filiales qui crée l'obligation.
  - L'exemption de l'ensemble qui ne forme pas un grand groupe ne joue pas davantage : l'ensemble dépasse les trois seuils (30 000 000 € de total du bilan, 60 000 000 € de chiffre d'affaires net, 250 salariés) à la clôture de 2025 comme à celle de 2026, alors que deux suffisent, et ils sont réputés franchis à la clôture de deux exercices consécutifs [V L. 230-2 3° ; D. 230-2 ; L. 233-17 2° ; F03 § 1.1 et § 28.1].

| | 31/12/2025 | 31/12/2026 |
|---|---|---|
| Total du bilan (30 000 000) | 49 870 000 : dépassé | 53 042 500 : dépassé |
| Chiffre d'affaires net (60 000 000) | 89 300 000 : dépassé | 96 000 000 : dépassé |
| Effectif moyen (250) | 612 : dépassé | 640 : dépassé |

  **NIVERDÈS est tenue d'établir et de publier des comptes consolidés au titre de 2026.** Le total de 2026 est celui du bilan consolidé de la question 1.11.
- **Contexte légal (0,5).** Les comptes consolidés sont établis **à la diligence du conseil d'administration**, avec un **rapport sur la gestion du groupe** [V L. 233-16 I ; F03 § 18.1]. Le conseil les présente à l'**assemblée générale ordinaire** avec les comptes annuels ; l'assemblée **délibère et statue** sur les questions relatives aux comptes annuels et aux comptes consolidés [V L. 225-100 I] : elle approuve les comptes annuels et statue sur les comptes consolidés. Ceux-ci comprennent le bilan, le compte de résultat et l'annexe, qui forment un tout indissociable [V L. 233-20]. Ils sont certifiés par **au moins deux commissaires aux comptes** [V L. 821-41 ; F03 § 18.1]. Ils sont **déposés au greffe** dans le mois suivant l'approbation des comptes annuels (deux mois par voie électronique), avec le **rapport sur la gestion du groupe** et le **rapport des commissaires aux comptes sur les comptes consolidés** [V L. 232-23 I 1°].
- **Référentiel (0,25).** Aucun titre de NIVERDÈS n'étant admis sur un marché réglementé, les IFRS adoptées ne s'imposent pas : le groupe applique le règlement ANC n° 2020-01, les IFRS n'étant possibles que sur option [V F03 § 1.2], option que NIVERDÈS n'a pas exercée.

---

### 1.2 Critères de comptabilisation et actif éventuel (2 pts)

- **Critères de comptabilisation du cadre conceptuel de 2018 (0,75).** Un élément qui répond à la définition d'un actif n'est comptabilisé que si cela fournit à la fois une information **pertinente** et une **image fidèle** de l'élément, l'objectif étant une information utile aux investisseurs, prêteurs et autres créanciers ; le **coût** limite les décisions de comptabilisation. La pertinence peut être affectée par l'**incertitude sur l'existence** de l'élément ou par une **faible probabilité** d'entrée d'avantages économiques ; l'image fidèle, par l'**incertitude d'évaluation** [V *Project Summary*, p. 10 ; F03 § 16]. La probabilité n'est plus dans la définition de l'actif, mais elle peut influer sur la décision de comptabiliser [V p. 8].
- **Actif éventuel (0,5).** Un actif éventuel est un actif potentiel résultant d'événements passés dont l'existence ne sera confirmée que par la survenance (ou non) d'événements futurs incertains qui ne sont pas totalement sous le contrôle de l'entité ; une action en justice intentée par l'entité, dont l'issue est incertaine, en est un exemple. Il n'est **pas comptabilisé** ; il est **mentionné dans les notes** lorsque l'entrée d'avantages économiques est **probable** ; il devient un actif comptabilisé lorsque la réalisation du produit est **quasiment certaine** [V IAS 37 § 10, 31 à 34 ; F03 § 16].
- **Application et conclusion (0,75).** L'indemnité réclamée au fournisseur de vérins est un actif éventuel : le droit de NIVERDÈS dépend de l'expertise judiciaire et de la décision qui suivra, événements qui ne sont pas sous son contrôle ; son existence est incertaine (le fournisseur conteste), sa réalisation est seulement probable, et son montant est très incertain (de 80 000 € à 260 000 €). Comptabiliser « au moins la moitié » (130 000 €) serait constater un produit qui ne sera peut-être jamais réalisé, et l'information ne serait ni pertinente ni fidèle. Contrairement à ce que pense M. SARRAMÉA, les normes internationales ne le permettraient pas non plus. Le groupe applique le règlement ANC ; aucune règle de ce règlement n'est examinée ici, et c'est la **règle du manuel de consolidation** qui s'applique (annexe 1.3) : **aucun produit dans les comptes consolidés de 2026** ; l'entrée d'avantages étant probable selon l'avocat, l'**annexe** décrit brièvement le litige (nature, état de la procédure, fourchette estimée, sans indication trompeuse sur la probabilité du produit). La réclamation sera comptabilisée lorsque l'indemnité deviendra quasiment certaine (décision définitive ou accord avec le fournisseur).

---

### 1.3 Périmètre (1,5 pt)

| Société | % de contrôle | Nature du lien | % d'intérêt | Minoritaires |
|---|---:|---|---:|---:|
| RIBALDE (depuis le 01/01/2025) | 70 % | Contrôle exclusif (majorité des droits de vote, nomination du président) | 70 % | 30 % |
| GIVROSENSE (depuis sa création, le 01/03/2025) | 50 % | Contrôle conjoint | 50 % | — |

Tableau : 0,5 (0,25 par société). Participations directes : pourcentages de contrôle et d'intérêt égaux.

**GIVROSENSE (1).** Le contrôle conjoint est le partage du contrôle d'une entité exploitée en commun par un **nombre limité** d'associés, de sorte que les politiques financière et opérationnelle résultent de leur accord ; aucun associé ne peut à lui seul imposer ses décisions, et un **accord contractuel** prévoit l'exercice du contrôle conjoint et l'**unanimité** sur les décisions essentielles [V ANC art. 211-4 ; F03 § 2] (0,5). GIVROSENSE a deux associés à parts égales ; leur accord exige l'unanimité pour toutes les décisions sur ses activités (budget, investissements, gamme, politique commerciale, financement, direction générale) et chacun nomme la moitié du comité de direction : ni NIVERDÈS ni TRÉMONTIS Instruments ne peut imposer ses décisions. NIVERDÈS exerce donc un contrôle conjoint, et non un contrôle exclusif ni une simple influence notable (0,5).

---

### 1.4 Méthodes et contenu de l'intégration proportionnelle (2 pts)

- **Méthodes (0,5).** Contrôle exclusif : **intégration globale** de RIBALDE ; contrôle conjoint : **intégration proportionnelle** de GIVROSENSE [V art. 221-1 ; F03 § 3].
- **Ce que l'intégration proportionnelle fait entrer (0,75).** Elle intègre dans les comptes de la consolidante la **fraction représentative de ses intérêts** dans les éléments des comptes de GIVROSENSE, après retraitements éventuels : **50 % de chaque actif, de chaque passif, de chaque produit et de chaque charge** ; **aucun intérêt minoritaire** n'est constaté ; les opérations et comptes avec les autres entités consolidées sont éliminés [V art. 221-3 ; art. 261-1 ; F03 § 18.3]. Les titres GIVROSENSE (400 000 €) sont éliminés contre 50 % de ses capitaux propres ; les 50 % de TRÉMONTIS Instruments n'apparaissent nulle part.
- **Comparaison avec RIBALDE (0,25).** Intégrée globalement, RIBALDE entre pour **100 %** de ses actifs, passifs, produits et charges, après retraitements et éliminations ; la part de M. RIBALDE (30 %) apparaît en **intérêts minoritaires**, rubrique distincte des capitaux propres part du groupe, et sur une ligne du compte de résultat [V art. 221-2 ; F03 § 3 et § 21.2 ; F14 § 1.2].
- **Ce que voit le lecteur (0,5).** Le chiffre d'affaires consolidé comprend la **moitié** du chiffre d'affaires de GIVROSENSE (2 100 000 € sur 4 200 000 €) et les emprunts consolidés la **moitié** de son endettement (800 000 € sur 1 600 000 €), sans que l'autre moitié, qui revient à TRÉMONTIS Instruments, soit montrée ; RIBALDE, elle, figure pour la totalité de son chiffre d'affaires et de ses dettes, même si 30 % de ses capitaux propres reviennent à un tiers. L'annexe permet de connaître la méthode et les montants concernés.

---

### 1.5 Passage des comptes individuels aux comptes consolidés (3 pts)

**Informations transmises (0,5).** Les entreprises comprises dans la consolidation sont tenues de faire parvenir à la société consolidante les informations nécessaires à l'établissement des comptes consolidés [V L. 233-20 ; F03 § 18.1] : leurs comptes individuels de 2026 (bilan, compte de résultat, détail des capitaux propres et de leur variation, dont le dividende versé par RIBALDE), et les données propres à la consolidation : opérations, créances et dettes avec les autres sociétés du groupe (banc d'essai, lames, dividende ; absence d'opération pour GIVROSENSE), informations pour les retraitements (évaluation actuarielle des engagements de retraite, plans d'amortissement des presses et des frais de premier établissement, éléments fiscaux), selon le calendrier et les méthodes du manuel.

| Étape | Traitements du dossier | Effet sur les capitaux propres consolidés |
|---|---|---|
| 1. Retraitements préparatoires (écritures fiscales) | Dérogatoires du robot de NIVERDÈS (C1) | Les dérogatoires (239 000), compris dans les capitaux propres individuels, deviennent réserves et résultat pour 179 250 ; un impôt différé passif de 59 750 apparaît |
| 2. Retraitements d'homogénéisation et évaluation à la date d'acquisition | RIBALDE : retraites (C2), presses (C3), frais de premier établissement (C4) ; bâtiment et retraites au 01/01/2025, amortissement de l'écart (C8, C9) | Capitaux propres de RIBALDE ramenés de 4 470 000 à 4 345 500 |
| 3. Cumul des comptes retraités | NIVERDÈS et RIBALDE à 100 % ; GIVROSENSE à 50 % | Aucun, en dehors de l'agrégation |
| 4. Éliminations des opérations internes | Banc d'essai (C5) ; dividende (C6) ; lames, créances et dettes (C7) | Banc : – 40 500 sur le résultat de RIBALDE ; dividende : reclassement du résultat aux réserves ; réciproques : aucun |
| 5. Élimination des titres, écart d'acquisition et partage | RIBALDE (C11, reprises C10) ; GIVROSENSE (C12) | Capital des filiales et titres éliminés ; part du groupe et intérêts minoritaires séparés ; écart négatif au passif |

Tableau : 1,25 (étapes et traitements 0,75 ; effets 0,5). **Ordre (0,75)** : les retraitements et les éliminations précèdent le partage parce que le partage porte sur des **capitaux propres retraités**, selon les méthodes du groupe [V art. 271-5 ; F04 § 1 ; F05 § 3] ; l'écart d'acquisition se calcule sur les actifs et passifs évalués à la date d'acquisition selon ces méthodes ; et un résultat interne doit être rattaché à la société qui l'a réalisé (ici RIBALDE pour le banc d'essai) avant d'être partagé entre le groupe et les minoritaires [V art. 251-2]. Partager d'abord ferait attribuer aux minoritaires une part de capitaux propres faux.

**GIVROSENSE (0,5).** Ses comptes suivent déjà les méthodes du groupe : aucun retraitement. Elle n'a réalisé en 2025 et en 2026 aucune opération avec NIVERDÈS ou RIBALDE et ne leur doit rien : il n'y a ni résultat interne dans des actifs, ni créance ou dette réciproque, ni dividende à éliminer. Seule l'élimination de ses titres contre la quote-part de ses capitaux propres est à passer.

---

### 1.6 Amortissements dérogatoires du robot de soudage (3 pts)

#### a. Nature et calcul (1,5 pt)

- **Nature (0,5).** Les amortissements dérogatoires ne correspondent pas à l'objet normal d'un amortissement : ils sont comptabilisés en provisions réglementées, parmi les capitaux propres individuels, pour la seule application de la législation fiscale (ici le système dégressif), le plan comptable restant linéaire [V PCG art. 214-8 ; F04 § 8]. En consolidation, l'incidence des écritures passées pour la seule application des législations fiscales est **éliminée** [V ANC art. 272-1 ; F04 R1].
- **Annuités (0,5).** Plan des comptes individuels et du groupe : 1 024 000 / 8 = **128 000 €** par an. Taux dégressif : 12,5 % × 2,25 = 28,125 % appliqué à la valeur résiduelle [V CGI art. 39 A ; F04 § 20.1].

| Exercice | Valeur nette fiscale au 1er janvier | Annuité dégressive | Annuité linéaire | Dérogatoire de l'exercice |
|---|---:|---:|---:|---:|
| 2025 | 1 024 000 | 288 000 | 128 000 | **160 000** |
| 2026 | 736 000 | 207 000 | 128 000 | **79 000** |

- **Dérogatoires (0,5).** Dotations de **160 000 €** (2025) et **79 000 €** (2026) ; stock au 31/12/2026 : **239 000 €**, égal à l'écart entre la valeur nette comptable (768 000) et la valeur nette fiscale (529 000).

#### b. Élimination (1,5 pt)

La valeur fiscale du robot (529 000) est inférieure à sa valeur consolidée (768 000) : la différence temporaire est imposable, d'où un **impôt différé passif** de 25 % [V art. 272-8 ; F04 R1].

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (stock au 31/12/2026) | 239 000 | |
| RSV.NIVERDES Réserves NIVERDÈS (160 000 × 75 %) | | 120 000 |
| RST.NIVERDES Résultat NIVERDÈS (79 000 × 75 %) | | 59 250 |
| IDP Impôt différé passif (239 000 × 25 %) | | 59 750 |
| *C1 – Élimination des dérogatoires (bilan), 0,75* | **239 000** | **239 000** |
| CH_ID Charge d'impôt différé (79 000 × 25 %) | 19 750 | |
| RES_CR Résultat | 59 250 | |
| 68725 Dotations aux provisions réglementées – amortissements dérogatoires | | 79 000 |
| *C1R – Annulation de la dotation de 2026 (résultat exceptionnel), 0,5* | **79 000** | **79 000** |

Incidence (0,25) : réserves consolidées + 120 000 € et résultat + 59 250 €, entièrement au groupe, NIVERDÈS étant la société consolidante.

---

### 1.7 Retraitements d'homogénéisation des comptes de RIBALDE (7 pts)

#### a. Engagements de retraite (2,5 pts)

- **Règle (0,5).** Le provisionnement des engagements de retraite, méthode de référence du PCG, est une méthode de référence pour les comptes consolidés ; le groupe l'a retenue et l'applique de manière homogène : les comptes de RIBALDE, qui ne provisionne pas, sont retraités [V PCG art. 324-1 ; ANC art. 271-3 et 271-5 ; F04 R8]. Les indemnités n'étant déductibles qu'au versement, la provision fait naître un **impôt différé actif** [V art. 272-8 ; F04 R8]. L'engagement existant au 01/01/2025 (480 000 €) est un passif identifiable de RIBALDE à la date d'acquisition (question 1.9) ; restent ici ses variations depuis cette date, portées en résultat selon le manuel.

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Variation de la provision (520 000 – 480 000 ; 575 000 – 520 000) | – 40 000 | – 55 000 | – 95 000 |
| Impôt différé actif (25 %) | + 10 000 | + 13 750 | IDA 23 750 |
| **Net** | **– 30 000** | **– 41 250** | **– 71 250** |

Tableau : 1. Au 31/12/2026, la provision consolidée s'élève à **575 000 €** (480 000 constatés à l'acquisition, écriture C8, + 95 000), et l'impôt différé actif correspondant à **143 750 €** (120 000 + 23 750).

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.RIBALDE Réserves RIBALDE (40 000 × 75 %) | 30 000 | |
| RST.RIBALDE Résultat RIBALDE (55 000 × 75 %) | 41 250 | |
| IDA Impôt différé actif (95 000 × 25 %) | 23 750 | |
| 1521 Provisions pour pensions et obligations similaires | | 95 000 |
| *C2 – Provision pour indemnités de fin de carrière (bilan), 0,5* | **95 000** | **95 000** |
| 6815 Dotations aux provisions d'exploitation | 55 000 | |
| CH_ID Produit d'impôt différé (55 000 × 25 %) | | 13 750 |
| RES_CR Résultat | | 41 250 |
| *C2R – Dotation de 2026 (compte de résultat), 0,5* | **55 000** | **55 000** |

#### b. Durée d'amortissement des presses (2 pts)

- **Règle et calcul (1).** Les durées d'amortissement sont homogénéisées selon les méthodes du groupe [V art. 271-5 ; F04 R3] : dix ans au lieu de six. La base fiscale suit les comptes individuels ; le groupe amortissant moins vite, la valeur consolidée dépasse la valeur fiscale : **impôt différé passif** [V art. 272-8].

| | Comptes individuels (6 ans) | Groupe (10 ans) | Écart avant impôt | Net (75 %) |
|---|---:|---:|---:|---:|
| 2025 (9 mois, réserves) | 900 000 / 6 × 9/12 = 112 500 | 900 000 / 10 × 9/12 = 67 500 | + 45 000 | **+ 33 750** |
| 2026 (résultat) | 150 000 | 90 000 | + 60 000 | **+ 45 000** |
| Cumul au 31/12/2026 | 262 500 | 157 500 | + 105 000 | IDP **26 250** |

Valeur nette consolidée 742 500 € contre 637 500 € dans les comptes individuels.

| Compte | Débit | Crédit |
|---|---:|---:|
| 2815 Amortissements des installations, matériel et outillage industriels | 105 000 | |
| RSV.RIBALDE Réserves RIBALDE (45 000 × 75 %) | | 33 750 |
| RST.RIBALDE Résultat RIBALDE (60 000 × 75 %) | | 45 000 |
| IDP Impôt différé passif (105 000 × 25 %) | | 26 250 |
| *C3 – Presses amorties sur dix ans (bilan), 0,5* | **105 000** | **105 000** |
| CH_ID Charge d'impôt différé (60 000 × 25 %) | 15 000 | |
| RES_CR Résultat | 45 000 | |
| 68112 Dotations aux amortissements des immobilisations corporelles | | 60 000 |
| *C3R – Dotation de 2026 ramenée à 90 000 (compte de résultat), 0,5* | **60 000** | **60 000** |

#### c. Frais de premier établissement du dépôt de Lannemezan (2,5 pts)

- **Règle (0,5).** Le PCG permet d'inscrire à l'actif les frais de premier établissement, leur comptabilisation en charges étant la méthode de référence [V PCG art. 212-9 ; F04 R5] ; le règlement ANC impose de comptabiliser les frais de constitution, de transformation et de premier établissement en charges de l'exercice où ils sont encourus [V art. 272-5 ; F04 § 18, point 3]. Les frais engagés de février à juin 2025, avant l'ouverture du 01/07/2025, sont donc des charges de 2025, postérieures à l'acquisition : ils diminuent les réserves de RIBALDE. Selon l'hypothèse fiscale, ils sont déduits au rythme de l'amortissement : la valeur fiscale restante (56 000) excède la valeur consolidée (nulle) : **impôt différé actif** [V art. 272-8 ; F04 R5, cas a].

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Frais passés en charges en 2025 (80 000) moins amortissement de 2025 (80 000 / 5 × 6/12 = 8 000) | – 72 000 | | |
| Dotation de 2026 annulée (80 000 / 5) | | + 16 000 | |
| Valeur nette annulée | | | – 56 000 |
| Impôt différé actif (25 %) | + 18 000 | – 4 000 | IDA 14 000 |
| **Net** | **– 54 000** | **+ 12 000** | **– 42 000** |

Tableau : 1.

| Compte | Débit | Crédit |
|---|---:|---:|
| 2801 Amortissements des frais d'établissement (8 000 + 16 000) | 24 000 | |
| RSV.RIBALDE Réserves RIBALDE (72 000 × 75 %) | 54 000 | |
| IDA Impôt différé actif (56 000 × 25 %) | 14 000 | |
| 2012 Frais de premier établissement | | 80 000 |
| RST.RIBALDE Résultat RIBALDE (16 000 × 75 %) | | 12 000 |
| *C4 – Frais de premier établissement en charges (bilan), 0,5* | **92 000** | **92 000** |
| CH_ID Charge d'impôt différé (16 000 × 25 %) | 4 000 | |
| RES_CR Résultat | 12 000 | |
| 68111 Dotations aux amortissements des immobilisations incorporelles et frais d'établissement | | 16 000 |
| *C4R – Annulation de la dotation de 2026 (compte de résultat), 0,5* | **16 000** | **16 000** |

---

### 1.8 Opérations internes (4,5 pts)

#### a. Cession du banc d'essai (2,5 pts)

**Analyse (0,75).** Pour le groupe, le banc d'essai n'a pas été vendu : il est passé de RIBALDE à NIVERDÈS. Plus-value réalisée par RIBALDE le 01/07/2026 : 180 000 – (240 000 – 120 000) = **60 000 €**. L'élimination ramène le banc à sa valeur pour le groupe (coût historique consolidé) [V art. 251-2 ; F04 R14 et § 20.3]. La plus-value se réalise au rythme de l'amortissement : NIVERDÈS amortit 180 000 / 5 × 6/12 = 18 000 € en 2026, le groupe 120 000 / 5 × 6/12 = 12 000 € : **excédent de 6 000 €** à annuler.

| | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---|
| Plus-value éliminée | – 60 000 | Matériel – 60 000 |
| Excédent d'amortissement annulé | + 6 000 | Amortissements – 6 000 |
| Avant impôt | **– 54 000** | |
| Impôt différé actif (25 %) | + 13 500 | IDA 13 500 |
| **Net** | **– 40 500** | dont groupe 28 350, minoritaires 12 150 |

Tableau : 0,5. La plus-value a été imposée chez RIBALDE et la base fiscale du banc chez NIVERDÈS est son prix d'achat : la valeur consolidée, inférieure de 54 000 €, crée une différence temporaire déductible, donc un impôt différé actif [V art. 251-2 et 272-8 ; F04 R14], rattaché à NIVERDÈS, qui détient le banc (manuel).

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.RIBALDE Résultat RIBALDE (54 000 × 75 %) | 40 500 | |
| IDA Impôt différé actif (54 000 × 25 %) | 13 500 | |
| 2815 Amortissements du matériel industriel (excédent de 2026) | 6 000 | |
| 2154 Matériels industriels (180 000 – 120 000) | | 60 000 |
| *C5 – Plus-value interne sur le banc d'essai (bilan), 0,5* | **60 000** | **60 000** |
| 757 Produits des cessions d'immobilisations incorporelles et corporelles (RIBALDE) | 180 000 | |
| 657 Valeurs comptables des immobilisations incorporelles et corporelles cédées (RIBALDE) | | 120 000 |
| 68112 Dotations aux amortissements des immobilisations corporelles (NIVERDÈS) | | 6 000 |
| CH_ID Produit d'impôt différé | | 13 500 |
| RES_CR Résultat | | 40 500 |
| *C5R – Annulation de la cession interne (compte de résultat), 0,5* | **180 000** | **180 000** |

**Imputation (0,25).** L'élimination est répartie entre le groupe et les minoritaires de la société **qui a réalisé** le résultat [V art. 251-2 ; manuel] : RIBALDE, vendeuse. Elle diminue donc le résultat retraité de RIBALDE, partagé 70 / 30 (question 1.10), bien que le banc et sa dotation figurent dans les comptes de NIVERDÈS. M. RIBALDE avait profité, à hauteur de 30 %, d'une plus-value que le groupe ne reconnaît pas.

#### b. Dividende, ventes de lames, créances et dettes (2 pts)

**Dividende (1).** Les dividendes intragroupe sont éliminés en totalité du résultat de la société qui les reçoit [V art. 251-2 ; F04 R14] : le groupe a déjà constaté en 2025, dans ses réserves, sa part du bénéfice distribué ; les 60 000 € versés à M. RIBALDE sont sortis du groupe et ont réduit les capitaux propres de RIBALDE, donc les intérêts minoritaires.

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.NIVERDES Résultat NIVERDÈS | 140 000 | |
| RSV.NIVERDES Réserves NIVERDÈS | | 140 000 |
| *C6 – Dividende de RIBALDE reclassé en réserves (bilan)* | **140 000** | **140 000** |
| 7611 Revenus des titres de participation (70 % × 200 000) | 140 000 | |
| RES_CR Résultat | | 140 000 |
| *C6R – Élimination du dividende (compte de résultat)* | **140 000** | **140 000** |

**Lames, créances et dettes (1).** Opérations sans incidence sur le résultat, éliminées en totalité entre deux sociétés intégrées globalement [V art. 251-1 ; F04 R14] : aucune lame achetée à NIVERDÈS ne reste en stock chez RIBALDE, il n'y a pas de marge interne à éliminer.

| Compte | Débit | Crédit |
|---|---:|---:|
| 404 Fournisseurs d'immobilisations (NIVERDÈS, solde du prix du banc) | 90 000 | |
| 401 Fournisseurs (RIBALDE, lames) | 85 000 | |
| 462 Créances sur cessions d'immobilisations (RIBALDE) | | 90 000 |
| 411 Clients (NIVERDÈS) | | 85 000 |
| *C7 – Créances et dettes réciproques (bilan), 0,5* | **175 000** | **175 000** |
| 701 Ventes de produits finis (NIVERDÈS) | 760 000 | |
| 601 Achats stockés – Matières premières et fournitures (RIBALDE) | | 760 000 |
| *C7R – Ventes de lames (compte de résultat), 0,5* | **760 000** | **760 000** |

---

### 1.9 Acquisition de RIBALDE (5 pts)

#### a. Actif net identifiable et écart d'acquisition (2 pts)

**Actif net identifiable au 01/01/2025 (1)** [V art. 231-9, 232-1, 272-13 ; F05 § 1.2]

| Élément | Montant |
|---|---:|
| Capital | 1 000 000 |
| Réserves et report à nouveau | 2 900 000 |
| Écart d'évaluation du bâtiment (1 160 000 – 760 000) | + 400 000 |
| Impôt différé passif (400 000 × 25 %) | – 100 000 |
| Provision pour indemnités de fin de carrière | – 480 000 |
| Impôt différé actif (480 000 × 25 %) | + 120 000 |
| Brevet de la balayeuse électrique | non comptabilisé (question b) |
| **Actif net identifiable** | **3 840 000** |

Les provisions pour engagements de retraite de l'entité acquise sont comptabilisées à la date d'acquisition, même si elle ne les provisionnait pas [V art. 232-1 ; F05 § 1.2]. Les honoraires ayant été supportés par le vendeur, le coût d'acquisition est le prix : **2 448 000 €** [V art. 231-2].

**Écart d'acquisition (1)** : quote-part de NIVERDÈS : 70 % × 3 840 000 = **2 688 000 €** (0,5) ; écart : 2 448 000 – 2 688 000 = **– 240 000 €**, un écart **négatif** (0,5) [V art. 231-9 ; F05 § 1.3].

#### b. Brevet, durée et montant de la reprise (1,5 pt)

- **Brevet (0,5).** Un brevet est un élément incorporel identifiable, même non comptabilisé par l'acquise [V art. 231-7 ; F05 § 14]. Mais les actifs incorporels identifiés qui ne peuvent pas être évalués par référence à un marché actif ne sont pas comptabilisés s'ils conduisent à créer ou à augmenter un écart d'acquisition négatif [V art. 231-12 ; F05 § 1.3] : le brevet, estimé sans marché actif, augmenterait l'écart négatif (de 157 500 €, soit 300 000 × 75 % × 70 %, s'il donnait lieu à impôt différé) ; il n'est donc **pas comptabilisé**.
- **Durée (0,75).** L'écart négatif est inscrit en comptes de régularisation au passif et rapporté au résultat sur une durée qui reflète les hypothèses retenues et les conditions déterminées lors de l'acquisition ; la reprise n'est immédiate que pour une acquisition effectuée dans des conditions avantageuses [V art. 231-12 et commentaires ; F05 § 1.3 et § 8]. Ici, M. RIBALDE a choisi, sans contrainte de délai, la meilleure de trois offres : rien n'indique des conditions avantageuses. L'écart traduit une **rentabilité insuffisante** de RIBALDE, que le plan d'affaires établi lors de l'acquisition situe sur **quatre exercices (2025 à 2028)** : l'écart est repris linéairement sur cette durée, comme le prévoit le manuel. Une reprise immédiate anticiperait en 2025 un profit que le prix payé ne traduit pas.
- **Montants (0,25).** Reprise de **60 000 €** par an (240 000 / 4) : celle de 2025 est dans les réserves consolidées, celle de 2026 dans le résultat ; solde au passif au 31/12/2026 : **120 000 €**. La reprise revient au seul groupe : l'écart ne porte que sur la part de l'acquéreur.

#### c. Écritures (1,5 pt)

| Compte | Débit | Crédit |
|---|---:|---:|
| 213 Constructions – bâtiment de l'usine | 400 000 | |
| IDA Impôt différé actif (480 000 × 25 %) | 120 000 | |
| RSV.RIBALDE Réserves RIBALDE (300 000 – 360 000) | 60 000 | |
| 1521 Provisions pour pensions et obligations similaires (engagement au 01/01/2025) | | 480 000 |
| IDP Impôt différé passif (400 000 × 25 %) | | 100 000 |
| *C8 – Actifs et passifs identifiables de RIBALDE (bilan), 0,5* | **580 000** | **580 000** |
| RSV.RIBALDE Réserves RIBALDE (2025 : 20 000 × 75 %) | 15 000 | |
| RST.RIBALDE Résultat RIBALDE (2026 : 20 000 × 75 %) | 15 000 | |
| IDP Impôt différé passif (40 000 × 25 %) | 10 000 | |
| 2813 Amortissements des constructions (400 000 / 20 × 2) | | 40 000 |
| *C9 – Amortissement de l'écart d'évaluation (bilan)* | **40 000** | **40 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 20 000 | |
| CH_ID Produit d'impôt différé | | 5 000 |
| RES_CR Résultat | | 15 000 |
| *C9R – Amortissement de 2026 (compte de résultat) ; C9 et C9R : 0,5* | **20 000** | **20 000** |

L'écart négatif est inscrit au passif par l'élimination des titres (C11, question 1.10) ; ses reprises :

| Compte | Débit | Crédit |
|---|---:|---:|
| EA_NEG Écart d'acquisition négatif RIBALDE | 120 000 | |
| RSV_G Réserves consolidées – part du groupe (reprise de 2025) | | 60 000 |
| RST_G Résultat consolidé – part du groupe (reprise de 2026) | | 60 000 |
| *C10 – Reprises de l'écart négatif (bilan)* | **120 000** | **120 000** |
| RES_CR Résultat | 60 000 | |
| REP_EA_NEG Reprise de l'écart d'acquisition négatif | | 60 000 |
| *C10R – Reprise de 2026 (compte de résultat) ; C10 et C10R : 0,5* | **60 000** | **60 000** |

La reprise figure sur la ligne des reprises des écarts d'acquisition négatifs, dans le résultat d'exploitation [V commentaire sous art. 231-12 ; F05 § 1.3].

---

### 1.10 Partage des capitaux propres (10 pts)

#### a. RIBALDE (6 pts)

**Capitaux propres retraités au 31/12/2026 (2)**

| | Réserves | Résultat 2026 |
|---|---:|---:|
| Comptes individuels (capital 1 000 000 en plus) | 3 050 000 | 420 000 |
| Évaluation à l'acquisition, nette d'impôt (bâtiment + 300 000 ; retraites – 360 000) (C8) | – 60 000 | |
| Amortissement de l'écart d'évaluation du bâtiment, net (C9) | – 15 000 | – 15 000 |
| Engagements de retraite : variations nettes (C2) | – 30 000 | – 41 250 |
| Presses amorties sur dix ans, net (C3) | + 33 750 | + 45 000 |
| Frais de premier établissement en charges, net (C4) | – 54 000 | + 12 000 |
| Plus-value interne sur le banc d'essai, nette (C5) | | – 40 500 |
| **Retraité** | **2 924 750** | **380 250** |

Réserves 1 ; résultat 1. Capitaux propres retraités : 1 000 000 + 2 924 750 + 380 250 = **4 305 000 €**. Le dividende de 2026, déjà prélevé sur les réserves individuelles, n'appelle aucun retraitement chez RIBALDE.

**Partage (1,5)**

| | Total retraité | Groupe (70 %) | Minoritaires (30 %) |
|---|---:|---:|---:|
| Capital et réserves retraités | 3 924 750 | 2 747 325 | 1 177 425 |
| Élimination des titres | | – 2 448 000 | |
| Écart d'acquisition négatif inscrit au passif | | – 240 000 | |
| Reprise de 2025 de l'écart négatif (C10) | | + 60 000 | |
| **Réserves consolidées (groupe) / capital et réserves (minoritaires)** | | **119 325** | **1 177 425** |
| Résultat retraité de 2026 | 380 250 | 266 175 | 114 075 |
| Reprise de 2026 de l'écart négatif (C10) | | + 60 000 | |
| **Résultat consolidé** | | **326 175** | **114 075** |

Contrôle : la quote-part du groupe dans l'actif net identifiable à l'acquisition (2 688 000) égale le prix (2 448 000) plus l'écart négatif (240 000) ; les réserves consolidées du groupe (119 325) sont sa part des résultats retraités de 2025 depuis l'acquisition (70 % × (350 000 – 200 000 de dividende – 15 000 – 30 000 + 33 750 – 54 000) = 59 325), plus la reprise de 2025 (60 000) ; le dividende reçu (140 000) est dans les réserves de NIVERDÈS (C6).

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.RIBALDE Capital RIBALDE | 1 000 000 | |
| RSV.RIBALDE Réserves retraitées | 2 924 750 | |
| RST.RIBALDE Résultat retraité | 380 250 | |
| 261.NIVERDES Titres de participation RIBALDE | | 2 448 000 |
| EA_NEG Écart d'acquisition négatif (2 688 000 – 2 448 000) | | 240 000 |
| RSV_G Réserves consolidées – part du groupe (2 747 325 – 2 448 000 – 240 000) | | 59 325 |
| RSV_M Intérêts minoritaires – capital et réserves (30 % × 3 924 750) | | 1 177 425 |
| RST_G Résultat consolidé – part du groupe (70 % × 380 250) | | 266 175 |
| RST_M Intérêts minoritaires – résultat (30 % × 380 250) | | 114 075 |
| *C11 – Élimination des titres RIBALDE et partage, 1,5* | **4 305 000** | **4 305 000** |

**Intérêts minoritaires (0,5)** : 1 177 425 + 114 075 = **1 291 500 €** (30 % × 4 305 000), calculés sur l'actif net réévalué, écarts d'évaluation compris [V art. 232-1 ; manuel].

**Explications (0,5)** : les reprises de l'écart négatif reviennent au seul groupe ; l'élimination de la plus-value du banc touche les minoritaires pour 30 % (12 150 €), RIBALDE ayant réalisé la plus-value ; les retraitements postérieurs à l'acquisition sont partagés, ceux de la date d'acquisition font partie de l'actif net acquis.

#### b. GIVROSENSE (1,5 pt)

| | Total | Intégré (50 %) |
|---|---:|---:|
| Capital | 800 000 | 400 000 |
| Report à nouveau (perte de 2025) | – 60 000 | – 30 000 |
| Élimination des titres (souscrits au nominal) | | – 400 000 |
| **Réserves consolidées (groupe)** | | **– 30 000** |
| **Résultat 2026 (groupe)** | 180 000 | **90 000** |

Tableau : 0,75. Les titres égalent 50 % du capital souscrit à la création : aucun écart d'acquisition. Seuls 50 % des capitaux propres sont intégrés : **aucun intérêt minoritaire** (0,25) [V art. 221-3, 261-1 ; F03 § 18.3].

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.GIVROSENSE Capital GIVROSENSE (50 % × 800 000) | 400 000 | |
| RST.GIVROSENSE Résultat GIVROSENSE intégré (50 % × 180 000) | 90 000 | |
| RSV_G Réserves consolidées – part du groupe | 30 000 | |
| 261.NIVERDES Titres de participation GIVROSENSE | | 400 000 |
| RSV.GIVROSENSE Report à nouveau débiteur intégré (50 % × 60 000) | | 30 000 |
| RST_G Résultat consolidé – part du groupe | | 90 000 |
| *C12 – Élimination des titres GIVROSENSE, 0,5* | **520 000** | **520 000** |

#### c. Capitaux propres consolidés au 31/12/2026 (2,5 pts)

| | Montant | Détail |
|---|---:|---|
| Capital (NIVERDÈS) | 2 400 000 | le capital des filiales est éliminé avec les titres |
| Réserves consolidées | **9 949 325** | NIVERDÈS 9 600 000 + dérogatoires 120 000 + dividende reclassé 140 000 = 9 860 000 ; RIBALDE 119 325 ; GIVROSENSE – 30 000 |
| Résultat part du groupe | **1 485 425** | NIVERDÈS 1 150 000 + 59 250 – 140 000 = 1 069 250 ; RIBALDE 266 175 + 60 000 ; GIVROSENSE 90 000 |
| **Capitaux propres part du groupe** | **13 834 750** | |
| **Intérêts minoritaires** | **1 291 500** | RIBALDE, dont résultat 114 075 |
| Capitaux propres de l'ensemble | 15 126 250 | résultat de l'ensemble 1 599 500 |

Réserves 1 ; résultat 0,75 ; capitaux propres part du groupe 0,5 ; intérêts minoritaires présentés hors des capitaux propres part du groupe 0,25 [V art. 281-1 ; F14 § 1.2]. Contrôle par l'actif net : capitaux propres individuels de NIVERDÈS hors provisions réglementées 13 150 000 + dérogatoires nets 179 250 + (70 % × 4 305 000 – 2 448 000 – 120 000 d'écart négatif restant) 445 500 + (50 % × 920 000 – 400 000) 60 000 = **13 834 750 €**.

---

### 1.11 Bilan consolidé au 31/12/2026 (5 pts)

Modèle de l'art. 281-1 du règlement ANC [V F14 § 1.2]. Les impôts différés sont présentés pour leur **solde net par entité fiscale** [V art. 272-14 ; F04 § 8, point 3], chaque société, imposée séparément, en étant une : **NIVERDÈS**, IDP 59 750 (C1) – IDA 13 500 (C5) = **impôt différé passif net 46 250** ; **RIBALDE**, IDA 120 000 (C8) + 23 750 (C2) + 14 000 (C4) – IDP 90 000 (C8, C9 : 100 000 – 10 000) – 26 250 (C3) = **impôt différé actif net 41 500**.

| Actif | Cumul | Retraitements et éliminations | Consolidé |
|---|---:|---|---:|
| Immobilisations incorporelles (dont écarts d'acquisition positifs : néant) | 660 000 | – 56 000 frais de premier établissement (C4) | **604 000** |
| Immobilisations corporelles | 20 170 000 | + 360 000 bâtiment (C8, C9) ; + 105 000 presses (C3) ; – 54 000 banc (C5) | **20 581 000** |
| Immobilisations financières | 2 940 000 | – 2 448 000 titres RIBALDE (C11) ; – 400 000 titres GIVROSENSE (C12) | **92 000** |
| *Actif immobilisé* | | | *21 277 000* |
| Stocks et en-cours | 12 750 000 | | **12 750 000** |
| Clients et comptes rattachés | 14 950 000 | – 85 000 lames (C7) | **14 865 000** |
| Autres créances et comptes de régularisation (dont impôts différés actifs : 41 500) | 1 810 000 | – 90 000 créance sur cession (C7) ; + 41 500 IDA net de RIBALDE | **1 761 500** |
| Disponibilités | 2 389 000 | | **2 389 000** |
| *Actif circulant* | | | *31 765 500* |
| **Total de l'actif** | **55 669 000** | | **53 042 500** |

| Passif | Consolidé |
|---|---:|
| Capital (NIVERDÈS) | 2 400 000 |
| Réserves et résultat consolidés (dont résultat net de l'exercice : 1 485 425) | 11 434 750 |
| **Capitaux propres (part du groupe)** | **13 834 750** |
| **Intérêts minoritaires** | **1 291 500** |
| Provisions (780 000 + 575 000 retraites de RIBALDE, C2 et C8) | 1 355 000 |
| Emprunts et dettes financières (dont 800 000 pour GIVROSENSE) | 18 910 000 |
| Fournisseurs et comptes rattachés (11 910 000 – 85 000, C7) | 11 825 000 |
| Autres dettes et comptes de régularisation (5 750 000 – 90 000 dette sur le banc, C7, + 46 250 IDP net de NIVERDÈS + 120 000 écart négatif) (dont écarts d'acquisition négatifs : 120 000 ; dont impôts différés passifs : 46 250) | 5 826 250 |
| **Total du passif** | **53 042 500** |

Répartition : actif immobilisé 1,25 (incorporelles 0,25 ; corporelles 0,5 ; titres éliminés 0,5) ; actif circulant 1 (réciproques 0,5 ; impôts différés actifs dans les autres créances 0,5) ; capitaux propres part du groupe et intérêts minoritaires en rubrique distincte 1 ; provisions et dettes, dont écart négatif et impôts différés passifs dans les autres dettes 1,25 ; annexe 0,5. Le total égale celui de l'annexe 1.2 et l'écart avec le cumul (– 2 626 500) se rapproche des capitaux propres : 18 319 000 de capitaux propres cumulés (dérogatoires compris) remplacés par 15 126 250, soit – 3 192 750, + 575 000 de provisions – 85 000 de fournisseurs + 76 250 d'autres dettes.

**Annexe (0,5).** L'indemnité réclamée au fournisseur de vérins n'apparaît pas au bilan : elle est décrite dans l'**annexe**, avec les autres informations sur les postes et les engagements (nature, état de la procédure, estimation) ; l'annexe présente aussi le **périmètre** et les méthodes de consolidation, dont l'intégration proportionnelle de GIVROSENSE à 50 % et les principaux montants qu'elle intègre [V art. 282-1 et suivants ; F14 § 1.4].

---

### Réponses tolérées
- **1.1** : mention de l'option pour les IFRS sans autre développement, si le règlement ANC est identifié comme le référentiel retenu ; « approbation » des comptes consolidés par l'assemblée, si sa compétence pour statuer est identifiée.
- **1.1** : mention de la dispense de dépôt du rapport de gestion de la société (L. 232-23 I, dernier alinéa), si le dépôt des comptes consolidés et du rapport des commissaires aux comptes est indiqué.
- **1.2** : définition de l'actif rappelée en plus des critères ; référence au principe de prudence en complément, si les critères de comptabilisation et la notion d'actif éventuel sont exposés.
- **1.3** : contrôle conjoint de GIVROSENSE justifié par les seules parts égales, sans l'accord d'unanimité : – 0,25.
- **1.5** : évaluation des actifs et passifs de RIBALDE à la date d'acquisition présentée comme une étape distincte, avant ou après l'homogénéisation, si l'ordre retraitements, cumul, éliminations, partage est respecté.
- **1.7 a** : provision de 575 000 € constituée en une seule écriture regroupant l'engagement à l'acquisition et ses variations, si l'imputation (réserves – 390 000 nets, résultat – 41 250 nets) et l'impôt différé actif (143 750) sont justes et si l'écart d'acquisition n'est pas compté deux fois.
- **1.7 c** : écriture unique bilan et résultat ; impôt différé actif présenté en deux parts (ouverture 18 000, exercice – 4 000).
- **1.8 a** : impôt différé actif du banc rattaché à RIBALDE (société qui a réalisé la plus-value) dans la présentation nette de la question 1.11, si le montant est juste : autres créances 1 775 000 et autres dettes 5 839 750.
- **1.9 c** : écarts d'évaluation et reprises enregistrés dans l'écriture d'élimination des titres (C11), si les montants sont justes.
- **1.11** : impôts différés présentés sans compensation (IDA 171 250, IDP 176 000), si leur classement dans les autres créances et autres dettes est juste : – 0,25.
- **Tous** : montants cohérents avec les erreurs antérieures du candidat (erreur non sanctionnée deux fois).

### Erreurs fréquentes
- **Obligation de consolider** : obligation écartée parce que NIVERDÈS n'est ni cotée ni contrôlée, ou parce qu'elle est une SCOP ; exemption de la société contrôlée invoquée alors qu'aucune entreprise ne la contrôle ; comptes consolidés « approuvés » par le conseil ; un seul commissaire aux comptes (`JUR-F06`, `JUR-F07`).
- **Actif éventuel** : produit inscrit pour la moitié de la réclamation ; critère de probabilité suffisant pour comptabiliser ; absence d'information dans l'annexe (`JUR-F06`).
- **Périmètre et méthodes** : GIVROSENSE mise en équivalence (méthode des coentreprises en IFRS) ; intérêts minoritaires constatés pour TRÉMONTIS Instruments ; GIVROSENSE intégrée à 100 % (`JUR-F07`, `JUR-G01`).
- **Dérogatoires** : annuité dégressive de 2026 calculée sur la valeur d'origine ; impôt différé actif au lieu de passif ; stock d'ouverture porté en résultat (`JUR-F05`, `JUR-G06`).
- **Homogénéisation** : retraite à l'acquisition comptée deux fois (C8 et C2) ou oubliée ; variation de 2025 portée en résultat ; impôt différé passif sur la provision ; presses amorties sur douze mois en 2025 ; frais de premier établissement annulés pour leur valeur brute contre le résultat de 2026 ; impôt différé omis (`JUR-F05`, `JUR-G04`, `JUR-G06`).
- **Opérations internes** : élimination du banc imputée au seul groupe (NIVERDÈS acheteuse) ; excédent d'amortissement calculé sur douze mois ; 757 et 657 laissés au compte de résultat ; dividende laissé en produit ; créances et dettes réciproques non éliminées (`JUR-F04`, `JUR-G01`).
- **Écart négatif** : brevet comptabilisé ; écart repris en totalité en 2025 alors que l'acquisition ne s'est pas faite dans des conditions avantageuses ; reprise partagée avec les minoritaires ; écart présenté en diminution des actifs (`JUR-G01`).
- **Partage et bilan** : partage sur des capitaux propres non retraités (`JUR-G04`) ; intérêts minoritaires calculés sur les capitaux propres comptables ; minoritaires constatés sur GIVROSENSE ; dividende reçu éliminé du résultat sans reclassement en réserves ; intérêts minoritaires inclus dans les capitaux propres part du groupe ; impôts différés compensés entre sociétés ; montants sans justification (`JUR-F02`), écritures non équilibrées (`JUR-F04`).

### Références
- Code de commerce : L. 233-16 I, L. 233-17 1° et 2°, L. 230-2, D. 230-2 [V, F03 § 1.1, § 20.1, § 22.1 et § 28.1] ; L. 225-100 I, L. 232-23 I 1°, L. 233-20, L. 821-41 [V, F03 § 18.1].
- Code général des impôts : art. 39 A [V, F04 § 20.1].
- Cadre conceptuel de l'IASB (2018) : critères de comptabilisation, définition de l'actif et probabilité [V *Project Summary*, p. 8 et 10, F03 § 16] ; IAS 37 § 10 et 31 à 35 : actifs éventuels [V, F03 § 16].
- PCG : art. 212-9, 214-8, 324-1 [V, F04 R5, § 8 et R8].
- Règlement ANC n° 2020-01 : art. 211-4, 221-1, 221-2, 221-3, 261-1 [V, F03 § 2, § 3 et § 18.3] ; art. 231-2, 231-7, 231-9, 231-12 et commentaires, 232-1, 272-13 [V, F05 § 1, § 8 et § 14] ; art. 251-1, 251-2, 271-3, 271-5, 272-1, 272-5, 272-8, 272-14 [V, F04 § 1, R1, R3, R5, R8, R14, § 8 et § 18] ; art. 281-1, 282-1 [V, F14 § 1.2 et § 1.4].

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification, réponses à Mme ESBARDÈS et à M. PEYRANCE, distinctions, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2,5 |
| 2.2 Régime de faveur de plein droit, portefeuille de placements, effet pour PEYRANCE, obligations des bénéficiaires | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 1,5 |
| 2.3 Valeurs unitaires, parités, actions attribuées et émises, augmentations de capital, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2,5 |
| 2.4 Soultes des rompus, contrainte légale, définition fiscale, équité | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.5 Contrôle commun, sens, valeur comptable et exception de l'actif net comptable insuffisant ; réponse à Mme ESBARDÈS | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2,5 |
| 2.6 Valeur et composition des deux apports, provision pour impôts, fonds commercial, reprise des valeurs brutes et des amortissements | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3,5 |
| 2.7 Écritures de base chez PEYRANCE, CIMALIS et GAVARÈDE | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 5 |
| 2.8 Amortissements dérogatoires, frais de scission, dette et créance réciproques | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 3 |
| 2.9 Note à Mme ESBARDÈS | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2,5 |
| **Total** | | **25** |

---

### 2.1 Qualification, distinctions et référentiel (2,5 pts)

**Qualification et modalités (1 pt).** PEYRANCE transmet **la totalité de son patrimoine** à **deux sociétés existantes**, CIMALIS et GAVARÈDE, puis disparaît : c'est une **scission** [V C. com. L. 236-18, al. 1 ; PCG art. 710-2, F01 § 1 (l'article renvoie encore à l'ancien al. 2 de L. 236-1, réécrit par l'ordonnance n° 2023-393)]. Les règles de la fusion relatives à ses effets lui sont applicables [V L. 236-19, F01 § 6] :
- **transmission universelle** du patrimoine, dans l'état où il se trouve le 1er avril 2027 : chaque bénéficiaire reçoit tous les éléments d'actif et de passif de la branche qui lui est attribuée, avec la part du portefeuille de placements fixée par le traité, y compris les dettes (l'emprunt du parc pour CIMALIS ; la dette de 18 000 € envers GAVARÈDE pour celle-ci) [V L. 236-3, I, F01 § 1] ;
- **dissolution sans liquidation** de PEYRANCE : aucun bien n'est vendu, aucune dette n'est réglée par elle, aucun partage n'est fait entre ses associés ;
- **rémunération des associés de PEYRANCE** : CIMALIS et GAVARÈDE **augmentent leur capital** et remettent les actions nouvelles directement à ESBARDÈS Participations et à M. PEYRANCE, qui deviennent associés des deux bénéficiaires ; les rompus sont payés par des soultes limitées à 10 % de la valeur nominale des actions attribuées [V L. 236-18, al. 3, F01 § 4]. Les actions de PEYRANCE n'étant pas toutes détenues par ESBARDÈS Participations, l'échange a bien lieu (L. 236-3, II, 3° et 4° ne s'appliquent pas).

**Réponses aux propos de l'annexe 2.2 (0,5 pt).**
- *Mme ESBARDÈS* : « répartir PEYRANCE » est juste sur le plan économique, mais ce n'est ni un partage entre associés ni une vente : PEYRANCE apporte ses deux branches et ses placements, et les bénéficiaires rémunèrent ces apports par des actions nouvelles.
- *M. PEYRANCE* : il **ne vend rien** et ne reçoit aucun prix d'ESBARDÈS Participations. Ses 7 000 actions PEYRANCE sont échangées contre **9 333 actions CIMALIS et 4 666 actions GAVARÈDE**, avec 70 € de soultes (2.3 et 2.4) : il reste associé des deux métiers, qu'il retrouve chacun dans une société du groupe.

**Distinctions (0,75 pt).**

| | Scission | Deux apports partiels d'actif par PEYRANCE | Cession des deux branches |
|---|---|---|---|
| Sort de PEYRANCE | Dissoute sans liquidation | Subsiste, sans activité, et devient une société qui détient des titres de CIMALIS et de GAVARÈDE | Subsiste avec le prix de cession, puis distribue ou est liquidée |
| Contrepartie | Actions remises directement aux associés de PEYRANCE (et soultes des rompus) | Actions reçues **par PEYRANCE** elle-même [V PCG art. 710-2, F01 § 1] | Prix en numéraire payé par chaque acquéreur, qui doit le financer |
| Situation de M. PEYRANCE | Associé direct de CIMALIS et de GAVARÈDE | Reste associé de PEYRANCE, qui détient les titres reçus | Reste associé de PEYRANCE jusqu'à la distribution du prix |
| Fiscalité de PEYRANCE | Plus-values non imposées sous le régime de faveur (2.2) | Régime de faveur possible pour chaque branche complète apportée | Plus-values de cession imposées |

**Référentiel (0,25 pt).** L'enregistrement dans les comptes individuels des trois sociétés relève du **PCG** (règlement ANC n° 2014-03 modifié), dont le **titre VII** fixe les valeurs d'inscription des apports [V art. 710-1 et 720-1, F01 § 1] ; ces règles ne visent pas la parité, qui se calcule sur les valeurs d'échange [V art. 740-1, F01 § 1].

Remarque, non exigée : le droit des sociétés connaît aussi une forme dans laquelle la société qui transmet une partie de son patrimoine subsiste et attribue directement à ses associés les actions des bénéficiaires ; cette forme est exclue du programme et n'est pas à traiter. Erreurs fréquentes : parler d'une fusion de PEYRANCE dans CIMALIS ; affirmer que M. PEYRANCE cède ses actions à la holding [JUR-F07].

---

### 2.2 Régime fiscal de faveur (1,5 pt)

**Conditions et appréciation (1 pt)**
- Les trois sociétés participantes sont passibles de l'impôt sur les sociétés [V CGI art. 210 C-1, F02 § 1].
- Le régime de l'art. 210 A s'applique **de plein droit** à la scission d'une société qui comporte **au moins deux branches complètes d'activité**, chaque bénéficiaire recevant une ou plusieurs de ces branches [V CGI art. 210 B-1, al. 2, relu le 13/12/2026, F02 § 1]. Le parc et la base sont deux exploitations autonomes : sites, installations, matériel, responsable, personnel, fournisseurs, clientèle et billetterie propres [V BOI-IS-FUS-20-20 § 10, 60 et 80, F02 § 1]. **Aucun engagement de conservation** n'est demandé aux associés depuis 2018 ; il n'existe que pour la scission sur agrément [V 210 B-3, F02 § 1].
- La définition fiscale de la scission exige une attribution des titres des bénéficiaires **proportionnellement aux droits dans le capital** de PEYRANCE et des soultes au plus égales à 10 % du nominal des titres attribués [V CGI art. 210-0 A, I, 2°, relu le 13/12/2026, F02 § 1] : chaque associé reçoit des actions des deux bénéficiaires au prorata de ses actions PEYRANCE, et les soultes (20 € et 50 €) sont très inférieures à la limite (2.4).
- **Portefeuille de placements (dont 0,5 pt).** Les 2 600 parts du fonds monétaire, sans lien avec l'exploitation, n'appartiennent à aucune branche : c'est un **patrimoine étranger à l'exploitation**, qui ferait obstacle au régime de plein droit, sauf tolérance [V BOI-IS-FUS-20-20 § 120 ; BOI-IS-FUS-20-30-10 § 120, F02 § 1]. La tolérance joue si, à la date d'effet, trois conditions sont réunies :
  - valeur réelle positive : 260 000 € ;
  - au plus 10 % de la valeur réelle de PEYRANCE : 260 000 / (1 840 000 + 1 150 000 + 260 000) = 260 000 / 3 250 000 = **8 %** ;
  - répartition entre les bénéficiaires proportionnellement à la valeur réelle des branches : 260 000 × 1 840 000 / 2 990 000 = **160 000 €** (1 600 parts) pour CIMALIS et 260 000 × 1 150 000 / 2 990 000 = **100 000 €** (1 000 parts) pour GAVARÈDE, ce que prévoit le traité.
  Les trois conditions sont remplies ; le régime s'applique de plein droit, globalement, aux deux apports [V BOI-IS-FUS-20-30-10 § 10].

**Effet pour PEYRANCE et obligations des bénéficiaires (0,5 pt).** PEYRANCE n'est pas imposée sur les plus-values dégagées par la transmission (900 000 € sur l'apport à CIMALIS, 2.7) ; seul le résultat du trimestre est imposé chez elle (bénéfice net de 14 000 € ; l'impôt correspondant figure dans les dettes fiscales transmises) [V 210 A-1, F02 § 2]. Chaque bénéficiaire prend dans le traité les engagements de l'art. 210 A-3 pour l'apport qu'elle reçoit [V BOI-IS-FUS-20-30-10 § 20, F02 § 1 et § 4] :
- **CIMALIS** (apport à la valeur réelle) : réintégrer les plus-values sur biens amortissables, 120 000 / 15 = **8 000 €** par an pour le bâtiment d'accueil et 160 000 / 5 = **32 000 €** par an pour les parcours (part des constructions : 42,86 %, sous le seuil de 90 %), en reprenant à mesure la provision pour impôts ; calculer la plus-value future du terrain et du fonds commercial, non amorti, d'après leur valeur fiscale chez PEYRANCE (150 000 € et zéro) [V 210 A-3 c et d, F02 § 4] ;
- **GAVARÈDE** (apport à la valeur comptable) : reprendre les valeurs d'origine et les amortissements des biens [V BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2], et reprendre à son passif les amortissements dérogatoires de 36 000 €, réintégrés dans les mêmes conditions que chez PEYRANCE [V 210 A-3 a ; BOI-IS-FUS-30-20 § 10, F02 § 2].

Erreurs fréquentes : exiger un engagement de conservation de trois ans ; oublier que le portefeuille de placements n'appartient à aucune branche, ou l'attribuer à une seule bénéficiaire.

---

### 2.3 Parités, actions émises et répartition du capital (2,5 pts)

Dans une scission, le nombre d'actions émises par chaque bénéficiaire se déduit directement de la valeur d'échange de l'apport qu'elle reçoit [S guide p. imprimée 163, d'après `programme/perimetre_ue4.yaml`, compétence 1.2.a].

**a) Valeurs unitaires et parités (0,75 pt)**

| | CIMALIS | GAVARÈDE |
|---|---:|---:|
| Valeur de l'apport | 1 840 000 + 160 000 = **2 000 000 €** | 1 150 000 + 100 000 = **1 250 000 €** |
| Valeur unitaire de la bénéficiaire | 1 500 000 / 25 000 = **60 €** | 1 500 000 / 20 000 = **75 €** |
| Valeur de l'apport par action PEYRANCE | 2 000 000 / 25 000 = **80 €** | 1 250 000 / 25 000 = **50 €** |
| Parité exacte | 80 / 60 = **4 actions CIMALIS pour 3 actions PEYRANCE** | 50 / 75 = **2 actions GAVARÈDE pour 3 actions PEYRANCE** |

**b) Actions attribuées, émises et augmentations de capital (1 pt)**

| Associé de PEYRANCE | Actions PEYRANCE | Actions CIMALIS (× 4/3) | Actions GAVARÈDE (× 2/3) |
|---|---:|---:|---:|
| ESBARDÈS Participations | 18 000 | 24 000 | 12 000 |
| M. Laurent PEYRANCE | 7 000 | 9 333,33 → **9 333** et un rompu de 1/3 | 4 666,67 → **4 666** et un rompu de 2/3 |
| **Total** | **25 000** | **33 333** | **16 666** |

Augmentations de capital : 33 333 × 50 = **1 666 650 €** pour CIMALIS ; 16 666 × 20 = **333 320 €** pour GAVARÈDE.

**c) Répartition du capital après l'opération (0,75 pt)**

| Associé | CIMALIS : actions | % | GAVARÈDE : actions | % |
|---|---:|---:|---:|---:|
| ESBARDÈS Participations | 25 000 + 24 000 = 49 000 | **84,00 %** | 20 000 + 12 000 = 32 000 | **87,27 %** |
| M. Laurent PEYRANCE | 9 333 | **16,00 %** | 4 666 | **12,73 %** |
| **Total** | **58 333** | **100 %** | **36 666** | **100 %** |

ESBARDÈS Participations, qui détenait 100 % des deux bénéficiaires, en garde le contrôle exclusif (2.5). Erreurs fréquentes : calculer une parité unique sur la valeur globale de PEYRANCE (130 € par action) ; arrondir le nombre d'actions de M. PEYRANCE à l'unité supérieure [JUR-R05].

---

### 2.4 Soultes, contrainte légale et équité (2 pts)

**Montants (0,5 pt).** Seul M. PEYRANCE a des rompus : 1/3 × 60 = **20 €** versés par CIMALIS et 2/3 × 75 = **50 €** versés par GAVARÈDE.

**Contrainte légale et définition fiscale (0,75 pt).** La soulte ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-18, al. 3, F01 § 4] ; la même limite figure dans la définition fiscale de la scission [V CGI art. 210-0 A, I, 2°, F02 § 1].
- CIMALIS : 10 % × 33 333 × 50 = **166 665 €** pour l'ensemble des actions attribuées, et encore 10 % × 9 333 × 50 = 46 665 € si l'on ne retient que celles de M. PEYRANCE : 20 € est très en deçà.
- GAVARÈDE : 10 % × 16 666 × 20 = **33 332 €** (9 332 € pour les seules actions de M. PEYRANCE) : 50 € est très en deçà.

**Équité (0,75 pt).** Droits de M. PEYRANCE sur l'apport à CIMALIS : 7 000 × 80 = **560 000 €** ; il reçoit 9 333 × 60 + 20 = 559 980 + 20 = **560 000 €**. Sur l'apport à GAVARÈDE : 7 000 × 50 = **350 000 €** = 4 666 × 75 + 50 = 349 950 + 50. Au total, 910 000 € = 7 000 × 130 €, valeur de ses droits dans PEYRANCE (3 250 000 / 25 000 = 130 €). Les soultes paient la seule fraction d'action qui ne peut être émise, à la valeur unitaire de la bénéficiaire : la valeur unitaire des actions anciennes de CIMALIS et de GAVARÈDE est inchangée, et aucune valeur ne passe d'un associé à l'autre.

Réponse tolérée : plafond calculé sur les seules actions attribuées à M. PEYRANCE, si le calcul est juste. Erreur fréquente : calculer le plafond sur la valeur réelle des actions et non sur leur nominal.

---

### 2.5 Contrôle, sens et mode d'évaluation ; réponse à Mme ESBARDÈS (2,5 pts)

**Situation de contrôle (0,5 pt).** ESBARDÈS Participations contrôle **de manière exclusive** PEYRANCE (72 % des voix, majorité des décisions, aucun accord entre associés) ainsi que CIMALIS et GAVARÈDE (100 %). Les deux apports se font donc entre sociétés **sous le contrôle commun d'une même entité mère**, apprécié au niveau des personnes morales [V PCG art. 741-1 et 741-2, F01 § 2.1]. ESBARDÈS Participations ne participe pas à l'opération ; la présence de M. PEYRANCE au capital de PEYRANCE n'y change rien.

**Sens (0,25 pt).** ESBARDÈS Participations, actionnaire principal de chaque bénéficiaire, en garde le contrôle (84,00 % et 87,27 %) : les deux apports se font à l'endroit [V art. 742-1, F01 § 2.2]. Sous contrôle commun, le sens est sans conséquence : la **valeur comptable** s'impose dans les deux cas [V art. 743-1, F01 § 2.3, cas (1) et (2)].

**Exception de l'actif net comptable insuffisant, apport par apport (1,25 pt).** Les actions émises doivent être intégralement libérées dès leur émission ; lorsque l'actif net comptable apporté est insuffisant pour libérer le capital, les valeurs réelles doivent être retenues ; s'il est positif mais insuffisant, cette dérogation n'est admise que pour un apport à une entité ayant une activité préexistante [V art. 743-3, p. 85, et son IR 3, recueil p. 394, F01 § 2.4]. Chaque bénéficiaire reçoit un apport distinct et libère sa propre augmentation de capital : le test se fait **apport par apport** [conséquence directe, F01 § 2.4]. La scission donnant lieu à une remise d'actions, la dérogation n'est pas exclue.
- *Apport à CIMALIS* : actif net comptable = 1 460 000 – 520 000 + 160 000 = **1 100 000 €**, positif mais **inférieur à l'augmentation de capital de 1 666 650 €** ; CIMALIS exploite deux parcs depuis 2014 : c'est une entité ayant une **activité préexistante**. La dérogation s'applique : l'apport est inscrit aux **valeurs réelles** (2 000 000 €, qui couvrent l'augmentation de capital et la soulte).
- *Apport à GAVARÈDE* : actif net comptable = 810 000 – 50 000 + 100 000 = **860 000 €**, qui couvre l'augmentation de capital (333 320 €) et la soulte (50 €) : la dérogation ne joue pas, l'apport est inscrit à la **valeur comptable**.

**Réponse à Mme ESBARDÈS (0,5 pt).** Le mode d'évaluation n'est pas un choix du groupe : sous contrôle commun, le PCG interdit de réévaluer des éléments qui restent sous le contrôle de la même entité mère, et la seule exception, celle de l'actif net comptable insuffisant, ne s'applique pas à GAVARÈDE, dont le capital est largement libéré par la valeur comptable de l'apport [V art. 743-1 et 743-3]. GAVARÈDE inscrit donc la base de rafting et les placements pour 860 000 €, et non 1 250 000 € : ses capitaux propres n'augmentent que de la valeur comptable reçue (2.9). Le mode d'évaluation ne modifie ni la parité ni le nombre d'actions, calculés sur les valeurs d'échange [V art. 740-1, F01 § 1] ; l'écart de 390 000 € n'est pas perdu pour les associés, il reste latent dans les actifs reçus.

Réponse valorisée : le commentaire IR 3 rappelle que, sous contrôle commun, la bénéficiaire peut rendre l'apport faisable aux valeurs comptables, notamment en réduisant le nominal de ses actions [V recueil p. 394, F01 § 2.4] ; avec un nominal de 20 €, CIMALIS n'augmenterait son capital que de 666 660 €, inférieur à 1 100 000 €, et la valeur comptable s'appliquerait. Erreurs fréquentes : conclure à la valeur réelle pour les deux apports parce que la valeur réelle de PEYRANCE dépasse sa valeur comptable ; comparer l'actif net comptable total de PEYRANCE (1 960 000 €) à la somme des augmentations de capital (1 999 970 €) au lieu de raisonner apport par apport ; oublier la condition de l'activité préexistante [JUR-R05].

---

### 2.6 Valeur et composition des apports (3,5 pts)

**Apport à CIMALIS, à la valeur réelle (2 pts).** Le traité retient la valeur réelle de chaque élément identifié, y compris l'impôt différé passif qui ne figure pas au bilan de PEYRANCE ; l'écart positif avec la valeur globale est un **fonds commercial** [V art. 744-1, F01 § 3.1 et 3.3].

*Provision pour impôts (0,75 pt)*, sur les seules plus-values des biens amortissables, que CIMALIS réintégrera (hypothèses de l'annexe 2.4) :

| Plus-value | Montant (€) |
|---|---:|
| Bâtiment d'accueil : 380 000 – 260 000 | 120 000 |
| Parcours et tyroliennes : 1 140 000 – 980 000 | 160 000 |
| **Base** | **280 000** |
| **Provision pour impôts (25 %)** | **70 000** |

Aucun impôt différé sur le terrain (+ 60 000 €, aucune cession envisagée), sur les parts du fonds monétaire (aucune plus-value) ni sur le fonds commercial.

*Composition (1,25 pt)*

| Élément | Valeur d'apport (€) |
|---|---:|
| Terrain | 210 000 |
| Bâtiment d'accueil | 380 000 |
| Parcours et tyroliennes | 1 140 000 |
| Parts du fonds monétaire (1 600) | 160 000 |
| Créances clients | 30 000 |
| Disponibilités | 40 000 |
| Emprunt | – 420 000 |
| Fournisseurs | – 60 000 |
| Dettes sociales et fiscales | – 40 000 |
| Provision pour impôts | – 70 000 |
| **Éléments identifiés** | **1 370 000** |
| **Fonds commercial** (2 000 000 – 1 370 000) | **630 000** |
| **Valeur d'apport** | **2 000 000** |

Les biens sont inscrits pour leur valeur réelle, sans reprise des valeurs brutes et des amortissements de PEYRANCE.

**Apport à GAVARÈDE, à la valeur comptable (1,5 pt).** Les valeurs individuelles sont celles des comptes de PEYRANCE au 1er avril 2027 [V art. 744-2, F01 § 3.2] ; pour les immobilisations, GAVARÈDE reprend les **valeurs brutes et les amortissements**, condition fiscale de l'opération aux valeurs comptables [V BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2].

| Élément (€) | Brut | Amortissements | Net |
|---|---:|---:|---:|
| Terrain | 90 000 | | 90 000 |
| Bâtiment de la base | 320 000 | 120 000 | 200 000 |
| Rafts, canoës et matériel de sécurité | 480 000 | 216 000 | 264 000 |
| Minibus et remorques | 180 000 | 90 000 | 90 000 |
| Parts du fonds monétaire (1 000) | 100 000 | | 100 000 |
| Créances clients | 20 000 | | 20 000 |
| Disponibilités | 146 000 | | 146 000 |
| Fournisseurs (dont GAVARÈDE 18 000) | | | – 34 000 |
| Dettes sociales et fiscales | | | – 16 000 |
| **Valeur d'apport (actif net comptable)** | **1 336 000** | **426 000** | **860 000** |

Les **amortissements dérogatoires** (36 000 €) sont des provisions réglementées, classées dans les capitaux propres de PEYRANCE : ils ne sont ni un actif ni un passif apporté, et l'actif net de 860 000 € les **comprend** ; ils seront reconstitués chez GAVARÈDE par prélèvement sur la prime (2.8) [V PCG art. 214-8 et 313-1, F01 § 8]. Aucun fonds commercial ni aucune provision pour impôts n'apparaît dans cet apport.

Réponses tolérées : présentation de la composition de l'apport à GAVARÈDE en valeurs nettes, si la reprise des valeurs brutes et des amortissements est expliquée ou figure dans l'écriture (2.7). Erreurs fréquentes : impôt différé calculé sur toutes les plus-values (base 340 000 €, terrain compris) ou sur le fonds commercial ; déduction des amortissements dérogatoires de l'actif net apporté à GAVARÈDE (824 000 €) ; valeur réelle appliquée aussi à l'apport à GAVARÈDE [JUR-R01].

---

### 2.7 Écritures du 1er avril 2027 (5 pts)

Montants en euros. La créance de PEYRANCE sur chaque bénéficiaire (467) et le compte 778 sont des conventions de l'annexe 2.5.

*Chez PEYRANCE (2 pts)* : transmission à CIMALIS (S1 : 0,75 pt), transmission à GAVARÈDE (S2 : 0,5 pt), droits des associés (S3 : 0,5 pt), remise des actions et dissolution (S4 : 0,25 pt).

S1 — Transmission du parc acrobatique et de 1 600 parts du fonds monétaire à CIMALIS (valeur réelle)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 467 | Divers comptes débiteurs – CIMALIS, compte d'apport | 2 000 000 | |
| 2813 | Amortissements des constructions | 140 000 | |
| 2815 | Amortissements des installations, matériel et outillage industriels (parcours) | 420 000 | |
| 164 | Emprunts auprès des établissements de crédit | 420 000 | |
| 401 | Fournisseurs | 60 000 | |
| 43 | Sécurité sociale et autres organismes sociaux | 25 000 | |
| 44 | État et autres collectivités publiques | 15 000 | |
| 211 | Terrains | | 150 000 |
| 2131 | Bâtiments | | 400 000 |
| 2153 | Installations à caractère spécifique | | 1 400 000 |
| 508 | Autres valeurs mobilières de placement | | 160 000 |
| 411 | Clients | | 30 000 |
| 512 | Banques | | 40 000 |
| 778 | Autres produits exceptionnels – résultat de scission (2 000 000 – 1 100 000) | | 900 000 |

S2 — Transmission de la base de rafting et de 1 000 parts du fonds monétaire à GAVARÈDE (valeur comptable)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 467 | Divers comptes débiteurs – GAVARÈDE, compte d'apport | 860 000 | |
| 2813 | Amortissements des constructions | 120 000 | |
| 2815 | Amortissements des installations, matériel et outillage industriels (rafts, canoës) | 216 000 | |
| 2818 | Amortissements des autres immobilisations corporelles (minibus, remorques) | 90 000 | |
| 401 | Fournisseurs (dont GAVARÈDE 18 000) | 34 000 | |
| 43 | Sécurité sociale et autres organismes sociaux | 10 000 | |
| 44 | État et autres collectivités publiques | 6 000 | |
| 211 | Terrains | | 90 000 |
| 2131 | Bâtiments | | 320 000 |
| 2154 | Matériels industriels (rafts, canoës, matériel de sécurité) | | 480 000 |
| 2182 | Matériel de transport | | 180 000 |
| 508 | Autres valeurs mobilières de placement | | 100 000 |
| 411 | Clients | | 20 000 |
| 512 | Banques | | 146 000 |

Aucun résultat de scission sur cet apport, transmis pour sa valeur comptable. Le résultat de 900 000 € est **non imposable** sous le régime de faveur (2.2) : il est déduit extra-comptablement du résultat de la dernière période de PEYRANCE.

S3 — Droits des associés sur l'actif net transmis

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 101 | Capital | 1 000 000 | |
| 1061 | Réserve légale | 100 000 | |
| 1068 | Autres réserves | 810 000 | |
| 120 | Résultat de l'exercice (14 000 + 900 000) | 914 000 | |
| 145 | Amortissements dérogatoires | 36 000 | |
| 456 | Associés – Opérations sur le capital (ESBARDÈS Participations : 2 860 000 × 72 %) | | 2 059 200 |
| 456 | Associés – Opérations sur le capital (M. Laurent PEYRANCE : 2 860 000 × 28 %) | | 800 800 |

S4 — Remise directe des actions et des soultes par les bénéficiaires ; dissolution sans liquidation

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 456 | ESBARDÈS Participations (24 000 × 60 + 860 000 × 72 %) | 2 059 200 | |
| 456 | M. PEYRANCE (9 333 × 60 + 20 + 860 000 × 28 %) | 800 800 | |
| 467 | CIMALIS, compte d'apport | | 2 000 000 |
| 467 | GAVARÈDE, compte d'apport | | 860 000 |

Les actions GAVARÈDE sont reçues pour la valeur comptable de l'apport, réparti entre les associés au prorata de leurs actions PEYRANCE.

*Chez CIMALIS (1,75 pt)*

S5 — Augmentation de capital et soulte due (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société | 2 000 000 | |
| 101 | Capital (33 333 × 50) | | 1 666 650 |
| 1042 | Primes de fusion – prime de scission (2 000 000 – 1 666 650 – 20) | | 333 330 |
| 468 | Divers comptes créditeurs – soulte due à M. PEYRANCE | | 20 |

S6 — Réalisation de l'apport à la valeur réelle (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 207 | Fonds commercial | 630 000 | |
| 211 | Terrains | 210 000 | |
| 2131 | Bâtiments | 380 000 | |
| 2153 | Installations à caractère spécifique (parcours et tyroliennes) | 1 140 000 | |
| 508 | Autres valeurs mobilières de placement | 160 000 | |
| 411 | Clients | 30 000 | |
| 512 | Banques | 40 000 | |
| 1523 | Provisions pour impôts | | 70 000 |
| 164 | Emprunts auprès des établissements de crédit | | 420 000 |
| 401 | Fournisseurs | | 60 000 |
| 43 | Sécurité sociale et autres organismes sociaux | | 25 000 |
| 44 | État et autres collectivités publiques | | 15 000 |
| 4561 | Associés – Comptes d'apport en société | | 2 000 000 |

S7 — Versement de la soulte (0,25 pt) : débit 468 Divers comptes créditeurs 20 ; crédit 512 Banques 20.

*Chez GAVARÈDE (1,25 pt)*

S8 — Augmentation de capital et soulte due (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société | 860 000 | |
| 101 | Capital (16 666 × 20) | | 333 320 |
| 1042 | Primes de fusion – prime de scission (860 000 – 333 320 – 50) | | 526 630 |
| 468 | Divers comptes créditeurs – soulte due à M. PEYRANCE | | 50 |

S9 — Réalisation de l'apport à la valeur comptable (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 211 | Terrains | 90 000 | |
| 2131 | Bâtiments | 320 000 | |
| 2154 | Matériels industriels (rafts, canoës, matériel de sécurité) | 480 000 | |
| 2182 | Matériel de transport | 180 000 | |
| 508 | Autres valeurs mobilières de placement | 100 000 | |
| 411 | Clients | 20 000 | |
| 512 | Banques | 146 000 | |
| 2813 | Amortissements des constructions | | 120 000 |
| 2815 | Amortissements des installations, matériel et outillage industriels | | 216 000 |
| 2818 | Amortissements des autres immobilisations corporelles | | 90 000 |
| 401 | Fournisseurs (dont dette envers GAVARÈDE 18 000) | | 34 000 |
| 43 | Sécurité sociale et autres organismes sociaux | | 10 000 |
| 44 | État et autres collectivités publiques | | 6 000 |
| 4561 | Associés – Comptes d'apport en société | | 860 000 |

S10 — Versement de la soulte (0,25 pt) : débit 468 Divers comptes créditeurs 50 ; crédit 512 Banques 50.

Réponses tolérées : soulte prélevée sur la prime lors de son versement (prime initiale de 333 350 € et 526 680 €), si les montants finaux sont cohérents ; autre sous-compte de 46 pour la créance de PEYRANCE, s'il est cohérent avec l'annexe. Erreurs fréquentes : prime de GAVARÈDE calculée sur la valeur d'échange (1 250 000 – 333 320) ; immobilisations de GAVARÈDE inscrites pour leur valeur nette ; résultat de scission constaté sur l'apport à GAVARÈDE ; amortissements dérogatoires inscrits dans l'apport (S9) au lieu d'être reconstitués [JUR-R01, JUR-F04].

---

### 2.8 Écritures complémentaires chez les bénéficiaires (3 pts)

**Amortissements dérogatoires (1 pt).** Sous le régime de faveur, la reprise des amortissements dérogatoires n'est pas imposée chez PEYRANCE s'ils sont **reconstitués** chez la bénéficiaire, qui les réintègre dans les mêmes conditions [V BOI-IS-FUS-30-20 § 10 ; 210 A-3 a, F02 § 2 et § 4 ; hypothèse de l'annexe 2.4]. Comprises dans l'actif net apporté, ces provisions réglementées sont reconstituées par **prélèvement sur la prime de scission** [V corrigé du sujet zéro, F01 § 8] ; le jury sanctionne l'oubli de cette imputation [JUR-R03].

S11 — Chez GAVARÈDE

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1042 | Primes de fusion – prime de scission | 36 000 | |
| 145 | Amortissements dérogatoires | | 36 000 |

CIMALIS n'a aucun amortissement dérogatoire à reconstituer : le parc acrobatique n'en comportait pas (annexe 2.3).

**Frais de scission (1,25 pt).** Les frais de scission peuvent être inscrits en frais d'établissement ou imputés sur les primes [V PCG art. 212-9, F01 § 7]. Les deux sociétés ayant choisi l'imputation, elle se fait **nette d'impôt**, l'économie d'impôt diminuant l'impôt dû [V avis CU CNC 2000-D, recueil p. 103, F01 § 7]. Les primes suffisent.

S12 — Chez CIMALIS

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1042 | Primes de fusion – prime de scission (24 000 × 75 %) | 18 000 | |
| 444 | État – Impôts sur les bénéfices (24 000 × 25 %) | 6 000 | |
| 512 | Banques | | 24 000 |

S13 — Chez GAVARÈDE

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1042 | Primes de fusion – prime de scission (16 000 × 75 %) | 12 000 | |
| 444 | État – Impôts sur les bénéfices (16 000 × 25 %) | 4 000 | |
| 512 | Banques | | 16 000 |

Primes après imputations : CIMALIS 333 330 – 18 000 = **315 330 €** ; GAVARÈDE 526 630 – 36 000 – 12 000 = **478 630 €**. Les frais restent déductibles du résultat imposable de 2027 (déduction extra-comptable).

**Dette et créance réciproques (0,5 pt).** Avec la base de rafting, GAVARÈDE reçoit la dette de 18 000 € de PEYRANCE envers elle-même : créancière et débitrice de la même obligation, elle l'éteint par **confusion** [V C. civ. art. 1349, F01 § 8]. L'effet de l'opération étant fixé à la date de réalisation, il n'y a aucune autre opération réciproque à éliminer.

S14 — Chez GAVARÈDE

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 401 | Fournisseurs (dette de la base de rafting envers GAVARÈDE) | 18 000 | |
| 411 | Clients (créance de GAVARÈDE sur PEYRANCE) | | 18 000 |

**Autres écritures complémentaires (0,25 pt).** Aucune : PEYRANCE n'a ni autre provision réglementée, ni subvention d'investissement, ni frais d'établissement (annexe 2.3) ; chez CIMALIS, la provision pour impôts fait partie de l'apport (S6) et sera reprise au rythme des réintégrations (10 000 € par an pendant cinq ans, puis 2 000 € par an).

Erreurs fréquentes : imputer les frais pour leur montant brut ; reconstituer les dérogatoires chez CIMALIS ; laisser la créance et la dette de 18 000 € au bilan de GAVARÈDE [JUR-R03].

---

### 2.9 Note à Mme ESBARDÈS (2,5 pts)

**Objet : conséquences de la scission de PEYRANCE pour CIMALIS et GAVARÈDE**

**Capitaux propres juste après l'opération (1 pt)**

| Poste (€) | CIMALIS avant | CIMALIS après | GAVARÈDE avant | GAVARÈDE après |
|---|---:|---:|---:|---:|
| Capital | 1 250 000 | 2 916 650 | 400 000 | 733 320 |
| Prime de scission | – | 315 330 | – | 478 630 |
| Réserve légale | 60 000 | 60 000 | 40 000 | 40 000 |
| Autres réserves | 240 000 | 240 000 | 520 000 | 520 000 |
| Résultat du 1er trimestre 2027 | – 70 000 | – 70 000 | – 40 000 | – 40 000 |
| Amortissements dérogatoires | – | – | – | 36 000 |
| **Total** | **1 480 000** | **3 461 980** | **920 000** | **1 767 950** |

Contrôles : CIMALIS, 1 480 000 + 2 000 000 – 20 – 18 000 = 3 461 980 € ; GAVARÈDE, 920 000 + 860 000 – 50 – 12 000 = 1 767 950 € (la reconstitution des dérogatoires est un mouvement interne aux capitaux propres). Capital : 58 333 actions de 50 € et 36 666 actions de 20 €.

**Changements des bilans (0,5 pt).** CIMALIS inscrit le parc d'Arreau à sa valeur réelle : 1 730 000 € de terrain, bâtiment et parcours, un **fonds commercial** de 630 000 €, 160 000 € de placements, une **provision pour impôts** de 70 000 € et l'emprunt de 420 000 € (ses emprunts passent à 1 070 000 €) ; son total de bilan fait plus que doubler (de 2,23 M€ à environ 4,8 M€). GAVARÈDE reprend la base aux **valeurs comptables** de PEYRANCE, avec leurs amortissements, sans fonds commercial ni provision pour impôts ; ses capitaux propres augmentent de 847 950 €, et non des 1 250 000 € de la valeur d'échange. Dans les deux sociétés, ESBARDÈS Participations reste très majoritaire (84,00 % et 87,27 %).

**Enjeux (1 pt)**
- *M. PEYRANCE* : il ne cède rien ; il échange ses 7 000 actions contre 9 333 actions CIMALIS (16,00 %) et 4 666 actions GAVARÈDE (12,73 %), plus 70 € de soultes, soit 910 000 €, exactement la valeur de ses droits. Il devient minoritaire dans deux sociétés contrôlées par la holding, sans accord entre associés. L'échange n'est pas imposé au titre de 2027, sauf à concurrence des soultes, qui ne dépassent pas 10 % du nominal des titres reçus [V CGI art. 150-0 B, al. 1 et 3, F02 § 2 quater].
- *Banque du parc acrobatique* : l'emprunt de 420 000 € est repris au passif de CIMALIS, qui en assure désormais le service ; elle traite désormais avec une société plus importante (capitaux propres de 3,46 M€ contre 1,96 M€ pour PEYRANCE), mais plus endettée et dont l'actif comprend un fonds commercial de 630 000 €.
- *Autres créanciers de PEYRANCE* : fournisseurs, organismes sociaux et administration voient leurs créances reprises au passif de la bénéficiaire de la branche à laquelle elles se rattachent (CIMALIS pour le parc, GAVARÈDE pour la base) ; la dette de 18 000 € envers GAVARÈDE s'éteint.
- *Administration fiscale* : les plus-values de la transmission (900 000 € sur l'apport à CIMALIS ; 390 000 € restés latents dans l'apport à GAVARÈDE) ne sont pas imposées chez PEYRANCE. Leur imposition est reportée chez les bénéficiaires, qui doivent respecter les engagements pris dans le traité [V CGI art. 210 A-3, F02 § 4]. CIMALIS réintègre 40 000 € par an pendant cinq ans, puis 8 000 € par an jusqu'à la quinzième année, et calcule les plus-values futures du terrain et du fonds commercial d'après leurs valeurs fiscales chez PEYRANCE. GAVARÈDE reprend les valeurs d'origine, les amortissements et les dérogatoires. La tolérance accordée au portefeuille de placements repose sur sa répartition proportionnelle entre les bénéficiaires (2.2). Les frais, 40 000 € au total, sont déductibles en 2027.

Grille de niveaux pour les enjeux : 0 (absence) ; 0,25 (enjeux généraux, non chiffrés) ; 0,5 (deux destinataires traités avec les chiffres du cas) ; 0,75 (trois destinataires) ; 1 (quatre destinataires, chiffrés).

Réponse acceptée, sans être attendue : mention de la solidarité des sociétés bénéficiaires envers les créanciers de la société scindée, dans la limite de l'actif net que chacune reçoit, sauf stipulation contraire du traité (les aspects juridiques ne sont pas à traiter).

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Durée des fonctions de la signataire ; mandat du cabinet | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Assurance et formation continue ; rôle de la H2A et de la CNCC | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.3 Cartes d'accès, visite privée et salle offertes | `3.1.c` Principes déontologiques | 2 |
| 3.4 Norme relative aux procédures analytiques | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilités envers la banque prêteuse | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Certification des comptes et audit contractuel de l'emploi d'un don | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Honoraires d'une fondation ; droit de communication | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Trésorerie et encaissements : risques et assertions | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures ; procédure analytique de substance sur la billetterie ; programme de travail | `3.2.d` Démarche d'audit | 3 |
| 3.10 Écriture, caractère significatif, réserve pour limitation, rapport | `3.2.e` Portée des opinions | 2 |
| 3.11 Architecture des ESRS et liste des thèmes | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Double matérialité ; matérialité financière et dépendances | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectifs de la vérification et assurance limitée | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur le processus et sur la fréquentation | `3.4.b` Démarche | 2 |
| 3.15 Avis de non-conformité sur les deux axes ; rapport | `3.4.c` Portée des avis | 2,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 La durée des fonctions de la signataire (1,5 pt)

**La règle (0,5 pt)** : pour les entités d'intérêt public, les personnes et entités visées par L. 612-1 et les associations de L. 612-4, dès lors qu'elles font appel à la générosité du public, ce qui est le cas de la fondation, qui relève de L. 612-1 et fait appel à la générosité du public (faits de l'annexe 3.1), le commissaire aux comptes personne physique et, dans une société de commissaires aux comptes, les personnes qui signent au nom de la société **ne peuvent certifier les comptes plus de six exercices consécutifs, dans la limite de sept années** ; elles ne peuvent **participer de nouveau** à la mission de contrôle légal des comptes de l'entité qu'à l'expiration d'un **délai de trois ans à compter de la date de clôture du sixième exercice qu'elles ont certifié** [V L. 821-34 I ; L. 821-25 al. 1].

**Objectif (0,25 pt)** : limiter le **risque de familiarité** qu'une longue relation entre la signataire et les dirigeants fait peser sur l'esprit critique et sur l'indépendance, en réalité et en apparence [S ; V code de déontologie art. 5 et 6].

**Réponse à M. FOURCADE (0,5 pt)**
- Mme DOUMÈNC a certifié les comptes de **2019 à 2024** : six exercices consécutifs, sur six années ; elle a atteint la limite.
- Le texte n'efface pas le décompte après une simple interruption : il impose un **délai de trois ans** courant à compter de la clôture du sixième exercice certifié, le 31/12/2024, soit **jusqu'au 31/12/2027**. Un seul exercice « laissé passer » (2025) ne suffit pas : le « compteur » n'est pas remis à zéro.
- Mme DOUMÈNC **ne peut ni signer les comptes de 2026, ni participer** à la mission sur ces comptes. Elle pourra revenir au plus tôt pour la mission sur les **comptes de 2028**, la mission sur les comptes de 2027 étant engagée pendant le délai [S, lecture du texte].
- Un **autre associé** doit signer les comptes de 2026 : M. LACAZE, sous réserve de la formation exigée de lui (question 3.2).

**Le mandat du cabinet (0,25 pt)** : la règle vise la **personne qui signe**, pas le cabinet. Le mandat renouvelé pour six exercices (2025 à 2030) n'est pas touché ; aucune durée maximale ne s'impose au cabinet, la limite de durée des mandats du cabinet étant propre aux entités d'intérêt public [V L. 821-44 al. 1 ; L. 821-45 ; F10 § 6].

**Réponses tolérées**
- La question ne demande pas l'exercice du retour : le refus pour 2026 et la fin du délai au 31/12/2027 suffisent pour 0,5 pt ; la lecture « comptes de 2028 » est [S]. Un retour pour la mission sur les comptes de 2027, justifié par des travaux de fin de mission postérieurs au délai, est accepté.

**Erreurs fréquentes**
- Admettre que l'interruption d'un exercice remet le décompte à zéro, ou décompter le délai à partir de la fin du mandat de 2019-2024 (`JUR-A05`).
- Conclure que le cabinet doit être remplacé (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-34 I, L. 821-25 al. 1 | Entités visées (dont L. 612-1), condition d'appel à la générosité du public ; six exercices consécutifs, sept années ; délai de trois ans ; signature dans une société de commissaires aux comptes | [V] (relus le 13/12/2026) ; portée de la condition d'appel à la générosité du public (pronom « elles ») et application à une interruption d'un exercice : [S] | F09 § 15, § 35, § 38 ; F10 § 6 |
| C. com. L. 821-44, L. 821-45 | Mandat de six exercices ; durée maximale réservée aux entités d'intérêt public | [V] | F09 § 3.5 ; F10 § 6 |

### 3.2 L'assurance et la formation continue (1,5 pt)

**L'assurance (0,5 pt)** : tout commissaire aux comptes inscrit sur la liste doit être couvert par une **assurance** qui garantit sa **responsabilité civile** envers l'entité et les tiers, dans les limites et conditions fixées par arrêté [V R. 821-85 ; L. 821-37]. L'obligation s'applique aux **sociétés de commissaires aux comptes**, sans préjudice de l'obligation des associés de s'assurer personnellement [V R. 821-109]. Les montants fixés par l'arrêté ne sont pas attendus.

**Réponse sur l'assurance (0,25 pt)** : le cabinet est **nécessairement assuré**, et M. SÉRÉNAC peut lui en demander l'attestation. Mais l'assurance couvre les conséquences dommageables des **fautes et négligences** du cabinet : elle **ne garantit ni les placements ni leur valeur**, qui restent sous la responsabilité de la fondation. La certification n'est pas une garantie de gestion [V L. 821-55 ; S].

**La formation continue et la situation de M. LACAZE (0,5 pt)**
- Les commissaires aux comptes inscrits doivent suivre une **formation professionnelle continue** qui entretient et perfectionne leurs connaissances [V L. 821-24 I].
- Toute personne inscrite qui **n'a pas exercé de mission de commissaire aux comptes pendant trois ans** et n'a pas respecté pendant cette période son obligation de formation doit suivre une **formation particulière avant d'accepter une mission de certification** [V L. 821-24 II].
- M. LACAZE est dans ce cas : il ne peut pas reprendre directement le dossier ; il doit d'abord suivre cette formation. Le cabinet ne lui confie la signature des comptes de 2026 qu'une fois la formation accomplie, et s'assure qu'il dispose des compétences et du temps nécessaires [V code de déontologie art. 7 ; S]. À défaut, un autre associé signe (question 3.1).

**Le rôle de la H2A et de la CNCC (0,25 pt)** : la **H2A** définit les orientations générales de la formation continue et veille au respect de cette obligation ; elle fixe le cadre et les orientations des **contrôles** de l'activité des commissaires aux comptes. Elle peut **déléguer à la CNCC** le suivi de la formation continue et les contrôles des commissaires aux comptes qui ne certifient pas d'entités d'intérêt public [V L. 820-1 I et II ; L. 820-14]. Le détail de l'organisation des instances n'est pas attendu.

**Réponses tolérées**
- La mention des sanctions de la H2A en cas de manquement à ces obligations, sans détail : acceptée dans la réponse sur le rôle des instances.

**Erreurs fréquentes**
- Présenter l'assurance comme une garantie des placements ou de l'opinion (`JUR-A01`).
- Détailler l'organisation des instances au lieu de répondre au trésorier (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. R. 821-85, R. 821-109, L. 821-37, L. 821-55 | Assurance obligatoire, société de commissaires aux comptes ; responsabilité couverte ; absence de garantie de gestion | [V] (relus le 13/12/2026) ; montants : non lus | F09 § 13, § 30, § 38 |
| C. com. L. 821-24 ; L. 820-1, L. 820-14 ; code de déontologie art. 7 | Formation continue et formation particulière ; H2A ; délégation à la CNCC ; compétence | [V] ; application : [S] | F09 § 3.1, § 30, § 38 ; F10 § 2.1 |

### 3.3 Les propositions de M. BAYLAC (2 pts)

**Les cartes d'accès, la visite privée et le dîner (0,75 pt)**
- Le commissaire aux comptes, la société de commissaires aux comptes, les membres de sa direction et les personnes qui participent à la mission **ne peuvent solliciter ni accepter de cadeaux**, pécuniaires ou non, **ni de faveurs** de l'entité certifiée, sauf si leur valeur n'excède pas un plafond fixé par arrêté [V code de déontologie art. 14]. La valeur des offres excède ce plafond (hypothèse de l'annexe 3.2).
- Six cartes d'accès annuelles pour quatre personnes (6 × 190 = 1 140 €) sont des **cadeaux** offerts aux membres de l'équipe ; la visite d'une salle fermée au public, suivie d'un dîner, est une **faveur** que la fondation n'accorde pas à ses visiteurs. Elles sont offertes pendant les travaux, par le directeur général, alors que l'équipe vérifie les encaissements qu'il supervise : un tiers objectif, raisonnable et informé pourrait douter de l'**impartialité** de l'équipe [V code de déontologie art. 4 et 5 ; A. 821-55 § 03, § 11].

**La salle de conférences (0,75 pt)**
- La mise à disposition gratuite d'une salle louée 1 400 € par jour (2 800 € pour deux jours) est une **faveur** accordée au cabinet lui-même [V code de déontologie art. 14].
- C'est aussi une **relation d'affaires qui n'est pas une opération courante conclue à des conditions habituelles de marché** : un **lien professionnel** entre l'entité certifiée et la société de commissaires aux comptes, que le code déclare **incompatible** avec la mission [V code de déontologie art. 34 I-II].

**La réponse du cabinet (0,5 pt)**
- **Refuser par écrit**, courtoisement, l'ensemble des offres, en rappelant les règles qui s'imposent au cabinet ; rappeler à l'équipe qu'aucune offre de l'entité ne peut être acceptée.
- **Documenter** au dossier les faits, l'analyse et la réponse [V A. 821-55 § 41-43].
- Si le cabinet souhaitait louer la salle, il ne pourrait le faire qu'au tarif et aux conditions offerts à tous les clients, après avoir analysé et documenté cette relation ; la solution la plus simple est d'organiser le séminaire ailleurs [S].
- Les offres refusées, l'indépendance n'est pas atteinte et la mission se poursuit normalement [S].

**Réponses tolérées**
- La qualification de la visite et du dîner comme « cadeaux » plutôt que « faveur » : points complets.

**Erreurs fréquentes**
- Réciter la liste des principes de comportement sans analyser les offres (`JUR-A05`).
- Admettre les cartes d'accès au motif de leur faible valeur, contrairement à l'hypothèse de l'énoncé, ou raisonner avec les règles de l'expert-comptable (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 14, 34 ; A. 821-55 § 03, § 11, § 41-43 | Impartialité ; indépendance ; cadeaux et faveurs ; lien professionnel ; documentation | [V] (art. 14 et 34 relus le 13/12/2026) ; plafond de l'art. 14 : [?], hypothèse de l'énoncé | F10 § 12, § 15, § 24, § 31 |

### 3.4 La norme relative aux procédures analytiques (1,5 pt)

**Identification et adoption (0,25 pt)** : norme d'exercice professionnel relative aux **procédures analytiques**. Comme les autres normes d'exercice professionnel, son projet est élaboré par une commission de normalisation placée auprès de la H2A, soumis pour avis à la CNCC, adopté par le collège de la H2A, puis **homologué par arrêté** du garde des sceaux [V L. 820-23 ; L. 821-11 I].

**Les moments de la mission (0,25 pt)** : le cabinet met **obligatoirement** en œuvre des procédures analytiques lors de la **prise de connaissance de l'entité et de l'évaluation du risque** (identification d'opérations ou d'événements inhabituels) (§ 06) et lors de la **revue de cohérence d'ensemble des comptes** en fin d'audit (§ 08) ; il **peut** les utiliser comme **procédures de substance** en réponse au risque au niveau des assertions (§ 07) [V NEP procédures analytiques § 06-08].

**Les conditions d'une procédure de substance sur la billetterie (0,5 pt)**
- Une procédure analytique de substance consiste à **déterminer un montant attendu** et un **écart jugé acceptable** entre ce montant et le montant enregistré (§ 05). Elle s'applique à un flux **significatif** (la billetterie représente 78,69 % des ressources) et convient lorsqu'elle est plus efficace, seule ou combinée, que les seuls tests de détail (§ 07) : c'est le cas pour des milliers de ventes de faible montant.
- La billetterie se prête à une **attente précise** : nombre de billets payants émis par catégorie, lus par le tourniquet, multiplié par des tarifs uniques sur l'année, sans réduction (annexe 3.4). La corrélation porte sur des données non comptables (§ 04).
- Ces données doivent être **fiables** : le cabinet vérifie leur exactitude et leur exhaustivité (rapprochement du logiciel de billetterie et du tourniquet, grille tarifaire) [V NEP caractère probant § 6 ; S].
- L'écart acceptable (15 000 €) est fixé avant la procédure, au regard du seuil de signification.

**L'écart supérieur à l'écart acceptable (0,5 pt)** : l'écart n'est **pas en soi une anomalie** ; le cabinet **détermine les procédures d'audit** qui permettent de l'élucider (§ 09) : demandes d'explication à la fondation, corroborées par des **tests de détail** (inspection des ventes en ligne de décembre et de leur date de visite, par exemple). S'il révèle un risque non identifié jusqu'alors, il apprécie la nécessité de compléter ses procédures (§ 10). Le calcul est fait à la question 3.9.

**Réponses tolérées**
- L'adoption résumée en « normes adoptées par la H2A et homologuées par arrêté » : points complets.

**Erreurs fréquentes**
- Citer un numéro de norme au lieu d'appliquer l'extrait, ou réciter l'extrait sans l'appliquer à la billetterie (`JUR-A05`).
- Conclure qu'un écart supérieur à l'écart acceptable est une anomalie à corriger (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 03-10 (A. 821-77) | Définitions ; moments ; procédures de substance ; écarts | [V] (texte relu le 13/12/2026, reproduit en annexe 3.3) | F11 § 18.1, § 26.1, § 43 |
| NEP caractère probant § 6 (A. 821-74) ; C. com. L. 820-23, L. 821-11 I | Fiabilité des informations produites par l'entité ; élaboration et homologation des normes | [V] | F11 § 3.2, § 26.2 |

### 3.5 La mise en cause annoncée par la Banque SOUBÉRAN (1,5 pt)

**Les conditions de la responsabilité civile (0,5 pt)** : les commissaires aux comptes sont responsables, envers l'entité **et envers les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de leur profession [V L. 821-37 al. 1]. Le tiers doit établir une **faute** (manquement aux diligences d'un professionnel normalement compétent, apprécié au regard des normes), un **préjudice** et un **lien de causalité** entre les deux [S]. Le commissaire aux comptes délivre une **assurance raisonnable**, non absolue : il n'est pas garant de l'absence de toute anomalie [V NEP principes § 08-09 ; L. 821-55].

**Application (0,75 pt)**
- La banque est un tiers qui a pu fonder sa décision de prêt sur les comptes certifiés de 2025 : elle peut, en principe, agir.
- **Faute** : aucune n'est établie. Les journaux perdus concernent le kiosque en **2026** ; ceux de 2025 ont été conservés et contrôlés ; les soldes de trésorerie au 31/12/2025 ont été **confirmés directement** par les établissements et les caisses comptées à la clôture ; le dossier est complet et aucune anomalie n'a été relevée depuis (annexe 3.2).
- **Préjudice** : aucun à ce stade : la fondation a payé toutes ses échéances et peut payer celles de 2027.
- **Lien de causalité** : il supposerait une anomalie dans les comptes de 2025 qui aurait déterminé le prêt et causé une perte.
- La menace n'est donc **pas fondée en l'état**. Le cabinet répond à la banque sans lui communiquer d'informations couvertes par le secret, et peut en informer son assureur [V L. 821-35 ; S].

**Responsabilités pénale et professionnelle (0,25 pt)** : la responsabilité **pénale** suppose une **infraction** prévue par un texte, intentionnelle, par exemple donner ou confirmer des **informations mensongères** sur la situation de l'entité ; elle est sanctionnée par l'amende et l'emprisonnement [V L. 821-9]. Rien de tel ici. La responsabilité **professionnelle** sanctionne un manquement aux conditions légales d'exercice, une négligence grave ou un fait contraire à la probité ou à l'honneur, par des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction temporaire, radiation, sanctions pécuniaires), indépendamment de tout préjudice [V L. 821-70 I ; L. 821-71].

**Réponses tolérées**
- La mention de la prescription de trois ans de l'action en responsabilité civile, sans développement : acceptée.

**Erreurs fréquentes**
- Considérer que la perte de journaux de caisse en 2026 engage la responsabilité du cabinet sur les comptes de 2025 (`JUR-A05`).
- Développer la procédure devant les juridictions ou la H2A (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-55, L. 821-35 ; NEP principes § 08-09 | Responsabilité envers les tiers ; assurance raisonnable ; secret | [V] (L. 821-37 relu le 13/12/2026) ; conditions de droit commun : [S] | F09 § 7.1, § 20, § 37 |
| C. com. L. 821-9 (première infraction), L. 821-70, L. 821-71 | Responsabilité pénale ; sanctions professionnelles | [V] | F09 § 7.2, § 7.3, § 37 |

### 3.6 La demande de la SAS ORLAVIGNE (1,5 pt)

**La certification des comptes (0,5 pt)** : mission **légale** par laquelle le commissaire aux comptes certifie que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine [V L. 821-53 ; L. 821-2 III]. L'opinion porte sur les comptes **pris dans leur ensemble**, avec une **assurance raisonnable** qu'ils ne comportent pas d'anomalies significatives (seuil de 45 000 €) [V NEP principes § 08]. Elle ne vérifie pas, dépense par dépense, l'emploi d'un don au regard d'une convention ; elle ne « garantit » donc pas à la SAS ORLAVIGNE l'emploi de son don.

**L'audit demandé (0,5 pt)** : un **audit contractuel** est une **prestation** (fourniture de services hors mission légale), exemple cité par la norme de déontologie [V L. 821-2 IV ; A. 821-55 § 08]. Il porte sur une **information définie** : ici l'état des dépenses du bâtiment d'accueil financées par le don, apprécié au regard de la convention de mécénat. Son objet, le niveau d'assurance, les destinataires et le rapport sont fixés par une **lettre de mission** préalable [V R. 821-195].

**Les conditions (0,5 pt)**
- La prestation doit être **demandée par la fondation**, entité certifiée, qui est prête à faire vérifier l'emploi du don : le cabinet ne peut travailler pour la SAS ORLAVIGNE ni lui communiquer des informations sur la fondation sans l'accord de celle-ci (secret professionnel) [V L. 821-35 ; code de déontologie art. 9]. La lettre de mission, signée avec la fondation, prévoit la remise du rapport à la SAS ORLAVIGNE.
- **Indépendance** : avant d'accepter, le cabinet vérifie qu'il peut réaliser la prestation de manière indépendante et impartiale et poursuivre sa mission de certification [V A. 821-55 § 15]. Le cabinet n'a pas établi l'état des dépenses (aucun **risque d'autorévision**) et n'a aucun lien avec la SAS ORLAVIGNE [V L. 821-28 IV].
- Honoraires en rapport avec les diligences, ni proportionnels ni conditionnels [V code de déontologie art. 12-13].

**Réponses tolérées**
- La réponse qui propose une attestation sur l'état des dépenses plutôt qu'un audit, si elle la situe parmi les prestations et pose les mêmes conditions : 0,25 pt sur 0,5 pour la partie « audit demandé ».

**Erreurs fréquentes**
- Affirmer que la certification garantit l'emploi de chaque ressource (`JUR-A01`).
- Accepter une mission confiée directement par le mécène sans évoquer le secret (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2, L. 821-53, R. 821-195 ; NEP principes § 08 ; A. 821-55 § 08, § 15 | Mission légale et prestation ; audit contractuel ; lettre de mission ; indépendance | [V] ; qualification de la demande : [S] | F11 § 1.1, § 1.2, § 13.2 ; F10 § 12 |
| C. com. L. 821-28 IV, L. 821-35 ; code de déontologie art. 9, 12, 13 | Autorévision ; secret ; honoraires | [V] | F10 § 5, § 7, § 12, § 24 |

### 3.7 Les honoraires et les documents demandés (1,5 pt)

**Les honoraires (0,75 pt)**
- Les honoraires du commissaire aux comptes sont à la charge de l'entité [V L. 821-66 I]. Le **barème** fixe un nombre d'heures selon le total du bilan augmenté des produits d'exploitation et financiers [V D. 821-188] : pour la fondation (8 350 000 € de bilan et environ 3 700 000 € de produits), la tranche serait bien de 100 à 200 heures.
- Mais le barème **ne s'applique pas aux associations et fondations** tenues ou qui décident d'avoir un commissaire aux comptes ; les honoraires sont alors **fixés d'un commun accord**, eu égard à l'importance effective du travail nécessaire [V R. 821-194 7° et dernier al.]. Un budget de 240 heures n'est donc pas « hors barème » : il se justifie par les travaux supplémentaires (changement de logiciel du kiosque, bâtiment d'accueil).
- En cas de **désaccord** sur la rémunération, le président de la **compagnie régionale**, saisi par écrit, s'efforce de concilier les parties dans un délai de trois mois [V R. 821-196]. Le désaccord ne suspend pas la mission légale ; les honoraires ne peuvent dépendre de l'opinion [V code de déontologie art. 13 ; S].

**Les documents (0,75 pt)**
- Le commissaire aux comptes opère à toute époque les vérifications qu'il juge opportunes et peut se faire communiquer **sur place toutes les pièces utiles** à sa mission, notamment les contrats, livres, documents comptables et **registres des procès-verbaux** [V L. 821-60]. Le secret professionnel ne peut lui être opposé, sauf par les auxiliaires de justice [V L. 821-61].
- Les **journaux de caisse** justifient les encaissements ; les **relevés de la plateforme** sont des pièces utiles, même non comptables, pour vérifier l'exhaustivité et la mesure des ventes en ligne ; les **procès-verbaux du conseil** renseignent sur les décisions (prêt, travaux, offre de fin d'année) : la fondation doit les communiquer.
- Le dirigeant qui ferait obstacle aux vérifications ou refuserait la communication commettrait le **délit d'obstacle** [V L. 821-6 3°] ; un refus persistant constituerait en outre une limitation des travaux, avec ses conséquences sur l'opinion [S].

**Réponses tolérées**
- La mention du droit à la convocation aux réunions d'arrêté des comptes : acceptée en complément.

**Erreurs fréquentes**
- Appliquer le barème à la fondation et proposer de réduire les heures (`JUR-A05`).
- Limiter le droit de communication aux documents comptables (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-66, D. 821-188, R. 821-194, R. 821-196 ; code de déontologie art. 13 | Barème ; exclusion des fondations ; commun accord ; conciliation ; honoraires non conditionnels | [V] (R. 821-194 et R. 821-196 relus le 13/12/2026) | F11 § 2, § 28, § 43 |
| C. com. L. 821-60, L. 821-61, L. 821-6 3° | Communication sur place ; secret inopposable ; délit d'obstacle | [V] | F11 § 2, § 13.3 |

### 3.8 Les risques de la trésorerie et des encaissements (2 pts)

**Risque inhérent (0,75 pt)**
- **Espèces** au guichet et au kiosque, manipulées par des **saisonniers** renouvelés chaque année, pendant un **pic d'activité estival** : risque de pertes, d'erreurs et de détournements.
- **Billets de navette non numérotés** : aucune séquence ne permet de contrôler l'exhaustivité des ventes.
- **Changement de logiciel** du kiosque en août 2026 et **perte des journaux** de juillet et d'août : le changement informatique est un facteur de risque inhérent [V NEP risques § 02].
- **Ventes en ligne** reversées nettes de commission : risque d'enregistrer le net plutôt que le brut.
- **Offre nouvelle** de billets vendus en décembre pour 2027 : risque de séparation des exercices.
- **Placements** importants (5 400 000 € de comptes à terme et de parts) : montants élevés mais opérations peu nombreuses et instruments simples ; risque d'évaluation des parts et de présentation des comptes à terme selon leur échéance.

**Risque lié au contrôle (0,5 pt)** : les procédures de la fondation comportent des points forts (billets numérotés et lus par le tourniquet, clôture quotidienne de la caisse du guichet avec ticket, comptage par la comptable) mais aussi des faiblesses : les espèces du kiosque sont montées par le chauffeur et **déposées avec celles du guichet** ; la **comptable seule** enregistre les encaissements, dépose les espèces, enregistre les reversements de la plateforme et établit les **rapprochements bancaires** (séparation des tâches insuffisante). Le risque lié au contrôle est **élevé pour les espèces**, plus faible pour les ventes en ligne et les placements [V NEP principes § 11 ; S].

**Assertions (0,5 pt)**
- Encaissements (flux) : **exhaustivité** et **réalité** des ventes en espèces ; **mesure** des ventes en ligne (brut et commission) ; **séparation des exercices** des billets vendus pour 2027.
- Soldes : **existence** des espèces, des comptes bancaires, des comptes à terme et des parts ; **droits et obligations** (comptes au nom de la fondation) ; **évaluation** des parts du fonds.
- Présentation : **présentation** du compte à terme à échéance de 2029 hors des disponibilités ; produits constatés d'avance.

**Incidence sur le risque de non-détection (0,25 pt)** : le risque d'anomalies significatives est **élevé** sur les encaissements en espèces et sur la séparation des exercices : le cabinet doit ramener le **risque de non-détection à un niveau faible**, en multipliant les procédures de substance et en élargissant ses sélections ; sur les placements, des confirmations directes suffisent [V NEP principes § 10-13].

**Réponses tolérées**
- L'assertion « réalité » des encaissements rattachée au risque de détournement par la suite (fraude) : acceptée si l'exhaustivité est aussi citée.

**Erreurs fréquentes**
- Confondre « réalité » (flux) et « existence » (soldes) (`JUR-A01`).
- Décrire l'organisation de la fondation sans en tirer l'évaluation du risque lié au contrôle (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 37-41 ; NEP caractère probant § 9 | Composantes du risque ; facteurs ; assertions | [V] ; application : [S] | F11 § 4.1, § 4.3 |

### 3.9 Les procédures d'audit (3 pts)

**La procédure analytique de substance sur la billetterie (1 pt)**

| Catégorie | Billets payants | Tarif | Attente |
|---|---:|---:|---:|
| Adultes | 120 000 | 19,00 | 2 280 000 |
| Enfants de 6 à 17 ans | 50 000 | 11,00 | 550 000 |
| Élèves en sortie scolaire | 16 000 | 6,80 | 108 800 |
| **Total** | **186 000** | | **2 938 800** |

Les 6 000 billets gratuits n'entrent pas dans l'attente.

| | Projet de comptes | Après correction |
|---|---:|---:|
| Billetterie comptabilisée | 3 004 000 | 2 940 000 |
| Attente | 2 938 800 | 2 938 800 |
| Écart | + 65 200 (2,22 %) | + 1 200 (0,04 %) |
| Rapport à l'écart acceptable (15 000) | 4,35 fois | 0,08 fois |
| Conclusion | écart à expliquer | écart acceptable |

- Sur le projet de comptes, l'écart dépasse l'écart acceptable : la billetterie comptabilisée excède de 65 200 € ce que justifient les entrées de 2026. Le cabinet l'élucide par des **tests de détail** : l'**inspection des ventes en ligne de décembre et de leur date de visite** fait apparaître 64 000 € de billets pour 2027 (séparation des exercices).
- Après correction, l'écart résiduel de 1 200 € est inférieur à l'écart acceptable : la procédure corrobore la **réalité**, l'**exhaustivité** et la **mesure** de la billetterie, à condition que les données de billetterie aient été testées (rapprochement du logiciel et du tourniquet, tarifs) [V NEP procédures analytiques § 05, § 07, § 09].

**Les autres procédures (1,5 pt)**

| Procédure | Assertion visée |
|---|---|
| **Comptage des caisses** à la clôture, en présence de l'équipe, rapproché du solde comptable et du ticket de clôture | Existence des espèces |
| **Rapprochements bancaires** au 31/12/2026 : contrôle des suspens et de leur dénouement en janvier 2027 | Existence et exhaustivité des soldes bancaires |
| Rapprochement, sur une sélection de jours, des **tickets de clôture** du guichet avec les dépôts d'espèces et les écritures | Exhaustivité et réalité des encaissements en espèces |
| **Rapprochement des reversements de la plateforme avec ses relevés** (ventes brutes, commission de 4 %, reversement net) | Exhaustivité et mesure des ventes en ligne ; classification de la commission |
| **Demandes de confirmation** directe à la Banque SOUBÉRAN (soldes, comptes à terme, échéances, pénalités, autres engagements) et à LAURIGNE Gestion (nombre de parts, valeur liquidative), maîtrisées par le cabinet | Existence ; droits et obligations ; présentation |
| **Inspection** des billets vendus en ligne en décembre 2026 avec une date de visite en 2027 et vérification du calcul du produit constaté d'avance | Séparation des exercices ; exhaustivité des produits constatés d'avance |
| **Vérification de l'évaluation** des parts : valeur liquidative confirmée (2 431 000 €) supérieure au coût (2 400 000 €), donc aucune dépréciation ; plus-value latente de 31 000 € non comptabilisée, conformément à la méthode de la fondation | Évaluation |
| **Inspection des contrats** des comptes à terme et contrôle de leur classement (échéance de 2029 et pénalité : immobilisations financières) | Présentation |
| Ventes du kiosque : rapprochement des ventes par carte (36 000 €) avec les relevés de la banque ; pour les espèces, comparaison avec les autres mois et avec la fréquentation, qui ne peut remplacer les journaux perdus | Réalité et exhaustivité (limitation, question 3.10) |

[V NEP caractère probant § 10 ; NEP confirmation ; S pour la sélection].

**Le programme de travail (0,5 pt)** : il définit la **nature et l'étendue des diligences** du cycle et le **nombre d'heures** qui leur est affecté [V NEP planification § 11 ; D. 821-187] ; en pratique, il relie chaque procédure au risque et à l'assertion visés, désigne le membre de l'équipe et le calendrier (comptage au 31/12, confirmations en janvier) [S]. Il est **modifié** au vu des éléments collectés (perte des journaux du kiosque, écart sur la billetterie), et les modifications et leurs raisons sont consignées [V NEP planification § 12-13].

**Réponses tolérées**
- Une attente calculée à partir du tarif moyen (186 000 × 15,80 €), si ce tarif est justifié par la composition des entrées : points complets.
- Le comptage des caisses présenté comme une inspection d'actifs : accepté.

**Erreurs fréquentes**
- Inclure les billets gratuits dans l'attente, ou comparer l'attente au total des ressources (`JUR-A06`).
- Proposer des procédures sans les rattacher aux assertions et aux risques identifiés (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 05-09 ; NEP caractère probant § 6, § 10 ; NEP confirmation | Attente et écart ; fiabilité des données ; techniques ; confirmations | [V] ; choix des procédures : [S] | F11 § 6.2, § 6.3, § 18.1, § 26.1, § 43 |
| NEP planification § 11-13 ; D. 821-187 | Programme de travail et sa modification | [V] | F11 § 7, § 39 |

### 3.10 L'écriture, le caractère significatif et l'opinion (2 pts)

**L'écriture de correction au 31/12/2026 (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 706 | Prestations de services | 64 000 | |
| | 487 | Produits constatés d'avance | | 64 000 |

Libellé : billets vendus en ligne en décembre 2026 pour des visites de 2027, reportés à l'exercice suivant (écriture X1, équilibrée à 64 000 €). Le produit sera repris en 2027 par une écriture inverse (règle de l'annexe 3.4 ; PCG art. 1214-48).

**Le caractère significatif (0,5 pt)**
- **Point 1** : 64 000 € = **1,42 fois** le seuil de signification : anomalie significative, mais **corrigée** ; elle est sans incidence sur l'opinion [V NEP anomalies § 14].
- **Point 2** : 96 000 € de ventes en espèces non vérifiables = **2,13 fois** le seuil, sans autre procédure possible : **limitation significative** de l'étendue des travaux. Elle reste **circonscrite** : un seul poste (la navette), deux mois, des ventes en espèces seulement, un montant connu ; elle représente 2,57 % des ressources, et les autres postes ont été vérifiés sans remarque.

**L'opinion (0,75 pt)** : le cabinet n'a pas pu mettre en œuvre toutes les procédures nécessaires, mais les incidences de cette limitation sont **clairement circonscrites** et une réserve qui la décrit suffit à l'utilisateur pour fonder son jugement : **certification avec réserve pour limitation** [V NEP rapport § 11].
- Pas de **certification sans réserve** : une limitation significative empêche d'obtenir une assurance raisonnable sur les comptes pris dans leur ensemble [V NEP rapport § 08].
- Pas d'**impossibilité de certifier** : elle suppose une limitation dont les incidences ne peuvent être circonscrites (par exemple si les journaux de toutes les caisses de l'année avaient été perdus), ou des incertitudes multiples [V NEP rapport § 14].

**Les parties du rapport (0,25 pt)** : la partie **« Opinion »** certifie les comptes « sous la réserve décrite » dans la partie suivante ; la partie **« Fondement de l'opinion »** expose le motif de la réserve (journaux du kiosque de juillet et d'août perdus, 96 000 € de ventes en espèces non vérifiés, aucune autre procédure possible) ; la **justification des appréciations** suit. Le rapport est destiné au conseil d'administration, qui statue sur les comptes ; le motif de la réserve lui est communiqué au préalable [V NEP rapport § 06, § 15, § 18 ; R. 821-180].

**Réponses tolérées**
- La billetterie enregistrée dans une subdivision du compte 706 ou au compte 708 (produits des activités annexes), si le candidat le justifie : points complets pour l'écriture.

**Erreurs fréquentes**
- Retenir une réserve pour désaccord alors que la fondation a corrigé le point 1 et que le point 2 est une limitation (`JUR-A02`).
- Retenir une impossibilité de certifier sans discuter le caractère circonscrit (`JUR-A02`).
- Écriture sans libellé ou sans numéro de compte, ou non équilibrée (`JUR-F03`, `JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Liste des comptes du PCG 2026 ; PCG art. 1214-48 | Comptes 706, 487 ; produits constatés d'avance | [V] | F11 § 18.2, § 39 |
| NEP anomalies § 14 ; NEP rapport § 06, § 08, § 11, § 14, § 15, § 18 ; R. 821-180 | Caractère significatif ; réserve pour limitation ; impossibilité ; parties du rapport | [V] ; qualification : [S] | F11 § 8, § 14.1, § 43 |

---

### Partie B – Durabilité (12 points)

### 3.11 L'architecture des ESRS et la liste des thèmes (2,5 pts)

**L'architecture générale (0,75 pt)** : les ESRS comprennent des **normes transversales** et des **normes thématiques** [V ESRS 1 (2026) § 8-10].
- **ESRS 1** « Exigences générales » fixe les règles de l'analyse de double matérialité et de la préparation de l'état ; **ESRS 2** « Informations générales à publier » s'applique **toujours** et prévoit les informations communes à tous les thèmes, dans les domaines de la gouvernance, de la stratégie, de la gestion des impacts, risques et opportunités, et des indicateurs et cibles [V ESRS 1 (2026) § 5, § 8-9, § 29].
- Les normes thématiques couvrent l'**environnement**, le **social** et la **gouvernance** (conduite des affaires) ; elles ne s'appliquent qu'aux thèmes **matériels**. Un thème matériel non couvert donne lieu à des **informations spécifiques** à l'entité [V ESRS 1 (2026) § 10-11].

**La liste des thèmes (0,75 pt)** : ESRS 1 propose une **liste des thèmes et sous-thèmes** couverts par les normes thématiques, comme **contribution à l'évaluation de la double matérialité**. Ce sont des **orientations non contraignantes** : l'entreprise se fonde sur **sa propre situation** et prend en considération, si nécessaire, des thèmes que la liste ne couvre pas [V ESRS 1 (2026) appendice A]. Elle comprend notamment le changement climatique, la pollution, l'eau, la biodiversité et les écosystèmes, l'économie circulaire, le personnel de l'entreprise et les travailleurs de la chaîne de valeur, les communautés affectées, les consommateurs et utilisateurs finaux, et la conduite des affaires.

**Réponse à M. BAYLAC et thèmes à examiner (1 pt)**
- Les thèmes publiés résultent de l'**analyse de double matérialité**, pas de la forme juridique : rien ne réserve les normes sociales ou de gouvernance aux sociétés. L'absence d'actionnaires est indifférente : les utilisateurs de l'état comprennent les **prêteurs** (la Banque SOUBÉRAN), les partenaires (mécènes, commune), les partenaires sociaux et la société civile [V ESRS 1 (2026) § 4]. ESRS 2 s'applique quel que soit le résultat de l'analyse.
- **Personnel de l'entreprise** : conditions de travail et **santé et sécurité** des salariés, notamment des quarante saisonniers qui guident dans une cavité humide et glissante (deux guides blessés en 2026).
- **Consommateurs et utilisateurs finaux** (les visiteurs) : **sécurité** des visiteurs (320 marches, malaise de 2026, règles d'évacuation anciennes), **protection des enfants** (16 000 entrées scolaires).
- **Conduite des affaires** : culture et prévention de la corruption, relations avec des fournisseurs qui sont aussi donateurs, gouvernance d'un conseil bénévole et d'un directeur salarié.
- Environnement : au-delà de la conservation de la cavité, l'eau (infiltrations) et la biodiversité (chauves-souris), voire la pollution et l'énergie (navette) ; les **communautés affectées** (commune, éleveurs) peuvent aussi être examinées.
- La fondation **examine** ces thèmes et ne publie que ceux qui se révèlent matériels ; l'état ne peut se limiter d'office à l'environnement.

**Réponses tolérées**
- La citation des normes thématiques par leur intitulé avec leur sigle : acceptée, sans qu'aucun détail de leur contenu soit attendu.
- Les termes des ESRS de 2023 (« effectifs de l'entreprise », « double importance ») : acceptés.

**Erreurs fréquentes**
- Présenter la liste des thèmes comme une liste obligatoire de normes à appliquer (`JUR-A01`).
- Répondre sans examiner la situation de la fondation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 4, § 5, § 8-11, § 29, appendice A | Utilisateurs ; domaines ; normes transversales et thématiques ; informations spécifiques ; liste des thèmes | [V] (relus le 13/12/2026) ; application : [S] | F12 § 3, § 5, § 24, § 38 |

### 3.12 La double matérialité et la note de méthode (2,5 pts)

**Les deux dimensions et le critère (0,75 pt)** : la double matérialité comporte la **matérialité d'impact** (impacts positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement, liés à ses activités et à sa chaîne de valeur, appréciés selon leur gravité et leur probabilité) et la **matérialité financière**, l'entreprise devant tenir compte de leurs **interactions** [V ESRS 1 (2026) § 35, § 39-40]. Un thème est matériel s'il répond aux critères de l'une, de l'autre **« ou aux deux à la fois »** [V ESRS 1 (2023) § 28] ; un impact peut devenir matériel sur le plan financier [V ESRS 1 (2026) § 35]. Le point de départ est en général l'évaluation des impacts, mais l'entreprise doit aussi évaluer les risques et opportunités qui ne sont pas liés à ses impacts [V § 36].

**La matérialité financière et les dépendances (0,75 pt)** : un thème est matériel sur le plan financier s'il a, ou si l'on peut raisonnablement s'attendre à ce qu'il ait, une influence matérielle sur le **développement**, la **situation financière**, les **performances**, les **flux de trésorerie**, l'**accès au financement** ou le **coût du capital**, à court, moyen ou long terme [V ESRS 1 (2026) § 47]. Les risques et opportunités découlent des impacts, des **dépendances à l'égard de ressources naturelles, humaines et sociales** et d'autres facteurs [V § 48] ; les dépendances sont des sources d'effets financiers indépendamment des impacts de l'entreprise [V § 49]. La matérialité s'apprécie selon la **probabilité** et l'**ampleur potentielle** des effets [V § 50].

**Appréciation de la note de méthode (1 pt)**
- L'analyse d'impact est engagée (gaz carbonique, chauves-souris, eaux d'infiltration, santé et sécurité, saisonniers), mais **écarter « par principe » la matérialité financière méconnaît les ESRS** : la double matérialité a deux dimensions et les utilisateurs de l'état ne sont pas que des actionnaires (prêteurs, mécènes) [V ESRS 1 (2026) § 4, § 35].
- La fondation **dépend de l'état de conservation de la cavité**, ressource naturelle : la billetterie, la navette et la boutique, liées à la fréquentation, représentent **93,95 %** des ressources (3 510 000 / 3 736 000).
- Le dépassement du seuil d'alerte de gaz carbonique a conduit le comité scientifique à recommander d'étudier une **jauge** en juillet et en août (55 % des entrées) : une limitation des visites réduirait les ressources, la capacité de rembourser un prêt sur quinze ans et l'accès au financement (banque, mécènes). L'**impact** des visiteurs sur la cavité devient ainsi un **risque financier** (interaction des deux dimensions), probable et d'ampleur importante.
- La dépendance aux **saisonniers** (ressource humaine) relève de la même analyse.
- La note doit être reprise : chaque thème doit être évalué dans les deux dimensions, avec des critères et des seuils.

**Réponses tolérées**
- Une réponse fondée sur la seule version de 2026 (« un impact peut être matériel exclusivement en termes d'impact ») qui en déduit qu'un thème est matériel dès qu'une dimension l'est : points complets pour le critère.

**Erreurs fréquentes**
- Approuver la note au motif que la mission de la fondation est la conservation (`JUR-A05`).
- Confondre la matérialité financière avec l'intérêt des actionnaires ou avec le seuil de signification de l'audit des comptes (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 4, § 35-36, § 39-40, § 47-50 ; ESRS 1 (2023) § 28 | Deux dimensions ; critère ; matérialité financière ; dépendances | [V] (2026 relu le 13/12/2026 ; 2023 d'après F12) ; application : [S] | F12 § 6.1, § 6.2, § 15, § 38 |

### 3.13 Les objectifs de la vérification et l'assurance limitée (2,5 pts)

**Objectifs de la vérification du processus (1 pt)** : le cabinet vérifie que la fondation a **défini, mis en œuvre et décrit** dans son état un processus d'identification et d'évaluation des impacts, risques et opportunités conforme aux ESRS, qui comprend [V LD 2026 § 7, § 7.1] :
- la compréhension du contexte (activités, relations d'affaires) et l'identification des **parties prenantes**, affectées et utilisatrices de l'état ;
- l'évaluation de la **matérialité d'impact** (gravité, probabilité, seuils) ;
- l'évaluation de la **matérialité financière** (risques et opportunités, dépendances, probabilité et ampleur des effets, horizons de temps, seuils) ;
- la **documentation** de l'analyse et sa **description** fidèle dans l'état.
Il ne refait pas l'analyse : il apprécie si la démarche prévue par les ESRS a été suivie.

**Objectifs de la vérification des informations (0,5 pt)** : le cabinet vérifie la **conformité aux ESRS** des informations publiées : base de préparation, présence des informations requises pour les thèmes matériels, présentation, exactitude des informations vérifiées spécifiquement (celles qui présentent un risque important de non-conformité ou suscitent de fortes attentes des utilisateurs), cohérence avec les états financiers [V LD 2026 § 2, § 8, § 11].

**L'assurance limitée (0,5 pt)** : les vérifications sont **moins étendues** en nature, en étendue et en durée que celles d'une assurance raisonnable ; la conclusion est exprimée sous une **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… »), alors que l'opinion sur les comptes, fondée sur une assurance raisonnable, est exprimée sous une forme positive [V LD 2026, niveau d'assurance].

**Les axes qui n'entrent pas dans la vérification (0,5 pt)** : la certification légale comporte aussi la vérification de la **consultation du comité social et économique** (dans l'axe du processus), un axe relatif aux exigences de publication de la **taxonomie** et, à terme, un axe relatif au **balisage** [V L. 821-54 II ; LD 2026 § 2]. La fondation, qui publie volontairement, n'est pas tenue de consulter son comité social et économique et ne s'y est pas engagée ; elle ne publie rien au titre de la taxonomie ; aucune règle de balisage n'est applicable : la lettre de mission les exclut et le cabinet n'émet un avis que sur le processus et sur les informations (annexe 3.6) [V F12 § 11 ; S].

**Réponses tolérées**
- La présentation des quatre axes de la certification légale, suivie de la limitation de la mission aux deux premiers : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une garantie de l'exactitude de toutes les informations (`JUR-A01`).
- Inclure la consultation du comité social et économique dans l'avis du cabinet (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, § 7, § 7.1, § 8, § 11, niveau d'assurance ; C. com. L. 821-54 II | Axes ; vérification du processus et des informations ; assurance limitée | [V] ; application à une publication volontaire : [S] | F13 § 2, § 3, § 8, § 19 ; F12 § 11 |

### 3.14 Les procédures sur le processus et sur la fréquentation (2 pts)

**Sur le processus (1 pt)**

| Procédure | Objectif |
|---|---|
| **Lecture de la note de méthode** et comparaison avec les étapes prévues par les ESRS | Vérifier que les deux dimensions, les critères et les seuils sont définis |
| **Entretiens** avec la responsable scientifique, le directeur général et des administrateurs | Comprendre la démarche, les jugements et la manière dont les risques ont été écartés |
| **Inspection des procès-verbaux du comité scientifique** (recommandation d'une jauge du 06/10/2026) | Identifier des risques et dépendances que l'analyse aurait dû évaluer |
| **Inspection du registre des mesures de gaz carbonique** et du protocole de suivi (seuil d'alerte) | Vérifier les données sur lesquelles reposent l'évaluation des impacts et le risque de limitation |
| Revue de la **liste des parties prenantes** consultées (comité, commune, association) et de leurs contributions | Apprécier si les parties prenantes affectées (salariés, visiteurs) et les utilisateurs ont été pris en compte |
| Rapprochement avec la **connaissance acquise dans l'audit des comptes** (structure des ressources, prêt, mécénat) | Cohérence de l'analyse avec la situation financière de la fondation |

[V LD 2026 § 3.2, § 7.1 ; S].

**Sur la fréquentation publiée (1 pt)**
- Lecture de la **méthode publiée** (billets émis pour des visites de l'année, payants ou gratuits, lus par le tourniquet) : définition claire, conforme à la mesure retenue.
- **Rapprochement** : billets payants 120 000 + 50 000 + 16 000 = **186 000**, plus **6 000** billets gratuits = **192 000** entrées, égal au chiffre publié et aux 192 000 billets lus par le tourniquet.
- **Cohérence avec les comptes** : les 186 000 billets payants, valorisés aux tarifs de 2026, donnent l'attente de 2 938 800 €, corroborée par la billetterie corrigée (2 940 000 €, écart de 1 200 €) ; les billets vendus pour 2027 sont exclus de la fréquentation comme de la billetterie de 2026.
- Utilisation des **travaux de l'audit des comptes** sur le logiciel de billetterie (même cabinet) [V LD 2026 § 3.2, § 11].
- Conclusion : la fréquentation publiée n'appelle pas de remarque ; le cabinet **contrôle** l'information, il ne la produit pas.

**Réponses tolérées**
- Des procédures analytiques par mois sur la fréquentation (comparaison avec 2025 ou avec la billetterie mensuelle) : acceptées.

**Erreurs fréquentes**
- Proposer de calculer l'information à la place de la fondation (`JUR-A05`).
- Ajouter les passagers de la navette ou les billets vendus pour 2027 à la fréquentation (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 7.1, § 8, § 11 | Procédures sur le processus ; informations vérifiées spécifiquement ; échanges avec l'audit des comptes | [V] ; choix des procédures : [S] | F13 § 3, § 8, § 10, § 14, § 19 |

### 3.15 La conclusion du cabinet (2,5 pts)

**Analyse (1 pt)**
- **Erreur non corrigée** : la note de méthode écarte la matérialité financière **par principe** ; aucun thème n'a été évalué sur le plan financier. C'est une **erreur de méthode** qui touche **potentiellement tous les enjeux**, pas une erreur isolée.
- Elle conduit à **omettre** un risque matériel (limitation des visites, dépendance à l'état de la cavité) et à publier une **affirmation contraire** aux faits (« aucun enjeu financier n'est matériel ») : l'information n'est ni complète ni neutre [V ESRS 1 (2026) appendice B, QC5-QC7].
- Ses incidences **ne sont pas circonscrites** : on ignore quels thèmes et quelles informations une analyse complète aurait retenus ; une réserve ne suffirait pas à l'utilisateur. Les données exactes (fréquentation, mesures de gaz carbonique) ne compensent pas l'erreur de méthode.

**Conclusion (0,75 pt)** : **avis de non-conformité, motivé**, sur le **processus** (« nous estimons que le processus mis en œuvre par la fondation n'est pas conforme aux ESRS ») et **avis de non-conformité, motivé**, sur les **informations** publiées [V LD 2026 § 17 ; F13 § 4.2-4.3, § 9, § 13].

**Comparaison avec une réserve (0,5 pt)** : un **avis de conformité assorti d'une réserve motivée** conviendrait à une erreur **circonscrite**, par exemple l'omission de l'évaluation financière d'un seul thème identifié alors que la méthode couvre les deux dimensions, ou une donnée publiée erronée et chiffrée. Ici, l'erreur porte sur la méthode elle-même et la direction refuse de la corriger.

**Ce que mentionne le rapport (0,25 pt)** : destiné au conseil d'administration et publié avec l'état, le rapport comprend une partie introductive (informations couvertes, publication volontaire selon les ESRS, assurance limitée, limites de la mission), puis **une partie par axe vérifié** : nature des vérifications, **conclusion** et ses **motifs** (exclusion par principe de la matérialité financière, omission du risque de limitation des visites et de la dépendance à la cavité, affirmation erronée). Aucune observation n'est possible avec un avis de non-conformité. Il est daté et signé par l'associé inscrit [V LD 2026 § 17 ; F13 § 4.1, § 4.4].

**Réponses tolérées**
- Un avis de conformité assorti d'une réserve motivée sur les informations, si le candidat circonscrit l'erreur au seul risque de limitation des visites et retient la non-conformité du processus : 0,5 pt sur 1,75 pour l'analyse et la conclusion.

**Erreurs fréquentes**
- Retenir un avis de conformité au motif que les données publiées sont exactes (`JUR-A02`).
- Retenir une impossibilité d'émettre un avis, alors qu'il n'y a aucune limitation des travaux (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 7.1.3, § 17 ; ESRS 1 (2026) § 35, § 47-49, appendice B | Avis par axe ; non-conformité ; représentation fidèle | [V] ; qualification : [S] | F13 § 4, § 9, § 13, § 19 ; F12 § 6.2 |
