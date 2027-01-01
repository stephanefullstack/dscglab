# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 56

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10/2026 et le 01/01/2027). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex163_consolidation_anc_sa_directoire_coentreprise_integration_proportionnelle_droits_mutation_conversion_aud_ajustement_prix_information_sectorielle` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.10 | `exercices/ex164_tup_filiale_100_valeur_comptable_vrai_mali_mali_technique_fonds_commercial_suivi` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex165_audit_capitaux_propres_selas_veterinaire_cadeaux_declarations_ecrites_justification_durabilite_antibiotiques` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Caractéristiques qualitatives auxiliaires : liasse aux durées fiscales, comptes consolidés pressés | `2.1.a` Cadre conceptuel de l'IASB | 2,5 |
| 1.2 Contexte légal des comptes consolidés d'une SA à directoire ; dividende | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Périmètre : contrôle conjoint, participation hors périmètre | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 ATTELVIA : intégration proportionnelle ou mise en équivalence | `2.1.d` Conséquences des méthodes de consolidation sur l'information | 2,5 |
| 1.5 Amortissements dérogatoires de TÔLÉRAC | `2.2.b` Retraitements préparatoires (provisions réglementées) | 2 |
| 1.6 Droits de mutation de l'atelier ; frais de constitution d'ATTELVIA | `2.2.c` Retraitements d'homogénéisation | 4,5 |
| 1.7 Conversion des comptes de FOURGALIS Australia | `2.2.e` Conversion des comptes des entités étrangères | 4,5 |
| 1.8 Opérations avec la coentreprise et avec TÔLÉRAC, dividendes | `2.2.f` Comptes réciproques et résultats internes | 4 |
| 1.9 a Coût d'acquisition, actif net réévalué, écart d'acquisition, minoritaires | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.9 b Complément de prix et écart d'acquisition ; écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.10 a FOURGALIS retraitée ; partage de TÔLÉRAC, FOURGALIS Australia, BALADÈNE | `2.2.h` Partage des capitaux propres | 3,5 |
| 1.10 b Intégration proportionnelle d'ATTELVIA | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.10 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 Tableau de passage des résultats des sociétés au résultat consolidé | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.12 a Chiffre d'affaires par activité et par zone | `2.3.a` Documents de synthèse consolidés | 2 |
| 1.12 b Annexe : périmètre, écart d'acquisition, conversion ; IFRS 8 | `2.3.a` Documents de synthèse consolidés | 2,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `ECV` = écart de conversion de l'entité ; `ECV_G` / `ECV_M` = écarts de conversion, part du groupe / des minoritaires ; `EA` = écart d'acquisition ; `AMO_EA` = amortissements de l'écart d'acquisition ; `DOT_EA` = dotations aux amortissements des écarts d'acquisition (compte de résultat) ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.TOLERAC` : réserves de TÔLÉRAC ; `261.FOURGALIS` : titres détenus par FOURGALIS). Les écritures qui concernent ATTELVIA portent sur la fraction intégrée de ses comptes (50 %). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Caractéristiques qualitatives auxiliaires (2,5 pts)

- **Notion (0,75).** Selon le cadre conceptuel de l'IASB de 2018, une information financière est utile si elle est **pertinente** et si elle donne une **image fidèle** de ce qu'elle prétend représenter : ce sont les caractéristiques **fondamentales**. Quatre caractéristiques **auxiliaires** en renforcent l'utilité : la **comparabilité**, la **vérifiabilité**, la **rapidité** et la **compréhensibilité** ; elles **ne peuvent pas rendre utile une information qui ne l'est pas**. Le coût de l'information doit être justifié par son avantage [V résumé officiel du cadre, p. 6 ; F03 § 17]. Contenu de chacune [S F03 § 17] : la comparabilité permet d'identifier les similitudes et les différences entre entités et d'un exercice à l'autre (la permanence et l'homogénéité des méthodes y contribuent) ; la vérifiabilité permet à des observateurs compétents et indépendants de s'accorder sur le fait qu'une description est fidèle ; la rapidité met l'information à la disposition des décideurs à temps ; la compréhensibilité vient d'un classement et d'une présentation clairs, pour des utilisateurs qui ont une connaissance raisonnable des affaires.
- **Demande de M. ESCURAT (0,75).** Refusée pour la liasse. Les comptes consolidés présentent le groupe **comme une seule entité** : une presse de TÔLÉRAC doit y être amortie comme celle de FOURGALIS, sur la durée d'utilisation du manuel (huit ans), sinon les charges et les actifs du groupe additionnent des méthodes différentes et ne sont plus comparables entre sociétés ni d'un exercice à l'autre. Les durées d'usage fiscales (cinq ans) ne décrivent pas la consommation des machines : leur effet, aujourd'hui logé dans les amortissements dérogatoires, est justement éliminé en consolidation (question 1.5). Le classement par fonction peut servir au pilotage interne de TÔLÉRAC, mais la liasse suit le plan de comptes du groupe, dont le compte de résultat consolidé est présenté par nature : la compréhensibilité s'apprécie du point de vue des lecteurs des comptes consolidés, non des équipes d'une filiale. La direction financière ne peut pas « s'adapter » à chaque filiale sans perdre la comparabilité.
- **Demande de Mme MARSALET (0,75).** La rapidité est une qualité **auxiliaire** : elle rend plus utile une information pertinente et fidèle, elle ne compense pas une représentation moins fidèle. Remplacer les liasses de FOURGALIS Australia et de BALADÈNE par une extrapolation des chiffres de novembre ignorerait décembre (ventes, stocks, change), les retraitements et les opérations de fin d'exercice : l'information serait plus tôt disponible mais moins fidèle et difficilement vérifiable par les commissaires aux comptes. Une estimation raisonnable et documentée reste acceptable (l'incertitude d'évaluation n'empêche pas l'information d'être utile) [V résumé, p. 6] ; la bonne réponse est d'avancer le calendrier (pré-clôtures, liasses anticipées, rapprochements mensuels), non de renoncer aux liasses. Rien n'oblige d'ailleurs à publier fin janvier : l'assemblée doit statuer dans les six mois de la clôture (question 1.2).
- **Règlement ANC (0,25).** Le cadre de l'IASB n'est ni une norme ni un texte adopté ; il ne s'impose pas aux comptes consolidés établis selon le règlement ANC [S F03 § 24.2]. Le règlement conduit pourtant aux mêmes réponses : les méthodes du groupe s'appliquent **de manière homogène** et les comptes d'une entité qui en utilise d'autres sont retraités [V art. 271-5, p. 52 ; F04 § 1] ; les écritures passées pour la seule application de la législation fiscale sont éliminées [V art. 272-1, p. 53] ; les comptes consolidés donnent une image fidèle de l'ensemble [V L. 233-21 ; F03 § 18.1].

**Réponses tolérées** : analyse de la demande de M. ESCURAT par la seule comparabilité, si l'homogénéité des méthodes est mentionnée ; mention de la contrainte de coût pour la demande de Mme MARSALET.

**Erreurs fréquentes** : présenter la prudence ou la pertinence comme caractéristiques auxiliaires ; accepter la rapidité « quitte à estimer » sans la subordonner à la représentation fidèle ; croire que le règlement ANC rend le cadre conceptuel obligatoire ; réponse théorique sans application aux deux demandes (`JUR-F06`, `JUR-F07`).

**Références** : cadre conceptuel de 2018, résumé officiel, p. 6 [V pour ce qu'il énonce] ; ANC 2020-01, art. 271-5, 272-1 [V p. 52-53] ; C. com. L. 233-21 [V] ; F03 § 7.2, § 17, § 24.2, § 44.2 ; F04 § 1, R1.

---

### 1.2 Contexte légal des comptes consolidés d'une SA à directoire (2,5 pts)

- **Obligation (0,75).** Les sociétés commerciales établissent et publient des comptes consolidés dès lors qu'elles contrôlent de manière exclusive **ou conjointe** une ou plusieurs autres entreprises [V L. 233-16 I ; F03 § 1.1]. FOURGALIS, société anonyme, contrôle exclusivement TÔLÉRAC, FOURGALIS Australia et BALADÈNE (majorité des droits de vote) et conjointement ATTELVIA (question 1.3). Aucune exemption ne joue : FOURGALIS n'est incluse dans les comptes consolidés d'aucune entreprise (famille de sept membres, dont aucun au-delà de 25 %, fonds à 20 %) ; l'ensemble est un **grand groupe**, puisqu'il dépasse à la clôture au moins deux des trois seuils (total du bilan 30 000 000 €, chiffre d'affaires net 60 000 000 €, 250 salariés) [V L. 230-2, D. 230-2 ; F03 § 1.1] : 38 000 000 €, 64 000 000 € et 280 salariés au 31/12/2026, 35 600 000 €, 61 300 000 € et 268 salariés au 31/12/2025, soit les trois seuils sur **deux clôtures consécutives** (depuis 2021). Réponse à Mme FAURILHAC : oui, c'est une obligation.
- **Établissement (0,5).** Les comptes consolidés et le **rapport sur la gestion du groupe** sont établis à la diligence du **directoire** [V L. 233-16 I ; F03 § 44.1], qui les arrête (manuel : début mars). Ils comprennent bilan, compte de résultat et annexe, selon le règlement ANC [V L. 233-20 ; F03 § 18.1].
- **Contrôle (0,5).** Le **conseil de surveillance** exerce le contrôle permanent de la gestion du directoire ; après la clôture, le directoire lui présente, aux fins de vérification et de contrôle, les comptes annuels et les comptes consolidés ; le conseil présente à l'assemblée ses observations sur le rapport du directoire et sur les comptes [V L. 225-68 ; F03 § 44.1]. Il ne les établit pas. Les comptes consolidés sont **certifiés** par les commissaires aux comptes, **au moins deux** pour une entité qui publie des comptes consolidés, qui attestent qu'ils sont réguliers et sincères et donnent une image fidèle de l'ensemble [V L. 821-53, L. 821-41 ; F03 § 18.1].
- **Approbation et publicité (0,25).** Le directoire présente les comptes annuels et les comptes consolidés à l'assemblée générale ordinaire, réunie dans les six mois de la clôture, qui **délibère et statue** sur les uns et les autres [V L. 225-100 I ; F03 § 44.1]. Dans le mois suivant l'approbation (deux mois par voie électronique), FOURGALIS dépose au greffe, avec ses comptes annuels, les comptes consolidés, le rapport sur la gestion du groupe, le rapport des commissaires aux comptes sur les comptes consolidés et le rapport du conseil de surveillance [V L. 232-23 I 1° ; F03 § 44.1].
- **Dividende (0,5).** Le dividende est prélevé sur le **bénéfice distribuable** de FOURGALIS : bénéfice **de l'exercice** de ses comptes individuels (1 900 000 €), diminué des pertes antérieures et des dotations aux réserves (sa réserve légale est dotée), augmenté du report bénéficiaire, plus les réserves disponibles, après approbation des comptes annuels [V L. 232-11, L. 232-12 ; F03 § 18.1]. L'ensemble consolidé n'a pas la personnalité juridique et ne distribue rien ; le résultat consolidé part du groupe (2 918 200 €, question 1.10 c) comprend la part du groupe dans des résultats de filiales et de la coentreprise **qui n'ont pas été distribués** à FOURGALIS (TÔLÉRAC, FOURGALIS Australia, BALADÈNE, ATTELVIA), alors que les dividendes qu'elle a reçus (140 000 €) en sont retirés. Seuls les dividendes effectivement versés par ces sociétés deviennent distribuables par FOURGALIS.

**Réponses tolérées** : seuils appréciés sur la seule clôture de 2026, si le franchissement sur deux exercices est mentionné ; rôle du comité d'audit ou du président du conseil de surveillance non développé.

**Erreurs fréquentes** : attribuer l'établissement des comptes consolidés au conseil de surveillance ou au président du conseil ; dire que l'assemblée ne statue que sur les comptes annuels ; calculer le dividende sur le résultat consolidé ; citer les anciens seuils de 24, 48 et 250 (`JUR-F06`, `JUR-F07`).

**Références** : C. com. L. 225-68, L. 225-100, L. 230-2, L. 232-11, L. 232-12, L. 232-23, L. 233-16, L. 233-17, L. 233-20, L. 821-41, L. 821-53, D. 230-2 [V] ; F03 § 1.1, § 18.1, § 44.1.

---

### 1.3 Périmètre (3 pts)

**Tableau (1,5)**

| Société | Contrôle | Nature | Méthode | Intérêt du groupe | Intérêts minoritaires |
|---|---:|---|---|---:|---:|
| TÔLÉRAC | 80 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 80 % | 20 % |
| FOURGALIS Australia | 90 % | contrôle exclusif | intégration globale | 90 % | 10 % |
| BALADÈNE | 75 % | contrôle exclusif, depuis le 01/04/2026 | intégration globale, à compter du 01/04/2026 | 75 % | 25 % |
| ATTELVIA | 50 % | **contrôle conjoint** | **intégration proportionnelle** (50 %) | 50 % | — (aucun) |
| Société organisatrice du salon | 12 % | ni contrôle ni influence notable | hors périmètre (titres de participation) | — | — |

- **ATTELVIA (1).** Le contrôle conjoint est le **partage du contrôle** d'une entité exploitée en commun par un **nombre limité** d'associés, dont aucun ne peut seul imposer ses décisions, sur la base d'un **accord contractuel** qui prévoit l'**unanimité** pour les décisions essentielles [V art. 211-4, p. 13 ; F03 § 2]. Les deux associés détiennent chacun 50 % ; le pacte confie la direction à un comité de quatre membres nommés à parts égales et soumet le budget, les investissements, les emprunts, la nomination du président et les prix de cession aux associés à l'unanimité : FOURGALIS ne contrôle pas seule ATTELVIA, mais ne subit pas non plus une simple influence. Le règlement ANC prescrit l'**intégration proportionnelle** [V art. 221-1, p. 18 ; F03 § 3] : la fraction représentative des intérêts du groupe (50 %) de chaque élément des comptes d'ATTELVIA est intégrée, **sans intérêts minoritaires** [V art. 221-3, p. 19]. Intérêt : 50 %, identique au contrôle (détention directe).
- **Société organisatrice du salon (0,5).** 12 % des droits de vote, sous le seuil de présomption de l'influence notable (20 %) [V art. 211-5, p. 13 ; F03 § 2], et aucun indice contraire : pas de représentation au conseil, pas de participation aux décisions, pas d'opérations significatives. Elle n'entre pas dans le périmètre ; ses titres restent au coût (30 000 €) en titres de participation.
- **BALADÈNE.** Les sociétés contrôlées entrent dans le périmètre à la date de prise de contrôle [V art. 211-10, p. 16 ; F03 § 2] : son résultat n'est repris qu'à partir du 01/04/2026 (question 1.9). Pour les trois filiales, la détention de la majorité des droits de vote caractérise le contrôle exclusif [V L. 233-16 II 1° ; art. 211-3] ; l'intérêt égale le contrôle (détentions directes) et les minoritaires détiennent le complément [S F03 § 4.1].

**Réponses tolérées** : « sans objet » ou 0 % pour les intérêts minoritaires d'ATTELVIA ; société du salon omise du tableau si son exclusion est justifiée dans le texte.

**Erreurs fréquentes** : mettre ATTELVIA en équivalence (règle IFRS) ou l'intégrer globalement « parce que FOURGALIS est le premier client » ; calculer des intérêts minoritaires de 50 % sur ATTELVIA ; consolider le salon par mise en équivalence (`JUR-F07`, `JUR-G04`).

**Références** : C. com. L. 233-16 [V] ; ANC 2020-01, art. 211-3 à 211-5, 211-10, 221-1, 221-3 [V p. 12-19] ; F03 § 2, § 3, § 4.1.

---

### 1.4 ATTELVIA : intégration proportionnelle ou mise en équivalence (2,5 pts)

- **Ce que montre l'intégration proportionnelle (0,75).** Les comptes consolidés reprennent **50 %** de chaque actif, de chaque dette, de chaque produit et de chaque charge d'ATTELVIA, après retraitements : 50 % de son usine, de ses stocks, de son emprunt, de son chiffre d'affaires. Aucun intérêt minoritaire n'apparaît : l'autre moitié, celle du carrossier, n'est tout simplement pas intégrée [V art. 221-3, 261-1, p. 19 et 48 ; F03 § 18.3]. Les opérations avec le groupe sont éliminées **dans la limite de 50 %** ; le solde est traité comme une opération avec un tiers [V art. 261-3, 261-4 ; question 1.8]. M. LAJUGIE a raison : c'est une reprise « ligne à ligne », mais pour moitié.
- **Chiffrage d'une mise en équivalence (1).** ATTELVIA serait remplacée par une ligne « titres mis en équivalence » et son résultat par une quote-part [V art. 221-4 ; F03 § 3] :

| Indicateur 2026 | Intégration proportionnelle (comptes du groupe) | Mise en équivalence | Variation |
|---|---:|---:|---:|
| Chiffre d'affaires consolidé | 64 000 000 | 61 200 000 | – 2 800 000 (– 4,4 %) |
| Dettes financières consolidées | 9 800 000 | 8 200 000 | – 1 600 000 (– 16,3 %) |

  Chiffre d'affaires : la quote-part intégrée (50 % × 8 000 000 = 4 000 000 €) diminuée de ses ventes à FOURGALIS déjà éliminées (50 % × 2 400 000 = 1 200 000 €), soit 2 800 000 € ; les ventes de FOURGALIS ne changent pas. Dettes : 50 % × 3 200 000 = 1 600 000 € d'emprunt d'ATTELVIA sortiraient du bilan consolidé.
- **Résultat et capitaux propres (0,5).** **Aucun effet** sur le résultat et les capitaux propres **part du groupe** : la quote-part de résultat retraité (169 250 €, question 1.10 b, marge interne éliminée aussi à 50 % en mise en équivalence [V art. 262-4 ; F04 R14]) remplacerait les produits et charges intégrés ; les capitaux propres retraités d'ATTELVIA, 50 % × (1 126 000 + 338 500) = 732 250 €, deviendraient la valeur des titres mis en équivalence. Le résultat de l'ensemble ne change pas davantage (pas de minoritaires). Changeraient le chiffre d'affaires, le résultat d'exploitation (la quote-part figure après le résultat des entités intégrées), l'endettement et les ratios (endettement, marge).
- **IFRS (0,25).** ATTELVIA est une société distincte de ses associés, qui détient son usine, emploie son personnel et vend à des tiers à ses risques : les associés ont des droits sur son **actif net**, c'est une **coentreprise** [V IFRS 11, appendice A, B22, B31-B32 ; F03 § 18.4], que les IFRS imposent de **mettre en équivalence** [V IFRS 11 § 24 ; F03 § 3] ; l'intégration proportionnelle n'y existe pas pour une coentreprise.

**Réponses tolérées** : variation du chiffre d'affaires calculée à 4 000 000 € si le candidat signale l'élimination de la moitié des ventes à FOURGALIS (0,5 sur 1) ; valeur des titres mis en équivalence non chiffrée.

**Erreurs fréquentes** : affirmer que la mise en équivalence diminuerait le résultat part du groupe ; inscrire des intérêts minoritaires pour l'autre associé ; soutenir que les IFRS permettent l'intégration proportionnelle (`JUR-F02`, `JUR-F07`).

**Références** : ANC 2020-01, art. 221-3, 221-4, 261-1, 261-3, 261-4, 262-4 [V p. 19, 48-50] ; IFRS 11 § 24, appendice A, B22, B31, B32 [V] ; F03 § 3, § 18.3, § 18.4 ; F04 R14.

---

### 1.5 Amortissements dérogatoires de TÔLÉRAC (2 pts)

**Tableau des incidences (0,75)** : les amortissements dérogatoires, passés pour la seule application de la législation fiscale, sont éliminés ; leur solde de clôture fait naître un **impôt différé passif** (l'impôt économisé lors des dotations sera dû lors des reprises) [V art. 272-1, 272-8, p. 53 et 57 ; F04 R1, § 21.1].

| | Ouverture (réserves) | Exercice (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Amortissements dérogatoires éliminés | + 120 000 | + 16 000 (24 000 – 8 000) | 136 000 |
| Impôt différé passif (25 %) | – 30 000 | – 4 000 | 34 000 |
| **Net** | **+ 90 000** | **+ 12 000** | |

**Écritures (1,25)**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C1 – Bilan – Élimination des amortissements dérogatoires de TÔLÉRAC | 145 Amortissements dérogatoires | 136 000 | |
| | RSV.TOLERAC Réserves TÔLÉRAC (120 000 × 75 %) | | 90 000 |
| | RST.TOLERAC Résultat TÔLÉRAC (16 000 × 75 %) | | 12 000 |
| | IDP Impôt différé passif (136 000 × 25 %) | | 34 000 |
| C1R – Compte de résultat – Annulation des dotations et reprises de 2026 | 78725 Reprises sur amortissements dérogatoires | 8 000 | |
| | CH_ID Charge d'impôt différé (16 000 × 25 %) | 4 000 | |
| | RES_CR Résultat | 12 000 | |
| | 68725 Dotations aux amortissements dérogatoires | | 24 000 |

Les effets se partagent 80 / 20 avec les capitaux propres de TÔLÉRAC (question 1.10 a).

**Réponses tolérées** : écriture unique au bilan avec un commentaire sur le compte de résultat (1 point sur 1,25).

**Erreurs fréquentes** : porter tout le solde en résultat ; éliminer la seule dotation ; oublier l'impôt différé ou l'inscrire à l'actif (`JUR-F05`, `JUR-G01`).

**Références** : ANC 2020-01, art. 272-1, 272-8 [V p. 53, 57] ; F04 R1, § 21.1.

---

### 1.6 Droits de mutation de l'atelier ; frais de constitution d'ATTELVIA (4,5 pts)

- **Justification (1).**
  - *Atelier.* Dans les comptes individuels, les droits de mutation, honoraires, commissions et frais d'actes liés à l'acquisition d'une immobilisation peuvent être inscrits au coût ou en charges ; leur incorporation au coût est la **méthode de référence** [V PCG art. 121-5, 213-8 ; F04 § 1, R4]. Dans les comptes consolidés établis selon le règlement ANC, leur inscription à l'actif est **obligatoire** [V art. 272-6, p. 54-55 ; F04 R4], et le manuel la retient. FOURGALIS a usé d'une option que les comptes consolidés n'ont pas : les 96 000 € sont inscrits au coût, répartis au prorata des prix (manuel) : terrain 96 000 × 300 / 1 200 = **24 000 €** (non amorti), construction **72 000 €**, amortie sur 20 ans à compter du 01/04/2026 : 72 000 / 20 × 9 / 12 = **2 700 €**. Les frais ayant été déduits en 2026, la base fiscale est nulle : **impôt différé passif** de (96 000 – 2 700) × 25 % = **23 325 €** [V art. 272-8 ; F04 R4].
  - *Frais de constitution.* Le règlement ANC impose leur comptabilisation **en charges** dans les comptes consolidés [V art. 272-5, p. 54 ; F04 R5], conformément à la méthode de référence du PCG [V PCG art. 212-9] et au manuel. Ceux d'ATTELVIA, inscrits à l'actif en 2025, sont éliminés avant l'intégration à 50 %. Hypothèse de l'énoncé : ils sont déduits au rythme de leur amortissement ; la base fiscale (valeur nette des comptes individuels) dépasse la valeur consolidée (nulle) : **impôt différé actif** [F04 R5].
- **Tableaux des incidences (1,5).**

*Atelier de Mussidan (FOURGALIS, 100 %)*

| | Ouverture (réserves) | Exercice (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Frais annulés en charges, inscrits au coût | — | + 96 000 | 96 000 (terrain 24 000, construction 72 000) |
| Amortissement de la construction | — | – 2 700 | – 2 700 |
| Avant impôt | — | + 93 300 | 93 300 |
| Impôt différé passif (25 %) | — | – 23 325 | 23 325 |
| **Net** | — | **+ 69 975** | |

*Frais de constitution d'ATTELVIA (comptes à 100 %, puis fraction intégrée)*

| | Ouverture (réserves) | Exercice (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Valeur nette éliminée (40 000 – 8 000 ; dotation annulée ; 40 000 – 16 000) | – 32 000 | + 8 000 | – 24 000 |
| Impôt différé actif (25 %) | + 8 000 | – 2 000 | 6 000 |
| **Net, 100 %** | **– 24 000** | **+ 6 000** | |
| **Net, fraction intégrée (50 %)** | **– 12 000** | **+ 3 000** | IDA 3 000 |

  Au 01/01/2026, les frais ont déjà été amortis une année (8 000 €) : l'ouverture ne porte que sur la valeur nette restante.

**Écritures (2)**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C2 – Bilan – Frais de l'atelier incorporés au coût | 211 Terrains | 24 000 | |
| | 213 Constructions | 72 000 | |
| | 2813 Amortissements des constructions | | 2 700 |
| | IDP Impôt différé passif (93 300 × 25 %) | | 23 325 |
| | RST.FOURGALIS Résultat FOURGALIS (93 300 × 75 %) | | 69 975 |
| C2R – Compte de résultat – Annulation des frais, amortissement, impôt différé | 68112 Dotations aux amortissements des immobilisations corporelles | 2 700 | |
| | CH_ID Charge d'impôt différé | 23 325 | |
| | RES_CR Résultat | 69 975 | |
| | 6354 Droits d'enregistrement et de timbre | | 75 000 |
| | 6227 Frais d'actes et de contentieux | | 14 000 |
| | 6226 Honoraires | | 7 000 |
| C3 – Bilan – Élimination des frais de constitution d'ATTELVIA (50 %) | 2801 Amortissements des frais d'établissement (16 000 × 50 %) | 8 000 | |
| | IDA Impôt différé actif (24 000 × 25 % × 50 %) | 3 000 | |
| | RSV.ATTELVIA Réserves ATTELVIA (24 000 × 50 %) | 12 000 | |
| | 2011 Frais de constitution (40 000 × 50 %) | | 20 000 |
| | RST.ATTELVIA Résultat ATTELVIA (6 000 × 50 %) | | 3 000 |
| C3R – Compte de résultat – Annulation de la dotation de 2026 (50 %) | CH_ID Charge d'impôt différé (4 000 × 25 %) | 1 000 | |
| | RES_CR Résultat | 3 000 | |
| | 68111 Dotations aux amortissements des immobilisations incorporelles et frais d'établissement (8 000 × 50 %) | | 4 000 |

L'atelier de FOURGALIS ne concerne que la société mère (effet de + 69 975 € sur son résultat, au groupe seul) ; l'élimination des frais d'ATTELVIA, intégrée à 50 %, ne crée aucun intérêt minoritaire.

**Réponses tolérées** : élimination des frais de constitution présentée à 100 % dans la liasse d'ATTELVIA, puis intégrée à 50 % à la question 1.10 b ; frais de l'atelier répartis sans détailler les trois comptes de charges (C2R : crédit d'un seul compte pour 96 000 €, 1,75 point sur 2) ; production immobilisée (compte 722) à la place de l'annulation des charges, si le montant net est juste.

**Erreurs fréquentes** : amortir les frais du terrain ; amortir la construction sur douze mois ; oublier l'impôt différé ou le placer à l'actif pour l'atelier ; éliminer les frais de constitution sans tenir compte de l'amortissement de 2025 ; intégrer l'élimination à 100 % (`JUR-G06`, `JUR-F05`).

**Références** : PCG art. 121-5, 212-9, 213-8 [V p. 10-17] ; ANC 2020-01, art. 221-3, 272-5, 272-6, 272-8 [V p. 19, 54-57] ; F04 § 1, R4, R5, § 32.2.

---

### 1.7 Conversion des comptes de FOURGALIS Australia (4,5 pts)

- **Méthode (1).** La méthode dépend de la **monnaie de fonctionnement** : celle d'une entité autonome est sa monnaie locale ; celle d'une entité non autonome, dont l'exploitation fait partie intégrante des activités d'une autre entité, est la monnaie de cette entité [V IR3 et IR4 sous art. 272-15, p. 59 ; F04 R13]. FOURGALIS Australia achète à des constructeurs australiens, vend en Australie à des prix en dollars, paie ses salariés et emprunte localement, décide seule de ses investissements et de ses tarifs, et ne réalise aucune opération avec le groupe : elle est **autonome**, sa monnaie de fonctionnement est le dollar australien. Ses comptes sont convertis selon la **méthode du cours de clôture** : actifs et dettes au cours de clôture, produits et charges au cours moyen, capitaux propres au cours historique, écart en capitaux propres [V art. 272-17, 272-21, p. 60-61 ; manuel].
- **Conversion (1,25).**

| Actif | AUD | Cours | € | Passif | AUD | Cours | € |
|---|---:|---:|---:|---|---:|---:|---:|
| Immobilisations | 2 890 000 | 1,70 | 1 700 000 | Capital initial | 1 600 000 | 1,60 | 1 000 000 |
| Stocks | 1 530 000 | 1,70 | 900 000 | Augmentation du 01/07/2026 | 820 000 | 1,64 | 500 000 |
| Clients | 1 020 000 | 1,70 | 600 000 | Réserves | 960 000 | historiques | 560 000 |
| Disponibilités | 408 000 | 1,70 | 240 000 | Résultat de 2026 | 462 000 | 1,65 | 280 000 |
| | | | | Écart de conversion | | | **– 80 000** |
| | | | | Emprunt bancaire | 1 190 000 | 1,70 | 700 000 |
| | | | | Fournisseurs et autres dettes | 816 000 | 1,70 | 480 000 |
| **Total** | **5 848 000** | | **3 440 000** | **Total** | **5 848 000** | | **3 440 000** |

  Résultat converti au cours moyen : 462 000 / 1,65 = **280 000 €**. Actif net au 31/12/2026 : 3 842 000 / 1,70 = **2 260 000 €**.
- **Augmentation de capital (0,5).** Élément des capitaux propres, elle est convertie au **cours historique**, celui du jour où elle a été réalisée : 820 000 / 1,64 = **500 000 €**. C'est aussi le cours auquel FOURGALIS a payé sa souscription (738 000 AUD = 450 000 €) : l'élimination des titres (900 000 + 450 000 = 1 350 000 €) contre 90 % du capital converti (90 % × 1 500 000 = 1 350 000 €) ne crée aucune différence [F04 § 32.1]. La convertir au cours de clôture ferait disparaître une partie de l'écart de conversion dans le capital.
- **Écarts (1,25).**
  - **Cumulé au 31/12/2026** : 2 260 000 – (1 000 000 + 500 000 + 560 000 + 280 000) = **– 80 000 €**.
  - **Au 01/01/2026** (vérification) : (1 600 000 + 960 000) / 1,60 = 1 600 000 € ; capitaux propres aux cours historiques 1 000 000 + 560 000 = 1 560 000 € ; écart **+ 40 000 €**, comme dans les comptes de 2025.
  - **Né en 2026** : – 80 000 – 40 000 = **– 120 000 €**. *Pour information (non noté)*, il vient de la baisse du dollar australien (1,60, puis 1,64 et 1,65, puis 1,70) : sur les capitaux propres d'ouverture, 2 560 000 / 1,70 – 1 600 000 ≈ **– 94 118 €** ; sur l'augmentation de capital, 820 000 / 1,70 – 500 000 ≈ **– 17 647 €** ; sur le résultat, 462 000 / 1,70 – 280 000 ≈ **– 8 235 €**.
- **Répartition (0,5).** L'écart cumulé est inscrit en capitaux propres au poste « Écarts de conversion » pour la part du groupe, 90 % × – 80 000 = **– 72 000 €**, et dans les intérêts minoritaires pour la part du distributeur, **– 8 000 €** [V art. 272-21 ; F04 R13] ; l'écart né en 2026 se répartit de même : – 108 000 € et – 12 000 €. Il n'est pas un résultat.

**Réponses tolérées** : écart de 2026 obtenu par différence, sans décomposition : note complète (1,25) ; augmentation de capital présentée avec le capital initial (1 500 000 € aux cours historiques).

**Erreurs fréquentes** : convertir le résultat au cours de clôture ; convertir l'augmentation de capital au cours de clôture ou au cours moyen ; attribuer tout l'écart au groupe ; porter l'écart en résultat ; justifier la méthode par la seule localisation à l'étranger (`JUR-F02`, `JUR-F07`).

**Références** : ANC 2020-01, art. 272-15 (IR3, IR4), 272-17, 272-21 [V p. 59-61] ; F04 R13, § 32.1.

---

### 1.8 Opérations internes (4 pts)

- **Opérations avec ATTELVIA sans incidence sur le résultat (1,25).** Entre une entité intégrée globalement et une entité intégrée proportionnellement, les produits et charges, créances et dettes réciproques sont éliminés **dans la limite du pourcentage d'intégration** [V art. 261-3, p. 48 ; F03 § 18.3] : ventes 50 % × 2 400 000 = **1 200 000 €** ; dette et créance 50 % × 300 000 = **150 000 €**.

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C4 – Compte de résultat – Ventes d'ATTELVIA à FOURGALIS (50 %) | 701 Ventes de produits finis (ATTELVIA, part intégrée) | 1 200 000 | |
| | 601 Achats stockés – Matières premières (FOURGALIS) | | 1 200 000 |
| C5 – Bilan – Créance d'ATTELVIA et dette de FOURGALIS (50 %) | 401 Fournisseurs (FOURGALIS) | 150 000 | |
| | 411 Clients (ATTELVIA, part intégrée) | | 150 000 |

- **Sort de la part non éliminée (0,5).** Seule la moitié des ventes d'ATTELVIA figure dans les comptes consolidés ; les 1 200 000 € d'achats restant chez FOURGALIS correspondent, en substance, à la moitié achetée au carrossier coassocié, tiers au groupe ; de même, les 150 000 € de dette restants sont **assimilés à une dette envers une entité extérieure** au groupe [V art. 261-3 ; F03 § 18.3]. Éliminer 100 % retirerait du chiffre d'affaires consolidé des ventes qui n'y ont jamais été intégrées.
- **Marge sur les châssis en stock (1).** Marge d'ATTELVIA dans le stock de FOURGALIS : 600 000 × 15 % = 90 000 € ; elle est éliminée **dans la limite du pourcentage d'intégration** [V art. 261-4, p. 48 ; F03 § 18.3] : 50 % × 90 000 = **45 000 €**, impôt différé actif **11 250 €**, effet net **– 33 750 €**, imputé à ATTELVIA, qui a réalisé la marge, donc au groupe seul (aucun minoritaire). Aucune marge d'ouverture (aucun stock au 31/12/2025).

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C6 – Bilan – Marge d'ATTELVIA sur les châssis en stock (50 %) | RST.ATTELVIA Résultat ATTELVIA (45 000 × 75 %) | 33 750 | |
| | IDA Impôt différé actif (45 000 × 25 %) | 11 250 | |
| | 31 Matières premières | | 45 000 |
| C6R – Compte de résultat – Marge interne | 6031 Variation des stocks de matières premières | 45 000 | |
| | CH_ID Produit d'impôt différé | | 11 250 |
| | RES_CR Résultat | | 33 750 |

- **TÔLÉRAC (0,5).** Filiale intégrée globalement : ventes et soldes réciproques éliminés **en totalité** [V art. 251-1, p. 45 ; F04 R14] ; aucune marge à éliminer (hypothèse de l'énoncé).

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C8 – Compte de résultat – Ventes de TÔLÉRAC à FOURGALIS | 701 Ventes de produits finis (TÔLÉRAC) | 7 200 000 | |
| | 601 Achats stockés – Matières premières (FOURGALIS) | | 7 200 000 |
| C9 – Bilan – Créance de TÔLÉRAC et dette de FOURGALIS | 401 Fournisseurs (FOURGALIS) | 540 000 | |
| | 411 Clients (TÔLÉRAC) | | 540 000 |

- **Dividendes (0,75).** Les dividendes internes sont éliminés [V art. 251-2, p. 45 ; F04 R14] : 80 % × 100 000 = **80 000 €** de TÔLÉRAC et 50 % × 120 000 = **60 000 €** d'ATTELVIA, soit **140 000 €**, retirés du résultat de FOURGALIS et reclassés dans ses réserves (ils proviennent de résultats antérieurs déjà compris dans les réserves consolidées). Les 20 000 € versés au fondateur de TÔLÉRAC sont déjà sortis de ses réserves ; la moitié du dividende d'ATTELVIA versée au carrossier n'est pas intégrée.

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C7 – Bilan – Dividendes reçus reclassés en réserves | RST.FOURGALIS Résultat FOURGALIS | 140 000 | |
| | RSV.FOURGALIS Réserves FOURGALIS | | 140 000 |
| C7R – Compte de résultat – Élimination des dividendes | 7611 Revenus des titres de participation (FOURGALIS) | 140 000 | |
| | RES_CR Résultat | | 140 000 |

**Réponses tolérées** : marge éliminée en contrepartie des réserves consolidées du groupe, si l'effet sur le résultat de 2026 est juste ; dividendes éliminés en deux écritures.

**Erreurs fréquentes** : éliminer les ventes, la dette ou la marge d'ATTELVIA à 100 % ; ne pas éliminer de marge du tout ; éliminer le dividende d'ATTELVIA pour 120 000 € ; oublier l'impôt différé actif sur la marge (`JUR-G01`, `JUR-G04`).

**Références** : ANC 2020-01, art. 251-1, 251-2, 261-3, 261-4 [V p. 45, 48] ; F03 § 18.3 ; F04 R14.

---

### 1.9 Entrée de BALADÈNE

#### a. Coût d'acquisition, actif net réévalué, écart d'acquisition, minoritaires (3 pts)

- **Coût d'acquisition (1).** Il comprend la rémunération remise au vendeur et les **coûts directement imputables, nets de l'économie d'impôt** [V art. 231-2, 231-3, p. 20-21 ; F05 § 1.1] ; l'**ajustement de prix** prévu par la convention est inclus dès la date d'acquisition s'il est **probable** et **mesurable de façon fiable** [V art. 231-4, p. 21 ; F05 § 1.1, § 17], ce qui est le cas (budget au-dessus du seuil, montant fixé) :

| | Montant |
|---|---:|
| Prix payé comptant | 1 650 000 |
| Complément de prix probable et mesurable | + 150 000 |
| Honoraires nets de l'économie d'impôt (60 000 × 75 % ; déduction en 2026 retenue par hypothèse de simplification de l'énoncé) | + 45 000 |
| **Coût d'acquisition** | **1 845 000** |

- **Actif net réévalué au 01/04/2026 (1).** Capitaux propres à la date d'acquisition, résultat du premier trimestre compris, puis écart d'évaluation net d'impôt différé [V art. 231-9, 232-1, 272-13 ; F05 § 1.2] :

| | Montant |
|---|---:|
| Capitaux propres de BALADÈNE (400 000 + 900 000 – 40 000) | 1 260 000 |
| Écart d'évaluation du parc de location, net d'impôt (160 000 × 75 %) | + 120 000 |
| **Actif net réévalué** | **1 380 000** |

- **Écart d'acquisition (0,5)** : 1 845 000 – 75 % × 1 380 000 = 1 845 000 – 1 035 000 = **810 000 €** [V art. 231-9, p. 22 ; F05 § 1.3].
- **Intérêts minoritaires au 01/04/2026 (0,5)** : 25 % × 1 380 000 = **345 000 €**, sur l'actif net réévalué, sans part d'écart d'acquisition [V art. 232-1 ; F05 § 1.3].

**Réponses tolérées** : écart d'évaluation présenté brut (160 000 €) avec un impôt différé passif de 40 000 € sur une ligne distincte.

**Erreurs fréquentes** : coût limité au prix payé (1 650 000 €) ; complément de prix ignoré « parce qu'il n'est pas encore dû » ; frais ajoutés pour 60 000 € ; capitaux propres pris au 31/12/2025 (1 300 000 €) ou au 31/12/2026 ; écart d'évaluation sans impôt différé (`JUR-G02`, `JUR-G03`).

#### b. Complément de prix, écart d'acquisition ; écritures (2,5 pts)

- **Traitement (0,75).**
  - *Complément de prix* : inclus dans le coût des titres, non actualisé, l'effet de l'actualisation étant jugé non significatif (énoncé) ; il est, dans les comptes consolidés, une **dette du groupe** envers les cédants, payable en 2028 (autres dettes). S'il n'était finalement pas dû, ou si son estimation devait être revue, le coût d'acquisition serait ajusté avec les répercussions correspondantes sur l'écart d'acquisition [V art. 231-4 ; F05 § 17] ; aucun élément nouveau n'est intervenu en 2026.
  - *Écart d'acquisition* : inscrit à l'actif immobilisé ; sa **durée d'utilisation** résulte d'une analyse documentée, ce n'est pas une option ; limitée, il est amorti selon le mode linéaire sur cette durée [V art. 231-11 et IR3, p. 23 ; F05 § 1.3]. Dix ans, à compter du 01/04/2026 : 810 000 / 10 × 9 / 12 = **60 750 €**, à la charge du seul groupe, sur la ligne des dotations aux amortissements des écarts d'acquisition du résultat d'exploitation [V IR3 sous art. 231-12, p. 24]. Aucune perte de valeur n'est à calculer.
  - *Écart d'évaluation* : amorti sur quatre ans, 160 000 / 4 × 9 / 12 = **30 000 €**, soit **22 500 €** net d'impôt, partagé 75 / 25.
- **Écritures (1,75).**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C10 – Bilan – Frais d'acquisition incorporés au coût des titres | 261.FOURGALIS Titres de participation BALADÈNE (60 000 × 75 %) | 45 000 | |
| | RST.FOURGALIS Résultat FOURGALIS | | 45 000 |
| C10R – Compte de résultat – Annulation des frais et de l'économie d'impôt | 695 Impôts sur les bénéfices | 15 000 | |
| | RES_CR Résultat | 45 000 | |
| | 6226 Honoraires | | 60 000 |
| C11 – Bilan – Complément de prix inclus dans le coût | 261.FOURGALIS Titres de participation BALADÈNE | 150 000 | |
| | 1687 Autres dettes (complément dû aux cédants en 2028) | | 150 000 |
| C12 – Bilan – Écart d'évaluation du parc de location | 2182 Matériel de transport | 160 000 | |
| | RST.BALADENE Résultat BALADÈNE (30 000 × 75 %) | 22 500 | |
| | 2818 Amortissements du matériel de transport | | 30 000 |
| | IDP Impôt différé passif (130 000 × 25 %) | | 32 500 |
| | RSV.BALADENE Réserves BALADÈNE, à l'acquisition (160 000 × 75 %) | | 120 000 |
| C12R – Compte de résultat – Amortissement de l'écart d'évaluation | 68112 Dotations aux amortissements des immobilisations corporelles | 30 000 | |
| | CH_ID Produit d'impôt différé | | 7 500 |
| | RES_CR Résultat | | 22 500 |
| C13 – Bilan – Amortissement de l'écart d'acquisition | RST_G Résultat consolidé – part du groupe | 60 750 | |
| | AMO_EA Amortissements de l'écart d'acquisition | | 60 750 |
| C13R – Compte de résultat – Dotation de 2026 | DOT_EA Dotations aux amortissements des écarts d'acquisition | 60 750 | |
| | RES_CR Résultat | | 60 750 |

**Réponses tolérées** : complément de prix inscrit en « dettes sur acquisitions d'immobilisations » ou au compte 404 ; écart d'acquisition inscrit avec l'élimination des titres (C16).

**Erreurs fréquentes** : comptabiliser le complément en charges ou en provision ; amortir l'écart d'acquisition sur douze mois ou imputer une part aux minoritaires ; amortir l'écart d'évaluation depuis le 01/01/2026 ; laisser les frais en charges (`JUR-G02`, `JUR-F03`).

**Références** : ANC 2020-01, art. 231-2 à 231-4, 231-9, 231-11 (IR3), 231-12 (IR3), 232-1, 272-13 [V p. 20-24, 59] ; F05 § 1.1 à § 1.3, § 17.

---

### 1.10 Partage et capitaux propres consolidés

#### a. FOURGALIS retraitée ; partage des filiales intégrées globalement (3,5 pts)

**FOURGALIS retraitée (0,75)**

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 5 200 000 | 1 900 000 |
| Dividendes reçus de TÔLÉRAC et d'ATTELVIA (C7) | + 140 000 | – 140 000 |
| Frais de l'atelier incorporés (C2) | — | + 69 975 |
| Frais d'acquisition des titres BALADÈNE (C10) | — | + 45 000 |
| **Retraité** | **5 340 000** | **1 874 975** |

**Partage (1,5)** : approche directe, capitaux propres retraités au pourcentage d'intérêt [F05 § 3].

| | TÔLÉRAC | FOURGALIS Australia | BALADÈNE |
|---|---:|---:|---:|
| Capital | 1 000 000 | 1 500 000 (1 000 000 + 500 000) | 400 000 |
| Réserves retraitées | 1 790 000 (1 700 000 + 90 000) | 560 000 | 980 000 (860 000 + 120 000) |
| Capitaux propres hors résultat et hors écart de conversion | 2 790 000 | 2 060 000 | 1 380 000 |
| Résultat retraité | 612 000 (600 000 + 12 000) | 280 000 | 257 500 (280 000 – 22 500) |
| % d'intérêt groupe / minoritaires | 80 / 20 | 90 / 10 | 75 / 25 |
| Titres éliminés | 800 000 | 1 350 000 | 1 845 000 (1 650 000 + 150 000 + 45 000) |
| **Réserves consolidées (groupe)** | **1 432 000** | **504 000** | **– 810 000 + 810 000 = 0** |
| **Résultat (groupe)** | **489 600** | **252 000** | **193 125** |
| Réserves des minoritaires | 558 000 | 206 000 | 345 000 |
| Résultat des minoritaires | 122 400 | 28 000 | 64 375 |
| Écart de conversion groupe / minoritaires | | – 72 000 / – 8 000 | |

Pour BALADÈNE, seul le résultat postérieur à l'entrée (280 000 €) entre dans le résultat consolidé ; la perte du premier trimestre fait partie des capitaux propres acquis. La part du groupe dans l'actif net réévalué diminuée du coût des titres (– 810 000 €) est l'écart d'acquisition : les réserves consolidées issues de BALADÈNE sont nulles ; son résultat part du groupe, après l'amortissement de l'écart, est de 193 125 – 60 750 = 132 375 €.

**Écritures (1,25)**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C14 – Titres TÔLÉRAC (80 / 20) | CAP_ELIM.TOLERAC Capital | 1 000 000 | |
| | RSV.TOLERAC Réserves retraitées | 1 790 000 | |
| | RST.TOLERAC Résultat retraité | 612 000 | |
| | 261.FOURGALIS Titres TÔLÉRAC | | 800 000 |
| | RSV_G Réserves consolidées (80 % × 2 790 000 – 800 000) | | 1 432 000 |
| | RSV_M Intérêts minoritaires – réserves (20 % × 2 790 000) | | 558 000 |
| | RST_G Résultat – groupe (80 % × 612 000) | | 489 600 |
| | RST_M Intérêts minoritaires – résultat (20 % × 612 000) | | 122 400 |
| C15 – Titres FOURGALIS Australia (90 / 10) | CAP_ELIM.AUSTRALIA Capital aux cours historiques | 1 500 000 | |
| | RSV.AUSTRALIA Réserves aux cours historiques | 560 000 | |
| | RST.AUSTRALIA Résultat converti | 280 000 | |
| | ECV_G Écarts de conversion – groupe (– 80 000 × 90 %) | 72 000 | |
| | ECV_M Intérêts minoritaires – écart de conversion | 8 000 | |
| | ECV.AUSTRALIA Écart de conversion de la filiale | | 80 000 |
| | 261.FOURGALIS Titres FOURGALIS Australia | | 1 350 000 |
| | RSV_G Réserves consolidées (90 % × 2 060 000 – 1 350 000) | | 504 000 |
| | RSV_M Intérêts minoritaires – réserves (10 % × 2 060 000) | | 206 000 |
| | RST_G Résultat – groupe (90 % × 280 000) | | 252 000 |
| | RST_M Intérêts minoritaires – résultat (10 % × 280 000) | | 28 000 |
| C16 – Titres BALADÈNE et écart d'acquisition (75 / 25) | CAP_ELIM.BALADENE Capital | 400 000 | |
| | RSV.BALADENE Réserves retraitées | 980 000 | |
| | RST.BALADENE Résultat retraité du 01/04 au 31/12/2026 | 257 500 | |
| | EA Écart d'acquisition | 810 000 | |
| | 261.FOURGALIS Titres BALADÈNE | | 1 845 000 |
| | RSV_M Intérêts minoritaires – réserves (25 % × 1 380 000) | | 345 000 |
| | RST_G Résultat – groupe (75 % × 257 500) | | 193 125 |
| | RST_M Intérêts minoritaires – résultat (25 % × 257 500) | | 64 375 |

**Réponses tolérées** : écart de conversion laissé dans les réserves de FOURGALIS Australia puis partagé (réserves du groupe 432 000 €, écart compris), si la ligne « écarts de conversion » est ensuite isolée ; dividendes non reclassés dans les réserves de FOURGALIS mais réserves consolidées corrigées à la question 1.10 c.

**Erreurs fréquentes** : partager le résultat de FOURGALIS ; oublier les retraitements dans les capitaux propres partagés ; reprendre le résultat annuel de BALADÈNE (240 000 €) ; éliminer les titres BALADÈNE pour 1 650 000 € (`JUR-G04`, `JUR-G01`).

#### b. Intégration proportionnelle d'ATTELVIA (1,5 pt)

**Fraction intégrée (0,75)** : 50 % des capitaux propres retraités ; les titres (500 000 €) sont éliminés contre le capital intégré ; aucun intérêt minoritaire [V art. 221-3, 261-1 ; F03 § 18.3].

| | ATTELVIA (100 %) | Fraction intégrée (50 %) |
|---|---:|---:|
| Capital | 1 000 000 | 500 000 |
| Réserves retraitées (150 000 – 24 000) | 126 000 | 63 000 |
| Résultat : quote-part 50 % × 400 000 ; frais de constitution + 3 000 ; marge interne – 33 750 | | 169 250 |
| Titres éliminés | | – 500 000 |
| **Réserves consolidées (groupe)** | | **63 000** |
| **Résultat (groupe)** | | **169 250** |

**Écriture (0,75)**

| Écriture | Compte | Débit | Crédit |
|---|---|---:|---:|
| C17 – Titres ATTELVIA (intégration proportionnelle) | CAP_ELIM.ATTELVIA Capital intégré (50 %) | 500 000 | |
| | RSV.ATTELVIA Réserves retraitées intégrées | 63 000 | |
| | RST.ATTELVIA Résultat retraité intégré | 169 250 | |
| | 261.FOURGALIS Titres ATTELVIA | | 500 000 |
| | RSV_G Réserves consolidées (563 000 – 500 000) | | 63 000 |
| | RST_G Résultat – groupe | | 169 250 |

**Erreurs fréquentes** : intégrer 100 % des capitaux propres et constater 50 % d'intérêts minoritaires ; oublier la marge ou les frais de constitution dans le résultat intégré (`JUR-G04`).

#### c. Capitaux propres consolidés au 31/12/2026 (2 pts)

| | Montant |
|---|---:|
| Capital (celui de FOURGALIS) | 3 000 000 |
| Réserves consolidées (5 340 000 + 1 432 000 + 504 000 + 63 000 + 0) | 7 339 000 |
| Résultat part du groupe (1 874 975 + 489 600 + 252 000 + 169 250 + 193 125 – 60 750) | 2 918 200 |
| Écarts de conversion (part du groupe) | – 72 000 |
| **Capitaux propres part du groupe** | **13 185 200** |
| Intérêts minoritaires (TÔLÉRAC 680 400 ; FOURGALIS Australia 226 000 ; BALADÈNE 409 375) | 1 315 775 |
| *dont résultat des minoritaires (122 400 + 28 000 + 64 375)* | *214 775* |
| **Capitaux propres de l'ensemble** | **14 500 975** |
| **Résultat net de l'ensemble consolidé** (2 918 200 + 214 775) | **3 132 975** |

**Contrôle par l'actif net** : capitaux propres individuels (10 100 000 + 3 436 000 + 1 540 000 = 15 076 000), actif net converti de FOURGALIS Australia (+ 2 260 000), capitaux propres d'ATTELVIA intégrés (50 % × 1 550 000 = + 775 000), impôt différé sur les dérogatoires (– 34 000), frais de l'atelier nets (+ 69 975), frais de constitution nets, part intégrée (– 9 000), marge nette (– 33 750), frais d'acquisition incorporés (+ 45 000), complément de prix (titres + 150 000, dette – 150 000 : 0), écart d'évaluation net (+ 97 500), titres éliminés (– 4 495 000), écart d'acquisition net (+ 749 250) : **14 500 975 €**.

**Erreurs fréquentes** : additionner le capital des filiales ; compter les intérêts minoritaires dans les capitaux propres part du groupe ; oublier l'écart d'acquisition dans les réserves de BALADÈNE ou son amortissement dans le résultat ; oublier de reclasser les dividendes reçus dans les réserves (réserves consolidées 7 199 000 €) (`JUR-G04`).

**Références** : ANC 2020-01, art. 221-2, 221-3, 261-1 [V p. 18-19, 48] ; F05 § 3 ; F03 § 18.3.

---

### 1.11 Tableau de passage des résultats des sociétés au résultat consolidé (2,5 pts)

**Tableau (1,75)**

| | Montant |
|---|---:|
| FOURGALIS | 1 900 000 |
| TÔLÉRAC | 600 000 |
| FOURGALIS Australia (462 000 AUD au cours moyen) | 280 000 |
| ATTELVIA (fraction intégrée : 50 % × 400 000) | 200 000 |
| BALADÈNE (du 01/04 au 31/12/2026 ; le résultat annuel de 240 000 € comprend la perte du premier trimestre, antérieure à l'entrée) | 280 000 |
| **Somme des résultats retenus** | **3 260 000** |
| Dividendes reçus de TÔLÉRAC et d'ATTELVIA (C7) | – 140 000 |
| Amortissements dérogatoires de TÔLÉRAC (C1) | + 12 000 |
| Frais de l'atelier incorporés au coût (C2) | + 69 975 |
| Frais d'acquisition des titres BALADÈNE (C10) | + 45 000 |
| Frais de constitution d'ATTELVIA, fraction intégrée (C3) | + 3 000 |
| Marge d'ATTELVIA sur les châssis en stock (C6) | – 33 750 |
| Amortissement de l'écart d'évaluation du parc de BALADÈNE (C12) | – 22 500 |
| Amortissement de l'écart d'acquisition de BALADÈNE (C13) | – 60 750 |
| **Résultat net de l'ensemble consolidé** | **3 132 975** |
| dont intérêts minoritaires | 214 775 |
| dont part du groupe | 2 918 200 |

Les ventes et dettes réciproques (C4, C5, C8, C9) n'ont aucun effet sur le résultat ; le complément de prix (C11) non plus. Pour Mme FAURILHAC : le résultat consolidé ne reprend que les résultats **réalisés avec des tiers** (marge interne, dividendes internes exclus), **selon les méthodes du groupe** (retraitements), **à compter de l'entrée** des sociétés dans le périmètre et **pour la fraction intégrée** d'ATTELVIA, et supporte des charges propres à la consolidation (amortissement de l'écart d'acquisition et de l'écart d'évaluation).

- **Place dans le processus (0,75).** Collecte des liasses selon les méthodes du groupe ; rapprochement des comptes réciproques ; retraitements d'homogénéisation et élimination des écritures fiscales (questions 1.5 et 1.6) ; conversion (question 1.7) ; cumul, à 50 % pour ATTELVIA ; éliminations (question 1.8) ; écarts d'évaluation et d'acquisition (question 1.9) ; **contrôle du passage des résultats**, **avant** le partage entre le groupe et les minoritaires et l'établissement des états (question 1.10) [S F04 § 1]. Chaque ligne renvoie à une écriture : un écart non expliqué signale une écriture oubliée ou déséquilibrée. Le même contrôle, appliqué aux capitaux propres, est le contrôle par l'actif net de la question 1.10 c.

**Réponses tolérées** : BALADÈNE retenue pour 240 000 € avec une ligne « résultat antérieur à l'entrée » de + 40 000 € ; dividendes présentés en deux lignes.

**Erreurs fréquentes** : partir de 100 % du résultat d'ATTELVIA ; oublier l'amortissement de l'écart d'acquisition ; ajouter les ventes internes comme des lignes de passage ; situer le contrôle après la publication (`JUR-G01`, `JUR-F02`).

**Références** : ANC 2020-01, art. 211-10, 221-3, 251-1, 251-2 [V p. 16, 19, 45] ; F04 § 1.

---

### 1.12 Annexe

#### a. Chiffre d'affaires par activité et par zone (2 pts)

Ventilation minimale exigée : chiffre d'affaires net par secteur d'activité **et** par zone géographique [V art. 282-10, p. 77 ; F14 § 1.4, § 24.1], selon la segmentation de l'organisation interne (deux activités suivies par le directoire) [V art. 282-9]. Montants **consolidés** : ventes internes éliminées, ATTELVIA à 50 %, BALADÈNE depuis le 01/04/2026, FOURGALIS Australia au cours moyen (14 850 000 / 1,65 = 9 000 000 €).

| Activité | Calcul | Montant | % |
|---|---|---:|---:|
| Fabrication et vente de véhicules | 47 800 000 + (9 000 000 – 7 200 000) + 9 000 000 + 50 % × (8 000 000 – 2 400 000) | 61 400 000 | 95,9 |
| Location pour les événements | BALADÈNE, du 01/04 au 31/12/2026 | 2 600 000 | 4,1 |
| **Total** | | **64 000 000** | **100** |

| Zone | Calcul | Montant | % |
|---|---|---:|---:|
| France | 31 000 000 + 1 800 000 + 50 % × 4 400 000 + 2 600 000 | 37 600 000 | 58,8 |
| Reste de l'Europe | 16 800 000 + 50 % × 1 200 000 | 17 400 000 | 27,2 |
| Australie | 14 850 000 AUD / 1,65 | 9 000 000 | 14,1 |
| **Total** | | **64 000 000** | **100** (arrondis) |

Les ventes d'ATTELVIA au carrossier coassocié sont des ventes à un client extérieur au groupe (question 1.8).

- Barème : activités (0,75), zones (0,75), pourcentages et rapprochement avec le chiffre d'affaires consolidé (0,5).

#### b. Informations de l'annexe ; IFRS 8 (2,5 pts)

- **Périmètre et méthodes (1).** *Proposition de note* : « Les comptes consolidés de 2026 sont établis selon le règlement ANC n° 2020-01. Sont intégrées globalement les sociétés contrôlées de manière exclusive : TÔLÉRAC (Montpon-Ménestérol, 80 %), FOURGALIS Australia Pty Ltd (Ballarat, Australie, 90 %) et BALADÈNE (Lalinde, 75 %, depuis le 1er avril 2026). ATTELVIA (Neuvic, 50 %), dirigée avec un carrossier industriel en vertu d'un pacte qui exige l'unanimité pour les décisions essentielles, est contrôlée conjointement et intégrée proportionnellement, à 50 %. La participation de 12 % dans la société organisatrice du salon régional, sur laquelle le groupe n'exerce aucune influence notable, n'est pas consolidée. » [V art. 282-3, 282-4, p. 75 ; F14 § 10, § 19]. La note énonce aussi les méthodes retenues lorsqu'un choix existait : droits de mutation et frais d'actes inscrits au coût, amortissements dérogatoires éliminés [V art. 282-2 ; F14 § 10].
- **Écart d'acquisition de BALADÈNE (0,5).** Coût d'acquisition de 1 845 000 €, dont un complément de prix de 150 000 € payable en 2028 sous condition de chiffre d'affaires, jugé probable, et 45 000 € de frais nets d'impôt ; valeur d'entrée des actifs identifiés (parc de location réévalué de 160 000 €) ; écart d'acquisition de 810 000 €, durée d'utilisation limitée de dix ans fondée sur l'analyse de la clientèle, amortissement de 60 750 € en 2026, valeur nette de 749 250 € ; chiffre d'affaires (2 600 000 €) et résultat de BALADÈNE depuis l'entrée [V art. 282-7, 282-22, p. 76-83 ; F14 § 17, § 19].
- **Conversion (0,5).** FOURGALIS Australia, autonome, est convertie selon la méthode du cours de clôture (cours de clôture 1,70 AUD, cours moyen 1,65 AUD) ; écart de conversion de l'exercice – 120 000 €, dont – 108 000 € pour le groupe ; écart cumulé – 80 000 €, dont – 72 000 € en capitaux propres du groupe [V art. 282-21, p. 83 ; F14 § 15].
- **IFRS 8 (0,5).** Si ses actions étaient admises sur un marché réglementé, FOURGALIS présenterait ses **secteurs opérationnels**, définis par l'information que le directoire, principal décideur opérationnel, examine régulièrement, avec pour chacun un résultat sectoriel (et les actifs s'ils lui sont fournis) mesurés comme il les suit, et non la seule ventilation du chiffre d'affaires [V IFRS 8 § 5, 23, 25 ; F14 § 6]. Elle rapprocherait ces montants sectoriels des montants consolidés et donnerait des informations par zone géographique et sur les principaux clients [V IFRS 8 § 28, 32-34 ; F14 § 6, § 16].

**Réponses tolérées** : note sur le périmètre présentée sous forme de tableau ; IFRS 8 décrite sans les rapprochements, si l'approche de la direction et le résultat sectoriel sont cités.

**Erreurs fréquentes** : ventiler le chiffre d'affaires avant éliminations (72 400 000 €) ou avec 100 % d'ATTELVIA (76 400 000 € avant éliminations) ; reprendre le chiffre d'affaires annuel de BALADÈNE ; convertir le chiffre d'affaires australien au cours de clôture ; exiger d'un groupe non coté le résultat par secteur du règlement, réservé aux instruments négociés sur Euronext Growth (`JUR-F07`, `JUR-G01`).

**Références** : ANC 2020-01, art. 282-2 à 282-4, 282-7, 282-9, 282-10, 282-11, 282-21, 282-22 [V p. 75-83] ; IFRS 8 § 5, 23, 25, 28, 32-34 [V] ; F14 § 1.4, § 4, § 6, § 10, § 15, § 17, § 19, § 24.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Dissolution par confusion de patrimoine, sort des actifs et des dettes, différence avec une fusion simplifiée, texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur, conséquences pour les deux sociétés, sort fiscal du mali technique et du vrai mali | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Contrôle commun, valeur comptable, date des écritures, rôle de la valeur de 4 300 000 € | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 1,5 |
| 2.4 Éléments transmis (valeurs brutes, amortissements) et actif net transmis | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3 |
| 2.5 Mali, vrai mali, mali technique et sa justification | `1.2.e` Calculer et analyser le boni ou mali de fusion | 4 |
| 2.6 Affectation du mali technique et comptes | `1.2.e` | 2 |
| 2.7 Dépréciation, reprise des éléments transmis, annulation des actions | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 3,5 |
| 2.8 Détention de toutes les actions : aucune action émise, annulation ; comparaison avec un minoritaire | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 1,5 |
| 2.9 Confusion de la dette réciproque, frais, suivi du mali et des frais au 31/12/2027 | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 3 |
| 2.10 Note à Mme LABARTHÈTE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Nature de l'opération (2 pts)

- *Qualification et sort des actifs et des dettes (0,75 pt).* MYCORVÈNE, personne morale, détient **toutes les actions** de SEMÉLIANE. Sa décision d'associée unique entraîne la **dissolution sans liquidation** de SEMÉLIANE et la **transmission universelle de son patrimoine** à MYCORVÈNE, à l'issue du délai d'opposition des créanciers (ici le 30 avril 2027, aucun créancier ne s'étant opposé) [V C. civ. art. 1844-5, F02 § 1 ; PCG art. 710-2, F01 § 1]. Aucune liquidation n'a lieu : rien n'est vendu ni réglé. Le terrain, les serres, le matériel, les plants, les créances, la trésorerie et **toutes les dettes** de SEMÉLIANE deviennent ceux de MYCORVÈNE, qui se substitue à sa filiale envers ses clients, sa banque et ses fournisseurs ; SEMÉLIANE disparaît et ses actions sont annulées (2.8).
- *Différence avec une fusion simplifiée (0,75 pt).* La fusion simplifiée est une **fusion** : un projet (traité) en fixe les conditions, la société absorbante détenant en permanence toutes les actions de l'absorbée, sans approbation par les assemblées ni rapports sur le projet ; le traité peut prévoir une **date d'effet antérieure** à la réalisation, dans les limites légales [V C. com. L. 236-11 et L. 236-4, F01 § 1]. La dissolution par confusion de patrimoine résulte de la **seule décision de l'associée unique**, sans traité ; le code civil ne prévoyant pas d'effet antérieur, l'opération prend effet à la date de la transmission du patrimoine : MYCORVÈNE ne peut pas la faire partir du 1er janvier [V PCG art. 760-3, F01 § 1 et § 2.4]. Dans les deux cas, les écritures de MYCORVÈNE sont les mêmes : contrôle commun, valeur comptable, annulation des actions et mali [V art. 743-1, 760-1 et 760-2, F01 § 1].
- *Texte comptable (0,5 pt).* L'opération est enregistrée dans les comptes individuels de MYCORVÈNE selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui vise les fusions et les confusions de patrimoine [V art. 710-1 et 710-2, F01 § 1] ; le chapitre propre aux dissolutions par confusion de patrimoine renvoie aux règles du boni et du mali des fusions [V art. 760-1 à 760-3].

---

### 2.2 Régime fiscal (2,5 pts)

- *Régime applicable (0,75 pt).* Fiscalement, la dissolution sans liquidation d'une société dont une société soumise à l'impôt sur les sociétés détient toutes les actions est une **fusion** : la société dissoute transmet l'ensemble de son patrimoine à l'associée unique, l'échange des actions détenues par celle-ci n'ayant pas lieu [V CGI art. 210-0 A, I, 1° a et 3° ; BOI-IS-FUS-10-20-10 § 30 à 60, F02 § 1]. Les deux sociétés étant soumises à l'impôt sur les sociétés, le **régime de faveur** s'applique, sauf option pour le droit commun, que MYCORVÈNE n'a pas exercée (annexe 2.4) [V BOI-IS-FUS-10-10-10 § 10 et 20, F02 § 1] ; l'opération répond à un motif économique (simplification de l'organisation après la perte d'un client) [V CGI art. 210-0 A, III].
- *Conséquences pour SEMÉLIANE et pour MYCORVÈNE (0,5 pt).* Les plus-values latentes sur le terrain, les serres, les plants et le fonds commercial **ne sont pas imposées** chez SEMÉLIANE, qui reste imposée sur le résultat de sa dernière période (180 000 € après impôt, du 1er janvier au 30 avril 2027) [V CGI art. 210 A-1 ; BOI-IS-FUS-10-20-30 § 210, F02 § 2]. En contrepartie, MYCORVÈNE calculera la plus-value d'une cession future du terrain d'après sa **valeur fiscale chez SEMÉLIANE**, poursuit les amortissements des serres et du matériel sur leurs valeurs d'origine et reprend les plants pour leur valeur fiscale : leur vente sera imposée chez elle sur cette base [V CGI art. 210 A-3 c et e, F02 § 2 et § 2 ter ; F01 § 3.2]. L'impôt n'est pas supprimé mais reporté. Sous le droit commun, SEMÉLIANE aurait été imposée comme en cas de cessation d'entreprise, plus-values latentes comprises [V BOI-IS-FUS-10-10-20 § 10 et 20].
- *Mali technique (0,5 pt).* Sous le régime de faveur, le mali technique **ne peut donner lieu à aucune déduction** : son amortissement (serres), sa sortie avec les plants vendus et une éventuelle dépréciation seront **réintégrés** au résultat imposable, parce qu'il représente des plus-values qui n'ont pas été imposées chez SEMÉLIANE [V CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 130 et 150, F02 § 2 ter].
- *Vrai mali (0,75 pt).* Les actions SEMÉLIANE sont des titres de participation détenus depuis plus de deux ans (1er juillet 2023 – 30 avril 2027) : le vrai mali est en principe une **moins-value à long terme**, sous réserve que MYCORVÈNE démontre la **réalité de la perte** (actions acquises dans des conditions normales, actif net réel reçu, 4 300 000 €, inférieur au prix de 4 800 000 €) [V BOI-IS-FUS-10-50-20 § 50 et 60, F02 § 2 ter]. Or les moins-values à long terme sur titres de participation ne s'imputent que sur les plus-values de même catégorie de l'exercice, et leur excédent n'est ni imputable ni reportable [V CGI art. 219, I-a quinquies, F02 § 2 ter]. MYCORVÈNE ne réalisant aucune plus-value de ce type en 2027 (annexe 2.4), les **500 000 € sont réintégrés** : le vrai mali ne réduit pas non plus l'impôt.

---

### 2.3 Contrôle et base d'évaluation (1,5 pt)

- *Contrôle (0,5 pt).* MYCORVÈNE détient 100 % des droits de vote de SEMÉLIANE : elle la **contrôle de manière exclusive** avant l'opération, qui est donc réalisée **sous contrôle commun** [V PCG art. 741-1 et 741-2, F01 § 2.1]. Le contrôle s'apprécie entre personnes morales : la famille LABARTHÈTE n'intervient pas dans l'analyse.
- *Base d'évaluation et date (0,5 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable** [V art. 743-1, F01 § 2.3] ; une dissolution par confusion de patrimoine étant toujours réalisée entre sociétés sous contrôle commun, les éléments de SEMÉLIANE sont **toujours transmis à leur valeur comptable**, et l'exception de l'actif net comptable insuffisant ne s'y applique pas [V art. 760-1 et 743-3, F01 § 2.4]. Faute d'effet antérieur, MYCORVÈNE enregistre l'opération le **30 avril 2027**, date de la transmission du patrimoine, sur la base du bilan de SEMÉLIANE à cette date [V art. 760-3].
- *Réponse sur la valeur de 4 300 000 € (0,5 pt).* Non : MYCORVÈNE ne peut pas reprendre les actifs de SEMÉLIANE à leur valeur actuelle, la valeur comptable s'imposant. La valeur de 4 300 000 € ne sert qu'à **décomposer le mali** : elle révèle la dépréciation des actions (vrai mali) et délimite les plus-values latentes qui forment le mali technique (2.5). Les plus-values latentes de SEMÉLIANE n'apparaissent dans les comptes de MYCORVÈNE qu'au travers du mali technique.

---

### 2.4 Actif net transmis à la valeur comptable (3 pts)

- *Éléments transmis (1,5 pt).* À la valeur comptable, MYCORVÈNE reprend les **valeurs brutes (d'origine) et les amortissements** de SEMÉLIANE, condition fiscale de l'admission des valeurs comptables [V art. 744-2 ; BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2] :

| Élément transmis | Valeur brute | Amortissements | Valeur comptable |
|---|---:|---:|---:|
| Terrain | 300 000 | | 300 000 |
| Serres et leurs installations | 2 400 000 | 900 000 | 1 500 000 |
| Matériel | 640 000 | 420 000 | 220 000 |
| Stock de jeunes plants | 480 000 | | 480 000 |
| Clients | 310 000 | | 310 000 |
| Banque | 450 000 | | 450 000 |
| **Total de l'actif** | **4 580 000** | **1 320 000** | **3 260 000** |
| Emprunt bancaire | | | – 380 000 |
| Fournisseurs (dont 35 000 dus à MYCORVÈNE) | | | – 160 000 |
| Dettes sociales et fiscales | | | – 120 000 |
| **Actif net transmis** | | | **2 600 000** |

- *Actif net transmis (1 pt).* 3 260 000 – 660 000 = **2 600 000 €**. La dette de 35 000 € envers MYCORVÈNE en fait partie : elle n'est éteinte qu'après la transmission, par confusion (2.9).
- *Contrôle (0,5 pt).* L'actif net transmis égale les capitaux propres de SEMÉLIANE : 1 000 000 + 1 420 000 + 180 000 = **2 600 000 €** ; SEMÉLIANE n'ayant ni provision réglementée ni subvention, aucun poste de capitaux propres n'est à reconstituer chez MYCORVÈNE. Les indemnités de fin de carrière ne sont pas ajoutées aux dettes : SEMÉLIANE ne les provisionne pas, et MYCORVÈNE non plus, ce qui dispense de tout ajustement de méthode [V art. 744-3, F01 § 3.2].

---

### 2.5 Mali, vrai mali et mali technique (4 pts)

- *Mali (0,75 pt).* Actif net reçu, à hauteur de la participation (100 %), moins valeur comptable des actions annulées : 2 600 000 – 4 800 000 = – **2 200 000 €**, soit un **mali de 2 200 000 €** [V art. 745-3, F01 § 5.3].
- *Vrai mali (0,75 pt).* La valeur de SEMÉLIANE au 30 avril 2027 (4 300 000 €) est inférieure au coût des actions (4 800 000 €) : le mali comprend une **dépréciation des actions** de 4 800 000 – 4 300 000 = **500 000 €**, le vrai mali, comptabilisée dans le **résultat financier** de 2027 [V art. 745-4, F01 § 5.3]. Elle est née de la perte du client jardinier au début de 2027 ; aucune dépréciation n'était nécessaire au 31 décembre 2026 (annexe 2.1).
- *Mali technique (0,75 pt).* 2 200 000 – 500 000 = **1 700 000 €**, soit aussi 4 300 000 – 2 600 000 : l'écart entre la valeur de SEMÉLIANE et son actif net comptable.
- *Justification par l'évaluation (1 pt).* Le mali technique correspond, à hauteur de la participation, aux plus-values latentes sur les éléments d'actif, **comptabilisés ou non**, déduction faite des **passifs non comptabilisés**, les plus-values des actifs revendus à brève échéance étant prises nettes d'impôt [V art. 745-4 et son IR 3, recueil ANC p. 398-399, F01 § 5.3 et § 5.4] :

| Élément (annexe 2.5) | Montant |
|---|---:|
| Plus-value latente sur le terrain (conservé) | 250 000 |
| Plus-value latente sur les serres (conservées) | 450 000 |
| Plus-value latente sur les jeunes plants, vendus en 2027, nette d'impôt : 120 000 × 75 % | 90 000 |
| Fonds commercial non comptabilisé | 1 145 000 |
| Indemnités de fin de carrière non provisionnées | – 80 000 |
| Impôt latent sur le terrain, les serres et les indemnités : 185 000 – 30 000 | – 155 000 |
| **Mali technique** | **1 700 000** |

- *Pourquoi le vrai mali est une perte et le mali technique non (0,75 pt).* Le vrai mali mesure la **part du prix payé en 2023 que SEMÉLIANE ne vaut plus** : MYCORVÈNE a perdu 500 000 € de valeur, qui passent en charges financières. Le mali technique, lui, a une **contrepartie économique** : MYCORVÈNE a payé les plus-values du terrain et des serres, la marge des plants et la clientèle de SEMÉLIANE, que la valeur comptable ne montre pas ; il n'est pas une perte mais un **complément de valeur des actifs reçus**, inscrit à l'actif et affecté aux éléments qui le justifient (2.6), puis amorti ou rapporté au résultat au rythme de ces actifs [V art. 745-5 à 745-7, F01 § 5.4 et § 5.5].

---

### 2.6 Affectation du mali technique (2 pts)

- *Plus-values retenues (1 pt).* Pour l'affectation, les plus-values des actifs **conservés** (terrain, serres) sont prises pour leur **montant brut**, même si l'impôt latent correspondant a réduit le mali technique ; celle des plants, **cédés à brève échéance**, pour son montant **net d'impôt** [V IR 3 sous l'art. 745-5, recueil ANC p. 399, F01 § 5.4] : 250 000 + 450 000 + 90 000 = **790 000 €**. Le matériel, sans plus-value, ne reçoit rien.
- *Comparaison et résidu (0,5 pt).* Le mali technique (1 700 000 €) **dépasse** la somme des plus-values latentes, estimées de manière fiable, sur les actifs identifiés hors fonds commercial (790 000 €) : chaque actif reçoit sa plus-value entière et le **résidu, 1 700 000 – 790 000 = 910 000 €, est affecté au fonds commercial** [V art. 745-5, F01 § 5.4]. Ce résidu est inférieur au fonds commercial évalué (1 145 000 €), parce que les indemnités de fin de carrière et l'impôt latent des actifs conservés (80 000 + 155 000 = 235 000 €) ont réduit le mali technique sans être imputés sur un actif.
- *Comptes (0,5 pt).* Compte propre à chaque catégorie d'actifs [V art. 745-6, F01 § 5.4] :

| Actif sous-jacent | Mali affecté | Compte |
|---|---:|---|
| Terrain | 250 000 | 2187 Mali de fusion sur actifs corporels |
| Serres | 450 000 | 2187 Mali de fusion sur actifs corporels |
| Stock de jeunes plants | 90 000 | 4781 Mali de fusion sur actif circulant |
| Fonds commercial | 910 000 | 2081 Mali de fusion sur actifs incorporels |
| **Total** | **1 700 000** | |

---

### 2.7 Écritures chez MYCORVÈNE au 30 avril 2027 (3,5 pts)

*F1 – Dépréciation des actions SEMÉLIANE (0,75 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68662 | Dotations pour dépréciation des éléments financiers – immobilisations financières | 500 000 | |
| 2961 | Dépréciations des titres de participation (actions SEMÉLIANE) | | 500 000 |
| | **Total** | **500 000** | **500 000** |

*F2 – Reprise des éléments transmis à leur valeur comptable (1,5 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 211 | Terrains (terrain de Thenon) | 300 000 | |
| 2131 | Bâtiments (serres et leurs installations), valeur brute | 2 400 000 | |
| 2154 | Matériels industriels (semis, rempotage, arrosage), valeur brute | 640 000 | |
| 355 | Produits finis (jeunes plants prêts à la vente) | 480 000 | |
| 411 | Clients de SEMÉLIANE | 310 000 | |
| 512 | Banques (compte de SEMÉLIANE) | 450 000 | |
| 2813 | Amortissements des constructions (serres) | | 900 000 |
| 2815 | Amortissements des installations, matériel et outillage industriels | | 420 000 |
| 164 | Emprunts auprès des établissements de crédit | | 380 000 |
| 401 | Fournisseurs (dont 35 000 dus à MYCORVÈNE) | | 160 000 |
| 43 | Sécurité sociale et autres organismes sociaux | | 70 000 |
| 44 | État et autres collectivités publiques | | 50 000 |
| 4561 | Associés – Comptes d'apport en société (actif net transmis par SEMÉLIANE) | | 2 600 000 |
| | **Total** | **4 580 000** | **4 580 000** |

*F3 – Annulation des actions SEMÉLIANE et mali technique (1,25 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société (actif net transmis) | 2 600 000 | |
| 2961 | Dépréciations des titres de participation (actions SEMÉLIANE) | 500 000 | |
| 2187 | Mali de fusion sur actifs corporels (terrain) | 250 000 | |
| 2187 | Mali de fusion sur actifs corporels (serres) | 450 000 | |
| 4781 | Mali de fusion sur actif circulant (jeunes plants) | 90 000 | |
| 2081 | Mali de fusion sur actifs incorporels (fonds commercial) | 910 000 | |
| 261 | Titres de participation (10 000 actions SEMÉLIANE) | | 4 800 000 |
| | **Total** | **4 800 000** | **4 800 000** |

Après F3, le compte 4561 est soldé, la dépréciation est reprise avec les actions annulées et le vrai mali reste dans le résultat financier par F1 [V F01 § 9].

---

### 2.8 Détention de toutes les actions (1,5 pt)

- *Aucune action émise (0,5 pt).* MYCORVÈNE ne peut se remettre ses propres actions en échange de celles qu'elle détient : **aucune action n'est émise**, il n'y a **ni augmentation de capital, ni prime de fusion**, ni soulte [V C. com. L. 236-3, II, 1° ; CGI art. 210-0 A, I, 3°, F01 § 1 et § 5.1]. Le capital de MYCORVÈNE reste de 1 500 000 €.
- *Sort des actions (0,5 pt).* La **totalité** de l'actif net reçu est « non rémunérée » : il remplace les 10 000 actions SEMÉLIANE, annulées pour leur valeur comptable (4 800 000 €) ; l'écart entre les deux montants est le mali (F3) [V art. 745-1 et 745-3, F01 § 5.1 et § 5.3]. Le compte 4561 ne sert que de compte de passage entre F2 et F3.
- *Avec un associé minoritaire (0,5 pt).* Si un tiers détenait une partie du capital de SEMÉLIANE, la dissolution par confusion de patrimoine serait impossible (les actions ne seraient plus réunies en une seule main) : il faudrait une fusion-renonciation. MYCORVÈNE émettrait des actions pour rémunérer la seule part de l'actif net revenant au minoritaire, calculées d'après une parité sur les valeurs réelles, avec augmentation de capital, prime de fusion et éventuellement une soulte ; seule sa propre quote-part d'actif net serait comparée à ses actions annulées pour déterminer le mali [V F01 § 4 et § 5.1].

---

### 2.9 Écritures complémentaires et suivi au 31 décembre 2027 (3 pts)

*F4 – 30 avril 2027 : extinction de la dette réciproque par confusion (0,75 pt)*

MYCORVÈNE devient à la fois créancière (créance clients de 35 000 €) et débitrice (dette fournisseurs reçue de SEMÉLIANE) de la même obligation : la confusion l'éteint [V C. civ. art. 1349, F01 § 8].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 401 | Fournisseurs (dette de SEMÉLIANE envers MYCORVÈNE, reçue) | 35 000 | |
| 411 | Clients (créance de MYCORVÈNE sur SEMÉLIANE) | | 35 000 |
| | **Total** | **35 000** | **35 000** |

*F5 – 30 avril 2027 : frais de l'opération (0,75 pt)*

MYCORVÈNE n'émet aucune action et n'a aucune prime : les frais ne peuvent être imputés sur une prime ; selon l'option retenue (annexe 2.6), ils sont inscrits en **frais d'établissement** [V PCG art. 212-9, F01 § 7].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2013 | Frais d'augmentation de capital et d'opérations diverses – fusions, scissions, transformations | 30 000 | |
| 44566 | TVA sur autres biens et services | 6 000 | |
| 512 | Banques | | 36 000 |
| | **Total** | **36 000** | **36 000** |

*F6 – 31 décembre 2027 : mali des jeunes plants vendus (0,5 pt)*

Le mali suit le sort de l'actif : les plants étant vendus, la quote-part de 90 000 € est rapportée au résultat, comme leur coût [V art. 745-7 et 745-10, F01 § 5.5].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 71355 | Variation des stocks de produits finis (mali des jeunes plants vendus) | 90 000 | |
| 4781 | Mali de fusion sur actif circulant (jeunes plants vendus) | | 90 000 |
| | **Total** | **90 000** | **90 000** |

*F7 – 31 décembre 2027 : amortissement du mali des serres (0,5 pt)*

Amorti comme les serres, sur leur durée restante, du 1er mai au 31 décembre 2027 : 450 000 / 15 × 8/12 = **20 000 €** [V art. 745-7, F01 § 5.5].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles | 20 000 | |
| 28187 | Amortissement du mali de fusion sur actifs corporels (serres) | | 20 000 |
| | **Total** | **20 000** | **20 000** |

*F8 – 31 décembre 2027 : amortissement des frais d'établissement ; autres quotes-parts (0,5 pt)*

30 000 / 5 × 8/12 = **4 000 €**.

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68111 | Dotations aux amortissements des immobilisations incorporelles et frais d'établissement | 4 000 | |
| 2801 | Amortissements des frais d'établissement | | 4 000 |
| | **Total** | **4 000** | **4 000** |

Aucune écriture pour les quotes-parts affectées au **terrain** (250 000 €), non amortissable comme le terrain, et au **fonds commercial** (910 000 €), présumé avoir une durée d'utilisation non limitée [V art. 214-3 et 745-7, F01 § 5.5]. Aucune dépréciation : les valeurs actuelles du terrain (550 000 € = 300 000 + 250 000), des serres (1 900 000 € > 1 433 333 + 430 000 = 1 863 333 €, valeur nette des serres après 100 000 × 8/12 = 66 667 € d'amortissement de 2027, mali net de 450 000 – 20 000) et du fonds commercial (1 145 000 € > 910 000 €) couvrent leur valeur nette comptable augmentée du mali (annexe 2.6) [V art. 745-8].

---

### 2.10 Note à Mme LABARTHÈTE, présidente de MYCORVÈNE (2 pts)

**Objet : effets de la dissolution de SEMÉLIANE sur les comptes de MYCORVÈNE**

- *Bilan au 30 avril 2027 (0,75 pt).* Les actions SEMÉLIANE (4 800 000 €) disparaissent de l'actif. Elles sont remplacées par les actifs de SEMÉLIANE à leurs valeurs comptables (3 260 000 €), par **1 700 000 € de malis** inscrits à l'actif (terrain et serres 700 000 €, plants 90 000 €, fonds commercial 910 000 €) et par les frais d'établissement (30 000 €) ; la créance de 35 000 € que MYCORVÈNE détenait sur sa filiale s'éteint par confusion avec la dette reçue. Au passif, MYCORVÈNE reprend les dettes de SEMÉLIANE (660 000 €, dont 35 000 € éteints par confusion), dont un emprunt de 380 000 €. Le total du bilan passe de 9 600 000 € à 9 600 000 – 4 800 000 + 3 260 000 + 1 700 000 – 35 000 = **9 725 000 €** ; les capitaux propres baissent du vrai mali, de 6 400 000 € à **5 900 000 €**, le capital restant inchangé.
- *Résultat comptable et résultat imposable de 2027 (0,75 pt).* L'opération pèse sur le résultat de 2027 : vrai mali 500 000 € (résultat financier), mali des plants vendus 90 000 €, amortissement du mali des serres 20 000 €, amortissement des frais 4 000 €, soit **614 000 €** de charges ; la marge des plants vendus et l'activité de Thenon entrent, à partir du 1er mai, dans le résultat de MYCORVÈNE. Fiscalement, l'opération relève du régime de faveur : les **610 000 €** de vrai mali et de mali technique (500 000 + 90 000 + 20 000) sont **réintégrés**, le mali technique n'étant jamais déductible et le vrai mali, moins-value à long terme sur titres de participation, ne trouvant aucune plus-value à compenser. La vente des plants est imposée sur leur valeur fiscale chez SEMÉLIANE.
- *Ce que révèle l'importance du mali technique (0,5 pt).* Le mali technique (1 700 000 €) représente 65 % de l'actif net comptable transmis : en 2023, MYCORVÈNE a payé SEMÉLIANE bien au-dessus de sa valeur comptable, pour ses plus-values latentes (terrain, serres, plants) et surtout pour sa clientèle et son savoir-faire (910 000 € au fonds commercial). Ce montant n'est pas une perte, mais il devra être justifié à chaque clôture : si la perte du client jardinier réduisait encore la valeur du fonds commercial, la quote-part de 910 000 € serait dépréciée, sans économie d'impôt.

---

### Réponses tolérées
- **2.1** : différence avec la fusion simplifiée limitée à l'absence de traité et de date d'effet antérieure : accordée ; renvoi au titre VII sans citation du règlement : accordé.
- **2.2** : vrai mali présenté comme non déductible sans l'analyse de la moins-value à long terme, mais avec l'hypothèse de l'annexe 2.4 : 0,5 sur 0,75 ; sort du mali technique justifié par la seule règle de non-déduction : 0,25 sur 0,5.
- **2.4** : éléments présentés en valeurs nettes, si le candidat précise que MYCORVÈNE reprend les valeurs brutes et les amortissements : 1 sur 1,5.
- **2.5** : mali technique justifié par la seule différence 4 300 000 – 2 600 000, sans décomposition : 0,25 sur 1 ; décomposition avec la plus-value brute des plants et l'impôt latent total (120 000 et – 185 000, même total de 1 700 000 €) : accordée, le traitement net d'impôt des plants étant noté en 2.6.
- **2.6** : plus-value des plants retenue brute (120 000 €, résidu 880 000 €), appliquée de façon cohérente dans tout le dossier : 1 sur 2 ; les écritures et le suivi sont alors notés en cohérence (mali sur plants 120 000 €).
- **2.7** : présentation abrégée du vrai mali dans F3 (68662 débité de 500 000 € et 261 crédité de 4 800 000 €, sans F1) : accordée [F01 § 9] ; reprise directe des éléments contre 261 sans compte 4561 : accordée si le mali et son affectation sont justes ; serres en 2135 ou 2181, dettes sociales et fiscales en comptes détaillés (421, 431, 444…) : accordés.
- **2.9** : frais enregistrés en charges (6226) avec la justification de l'absence de prime : 0,5 sur 0,75 (l'énoncé fixait l'option) ; F8 omise : 0,25 sur 0,5 si l'absence d'écriture pour le terrain et le fonds commercial est justifiée.
- **2.10** : toute présentation exacte et cohérente.

### Erreurs fréquentes (rapports du jury)
- `JUR-R02` Mali mal calculé ou non analysé : mali technique égal à tout le mali (2 200 000 €), vrai mali oublié ; mali technique calculé avec les plus-values brutes sans déduire l'impôt latent et les indemnités (1 885 000 € ou 1 965 000 €) ; résidu affecté au fonds commercial égal au fonds évalué (1 145 000 €).
- `JUR-R04` Suivi du mali mal traité alors que l'annexe 2.7 donnait la règle : mali des serres amorti sur douze mois (30 000 €), mali du terrain ou du fonds commercial amorti, mali des plants laissé à l'actif.
- `JUR-R05` Adaptation insuffisante à la dissolution par confusion de patrimoine : actions émises par MYCORVÈNE, prime de fusion constatée, frais imputés sur une prime inexistante ; effet au 1er janvier 2027.
- `JUR-F04` F1 à F8 non vérifiées (égalité des débits et des crédits).
- `JUR-F07` Annexes mal exploitées : dette de 35 000 € laissée au bilan, option des frais ignorée, indemnités de fin de carrière ajoutées aux dettes transmises.
- Propres au cas : actifs repris à la valeur de 4 300 000 € ; immobilisations reprises pour leur valeur nette sans leurs amortissements ; vrai mali inscrit dans un compte de mali à l'actif ou en charges exceptionnelles ; vrai mali présenté comme déductible en 2027.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. civ. art. 1844-5 ; PCG art. 710-1, 710-2 | Dissolution sans liquidation, transmission universelle du patrimoine à l'associée unique personne morale à l'issue du délai d'opposition ; champ du titre VII | [V] | F02 § 1 ; F01 § 1 |
| C. com. L. 236-11, L. 236-3 (II, 1°), L. 236-4 | Fusion simplifiée, absence d'échange des actions détenues par l'absorbante, date d'effet | [V] (ordonnance n° 2023-393) | F01 § 1 et § 5.1 |
| PCG art. 741-1, 741-2, 743-1, 743-3, 744-2, 744-3, 760-1 à 760-3 | Contrôle commun, valeur comptable toujours retenue pour une confusion de patrimoine, exception exclue, absence d'effet antérieur, reprise des valeurs de la société dissoute | [V] p. 82-86 et 90-91 ; 760-1 à 760-3 relus le 01/01/2027 | F01 § 2 et § 3.2 |
| BOI-IS-FUS-10-20-40-20 § 170-180 | Reprise des valeurs brutes et des amortissements | [V] | F01 § 3.2 |
| PCG art. 745-1, 745-3, 745-4 et IR 3 (recueil ANC 2026, p. 398-399) | Mali, mali technique (plus-values latentes nettes des passifs non comptabilisés, actifs revendus à brève échéance nets d'impôt), vrai mali en résultat financier | [V] | F01 § 5.3 |
| PCG art. 745-5, 745-6 et IR 3 (recueil ANC 2026, p. 399) | Affectation aux actifs puis résidu au fonds commercial ; plus-values brutes pour les actifs conservés, nettes d'impôt pour les actifs cédés à brève échéance ; comptes 2081, 2187, 4781 | [V] relus le 01/01/2027 | F01 § 5.4 |
| PCG art. 214-3, 745-7, 745-8, 745-10 | Suivi du mali : amortissement et sortie comme l'actif sous-jacent ; fonds commercial à durée non limitée ; dépréciation | [V] | F01 § 5.5 |
| PCG art. 212-9 | Frais sans prime : frais d'établissement ou charges | [V] | F01 § 7 |
| C. civ. art. 1349 | Extinction de la créance et de la dette réciproques par confusion | [V] | F01 § 8 |
| CGI art. 210-0 A (I, 1° a, 3°, III), 210 A (1 et 3 c, d, e) ; BOI-IS-FUS-10-10-10 § 10-20, 10-20-10 § 30-60 ; 10-20-30 § 210 | Dissolution par confusion assimilée à une fusion, régime de faveur sauf option, effets pour les deux sociétés | [V] | F02 § 1 et § 2 |
| CGI art. 210 A-1 (al. 3), 219 I-a quinquies ; BOI-IS-FUS-10-50-20 § 50, 60, 130, 150 | Mali technique non déductible ; vrai mali : moins-value à long terme, réalité de la perte, imputation sur les seules plus-values de même catégorie | [V] | F02 § 2 ter |
| Comptes 4561, 68662, 71355 | Compte de passage (fixé par l'énoncé), dotation du vrai mali, sortie du mali des produits finis vendus | Convention de rédaction, écrite dans l'énoncé pour 4561 | F01 § 9 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Expert-comptable et commissaire aux comptes ; tenue de la comptabilité refusée | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Seuils ; décision collective ; six exercices ; fin de l'obligation | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Cadeaux et faveurs ; intérêt personnel et familiarité ; mesures | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative aux déclarations de la direction ; déclarations demandées ; refus | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilités civile, pénale et professionnelle | `3.1.e` Mise en cause de la responsabilité | 1 |
| 3.6 Assurance raisonnable ; limites de l'audit ; ni viabilité ni qualité de la gestion | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Informations auprès des tiers ; confirmations de la banque et de la Région ; objection | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Capitaux propres : risques et assertions ; risque inhérent et risque lié au contrôle ; seuil | `3.2.c` Approche par les risques | 2,5 |
| 3.9 Procédures ; anomalie de classement de la subvention ; écritures ; incidences | `3.2.d` Démarche d'audit | 4 |
| 3.10 Certification sans réserve ; justification des appréciations ; observation | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Norme volontaire ; horizons de temps ; informations prospectives ; estimations (annexe 3.5 § 3 et § 4) | `3.3.a` Contexte et normes de durabilité | 3 |
| 3.12 Double matérialité ; antibiorésistance, déchets, déplacements ; comparabilité et vérifiabilité | `3.3.b` Principes de construction du reporting | 3,5 |
| 3.13 Objectifs ; assurance limitée ; axes de la mission légale ; indépendance | `3.4.a` Objectifs de la mission et nature de l'assurance | 1,5 |
| 3.14 Procédures ; recalculs par clinique ; importance de l'écart | `3.4.b` Démarche | 2,5 |
| 3.15 Avis de conformité après correction ; réserve en cas de refus ; comparaison avec l'opinion | `3.4.c` Portée des avis | 1,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 « Puisque vous êtes déjà là » (1,5 pt)

**Deux professions, deux cadres (0,75 pt)**

| | Expert-comptable | Commissaire aux comptes |
|---|---|---|
| Conditions d'exercice | Inscription au **tableau de l'ordre** ; diplôme d'expertise comptable (ou voies dérogatoires), honorabilité, moralité [V ord. 45-2138 art. 3] | Inscription sur la **liste** tenue par la H2A ; stage de trois ans, certificat d'aptitude aux fonctions de commissaire aux comptes ou diplôme d'expertise comptable, honorabilité ; serment devant la cour d'appel ; formation continue [V L. 821-13 I, L. 821-14, L. 821-23, L. 821-24] |
| Instances | **Ordre des experts-comptables** : conseils régionaux (tableau, surveillance de l'exercice, conciliation), conseil national [V ord. art. 1, 28, 31, 33] | **H2A**, autorité publique indépendante (inscription, normes, contrôles, sanctions) ; **CNCC**, qui représente la profession ; **compagnies régionales** [V L. 820-1 I, L. 821-12] |
| Champ d'intervention | Mission **contractuelle** : tenir, centraliser, arrêter, réviser et apprécier les comptabilités ; consultations fiscales ou sociales pour les entreprises dont il tient la comptabilité [V ord. art. 2, 22] | **Missions légales** (certification des comptes, avec une assurance raisonnable) et **prestations** [V L. 821-2 III-IV, L. 821-3, L. 821-53] |
| Indépendance | Indépendance d'esprit, compatible avec la tenue des comptes du client [V décret 2012-432 art. 145-146] | Condition de la mission, appréciée en réalité et **en apparence** ; autorévision interdite [V code de déontologie art. 5 ; L. 821-28 IV] |

SORBÉRAC, inscrit au tableau et sur la liste, peut exercer les deux métiers, mais pas auprès de la même entité pour ces travaux [V ord. art. 22 : fonctions de commissaire aux comptes permises à l'expert-comptable dans les conditions du livre VIII].

**La demande de la présidente (0,75 pt)**
- Tenir la comptabilité d'ANIMAVÈZE et établir ses déclarations fiscales, c'est produire les comptes et les montants d'impôt que le cabinet devrait ensuite certifier : le commissaire aux comptes se prononcerait sur des éléments résultant de **prestations fournies par la société à laquelle il appartient** (risque d'**autorévision**) [V code de déontologie art. 5 II].
- Hors entité d'intérêt public, le commissaire aux comptes ne peut accepter ou poursuivre la certification en cas de risque d'autorévision **sans mesure de sauvegarde appropriée** [V L. 821-28 IV]. Confier les travaux à un autre département ou à une autre équipe ne supprime pas le risque : la prestation serait fournie par SORBÉRAC lui-même [S, F10 § 35].
- Réponse : **refuser** par écrit et documenter l'analyse [V A. 821-55 § 41-43] ; ANIMAVÈZE confie sa comptabilité à un autre expert-comptable, ou la fait tenir par ses salariés ; le cabinet contrôlera ensuite ces travaux. Une acceptation l'obligerait à mettre fin à sa mission de certification [V code de déontologie art. 5 III].

**Réponses tolérées**
- Une réponse qui qualifie les déclarations fiscales d'autorévision « indirecte », en expliquant leur lien avec la charge d'impôt des comptes : points complets.

**Erreurs fréquentes**
- Accepter en proposant de séparer les équipes du cabinet (`JUR-A03`).
- Appliquer à l'expert-comptable l'exigence d'indépendance du commissaire aux comptes, ou l'inverse (`JUR-A03`).
- Confondre la H2A, autorité publique, et la CNCC, qui représente la profession (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Ord. 45-2138 art. 1, 2, 3, 22, 28, 31, 33 ; décret 2012-432 art. 145-146 | Expert-comptable : conditions, instances, champ, indépendance | [V] | F09 § 1, § 2 ; F10 § 3, § 4.3 |
| C. com. L. 820-1 I, L. 821-2, L. 821-3, L. 821-12 à L. 821-14, L. 821-23, L. 821-24, L. 821-28 IV ; code de déontologie art. 5 ; A. 821-55 § 41-43 | Commissaire aux comptes : conditions, instances, missions ; autorévision | [V] ; application à la tenue des comptes et aux déclarations fiscales : [S] | F09 § 3.1, § 3.2, § 34, § 56 ; F10 § 3, § 21, § 35, § 48 |

### 3.2 La désignation de SORBÉRAC (1,5 pt)

**L'obligation (0,75 pt)**
- ANIMAVÈZE suit les règles des sociétés par actions simplifiées (hypothèse) : elle doit désigner un commissaire aux comptes si elle dépasse, **à la clôture d'un exercice**, deux des trois seuils : total du bilan **5 000 000 €**, chiffre d'affaires hors taxes **10 000 000 €**, **50** salariés en moyenne [V L. 227-9-1 al. 2, D. 227-1, D. 221-5].

| Clôture | Total du bilan | Chiffre d'affaires HT | Salariés | Critères dépassés |
|---|---:|---:|---:|---:|
| 31/12/2024 | 4 680 000 | 9 620 000 | 57 | 1 |
| 31/12/2025 | **5 340 000** | 9 960 000 | **63** | **2** |
| 31/12/2026 | 6 200 000 | 11 400 000 | 68 | 3 |

- À la clôture de 2025, deux critères sont dépassés : la désignation est **obligatoire**, même si le chiffre d'affaires reste sous son seuil ; le Dr DUBREUILH se trompe en croyant qu'il en faudrait trois.

**La décision collective du 20/05/2026 (0,5 pt)**
- **Organe** : dans une SAS, la nomination des commissaires aux comptes, attribution de l'assemblée d'une SA, est exercée **collectivement par les associés**, dans les conditions des statuts [V L. 227-9 al. 1-2 ; L. 821-40 I] : la décision collective qui statue sur les comptes de 2025 est compétente.
- **Durée** : **six exercices** (2026 à 2031) ; les fonctions expirent après la décision qui statuera sur les comptes de 2031 [V L. 821-44 al. 1]. La faculté de limiter le mandat à trois exercices n'est ouverte qu'à une désignation volontaire ou fondée sur les règles du petit groupe [V L. 821-46] : elle ne l'est pas ici.
- Aucun suppléant n'est requis, SORBÉRAC étant une société à plusieurs associés [V L. 821-40 I al. 3].

**La fin du mandat (0,25 pt)** : le mandat va à son terme. Repasser sous les seuils en 2027 ne permet pas d'y mettre fin ; la société ne serait plus tenue de désigner un commissaire aux comptes, **à l'expiration du mandat**, que si elle n'avait pas dépassé deux des trois critères **pendant les deux exercices précédant cette expiration**, soit 2030 et 2031 [V D. 227-1 al. 3, D. 221-5 al. 2]. Une fin anticipée supposerait un relèvement judiciaire pour faute ou empêchement, ou une démission pour motif légitime [V L. 821-50 ; code de déontologie art. 28].

**Réponses tolérées**
- Une réponse qui fonde la règle de désignation sur une hypothèse relative aux sociétés d'exercice libéral, si elle est écrite : points complets.

**Erreurs fréquentes**
- Exiger le dépassement des trois seuils, ou retenir les anciens seuils (`JUR-A01`).
- Admettre un mandat de trois exercices ou une fin de mandat dès que les seuils ne sont plus dépassés (`JUR-A01`).
- Comparer les seuils sans chiffres (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 227-9, L. 227-9-1, D. 227-1, D. 221-5, L. 821-40 I, L. 821-44, L. 821-46, L. 821-50 ; code de déontologie art. 28 | Seuils ; décision collective ; six exercices ; fin de l'obligation ; fin anticipée | [V] (L. 227-9-1, D. 227-1, D. 221-5 et L. 821-46 relus le 01/01/2027) ; règle de la SAS appliquée à la SELAS : hypothèse | F09 § 3.3 à § 3.7, § 21, § 31, § 56 |

### 3.3 Soins gratuits et remise de 30 % (1,5 pt)

**Analyse (1 pt)**
- Le commissaire aux comptes, la société de commissaires aux comptes, les membres de sa direction et les associés et salariés qui participent à la mission, ainsi que leurs proches, ne peuvent **solliciter ou accepter des cadeaux**, pécuniaires ou non, **ou des faveurs** de l'entité certifiée, au-delà d'un plafond fixé par arrêté [V code de déontologie art. 14 I]. Les avantages proposés et les soins reçus dépassent ce plafond (hypothèse).
- **Soins gratuits et remise permanente** pour les animaux de l'équipe : faveurs durables, accordées « pour remercier » le cabinet ; la remise ferait aussi des soins une relation d'affaires **hors des conditions du marché**, qui constitue un lien professionnel incompatible [V code de déontologie art. 34 ; S, F10 § 38].
- **Soins du chien de Mme BOURNAZEL** (480 €, sans facture, sur demande de la présidente) : faveur déjà acceptée par l'associée **signataire**. Elle crée une menace d'**intérêt personnel** (obligée envers la présidente) et de **familiarité**, qui peut faire douter de son impartialité aux yeux d'un tiers objectif, raisonnable et informé, au moment où elle doit apprécier le classement de la subvention et les opérations sur le capital préparées par la présidente seule [V code de déontologie art. 4, 5 ; A. 821-55 § 03, § 11].

**Mesures (0,5 pt)**
- **Refuser par écrit** les soins gratuits et la remise ; les membres de l'équipe peuvent rester clients d'ANIMAVÈZE aux **tarifs habituels**, opération courante aux conditions du marché [S, F10 § 24].
- **Régulariser** : Mme BOURNAZEL règle les soins de septembre au tarif de la clinique (480 €) et ANIMAVÈZE émet la facture.
- **Sauvegardes** appréciées et documentées : travaux non encore commencés ; revue des travaux sur les points sensibles (subvention, capitaux propres) par un associé étranger à la mission ; si la menace n'était pas ramenée à un niveau suffisamment faible, changement de signataire, voire fin de la mission [V A. 821-55 § 27-30, § 41-43 ; code de déontologie art. 5 III].

**Réponses tolérées**
- Une analyse fondée sur le seul intérêt personnel, si les mesures sont adaptées : points complets.

**Erreurs fréquentes**
- Admettre la remise au motif qu'elle est accordée à titre personnel et non au cabinet (`JUR-A03`).
- Oublier la régularisation des soins déjà reçus (`JUR-A05`).
- Réciter des principes sans les appliquer (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 14 I, 34 ; A. 821-55 § 03, § 11, § 27-30, § 41-43 | Cadeaux et faveurs ; relation hors conditions de marché ; impartialité ; sauvegardes ; documentation | [V] ; plafond : hypothèse ; qualification : [S] | F10 § 4.1, § 15, § 24, § 38, § 48 |

### 3.4 La norme relative aux déclarations de la direction (1,5 pt)

**La norme et ses principes (0,75 pt)**
- Norme pertinente : la NEP relative aux **déclarations de la direction**. Ces déclarations sont des **éléments collectés** sur lesquels le commissaire aux comptes fonde son opinion ; sur des éléments significatifs, il recherche des éléments qui les **corroborent** et apprécie leur cohérence ; une déclaration incohérente appelle d'autres procédures [V NEP déclarations § 1, § 4-5].
- Il demande au **représentant légal** une formulation **écrite** des déclarations nécessaires, notamment sur les anomalies non corrigées (avec leur état), les estimations et l'absence d'événements postérieurs à traiter, sous forme d'une **lettre d'affirmation** datée au plus près de la signature du rapport et jamais après [V § 6-10 ; NEP anomalies § 17].
- Les déclarations **complètent** les autres éléments sans les remplacer : « vous aurez tous nos documents » ne dispense pas de la lettre, qui porte sur ce que les documents ne prouvent pas, comme l'exhaustivité des informations transmises.

**Les déclarations demandées à ANIMAVÈZE (0,5 pt)**
- Tous les documents, procès-verbaux et informations ont été communiqués ; toutes les opérations sont enregistrées.
- Augmentation de capital : aucun engagement particulier envers la Dr REYNAL et le Dr MALBEC (rachat de leurs actions, garantie de prix ou de dividende) en dehors des décisions collectives.
- Subvention : la condition de conservation des équipements sera respectée ; aucune autre aide ni condition.
- Anomalie non corrigée (honoraires de remplaçants, 6 400 €) jugée non significative, avec l'état joint.
- Aucun événement postérieur à la clôture appelant une écriture ou une information.

**Si la présidente maintient son refus (0,25 pt)** : le cabinet s'enquiert des raisons et en tire les conséquences sur son opinion [V NEP déclarations § 13] : faute d'éléments suffisants sur des assertions que seules les déclarations étayent, il ne peut conclure : **limitation**, qui conduit à une réserve pour limitation ou, si le refus fait douter de l'ensemble des déclarations, à une **impossibilité de certifier** [V NEP rapport § 11, § 14 ; S, F11 § 27]. La lettre a finalement été signée le 22/03/2027.

**Réponses tolérées**
- La mention de la lettre de mission, qui annonce la demande de confirmation écrite : sans points supplémentaires.

**Erreurs fréquentes**
- Présenter la lettre d'affirmation comme une formalité qui remplace les contrôles (`JUR-A01`).
- Conclure à un refus de certifier pour désaccord (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP déclarations § 1, § 4-10, § 13 ; NEP anomalies § 17 ; NEP rapport § 11, § 14 | Déclarations ; corroboration ; lettre d'affirmation ; refus | [V] ; application : [S] | F11 § 7, § 8.1, § 12.3, § 14.1, § 27, § 58 |

### 3.5 « Que risqueriez-vous vraiment ? » (1 pt)

| Responsabilité | Conditions et sanctions | Application |
|---|---|---|
| **Civile** (0,5 pt) | Responsabilité envers la société **et les tiers** pour les conséquences dommageables des **fautes et négligences** ; la victime établit une **faute**, un **préjudice** et un **lien de causalité** ; réparation par des **dommages-intérêts** ; prescription de trois ans à compter du fait dommageable ou de sa révélation [V L. 821-37, L. 821-38, L. 225-254 ; S pour les trois conditions] | Certifier sans réserve une anomalie connue de 144 000 € (2,62 fois le seuil) serait une faute ; les associés qui distribueraient un dividende sur un résultat surévalué, ou qui fixeraient le prix des actions d'un vétérinaire entrant ou sortant d'après ces comptes, pourraient subir un préjudice. |
| **Pénale** (0,25 pt) | Délit de donner ou confirmer des **informations mensongères** sur la situation de la personne morale : cinq ans d'emprisonnement et 75 000 € d'amende [V L. 821-9] ; l'infraction suppose la conscience du caractère mensonger [S] | Le cabinet et Mme BOURNAZEL, signataire (toute personne exerçant la profession est visée), qui connaissent l'anomalie, confirmeraient sciemment un résultat inexact : le risque pénal est réel. |
| **Professionnelle** (0,25 pt) | Faute disciplinaire : manquement aux conditions légales d'exercice, négligence grave, fait contraire à la probité ou à l'honneur ; **sanctions professionnelles prononcées par la H2A** : avertissement, blâme, interdiction temporaire, radiation, sanctions pécuniaires [V L. 821-70 I, L. 821-71] | Une opinion contraire aux éléments réunis méconnaît les normes : le cabinet et Mme BOURNAZEL s'exposent à ces sanctions. |

Les trois responsabilités sont **indépendantes** et peuvent se cumuler ; la correction acceptée par la présidente les écarte.

**Réponses tolérées**
- Une réponse qui ne mentionne pas la prescription : points complets.

**Erreurs fréquentes**
- Confondre sanctions pénales, dommages-intérêts et sanctions professionnelles (`JUR-A01`).
- Soutenir que l'arrêté des comptes par la présidente exonère le commissaire aux comptes (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-38, L. 225-254, L. 821-9, L. 821-70 I, L. 821-71 | Responsabilités civile, pénale, professionnelle | [V] ; conditions de la responsabilité civile et élément intentionnel : [S] | F09 § 7, § 32 ; F10 § 9 |

### 3.6 « Sa certification garantit que tout est exact » (1,5 pt)

**L'assurance raisonnable (0,75 pt)**
- Le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine [V L. 821-53 al. 1]. Il formule une **opinion** après un audit [V NEP principes § 01].
- Cette opinion repose sur une **assurance raisonnable**, **élevée mais non absolue**, que les **comptes pris dans leur ensemble** ne comportent pas d'**anomalies significatives**, c'est-à-dire d'une importance telle qu'elles peuvent influencer le jugement de l'utilisateur [V NEP principes § 04, § 08]. Elle ne porte donc pas sur l'exactitude de chaque écriture : une anomalie inférieure au seuil, comme les 6 400 € d'honoraires non rattachés, peut subsister.

**Les limites (0,5 pt)**
- Le commissaire aux comptes procède par **sondages** ; les procédures de l'entité ont leurs propres limites ; la plupart des éléments collectés conduisent à des **présomptions** plutôt qu'à des certitudes [V NEP principes § 09].
- Les comptes sont établis et arrêtés par la présidente, qui en est responsable ; le commissaire aux comptes ne s'immisce pas dans la gestion [V L. 821-54 I].

**La gestion (0,25 pt)** : la certification ne consiste pas à garantir la **viabilité** ni la **qualité de la gestion** [V L. 821-55 ; NEP principes § 02] : « nous sommes bien gérés » n'est pas ce que certifie le cabinet. Le cabinet peut demander à la présidente de rectifier son message.

**Réponses tolérées**
- La mention des trois critères (régularité, sincérité, image fidèle) avec des définitions tirées du PCG : sans points supplémentaires.

**Erreurs fréquentes**
- Confondre assurance raisonnable et assurance absolue, ou assurance raisonnable et assurance limitée (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55 ; NEP principes § 01, § 02, § 04, § 08-09 | Certification ; assurance raisonnable ; limites ; gestion | [V] (L. 821-55 relu le 01/01/2027) | F09 § 6 ; F11 § 1.1, § 31 |

### 3.7 Les confirmations de la banque et de la Région (1,5 pt)

**Les droits du commissaire aux comptes (0,5 pt)**
- Il procède **à toute époque** aux vérifications qu'il juge opportunes et se fait communiquer sur place toutes les pièces utiles (procès-verbaux des décisions collectives, statuts, notification de la Région) [V L. 821-60].
- Il peut recueillir toutes informations utiles auprès des **tiers qui ont accompli des opérations pour le compte** de l'entité ; la communication des pièces détenues par ces tiers suppose une décision de justice [V L. 821-61 al. 2 ; D. 821-175].
- La **demande de confirmation** est une déclaration d'un tiers adressée **directement** au commissaire aux comptes, qui en maîtrise la sélection, la rédaction, l'envoi et la réception [V NEP confirmations § 3-4, § 9].

**La banque et la Région (0,5 pt)**
- **Banque** : elle a reçu les fonds de l'augmentation de capital sur un compte ouvert à cet effet et tient les comptes de la société ; elle agit pour le compte d'ANIMAVÈZE et relève du droit d'information de L. 821-61 [S, F11 § 29]. Le cabinet lui demande de confirmer le dépôt de 312 000 € (1 200 × 260 €), sa date, l'identité des souscripteurs, la délivrance du certificat et les soldes et engagements de fin d'année.
- **Région** : elle n'agit pas pour le compte de la société ; la confirmation repose sur sa réponse volontaire [S, F11 § 29]. Le cabinet lui demande de confirmer le montant accordé et versé (160 000 €), la **nature de l'aide** (aide à l'investissement) et sa **condition** (conservation pendant cinq ans).

**L'objection de la présidente (0,5 pt)**
- La notification remise par la présidente est un document externe, mais transmis par l'entité ; la confirmation directe apporte un élément plus probant sur la nature et les conditions de l'aide, au cœur de l'anomalie.
- Si la direction s'oppose à l'envoi, le cabinet **examine ses motifs** ; s'ils sont fondés, il met en œuvre des **procédures alternatives** ; sinon, il en tire les **conséquences dans son rapport** (limitation) [V NEP confirmations § 10-12]. Le souci de ne pas paraître douter de la Région n'est pas un motif valable : le cabinet l'explique et envoie la demande, ce que la présidente a admis (annexe 3.4).

**Réponses tolérées**
- Une réponse qui ne distingue pas la banque et la Région au regard du droit d'information, si la demande de confirmation et le refus sont bien traités : 1 pt sur 1,5.

**Erreurs fréquentes**
- Laisser l'entité envoyer et recevoir la confirmation (`JUR-A01`).
- Accepter l'objection sans examiner son motif (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61 al. 2, D. 821-175 ; NEP confirmations § 3-4, § 9-12 | Vérifications ; informations auprès des tiers ; confirmation ; refus de la direction | [V] ; qualification de la banque et de la Région : [S] | F11 § 2, § 6.3, § 23.2, § 29, § 58 |

### 3.8 Le cycle des capitaux propres : risques, assertions et seuil (2,5 pts)

**Risques et assertions (1,25 pt : 0,25 pt par risque relié à ses assertions et justifié par les annexes, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Subvention d'investissement enregistrée en produit d'exploitation | Aide de 160 000 € destinée à des équipements, portée au compte 741 ; résultat de 694 000 € | Classification ; présentation et intelligibilité ; mesure (quote-part de l'exercice) ; séparation des exercices |
| Condition de l'aide non respectée ou non décrite | Conservation des équipements pendant cinq ans | Droits et obligations ; exhaustivité de l'information de l'annexe |
| Augmentation de capital mal répartie ou non libérée | 1 200 actions à 260 € : capital et prime à distinguer ; fonds déposés avant la réalisation | Existence ; exhaustivité ; présentation (capital 12 000 €, prime 300 000 €) |
| Engagements particuliers envers les nouveaux associés | Augmentation réservée à deux vétérinaires salariés | Droits et obligations ; exhaustivité des passifs et des engagements |
| Affectation du résultat de 2025 non conforme aux décisions ou aux statuts | Réserve légale, dividende de 360 000 €, autres réserves | Réalité et mesure (montants affectés) ; présentation et intelligibilité |
| Information de l'annexe incomplète | Note sur la variation des capitaux propres muette sur la subvention ; nombre et valeur nominale des actions émises | Présentation et intelligibilité ; exhaustivité |

**Risque inhérent et risque lié au contrôle (0,75 pt)**
- **Risque inhérent élevé** sur ce cycle en 2026 : opérations **non courantes** et **juridiques** (augmentation réservée, première aide de la Région, nouvelle clinique), traitements comptables peu pratiqués par l'entité ; **incitation** à présenter un résultat élevé, base du dividende et du prix des actions des vétérinaires qui entrent ou sortent [V NEP risques § 02, § 39-40].
- **Risque lié au contrôle élevé** : opérations préparées par la présidente seule, sans revue ; l'expert-comptable enregistre les pièces transmises sans en apprécier la nature [V NEP principes § 11].
- **Conséquence** : procédures de substance étendues sur chaque opération, fondées sur les pièces juridiques et sur des confirmations (question 3.9) [V NEP procédures § 03-13].

**Le seuil de signification (0,5 pt)**
- Montant au-delà duquel le jugement des utilisateurs est susceptible d'être influencé ; il relève du **jugement professionnel**, à partir de critères adaptés aux comptes et aux attentes des utilisateurs, sans pourcentage fixé par les normes [V NEP caractère significatif § 6, § 10, § 17-18].
- **Justification** : les associés, vétérinaires en exercice, lisent d'abord le **résultat**, base de leurs dividendes et du prix des actions : 55 000 € = **10,0 %** du résultat prévisionnel hors éléments non récurrents (550 000 €). Fonder le seuil sur le résultat provisoire de 694 000 €, gonflé par la subvention, l'aurait relevé à tort. Le seuil représente **0,5 %** du chiffre d'affaires (11 400 000 €), **1,8 %** des capitaux propres (3 125 000 €) et **0,9 %** du total du bilan (6 200 000 €) [S, ordres de grandeur].

**Réponses tolérées**
- Une justification fondée sur le chiffre d'affaires, critère stable pour une société de services, si elle est argumentée : points complets.

**Erreurs fréquentes**
- Lister des risques génériques sans les rattacher aux annexes (`JUR-A05`).
- Citer une assertion sans la relier à un risque (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP risques § 02, § 39-40 ; NEP principes § 11 ; NEP procédures § 03-13 | Risque inhérent et lié au contrôle ; réponses | [V] ; application : [S] | F11 § 4.1, § 5 |
| NEP caractère significatif § 6, § 10, § 17-18 ; PCG art. 832-11 (p. 112-113) | Seuil ; critères ; information sur le capital | [V] ; ordres de grandeur : [S] | F11 § 4.2, § 14.2 |

### 3.9 Procédures, anomalie et écritures de correction (4 pts)

**Les procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Lecture des procès-verbaux des décisions collectives et des statuts** (affectation, augmentation réservée, pouvoirs) — *conformité des écritures aux décisions ; droits et obligations*.
- **Rapprochement du certificat du dépositaire, du relevé bancaire et du bulletin de souscription** avec les comptes 1013 et 1041, et **confirmation** de la banque — *existence et libération ; répartition capital-prime (12 000 € et 300 000 €)*.
- **Rapprochement du registre des mouvements de titres** avec les décisions — *nombre d'actions (13 200) et titulaires*.
- **Recalcul de la réserve légale** : 5 % de 520 000 € = 26 000 €, plafonné à ce qui manquait pour atteindre le dixième du capital (12 000 − 9 000 = 3 000 €) — *conformité aux statuts* ; la dotation de 3 000 € est exacte.
- **Rapprochement du dividende** (12 000 × 30 € = 360 000 €) avec les paiements du 30/06/2026 — *exactitude ; dette éventuelle envers les associés*.
- **Lecture de la notification de la Région** et **confirmation** directe — *nature de l'aide (investissement), montant, condition*.
- **Recalcul de la quote-part** de la subvention d'après le plan d'amortissement des équipements — *mesure de la reprise*.
- **Rapprochement de la note de l'annexe sur la variation des capitaux propres** avec les comptes — *présentation et exhaustivité de l'information*.

**L'anomalie (1,5 pt)**
- Une aide destinée à financer des **équipements** est une **subvention d'investissement** : inscrite en capitaux propres (compte 131), elle est reprise au résultat **sur la même durée et au même rythme que l'amortissement** des biens financés (compte 747, par le débit du compte 139) [V PCG art. 312-1 ; comptes 131, 139, 747]. Le compte 741 est réservé aux subventions d'exploitation.

| Élément | Calcul | Résultat |
|---|---|---:|
| Coût des équipements financés | 150 000 + 250 000 | 400 000 |
| Subvention (40 %) | 400 000 × 40 % | 160 000 |
| Dotation aux amortissements de 2026 | 400 000 / 5 × 6/12 | 40 000 |
| Quote-part virée au résultat | 160 000 × 40 000 / 400 000 | **16 000** |
| Anomalie sur le résultat | 160 000 − 16 000 | **144 000** |
| Rapport au seuil | 144 000 / 55 000 | **2,62** |

- Le résultat est **surévalué de 144 000 €** (20,7 % du résultat provisoire, 26,2 % du résultat corrigé) ; les subventions d'investissement, dans les capitaux propres hors résultat, sont **sous-évaluées d'autant**. C'est une anomalie de **classement**, mais elle modifie le résultat, base du dividende : elle est **significative** par son montant et par sa nature [V NEP anomalies § 3, § 14].

**Écritures de correction (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 741 | Subventions d'exploitation | 160 000 | |
| | 131 | Subventions d'investissement octroyées | | 160 000 |

  Libellé : reclassement de l'aide de la Région en subvention d'investissement (écriture X1, équilibrée à 160 000 €).

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 139 | Subventions d'investissement inscrites au compte de résultat | 16 000 | |
| | 747 | Quote-part des subventions d'investissement virée au résultat de l'exercice | | 16 000 |

  Libellé : quote-part de 2026 de la subvention, au rythme de l'amortissement des équipements (écriture X2, équilibrée à 16 000 €).

**Incidences (0,75 pt)**

| Élément | Comptes provisoires | Comptes corrigés | Variation |
|---|---:|---:|---:|
| Résultat de l'exercice | 694 000 | **550 000** | − 144 000 |
| Subventions d'investissement (net) | 0 | **144 000** | + 144 000 |
| Capitaux propres hors résultat | 2 431 000 | **2 575 000** | + 144 000 |
| Capitaux propres | 3 125 000 | 3 125 000 | 0 |
| Total du bilan | 6 200 000 | 6 200 000 | 0 |

- Le total des capitaux propres et celui du bilan sont inchangés ; la correction est sans incidence sur l'impôt (hypothèse). Le résultat distribuable est réduit de 144 000 €. Les 16 000 € virés en 2026 et les reprises des exercices suivants (32 000 € par an de 2027 à 2030, 16 000 € en 2031) suivront l'amortissement ; la condition de conservation est décrite dans l'annexe.

**Réponses tolérées**
- Une écriture unique (débit 741 : 160 000 ; crédit 131 : 144 000 ; crédit 747 : 16 000), ou le crédit direct du compte 139 au lieu du 131 pour la quote-part : points complets si les montants sont justes.

**Erreurs fréquentes**
- Reprendre la subvention par cinquièmes sans prorata (32 000 €) ou sur la durée de la condition (`JUR-F07`).
- Conclure à une anomalie non significative parce qu'elle ne touche pas le total des capitaux propres (`JUR-A01`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 312-1 (p. 32) ; liste des comptes du PCG 2026 (131, 139, 741, 747, 1013, 1041, 1061) | Subvention d'investissement et reprise ; comptes | [V] (312-1 : fragments lus, formulation complète [S]) | F11 § 14.2, § 29, § 58 |
| NEP anomalies § 3, § 14 ; NEP confirmations | Anomalie de classement ; caractère significatif ; confirmation | [V] ; application : [S] | F11 § 14.1, § 29 |

### 3.10 L'opinion et la justification des appréciations (1,5 pt)

**Opinion (0,5 pt)**
- L'anomalie significative a été **corrigée** dans les comptes arrêtés le 10/03/2027 ; l'anomalie restante (6 400 €, **0,12** fois le seuil), isolée, n'est pas significative, seule ou cumulée ; aucune limitation (confirmations reçues, lettre d'affirmation signée) [V NEP anomalies § 14].
- Le cabinet **certifie les comptes sans réserve** : il a obtenu l'assurance raisonnable que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives [V NEP rapport § 08 ; R. 821-180]. Une réserve pour désaccord ne conviendrait qu'à une anomalie significative non corrigée.

**La justification des appréciations (0,75 pt)**
- Obligatoire pour **toutes** les entités dont les comptes sont certifiés ; hors entité d'intérêt public, le commissaire aux comptes **explicite** ses appréciations les plus importantes et, ce faisant, **motive** son opinion, pour permettre au lecteur de mieux la comprendre [V L. 821-53 al. 1 ; NEP justification § 1-2, § 4-5].
- **Partie distincte** du rapport ; une introduction rappelle qu'elle s'inscrit dans l'audit des comptes pris dans leur ensemble et ne donne pas d'opinion sur des éléments isolés ; pour chaque appréciation : le sujet, le renvoi à la note de l'annexe et un **résumé des diligences** [V NEP justification § 6-8, § 10-13].
- Appréciations retenues ici : le **traitement de la subvention de la Région** (règles de classement et de reprise ; lecture de la notification, confirmation de la Région, recalcul de la quote-part, information sur la condition) ; la **présentation des capitaux propres** après l'augmentation de capital réservée (procès-verbaux, certificat du dépositaire, confirmation de la banque, répartition entre capital et prime). Le rapport ne fait pas l'historique de la correction : il décrit le sujet et les diligences [S].

**Différence avec une observation (0,25 pt)** : l'observation **attire l'attention** du lecteur sur une information de l'annexe, sans modifier l'opinion, et se place avant la justification des appréciations ; la justification des appréciations **explique** l'opinion ; un élément justifié n'est pas repris en observation, sauf texte contraire, et la justification ne se substitue jamais à une réserve [V NEP rapport § 07 ; NEP justification § 7, § 16].

**Réponses tolérées**
- Une autre appréciation tirée des comptes (par exemple l'évaluation de la clientèle acquise à Belvès), si elle est justifiée : points complets.

**Erreurs fréquentes**
- Émettre une réserve sur une anomalie corrigée, ou une observation sur la correction (`JUR-A02`).
- Présenter la justification des appréciations comme propre aux entités d'intérêt public (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 07-08 ; R. 821-180 ; NEP anomalies § 14 | Certification sans réserve ; observation | [V] | F11 § 8.1, § 12.2, § 14.1 |
| C. com. L. 821-53 ; NEP justification § 1-16 | Justification des appréciations hors entité d'intérêt public | [V] ; choix des appréciations : [S] | F11 § 8.1, § 52, § 58 |

---

### Partie B – Durabilité (12 points)

### 3.11 « Jusqu'où devons-nous aller ? » (3 pts)

**Le rapport et la norme volontaire (1 pt)**
- ANIMAVÈZE n'est pas soumise (hypothèse) : son rapport est **volontaire** ; la norme volontaire, destinée aux entreprises de 1 000 salariés au plus, n'impose aucune obligation légale de publication ni d'avis d'assurance [V norme volontaire § 1-4 ; règl. 2026/1560 consid. 5]. La vérification confiée au cabinet est donc contractuelle (question 3.13).
- Le rapport déclare l'**option** (module de base) et la **base** (individuelle, six cliniques) [V norme volontaire § 27 a), c)]. Pour se dire établi selon la norme, il doit appliquer le module de base **en entier** (indicateurs de base compris) ; les antibiotiques, les déchets de soins et les déplacements sont des **informations supplémentaires** propres au secteur, que la norme invite à ajouter et que sa liste des questions possibles rejoint (substances préoccupantes, déchets, bien-être animal) [V § 12-13, appendice B].
- Premier rapport : pas d'informations comparatives ; elles seront dues à partir de 2027 [V § 14]. Le public visé (jeunes vétérinaires) ne change ni le contenu exigé ni les caractéristiques des informations (pertinentes, fidèles, comparables, compréhensibles, vérifiables) [V § 11].

**Horizons de temps (0,75 pt)**
- La norme volontaire vise les impacts et les effets financiers **à court, moyen ou long terme**, sans définir ces horizons [V norme volontaire § 10 ; F12 § 29]. Par analogie, les ESRS, résumés à l'annexe 3.5 § 4, retiennent : **court terme** = la période des états financiers (2026) ; **moyen terme** = jusqu'à **cinq ans** ; **long terme** = au-delà ; l'entreprise peut retenir d'autres horizons si ceux-ci ne donnent pas d'informations pertinentes, et les indique [V ESRS 1 (2026) § 79-82 ; S pour l'analogie].
- Réponse : ANIMAVÈZE ne se limite pas à 2026 ; l'antibiorésistance et la pénurie de vétérinaires ruraux se manifestent à moyen et long terme (horizon 2035) et relèvent du rapport, avec l'horizon retenu.

**Informations prospectives (0,75 pt)**
- La norme invite à décrire les **initiatives futures ou plans prospectifs** en cours de mise en œuvre [V norme volontaire § 29 c)]. Le service de médecine préventive de Belvès, décidé par le comité des associés avec un budget de 180 000 €, en est un : il peut être présenté comme un **projet décidé**.
- Une information prospective est vérifiable si elle repose sur des faits, des plans et des analyses de l'entreprise, avec les **hypothèses et méthodes** qui la fondent [V ESRS 1 (2026) appendice B, QC15, résumé à l'annexe 3.5 § 4 ; S pour l'analogie]. La phrase sur la pénurie de 2035 est une **prévision** : elle doit être présentée comme telle, avec ses sources, et non comme un fait.

**Estimations et incertitudes de mesure (0,5 pt)**
- La norme volontaire n'a pas de règle générale sur les estimations ; une information estimée présentée comme mesurée n'est ni fidèle ni vérifiable [V norme volontaire § 11 ; S, F12 § 42]. Par analogie avec les ESRS (annexe 3.5 § 4), l'entreprise signale ses estimations, leurs **principales hypothèses et limites** et l'**incertitude** qui les entoure ; une estimation raisonnable, expliquée, garde son utilité même si l'incertitude de mesure est élevée [V ESRS 1 (2026) § 88, AR 42-43, QC9].
- Réponse : les 410 000 km sont une **estimation** (visites facturées × 38 km) ; ANIMAVÈZE peut la publier en la signalant, avec sa méthode et ses limites (distance moyenne fixée par la présidente, visites non facturées exclues).

**Réponses tolérées**
- Une réponse qui retient les horizons des ESRS sans préciser qu'il s'agit d'une analogie : 0,5 pt sur 0,75 pour les horizons.

**Erreurs fréquentes**
- Présenter la norme volontaire comme obligatoire ou comme imposant une vérification (`JUR-A01`).
- Proposer à ANIMAVÈZE de concevoir de nouveaux indicateurs ou de se fixer des cibles (`JUR-A05`).
- Confondre prévision et projet décidé (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. 2026/1560 consid. 5, annexe I § 1-4, § 10-14, § 27, § 29 c), appendice B | Norme volontaire ; horizons non définis ; informations supplémentaires ; plans prospectifs ; comparatifs | [V] (§ 29 c) et appendice B relus le 01/01/2027) | F12 § 29, § 42, § 54, § 55 |
| ESRS 1 (2026) § 79-82, § 88, AR 42-43, appendice B QC9, QC15 | Horizons ; estimations ; informations prospectives | [V] ; analogie pour un rapport selon la norme volontaire : [S] | F12 § 14, § 24, § 55 |

### 3.12 Double matérialité et caractéristiques de l'information (3,5 pts)

**Les deux dimensions (0,75 pt)**
- **Matérialité d'impact** : impacts positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement, à court, moyen ou long terme, liés à ses activités et à sa chaîne de valeur ; un impact négatif s'apprécie par sa **gravité** (ampleur, étendue, caractère irrémédiable) et, s'il est potentiel, par sa **probabilité** [V ESRS 1 (2026) § 39-40].
- **Matérialité financière** : effets financiers, actuels ou raisonnablement attendus, sur la situation, les performances, les flux de trésorerie, l'accès au financement ou le coût du capital, selon leur probabilité et leur ampleur ; les risques naissent des impacts, des **dépendances** et d'autres facteurs, comme un changement de réglementation [V § 47-48, § 50]. Une question est matérielle au titre de l'une, de l'autre ou des deux [V § 35]. La norme volontaire ne prévoit pas d'analyse de matérialité, mais demande des informations dans ces deux perspectives [V norme volontaire § 10].

**Impacts, risques et opportunités d'ANIMAVÈZE (1,5 pt)** (analyse qualitative, sans notation)

| Question | Impacts (population, environnement) | Risques et opportunités (effets financiers) |
|---|---|---|
| Antibiotiques | **Impact négatif potentiel grave** sur la santé publique : l'usage d'antibiotiques, surtout d'importance critique, favorise l'**antibiorésistance**, qui peut rendre inefficaces des traitements humains et animaux, à long terme et de façon difficilement réversible ; **impact positif** : santé et bien-être des animaux soignés | **Risque** de durcissement des règles de prescription, qui réduirait les ventes de médicaments ; **risque de réputation** auprès des éleveurs et des propriétaires ; **opportunité** : médecine préventive des troupeaux (projet de Belvès), conseil rémunéré |
| Déchets de soins et médicaments | **Impact négatif** réel : déchets à risques infectieux, médicaments non utilisés, rejets de résidus dans l'environnement | **Risque** de sanctions ou de coûts en cas de mauvaise élimination ; coût de la collecte |
| Déplacements en zone rurale | **Impact négatif** réel : émissions et risque routier des visites d'élevage (410 000 km estimés) ; **impact positif** : maintien d'un service vétérinaire dans des cantons ruraux | **Dépendance** aux vétérinaires ruraux : la **pénurie** menace l'activité d'élevage et la capacité à recruter ; coût du carburant ; **opportunité** : attirer de jeunes vétérinaires par un rapport crédible |

**Comparabilité et vérifiabilité de l'information sur les antibiotiques (1,25 pt)**
- **Comparabilité** : rapporter les traitements d'importance critique au total des traitements permet de comparer les cliniques et les années, à condition de garder une **définition stable** (ordonnance comportant au moins un antibiotique ; liste jointe) ; d'autres cliniques qui compteraient en quantités ou en valeur ne seraient pas comparables ; la comparabilité n'est pas l'uniformité [V ESRS 1 (2026) appendice B, QC10-QC12 ; norme volontaire § 11]. L'omission de Belvès rompt la comparabilité : la clinique d'élevage, où la part atteint 20,0 %, manque, et l'information de 2027, qui l'inclura, ne serait pas comparable à celle de 2026.
- **Vérifiabilité** : logiciels de gestion, ordonnances et achats d'antibiotiques permettent de vérifier l'information ; la note de méthode décrit les sources et le calcul [V QC13-QC14]. Le rapprochement avec les achats a révélé l'omission : 86 000 € d'achats, **21,0 %** des 410 000 €, sans traitement publié.
- L'omission rend aussi l'information **incomplète** et présente un chiffre trop favorable (6,8 % au lieu de 9,0 %) : question de **fidélité** et de neutralité [V QC5-QC8].

**Réponses tolérées**
- Le rattachement de l'antibiorésistance aux communautés affectées ou à la santé publique en général : points complets.

**Erreurs fréquentes**
- Évaluer la matérialité par une note chiffrée (`JUR-A05`).
- Ne retenir que la matérialité financière, ou que les impacts (`JUR-A01`).
- Citer une norme thématique par son numéro au lieu de raisonner sur la situation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 35, § 39-40, § 47-48, § 50, appendice B (QC5-QC14) ; norme volontaire § 10-11, appendice B | Double matérialité ; gravité ; dépendances ; comparabilité ; vérifiabilité ; fidélité | [V] ; qualification : [S] | F12 § 6, § 24, § 27, § 29, § 54 |

### 3.13 La vérification confiée au cabinet (1,5 pt)

**Objectifs et assurance (0,5 pt)**
- C'est une **prestation** définie par une **lettre de mission** [V L. 821-2 IV, R. 821-195] : vérifier, avec une **assurance limitée**, la conformité de deux informations à la note de méthode.
- L'assurance limitée repose sur des vérifications moindres en **nature**, en **étendue** et en **durée** que l'assurance raisonnable de l'audit des comptes ; sa conclusion s'exprime sous une **forme négative** (aucune erreur, omission ou incohérence importante relevée) [V LD 2026, « Niveau d'assurance »]. C'est aussi le seul niveau prévu pour la mission légale [V F13 § 2.3].

**Comparaison avec la mission légale (0,5 pt)** : la mission légale s'organise en **quatre axes** (processus de double matérialité, conformité des informations, taxonomie, balisage à terme) [V LD 2026 § 2]. Ici, seul l'axe des **informations** a un objet, réduit à deux informations appréciées au regard de la **note de méthode** : la norme volontaire ne prévoit pas d'analyse de double matérialité, ANIMAVÈZE ne publie rien au titre de la taxonomie et aucune règle de balisage ne s'applique [S, F13 § 11].

**Indépendance (0,5 pt)**
- Avant d'accepter, le cabinet vérifie qu'il peut réaliser la prestation en toute indépendance **et poursuivre** la certification des comptes [V A. 821-55 § 15].
- Il ne participe **ni à la collecte des données ni aux calculs**, préparés par la présidente (autorévision) [V code de déontologie art. 5 II ; L. 821-28 IV].
- Honoraires fixés d'après le temps passé, sans lien avec la conclusion [V code de déontologie art. 12-13].
- Les faveurs proposées par la présidente (question 3.3) menacent aussi l'indépendance pour cette prestation : le code s'applique quelle que soit la nature de la mission ou de la prestation [V code de déontologie art. 1er II 1°].

**Réponses tolérées**
- Une comparaison présentée en tableau avec la certification des comptes : points complets.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou une assurance raisonnable (`JUR-A01`).
- Retenir l'axe du processus de double matérialité pour un rapport selon la norme volontaire (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, « Niveau d'assurance » ; C. com. L. 821-2 IV, R. 821-195 | Axes ; assurance limitée ; prestation | [V] ; application par analogie : [S] | F13 § 2, § 11, § 16 |
| A. 821-55 § 15 ; code de déontologie art. 1er II 1°, 5 II, 12-13 ; L. 821-28 IV | Indépendance ; autorévision ; honoraires | [V] | F10 § 12, § 21 ; F13 § 16 |

### 3.14 Les informations vérifiées (2,5 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Lecture de la note de méthode** et prise de connaissance du recueil des données dans chaque clinique — *identifier les critères et les risques d'erreur, dont le périmètre (six cliniques)* [V LD 2026 § 5-6].
- **Rapprochement du fichier de la présidente avec l'extraction des logiciels** de chaque clinique — *exhaustivité du périmètre et exactitude des nombres*.
- **Rapprochement avec les achats d'antibiotiques** par clinique, eux-mêmes rapprochés des factures et des comptes — *exhaustivité ; cohérence avec les états financiers* [V LD 2026 § 3.2, § 11] ; il révèle l'omission de Belvès.
- **Tests sur un échantillon d'ordonnances** rapprochées du logiciel et de la liste jointe — *exactitude du classement « d'importance critique »*.
- **Rapprochement des déchets** avec les bordereaux du collecteur — *exactitude et exhaustivité* (4,2 tonnes, sans anomalie).
- **Recalcul** et **déclaration écrite** de la présidente — *conformité du calcul ; éléments sur le périmètre* [V LD 2026 § 8, § 12].

**Recalculs (0,75 pt)**

| Clinique | Traitements antibiotiques | dont d'importance critique | Part |
|---|---:|---:|---:|
| Ribérac | 4 200 | 252 | 6,0 % |
| Nontron | 2 400 | 168 | 7,0 % |
| Brantôme | 2 600 | 130 | 5,0 % |
| Vergt | 2 800 | 224 | 8,0 % |
| Eymet | 3 000 | 246 | 8,2 % |
| **Information publiée (cinq cliniques)** | **15 000** | **1 020** | **6,8 %** |
| Belvès | 3 000 | 600 | **20,0 %** |
| **Information corrigée (six cliniques)** | **18 000** | **1 620** | **9,0 %** |

**Importance de l'écart (0,75 pt)**
- Écart : 9,0 − 6,8 = **2,2 points**, soit **4,40** fois le seuil de 0,5 point de la lettre de mission : l'omission est **importante**.
- Belvès représente **16,7 %** des traitements, mais **37,0 %** des traitements d'importance critique : l'omission porte sur la clinique d'élevage bovin, où l'usage est le plus élevé, et rend l'information trop favorable ; c'est une erreur de **périmètre**, contraire à la note de méthode (« toutes les cliniques »).
- L'erreur est isolée et chiffrée ; les déchets de soins sont conformes.

**Réponses tolérées**
- Un écart calculé sur les parts non arrondies (2,2 points) : points complets.

**Erreurs fréquentes**
- Faire la moyenne des parts des cliniques au lieu de rapporter les totaux (`JUR-F07`).
- Conclure que l'information est exacte parce que le calcul publié est juste (`JUR-A06`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 5-6, § 8, § 11-12 | Démarche ; cohérence avec les comptes ; éléments suffisants ; déclaration | [V] ; application par analogie : [S] | F13 § 3, § 20, § 35 |

### 3.15 La conclusion sur les informations vérifiées (1,5 pt)

**Conclusion (0,75 pt)**
- L'erreur a été **corrigée** le 24/02/2027, avant le rapport (part de 9,0 %, six cliniques), et la correction est décrite ; les autres vérifications n'appellent aucune remarque ; aucune limitation.
- Le cabinet émet un **avis de conformité**, sans réserve, exprimé sous une forme négative : ses vérifications n'ont pas relevé d'erreur, d'omission ou d'incohérence importante concernant la conformité des deux informations à la note de méthode [V LD 2026 § 17 ; F13 § 4.2]. Il peut, s'il le juge utile, formuler une observation renvoyant à la phrase du rapport qui décrit la correction ; ce n'est pas une obligation [V LD 2026 § 17 ; S].

**Si la présidente avait refusé de corriger (0,25 pt)** : erreur importante non corrigée, mais **isolée et chiffrable** (une information, une clinique, 2,2 points) : incidences **clairement circonscrites** → **avis de conformité assorti d'une réserve motivée** ; un avis de non-conformité supposerait des incidences non circonscrites, par exemple des erreurs touchant aussi les autres informations [V LD 2026 § 17 ; F13 § 4.3].

**Comparaison avec l'opinion sur les comptes (0,5 pt)**
- **Comptes** : mission légale, **assurance raisonnable**, **certification sans réserve** après correction de la subvention, avec une justification des appréciations (question 3.10).
- **Informations vérifiées** : prestation, **assurance limitée**, **avis de conformité** après correction de l'omission de Belvès.
- **Deux rapports, deux objets** : l'un porte sur les comptes pris dans leur ensemble, l'autre sur deux informations et leur note de méthode ; chacun suit la même grille (erreur corrigée ou non, importance, caractère circonscrit), et aucune conclusion ne s'étend à l'autre objet [S]. Les achats d'antibiotiques, rapprochés des comptes, relient les deux missions.

**Réponses tolérées**
- Une conclusion présentée comme « sans réserve » si le vocabulaire de l'avis de conformité et la forme négative sont expliqués : points complets.

**Erreurs fréquentes**
- Émettre une réserve sur une erreur corrigée (`JUR-A02`).
- Formuler la conclusion sous une forme positive, comme une certification (`JUR-A01`).
- Confondre la réserve du refus hypothétique avec une non-conformité (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, « Niveau d'assurance » | Avis de conformité ; réserve motivée ; non-conformité ; observation ; forme négative | [V] ; qualification : [S] | F13 § 2.3, § 4.2-4.4, § 21, § 35 |
| NEP rapport § 08 ; NEP justification | Certification sans réserve ; justification des appréciations | [V] | F11 § 8.1, § 52 |
