# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 40

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 14/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.11 | `exercices/ex115_consolidation_anc_holding_reprise_cession_bail_hausse_prix_premiers_comptes` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex116_fusion_endroit_valeur_reelle_detention_prealable_soulte_illegale_boni_reparti` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex117_audit_ventes_loyers_sci_ateliers_soldes_ouverture_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider, référentiel, exemption de SOLÈRMA | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Décomptabilisation et cession-bail | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre, pourcentages et méthodes | `2.1.c` Périmètre de consolidation | 1,5 |
| 1.4 Effets du référentiel sur l'engagement bancaire | `2.1.d` Conséquences des méthodes et du référentiel | 2,5 |
| 1.5 Processus et règles des premiers comptes consolidés | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 a Provision pour hausse des prix : justification et incidences | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.6 b Écritures | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.7 a Cession-bail : incidences et impôt différé | `2.2.c` Retraitements d'homogénéisation (locations) | 2,5 |
| 1.7 b Écritures | `2.2.c` Retraitements d'homogénéisation (locations) | 3 |
| 1.8 a Marge interne sur les armoires | `2.2.f` Comptes réciproques et résultats internes | 2 |
| 1.8 b Dividendes | `2.2.f` Comptes réciproques et résultats internes | 1 |
| 1.8 c Ventes, prestations, créance et dette internes | `2.2.f` Comptes réciproques et résultats internes | 1 |
| 1.9 a Actif net évalué et écart d'acquisition de SOLÈRMA | `2.2.g` Écarts d'évaluation et d'acquisition | 2 |
| 1.9 b Écritures des écarts d'évaluation et de l'amortissement de l'écart d'acquisition | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.9 c Écart d'acquisition en IFRS | `2.2.g` Écarts d'évaluation et d'acquisition | 0,5 |
| 1.10 a Partage de SOLÈRMA | `2.2.h` Partage des capitaux propres | 4 |
| 1.10 b Partage d'ARGIBEL | `2.2.h` Partage des capitaux propres | 3 |
| 1.10 c Mise en équivalence de ROCAVELLE Maintenance | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.10 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.11 a Compte de résultat consolidé | `2.3.a` Documents de synthèse consolidés | 4,5 |
| 1.11 b Informations de l'annexe | `2.3.a` Documents de synthèse consolidés | 1,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA` = écart d'acquisition ; `AMO_EA` = amortissements de l'écart d'acquisition ; `DOT_EA` = dotations aux amortissements des écarts d'acquisition (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.SOLERMA` : réserves de SOLÈRMA ; `261.CORBALES` : titres détenus par CORBALÈS). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Obligation de consolider, référentiel et exemption de SOLÈRMA (2 pts)

- **Obligation légale (0,5).** Les sociétés commerciales qui contrôlent de manière exclusive ou conjointe une ou plusieurs entreprises établissent et publient chaque année des comptes consolidés et un rapport sur la gestion du groupe [V C. com. L. 233-16 I ; F03 § 1.1]. CORBALÈS, SAS, détient la majorité des droits de vote de SOLÈRMA (100 %) et, par SOLÈRMA, d'ARGIBEL (80 %) : elle les contrôle de manière exclusive [V L. 233-16 II 1°]. L'obligation vient donc de la loi, pas seulement du contrat de prêt, **sous réserve des exemptions**. Le président a tort de croire que seule la banque l'exige.
- **Seuils du grand groupe (0,75).** L'exemption de l'ensemble qui ne constitue pas un grand groupe [V L. 233-17 2°] ne joue pas. Un grand groupe dépasse, à la clôture, au moins deux des trois seuils : 30 000 000 € de total du bilan, 60 000 000 € de chiffre d'affaires net, 250 salariés en moyenne [V L. 230-2 3° ; D. 230-2 2°] ; ces seuils sont réputés franchis à la clôture de **deux exercices consécutifs** [V D. 230-2, dernier alinéa ; F03 § 28.1].

| | 31/12/2025 | 31/12/2026 |
|---|---|---|
| Total du bilan (30 000 000) | 41 200 000 : dépassé | 43 900 000 : dépassé |
| Chiffre d'affaires net (60 000 000) | 63 800 000 : dépassé | 67 400 000 : dépassé |
| Effectif moyen (250) | 312 : dépassé | 326 : dépassé |

  Les trois seuils sont dépassés aux deux premières clôtures de CORBALÈS : l'ensemble est un grand groupe au 31/12/2026, et **l'obligation joue pour les comptes de 2026**. Elle ne jouait pas pour 2025, première clôture, faute de deux exercices consécutifs. Aucune société de l'ensemble n'appartient aux catégories de L. 123-16-2 (établissements de crédit, assurances, sociétés cotées…), qui auraient de toute façon fermé l'exemption.
- **Référentiel (0,25).** Aucun titre du groupe n'est admis sur un marché réglementé : les IFRS adoptées ne sont pas obligatoires [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2]. Le groupe établit ses comptes consolidés selon le **règlement ANC n° 2020-01** ou, **sur option**, selon les IFRS adoptées, qui le dispensent alors des règles comptables françaises correspondantes [V L. 233-24]. Le groupe a retenu le règlement ANC ; la banque ne peut pas imposer les IFRS par la loi, seulement par le contrat (question 1.4).
- **SOLÈRMA (0,5).** SOLÈRMA contrôle ARGIBEL : elle entre en principe dans le champ de L. 233-16. Elle est **exemptée** parce qu'elle est elle-même sous le contrôle d'une entreprise, CORBALÈS, qui l'inclut dans ses comptes consolidés publiés, et qu'elle n'émet ni valeurs mobilières admises sur un marché réglementé ni titres de créances négociables [V L. 233-17 1° ; F03 § 22.1]. La faculté d'opposition des associés représentant au moins le dixième du capital est sans objet : CORBALÈS est son associé unique. Les conditions de forme sont remplies (comptes de CORBALÈS établis selon le Code de commerce, certifiés, publiés et mis à la disposition de l'associé de SOLÈRMA) [V R. 233-15] ; SOLÈRMA doit justifier l'exemption dans l'annexe de ses comptes annuels. Elle n'a donc pas à publier ses propres comptes consolidés.

---

### 1.2 Décomptabilisation et cession-bail (2 pts)

**La notion (1)** [V Project Summary, p. 11 ; F03 § 33.1]
- La **décomptabilisation** est le retrait de tout ou partie d'un actif ou d'un passif comptabilisé de l'état de la situation financière ; ses indications sont nouvelles dans le cadre de 2018 (0,25).
- Elle intervient normalement, pour un actif, lorsque l'entité **en perd le contrôle**, pour un passif, lorsqu'elle n'a plus d'obligation actuelle (0,25).
- Elle vise à représenter fidèlement à la fois les actifs et passifs **conservés** après l'opération et la **variation** des actifs et passifs qui en résulte (0,25).
- Le plus souvent, l'actif transféré est retiré du bilan ; **dans des cas limités**, il faut continuer à comptabiliser l'élément transféré, avec un **passif pour le prix reçu** (0,25).

**Application à la cellule de pliage (1).**
- Juridiquement, SOLÈRMA a vendu la cellule : ses comptes individuels, qui suivent la forme de l'opération, ont constaté la cession et une plus-value de 600 000 €. Mais la cellule n'a pas quitté l'atelier de Thuir ; SOLÈRMA en a l'usage pendant cinq ans, toute sa durée d'utilisation restante, et pourra la racheter pour 1 € au terme : elle en garde les avantages et les risques, et **n'en a pas perdu le contrôle**. Le crédit-bailleur, lui, récupère ses 2 400 000 € avec un intérêt de 4 % : pour lui, l'opération est un financement garanti par la cellule (0,5).
- Retirer la cellule du bilan et constater une plus-value donnerait une image infidèle : le groupe paraîtrait moins endetté et plus rentable alors que rien n'a changé dans son outil de production. La cellule reste donc à l'actif et le prix reçu est inscrit au passif, ce que le cadre admet aussi, dans des **cas limités**, pour une composante transférée (0,25).
- Le règlement ANC le prévoit expressément : la cession est **réputée ne pas avoir eu lieu** ; le résultat de cession est éliminé, la valeur brute et les amortissements sont reconstitués, le bien continue d'être amorti et une dette égale au prix perçu est inscrite au passif [V art. 272-3, p. 53-54 ; F04 § 23.1] (0,25). Un groupe en règlement ANC n'applique pas le cadre conceptuel, mais celui-ci éclaire la règle [V F03 § 7.2].

---

### 1.3 Périmètre (1,5 pt)

| Société | Nature du lien | % de contrôle | % d'intérêt | Méthode |
|---|---|---:|---:|---|
| SOLÈRMA | Contrôle exclusif (100 % des droits de vote) | 100 % | 100 % | Intégration globale |
| ARGIBEL | Contrôle exclusif (80 % des droits de vote, détenus par SOLÈRMA) | 80 % | 100 % × 80 % = 80 % | Intégration globale ; minoritaires 20 % |
| ROCAVELLE Maintenance | Influence notable | 30 % | 30 % | Mise en équivalence |
| TORDALIS | Aucune (participation non consolidée) | 12 % | 12 % | Hors périmètre |

- **SOLÈRMA (0,25)** : majorité des droits de vote, contrôle exclusif [V art. 211-3 ; F03 § 2].
- **ARGIBEL (0,5)** : on additionne les droits de vote détenus par la consolidante et par les entités qu'elle contrôle de manière exclusive [V art. 211-6, p. 14] : les 80 % de SOLÈRMA donnent à CORBALÈS le contrôle exclusif, confirmé par la nomination du président et la décision du budget. Le pourcentage d'intérêt est le produit des pourcentages de la chaîne : 100 % × 80 % = 80 %.
- **ROCAVELLE Maintenance (0,5)** : l'influence notable est présumée à partir de 20 % des droits de vote [V art. 211-5, p. 13] ; elle est confirmée par le siège au comité de direction et la participation aux décisions sur le budget, les investissements et les tarifs. Ni contrôle exclusif (la famille détient 70 %) ni contrôle conjoint (aucune décision n'exige l'accord de CORBALÈS).
- **TORDALIS (0,25)** : 12 %, sous le seuil de présomption, sans représentation, sans participation aux décisions, avec des achats aux prix du marché peu significatifs pour les deux parties : aucun indice d'influence notable. TORDALIS n'est pas consolidée ; ses titres restent au bilan consolidé parmi les titres de participation, à leur coût de 150 000 €.

---

### 1.4 Effets du référentiel sur l'engagement bancaire (2,5 pts)

**Calcul (1).** Le loyer de crédit-bail de 539 105 € était une charge externe, donc dans l'excédent brut d'exploitation (EBE). Le retraitement l'annule et le remplace par une dotation (360 000) et des intérêts (96 000), tous deux hors EBE ; la plus-value de 600 000 €, elle, était déjà exclue de l'EBE par la définition du contrat. La dette de crédit-bail, 1 956 895 €, entre dans l'endettement (« y compris les dettes de location-financement »).

| | Avant retraitement | Retraitement | Après retraitement |
|---|---:|---:|---:|
| Emprunts et dettes financières | 19 700 000 | + 1 956 895 | 21 656 895 |
| Disponibilités | – 3 200 000 | | – 3 200 000 |
| **Endettement financier net** | **16 500 000** | | **18 456 895** |
| **EBE consolidé** | **6 172 000** | + 539 105 | **6 711 105** |
| **Rapport** | 16 500 000 / 6 172 000 = **2,67** | | 18 456 895 / 6 711 105 = **2,75** |

L'engagement est respecté (2,75 ≤ 3,5), mais le retraitement, obligatoire en règlement ANC, dégrade le rapport : la dette ajoutée vaut 3,63 fois le loyer retiré, plus que le rapport de départ. Sans le retraitement, la cession-bail aurait même amélioré l'apparence : SOLÈRMA a encaissé 2 400 000 € sans constater de dette dans ses comptes individuels. Le contrat, qui vise les dettes de location-financement, empêche cet effet.

**Si le groupe appliquait les IFRS adoptées (0,75), sans calcul :**
- **Location de l'entrepôt de Rivesaltes** : le règlement ANC ne prévoit l'inscription au bilan que des contrats de crédit-bail et assimilés ; la location simple de l'entrepôt reste hors bilan, son loyer de 180 000 € en charges [V art. 272-2 ; F04 R2]. Les IFRS adoptées inscrivent au bilan du preneur, pour toute location (sauf exemptions des contrats de courte durée ou portant sur des biens de faible valeur), un **droit d'utilisation** et une **dette locative** égale à la valeur actualisée des loyers restant dus [V F04 R2]. La dette augmenterait de plusieurs fois le loyer annuel (six années de loyers restent dues, de 2027 à 2032), l'EBE de 180 000 € (le loyer devient amortissement et intérêts) : le rapport augmenterait encore.
- **Écart d'acquisition de SOLÈRMA** : non amorti en IFRS [V F05 § 5] ; le résultat consolidé serait supérieur de 610 000 € par an et les capitaux propres d'autant, cumulés ; le rapport, calculé avant amortissement des écarts d'acquisition, ne changerait pas.
- Le reste ne change pas : la cession-bail est déjà traitée comme un financement dans les deux référentiels.

**Conséquences (0,75).**
- Le choix du référentiel modifie le rapport sans que la situation économique du groupe change : les IFRS, que la banque évoque, rapprocheraient le groupe du plafond. Le règlement ANC, autorisé et retenu, est ici le plus favorable ; un passage aux IFRS devrait être préparé avec la banque (0,25).
- Le contrat renvoie aux « comptes consolidés que la société publie » : il suit le référentiel choisi, quel qu'il soit, et un changement de référentiel ou de règle modifierait mécaniquement le rapport. Il faut y préciser le **référentiel de calcul** (règlement ANC n° 2020-01 tel qu'appliqué à la signature, avec recalcul selon ce référentiel en cas de changement, ou renégociation du plafond) (0,25).
- Il faut aussi **définir les dettes de location** visées : en IFRS, les dettes locatives des locations simples ne sont pas des « dettes de location-financement » au sens du contrat, et l'ambiguïté serait source de litige ; de même, l'EBE doit dire s'il est calculé avant ou après les loyers des locations simples (0,25).

---

### 1.5 Processus et règles des premiers comptes consolidés (2,5 pts)

| Phase | Traitements du dossier |
|---|---|
| 1. Manuel et instructions : périmètre, méthodes, calendrier, informations à remonter (2025 et 2026) | Périmètre (question 1.3) ; manuel (annexe 1.4) |
| 2. Remontée des comptes individuels et des informations complémentaires | Comptes de CORBALÈS, SOLÈRMA, ARGIBEL ; capitaux propres et résultats de ROCAVELLE ; opérations internes ; rapport de l'expert sur SOLÈRMA |
| 3. Retraitements des comptes individuels, société par société : provisions réglementées, homogénéisation | Provision pour hausse des prix (C1) ; cession-bail (C2) |
| 4. Évaluation à la date d'acquisition des actifs et passifs identifiables de SOLÈRMA, et suites | Brevet et terrain (C10) |
| 5. Cumul des comptes retraités des sociétés intégrées globalement | CORBALÈS, SOLÈRMA, ARGIBEL à 100 % |
| 6. Éliminations des opérations internes | Marge sur les armoires (C3) ; ventes, prestations, dette (C4 à C6) ; dividendes (C7 à C9) |
| 7. Élimination des titres, écart d'acquisition et partage | SOLÈRMA (C11, C12) ; ARGIBEL (C13) |
| 8. Mise en équivalence | ROCAVELLE Maintenance (C14) |
| 9. États de synthèse, comparatif de 2025 et annexe | Compte de résultat (question 1.11), bilan, annexe |

Tableau : 1,25. Le partage doit porter sur des capitaux propres retraités et après éliminations : une marge interne est rattachée à la société qui l'a réalisée (ARGIBEL) avant d'être partagée 80 / 20.

- **Règles des premiers comptes consolidés (0,5).** Le règlement s'applique de façon **rétrospective**, avec les règles en vigueur à la clôture de 2026, comme s'il avait toujours été appliqué, sauf exceptions [V art. 121-1, p. 9 ; F03 § 28.3]. Le groupe pouvait présenter ses comptes **sans comparatif**, en tant que groupe nouvellement créé ou nouvellement soumis à l'obligation [V art. 121-3, p. 10] ; il a choisi de présenter 2025 : il doit donc établir aussi, selon les mêmes règles, un bilan et un compte de résultat consolidés de 2025, et les ajustements vont dans les capitaux propres d'ouverture de 2025 [V art. 121-1]. Le calendrier doit prévoir la reconstitution de 2025.
- **Pourquoi le 01/01/2025 (0,5).** Les actifs et passifs identifiables et l'écart d'acquisition s'apprécient **à la date d'acquisition**, c'est-à-dire à la prise de contrôle [V art. 231-9 ; art. 211-10 ; F05 § 1.3] : CORBALÈS a pris le contrôle de SOLÈRMA le 01/01/2025. L'application rétrospective fait comptabiliser l'acquisition à cette date, puis ses suites : amortissements de 2025 du brevet et de l'écart d'acquisition, en réserves au 31/12/2026. Le 01/01/2026 n'est que l'ouverture de l'exercice des premiers comptes : y évaluer SOLÈRMA reviendrait à traiter comme des capitaux propres acquis son résultat de 2025, réalisé sous le contrôle du groupe.
- **Choix inverse (0,25).** Le règlement permettait de ne pas retraiter les acquisitions antérieures à l'ouverture de l'exercice des premiers comptes [V art. 122-1, p. 10]. La différence entre le coût des titres et la quote-part des capitaux propres **non retraités**, déterminée à la date de prise de contrôle intervenue pendant l'exercice comparatif, aurait été imputée sur les réserves consolidées du premier bilan présenté [V art. 122-2, p. 10-11] : 21 600 000 – 14 000 000 = **7 600 000 €** en moins dans les capitaux propres consolidés, aucun brevet, terrain réévalué ni écart d'acquisition au bilan, et aucun amortissement ensuite (résultats plus élevés de 722 500 € par an : 610 000 + 112 500). Le groupe a écarté cette faculté.

---

### 1.6 Provision pour hausse des prix (3 pts)

#### a. Justification et incidences (1,5 pt)

**Justification (0,5).** La provision pour hausse des prix est une provision réglementée : elle est dotée en franchise d'impôt quand le prix d'une matière augmente de plus de 10 % sur deux exercices au plus, et rapportée au résultat imposable au plus tard à l'expiration de la sixième année [V CGI art. 39, 1-5° ; F04 § 16]. Elle ne déprécie pas les stocks et ne traduit aucune obligation : c'est une écriture passée pour la seule application de la législation fiscale, **éliminée** dans les comptes consolidés [V art. 272-1, p. 53 ; F04 R1 ; manuel]. Déduite fiscalement, elle sera imposée lors de sa reprise : la valeur fiscale des capitaux propres est inférieure à leur valeur consolidée, d'où un **impôt différé passif** [V art. 272-8, p. 57].

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Avant impôt | + 140 000 | + 100 000 | 240 000 |
| Impôt différé passif (25 %) | – 35 000 | – 25 000 | IDP 60 000 |
| **Net** | **+ 105 000** | **+ 75 000** | **180 000** |

Tableau : 1. La dotation de 2025 est postérieure à l'acquisition de SOLÈRMA : son élimination accroît les réserves consolidées, et non les capitaux propres acquis. SOLÈRMA étant détenue à 100 %, tout revient au groupe.

#### b. Écritures (1,5 pt)

| Compte | Débit | Crédit |
|---|---:|---:|
| 143 Provisions réglementées pour hausse de prix (solde au 31/12/2026) | 240 000 | |
| RSV.SOLERMA Réserves SOLÈRMA (140 000 × 75 %) | | 105 000 |
| RST.SOLERMA Résultat SOLÈRMA (100 000 × 75 %) | | 75 000 |
| IDP Impôt différé passif (240 000 × 25 %) | | 60 000 |
| *C1 – Élimination de la provision (bilan), 1* | **240 000** | **240 000** |
| CH_ID Charge d'impôt différé (100 000 × 25 %) | 25 000 | |
| RES_CR Résultat | 75 000 | |
| 6873 Dotations aux provisions réglementées (stocks) | | 100 000 |
| *C1R – Annulation de la dotation de 2026 (résultat exceptionnel), 0,5* | **100 000** | **100 000** |

---

### 1.7 Cession-bail de la cellule de pliage (5,5 pts)

#### a. Incidences et impôt différé (2,5 pts)

**Données (justification).** Valeur nette au 01/01/2026 : 2 880 000 – 1 080 000 = 1 800 000 € ; plus-value comptabilisée : 2 400 000 – 1 800 000 = **600 000 €**. Le bien continue d'être amorti dans les mêmes conditions qu'avant la cession, sur sa durée d'utilisation ou sur la durée du contrat si elle est plus courte [V art. 272-3 ; F04 § 23.1] : les deux sont de cinq ans, d'où une dotation de 1 800 000 / 5 = **360 000 €**, égale à l'annuité d'avant la cession (2 880 000 / 8). La dette, égale au prix perçu (2 400 000), porte des intérêts de 96 000 € et est remboursée de 443 105 € en 2026 : **1 956 895 €** au 31/12/2026 (tableau du crédit-bailleur).

| Résultat de 2026 | Montant |
|---|---:|
| Annulation de la plus-value (prix 2 400 000 – valeur nette 1 800 000) | – 600 000 |
| Annulation du loyer de crédit-bail | + 539 105 |
| Dotation aux amortissements de la cellule | – 360 000 |
| Intérêts de la dette | – 96 000 |
| **Effet avant impôt** | **– 516 895** |
| Impôt différé (516 895 × 25 % = 129 223,75, arrondi) | + 129 224 |
| **Effet net** | **– 387 671** |

Résultat : 1,25 (0,25 par ligne, hors sous-totaux : plus-value, loyer, dotation, intérêts, impôt différé).

| Bilan au 31/12/2026 | Montant |
|---|---:|
| Cellule : valeur brute | 2 880 000 |
| Amortissements (1 080 000 + 360 000) | – 1 440 000 |
| Valeur nette consolidée | 1 440 000 |
| Dette de crédit-bail | 1 956 895 |
| Impôt différé actif net | 129 224 |

Bilan : 0,5. Aucun effet sur les réserves : l'opération date de 2026. Contrôle : 1 440 000 – 1 956 895 = – 516 895, l'effet cumulé avant impôt.

**Impôt différé (0,75).** Dans les comptes individuels, la cellule est sortie et la plus-value a été imposée en 2026 ; les loyers futurs seront déduits lors de leur paiement. La cellule et la dette ont donc une **base fiscale nulle** [hypothèse de l'énoncé ; F04 § 22.1] :
- cellule maintenue à l'actif, 1 440 000 € : différence imposable, **impôt différé passif** de 360 000 € ;
- dette de 1 956 895 € : différence déductible (les loyers déductibles éteindront une dette que le fisc ignore), **impôt différé actif** de 489 224 € (arrondi) ;
- compensés pour la même société [V art. 272-14 ; manuel] : **impôt différé actif net de 129 224 €**, qui annule l'impôt déjà payé sur la plus-value pour la part que le groupe n'a pas encore reconnue en résultat. Sa récupération est probable : SOLÈRMA est bénéficiaire.

#### b. Écritures (3 pts)

| Compte | Débit | Crédit |
|---|---:|---:|
| 2154 Matériels industriels – cellule de pliage (valeur d'origine) | 2 880 000 | |
| IDA Impôt différé actif net ((1 956 895 – 1 440 000) × 25 %) | 129 224 | |
| RST.SOLERMA Résultat SOLÈRMA (effet net de 2026) | 387 671 | |
| 2815 Amortissements des installations, matériel et outillage industriels (1 080 000 + 360 000) | | 1 440 000 |
| 168 Autres emprunts et dettes assimilées – dette de crédit-bail | | 1 956 895 |
| *C2 – Cession-bail (bilan), 1,5* | **3 396 895** | **3 396 895** |
| 757 Produits des cessions d'immobilisations incorporelles et corporelles | 2 400 000 | |
| 68112 Dotations aux amortissements des immobilisations corporelles | 360 000 | |
| 66116 Intérêts des emprunts et dettes assimilées | 96 000 | |
| 657 Valeurs comptables des immobilisations incorporelles et corporelles cédées | | 1 800 000 |
| 6122 Crédit-bail mobilier (loyer de 2026) | | 539 105 |
| CH_ID Produit d'impôt différé | | 129 224 |
| RES_CR Résultat | | 387 671 |
| *C2R – Annulation de la cession et du loyer, amortissement et intérêts (compte de résultat), 1,5* | **2 856 000** | **2 856 000** |

Le prix encaissé reste dans les disponibilités : il a pour contrepartie la dette, diminuée de la part en capital du loyer payé (443 105). Le prix (757) et la valeur comptable (657) sont annulés pour leurs montants bruts : pour le groupe, il n'y a eu ni produit de cession ni sortie d'immobilisation.

---

### 1.8 Opérations internes (4 pts)

#### a. Marge sur les armoires en stock (2 pts)

Marge comprise dans les stocks de SOLÈRMA : 200 000 × 30 % = **60 000 €** au 31/12/2025 ; 260 000 × 30 % = **78 000 €** au 31/12/2026. Ces armoires n'ont pas encore été vendues hors du groupe : la marge est éliminée et les stocks ramenés au coût pour le groupe [V art. 251-2, p. 45 ; F04 R14].

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Marge éliminée | – 60 000 | – 18 000 | Stocks – 78 000 |
| Impôt différé actif (25 %) | + 15 000 | + 4 500 | IDA 19 500 |
| **Net** | **– 45 000** | **– 13 500** | **– 58 500** |

Tableau : 0,75. L'impôt a été payé par ARGIBEL sur une marge que le groupe ne reconnaît pas encore : la valeur consolidée du stock est inférieure à sa base fiscale, d'où un impôt différé actif.

**Imputation (0,5).** La marge a été réalisée par ARGIBEL, société **vendeuse** (marge montante) : son élimination lui est imputée et partagée entre le groupe (80 %) et M. ORTAFFA (20 %) [V art. 251-2 ; manuel] : réserves – 36 000 pour le groupe et – 9 000 pour les minoritaires ; résultat – 10 800 et – 2 700.

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.ARGIBEL Réserves ARGIBEL (60 000 × 75 %) | 45 000 | |
| RST.ARGIBEL Résultat ARGIBEL (18 000 × 75 %) | 13 500 | |
| IDA Impôt différé actif (78 000 × 25 %) | 19 500 | |
| 37 Stocks de marchandises (SOLÈRMA) | | 78 000 |
| *C3 – Marge interne (bilan)* | **78 000** | **78 000** |
| 6037 Variation des stocks de marchandises | 18 000 | |
| CH_ID Produit d'impôt différé | | 4 500 |
| RES_CR Résultat | | 13 500 |
| *C3R – Variation de la marge interne (compte de résultat)* | **18 000** | **18 000** |

Écritures : 0,75. La marge de 60 000 € en stock à l'ouverture a été réalisée en 2026 par la revente des armoires : elle augmente le résultat de 2026 ; celle de 78 000 € le diminue ; seul l'écart de 18 000 € touche le résultat.

#### b. Dividendes (1 pt)

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.CORBALES Résultat CORBALÈS | 1 200 000 | |
| RSV.CORBALES Réserves CORBALÈS | | 1 200 000 |
| *C7 – Dividende de SOLÈRMA (bilan)* | **1 200 000** | **1 200 000** |
| 7611 Revenus des titres de participation (CORBALÈS) | 1 200 000 | |
| RES_CR Résultat | | 1 200 000 |
| *C7R – Dividende de SOLÈRMA (compte de résultat)* | **1 200 000** | **1 200 000** |
| RST.SOLERMA Résultat SOLÈRMA | 240 000 | |
| RSV.SOLERMA Réserves SOLÈRMA | | 240 000 |
| *C8 – Dividende d'ARGIBEL (bilan)* | **240 000** | **240 000** |
| 7611 Revenus des titres de participation (SOLÈRMA, 80 % × 300 000) | 240 000 | |
| RES_CR Résultat | | 240 000 |
| *C8R – Dividende d'ARGIBEL (compte de résultat)* | **240 000** | **240 000** |
| RST.CORBALES Résultat CORBALÈS | 30 000 | |
| RSV.CORBALES Réserves CORBALÈS | | 30 000 |
| *C9 – Dividende de ROCAVELLE Maintenance (bilan)* | **30 000** | **30 000** |
| 7611 Revenus des titres de participation (CORBALÈS, 30 % × 100 000) | 30 000 | |
| RES_CR Résultat | | 30 000 |
| *C9R – Dividende de ROCAVELLE Maintenance (compte de résultat)* | **30 000** | **30 000** |

Écritures : 0,75. Les dividendes reçus de sociétés consolidées sont éliminés en totalité du résultat de la société qui les reçoit et portés dans ses réserves [V art. 251-2 ; art. 262-3, p. 49 ; F04 R14] : le groupe a déjà constaté en 2025 sa part des bénéfices distribués (0,25). Les 60 000 € versés à M. ORTAFFA sont sortis du groupe : ils ont réduit les capitaux propres d'ARGIBEL, donc les intérêts minoritaires, sans écriture. Le dividende de ROCAVELLE réduit ses capitaux propres, donc la valeur des titres mis en équivalence (question 1.10).

#### c. Ventes, prestations, créance et dette internes (1 pt)

| Compte | Débit | Crédit |
|---|---:|---:|
| 701 Ventes de produits finis (ARGIBEL) | 1 600 000 | |
| 607 Achats de marchandises (SOLÈRMA) | | 1 600 000 |
| *C4 – Ventes d'armoires (compte de résultat), 0,25* | **1 600 000** | **1 600 000** |
| 706 Prestations de services (CORBALÈS) | 360 000 | |
| 6226 Honoraires (SOLÈRMA) | | 360 000 |
| *C5 – Prestations de direction (compte de résultat), 0,25* | **360 000** | **360 000** |
| 401 Fournisseurs (SOLÈRMA) | 90 000 | |
| 411 Clients (CORBALÈS) | | 90 000 |
| *C6 – Dette de SOLÈRMA envers CORBALÈS (bilan), 0,25* | **90 000** | **90 000** |

Ces produits, charges, créances et dettes réciproques sont éliminés en totalité, sans effet sur le résultat [V art. 251-1, p. 45] (0,25) : les prestations de direction, passées en charges par SOLÈRMA, ne laissent aucun résultat dans un actif ; la marge sur les armoires encore en stock est traitée par C3.

---

### 1.9 Écart d'acquisition de SOLÈRMA (5 pts)

#### a. Actif net évalué et écart d'acquisition (2 pts)

Coût d'acquisition : le prix, **21 600 000 €**, CORBALÈS n'ayant supporté aucun frais [V art. 231-2 ; F05 § 1.1] (0,25).

| Élément au 01/01/2025 | Montant |
|---|---:|
| Capital | 6 000 000 |
| Réserves et report à nouveau | 8 000 000 |
| Brevet non comptabilisé par SOLÈRMA | + 1 200 000 |
| Écart d'évaluation du terrain (1 200 000 – 400 000) | + 800 000 |
| Impôt différé passif ((1 200 000 + 800 000) × 25 %) | – 500 000 |
| **Actif net évalué** | **15 500 000** |

Tableau : 1,25. Le brevet, mis au point par SOLÈRMA qui en a passé les coûts en charges, est un actif identifiable de l'entité acquise, évalué séparément, même s'il ne figurait pas dans ses comptes [V art. 231-7, p. 21-22 ; F05 § 14]. Amorti, il donne lieu à impôt différé [V art. 272-10, p. 58] ; le terrain aussi, selon l'hypothèse retenue par le groupe.

**Écart d'acquisition (0,5)** : 21 600 000 – 100 % × 15 500 000 = **6 100 000 €**, positif, inscrit parmi les immobilisations incorporelles [V art. 231-9, 231-11 ; F05 § 1.3]. Aucun impôt différé sur l'écart d'acquisition.

#### b. Écritures (2,5 pts)

Amortissement du brevet : 1 200 000 / 8 = **150 000 €** par an, 112 500 € net d'impôt ; celui de 2025 diminue les réserves, celui de 2026 le résultat. Impôt différé passif au 31/12/2026 : (1 200 000 – 300 000 + 800 000) × 25 % = 425 000 €.

| Compte | Débit | Crédit |
|---|---:|---:|
| 205 Brevets – serrure à temporisation (valeur d'entrée) | 1 200 000 | |
| 2115 Terrains bâtis – dépôt de Thuir (écart d'évaluation) | 800 000 | |
| RST.SOLERMA Résultat SOLÈRMA (150 000 × 75 %) | 112 500 | |
| 2805 Amortissements des brevets (2 × 150 000) | | 300 000 |
| IDP Impôt différé passif ((900 000 + 800 000) × 25 %) | | 425 000 |
| RSV.SOLERMA Réserves SOLÈRMA (écarts nets 1 500 000 – amortissement net de 2025 112 500) | | 1 387 500 |
| *C10 – Écarts d'évaluation et amortissements du brevet (bilan), 1* | **2 112 500** | **2 112 500** |
| 68111 Dotations aux amortissements des immobilisations incorporelles | 150 000 | |
| CH_ID Produit d'impôt différé (150 000 × 25 %) | | 37 500 |
| RES_CR Résultat | | 112 500 |
| *C10R – Amortissement de 2026 du brevet (compte de résultat), 0,5* | **150 000** | **150 000** |

L'écart d'acquisition est inscrit par l'élimination des titres (C11, question 1.10). Sa durée d'utilisation étant limitée sans pouvoir être déterminée de manière fiable, il est amorti linéairement sur **dix ans** [V art. 231-11 et IR3, p. 23 ; manuel] : **610 000 €** en 2025, en réserves, et 610 000 € en 2026, sur la ligne des dotations aux amortissements des écarts d'acquisition du résultat d'exploitation, au seul groupe.

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV_G Réserves consolidées – part du groupe (2025) | 610 000 | |
| RST_G Résultat consolidé – part du groupe (2026) | 610 000 | |
| AMO_EA.SOLERMA Amortissements de l'écart d'acquisition (2 × 610 000) | | 1 220 000 |
| *C12 – Amortissements de l'écart d'acquisition (bilan), 0,5* | **1 220 000** | **1 220 000** |
| DOT_EA Dotations aux amortissements des écarts d'acquisition | 610 000 | |
| RES_CR Résultat | | 610 000 |
| *C12R – Dotation de 2026 (compte de résultat), 0,5* | **610 000** | **610 000** |

Valeur nette de l'écart d'acquisition au 31/12/2026 : 6 100 000 – 1 220 000 = **4 880 000 €**.

#### c. Écart d'acquisition en IFRS (0,5 pt)

En IFRS, le goodwill n'est jamais amorti, quelle que soit sa durée d'utilisation : il reste au bilan pour son montant d'origine et fait seulement l'objet d'un examen annuel de sa valeur, une perte de valeur étant constatée s'il y a lieu, alors que le règlement ANC fait amortir un écart dont la durée d'utilisation est limitée, sur cette durée ou, à défaut, sur dix ans [V F05 § 1.3 et § 5].

---

### 1.10 Partage, mise en équivalence et capitaux propres consolidés (11 pts)

#### a. SOLÈRMA (4 pts)

Résultat retraité de 2026 : 2 800 000 – 240 000 (dividende d'ARGIBEL, C8) – 112 500 (brevet, C10) + 75 000 (provision, C1) – 387 671 (cession-bail, C2) = **2 134 829 €**.

| | Total retraité | Groupe (100 %) |
|---|---:|---:|
| Capital | 6 000 000 | 6 000 000 |
| Réserves et report à nouveau | 9 200 000 | 9 200 000 |
| Provision pour hausse des prix de 2025, nette d'impôt (C1) | 105 000 | 105 000 |
| Dividende d'ARGIBEL reclassé en réserves (C8) | 240 000 | 240 000 |
| Écarts d'évaluation nets d'impôt à l'acquisition | 1 500 000 | 1 500 000 |
| Amortissement du brevet de 2025, net d'impôt | – 112 500 | – 112 500 |
| **Capitaux propres retraités hors résultat** | **16 932 500** | **16 932 500** |
| Élimination des titres | | – 21 600 000 |
| Écart d'acquisition | | + 6 100 000 |
| Amortissement de l'écart d'acquisition de 2025 (C12) | | – 610 000 |
| **Réserves consolidées** | | **822 500** |
| **Résultat retraité** | **2 134 829** | **2 134 829** |
| Amortissement de l'écart d'acquisition de 2026 (C12) | | – 610 000 |
| **Contribution au résultat consolidé** | | **1 524 829** |

Tableau : 2,5 (capitaux propres retraités 1 ; titres, écart et réserves 0,75 ; résultat retraité 0,75). SOLÈRMA est détenue à 100 % : aucun intérêt minoritaire.

Contrôle des réserves consolidées : résultat retraité de 2025 (2 400 000 – 112 500 + 105 000 = 2 392 500) – dividende versé à CORBALÈS en 2026 (1 200 000, repris dans les réserves de CORBALÈS par C7) + dividende reçu d'ARGIBEL (240 000) – amortissement de 2025 de l'écart d'acquisition (610 000) = **822 500 €**. Justification de la composition des réserves revenant au groupe (résultat retraité de 2025 depuis l'acquisition, dividendes reçu et versé, amortissement de 2025 de l'écart d'acquisition), par le tableau ou par ce calcul : 0,5.

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.SOLERMA Capital SOLÈRMA | 6 000 000 | |
| RSV.SOLERMA Réserves retraitées (9 200 000 + 105 000 + 240 000 + 1 387 500) | 10 932 500 | |
| RST.SOLERMA Résultat retraité | 2 134 829 | |
| EA.SOLERMA Écart d'acquisition (21 600 000 – 15 500 000) | 6 100 000 | |
| 261.CORBALES Titres de participation SOLÈRMA | | 21 600 000 |
| RSV_G Réserves consolidées – part du groupe (16 932 500 – 21 600 000 + 6 100 000) | | 1 432 500 |
| RST_G Résultat consolidé – part du groupe | | 2 134 829 |
| *C11 – Élimination des titres SOLÈRMA et partage, 1* | **25 167 329** | **25 167 329** |

Après C12, les réserves consolidées issues de SOLÈRMA s'élèvent à 1 432 500 – 610 000 = 822 500 €.

#### b. ARGIBEL (3 pts)

Résultat retraité : 650 000 – 13 500 (marge, C3) = **636 500 €** ; réserves retraitées : 200 000 – 45 000 = **155 000 €**.

| | Total retraité | Groupe (80 %) | Minoritaires (20 %) |
|---|---:|---:|---:|
| Capital | 1 000 000 | 800 000 | 200 000 |
| Réserves (500 000 – 300 000 de dividende) | 200 000 | 160 000 | 40 000 |
| Marge interne d'ouverture, nette d'impôt (C3) | – 45 000 | – 36 000 | – 9 000 |
| **Capitaux propres retraités hors résultat** | **1 155 000** | **924 000** | **231 000** |
| Élimination des titres (souscrits au nominal) | | – 800 000 | |
| **Réserves** | | **124 000** | **231 000** |
| **Résultat retraité** (650 000 – 13 500) | **636 500** | **509 200** | **127 300** |

Tableau : 1,5. ARGIBEL a été constituée par le groupe : les titres égalent 80 % du capital, aucun écart d'acquisition ; tous ses résultats depuis sa création sont des réserves consolidées.

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.ARGIBEL Capital ARGIBEL | 1 000 000 | |
| RSV.ARGIBEL Réserves retraitées (200 000 – 45 000) | 155 000 | |
| RST.ARGIBEL Résultat retraité | 636 500 | |
| 261.SOLERMA Titres de participation ARGIBEL | | 800 000 |
| RSV_G Réserves consolidées – part du groupe | | 124 000 |
| RSV_M Intérêts minoritaires – capital et réserves | | 231 000 |
| RST_G Résultat consolidé – part du groupe | | 509 200 |
| RST_M Intérêts minoritaires – résultat | | 127 300 |
| *C13 – Élimination des titres ARGIBEL et partage, 1* | **1 791 500** | **1 791 500** |

**Intérêts minoritaires au 31/12/2026 (0,5)** : 231 000 + 127 300 = **358 300 €**, soit 20 % des capitaux propres retraités d'ARGIBEL (20 % × 1 791 500).

#### c. Mise en équivalence de ROCAVELLE Maintenance (1,5 pt)

CORBALÈS a payé 480 000 €, soit 30 % de l'actif net évalué au 01/01/2025 (30 % × 1 600 000) : **aucun écart d'acquisition** [V art. 262-2, p. 49 ; F05 § 4].

| ROCAVELLE Maintenance | Montant |
|---|---:|
| Capital | 1 000 000 |
| Réserves au 31/12/2026 (600 000 + 200 000 – 100 000) | 700 000 |
| Résultat de 2026 | 260 000 |
| **Capitaux propres au 31/12/2026** | **1 960 000** |
| **Titres mis en équivalence (30 %)**, au lieu de 480 000 | **588 000** |
| Quote-part des réserves postérieures à l'acquisition (30 % × 1 700 000 – 480 000) | **+ 30 000** |
| Quote-part du résultat de 2026 (30 % × 260 000) | **+ 78 000** |

Calculs : 0,75.

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence | 588 000 | |
| 261.CORBALES Titres de participation ROCAVELLE Maintenance | | 480 000 |
| RSV_G Réserves consolidées – part du groupe | | 30 000 |
| RST_G Résultat consolidé – part du groupe | | 78 000 |
| *C14 – Mise en équivalence (bilan)* | **588 000** | **588 000** |
| RES_CR Résultat | 78 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence | | 78 000 |
| *C14R – Quote-part du résultat (compte de résultat)* | **78 000** | **78 000** |

Écritures : 0,5. **Incidence sur les réserves (0,25)** : + 30 000 € par la mise en équivalence et + 30 000 € par le dividende reclassé dans les réserves de CORBALÈS (C9), soit + 60 000 € = 30 % du résultat de 2025.

#### d. Capitaux propres consolidés au 31/12/2026 (2,5 pts)

| | Réserves consolidées | Résultat part du groupe |
|---|---:|---:|
| CORBALÈS : capitaux propres individuels (hors capital) | – 150 000 | 700 000 |
| Dividendes reçus reclassés (C7, C9) | + 1 230 000 | – 1 230 000 |
| **CORBALÈS** | **1 080 000** | **– 530 000** |
| **SOLÈRMA**, après amortissements de l'écart d'acquisition | **822 500** | **1 524 829** |
| **ARGIBEL** | **124 000** | **509 200** |
| **ROCAVELLE Maintenance** | **30 000** | **78 000** |
| **Total** | **2 056 500** | **1 582 029** |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital (CORBALÈS ; le capital des filiales est éliminé avec les titres) | 8 000 000 |
| Réserves consolidées | 2 056 500 |
| Résultat de l'exercice, part du groupe | 1 582 029 |
| **Capitaux propres, part du groupe** | **11 638 529** |
| **Intérêts minoritaires** (ARGIBEL), dont résultat 127 300 | **358 300** |
| Capitaux propres de l'ensemble consolidé | 11 996 829 |

Réserves 1 ; résultat 1 ; intérêts minoritaires présentés dans une rubrique distincte des capitaux propres part du groupe 0,5 [V art. 281-1 ; F14 § 1.2].

Contrôle global : capitaux propres individuels (8 550 000 + 18 240 000, provision comprise, + 1 850 000) – titres éliminés (22 880 000) + titres mis en équivalence (588 000) + écart d'acquisition net (4 880 000) + écarts d'évaluation nets restants (1 275 000) – impôt différé sur la provision (60 000) – cession-bail (387 671) – marge interne (58 500) = **11 996 829 €**.

---

### 1.11 Compte de résultat consolidé et annexe (6 pts)

#### a. Compte de résultat consolidé de 2026 (4,5 pts)

| | Cumul des comptes individuels | Retraitements et éliminations | Consolidé | Justification |
|---|---:|---:|---:|---|
| Chiffre d'affaires | 69 360 000 | – 1 960 000 | **67 400 000** | – 1 600 000 ventes d'armoires (C4) ; – 360 000 prestations de direction (C5) |
| Autres produits d'exploitation | 2 700 000 | – 2 400 000 | **300 000** | prix de cession de la cellule annulé (C2R) |
| Achats consommés | – 35 050 000 | + 1 582 000 | **– 33 468 000** | + 1 600 000 achats d'armoires (C4) ; – 18 000 marge en stock (C3R) |
| Charges de personnel | – 18 720 000 | | **– 18 720 000** | |
| Autres charges d'exploitation | – 10 380 000 | + 2 699 105 | **– 7 680 895** | + 360 000 prestations (C5) ; + 1 800 000 valeur comptable de la cellule et + 539 105 loyer annulés (C2R) |
| Impôts et taxes | – 1 120 000 | | **– 1 120 000** | |
| Dotations aux amortissements, dépréciations et provisions | – 2 170 000 | – 510 000 | **– 2 680 000** | – 360 000 cellule (C2R) ; – 150 000 brevet (C10R) |
| **Résultat d'exploitation avant dotations aux amortissements des écarts d'acquisition** | 4 620 000 | | **4 031 105** | |
| Dotations aux amortissements des écarts d'acquisition | — | – 610 000 | **– 610 000** | SOLÈRMA (C12R), ligne propre |
| **Résultat d'exploitation après dotations aux amortissements des écarts d'acquisition** | | | **3 421 105** | |
| Charges et produits financiers | 724 000 | – 1 566 000 | **– 842 000** | – 1 470 000 dividendes internes (C7R à C9R) ; – 96 000 intérêts de la dette de crédit-bail (C2R) |
| Charges et produits exceptionnels | – 100 000 | + 100 000 | **0** | provision pour hausse des prix (C1R) |
| Impôts sur les résultats | – 1 094 000 | + 146 224 | **– 947 776** | exigibles – 1 094 000 ; différés + 146 224 : – 25 000 (C1R), + 129 224 (C2R), + 4 500 (C3R), + 37 500 (C10R) |
| **Résultat net des entités intégrées** | 4 150 000 | | **1 631 329** | |
| Résultat net lié aux entités mises en équivalence | — | + 78 000 | **78 000** | ROCAVELLE Maintenance (C14R) |
| **Résultat net de l'ensemble consolidé** | **4 150 000** | **– 2 440 671** | **1 709 329** | |
| Intérêts minoritaires | | | **– 127 300** | ARGIBEL : 20 % × 636 500 |
| **Résultat net (part du groupe)** | | | **1 582 029** | |

Répartition : chiffre d'affaires et achats (ventes internes, marge) 1 ; autres produits et charges, dotations (cession annulée en brut, loyer, amortissements) 1,25 ; ligne de l'écart d'acquisition et sous-totaux d'exploitation 0,5 ; financier et exceptionnel 0,5 ; impôts, différés distingués 0,5 ; ligne des entités mises en équivalence, intérêts minoritaires et part du groupe 0,75 [V art. 281-2, p. 67 ; F14 § 1.3].

Contrôle par les contributions au résultat part du groupe : CORBALÈS – 530 000 ; SOLÈRMA 2 134 829 – 610 000 ; ARGIBEL 509 200 ; ROCAVELLE 78 000 ; total **1 582 029 €**. L'EBE consolidé retenu à la question 1.4 se retrouve : 4 031 105 + 2 680 000 = 6 711 105 €.

#### b. Informations de l'annexe (1,5 pt)

Quatre informations parmi les suivantes, 0,25 chacune et 0,5 pour la précision des contenus :
- **Référentiel et méthodes** : comptes établis selon le règlement ANC n° 2020-01 [V art. 282-1, p. 74] ; méthodes retenues lorsqu'un choix est possible et qu'il a une incidence significative, dont l'application rétrospective aux acquisitions de 2025 malgré la faculté de ne pas les retraiter [V art. 282-2, p. 75 ; F14 § 1.4].
- **Comparatif** : chiffres de l'exercice 2026 et de l'exercice 2025 [V art. 282-1], établis selon les mêmes règles ; il s'agit des premiers comptes consolidés.
- **Périmètre** : nom, siège, fraction du capital détenue directement et indirectement et méthode de chaque entité consolidée (SOLÈRMA, ARGIBEL, ROCAVELLE Maintenance) [V art. 282-3, p. 75 ; F14 § 19].
- **Écart d'acquisition de SOLÈRMA** : coût d'acquisition, montant de l'écart, modalités de détermination de sa durée d'utilisation (dix ans) et de la valeur d'entrée du brevet et du terrain [V art. 282-7, p. 76-77] ; montant brut, amortissements et valeur nette (6 100 000 ; 1 220 000 ; 4 880 000) [V art. 282-22, p. 83 ; F14 § 19].
- **Crédit-bail issu de la cession-bail** : montants inscrits en immobilisation, amortissements et dotation (2 880 000 ; 1 440 000 ; 360 000), dette (1 956 895), variation de la dette (paiement de 539 105, charge financière de 96 000) et échéancier des paiements [V art. 282-25, p. 84 ; F14 § 20].

---

### Réponses tolérées
- **1.1** : exemption de SOLÈRMA examinée aussi au regard du 2° (l'ensemble SOLÈRMA-ARGIBEL), si l'exemption du 1° est retenue ; mention de l'engagement bancaire comme seconde source d'obligation, contractuelle.
- **1.2** : application fondée sur les critères du crédit-bail (option à 1 €, durée couvrant la vie du bien) plutôt que sur le contrôle, si le maintien à l'actif et la dette au prix reçu sont justifiés : – 0,25.
- **1.3** : pourcentage d'intérêt de TORDALIS non indiqué, si l'exclusion du périmètre est justifiée.
- **1.4** : rapports arrondis au dixième (2,7 et 2,8), si les composantes sont justes ; effet des IFRS sur la location de l'entrepôt présenté sans conclusion sur le sens du rapport : – 0,25.
- **1.5** : évaluation des actifs et passifs de SOLÈRMA placée avant les retraitements de la provision et de la cession-bail (traitements indépendants), si l'ordre retraitements, cumul, éliminations, partage est respecté.
- **1.7** : impôts différés actif et passif présentés séparément (489 224 et 360 000), avec mention de la compensation ; effet de 2026 présenté en deux écritures (cession, puis crédit-bail).
- **1.8 a** : marge imputée au groupe seul, si l'incidence nette est juste : – 0,5 (le manuel impose l'imputation à la société vendeuse).
- **1.10 c** : incidence sur les réserves de + 30 000 ou de + 60 000, si le dividende reclassé dans les réserves de CORBALÈS est expliqué.
- **1.10 a** : écart d'acquisition et son amortissement de 2025 intégrés dans une seule écriture d'élimination des titres (réserves consolidées 822 500), si les montants sont justes.
- **1.11 a** : présentation sans la colonne du cumul, si chaque écart est justifié ; intérêts minoritaires présentés avec un signe positif et la mention « à déduire ».
- **Tous** : montants cohérents avec les erreurs antérieures du candidat (erreur non sanctionnée deux fois).

### Erreurs fréquentes
- **Obligation de consolider** : obligation rattachée au seul contrat de prêt ; seuils examinés sur la seule année 2026 ; exemption de SOLÈRMA refusée au motif qu'elle contrôle ARGIBEL ; IFRS jugées obligatoires pour un groupe non coté (`JUR-F06`).
- **Décomptabilisation** : définition confondue avec les critères de comptabilisation ; maintien à l'actif justifié par la seule prudence ; cession-bail traitée comme une vente suivie d'une location simple.
- **Périmètre** : ARGIBEL intégrée à 80 % de ses comptes ; ROCAVELLE intégrée proportionnellement ; TORDALIS mise en équivalence (`JUR-F07`).
- **Engagement bancaire** : plus-value ajoutée à l'EBE ; dette de crédit-bail oubliée dans l'endettement ; loyer de l'entrepôt retraité en règlement ANC.
- **Premiers comptes** : écart d'acquisition calculé au 01/01/2026 sur les capitaux propres de cette date ; amortissement de 2025 de l'écart ou du brevet passé en résultat de 2026.
- **Provision pour hausse des prix** : dotation de 2025 portée en résultat ; impôt différé actif au lieu de passif ; provision maintenue « par prudence » (`JUR-F05`, `JUR-G06`).
- **Cession-bail** : cellule amortie sur six ans ou sur sa valeur de cession ; dette inscrite à 2 400 000 sans le remboursement de 2026 ; 757 et 657 laissés au compte de résultat consolidé ; impôt différé calculé sur la seule plus-value ou oublié (`JUR-G06`).
- **Opérations internes** : marge calculée sur le coût ; marge éliminée sur les achats de l'exercice au lieu des stocks ; élimination imputée à SOLÈRMA ; dividende versé à M. ORTAFFA éliminé ; dividende de ROCAVELLE laissé en produit.
- **Écart d'acquisition** : brevet oublié parce qu'il n'était pas au bilan de SOLÈRMA ; impôt différé omis sur les écarts d'évaluation ou calculé sur l'écart d'acquisition ; amortissement partagé avec des minoritaires inexistants (`JUR-G01`).
- **Partage et compte de résultat** : partage sur des capitaux propres non retraités (`JUR-G04`) ; réserves de SOLÈRMA au 01/01/2025 comptées en réserves consolidées ; dividende d'ARGIBEL laissé dans le résultat de SOLÈRMA ; amortissement de l'écart d'acquisition placé dans les dotations d'exploitation ordinaires ; montants sans justification (`JUR-F02`) ; écritures non équilibrées (`JUR-F04`).

### Références
- Code de commerce : L. 233-16 I et II, L. 233-17 1° et 2°, L. 230-2, D. 230-2, L. 123-16-2 [V, F03 § 1.1, § 22.1 et § 28.1] ; L. 233-24 [V, F03 § 1.2] ; R. 233-15 [V, F03 § 22.1].
- Règlement (CE) n° 1606/2002, art. 4 [V, F03 § 1.2].
- Cadre conceptuel de l'IASB (2018) : décomptabilisation [V Project Summary, p. 11, F03 § 33.1].
- Code général des impôts : art. 39, 1-5° (provision pour hausse des prix) [V, F04 § 16].
- Règlement ANC n° 2020-01 : art. 121-1, 121-3, 122-1 à 122-3 [V, F03 § 28.3] ; art. 211-3, 211-5, 211-6, 211-10 [V, F03 § 2] ; art. 231-2, 231-7, 231-9, 231-11, 262-2, 262-3, 272-10 [V, F05 § 1, § 4 et § 14] ; art. 251-1, 251-2, 272-1, 272-2, 272-3, 272-8, 272-14 [V, F04 R1, R2, R14, § 22 et § 23] ; art. 281-1, 281-2, 282-1 à 282-3, 282-7, 282-22, 282-25 [V, F14 § 1.2 à 1.4, § 19 et § 20].
- IFRS adoptées : inscription au bilan des locations chez le preneur ; goodwill non amorti [V, F04 R2 ; F05 § 5].

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification, effets, renonciation, différence avec un apport partiel d'actif, date, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : RIBASSOL, engagements de PAGUÈRE, réintégration, boni, soulte | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2 |
| 2.3 a) Valeurs unitaires, parité, actions à rémunérer et à émettre, capital, prime, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3,5 |
| 2.3 b) Soulte du projet, plafond, conséquences, ajustement, équité | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2,5 |
| 2.4 Contrôle, sens de l'opération, mode d'évaluation | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.5 Actif net identifié, provision pour impôts, fonds commercial | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3,5 |
| 2.6 Quote-part non rémunérée, boni, répartition et signification | `1.2.e` Calculer et analyser le boni ou mali de fusion | 2,5 |
| 2.7 a) PAGUÈRE : augmentation de capital, soulte, réalisation des apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1,5 |
| 2.7 b) PAGUÈRE : annulation des actions RIBASSOL et boni | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 1,5 |
| 2.7 c) RIBASSOL : transmission du patrimoine, droits des associés, règlement | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1 |
| 2.8 Frais de fusion et dette réciproque | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 1,5 |
| 2.9 Note à M. PAGUÈRE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1,5 |
| **Total** | | **25** |

---

### 2.1 Qualification, effets, date et référentiel (2 pts)

- *Qualification et effets (0,75 pt).*
  - L'opération est une **fusion par absorption** : RIBASSOL transmet son patrimoine à PAGUÈRE, société qui existe déjà [V C. com. L. 236-1, al. 1, PCG art. 710-2, F01 § 1].
  - RIBASSOL est **dissoute sans liquidation**. Son patrimoine passe **à titre universel** à PAGUÈRE, dans l'état où il se trouve à la réalisation : actifs, dettes et engagements non inscrits, comme les indemnités de départ à la retraite [V C. com. L. 236-3, I, F01 § 1].
  - Son associé autre que PAGUÈRE, RIBASSOL Participations, devient associé de PAGUÈRE : il reçoit des actions nouvelles et, le cas échéant, une soulte en espèces limitée à 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, et L. 236-3, I, F01 § 1 et § 4] (0,5).
  - *Renonciation.* PAGUÈRE détient 1 350 actions RIBASSOL (15 %). Les actions de la société qui disparaît détenues par la société bénéficiaire ne sont pas échangées [V C. com. L. 236-3, II, 1°, F01 § 5.1] : PAGUÈRE ne peut pas se remettre ses propres actions. Seules les **7 650 actions** de RIBASSOL Participations sont rémunérées. La part de l'apport qui correspond aux 1 350 actions remplace les titres RIBASSOL dans le bilan de PAGUÈRE, ce qui fait apparaître un boni ou un mali (2.6) (0,25).
- *Différence avec la proposition de M. Thomas RIBASSOL (0,5 pt).* Il proposait un **apport partiel d'actif** : RIBASSOL aurait apporté une partie seulement de son patrimoine (l'atelier de pagaies, s'il constitue une branche autonome) et aurait **reçu elle-même** les actions PAGUÈRE [V PCG art. 710-2, F01 § 1]. Elle aurait **continué d'exister**, avec la fabrication des ailerons et une participation dans PAGUÈRE, et ses associés n'auraient rien reçu. Dans la fusion, au contraire, tout le patrimoine est transmis, RIBASSOL disparaît, et ce sont ses associés qui reçoivent les actions PAGUÈRE.
- *Date d'effet (0,25 pt).* Aucune société nouvelle n'étant créée, la fusion prend effet à la date de la dernière assemblée qui l'approuve [V C. com. L. 236-4, 2°, F01 § 1] : le **31 mars 2027**. Le traité fixe la même date sur les plans comptable et fiscal, sur la base des comptes de RIBASSOL arrêtés à cette date. Aucun effet n'est antérieur à la réalisation : le résultat du premier trimestre 2027 reste celui de RIBASSOL, et il est compris dans l'actif net apporté.
- *Référentiel (0,5 pt).* L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié), qui fixe le mode d'évaluation des apports, leur inscription chez l'absorbante et le traitement du boni ou du mali [V PCG art. 710-1, 720-1, F01 § 1]. Les valeurs d'échange servent à la parité ; le titre VII ne régit que les valeurs d'apport [V PCG art. 740-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur (2 pts)

- *Conséquences pour RIBASSOL (0,5 pt).*
  - Les **plus-values** dégagées sur les éléments apportés **ne sont pas soumises à l'IS** [V CGI art. 210 A-1, F02 § 2] : terrain (200 000 €), bâtiment (400 000 €), produits finis (40 000 €) et fonds commercial créé par RIBASSOL (1 140 000 €). Le résultat de fusion qu'elle comptabilise (1 520 000 €, 2.7 c) est donc déduit de son résultat fiscal.
  - Son **résultat du premier trimestre 2027** (130 000 € net) est en revanche imposé, quel que soit le régime [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] : l'impôt de la période figure dans ses dettes fiscales, que PAGUÈRE reprend et paiera.
- *Engagements de PAGUÈRE, appliqués aux éléments reçus (0,5 pt).* PAGUÈRE s'engage dans le traité à [V CGI art. 210 A-3, F02 § 4] :
  - a) reprendre les provisions dont l'imposition est différée : **sans objet**, RIBASSOL n'en a aucune ;
  - c) calculer les plus-values futures sur les **éléments non amortissables** d'après leur valeur fiscale chez RIBASSOL : **terrain** (300 000 €) et **fonds commercial**, que PAGUÈRE n'amortit pas (valeur fiscale nulle, le fonds ayant été créé par RIBASSOL) [V CGI art. 210 A-3 c et d, al. 2, F02 § 4] ;
  - d) **réintégrer** dans ses résultats imposables les plus-values sur **biens amortissables**, en contrepartie d'amortissements calculés sur les valeurs d'apport : seul le **bâtiment** en dégage une (400 000 €), le matériel étant apporté pour sa valeur nette comptable ;
  - e) les **produits finis** étant inscrits à leur valeur d'apport, comprendre dans son résultat imposable de 2027 le profit correspondant, **40 000 €** (impôt 10 000 €) [V CGI art. 210 A-3 e, BOI-IS-FUS-10-20-40-20 § 30, F02 § 2]. Les matières premières sont reprises à leur valeur fiscale.
- *Réintégration annuelle (0,5 pt).*
  - La plus-value nette sur les constructions (400 000 €) représente **100 %** de la plus-value nette sur les biens amortissables, plus de **90 %** : elle est réintégrée non pas sur 15 ans, mais sur la **durée moyenne pondérée d'amortissement** des constructions apportées [V CGI art. 210 A-3 d ; BOI-IS-FUS-10-20-40-20 § 100 et 110, F02 § 2 et § 4], soit 20 ans (annexe 2.4) (0,25).
  - Réintégration : 400 000 / 20 = **20 000 €** par an, de 2027 à 2046 (une fraction entière dès 2027, annexe 2.4) ; impôt : 20 000 × 25 % = **5 000 €** par an. En cas de vente du bâtiment, la fraction non encore réintégrée serait imposée immédiatement [V BOI-IS-FUS-10-20-40-20 § 130, F02 § 2] (0,25).
- *Boni et soulte (0,5 pt).*
  - Le **boni** (plus-value d'annulation des actions RIBASSOL, 2.6) **n'est pas soumis à l'IS** sous le régime de faveur [V CGI art. 210 A-1, al. 2, F02 § 2 bis] : la part inscrite en résultat financier (64 500 €) est **déduite extra-comptablement** ; la part inscrite en capitaux propres (3 000 €) ne passe pas par le résultat [V BOI-IS-FUS-10-50-20 § 1, F02 § 2 bis] (0,25).
  - Pour relever du régime, l'opération doit répondre à la définition fiscale de la fusion : une **soulte ne dépassant pas 10 % de la valeur nominale des titres attribués** [V CGI art. 210-0 A, I, 1° a, F02 § 1]. La soulte du projet ne la respecte pas (2.3 b) (0,25).

---

### 2.3 Parité, rémunération et soulte (6 pts)

**a) Parité, nombre d'actions et répartition du capital (3,5 pts)**

- *Valeurs unitaires et parité (0,75 pt).* PAGUÈRE : 9 600 000 / 24 000 = **400 €** ; RIBASSOL : 3 150 000 / 9 000 = **350 €**. Parité : 350 / 400 = **7 / 8**, soit **7 actions PAGUÈRE pour 8 actions RIBASSOL** [V méthode du corrigé du sujet zéro, F01 § 4].
- *Actions à rémunérer et nombre théorique (0,75 pt).* PAGUÈRE ne se remet pas d'actions pour les 1 350 qu'elle détient (2.1) : **9 000 – 1 350 = 7 650 actions** RIBASSOL sont rémunérées [V C. com. L. 236-3, II, 1°, F01 § 5.1]. Nombre théorique : 7 650 × 7 / 8 = **6 693,75 actions** PAGUÈRE.
- *Arrondi (0,5 pt).* Une société ne peut émettre que des actions entières : le nombre est arrondi à **6 693 actions** (l'unité inférieure), et la fraction de 0,75 action (le **rompu**) est payée en numéraire, à la valeur d'une action PAGUÈRE : 0,75 × 400 = **300 €** de soulte (le respect du plafond est noté en b).
- *Augmentation de capital et prime (0,75 pt).*
  - Apport rémunéré : 3 150 000 × 7 650 / 9 000 = **2 677 500 €** (85 % des apports, évalués à la valeur réelle, 2.4).
  - Augmentation de capital : 6 693 × 100 = **669 300 €**.
  - Prime de fusion : 2 677 500 – 669 300 – 300 = **2 007 900 €**. La soulte rémunère aussi une partie des actions RIBASSOL : elle diminue la prime [F01 § 4].
- *Répartition du capital (0,75 pt).*

| Associé de PAGUÈRE | Avant (actions) | % avant | Après (actions) | % après |
|---|---:|---:|---:|---:|
| SAS PAGUÈRE Participations | 16 800 | 70,00 % | 16 800 | 54,74 % |
| M. Arnaud DELCROS | 7 200 | 30,00 % | 7 200 | 23,46 % |
| SAS RIBASSOL Participations | – | – | 6 693 | 21,81 % |
| **Total** | **24 000** | **100 %** | **30 693** | **100 %** |

  PAGUÈRE Participations, diluée de 70 % à **54,74 %**, garde la majorité des droits de vote : elle contrôle toujours PAGUÈRE. La famille RIBASSOL, par sa holding, devient associée minoritaire (**21,81 %**).

**b) Soulte du projet, ajustement et équité (2,5 pts)**

- *Soulte du projet (0,5 pt).* 7 650 × 350 – 6 500 × 400 = 2 677 500 – 2 600 000 = **77 500 €**.
- *Contrainte légale (0,5 pt).* La soulte ne peut dépasser 10 % de la valeur nominale des actions **attribuées** [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 6 500 × 100 = **65 000 €**. La soulte du projet (77 500 €) **dépasse le plafond** : le projet est **illégal**. En arrondissant à la centaine inférieure, il paie en numéraire 193,75 actions au lieu de 0,75.
- *Conséquences (0,5 pt).* Le traité ne peut pas être conclu en l'état. La soulte ferait aussi sortir l'opération de la définition fiscale de la fusion [V CGI art. 210-0 A, I, 1° a, F02 § 1] : le régime de faveur serait perdu, et RIBASSOL serait imposée immédiatement sur ses plus-values, fonds commercial compris (2.2). Elle ferait enfin sortir 77 500 € de trésorerie sans nécessité.
- *Ajustement conseillé : plafond, comparaison avec la valeur d'une action et nombre minimal d'actions (0,5 pt).* Émettre **6 693 actions** et verser une soulte de **300 €** (le rompu de 0,75 action). Plafond : 10 % × 6 693 × 100 = **66 930 €** : la soulte est **légale**, très inférieure aussi à la valeur d'une action (400 €). Le nombre d'actions qui respecte le plafond doit être au moins de 6 531 (soulte de 65 100 € pour un plafond de 65 310 €) ; 6 693 actions est le choix qui suit exactement la parité et réduit la soulte au minimum.
- *Équité (0,5 pt).*
  - RIBASSOL Participations : 6 693 × 400 + 300 = **2 677 500 €** = 7 650 × 350 € : elle reçoit exactement la valeur de ses actions [F01 § 4].
  - Associés de PAGUÈRE : (9 600 000 – 1 350 × 350 + 3 150 000 – 300) / 30 693 = 12 277 200 / 30 693 = **400 €**. La valeur de leurs actions est inchangée : les actions RIBASSOL comprises dans la valeur de PAGUÈRE (472 500 €) sont remplacées par la part correspondante du patrimoine reçu.

---

### 2.4 Contrôle, sens de l'opération et mode d'évaluation (2 pts)

- *Situation de contrôle (0,75 pt).*
  - **PAGUÈRE** est contrôlée de manière exclusive par **PAGUÈRE Participations** (70 % des droits de vote), qui désigne seule son président.
  - **RIBASSOL** est contrôlée de manière exclusive par **RIBASSOL Participations** (85 %), qui désigne seule sa présidente.
  - Les **15 %** de PAGUÈRE ne lui donnent pas le contrôle de RIBASSOL : elle n'est représentée dans aucun organe, et aucun pacte ni aucune clause ne lui donne de droit particulier (annexe 2.1).
  - Aucune des deux sociétés ne contrôle l'autre et aucune entité ne contrôle les deux : l'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1 et 741-2, F01 § 2.1].
- *Sens (0,75 pt).* Après l'opération, PAGUÈRE Participations, actionnaire principal de l'absorbante, détient **54,74 %** des droits de vote (2.3 a) : elle **conserve le contrôle** de PAGUÈRE, même diluée. RIBASSOL Participations perd le contrôle de RIBASSOL, qui disparaît, et ne détient que 21,81 % de PAGUÈRE. La fusion est **à l'endroit** [V PCG art. 742-1, F01 § 2.2] : PAGUÈRE est l'initiatrice, RIBASSOL la cible. La conclusion est la même avec le projet de traité (55,08 %).
- *Mode d'évaluation (0,5 pt).* Une fusion à l'endroit sous contrôle distinct est évaluée à la **valeur réelle** [V PCG art. 743-1, tableau, cas (4), F01 § 2.3] : PAGUÈRE prend le contrôle de RIBASSOL, ce qui s'analyse comme une acquisition. Les apports sont inscrits pour la valeur globale de 3 150 000 €, détaillée élément par élément [V PCG art. 744-1, F01 § 3.1].

---

### 2.5 Actif net identifié et fonds commercial (3,5 pts)

- *Éléments identifiés et traitement (1,5 pt).*
  - **Terrain, bâtiment, produits finis** : repris à leur valeur réelle (500 000 €, 1 100 000 € et 420 000 €) [V PCG art. 744-1, F01 § 3.1] (0,25).
  - **Engagements de retraite** : passif identifié non inscrit au bilan de RIBASSOL, repris pour **120 000 €** [V PCG art. 744-1, F01 § 3.1] (0,25).
  - **Frais de premier établissement** : actif sans valeur réelle (dépenses déjà engagées), **non repris** : la valeur des apports diminue de 80 000 € (0,25).
  - **Impôt différé** : les valeurs fiscales restent celles de RIBASSOL (régime de faveur), et les écarts avec les valeurs d'apport seront imposés ou déduits chez PAGUÈRE. L'impôt latent est donc un passif ou un actif identifié [V PCG art. 744-1 ; corrigé du sujet zéro, F01 § 3.3, F02 § 6] (0,25).

| Élément | Écart valeur réelle – valeur fiscale | Base d'impôt différé | Motif |
|---|---:|---:|---|
| Terrain (500 000 – 300 000) | + 200 000 | 0 | conservé, non amortissable : convention de l'annexe 2.4 |
| Bâtiment (1 100 000 – 700 000) | + 400 000 | + 400 000 | plus-value réintégrée par fractions (2.2) |
| Produits finis (420 000 – 380 000) | + 40 000 | + 40 000 | profit imposé en 2027 (2.2) |
| Frais de premier établissement (0 – 80 000) | – 80 000 | – 80 000 | encore déductibles (hypothèse de l'annexe 2.4) |
| Engagements de retraite | – 120 000 | – 120 000 | déductibles lors du versement |
| **Base nette** | | **+ 240 000** | |

  **Provision pour impôts** : 240 000 × 25 % = **60 000 €** (impôt différé passif 110 000 € – actif 50 000 €, compensés), au compte 1523 [V F01 § 3.3 ; liste des comptes du PCG 2026] (0,5).
- *Actif net identifié (1 pt).*

| Élément | Valeur réelle |
|---|---:|
| Terrain du site de Prades | 500 000 |
| Bâtiment | 1 100 000 |
| Matériel industriel | 500 000 |
| Matières premières | 220 000 |
| Produits finis | 420 000 |
| Clients (dont PAGUÈRE : 30 000) | 700 000 |
| Banques | 250 000 |
| *Actifs identifiés* | *3 690 000* |
| Dettes (emprunts, fournisseurs, dettes sociales et fiscales) | – 1 500 000 |
| Engagements de retraite | – 120 000 |
| Provision pour impôts | – 60 000 |
| **Actif net identifié** | **2 010 000** |

  Contrôle : actif net comptable 1 630 000 + plus-values 640 000 – frais de premier établissement 80 000 – retraites 120 000 – provision pour impôts 60 000 = 2 010 000 €.
- *Fonds commercial (1 pt).* Valeur globale des apports – actif net identifié : 3 150 000 – 2 010 000 = **1 140 000 €**, inscrit au traité sur la ligne « fonds commercial » et repris au compte 207 [V PCG art. 744-1, F01 § 3.1] (0,5). Il représente la clientèle, le savoir-faire et la réputation de RIBASSOL, qui ne sont pas inscrits à son bilan. Aucun impôt différé n'est calculé sur cet écart résiduel [V corrigé du sujet zéro, F01 § 3.3] (0,5).

---

### 2.6 Boni de fusion (2,5 pts)

- *Quote-parts et boni (1 pt).*
  - **Rémunérée** : 85 % × 3 150 000 = **2 677 500 €** (2.3 a).
  - **Non rémunérée** : 1 350 / 9 000 = 15 % × 3 150 000 = **472 500 €**, qui correspond aux actions RIBASSOL détenues par PAGUÈRE [V F01 § 5.1].
  - **Boni** : 472 500 – 405 000 = **67 500 €**, écart positif entre l'actif net reçu à hauteur de la participation et la valeur comptable de celle-ci [V PCG art. 745-1 et 745-2, F01 § 5.2]. Il se calcule sur la valeur réelle, puisque les apports sont évalués à la valeur réelle.
- *Répartition (1 pt).*
  - Résultats accumulés par RIBASSOL depuis l'acquisition des titres et non distribués : capitaux propres au 31 mars 2027 – capitaux propres au 1er juillet 2021 = 1 630 000 – 1 200 000 = **430 000 €**. Le capital n'ayant pas changé, cet écart ne comprend que les résultats, nets des dividendes distribués (annexe 2.5).
  - Part en **résultat financier** : 15 % × 430 000 = **64 500 €**, inférieure au boni (compte 768, annexe 2.6) [V PCG art. 745-2, F01 § 5.2].
  - Part en **capitaux propres** : 67 500 – 64 500 = **3 000 €** (compte 1042, annexe 2.6).
- *Signification (0,5 pt).*
  - Les **64 500 €** sont la part de PAGUÈRE dans les bénéfices que RIBASSOL a réalisés depuis juillet 2021 et a gardés. Si RIBASSOL les avait distribués, PAGUÈRE les aurait reçus en dividendes, dans son résultat financier : la fusion les fait entrer dans son résultat.
  - Les **3 000 €** ne viennent pas de ces bénéfices. Le prix payé en 2021 correspondait à une valeur de RIBASSOL de 2 700 000 € (405 000 / 15 %), pour 1 200 000 € de capitaux propres. Depuis, la valeur de RIBASSOL a augmenté de 450 000 €, dont 430 000 € de bénéfices conservés et 20 000 € de hausse des plus-values et de la clientèle non comptabilisées (1 520 000 € en 2027 contre 1 500 000 € en 2021). La quote-part de 15 % de cette hausse (3 000 €) correspond à une hausse de valeur que les comptes de RIBASSOL n'ont pas enregistrée en résultat (plus-values latentes et clientèle) : ce n'est pas un résultat accumulé, elle va en capitaux propres.

---

### 2.7 Écritures du 31 mars 2027 (4 pts)

**a) PAGUÈRE : augmentation de capital, soulte et réalisation des apports (1,5 pt)**

**S1 — Augmentation de capital et soulte (0,5 pt).**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (85 % × 3 150 000) | 2 677 500 | |
| 101 Capital (6 693 × 100) | | 669 300 |
| 1042 Primes de fusion | | 2 007 900 |
| 512 Banques (soulte versée à RIBASSOL Participations) | | 300 |

**S2 — Réalisation des apports à la valeur réelle (1 pt).**
- Actifs à la valeur réelle, sans reprise des amortissements de RIBASSOL ; frais de premier établissement non repris (0,25).
- Fonds commercial, engagements de retraite et provision pour impôts (0,5).
- Compte d'apport crédité de la valeur globale, quote-part non rémunérée comprise ; écriture équilibrée (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 207 Fonds commercial | 1 140 000 | |
| 211 Terrains | 500 000 | |
| 2131 Bâtiments | 1 100 000 | |
| 2154 Matériels industriels | 500 000 | |
| 31 Matières premières et fournitures | 220 000 | |
| 355 Produits finis | 420 000 | |
| 411 Clients (dont PAGUÈRE : 30 000) | 700 000 | |
| 512 Banques | 250 000 | |
| 1521 Provisions pour pensions et obligations similaires | | 120 000 |
| 1523 Provisions pour impôts | | 60 000 |
| 164 Emprunts auprès des établissements de crédit | | 700 000 |
| 401 Fournisseurs | | 450 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 150 000 |
| 44 État et autres collectivités publiques (dont IS de la période) | | 200 000 |
| 4561 Associés – Comptes d'apport en société | | 3 150 000 |
| **Total** | **4 830 000** | **4 830 000** |

Après S1 et S2, le compte 4561 présente un solde créditeur de 472 500 € (3 150 000 – 2 677 500) : la quote-part non rémunérée, soldée en b).

**b) PAGUÈRE : annulation des actions RIBASSOL et boni (1,5 pt)**

**S3.** Les 1 350 actions RIBASSOL sont annulées : la quote-part non rémunérée de l'apport remplace leur valeur comptable (0,5) ; le boni est réparti entre le résultat financier (0,5) et les capitaux propres (0,25), selon l'art. 745-2 [V PCG art. 745-1 et 745-2, F01 § 5.2 et § 9]. Écriture équilibrée (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (15 % × 3 150 000) | 472 500 | |
| 261 Titres de participation (1 350 actions RIBASSOL) | | 405 000 |
| 768 Autres produits financiers (15 % × 430 000) | | 64 500 |
| 1042 Primes de fusion (surplus du boni) | | 3 000 |
| **Total** | **472 500** | **472 500** |

**c) RIBASSOL : transmission du patrimoine, droits des associés et règlement (1 pt)**

**S4 — Transmission du patrimoine (0,5 pt).** RIBASSOL constate sa créance sur PAGUÈRE pour la valeur d'apport, sort ses actifs (valeurs brutes et amortissements) et ses dettes, et constate le résultat de fusion, classé en résultat exceptionnel (annexe 2.6).

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – PAGUÈRE, compte d'apport | 3 150 000 | |
| 2801 Amortissements des frais d'établissement | 20 000 | |
| 2813 Amortissements des constructions | 300 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 700 000 | |
| 164 Emprunts auprès des établissements de crédit | 700 000 | |
| 401 Fournisseurs | 450 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 150 000 | |
| 44 État et autres collectivités publiques | 200 000 | |
| 2012 Frais de premier établissement | | 100 000 |
| 211 Terrains | | 300 000 |
| 2131 Bâtiments | | 1 000 000 |
| 2154 Matériels industriels | | 1 200 000 |
| 31 Matières premières et fournitures | | 220 000 |
| 355 Produits finis | | 380 000 |
| 411 Clients | | 700 000 |
| 512 Banques | | 250 000 |
| 778 Autres produits exceptionnels (résultat de fusion : 3 150 000 – 1 630 000) | | 1 520 000 |
| **Total** | **5 670 000** | **5 670 000** |

**S5 et S6 — Droits des associés et règlement (0,5 pt).** Les capitaux propres, résultat de fusion compris (3 150 000 €), reviennent aux deux associés à proportion de leurs actions. PAGUÈRE remet directement les 6 693 actions et la soulte à RIBASSOL Participations ; ses propres droits sont éteints par l'annulation de ses actions RIBASSOL.

| S5 — Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 900 000 | |
| 1061 Réserve légale | 90 000 | |
| 1068 Autres réserves | 480 000 | |
| 110 Report à nouveau | 30 000 | |
| 120 Résultat de l'exercice (130 000 + 1 520 000) | 1 650 000 | |
| 456 Associés – Opérations sur le capital (RIBASSOL Participations, 85 %) | | 2 677 500 |
| 456 Associés – Opérations sur le capital (PAGUÈRE Glisse, 15 %) | | 472 500 |

| S6 — Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (RIBASSOL Participations : 6 693 × 400 + 300) | 2 677 500 | |
| 456 Associés – Opérations sur le capital (PAGUÈRE Glisse : droits éteints) | 472 500 | |
| 467 Divers comptes débiteurs – PAGUÈRE, compte d'apport | | 3 150 000 |

Tous les comptes de RIBASSOL sont soldés. Les comptes 456, 467 et 778 de l'absorbée relèvent des conventions de l'annexe 2.6 : le PCG ne donne pas d'écriture pour l'absorbée [F01 § 9].

---

### 2.8 Écritures complémentaires chez PAGUÈRE (1,5 pt)

**S7 — Frais de fusion (0,75 pt).**
- Les frais de fusion peuvent être imputés sur la prime de fusion [V PCG art. 212-9, F01 § 7], pour leur montant **net d'impôt**, comme le prévoit l'annexe 2.5 [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7] : 45 000 × 75 % = **33 750 €** (0,25).
- Économie d'impôt de 11 250 €, les frais étant déductibles (0,25). Écriture (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 33 750 | |
| 444 État – Impôts sur les bénéfices | 11 250 | |
| 512 Banques | | 45 000 |

**S8 — Dette réciproque (0,75 pt).**
- PAGUÈRE reçoit dans l'apport la créance de 30 000 € que RIBASSOL détenait sur elle, et doit la dette correspondante. Créancière et débitrice d'une même obligation, elle voit cette obligation **éteinte par confusion** [V C. civ. art. 1349, F01 § 8] (0,5).
- La dette et la créance sont soldées l'une par l'autre, sans effet sur le résultat ni sur la trésorerie (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette envers RIBASSOL) | 30 000 | |
| 411 Clients (créance sur PAGUÈRE reçue de RIBASSOL) | | 30 000 |

Prime de fusion après l'opération : 2 007 900 + 3 000 – 33 750 = **1 977 150 €**.

---

### 2.9 Note à M. PAGUÈRE, président de PAGUÈRE Glisse (1,5 pt)

*Objet : effets de l'absorption de RIBASSOL sur le bilan, le résultat, le pouvoir et la fiscalité de PAGUÈRE.*

- *Capitaux propres juste après l'opération (0,5 pt).*

| Poste (en €) | Avant | Fusion, boni et frais | Après |
|---|---:|---:|---:|
| Capital | 2 400 000 | + 669 300 | 3 069 300 |
| Primes de fusion | – | + 2 007 900 + 3 000 – 33 750 | 1 977 150 |
| Réserve légale | 240 000 | | 240 000 |
| Autres réserves | 3 160 000 | | 3 160 000 |
| Résultat de 2027 (boni financier) | – | + 64 500 | 64 500 |
| **Total** | **5 800 000** | **+ 2 710 950** | **8 510 950** |

  Les capitaux propres augmentent de l'apport rémunéré (2 677 500 €), moins la soulte (300 €) et les frais nets d'impôt (33 750 €), plus le boni (67 500 €).
- *Bilan et résultat (0,5 pt).*
  - À l'actif : un **fonds commercial** de 1 140 000 € (clientèle et savoir-faire de RIBASSOL), le site de Prades à sa valeur réelle ; les titres RIBASSOL (405 000 €) disparaissent. La trésorerie passe de 845 000 € à 1 049 700 € (+ 250 000 – 300 – 45 000).
  - Au passif : une **provision pour impôts** de 60 000 €, les engagements de retraite de RIBASSOL (120 000 €) et ses dettes, dont 700 000 € d'emprunts (2 100 000 € au total).
  - Résultat de 2027 : le **boni** ajoute **64 500 €** au résultat financier, sans impôt (déduction extra-comptable) ; les frais de fusion ne le diminuent pas, puisqu'ils sont imputés sur la prime.
- *Pouvoir (0,25 pt).* PAGUÈRE Participations garde la **majorité** (54,74 %) et le choix du président ; RIBASSOL Participations (21,81 %) et M. DELCROS (23,46 %) sont minoritaires, et ne réunissent pas la majorité à eux deux (45,26 %, soit 13 893 actions sur 30 693).
- *Coût fiscal futur des engagements (0,25 pt).* PAGUÈRE réintégrera 20 000 € par an pendant 20 ans au titre du bâtiment (5 000 € d'impôt par an, 100 000 € au total) et paiera 10 000 € d'impôt en 2027 sur les produits finis ; elle déduira en contrepartie les frais de premier établissement (20 000 € d'impôt en moins) et les indemnités de retraite lors de leur versement (30 000 €). Le coût net, 60 000 €, est celui de la provision pour impôts, reprise en résultat au fil de ces impositions [V PCG art. 744-1, F01 § 3.1, F02 § 4]. S'y ajouteraient, en cas de vente, l'impôt sur la plus-value du terrain (calculée sur 300 000 €) et sur le fonds commercial (valeur fiscale nulle), non provisionnés.

---

### Réponses tolérées
- **2.1** : distinction avec l'apport partiel d'actif fondée sur la seule survie de RIBASSOL, si le candidat indique qui reçoit les actions.
- **2.2** : réintégration sur 15 ans (26 667 € par an) si le candidat cite la règle des 90 % sans l'appliquer : 0,25 sur 0,5 ; engagements énumérés sans distinguer ceux qui sont sans objet.
- **2.3 a** : parité exprimée en nombre décimal (0,875 action PAGUÈRE par action RIBASSOL) ; prime donnée avant soulte (2 008 200 €), si la soulte est ensuite prélevée sur la prime.
- **2.3 b** : plafond vérifié par action RIBASSOL ; autre nombre d'actions compris entre 6 531 et 6 693, avec une soulte calculée et vérifiée, si le candidat justifie son choix ; les questions 2.3 a et 2.6 à 2.9 sont alors corrigées en cohérence avec la rémunération retenue.
- **2.4** : contrôle de PAGUÈRE attribué à M. PAGUÈRE et à sa sœur, si la holding est identifiée comme actionnaire principal.
- **2.5** : présentation directe par l'actif net comptable et les écarts, si chaque élément est justifié ; impôts différés actif et passif présentés séparément, si le solde net est retenu.
- **2.6** : boni décomposé directement (15 % × 430 000 et 15 % × 20 000).
- **2.7 a** : soulte enregistrée dans une écriture séparée (débit 1042 ou 4561) ; dettes fiscales et sociales regroupées sur un compte de la classe 4.
- **2.7 c** : S5 et S6 réunies ; résultat de fusion porté directement aux comptes d'associés, si l'annexe 2.6 est citée.
- **2.8** : frais passés d'abord en 6226 puis portés sur la prime.
- **2.9** : capitaux propres présentés sans le résultat de 2027 (8 446 450 €), si le candidat montre ensuite le boni financier.

### Erreurs fréquentes (rapports du jury)
- `JUR-R05` Difficulté à s'adapter à la détention préalable : 9 000 actions RIBASSOL rémunérées (7 875 actions nouvelles) ; PAGUÈRE inscrite parmi les bénéficiaires d'actions ou de soulte ; titres RIBASSOL laissés à l'actif ; boni porté en totalité en résultat financier, sans la répartition de l'art. 745-2.
- `JUR-R01` Prime de fusion mal calculée : sur la totalité des apports (3 150 000 – 669 300), sans déduire la soulte ou les frais nets, ou frais imputés pour leur montant brut (45 000 €).
- `JUR-F07` Annexes mal exploitées : plafond de la soulte calculé sur le nominal des actions RIBASSOL (10 % × 7 650 × 100 = 76 500 € au lieu de 65 000 € : la base est celle des actions attribuées, pas des actions échangées) ; impôt différé calculé sur le terrain malgré la convention (provision de 110 000 €) ; frais de premier établissement repris dans les apports ; engagements de retraite oubliés ; dette réciproque oubliée ; règle des 90 % ignorée alors que l'annexe 2.4 donne la durée moyenne pondérée.
- `JUR-F04` Absence de contrôle d'équilibre des écritures S2, S3 et S4.
- Erreurs propres à ce cas : valeur comptable retenue parce que PAGUÈRE détient déjà 15 % de RIBASSOL ; boni calculé sur l'actif net comptable (15 % × 1 630 000 – 405 000 = – 160 500 €, un mali) ; boni imposé ; nombre d'actions arrondi à l'unité supérieure (6 694 actions, soulte négative).

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1, L. 236-3 I et II 1°, L. 236-4 | Fusion, soulte limitée à 10 % de la valeur nominale des actions attribuées, dissolution sans liquidation, transmission universelle, absence d'échange des actions détenues par la bénéficiaire, date d'effet | [V] | F01 § 1, § 4 et § 5.1 |
| C. civ. art. 1349 | Extinction de la dette réciproque par confusion | [V] | F01 § 8 |
| PCG art. 710-1, 710-2, 720-1, 740-1 | Champ du titre VII, définitions de la fusion et de l'apport partiel d'actif, inscription des apports, parité sur les valeurs d'échange | [V] p. 81-82 | F01 § 1 |
| PCG art. 741-1, 741-2, 742-1, 743-1 | Contrôle distinct, fusion à l'endroit, valeur réelle | [V] p. 82-84 | F01 § 2 |
| PCG art. 744-1 ; corrigé du sujet zéro (Q 2.4) | Valeur réelle des éléments inscrits ou non, fonds commercial, impôts différés intégrés aux apports, convention pour le terrain conservé | [V] p. 85 ; guide p. imprimée 216 | F01 § 3.1 et § 3.3 |
| PCG art. 745-1, 745-2 | Quote-part non rémunérée, boni en résultat financier pour les résultats accumulés non distribués, en capitaux propres pour le surplus | [V] p. 86 | F01 § 5.1 et § 5.2 |
| Comptes 768 et 1042 pour le boni | Aucun compte de boni dans le PCG | Convention de rédaction (annexe 2.6) | F01 § 5.2 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais de fusion imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| CGI art. 210-0 A (I, 1° a), 210 A-1 (al. 1 et 2) et A-3 ; BOI-IS-FUS-10-20-30 § 210 et 330 | Définition fiscale de la fusion et condition de soulte, exonération des plus-values et du boni, dernier résultat de l'absorbée, engagements | [V] | F02 § 1, § 2, § 2 bis et § 4 |
| BOI-IS-FUS-10-20-40-20 § 30, 100, 110 et 130 ; BOI-IS-FUS-10-50-20 § 1 | Profit sur l'actif circulant, réintégration des plus-values sur biens amortissables et règle des 90 %, cession du bien ; déduction extra-comptable du boni | [V] | F02 § 2, § 2 bis et § 4 |
| Comptes 456, 467 et 778 (absorbée) | Droits des associés, compte d'apport, résultat de fusion | Convention de rédaction (le PCG ne donne pas d'écriture pour l'absorbée) | F01 § 9 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Désignation obligatoire du commissaire aux comptes d'une société civile ; durée ; suppléant | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Expert-comptable et commissaire aux comptes ; cabinet qui établit les comptes | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.3 Bail de l'épouse de l'associé signataire ; franchise de loyer proposée | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative au bilan d'ouverture du premier exercice certifié | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Responsabilité civile et sanctions professionnelles ; menace d'un locataire | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif de la certification ; niveau des loyers | `3.2.a` Notion d'audit | 2 |
| 3.7 Informations auprès du gestionnaire ; limites | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Loyers et créances : risques, assertions, composantes du risque d'audit | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures, procédure analytique sur les loyers, programme de travail | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Dépréciation des loyers impayés ; certification sans réserve avec observation ; rapport | `3.2.e` Portée des opinions | 2 |
| 3.11 Norme volontaire et ESRS ; conseil pour 2027 | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Périmètre de reporting d'un bailleur ; contrôle opérationnel | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectifs, assurance limitée, exclusions de la lettre de mission | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur la consommation d'énergie ; recalculs | `3.4.b` Démarche | 2 |
| 3.15 Avis de conformité assorti d'une réserve motivée | `3.4.c` Portée des avis | 2,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Pourquoi une SCI a dû désigner un commissaire aux comptes (1,5 pt)

**La règle (0,5 pt)** : ESCALDAR n'est pas une société commerciale, mais une **personne morale de droit privé non commerçante ayant une activité économique** (elle loue des ateliers et exploite des ateliers partagés). Ces personnes morales établissent des comptes annuels et **nomment au moins un commissaire aux comptes** lorsqu'elles dépassent deux des trois critères fixés par décret [V L. 612-1 al. 1-2]. Le caractère civil de la société et son faible effectif ne l'en dispensent donc pas.

**Les critères et leur date d'appréciation (0,5 pt)** : les critères s'apprécient **à la fin de l'année civile ou à la clôture de l'exercice** [V R. 612-1 al. 1] :

| Critère (R. 612-1) | Seuil | 2024 | 2025 |
|---|---:|---:|---:|
| Salariés en contrat à durée indéterminée (moyenne des effectifs à la fin de chaque trimestre) | 50 | 8 (non dépassé) | 9 (non dépassé) |
| Chiffre d'affaires hors taxes (produits de l'activité courante) | 3 100 000 € | 2 960 000 € (non dépassé) | **3 420 000 €** (dépassé) |
| Total du bilan (montants nets de l'actif) | 1 550 000 € | 18 100 000 € (dépassé) | **18 600 000 €** (dépassé) |
| Critères dépassés | | 1 sur 3 | **2 sur 3** |

À la clôture de 2024, un seul critère était dépassé : aucune obligation. À la clôture de 2025, deux critères le sont : ESCALDAR devait désigner un commissaire aux comptes, ce qu'a fait l'assemblée des associés qui a statué sur les comptes de 2025 ; le premier exercice certifié est 2026 [S, application]. Le chiffre d'affaires comprend les loyers, les redevances des ateliers partagés et les charges refacturées, qui sont des produits de l'activité courante (annexe 3.1).

**Durée et suppléant (0,5 pt)**
- Mandat de **six exercices** (2026 à 2031) : la limitation à trois exercices ne vise que le commissaire aux comptes désigné « par une société » de manière volontaire ou au titre de L. 821-43 ; une désignation imposée par L. 612-1 n'entre pas dans ces cas [V L. 821-44 al. 1, L. 821-46 ; application : S].
- **Aucun suppléant** : il n'est exigé que si le titulaire est une personne physique ou une société unipersonnelle [V L. 612-1 al. 2, L. 821-40 I al. 3] ; le cabinet MAURANDE est une société à quatre associés. R. 612-1 mentionne encore « un suppléant », mais la loi, plus récente et de rang supérieur, le limite à ces deux cas [V textes ; primauté de la loi : S].

**Réponses tolérées**
- Une réponse qui écrit que l'obligation est née « en 2025 » ou « à la clôture de 2025 » : points complets.
- Une réponse qui ne discute pas la mention du suppléant dans R. 612-1 mais conclut correctement : points complets.

**Erreurs fréquentes**
- Appliquer les seuils des sociétés commerciales (5 000 000 € de bilan, 10 000 000 € de chiffre d'affaires) : ESCALDAR n'est pas une SA, une SAS, une SARL ni une SNC (`JUR-A05`).
- Compter tous les salariés, ou ne retenir que les loyers dans le chiffre d'affaires (`JUR-A06`).
- Écrire que la désignation est facultative parce que la société est civile (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 612-1, R. 612-1 | Personnes morales non commerçantes ; critères, date d'appréciation | [V] (relus le 14/12/2026) | F09 § 14, § 25 |
| C. com. L. 821-40 I, L. 821-44, L. 821-46 | Suppléant ; durée du mandat | [V] ; application à une société civile : [S] | F09 § 14, § 25 |

### 3.2 Expert-comptable et commissaire aux comptes (1,5 pt)

**Comparaison des cadres d'exercice (0,75 pt)**

| | Expert-comptable | Commissaire aux comptes |
|---|---|---|
| Missions | Missions **contractuelles** : tenir, centraliser, arrêter et réviser les comptabilités, établir les comptes, conseiller [V ord. 1945 art. 2] ; lettre de mission [V décret 2012-432 art. 151] | Mission **légale** de certification des comptes (et des informations en matière de durabilité) ; prestations hors mission [V L. 821-2, L. 821-53] |
| Accès et inscription | Diplôme d'expertise comptable ; inscription au **tableau de l'ordre** [V ord. art. 3] | Stage, certificat d'aptitude ou diplôme d'expertise comptable ; inscription sur la **liste tenue par la H2A** ; serment [V L. 821-13, L. 821-14, L. 821-23] |
| Instances | Conseil national et conseils régionaux de l'**ordre** [V ord. art. 1, 28, 33] | **H2A** (inscription, normes, contrôles, sanctions), CNCC et compagnies régionales [V L. 820-1, L. 821-12] |
| Normes | Normes professionnelles de l'ordre (présentation, examen limité) [S] | **NEP** adoptées par la H2A et homologuées ; code de déontologie [V L. 820-1 I, L. 821-36] |
| Indépendance | Indépendance d'esprit, absence de conflit d'intérêts [V décret art. 145-146] | Condition légale de la mission, en réalité et en apparence [V code de déontologie art. 5] |

**Réponse à M. TRÉMOSA (0,75 pt)**
- Le cabinet comptable n'est pas inscrit sur la liste de la H2A : il **ne peut pas** être désigné commissaire aux comptes [V L. 821-13 I]. Un expert-comptable ne peut exercer cette fonction que dans les conditions du livre VIII du Code de commerce [V ord. art. 22 ; F09 § 34].
- L'associé inscrit pourrait, en principe, être désigné à titre personnel. Mais il appartient à la société qui **tient la comptabilité et établit les comptes** d'ESCALDAR : il certifierait des comptes produits par sa propre structure. C'est un **risque d'autorévision** (porter une appréciation sur des éléments résultant de prestations fournies par « la société à laquelle il appartient ») [V code de déontologie art. 5 II] ; hors entité d'intérêt public, le commissaire aux comptes ne peut accepter la certification en cas de risque d'autorévision sans sauvegarde appropriée [V L. 821-28 IV]. La tenue de la comptabilité de l'entité certifiée n'admet aucune sauvegarde [S, F10 § 21].
- Une telle désignation n'aurait été possible que si le cabinet comptable avait cessé, avant le premier exercice certifié, de tenir la comptabilité et d'établir les comptes d'ESCALDAR [S, F09 § 27]. « Payer un seul cabinet » est donc incompatible avec la séparation entre celui qui établit les comptes et celui qui les certifie ; les deux missions sont différentes, et non redondantes.

**Réponses tolérées**
- Une réponse qui ne distingue pas le cabinet comptable de son associé inscrit, mais qui conclut à l'impossibilité par l'autorévision : 0,5 pt sur 0,75.

**Erreurs fréquentes**
- Confondre l'indépendance de l'expert-comptable et celle du commissaire aux comptes (`JUR-A03`).
- Écrire que l'expert-comptable inscrit au tableau peut certifier les comptes de ses clients (`JUR-A01`).
- Décrire les formalités d'inscription (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Ord. n° 45-2138 art. 2, 3, 22 ; décret n° 2012-432 art. 145-146, 151 | Expert-comptable : missions, inscription, indépendance | [V] | F09 § 1, § 2, § 34 |
| C. com. L. 820-1, L. 821-12 à L. 821-14, L. 821-23, L. 821-28 IV ; code de déontologie art. 5 II | Commissaire aux comptes ; autorévision | [V] ; tenue de la comptabilité sans sauvegarde possible : [S] | F09 § 3, F10 § 12, § 21 |

### 3.3 Le bail de Mme PUJOLAS (1,5 pt)

**Le bail en cours (0,5 pt)**
- M. PUJOLAS signe les rapports et siège au comité de direction : il peut influer sur les opinions, il est **membre de la direction** du cabinet au sens du code [V code de déontologie art. 31]. Son épouse est une personne qui lui est **étroitement liée** [V L. 821-31 II, renvoi au règlement (UE) n° 596/2014 ; qualification du conjoint : S].
- Un bail crée une relation d'affaires entre ESCALDAR et Mme PUJOLAS. Il n'est un **lien professionnel incompatible** que s'il n'est pas « une opération courante conclue à des conditions habituelles de marché » [V code de déontologie art. 34 I-II]. Or louer des ateliers est l'activité courante d'ESCALDAR, le bail type est celui de tous les locataires et le loyer (112 €/m²) est dans la fourchette des ateliers comparables (104 à 118 €/m²) : **pas d'incompatibilité** [S, application].
- Il demeure une **situation à risque** : le signataire contrôle les loyers et les créances sur les locataires, dont ceux de son épouse ; un tiers objectif, raisonnable et informé pourrait douter de son impartialité (intérêt personnel d'un proche) [V code de déontologie art. 5 I-II ; A. 821-55 § 03, 11, 19 ; qualification de « menace d'intérêt personnel » : S].

**Les mesures (0,5 pt)** : cette analyse aurait dû être menée et documentée avant l'acceptation de la mission [V A. 821-55 § 15, § 41-43] ; le cabinet la mène sans attendre et recherche des **mesures de sauvegarde** suffisantes et préservant l'indépendance aux yeux du tiers [V A. 821-55 § 27-29] :
- documenter que le bail a été conclu aux conditions du marché (bail type, loyer dans la fourchette, indexation commune, paiements à jour) ;
- confier le contrôle du bail, des factures et de la créance de Mme PUJOLAS à un autre membre de l'équipe, et faire revoir ces travaux par un associé qui ne participe pas à la mission ;
- suivre la situation : tout changement (impayé, remise, litige) impose de reprendre l'analyse [V A. 821-55 § 31-33 ; code de déontologie art. 35] ;
- un **changement de signataire** n'est pas exigé dans la situation actuelle ; il reste une sauvegarde possible si le cabinet juge les autres insuffisantes [S].

**La franchise proposée (0,5 pt)**
- Trois mois de loyer gratuits, réservés à Mme PUJOLAS « compte tenu des bonnes relations avec [son] mari », sont une **faveur** de l'entité certifiée, que les personnes étroitement liées aux membres de l'équipe ne peuvent accepter [V code de déontologie art. 14 ; L. 821-31 II]. La relation d'affaires cesserait d'être conclue aux conditions du marché : elle deviendrait un **lien professionnel incompatible** avec la mission, puisqu'il lierait l'entité à une personne étroitement liée à un membre de la direction du cabinet [V code de déontologie art. 34 II].
- Le cabinet demande donc à M. PUJOLAS que son épouse **refuse par écrit**, rappelle à M. TRÉMOSA que l'opinion ne dépend d'aucune relation, et documente les faits, l'analyse et les échanges [V A. 821-55 § 41-43]. Si la franchise était acceptée, le cabinet devrait en tirer sans délai les conséquences [V code de déontologie art. 35] : le seul changement de signataire ne suffirait pas, M. PUJOLAS restant membre de la direction ; à défaut de renonciation, le cabinet ne pourrait poursuivre la mission [V code de déontologie art. 5 III ; application : S].

**Réponses tolérées**
- Une réponse qui retient d'emblée le changement de signataire comme mesure de sauvegarde, en le justifiant : points complets pour les mesures.
- Une réponse qui qualifie la situation de « familiarité » ou de « lien personnel » au lieu d'intérêt personnel, si l'analyse des conditions du marché est conduite : 0,25 pt de moins.

**Erreurs fréquentes**
- Conclure à l'incompatibilité du seul fait du bail, sans examiner les conditions du marché (`JUR-A05`).
- Confondre le lien personnel de l'art. 32, qui suppose une fonction sensible dans l'entité, avec la relation d'affaires d'un proche (`JUR-A01`).
- Ne rien dire de la franchise proposée (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 5, 14, 31, 34, 35 ; C. com. L. 821-31 II | Indépendance ; faveurs ; membres de la direction ; liens professionnels ; survenance | [V] (`DSC-578/annexe81.txt`, relu le 14/12/2026) ; conjoint, personne étroitement liée : [S] | F10 § 13 à § 15, § 25, § 33 |
| A. 821-55 § 03, 11, 19, 27-33, 41-43 | Tiers objectif ; sauvegardes ; changements ; documentation | [V] | F10 § 12 |

### 3.4 La norme relative au bilan d'ouverture (2 pts)

**Identification et ce que le cabinet vérifie (0,5 pt)** : l'extrait est celui de la **NEP relative au contrôle du bilan d'ouverture du premier exercice certifié par le commissaire aux comptes** [V A. 821-87]. 2026 est la première année du mandat : le cabinet vérifie que le bilan au 31/12/2025, repris à l'ouverture, ne contient pas d'**anomalies significatives** susceptibles d'avoir une incidence sur les comptes de 2026 (§ 01, § 04, 1er tiret), et que la **présentation** et les **méthodes** n'ont pas été modifiées (§ 04, 2e tiret). Les comptes de 2025 n'ont pas été certifiés : il n'y a ni dossier de prédécesseur ni présomption de régularité ; le cabinet met en œuvre les procédures des § 09 à 11, en tenant compte du risque d'anomalies significatives (§ 05).

**Créances et dépôts de garantie à l'ouverture (0,75 pt)**
- **Créances sur les locataires** (231 000 €, dépréciées de 52 000 €) : les procédures de 2026 suffisent pour l'essentiel (§ 10). Le cabinet rapproche le détail des créances au 31/12/2025 de l'état du gestionnaire et des relevés du compte de gestion : 179 000 € ont été **encaissés en 2026**, ce qui confirme leur existence et leur valeur ; le solde de 52 000 € (menuiserie 40 000 €, ferronnerie 12 000 €) correspond à des locataires défaillants en 2026 et est entièrement déprécié à l'ouverture. Il vérifie aussi que les loyers du premier trimestre de 2026, facturés en décembre 2025 à terme à échoir, ont été portés en produits constatés d'avance au 31/12/2025 (séparation des exercices, avec incidence sur les loyers de 2026).
- **Dépôts de garantie** (772 000 €) : procédures complémentaires (§ 11) : examen des **baux** (clause de trois mois de loyer) et de l'état des dépôts par locataire, rapprochement avec le passif, examen des entrées et sorties de 2026 (dépôts reçus, restitués ou conservés, comme celui de la menuiserie), confirmation par le gestionnaire, qui les encaisse. Ordre de grandeur : trois mois des loyers de 2025 représentent 765 000 €, cohérent avec 772 000 €.
- Les autres soldes significatifs (constructions, emprunts) relèvent aussi de l'examen des contrats et documents (actes, tableaux d'amortissement, contrats de prêt) (§ 11).

**Le changement de méthode (0,25 pt)** : le passage des provisions pour gros entretien aux composants est un changement comptable qui modifie les méthodes d'un exercice à l'autre ; le cabinet applique la norme relative aux changements comptables (§ 04, 2e tiret) : justification par une meilleure information, effet calculé rétrospectivement (+ 186 000 € en report à nouveau, la provision de 420 000 € disparaissant à l'ouverture), information comparative et description dans l'annexe [V NEP changements comptables § 04-05 ; PCG art. 122-2, 122-3]. Le cabinet a vérifié ces éléments (annexe 3.3).

**Conséquences sur le rapport (0,5 pt)**
- Procédures impossibles a posteriori sur un solde d'ouverture : appréciation de l'incidence sur l'opinion (§ 12) ; anomalie significative issue de 2025 : information des cogérants (§ 13) et, si elle n'est pas traitée, incidence sur l'opinion (§ 14). Ici, aucune anomalie n'est relevée.
- Les comptes de 2025 n'ayant pas été certifiés, le cabinet le **mentionne dans son rapport** (§ 15). La partie « introduction » n'existant plus, la mention figure dans la partie « Opinion » ou « Fondement de l'opinion » [S, pratique].

**Réponses tolérées**
- Toute formulation qui identifie la norme par son objet (premier exercice certifié, bilan d'ouverture, soldes d'ouverture) : points complets.
- Des procédures sur les dépôts de garantie fondées sur une demande de confirmation des locataires plutôt que du gestionnaire : points complets.

**Erreurs fréquentes**
- Demander le dossier d'un prédécesseur alors qu'il n'y en a pas (`JUR-A06`).
- Proposer l'observation d'un inventaire physique, procédure propre aux stocks, sans rapport avec une société sans stocks (`JUR-A05`).
- Citer un numéro de norme au lieu d'en appliquer le contenu (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| A. 821-87 (NEP bilan d'ouverture) § 01, 04, 05, 09 à 15 | Objet ; procédures ; conclusions ; mention dans le rapport | [V] (relu le 14/12/2026) ; place de la mention : [S] | F11 § 15.1 |
| A. 821-86 (NEP changements comptables) § 04-05 ; PCG art. 122-2, 122-3, 213-20, 214-10 | Changement de méthode ; gros entretien | [V] | F11 § 34, § 37 |

### 3.5 Responsabilité civile et sanctions professionnelles (1,5 pt)

**Distinction (0,75 pt)**
- **Responsabilité civile** : le commissaire aux comptes est responsable, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de sa profession [V L. 821-37 al. 1]. Elle suppose une **faute** (manquement aux normes, défaut de diligence), un **préjudice** et un **lien de causalité** entre les deux ; elle ouvre droit à des dommages-intérêts [S, droit commun]. Le commissaire aux comptes n'est pas garant de l'absence de toute anomalie : il fournit une assurance raisonnable sur les comptes pris dans leur ensemble [S, déduction de NEP principes § 08-09].
- **Sanctions professionnelles prononcées par la H2A** : elles répriment un manquement aux conditions légales d'exercice, une négligence grave ou un fait contraire à la probité ou à l'honneur (avertissement, blâme, interdiction temporaire, radiation, sanction pécuniaire) [V L. 821-70 I, L. 821-71]. Elles protègent la profession et l'intérêt général ; elles **n'indemnisent pas** la victime.
- **En une phrase**, la responsabilité pénale suppose une infraction prévue par la loi, par exemple la confirmation d'informations mensongères sur la situation de l'entité (cinq ans d'emprisonnement et 75 000 € d'amende) [V L. 821-9] ; rien de tel n'est allégué ici.

**Application à M. FONTVIEILLE (0,75 pt)**
- **Faute** : aucune n'est établie. Le différend porte sur la clé de répartition des charges prévue par les baux, entre un locataire et ESCALDAR ; le commissaire aux comptes ne fixe pas les charges et ne tranche pas les litiges de l'entité ; il vérifie que les comptes pris dans leur ensemble ne comportent pas d'anomalie significative. Le montant contesté (3 400 €) est très inférieur au seuil de signification (95 000 €).
- **Préjudice et lien de causalité** : le trop-payé éventuel vient de la facturation d'ESCALDAR, établie avant toute certification ; M. FONTVIEILLE n'a pris aucune décision au vu des comptes certifiés. Le lien entre une éventuelle faute du cabinet et ce préjudice fait défaut : la menace est **sans fondement** en l'état [S, application].
- M. FONTVIEILLE peut agir contre ESCALDAR, au titre de son bail ; il peut aussi signaler à la H2A un manquement du cabinet, sans obtenir ainsi d'indemnisation. Le cabinet n'a pas à lui répondre sur le fond : il est tenu au **secret professionnel** envers lui [S, F10 § 7]. Il reste attentif, dans son audit, au traitement des charges refacturées (215 000 €) et à l'éventuel litige.

**Réponses tolérées**
- Une réponse qui fonde la responsabilité civile envers le locataire sur la responsabilité délictuelle de droit commun, en retenant les trois conditions : points complets.

**Erreurs fréquentes**
- Confondre sanction professionnelle et réparation du dommage (`JUR-A01`).
- Affirmer que le commissaire aux comptes garantit l'exactitude de chaque facture (`JUR-A05`).
- Décrire la procédure de mise en cause, hors sujet (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37 al. 1 | Responsabilité civile envers l'entité et les tiers | [V] (relu le 14/12/2026) ; conditions : [S] | F09 § 7.1 |
| C. com. L. 821-70 I, L. 821-71, L. 821-9 | Sanctions professionnelles ; responsabilité pénale | [V] | F09 § 7.2, § 7.3 |

### 3.6 L'objectif de la certification et le niveau des loyers (2 pts)

**Objectif (0,75 pt)** : le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat de l'exercice, de la situation financière et du patrimoine de l'entité [V L. 821-53 al. 1]. Il formule une **opinion** à l'issue d'un audit des comptes [V NEP principes § 01]. Régularité : conformité aux règles comptables ; sincérité : application de bonne foi de ces règles ; image fidèle : objectif qui commande les deux autres [S].

**Niveau d'assurance (0,5 pt)** : l'audit procure une **assurance raisonnable**, élevée mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives ; ses limites tiennent aux sondages, aux procédures de l'entité et à des éléments qui conduisent davantage à des présomptions qu'à des certitudes [V NEP principes § 08-09].

**Limites et réponse aux cogérants (0,75 pt)**
- La mission s'exerce **à l'exclusion de toute immixtion dans la gestion** [V L. 821-54 I] et ne consiste pas à garantir la viabilité ou la **qualité de la gestion** [V L. 821-55]. Fixer le niveau des loyers est une décision de gestion des cogérants : le cabinet ne dira pas si les loyers sont « trop bas » et ne recommandera pas de les augmenter.
- Ce que le cabinet vérifie, c'est que les loyers **facturés selon les baux** sont tous comptabilisés, correctement calculés (indexation) et rattachés au bon exercice, et que les créances sont correctement évaluées (questions 3.8 à 3.10). Il compare les loyers à des données d'attente (procédure analytique) pour corroborer leur montant, non pour juger leur niveau.
- Une étude du marché locatif relève d'une autre prestation, que le cabinet ne pourrait pas réaliser sans risque d'immixtion et d'autorévision s'il devait ensuite certifier des comptes qui en découlent [S].

**Réponses tolérées**
- Une réponse qui distingue l'audit de la mission de présentation des comptes du cabinet comptable, en plus des attendus : pas de point supplémentaire, mais pas de pénalité.

**Erreurs fréquentes**
- Présenter la certification comme une garantie de la bonne gestion ou de la rentabilité (`JUR-A01`).
- Parler d'assurance « absolue » ou « totale » (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55 | Objectif ; non-immixtion ; gestion | [V] (relus le 14/12/2026) | F09 § 6, F11 § 1.1 |
| NEP principes § 01, 08-09 | Opinion ; assurance raisonnable ; limites | [V] | F11 § 1.1 |

### 3.7 Les informations auprès du gestionnaire (1,5 pt)

**Les moyens d'action et leurs limites (0,75 pt)**
- **Auprès de l'entité** : à toute époque, toutes vérifications et contrôles ; communication **sur place** de toutes les pièces utiles (contrats, livres, documents comptables, registres) [V L. 821-60]. Les copies des baux détenues par ESCALDAR et les relevés de gestion mensuels sont donc communicables.
- **Auprès des tiers** : le commissaire aux comptes peut recueillir **toutes informations utiles** auprès des tiers qui ont accompli des opérations **pour le compte** de l'entité ; ce droit ne s'étend pas à la communication des **pièces, contrats et documents** qu'ils détiennent, sauf autorisation par une **décision de justice** [V L. 821-61 al. 2]. Le **secret professionnel** ne peut lui être opposé, sauf par les auxiliaires de justice [V L. 821-61 al. 3].

**Appréciation de la réponse (0,5 pt)**
- Le gestionnaire, mandataire qui facture, encaisse et relance pour le compte d'ESCALDAR, est bien un tiers ayant accompli des opérations pour son compte. Il **doit répondre aux questions** du cabinet (relances, procédures, soldes) ; il n'est pas auxiliaire de justice et ne peut opposer aucun secret professionnel. Son refus de répondre n'est pas fondé.
- En revanche, il peut refuser de remettre lui-même ses pièces (accès au logiciel, originaux des baux, état des dépôts) : le cabinet ne peut les exiger de lui sans décision de justice.

**Comment obtenir les éléments (0,25 pt)** : le cabinet demande aux cogérants, mandants, d'obtenir de leur mandataire les documents et les états qui leur appartiennent (copies des baux antérieurs à 2022, état locatif, état des dépôts) et de l'autoriser par écrit à répondre ; il adresse au gestionnaire une **demande de confirmation** maîtrisée par lui (solde du compte de gestion, dépôts) : c'est ce qui a été fait le 15/02/2027 (annexe 3.5). À défaut d'éléments suffisants, il en tirerait les conséquences sur son opinion (limitation).

**Réponses tolérées**
- Une réponse qui mentionne l'autorisation du président du tribunal de commerce sans la développer : points complets.

**Erreurs fréquentes**
- Écrire que le cabinet peut exiger toutes les pièces du gestionnaire comme de l'entité (`JUR-A01`).
- Admettre le secret professionnel du gestionnaire (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61 al. 2-3 ; D. 821-175 | Investigations ; tiers ; secret | [V] (L. 821-60 et L. 821-61 relus le 14/12/2026) ; application au gestionnaire : [S] | F11 § 2, § 23.2, § 30.2 |

### 3.8 Risques et assertions sur les loyers et les créances (2 pts)

**Principaux risques d'anomalies significatives (1 pt)**

| Risque | Facteurs dans le cas | Assertions |
|---|---|---|
| Loyers non facturés ou facturés en retard | Entrées et sorties gérées par le gestionnaire ; un ferronnier facturé avec trois mois de retard ; vacance d'ateliers en hiver | Exhaustivité |
| Indexation mal calculée ou non appliquée | Calcul confié au gestionnaire, non vérifié par les cogérants | Mesure (exactitude) |
| Loyers d'avance pris en produits de 2026 | Facturation trimestrielle à terme à échoir (812 000 € facturés le 20/12/2026 pour 2027) | Séparation des exercices |
| Créances surévaluées | Trois locataires en difficulté (liquidation, redressement, cessation) ; dépréciation établie selon les indications du gestionnaire | Évaluation, existence |
| Dépôts de garantie mal suivis | Encaissés par le gestionnaire ; restitutions et retenues lors des sorties | Exhaustivité, droits et obligations |

**Composantes du risque d'audit (1 pt)**
- **Risque inhérent** : élevé sur l'évaluation des créances (estimation, procédures collectives) et sur la séparation des exercices (terme à échoir) ; modéré sur l'exhaustivité et la mesure des loyers (opérations répétitives, mais nombreux baux et indexation annuelle) [V NEP risques § 02 ; application : S].
- **Risque lié au contrôle** : élevé. Les procédures de l'entité sont confiées au gestionnaire et au cabinet comptable ; les cogérants ne rapprochent pas l'état locatif des baux, ne vérifient ni l'indexation ni les relances ; un retard de facturation est survenu. Le cabinet ne s'appuiera pas sur ces procédures : le risque d'anomalies significatives au niveau des assertions correspond alors au risque inhérent [V NEP risques § 02, § 41].
- **Risque de non-détection** : il doit être **faible** pour ramener le risque d'audit à un niveau acceptable ; le cabinet étend ses procédures de substance (tests de détail sur les baux, procédure analytique, confirmations, examen des encaissements postérieurs) [V NEP principes § 10-13].

**Réponses tolérées**
- La réalité des loyers retenue comme assertion pertinente, si elle est justifiée (risque de facturation d'un atelier vacant) : acceptée.

**Erreurs fréquentes**
- Vocabulaire approximatif : confondre risque inhérent et risque lié au contrôle (`JUR-A01`).
- Citer les assertions sans les relier aux faits du cas (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 37-41 ; NEP éléments probants § 9 | Composantes du risque ; assertions | [V] | F11 § 4.1, § 4.3 |

### 3.9 Procédures, procédure analytique et programme de travail (2,5 pts)

**Procédures et objectifs (0,75 pt)**
- Rapprocher l'état locatif des baux et de la facturation (surfaces, loyers, dates d'entrée et de sortie) : exhaustivité et mesure ; vérifier par sondage les entrées et sorties de 2026.
- Recalculer l'indexation sur un échantillon de baux (+ 3,5 % au 01/01/2026) : mesure.
- Examiner la facturation de décembre 2026 et le compte de produits constatés d'avance : séparation des exercices.
- Rapprocher les relevés de gestion du compte de gestion et de la comptabilité ; confirmer le solde auprès du gestionnaire : existence, exhaustivité.
- Analyser la balance âgée des créances, les encaissements de 2027, les jugements d'ouverture et les garanties (dépôts, caution) ; apprécier les montants recouvrables : évaluation [V NEP estimations ; F11 § 17].
- Rapprocher les dépôts de garantie des baux et des mouvements de 2026 : exhaustivité.
- **Procédure analytique de substance** sur les loyers des ateliers : exhaustivité, mesure (ci-dessous).

**Procédure analytique (1 pt)**

| Élément | Calcul | Montant |
|---|---|---:|
| Surface occupée moyenne | 30 400 m² × 95 % | 28 880 m² |
| Loyer annuel indexé par m² | 108 € × 1,035 | 111,78 € |
| **Attente des loyers des ateliers de 2026** | 28 880 × 111,78 | **3 228 206** |
| Loyers comptabilisés | | 3 180 000 |
| **Écart** | 3 180 000 – 3 228 206 | **– 48 206** |
| Écart en % de l'attente | – 48 206 / 3 228 206 | – 1,5 % |
| **Rapport à l'écart acceptable** | 48 206 / 60 000 | **0,80** |

Conclusion : l'écart, inférieur à l'écart acceptable de 60 000 €, est **acceptable** ; la procédure corrobore le montant des loyers [V NEP procédures analytiques § 05]. Il équivaut à environ 431 m² non loués (1,4 point d'occupation) et s'explique par la vacance des deux ateliers du bâtiment C ; un écart supérieur à 60 000 € aurait exigé des procédures pour l'élucider [V même norme § 09]. La procédure est d'autant plus probante que ses données (loyer de 2025, occupation) ont été rapprochées des baux et des états locatifs [S, NEP éléments probants § 6].

**Programme de travail du cycle (0,75 pt)**

| Objectif | Procédure | Assertions | Heures indicatives |
|---|---|---|---:|
| Loyers complets et exacts | Rapprochement état locatif – baux – facturation ; entrées et sorties | Exhaustivité, mesure | 6 |
| Indexation | Recalcul sur un échantillon de baux | Mesure | 3 |
| Montant global | Procédure analytique de substance | Exhaustivité, mesure | 2 |
| Rattachement | Facturation de décembre ; produits constatés d'avance | Séparation des exercices | 3 |
| Créances | Balance âgée ; encaissements postérieurs ; procédures collectives ; garanties | Évaluation, existence | 5 |
| Gestionnaire | Confirmation du compte de gestion et des dépôts ; questions sur les relances | Existence, exhaustivité | 2 |
| Synthèse | Récapitulation des anomalies ; conclusion du cycle | — | 2 |

Le programme définit la nature et l'étendue des diligences et les heures affectées [V NEP planification § 11]. Les heures sont indicatives : toute répartition cohérente est acceptée.

**Réponses tolérées**
- Une attente calculée par mois (28 880 m² × 9 € × 1,035 × 12) : même résultat, points complets.
- Une attente calculée sur la surface totale, puis corrigée de la vacance : points complets si le résultat est juste.

**Erreurs fréquentes**
- Calculer l'attente sans l'indexation (3 119 040 €) ou sans le taux d'occupation (3 398 112 €) (`JUR-F02`).
- Conclure sans comparer l'écart à l'écart acceptable (`JUR-A06`).
- Lister des procédures sans objectif ni assertion (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 03-05, § 07, § 09 | Attente ; écart acceptable ; élucidation | [V] | F11 § 18.1, § 43 |
| NEP planification § 10-11 ; NEP estimations | Programme de travail ; estimation des dépréciations | [V] | F11 § 17, § 39 |

### 3.10 Anomalie, écriture et opinion (2 pts)

**Anomalie et écriture (0,75 pt)**

| Locataire | Créance | Recouvrable | Dépréciation nécessaire | Comptabilisée | Complément |
|---|---:|---:|---:|---:|---:|
| Menuiserie A-02 | 88 000 | 12 000 | 76 000 | 60 000 | 16 000 |
| Ferronnerie C-05 | 70 000 | 28 000 | 42 000 | 30 000 | 12 000 |
| Vitrail B-21 | 56 000 | 24 000 | 32 000 | 0 | 32 000 |
| **Total** | **214 000** | **64 000** | **150 000** | **90 000** | **60 000** |

La valeur nette des créances est ramenée à leur valeur actuelle par une dépréciation [V PCG art. 214-25 ; 1214-49].

Écriture X1 au 31/12/2026 :

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68174 | Dotations aux dépréciations des actifs circulants – Créances | 60 000 | |
| 491 | Dépréciations des comptes de clients | | 60 000 |
| | *Complément de dépréciation des loyers impayés* | | |

Caractère significatif : 60 000 / 95 000 = **0,63 fois** le seuil de signification ; l'anomalie, sous le seuil, n'est pas significative à elle seule, et aucune autre anomalie n'est relevée [V NEP anomalies]. Les cogérants la corrigent.

**Opinion (0,75 pt)**
- Après correction, aucune anomalie ne subsiste ; le cabinet a obtenu les éléments suffisants et appropriés, y compris sur le bilan d'ouverture (question 3.4) et auprès du gestionnaire (confirmation obtenue) : **certification sans réserve** [V NEP rapport § 08].
- **Observation** : le changement de méthode (gros entretien comptabilisé en composants), correctement traduit et décrit dans la note 2 de l'annexe, appelle une observation, qui attire l'attention du lecteur sur cette information sans remettre en cause l'opinion [V NEP changements comptables § 07 ; NEP rapport § 07 ; C. com. L. 123-17].
- **Ni réserve ni refus** : une réserve pour désaccord suppose une anomalie significative non corrigée, une réserve pour limitation une impossibilité de mettre en œuvre des procédures nécessaires ; le refus, des anomalies significatives non corrigées aux incidences non circonscrites. Aucune de ces situations n'existe, et l'observation n'est pas une réserve [V NEP rapport § 07, § 09-13]. Même non corrigée, l'anomalie de 60 000 € n'aurait pas justifié de réserve.

**Parties du rapport (0,5 pt)** : titre et destinataire (assemblée des associés) ; **Opinion** ; **Fondement de l'opinion** (référentiel d'audit, indépendance) ; **Observation** (partie distincte, placée avant la justification des appréciations) ; **Justification des appréciations** (par exemple la dépréciation des créances et le changement de méthode) ; vérifications du rapport de gestion et des documents adressés aux associés ; responsabilités de la direction ; responsabilités du commissaire aux comptes ; date et signature [V NEP rapport § 07, § 18 ; R. 821-180]. La **mention que les comptes de 2025 n'ont pas été certifiés** figure dans la partie « Opinion » ou « Fondement de l'opinion », la partie « introduction » n'existant plus [V NEP bilan d'ouverture § 15 ; place : S].

**Réponses tolérées**
- Écriture passée en 6817 sans subdivision : acceptée.
- Mention des comptes de 2025 placée dans le fondement de l'opinion ou à la fin de l'opinion : points complets dans les deux cas.

**Erreurs fréquentes**
- Confondre observation et réserve (`JUR-A02`).
- Opinion annoncée sans motifs ni structure du rapport (`JUR-A02`).
- Écriture déséquilibrée ou sans libellé (`JUR-F03`, `JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 07-13, § 18 ; R. 821-180 ; C. com. L. 123-17 | Opinions ; observation ; structure | [V] | F11 § 8, § 12.2 |
| NEP changements comptables § 07 ; NEP bilan d'ouverture § 15 | Observation obligatoire ; mention des comptes non certifiés | [V] ; place de la mention : [S] | F11 § 15.1, § 34 |
| PCG art. 214-25, 1214-49 ; liste des comptes (68174, 491, 416) | Dépréciation des créances | [V] | F11 § 17.2 |

---

### Partie B – Durabilité (12 points)

### 3.11 Norme volontaire ou ESRS pour 2027 (2,5 pts)

**Les deux référentiels (1,5 pt)**

| | ESRS | Norme volontaire (VSME) |
|---|---|---|
| Acteurs | Projets préparés par l'**EFRAG**, conseiller technique ; normes adoptées par la **Commission européenne** par actes délégués [V règl. 2026/1563, consid. 3] | Élaborée sur la base des travaux de l'EFRAG (recommandation (UE) 2025/1710) ; adoptée par le règlement délégué (UE) **2026/1560** [V] ; sigle VSME de l'EFRAG [S] |
| Objet | Information des entreprises soumises (et des entreprises volontaires) sur leurs impacts, risques et opportunités, selon la **double matérialité** [V ESRS 1 (2026)] | Aider les entreprises **non soumises** (au plus 1 000 salariés) à répondre aux demandes de données des banques, des investisseurs et des entreprises clientes, et à mieux gérer leurs questions de durabilité ; pas d'analyse de double matérialité [V norme volontaire, annexe I § 1-4 ; F12 § 29] |
| Architecture | Normes transversales (ESRS 1, ESRS 2) et normes thématiques (environnement, social, gouvernance) [V] | **Module de base** (B1 à B11 : base de préparation, pratiques, énergie et émissions, eau, déchets, personnel…), exigence minimale ; **module complet** (C1 à C9), points de données susceptibles d'être demandés par les banques, les investisseurs et les clients [V annexe I § 6-7] |
| Destinataires | Investisseurs, **prêteurs et autres créanciers**, partenaires commerciaux, partenaires sociaux, société civile [V ESRS 1 (2026) § 4] | Banques, investisseurs, entreprises clientes ; les établissements de crédit sont encouragés à limiter leurs demandes à cette norme [V règl. 2026/1560 consid. 5] |
| Vérification | Non imposée à une entreprise volontaire ; contractuelle si elle est demandée | Aucun avis d'assurance n'est exigé [V consid. 5] |

**Conseil pour 2027 (1 pt)**
- La **banque**, utilisatrice principale, déclare que la norme volontaire et ses deux modules lui suffisent ; l'**association des locataires** demande la consommation d'énergie des parties communes et des ateliers partagés. Ces besoins sont couverts par la norme volontaire (module de base, rubrique B3 sur l'énergie, et module complet), sans la charge d'une analyse de double matérialité et de toutes les exigences des ESRS, disproportionnée pour une entité de 9 salariés [S, application].
- Point d'attention : avec **9 salariés**, la publication de la consommation totale d'énergie (B3) est **volontaire** pour ESCALDAR (« entreprises de 10 salariés ou moins ») [V annexe I § 8, § 32]. ESCALDAR doit donc **choisir de la publier**, puisque c'est l'information que ses deux destinataires attendent, avec une ventilation entre parties communes et ateliers partagés, qu'elle peut présenter comme information supplémentaire [V annexe I § 12-13 ; S].
- Conseil : retenir la **norme volontaire (module de base et module complet)** pour 2027, déclarer l'option retenue dans la base de préparation (B1) [V annexe I § 27], expliquer le changement de référentiel par rapport à 2026 et, si la banque le souhaite, maintenir une vérification contractuelle par le cabinet. Les ESRS ne s'imposeraient que si la banque ou un autre utilisateur les exigeait.

**Réponses tolérées**
- Un conseil de conserver les ESRS en 2027, justifié par la comparabilité avec 2026 et l'investissement déjà fait, si la candidate ou le candidat présente correctement les deux référentiels et la demande de la banque : 0,5 pt sur 1 pour le conseil.

**Erreurs fréquentes**
- Présenter la norme volontaire comme une obligation légale pour les PME (`JUR-A01`).
- Ignorer la mention propre aux entreprises de 10 salariés ou moins (`JUR-A05`).
- Développer le champ d'application de la publication obligatoire, hors sujet (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. délégué (UE) 2026/1560, consid. 5, annexe I § 1-4, 6-8, 12-13, 27, 32 | Norme volontaire : objet, modules, B3, information supplémentaire | [V] (B3 et § 8 relus le 14/12/2026) | F12 § 4, § 29, § 31, § 34, § 39 |
| Règl. délégué (UE) 2026/1563 consid. 3 ; ESRS 1 (2026) § 4 | EFRAG ; utilisateurs | [V] | F12 § 1, § 38 |

### 3.12 Le périmètre des informations publiées (2,5 pts)

**Principes (1 pt)**
- Les **activités propres** de l'entreprise déclarante (ici ESCALDAR seule) sont la base du périmètre [V ESRS 1 (2026) § 60-61].
- Les informations s'étendent à la **chaîne de valeur en amont et en aval** dans la mesure nécessaire à la compréhension des impacts, risques et opportunités matériels, au travers des relations d'affaires ; seules les informations matérielles, collectées ou estimées [V § 62-65].
- Le **contrôle opérationnel** (possibilité de diriger les activités opérationnelles d'un site, d'une activité ou d'un actif) rattache aux activités propres ce que l'entreprise exploite et dirige [V glossaire ESRS 2023 ; usage pour le rattachement : S]. Dans la version de 2026, la notion ne figure plus qu'à propos des activités conjointes (ESRS 1 § 92) ; elle sert ici de grille d'analyse [S]. Une copie qui conclut sur le fondement des activités propres (§ 60-61) et des actifs loués (§ 71, AR 39), sans employer le terme, n'est pas pénalisée.
- **Actifs loués** : le preneur déclare les impacts de l'utilisation de l'actif loué dans ses propres activités ; le bailleur les déclare dans sa **chaîne de valeur en aval** ; l'utilisation d'énergie dans une usine louée est attribuée au preneur, non au bailleur ; ces règles l'emportent sur les normes thématiques [V ESRS 1 (2026) § 71, § 73, AR 39].

**Classement (1 pt)**

| Élément | Classement | Justification |
|---|---|---|
| Parties communes des bâtiments | Activités propres | Bâtiments détenus et gérés par ESCALDAR ; compteurs à son nom |
| Ateliers partagés | **Activités propres** | ESCALDAR les possède, les exploite avec ses salariés, fixe horaires, règles et tarifs, entretient les machines ; compteurs à son nom, factures payées par elle ; aucun bail, aucun usage exclusif : elle en a le contrôle opérationnel ; la redevance horaire est le prix d'un service, non un loyer |
| Ateliers loués | Chaîne de valeur en **aval** d'ESCALDAR | Actifs loués : le preneur les utilise et en déclare la consommation d'énergie ; ESCALDAR, bailleur, n'inclut pas cette consommation dans la sienne (§ 71, AR 39) ; elle peut décrire les impacts liés à cette utilisation s'ils sont matériels |
| Fournisseur d'énergie | Chaîne de valeur en **amont** | Relation d'affaires d'approvisionnement |

**Appréciation de la note de méthode (0,5 pt)** : la note a **raison** d'exclure les ateliers loués de la consommation d'ESCALDAR. Elle a **tort** pour les ateliers partagés : la redevance payée par les artisans ne transfère ni l'usage exclusif ni la direction de l'exploitation ; leur consommation (380 000 kWh) relève des activités propres et doit être incluse. La note méconnaît la distinction entre activités propres et chaîne de valeur que le vérificateur doit contrôler [V LD 2026 § 8.1 ; application : S]. Elle est aussi incohérente avec les autres informations environnementales (eau, déchets), qui couvrent déjà les ateliers partagés.

**Réponses tolérées**
- Un classement des ateliers loués « hors périmètre » qui explique que leur consommation revient aux locataires : 0,25 pt de moins si la chaîne de valeur en aval n'est pas citée.

**Erreurs fréquentes**
- Inclure la consommation des ateliers loués dans celle d'ESCALDAR parce qu'elle en est propriétaire (`JUR-R05`).
- Raisonner sur la seule propriété ou sur le seul paiement de la redevance, sans examiner qui dirige l'exploitation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 60-65, § 71, § 73, AR 39 ; glossaire ESRS 2023 | Activités propres ; chaîne de valeur ; actifs loués ; contrôle opérationnel | [V] (§ 71 et AR 39 relus le 14/12/2026) ; application aux ateliers partagés : [S] | F12 § 7, § 14, § 27, § 33, § 39 |
| LD 2026 § 8.1 | Contrôle du périmètre retenu | [V] | F13 § 7 |

### 3.13 Objectifs, assurance limitée et exclusions (2,5 pts)

**Objectifs (1 pt)** : la lettre de mission confie au cabinet une **prestation** contractuelle, conduite par analogie avec la certification légale [V L. 821-2 IV ; S, F13 § 11]. Son objectif est d'exprimer un **avis sur la conformité des informations publiées** aux ESRS (axe des informations) : le cabinet met en œuvre des travaux lui permettant de conclure qu'il n'a pas relevé d'erreurs, d'omissions ou d'incohérences d'une importance telle qu'elles remettent en cause cette conformité [V LD 2026 § 8]. Il vérifie notamment :
- les **modalités d'établissement** : base de préparation, **périmètre retenu** et informations sur la chaîne de valeur, en veillant à la distinction entre activités propres et chaîne de valeur [V LD 2026 § 8.1] ;
- la **présentation** de l'état [V § 8.2] ;
- les **informations vérifiées spécifiquement**, retenues pour leur risque important de non-conformité ou les attentes fortes des utilisateurs : ici la consommation d'énergie, suivie par la banque et par les locataires [V § 8.3.1].

**Assurance limitée (0,75 pt)** : les travaux sont moins étendus qu'en assurance raisonnable (nature, étendue, durée) ; la conclusion est exprimée sous une **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… ») [V LD 2026, « Niveau d'assurance » ; F13 § 2.3]. La mission ne garantit pas l'exactitude de chaque donnée ni la qualité de la gestion [V L. 821-55].

**Ce que la lettre de mission exclut, et pourquoi (0,75 pt)**
- L'**axe du processus** (conformité du processus de détermination des informations, double matérialité, consultation du comité social et économique) : ESCALDAR publie volontairement, aucune règle ne lui impose cette vérification, et la lettre de mission ne la retient pas [V L. 821-54 II 2° pour les entités soumises ; S].
- L'**axe de la taxonomie** : ESCALDAR ne publie aucune information à ce titre ; l'axe est sans objet.
- L'**axe du balisage** : aucune règle de balisage n'est applicable ; la mission ne peut porter sur cet axe tant que ces normes ne sont pas publiées [V LD 2026 § 2, § 10].

**Réponses tolérées**
- Une réponse qui présente les quatre axes de la certification légale avant de dire lequel est retenu : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une assurance raisonnable « allégée » sans en tirer la forme négative de la conclusion (`JUR-A01`).
- Retenir l'axe du processus alors que la lettre de mission l'exclut (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, § 8 à 8.3.1, § 10, « Niveau d'assurance » | Axes ; travaux sur les informations ; assurance limitée | [V] | F13 § 2, § 7 |
| C. com. L. 821-2 IV, L. 821-54 II, L. 821-55 | Prestation ; avis légal ; limites | [V] | F13 § 2.1, § 11 |

### 3.14 Procédures sur la consommation d'énergie publiée (2 pts)

**Procédures et objectifs (1 pt)**
- Prendre connaissance de la note de méthode et la confronter aux ESRS (périmètre, sources, unités) : conformité de la méthode et du périmètre.
- Établir la **liste exhaustive des compteurs au nom d'ESCALDAR** à partir des contrats du fournisseur et des relevés des gestionnaires des réseaux, et la comparer aux compteurs retenus : exhaustivité du périmètre.
- **Rapprocher**, compteur par compteur, les factures annuelles du fournisseur des relevés des gestionnaires des réseaux (source externe) et vérifier la période couverte (01/01 au 31/12/2026) : exactitude, rattachement à la période.
- **Recalculer** le total publié : exactitude.
- Rapprocher les consommations des **achats d'énergie comptabilisés** (compte 6061, audité par le cabinet) et échanger avec l'équipe d'audit des comptes : cohérence avec les états financiers [V LD 2026 § 3.2, § 11].
- Procédure analytique (consommation par bâtiment, comparaison avec les charges refacturées aux locataires) : cohérence d'ensemble.
- Demander une **lettre d'affirmation** des cogérants [V LD 2026 § 4].

Le cabinet contrôle l'information ; il ne l'établit pas à la place d'ESCALDAR [V LD 2026 § 8.3.2 ; S].

**Recalculs (1 pt)**

| Élément | Calcul | kWh |
|---|---|---:|
| **Consommation publiée** (parties communes) | 410 000 + 330 000 + 260 000 + 240 000 | **1 240 000** |
| **Consommation omise** (ateliers partagés) | 168 000 + 96 000 + 72 000 + 44 000 | **380 000** |
| Consommation corrigée | 1 240 000 + 380 000 | 1 620 000 |
| **Part omise dans la consommation corrigée** | 380 000 / 1 620 000 | **23,5 %** |
| **Rapport au seuil d'importance** | 380 000 / 50 000 | **7,6 fois** |

Les factures concordent avec les relevés : la consommation publiée est exacte pour les compteurs retenus. L'écart vient du **périmètre**. Les comptes le confirment : 74 000 € des 310 000 € d'achats d'énergie (23,9 %) concernent les compteurs des ateliers partagés, part voisine de celle des kWh omis. La publication sous-estime la consommation de 30,6 % (380 000 / 1 240 000).

**Réponses tolérées**
- Une part exprimée par rapport à la consommation publiée (30,6 %), si la base est indiquée : 0,25 pt de moins.

**Erreurs fréquentes**
- Ajouter la consommation des ateliers loués, que les comptes ne contiennent pas (`JUR-R05`).
- Proposer d'établir soi-même la consommation à publier (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 8.3.2, § 11 | Techniques ; échanges avec l'audit des comptes ; lettre d'affirmation ; lecture finale | [V] | F13 § 3, § 7 |

### 3.15 L'avis sur les informations publiées (2,5 pts)

**Avis retenu (1,25 pt)** : la gérance refuse de corriger. L'omission de 380 000 kWh est une **erreur non corrigée d'une importance telle qu'elle remet en cause la conformité** de l'information (23,5 % de la consommation corrigée ; 7,6 fois le seuil d'importance ; information suivie en priorité par la banque et les locataires). Ses incidences sont **clairement circonscrites** : une seule information, un périmètre identifié (quatre compteurs), un montant chiffré ; les autres informations environnementales couvrent déjà les ateliers partagés et les autres informations vérifiées n'appellent pas de remarque. Le cabinet émet donc un **avis de conformité assorti d'une réserve motivée** sur les informations, pour désaccord [V LD 2026 § 17 ; table de décision F13 § 4.3 ; application : S].

**Pourquoi pas les autres avis (0,75 pt)**
- **Avis de conformité** sans réserve : impossible, l'erreur significative demeure ; une **observation** ne peut suppléer une correction refusée [V LD 2026 § 17 ; F13 § 4.4].
- **Avis de non-conformité** : il suppose des incidences non circonscrites ou une réserve insuffisante pour l'utilisateur ; ici, la réserve chiffrée suffit à la banque et aux locataires pour se faire un jugement [V LD 2026 § 17].
- **Impossibilité d'émettre un avis** : aucune limitation, toutes les procédures ont pu être mises en œuvre.

**Ce que le rapport mentionne (0,5 pt)** : dans la partie relative à la conformité des informations, la nature des vérifications ; la **réserve motivée** (description de l'erreur de périmètre, consommation omise de 380 000 kWh, soit 23,5 % de la consommation corrigée, et sa cause : ateliers partagés exploités par ESCALDAR exclus par la note de méthode) ; la conclusion « sous la réserve décrite ci-dessus, nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… » ; le cas échéant, les éléments ayant fait l'objet d'une attention particulière (consommation d'énergie). Le rapport indique les limites de la mission et précise que le processus, la taxonomie et le balisage ne sont pas couverts [V LD 2026 § 17, modèle de rapport ; F13 § 4.1].

**Réponses tolérées**
- « Réserve pour désaccord » au lieu de « réserve motivée », si l'avis est bien un avis de conformité assorti d'une réserve : points complets.

**Erreurs fréquentes**
- Retenir la non-conformité au seul motif que l'écart dépasse 20 % (`JUR-A02`).
- Proposer une observation pour une erreur non corrigée (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17 et modèle de rapport | Avis ; réserve motivée ; structure du rapport | [V] ; qualification de l'omission : [S] | F13 § 4, § 20 |
