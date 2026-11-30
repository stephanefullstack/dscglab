# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 28

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 30/11/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex79_consolidation_anc_conversion_cours_cloture_ip_developpement_flux` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.8 | `exercices/ex80_apport_partiel_endroit_valeur_reelle_detention_prealable_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.13 | `exercices/ex81_audit_paie_sas_proprete_mandat_trois_exercices_vsme` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 a Obligation de consolider et référentiel actuel | `2.1.b` Contexte réglementaire et légal de la consolidation | 1 |
| 1.1 b Référentiel après le transfert vers un marché réglementé | `2.1.b` Contexte réglementaire et légal de la consolidation | 1 |
| 1.2 Normalisateurs, adoption des normes, cadre conceptuel | `2.1.a` Cadre conceptuel de l'IASB et normalisateurs | 1,5 |
| 1.3 Périmètre, contrôle conjoint de LAIZÉA, méthodes | `2.1.c` Périmètre de consolidation | 1,5 |
| 1.4 Mise en équivalence de LAIZÉA en IFRS : effets chiffrés | `2.1.d` Conséquences du référentiel et des méthodes | 2 |
| 1.5 Processus de consolidation | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.6 a Dérogatoires de l'imprimante : plan fiscal, stock, reprise | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.6 b Écritures d'élimination | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.6 c Incidence sur le résultat et les capitaux propres | `2.2.b` Retraitements préparatoires (provisions réglementées) | 0,5 |
| 1.7 a Coûts de développement : règle, montants, incidences | `2.2.c` Homogénéisation (coûts de développement) | 2 |
| 1.7 b Écritures de retraitement | `2.2.c` Homogénéisation (coûts de développement) | 2,5 |
| 1.7 c Incidence sur le résultat et les capitaux propres | `2.2.c` Homogénéisation (coûts de développement) | 1 |
| 1.8 a Méthode de conversion de VELMURE Hungária | `2.2.e` Conversion des comptes établis en devises | 1,5 |
| 1.8 b Bilan et compte de résultat convertis | `2.2.e` Conversion des comptes établis en devises | 2,5 |
| 1.8 c Écart de conversion, décomposition et répartition | `2.2.e` Conversion des comptes établis en devises | 2 |
| 1.9 a Marge interne sur les stocks de LAIZÉA | `2.2.f` Comptes réciproques et résultats internes | 2,5 |
| 1.9 b Ventes et créance réciproques | `2.2.f` Comptes réciproques et résultats internes | 2 |
| 1.10 a Actif net réévalué et écart d'acquisition de SORENVAL | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.10 b Amortissements et écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.11 a Partage de VELMURE Hungária | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.11 b Partage de SORENVAL | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 c Élimination des titres de LAIZÉA | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.12 a Acquisition de SORENVAL nette de la trésorerie acquise | `2.3.a` Documents de synthèse consolidés | 1,5 |
| 1.12 b Incidence des variations des cours des devises | `2.3.a` Documents de synthèse consolidés | 1,5 |
| 1.12 c Informations de l'annexe | `2.3.a` Documents de synthèse consolidés | 2 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `ECV` = écart de conversion de l'entité avant partage, `ECV_G` / `ECV_M` = sa part du groupe / des minoritaires ; `EA` = écart d'acquisition, `AMO_EA` = ses amortissements, `DOT_EA` = dotation de l'exercice (compte de résultat) ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.VELMURE` : réserves de la SA ; `261.VELMURE` : titres détenus par la SA ; `401.LAIZEA` : dettes fournisseurs de LAIZÉA). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Contexte légal et référentiel (2 pts)

#### a. Obligation de consolider et référentiel actuel (1 pt)

- **Obligation (0,5).** Les sociétés commerciales établissent et publient chaque année des comptes consolidés et un rapport sur la gestion du groupe dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. La SA détient la majorité des droits de vote de VELMURE Hungária (80 %) et de SORENVAL (75 %) : contrôle exclusif [V L. 233-16 II 1°] ; elle contrôle LAIZÉA conjointement (question 1.3). Elle est donc tenue de consolider, sauf exemption.
- **Exemptions écartées (0,25).** La SA n'est pas contrôlée par une entreprise qui l'inclurait dans ses comptes consolidés : la famille fondatrice, qui détient 58 %, est composée de personnes physiques (L. 233-17 1° ; application, S, F03 § 23.1). L'ensemble constitue un grand groupe : il dépasse à la clôture de 2025 **et** de 2026 les trois seuils (30 M€ de total du bilan, 60 M€ de chiffre d'affaires net, 250 salariés en moyenne), alors que deux suffisent, et ils sont réputés franchis à la clôture de deux exercices consécutifs [V L. 230-2 3° ; D. 230-2 ; L. 233-17 2°].
- **Référentiel (0,25).** Euronext Growth est un système multilatéral de négociation, pas un marché réglementé : à la clôture de 2026, aucun titre de la SA n'est admis sur un marché réglementé, les IFRS adoptées ne lui sont pas imposées [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2]. Elle applique le règlement ANC n° 2020-01, qu'elle a choisi, et pourrait opter pour les IFRS adoptées, qui la dispenseraient alors des règles comptables françaises pour ces comptes [V L. 233-24 ; F03 § 19.1].

#### b. Référentiel après le transfert vers Euronext Paris (1 pt)

- **Règle (0,5).** Les comptes consolidés de chaque exercice sont établis selon les normes comptables internationales **adoptées** par l'Union lorsque, **à la date de clôture du bilan**, les titres de la société sont admis à la négociation sur un marché réglementé d'un État membre [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 24.1]. Euronext Paris est un marché réglementé.
- **Application (0,25).** Si les actions sont admises sur Euronext Paris au premier semestre 2028, elles le seront au 31/12/2028 : les **comptes consolidés de l'exercice 2028** devront être établis selon les IFRS adoptées par l'Union. Ceux de 2027, clos avant l'admission, peuvent encore l'être selon le règlement ANC. Mais les comptes de 2028 présenteront des chiffres comparatifs de 2027 établis selon les mêmes normes (règle des informations comparatives des IFRS, reprise par IFRS 18, qui remplace IAS 1 pour les exercices ouverts à compter du 01/01/2027 ; application, S) : la direction financière doit préparer le passage dès 2027 ; le groupe peut aussi opter pour les IFRS adoptées dès les comptes de 2027 (application, S).
- **Comptes individuels (0,25).** L'obligation ne vise que les comptes consolidés [V art. 4 ; la faculté de l'art. 5 pour les comptes annuels n'est pas utilisée en France : S, F03 § 24.1] : les comptes individuels de la SA, sur lesquels sont déterminés le résultat distribuable et le résultat fiscal, restent établis selon le plan comptable général.

**Réponses tolérées** : un candidat qui indique que l'obligation joue pour « l'exercice au cours duquel les actions sont admises » a la note de la règle ; un candidat qui conclut à l'application dès 2027 sans distinguer obligation et option n'a pas les 0,25 point d'application. **Erreurs fréquentes** : croire qu'Euronext Growth est un marché réglementé, ou que les IFRS s'appliquent aussi aux comptes individuels [JUR-F07].

---

### 1.2 Normalisateurs, adoption des normes et cadre conceptuel (1,5 pt)

- **IASB (0,25).** Groupe indépendant d'experts, au sein de l'IFRS Foundation, organisme sans but lucratif ; il élabore et publie les normes IFRS, selon une procédure publique (document de discussion, exposé-sondage soumis à commentaires, analyse des commentaires, publication, revue après application), sous la surveillance des administrateurs de la fondation [V pages ifrs.org ; F03 § 7.2 et § 15].
- **IFRS Interpretations Committee, anciennement IFRIC (0,25).** Il travaille avec l'IASB à l'application cohérente des normes ; il répond aux questions d'application qui lui sont soumises et peut élaborer une interprétation IFRIC, que l'IASB approuve [V F03 § 15].
- **EFRAG (0,25).** Organisme européen qui veille à la prise en compte des positions européennes dans les travaux de l'IASB et **conseille la Commission européenne** sur la conformité des normes nouvelles ou modifiées aux critères d'adoption [V page efrag.org ; F03 § 7.2 et § 15].
- **Adoption (0,5).** Le règlement IAS vise les IAS, les IFRS et leurs interprétations (SIC, IFRIC) [V art. 2]. La Commission décide de leur applicabilité dans l'Union, assistée d'un comité de réglementation comptable ; une norme n'est adoptée que si elle n'est pas contraire au principe d'image fidèle des directives comptables, répond à l'intérêt public européen et satisfait aux critères d'intelligibilité, de pertinence, de fiabilité et de comparabilité ; elle est publiée intégralement, dans chaque langue officielle, sous la forme d'un **règlement de la Commission** au Journal officiel [V art. 3 et 6 ; F03 § 15]. Seules les normes ainsi adoptées s'imposent : une norme publiée par l'IASB mais pas encore adoptée ne s'applique pas aux comptes consolidés d'un groupe coté européen. C'est le sens de la mention « IFRS telles qu'adoptées par l'Union européenne » (application, S).
- **Cadre conceptuel (0,25).** Il expose les concepts (objectif de l'information financière, caractéristiques qualitatives, définitions et critères de comptabilisation des éléments…) qui guident l'IASB dans l'élaboration des normes et aident les entités lorsqu'aucune norme ne s'applique [V F03 § 7.2 ; IAS 8 § 11]. Ce n'est **ni une norme ni une interprétation** : il ne figure pas dans le champ du règlement IAS et n'est pas adopté ; les normes adoptées y renvoient, par exemple pour l'image fidèle [V art. 2 ; IAS 1 § 15 ; F03 § 24.2]. Réponse à M. GRANDVAUX : c'est un texte de référence, pas une norme comme les autres ; en cas de conflit, la norme l'emporte (S).

**Erreurs fréquentes** : confondre l'EFRAG avec un normalisateur qui écrirait les normes, ou l'IFRIC avec l'organisme d'adoption ; présenter le cadre conceptuel comme une norme adoptée [JUR-F06].

---

### 1.3 Périmètre et méthodes (1,5 pt)

| Société | % de contrôle | Nature du contrôle | Méthode (ANC) | % d'intérêt du groupe |
|---|---:|---|---|---:|
| VELMURE Hungária | 80 % | Contrôle exclusif (majorité des droits de vote, deux gérants sur trois) | Intégration globale | 80 % (minoritaires 20 %) |
| SORENVAL | 75 % | Contrôle exclusif depuis le 01/07/2026 (majorité des droits de vote, président et trois sièges sur quatre) | Intégration globale à compter du 01/07/2026 | 75 % (minoritaires 25 %) |
| LAIZÉA | 50 % | Contrôle conjoint avec TISSAMBRE | Intégration proportionnelle (50 %) | 50 % (aucun minoritaire) |

Tableau : 0,75 (0,25 par ligne).

**Qualification de LAIZÉA (0,75).** Le contrôle conjoint est le partage du contrôle d'une entité exploitée en commun par un nombre limité d'associés, de sorte que les politiques financière et opérationnelle résultent de leur accord ; il suppose un accord contractuel qui prévoit ce partage et l'unanimité sur les décisions essentielles, aucun associé ne pouvant imposer seul ses décisions [V ANC 2020-01, art. 211-4, p. 13 ; F03 § 2]. Ici : deux associés seulement, à parité ; statuts et pacte imposant l'unanimité pour le budget, la politique commerciale, les investissements, les emprunts, la nomination du président et du directeur, l'affectation du résultat (annexe 1.3) ; ni la SA ni TISSAMBRE ne peut décider seule. Contrôle conjoint : intégration proportionnelle, qui intègre la fraction représentative des intérêts de la SA (50 %) dans les éléments des comptes de LAIZÉA, sans intérêts minoritaires [V art. 221-1 ; art. 221-3, p. 19 ; F03 § 3 et § 18.3].

**Erreurs fréquentes** : qualifier LAIZÉA d'influence notable parce que la SA n'a pas la majorité ; dater l'entrée de SORENVAL au 01/01/2026 [JUR-F07].

---

### 1.4 Effets d'un passage aux IFRS sur la présentation de LAIZÉA (2 pts)

**Méthode imposée (0,5).** Selon IFRS 11, LAIZÉA est un partenariat : son contrôle est partagé contractuellement et les décisions sur ses activités pertinentes requièrent le consentement unanime des deux associés [V IFRS 11 § 7]. C'est une **coentreprise** : société distincte dont les actifs et passifs sont les siens, ses associés ont des droits sur son actif net, non sur ses actifs et passifs (annexe 1.3) [V IFRS 11 § 16, appendice A, B22 ; F03 § 18.4]. Une coentreprise est obligatoirement **mise en équivalence** ; l'intégration proportionnelle n'existe pas pour elle en IFRS [V IFRS 11 § 24 ; F03 § 3].

**Chiffrage (1).** La mise en équivalence retire des postes consolidés la quote-part de 50 % des éléments de LAIZÉA et la remplace par une seule ligne (titres mis en équivalence au bilan ; quote-part de résultat de 180 000 € au compte de résultat, après le résultat d'exploitation).

| 2026 | ANC (intégration proportionnelle) | Quote-part de LAIZÉA retirée | IFRS (mise en équivalence) |
|---|---:|---:|---:|
| Chiffre d'affaires | 146 000 000 | – 6 200 000 (12 400 000 × 50 %) | 139 800 000 (– 4,25 %) |
| Résultat d'exploitation | 12 410 000 | – 380 000 (760 000 × 50 %) | 12 030 000 |
| Marge d'exploitation | 8,50 % | | 8,61 % |
| Emprunts et dettes financières | 41 800 000 | – 2 400 000 | 39 400 000 |
| Disponibilités | 9 410 000 | – 300 000 | 9 110 000 |
| Endettement financier net | 32 390 000 | – 2 100 000 | 30 290 000 |
| Ratio d'endettement des prêteurs (EFN / résultat d'exploitation) | 2,61 | | 2,52 |

Chiffre d'affaires et résultat d'exploitation : 0,25 ; endettement financier net : 0,25 ; ratio : 0,25 ; **résultat net part du groupe et capitaux propres inchangés** (0,25) : la quote-part de résultat (360 000 × 50 % = 180 000) remplace exactement les produits et charges retirés, et la valeur des titres mis en équivalence (50 % des capitaux propres de LAIZÉA) remplace l'actif net intégré, sans minoritaires dans les deux méthodes.

**Conclusion (0,5).** Les IFRS donneraient l'image d'un groupe un peu plus petit (chiffre d'affaires en baisse de 4,25 %), légèrement plus rentable en marge d'exploitation et moins endetté : la dette du showroom, logée dans LAIZÉA, sortirait du bilan consolidé et le ratio passerait de 2,61 à 2,52, plus loin du plafond de 3. Le risque économique, lui, ne change pas : le groupe reste exposé à LAIZÉA à hauteur de sa participation, que l'annexe IFRS décrit (informations résumées sur la coentreprise, IFRS 12 § 21 ; F03 § 10). Le conseil doit aussi vérifier, avec les prêteurs, selon quels comptes le ratio du contrat est calculé, et prévoir de présenter les comparatifs de 2027 selon la même méthode (application, S).

**Réponses tolérées** : un candidat qui présente la quote-part de résultat dans le résultat opérationnel, en l'écrivant, a les points du chiffrage s'il conclut correctement. **Erreurs fréquentes** : retirer 100 % des chiffres de LAIZÉA ; croire que le résultat net consolidé change [JUR-F02].

---

### 1.5 Processus de consolidation (2 pts)

| Étape | Traitements du dossier |
|---|---|
| 1. Retraitements des comptes individuels, société par société : élimination des écritures fiscales et homogénéisation | SA : amortissements dérogatoires de l'imprimante (C1, C1R) ; frais de développement inscrits à l'actif (C2, C2R). VELMURE Hungária : retraitée **en forints** par la direction financière, avant conversion. SORENVAL : situation au 30/06/2026 et comptes de clôture déjà établis selon les méthodes du groupe |
| 2. Conversion des comptes de VELMURE Hungária | Cours de clôture (question 1.8) |
| 3. Évaluation des actifs et passifs identifiables de SORENVAL **au 01/07/2026**, date de la prise de contrôle | Écart d'évaluation de l'atelier et impôt différé (C6, C6R) ; écart d'acquisition ; seuls les produits et charges du second semestre entrent dans le résultat consolidé |
| 4. Cumul des comptes retraités et convertis | SA, VELMURE Hungária et SORENVAL (second semestre) à 100 % ; LAIZÉA à 50 % |
| 5. Élimination des opérations internes | Marge interne sur les stocks de LAIZÉA (C3, C3R), ventes et créance réciproques (C4, C5), à hauteur de 50 % |
| 6. Élimination des titres et partage des capitaux propres | VELMURE Hungária, écart de conversion compris (C8) ; SORENVAL et amortissement de l'écart d'acquisition (C9, C7) ; LAIZÉA (C10) |
| 7. Établissement des états consolidés | Bilan, compte de résultat, annexe et tableau des flux de trésorerie (question 1.12) |

Tableau : 1,5 pt (0,25 par étape correctement placée, dans la limite de 1,5). Approche directe : chaque filiale est consolidée directement dans les comptes de la SA [V art. 222-1 ; F03 § 3].

**Justifications (0,5).** Les comptes de VELMURE Hungária sont retraités en forints, avant la conversion : chaque correction suit ainsi le poste qu'elle corrige et se convertit avec lui au même cours ; corriger après la conversion obligerait à convertir séparément chaque retraitement (manuel, annexe 1.4) (0,25). Les actifs et passifs de SORENVAL sont évalués à la date de prise du contrôle, le 01/07/2026, selon les méthodes du groupe, sans tenir compte des événements ultérieurs [V art. 231-8 et 231-9, p. 22 ; F05 § 1.2] : son résultat du premier semestre fait partie des capitaux propres acquis (0,25).

---

### 1.6 Amortissements dérogatoires de l'imprimante (3,5 pts)

#### a. Plan fiscal, stock au 01/01/2026 et mouvement de 2026 (1,5 pt)

Plan des comptes individuels (linéaire) : 2 240 000 / 8 = **280 000 €** par an. Plan fiscal : dégressif, taux 28,125 % (2,25 / 8) appliqué à la valeur nette fiscale, annuités arrondies à l'euro le plus proche (452 812,50 et 233 923,50 arrondis à l'euro supérieur) ; pas de passage au linéaire avant 2027 (1/4 = 25 % < 28,125 % en 2026).

| Exercice | Valeur nette fiscale au 1er janvier | Annuité fiscale | Annuité linéaire | Dérogatoires de l'exercice |
|---|---:|---:|---:|---:|
| 2022 | 2 240 000 | 630 000 | 280 000 | + 350 000 (dotation) |
| 2023 | 1 610 000 | 452 813 | 280 000 | + 172 813 (dotation) |
| 2024 | 1 157 187 | 325 459 | 280 000 | + 45 459 (dotation) |
| 2025 | 831 728 | 233 924 | 280 000 | – 46 076 (reprise) |
| 2026 | 597 804 | 168 132 | 280 000 | **– 111 868** (reprise) |

Annuités fiscales : 0,75. **Stock au 01/01/2026 : 350 000 + 172 813 + 45 459 – 46 076 = 522 196 €** (0,5) ; **mouvement de 2026 : reprise de 111 868 €** (compte 78725) (0,25). Stock au 31/12/2026 : 410 328 €, égal à l'écart entre la valeur nette comptable (2 240 000 – 1 400 000 = 840 000) et la valeur nette fiscale (2 240 000 – 1 810 328 = 429 672). Depuis 2025, l'annuité fiscale est inférieure à l'annuité linéaire : le stock se résorbe par des reprises, qui augmentent le résultat de la SA et son résultat imposable.

#### b. Écritures d'élimination (1,5 pt)

Les écritures passées pour la seule application de la législation fiscale sont éliminées ; la valeur fiscale de l'imprimante, inférieure à sa valeur consolidée, fait naître un impôt différé passif [V art. 272-1, p. 53 ; art. 272-8, p. 57 ; F04 R1]. Retraitement possible parce que la SA, consolidante, est intégrée globalement.

**C1 (bilan) et C1R (compte de résultat)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (stock au 31/12/2026) | 410 328 | |
| RST.VELMURE Résultat SA (annulation de la reprise : 111 868 × (1 – 25 %)) | 83 901 | |
| RSV.VELMURE Réserves SA (stock au 01/01/2026 : 522 196 × (1 – 25 %)) | | 391 647 |
| IDP Impôt différé passif (410 328 × 25 %) | | 102 582 |
| *C1 – Élimination des amortissements dérogatoires de l'imprimante* | **494 229** | **494 229** |
| 78725 Reprises sur provisions réglementées – amortissements dérogatoires | 111 868 | |
| CH_ID Produit d'impôt différé (111 868 × 25 %) | | 27 967 |
| RES_CR Résultat | | 83 901 |
| *C1R – Annulation de la reprise de 2026 (résultat exceptionnel)* | **111 868** | **111 868** |

C1 : 0,75 ; C1R : 0,75. L'impôt différé passif d'ouverture (522 196 × 25 % = 130 549) diminue de 27 967 : la reprise imposée en 2026 consomme une partie de l'impôt différé passif, d'où un **produit** d'impôt différé.

#### c. Incidence (0,5 pt)

- **Résultat consolidé** : **– 83 901 €** (reprise de 111 868 annulée, nette du produit d'impôt différé de 27 967), entièrement en part du groupe. La reprise ne traduit aucun événement économique de 2026 : elle ne fait que restituer au résultat de la SA les dotations fiscales des années 2022 à 2024 ; le groupe, qui ne les a jamais constatées, ne peut pas la constater non plus. Cette élimination diminue donc le résultat consolidé (0,25).
- **Capitaux propres consolidés au 31/12/2026** : **+ 307 746 €** (réserves + 391 647, résultat – 83 901), soit le stock de clôture net d'impôt (410 328 – 102 582) ; au passif, l'impôt différé passif de 102 582 € remplace la provision réglementée de 410 328 € (0,25).

**Erreurs fréquentes** : passer la reprise de 2026 en augmentation du résultat consolidé, ou calculer l'impôt différé sur le stock d'ouverture ; oublier l'arrondi des annuités [JUR-G06 ; JUR-F04].

---

### 1.7 Coûts de développement du procédé sans solvant (5,5 pts)

#### a. Règle, montants et tableau des incidences (2 pts)

- **Règle (0,75).** Dans les comptes individuels, les frais de développement **peuvent** être inscrits à l'actif s'ils se rapportent à des projets nettement individualisés, ayant de sérieuses chances de réussite technique et de rentabilité commerciale, ce qui suppose six critères (faisabilité technique, intention et capacité d'achever et d'utiliser ou de vendre, avantages économiques futurs probables, ressources disponibles, évaluation fiable des dépenses) ; l'inscription à l'actif est la **méthode de référence** ; les dépenses de la phase de recherche sont des charges et ne peuvent pas être incorporées ultérieurement [V PCG art. 212-3, p. 14 ; art. 121-5 ; F04 R7]. La SA a usé de la faculté de les passer en charges. Dans les comptes consolidés, en revanche, les frais de développement **sont comptabilisés à l'actif** dans les conditions de l'art. 212-3 [V ANC 2020-01, art. 272-6, p. 54-55 ; F04 R7], ce que reprend le manuel (annexe 1.4) : le retraitement est obligatoire pour le groupe.
- **Montants (0,5).** Seules les dépenses engagées depuis la réunion des conditions (01/04/2025) jusqu'à la mise en service, directement attribuables au procédé, sont inscrites à l'actif : 480 000 (2025) + 360 000 (2026) = **840 000 €**. Les essais de formulation de janvier à mars 2025 (140 000 €, recherche, avant la réunion des conditions) et la formation et le suivi postérieurs à la mise en service (45 000 €) restent en charges. Amortissement de 2026 : 840 000 / 5 × 6/12 = **84 000 €**.
- **Tableau des incidences (0,75).** Les dépenses ont été déduites fiscalement lors de leur engagement : base fiscale nulle, impôt différé passif sur la valeur nette inscrite à l'actif [V art. 272-8, p. 57 ; F04 R7].

| | Réserves (dépenses de 2025) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Avant impôt | + 480 000 | + 360 000 – 84 000 = + 276 000 | 840 000 – 84 000 = 756 000 |
| Impôt différé (25 %) | – 120 000 | – 69 000 | IDP 189 000 |
| Net | **+ 360 000** | **+ 207 000** | **+ 567 000** |

#### b. Écritures de retraitement (2,5 pts)

**C2 (bilan) et C2R (compte de résultat)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 203 Frais de développement (480 000 + 360 000) | 840 000 | |
| 2803 Amortissements des frais de développement (840 000 / 5 × 6/12) | | 84 000 |
| IDP Impôt différé passif ((840 000 – 84 000) × 25 %) | | 189 000 |
| RSV.VELMURE Réserves SA (480 000 × (1 – 25 %)) | | 360 000 |
| RST.VELMURE Résultat SA ((360 000 – 84 000) × (1 – 25 %)) | | 207 000 |
| *C2 – Inscription à l'actif des frais de développement* | **840 000** | **840 000** |
| 68111 Dotations aux amortissements des immobilisations incorporelles | 84 000 | |
| CH_ID Charge d'impôt différé (276 000 × 25 %) | 69 000 | |
| RES_CR Résultat | 207 000 | |
| 721 Production immobilisée – immobilisations incorporelles (dépenses de 2026) | | 360 000 |
| *C2R – Production immobilisée de 2026, amortissement et impôt différé* | **360 000** | **360 000** |

C2 : 1,25 (actif et amortissement 0,5 ; impôt différé 0,25 ; réserves et résultat 0,5) ; C2R : 1,25. Les dépenses de 2025, passées en charges dans le résultat de 2025 de la SA, sont aujourd'hui dans ses réserves : leur activation va en réserves, pas en résultat.

**Réponses tolérées** : au compte de résultat, l'annulation des charges par nature (achats, personnel, sous-traitance) au lieu de la production immobilisée, si le candidat l'explique ; le compte 2803 ou un compte d'amortissement plus général.

#### c. Incidence (1 pt)

- **Résultat consolidé** : **+ 207 000 €**, entièrement en part du groupe (0,5).
- **Capitaux propres consolidés au 31/12/2026** : **+ 567 000 €** (réserves + 360 000, résultat + 207 000), égaux à la valeur nette des frais inscrits à l'actif (756 000) diminuée de l'impôt différé passif (189 000) (0,5).

**Erreurs fréquentes** : activer les 140 000 € de recherche ou les 45 000 € postérieurs à la mise en service ; amortir sur douze mois ; porter les dépenses de 2025 en résultat ; oublier l'impôt différé passif [JUR-G06 ; JUR-F05].

---

### 1.8 Conversion des comptes de VELMURE Hungária (6 pts)

#### a. Méthode de conversion (1,5 pt)

- **Analyse (0,75).** Une entité étrangère est non autonome lorsque son exploitation fait partie intégrante des activités d'une autre entité, notamment si la monnaie de la consolidante est prépondérante pour ses opérations ou son financement, ou si elle a des liens commerciaux ou financiers prépondérants avec la consolidante [V ANC 2020-01, art. 272-15, IR3 et IR4, p. 59 ; F04 R13]. VELMURE Hungária vend sous sa marque à des distributeurs extérieurs au groupe, à des prix en forints ; elle achète et paie ses salaires et ses impôts en Hongrie ; elle se finance par des emprunts en forints, sans garantie de la SA ; sa direction arrête son budget, ses prix et sa production ; elle n'a aucune opération avec le groupe. Aucun des critères de dépendance n'est rempli : elle est **autonome**.
- **Méthode (0,5).** Sa monnaie de fonctionnement est sa monnaie locale, le forint [V IR3 sous art. 272-15]. Ses comptes, déjà en monnaie de fonctionnement, sont convertis en euros selon la **méthode du cours de clôture** : actifs et passifs, monétaires ou non, au cours de clôture ; produits et charges, dotations comprises, au cours moyen [V art. 272-17 et 272-18, p. 60] ; capitaux propres au cours historique (manuel) ; l'écart de conversion va en capitaux propres [V art. 272-21, p. 61].
- **Cours historique (0,25).** Si VELMURE Hungária ne faisait qu'imprimer pour la SA, à des prix fixés en euros, financée et dirigée par elle, elle serait non autonome : sa monnaie de fonctionnement serait l'euro et ses comptes seraient convertis au cours historique.

#### b. Bilan et compte de résultat convertis (2,5 pts)

**Bilan au 31/12/2026 (1,25)**

| Actif | kHUF | Cours | € | Passif | kHUF | Cours | € |
|---|---:|---:|---:|---|---:|---:|---:|
| Immobilisations nettes | 4 018 000 | 410 | 9 800 000 | Capital | 1 240 000 | 310 | 4 000 000 |
| Stocks | 1 008 600 | 410 | 2 460 000 | Réserves | 1 548 000 | contrevaleur | 3 490 000 |
| Clients | 1 176 700 | 410 | 2 870 000 | Résultat de 2026 | 332 100 | 405 | 820 000 |
| Disponibilités | 797 040 | 410 | 1 944 000 | Écart de conversion | — | solde | **– 700 000** |
| | | | | Emprunts | 2 521 500 | 410 | 6 150 000 |
| | | | | Fournisseurs | 907 740 | 410 | 2 214 000 |
| | | | | Dettes fiscales et sociales | 451 000 | 410 | 1 100 000 |
| **Total** | **7 000 340** | | **17 074 000** | **Total** | **7 000 340** | | **17 074 000** |

**Compte de résultat de 2026, au cours moyen de 405 (1,25)**

| | kHUF | € |
|---|---:|---:|
| Chiffre d'affaires | 10 530 000 | 26 000 000 |
| Achats consommés | – 4 920 750 | – 12 150 000 |
| Charges de personnel | – 2 624 400 | – 6 480 000 |
| Autres charges externes | – 1 476 225 | – 3 645 000 |
| Impôts et taxes | – 164 025 | – 405 000 |
| Dotations aux amortissements | – 818 100 | – 2 020 000 |
| Résultat d'exploitation | 526 500 | 1 300 000 |
| Résultat financier | – 161 595 | – 399 000 |
| Impôt sur les sociétés | – 32 805 | – 81 000 |
| **Résultat net** | **332 100** | **820 000** |

Bilan : 0,25 par bloc (actif ; capital et réserves ; résultat et écart de conversion en solde ; dettes), plus 0,25 pour l'équilibre. Compte de résultat : tous les postes au cours moyen, dotations comprises.

#### c. Écart de conversion (2 pts)

- **Écart cumulé au 31/12/2026 (0,5)** : capitaux propres au cours de clôture (3 120 100 kHUF / 410 = 7 610 000) – capital historique (4 000 000) – réserves à leur contrevaleur (3 490 000) – résultat au cours moyen (820 000) = **– 700 000 €**.
- **Variation de 2026 et décomposition (0,75)** : – 700 000 – (– 520 000) = **– 180 000 €**, dont :
  - écart sur les capitaux propres d'ouverture, convertis au cours de clôture de 2025 puis de 2026 : 2 788 000 kHUF / 410 – 2 788 000 kHUF / 400 = 6 800 000 – 6 970 000 = **– 170 000** ;
  - écart sur le résultat, converti au cours moyen et non au cours de clôture : 332 100 kHUF / 410 – 332 100 kHUF / 405 = 810 000 – 820 000 = **– 10 000**.
  Le forint s'est déprécié (400, puis 410 forints pour un euro) : l'actif net de la filiale vaut moins d'euros, d'où une perte de conversion.
- **Répartition (0,5)** : écart cumulé : groupe 80 % = **– 560 000**, minoritaires 20 % = **– 140 000** ; variation de 2026 : groupe **– 144 000**, minoritaires **– 36 000** ; écart antérieur (– 520 000) : groupe – 416 000, minoritaires – 104 000.
- **Présentation (0,25)** : la part du groupe figure dans les capitaux propres consolidés, au poste « Écarts de conversion », celle des tiers dans les intérêts minoritaires ; l'écart ne passe pas par le résultat, il n'y sera reporté qu'en cas de cession ou de liquidation de la participation [V art. 272-21, p. 61 ; F04 R13]. Aucun impôt différé (hypothèses générales).

**Erreurs fréquentes** : convertir le capital au cours de clôture ou le résultat au cours de clôture ; attribuer tout l'écart au groupe ; inscrire l'écart en résultat [JUR-G04 ; JUR-F02].

---

### 1.9 Opérations avec LAIZÉA (4,5 pts)

#### a. Marge interne sur les stocks de LAIZÉA (2,5 pts)

**Principe (0,75).** Pour une cession d'une entité intégrée globalement (la SA) à une entité intégrée proportionnellement (LAIZÉA), l'élimination du résultat interne est **limitée au pourcentage d'intégration** de l'entité contrôlée conjointement [V art. 261-4, p. 48 ; F03 § 18.3]. Les comptes consolidés ne reprennent que 50 % du stock de LAIZÉA : seule cette moitié contient une marge interne au groupe. L'autre moitié du stock appartient économiquement à TISSAMBRE, tiers au groupe : la marge correspondante est réalisée avec ce coparticipant, comme une vente à un client extérieur, et reste dans les comptes consolidés. La marge éliminée est attribuée à la SA, qui l'a réalisée (manuel), donc entièrement au groupe.

**Montants (0,5).** Marge au 31/12/2025 : 320 000 × 35 % × 50 % = **56 000** ; au 31/12/2026 : 480 000 × 35 % × 50 % = **84 000** ; incidence sur le résultat de 2026 : – 28 000 avant impôt, – 21 000 net.

**C3 (bilan) et C3R (compte de résultat), 1,25 pt**

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.VELMURE Réserves SA (56 000 × (1 – 25 %)) | 42 000 | |
| RST.VELMURE Résultat SA ((84 000 – 56 000) × (1 – 25 %)) | 21 000 | |
| IDA Impôt différé actif (84 000 × 25 %) | 21 000 | |
| 37 Stocks de marchandises (LAIZÉA, quote-part intégrée) | | 84 000 |
| *C3 – Élimination de 50 % de la marge interne sur les stocks de LAIZÉA* | **84 000** | **84 000** |
| 6037 Variation des stocks de marchandises (84 000 – 56 000) | 28 000 | |
| CH_ID Produit d'impôt différé (28 000 × 25 %) | | 7 000 |
| RES_CR Résultat | | 21 000 |
| *C3R – Élimination de la variation de la marge interne* | **28 000** | **28 000** |

C3 : 0,75 ; C3R : 0,5. La marge du stock d'ouverture, éliminée des réserves, s'est réalisée en 2026 (le stock a été vendu) ; celle du stock de clôture est éliminée du résultat : seule la variation (28 000) touche le résultat de 2026.

#### b. Ventes et créance réciproques (2 pts)

Entre une entité intégrée proportionnellement et une entité intégrée globalement, les produits et charges et les créances et dettes réciproques sont éliminés dans la limite du pourcentage d'intégration ; la différence entre le montant éliminé et celui des créances et dettes est assimilée à une créance ou à une dette envers les entités extérieures au groupe [V art. 261-3, p. 48 ; F03 § 18.3].

| Compte | Débit | Crédit |
|---|---:|---:|
| 701 Ventes de produits finis (SA, 2 400 000 × 50 %) | 1 200 000 | |
| 607 Achats de marchandises (LAIZÉA, quote-part intégrée) | | 1 200 000 |
| *C4 – Élimination des ventes de la SA à LAIZÉA, à hauteur de 50 %* | **1 200 000** | **1 200 000** |
| 401.LAIZEA Fournisseurs (LAIZÉA, 360 000 × 50 %) | 180 000 | |
| 411.VELMURE Clients (SA) | | 180 000 |
| *C5 – Élimination de la créance de la SA sur LAIZÉA, à hauteur de 50 %* | **180 000** | **180 000** |

C4 : 0,75 ; C5 : 0,75. **Partie non éliminée (0,5)** : le compte de résultat consolidé ne contient que 50 % des achats de LAIZÉA ; les ventes de la SA (100 %) sont éliminées pour cette moitié ; les 1 200 000 € restants sont des ventes à la part de TISSAMBRE, donc à l'extérieur du groupe. De même, le bilan consolidé ne contient que 180 000 € de la dette de LAIZÉA : les 180 000 € restants de la créance de la SA sont une créance sur l'extérieur (la part du coparticipant) et restent en clients consolidés.

**Erreurs fréquentes** : éliminer 100 % des ventes, de la créance ou de la marge, comme en intégration globale ; partager la marge avec des minoritaires de LAIZÉA [JUR-R05 ; JUR-G01].

---

### 1.10 Entrée de SORENVAL dans le périmètre : écart d'évaluation et écart d'acquisition (5,5 pts)

#### a. Actif net réévalué et écart d'acquisition (3 pts)

| Au 01/07/2026 | Montant |
|---|---:|
| Capital | 1 000 000 |
| Réserves | 2 600 000 |
| Résultat du 01/01 au 30/06/2026 | 200 000 |
| **Capitaux propres à la date d'acquisition** | **3 800 000** |
| Écart d'évaluation de l'atelier (1 540 000 – 900 000) | 640 000 |
| Impôt différé passif (640 000 × 25 %) | – 160 000 |
| **Actif net réévalué** | **4 280 000** |
| Quote-part acquise (75 %) | 3 210 000 |
| Coût d'acquisition des titres (prix ; aucun frais) | 4 530 000 |
| **Écart d'acquisition** | **1 320 000** |

Capitaux propres à la date d'acquisition, résultat du premier semestre compris : 0,5 ; écart d'évaluation et impôt différé : 0,75 ; actif net réévalué : 0,5 ; quote-part et écart d'acquisition : 0,75.

**Justifications (0,5).** L'écart d'évaluation est la différence entre la valeur d'entrée et la valeur comptable dans le bilan de l'entité retraité aux normes du groupe ; l'écart d'acquisition est la différence entre le coût d'acquisition et la part de l'acquéreur dans les actifs et passifs identifiables évalués à la date d'acquisition [V art. 231-9, p. 22 ; F05 § 1.2 et § 1.3]. Les impôts différés sur les écarts d'évaluation sont comptabilisés [V art. 232-1 ; art. 272-13 ; F05 § 1.2]. L'acquisition, payée comptant, relève de la méthode générale (annexe 1.8), même si les vendeurs contrôlent aussi la SA. Le résultat du premier semestre, acquis par la SA avec les titres, n'est pas un résultat du groupe : il fait partie des capitaux propres à la date d'acquisition. Les minoritaires (25 %) ont droit à l'actif net réévalué : 1 070 000 € [V art. 232-1 ; F05 § 3].

#### b. Amortissements et écritures (2,5 pts)

- **Amortissement de l'écart d'acquisition (0,5).** L'entité détermine la durée d'utilisation, limitée ou non, de l'écart d'acquisition à partir d'une analyse documentée des caractéristiques de l'opération ; à durée limitée, il est amorti linéairement sur cette durée (sur dix ans si elle ne peut être déterminée de manière fiable) ; à durée non limitée, il n'est pas amorti [V art. 231-11 et IR3, p. 23 ; F05 § 1.3 et § 9]. L'analyse de la direction (cycle de vie des collections, horizon des synergies) conclut à une durée limitée de 10 ans : amortissement linéaire à compter du 01/07/2026.
- **Montants (0,5)** : écart d'acquisition 1 320 000 / 10 × 6/12 = **66 000 €** ; écart d'évaluation 640 000 / 20 × 6/12 = **16 000 €**, impôt différé 4 000, net 12 000.

**C6 (bilan) et C6R (compte de résultat), 0,75**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2131 Bâtiments (1 540 000 – 900 000) | 640 000 | |
| RST.SORENVAL Résultat SORENVAL (16 000 × (1 – 25 %)) | 12 000 | |
| 2813 Amortissements des constructions (640 000 / 20 × 6/12) | | 16 000 |
| IDP Impôt différé passif ((640 000 – 16 000) × 25 %) | | 156 000 |
| RSV.SORENVAL Réserves SORENVAL (écart net à l'entrée : 640 000 × (1 – 25 %)) | | 480 000 |
| *C6 – Écart d'évaluation de l'atelier de Joigny* | **652 000** | **652 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 16 000 | |
| CH_ID Produit d'impôt différé (16 000 × 25 %) | | 4 000 |
| RES_CR Résultat | | 12 000 |
| *C6R – Amortissement du second semestre* | **16 000** | **16 000** |

**C7 (bilan) et C7R (compte de résultat), 0,75**

| Compte | Débit | Crédit |
|---|---:|---:|
| RST_G Résultat consolidé – part du groupe | 66 000 | |
| AMO_EA Amortissements de l'écart d'acquisition SORENVAL | | 66 000 |
| *C7 – Amortissement de l'écart d'acquisition (1 320 000 / 10 × 6/12)* | **66 000** | **66 000** |
| DOT_EA Dotations aux amortissements de l'écart d'acquisition | 66 000 | |
| RES_CR Résultat | | 66 000 |
| *C7R – Dotation de 2026, sur la ligne consacrée aux écarts d'acquisition* | **66 000** | **66 000** |

L'écart d'acquisition, qui ne revient qu'au groupe, est amorti contre le seul résultat part du groupe ; aucun impôt différé (hypothèses générales). Aucun calcul de valeur actuelle n'est demandé : l'analyse documentée ne relève aucun indice de perte de valeur.

**Erreurs fréquentes** : amortir l'écart d'acquisition ou l'écart d'évaluation sur douze mois ; inclure le résultat du premier semestre dans le résultat consolidé ; présenter l'amortissement comme un choix et non comme la conséquence de la durée d'utilisation [JUR-G02 ; JUR-G04].

---

### 1.11 Partage des capitaux propres (6 pts)

#### a. VELMURE Hungária (2,5 pts)

| Capitaux propres convertis au 31/12/2026 | Total (100 %) | Groupe (80 %) | Minoritaires (20 %) |
|---|---:|---:|---:|
| Capital (cours historique) | 4 000 000 | 3 200 000 | 800 000 |
| Réserves (contrevaleur) | 3 490 000 | 2 792 000 | 698 000 |
| Écart de conversion | – 700 000 | – 560 000 | – 140 000 |
| Résultat de 2026 (cours moyen) | 820 000 | 656 000 | 164 000 |
| **Total** | **7 610 000** | **6 088 000** | **1 522 000** |
| Élimination des titres | | – 3 200 000 | |
| **Part revenant au groupe et intérêts minoritaires** | | réserves 2 792 000 ; écart – 560 000 ; résultat 656 000 | **1 522 000** |

Tableau : 1,5 (capital et réserves 0,5 ; écart de conversion 0,5 ; résultat 0,25 ; élimination des titres 0,25). Titres souscrits à la constitution pour la valeur du capital converti à cette date (3 200 000 = 80 % × 4 000 000) : aucun écart d'acquisition.

**C8 (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.HUNGARIA Capital converti (1 240 000 kHUF / 310) | 4 000 000 | |
| RSV.HUNGARIA Réserves converties | 3 490 000 | |
| RST.HUNGARIA Résultat converti (332 100 kHUF / 405) | 820 000 | |
| ECV_G Écarts de conversion – part du groupe (80 % × – 700 000) | 560 000 | |
| ECV_M Intérêts minoritaires – écart de conversion (20 % × – 700 000) | 140 000 | |
| ECV.HUNGARIA Écart de conversion de la filiale (– 520 000 – 180 000) | | 700 000 |
| 261.VELMURE Titres de participation VELMURE Hungária | | 3 200 000 |
| RSV_G Réserves consolidées – part du groupe (80 % × 7 490 000 – 3 200 000) | | 2 792 000 |
| RST_G Résultat consolidé – part du groupe (80 % × 820 000) | | 656 000 |
| RSV_M Intérêts minoritaires – capital et réserves (20 % × 7 490 000) | | 1 498 000 |
| RST_M Intérêts minoritaires – résultat (20 % × 820 000) | | 164 000 |
| *C8 – Élimination des titres de VELMURE Hungária et partage* | **9 010 000** | **9 010 000** |

#### b. SORENVAL (2 pts)

| Capitaux propres retraités au 31/12/2026 | Total (100 %) | Groupe (75 %) | Minoritaires (25 %) |
|---|---:|---:|---:|
| Capital | 1 000 000 | 750 000 | 250 000 |
| Réserves (2 600 000) et résultat du premier semestre (200 000) | 2 800 000 | 2 100 000 | 700 000 |
| Écart d'évaluation net à l'entrée | 480 000 | 360 000 | 120 000 |
| **Capitaux propres acquis (01/07/2026)** | **4 280 000** | **3 210 000** | **1 070 000** |
| Élimination des titres | | – 4 530 000 | |
| Écart d'acquisition | | + 1 320 000 | |
| Réserves consolidées | | **0** | |
| Résultat du second semestre retraité (300 000 – 12 000) | 288 000 | 216 000 | 72 000 |
| **Part du groupe et intérêts minoritaires** | | résultat 216 000 (150 000 après amortissement de l'écart d'acquisition) | **1 142 000** |

Tableau : 1 (capitaux propres acquis et partage 0,5 ; résultat du seul second semestre 0,25 ; titres et écart d'acquisition 0,25).

**C9 (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.SORENVAL Capital | 1 000 000 | |
| RSV.SORENVAL Réserves retraitées (2 600 000 + 200 000 + 480 000) | 3 280 000 | |
| RST.SORENVAL Résultat retraité du second semestre (300 000 – 12 000) | 288 000 | |
| EA Écart d'acquisition SORENVAL | 1 320 000 | |
| 261.VELMURE Titres de participation SORENVAL | | 4 530 000 |
| RSV_M Intérêts minoritaires – capital et réserves (25 % × 4 280 000) | | 1 070 000 |
| RST_G Résultat consolidé – part du groupe (75 % × 288 000) | | 216 000 |
| RST_M Intérêts minoritaires – résultat (25 % × 288 000) | | 72 000 |
| *C9 – Élimination des titres de SORENVAL, écart d'acquisition et partage* | **5 888 000** | **5 888 000** |

Le résultat individuel de SORENVAL (500 000) comprend 200 000 € du premier semestre : ils sont reclassés dans les capitaux propres acquis (réserves de C9) ; le compte de résultat cumulé ne reprend que le second semestre.

#### c. LAIZÉA (1,5 pt)

| | Capitaux propres de LAIZÉA (100 %) | Intégrés (50 %) | Part du groupe |
|---|---:|---:|---:|
| Capital | 600 000 | 300 000 | éliminé contre les titres (300 000) |
| Réserves | 840 000 | 420 000 | 420 000 |
| Résultat de 2026 | 360 000 | 180 000 | 180 000 |

Élimination : 0,5.

**C10 (0,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.LAIZEA Capital intégré (600 000 × 50 %) | 300 000 | |
| RSV.LAIZEA Réserves intégrées (840 000 × 50 %) | 420 000 | |
| RST.LAIZEA Résultat intégré (360 000 × 50 %) | 180 000 | |
| 261.VELMURE Titres de participation LAIZÉA | | 300 000 |
| RSV_G Réserves consolidées – part du groupe | | 420 000 |
| RST_G Résultat consolidé – part du groupe | | 180 000 |
| *C10 – Élimination des titres de LAIZÉA (intégration proportionnelle)* | **900 000** | **900 000** |

**Absence d'intérêts minoritaires (0,5).** L'intégration proportionnelle ne cumule que 50 % des actifs, passifs, produits et charges de LAIZÉA, la fraction représentative des intérêts de la SA : la part de TISSAMBRE n'entre pas dans les comptes consolidés, il n'y a donc pas d'intérêts minoritaires à constater [V art. 221-3, p. 19 ; F03 § 3]. Les titres ayant été souscrits au nominal à la constitution, il n'y a ni écart d'évaluation ni écart d'acquisition.

**Synthèse (non notée).** Capitaux propres consolidés au 31/12/2026 : capital 9 000 000 ; réserves consolidées 45 121 647 (41 200 000 + 391 647 + 360 000 – 42 000 + 2 792 000 + 0 + 420 000) ; résultat part du groupe 7 488 099 (6 400 000 – 83 901 + 207 000 – 21 000 + 656 000 + 216 000 – 66 000 + 180 000) ; écarts de conversion – 560 000 ; capitaux propres part du groupe 61 049 746 ; intérêts minoritaires 2 664 000 (1 522 000 + 1 142 000), dont résultat 236 000 ; capitaux propres de l'ensemble 63 713 746.

**Erreurs fréquentes** : oublier l'écart de conversion dans le partage ou le laisser entièrement au groupe ; partager le résultat annuel de SORENVAL ; constater des minoritaires sur LAIZÉA [JUR-G04 ; JUR-G01].

---

### 1.12 Tableau des flux de trésorerie et annexe (5 pts)

#### a. Acquisition de SORENVAL, nette de la trésorerie acquise (1,5 pt)

Prix payé comptant le 01/07/2026 : 4 530 000 ; trésorerie de SORENVAL à cette date : 410 000. **Flux d'investissement : – (4 530 000 – 410 000) = – 4 120 000 €** (0,75).

**Justification (0,75).** La ligne du modèle consacrée aux entrées dans le périmètre porte le prix d'achat diminué de la trésorerie acquise [V art. 282-43, note (3), p. 92 ; F14 § 1.5 et § 17]. Les disponibilités de SORENVAL, intégrée globalement, entrent pour 100 % dans la trésorerie consolidée à cette date sans qu'aucun flux ne les ait produites : le décaissement du groupe n'est que de 4 120 000 €. Les flux de SORENVAL du second semestre figurent dans les autres lignes ; aucun frais d'acquisition n'est à ajouter.

#### b. Incidence des variations des cours des devises (1,5 pt)

Seule VELMURE Hungária tient ses comptes en devises. Selon la convention du manuel :

| VELMURE Hungária | kHUF | Cours | € |
|---|---:|---:|---:|
| Trésorerie au 01/01/2026 (comprise dans la trésorerie d'ouverture) | 664 200 | 400 | 1 660 500 |
| Flux de 2026 (compris dans les flux du tableau) | 132 840 | 405 | 328 000 |
| Trésorerie au 31/12/2026 (comprise dans la trésorerie de clôture) | 797 040 | 410 | 1 944 000 |
| **Incidence des variations des cours** (1 944 000 – 1 660 500 – 328 000) | | | **– 44 500** |

Calcul : 0,5 ; explication (0,5) : la trésorerie d'ouverture de la filiale perd 40 500 € (664 200 kHUF / 410 – 664 200 kHUF / 400) et ses flux de l'année 4 000 € (132 840 kHUF / 410 – 132 840 kHUF / 405), du fait de la baisse du forint ; ce n'est pas un flux de trésorerie, mais un effet de conversion, présenté à part.

**Tableau complété (0,5)** : flux net d'investissement – 7 840 000 + 120 000 – 4 120 000 = **– 11 840 000** ; variation de trésorerie 14 260 000 – 11 840 000 – 1 000 000 = **+ 1 420 000** ; contrôle : 8 034 500 + 1 420 000 – 44 500 = **9 410 000**, trésorerie de clôture.

**Réponses tolérées** : un candidat qui déduit l'incidence de la trésorerie de clôture (9 410 000 – 8 034 500 – 1 420 000) a 0,5 point sur 1 s'il ne l'explique pas par les cours.

#### c. Informations de l'annexe (2 pts)

- **Conversion (0,5)** : méthode retenue pour chaque entité étrangère et sa justification (VELMURE Hungária autonome, cours de clôture ; capitaux propres au cours historique ; destination de l'écart) au titre des méthodes comptables [V art. 282-2 ; F14 § 10 et § 15] ; **analyse des écarts de conversion** résultant de l'intégration des filiales étrangères, en précisant ceux qui proviennent de la zone euro (ici aucun) : écart de l'exercice – 180 000, dont – 144 000 pour le groupe, cumul – 560 000 dans les capitaux propres consolidés [V art. 282-21, p. 83 ; F14 § 15] ; incidence des cours sur la trésorerie (– 44 500).
- **Entrée de SORENVAL dans le périmètre (1)** : à la date d'entrée, coût d'acquisition (4 530 000 €, payés comptant) et montant de l'écart d'acquisition (1 320 000 €) ; modalités de détermination de la valeur d'entrée des actifs et passifs identifiés (atelier évalué par un expert : écart de 640 000 €, impôt différé de 160 000 €) ; impact de l'acquisition sur les postes des états et du tableau des flux (décaissement net de 4 120 000 €) ; chiffre d'affaires et résultat de SORENVAL depuis le 01/07/2026, et information établie comme si l'entrée était intervenue au 01/01/2026 [V art. 282-7, p. 76-77 ; F14 § 17] ; nom, siège, fraction du capital détenue (75 %) et méthode (intégration globale) [V art. 282-3 ; F14 § 10].
- **Écart d'acquisition (0,5)** : modalités de détermination de la **durée d'utilisation** (analyse des synergies et du cycle de vie des collections, durée limitée de 10 ans) [V art. 282-7] ; note sur les écarts d'acquisition : écart positif amorti, avec son montant brut (1 320 000), ses amortissements (66 000) et sa valeur nette (1 254 000), et sa durée d'utilisation ; modalités de l'examen de sa valeur [V art. 282-22, p. 83 ; F14 § 13].

**Erreurs fréquentes** : porter le prix entier en investissement, ou la trésorerie acquise en flux d'activité ; traiter l'incidence des cours comme un flux d'activité ; donner une liste d'informations sans lien avec le cas [JUR-F07 ; JUR-F02].

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification, distinction avec une cession et une scission, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : conditions, agrément et conservation, conséquences, droit commun | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2 |
| 2.3 a) Nombre d'actions, augmentation de capital, prime d'apport | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1 |
| 2.3 b) Soulte, limite légale, condition fiscale | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.3 c) Répartition du capital d'HÉLIVONNE après l'opération | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1 |
| 2.4 Mode d'évaluation des apports, cas de la prise de contrôle | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 3 |
| 2.5 Plus-values, provision pour impôts, fonds commercial, composition de l'apport | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3 |
| 2.6 a) VAUCHERAN : apport, actions et soulte reçues, participation, traitement fiscal du résultat d'apport | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) ; `1.1.b` | 3 |
| 2.6 b) HÉLIVONNE : augmentation de capital, soulte, réalisation des apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 3 |
| 2.7 a) HÉLIVONNE : frais de l'opération | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 1 |
| 2.7 b) HÉLIVONNE : réintégration de 2027 et reprise de la provision pour impôts | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) ; `1.1.b` | 1 |
| 2.7 c) VAUCHERAN : valeur fiscale des actions HÉLIVONNE | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) ; `1.1.b` | 1 |
| 2.8 Note à M. VAUCHERAN et à Mme FERLANGES | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Qualification et référentiel (2 pts)

- *Qualification (0,75 pt).* L'opération est un **apport partiel d'actif** : VAUCHERAN transmet à HÉLIVONNE, société existante, un ensemble d'actifs et de passifs qui forme une **branche autonome** (la préparation et la surgélation des escargots), et c'est **VAUCHERAN elle-même** qui reçoit en échange des actions nouvelles d'HÉLIVONNE, avec une soulte d'arrondi [V PCG art. 710-2, F01 § 1]. VAUCHERAN **n'est pas dissoute** : elle garde son activité de plats cuisinés et sa branche est remplacée, à son actif, par une participation plus importante dans HÉLIVONNE. Les deux sociétés soumettent l'apport, d'un commun accord, au régime juridique des scissions, ce que permet le Code de commerce [V C. com. L. 236-27, al. 1, F01 § 4] : l'opération reste un apport partiel d'actif, mais elle suit les règles de la scission, notamment la limite de la soulte (2.3 b).
- *Différence avec une cession de la branche (0,5 pt).* Dans une **cession**, HÉLIVONNE paierait la branche **en numéraire** (ou à crédit) : VAUCHERAN encaisserait un prix, ne deviendrait pas associée plus importante d'HÉLIVONNE et serait imposée immédiatement sur la plus-value de cession ; HÉLIVONNE devrait financer ce prix. Dans l'apport, la branche est payée **en actions émises** par HÉLIVONNE : aucune trésorerie ne sort (hors soulte de 48 €) et VAUCHERAN reste exposée, à travers sa participation, à l'activité qu'elle apporte.
- *Différence avec une scission (0,5 pt).* Dans une **scission**, VAUCHERAN transmettrait **tout son patrimoine** à plusieurs sociétés et **disparaîtrait**, et ce sont **ses associés**, la famille VAUCHERAN, qui recevraient les titres des sociétés bénéficiaires [V C. com. L. 236-18, al. 1 et 3, F01 § 1]. Ici, une partie seulement du patrimoine est transmise, à une seule société, VAUCHERAN subsiste et reçoit elle-même les titres.
- *Référentiel (0,25 pt).* L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié), qui vise les apports partiels d'actif rémunérés par des titres et retracés dans un traité, et fixe le mode d'évaluation des apports [V PCG art. 710-1, 720-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur (2 pts)

- *Conditions (0,75 pt).*
  - Les sociétés participantes sont **soumises à l'impôt sur les sociétés** [V CGI art. 210 C-1, F02 § 1].
  - L'opération est un apport partiel d'actif au sens fiscal : apport, sans dissolution, d'une **branche complète d'activité** contre des titres de la bénéficiaire [V CGI art. 210-0 A, I, 4°, F02 § 1]. La branche est une exploitation autonome, capable de fonctionner par ses propres moyens [V BOI-IS-FUS-20-20 § 10 à 90, F02 § 1] : son propre site (terrain, atelier, chambre froide, ligne de surgélation, distincts de l'atelier des plats cuisinés), ses 24 salariés, sa clientèle propre, ses stocks, créances, dettes fournisseurs et l'emprunt qui l'a financée ; les services communs (comptabilité, paie, trésorerie) peuvent rester chez VAUCHERAN.
  - **Motif économique** valable [V CGI art. 210-0 A, III, F02 § 1] : recentrage de VAUCHERAN sur les plats cuisinés, intégration de la préparation par l'éleveur.
  - **Ni agrément, ni engagement de conservation** : pour l'apport d'une branche complète, le régime de faveur s'applique **de plein droit** ; depuis le 01/01/2018, VAUCHERAN n'a plus à s'engager à conserver pendant trois ans les actions reçues [V CGI art. 210 B-1 ; BOI-IS-FUS-20-40, F02 § 1]. L'agrément, avec un engagement de conservation de trois ans, ne serait exigé que si les éléments apportés ne formaient pas une branche complète [V CGI art. 210 B-3, F02 § 1].
- *Conséquences pour VAUCHERAN (0,5 pt).* La **plus-value d'apport** de 885 000 – 590 000 = **295 000 €** n'est **pas soumise à l'IS** en 2027 [V CGI art. 210 A-1 et 210 B-1, F02 § 2]. En contrepartie, la plus-value de cession future des **13 014 actions** reçues sera calculée d'après la **valeur fiscale des éléments apportés**, soit **590 000 €**, et non d'après leur valeur d'inscription [V CGI art. 210 B-2, F02 § 1] : l'imposition est **reportée**, non effacée (2.7 c).
- *Engagements d'HÉLIVONNE (0,5 pt)* [V CGI art. 210 A-3, F02 § 2 et § 4] :
  - calculer la plus-value de cession future du **terrain**, bien non amortissable, d'après sa valeur fiscale chez VAUCHERAN, **60 000 €** (c) ;
  - **réintégrer** dans ses résultats imposables les plus-values sur les **biens amortissables**, par parts égales : celle de l'atelier et de la chambre froide (construction) sur **15 ans**, 120 000 / 15 = **8 000 €** par an, celle de la ligne de surgélation sur **5 ans**, 60 000 / 5 = **12 000 €** par an (d). La plus-value sur la construction représente 120 000 / 180 000 = 66,67 % de la plus-value nette sur biens amortissables, moins de 90 % : la durée moyenne pondérée ne s'applique pas. En contrepartie, HÉLIVONNE amortit ces biens, y compris fiscalement, sur leur valeur d'apport ;
  - inscrire les **stocks** à leur valeur fiscale chez VAUCHERAN (e) : leur valeur d'apport (170 000 €) lui est égale, aucun profit n'est à imposer.
- *Droit commun (0,25 pt).* L'apport serait traité comme une cession : VAUCHERAN paierait en 2027 un IS de 295 000 × 25 % = **73 750 €**, et HÉLIVONNE n'aurait aucune plus-value à réintégrer ni provision pour impôts à intégrer à l'apport [V F02 § 6].

---

### 2.3 Rémunération, soulte et répartition du capital (4 pts)

**a) Nombre d'actions, augmentation de capital et prime d'apport (1 pt)**
- *Nombre théorique (0,25 pt).* Dans un apport partiel d'actif, le nombre d'actions se déduit directement de la valeur de la branche [V F01 § 4] : 885 000 / 68 = **13 014,71 actions**. Cette valeur est celle du traité, quel que soit le mode d'évaluation des apports [V PCG art. 740-1, F01 § 1].
- *Projet de traité (0,25 pt).* Arrondi à l'unité inférieure : **13 014 actions** de 10 €.
- *Augmentation de capital (0,25 pt).* 13 014 × 10 = **130 140 €**.
- *Prime d'apport (0,25 pt).* Valeur des apports – augmentation de capital – soulte : 885 000 – 130 140 – 48 = **754 812 €**. Contrôle : 13 014 × (68 – 10) = 754 812 €. La soulte, payée en espèces par HÉLIVONNE, ne rémunère pas une part du capital : elle diminue la prime [V F01 § 4 et § 9].

**b) Soulte (2 pts)**
- *Soulte (0,75 pt).* 885 000 – 13 014 × 68 = 885 000 – 884 952 = **48 €**, versés par HÉLIVONNE à VAUCHERAN : c'est la valeur des 0,71 action qui ne peut être remise ; VAUCHERAN reçoit ainsi 884 952 + 48 = 885 000 €, la valeur de la branche, sans transfert de valeur entre les deux sociétés [V BOI-IS-FUS-30-20 § 20 et 30, F02 § 1].
- *Limite légale (0,75 pt).* L'apport étant soumis au régime juridique des scissions, la règle de la scission s'applique : la soulte en espèces ne peut dépasser **10 % de la valeur nominale des actions attribuées** [V C. com. L. 236-27 et L. 236-18, al. 3, F01 § 4], soit 10 % × 13 014 × 10 = **13 014 €**. La soulte de 48 € est **légale**.
- *Condition fiscale (0,5 pt).* Le régime de faveur est réservé aux apports qui ne procurent aucune liquidité à l'apporteuse, mais il n'est pas refusé lorsque la soulte est **inférieure à la valeur d'une action** de la bénéficiaire (annexe 2.5) [V BOI-IS-FUS-20-20 § 130, F02 § 1] : 48 € < 68 €, la soulte **ne remet pas en cause** le régime de faveur. Une soulte légale mais supérieure à 68 € l'exposerait : la condition fiscale est plus stricte que la limite légale.

**c) Répartition du capital d'HÉLIVONNE après l'opération (1 pt)**

| Associé | Actions avant | Actions émises | Actions après | % du capital et des droits de vote |
|---|---:|---:|---:|---:|
| SAS FERLANGES Participations | 30 000 | | 30 000 | 56,59 % |
| SA VAUCHERAN Traiteur | 6 000 | 13 014 | 19 014 | 35,87 % |
| Mme Odile BRAVARD | 2 000 | | 2 000 | 3,77 % |
| M. Julien SERMOISE | 2 000 | | 2 000 | 3,77 % |
| **Total** | **40 000** | **13 014** | **53 014** | **100 %** |

Tableau (0,5) ; commentaire (0,5) : les actions nouvelles **s'ajoutent aux 6 000 actions** que VAUCHERAN détient depuis 2021 : elle passe de 15 % à **35,87 %** (les seules actions nouvelles en représentent 24,55 %). FERLANGES Participations est diluée de 75 % à **56,59 %**, mais **garde la majorité** des droits de vote. Le capital d'HÉLIVONNE passe à 53 014 × 10 = 530 140 €.

---

### 2.4 Mode d'évaluation des apports (3 pts)

- *Situation de contrôle (0,75 pt).* Avant l'opération, VAUCHERAN détient 15 % d'HÉLIVONNE, ce qui ne lui donne pas le contrôle ; HÉLIVONNE ne détient aucune action VAUCHERAN ; les deux sociétés ne sont pas contrôlées par une même entité : HÉLIVONNE l'est par la personne morale FERLANGES Participations (75 %), VAUCHERAN par la famille VAUCHERAN, sans lien avec FERLANGES (annexe 2.1). L'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1 et 741-2, F01 § 2.1].
- *Sens de l'opération (1 pt).* Le sens s'apprécie sur la position de VAUCHERAN **après** l'opération, en **ajoutant** les actions reçues à celles qu'elle détient déjà : 19 014 / 53 014 = **35,87 %** (2.3 c). VAUCHERAN **perd le contrôle** de la branche et **ne prend pas le contrôle** d'HÉLIVONNE, dont FERLANGES Participations garde la majorité (56,59 %) et la désignation du président, sans pacte : l'apport est réalisé **à l'endroit** [V PCG art. 742-1, F01 § 2.2]. La branche est la cible, HÉLIVONNE l'initiatrice.
- *Mode d'évaluation (0,5 pt).* Apport **à l'endroit sous contrôle distinct** : **valeur réelle** [V PCG art. 743-1, F01 § 2.3]. HÉLIVONNE acquiert une activité qu'elle ne contrôlait pas : l'opération est traitée comme une acquisition.
- *Si VAUCHERAN obtenait la majorité (0,75 pt).* VAUCHERAN **prendrait le contrôle** d'HÉLIVONNE : l'apport serait **à l'envers** [V PCG art. 742-2, F01 § 2.2], et les apports seraient évalués à la **valeur comptable** [V PCG art. 743-1, F01 § 2.3] : VAUCHERAN garderait, par sa participation majoritaire, le contrôle de la branche, qu'il n'y aurait pas lieu de réévaluer. Il faudrait pour cela que (6 000 + n) / (40 000 + n) > 50 %, soit n > 28 000 : **à partir de 28 001 actions** émises (34 001 / 68 001 = 50,001 % ; avec 28 000 actions, VAUCHERAN n'aurait que 50 %), c'est-à-dire une branche valant au moins 28 001 × 68 = 1 904 068 €, plus du double de sa valeur (885 000 €). La conclusion est donc nette.

---

### 2.5 Valeur des apports et provision pour impôts (3 pts)

- *Actif net comptable et plus-values (0,75 pt).* Actif net comptable de la branche : 920 000 – 330 000 = **590 000 €**.

| Élément (en €) | Valeur nette comptable = valeur fiscale | Valeur réelle | Plus-value |
|---|---:|---:|---:|
| Terrain de l'atelier | 60 000 | 90 000 | 30 000 |
| Atelier et chambre froide | 240 000 | 360 000 | 120 000 |
| Ligne de surgélation | 240 000 | 300 000 | 60 000 |
| Stocks et clients | 380 000 | 380 000 | – |
| **Total** | | | **210 000** |

- *Provision pour impôts (1 pt).*
  - **Atelier et chambre froide, ligne de surgélation** : biens **amortissables** dont les plus-values, non imposées chez VAUCHERAN, seront réintégrées dans le résultat imposable d'HÉLIVONNE (2.2) : l'apport comprend un **passif d'impôt différé** de 120 000 × 25 % + 60 000 × 25 % = 30 000 + 15 000 = **45 000 €**, inscrit en **provision pour impôts** [V PCG art. 744-1, F01 § 3.3, F02 § 6].
  - **Terrain** : bien **non amortissable** dont la plus-value ne sera imposée qu'à sa cession, qu'HÉLIVONNE n'envisage pas : selon la convention de l'annexe 2.5, **aucun impôt différé** [F01 § 3.3].
  - **Stocks et clients** : valeur d'apport égale à la valeur fiscale, aucun écart. **Fonds commercial** : écart résiduel, non amorti ni en comptabilité ni fiscalement, aucun impôt différé (annexe 2.5) [F01 § 3.3]. La branche ne comporte ni provision réglementée ni subvention à reconstituer, ni engagement de retraite apporté.
- *Actif net identifié et fonds commercial (0,5 pt).* Actif net réel identifié : 590 000 + 210 000 – 45 000 = **755 000 €** ; fonds commercial : 885 000 – 755 000 = **130 000 €** (compte 207) [V PCG art. 744-1, F01 § 3.1]. Il représente la clientèle et le savoir-faire de l'équipe, non identifiables séparément.
- *Composition de l'apport (0,75 pt).*

| Élément (en €) | Valeur d'apport |
|---|---:|
| Fonds commercial | 130 000 |
| Terrain | 90 000 |
| Atelier et chambre froide | 360 000 |
| Ligne de surgélation | 300 000 |
| Produits finis | 170 000 |
| Clients | 210 000 |
| **Total des actifs** | **1 260 000** |
| Provision pour impôts | – 45 000 |
| Emprunt | – 220 000 |
| Fournisseurs | – 110 000 |
| **Valeur des apports** | **885 000** |

---

### 2.6 Écritures au 1er mars 2027 (6 pts)

Toutes les écritures ci-dessous sont équilibrées.

**a) VAUCHERAN (3 pts)**

**A1 — Apport de la branche (1,5 pt).** Sortie des actifs pour leur valeur brute et de leurs amortissements (0,5) ; sortie des passifs (0,25) ; créance sur HÉLIVONNE pour la valeur d'apport (0,25) ; **plus-value d'apport** de 885 000 – 590 000 = 295 000 €, présentée en résultat exceptionnel (annexe 2.5) (0,5) [V PCG art. 1212-26, art. 513-5, F01 § 9].

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – HÉLIVONNE, compte d'apport | 885 000 | |
| 2813 Amortissements des constructions | 280 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 140 000 | |
| 164 Emprunts | 220 000 | |
| 401 Fournisseurs | 110 000 | |
| 211 Terrains | | 60 000 |
| 2131 Bâtiments | | 520 000 |
| 2154 Matériels industriels | | 380 000 |
| 355 Produits finis | | 170 000 |
| 411 Clients | | 210 000 |
| 778 Autres produits exceptionnels (plus-value d'apport) | | 295 000 |
| **Total** | **1 635 000** | **1 635 000** |

**A2 — Réception des actions et de la soulte (0,75 pt).** Les actions reçues sont inscrites en titres de participation pour leur **valeur d'apport** [V PCG art. 1212-26, F01 § 9] : 13 014 × 68 = 884 952 € ; la soulte est encaissée.

| Compte | Débit | Crédit |
|---|---:|---:|
| 261 Titres de participation (13 014 actions HÉLIVONNE) | 884 952 | |
| 512 Banques (soulte) | 48 | |
| 467 Divers comptes débiteurs – HÉLIVONNE, compte d'apport | | 885 000 |

**Participation dans HÉLIVONNE (0,25 pt).** Les actions reçues s'ajoutent aux 6 000 actions acquises en 2021 : le compte 261 HÉLIVONNE s'élève à 240 000 + 884 952 = **1 124 952 €** pour 19 014 actions.

**Traitement fiscal du résultat d'apport (0,5 pt).** Le sursis d'imposition ne se traduit pas en comptabilité : la plus-value de 295 000 € figure dans le résultat comptable de 2027, puis elle est **déduite de manière extra-comptable** pour le calcul du résultat imposable [V CGI art. 210 A-1, F02 § 1 ; déduction : conséquence directe, comme pour le boni exonéré, F02 § 2 bis]. Aucune provision pour impôts n'est constatée chez VAUCHERAN, qui ne comptabilise pas d'impôts différés.

**b) HÉLIVONNE (3 pts)**

**A3 — Augmentation de capital et soulte (1 pt).** Capital et prime (0,75) ; soulte et compte d'apport (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (VAUCHERAN) | 885 000 | |
| 101 Capital (13 014 × 10) | | 130 140 |
| 1043 Primes d'apport | | 754 812 |
| 512 Banques (soulte versée à VAUCHERAN) | | 48 |

**A4 — Réalisation des apports à la valeur réelle (2 pts).** Immobilisations inscrites pour leur **valeur réelle**, qui devient leur valeur brute, sans reprise des amortissements de VAUCHERAN (0,75) ; fonds commercial (0,25) ; stocks et clients (0,25) ; provision pour impôts (0,5) ; dettes et compte d'apport (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 207 Fonds commercial | 130 000 | |
| 211 Terrains | 90 000 | |
| 2131 Bâtiments (atelier et chambre froide) | 360 000 | |
| 2154 Matériels industriels (ligne de surgélation) | 300 000 | |
| 355 Produits finis | 170 000 | |
| 411 Clients | 210 000 | |
| 1523 Provisions pour impôts | | 45 000 |
| 164 Emprunts | | 220 000 |
| 401 Fournisseurs | | 110 000 |
| 4561 Associés – Comptes d'apport en société (VAUCHERAN) | | 885 000 |
| **Total** | **1 260 000** | **1 260 000** |

---

### 2.7 Écritures complémentaires et suivi fiscal (3 pts)

**a) A5 — Frais de l'opération chez HÉLIVONNE (1 pt).** Les frais d'augmentation de capital peuvent être imputés sur la prime [V PCG art. 212-9, F01 § 7], pour leur montant **net d'impôt**, comme le prévoit l'annexe 2.6 [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7] : 24 000 × 75 % = **18 000 €** sur la prime (0,5) ; économie d'impôt de 6 000 € (0,25) ; écriture (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 1043 Primes d'apport | 18 000 | |
| 444 État – Impôts sur les bénéfices | 6 000 | |
| 512 Banques | | 24 000 |

Prime d'apport après l'opération : 754 812 – 18 000 = **736 812 €**.

**b) Suivi fiscal de 2027 chez HÉLIVONNE (1 pt).**
- *Réintégration (0,5).* HÉLIVONNE réintègre dans le résultat de chacun des exercices de la période de réintégration une fraction égale de la plus-value, **y compris en 2027**, sans prorata (annexe 2.5) [V BOI-IS-FUS-10-20-40-20 § 110 et 120, F02 § 4] : 120 000 / 15 + 60 000 / 5 = 8 000 + 12 000 = **20 000 €**, réintégrés extra-comptablement ; impôt correspondant : 20 000 × 25 % = **5 000 €**. Ensuite : 20 000 € par an jusqu'en 2031, puis 8 000 € par an jusqu'en 2041.
- *Écriture (0,5).* La provision pour impôts intégrée à l'apport est **reprise en résultat en fonction de son utilisation** [V PCG art. 744-1, F01 § 3.1 ; annexe 2.7], c'est-à-dire à hauteur de l'impôt qu'HÉLIVONNE paie sur la fraction réintégrée, par le compte prévu à l'annexe 2.5. Solde au 31/12/2027 : 45 000 – 5 000 = **40 000 €**.

| Compte | Débit | Crédit |
|---|---:|---:|
| 1523 Provisions pour impôts | 5 000 | |
| 7875 Reprises sur provisions exceptionnelles | | 5 000 |

**c) Valeur fiscale des actions HÉLIVONNE chez VAUCHERAN (1 pt).**
- *Montants (0,5).* Valeur comptable : **1 124 952 €** (240 000 + 884 952). Valeur fiscale : 240 000 € pour les actions acquises en 2021 (leur coût) et, pour les 13 014 actions reçues, la **valeur fiscale des éléments apportés**, **590 000 €** [V CGI art. 210 B-2, F02 § 1], soit **830 000 €**. Écart : 1 124 952 – 830 000 = **294 952 €**, qui correspond à la plus-value d'apport en sursis (295 000 €) diminuée de la soulte encaissée (48 €).
- *Portée (0,5).* VAUCHERAN suit cette valeur hors comptabilité ; aucune écriture n'est passée et aucun impôt différé n'est comptabilisé dans ses comptes individuels. À la cession des actions, la plus-value imposable sera calculée sur 830 000 € et dépassera la plus-value comptable de 294 952 € : c'est à ce moment que l'impôt reporté en 2027 sera acquitté, selon le régime d'imposition applicable à la cession, qui n'est pas à traiter ici.

---

### 2.8 Note à M. VAUCHERAN et à Mme FERLANGES (2 pts)

*Objet : effets de l'apport de la branche « escargots » sur les comptes de VAUCHERAN et d'HÉLIVONNE.*

| VAUCHERAN (en €) | Avant | Apport | Après |
|---|---:|---:|---:|
| Immobilisations corporelles nettes | 2 850 000 | – 540 000 | 2 310 000 |
| Titres de participation HÉLIVONNE | 240 000 | + 884 952 | 1 124 952 |
| Stocks | 620 000 | – 170 000 | 450 000 |
| Clients | 940 000 | – 210 000 | 730 000 |
| Disponibilités | 350 000 | + 48 | 350 048 |
| **Total de l'actif** | **5 000 000** | **– 35 000** | **4 965 000** |
| Capitaux propres | 2 800 000 | + 295 000 | 3 095 000 |
| Emprunts | 1 300 000 | – 220 000 | 1 080 000 |
| Fournisseurs | 560 000 | – 110 000 | 450 000 |
| Dettes fiscales et sociales | 340 000 | | 340 000 |
| **Total du passif** | **5 000 000** | **– 35 000** | **4 965 000** |

- *VAUCHERAN (0,75 pt).* La branche (920 000 € d'actifs, 330 000 € de dettes) est remplacée par des actions HÉLIVONNE : la participation passe de 240 000 € à **1 124 952 €** (22,66 % de l'actif). Les capitaux propres augmentent de la **plus-value d'apport de 295 000 €** (produit exceptionnel de 2027, non encaissé, non imposé en 2027 et non renouvelable), à **3 095 000 €**. Avec **35,87 %**, VAUCHERAN est un associé important d'HÉLIVONNE mais reste **minoritaire**, sans pacte ni dirigeant désigné : c'est une participation durable, inscrite en titres de participation, qui ne lui donne pas le contrôle de son ancienne branche ; elle n'en tirera de trésorerie que par les dividendes ou par une cession.
- *HÉLIVONNE (0,5 pt).* Capitaux propres après l'opération : capital 530 140 + prime d'apport 736 812 + réserve légale 40 000 + autres réserves 1 160 000 = **2 466 952 €** (1 600 000 + 885 000 – 48 – 18 000). Le bilan comprend désormais un fonds commercial de 130 000 €, non amorti (annexe 2.5) mais à déprécier s'il perd de sa valeur, et une provision pour impôts de 45 000 € qui sera reprise au rythme des réintégrations (5 000 € par an jusqu'en 2031, puis 2 000 € par an).
- *Enjeux (0,75 pt).*
  - *FERLANGES Participations* : diluée de 75 % à **56,59 %**, elle **garde le contrôle** d'HÉLIVONNE et la désignation de son président ; elle compte désormais un associé à 35,87 %, client historique de l'élevage, dont l'avis pèsera dans les décisions et qu'il faudra associer à la politique de dividendes. Sa marge est étroite : une nouvelle émission d'au moins 6 986 actions à laquelle elle ne souscrirait pas lui ferait perdre la majorité (30 000 / 60 000 = 50 %).
  - *Banque qui a financé la ligne de surgélation* : l'emprunt de 220 000 € suit la ligne chez **HÉLIVONNE**, dont les emprunts passent à 740 000 € pour des capitaux propres de 2 466 952 € (rapport de 0,30, contre 0,325 avant) : le débiteur est solide et le bien financé reste dans son patrimoine. Chez VAUCHERAN, les emprunts tombent à 1 080 000 € pour 3 095 000 € de capitaux propres (0,35 contre 0,46), mais une partie de l'actif productif est remplacée par une participation minoritaire non cotée, moins facile à mobiliser en garantie.
  - *Cession future* : aucun engagement de conservation n'est exigé (2.2), mais une cession des actions HÉLIVONNE par VAUCHERAN rendrait imposable la plus-value en sursis (calcul sur 830 000 €, 2.7 c) ; chez HÉLIVONNE, la cession de l'atelier ou de la ligne entraînerait l'imposition immédiate de la fraction de plus-value non encore réintégrée, et celle du terrain une plus-value calculée sur 60 000 € [V CGI art. 210 A-3, c et d, F02 § 2 et § 4].

---

### Réponses tolérées
- **2.1** : distinction avec la scission fondée sur la seule disparition de la société scindée, si la remise des titres aux associés est implicite dans le raisonnement.
- **2.2** : sursis présenté comme une « exonération sous condition » si la contrepartie (valeur fiscale des actions, 210 B-2) est indiquée ; réintégrations présentées en total (20 000 € par an pendant cinq ans, puis 8 000 €) ; mention d'un engagement de conservation **dans le seul cas de l'agrément**.
- **2.3 a** : nombre théorique arrondi à 13 015 si le candidat retient ensuite 13 014 conformément au traité ; prime calculée en deux temps (885 000 – 130 140 = 754 860, puis – 48).
- **2.3 b** : limite légale vérifiée avec la règle de la fusion (C. com. L. 236-1), même plafond de 10 % du nominal des actions attribuées.
- **2.4** : seuil exprimé en valeur de la branche (au moins 1 904 068 €, ou plus de 1 904 000 €) plutôt qu'en nombre d'actions.
- **2.5** : impôt différé calculé en une seule fois sur 180 000 € ; présentation de l'apport en partant de l'actif net comptable.
- **2.6 a** : A1 et A2 réunies, ou actions inscrites pour 885 000 € si la soulte est portée en déduction dans une écriture distincte ; écriture de l'apporteuse sans compte d'apport (titres et banque débités directement).
- **2.6 b** : soulte inscrite d'abord au crédit d'un compte 467, puis réglée par le 512 ; A3 et A4 réunies.
- **2.7 b** : reprise par le compte 7815, si le candidat justifie son choix ; reprise présentée sans écriture mais avec le montant exact et la justification (0,25 sur l'écriture).
- **2.8** : capitaux propres de VAUCHERAN présentés sans la plus-value, si le candidat le signale et chiffre son effet à part.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime d'apport calculée sans déduire la soulte (754 860 €), sur l'actif net comptable (590 000 – 130 140) ou sur l'actif net identifié sans le fonds commercial ; frais imputés pour leur montant brut (24 000 €).
- `JUR-R05` Difficulté à s'adapter à la détention préalable : sens de l'opération apprécié sur les seules actions nouvelles (24,55 %) ou, à l'inverse, contrôle commun déduit des 15 % détenus ; actions attribuées aux associés de VAUCHERAN au lieu de VAUCHERAN ; parité calculée entre deux valeurs unitaires alors que le nombre d'actions se déduit de la valeur de la branche.
- `JUR-F07` Annexes mal exploitées : impôt différé calculé sur le terrain malgré la convention de l'annexe 2.5, ou sur le fonds commercial ; provision pour impôts omise ; réintégration de 2027 calculée au prorata de dix mois alors que l'annexe 2.5 l'écarte ; titres détenus depuis 2021 oubliés dans la participation et dans sa valeur fiscale.
- `JUR-F04` Absence de contrôle d'équilibre des écritures A1 et A4.
- Erreurs propres à ce cas : engagement de conservation de trois ans présenté comme une condition du régime de faveur pour une branche complète ; amortissements de VAUCHERAN repris chez HÉLIVONNE alors que les apports sont à la valeur réelle ; plus-value d'apport non constatée chez VAUCHERAN ; provision pour impôts constatée chez VAUCHERAN ; provision reprise en totalité en 2027.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 710-1, 710-2, 720-1, 740-1 | Champ du titre VII, apport partiel d'actif, inscription pour les valeurs du traité, rémunération sur les valeurs d'échange | [V] p. 81-82 | F01 § 1 |
| C. com. L. 236-18, L. 236-19, L. 236-27 | Scission ; apport soumis, d'un commun accord, au régime des scissions ; soulte limitée à 10 % de la valeur nominale des titres attribués | [V] `DSC-200/ccom.xml`, lu le 30/11/2026 | F01 § 1 et § 4 |
| PCG art. 741-1, 741-2, 742-1, 742-2, 743-1 | Contrôle distinct, apport à l'endroit et à l'envers, valeur réelle ou comptable | [V] p. 82-84 | F01 § 2 |
| PCG art. 744-1 | Valeur réelle des éléments identifiés, impôts différés, fonds commercial ; reprise en résultat en fonction de leur utilisation | [V] p. 85 | F01 § 3.1 et § 3.3 |
| Convention de l'énoncé (annexe 2.5) | Aucun impôt différé sur la plus-value d'un bien non amortissable dont la cession n'est pas envisagée ; compte de reprise de la provision | Convention du corrigé du sujet zéro, à poser en hypothèse ; convention du cabinet | F01 § 3.3 ; F02 § 4 |
| PCG art. 1212-26, 513-5 ; compte 778 | Titres reçus à la valeur d'apport ; résultat d'apport en résultat exceptionnel (convention de l'énoncé) | [V] p. 160, p. 42-43 | F01 § 9 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| CGI art. 210-0 A (I, 4° ; III), 210 A-1, 210 A-3, 210 B-1, 210 B-2, 210 B-3, 210 C-1 ; BOI-IS-FUS-20-40 | Définition fiscale, motif économique, sursis, engagements de la bénéficiaire, plein droit sans engagement de conservation, valeur fiscale des titres reçus, agrément | [V] | F02 § 1, § 2 et § 4 |
| BOI-IS-FUS-20-20 § 10 à 90 et § 130 | Branche complète d'activité ; soulte inférieure à la valeur d'une action | [V] jeu `bofip-vigueur` | F02 § 1 |
| BOI-IS-FUS-10-20-40-20 § 100 à 120 | Durée moyenne pondérée (seuil de 90 %) ; réintégration par parts égales dans chacun des exercices de la période | [V] jeu `bofip-vigueur`, extrait le 30/11/2026 | F02 § 2 et § 4 |
| BOI-IS-FUS-30-20 § 20 et 30 | Rémunération sur les valeurs réelles, absence de transfert de valeur | [V] | F02 § 1 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Désignation à la demande d'un associé, mandat de trois exercices, désignation suivante | `3.1.b` Nomination et cessation | 2 |
| 3.2 Norme du mandat de trois exercices ; rapport sur les risques ; élaboration des NEP | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.3 Instances des commissaires aux comptes et des experts-comptables ; contrôle d'activité | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.4 Contrat de nettoyage des locaux du cabinet et remise proposée | `3.1.c` Principes déontologiques | 1,5 |
| 3.5 Secret professionnel et responsabilités ; certification et attestation | `3.1.e` Mise en cause de la responsabilité ; `3.2.a` Notion d'audit | 3 |
| 3.6 Calendrier et accès aux données de paie : droits du commissaire aux comptes | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.7 Risques et assertions du cycle personnel ; procédures ; procédure analytique | `3.2.c` Approche par les risques ; `3.2.d` Démarche d'audit | 5 |
| 3.8 Anomalies, écritures, caractère significatif, opinion selon les corrections, structure du rapport | `3.2.e` Portée des opinions | 2 |
| 3.9 Norme volontaire VSME : place, structure, réponse aux demandes des clients | `3.3.a` Contexte et normes de durabilité | 2 |
| 3.10 Vigilance raisonnable ; horizons de temps | `3.3.b` Principes de construction du reporting | 3 |
| 3.11 Objectifs, assurance limitée, forme de la conclusion ; axes sans objet | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.12 Étapes de la démarche ; procédures sur le taux de fréquence et l'effectif | `3.4.b` Démarche | 3 |
| 3.13 Taux corrigé ; réserve pour désaccord ; conditions d'un avis de non-conformité | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Désignation du commissaire aux comptes et durée du mandat (2 pts)

**Pas d'obligation au titre des seuils (0,5 pt)** : une SAS doit désigner un commissaire aux comptes lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils : 5 000 000 € de total du bilan, 10 000 000 € de chiffre d'affaires hors taxes, cinquante salariés en moyenne [V L. 227-9-1 al. 2 ; D. 227-1, renvoyant à D. 221-5]. À la clôture de 2024 comme de 2025, **un seul** seuil est dépassé (171 puis 178 salariés) ; le total du bilan (2 640 000 € puis 2 910 000 €) et le chiffre d'affaires (6 480 000 € puis 6 960 000 €) restent inférieurs aux seuils : la SAS n'était pas tenue de désigner un commissaire aux comptes. Sur ce point, la présidente a raison.

**Désignation imposée par la demande de l'associé, pour trois exercices (0,75 pt)**
- **Règle** : sont également tenues de désigner un commissaire aux comptes, **pour un mandat de trois exercices**, les SAS dont un ou plusieurs associés représentant **au moins le tiers du capital** en font la **demande motivée** auprès de la société [V L. 227-9-1 dernier al.].
- **Application** : M. LORMIÈRE détient 38 % du capital, plus du tiers ; sa lettre du 12/03/2026, adressée à la SAS, est motivée (il ne participe plus à la gestion et veut pouvoir se fier aux comptes). La désignation n'était donc pas une faculté laissée à la majorité : la SAS **devait** désigner un commissaire aux comptes, et la présidente, qui détient 62 % du capital, ne pouvait s'y opposer.
- **Durée** : trois exercices, **2026, 2027 et 2028** ; les fonctions prennent fin après la décision collective des associés qui statuera sur les comptes de 2028, en 2029 [V L. 227-9-1 ; S, terme fixé par analogie avec L. 821-44 al. 1]. La présidente a raison sur la durée, mais non sur l'idée qu'elle aurait pu se passer du commissaire aux comptes une fois la demande formée.

**À l'expiration du mandat (0,75 pt)**
- **Si la SAS dépasse alors deux seuils** : avec 10 600 000 € de chiffre d'affaires hors taxes en 2028 et un effectif bien supérieur à cinquante salariés, elle dépasserait deux seuils à la clôture de 2028. La désignation suivante serait alors **imposée par les seuils** [V L. 227-9-1 al. 2] ; le mandat serait de **six exercices** [V L. 821-44 al. 1] : la faculté de le limiter à trois exercices n'est ouverte qu'aux désignations volontaires ou fondées sur le régime des petits groupes [V L. 821-46], et la norme propre au mandat de trois exercices ne s'appliquerait plus, la SAS n'étant plus une petite entreprise au sens de cette norme [V NEP trois exercices § 01 ; S, application].
- **Si elle ne les dépasse pas** : aucune obligation ne naît des seuils ; la SAS peut désigner volontairement un commissaire aux comptes, le cas échéant pour trois exercices [V L. 227-9-1 al. 1, L. 821-46], et M. LORMIÈRE, s'il détient toujours au moins le tiers du capital, peut former une nouvelle demande motivée, qui imposerait un nouveau mandat de trois exercices [V L. 227-9-1 dernier al. ; S, application]. À défaut, le mandat prend fin à son terme.

**Réponses tolérées**
- La durée exprimée en exercices (2026 à 2028) sans la date de la décision qui y met fin : points complets.
- Le seuil d'effectif apprécié sur l'effectif de 2026 (186) plutôt que sur celui de 2025 : points complets, la conclusion étant la même.

**Erreurs fréquentes**
- Conclure que la SAS devait désigner un commissaire aux comptes parce qu'elle emploie plus de cinquante salariés (un seul seuil) (`JUR-A01`).
- Retenir six exercices pour une désignation demandée par un associé, ou trois exercices pour une désignation imposée par les seuils (`JUR-A05`).
- Décrire la procédure de la décision collective ou une désignation en justice, qui ne sont pas demandées (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 227-9-1, D. 227-1, D. 221-5 | Seuils ; demande d'associés représentant le tiers du capital ; mandat de trois exercices | [V] ; application : [S] | F09 § 3.3, § 28 |
| C. com. L. 821-44, L. 821-46 ; NEP trois exercices § 01 | Six exercices ; limitation à trois exercices ; petite entreprise | [V] ; terme du mandat de trois exercices et désignation suivante : [S] | F09 § 3.5, § 13, § 28 |

### 3.2 La norme du mandat de trois exercices (1,5 pt)

**Norme pertinente (0,25 pt)** : la NEP relative à la **mission du commissaire aux comptes nommé pour trois exercices** (annexe 3.2). Elle s'applique au cabinet, nommé pour un mandat de trois exercices à la demande d'un associé représentant au moins le tiers du capital [§ 02], dans une SAS qui est une « petite entreprise » : elle ne dépasse pas deux des trois seuils [§ 01 ; question 3.1].

**Conséquences sur la mission (0,75 pt ; 0,25 pt par point, dans la limite de 0,75)**
- **Proportionnalité** : la norme définit des diligences proportionnées ; le commissaire aux comptes décide, par son jugement professionnel, de la nature, du calendrier et de l'étendue des travaux, proportionnés à la taille et à la complexité de la SAS [§ 01, § 09].
- **Certification inchangée dans son objet** : le cabinet certifie les comptes annuels, à l'issue d'un audit qui procure une **assurance raisonnable** que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives ; son opinion n'est pas allégée [§ 06, § 12].
- **Rapport sur les risques** : le cabinet établit en outre un rapport identifiant les **risques financiers, comptables et de gestion** auxquels la SAS est exposée, **à destination des dirigeants** ; il y est attentif tout au long de la mission, en adapte le contenu et la forme à la SAS, peut formuler des recommandations en veillant à son indépendance et à la non-immixtion dans la gestion, et s'en entretient avec la présidente avant de l'émettre [V L. 821-57 al. 1 ; § 06, § 34, § 47, § 49, § 51].
- **Dispenses** : le cabinet est dispensé de certaines diligences et de certains rapports prévus par la loi, énumérés par le texte ; les autres diligences légales demeurent [V L. 821-57 al. 2 ; § 06].

**Demande de M. LORMIÈRE (0,25 pt)** : le rapport sur les risques est destiné aux **dirigeants**, c'est-à-dire à la présidente, seul dirigeant de la SAS [V L. 821-57 al. 1 ; § 47, § 51]. M. LORMIÈRE, associé sans fonction de direction, n'en est pas le destinataire, même s'il est à l'origine de la désignation ; le cabinet, tenu au **secret professionnel**, ne peut le lui remettre de sa propre initiative [V L. 821-35 al. 1 ; S, application]. M. LORMIÈRE recevra, comme tout associé, le **rapport sur les comptes annuels** présenté à la décision collective qui les approuve [V L. 821-53] ; la présidente peut, si elle le souhaite, lui communiquer le rapport sur les risques [S]. La norme laisse au commissaire aux comptes le soin d'apprécier s'il communique tout ou partie du rapport aux autres organes de direction ou d'administration (§ 52, non reproduit) : les associés n'en font pas partie, et la SAS n'a pas d'autre organe [V A. 821-94 § 52 ; S].

**Élaboration des NEP (0,25 pt)** : les projets de normes sont élaborés par une commission de normalisation placée auprès de la **H2A**, selon un programme de travail qu'elle adopte, puis adoptés par son collège après **avis de la CNCC**, et **homologués par arrêté** du garde des sceaux, ministre de la justice [V L. 820-23 ; L. 821-11 I]. La norme de l'annexe 3.2 a ainsi été homologuée par l'arrêté du 24/07/2026 [V A. 821-94].

**Réponses tolérées**
- Une réponse à M. LORMIÈRE qui indique que la présidente peut lui communiquer le rapport, sans évoquer le secret professionnel : 0,25 pt si le destinataire légal est exact.

**Erreurs fréquentes**
- Présenter la mission de trois exercices comme un « audit allégé » qui procurerait une assurance limitée (`JUR-A01`).
- Remettre le rapport sur les risques à l'associé qui a demandé la désignation (`JUR-A05`).
- Exiger le numéro de la norme, ou détailler les articles dont le commissaire aux comptes est dispensé, ce qui n'est pas demandé (`JUR-F01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP trois exercices § 01, 02, 06, 09, 12, 34, 47, 49, 51 (A. 821-94, arrêté du 24/07/2026) | Champ ; proportionnalité ; assurance raisonnable ; rapport sur les risques ; dispenses | [V] ; application : [S] | F11 § 33 |
| C. com. L. 821-57, L. 821-53, L. 821-35 al. 1 | Rapport à destination des dirigeants ; rapport sur les comptes ; secret | [V] ; application : [S] | F09 § 13 ; F10 § 7 |
| C. com. L. 820-23, L. 821-11 I | Élaboration et homologation des NEP | [V] | F11 § 3.1-3.2 |

### 3.3 Instances et contrôle du commissaire aux comptes (1,5 pt)

**Instances de la profession de commissaire aux comptes (1 pt)**
- **H2A** (0,5 pt) : autorité publique indépendante qui **supervise** la profession : elle inscrit les commissaires aux comptes et tient leur liste, **adopte les normes** de déontologie et d'exercice professionnel, définit le cadre des **contrôles d'activité** et les réalise directement ou par délégation, diligente des **enquêtes** et prononce des **sanctions** par sa commission des sanctions [V L. 820-1 I 1° à 7°, L. 820-2]. Pour un cabinet qui n'a pas de mandat d'entité d'intérêt public, les contrôles d'activité peuvent être délégués à la CNCC, par une convention homologuée : c'est le contrôle annoncé pour mai 2027, qui porte sur le cabinet et sur un échantillon de ses dossiers, non sur la SAS [V L. 820-14 al. 2 ; S, application].
- **CNCC et compagnie régionale** (0,5 pt) : la CNCC, établissement d'utilité publique, **représente** la profession auprès des pouvoirs publics et **concourt** au bon exercice de la profession, à sa surveillance et à la défense de l'honneur et de l'indépendance de ses membres ; elle réalise ici les contrôles par délégation et rend un avis sur les projets de NEP. La **compagnie régionale**, désignée par ressort de cour d'appel, regroupe les commissaires aux comptes de son ressort, dont le cabinet ; son président concilie notamment les différends sur les honoraires [V L. 821-12 ; L. 820-23 IV ; R. 821-196].

**Distinction avec l'expertise comptable et réponse à M. LORMIÈRE (0,5 pt)**
- Pour son activité d'**expertise comptable** (exercée pour d'autres clients, jamais pour la SAS), le cabinet relève de l'**ordre des experts-comptables** : le **conseil régional** de l'ordre tient le tableau et surveille l'exercice de la profession dans sa circonscription, sous l'égide du **conseil national** [V ord. art. 1, 31, 33, 40]. L'ordre n'a pas compétence sur la mission de commissaire aux comptes du cabinet auprès de la SAS : réponse négative à la dernière question de M. LORMIÈRE [S, répartition des compétences].
- **À qui s'adresser** : un manquement du cabinet aux règles de la profession relève de la **H2A**, qui peut enquêter et prononcer des **sanctions professionnelles** (avertissement, blâme, interdiction temporaire, radiation, sanction pécuniaire) [V L. 820-1 I 6° et 7°, L. 821-70, L. 821-71] ; la compagnie régionale peut aussi être informée. Un éventuel préjudice relève, lui, d'une action en responsabilité civile (question 3.5) [V L. 821-37]. Un simple désaccord sur les conclusions du cabinet n'est pas un manquement : la mission ne garantit ni la viabilité ni la qualité de la gestion [V L. 821-55].

**Réponses tolérées**
- Une présentation des instances limitée à leur rôle principal (normes, contrôles et sanctions ; représentation ; rattachement régional ; tableau de l'ordre) : points complets.

**Erreurs fréquentes**
- Attribuer à l'ordre des experts-comptables le contrôle ou la sanction des commissaires aux comptes (`JUR-A03`).
- Détailler la composition, l'organisation ou les élections des instances, ou la procédure de sanction, qui ne sont pas au programme (`JUR-A05`).
- Désigner l'autorité de supervision par l'ancien nom du régulateur, remplacé par la H2A depuis 2024 (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 820-1, L. 820-2, L. 820-14, L. 821-12, L. 820-23 IV, R. 821-196 | H2A ; contrôles délégués ; CNCC ; compagnies régionales | [V] ; application : [S] | F09 § 1, § 3.2, § 16, § 28 |
| Ord. art. 1, 31, 33, 40 ; C. com. L. 821-37, L. 821-55, L. 821-70, L. 821-71 | Ordre des experts-comptables ; responsabilité ; sanctions | [V] | F09 § 2.2, § 7 |

### 3.4 Contrat de nettoyage et remise proposée (1,5 pt)

**Le contrat en cours (0,5 pt)**
- **Règle** : un **lien professionnel** existe entre deux personnes liées par un contrat de travail ou par une **relation d'affaires qui n'est pas une opération courante conclue à des conditions habituelles de marché** ; un tel lien entre l'entité certifiée et le commissaire aux comptes (ici la société de commissaires aux comptes elle-même) ou un membre de sa direction est **incompatible** avec la mission [V code de déontologie art. 34 I-II].
- **Application** : le contrat de nettoyage, antérieur au mandat, a été conclu après la consultation de trois entreprises, au tarif que la SAS applique à ses autres clients : c'est une **opération courante conclue aux conditions du marché**, qui ne crée pas en elle-même de lien incompatible. Le cabinet aurait toutefois dû l'analyser lors de l'acceptation, au regard de la perception d'un tiers objectif, raisonnable et informé, et le documenter [V code de déontologie art. 5 I, 19, 21 ; norme risques et sauvegardes § 11, § 15, § 41-43 ; S, application].

**La remise de 40 % (0,5 pt)**
- Elle représente 1 850 × 12 × 40 % = **8 880 € par an**, soit 41,3 % des honoraires de certification (21 500 €) : c'est un **avantage** consenti par l'entité certifiée, que la présidente lie expressément à la relation d'audit (« partenaires », « bien travailler ensemble ») [S, calcul].
- C'est une **faveur** de l'entité certifiée, que le cabinet ne peut ni solliciter ni accepter au-delà du plafond (dépassé par hypothèse) [V code de déontologie art. 14 I]. Elle ferait en outre perdre au contrat son caractère d'opération conclue aux conditions habituelles du marché : le cabinet nouerait un **lien professionnel incompatible** [V art. 34 I-II]. Elle crée enfin un **intérêt personnel** du cabinet à conserver la bienveillance de la présidente et une apparence de dépendance qui compromet l'**impartialité** aux yeux d'un tiers, au moment où le cabinet doit lui faire corriger des anomalies (question 3.8) [V code de déontologie art. 4, 5 I-II].

**Conduite à tenir (0,5 pt)** : **refuser par écrit** la remise, en expliquant à la présidente que l'indépendance s'apprécie en réalité et en apparence ; **maintenir** le contrat aux conditions du marché, documentées (consultation de 2024, tarif identique à celui des autres clients), ou, si le cabinet estime que la relation elle-même expose sa mission (pression commerciale renouvelée), **mettre fin** au contrat à la prochaine échéance en consultant d'autres prestataires ; dans tous les cas, documenter l'analyse et la décision, et veiller à ce qu'aucun membre de l'équipe ne bénéficie d'un avantage de la SAS [V norme risques et sauvegardes § 23-30, § 41-43 ; code de déontologie art. 35 ; S, application]. Accepter la remise conduirait à mettre fin à la mission [V code de déontologie art. 5 III].

**Réponses tolérées**
- La conclusion qu'il faut mettre fin au contrat de nettoyage dès le mandat, si elle est justifiée par l'apparence d'indépendance : points complets.
- Une analyse fondée sur la seule interdiction des cadeaux et des faveurs, avec la conduite à tenir exacte : 1 pt sur 1,5.

**Erreurs fréquentes**
- Énoncer l'indépendance et l'impartialité sans les appliquer au contrat et à la remise (`JUR-A06`).
- Juger le contrat incompatible du seul fait qu'il existe, sans examiner ses conditions (`JUR-A05`).
- Confondre l'indépendance du commissaire aux comptes et celle de l'expert-comptable (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 14, 19, 21, 34, 35 | Impartialité ; indépendance ; faveurs ; lien professionnel ; survenance | [V] ; application : [S] | F10 § 4.1, § 12-15, § 24 |
| Norme risques et sauvegardes § 11, 15, 23-30, 41-43 | Tiers objectif ; situation à risque ; sauvegardes ; documentation | [V] | F10 § 12 |

### 3.5 Secret professionnel, responsabilités et attestation (3 pts)

**a. Réponse au directeur des achats et responsabilités (1,5 pt)**
- **Secret (0,5 pt)** : les commissaires aux comptes, leurs collaborateurs et experts sont astreints au **secret professionnel** pour les faits, actes et renseignements dont ils ont eu connaissance dans l'exercice de leur profession [V L. 821-35 al. 1] ; ils ne communiquent leurs informations qu'aux personnes légalement qualifiées pour en connaître [V code de déontologie art. 9]. Les cas où ils en sont déliés (président du tribunal pour la prévention des difficultés, autres commissaires aux comptes ou certificateurs dans les cas prévus, instances de contrôle) ne visent pas un client de l'entité [V L. 821-35]. Le cabinet ne peut donc ni confirmer ni démentir quoi que ce soit sur la situation sociale de la SAS : il répond qu'il ne peut donner aucune information et invite M. GALMIER à s'adresser à la SAS ; il informe la présidente de la demande [S, conduite].
- **Responsabilité pénale (0,5 pt)** : la révélation d'une information couverte par le secret constitue le délit de **violation du secret professionnel** du code pénal, applicable aux commissaires aux comptes [V L. 821-7 dernier al. ; C. pén. art. 226-13, par renvoi] : elle exposerait l'associé signataire et le collaborateur qui révélerait l'information à des **sanctions pénales** (peines d'emprisonnement et d'amende), prononcées par une juridiction répressive [S, nature de la sanction].
- **Responsabilités civile et professionnelle (0,5 pt)** : la révélation serait aussi une **faute** engageant la **responsabilité civile** du cabinet envers la SAS, qui pourrait obtenir des **dommages-intérêts** si elle en subissait un préjudice (perte du contrat de BRIOLANCE, par exemple), avec un lien de causalité [V L. 821-37 al. 1 ; S, conditions]. Elle serait enfin un manquement aux conditions légales d'exercice, c'est-à-dire une **faute disciplinaire**, exposant le cabinet et l'associé à des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction temporaire, radiation, sanction pécuniaire) [V L. 821-70 I, L. 821-71]. Les trois responsabilités se cumulent : réparer un préjudice, punir une infraction, sanctionner un manquement professionnel [S].

**b. Certification et attestation (1,5 pt)**
- **Distinction (0,5 pt)** : la **certification des comptes** est une **mission** légale : le cabinet certifie que les comptes annuels sont réguliers et sincères et donnent une image fidèle, au terme d'un audit qui procure une **assurance raisonnable** que les comptes **pris dans leur ensemble** ne comportent pas d'anomalies significatives ; son rapport est destiné aux associés [V L. 821-2 III, L. 821-53 ; NEP trois exercices § 12]. Une **attestation** est une **prestation**, service qui ne relève pas d'une mission [V L. 821-2 IV] : elle porte sur une **information déterminée**, avec des travaux définis par la lettre de mission [S]. La certification des comptes de 2026 ne répond pas aux questions de BRIOLANCE : elle ne porte ni sur un site ni sur le respect, ligne à ligne, des obligations sociales [S].
- **Conditions (0,5 pt)** : l'attestation ne peut être délivrée qu'**à la demande de la SAS**, non de son client, avec son accord sur l'objet et le destinataire ; elle suppose une **lettre de mission** propre, qui précise l'objet, les travaux et les honoraires [V R. 821-195] ; le cabinet vérifie au préalable qu'elle est compatible avec son mandat : pas de risque d'autorévision (il n'établit ni la paie ni les déclarations), pas de prise de parti dans la négociation commerciale entre la SAS et son client [V L. 821-28 IV ; norme risques et sauvegardes § 15 ; code de déontologie art. 4]. Le cabinet la remet à la SAS, qui la transmet à BRIOLANCE ; il ne peut l'adresser directement au client qu'avec l'accord de la SAS [V L. 821-35 al. 1 ; S].
- **Objet (0,5 pt)** : une attestation peut porter sur des informations **vérifiables** à partir de la comptabilité et des déclarations : par exemple, la concordance des cotisations sociales déclarées et réglées pour une période avec la comptabilité, ou l'absence, dans les comptes à une date donnée, de dettes sociales échues et impayées [S]. Elle ne peut pas affirmer que la SAS « déclare bien **toutes** les heures » de ses agents sur les sites de BRIOLANCE : ce serait garantir l'exhaustivité d'heures effectuées hors de la comptabilité et porter une appréciation sur le respect du droit social, ce qui excède ce qu'un professionnel peut vérifier et attester [S ; L. 821-55, par analogie]. Le cabinet ne délivre pas non plus une telle attestation avant d'avoir achevé les travaux nécessaires, quelle que soit l'échéance du contrat [S].

**Réponses tolérées**
- En a., une réponse qui mentionne seulement l'incrimination de la violation du secret professionnel, sans la peine : points complets.
- En b., d'autres objets vérifiables proposés, s'ils portent sur des informations déterminées et issues de la comptabilité ou des déclarations : points complets.

**Erreurs fréquentes**
- Répondre au client au motif que la SAS « n'a rien à cacher », ou lui transmettre l'attestation sans l'accord de la SAS (`JUR-A05`).
- Confondre responsabilité civile (réparation), pénale (peine) et professionnelle (sanction de la H2A) (`JUR-A01`).
- Présenter l'attestation comme une seconde certification, ou accepter d'attester l'exhaustivité des heures déclarées (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-35, L. 821-7 dernier al. ; C. pén. art. 226-13 (par renvoi) ; code de déontologie art. 9 | Secret ; cas où il est levé ; sanction pénale | [V] ; nature de la peine : [S] | F09 § 7.3 ; F10 § 7, § 24 |
| C. com. L. 821-37, L. 821-70, L. 821-71 | Responsabilité civile ; faute disciplinaire ; sanctions | [V] ; conditions : [S] | F09 § 7.1-7.2 |
| C. com. L. 821-2 III-IV, L. 821-28 IV, L. 821-53, R. 821-195 ; norme risques et sauvegardes § 15 | Mission et prestation ; lettre de mission ; indépendance | [V] ; objet de l'attestation : [S] | F10 § 5, § 12 ; F11 § 1.2 |

### 3.6 Calendrier et accès aux données de paie (1,5 pt)

**Les droits du commissaire aux comptes (0,5 pt)** : **à toute époque de l'année**, le commissaire aux comptes opère toutes vérifications et tous contrôles qu'il juge opportuns et peut se faire communiquer **sur place** toutes les pièces qu'il estime utiles, notamment tous contrats, livres et documents comptables ; il peut se faire assister de collaborateurs qui ont les mêmes droits d'investigation [V L. 821-60]. Il décide, par son jugement professionnel, de la nature, du **calendrier** et de l'étendue des travaux [V NEP trois exercices § 09]. Ses investigations se font auprès de la SAS, ce qui comprend les échanges avec la présidente et avec les salariés concernés (gestionnaire de paie, chefs d'équipe) [V L. 821-61 al. 1 ; S, application]. La présidente ne peut donc ni supprimer la visite intermédiaire ni limiter l'intervention à deux semaines : un audit de la paie d'une SAS à forte rotation exige des tests en cours d'exercice (entrées et sorties, paie de novembre).

**Les données personnelles des salariés (0,5 pt)** : le secret professionnel ne peut être opposé au commissaire aux comptes dans le cadre de sa mission, sauf par les auxiliaires de justice [V L. 821-61 dernier al.] ; la confidentialité des dossiers du personnel ne fait donc pas obstacle à leur communication. Le commissaire aux comptes et ses collaborateurs sont eux-mêmes **tenus au secret** [V L. 821-35 al. 1] : les données consultées ne sortent pas de la mission. L'accès est limité à ce qui est **nécessaire à la mission** (contrats, bulletins, heures, entrées et sorties des salariés sélectionnés), avec une conservation au dossier proportionnée [S, proportionnalité]. Les journaux de paie et le grand livre ne suffisent pas : ils sont produits par le logiciel dont il faut précisément éprouver les données (existence des salariés, heures, taux) [V NEP éléments probants § 6 ; S].

**Conduite à tenir (0,5 pt)** : expliquer par écrit à la présidente ces droits et le calendrier du plan de mission, en précisant les mesures de confidentialité ; maintenir la visite intermédiaire ; rappeler que le fait, pour un dirigeant, de faire obstacle aux vérifications ou de refuser la communication des pièces utiles est un **délit** [V L. 821-6 3°]. Si le refus persistait et privait le cabinet d'éléments suffisants, il en tirerait les conséquences dans son opinion (**limitation**) et en informerait la présidente [V NEP rapport § 06, § 11 ; S]. La présidente a finalement accepté le 27/11/2026 (annexe 3.6).

**Réponses tolérées**
- Un raisonnement fondé sur la protection des données qui conclut, à juste titre, que la communication est nécessaire à une mission légale et limitée à ses besoins, sans citer la règle sur le secret non opposable : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Accepter le calendrier de la présidente ou se contenter des journaux de paie (`JUR-A05`).
- Conclure d'emblée à une impossibilité de certifier, sans démarche auprès de la présidente (`JUR-A02`).
- Développer la procédure pénale du délit d'obstacle, qui n'est pas demandée (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61, L. 821-35 al. 1, L. 821-6 3° ; NEP trois exercices § 09 | Investigations à toute époque ; secret non opposable ; secret du commissaire aux comptes ; obstacle | [V] ; application : [S] | F09 § 5 ; F11 § 2, § 13.3, § 33 |
| NEP éléments probants § 6 ; NEP rapport § 06, § 11 | Fiabilité des informations produites par l'entité ; limitation | [V] | F11 § 6.1, § 8.1 |

### 3.7 Charges et dettes de personnel : risques et procédures (5 pts)

**a. Risques d'anomalies significatives et assertions (2 pts ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 2 pts)**

Facteurs de risque inhérent : charges de personnel prépondérantes pour une entreprise de main-d'œuvre ; 186 salariés sur une quarantaine de sites ; forte rotation (74 entrées, 58 sorties) ; temps partiels, heures complémentaires et majorations ; heures saisies par onze chefs d'équipe dans un tableur ; une seule personne intervient dans le logiciel de paie ; agents repris avec des droits suivis hors du logiciel. Risque lié au contrôle : séparation des tâches limitée (la gestionnaire crée les salariés, importe les heures, lance la paie et prépare le fichier de virement) [V NEP éléments probants § 9 ; S, application].

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Salariés fictifs, ou salariés sortis encore payés | Sorties signalées par les chefs d'équipe ; une seule personne dans le logiciel | Réalité |
| Heures effectuées non payées ou non déclarées ; agents entrés non enregistrés | Tableur des chefs d'équipe ; forte rotation | Exhaustivité |
| Erreurs de majoration (nuit, dimanche), d'heures complémentaires ou de réduction générale des cotisations | Règles R1 et R2 ; paramètres du logiciel | Mesure |
| Heures de décembre rattachées à 2027 (rappels payés en 2027) | Saisie mensuelle ; rappels | Séparation des exercices |
| Dette de congés payés et charges sociales afférentes mal évaluées ou incomplètes | Calcul sur un état du logiciel ; droits repris hors logiciel (R5) | Évaluation ; exhaustivité (dettes) |
| Dettes sociales envers les organismes (cotisations de décembre) incomplètes | Déclarations mensuelles | Exhaustivité ; existence des dettes |
| Salaires imputés à tort entre salaires, congés payés et charges sociales, ou information insuffisante en annexe | Comptes 6411, 6412, 645 | Classification ; présentation |

**b. Procédures en réponse (3 pts : 0,25 pt par procédure reliée à son objectif, dans la limite de 2,25 pts, et 0,75 pt pour la procédure analytique)**
- **Rapprochement des déclarations sociales nominatives** (cumul annuel des salaires bruts et des cotisations) avec la comptabilité et avec le journal de paie — *exhaustivité, réalité, mesure*.
- **Sondages sur les entrées et les sorties** : contrat de travail, premier et dernier bulletin, solde de tout compte, date de sortie rapprochée de l'arrêt des virements — *réalité, exhaustivité* ; il révèle l'anomalie 3.
- **Rapprochement du fichier de virement** des salaires avec la liste des salariés et leurs coordonnées bancaires (doublons, comptes modifiés) — *réalité*.
- **Recalcul des heures majorées** pour des agents sélectionnés, à partir des plannings des sites, du tableur des chefs d'équipe et des bulletins (heures complémentaires, nuit, dimanche, règles R1 et R2) — *mesure, exhaustivité* ; il révèle l'anomalie 2.
- **Rapprochement des heures payées et des heures facturées par site**, et procédure analytique de la **masse salariale moyenne par ETP et par site** — *vraisemblance, exhaustivité, réalité* (un site où les heures payées excèdent durablement les heures facturées signale des heures fictives ou des erreurs de saisie).
- **Recalcul de la réduction générale** sur quelques bulletins et contrôle des paramètres du logiciel — *mesure*.
- **Recalcul de la dette de congés payés** à partir d'un état des droits au 31/12/2026 et du tableau des droits repris (règles R3 à R5) — *évaluation, exhaustivité* ; il révèle l'anomalie 1.
- **Revue des agents repris** : liste du marché, contrats, ancienneté et droits repris, rapprochés de la paie et du tableau des ressources humaines — *exhaustivité, évaluation*.
- **Revue des rappels et des paiements de janvier-février 2027** et des cotisations de décembre réglées en janvier — *séparation des exercices, exhaustivité des dettes*.

*Procédure analytique sur les salaires de 2026 (0,75 pt)* : salaires revalorisés de 2 % : agents 1 900 × 1,02 = 1 938 € ; encadrement et siège 2 850 × 1,02 = 2 907 €.

| Catégorie | ETP | Salaire mensuel | Mois | Attente |
|---|---:|---:|---:|---:|
| Agents présents toute l'année | 101 | 1 938 | 12 | 2 348 856 |
| Agents repris | 9,5 | 1 938 | 4 | 73 644 |
| Encadrement et siège | 15 | 2 907 | 12 | 523 260 |
| Heures complémentaires et majorations | | | | 236 000 |
| **Attente** | | | | **3 181 760** |

Salaires comptabilisés : 3 196 000 € ; écart **+ 14 240 €** (0,4 % de l'attente), inférieur à l'écart acceptable de 30 000 € (0,5 fois) : la procédure **corrobore** le montant global des salaires [V NEP procédures analytiques § 05, § 09]. Elle a deux limites : ses données (ETP, état des majorations) viennent du même logiciel de paie, dont la fiabilité doit être établie par ailleurs [V NEP éléments probants § 6] ; elle ne décèle pas des anomalies de faible montant, comme les heures du dimanche non majorées (6 000 €) ou la salariée sortie payée (2 900 €), mises au jour par les tests de détail [S].

**Réponses tolérées**
- En a. et b., d'autres risques ou procédures tirés des annexes, correctement reliés à des assertions ou à des objectifs (par exemple, observation d'une saisie des heures sur un site).
- Une procédure analytique exacte dont la conclusion omet ses limites : 0,5 pt sur 0,75.

**Erreurs fréquentes**
- Confondre réalité (flux) et existence (soldes), ou citer des assertions sans les relier à un risque (`JUR-A01`).
- Proposer des procédures génériques, sans lien avec les sites, les chefs d'équipe, les majorations ou les agents repris (`JUR-A06`).
- Conclure qu'un écart inférieur à l'écart acceptable prouve l'absence d'anomalie (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 6, § 9-10 ; NEP procédures analytiques § 05, § 09 | Assertions ; techniques ; fiabilité des données ; attente et écart acceptable | [V] ; application : [S] | F11 § 4.3, § 6, § 18.1 |
| Règles du cas (annexe 3.5) ; PCG art. 1214-42 | Majorations ; congés payés ; dette provisionnée | Règles posées par l'énoncé ; PCG : [V] | F11 § 18.2 |

### 3.8 Anomalies, écritures et opinion (2 pts)

**Anomalies et caractère significatif (0,5 pt)** (taux de cotisations patronales de 30 %, règle R4)
- **Anomalie 1 — congés payés** : droits de décembre 190 × 2,5 = 475 jours ; droits repris 14 × 15 = 210 jours ; total 685 jours × 64 € = **43 840 €**, plus 30 % de charges sociales, 13 152 € : **56 992 €** de charges et de dettes omises, soit **1,4 fois** le seuil de signification (40 000 €) : **significative** à elle seule. L'argument de la présidente ne tient pas : les droits acquis en 2026 sont une dette de 2026, quelle que soit la date à laquelle les congés seront pris [V PCG art. 1214-42 ; S].
- **Anomalie 2 — dimanches de décembre** : 960 × 12,50 × 50 % = **6 000 €**, plus 1 800 € de charges : **7 800 €** (0,2 fois le seuil).
- **Anomalie 3 — salariée sortie** : 2 × 1 450 = 2 900 €, plus 870 € de charges : **3 770 €** de charges de personnel **surévaluées** (0,1 fois le seuil), à reclasser en créance recouvrable.
- Les anomalies 2 et 3 dépassent le seuil des anomalies manifestement insignifiantes (2 000 €) : elles sont récapitulées [V NEP anomalies § 8, § 14 ; NEP trois exercices § 30, non reproduit].

**Écritures de correction au 31/12/2026 (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6412 | Congés payés | 43 840 | |
| | 645 | Cotisations de sécurité sociale et de prévoyance | 13 152 | |
| | 4282 | Dettes provisionnées pour congés à payer | | 43 840 |
| | 4382 | Charges sociales sur congés à payer | | 13 152 |

Libellé : droits à congés acquis en décembre 2026 et droits repris des agents du centre hospitalier (écriture X1, équilibrée à 56 992 €).

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6411 | Salaires, appointements | 6 000 | |
| | 645 | Cotisations de sécurité sociale et de prévoyance | 1 800 | |
| | 4286 | Autres charges à payer (personnel) | | 6 000 |
| | 4386 | Autres charges à payer (organismes sociaux) | | 1 800 |

Libellé : majoration des heures du dimanche de décembre 2026, payée en février 2027 (écriture X2, équilibrée à 7 800 €). Les écritures sont présentées sans leur incidence sur l'impôt, comme le demande l'énoncé.

**Opinion selon les décisions de la SAS (0,75 pt)**
- **Anomalie 1 corrigée, anomalies 2 et 3 laissées (0,25 pt)** : anomalies non corrigées de 7 800 € et de 3 770 €, de sens contraires ; même additionnées en valeur absolue (11 570 €, 0,3 fois le seuil), elles restent inférieures au seuil de signification et ne sont pas significatives par leur nature : **certification sans réserve** [V NEP anomalies § 14 ; NEP rapport § 08]. Le cabinet en demande néanmoins la correction et les mentionne à la présidente [V NEP trois exercices § 30, non reproduit ; S].
- **Anomalie 1 non corrigée (0,5 pt)** : résultat surévalué de 56 992 + 7 800 − 3 770 = **61 022 €** (1,5 fois le seuil ; 19,6 % du résultat net de 312 000 €) : anomalies significatives non corrigées → **désaccord**. Leurs incidences sont **clairement circonscrites** (charges de personnel et dettes sociales, pour des montants chiffrés) et une réserve qui les quantifie permet au lecteur de fonder son jugement : **certification avec réserve pour désaccord** [V NEP rapport § 09-10]. Le **refus de certifier** ne se justifierait que si les incidences ne pouvaient être circonscrites ou si la réserve ne suffisait pas à éclairer l'utilisateur, par exemple si l'anomalie transformait le bénéfice en perte ou touchait de nombreux postes (anomalie généralisée) ; ce n'est pas le cas ici [V NEP rapport § 12 ; S, appréciation]. Le cabinet communique les motifs de la réserve envisagée à la présidente avant d'émettre son rapport [V NEP rapport § 06 ; NEP trois exercices § 32, non reproduit].

**Structure du rapport sur les comptes (0,25 pt)** : opinion ; fondement de l'opinion (avec le motif de la réserve, le cas échéant) ; justification des appréciations, qui peut être succincte dans le mandat de trois exercices ; vérification des documents sur la situation financière et les comptes annuels adressés aux associés (la SAS, petite entreprise, est dispensée d'établir un rapport de gestion) ; responsabilités de la direction et du commissaire aux comptes ; date et signature [V NEP rapport § 18 ; R. 821-180 ; NEP trois exercices § 45-46, non reproduits ; L. 232-1 IV, D. 230-1 2° : total du bilan de 3 180 000 € et chiffre d'affaires de 7 420 000 €, sous les seuils de 7 500 000 € et 15 000 000 €]. Le rapport sur les risques est un document distinct, destiné à la présidente (question 3.2).

**Réponses tolérées**
- Dans la structure du rapport, l'intitulé générique de la norme (« rapport de gestion et autres documents adressés aux associés ») : points complets.
- Le seuil apprécié sur les seules anomalies de même sens (A1 + A2 = 64 792 €), si la conclusion est la même : points complets.
- En X2, une contrepartie au compte 421 (rémunérations dues) : points complets ; en X1, les charges sociales sur congés au compte 645 ou à une subdivision de 64 : points complets.

**Erreurs fréquentes**
- Oublier les charges sociales sur congés payés, ou retenir 2,5 jours par équivalent temps plein au lieu de 2,5 jours par salarié (`JUR-A05`).
- Écriture sans libellé ou sans numéro de compte, ou non équilibrée (`JUR-F03`, `JUR-F04`).
- Conclure à un refus de certifier sans examiner si les incidences sont circonscrites, ou confondre désaccord et limitation (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Liste des comptes du PCG 2026 ; PCG art. 1214-42 | Comptes 6411, 6412, 645, 4282, 4382, 4286, 4386 ; congés à payer | [V] | F11 § 18.2, § 33 |
| C. com. L. 232-1 IV, D. 230-1 2° | Dispense de rapport de gestion de la petite entreprise | [V] ; application : [S] | F11 § 33 |
| NEP caractère significatif ; NEP anomalies § 8, 14 ; NEP rapport § 06-12, 18 ; R. 821-180 ; NEP trois exercices § 30, 32, 44-46 | Caractère significatif ; opinions ; structure du rapport | [V] ; qualification : [S] | F11 § 4.2, § 8, § 14.1, § 33 |

---

### Partie B – Durabilité (12 points)

### 3.9 La norme volontaire VSME (2 pts)

**Place parmi les normes (0,75 pt)** : la VSME est une norme **d'application volontaire** élaborée par l'**EFRAG**, l'organisme qui a aussi préparé les ESRS, pour les entreprises **non soumises** à l'obligation de publier des informations en matière de durabilité ; la Commission l'a reprise dans un règlement délégué, à côté des ESRS, qui restent la norme des entreprises soumises [V règl. 2026/1560 art. 2 ; annexe I § 2, § 4]. Elle s'adresse aux entreprises qui ne dépassent pas **1 000 salariés** en moyenne ; elle couvre **les mêmes questions de durabilité que les ESRS**, mais de façon **proportionnée** aux petites entreprises, et n'impose aucune obligation légale de publication [V annexe I § 2-4]. Elle ne repose pas sur une analyse de double matérialité (lettre de mission ; aucune exigence de cette nature dans l'annexe I) [V, lecture du texte ; S]. Elle se distingue aussi des normes de l'ISSB et de la GRI, référentiels non européens (remarque non exigée) [S].

**Structure (0,5 pt)** : deux **modules** : un **module de base** (base de préparation, pratiques et politiques, puis indicateurs environnementaux, sociaux et de gouvernance : énergie et émissions, pollution, eau, biodiversité, ressources et déchets, caractéristiques du personnel, santé et sécurité, rémunération et formation, condamnations pour corruption), exigence minimale ; et un **module complet**, qui ajoute des informations susceptibles d'être demandées par les banques, les investisseurs et les entreprises clientes ; le module de base est un préalable au module complet [V annexe I § 6-7, table des matières]. La SAS a retenu le module de base et doit déclarer l'option retenue [V annexe I § 27 a)].

**Réponse aux demandes des clients (0,75 pt)**
- La norme a précisément pour objectif de permettre aux entreprises non soumises de répondre aux **besoins en données des entreprises soumises** qui les interrogent sur leur chaîne de valeur, ainsi qu'à ceux des banques [V annexe I § 1 a)-b)] : un rapport unique, transmis aux trois clients et à la banque, évite trois questionnaires différents.
- Elle fixe le **plafond de la chaîne de valeur** : une entreprise soumise ne peut exiger d'une entreprise de sa chaîne de valeur de 1 000 salariés au plus, pour sa propre publication, que les points de données énumérés par le règlement, pour les exercices commençant à compter du 01/01/2027 [V règl. 2026/1560 art. 1, 3, 4, annexe II ; ESRS 1 (2026) § 66]. L'**effectif par type de contrat et par sexe** et le **nombre et le taux d'accidents du travail** en font partie ; la **composition détaillée** des produits d'entretien et leurs fiches de données de sécurité n'y figurent pas : à partir de 2027, les clients ne pourront pas l'exiger de la SAS **au titre de leur état de durabilité**, et ils doivent limiter leurs demandes à ce dont ils ont besoin [V annexe II ; considérant 4]. Ils peuvent les demander à un autre titre (sécurité de leurs sites, obligations découlant d'autres textes), et la SAS peut choisir de les donner [V considérant 4 ; S]. La menace d'un moins bon classement ne peut donc porter, pour la publication de durabilité, au-delà du plafond [S].

**Réponses tolérées**
- Une présentation des modules sans la liste des rubriques, si leur rôle respectif (minimum, complément pour les partenaires) est exact : points complets.
- L'absence de date d'application du plafond : 0,5 pt sur 0,75 pour le troisième point.

**Erreurs fréquentes**
- Présenter la VSME comme une version des ESRS obligatoire pour les PME, ou comme une norme de l'ISSB (`JUR-A01`).
- Faire calculer à la SAS des données qu'elle n'a pas publiées, ou détailler le contenu d'une norme thématique (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. délégué (UE) 2026/1560 art. 1-4, considérants 4-5, annexe I § 1-7, § 27, annexe II | Norme volontaire ; modules ; plafond de la chaîne de valeur | [V] ; application : [S] | F12 § 4, § 29 |
| ESRS 1 (2026) § 66 | Plafond pris en compte par l'entreprise soumise | [V] | F12 § 29 |

### 3.10 Vigilance raisonnable et horizons de temps (3 pts)

**La vigilance raisonnable (1 pt)** : c'est le processus par lequel une entreprise **identifie, prévient, atténue, fait cesser, réduit à un minimum et remédie** aux impacts négatifs, réels ou potentiels, sur les populations et l'environnement **en lien avec ses activités** ; c'est une **pratique constante**, qui peut modifier la stratégie, les relations d'affaires et les pratiques d'achat [V ESRS 1 (2026) § 56]. Les ESRS n'imposent **aucune exigence de conduite** en la matière [V § 57] ; ses **résultats** alimentent l'évaluation des impacts négatifs matériels, et son étape d'identification et d'évaluation des impacts, **y compris par les relations d'affaires de la chaîne de valeur**, permet de prioriser les actions selon la gravité et la probabilité des impacts [V § 58-59].

**Pourquoi les clients interrogent la SAS (1 pt)**
- La SAS est dans la **chaîne de valeur amont** de ses clients : ses agents travaillent sur leurs sites ; les impacts négatifs possibles sur ces travailleurs (accidents, précarité des contrats, exposition aux produits chimiques) et sur l'environnement (rejets des produits d'entretien) sont des impacts « en lien avec » les activités des clients, par leurs relations d'affaires [V § 56, § 59 ; S, application].
- Les clients doivent les identifier et les évaluer pour leur propre analyse de matérialité, prioriser leurs actions et, le cas échéant, faire évoluer leurs pratiques d'achat (critères de sélection des prestataires) : d'où les questions sur l'**effectif** par contrat et par sexe, les **accidents du travail** et les **produits d'entretien** [V § 56, § 58-59 ; S]. Les données de la SAS leur permettent d'**apprécier** ces impacts ; elles ne transfèrent pas à la SAS leur propre démarche, et la SAS reste juge de ses informations [V § 57 ; S].

**Horizons de temps (1 pt : 0,25 pt pour la définition, 0,25 pt par élément classé et justifié)** : à compter de la fin de la période de reporting (31/12/2026), le **court terme** correspond à la durée de la période des états financiers (un an, soit 2027), le **moyen terme** va de la fin du court terme **jusqu'à cinq ans** (jusqu'à fin 2031), le **long terme** au-delà de cinq ans ; une entreprise peut ajouter une catégorie de long terme ou retenir d'autres définitions si elles donnent des informations plus pertinentes [V ESRS 1 (2026) § 79-81].
- **Élément A** (réduire les accidents en 2027) : **court terme**.
- **Élément B** (remplacer les produits dangereux d'ici 2030) : **moyen terme** (2030, dans les cinq ans).
- **Élément C** (vieillissement des agents, 38 % de 55 ans et plus en 2035) : **long terme** (au-delà de cinq ans) ; c'est un impact et un risque qui se construisent progressivement (pénibilité, inaptitudes, recrutement) [S].

**Réponses tolérées**
- Le vocabulaire « diligence raisonnable » ou « devoir de diligence » à la place de « vigilance raisonnable » : points complets.
- L'élément C classé à la fois en moyen et en long terme, si le candidat justifie que les effets commencent avant 2031 et culminent en 2035 : points complets.

**Erreurs fréquentes**
- Conduire une analyse complète de double matérialité, qui n'est pas demandée (`JUR-A05`).
- Classer les horizons d'après la date de publication du rapport plutôt que d'après la fin de la période de reporting (`JUR-A01`).
- Présenter la vigilance raisonnable comme une obligation imposée à la SAS par les ESRS (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 56-59 | Vigilance raisonnable ; chaîne de valeur ; priorisation | [V] ; application : [S] | F12 § 23 |
| ESRS 1 (2026) § 79-81 | Horizons de temps | [V] ; classement : [S] | F12 § 14 |

### 3.11 Objectifs de la vérification et nature de l'assurance (2 pts)

**Objectifs (0,75 pt)** : la vérification est une **prestation** contractuelle, décidée par la SAS et définie par la lettre de mission, et non une mission légale [V L. 821-2 IV ; R. 821-195] ; la norme volontaire n'exige d'ailleurs aucun avis d'assurance [V règl. 2026/1560, considérant 5]. Son objectif est d'exprimer une **conclusion** sur la **conformité des informations publiées à la norme volontaire** (module de base), pour accroître la confiance des clients et de la banque qui les utiliseront [V lettre de mission ; S]. Elle ne garantit ni la performance de la SAS en matière de santé et de sécurité ni la qualité de sa gestion [V L. 821-55, par analogie]. Elle est compatible avec le mandat de commissaire aux comptes tant que le cabinet ne produit pas lui-même les informations qu'il vérifie [V L. 821-28 IV ; S].

**Assurance limitée et forme de la conclusion (0,75 pt)** : les vérifications sont moindres en **nature**, en **étendue** et en **durée** que pour une assurance raisonnable ; elles reposent surtout sur des entretiens, des procédures analytiques et des tests limités, avec des travaux détaillés sur des informations sélectionnées [V LD 2026, « Niveau d'assurance », § 8.3]. La conclusion est exprimée sous une **forme négative** : le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes remettant en cause la conformité des informations à la norme [V LD 2026 § 17, annexe 2, appliquées par analogie]. Sur les comptes, le cabinet obtient au contraire une **assurance raisonnable** et exprime une opinion **positive** (question 3.5).

**Axes sans objet (0,5 pt)** : de la mission légale, qui comporte quatre axes [V LD 2026 § 2 ; L. 821-54 II], seul subsiste l'axe de la **conformité des informations** au référentiel retenu (ici la norme volontaire).
- **Processus de détermination des informations (double matérialité)** : la norme volontaire, et en particulier son module de base, ne prévoit pas d'analyse de double matérialité ; les informations à publier sont fixées par les rubriques du module [V lettre de mission ; annexe I § 6, § 24 ; S]. La consultation du comité social et économique, qui relève de cet axe dans la mission légale, n'est pas en cause pour une publication volontaire [S ; F12 § 11].
- **Taxonomie** : la SAS ne publie aucune information à ce titre (lettre de mission).
- **Balisage** : aucune règle n'est applicable ; il ne l'est pas davantage dans la mission légale tant que les normes de balisage ne sont pas adoptées [V LD 2026 § 2, § 10].

**Réponses tolérées**
- Une conclusion présentée sous la forme « assurance modérée », si le candidat précise la forme négative et l'étendue moindre des travaux : 0,5 pt sur 0,75.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou comme une garantie des données (`JUR-A01`).
- Faire porter la conclusion sur un processus de double matérialité que la norme n'exige pas (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, L. 821-28 IV, L. 821-54 II, L. 821-55, R. 821-195 ; règl. 2026/1560 considérant 5, annexe I § 6, § 24 | Prestation ; objet ; absence d'assurance obligatoire ; contenu du module de base | [V] ; application à une vérification volontaire : [S] | F10 § 5 ; F12 § 29 ; F13 § 2, § 11 |
| LD 2026 § 2, § 8.3, § 10, § 17, « Niveau d'assurance », annexe 2 | Axes ; informations sélectionnées ; balisage ; forme négative | [V] ; application par analogie : [S] | F13 § 2-4 |

### 3.12 Démarche et procédures sur deux données publiées (3 pts)

**Étapes de la démarche (0,75 pt)** : **lettre de mission** (objet, référentiel, niveau d'assurance, destinataires, accès aux personnes et aux documents, déclarations écrites, honoraires) ; **prise de connaissance** de la SAS, de ses sites et du processus de production des données ; **planification**, avec la sélection des informations **vérifiées spécifiquement** : le taux de fréquence des accidents et l'effectif, attendus par les clients et exposés à un risque (données saisies par les chefs d'équipe, tableau de suivi tenu à la main) ; **contrôle des informations** (base de préparation, présentation, informations sélectionnées) ; **lecture d'ensemble** et cohérence avec les comptes ; déclarations écrites de la présidente ; **rapport** et conclusion [V LD 2026 § 3-8, § 11-17, appliquées par analogie ; F13 § 3]. L'équipe connaît la paie : elle s'appuie sur les travaux d'audit des comptes (heures, entrées et sorties) lorsque leur nature convient [V LD 2026 § 3.2 ; S].

**Procédures (2,25 pts ; 0,25 pt par procédure reliée à son objectif, dans la limite de 2,25 pts)**

*Taux de fréquence des accidents du travail*
- **Lecture de la définition** publiée (accident ayant entraîné un décès ou plus de trois jours d'absence) et comparaison avec celle de la norme volontaire — *conformité de la méthode* : elle est identique [V règl. 2026/1560, annexe I, appendice A].
- **Rapprochement du tableau de suivi** avec les **déclarations d'accident du travail** adressées à la caisse primaire et avec les arrêts de travail enregistrés en paie — *exhaustivité* ; il révèle les 7 accidents omis.
- **Rapprochement avec les registres des accidents bénins des sites**, et entretiens avec des chefs d'équipe — *exhaustivité, classement* (un accident bénin devenu un arrêt de plus de trois jours).
- **Sondages sur les accidents retenus** : déclaration, durée de l'arrêt, date en 2026 — *réalité, rattachement à la période*.
- **Contrôle des heures travaillées** : rapprochement des heures payées extraites du logiciel avec les heures auditées pour les comptes, déduction des congés et absences — *exactitude du dénominateur*.
- **Recalcul** du taux (nombre × 1 000 000 / heures travaillées) — *exactitude*.
- **Procédures analytiques par site** : accidents rapportés aux heures de chaque site, comparés entre sites et avec 2025 ; un site à forte activité sans aucun accident déclaré appelle une explication — *vraisemblance, exhaustivité*.

*Effectif au 31/12/2026 par sexe et par type de contrat*
- **Rapprochement** de la liste des salariés présents au 31/12/2026 avec la **déclaration sociale nominative** de décembre et avec les effectifs audités (entrées et sorties) — *exhaustivité, réalité*.
- **Sondages** sur les contrats de travail : type de contrat (durée indéterminée ou déterminée), sexe, date d'entrée ou de sortie — *exactitude du classement*.
- **Séparation des périodes** : entrées et sorties des derniers jours de décembre et des premiers jours de janvier — *rattachement à la date du 31/12/2026*.
- **Recalcul** des totaux (134 + 56 = 190 ; 171 + 19 = 190) et **cohérence** avec l'effectif moyen des comptes (186) — *exactitude, cohérence*.

**Réponses tolérées**
- Les étapes dans l'ordre de la mission légale (prise de connaissance, planification, contrôle du processus et des informations, balisage, exigences de publication, rapport), si le candidat signale que le processus de double matérialité, la taxonomie et le balisage sont sans objet : points complets.

**Erreurs fréquentes**
- Recalculer le taux sans contrôler l'exhaustivité du nombre d'accidents ni le nombre d'heures (`JUR-A06`).
- Proposer des procédures sans objectif ni lien avec les sources décrites (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3-8, § 3.2, § 11-17 | Étapes ; informations vérifiées spécifiquement ; échanges avec l'équipe d'audit | [V] ; application par analogie et procédures : [S] | F13 § 3, § 7, § 11 |
| Règl. 2026/1560, annexe I, rubriques B8 et B9, appendice A | Effectif par contrat et par sexe ; accidents du travail comptabilisables | [V] | F12 § 29 |

### 3.13 Conclusion sur les informations (2 pts)

**Recalcul (0,5 pt)** : accidents comptabilisables 12 + 7 = **19** ; taux de fréquence corrigé 19 × 1 000 000 / 200 000 = **95,0**, contre 60,0 publié : le taux est sous-évalué de 35 points (le taux corrigé est supérieur de 58,3 % au taux publié ; 36,8 % des accidents ont été omis).

**Conclusion si la SAS refuse de corriger (1 pt)**
- **Désaccord** : il s'agit d'une **omission** constatée et **non corrigée**, non d'une limitation : le cabinet a pu mettre en œuvre ses vérifications [V LD 2026 § 17 ; F13 § 4.2-4.3].
- **Importance** : l'omission touche une information attendue par les clients et en change fortement la valeur ; elle remet en cause la conformité de cette information à la norme, qui demande le nombre et le taux des accidents comptabilisables de tous les salariés, quel que soit le site [V annexe I, rubrique B9] ; l'argument de la présidente (sites hospitaliers) est sans portée : le rapport porte sur la SAS, non sur les sites des seuls clients industriels [S].
- **Incidences circonscrites** : une seule information (nombre et taux des accidents), un écart chiffré (7 accidents ; 95,0 au lieu de 60,0) ; l'effectif, les heures travaillées et les autres informations sont conformes. Une réserve qui décrit l'omission et donne les chiffres corrigés permet à l'utilisateur de fonder son jugement : **avis de conformité assorti d'une réserve motivée** (réserve pour désaccord), sous une forme du type « sous la réserve décrite ci-après, nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… » [V LD 2026 § 17, annexe 2, par analogie ; S, application]. Le cabinet en informe la présidente avant d'émettre son rapport.

**Avis de non-conformité (0,5 pt)** : il serait justifié si les erreurs, omissions ou incohérences non corrigées étaient d'une importance telle que leurs incidences **ne pourraient être circonscrites** ou qu'une réserve **ne suffirait pas** à l'utilisateur : par exemple si les omissions touchaient aussi l'effectif et les heures, ou plusieurs rubriques du rapport, ou si l'information sur la santé et la sécurité, au cœur des demandes des clients, était dénaturée au point de rendre le rapport trompeur dans son ensemble [V LD 2026 § 17 ; F13 § 4.3 ; S, exemples]. Un avis de non-conformité sanctionne des erreurs constatées ; une impossibilité de conclure supposerait au contraire une limitation non circonscrite [V F13 § 4.3].

**Réponses tolérées**
- Un avis de non-conformité, si le candidat juge que l'information sur les accidents est l'information principale attendue par les clients et que la réserve ne suffit pas, avec un raisonnement fondé sur les critères : 0,5 pt sur 1 pour la conclusion.
- Le taux corrigé exprimé sans décimale (95) : points complets.

**Erreurs fréquentes**
- Qualifier l'omission de limitation et conclure à une réserve pour limitation ou à une impossibilité de conclure (`JUR-A02`).
- Accepter l'exclusion des sites hospitaliers au motif que les clients sont industriels (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; réserve ; non-conformité | [V] ; application par analogie : [S] | F13 § 4.2-4.3, § 11 |
| Règl. 2026/1560, annexe I, rubrique B9, appendice A | Nombre et taux d'accidents comptabilisables | [V] | F12 § 29 |
