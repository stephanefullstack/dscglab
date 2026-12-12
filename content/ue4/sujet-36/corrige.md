# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 36

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 12/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.11 | `exercices/ex103_consolidation_anc_euronext_growth_detention_directe_indirecte_couts_emprunt_cours_historique_secteurs` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex104_fusion_renonciation_filiale_75_valeur_comptable_boni_decompose_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex105_audit_impots_taxes_sas_parts_egales_secret_estimations_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider, référentiel, transfert sur un marché réglementé | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.2 Caractéristiques qualitatives auxiliaires et contrainte du coût | `2.1.a` Cadre conceptuel de l'IASB | 1,5 |
| 1.3 Périmètre, pourcentages, entité de l'actionnaire familial | `2.1.c` Périmètre de consolidation | 2 |
| 1.4 Intégration globale et approche directe d'AMORTÉLIA | `2.1.d` Conséquences des méthodes de consolidation | 1,5 |
| 1.5 Processus et comptes réciproques non concordants | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.6 a Usine d'AMORTÉLIA : actif éligible, intérêts incorporables | `2.2.c` Retraitements d'homogénéisation (coûts d'emprunt) | 2 |
| 1.6 b Incidences, écritures, part des minoritaires | `2.2.c` Retraitements d'homogénéisation (coûts d'emprunt) | 3 |
| 1.7 a Monnaie de fonctionnement et méthode de conversion | `2.2.e` Conversion des comptes établis en devises | 1,5 |
| 1.7 b Conversion au cours historique, écart de conversion | `2.2.e` Conversion des comptes établis en devises | 3,5 |
| 1.8 a Compte courant et dépréciation intragroupe | `2.2.f` Comptes réciproques et résultats internes | 2,5 |
| 1.8 b Opérations avec VOLTIGANE CZ, dividende | `2.2.f` Comptes réciproques et résultats internes | 1,5 |
| 1.9 a Coût d'acquisition, actif net évalué, écart d'acquisition | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.9 b Écart d'acquisition non amorti | `2.2.g` Écarts d'évaluation et d'acquisition | 1 |
| 1.9 c Suivi des écarts d'évaluation et écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.10 a Partage de SKAROVAL | `2.2.h` Partage des capitaux propres | 3,5 |
| 1.10 b Partage d'AMORTÉLIA | `2.2.h` Partage des capitaux propres | 3,5 |
| 1.10 c Partage de VOLTIGANE CZ | `2.2.h` Partage des capitaux propres | 1 |
| 1.10 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 a Information sectorielle exigée et tableaux | `2.3.a` Documents de synthèse consolidés | 3,5 |
| 1.11 b Concordance et effet d'IFRS 8 | `2.3.a` Documents de synthèse consolidés | 1,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `ECV` = écart de conversion de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `ECV_G` = écarts de conversion, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA` = écart d'acquisition ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.SKAROVAL` : réserves de SKAROVAL ; `261.SKAROVAL` : titres détenus par SKAROVAL). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Obligation de consolider, référentiel et transfert (2,5 pts)

- **Obligation de consolider (0,75).** Les sociétés commerciales établissent et publient des comptes consolidés dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. VOLTIGANE détient la majorité des droits de vote de SKAROVAL (70 %) et de VOLTIGANE CZ (100 %), et celle d'AMORTÉLIA avec SKAROVAL (question 1.3) : elle les contrôle de manière exclusive [V L. 233-16 II 1°]. Aucune exemption ne joue :
  - VOLTIGANE n'est contrôlée par aucune entreprise qui l'inclurait dans ses comptes consolidés (la famille fondatrice détient ses actions directement) [V L. 233-17 1°] ;
  - l'ensemble est un **grand groupe** : il dépasse à la clôture de deux exercices consécutifs au moins deux des trois seuils de 30 M€ de total du bilan, 60 M€ de chiffre d'affaires net et 250 salariés [V L. 230-2 3° ; D. 230-2 2° et dernier alinéa ; F03 § 1.1] ; il les dépasse même tous les trois au 31/12/2025 (94,6 M€ ; 109,4 M€ ; 534) et au 31/12/2026 (101,2 M€ ; 118 M€ ; 560) [L. 233-17 2°] ; aucune société de l'ensemble n'appartient aux catégories (établissements de crédit, assurances, entités dont les titres sont admis sur un marché réglementé…) pour lesquelles cette exemption est refusée [V L. 233-17 2° ; F03 § 1.1 ; annexe 1.2].

  VOLTIGANE est donc tenue d'établir des comptes consolidés.
- **Référentiel actuel (1).** Les IFRS adoptées par l'Union européenne ne sont obligatoires, pour les comptes consolidés, que pour les sociétés dont les titres sont admis à la négociation sur un **marché réglementé** d'un État membre à la date de clôture [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2 et § 24.1]. Euronext Growth est un système multilatéral de négociation, **pas un marché réglementé** (annexe 1.2) : la cotation sur ce marché n'impose pas les IFRS. Le groupe peut établir ses comptes consolidés selon le règlement ANC n° 2020-01 ou, sur option, selon les IFRS adoptées [V L. 233-24 ; F03 § 1.2]. Il a retenu le règlement ANC (annexe 1.3) : il n'a commis aucune irrégularité. Réponse à Mme VERCHÈRE : **non**, le groupe n'aurait pas dû passer aux IFRS ; il aurait pu le faire, et il peut encore le faire volontairement.
- **Transfert sur Euronext Paris (0,75).** Les actions seraient admises sur un marché réglementé en octobre 2028 : à la clôture du 31/12/2028, elles le seront, et les **comptes consolidés de l'exercice 2028** devront être établis selon les IFRS adoptées [V art. 4 ; F03 § 24.1]. Ceux de 2027, clos avant l'admission, peuvent rester en règlement ANC. Mais les comptes de 2028 présenteront des **informations comparatives de 2027 établies selon les mêmes normes** [S F03 § 24.1] : la direction financière doit préparer dès 2027 des données en IFRS (y compris la situation d'ouverture du comparatif), donc engager le projet dès les travaux de 2027. L'obligation ne vise que les comptes consolidés : les comptes individuels restent établis selon le plan comptable général [S F03 § 24.1].

**Réponses tolérées** : une analyse qui ne retient que deux seuils dépassés ; le constat que l'exclusion de l'exemption propre aux sociétés cotées sur un marché réglementé ne s'applique pas, sans incidence ici puisque l'ensemble est un grand groupe.

**Erreurs fréquentes** : confondre « coté » et « admis sur un marché réglementé » (conclure aux IFRS obligatoires depuis 2021) ; faire jouer l'obligation dès l'exercice de la demande d'admission (2027) ou seulement à partir de 2029 ; oublier les comparatifs (`JUR-F06`).

**Références** : C. com. L. 230-2, L. 233-16, L. 233-17, L. 233-24, D. 230-2 [V] ; règlement (CE) n° 1606/2002, art. 4 [V] ; F03 § 1.1, § 1.2, § 24.1.

---

### 1.2 Caractéristiques qualitatives auxiliaires (1,5 pt)

- **Présentation et rôle (0,5).** Pour être utile, l'information financière doit être **pertinente** et donner une **image fidèle** de ce qu'elle prétend représenter : ce sont les caractéristiques fondamentales. Quatre caractéristiques **auxiliaires** en **améliorent l'utilité** : la **comparabilité**, la **vérifiabilité**, la **rapidité** et la **compréhensibilité** ; elles **ne peuvent pas rendre utile une information qui ne l'est pas** [V Project Summary du cadre de 2018, p. 6 ; F03 § 17]. Contenu usuel [S F03 § 17] : la comparabilité permet d'identifier les similitudes et les différences entre entités et d'une période à l'autre (elle n'est pas l'uniformité) ; la vérifiabilité signifie que des observateurs compétents et indépendants pourraient s'accorder sur le fait qu'une description donne une image fidèle ; la rapidité consiste à mettre l'information à la disposition des décideurs à temps pour influer sur leurs décisions ; la compréhensibilité résulte d'un classement et d'une présentation clairs et concis, pour des utilisateurs qui ont une connaissance raisonnable des affaires.
- **Contrainte du coût (0,25).** L'avantage de l'information doit justifier le coût de sa production et de son utilisation [V p. 6 ; F03 § 17]. Le passage aux IFRS a un coût (double jeu de données en 2027, formation, systèmes) qu'un groupe de taille moyenne doit mettre en regard de l'avantage pour les investisseurs.
- **Application à la comparabilité (0,25).** Les fonds ont raison : des comptes en IFRS rendraient le groupe plus comparable à ses concurrents européens cotés. Mais la comparabilité vaut aussi dans le temps : un changement de référentiel rompt la série ANC, ce que corrigent les comparatifs retraités.
- **Application à la rapidité (0,25).** La date de publication ne dépend pas du référentiel mais du processus de clôture (remontée des liasses, rapprochement des réciproques, question 1.5) ; les premiers exercices en IFRS risquent même de l'allonger. Le passage aux IFRS ne réglerait pas cette difficulté.
- **Vérifiabilité et compréhensibilité (0,25).** Une information plus détaillée (notes IFRS, information sectorielle selon l'approche de la direction) peut améliorer la compréhension des investisseurs habitués aux IFRS ; elle reste vérifiable si les estimations sont documentées. Aucune de ces caractéristiques ne remplace la pertinence et l'image fidèle des comptes ANC actuels.

**Erreurs fréquentes** : ranger la pertinence ou l'image fidèle parmi les caractéristiques auxiliaires ; présenter la prudence comme une caractéristique ; conclure que le référentiel détermine la date de publication.

**Références** : IFRS Foundation, *Conceptual Framework — Project Summary* (mars 2018), p. 6 [V pour ce qu'il énonce] ; F03 § 7.2 et § 17 (contenu détaillé [S]).

---

### 1.3 Périmètre (2 pts)

Les droits de vote des entités contrôlées de manière exclusive s'additionnent à ceux de la consolidante pour le pourcentage de contrôle, sans multiplication [V ANC 2020-01, art. 211-6, p. 14 ; F03 § 4.1] ; le pourcentage d'intérêt est la somme, sur chaque chaîne, des produits des pourcentages de capital [S F03 § 4.1 ; corrigé du sujet zéro]. La majorité des droits de vote donne le contrôle exclusif [V art. 211-3, p. 12-13].

| Société | Contrôle | Nature | Intérêt | Minoritaires |
|---|---:|---|---:|---:|
| SKAROVAL | 70 % | contrôle exclusif | 70 % | 30 % |
| AMORTÉLIA | 30 % + 50 % = **80 %** | contrôle exclusif | 30 % + 70 % × 50 % = **65 %** | **35 %** |
| VOLTIGANE CZ | 100 % | contrôle exclusif | 100 % | 0 % |

- SKAROVAL (0,25) et VOLTIGANE CZ (0,25) : majorité des droits de vote détenue directement.
- **AMORTÉLIA, contrôle (0,5)** : VOLTIGANE détient 30 % des voix et SKAROVAL, qu'elle contrôle exclusivement, 50 % ; les voix s'additionnent : 80 %, majorité qui permet de nommer le président. Le fabricant de granulés (20 %) n'a aucun droit particulier.
- **AMORTÉLIA, intérêt (0,5)** : 30 % directement + 70 % × 50 % par SKAROVAL = 65 % ; minoritaires 35 % = 20 % (fabricant) + 30 % × 50 % = 15 % (fondateurs de SKAROVAL, par leur part de SKAROVAL).
- **SCI des Dombes (0,5)** : le périmètre se définit à partir de l'entité consolidante, VOLTIGANE : il comprend les entités qu'elle contrôle ou sur lesquelles elle exerce une influence notable [V art. 211-3 à 211-5 ; F03 § 2]. VOLTIGANE ne détient aucune part de la SCI et n'a avec elle qu'un bail : elle ne la contrôle pas et n'y exerce aucune influence. La SCI est contrôlée par la famille, qui contrôle aussi VOLTIGANE ; mais les comptes consolidés de VOLTIGANE ne regroupent pas les patrimoines de ses actionnaires. La SCI est **hors du périmètre** ; le loyer de 240 000 € reste une charge externe du groupe, que l'annexe peut signaler au titre des parties liées (rubrique de l'annexe consolidée [V intitulés des art. 282-14 à 282-18 ; F14]).

**Erreurs fréquentes** : multiplier les pourcentages pour le contrôle (35 % au lieu de 50 % via SKAROVAL, d'où une conclusion erronée de contrôle) ; retenir 80 % comme intérêt ; consolider la SCI au motif qu'elle appartient à la même famille.

**Références** : ANC 2020-01, art. 211-3, 211-6 [V] ; F03 § 2, § 4.1.

---

### 1.4 Méthode et approche directe pour AMORTÉLIA (1,5 pt)

- **Méthode (0,25).** AMORTÉLIA est contrôlée de manière exclusive (80 % des voix) : elle est intégrée globalement [V art. 221-1, p. 18 ; F03 § 3], bien que VOLTIGANE n'en détienne directement que 30 %. La méthode dépend du contrôle, pas de la détention directe.
- **Approche directe (0,5).** Le groupe ne consolide pas d'abord AMORTÉLIA dans un sous-ensemble formé par SKAROVAL : il applique directement le **pourcentage d'intérêt de 65 %** aux capitaux propres retraités d'AMORTÉLIA ; 35 % vont aux intérêts minoritaires. Les titres détenus par VOLTIGANE (30 %) et par SKAROVAL (50 %) sont tous éliminés ; ceux de SKAROVAL, actif d'une filiale détenue à 70 %, sont éliminés pour 70 % contre la part du groupe et pour 30 % contre les minoritaires [S F03 § 31.3 ; question 1.10 b].
- **Ce que voit le lecteur (0,5).** L'intégration globale cumule **100 %** des actifs, des passifs, des produits et des charges d'AMORTÉLIA après élimination des opérations internes [V art. 221-2, p. 18-19] : l'usine (8 153 600 € après le retraitement de la question 1.6), l'**emprunt de 6 000 000 €** en totalité et les **12 000 000 €** de chiffre d'affaires d'AMORTÉLIA. L'emprunt est une dette du groupe pour son montant total, quel que soit le pourcentage d'intérêt.
- **À qui reviennent les capitaux propres (0,25).** 65 % des capitaux propres et du résultat d'AMORTÉLIA reviennent au groupe, 35 % aux intérêts minoritaires : 20 % au fabricant de granulés et 15 % aux fondateurs de SKAROVAL.

**Erreurs fréquentes** : mettre AMORTÉLIA en équivalence au motif que la détention directe est de 30 % ; n'intégrer que 65 % de ses actifs et passifs ; éliminer les titres de SKAROVAL en totalité contre la part du groupe.

**Références** : ANC 2020-01, art. 221-1, 221-2, 222-1 [V] ; F03 § 3, § 21.2, § 31.3.

---

### 1.5 Processus et comptes réciproques (2 pts)

**Étapes de la consolidation de 2026 (0,75)** :
1. Collecte des liasses des sociétés (comptes individuels arrêtés) et du périmètre (question 1.3).
2. Retraitements d'homogénéisation dans la monnaie de chaque société : coûts d'emprunt d'AMORTÉLIA (1.6) ; écarts d'évaluation de SKAROVAL et frais d'acquisition de ses titres (1.9).
3. Conversion des comptes de VOLTIGANE CZ en euros (1.7).
4. Cumul des comptes, puis **rapprochement et élimination des comptes réciproques** et des résultats internes : créance et dette avec VOLTIGANE CZ, ventes et achats, compte courant d'AMORTÉLIA, dépréciation de ce compte courant, dividende de SKAROVAL (1.8).
5. Élimination des titres et partage des capitaux propres entre le groupe et les minoritaires, écart d'acquisition (1.10).
6. Établissement des états consolidés et de l'annexe, dont l'information sectorielle (1.11).

**Place du rapprochement (0,25).** Il se fait sur des montants homogènes et exprimés dans la même monnaie : après les retraitements et la conversion, avant les éliminations et le partage, qui supposent des comptes réciproques égaux. En pratique, il est lancé dès la réception des liasses, pour que les sociétés corrigent leurs comptes avant l'arrêté de la liasse définitive.

**Analyse de la différence (0,5).**

| | Montant |
|---|---:|
| Créance de VOLTIGANE CZ convertie (30 012 000 CZK / 24,00) | 1 250 500 |
| Dette de VOLTIGANE | 900 000 |
| **Différence** | **350 500** |
| dont écart de change : 1 230 000 × (24,40 – 24,00) / 24,00 | 20 500 |
| dont virement émis le 30/12/2026, reçu le 04/01/2027 | 330 000 |

**Qui corrige quoi (0,5).**
- **Écart de change** : la créance est libellée en euros ; VOLTIGANE CZ devait la convertir au cours de clôture dans ses propres comptes (1 230 000 × 24,00 = 29 520 000 CZK). C'est une erreur de sa liasse : **VOLTIGANE CZ la corrige** (perte de change de 30 012 000 – 29 520 000 = 492 000 CZK) avant la conversion. Sa liasse définitive (annexe 1.5) en tient compte : convertie, la créance vaut exactement 1 230 000 €.
- **Virement en transit** : chacune des deux sociétés a correctement enregistré l'opération à sa date ; aucune ne doit corriger ses comptes. La **direction financière** le traite par une écriture de consolidation : les 330 000 € sortis du compte bancaire de VOLTIGANE sont des fonds en transit à l'intérieur du groupe (écriture C2, question 1.8).

**Erreurs fréquentes** : corriger la différence par un écart de conversion de consolidation ; demander à VOLTIGANE d'annuler son virement ; placer le rapprochement après le partage.

**Références** : ANC 2020-01, art. 251-1 (élimination des créances et dettes réciproques) [V p. 45 ; F04 R14] ; F04 R13.

---

### 1.6 Coûts d'emprunt de l'usine d'AMORTÉLIA (5 pts)

#### a. Actif éligible et intérêts incorporables (2 pts)

- **Actif éligible (0,5).** Un actif éligible est un actif qui exige une longue période de préparation ou de construction avant de pouvoir être utilisé ; les coûts d'emprunt peuvent être inclus dans son coût lorsqu'ils concernent la période de production, jusqu'à sa réception [V PCG art. 213-9, p. 17-18 ; F04 § 10]. L'usine a été construite pendant seize mois (mars 2025 à juin 2026), avec un emprunt contracté pour elle seule : c'est un actif éligible financé par un emprunt spécifique.
- **Retraitement (0,5).** Le PCG autorise deux méthodes : les charges, retenues par AMORTÉLIA, ou l'incorporation, retenue par le manuel du groupe. Les méthodes du groupe s'appliquent de manière homogène : les comptes d'AMORTÉLIA sont retraités [V ANC art. 271-5, p. 52 ; F04 § 1 et R6].
- **Calcul (0,75).**

| Période d'incorporation (du 01/03/2025 au 30/06/2026) | Intérêts |
|---|---:|
| 2025 : 6 000 000 × 4 % × 10 / 12 | 200 000 |
| 2026 : 6 000 000 × 4 % × 6 / 12 | 120 000 |
| **Total incorporé** | **320 000** |

- **Limites (0,25).** Les intérêts de juillet à décembre 2026 (120 000 €) courent après la mise en service : ils restent en charges. Les fonds ayant été versés dès le tirage, aucun produit de placement n'est à considérer (le PCG ne prévoit d'ailleurs pas leur déduction, à la différence d'IAS 23 [F04 § 10]).

#### b. Incidences, écritures, part des minoritaires (3 pts)

**Tableau des incidences au 31/12/2026 (1)**

| | Réserves (2025) | Résultat (2026) | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Intérêts incorporés au coût de l'usine | + 200 000 | + 120 000 | + 320 000 |
| Amortissement complémentaire : 320 000 / 25 × 6 / 12 | — | – 6 400 | – 6 400 |
| Avant impôt | + 200 000 | + 113 600 | + 313 600 |
| Impôt différé passif (25 %) | – 50 000 | – 28 400 | – 78 400 |
| **Net** | **+ 150 000** | **+ 85 200** | |

Les intérêts ont été déduits fiscalement à mesure qu'ils couraient : la base fiscale de l'usine ne les comprend pas, et sa valeur consolidée (8 153 600 €, contre 7 840 000 € dans les comptes individuels) lui est supérieure de 313 600 € : impôt différé passif [V ANC art. 272-8, p. 57 ; F04 § 10].

**Écritures (1,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2131 Bâtiments – usine (200 000 + 120 000) | 320 000 | |
| 2813 Amortissements des constructions (320 000 / 25 × 6 / 12) | | 6 400 |
| IDP Impôt différé passif (313 600 × 25 %) | | 78 400 |
| RSV.AMORTELIA Réserves AMORTÉLIA (200 000 × 75 %) | | 150 000 |
| RST.AMORTELIA Résultat AMORTÉLIA ((120 000 – 6 400) × 75 %) | | 85 200 |
| *C1 – Coûts d'emprunt incorporés (bilan)* | **320 000** | **320 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 6 400 | |
| CH_ID Charge d'impôt différé (113 600 × 25 %) | 28 400 | |
| RES_CR Résultat | 85 200 | |
| 6611 Intérêts des emprunts et dettes (janvier à juin 2026) | | 120 000 |
| *C1R – Coûts d'emprunt incorporés (compte de résultat)* | **120 000** | **120 000** |

C1 : 1 ; C1R : 0,5.

**Part des minoritaires (0,5).** Le retraitement modifie les capitaux propres d'AMORTÉLIA, partagés à 65 % / 35 % (question 1.10 b) : intérêts minoritaires + 52 500 € sur les réserves (150 000 × 35 %) et + 29 820 € sur le résultat (85 200 × 35 %) ; part du groupe + 97 500 € et + 55 380 €.

**Réponses tolérées** : présentation de l'amortissement complémentaire dans une écriture distincte ; IDP calculé séparément sur les réserves et sur le résultat.

**Erreurs fréquentes** : incorporer les intérêts de toute l'année 2026 ; porter en résultat de 2026 les intérêts de 2025 ; oublier l'amortissement complémentaire ou l'amortir sur douze mois ; imputer tout le retraitement au groupe (`JUR-G06`, `JUR-F05`).

**Références** : PCG art. 213-9 [V p. 17-18] ; ANC 2020-01, art. 271-5, 272-8 [V] ; F04 R6, § 10.

---

### 1.7 Conversion des comptes de VOLTIGANE CZ (5 pts)

#### a. Monnaie de fonctionnement et méthode (1,5 pt)

- **Critères (0,75).** La monnaie de fonctionnement est celle de l'environnement économique principal de l'entité ; une entité est **non autonome** lorsque son exploitation fait partie intégrante des activités d'une autre entité, notamment lorsque la monnaie de l'entité consolidante est prépondérante pour ses opérations ou son financement, ou lorsqu'elle a des liens commerciaux ou financiers prépondérants avec l'entité consolidante [V art. 272-15 et commentaires IR3, IR4, p. 59 ; F04 R13]. Ici : VOLTIGANE CZ vend **toutes** ses structures à VOLTIGANE, à des prix en euros fixés par elle ; ses achats de matière sont décidés par VOLTIGANE ; son financement vient de VOLTIGANE (capital, garantie des découverts). Seuls ses salaires et frais locaux sont en couronnes. Elle est un atelier de VOLTIGANE situé à l'étranger : **non autonome**.
- **Conséquence (0,5).** Sa monnaie de fonctionnement est celle de l'entité dont elle dépend, l'**euro** [V IR3 sous art. 272-15]. Ses comptes, tenus en couronnes, sont convertis dans la monnaie de fonctionnement selon la **méthode du cours historique** [V art. 272-16, 272-18, p. 60] ; l'euro étant aussi la monnaie de la consolidante, aucune seconde conversion n'est nécessaire.
- **Portée (0,25).** Cette méthode donne en euros les montants qu'aurait comptabilisés VOLTIGANE si elle avait elle-même réalisé les opérations : les immobilisations et les stocks gardent leur coût historique en euros. La méthode du cours de clôture, réservée aux entités autonomes, convertirait tous les actifs au cours de clôture.

#### b. Conversion et écart de conversion (3,5 pts)

Règles [V art. 272-16, p. 60] : éléments non monétaires, y compris les capitaux propres, au cours historique ; éléments monétaires au cours de clôture ; produits et charges au cours du jour, en pratique au cours moyen ; dotations aux amortissements au cours historique des actifs concernés.

**Bilan au 31/12/2026 (1)**

| Poste | CZK | Cours | € |
|---|---:|---:|---:|
| Immobilisations nettes (non monétaire) | 37 800 000 | 25,20 | 1 500 000 |
| Stocks (non monétaire) | 7 217 100 | 24,30 | 297 000 |
| Créance sur VOLTIGANE (monétaire) | 29 520 000 | 24,00 | 1 230 000 |
| Disponibilités (monétaire) | 3 600 000 | 24,00 | 150 000 |
| **Total de l'actif** | **78 137 100** | | **3 177 000** |
| Capital | 25 500 000 | 25,50 | 1 000 000 |
| Réserves | 24 990 000 | historique (ouverture) | 1 013 000 |
| Résultat de 2026 | 13 247 100 | compte de résultat | 554 500 |
| **Écart de conversion** (solde) | — | | **9 500** |
| Fournisseurs (monétaire) | 9 600 000 | 24,00 | 400 000 |
| Dettes sociales et fiscales (monétaire) | 4 800 000 | 24,00 | 200 000 |
| **Total du passif** | **78 137 100** | | **3 177 000** |

**Compte de résultat de 2026 (1,25)**

| Poste | CZK | Cours | € |
|---|---:|---:|---:|
| Ventes de structures à VOLTIGANE | 369 000 000 | 24,60 | 15 000 000 |
| Achats de tôles et de tubes | – 221 252 400 | 24,60 | – 8 994 000 |
| Stock initial (consommé) | – 6 249 900 | 25,10 | – 249 000 |
| Stock final | + 7 217 100 | 24,30 | + 297 000 |
| Charges de personnel | – 98 400 000 | 24,60 | – 4 000 000 |
| Autres charges externes | – 24 600 000 | 24,60 | – 1 000 000 |
| Dotations aux amortissements | – 7 560 000 | 25,20 | – 300 000 |
| **Résultat d'exploitation** | **18 154 800** | | **754 000** |
| Pertes de change | – 492 000 | 24,60 | – 20 000 |
| Impôt sur les bénéfices | – 4 415 700 | 24,60 | – 179 500 |
| **Résultat net** | **13 247 100** | | **554 500** |

La variation des stocks n'est pas convertie au cours moyen : le stock initial et le stock final le sont à leur cours historique, comme au bilan. Les dotations le sont au cours d'acquisition des immobilisations (25,20).

**Écart de conversion (0,75)**

| | € |
|---|---:|
| Actif net converti : 3 177 000 – 600 000 | 2 577 000 |
| – capital (1 000 000), réserves (1 013 000) et résultat (554 500) convertis | – 2 567 500 |
| **Écart de conversion cumulé au 31/12/2026** | **9 500** |
| Écart cumulé au 31/12/2025 (bilan d'ouverture) | – 8 796 |
| **Écart né en 2026** | **18 296** |

L'écart naît de ce que les éléments monétaires sont convertis au cours de clôture alors que les éléments qui les financent ou en sont la contrepartie (capitaux propres, résultat, actifs non monétaires) le sont à d'autres cours ; la couronne s'étant appréciée en 2026 (de 25,00 à 24,00 pour 1 €), la position monétaire de VOLTIGANE CZ dégage un écart positif.

**Traitement (0,5).** Les écarts de conversion, tant sur le bilan d'ouverture que sur le résultat, sont portés dans les capitaux propres consolidés au poste « Écarts de conversion » pour la part du groupe et dans les intérêts minoritaires pour la part des tiers [V art. 272-21, p. 61] ; le règlement ne distingue pas les deux méthodes [V ; F04 § 6], et le manuel applique cette règle (annexe 1.3). VOLTIGANE CZ étant détenue à 100 %, l'écart cumulé de **9 500 €** va en totalité en « Écarts de conversion », part du groupe ; il n'affecte pas le résultat consolidé. Il serait réintégré au résultat en cas de cession ou de liquidation de VOLTIGANE CZ [V art. 272-21].

Remarque : la perte de change de 20 000 € enregistrée par VOLTIGANE CZ sur une créance libellée en euros, sa monnaie de fonctionnement, n'existe pas en euros : la conversion mécanique au cours moyen la maintient dans le résultat converti (– 20 000 €), et l'écart de conversion en compense l'effet dans les capitaux propres ; le total des capitaux propres convertis n'en dépend pas.

**Réponses tolérées** : écart de conversion porté en résultat si le candidat l'annonce comme une hypothèse expresse et la justifie par l'usage, avec un résultat converti de 564 000 € (0,25 de moins sur l'item du traitement, le manuel renvoyant au règlement) ; écart de 2026 non isolé (– 0,25) ; perte de change sur la créance libellée en euros neutralisée, au motif qu'elle n'existe pas dans la monnaie de fonctionnement : résultat converti 554 500 + 20 000 = 574 500 €, écart cumulé 9 500 – 20 000 = – 10 500 €, écart né en 2026 – 1 704 € (aucune pénalité si le raisonnement est exposé) ; les montants qui en découlent en 1.10 c et 1.10 d (réserves et résultat part du groupe, écarts de conversion) sont acceptés par cohérence, le total des capitaux propres part du groupe restant de 42 604 380 €.

**Erreurs fréquentes** : appliquer le cours de clôture aux immobilisations et aux stocks ; convertir les dotations et la variation des stocks au cours moyen ; convertir les réserves au cours de clôture de 2025 au lieu de reprendre leur contrevaleur historique ; confondre l'écart cumulé et l'écart de l'exercice.

**Références** : ANC 2020-01, art. 272-15 et commentaires, 272-16, 272-18, 272-21 [V p. 59-61] ; F04 R13, § 6 ; F14 (méthodes de conversion dans l'annexe).

---

### 1.8 Opérations internes (4 pts)

#### a. Compte courant d'AMORTÉLIA et dépréciation (2,5 pts)

- **Pourquoi l'éliminer (0,5).** En intégration globale, la créance de VOLTIGANE sur AMORTÉLIA et la dette d'AMORTÉLIA s'annulent : le groupe ne peut avoir de créance sur lui-même, ni la déprécier [V art. 251-1, p. 45]. Les pertes d'AMORTÉLIA, cause de la dépréciation, figurent déjà dans le résultat consolidé par l'intégration de ses comptes ; garder la dépréciation compterait cette perte deux fois. Le règlement impose d'éliminer en totalité les dotations aux dépréciations des titres des sociétés consolidées et les dotations constituées en raison des pertes subies par les entités contrôlées de manière exclusive [V art. 251-2, p. 45 ; F04 R14] : la dépréciation de l'avance, motivée par les pertes de démarrage d'AMORTÉLIA, en relève, et le manuel du groupe vise expressément les dépréciations de créances sur les sociétés consolidées (annexe 1.3).
- **Incidences (0,75).**

| | Réserves | Résultat | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Dépréciation éliminée : dotation de 2025 / reprise de 2026 | + 240 000 | – 90 000 | + 150 000 |
| Impôt différé passif (25 %), la dépréciation ayant été déduite | – 60 000 | + 22 500 | – 37 500 |
| **Net** | **+ 180 000** | **– 67 500** | |

La dépréciation déduite fiscalement réduit la base fiscale de la créance (650 000 €) ; sa valeur consolidée, sans dépréciation, est de 800 000 € : impôt différé passif de 37 500 €. L'élimination porte sur les comptes de VOLTIGANE, détenue à 100 % : elle revient en totalité au groupe.

- **Écritures (1,25)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 451.AMORTELIA Groupe – avance reçue de VOLTIGANE | 800 000 | |
| 451.VOLTIGANE Groupe – avance consentie à AMORTÉLIA | | 800 000 |
| *C3 – Élimination du compte courant (bilan), 0,25* | **800 000** | **800 000** |
| 4951 Dépréciations des comptes du groupe (240 000 – 90 000) | 150 000 | |
| RST.VOLTIGANE Résultat VOLTIGANE (reprise annulée : 90 000 × 75 %) | 67 500 | |
| IDP Impôt différé passif (150 000 × 25 %) | | 37 500 |
| RSV.VOLTIGANE Réserves VOLTIGANE (dotation de 2025 : 240 000 × 75 %) | | 180 000 |
| *C4 – Élimination de la dépréciation (bilan), 0,5* | **217 500** | **217 500** |
| 7866 Reprises sur dépréciations des éléments financiers | 90 000 | |
| CH_ID Produit d'impôt différé (90 000 × 25 %) | | 22 500 |
| RES_CR Résultat | | 67 500 |
| *C4R – Annulation de la reprise (compte de résultat), 0,5* | **90 000** | **90 000** |

#### b. Opérations avec VOLTIGANE CZ et dividende (1,5 pt)

| Compte | Débit | Crédit |
|---|---:|---:|
| 401.VOLTIGANE Fournisseurs – dette envers VOLTIGANE CZ | 900 000 | |
| 58 Virements internes – fonds en transit reçus le 04/01/2027 | 330 000 | |
| 411.VOLTIGANE_CZ Clients – créance sur VOLTIGANE (29 520 000 / 24,00) | | 1 230 000 |
| *C2 – Créance et dette réciproques, virement en transit (bilan), 0,5* | **1 230 000** | **1 230 000** |
| 701 Ventes de produits finis (VOLTIGANE CZ) | 15 000 000 | |
| 601 Achats stockés – matières premières et fournitures (VOLTIGANE) | | 15 000 000 |
| *C2R – Ventes de structures (compte de résultat)* | **15 000 000** | **15 000 000** |

- **Absence de résultat interne (C2R : 0,5).** Les ventes converties au cours moyen (369 000 000 / 24,60 = 15 000 000 €) égalent les achats de VOLTIGANE : l'élimination est sans effet sur le résultat. VOLTIGANE a monté et vendu toutes les structures avant la clôture et n'en détient aucune en stock, ni au 31/12/2025 ni au 31/12/2026 : la marge de VOLTIGANE CZ a été réalisée avec des clients extérieurs ; il n'y a aucun résultat interne à éliminer [V art. 251-2, a contrario]. Les fonds en transit sont de la trésorerie du groupe à la clôture : ils peuvent être présentés en disponibilités dans le bilan consolidé.

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.VOLTIGANE Résultat VOLTIGANE (400 000 × 70 %) | 280 000 | |
| RSV.VOLTIGANE Réserves VOLTIGANE | | 280 000 |
| *C5 – Dividende de SKAROVAL (bilan)* | **280 000** | **280 000** |
| 7611 Revenus des titres de participation | 280 000 | |
| RES_CR Résultat | | 280 000 |
| *C5R – Dividende de SKAROVAL (compte de résultat)* | **280 000** | **280 000** |

C5 et C5R : 0,5. Le dividende est un transfert interne de réserves de SKAROVAL vers VOLTIGANE : il sort du résultat de VOLTIGANE et retourne aux réserves consolidées [V art. 251-2]. La part versée aux fondateurs (120 000 €) a réduit les capitaux propres de SKAROVAL, donc les intérêts minoritaires : elle n'appelle pas d'écriture.

**Réponses tolérées** : fonds en transit portés directement au débit d'un compte de disponibilités (512 ou équivalent) plutôt qu'au compte 58, si le transit est justifié.

**Erreurs fréquentes** : éliminer la créance de 1 230 000 € contre la dette de 900 000 € sans traiter l'écart ; éliminer une marge sur des structures qui ne sont plus en stock ; éliminer le dividende pour 400 000 € (`JUR-G01`) ; calculer l'impôt différé sur la dépréciation brute ou l'oublier.

**Références** : ANC 2020-01, art. 251-1, 251-2 [V p. 45] ; F04 R14.

---

### 1.9 Acquisition de SKAROVAL (6,5 pts)

#### a. Coût d'acquisition, actif net évalué, écart d'acquisition (2,5 pts)

**Coût d'acquisition (0,5).** Il comprend le prix et les coûts directement imputables, nets de l'économie d'impôt [V art. 231-2, p. 20 ; F05 § 1.1] : 5 600 000 + 160 000 × 75 % = **5 720 000 €** (`JUR-G02`). Passés en charges par VOLTIGANE en 2024 et déduits fiscalement, les honoraires sont incorporés au coût des titres : la charge de 2024, nette de l'économie d'impôt, est annulée dans les réserves de VOLTIGANE (+ 120 000 €) et ajoutée au coût des titres.

**Carnet de commandes (0,5).** Les actifs identifiables de l'entité acquise, y compris les éléments incorporels, sont ceux qui peuvent être évalués séparément dans des conditions permettant un suivi de leur valeur ; ils peuvent n'avoir pas été comptabilisés par l'acquise ; les relations contractuelles avec les clients en sont un exemple [V art. 231-7 et commentaire IR4, p. 21-22 ; F05 § 14]. Le carnet (contrats signés avec neuf communes) a été évalué séparément par l'expert, d'après la marge restant à dégager, et sa valeur se suit au fil de l'exécution : c'est un **actif incorporel identifiable** de 200 000 €, consommé en 2024. Étant amorti, il ne relève pas de l'exception de l'art. 272-10 : il donne lieu à impôt différé passif [V art. 272-10, p. 58 ; application S].

**Actif net évalué au 01/01/2024 (0,75)** [V art. 231-9, 232-1, 272-13 ; F05 § 1.2]

| Élément | Montant |
|---|---:|
| Capital | 1 000 000 |
| Réserves | 3 200 000 |
| Écart d'évaluation du terrain (1 000 000 – 600 000) | + 400 000 |
| Écart d'évaluation de l'atelier (2 000 000 – 1 400 000) | + 600 000 |
| Carnet de commandes | + 200 000 |
| Impôt différé passif (1 200 000 × 25 %) | – 300 000 |
| **Actif net évalué** | **5 100 000** |

**Écart d'acquisition (0,75)** : 5 720 000 – 70 % × 5 100 000 = 5 720 000 – 3 570 000 = **2 150 000 €** [V art. 231-9, p. 22 ; F05 § 1.3]. Les droits des minoritaires sont calculés sur l'actif net évalué (30 % × 5 100 000 = 1 530 000 €) ; l'écart d'acquisition ne porte que sur la part du groupe.

#### b. Traitement de l'écart après l'acquisition (1 pt)

- **Non amorti (0,5).** La durée d'utilisation de l'écart d'acquisition, limitée ou non, se détermine par une analyse documentée des caractéristiques de l'opération (aspects techniques, économiques et juridiques) ; s'il a une durée d'utilisation non limitée, il **n'est pas amorti** ; si elle est limitée, il est amorti sur cette durée, ou sur dix ans si elle ne peut être déterminée de manière fiable [V art. 231-11 et commentaire IR3, p. 23 ; F05 § 1.3 et § 9]. L'analyse du groupe retient un savoir-faire et une réputation sans limite juridique, contractuelle ou technologique prévisible : la durée est non limitée, et l'écart reste inscrit pour 2 150 000 € au 31/12/2026, sans dotation. Ce n'est pas une option : la conclusion serait différente si l'activité dépendait d'une autorisation ou d'un contrat à durée fixe.
- **Vérification annuelle (0,25).** Quand la durée est non limitée, le groupe compare au moins une fois par exercice la valeur nette comptable de l'écart à sa valeur actuelle ; une perte de valeur constatée ne serait jamais reprise [V art. 231-11, p. 23 ; F05 § 9]. Aucune perte de valeur n'a été constatée de 2024 à 2026 (annexe 1.3).
- **Pas d'impôt différé (0,25)** sur l'écart d'acquisition [V art. 272-10 ; manuel].

#### c. Suivi des écarts d'évaluation et écritures (3 pts)

**Suivi (1)**

| | Terrain | Atelier | Carnet | Total avant impôt | Impôt différé | Net |
|---|---:|---:|---:|---:|---:|---:|
| Écarts au 01/01/2024 | 400 000 | 600 000 | 200 000 | 1 200 000 | – 300 000 | 900 000 |
| Amortissement de 2024 (réserves) | — | – 40 000 | – 200 000 | – 240 000 | + 60 000 | – 180 000 |
| Amortissement de 2025 (réserves) | — | – 40 000 | — | – 40 000 | + 10 000 | – 30 000 |
| **Écarts nets dans les réserves au 01/01/2026** | 400 000 | 520 000 | 0 | 920 000 | – 230 000 | **690 000** |
| Amortissement de 2026 (résultat) | — | – 40 000 | — | – 40 000 | + 10 000 | **– 30 000** |
| **Au 31/12/2026** | 400 000 | 480 000 | 0 | 880 000 | – 220 000 | 660 000 |

L'atelier s'amortit sur quinze ans (600 000 / 15 = 40 000 € par an) ; le terrain ne s'amortit pas ; le carnet est entièrement consommé en 2024, avec les contrats. Les amortissements de 2024 et 2025 diminuent les réserves de SKAROVAL, celui de 2026 son résultat.

**Écritures**

| Compte | Débit | Crédit |
|---|---:|---:|
| 261.VOLTIGANE Titres de participation SKAROVAL (160 000 × 75 %) | 120 000 | |
| RSV.VOLTIGANE Réserves VOLTIGANE (charge de 2024 annulée, nette d'impôt) | | 120 000 |
| *C6 – Frais d'acquisition incorporés au coût des titres (bilan), 0,5* | **120 000** | **120 000** |

Les frais ont été comptabilisés en 2024 : en 2026, ils n'affectent plus que les réserves de VOLTIGANE ; aucune écriture de compte de résultat.

| Compte | Débit | Crédit |
|---|---:|---:|
| 2111 Terrains nus (1 000 000 – 600 000) | 400 000 | |
| 2131 Bâtiments – atelier (2 000 000 – 1 400 000) | 600 000 | |
| 208 Autres immobilisations incorporelles – carnet de commandes | 200 000 | |
| RST.SKAROVAL Résultat SKAROVAL (40 000 × 75 %) | 30 000 | |
| 2813 Amortissements des constructions (40 000 × 3) | | 120 000 |
| 2808 Amortissements des autres immobilisations incorporelles (carnet) | | 200 000 |
| IDP Impôt différé passif ((400 000 + 480 000) × 25 %) | | 220 000 |
| RSV.SKAROVAL Réserves SKAROVAL (900 000 – 180 000 – 30 000) | | 690 000 |
| *C7 – Écarts d'évaluation de SKAROVAL (bilan), 1* | **1 230 000** | **1 230 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles (600 000 / 15) | 40 000 | |
| CH_ID Produit d'impôt différé (40 000 × 25 %) | | 10 000 |
| RES_CR Résultat | | 30 000 |
| *C7R – Amortissement de 2026 de l'écart sur l'atelier (compte de résultat), 0,5* | **40 000** | **40 000** |

**Réponses tolérées** : carnet de commandes entièrement amorti non repris dans l'écriture de 2026 (valeur brute et amortissement se compensent), si le calcul des réserves en tient compte ; écart d'acquisition inscrit dans l'écriture C7 plutôt qu'à l'élimination des titres, si le montant est juste et n'est pas compté deux fois.

**Erreurs fréquentes** : coût d'acquisition sans les frais nets d'impôt (`JUR-G02`) ; refuser de reconnaître le carnet et grossir l'écart d'acquisition de 150 000 € ; amortir le terrain ; amortir l'écart d'acquisition sur dix ans ; porter en résultat de 2026 les amortissements de 2024 et 2025 ; calculer un impôt différé sur l'écart d'acquisition.

**Références** : ANC 2020-01, art. 231-2, 231-7, 231-9, 231-11, 232-1, 272-10, 272-13 [V] ; F05 § 1.1 à 1.3, § 9, § 14.

---

### 1.10 Partage des capitaux propres (10 pts)

#### a. SKAROVAL (3,5 pts)

Réserves retraitées : 4 300 000 + 690 000 = 4 990 000 € ; résultat retraité : 900 000 – 30 000 = 870 000 €.

**Tableau de partage (2)**

| | Total | Groupe 70 % | Minoritaires 30 % |
|---|---:|---:|---:|
| Capital | 1 000 000 | 700 000 | 300 000 |
| Réserves retraitées | 4 990 000 | 3 493 000 | 1 497 000 |
| Capitaux propres hors résultat | 5 990 000 | 4 193 000 | 1 797 000 |
| Titres éliminés (5 600 000 + 120 000) | – 5 720 000 | – 5 720 000 | — |
| Écart d'acquisition | + 2 150 000 | + 2 150 000 | — |
| **Réserves consolidées / intérêts minoritaires** | | **623 000** | **1 797 000** |
| **Résultat retraité** | 870 000 | **609 000** | **261 000** |

Contrôle : la part du groupe dans les réserves accumulées depuis l'acquisition est de 70 % × (4 990 000 – 3 200 000 – 900 000) = 623 000 € ; les intérêts minoritaires de 1 797 000 € = 30 % × (5 100 000 + 890 000).

**Écriture (1,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.SKAROVAL Capital SKAROVAL | 1 000 000 | |
| RSV.SKAROVAL Réserves SKAROVAL retraitées | 4 990 000 | |
| RST.SKAROVAL Résultat SKAROVAL retraité | 870 000 | |
| EA Écart d'acquisition SKAROVAL | 2 150 000 | |
| 261.VOLTIGANE Titres de participation SKAROVAL (après C6) | | 5 720 000 |
| RSV_G Réserves consolidées – part du groupe | | 623 000 |
| RSV_M Intérêts minoritaires – capital et réserves | | 1 797 000 |
| RST_G Résultat consolidé – part du groupe | | 609 000 |
| RST_M Intérêts minoritaires – résultat | | 261 000 |
| *C8 – Élimination des titres SKAROVAL et partage (bilan)* | **9 010 000** | **9 010 000** |

Les titres AMORTÉLIA détenus par SKAROVAL restent dans ses capitaux propres partagés ici ; ils sont éliminés avec AMORTÉLIA (C9).

#### b. AMORTÉLIA (3,5 pts)

Réserves retraitées : – 1 200 000 + 150 000 = – 1 050 000 € ; résultat retraité : 600 000 + 85 200 = 685 200 € (question 1.6). Aucun écart d'évaluation ni d'acquisition : AMORTÉLIA a été créée par le groupe, et les titres ont été souscrits au nominal.

**Tableau de partage (1,5)**

| | Total | Groupe 65 % | Minoritaires 35 % |
|---|---:|---:|---:|
| Capital | 4 000 000 | 2 600 000 | 1 400 000 |
| Réserves retraitées | – 1 050 000 | – 682 500 | – 367 500 |
| Capitaux propres hors résultat | 2 950 000 | 1 917 500 | 1 032 500 |
| Titres détenus par VOLTIGANE | – 1 200 000 | – 1 200 000 | — |
| Titres détenus par SKAROVAL (70 % / 30 %) | – 2 000 000 | – 1 400 000 | – 600 000 |
| **Réserves consolidées / intérêts minoritaires** | – 250 000 | **– 682 500** | **432 500** |
| **Résultat retraité** | 685 200 | **445 380** | **239 820** |

**Répartition des titres détenus par SKAROVAL (0,75).** Ces titres sont un actif de SKAROVAL, dont les capitaux propres reviennent à 70 % au groupe et à 30 % aux fondateurs : leur coût a été financé par les deux. En approche directe, la part du groupe dans AMORTÉLIA (65 %) se compare aux titres que le groupe a financés : 1 200 000 + 70 % × 2 000 000 = 2 600 000 € ; la part des minoritaires (35 %) aux 600 000 € financés par les fondateurs. La part du groupe dans les réserves est donc nulle hors pertes et retraitements : 65 % × (– 1 050 000) = – 682 500 €. Pour les minoritaires : fabricant 20 % × 2 950 000 = 590 000 € ; fondateurs 15 % × 2 950 000 – 600 000 = – 157 500 € ; total 432 500 €.

**Écriture (1,25)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.AMORTELIA Capital AMORTÉLIA | 4 000 000 | |
| RST.AMORTELIA Résultat AMORTÉLIA retraité | 685 200 | |
| RSV_G Réserves consolidées – part du groupe (65 % × 2 950 000 – 2 600 000) | 682 500 | |
| RSV.AMORTELIA Réserves AMORTÉLIA retraitées (solde débiteur annulé) | | 1 050 000 |
| 261.VOLTIGANE Titres de participation AMORTÉLIA | | 1 200 000 |
| 261.SKAROVAL Titres de participation AMORTÉLIA | | 2 000 000 |
| RSV_M Intérêts minoritaires (35 % × 2 950 000 – 600 000) | | 432 500 |
| RST_G Résultat consolidé – part du groupe (65 % × 685 200) | | 445 380 |
| RST_M Intérêts minoritaires – résultat (35 % × 685 200) | | 239 820 |
| *C9 – Élimination des titres AMORTÉLIA et partage (bilan)* | **5 367 700** | **5 367 700** |

#### c. VOLTIGANE CZ (1 pt)

| | Total | Groupe 100 % |
|---|---:|---:|
| Capital (25 500 000 / 25,50) | 1 000 000 | 1 000 000 |
| Réserves (contrevaleur historique) | 1 013 000 | 1 013 000 |
| Titres éliminés | – 1 000 000 | – 1 000 000 |
| **Réserves consolidées** | | **1 013 000** |
| Écart de conversion | 9 500 | **9 500** |
| Résultat converti | 554 500 | **554 500** |

Partage : 0,5. Les titres, acquis en euros pour 1 000 000 €, égalent le capital converti au cours historique : aucun écart.

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.VOLTIGANE_CZ Capital VOLTIGANE CZ | 1 000 000 | |
| RSV.VOLTIGANE_CZ Réserves VOLTIGANE CZ | 1 013 000 | |
| ECV.VOLTIGANE_CZ Écart de conversion VOLTIGANE CZ | 9 500 | |
| RST.VOLTIGANE_CZ Résultat VOLTIGANE CZ converti | 554 500 | |
| 261.VOLTIGANE Titres de participation VOLTIGANE CZ | | 1 000 000 |
| RSV_G Réserves consolidées – part du groupe | | 1 013 000 |
| ECV_G Écarts de conversion – part du groupe | | 9 500 |
| RST_G Résultat consolidé – part du groupe | | 554 500 |
| *C10 – Élimination des titres VOLTIGANE CZ (bilan), 0,5* | **2 577 000** | **2 577 000** |

#### d. Capitaux propres consolidés au 31/12/2026 (2 pts)

Capitaux propres de VOLTIGANE retraités : réserves 24 600 000 + 120 000 (C6) + 280 000 (C5) + 180 000 (C4) = 25 180 000 € ; résultat 6 200 000 – 280 000 (C5) – 67 500 (C4) = 5 852 500 €.

**Tableau (1,5)**

| | Réserves consolidées | Écarts de conversion | Résultat part du groupe | Intérêts minoritaires |
|---|---:|---:|---:|---:|
| VOLTIGANE | 25 180 000 | | 5 852 500 | |
| SKAROVAL (après écart d'acquisition) | 623 000 | | 609 000 | 1 797 000 + 261 000 |
| AMORTÉLIA | – 682 500 | | 445 380 | 432 500 + 239 820 |
| VOLTIGANE CZ | 1 013 000 | 9 500 | 554 500 | — |
| **Total** | **26 133 500** | **9 500** | **7 461 380** | **2 730 320** |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital | 9 000 000 |
| Réserves consolidées | 26 133 500 |
| Écarts de conversion | 9 500 |
| Résultat de l'exercice, part du groupe | 7 461 380 |
| **Capitaux propres, part du groupe** | **42 604 380** |
| **Intérêts minoritaires** (dont résultat 500 820) | **2 730 320** |
| **Capitaux propres de l'ensemble consolidé** | **45 334 700** |

En ANC, les intérêts minoritaires forment une rubrique distincte des capitaux propres part du groupe [V art. 221-2 ; F14].

**Contrôle (0,5)** : capitaux propres individuels 39 800 000 + 6 200 000 + 3 400 000 + 2 577 000 (VOLTIGANE CZ convertie) = 51 977 000 ; + frais d'acquisition nets 120 000 + dépréciation éliminée nette 112 500 + écarts d'évaluation nets 660 000 + coûts d'emprunt nets 235 200 ; – titres éliminés 9 920 000 ; + écart d'acquisition 2 150 000 = **45 334 700 €**. Le dividende de SKAROVAL est neutre sur le total. Résultat de l'ensemble : 7 461 380 + 500 820 = 7 962 200 €.

**Erreurs fréquentes** : ajouter le capital des filiales à celui de la mère ; oublier les retraitements de la mère (dividende, dépréciation, frais) ; laisser l'écart de conversion dans les réserves ; éliminer les titres AMORTÉLIA de SKAROVAL en totalité contre la part du groupe (– 600 000 € de réserves groupe et + 600 000 € d'intérêts minoritaires) (`JUR-G04`).

**Références** : ANC 2020-01, art. 221-2, 232-1, 272-21 [V] ; F05 § 3 ; F03 § 31.3.

---

### 1.11 Information sectorielle (5 pts)

#### a. Information exigée et tableaux (3,5 pts)

**Contenu exigé (1).** L'annexe consolidée ventile le **chiffre d'affaires net par secteur d'activité et par zone géographique** ou monétaire [V art. 282-10, p. 77]. Les entités dont les instruments sont négociés sur **Euronext Growth** présentent en outre la ventilation des **immobilisations ou des actifs employés** par zone géographique ou monétaire et par secteur d'activité, et celle du **résultat d'exploitation après dotations aux amortissements, dépréciations et reprises des écarts d'acquisition** des entités intégrées, par zone et/ou par secteur selon le mode d'organisation du groupe [V art. 282-11, p. 77-78 ; F14 § 1]. La segmentation devrait être issue de l'organisation interne [V art. 282-9, p. 77] : ici, les deux divisions qui rendent compte au directeur général.

**Chiffre d'affaires par division (0,5)**

| Division | Chiffre d'affaires consolidé |
|---|---:|
| Équipements de loisirs (VOLTIGANE 92 000 000 + SKAROVAL 14 000 000 ; ventes de VOLTIGANE CZ toutes internes) | 106 000 000 |
| Sols amortissants (AMORTÉLIA) | 12 000 000 |
| **Total** | **118 000 000** |

**Chiffre d'affaires par zone de destination (0,5)**

| Zone | Montant |
|---|---:|
| France (62 000 000 + 9 500 000 + 8 000 000) | 79 500 000 |
| Allemagne (21 000 000 + 3 000 000) | 24 000 000 |
| Suisse (9 000 000 + 4 500 000 + 1 000 000) | 14 500 000 |
| **Total** | **118 000 000** |

**Immobilisations nettes au 31/12/2026, par division et par zone d'implantation (1)**

| | Équipements de loisirs | Sols amortissants | Total |
|---|---:|---:|---:|
| France : VOLTIGANE 18 600 000 + SKAROVAL 2 880 000 + écart d'acquisition 2 150 000 | 23 630 000 | | 23 630 000 |
| France : AMORTÉLIA 9 840 000 + coûts d'emprunt nets 313 600 (question 1.6) | | 10 153 600 | 10 153 600 |
| République tchèque : VOLTIGANE CZ (question 1.7) | 1 500 000 | | 1 500 000 |
| **Total** | **25 130 000** | **10 153 600** | **35 283 600** |

Par zone : France 33 783 600 € ; République tchèque 1 500 000 €. Les immobilisations se ventilent selon leur implantation, qui n'est pas la zone de destination des ventes : la République tchèque apparaît pour les actifs, pas pour le chiffre d'affaires. L'écart d'acquisition de SKAROVAL est une immobilisation incorporelle de la division Équipements de loisirs.

**Résultat d'exploitation après dotations des écarts d'acquisition (0,5)**

| Division | Montant |
|---|---:|
| Équipements de loisirs | 10 414 000 |
| Sols amortissants | 993 600 |
| **Résultat d'exploitation consolidé** | **11 407 600** |

L'écart d'acquisition de SKAROVAL, non amorti, ne donne lieu à aucune dotation (question 1.9 b) : le résultat d'exploitation après dotations est égal au résultat d'exploitation avant dotations. Le groupe étant organisé par activité, la ventilation par division suffit.

#### b. Concordance et IFRS 8 (1,5 pt)

- **Concordance (1).** Total par division = total par zone = **118 000 000 €** = chiffre d'affaires consolidé (annexe 1.2 et présentation du groupe). Cumul des chiffres d'affaires individuels : 92 000 000 + 14 000 000 + 12 000 000 + 15 000 000 (VOLTIGANE CZ, convertie au cours moyen, question 1.7) = 133 000 000 € ; diminué des ventes de VOLTIGANE CZ à VOLTIGANE éliminées (15 000 000 €, C2R) : 118 000 000 €. Aucune vente n'a lieu entre les deux divisions. Les immobilisations sectorielles (35 283 600 €) et le résultat d'exploitation sectoriel (11 407 600 €) se rapprochent des montants consolidés sans élément non affecté.
- **IFRS 8 après le transfert (0,5).** Les secteurs seront les **secteurs opérationnels** dont les résultats sont régulièrement examinés par le principal décideur opérationnel, présentés selon les indicateurs qu'il utilise et rapprochés des montants consolidés (approche de la direction) [V IFRS 8 § 5, 25, 28 ; F14 § 6 et § 16].

**Réponses tolérées** : écart d'acquisition présenté sur une ligne distincte des immobilisations sectorielles ; ventilation du résultat d'exploitation aussi par zone, si elle est présentée comme un complément.

**Erreurs fréquentes** : compter les 15 000 000 € de ventes de VOLTIGANE CZ dans le chiffre d'affaires sectoriel ; confondre zone de destination et zone d'implantation ; oublier le retraitement des coûts d'emprunt dans les immobilisations d'AMORTÉLIA ; appliquer les seuils d'IFRS 8 à des comptes établis selon le règlement ANC.

**Références** : ANC 2020-01, art. 282-9, 282-10, 282-11 [V p. 77-78] ; IFRS 8 § 5, 25, 28 [V] ; F14 § 1, § 6, § 16.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Trois formes d'opération ; ce qui est possible pour M. CORVEYRAN ; texte comptable applicable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 1,5 |
| 2.2 Éligibilité au régime de faveur ; effets pour TERRASSELLE et pour CORVEYRAN, chiffrés | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 3 |
| 2.3 Liens de contrôle, sens de la fusion, base d'évaluation ; réponse à Mme ROSSAND | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 1,5 |
| 2.4 Actif net comptable transmis, détail, incidence du dividende, ventilation | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2,5 |
| 2.5 a) Valeurs d'échange, parité exacte et retenue, actions nouvelles, capital, prime, actionnariat | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.5 b) Soulte, plafond, valeur remise à Mme ROSSAND, enjeu fiscal | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.6 Boni, bénéfices conservés, ventilation, effet du dividende de juin 2027 | `1.2.e` Calculer et analyser le boni ou mali de fusion | 3 |
| 2.7 a) Rémunération de Mme ROSSAND et prise en charge du patrimoine (CORVEYRAN) | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2 |
| 2.7 b) Sortie des actions TERRASSELLE et boni (CORVEYRAN) | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 1,5 |
| 2.7 c) Clôture des comptes de TERRASSELLE | `1.3.a` Écritures de base ; `1.3.b` Détentions préalables (renonciation) | 1,5 |
| 2.8 Honoraires de fusion, châssis impayés, autres écritures | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 1,5 |
| 2.9 Note de synthèse pour la famille CORVEYRAN | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Quelle forme pour l'opération ? (1,5 pt)

- *Fusion par absorption (0,5 pt).* Une société existante, CORVEYRAN, reçoit tout le patrimoine d'une autre, TERRASSELLE [V C. com. L. 236-1, al. 1 ; PCG art. 710-2, F01 § 1]. TERRASSELLE disparaît par **dissolution sans liquidation** ; actif et passif passent à CORVEYRAN en bloc (**transmission universelle**), tels qu'ils existent au jour de la réalisation, et les associés de TERRASSELLE entrent au capital de CORVEYRAN selon le traité [V C. com. L. 236-3, I, F01 § 1]. CORVEYRAN ne s'attribue pas d'actions en échange des 6 000 actions TERRASSELLE qu'elle possède [V L. 236-3, II, 1°, F01 § 5.1] : seule Mme ROSSAND est rémunérée, en actions nouvelles et en espèces. On parle de **fusion-renonciation**.
- *Fusion simplifiée (0,25 pt).* Elle suppose que l'absorbante possède **toutes** les actions de l'absorbée, sans interruption, depuis le dépôt du projet jusqu'à la réalisation ; aucune action nouvelle n'est alors émise [V C. com. L. 236-11 et L. 236-3, II, 1°, F01 § 1].
- *Transmission universelle de patrimoine (0,25 pt).* Lorsqu'un associé unique réunit toutes les actions d'une société, la dissolution de celle-ci lui transmet son patrimoine sans liquidation [V C. civ. art. 1844-5 ; PCG art. 710-2, F01 § 1 et F02 § 1].
- *Réponse à M. CORVEYRAN (0,25 pt).* Avec 75 % seulement, CORVEYRAN ne remplit la condition d'aucune des deux voies rapides. Il lui faudrait d'abord acquérir les 2 000 actions de Mme ROSSAND, qui refuse de les céder et souhaite au contraire entrer au capital de CORVEYRAN. Reste la fusion par absorption de droit commun, avec émission d'actions pour la fondatrice.
- *Texte comptable (0,25 pt).* Chaque société enregistre l'opération dans ses comptes individuels selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui détermine les valeurs d'inscription des apports [V art. 710-1 et 720-1, F01 § 1] ; la parité, elle, repose sur les valeurs réelles communiquées [V art. 740-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur (3 pts)

- *Éligibilité (0,5 pt).* CORVEYRAN et TERRASSELLE relèvent toutes deux de l'IS [V CGI art. 210 C-1, F02 § 1]. L'opération entre dans la définition fiscale de la fusion : patrimoine entier transmis à une société préexistante lors d'une dissolution sans liquidation, contre des actions remises à l'associée et une soulte inférieure à 10 % de leur nominal (voir 2.5 b) [V CGI art. 210-0 A, I, 1° a, F02 § 1]. Le fait que CORVEYRAN ne reçoive pas ses propres actions ne l'en exclut pas [V même art., I, 3°, F02 § 1]. Le motif économique (achats et production en commun) écarte la présomption de fraude [V même art., III]. Les engagements de l'art. 210 A-3 figurent dans le traité (annexe 2.4) [V CGI art. 210 A-3, F02 § 4].
- *TERRASSELLE : plus-values latentes (0,5 pt).* Écart entre valeur réelle et actif net comptable : 8 000 × 215 – 1 000 000 (voir 2.4) = 1 720 000 – 1 000 000 = **720 000 €**. Sous le régime de faveur, ni les plus-values nettes ni les profits sur les biens transmis ne sont taxés chez TERRASSELLE [V CGI art. 210 A-1, al. 1, F02 § 2]. Les biens étant repris par CORVEYRAN pour leurs valeurs comptables (voir 2.3), l'imposition n'est que différée : CORVEYRAN poursuit les amortissements de TERRASSELLE et garde ses valeurs fiscales pour le terrain et l'actif circulant.
- *TERRASSELLE : impôt de la dernière période (0,75 pt).* Le bénéfice du 1er janvier au 30 juin 2027, période que la fusion clôt, est taxé **au nom de TERRASSELLE** au moyen d'une déclaration spéciale, quel que soit le régime retenu [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2]. Ce bénéfice inclut les 14 000 € de reprise de la provision pour litige : déduite en 2026 et sans objet depuis mai 2027, elle est réintégrée dans le résultat imposable de la période (même BOI : dernier résultat augmenté des provisions devenues sans objet). Impôt dû : 25 % × 85 200 = **21 300 €**, dont 3 500 € sur la reprise. Non payé au 30 juin, il fait partie des dettes que CORVEYRAN reprend.
- *Provisions transmises (0,5 pt).* Une provision de l'absorbée n'est taxée que si elle perd son objet [V CGI art. 210 A-2, F02 § 2]. La provision pour garanties (22 000 €) couvre encore des vérandas posées depuis moins de deux ans : elle échappe à l'impôt chez TERRASSELLE, comme les dépréciations des stocks (12 000 €) et des créances (9 000 €), qui accompagnent les valeurs brutes reprises. CORVEYRAN, de son côté, doit les inscrire à son passif (engagement a) [V CGI art. 210 A-3, a, F02 § 4] et paiera l'impôt sur la provision pour garanties le jour où elle deviendra sans objet. L'engagement b (résultats dont la taxation était différée) n'a pas d'objet ici.
- *Boni chez CORVEYRAN (0,75 pt).* L'annulation des actions TERRASSELLE dégage pour CORVEYRAN une plus-value égale au boni : 750 000 € (part de l'actif net qui revient à ses 75 %) – 351 000 € (valeur fiscale des titres) = 399 000 €. Elle est **exonérée d'IS** [V CGI art. 210 A-1, al. 2, F02 § 2 bis]. La fraction portée en produits financiers, **357 000 €** (voir 2.6), est donc retranchée extra-comptablement du résultat imposable de 2027 [V BOI-IS-FUS-10-50-20 § 1, F02 § 2 bis] ; les 42 000 € portés en prime de fusion n'ont jamais transité par le compte de résultat et ne demandent aucune correction.

---

### 2.3 Liens de contrôle, sens et base d'évaluation (1,5 pt)

- *Contrôle (0,5 pt).* Avec 75 % des voix de TERRASSELLE, sans pacte ni droit particulier au profit de Mme ROSSAND, CORVEYRAN exerce sur elle un **contrôle exclusif** [V PCG art. 741-2, qui renvoie à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. Avant l'opération, une société participante contrôle déjà l'autre : la fusion intervient **sous contrôle commun** [V art. 741-1, F01 § 2.1].
- *Sens (0,25 pt).* La famille CORVEYRAN, actionnaire principal de l'absorbante, en détient 100 % avant et 91,74 % après (voir 2.5 a) : elle reste maîtresse de CORVEYRAN, l'opération est **à l'endroit** [V art. 742-1, F01 § 2.2].
- *Base d'évaluation (0,25 pt).* Lorsque le contrôle est commun, la **valeur comptable** s'impose dans les deux sens : un contrôle déjà acquis n'est que renforcé, rien ne justifie une réévaluation [V art. 743-1, tableau, cas (1), F01 § 2.3]. Pas de retour à la valeur réelle pour insuffisance d'actif net : la part rémunérée (250 000 €) dépasse de loin l'augmentation de capital (90 000 €, voir 2.5 a) [V art. 743-3, F01 § 2.4].
- *Réponse à Mme ROSSAND (0,5 pt).* Le choix ne lui appartient pas, ni à CORVEYRAN : le PCG impose de reprendre chaque élément pour son montant dans les comptes de TERRASSELLE, valeurs brutes, amortissements et dépréciations compris [V art. 744-2 ; BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2]. Ses intérêts ne sont pas en cause pour autant : le nombre d'actions qu'elle reçoit ne dépend pas de ces valeurs d'inscription [V art. 740-1, F01 § 1], mais des valeurs réelles (215 € par action TERRASSELLE, plus-values latentes de 720 000 € incluses). Actions et soulte lui restituent toute la valeur de sa participation (voir 2.5 b) ; la valeur comptable n'influe que sur la prime et le boni inscrits chez CORVEYRAN.

---

### 2.4 Actif net comptable transmis (2,5 pts)

- *Montant (0,75 pt).* Total des actifs nets (1 387 300 €) moins provision et dettes (22 000 + 210 000 + 96 000 + 38 000 + 21 300 = 387 300 €) : **1 000 000 €**. Vérification par le passif : capital 160 000 + réserve légale 16 000 + autres réserves 760 100 + résultat du semestre 63 900 = 1 000 000 €.
- *Détail des éléments transmis (1 pt)* — montants du 30/06/2027 :

| Élément | Brut | Amortissements et dépréciations | Net transmis |
|---|---:|---:|---:|
| Logiciel de conception des vérandas | 36 000 | 21 600 | 14 400 |
| Terrain de l'atelier | 70 000 | | 70 000 |
| Bâtiment (atelier et salle d'exposition) | 420 000 | 147 000 | 273 000 |
| Machines de découpe et de cintrage | 310 000 | 186 000 | 124 000 |
| Véhicules de pose | 128 000 | 76 800 | 51 200 |
| Stocks de profilés et de vitrages | 172 000 | 12 000 | 160 000 |
| Clients | 318 000 | 9 000 | 309 000 |
| Disponibilités | 385 700 | | 385 700 |
| **Actifs transmis** | **1 839 700** | **452 400** | **1 387 300** |
| Provision pour garanties données aux clients | | | – 22 000 |
| Emprunt bancaire | | | – 210 000 |
| Fournisseurs (46 800 envers CORVEYRAN compris) | | | – 96 000 |
| Dettes sociales | | | – 38 000 |
| Impôt sur les bénéfices de la période | | | – 21 300 |
| **Actif net comptable transmis** | | | **1 000 000** |

- *Incidence du dividende de juin 2027 (0,25 pt).* Payé le 25 juin, il a déjà réduit de 120 000 € les autres réserves et la trésorerie de TERRASSELLE. Le bilan du 30 juin en tient compte : il n'y a rien à retrancher de plus, ni de dividende à payer parmi les dettes. Sans cette distribution, l'actif net transmis aurait atteint 1 120 000 €.
- *Ventilation (0,5 pt).* Part rémunérée par des actions CORVEYRAN, correspondant aux 2 000 actions de Mme ROSSAND : 25 % × 1 000 000 = **250 000 €** ; part non rémunérée, correspondant aux 6 000 actions de CORVEYRAN : 75 % × 1 000 000 = **750 000 €** [F01 § 5.1]. Ni harmonisation, ni provision réglementée, ni subvention n'interviennent (annexes 2.1 et 2.2).

---

### 2.5 Rémunération de Mme ROSSAND (5 pts)

**a) Parité, actions nouvelles, capital, prime et actionnariat (3 pts)**
- *Valeurs d'échange et parité exacte (0,5 pt).* Une action CORVEYRAN vaut **118 €**, une action TERRASSELLE **215 €** (annexe 2.4). Leur rapport, **215 / 118**, ne se simplifie pas (118 = 2 × 59 ; 215 = 5 × 43) : 1,8220 action CORVEYRAN par action TERRASSELLE [V méthode du corrigé du sujet zéro, F01 § 4]. Une telle parité ne donne pas d'échange en nombres entiers simples ; le traité retient 9 pour 5, soit 1,8.
- *Actions à rémunérer (0,5 pt).* 8 000 – 6 000 = **2 000**, toutes à Mme ROSSAND : CORVEYRAN ne reçoit rien pour ses 6 000 actions (voir 2.1).
- *Actions nouvelles (0,5 pt).* 2 000 × 9 / 5 = **3 600 actions** CORVEYRAN ; le nombre de 2 000 étant divisible par 5, il n'y a pas de fraction.
- *Capital et prime (0,75 pt).* Augmentation de capital : 3 600 × 25 = **90 000 €**. Prime de fusion : 250 000 (part rémunérée de l'actif net) – 90 000 (nominal) – 5 200 (soulte, voir b) = **154 800 €** [F01 § 4 et § 9]. La base est l'actif net comptable, valeur à laquelle les apports sont inscrits, et non la valeur réelle des actions échangées (2 000 × 215 = 430 000 €).
- *Actionnariat de CORVEYRAN (0,75 pt)* — 43 600 actions après l'opération :

| Actionnaire | Avant : actions | Avant : % | Après : actions | Après : % |
|---|---:|---:|---:|---:|
| Famille CORVEYRAN | 40 000 | 100 % | 40 000 | 91,74 % |
| Mme Claire ROSSAND | – | – | 3 600 | 8,26 % |
| **Ensemble** | **40 000** | **100 %** | **43 600** | **100 %** |

  La famille conserve plus de la moitié des voix : elle contrôle toujours CORVEYRAN (point repris en 2.3).

**b) Soulte, plafond et valeur reçue (2 pts)**
- *Soulte (0,75 pt).* Elle comble l'écart entre ce que Mme ROSSAND apporte et ce qu'elle reçoit en actions : 2 000 × 215 – 3 600 × 118 = 430 000 – 424 800 = **5 200 €**, soit 215 – 1,8 × 118 = 2,60 € par action TERRASSELLE.
- *Plafond (0,5 pt).* Une soulte en espèces est limitée à **10 % du nominal des actions attribuées** [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 3 600 × 25 = **9 000 €**. Avec 5 200 €, elle n'en atteint que 57,78 %.
- *Valeur reçue (0,25 pt).* 424 800 € d'actions + 5 200 € d'espèces = **430 000 €**, exactement la valeur de ses 2 000 actions TERRASSELLE [V méthode du corrigé du sujet zéro, F01 § 4] : l'arrondi de la parité est intégralement compensé.
- *Enjeu fiscal (0,5 pt).* Le CGI ne reconnaît comme fusion qu'une opération dont la soulte reste dans la limite de 10 % du nominal des titres attribués, renonciation de l'absorbante comprise [V CGI art. 210-0 A, I, 1° a et 3°, F02 § 1]. Au-delà, outre l'irrégularité au regard du Code de commerce, le régime de faveur serait perdu : TERRASSELLE serait taxée sur ses 720 000 € de plus-values latentes et CORVEYRAN sur son boni.

---

### 2.6 Boni de fusion (3 pts)

- *Boni (0,5 pt).* Part non rémunérée de l'actif net (750 000 €) – coût des 6 000 actions annulées (351 000 €) = **+ 399 000 €**, écart positif, donc **boni** [V PCG art. 745-1 et 745-2, F01 § 5.2 ; annexe 2.5].
- *Bénéfices conservés depuis l'entrée de CORVEYRAN (0,75 pt).* L'acquisition datant du 1er janvier 2020, tous les résultats du tableau sont postérieurs :

| Calcul | Montant |
|---|---:|
| Bénéfices 2020 à 2026 : 41 000 + 98 000 + 126 100 + 139 000 + 117 000 + 151 000 + 170 000 | 842 100 |
| Bénéfice du premier semestre 2027 | 63 900 |
| **Total des bénéfices depuis 2020** | **906 000** |
| Dividendes payés de 2023 à 2027 : 60 000 + 80 000 + 70 000 + 100 000 + 120 000, tous prélevés sur ces bénéfices | – 430 000 |
| **Bénéfices conservés** | **476 000** |

  *Autre voie* : capital inchangé, aucun apport, aucune réserve ancienne distribuée (annexe 2.2) ; les capitaux propres n'ont donc bougé que sous l'effet des bénéfices et des dividendes : 1 000 000 – 524 000 = **476 000 €**.
- *Ventilation (0,5 pt).* En **résultat financier** : 75 % × 476 000 = **357 000 €** ; en **capitaux propres** : 399 000 – 357 000 = **42 000 €** [V art. 745-2, F01 § 5.2].
- *Nature de la part en capitaux propres (0,5 pt).* Cette part ne provient d'aucun bénéfice réalisé par TERRASSELLE sous le contrôle de CORVEYRAN : elle mesure la décote obtenue lors de l'achat de 2020, 75 % × 524 000 = 393 000 € de capitaux propres acquis pour 351 000 €, soit 42 000 €. La faiblesse du prix reflétait les difficultés de TERRASSELLE en 2019 (annexe 2.2). Ce n'est pas un revenu de 2027 : elle reste hors du résultat. La part de 357 000 €, au contraire, représente des bénéfices produits depuis 2020 et laissés dans TERRASSELLE.
- *Effet du dividende de juin 2027 (0,75 pt).* En versant 120 000 €, TERRASSELLE a réduit d'autant ses capitaux propres, donc l'actif net que reçoit CORVEYRAN et le montant des bénéfices conservés. Sans ce versement, le boni aurait été de 399 000 + 75 % × 120 000 = **489 000 €**, dont 447 000 € en résultat financier. Mais CORVEYRAN a déjà touché ses 90 000 € de dividende, inscrits en produits de participations au premier semestre (annexe 2.6). Comme l'art. 745-2 limite la part du boni portée en résultat aux bénéfices **non distribués**, le même bénéfice n'apparaît pas deux fois, comme dividende puis comme boni. Pour 2027, les produits financiers tirés de TERRASSELLE totalisent 90 000 + 357 000 = **447 000 €**, montant identique à celui d'une fusion sans distribution préalable ; seule leur forme diffère.

L'opération étant enregistrée à la valeur comptable, le boni ignore les 720 000 € de plus-values latentes de TERRASSELLE.

---

### 2.7 Écritures du 1er juillet 2027 (5 pts)

**a) CORVEYRAN : rémunération de Mme ROSSAND et prise en charge du patrimoine (2 pts)**

**S1 — Actions nouvelles et soulte (0,75 pt).** Seuls les droits de Mme ROSSAND (25 %) donnent lieu à émission.

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (25 % × 1 000 000) | 250 000 | |
| 101 Capital (3 600 × 25) | | 90 000 |
| 1042 Primes de fusion | | 154 800 |
| 512 Banques (soulte payée à Mme ROSSAND) | | 5 200 |

**S2 — Patrimoine de TERRASSELLE repris à la valeur comptable (1,25 pt).** Bruts, amortissements et dépréciations distingués (0,75 pt) ; provision et dettes (0,25 pt) ; 4561 crédité de l'actif net entier (0,25 pt).

| Compte | Débit | Crédit |
|---|---:|---:|
| 205 Concessions et droits similaires, brevets, licences, solutions informatiques (logiciel de conception) | 36 000 | |
| 2115 Terrains bâtis (terrain de l'atelier) | 70 000 | |
| 2131 Bâtiments (atelier et salle d'exposition) | 420 000 | |
| 2154 Matériels industriels (machines de découpe et de cintrage) | 310 000 | |
| 2182 Matériel de transport (véhicules de pose) | 128 000 | |
| 31 Matières premières et fournitures (profilés et vitrages) | 172 000 | |
| 411 Clients | 318 000 | |
| 512 Banques | 385 700 | |
| 2805 Amortissements des concessions et droits similaires, solutions informatiques | | 21 600 |
| 28131 Amortissements des bâtiments | | 147 000 |
| 28154 Amortissements des matériels industriels | | 186 000 |
| 28182 Amortissements du matériel de transport | | 76 800 |
| 391 Dépréciations des matières premières et fournitures | | 12 000 |
| 491 Dépréciations des comptes de clients | | 9 000 |
| 1512 Provisions pour garanties données aux clients | | 22 000 |
| 164 Emprunts auprès des établissements de crédit | | 210 000 |
| 401 Fournisseurs (46 800 envers CORVEYRAN compris) | | 96 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 38 000 |
| 444 État – Impôts sur les bénéfices (dernière période de TERRASSELLE) | | 21 300 |
| 4561 Associés – Comptes d'apport en société | | 1 000 000 |
| **Total** | **1 839 700** | **1 839 700** |

**b) CORVEYRAN : sortie des actions TERRASSELLE et boni (1,5 pt)**

**S3 — Titres annulés et boni.** Part non rémunérée imputée sur 4561 et titres sortis (0,75 pt) ; boni réparti entre 768 et 1042 (0,75 pt).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (75 % × 1 000 000) | 750 000 | |
| 261 Titres de participation (6 000 actions TERRASSELLE) | | 351 000 |
| 768 Autres produits financiers (boni : 75 % des bénéfices conservés depuis 2020) | | 357 000 |
| 1042 Primes de fusion (boni : décote d'acquisition) | | 42 000 |

Faute de compte « boni de fusion » dans le PCG, les comptes 768 et 1042 suivent la convention de l'annexe 2.4 [F01 § 5.2, convention de rédaction]. Le compte 4561, débité de 250 000 € (S1) et de 750 000 € (S3) et crédité de 1 000 000 € (S2), est soldé. C'est la détention préalable qui explique S3 : dans une absorption sans lien en capital, S1 aurait porté sur tout l'actif net ; ici, les 75 % non rémunérés remplacent au bilan les titres TERRASSELLE, et la différence constitue le boni [V art. 745-1 et 745-2, F01 § 5].

**c) TERRASSELLE : clôture des comptes (1,5 pt)**

Évalué à la valeur comptable, l'apport fait naître sur CORVEYRAN une créance égale à l'actif net comptable : TERRASSELLE ne constate ni plus-value ni moins-value.

**S6 — Sortie des actifs et des passifs (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – CORVEYRAN (apport) | 1 000 000 | |
| 2805 Amortissements des concessions et droits similaires, solutions informatiques | 21 600 | |
| 28131 Amortissements des bâtiments | 147 000 | |
| 28154 Amortissements des matériels industriels | 186 000 | |
| 28182 Amortissements du matériel de transport | 76 800 | |
| 391 Dépréciations des matières premières et fournitures | 12 000 | |
| 491 Dépréciations des comptes de clients | 9 000 | |
| 1512 Provisions pour garanties données aux clients | 22 000 | |
| 164 Emprunts auprès des établissements de crédit | 210 000 | |
| 401 Fournisseurs | 96 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 38 000 | |
| 444 État – Impôts sur les bénéfices | 21 300 | |
| 205 Concessions et droits similaires, brevets, licences, solutions informatiques | | 36 000 |
| 2115 Terrains bâtis | | 70 000 |
| 2131 Bâtiments | | 420 000 |
| 2154 Matériels industriels | | 310 000 |
| 2182 Matériel de transport | | 128 000 |
| 31 Matières premières et fournitures | | 172 000 |
| 411 Clients | | 318 000 |
| 512 Banques | | 385 700 |
| **Total** | **1 839 700** | **1 839 700** |

**S7 — Capitaux propres attribués aux deux associés (0,25 pt).** Répartition selon les actions détenues (75 % / 25 %).

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 160 000 | |
| 1061 Réserve légale | 16 000 | |
| 1068 Autres réserves | 760 100 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 30/06/2027) | 63 900 | |
| 456 Associés – Opérations sur le capital (CORVEYRAN) | | 750 000 |
| 456 Associés – Opérations sur le capital (Mme ROSSAND) | | 250 000 |
| **Total** | **1 000 000** | **1 000 000** |

**S8 — Règlement des droits et renonciation (0,5 pt).** Mme ROSSAND reçoit de CORVEYRAN 3 600 actions et 5 200 € ; CORVEYRAN, qui renonce à se remettre ses propres actions, voit son droit d'associée s'éteindre contre sa dette d'apport.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (Mme ROSSAND) | 250 000 | |
| 456 Associés – Opérations sur le capital (CORVEYRAN) | 750 000 | |
| 467 Divers comptes débiteurs et produits à recevoir – CORVEYRAN (apport) | | 1 000 000 |

Une fois S6 à S8 passées, plus aucun compte de TERRASSELLE ne présente de solde.

---

### 2.8 Écritures complémentaires chez CORVEYRAN (1,5 pt)

- *Honoraires de fusion (0,75 pt : justification 0,25, écriture 0,5).* Le PCG ouvre trois traitements : frais d'établissement à l'actif, imputation sur la prime de fusion, et charges lorsque la prime ne suffit pas [V PCG art. 212-9, F01 § 7]. CORVEYRAN a choisi l'imputation (annexe 2.4). Comme la fusion donne lieu à émission d'actions, le montant imputé s'entend **après économie d'impôt** [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7] : 18 000 × 75 % = **13 500 €**, que la prime disponible (154 800 + 42 000 = 196 800 €) absorbe sans difficulté. Les 18 000 €, absents du résultat comptable, se déduisent extra-comptablement ; l'IS de 2027 baisse de 4 500 €.

**S4 — Honoraires imputés sur la prime**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (18 000 × 75 %) | 13 500 | |
| 444 État – Impôts sur les bénéfices (18 000 × 25 %) | 4 500 | |
| 512 Banques | | 18 000 |

- *Châssis livrés et impayés (0,5 pt).* La dette de 46 800 € que TERRASSELLE avait envers CORVEYRAN figure désormais au passif de CORVEYRAN (401, reprise en S2), qui détient aussi la créance correspondante (411). Une même société ne peut se devoir à elle-même : la réunion des deux qualités éteint l'obligation par **confusion** [V C. civ. art. 1349, F01 § 8]. Les deux comptes se compensent ; le résultat n'est pas touché.

**S5 — Créance et dette réciproques éteintes**

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de TERRASSELLE envers CORVEYRAN, reprise en S2) | 46 800 | |
| 411 Clients (créance de CORVEYRAN sur TERRASSELLE) | | 46 800 |

- *Autres écritures (0,25 pt).* Rien à reconstituer sur la prime : TERRASSELLE n'avait ni provision réglementée, ni amortissement dérogatoire, ni subvention d'investissement (annexe 2.2). La provision pour garanties est une provision pour risques ; elle a déjà été reprise dans S2.

---

### 2.9 Note de synthèse pour la famille CORVEYRAN (2 pts)

**Capitaux propres au lendemain de la fusion (1 pt)**

| Poste | 30/06/2027 | Effet de la fusion | 01/07/2027 |
|---|---:|---:|---:|
| Capital (43 600 actions de 25 € au lieu de 40 000) | 1 000 000 | + 90 000 | 1 090 000 |
| Primes de fusion | 0 | + 154 800 + 42 000 – 13 500 | 183 300 |
| Réserve légale | 100 000 | | 100 000 |
| Autres réserves | 1 840 000 | | 1 840 000 |
| Résultat de 2027 (premier semestre, puis boni en produits financiers) | 236 000 | + 357 000 | 593 000 |
| **Capitaux propres** | **3 176 000** | **+ 630 300** | **3 806 300** |

Rapprochement : 1 000 000 (actif net reçu) – 351 000 (titres annulés) – 5 200 (soulte) – 13 500 (honoraires nets d'impôt) = 630 300 €. Barème : tableau (0,5), total et rapprochement (0,25), évolution du bilan (0,25).

Évolution du bilan : la ligne « titres TERRASSELLE » (351 000 €) disparaît au profit des biens de TERRASSELLE (532 600 € d'immobilisations nettes, 160 000 € de stocks nets, 309 000 € de créances nettes, 385 700 € de trésorerie) ; la créance de 46 800 € sur TERRASSELLE s'éteint ; une provision pour garanties de 22 000 € est inscrite ; les emprunts bancaires montent de 1 150 000 € à **1 360 000 €**.

**Conséquences pour les parties prenantes (1 pt)**
- *Famille CORVEYRAN et boni (0,25 pt).* 91,74 % du capital au lieu de 100 % : le contrôle est intact, et l'action vaut toujours 118 €, Mme ROSSAND n'ayant reçu que la contre-valeur de ses 25 %. Le boni gonfle le résultat de 2027 de 357 000 €, sans trésorerie, sans impôt et sans lendemain ; avec les 42 000 € portés en prime, il accroît les capitaux propres de 399 000 €. Il faudra le neutraliser, comme le dividende de 90 000 € reçu en juin, pour juger l'activité de l'année et fixer les dividendes.
- *Mme ROSSAND (0,25 pt).* Ses 25 % d'une petite société, qu'elle dirigeait sur le terrain, deviennent 8,26 % d'une société familiale plus grande, plus 5 200 € en espèces. Elle reste associée comme elle le voulait, mais minoritaire, et ses revenus d'associée dépendront de la politique de dividendes décidée par la famille.
- *Créanciers de TERRASSELLE et banque de CORVEYRAN (0,25 pt).* Le prêteur, les fournisseurs, les salariés et les clients de TERRASSELLE bénéficiaires de la garantie de pose s'adressent désormais à CORVEYRAN, dotée de 3 806 300 € de capitaux propres. La banque de CORVEYRAN voit s'ajouter l'emprunt de 210 000 €, mais aussi des actifs et une trésorerie accrue (929 500 € après soulte et honoraires) ; les emprunts représentent toujours 0,36 fois les capitaux propres (0,39 si l'on exclut le boni du résultat).
- *Administration fiscale (0,25 pt).* Les 720 000 € de plus-values latentes ne sont pas taxés en 2027, en échange des engagements de CORVEYRAN : provision pour garanties maintenue au passif, valeurs fiscales de TERRASSELLE conservées pour le terrain et l'actif circulant, amortissements prolongés sur ses bases. CORVEYRAN retranche 357 000 € de boni et 18 000 € d'honoraires de son résultat fiscal et acquitte les 21 300 € d'impôt dus par TERRASSELLE.

---

### Réponses tolérées
- **2.1** : mention, en plus, de la procédure allégée ouverte à partir de 90 % de détention : ni exigée ni sanctionnée (procédure juridique, hors programme).
- **2.3** : sens non étudié, dès lors que le candidat énonce que la valeur comptable s'applique sous contrôle commun dans les deux sens.
- **2.5 a** : parité exacte donnée en décimal (1,8220), si la parité retenue et les 3 600 actions sont exacts.
- **2.5 a** : prime de 160 000 € avant soulte, si la soulte est ensuite prélevée sur la prime de façon cohérente.
- **2.6** : bénéfices conservés obtenus uniquement par la variation des capitaux propres (1 000 000 – 524 000), avec la justification de l'absence d'apport et de distribution de réserves anciennes : item accordé pour moitié.
- **2.7 a, b et c** : S1 et S3 fusionnées (4561 débité de 1 000 000 €) ; S2 et S6 passées par grandes masses, pourvu que bruts, amortissements et dépréciations restent séparés ; terrain en 2111 ; dettes sociales réparties entre 421 et 431.
- **2.7 b** : tout compte de la classe 76 pour la fraction du boni en résultat.
- **2.7 c** : autres comptes de tiers cohérents pour la créance sur CORVEYRAN et les droits des associés ; S7 et S8 réunies.
- **2.8** : honoraires en deux temps (1042 / 512 pour 18 000 €, puis 444 / 1042 pour 4 500 €), ou passage par 6226 Honoraires avant transfert sur la prime.
- **2.9** : toute présentation exacte et cohérente.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : calculée sur la valeur réelle des actions échangées (430 000 – 90 000 – 5 200 = 334 800 €), sur l'actif net entier (1 000 000 – 90 000 – 5 200 = 904 800 €) ou sans déduire la soulte (160 000 €).
- `JUR-R05` Adaptation insuffisante : 14 400 actions émises, comme si les 8 000 actions TERRASSELLE étaient toutes échangées ; dividende de juin 2027 retranché une seconde fois (actif net de 880 000 €) ; boni porté en bloc en résultat ou en prime.
- `JUR-F07` Annexes mal lues : dividendes déduits de la variation des capitaux propres, dont ils sont pourtant déjà sortis (75 % × 46 000 = 34 500 € en résultat) ; plafond de soulte calculé sur le nominal des actions TERRASSELLE (10 % × 2 000 × 20 = 4 000 €, d'où un faux dépassement) ou sur la valeur réelle des actions remises ; reprise de la provision pour litige ignorée dans l'impôt de la dernière période.
- `JUR-F04` S2 et S6 non vérifiées (égalité des débits et des crédits).
- `JUR-F06` Hypothèses tues (comptes du boni, traitement du dividende de juin 2027).
- Propres au cas : valeur réelle adoptée pour satisfaire Mme ROSSAND ; fusion simplifiée jugée possible parce que CORVEYRAN contrôle TERRASSELLE ; boni imposé malgré le régime de faveur ; provision pour garanties taxée chez TERRASSELLE ou reconstituée sur la prime comme une provision réglementée ; plus-value d'apport constatée chez TERRASSELLE ; créance et dette de 46 800 € maintenues chez CORVEYRAN.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1, L. 236-3 I ; PCG art. 710-1, 710-2, 720-1, 740-1 | Définition et effets de la fusion, champ du titre VII, inscription des apports, parité indépendante de leur évaluation | [V] relus le 12/12/2026 ; p. 81-82 | F01 § 1 |
| C. com. L. 236-3 II 1° ; L. 236-11 ; C. civ. art. 1844-5 | Pas d'échange des titres détenus par l'absorbante ; fusion simplifiée réservée à la détention permanente de la totalité ; TUP réservée à l'associé unique | [V] L. 236-3 et L. 236-11 relus le 12/12/2026 | F01 § 1 et § 5.1 ; F02 § 1 |
| PCG art. 741-1, 741-2, 742-1, 743-1, 743-3 | Contrôle commun, sens de l'opération, valeur comptable, exception de l'actif net insuffisant | [V] p. 82-85 ; art. 743-1 relu le 12/12/2026 | F01 § 2 |
| PCG art. 744-2 ; BOI-IS-FUS-10-20-40-20 § 170-180 | Reprise des valeurs comptables, valeurs brutes, amortissements et dépréciations | [V] p. 85 | F01 § 3.2 |
| C. com. L. 236-1, al. 3 ; corrigé du sujet zéro | Soulte limitée à 10 % du nominal des actions attribuées ; égalité des valeurs échangées | [V] relu le 12/12/2026 ; p. imprimée 214 | F01 § 4 |
| PCG art. 745-1, 745-2 | Quote-part non rémunérée ; boni en résultat financier à hauteur des résultats accumulés non distribués, surplus en capitaux propres | [V] p. 86, relus le 12/12/2026 | F01 § 5.1 et § 5.2 |
| Comptes 768 et 1042 pour le boni | Aucun compte dédié dans le PCG 2026 : convention de rédaction | [V] absence de compte ; choix = convention | F01 § 5.2 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais imputés sur la prime de fusion, nets d'impôt | [V] p. 15-16, relu le 12/12/2026 ; recueil p. 103 | F01 § 7 |
| C. civ. art. 1349 | Extinction par confusion des créances réciproques | [V] | F01 § 8 |
| CGI art. 210 A-1, 210 A-2, 210 A-3, 210 C-1 ; BOI-IS-FUS-10-20-30 § 210 et 330 | Plus-values non imposées, provisions transmises imposées seulement si elles deviennent sans objet, engagements de l'absorbante, imposition du résultat de la dernière période (provisions devenues sans objet comprises) | [V] art. 210 A relu le 12/12/2026 | F02 § 1, § 2 et § 4 |
| CGI art. 210 A-1, al. 2 ; BOI-IS-FUS-10-50-20 § 1 | Boni exonéré sous le régime de faveur, déduction extra-comptable de la part en résultat | [V] | F02 § 2 bis |
| CGI art. 210-0 A, I, 1° a et 3°, III | Définition fiscale de la fusion, soulte limitée à 10 % du nominal des titres attribués, y compris en cas de renonciation ; motifs économiques | [V] | F02 § 1 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Obligation de désigner ; récusation demandée par un associé | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Honoraires reçus du groupe d'un associé ; dépendance financière et sauvegardes | `3.1.c` Principes déontologiques | 1,5 |
| 3.3 Conditions d'exercice d'une société de commissaires aux comptes ; signature | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.4 Norme relative aux estimations comptables appliquée au risque fiscal | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Secret professionnel ; responsabilités pénale et disciplinaire ; levée du secret entre commissaires aux comptes | `3.1.e` Mise en cause de la responsabilité | 2 |
| 3.6 Audit légal de RÉGÉVALLE et certification des comptes consolidés des associés | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Impôts et taxes : risques, assertions, composantes du risque d'audit | `3.2.c` Approche par les risques | 2 |
| 3.8 Informations auprès des tiers ; secret de l'avocat | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.9 Procédures ; procédure analytique de la TVA collectée ; recalcul de l'impôt ; feuille de travail | `3.2.d` Démarche d'audit | 3 |
| 3.10 Écritures, caractère significatif, refus de certifier, structure du rapport | `3.2.e` Portée des opinions | 2 |
| 3.11 Étendue et limites des informations publiées ; omissions | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Estimations, incertitude de mesure, erreur d'une période antérieure | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectifs, assurance limitée, vérification d'une omission | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures sur les émissions liées à l'électricité et sur l'eau ; recalculs | `3.4.b` Démarche | 3 |
| 3.15 Avis de conformité assorti d'une observation | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 L'obligation de désigner et la récusation (1,5 pt)

**Obligation de désigner (0,25 pt)** : une SAS doit désigner au moins un commissaire aux comptes si elle dépasse, à la clôture d'un exercice, deux des trois seuils (5 000 000 € de total du bilan, 10 000 000 € de chiffre d'affaires hors taxes, 50 salariés) [V L. 227-9-1 al. 2 ; D. 221-5]. À la clôture de 2025, RÉGÉVALLE les dépasse tous les trois (16 400 000 €, 23 100 000 €, 71 salariés) : la désignation est **obligatoire**. Elle relève de la décision collective des associés [V L. 227-9 al. 2], pour **six exercices**, de 2026 à 2031 ; le mandat de trois exercices n'est pas ouvert à une désignation imposée par les seuils [V L. 821-44 al. 1, L. 821-46].

**La récusation (0,75 pt)**
- **Qui** : un ou plusieurs associés représentant **au moins 5 % du capital**, le comité d'entreprise, le ministère public et, pour les entités dont les titres sont admis sur un marché réglementé, l'AMF [V L. 821-49 al. 1].
- **Comment et quand** : demande **en justice**, présentée **dans les trente jours de la désignation** [V L. 821-49 al. 1 ; R. 821-176].
- **Motif** : un **juste motif**, c'est-à-dire un élément de nature à faire douter de la capacité du commissaire aux comptes à exercer sa mission avec indépendance et compétence [S]. Une **divergence d'appréciation** sur un traitement comptable ou sur une procédure de contrôle **ne peut constituer un motif fondé** [V L. 821-49 al. 3].
- **Effet** : s'il est fait droit à la demande, un nouveau commissaire aux comptes est **désigné en justice** ; sa mission prend fin lorsque les associés désignent un nouveau commissaire aux comptes [V L. 821-49 al. 4].

**Application (0,5 pt)**
- **En juin 2026** : MOULINEL détient 50 % du capital, bien plus que 5 % ; sa lettre du 02/06/2026 intervient le 21e jour après la désignation du 12/05/2026 : le délai (jusqu'au 11/06/2026) était respecté, sous réserve de saisir la juridiction à temps. L'unanimité de la décision ne prive pas un associé de ce droit [S, lecture du texte].
- Les « positions favorables » chez CASTRÉVIA Injection sont deux traitements comptables jugés conformes : c'est une **divergence d'appréciation**, motif **non fondé**. Le fait d'être commissaire aux comptes d'une filiale de l'autre associé n'est pas en soi un juste motif ; il pouvait le devenir avec la **dépendance financière** du cabinet envers ce groupe (question 3.2), si le cabinet ne l'avait pas analysée ni assortie de sauvegardes : la demande avait une chance sérieuse sur ce seul terrain, le juge appréciant [S].
- **En janvier 2027** : le délai de trente jours est expiré : la récusation **ne peut plus être demandée**. Seul un **relèvement de fonctions** en justice, pour **faute ou empêchement**, resterait possible, ce que rien n'établit ici [V L. 821-50].

**Réponses tolérées**
- Le juste motif présenté sans définition, si la règle de la divergence d'appréciation est appliquée : points complets.
- « Comité social et économique » au lieu de « comité d'entreprise » : points complets.
- Une conclusion contraire (la dépendance envers le groupe d'un associé, sans lien direct avec RÉGÉVALLE, ne suffirait pas à constituer un juste motif), si elle est argumentée : points complets.

**Erreurs fréquentes**
- Admettre une révocation par décision des associés, ou appliquer le délai de trente jours à compter de la lettre (`JUR-A01`).
- Développer la procédure devant le président du tribunal de commerce (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 227-9, L. 227-9-1, D. 221-5, L. 821-44, L. 821-46 | Seuils ; désignation ; durée | [V] | F09 § 3.3, § 3.5, § 21 |
| C. com. L. 821-49, R. 821-176, L. 821-50 | Récusation : titulaires, délai, motif, effet ; relèvement | [V] (relus le 12/12/2026) ; définition du juste motif et application : [S] | F09 § 3.7, § 21, § 36 |

### 3.2 Les honoraires reçus du groupe CASTRÉVIA (1,5 pt)

**Analyse (0,75 pt)**
- **Règle** : le total des honoraires reçus d'une entité dont les comptes sont certifiés et des entités qui la contrôlent ou qu'elle contrôle **ne doit pas créer de dépendance financière** ; ce risque existe lorsque ces honoraires représentent une **part significative** du chiffre d'affaires du commissaire aux comptes ; il met alors en place des **mesures de sauvegarde** appropriées et, en cas de difficulté sérieuse, saisit la H2A pour avis [V code de déontologie art. 36 I].
- **Mandat de CASTRÉVIA Injection** : honoraires de l'entité certifiée et de sa société mère : 88 000 + 620 000 = **708 000 €**, soit **11,1 %** du chiffre d'affaires du cabinet ; avec les deux autres filiales, **1 120 000 €**, soit **17,5 %** ; avec la mission proposée pour 2027, 1 420 000 €, soit **22,2 %**. Une telle part est **significative** : risque de dépendance financière, que le vocabulaire international range parmi les menaces d'**intérêt personnel** [S, qualification].
- **Mandat de RÉGÉVALLE** : RÉGÉVALLE ne verse que 86 000 € (1,3 %) et aucun de ses associés ne la contrôle seul : l'art. 36 ne joue pas directement. Mais le commissaire aux comptes tient compte des **liens financiers et professionnels** avec les personnes liées à l'entité certifiée [V A. 821-55 § 18-19] : CASTRÉVIA désigne la directrice générale qui établit les comptes et refuse la provision fiscale, et le cabinet dépend de ce groupe pour près d'un cinquième de son activité. Un tiers objectif, raisonnable et informé, comme MOULINEL, peut douter que le cabinet ose contredire la direction issue de CASTRÉVIA : l'**indépendance en apparence** est en cause [V code de déontologie art. 5 II ; A. 821-55 § 03, § 11]. Le courriel du directeur financier (« je compte sur votre collaboration », annexe 3.4) montre que le risque n'est pas théorique.

**Sauvegardes et maintien du mandat (0,75 pt)**
- Pour chaque risque, une mesure **suffisante** et qui préserve l'indépendance aux yeux du tiers [V A. 821-55 § 27-29] :
  - **ne pas accepter** la mission de consolidation proposée par CASTRÉVIA SA pour 2027, ou n'en accepter qu'une partie qui ne fasse pas croître la dépendance [V A. 821-55 § 15, § 30] ;
  - maintenir des **équipes distinctes** (déjà le cas) et faire **revoir** le dossier de RÉGÉVALLE, en particulier la provision fiscale et l'opinion, par un associé qui n'intervient pas pour CASTRÉVIA [S] ;
  - **informer** les deux associés et le président de RÉGÉVALLE de l'analyse et des mesures [V A. 821-55 § 38-39] ;
  - **documenter** l'analyse [V A. 821-55 § 41-43] ; saisir la H2A pour avis en cas de difficulté sérieuse [V code de déontologie art. 19 II, art. 36 I].
- **Conclusion** : le cabinet peut **maintenir** son mandat auprès de RÉGÉVALLE avec ces sauvegardes ; il refuse toute transmission d'informations au directeur financier (question 3.5) et tire seul les conséquences des anomalies relevées (question 3.10), ce qui démontre son impartialité. S'il acceptait la nouvelle mission ou si aucune sauvegarde ne suffisait, il devrait mettre fin à la mission [V code de déontologie art. 5 III ; A. 821-55 § 34].

**Réponses tolérées**
- Une analyse en termes de conflit d'intérêts entre les deux associés, conduisant aux mêmes sauvegardes : points complets.
- Un raisonnement qui applique l'art. 36 aux honoraires de tout le groupe CASTRÉVIA, sans distinguer les deux mandats : 0,5 pt sur 0,75 pour l'analyse.

**Erreurs fréquentes**
- Réciter une liste de principes sans chiffrer la part des honoraires ni l'appliquer (`JUR-A06`).
- Appliquer les règles d'indépendance de l'expert-comptable (`JUR-A03`) ; conclure d'emblée à la démission (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 5, 19, 36 ; A. 821-55 § 03, § 11, § 15, § 18-19, § 27-30, § 34, § 38-43 | Dépendance financière ; liens avec les personnes liées ; tiers objectif ; sauvegardes ; fin de la mission | [V] (art. 36 relu le 12/12/2026) ; caractère significatif et qualification d'intérêt personnel : [S] | F10 § 12, § 13, § 29 |

### 3.3 L'exercice du commissariat aux comptes en société (1,5 pt)

**Conditions (0,75 pt)**
- La profession est exercée par des personnes physiques ou des **sociétés inscrites sur la liste** établie par la H2A [V L. 821-13 I].
- Pour être inscrite, une société doit remplir trois conditions [V L. 821-16] : 1° la **majorité des droits de vote** est détenue par des commissaires aux comptes inscrits ; 2° ses **dirigeants** (président, directeur général…) sont des commissaires aux comptes inscrits ; 3° la **majorité au moins des membres** de ses organes de gestion, d'administration, de direction ou de surveillance sont commissaires aux comptes.
- Société aussi inscrite à l'ordre : ses experts-comptables doivent détenir **plus des deux tiers des droits de vote**, aucun tiers ne doit détenir une part des droits de vote de nature à mettre en péril l'exercice de la profession, et ses représentants légaux sont experts-comptables [V ord. 45-2138 art. 7 II].

**Exercice des missions (0,25 pt)** : les missions sont exercées **au nom de la société** par des commissaires aux comptes **personnes physiques, associés, actionnaires ou dirigeants**, qui **signent le rapport** [V L. 821-25 al. 1] ; pour la certification des informations en matière de durabilité, le signataire est inscrit sur la liste correspondante [V L. 821-26].

**Application (0,5 pt)**
- Droits de vote des commissaires aux comptes : **56 %**, majorité respectée ; des experts-comptables : 56 + 34 = **90 %**, plus des deux tiers ; les salariés, avec 10 %, ne peuvent mettre en péril l'exercice de la profession.
- Présidente et directeur général commissaires aux comptes ; comité de direction : **3 membres sur 5** commissaires aux comptes, majorité respectée.
- Mme ARBARÈDE, associée et inscrite sur les deux listes, signe les rapports.
- L'affirmation de MOULINEL est donc **inexacte** : la loi n'exige pas que tout le capital appartienne à des commissaires aux comptes, mais que ceux-ci détiennent la majorité des droits de vote et dirigent la société. Le cabinet peut certifier les comptes de RÉGÉVALLE [S, application].

**Réponses tolérées**
- La condition des deux tiers propre aux sociétés d'expertise comptable non citée : points complets si les trois conditions du Code de commerce sont appliquées.

**Erreurs fréquentes**
- Exiger que tous les associés soient commissaires aux comptes, ou raisonner sur le seul capital (`JUR-A01`).
- Décrire les formalités d'inscription ou les instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-13, L. 821-16, L. 821-25, L. 821-26 ; ord. 45-2138 art. 7 | Inscription ; droits de vote ; dirigeants ; organes ; signature ; société d'expertise comptable | [V] (L. 821-16 et L. 821-25 relus le 12/12/2026) ; application : [S] | F09 § 3.1, § 17, § 18, § 36 |

### 3.4 La norme relative aux estimations comptables (1,5 pt)

**Norme (0,25 pt)** : la NEP relative à l'**audit des estimations comptables et des informations y afférentes fournies dans l'annexe** (annexe 3.2). Le risque fiscal est une **estimation comptable** : son montant comporte une incertitude (issue de la contestation, sort de 2025, régularisation de 2026) ; l'absence de provision est une décision prise sur la base d'une évaluation implicite (§ 05).

**Application (1,25 pt)**
- **Comment la direction a apprécié l'incertitude (0,25 pt)** : le cabinet s'enquiert de la manière dont la direction apprécie le degré d'incertitude et y répond (§ 13). Ici, elle n'a établi **aucune estimation** : elle s'en tient à sa contestation et ne s'est pas interrogée sur 2025 et 2026. Elle n'a donc pas mis en œuvre les **moyens appropriés** (§ 20).
- **Procédures complémentaires (0,25 pt)** : le cabinet lui a demandé d'examiner toutes ses livraisons de 2025 et de 2026, de rechercher des attestations de réception et d'obtenir l'analyse de son avocat (§ 21 ; annexes 3.3 et 3.5).
- **Estimation du cabinet et hypothèses importantes (0,5 pt)** : faute d'estimation de la direction, le cabinet établit la sienne (§ 21) : **519 920 €**, dans une **fourchette de 459 200 € à 554 720 €**, dont chaque borne est étayée par un élément (proposition de rectification, réponse de l'avocat, attestations obtenues) (§ 24). Les **hypothèses importantes** (§ 09) sont le maintien des rappels de 2024 hors les 150 000 € couverts, l'application de la même méthode à 2025 et la régularisation de 2026 : la seule hypothèse sur 2024 fait varier l'estimation de 34 800 € (266 800 – 232 000), soit 0,58 fois le seuil.
- **Annexe et biais (0,25 pt)** : l'amplitude de la fourchette (95 520 €, 1,59 fois le seuil) rend l'**information de l'annexe** sur l'incertitude indispensable (§ 24), que la direction refuse. Le refus de provisionner « pour ne pas reconnaître la dette » et l'opposition initiale de la directrice générale à la lettre à l'avocat sont des **indices de biais**, consignés au dossier avec l'évaluation des risques, les procédures et les jugements importants (§ 30).

**Réponses tolérées**
- L'estimation présentée comme la seule « meilleure estimation » du plan comptable général, sans fourchette, si l'incertitude et l'annexe sont discutées : points complets sauf 0,25 pt sur la partie relative à l'estimation.

**Erreurs fréquentes**
- Citer un numéro de norme au lieu d'appliquer l'extrait (`JUR-A06`).
- Considérer que l'absence de provision dispense le commissaire aux comptes d'apprécier l'estimation (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP estimations (A. 821-82) § 02, 05, 09, 13, 20, 21, 24, 30 | Objet ; estimation ; hypothèse importante ; incertitude ; moyens de la direction ; estimation du commissaire aux comptes ; fourchette ; documentation | [V] (texte relu le 12/12/2026) ; application : [S] | F11 § 17.1, § 23.1, § 41 |

### 3.5 Le secret professionnel et les deux demandes (2 pts)

**Le secret (0,5 pt)** : les commissaires aux comptes, leurs collaborateurs et experts sont astreints au **secret professionnel** pour les faits, actes et renseignements connus dans l'exercice de leur profession [V L. 821-35 al. 1]. Ils ne communiquent les informations qu'ils détiennent qu'aux personnes **légalement qualifiées** pour en connaître et n'y dérogent que dans les cas prévus par la loi ; ils font preuve de prudence et de discrétion pour les informations relatives à des entités pour lesquelles ils n'ont pas de mission [V code de déontologie art. 9].

**Demande du directeur financier de CASTRÉVIA SA (0,5 pt)** : **refus**. M. TRÉPAUD n'est ni dirigeant de RÉGÉVALLE ni commissaire aux comptes : aucune levée du secret ne le vise [V L. 821-35]. La qualité d'associé à 50 % ou de société consolidante ne lui donne pas accès aux feuilles de travail, propriété du cabinet ; les associés reçoivent les comptes, le rapport du commissaire aux comptes et les documents que la société leur communique dans le cadre des décisions collectives [S]. Les liens d'affaires du cabinet avec CASTRÉVIA n'y changent rien : les informations obtenues chez RÉGÉVALLE restent couvertes par le secret envers les autres clients du cabinet et ne peuvent servir à ses autres missions [V L. 821-35 al. 1 ; code de déontologie art. 9 al. 1 ; S]. Mme ARBARÈDE répond par écrit, sans rien révéler, et documente la demande (question 3.2).

**Responsabilités en cas de transmission (0,5 pt)**
- **Pénale** : violation du secret professionnel, réprimée par l'art. 226-13 du code pénal, applicable aux commissaires aux comptes [V L. 821-7 dernier al.] ; peines du code pénal non relues [?].
- **Disciplinaire** : manquement aux conditions légales d'exercice, donc **faute disciplinaire** [V L. 821-70 I 1° ; qualification S], exposant Mme ARBARÈDE et le cabinet à des **sanctions professionnelles prononcées par la H2A** : avertissement, blâme, interdiction d'exercer pour trois ans au plus, radiation, sanction pécuniaire [V L. 821-71].
- **Civile**, en outre, si RÉGÉVALLE ou MOULINEL en subissait un préjudice [V L. 821-37].

**Demande d'ORBANNE Audit (0,5 pt)** : lorsqu'une personne morale établit des comptes consolidés, les commissaires aux comptes de la **personne consolidante** et ceux des **personnes consolidées** sont, les uns à l'égard des autres, **libérés du secret** [V L. 821-35 al. 3]. RÉGÉVALLE est comprise dans les comptes consolidés de CASTRÉVIA SA, dont ORBANNE Audit est le commissaire aux comptes : Mme ARBARÈDE **peut lui répondre** (appréciation du risque, estimation, anomalies non corrigées), par écrit et en limitant sa réponse à ce qui est utile à la certification des comptes consolidés [S] ; la même levée vaudrait envers le commissaire aux comptes de la société de tête du groupe MOULINEL. ORBANNE Audit reste elle-même tenue au secret envers la direction de CASTRÉVIA [V L. 821-35 al. 1].

**Réponses tolérées**
- La responsabilité civile non citée : points complets si les deux autres sont exactes.

**Erreurs fréquentes**
- Admettre la transmission au directeur financier au motif que CASTRÉVIA est associée ou consolide RÉGÉVALLE (`JUR-A01`).
- Refuser de répondre à ORBANNE Audit (`JUR-A01`) ; détailler la procédure de mise en cause (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-35, L. 821-7, L. 821-37, L. 821-70, L. 821-71 ; code de déontologie art. 9 | Secret ; levée entre commissaires aux comptes d'un ensemble consolidé ; responsabilités | [V] (relus le 12/12/2026) ; peines de l'art. 226-13 C. pén. : [?] ; application : [S] | F09 § 7.3, § 21, § 36 ; F10 § 7, § 24, § 29 |

### 3.6 L'audit de RÉGÉVALLE et les comptes consolidés des associés (1,5 pt)

**Objectif de l'audit légal de RÉGÉVALLE (0,75 pt)** : le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les **comptes annuels de RÉGÉVALLE** sont réguliers et sincères et donnent une image fidèle du résultat, de la situation financière et du patrimoine [V L. 821-53 al. 1]. Il exprime une opinion sur les comptes **pris dans leur ensemble**, avec une **assurance raisonnable**, élevée mais non absolue, qu'ils ne comportent pas d'anomalies significatives, appréciées au seuil propre à RÉGÉVALLE (60 000 €) [V NEP principes § 08]. Cette mission légale résulte du dépassement des seuils par RÉGÉVALLE elle-même ; le rapport est destiné à ses associés, qui statuent sur les comptes, et sert à tous les utilisateurs de ses comptes : les deux associés, mais aussi ses banques, ses clients et fournisseurs, ses salariés, l'administration. Elle ne garantit pas la viabilité ni la qualité de la gestion [V L. 821-55].

**Certification des comptes consolidés des associés (0,5 pt)** : les commissaires aux comptes de CASTRÉVIA SA et de la société de tête du groupe MOULINEL certifient que **les comptes consolidés de chaque groupe** donnent une image fidèle de l'**ensemble** constitué par les entités comprises dans la consolidation [V L. 821-53 al. 2]. Leur opinion porte sur un autre objet, à un autre seuil (celui du groupe) ; elle est délivrée notamment après examen des travaux des commissaires aux comptes des entités consolidées, et leurs investigations peuvent s'étendre à toutes ces entités [V L. 821-53 al. 3, L. 821-61 al. 1]. Ils ne peuvent pas **remplacer** le commissaire aux comptes de RÉGÉVALLE : leurs travaux ne certifient pas ses comptes annuels, qu'elle doit faire certifier en propre.

**Réponse au président et place de la demande d'ORBANNE Audit (0,25 pt)** : l'audit de RÉGÉVALLE **ne sert pas surtout** aux associés ; leurs commissaires aux comptes **utilisent** ses résultats comme un élément de leur propre certification. C'est le sens de la demande d'ORBANNE Audit, que la levée du secret permet de satisfaire (question 3.5), sans que le cabinet se prononce sur les comptes consolidés de CASTRÉVIA SA.

**Réponses tolérées**
- La distinction présentée par l'objet (comptes annuels ou comptes consolidés) et par les destinataires, sans le seuil : points complets.

**Erreurs fréquentes**
- Décrire les particularités techniques de la démarche sur des comptes consolidés (hors programme) (`JUR-A05`).
- Présenter la certification comme une garantie (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-55, L. 821-61 ; NEP principes § 08 | Certification des comptes annuels et des comptes consolidés ; assurance raisonnable ; absence de garantie | [V] (L. 821-53 relu le 12/12/2026) ; application : [S] | F09 § 6, § 21 ; F11 § 1.1, § 26.3 |

### 3.7 Impôts et taxes : risques et assertions (2 pts)

**a. Risques d'anomalies significatives et assertions (1,25 pt ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| TVA due sur des livraisons intracommunautaires sans justificatif du transport, non provisionnée | Enlèvements par les transporteurs des clients ; proposition de rectification ; mêmes défauts en 2025 et 2026 | Exhaustivité et évaluation des provisions ; réalité des exonérations (flux) |
| Ventes françaises facturées sans TVA | Code fiscal attribué à la création du compte client, jamais rapproché de l'adresse | Exhaustivité et mesure de la TVA collectée ; classification des ventes |
| Dette (ou créance) d'impôt sur les sociétés mal calculée | Calcul de la comptable non revu | Mesure ; évaluation et existence de la créance ; exhaustivité des réintégrations |
| Ventes de fin décembre enlevées en janvier | Enlèvements à Arbent par les clients | Séparation des exercices ; réalité du chiffre d'affaires ; existence des stocks et des créances |
| Litige fiscal absent de l'annexe | Refus de la direction | Exhaustivité, présentation et intelligibilité de l'annexe |
| TVA à décaisser différente des déclarations | Déclarations établies à partir de la balance | Exhaustivité ; existence des dettes fiscales |

**b. Composantes du risque d'audit (0,75 pt)**
- **Risque inhérent élevé** : livraisons intracommunautaires représentant 36,0 % du chiffre d'affaires (8 850 000 / 24 600 000) ; justification dépendant des clients et de leurs transporteurs ; contrôle fiscal en cours ; estimation très incertaine ; direction qui refuse de provisionner (indices de biais) [V NEP risques ; F11 § 4.1].
- **Risque lié au contrôle élevé** : aucun rapprochement entre code fiscal et adresse de livraison, documents de transport classés sur papier par la logistique et jamais transmis à la comptabilité, comptable unique dont les déclarations et le calcul de l'impôt ne sont pas revus.
- **Risque de non-détection** : le risque d'anomalies significatives étant élevé, le cabinet doit ramener le risque de non-détection à un niveau **faible** par des **procédures de substance étendues** (examen exhaustif des livraisons intracommunautaires plutôt qu'un échantillon, travaux à la date de clôture, informations de l'avocat), sans s'appuyer sur des contrôles de l'entité défaillants [V NEP principes ; F11 § 4.1].

**Réponses tolérées**
- D'autres risques tirés des annexes, correctement reliés à des assertions.
- « Existence » employée pour la provision au lieu d'« exhaustivité », si le raisonnement porte sur l'omission : 0,25 pt de moins au plus.

**Erreurs fréquentes**
- Confondre réalité (flux) et existence (soldes), ou citer des assertions sans lien avec le cas (`JUR-A01`, `JUR-A06`).
- Analyser la règle fiscale au lieu de l'auditer (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 37-40 ; NEP éléments probants § 9 | Composantes du risque ; risque inhérent élevé ; assertions | [V] ; application : [S] | F11 § 4.1, § 4.3 |

### 3.8 L'avocat et les informations auprès des tiers (1,5 pt)

**Droit et limites (0,75 pt)**
- Le commissaire aux comptes peut **recueillir toutes informations utiles** auprès des **tiers qui ont accompli des opérations pour le compte** de l'entité ; ce droit ne s'étend pas à la communication des **pièces, contrats et documents** détenus par ces tiers, sauf autorisation par **décision de justice** (président du tribunal de commerce statuant en référé) [V L. 821-61 al. 2 ; D. 821-175].
- Le **secret professionnel** ne peut lui être opposé, **sauf par les auxiliaires de justice** [V L. 821-61 al. 3].
- Lorsqu'il identifie un litige susceptible d'engendrer un risque d'anomalies significatives, il **demande à la direction d'obtenir de ses avocats** des informations et de les lui communiquer [V NEP applications spécifiques § 7].

**Appréciation de la réponse du 18/01/2027 (0,25 pt)** : l'avocat est un auxiliaire de justice [S, qualification non relue] : il peut opposer son secret à une **demande directe** du cabinet ; sa réponse est **fondée**. RÉGÉVALLE, elle, ne peut opposer aucun secret : la proposition de rectification, la contestation, les courriers et les factures de l'avocat qu'elle détient sont communicables sur place [V L. 821-60].

**Démarche et défaut de réponse (0,5 pt)**
- La demande passe par la **direction** : lettre signée par le président (28/01/2027), qui demande à l'avocat de répondre directement au cabinet [V NEP applications spécifiques § 7]. L'opposition initiale de la directrice générale est sans effet, puisque le président représente la société ; un refus de la direction de solliciter l'avocat ou de transmettre sa réponse aurait conduit le cabinet à en tirer les conséquences dans son rapport [V NEP applications spécifiques § 8].
- **À défaut de réponse** : relances par la direction ; autres procédures (lecture de la contestation et de la correspondance avec l'administration, entretien avec la direction, déclarations écrites) ; si les éléments restent insuffisants pour apprécier l'issue du litige, **limitation** des travaux, dont le cabinet tire les conséquences dans son rapport (réserve pour limitation si l'incidence est circonscrite, impossibilité de certifier sinon) [V NEP applications spécifiques § 8 ; NEP rapport § 11, § 14]. Ici, la réponse du 12/02/2027 est parvenue : elle est un élément probant parmi d'autres, à corroborer (question 3.4).

**Réponses tolérées**
- L'avocat qualifié de tiers ayant agi pour le compte de RÉGÉVALLE, si la limite du secret des auxiliaires de justice est appliquée : points complets.

**Erreurs fréquentes**
- Affirmer que le cabinet peut exiger de l'avocat ses analyses, ou saisir d'emblée le juge (`JUR-A01`, `JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61, D. 821-175 | Informations auprès des tiers ; pièces ; secret des auxiliaires de justice | [V] (relus le 12/12/2026) | F09 § 5, § 21 ; F11 § 2, § 23.2 |
| NEP applications spécifiques § 7-8 ; NEP rapport § 11, § 14 | Demande à la direction d'interroger ses avocats ; conséquences d'un refus ; limitation | [V] ; qualification de l'avocat : [S] | F11 § 12.4, § 22 |

### 3.9 Procédures, recalculs et feuille de travail (3 pts)

**Procédures en réponse aux risques (1,5 pt : 0,25 pt par procédure reliée à son assertion, dans la limite de 1,5 pt)**
- **Rapprochement** des déclarations mensuelles de TVA avec la comptabilité (TVA collectée, déductible, à décaisser ; bases taxables et exonérées) et de l'état récapitulatif des clients avec les ventes exonérées — *exhaustivité, mesure, existence des dettes*.
- **Procédure analytique** de la TVA collectée à partir d'une donnée indépendante (fichier des livraisons) — *exhaustivité, classification* (calcul ci-dessous).
- **Inspection** des documents de transport d'un échantillon de livraisons intracommunautaires de 2026, puis extension à toutes les livraisons ; contrôle de la validité des numéros d'identification des clients — *réalité des exonérations, évaluation du risque*.
- **Examen des enlèvements** de la fin décembre et du début janvier, rapprochés des factures et des sorties de stock — *séparation des exercices*.
- **Recalcul** de l'impôt sur les sociétés et **rapprochement** des acomptes avec le relevé du compte fiscal — *mesure, existence de la créance*.
- **Lecture** de la proposition de rectification, de la contestation et de la correspondance avec l'administration ; examen des procès-verbaux des décisions des associés — *exhaustivité et évaluation de la provision*.
- **Demande d'informations** à l'avocat par l'intermédiaire de la direction (question 3.8) — *évaluation*.
- **Déclarations écrites** de la direction sur les litiges, les estimations et l'absence d'autres contrôles ou réclamations — *corroboration* [V NEP déclarations] ; **contrôle de l'annexe** — *présentation*.

**Procédure analytique de la TVA collectée (0,5 pt)**

| Élément | Montant |
|---|---:|
| Chiffre d'affaires réalisé avec des clients établis en France (fichier des livraisons) | 15 990 000 |
| Attente : 15 990 000 × 20 % | 3 198 000 |
| TVA collectée comptabilisée (= déclarations) | 3 150 000 |
| Écart (comptabilisé – attente) | – 48 000 |
| Écart en % de l'attente | – 1,5 % |
| Écart acceptable | 15 000 |

L'écart représente **3,2 fois** l'écart acceptable : la procédure ne corrobore pas le poste et l'écart doit être **expliqué**. Il correspond exactement à la TVA d'une vente de **240 000 €** à un client d'Oyonnax codé « UE exonéré » (240 000 × 20 % = 48 000) : TVA collectée **omise**, corrigée par la direction (écriture X4). La procédure révèle la faiblesse de l'attribution des codes fiscaux.

**Recalcul de l'impôt sur les sociétés (0,5 pt)** : résultat fiscal = 540 000 + 80 000 – 20 000 = **600 000 €** ; impôt dû = 600 000 × 25 % = **150 000 €**, contre 130 000 € comptabilisés (la comptable a omis les réintégrations) : impôt sous-évalué de **20 000 €**. Acomptes de 290 000 € : créance réelle de **140 000 €**, au lieu de 160 000 € au bilan.

**Feuille de travail relative au contrôle fiscal (0,5 pt)** : identification (entité, exercice, cycle, préparateur, date, revue par Mme ARBARÈDE) ; objectif et assertions (exhaustivité, évaluation, présentation) ; documents examinés (proposition de rectification, contestation, réponse de l'avocat, examen des livraisons de 2025 et 2026, attestations) ; évaluation du risque inhérent et du risque lié au contrôle, procédures mises en œuvre et lien avec ce risque, indices de biais de la direction, jugements importants [V NEP estimations § 30] ; calcul de l'estimation (519 920 €) et de la fourchette ; anomalie relevée et position de la direction ; conclusion et renvoi à la note de synthèse [S, contenu usuel].

**Réponses tolérées**
- D'autres procédures adaptées aux annexes, correctement reliées à leur assertion.
- L'écart rapporté au chiffre d'affaires (48 000 / 20 % = 240 000 € de ventes françaises sans TVA) plutôt qu'à l'attente : points complets.

**Erreurs fréquentes**
- Calculer l'attente sur le chiffre d'affaires codé « France 20 % » (15 750 000), ce qui ne fait apparaître aucun écart (`JUR-F07`).
- Recalculer l'impôt sans les réintégrations ou sur le résultat net (`JUR-F02`).
- Proposer des procédures générales sans lien avec les annexes (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 10 ; NEP procédures analytiques ; NEP déclarations ; NEP estimations § 30 | Techniques de contrôle ; procédure analytique ; déclarations écrites ; documentation | [V] ; contenu de la feuille de travail : [S] | F11 § 6.2, § 12.3, § 18.1, § 41 |

### 3.10 Écritures, caractère significatif et opinion (2 pts)

**Écritures de correction au 31/12/2026 (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6815 | Dotations aux provisions d'exploitation | 519 920 | |
| | 1523 | Provisions pour impôts | | 460 000 |
| | 1514 | Provisions pour amendes et pénalités | | 59 920 |

Libellé : provision pour le rappel de TVA sur les livraisons sans justificatif du transport et pour les intérêts de retard et majorations (écriture X1, équilibrée à 519 920 €). L'obligation existe à la clôture (livraisons de 2024 à 2026 sans justificatif, règle F1) et la sortie de ressources est probable ; la provision est évaluée à la meilleure estimation [V PCG art. 322-2, 323-2].

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 701 | Ventes de produits finis | 420 000 | |
| | 411 | Clients | | 420 000 |
| | 355 | Produits finis | 294 000 | |
| | 71355 | Produits finis (variation des stocks de produits) | | 294 000 |

Libellé : annulation de la vente enlevée le 04/01/2027 et réintégration des granulés en stock (écriture X2, équilibrée à 714 000 €).

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6951 | Impôts dus en France | 20 000 | |
| | 444 | État - Impôts sur les bénéfices | | 20 000 |

Libellé : complément d'impôt sur les sociétés de 2026 (écriture X3, équilibrée à 20 000 €). La correction acceptée de la vente au client d'Oyonnax (débit 411 et crédit 44571 pour 48 000 €, écriture X4) est sans incidence sur le résultat. Les incidences fiscales des écritures X1 et X2 sont ignorées (hypothèse de l'énoncé).

**Caractère significatif (0,5 pt)**

| Anomalie non corrigée | Montant | Rapport au seuil (60 000) |
|---|---:|---:|
| Provision pour risque fiscal | 519 920 | 8,67 |
| Séparation des exercices (420 000 – 294 000) | 126 000 | 2,10 |
| Impôt sur les sociétés | 20 000 | 0,33 |
| **Total sur le résultat net** | **665 920** | **11,10** |

L'anomalie sur l'impôt, inférieure au seuil, s'apprécie **en cumul** avec les autres [V NEP anomalies § 14] ; s'y ajoute l'**absence d'information** sur le litige dans l'annexe, significative par sa nature. Le résultat avant impôt passe de 540 000 € à **– 105 920 €** et le résultat net de 410 000 € à **– 255 920 €** (hors incidence fiscale des corrections) : 162,4 % du résultat net du projet ; les capitaux propres diminuent de 10,6 %.

**Opinion (0,75 pt)** : anomalies **significatives non corrigées** : la certification sans réserve est exclue. Une réserve pour désaccord suppose des incidences **clairement circonscrites** et une formulation **suffisante** pour que l'utilisateur fonde son jugement [V NEP rapport § 09-10]. Ce n'est pas le cas : les anomalies, cumulées, **inversent le résultat** (bénéfice en perte) ; elles touchent le chiffre d'affaires, les stocks, les créances, les provisions, les dettes fiscales et l'annexe ; le risque porte sur le régime fiscal de livraisons qui représentent 36,0 % du chiffre d'affaires ; enfin, le commissaire aux comptes ne peut pas fournir lui-même l'information sur le litige que la direction refuse de donner [V NEP rapport § 07]. Une réserve laisserait l'utilisateur devant des comptes dont l'image d'ensemble est faussée : **refus de certifier** pour désaccord [V NEP rapport § 12-13]. Ses motifs sont communiqués au préalable au président et à la directrice générale [V NEP rapport § 06].

**Structure du rapport (0,25 pt)** : opinion (refus de certifier) ; fondement de l'opinion (référentiel d'audit, indépendance ; motifs du refus, chiffrés : provision non constituée, séparation des exercices, impôt, information omise) ; justification des appréciations ; vérification du rapport de gestion et des documents adressés aux associés ; responsabilités de la direction et du commissaire aux comptes ; date et signature de Mme ARBARÈDE ; rapport destiné aux associés appelés à statuer sur les comptes [V NEP rapport § 18 ; R. 821-180].

**Réponses tolérées**
- La TVA rappelée provisionnée au compte 1518 (autres provisions pour risques) ou 1511 (litiges), et la dotation de l'ensemble à un seul compte de provision, si le libellé est précis : points complets. Les intérêts de retard (19 920 €), qui ne sont pas des pénalités au sens strict, peuvent aussi être provisionnés au compte 1518.
- Une réserve pour désaccord justifiée par le caractère chiffrable des anomalies, si la notion d'incidence circonscrite est discutée : 0,25 pt sur 0,75.

**Erreurs fréquentes**
- Juger l'anomalie sur l'impôt isolément et l'écarter (`JUR-A02`).
- Écriture sans libellé ou non équilibrée (`JUR-F03`, `JUR-F04`) ; comptes 155 ou 671 (supprimés du PCG 2026) (`JUR-F07`).
- Retenir une observation sur le litige au lieu d'une modification de l'opinion (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Liste des comptes du PCG 2026 ; PCG art. 322-2, 323-2 | Comptes 6815, 1523, 1514, 701, 411, 355, 71355, 6951, 444, 44571 ; provision ; meilleure estimation | [V] | F11 § 12.5 ; F99 |
| NEP anomalies § 14 ; NEP rapport § 06-13, § 18 ; R. 821-180 | Cumul ; opinions ; structure du rapport | [V] ; qualification : [S] | F11 § 8, § 14.1 |

---

### Partie B – Durabilité (12 points)

### 3.11 Étendue et limites des informations publiées ; les demandes d'omission (2,5 pts)

**Étendue et limites (0,75 pt)**
- L'état publie les informations **matérielles** : une information l'est si son omission, son inexactitude ou son obscurcissement peut influencer les décisions des utilisateurs ; les informations d'une exigence des ESRS sans importance matérielle ne sont pas publiées [V ESRS 1 (2026) § 23-24].
- L'entreprise peut **omettre** [V ESRS 1 (2026) § 100] :
  - a) **exceptionnellement**, des informations dont la divulgation **nuirait gravement à sa position commerciale**, si l'omission ne fait pas obstacle à une compréhension juste et équilibrée, s'il est impossible de les publier autrement, **par exemple à un niveau agrégé**, si elle l'indique pour chaque point de données omis et le réévalue à chaque date de reporting ;
  - b) des informations relatives à la **propriété intellectuelle**, au **savoir-faire**, des informations technologiques ou des **résultats d'innovations**, susceptibles d'être des **secrets d'affaires** ;
  - c) des **informations classifiées** au sens de la réglementation européenne ;
  - d) des informations protégées par d'autres textes ou pour la vie privée ou la sécurité ;
  - pour b) à d), à condition d'**indiquer** l'usage de l'exemption pour chaque point de données omis et de la **réévaluer** à chaque date de reporting.
- Au-delà de ces omissions, la **pertinence globale** des informations ne doit pas être compromise [V § 101].

**Le procédé de décontamination (0,75 pt)** : sa description technique (réglages, enchaînement des traitements, paramètres) relève du **savoir-faire** et des **résultats d'innovation**, non publics et protégés par RÉGÉVALLE : elle peut l'**omettre** au titre du b), en l'indiquant pour chaque point omis et en réexaminant chaque année [V § 100 b)]. En revanche, la partie consacrée à l'**eau**, thème matériel, **ne peut pas** être supprimée : les consommations ne révèlent aucun secret, et l'omettre compromettrait la pertinence des informations [V § 101]. RÉGÉVALLE peut décrire en termes généraux l'action (nouveau procédé de lavage) et ses effets sur la consommation d'eau sans en livrer la technique.

**Les tonnages par associé (0,75 pt)** : la répartition par client n'est pas exigée en tant que telle ; si RÉGÉVALLE l'estime sans importance matérielle, elle ne la publie pas, sans recourir à une exemption [V § 24]. Le **total des matières entrantes** (32 000 t), information du thème matériel de l'économie circulaire, doit rester publié : une omission au titre du a) serait impossible puisqu'une **présentation agrégée** permet de respecter l'exigence sans nuire à la position commerciale [V § 100 a) ii)]. Le qualificatif « presque classifiées » est inopérant : les informations classifiées sont celles que définit la réglementation européenne, et RÉGÉVALLE n'en détient aucune [V § 100 c)].

**Conclusion (0,25 pt)** : omission de la description technique admise, signalée ; données sur l'eau et total des matières entrantes maintenus ; répartition par associé non publiée.

**Réponses tolérées**
- La répartition par associé traitée par l'exemption du a), avec la conclusion qu'une présentation agrégée suffit : points complets.

**Erreurs fréquentes**
- Admettre l'omission de toute la partie relative à l'eau au nom du secret du procédé (`JUR-A06`).
- Assimiler une information confidentielle à une information classifiée (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 23-24, § 100-101, AR 47 | Matérialité ; omissions permises et conditions ; pertinence globale | [V] (relus le 12/12/2026) ; application : [S] | F12 § 17, § 28, § 36 |

### 3.12 Estimations, incertitude de mesure et erreur d'une période antérieure (2,5 pts)

**Principes (1 pt)**
- **Estimations et incertitude** : l'entreprise publie les jugements qui influent le plus sur les informations, les **principales incertitudes**, notamment liées aux estimations, et les **principales hypothèses et limites** des estimations [V ESRS 1 (2026) § 88]. Des estimations raisonnables ne privent pas les informations de leur utilité si leurs hypothèses sont expliquées, même avec une incertitude de mesure élevée [V AR 42-43] ; elles sont **signalées comme telles** et présentées avec leurs limites [V appendice B, QC9].
- **Changement d'estimation** : une estimation peut devoir être revue quand l'entreprise obtient des informations supplémentaires ; ce n'est pas une erreur [V AR 46]. Si de nouvelles informations confirment des circonstances qui existaient lors de la période précédente, l'entreprise révise le comparatif, sauf impraticabilité [V § 84 b)].
- **Erreur d'une période antérieure** : omission ou inexactitude due au défaut d'utilisation, ou à l'utilisation abusive, d'**informations fiables disponibles** lors de la publication (erreurs mathématiques, mauvaise application d'une définition, interprétation erronée de faits, fraudes) [V AR 46]. Une erreur matérielle est corrigée en **retraitant les montants comparatifs** [V § 98-99], en indiquant les **raisons** et la **différence** entre le montant publié et le montant révisé [V § 87 a)].

**Application aux émissions de 2026 (0,75 pt)** : la consommation de Bellignat, sans compteur, est **estimée** (3 500 h × 240 kW = 840 MWh, 7,5 % du total) ; l'état décrit la méthode, la part estimée et la **fourchette** tirée des puissances mesurées (770 à 910 MWh, soit 42,4 à 50,1 t éq. CO2 contre 46,2 t retenues) : les exigences du § 88 sont satisfaites. Si un compteur installé en 2027 montrait une consommation différente, RÉGÉVALLE réviserait son estimation : **changement d'estimation**, non correction d'erreur, avec révision du comparatif si les nouvelles données éclairent la situation de 2026 [V § 84 b), AR 46].

**Application aux émissions de 2025 (0,75 pt)** : le facteur d'un autre pays, choisi par erreur alors que le facteur français figurait dans la même base, est une **utilisation abusive d'informations fiables disponibles** : c'est une **erreur**, non un changement d'estimation [V AR 46]. Elle est **matérielle** (3 498 t éq. CO2, six fois le montant corrigé de 583 t). 2025 étant la première année d'application des ESRS par RÉGÉVALLE, la correction est due [V § 98] : comparatif **retraité** à 583 t éq. CO2, avec la valeur publiée (4 081 t), la différence (3 498 t) et la cause, sans republier l'état de 2025 ; c'est ce que fait la note. Sans correction, 618 t comparées à 4 081 t feraient croire à une baisse de 84,9 %, alors que les émissions **augmentent de 6,0 %** (ouverture de Bellignat).

**Réponses tolérées**
- Une réponse fondée sur les paragraphes de même objet de la version de 2023 des ESRS : points complets.

**Erreurs fréquentes**
- Qualifier le facteur erroné de changement d'estimation et le corriger seulement pour l'avenir (`JUR-A01`).
- Calculer les émissions avec des règles de la norme thématique sur le climat (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 84, § 87-88, § 98-99, AR 42-43, AR 46, appendice B QC9 | Estimations et incertitude ; révision des comparatifs ; erreurs d'une période antérieure | [V] (relus le 12/12/2026) ; application : [S] | F12 § 14, § 19, § 24, § 36 |

### 3.13 Objectifs de la vérification et omissions (2 pts)

**Objectifs (0,75 pt)** : la vérification, **prestation** convenue par la lettre de mission et conduite par analogie avec la certification légale, aboutit à **deux avis** : conformité aux ESRS du **processus** mis en œuvre pour déterminer les informations publiées (double matérialité) et conformité aux ESRS des **informations** publiées [V LD 2026 § 2, appliquées par analogie ; F13 § 2.2]. Les axes relatifs à la taxonomie et au balisage et la consultation du comité social et économique sont hors de la mission (lettre de mission). Elle renforce la crédibilité de l'état pour les deux associés, qui l'ont demandée.

**Assurance limitée (0,5 pt)** : vérifications moins étendues que dans un audit, en nature, en étendue et en durée ; conclusion exprimée sous une **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… »), à la différence de l'assurance raisonnable de la certification des comptes, exprimée sous une forme positive [V LD 2026, « Niveau d'assurance » ; F13 § 2.3].

**Vérification d'une omission (0,75 pt)**
- Que l'information omise relève bien d'un **cas prévu** (ici le savoir-faire : description non publique, protégée, à valeur concurrentielle), au vu de pièces probantes (demande de brevet, engagements de confidentialité) [V ESRS 1 (2026) § 100 b) ; S].
- Que les **conditions** sont remplies : indication, dans l'état, de l'usage de l'exemption pour chaque point de données omis ; réexamen à chaque date de reporting [V § 100].
- Que l'omission ne masque pas des **impacts, risques ou opportunités matériels** et ne compromet pas la pertinence globale (données sur l'eau et total des matières entrantes maintenus) [V § 101 ; F13 § 9].
- **Déclaration écrite** de la direction sur le caractère secret de l'information omise. Une omission injustifiée d'informations matérielles est une omission qui peut remettre en cause la conformité des informations (question 3.15).

**Réponses tolérées**
- Les quatre axes de la certification légale présentés, si la limitation aux deux premiers par la lettre de mission est relevée : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une assurance raisonnable ou une garantie (`JUR-A01`).
- Développer la vérification de la double matérialité sans répondre sur l'omission (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, « Niveau d'assurance », § 8 ; ESRS 1 (2026) § 100-101 | Axes ; assurance limitée ; conformité des informations ; omissions | [V] ; application à une vérification volontaire : [S] | F13 § 2, § 3, § 7, § 9 ; F12 § 36 |

### 3.14 Procédures sur l'électricité et l'eau ; recalculs (3 pts)

**Procédures (1,5 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,5 pt)**
- **Rapprochement** des relevés du compteur d'Arbent (10 400 MWh) avec les factures du fournisseur — *exactitude, exhaustivité*.
- **Rapprochement avec les comptes** : 1 560 000 € de charge d'électricité au compte 6061, au prix moyen de 150 € par MWh, correspondent à 10 400 MWh — *cohérence avec les états financiers (connectivité)*.
- **Examen de l'estimation de Bellignat** : lecture du rapport de la campagne de mesure, rapprochement des 3 500 heures avec les automates, contrôle de la fourchette, comparaison avec le forfait refacturé par le bailleur (120 000 € / 150 € = 800 MWh, ordre de grandeur cohérent avec 840 MWh) — *caractère raisonnable de l'estimation*.
- **Contrôle du facteur d'émission** : ligne du mix électrique français de la base publique retenue, édition applicable, même facteur pour les deux exercices — *exactitude, cohérence dans le temps*.
- **Contrôle de la correction du comparatif** et de la note qui l'explique — *conformité de la présentation*.
- **Eau** : rapprochement des relevés du compteur et du sous-compteur avec les factures du distributeur (42 240 m³) ; procédure analytique par tonne traitée, tonnages rapprochés des registres de production — *exhaustivité, exactitude*.
- **Lecture d'ensemble** de l'état et **déclarations écrites** de la direction.

**Recalculs (1,5 pt)**
- **Émissions de 2026 (0,5 pt)** : (10 400 + 840) = 11 240 MWh × 0,055 t éq. CO2 par MWh = 618,2, soit **618 t éq. CO2**, égal au montant publié.
- **Émissions de 2025 (0,5 pt)** : 10 600 MWh × 0,055 = **583 t éq. CO2** (corrigé) ; 10 600 × 0,385 = 4 081 t éq. CO2 (publié en 2025) ; différence **3 498 t**, plus de cent fois le seuil du cabinet (5 % × 618 = 31 t).
- **Eau par tonne (0,5 pt)** : 2025 : 39 000 / 30 000 = **1,30 m³** ; 2026 : 42 240 / 32 000 = **1,32 m³**. Attente pour 2026 : 32 000 × 1,30 = 41 600 m³ ; écart de 640 m³ (1,5 %), inférieur à l'écart acceptable (5 % × 41 600 = 2 080 m³) : la donnée publiée est **corroborée** ; la légère hausse du ratio est à faire commenter par la direction, sans incidence sur la conclusion.

**Réponses tolérées**
- Le seuil du cabinet calculé sur la donnée publiée de 2025 corrigée : points complets si la conclusion est la même.

**Erreurs fréquentes**
- Construire l'indicateur au lieu de le contrôler, ou appliquer la norme thématique (`JUR-A05`).
- Oublier l'estimation de Bellignat dans le recalcul (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 8.3, § 11 | Informations vérifiées spécifiquement ; techniques ; lecture d'ensemble et cohérence avec les états financiers | [V] ; application : [S] | F13 § 3, § 7 |

### 3.15 La conclusion sur les informations publiées (2 pts)

**Avis (1 pt)** : les émissions de 2026 recalculées sont égales au montant publié ; l'erreur de 2025 est corrigée dans le comparatif et expliquée ; l'estimation de Bellignat est raisonnable et décrite ; la consommation d'eau est corroborée ; l'omission de la description technique du procédé est justifiée et signalée (RÉGÉVALLE ayant suivi les conclusions de la question 3.11, comme le demande l'énoncé). Le cabinet n'a relevé aucune erreur, omission ou incohérence non corrigée d'une importance telle qu'elle remette en cause la conformité : **avis de conformité** sur les informations, exprimé sous une forme négative [V LD 2026 § 17 ; F13 § 4.2]. Le processus n'appelle pas de remarque : avis de conformité sur le processus.

**Observation (0,5 pt)** : le cabinet **attire l'attention** des lecteurs sur la note relative à la **correction du comparatif de 2025** (583 t au lieu de 4 081 t), qui explique pourquoi la donnée publiée l'an dernier diffère, et peut viser la note sur l'estimation de Bellignat. L'observation, possible avec un avis de conformité, renvoie à une information donnée par RÉGÉVALLE et figure dans la partie relative aux informations ; elle ne modifie pas l'avis. Ce n'est **pas une réserve**, car l'information est complète et exacte : aucune erreur ne demeure non corrigée [V LD 2026 § 17 ; F13 § 4.4, § 12].

**Ce qui aurait conduit à une réserve (0,5 pt)** : comparatif de 2025 laissé à 4 081 t ou corrigé sans explication ; omission de la partie relative à l'eau ou du total des matières entrantes sous couvert du secret ; estimation de Bellignat non signalée ou déraisonnable. Ces erreurs ou omissions, circonscrites à des informations identifiées et chiffrables, auraient conduit à un **avis de conformité assorti d'une réserve motivée** ; l'observation ne peut suppléer une information absente. Une non-conformité supposerait des incidences non circonscrites [V LD 2026 § 17 ; F13 § 4.3].

**Réponses tolérées**
- L'avis de conformité sans observation, si la correction du comparatif est analysée et le choix de ne pas formuler d'observation justifié : 0,25 pt sur 0,5 pour l'observation.

**Erreurs fréquentes**
- Formuler une réserve sur l'erreur de 2025 alors qu'elle est corrigée (`JUR-A02`).
- Exprimer la conclusion sous une forme positive (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17 (avis, observations) ; ESRS 1 (2026) § 87, § 98 | Avis de conformité ; observation ; réserve motivée ; correction des comparatifs | [V] ; application : [S] | F13 § 4.2-4.4, § 12, § 17 ; F12 § 19 |
