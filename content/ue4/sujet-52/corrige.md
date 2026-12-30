# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 52

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 30/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex151_consolidation_anc_sa_familiale_exclusion_cession_cloture_decalee_retraite_conversion_cad_ecart_negatif` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.11 | `exercices/ex152_scission_totale_valeur_reelle_controle_distinct_detention_20_boni_soulte_provision_impots` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex153_audit_paie_sa_directoire_grues_continuite_incertitude_durabilite_sante_securite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Représentation fidèle : litige tu, dépréciation systématique | `2.1.a` Cadre conceptuel de l'IASB | 2,5 |
| 1.2 Qui fixe les règles, référentiel, obligation de consolider | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Périmètre : influence notable, titres détenus en vue d'une cession ultérieure | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Ce que changerait l'intégration globale de MAILLORÈNE | `2.1.d` Conséquences des méthodes de consolidation sur l'information | 2,5 |
| 1.5 Filiale qui clôture le 30 septembre | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 Dérogatoires de BÂCHELIS et des frais d'acquisition des titres | `2.2.b` Retraitements préparatoires (provisions réglementées) | 2,5 |
| 1.7 Engagements de retraite de BÂCHELIS | `2.2.c` Retraitements d'homogénéisation | 3,5 |
| 1.8 Conversion des comptes de TRAMÉVAL Canada | `2.2.e` Conversion des comptes des entités étrangères | 3,5 |
| 1.9 Plus-value interne montante, dividendes, comptes réciproques | `2.2.f` Comptes réciproques et résultats internes | 4 |
| 1.10 a Coût d'acquisition, actif net réévalué, écart négatif, minoritaires | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.10 b Origine et reprise de l'écart négatif ; écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.11 a TRAMÉVAL retraitée ; partage de BÂCHELIS, TRAMÉVAL Canada et NÉFILAINE | `2.2.h` Partage des capitaux propres | 4 |
| 1.11 b Mise en équivalence de CAPTISSE | `2.2.h` Partage des capitaux propres | 1 |
| 1.11 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.12 a Bilan consolidé selon le modèle de l'ANC | `2.3.a` Documents de synthèse consolidés | 4 |
| 1.12 b Annexe : exclusion et écart négatif | `2.3.a` Documents de synthèse consolidés | 1,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `ECV` = écart de conversion de l'entité ; `ECV_G` / `ECV_M` = écarts de conversion, part du groupe / des minoritaires ; `EA_NEG` = écart d'acquisition négatif ; `REP_EA_NEG` = reprise de l'écart d'acquisition négatif (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.BACHELIS` : réserves de BÂCHELIS ; `261.TRAMEVAL` : titres détenus par TRAMÉVAL). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Représentation fidèle (2,5 pts)

- **Notion (0,75).** Dans le cadre conceptuel de l'IASB, la **représentation fidèle** est, avec la pertinence, l'une des deux caractéristiques qualitatives fondamentales de l'information financière utile [S F03 § 7.2]. Elle suppose une information, dans toute la mesure du possible, **complète, neutre et exempte d'erreurs**. La neutralité, absence de parti pris, est soutenue par la **prudence**, qui est l'exercice de la précaution lorsque des jugements sont portés dans des conditions d'incertitude ; la prudence **ne permet ni la surévaluation ni la sous-évaluation** des actifs, des passifs, des produits ou des charges [V cadre de 2018, résumé officiel ; F03 § 20.2]. Les comptes consolidés de TRAMÉVAL, établis selon le règlement de l'ANC, obéissent aux mêmes exigences : ils sont réguliers, sincères et donnent une image fidèle de l'ensemble consolidé [V L. 233-21 ; F03 § 18.1] et **toutes les informations de caractère significatif** sur son patrimoine, sa situation financière et son résultat, l'annexe formant un tout indissociable avec le bilan et le compte de résultat [V art. 111-4, p. 7-8 ; R. 233-14 ; F03 § 18.1, § 41.1].
- **Le litige (0,75).** Une condamnation de 180 000 € est possible, sans être probable ni chiffrable avant l'expertise : aucune provision, mais un risque que l'utilisateur doit connaître pour apprécier la situation du groupe. Le taire **pour ne pas inquiéter la banque** rendrait l'information **incomplète** et **orientée** : on choisirait ce que le lecteur doit savoir selon l'effet recherché sur sa décision, ce qui est exactement le parti pris que la neutralité exclut. La banque, prêteur, est l'un des utilisateurs auxquels l'information financière est destinée [S F03 § 7.2]. Le risque se traite par une **information dans l'annexe** (nature du litige, montant réclamé, position de NÉFILAINE, échéance de l'expertise), non par une provision [S F03 § 35.2, § 41.1].
- **La dépréciation de 10 % (0,75).** Les stocks de filets sont récents, vendus au-dessus de leur coût, sans indice de perte de valeur. Une dépréciation forfaitaire et systématique **sous-évaluerait délibérément** les actifs, le résultat et les capitaux propres : ce n'est pas de la prudence au sens du cadre, qui guide un jugement en situation d'incertitude, mais un biais contraire à la neutralité ; elle créerait en outre des réserves cachées, reprises plus tard en résultat, qui fausseraient aussi les exercices suivants [V F03 § 20.2 ; application S].
- **Réponse à l'administrateur (0,25).** Refuser les deux propositions : l'annexe décrit le litige ; les stocks restent à leur coût, sans dépréciation tant qu'aucun indice ne l'impose. La confiance de la banque tient précisément à des comptes complets et neutres.

**Réponses tolérées** : référence à l'image fidèle et à la sincérité seules, si la complétude et la neutralité sont expliquées ; mention de la vérifiabilité par l'expertise judiciaire.

**Erreurs fréquentes** : approuver la dépréciation « par prudence » ; proposer de provisionner le litige à 180 000 € (passif seulement possible) ; confondre prudence et pessimisme ; réponse théorique sans application aux deux propositions (`JUR-F07`, `JUR-F06`).

**Références** : C. com. L. 233-21, R. 233-14 [V] ; ANC 2020-01, art. 111-4 [V p. 7-8] ; cadre conceptuel de 2018, résumé officiel [V pour ce qu'il énonce] ; F03 § 7.2, § 18.1, § 20.2, § 35.2, § 41.1.

---

### 1.2 Qui fixe les règles et obligation de consolider (2,5 pts)

- **Obligation (0,5).** Les sociétés commerciales établissent et publient chaque année des comptes consolidés et un rapport sur la gestion du groupe, à la diligence, dans une SA, du conseil d'administration, dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V L. 233-16 I ; F03 § 1.1, § 18.1]. TRAMÉVAL, SA, contrôle exclusivement BÂCHELIS, TRAMÉVAL Canada, NÉFILAINE et MAILLORÈNE (majorité des droits de vote, question 1.3).
- **Pas de dispense (1).**
  - TRAMÉVAL n'est contrôlée par aucune entreprise qui l'inclurait dans ses comptes consolidés (famille, fonds régional à 20 %, salariés) : exemption du 1° de L. 233-17 impossible [V ; F03 § 1.1].
  - L'ensemble est un **grand groupe** s'il dépasse, à la clôture, deux des trois seuils (total du bilan **30 000 000 €**, chiffre d'affaires net **60 000 000 €**, **250** salariés en moyenne), réputés franchis à la clôture de **deux exercices consécutifs** [V L. 230-2, D. 230-2 ; F03 § 1.1] :

| Clôture | Total du bilan | Chiffre d'affaires | Salariés | Seuils dépassés |
|---|---:|---:|---:|---:|
| 31/12/2025 | 49 600 000 | 62 400 000 | 318 | 3 |
| 31/12/2026 | 61 900 750 | 74 180 000 | 380 | 3 |

  Exemption du 2° impossible ; les filiales ne sont pas d'un intérêt négligeable [V L. 233-17-1]. TRAMÉVAL est **tenue d'établir et de publier** des comptes consolidés pour 2026 ; ils sont déposés au greffe avec les comptes annuels, le rapport sur la gestion du groupe et le rapport des commissaires aux comptes, qui les certifient [V L. 232-23, L. 821-53 ; F03 § 18.1].
- **Qui fixe les règles (0,75).** Le **législateur** pose l'obligation, ses exemptions, le périmètre et les grands principes (Code de commerce, L. 233-16 et suivants). L'**Autorité des normes comptables** fixe, par règlement, les modalités d'établissement et de publication : le règlement détermine notamment le classement des postes du bilan et du compte de résultat et les mentions de l'annexe [V L. 233-20 ; F03 § 41.1] ; c'est le **règlement ANC n° 2020-01**, que le groupe applique.
- **Pourquoi pas les IFRS (0,25).** Les IFRS adoptées par l'Union ne sont obligatoires que pour les sociétés dont des titres sont admis sur un marché réglementé à la clôture [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2]. TRAMÉVAL, non cotée, peut opter pour les **normes internationales adoptées par règlement de la Commission européenne** ; elle est alors dispensée des règles comptables du Code de commerce propres aux comptes consolidés [V L. 233-24 ; F03 § 1.2]. Elle n'a pas exercé cette option : ses comptes suivent le règlement de l'ANC.

**Réponses tolérées** : mention du conseil d'administration qui arrête les comptes consolidés et de l'assemblée qui statue sur eux ; mention du coût d'un second jeu de comptes en cas d'option.

**Erreurs fréquentes** : croire qu'une société non cotée ou familiale échappe à l'obligation ; présenter les IFRS comme obligatoires ou l'ANC comme l'auteur des IFRS ; utiliser des seuils périmés ; examiner un seul exercice (`JUR-F06`, `JUR-F07`).

**Références** : C. com. L. 230-2, L. 232-23, L. 233-16, L. 233-17, L. 233-17-1, L. 233-20, L. 233-24, L. 821-53, D. 230-2 [V] ; règlement (CE) n° 1606/2002, art. 4 [V] ; F03 § 1.1, § 1.2, § 18.1, § 41.1.

---

### 1.3 Périmètre (3 pts)

**Tableau (1,25)**

| Société | Contrôle | Nature | Traitement | Intérêt du groupe | Intérêts minoritaires |
|---|---:|---|---|---:|---:|
| BÂCHELIS | 100 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 100 % | 0 % |
| TRAMÉVAL Canada | 75 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 75 % | 25 % |
| NÉFILAINE | 65 % | contrôle exclusif (majorité des droits de vote) | intégration globale depuis le 01/01/2026 | 65 % | 35 % |
| CAPTISSE | 25 % | influence notable | mise en équivalence | 25 % | — |
| MAILLORÈNE | 60 % | contrôle exclusif | **exclue du périmètre** : titres de participation | (60 %) | — |

- **CAPTISSE (0,5).** 25 % des droits de vote : l'influence notable est **présumée à partir de 20 %**, et elle est confirmée par deux sièges sur six au comité stratégique, qui arrête le budget et le programme de recherche, et par les essais de capteurs sur les produits du groupe [V art. 211-5, p. 13 ; F03 § 2]. TRAMÉVAL ne dispose ni de la majorité des voix ni de celle du comité : pas de contrôle. **Mise en équivalence** [V art. 221-1, 221-4].
- **MAILLORÈNE (1).** Avec 60 % des droits de vote, TRAMÉVAL en a le **contrôle exclusif** [V L. 233-16 II 1° ; art. 211-3] : la société entrerait normalement dans le périmètre au 15/11/2026. Mais une filiale **peut** être laissée en dehors de la consolidation, sous réserve d'en justifier dans l'annexe, lorsque ses actions ne sont **détenues qu'en vue de leur cession ultérieure** [V L. 233-19 II 1°, reproduit sous l'art. 212-1, p. 17 ; F03 § 2, § 41.2]. Les faits le montrent : décision de revente prise par le conseil d'administration **avant** l'acquisition, **promesse de vente** de la totalité des actions signée le 20/12/2026 pour une cession en juin 2027, **aucune intervention dans la gestion** (président maintenu, aucun salarié du groupe). La promesse portant sur toutes les actions, aucune fraction n'est destinée à être durablement détenue [V art. 212-1, 2e al.]. L'exclusion est **facultative** (« peut ») : c'est un choix du groupe, qu'il doit justifier dans l'annexe (question 1.12 b).
- **Présentation des titres exclus (0,25).** Ils sont comptabilisés en **titres de participation** dans les comptes consolidés [V art. 212-3, p. 18], soit **900 000 €** parmi les immobilisations financières, leur coût selon le manuel ; le prix promis (930 000 €) excède ce coût : aucune dépréciation.

**Réponses tolérées** : « sans objet » dans la colonne des minoritaires pour CAPTISSE et MAILLORÈNE ; pourcentage d'intérêt de MAILLORÈNE non indiqué.

**Erreurs fréquentes** : intégrer globalement MAILLORÈNE sans discuter l'exclusion, ou l'exclure au motif d'une « détention récente » ; présenter l'exclusion comme obligatoire ; inscrire ses titres en titres mis en équivalence ; qualifier CAPTISSE de filiale (`JUR-F07`).

**Références** : C. com. L. 233-16 II, L. 233-19 [V] ; ANC 2020-01, art. 211-3, 211-5, 212-1, 212-3, 221-1, 221-4 [V p. 12-19] ; F03 § 2, § 41.2.

---

### 1.4 Ce que changerait l'intégration globale de MAILLORÈNE (2,5 pts)

**Chiffrage (1,5)**

| Indicateur (31/12/2026) | MAILLORÈNE exclue (comptes du groupe) | MAILLORÈNE intégrée globalement | Variation |
|---|---:|---:|---:|
| Chiffre d'affaires | 74 180 000 | 74 700 000 | + 520 000 (+ 0,7 %) |
| Dettes financières | 9 900 000 | 11 000 000 | + 1 100 000 (+ 11,1 %) |
| Endettement net (dettes financières – disponibilités) | 6 750 000 | 7 670 000 | + 920 000 (+ 13,6 %) |
| Titres de MAILLORÈNE à l'actif | 900 000 | 0 (remplacés par ses actifs et passifs) | – 900 000 |
| Écart d'acquisition (900 000 – 60 % × 1 400 000) | — | 60 000 | + 60 000 |
| Intérêts minoritaires (40 % × (1 400 000 + 25 000)) | — | 570 000 | + 570 000 |
| Résultat part du groupe (60 % × 25 000) | — | + 15 000 | + 15 000 |

Seuls le chiffre d'affaires et le résultat réalisés **depuis la prise de contrôle** (15/11/2026) entreraient dans les comptes consolidés [V art. 211-10 ; F03 § 2]. Les minoritaires recevraient aussi 10 000 € de résultat (40 % × 25 000). L'écart d'acquisition n'est pas amorti en 2026 (annexe 1.4). Les ventes de filets à TRAMÉVAL seraient éliminées comme opérations internes : elles ne sont pas comprises dans les 520 000 € et, les filets ayant été utilisés, aucun résultat interne ne reste en stock.

- **Lecture (0,5).** L'exclusion ne change presque pas l'activité (+ 0,7 % de chiffre d'affaires) ni le résultat, mais elle **laisse hors du bilan consolidé 1 100 000 € de dettes financières** d'une société que le groupe contrôle : l'endettement suivi par la banque serait supérieur de 11 % (13,6 % en net). Les comptes présentent en revanche le groupe tel qu'il sera durablement : MAILLORÈNE sera cédée en juin 2027, et l'intégrer quelques mois puis la retirer brouillerait la comparaison d'un exercice à l'autre. C'est la raison d'être de la faculté d'exclusion.
- **Information de l'annexe (0,5).** Pour être fidèles, les comptes doivent dire ce qu'ils ne montrent pas : nom et siège de MAILLORÈNE, fraction du capital détenue (60 %), **motif de l'exclusion** (titres détenus uniquement en vue de leur cession, promesse de vente du 20/12/2026, cession prévue en juin 2027) [V L. 233-19 ; art. 282-5, p. 75-76 ; F14 § 22] ; une indication de ses dettes et de son activité aide la banque (application S, information significative, art. 111-4).

**Réponses tolérées** : écart d'acquisition non chiffré si le candidat indique qu'il naîtrait de la comparaison entre 900 000 € et la quote-part de l'actif net ; minoritaires calculés sur les capitaux propres au 15/11/2026 (560 000 €) si le résultat de la période est mentionné à part.

**Erreurs fréquentes** : ajouter le chiffre d'affaires de toute l'année ; laisser les titres à l'actif en plus des actifs de la filiale ; calculer l'écart d'acquisition sur 100 % des capitaux propres ; ne pas commenter l'endettement (`JUR-F02`, `JUR-F07`).

**Références** : C. com. L. 233-19 [V] ; ANC 2020-01, art. 111-4, 211-10, 212-3, 282-5 [V p. 7-8, 16-18, 75-76] ; F03 § 2, § 41.2 ; F14 § 22.

---

### 1.5 BÂCHELIS : comptes à retenir et processus (2,5 pts)

- **Règle (0,75).** Les comptes consolidés couvrent douze mois et sont établis à la date de clôture de l'entité consolidante, ici le 31 décembre ; les entités qui clôturent à une autre date sont consolidées sur la base de **comptes intérimaires** à cette date ; toutefois, si leur clôture n'est pas antérieure ou postérieure **de plus de trois mois**, ces comptes intérimaires ne sont pas nécessaires, **à condition de prendre en compte les opérations significatives** survenues entre les deux dates [V art. 111-6, p. 8 ; F03 § 35.1].
- **Application (1).**
  - Le 30 septembre précède le 31 décembre de trois mois, pas davantage : le règlement admettrait les comptes annuels de BÂCHELIS, **mais complétés** des opérations significatives d'octobre à décembre. Les intégrer **« tels quels »** est exclu : 30 % des ventes annuelles de bâches, 420 000 € d'achats de fils à TRAMÉVAL et la dette de 210 000 € envers elle se placent entre les deux dates. Le résultat consolidé couvrirait la période du 01/10/2025 au 30/09/2026 (585 000 €) au lieu de l'année 2026 (640 000 €), et les comptes réciproques ne concorderaient pas : la créance de TRAMÉVAL au 31/12/2026 n'aurait pas de dette en face.
  - Le **manuel** va plus loin, ce que le règlement permet (il dispense d'établir les comptes intérimaires, il ne l'interdit pas) : il exige une **situation intermédiaire au 31 décembre**. Le groupe retient donc la situation au 31/12/2026 : résultat de l'année civile **640 000 €**, dérogatoires et engagement de retraite au 31/12 (questions 1.6 et 1.7). L'approbation des comptes annuels ne change rien : elle concerne les comptes individuels, non la liasse de consolidation.
- **Place dans le processus (0,75).** La collecte des **liasses à une même date**, selon le plan de comptes du groupe, est la première étape : elle conditionne toutes les suivantes. Ensuite : retraitements d'homogénéisation et éliminations des écritures fiscales sur chaque liasse (questions 1.6 et 1.7), conversion des comptes des filiales étrangères (question 1.8), cumul, élimination des opérations internes, dont le rapprochement des comptes réciproques arrêtés au 31/12 (question 1.9), élimination des titres et partage des capitaux propres (questions 1.10 et 1.11), puis états de synthèse et annexe (question 1.12) [S F04 § 1 ; F03 § 35.1].

**Réponses tolérées** : réponse qui s'appuie sur le seul manuel, si l'insuffisance des comptes « tels quels » est démontrée par les opérations d'octobre à décembre (0,25 non attribué pour la règle) ; ordre des étapes conversion / retraitements inversé si chaque étape est justifiée.

**Erreurs fréquentes** : accepter les comptes au 30/09 sans ajustement ; affirmer que le règlement impose toujours des comptes intérimaires ; consolider quinze mois ou neuf mois ; omettre l'incidence sur les comptes réciproques (`JUR-G01`, `JUR-F07`).

**Références** : ANC 2020-01, art. 111-6 [V p. 8] ; F03 § 25.2 (comparaison IFRS 10 B92-B93), § 35.1 ; F04 § 1.

---

### 1.6 Amortissements dérogatoires (2,5 pts)

**Justification (0,5).** L'incidence des écritures passées pour la **seule application de la législation fiscale** est éliminée [V art. 272-1, p. 53 ; F04 R1].
- Chez BÂCHELIS, la différence entre le dégressif fiscal et le linéaire comptable a été déduite et sera réintégrée à la reprise : son élimination fait naître un **impôt différé passif** [V art. 272-8 ; F04 R1, § 21.1]. En 2026, la reprise (35 000 €) excède la dotation (20 000 €) : l'élimination **diminue** le résultat consolidé.
- Chez TRAMÉVAL, les frais d'acquisition des titres NÉFILAINE, incorporés au coût des titres, ne sont pas déductibles l'année de l'acquisition mais peuvent être **amortis fiscalement sur cinq ans** [V CGI art. 209, VII ; F04 § 15] : l'amortissement de 12 000 € n'a pas d'objet comptable (les titres ne s'amortissent pas), il est éliminé ; impôt différé passif sur le stock de 12 000 € [S F04 § 15, § 18 ; manuel]. L'économie d'impôt totale est traitée avec le coût d'acquisition (question 1.10 b).

**Tableau des incidences (1)**

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| BÂCHELIS : dérogatoires éliminés | + 90 000 | + 20 000 – 35 000 = – 15 000 | + 75 000 |
| BÂCHELIS : impôt différé passif (25 %) | – 22 500 | + 3 750 (produit) | – 18 750 |
| **BÂCHELIS : net** | **+ 67 500** | **– 11 250** | + 56 250 |
| TRAMÉVAL : dérogatoires sur frais éliminés | — | + 12 000 | + 12 000 |
| TRAMÉVAL : impôt différé passif (25 %) | — | – 3 000 (charge) | – 3 000 |
| **TRAMÉVAL : net** | **—** | **+ 9 000** | + 9 000 |

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (solde au 31/12/2026) | 75 000 | |
| RST.BACHELIS Résultat BÂCHELIS (15 000 × (1 – 25 %)) | 11 250 | |
| RSV.BACHELIS Réserves BÂCHELIS (90 000 × (1 – 25 %)) | | 67 500 |
| IDP Impôt différé passif (75 000 × 25 %) | | 18 750 |
| *C1 – Élimination des dérogatoires de BÂCHELIS (bilan), 0,25* | **86 250** | **86 250** |
| 78725 Reprises sur amortissements dérogatoires | 35 000 | |
| 68725 Dotations aux amortissements dérogatoires | | 20 000 |
| CH_ID Produit d'impôt différé (15 000 × 25 %) | | 3 750 |
| RES_CR Résultat | | 11 250 |
| *C1R – Annulation des dotations et reprises de 2026 (compte de résultat), 0,25* | **35 000** | **35 000** |
| 145 Amortissements dérogatoires (60 000 / 5) | 12 000 | |
| RST.TRAMEVAL Résultat TRAMÉVAL (12 000 × (1 – 25 %)) | | 9 000 |
| IDP Impôt différé passif (12 000 × 25 %) | | 3 000 |
| *C2 – Élimination des dérogatoires sur frais (bilan), 0,25* | **12 000** | **12 000** |
| CH_ID Charge d'impôt différé | 3 000 | |
| RES_CR Résultat | 9 000 | |
| 68725 Dotations aux amortissements dérogatoires | | 12 000 |
| *C2R – Annulation de la dotation sur frais (compte de résultat), 0,25* | **12 000** | **12 000** |

BÂCHELIS et TRAMÉVAL étant détenues à 100 % par le groupe, les incidences reviennent en totalité au groupe.

**Réponses tolérées** : comptes 6872 et 7872 ; dotation et reprise de BÂCHELIS présentées pour leur montant net (reprise nette de 15 000 €).

**Erreurs fréquentes** : porter le solde de clôture en réserves ; augmenter le résultat de BÂCHELIS alors que la reprise domine ; calculer l'impôt différé sur la seule dotation ; amortir les titres dans les comptes consolidés (`JUR-F05`, `JUR-G06`).

**Références** : CGI art. 209, VII [V] ; ANC 2020-01, art. 272-1, 272-8 [V p. 53, 57] ; F04 R1, § 15, § 18, § 21.1.

---

### 1.7 Engagements de retraite de BÂCHELIS (3,5 pts)

**Justification (1).** Le provisionnement des engagements de retraite est une **méthode de référence** du PCG, qui est aussi méthode de référence en consolidation ; les méthodes du groupe s'appliquent de manière homogène et les comptes d'une entité qui en suit une autre sont retraités [V PCG art. 121-5, 324-1 ; ANC art. 271-3, 271-5, p. 51-52 ; F04 § 1, R8]. Le manuel retient cette méthode : l'engagement que BÂCHELIS se contente de mentionner en annexe est **provisionné** dans les comptes consolidés, pour le montant de l'actuaire. Les indemnités n'étant déductibles qu'à leur versement, la provision a une base fiscale nulle : **impôt différé actif**, exemple cité par le règlement lui-même [V art. 272-8, p. 57 ; F04 R8].

**Tableau des incidences (1)**

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Provision pour indemnités de fin de carrière | – 240 000 | – 30 000 (dotation) | – 270 000 |
| Impôt différé actif (25 %) | + 60 000 | + 7 500 (produit) | + 67 500 |
| **Net** | **– 180 000** | **– 22 500** | – 202 500 |

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.BACHELIS Réserves BÂCHELIS (240 000 × (1 – 25 %)) | 180 000 | |
| RST.BACHELIS Résultat BÂCHELIS (30 000 × (1 – 25 %)) | 22 500 | |
| IDA Impôt différé actif (270 000 × 25 %) | 67 500 | |
| 1521 Provisions pour pensions et obligations similaires | | 270 000 |
| *C3 – Provision pour retraite de BÂCHELIS (bilan), 0,5* | **270 000** | **270 000** |
| 6815 Dotations aux provisions d'exploitation | 30 000 | |
| CH_ID Produit d'impôt différé (30 000 × 25 %) | | 7 500 |
| RES_CR Résultat | | 22 500 |
| *C3R – Dotation de 2026 (compte de résultat), 0,5* | **30 000** | **30 000** |

**Effets (0,5).** Le **résultat d'exploitation** consolidé diminue de **30 000 €** (dotation d'exploitation, manuel ; aucune indemnité versée, aucun écart actuariel) ; le résultat net de 22 500 € ; les **capitaux propres** consolidés de **202 500 €** (180 000 + 22 500 = 270 000 – 67 500), en totalité au groupe (BÂCHELIS à 100 %). Le passif consolidé comprend désormais une provision de 270 000 €, que l'annexe de BÂCHELIS seule ne faisait pas apparaître au bilan.

**Réponses tolérées** : dotation au compte 6815 ou à un compte de charges de personnel si l'effet sur le résultat d'exploitation est le même ; écriture de bilan présentée en deux temps.

**Erreurs fréquentes** : porter les 270 000 € en résultat de 2026 ; constater un impôt différé passif ; ne provisionner que la variation de 30 000 € ; considérer que la mention en annexe suffit dans les comptes consolidés (`JUR-G04`, `JUR-G06`, `JUR-F05`).

**Références** : PCG art. 121-5, 324-1 [V] ; ANC 2020-01, art. 271-3, 271-5, 272-8 [V p. 51-52, 57] ; F04 § 1, R8.

---

### 1.8 Conversion des comptes de TRAMÉVAL Canada (3,5 pts)

**Méthode (0,75).** La monnaie de fonctionnement d'une entité **autonome** est sa monnaie locale ; une entité non autonome est celle dont l'exploitation fait partie intégrante des activités d'une autre, notamment lorsque la monnaie de la consolidante est prépondérante pour ses opérations ou son financement, ou qu'elle lui est liée par des liens commerciaux ou financiers prépondérants, par exemple une filiale qui ne vend que des biens importés de la consolidante et lui remet les produits correspondants [V IR3 et IR4 sous art. 272-15, p. 59 ; F04 R13]. Les produits achetés au groupe ne représentent qu'environ 35 % de ses achats : ses liens commerciaux avec TRAMÉVAL ne sont pas prépondérants ; elle **fixe ses prix en dollars canadiens, recrute et paie ses salariés, choisit ses clients et se finance localement** en dollars canadiens ; elle conserve le produit de ses ventes : elle est **autonome**. Ses comptes sont convertis selon la **méthode du cours de clôture** : actifs et passifs au cours de clôture, produits et charges au cours moyen, capitaux propres aux cours historiques, la différence formant l'écart de conversion [V art. 272-17, p. 60 ; F04 R13 ; manuel].

**Conversion au 31/12/2026 (1,25)**

| Poste | CAD | Cours | Euros |
|---|---:|---:|---:|
| Matériel et agencements | 620 000 | 1,55 | 400 000 |
| Stocks | 1 860 000 | 1,55 | 1 200 000 |
| Clients | 1 395 000 | 1,55 | 900 000 |
| Disponibilités | 465 000 | 1,55 | 300 000 |
| **Total de l'actif** | **4 340 000** | | **2 800 000** |
| Emprunt bancaire | 930 000 | 1,55 | 600 000 |
| Fournisseurs et autres dettes | 930 000 | 1,55 | 600 000 |
| **Actif net** | **2 480 000** | 1,55 | **1 600 000** |
| Capital | 1 500 000 | 1,50 (historique) | 1 000 000 |
| Réserves au 01/01/2026 | 900 000 | historique | 600 000 |
| Dividende du 30/06/2026 | – 240 000 | 1,60 | – 150 000 |
| Résultat de 2026 | 320 000 | 1,60 (moyen) | 200 000 |
| **Écart de conversion cumulé** (solde) | | | **– 50 000** |

Contrôle : 1 000 000 + 600 000 – 150 000 + 200 000 – 50 000 = 1 600 000 €. TRAMÉVAL a reçu 75 % du dividende, soit **112 500 €** (180 000 CAD / 1,60).

**Écart de 2026 (0,75).** Écart cumulé au 31/12/2026 – écart au 31/12/2025 = – 50 000 – (– 100 000) = **+ 50 000 €**. Le dollar canadien s'est apprécié (1,60 puis 1,55 CAD pour 1 €) : l'actif net de la filiale vaut davantage en euros. Décomposition, à titre de contrôle : capitaux propres d'ouverture 2 400 000 × (1/1,55 – 1/1,60) = 48 387 ; résultat 320 000 × (1/1,55 – 1/1,60) = 6 452 ; dividende – 240 000 × (1/1,55 – 1/1,60) = – 4 839 ; total 50 000 €.

**Répartition de l'écart cumulé (0,75).** Les écarts de conversion sont inscrits dans les **capitaux propres consolidés**, au poste « Écarts de conversion », pour la part du groupe : **75 % × – 50 000 = – 37 500 €**, et dans les **intérêts minoritaires** pour la part des tiers : **– 12 500 €** [V art. 272-21, p. 61 ; F04 R13]. Ils ne passent pas par le résultat ; ils n'y seraient repris qu'en cas de cession ou de liquidation de la filiale [V art. 272-21].

**Réponses tolérées** : conversion du bilan présentée en deux colonnes (actif, passif) ; décomposition de l'écart de 2026 non demandée, non exigée ; écart calculé sur l'actif net (1 600 000 – 1 650 000).

**Erreurs fréquentes** : retenir le cours historique pour une filiale autonome ; conclure à une entité non autonome au seul motif qu'elle achète des produits du groupe ; convertir le résultat au cours de clôture ; convertir le dividende au cours moyen sans le dire (ici identique) ou l'oublier ; attribuer tout l'écart au groupe ; passer l'écart en résultat (`JUR-G04`, `JUR-F02`).

**Références** : ANC 2020-01, art. 272-15 (IR3, IR4), 272-17, 272-21 [V p. 59-61] ; F04 R13.

---

### 1.9 Opérations internes (4 pts)

#### Terrain de Thouars : plus-value interne montante

**Analyse (1).** Les plus-values entre entités intégrées sont **éliminées en totalité**, l'actif étant ramené à sa valeur antérieure, et l'impôt est corrigé ; l'élimination est **répartie entre le groupe et les minoritaires de l'entité qui a réalisé le résultat** [V art. 251-2, p. 45 ; F04 R14]. La vendeuse est NÉFILAINE, détenue à 65 % : l'opération est **montante**.

| | Montant |
|---|---:|
| Plus-value éliminée (200 000 – 120 000) | 80 000 |
| Impôt différé actif (80 000 × 25 %) | 20 000 |
| Incidence nette sur le résultat de NÉFILAINE | **– 60 000** |
| dont groupe (65 %) | **– 39 000** |
| dont minoritaires (35 %) | **– 21 000** |

Le terrain revient dans les comptes consolidés à **120 000 €**, sa valeur pour le groupe ; sa base fiscale chez TRAMÉVAL est 200 000 € : différence déductible, **impôt différé actif** de 20 000 € [V art. 272-8 ; F04 R14]. Non amortissable, le terrain ne donne lieu à aucune correction d'amortissement : l'élimination subsiste, en réserves, tant que le terrain reste dans le groupe, et la plus-value ne sera constatée qu'à sa cession à un tiers.

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.NEFILAINE Résultat NÉFILAINE (80 000 × (1 – 25 %)) | 60 000 | |
| IDA Impôt différé actif (80 000 × 25 %) | 20 000 | |
| 2111 Terrains nus (terrain de Thouars) | | 80 000 |
| *C4 – Élimination de la plus-value interne (bilan), 0,5* | **80 000** | **80 000** |
| 757 Produits des cessions d'immobilisations (NÉFILAINE) | 200 000 | |
| 657 Valeurs comptables des immobilisations cédées (NÉFILAINE) | | 120 000 |
| CH_ID Produit d'impôt différé (80 000 × 25 %) | | 20 000 |
| RES_CR Résultat | | 60 000 |
| *C4R – Annulation de la cession interne (compte de résultat), 0,5* | **200 000** | **200 000** |

#### Dividendes reçus par TRAMÉVAL (1)

**Analyse (0,5).** Les dividendes entre entités consolidées sont éliminés en totalité [V art. 251-2 ; F04 R14] : le résultat de la filiale qui les verse est déjà dans le résultat consolidé, ils le compteraient deux fois. Le dividende de TRAMÉVAL Canada (**112 500 €**) et celui de CAPTISSE (**10 000 €**) quittent le résultat de TRAMÉVAL et rejoignent ses réserves. Pour CAPTISSE, mise en équivalence, le dividende reçu n'est pas un produit du groupe : il réduit la quote-part de capitaux propres revenant au groupe, déjà calculée sur les réserves de CAPTISSE après distribution (question 1.11 b) [S F05 § 4, § 5].

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.TRAMEVAL Résultat TRAMÉVAL (112 500 + 10 000) | 122 500 | |
| RSV.TRAMEVAL Réserves TRAMÉVAL | | 122 500 |
| *C5 – Élimination des dividendes reçus (bilan), 0,25* | **122 500** | **122 500** |
| 7611 Revenus des titres de participation | 122 500 | |
| RES_CR Résultat | | 122 500 |
| *C5R – Élimination des dividendes reçus (compte de résultat), 0,25* | **122 500** | **122 500** |

#### Fils vendus à BÂCHELIS (1)

Créance et dette, produits et charges réciproques, éliminés en totalité, sans incidence sur le résultat [V art. 251-1, p. 45]. Les fils ayant été mis en fabrication, aucun résultat interne ne reste dans un actif du groupe.

| Compte | Débit | Crédit |
|---|---:|---:|
| 401.BACHELIS Fournisseurs – dette envers TRAMÉVAL | 210 000 | |
| 411.TRAMEVAL Clients – créance sur BÂCHELIS | | 210 000 |
| *C6 – Élimination des soldes réciproques (bilan), 0,5* | **210 000** | **210 000** |
| 701 Ventes de produits finis (TRAMÉVAL) | 1 400 000 | |
| 601 Achats stockés – matières premières (BÂCHELIS) | | 1 400 000 |
| *C6R – Élimination des ventes de fils (compte de résultat), 0,5* | **1 400 000** | **1 400 000** |

**Réponses tolérées** : terrain au compte 211 ; élimination des dividendes présentée dans les écritures de partage ; ventes de fils éliminées au compte 7011 ou 6011.

**Erreurs fréquentes** : imputer toute la plus-value au groupe ou la partager à 60 / 40 ; oublier l'impôt différé ou en faire un passif ; amortir l'élimination ; éliminer le dividende de CAPTISSE contre ses titres sans le reclasser en réserves ; laisser les ventes de fils dans le chiffre d'affaires consolidé (`JUR-G01`, `JUR-G04`, `JUR-F04`).

**Références** : ANC 2020-01, art. 251-1, 251-2, 262-3, 272-8 [V p. 45, 49, 57] ; F04 R14 ; F05 § 4, § 5.

---

### 1.10 Entrée de NÉFILAINE (6 pts)

#### a. Coût d'acquisition, actif net réévalué, écart d'acquisition et minoritaires (3 pts)

| | Montant |
|---|---:|
| Prix de 65 % du capital | 1 795 000 |
| Frais d'acquisition nets d'impôt (60 000 × (1 – 25 %)) | 45 000 |
| **Coût d'acquisition (1)** | **1 840 000** |
| Capital | 1 000 000 |
| Réserves (dont résultat de 2025) | 1 900 000 |
| Écart d'évaluation du terrain de l'usine | + 80 000 |
| Écart d'évaluation du bâtiment | + 320 000 |
| Impôt différé passif (400 000 × 25 %) | – 100 000 |
| **Actif net réévalué au 01/01/2026 (1)** | **3 200 000** |
| Quote-part acquise (65 % × 3 200 000) | 2 080 000 |
| **Écart d'acquisition négatif (1 840 000 – 2 080 000) (0,5)** | **– 240 000** |
| **Intérêts minoritaires à l'entrée (35 % × 3 200 000) (0,5)** | **1 120 000** |

- Le coût d'acquisition comprend la rémunération remise au vendeur **et les coûts directement imputables, nets de l'économie d'impôt** [V art. 231-2, 231-3, p. 20 ; F05 § 1.1] : 1 855 000 € dans les comptes de TRAMÉVAL, 1 840 000 € dans les comptes consolidés.
- Les actifs et passifs identifiables sont évalués en totalité à leur valeur d'entrée, impôt différé compris ; l'écart ne porte que sur la part de l'acquéreur ; les minoritaires sont calculés sur l'actif net réévalué [V art. 231-9, 232-1, p. 22-24 ; F05 § 1.2, § 1.3]. La marque et le savoir-faire, sans marché actif, ne sont pas comptabilisés : ils augmenteraient l'écart négatif [V art. 231-12, p. 24 ; F05 § 1.3].

#### b. Origine, traitement et écritures (3 pts)

**Analyse (1,25).**
- **Origine.** Un écart négatif correspond généralement soit à une acquisition dans des **conditions avantageuses**, soit à une **rentabilité insuffisante** de l'entité acquise [V IR4 sous art. 231-12, p. 24 ; F05 § 8]. Ici, le prix a été fixé entre parties indépendantes, après mise en concurrence de trois acquéreurs, en tenant compte des **pertes attendues en 2026 et 2027 et des dépenses du plan de redressement** ; les évaluations ont été confirmées après réexamen : l'écart traduit la faible rentabilité attendue de NÉFILAINE, non une bonne affaire.
- **Traitement.** L'écart est inscrit **au passif**, en comptes de régularisation, et **rapporté au résultat sur une durée qui reflète les hypothèses retenues et les conditions déterminées lors de l'acquisition** [V art. 231-12, p. 24 ; F05 § 1.3] : la durée du plan, trois ans, soit **80 000 € par an** (240 000 / 3) de 2026 à 2028, qui viennent compenser les pertes prévues. Seule une acquisition dans des conditions avantageuses aurait justifié une reprise immédiate [V IR3 sous art. 231-12]. La reprise figure dans le **résultat d'exploitation**, sur la ligne « reprises des écarts d'acquisition négatifs liés aux entités intégrées » [V IR3 sous art. 231-12 ; art. 281-2, p. 67 ; F05 § 1.3]. Elle revient **en totalité au groupe** : l'écart ne porte que sur sa part. Solde au 31/12/2026 : **160 000 €**.
- **Comparaison IFRS (une phrase).** Selon les IFRS, après réexamen des évaluations, l'excédent serait comptabilisé **immédiatement en profit** à la date d'acquisition, sans étalement, et les frais de 60 000 € seraient des charges, ce qui porterait l'excédent à 1 795 000 – 2 080 000 = – 285 000 € avec des minoritaires à la quote-part de l'actif net [V IFRS 3 § 34, 36, 53 ; F05 § 5].

**Écritures (1,75)**

| Compte | Débit | Crédit |
|---|---:|---:|
| IDA Impôt différé actif – économie d'impôt sur les frais (60 000 × 25 %) | 15 000 | |
| 261.TRAMEVAL Titres de participation NÉFILAINE | | 15 000 |
| *C7 – Titres ramenés au coût d'acquisition consolidé (bilan), 0,25* | **15 000** | **15 000** |
| 2115 Terrains bâtis (usine de Saint-Varent) | 80 000 | |
| 2131 Bâtiments (usine de Saint-Varent) | 320 000 | |
| RST.NEFILAINE Résultat NÉFILAINE (40 000 × (1 – 25 %)) | 30 000 | |
| 2813 Amortissements des constructions (320 000 / 8) | | 40 000 |
| IDP Impôt différé passif ((80 000 + 280 000) × 25 %) | | 90 000 |
| RSV.NEFILAINE Réserves NÉFILAINE, à la date d'acquisition (400 000 × (1 – 25 %)) | | 300 000 |
| *C8 – Écarts d'évaluation et amortissement de 2026 (bilan), 0,5* | **430 000** | **430 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 40 000 | |
| CH_ID Produit d'impôt différé (40 000 × 25 %) | | 10 000 |
| RES_CR Résultat | | 30 000 |
| *C8R – Amortissement de l'écart d'évaluation (compte de résultat), 0,25* | **40 000** | **40 000** |
| EA_NEG.NEFILAINE Écart d'acquisition négatif NÉFILAINE | 80 000 | |
| RST_G Résultat consolidé – part du groupe | | 80 000 |
| *C9 – Reprise de 2026 de l'écart négatif (bilan), 0,5* | **80 000** | **80 000** |
| RES_CR Résultat | 80 000 | |
| REP_EA_NEG Reprise de l'écart d'acquisition négatif NÉFILAINE | | 80 000 |
| *C9R – Reprise de 2026 (compte de résultat), 0,25* | **80 000** | **80 000** |

- **C7** applique la convention du manuel : l'économie d'impôt de 15 000 € sur les frais, obtenue par les déductions étalées sur cinq ans, est inscrite en impôt différé actif dès l'acquisition ; les titres sont ramenés à 1 840 000 €. Avec l'impôt différé passif de 3 000 € né de l'élimination des dérogatoires (C2), l'actif net d'impôt différé est de 12 000 € = 25 % × 48 000 € de frais restant à déduire [S F04 § 18 ; manuel]. Les frais n'affectent pas le résultat consolidé de 2026.
- **C8** : l'amortissement de l'écart d'évaluation du bâtiment, net d'impôt (– 30 000 €), diminue le résultat de NÉFILAINE et se partage au partage : groupe – 19 500 €, minoritaires – 10 500 €. Le terrain n'est pas amorti ; impôt différé passif de 20 000 € sur le terrain et de 70 000 € sur le bâtiment.
- L'écart négatif lui-même est constaté par l'élimination des titres (C12, question 1.11 a).

**Réponses tolérées** : frais incorporés directement dans l'écriture d'élimination des titres ; écarts d'évaluation intégrés à l'écriture d'élimination des titres, si l'amortissement de 2026 est passé en résultat ; frais retenus nets d'impôt sans écriture C7, si l'économie est commentée (0,25 non attribué).

**Erreurs fréquentes** : coût limité au prix (écart de – 285 000 €) ou frais retenus bruts (écart de – 225 000 €) ; écart calculé sur les capitaux propres comptables (1 840 000 – 65 % × 2 900 000 = – 45 000 €) ; écart négatif repris en totalité en 2026 ou porté en capitaux propres ; reprise partagée avec les minoritaires ; comptabilisation de la marque pour « réduire » l'écart ; amortissement du terrain (`JUR-G02`, `JUR-G04`, `JUR-F07`).

**Références** : IFRS 3 § 34, 36, 53 [V] ; ANC 2020-01, art. 231-2, 231-3, 231-9, 231-12 (IR3, IR4), 232-1, 272-8, 281-2 [V p. 20-24, 57, 67] ; F04 § 18 ; F05 § 1.1 à § 1.3, § 5, § 8.

---

### 1.11 Partage et capitaux propres consolidés (7 pts)

#### a. TRAMÉVAL, BÂCHELIS, TRAMÉVAL Canada et NÉFILAINE (4 pts)

**TRAMÉVAL retraitée (0,75)**

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 15 400 000 | 2 480 000 |
| C5 Dividendes reçus éliminés | + 122 500 | – 122 500 |
| C2 Dérogatoires sur frais éliminés (nets d'impôt) | | + 9 000 |
| **TRAMÉVAL retraitée** | **15 522 500** | **2 366 500** |

Le capital de TRAMÉVAL (6 000 000 €) est le capital consolidé. La plus-value sur le terrain, réalisée par NÉFILAINE, est imputée à NÉFILAINE (C4).

**BÂCHELIS (0,5)** : réserves retraitées 3 600 000 + 67 500 (C1) – 180 000 (C3) = **3 487 500 €** ; résultat retraité 640 000 – 11 250 (C1) – 22 500 (C3) = **606 250 €**, entièrement au groupe ; après élimination des titres (2 000 000 €) contre le capital, réserves du groupe 3 487 500 €.

**TRAMÉVAL Canada (0,75)**

| | Total | Groupe 75 % | Minoritaires 25 % |
|---|---:|---:|---:|
| Capital et réserves convertis (1 000 000 + 600 000 – 150 000) | 1 450 000 | 1 087 500 | 362 500 |
| Élimination des titres | | – 750 000 | |
| **Réserves** | | **337 500** | **362 500** |
| Résultat converti | 200 000 | 150 000 | 50 000 |
| Écart de conversion cumulé | – 50 000 | – 37 500 | – 12 500 |
| **Total** | 1 600 000 | | **400 000** |

**NÉFILAINE (1)**

Capitaux propres retraités au 31/12/2026 : capital 1 000 000 € ; réserves 1 900 000 + 300 000 (C8) = 2 200 000 € (soit 3 200 000 €, l'actif net réévalué d'entrée, aucun dividende) ; résultat – 150 000 – 30 000 (C8) – 60 000 (C4) = **– 240 000 €** ; total **2 960 000 €**.

| | Total | Groupe 65 % | Minoritaires 35 % |
|---|---:|---:|---:|
| Capital et réserves retraités | 3 200 000 | 2 080 000 | 1 120 000 |
| Élimination des titres (1 855 000 – 15 000) | | – 1 840 000 | |
| Écart d'acquisition négatif | | – 240 000 | |
| **Réserves** | | **0** | **1 120 000** |
| Résultat individuel | – 150 000 | – 97 500 | – 52 500 |
| Amortissement de l'écart d'évaluation, net (C8) | – 30 000 | – 19 500 | – 10 500 |
| Plus-value interne, nette (C4) | – 60 000 | – 39 000 | – 21 000 |
| **Résultat retraité** | **– 240 000** | **– 156 000** | **– 84 000** |
| Reprise de l'écart négatif (C9), au groupe seul | | + 80 000 | |

Intérêts minoritaires au 31/12/2026 : 1 120 000 – 84 000 = **1 036 000 €** (35 % × 2 960 000). Les réserves du groupe sont nulles : NÉFILAINE, acquise le 01/01/2026, n'apporte aucune réserve antérieure à l'entrée.

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.BACHELIS Capital BÂCHELIS | 2 000 000 | |
| RSV.BACHELIS Réserves BÂCHELIS retraitées | 3 487 500 | |
| RST.BACHELIS Résultat BÂCHELIS retraité | 606 250 | |
| 261.TRAMEVAL Titres de participation BÂCHELIS | | 2 000 000 |
| RSV_G Réserves consolidées – part du groupe | | 3 487 500 |
| RST_G Résultat consolidé – part du groupe | | 606 250 |
| *C10 – Élimination des titres BÂCHELIS (bilan), 0,25* | **6 093 750** | **6 093 750** |
| CAP_ELIM.CANADA Capital TRAMÉVAL Canada (1 500 000 CAD / 1,50) | 1 000 000 | |
| RSV.CANADA Réserves converties (600 000 – 150 000) | 450 000 | |
| RST.CANADA Résultat converti | 200 000 | |
| ECV_G Écarts de conversion – part du groupe | 37 500 | |
| ECV_M Intérêts minoritaires – écart de conversion | 12 500 | |
| ECV.CANADA Écart de conversion de TRAMÉVAL Canada | | 50 000 |
| 261.TRAMEVAL Titres de participation TRAMÉVAL Canada | | 750 000 |
| RSV_G Réserves consolidées – part du groupe | | 337 500 |
| RST_G Résultat consolidé – part du groupe | | 150 000 |
| RSV_M Intérêts minoritaires – capital et réserves | | 362 500 |
| RST_M Intérêts minoritaires – résultat | | 50 000 |
| *C11 – Élimination des titres TRAMÉVAL Canada et partage (bilan), 0,25* | **1 700 000** | **1 700 000** |
| CAP_ELIM.NEFILAINE Capital NÉFILAINE | 1 000 000 | |
| RSV.NEFILAINE Réserves NÉFILAINE retraitées | 2 200 000 | |
| RST_G Résultat consolidé – part du groupe (65 % × – 240 000) | 156 000 | |
| RST_M Intérêts minoritaires – résultat (35 % × – 240 000) | 84 000 | |
| 261.TRAMEVAL Titres de participation NÉFILAINE (1 855 000 – 15 000) | | 1 840 000 |
| EA_NEG.NEFILAINE Écart d'acquisition négatif | | 240 000 |
| RSV_M Intérêts minoritaires – capital et réserves (35 % × 3 200 000) | | 1 120 000 |
| RST.NEFILAINE Résultat NÉFILAINE retraité (perte) | | 240 000 |
| *C12 – Élimination des titres NÉFILAINE et partage (bilan), 0,5* | **3 440 000** | **3 440 000** |

#### b. Mise en équivalence de CAPTISSE (1 pt)

- **Valeur des titres mis en équivalence** : 25 % × (400 000 + 240 000 + 120 000) = **190 000 €** ; aucun écart (créée sans écart) [V art. 221-4, 262-2 ; F05 § 4].
- **Quote-part de résultat** : 25 % × 120 000 = **30 000 €**, sur la ligne « résultat net lié aux entités mises en équivalence » [V art. 262-3, p. 49].
- **Réserves du groupe** : 25 % × 640 000 – 100 000 = **60 000 €** (190 000 – 100 000 – 30 000). Le dividende de 10 000 € reçu en 2026, sorti des réserves de CAPTISSE, a été reclassé dans les réserves de TRAMÉVAL (C5) *(0,5 pour ces trois montants)*.

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence (25 % × 760 000) | 190 000 | |
| 261.TRAMEVAL Titres de participation CAPTISSE | | 100 000 |
| RSV_G Réserves consolidées – part du groupe | | 60 000 |
| RST_G Résultat consolidé – part du groupe | | 30 000 |
| *C13 – Mise en équivalence de CAPTISSE (bilan), 0,25* | **190 000** | **190 000** |
| RES_CR Résultat | 30 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence | | 30 000 |
| *C13R – Quote-part de résultat de CAPTISSE (compte de résultat), 0,25* | **30 000** | **30 000** |

#### c. Capitaux propres consolidés au 31/12/2026 (2 pts)

| | Réserves | Résultat | Écart de conversion | Minoritaires (réserves + résultat + écart) |
|---|---:|---:|---:|---:|
| TRAMÉVAL retraitée | 15 522 500 | 2 366 500 | | |
| BÂCHELIS | 3 487 500 | 606 250 | | |
| TRAMÉVAL Canada | 337 500 | 150 000 | – 37 500 | 362 500 + 50 000 – 12 500 = 400 000 |
| NÉFILAINE (après écart négatif) | 0 | – 156 000 + 80 000 = – 76 000 | | 1 120 000 – 84 000 = 1 036 000 |
| CAPTISSE | 60 000 | 30 000 | | |
| **Total** | **19 407 500** *(0,5)* | **3 076 750** *(0,5)* | **– 37 500** | **1 436 000** *(0,5)* |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital | 6 000 000 |
| Réserves consolidées | 19 407 500 |
| Résultat net part du groupe | 3 076 750 |
| Écart de conversion – part du groupe | – 37 500 |
| **Capitaux propres part du groupe** *(0,25)* | **28 446 750** |
| **Intérêts minoritaires** (dont résultat – 34 000 = 50 000 – 84 000) | **1 436 000** |
| Capitaux propres de l'ensemble | 29 882 750 |
| **Résultat net de l'ensemble consolidé** (3 076 750 – 34 000) *(0,25)* | **3 042 750** |

Contrôle par l'actif net : capitaux propres individuels (23 892 000 + 6 315 000 + 2 750 000) + actif net converti de TRAMÉVAL Canada 1 600 000 = 34 557 000 ; – impôts différés passifs sur les dérogatoires (18 750 + 3 000) – provision nette (202 500) – plus-value nette (60 000) + économie d'impôt sur les frais 15 000 + écarts d'évaluation nets 270 000 (400 000 – 40 000 – 90 000) – titres éliminés (2 000 000 + 750 000 + 1 855 000 + 100 000) + titres mis en équivalence 190 000 – écart négatif restant 160 000 = **29 882 750 €**. Contrôle du résultat de l'ensemble : résultats individuels (2 480 000 + 640 000 – 150 000 + 200 000) – 122 500 + 9 000 – 11 250 – 22 500 – 30 000 – 60 000 + 80 000 + 30 000 = 3 042 750 €.

**Réponses tolérées** : réserves et résultat consolidés présentés sur une seule ligne (22 484 250 €) avec la mention du résultat ; écart négatif présenté séparément des réserves de NÉFILAINE, si le total est juste ; écart de conversion inclus dans une ligne « autres » des capitaux propres part du groupe.

**Erreurs fréquentes** : partager le résultat individuel de NÉFILAINE sans les retraitements ; partager la reprise de l'écart négatif avec les minoritaires ; laisser l'écart de conversion du groupe dans les réserves en plus de sa ligne ; attribuer tout l'écart de conversion au groupe ; inclure les intérêts minoritaires dans les capitaux propres part du groupe ; oublier les dividendes éliminés chez TRAMÉVAL (`JUR-G03`, `JUR-G04`, `JUR-F04`).

**Références** : ANC 2020-01, art. 221-2, 221-4, 231-9, 231-12, 232-1, 262-2, 262-3, 272-21, 281-1 [V p. 18-24, 49, 61, 66] ; F04 R13 ; F05 § 1.3, § 4 ; F14 § 1.2.

---

### 1.12 Bilan consolidé et annexe (5,5 pts)

#### a. Bilan consolidé au 31/12/2026 (4 pts)

| Actif | Montant | Passif | Montant |
|---|---:|---|---:|
| Immobilisations incorporelles | 1 240 000 | **Capitaux propres (part du groupe)** | **28 446 750** |
| Immobilisations corporelles | 24 870 000 | Capital (de TRAMÉVAL) | 6 000 000 |
| **Immobilisations financières** | **1 060 000** | Réserves et résultat consolidés (dont résultat 3 076 750) | 22 484 250 |
| Titres mis en équivalence | **190 000** | Autres (écarts de conversion) | – 37 500 |
| Stocks et en-cours | 13 560 000 | **Intérêts minoritaires** | **1 436 000** |
| Clients et comptes rattachés | 15 420 000 | **Provisions** (dont retraite de BÂCHELIS 270 000) | **1 350 000** |
| **Autres créances et comptes de régularisation** (dont impôts différés actifs 80 750) | **2 410 750** | Emprunts et dettes financières | 9 900 000 |
| Disponibilités | 3 150 000 | Fournisseurs et comptes rattachés | 14 338 000 |
| | | **Autres dettes et comptes de régularisation** (dont écarts d'acquisition négatifs 160 000 et impôts différés passifs 90 000) | **6 430 000** |
| **Total de l'actif** | **61 900 750** | **Total du passif** | **61 900 750** |

- **Immobilisations financières (0,5).** Titres de MAILLORÈNE, entité exclue : **900 000 €** en titres de participation [V art. 212-3 ; F03 § 41.2], plus 160 000 € de dépôts : 1 060 000 €. **Titres mis en équivalence (0,25)** : CAPTISSE, 190 000 €, poste distinct de l'actif immobilisé [V art. 281-1, p. 66 ; F14 § 1.2].
- **Impôts différés (1).** Présentés pour leur **solde net par entité fiscale** (manuel ; art. 272-14) : TRAMÉVAL, actif 15 000 + 20 000 – passif 3 000 = **actif net 32 000 €** ; BÂCHELIS, actif 67 500 – passif 18 750 = **actif net 48 750 €** ; NÉFILAINE, **passif 90 000 €**. Autres créances : 2 330 000 + 80 750 = 2 410 750 €, « dont impôts différés actifs » [V art. 281-1, note (4) ; F04 § 1].
- **Capitaux propres et minoritaires (0,75).** Capital et primes de la mère, réserves et résultat consolidés, et une ligne « autres » détaillée dans l'analyse de la variation des capitaux propres, où figurent les **écarts de conversion** du groupe (– 37 500 €) [V art. 272-21, 281-1 note (3) ; F14 § 1.2, § 1.4]. Les **intérêts minoritaires** forment une rubrique distincte, hors des capitaux propres part du groupe, écart de conversion des minoritaires compris (1 436 000 €) [V art. 281-1 ; F14 § 1.2].
- **Provisions (0,25).** 1 080 000 + provision pour retraite de BÂCHELIS 270 000 = 1 350 000 €.
- **Autres dettes (1).** 6 180 000 + impôts différés passifs 90 000 + **écart d'acquisition négatif** restant 160 000 = 6 430 000 €. Le modèle de l'ANC le classe dans les autres dettes et comptes de régularisation, « dont écarts d'acquisition négatifs », et non en diminution des immobilisations ni dans les capitaux propres [V art. 231-12, 281-1 ; F05 § 1.3 ; F14 § 1.2].
- **Équilibre (0,25).** Total de l'actif = total du passif = **61 900 750 €**, le total du bilan des chiffres clés de l'annexe 1.1.

#### b. Annexe : exclusion de MAILLORÈNE et écart de NÉFILAINE (1,5 pt)

- **MAILLORÈNE (0,75).** Nom et siège (SAS MAILLORÈNE, Moncoutant), fraction du capital détenue (60 %) et **motif de l'exclusion** : titres détenus uniquement en vue de leur cession ultérieure, décision de revente antérieure à l'acquisition, promesse de vente du 20/12/2026 pour une cession prévue en juin 2027, aucune intervention dans la gestion [V L. 233-19 ; art. 282-5, p. 75-76 ; F14 § 22] ; inscription des titres parmi les titres de participation, pour leur coût (900 000 €), et indication utile de ses chiffres (dettes financières de 1 100 000 €, chiffre d'affaires depuis l'acquisition), en application de l'exigence d'information significative (S, art. 111-4).
- **Écart négatif de NÉFILAINE (0,75).** À la date d'entrée : coût d'acquisition (1 840 000 €, frais nets compris), modalités de détermination de la valeur d'entrée des actifs (terrain et bâtiment réévalués ; marque et savoir-faire non comptabilisés faute de marché actif), montant de l'écart (240 000 €) et **justification de son caractère négatif** : rentabilité insuffisante attendue, pertes prévues en 2026 et 2027 [V art. 282-7, p. 76 ; F14 § 22] ; méthode et durée de reprise (linéaire sur les trois ans du plan), montant repris en 2026 (80 000 €) et solde (160 000 €) [V art. 282-22, p. 83 ; F14 § 19].

**Réponses tolérées** : bilan présenté sans les sous-détails des capitaux propres, si le total part du groupe et les minoritaires sont justes ; impôts différés présentés sans compensation, si la règle de compensation par entité est mentionnée (0,25 non attribué).

**Erreurs fréquentes** : présenter les intérêts minoritaires dans les capitaux propres part du groupe ; porter l'écart négatif en déduction de l'actif ou en capitaux propres ; inscrire les titres de MAILLORÈNE en titres mis en équivalence ou les supprimer ; compenser les impôts différés de sociétés différentes ; oublier la provision pour retraite (`JUR-F07`, `JUR-F04`).

**Références** : C. com. L. 233-19 [V] ; ANC 2020-01, art. 111-4, 212-3, 231-12, 272-14, 272-21, 281-1, 282-5, 282-7, 282-22 [V p. 7-8, 18, 24, 59, 61, 66, 75-77, 83] ; F03 § 41.2 ; F04 § 1 ; F05 § 1.3 ; F14 § 1.2, § 1.4, § 19, § 22.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Scission, effets, distinction avec deux apports partiels d'actif ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur de plein droit : conditions, MOBALDINE, engagements des bénéficiaires, boni et profit d'échange | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Valeurs d'échange, parités exactes, actions à rémunérer et à émettre, SIÉLOR | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2,5 |
| 2.4 Parité de 1 pour 2, soulte, plafond légal, bénéficiaires, équité | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2,5 |
| 2.5 Contrôle distinct, répartition du capital, deux apports à l'endroit, valeur réelle | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.6 Provision pour impôts, fonds commercial, composition des deux apports | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2,5 |
| 2.7 Part non rémunérée, coût affecté, boni, résultats accumulés, ventilation et analyse | `1.2.e` Calculer et analyser le boni ou mali de fusion | 2,5 |
| 2.8 a) VITRÈNE : capital, prime, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1,5 |
| 2.8 b) SIÉLOR : capital, prime, apports | `1.3.a` | 1 |
| 2.8 c) MOBALDINE : transmission, droits et règlement | `1.3.a` | 1 |
| 2.9 Annulation des actions MOBALDINE, boni, actions SIÉLOR reçues | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.10 Frais de scission, extinction du prêt, primes finales | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.11 Note à Mme CORVIÈRE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1 |
| **Total** | | **25** |

---

### 2.1 Scission ou apports des deux activités par MOBALDINE (2 pts)

- *Scission (0,75 pt).* MOBALDINE transmet son patrimoine à **plusieurs sociétés existantes**, VITRÈNE et SIÉLOR [V C. com. L. 236-18, al. 1, F01 § 1]. Elle est **dissoute sans liquidation** ; chaque activité passe à sa bénéficiaire **à titre universel**, avec ses actifs et ses dettes, dans l'état où elle se trouve le 1er avril 2027 [V L. 236-19, renvoi à L. 236-3, I, F01 § 1 et § 6]. Les associés de MOBALDINE deviennent associés des deux bénéficiaires : ils reçoivent **directement** des actions VITRÈNE et SIÉLOR et, le cas échéant, une soulte en espèces [V L. 236-18, al. 3]. VITRÈNE ne reçoit pas ses propres actions pour les 8 000 actions MOBALDINE qu'elle détient [V L. 236-3, II, 1°, F01 § 5.1].
- *Apports partiels d'actif (0,75 pt).* MOBALDINE apporterait chaque activité, branche autonome, et **recevrait elle-même** les actions des deux bénéficiaires [V PCG art. 710-2, F01 § 1]. Elle **subsisterait**, sans activité, comme société holding détenant des participations minoritaires dans VITRÈNE et dans SIÉLOR ; la famille AUZANNEAU resterait associée de MOBALDINE, et non des repreneurs, et n'aurait accès à la valeur de ses actions que par des dividendes ou une cession des actions MOBALDINE ; VITRÈNE resterait associée à 20 % de cette holding au lieu d'être associée de SIÉLOR. La scission, au contraire, fait disparaître l'intermédiaire et place chaque associé, VITRÈNE comprise, directement au capital des repreneurs.
- *Pour la société (0,25 pt).* Dans la scission, MOBALDINE constate un résultat de transmission, puis disparaît (2.8 c) ; dans les apports, elle inscrirait des titres de participation pour la valeur des apports [V PCG art. 1212-26, F01 § 9] et poursuivrait son existence.
- *Texte comptable (0,25 pt).* Les apports sont enregistrés par les bénéficiaires selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui vise la scission comme la fusion et l'apport partiel d'actif [V art. 710-1 et 710-2, F01 § 1]. Les aspects juridiques du traité ne relèvent pas de la mission : aucun avis n'est attendu.

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions (0,75 pt).* Les trois sociétés sont passibles de l'IS [V CGI art. 210 C-1, F02 § 1]. MOBALDINE comporte **deux branches complètes d'activité** et chaque bénéficiaire en reçoit une : le régime de l'art. 210 A s'applique **de plein droit**, sans agrément et sans engagement de conservation des actions reçues [V CGI art. 210 B-1, al. 2, et 210 B-3, F02 § 1]. L'opération entre dans la définition fiscale de la scission : transmission de tout le patrimoine lors de la dissolution sans liquidation, contre des actions des bénéficiaires attribuées aux associés proportionnellement à leurs droits et une **soulte qui ne dépasse pas 10 % de la valeur nominale des actions attribuées** (160 000 € pour 192 000 €, 2.4) [V CGI art. 210-0 A, I, 2°] ; la renonciation de VITRÈNE à recevoir ses propres actions ne l'en fait pas sortir [V même art., I, 3°, F02 § 1]. MOBALDINE n'a aucun patrimoine étranger à ses deux activités (annexe 2.3). Le régime s'applique **globalement** aux deux apports, et chaque bénéficiaire en respecte les obligations, précisées par le traité [V BOI-IS-FUS-20-30-10 § 10 et 20, F02 § 1].
- *Conséquences pour MOBALDINE (0,5 pt).* Le résultat de scission (2 000 000 €, 2.8 c), qui correspond aux plus-values sur les éléments apportés, **n'est pas soumis à l'IS** [V CGI art. 210 A-1, F02 § 2] : il est déduit extra-comptablement. Le résultat du 1er janvier au 31 mars 2027 est imposé immédiatement ; l'impôt figure déjà dans les dettes fiscales (annexe 2.4) [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2]. MOBALDINE n'a ni provision réglementée, ni déficit à transférer. Les membres de la famille AUZANNEAU ne sont pas imposés sur l'échange de leurs actions l'année de l'opération, sauf à concurrence de la soulte reçue [V CGI art. 150-0 B, al. 1 et 3, F02 § 2 quater].
- *Engagements des bénéficiaires (0,5 pt)* [V CGI art. 210 A-3, F02 § 2 ; BOI-IS-FUS-20-30-10 § 50] :
  - plus-values sur les biens **non amortissables** (terrain chez VITRÈNE, fonds commerciaux chez les deux bénéficiaires) : plus-value d'une cession future calculée d'après leur valeur fiscale chez MOBALDINE (400 000 € pour le terrain, zéro pour les fonds commerciaux) [V 210 A-3 c] ;
  - plus-values sur les biens **amortissables** (bâtiment chez VITRÈNE, 400 000 € ; machines chez SIÉLOR, 200 000 €) : **réintégrées de manière échelonnée** dans le résultat imposable de la bénéficiaire, qui amortit ces biens sur leur valeur d'apport [V 210 A-3 d] ; c'est l'impôt différé correspondant que chaque bénéficiaire inscrit en **provision pour impôts** (2.6), reprise à mesure des réintégrations [V F01 § 3.3] ;
  - stocks, créances et dettes : repris pour leur valeur chez MOBALDINE, égale à leur valeur réelle (aucun profit à imposer).
- *Boni et profit d'échange chez VITRÈNE (0,75 pt).*
  - Le **boni** (552 000 €, 2.7), plus-value dégagée à l'annulation des actions MOBALDINE correspondant à ses droits, n'est pas soumis à l'IS [V CGI art. 210 A-1, al. 2, F02 § 2 bis] : la part inscrite en résultat financier, **300 000 €**, est déduite extra-comptablement [V BOI-IS-FUS-10-50-20 § 1, F02 § 2 bis] ; la part inscrite en capitaux propres (252 000 €) ne passe pas par le résultat.
  - Le **profit d'échange** des actions MOBALDINE contre des actions SIÉLOR (560 000 – 192 000 = **368 000 €**, 2.9) peut être rattaché au résultat de l'exercice où les actions SIÉLOR seront cédées ; VITRÈNE retenant ce rattachement (aucune soulte reçue), le profit est **déduit extra-comptablement** en 2027 ; la valeur fiscale des actions SIÉLOR est celle des actions MOBALDINE échangées, 480 000 × 560 000 / 1 400 000 = **192 000 €** [V CGI art. 38, 7 bis, al. 1 et 2, F02 § 2 bis].
  - Retraitement du résultat fiscal de 2027 de VITRÈNE : **– 668 000 €** (300 000 + 368 000).

---

### 2.3 Valeurs d'échange, parités exactes et actions à émettre (2,5 pts)

- *Valeurs unitaires (0,75 pt).* Par action MOBALDINE : activité d'agencement 4 200 000 / 40 000 = **105 €** ; activité de sièges 2 800 000 / 40 000 = **70 €** (soit 175 € pour l'ensemble). VITRÈNE : 12 000 000 / 60 000 = **200 €** ; SIÉLOR : 5 250 000 / 30 000 = **175 €**. Dans une scission, chaque activité est rémunérée séparément, à partir de sa propre valeur [V F01 § 4 ; parité calculée sur les valeurs fournies, PCG art. 740-1, F01 § 1].
- *Parités exactes (0,5 pt).* VITRÈNE : 105 / 200 = **21 / 40** ; SIÉLOR : 70 / 175 = **2 / 5**.
- *Actions à rémunérer et à émettre (0,75 pt).*
  - VITRÈNE renonçant pour ses 8 000 actions, seules les **32 000** actions de la famille AUZANNEAU sont rémunérées en actions VITRÈNE : 32 000 × 21 / 40 = **16 800 actions** à la parité exacte [V F01 § 5.1].
  - SIÉLOR rémunère **les 40 000** actions MOBALDINE, y compris celles de VITRÈNE, qui ne détient aucune action SIÉLOR : 40 000 × 2 / 5 = **16 000 actions**, dont 8 000 × 2 / 5 = **3 200 actions** remises à VITRÈNE et 12 800 à la famille AUZANNEAU.
- *SIÉLOR (0,5 pt).* Augmentation de capital : 16 000 × 50 = **800 000 €** ; prime de scission : 2 800 000 – 800 000 = **2 000 000 €**, aucune soulte n'étant versée.

---

### 2.4 Soulte, plafond légal et équité (2,5 pts)

- *Actions émises et augmentation de capital (0,5 pt).* 32 000 × 1 / 2 = **16 000 actions** VITRÈNE (au lieu de 16 800) ; augmentation de capital 16 000 × 120 = **1 920 000 €**, capital porté à 9 120 000 €.
- *Soulte (0,5 pt).* Par action MOBALDINE rémunérée : 105 – 200 / 2 = **5 €** ; au total : 32 000 × 5 = **160 000 €**, versés par VITRÈNE aux membres de la famille AUZANNEAU, seuls associés rémunérés en actions VITRÈNE (M. AUZANNEAU : 17 600 × 5 = 88 000 € ; ses enfants : 72 000 €). VITRÈNE ne reçoit pas de soulte.
- *Prime de scission avant le boni (0,25 pt).* Part rémunérée de l'apport : 80 % × 4 200 000 = 3 360 000 € ; prime : 3 360 000 – 1 920 000 – 160 000 = **1 280 000 €** [V F01 § 4].
- *Contrainte légale (0,5 pt).* La soulte ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-18, al. 3, F01 § 4]. En ne retenant que les actions VITRÈNE, dont la soulte complète la remise : 10 % × 16 000 × 120 = **192 000 €** ; 160 000 € ≤ 192 000 € : la soulte est **légale** (et la condition fiscale de 2.2 est remplie).
- *Équité (0,75 pt).*
  - Famille AUZANNEAU, par action MOBALDINE : 1/2 × 200 + 5 + 2/5 × 175 = 100 + 5 + 70 = **175 €** = 7 000 000 / 40 000 : elle reçoit exactement la valeur de ses actions (au total 16 000 × 200 + 160 000 + 12 800 × 175 = 5 600 000 € = 80 % × 7 000 000) [V F01 § 4, équité].
  - Associés de VITRÈNE : après l'opération, VITRÈNE vaut 12 000 000 – 1 400 000 (actions MOBALDINE, comprises pour 20 % × 7 000 000) + 4 200 000 (activité reçue) + 560 000 (3 200 actions SIÉLOR à 175 €) – 160 000 (soulte) = **15 200 000 €** pour 76 000 actions, soit **200 €** par action : la valeur de leurs actions est inchangée.
  - SIÉLOR, émettant à la parité exacte, vaut 5 250 000 + 2 800 000 = 8 050 000 € pour 46 000 actions, soit 175 € : l'échange est neutre pour BELMONTIER Participations.

---

### 2.5 Contrôle, sens et base d'évaluation (2 pts)

- *Contrôle avant l'opération (0,75 pt).* MOBALDINE est contrôlée par la famille AUZANNEAU (80 % des voix, cinq administrateurs sur six), des **personnes physiques**, dont le contrôle ultime n'est pas pris en compte [V art. 741-1 et IR 3, F01 § 2.1 et § 2.2]. VITRÈNE, avec 20 % et un administrateur sur six, **ne contrôle pas** MOBALDINE [V art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01] ; SIÉLOR n'a aucun lien avec elle ; CORVIÈRE Participations et BELMONTIER Participations, sans lien entre elles, ne détiennent aucune action MOBALDINE (annexe 2.1). Aucune société ne contrôle l'autre et aucune entité ne les contrôle toutes deux : chacun des deux apports est réalisé **sous contrôle distinct**. L'analyse se fait apport par apport, chaque bénéficiaire recevant un apport distinct [V F01 § 2.4].
- *Répartition du capital et sens (0,75 pt).*

| Société | Associé | Avant | Après : actions | Après : part du capital et des voix |
|---|---|---:|---:|---:|
| VITRÈNE | CORVIÈRE Participations | 54 000 (90 %) | 54 000 | **71,05 %** |
| | Cadres | 6 000 (10 %) | 6 000 | 7,89 % |
| | Famille AUZANNEAU | – | 16 000 | 21,05 % |
| | **Total** | **60 000** | **76 000** | **100 %** |
| SIÉLOR | BELMONTIER Participations | 30 000 (100 %) | 30 000 | **65,22 %** |
| | Famille AUZANNEAU | – | 12 800 | 27,83 % |
| | VITRÈNE | – | 3 200 | 6,96 % |
| | **Total** | **30 000** | **46 000** | **100 %** |

  La personne morale actionnaire principal de chaque bénéficiaire **conserve le contrôle** de celle-ci, bien que diluée : les deux apports sont réalisés **à l'endroit** ; MOBALDINE et la famille AUZANNEAU ne prennent le contrôle d'aucune bénéficiaire [V art. 742-1, F01 § 2.2 ; méthode avant / après du sujet zéro]. La famille AUZANNEAU, qui contrôle MOBALDINE, n'est pas prise en compte ; chaque bénéficiaire étant contrôlée par une personne morale, c'est le maintien du contrôle de CORVIÈRE Participations et de BELMONTIER Participations qui fait conclure à l'endroit : si l'une d'elles le perdait, l'apport qu'elle reçoit serait réalisé à l'envers [V IR 3 sous l'art. 741-1, recueil p. 390, et annexe du recueil p. 412, F01 § 2.2].
- *Base d'évaluation (0,5 pt).* Contrôle distinct et apports à l'endroit : **valeur réelle** pour les deux apports [V art. 743-1, cas (4), F01 § 2.3]. Chaque bénéficiaire prend le contrôle d'une activité : l'opération est traitée comme une acquisition, chaque élément étant inscrit à sa valeur réelle [V art. 744-1, F01 § 3.1].

---

### 2.6 Provision pour impôts, fonds commercial et composition des apports (2,5 pts)

- *Provision pour impôts (0,75 pt).* Sous le régime de faveur, les plus-values des biens amortissables seront réintégrées dans le résultat imposable des bénéficiaires (2.2) : l'impôt différé correspondant est un passif identifié, intégré à l'apport [V art. 744-1, F01 § 3.3]. VITRÈNE : bâtiment 400 000 × 25 % = **100 000 €** ; SIÉLOR : machines 200 000 × 25 % = **50 000 €** ; aucune sur la plus-value du terrain (300 000 €), non amortissable et non destiné à être vendu (convention de l'annexe 2.5), ni sur les fonds commerciaux, écarts résiduels.
- *Composition et fonds commercial (1,75 pt).*

| Éléments à la valeur réelle | Agencement (VITRÈNE) | Sièges (SIÉLOR) |
|---|---:|---:|
| Terrain | 700 000 | |
| Bâtiment | 1 400 000 | |
| Machines et matériel industriels | 600 000 | 1 100 000 |
| Agencements de l'atelier loué | | 200 000 |
| Stocks de matières | 700 000 | 200 000 |
| Stocks de sièges finis | | 300 000 |
| Clients | 900 000 | 600 000 |
| Disponibilités | 400 000 | 300 000 |
| Dettes prises en charge | – 1 100 000 | – 400 000 |
| Provision pour impôts | – 100 000 | – 50 000 |
| **Actif net identifié** | **3 500 000** | **2 250 000** |
| Fonds commercial (valeur retenue – actif net identifié) | **700 000** | **550 000** |
| **Valeur globale de l'apport** | **4 200 000** | **2 800 000** |

  Vérification : agencement 2 900 000 + 300 000 + 400 000 – 100 000 + 700 000 = 4 200 000 ; sièges 2 100 000 + 200 000 – 50 000 + 550 000 = 2 800 000. Le fonds commercial représente la clientèle et le savoir-faire de chaque activité, non inscrits au bilan de MOBALDINE [V art. 744-1, F01 § 3.1]. Les immobilisations sont inscrites chez les bénéficiaires pour leur valeur réelle, sans les amortissements de MOBALDINE. Barème : éléments à la valeur réelle (0,75), dettes et provision (0,5), fonds commerciaux (0,5).

---

### 2.7 Renonciation et boni chez VITRÈNE (2,5 pts)

- *Part non rémunérée et coût affecté (0,75 pt).* Part de l'apport d'agencement correspondant aux 8 000 actions de VITRÈNE, non rémunérée par des actions nouvelles : 20 % × 4 200 000 = **840 000 €** [V F01 § 5.1]. Le coût des actions MOBALDINE (480 000 €) se rapporte aux deux activités ; selon l'hypothèse de l'annexe 2.7 (prorata des valeurs retenues) : activité reçue 480 000 × 4 200 000 / 7 000 000 = **288 000 €** ; activité de sièges, échangée contre les actions SIÉLOR, **192 000 €**. Cette répartition est aussi celle que le CGI impose pour la valeur fiscale des actions reçues (2.2).
- *Boni (0,5 pt).* 840 000 – 288 000 = **552 000 €** : écart positif entre la quote-part de l'actif net reçu correspondant à la participation et la valeur comptable de cette participation [V PCG art. 745-1 et 745-2, F01 § 5.2 ; annexe 2.6].
- *Résultats accumulés et ventilation (0,75 pt).* Le capital de MOBALDINE n'a pas changé et ses capitaux propres n'ont connu aucun autre mouvement : leur augmentation depuis le 1er janvier 2016 vient des seuls bénéfices conservés, les dividendes étant déjà sortis. 5 000 000 – 2 500 000 = **2 500 000 €**, dont 60 % pour l'activité d'agencement (annexe 2.7) : 1 500 000 € ; quote-part de VITRÈNE : 20 % × 1 500 000 = **300 000 €**, en résultat financier (compte 768) ; surplus : 552 000 – 300 000 = **252 000 €**, en capitaux propres (compte 1042) [V art. 745-2, F01 § 5.2 ; conventions de l'annexe 2.8].
- *Analyse (0,5 pt).*
  - Les **300 000 €** sont la part de VITRÈNE dans les bénéfices de l'activité reçue réalisés depuis 2016 et conservés par MOBALDINE : VITRÈNE ne les a jamais comptabilisés, puisqu'elle n'enregistre que les dividendes (761) ; ils deviennent un produit financier de 2027, sans double comptage des dividendes déjà reçus.
  - Les **252 000 €** ne viennent pas des résultats : 12 000 € correspondent à l'écart, dès 2016, entre la quote-part des capitaux propres acquise affectée à l'activité (20 % × 60 % × 2 500 000 = 300 000 €) et son coût (288 000 €) ; 240 000 € = 20 % × (4 200 000 – 60 % × 5 000 000) correspondent à l'excédent de la valeur retenue de l'activité sur la part des capitaux propres que l'hypothèse de l'annexe 2.7 lui affecte (3 000 000 €) : ce sont les plus-values latentes nettes d'impôt différé et le fonds commercial de l'activité (20 % × (4 200 000 – 2 900 000) = 260 000 €), diminués de la part de VITRÈNE dans l'écart entre cette affectation conventionnelle et l'actif net comptable de l'activité (20 % × 100 000 = 20 000 €). Ce gain de valeur n'a jamais été un bénéfice de MOBALDINE et rejoint les capitaux propres.
  - *Réponse à Mme CORVIÈRE.* Le coût de 480 000 € est réparti en deux : 288 000 € sont annulés contre l'activité reçue (boni de 552 000 €), 192 000 € sont échangés contre des actions SIÉLOR valant 560 000 € (profit de 368 000 €, 2.9). Au total, VITRÈNE constate 920 000 € = 20 % × 7 000 000 – 480 000 € : 668 000 € en résultat, sans impôt (2.2), et 252 000 € en capitaux propres.

---

### 2.8 Écritures de base au 1er avril 2027 (3,5 pts)

**a) Chez VITRÈNE (1,5 pt)**

**F1 — Augmentation de capital rémunérant la famille AUZANNEAU et soulte (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (80 % × 4 200 000) | 3 360 000 | |
| 101 Capital (16 000 actions × 120 €) | | 1 920 000 |
| 1042 Primes de fusion – prime de scission | | 1 280 000 |
| 512 Banques (soulte versée à la famille AUZANNEAU) | | 160 000 |

**F2 — Prise en charge de l'activité d'agencement à la valeur réelle (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 207 Fonds commercial | 700 000 | |
| 2115 Terrains bâtis | 700 000 | |
| 2131 Bâtiments | 1 400 000 | |
| 2154 Matériels industriels | 600 000 | |
| 31 Matières premières et fournitures | 700 000 | |
| 411 Clients | 900 000 | |
| 512 Banques | 400 000 | |
| 1523 Provisions pour impôts | | 100 000 |
| 164 Emprunts auprès des établissements de crédit | | 600 000 |
| 401 Fournisseurs | | 350 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 90 000 |
| 44 État et autres collectivités publiques (dettes fiscales) | | 60 000 |
| 4561 Associés – Comptes d'apport en société | | 4 200 000 |
| **Total** | **5 400 000** | **5 400 000** |

Barème : fonds commercial et immobilisations à la valeur réelle, sans amortissements (0,5), provision pour impôts (0,25), dettes, 4561 et équilibre (0,25). Le compte 4561 reste débiteur de 840 000 € : la part non rémunérée, soldée par F8 (2.9).

**b) Chez SIÉLOR (1 pt)**

**F3 — Augmentation de capital (0,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société | 2 800 000 | |
| 101 Capital (16 000 actions × 50 €) | | 800 000 |
| 1042 Primes de fusion – prime de scission | | 2 000 000 |

**F4 — Prise en charge de l'activité de sièges à la valeur réelle (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 207 Fonds commercial | 550 000 | |
| 2154 Matériels industriels | 1 100 000 | |
| 2181 Installations générales, agencements, aménagements divers | 200 000 | |
| 31 Matières premières et fournitures | 200 000 | |
| 355 Produits finis | 300 000 | |
| 411 Clients | 600 000 | |
| 512 Banques | 300 000 | |
| 1523 Provisions pour impôts | | 50 000 |
| 1687 Autres dettes (emprunt de MOBALDINE auprès de SIÉLOR) | | 50 000 |
| 401 Fournisseurs | | 250 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 60 000 |
| 44 État et autres collectivités publiques (dettes fiscales) | | 40 000 |
| 4561 Associés – Comptes d'apport en société | | 2 800 000 |
| **Total** | **3 250 000** | **3 250 000** |

**c) Chez MOBALDINE (1 pt)**

**F5 — Transmission des deux activités (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – VITRÈNE (apport de l'activité d'agencement) | 4 200 000 | |
| 467 Divers comptes débiteurs – SIÉLOR (apport de l'activité de sièges) | 2 800 000 | |
| 2813 Amortissements des constructions | 800 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels (900 000 + 700 000) | 1 600 000 | |
| 2818 Amortissements des autres immobilisations corporelles | 150 000 | |
| 164 Emprunts auprès des établissements de crédit | 600 000 | |
| 1687 Autres dettes (SIÉLOR) | 50 000 | |
| 401 Fournisseurs | 600 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 150 000 | |
| 44 État et autres collectivités publiques | 100 000 | |
| 2115 Terrains bâtis | | 400 000 |
| 2131 Bâtiments | | 1 800 000 |
| 2154 Matériels industriels (1 500 000 + 1 600 000) | | 3 100 000 |
| 2181 Installations générales, agencements, aménagements divers | | 350 000 |
| 31 Matières premières et fournitures | | 900 000 |
| 355 Produits finis | | 300 000 |
| 411 Clients | | 1 500 000 |
| 512 Banques | | 700 000 |
| 778 Autres produits exceptionnels – résultat de scission (7 000 000 – 5 000 000) | | 2 000 000 |
| **Total** | **11 050 000** | **11 050 000** |

**F6 — Droits des associés (0,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 1 000 000 | |
| 1061 Réserve légale | 100 000 | |
| 1068 Autres réserves | 3 600 000 | |
| 120 Résultat de l'exercice – bénéfice (300 000 + 2 000 000, après détermination du résultat de la période, 778 compris) | 2 300 000 | |
| 456 Associés – Opérations sur le capital (famille AUZANNEAU, 80 %) | | 5 600 000 |
| 456 Associés – Opérations sur le capital (VITRÈNE, 20 %) | | 1 400 000 |

**F7 — Règlement des droits (0,25 pt).** Les associés reçoivent directement des bénéficiaires les actions et la soulte ; VITRÈNE renonce aux actions VITRÈNE pour sa part de l'activité d'agencement.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés (famille AUZANNEAU : 16 000 × 200 + 160 000 + 12 800 × 175) | 5 600 000 | |
| 456 Associés (VITRÈNE : 840 000 non rémunérés + 3 200 × 175) | 1 400 000 | |
| 467 Divers comptes débiteurs – VITRÈNE | | 4 200 000 |
| 467 Divers comptes débiteurs – SIÉLOR | | 2 800 000 |

Après F5 à F7, aucun compte de MOBALDINE ne présente de solde.

---

### 2.9 Détention préalable chez VITRÈNE (2 pts)

*Justification (0,75 pt).* Les 8 000 actions MOBALDINE de VITRÈNE disparaissent avec MOBALDINE ; leur coût suit les deux activités (2.7).
- Pour l'activité reçue, VITRÈNE ne peut se remettre ses propres actions : les éléments reçus pour la part non rémunérée (840 000 €, débit restant au compte 4561) remplacent les titres, annulés pour 288 000 € ; l'écart est le boni, ventilé entre 768 et 1042 [V art. 745-2, F01 § 5.2 et § 9 ; conventions de l'annexe 2.8].
- Pour l'activité de sièges, VITRÈNE reçoit, comme les autres associés, 3 200 actions SIÉLOR : c'est un **échange** d'actifs. Des titres immobilisés reçus en échange sont évalués à leur **valeur vénale**, sauf absence de substance commerciale ou de valeur fiable [V PCG art. 221-1 et 213-3, p. 16 et 28, F01 § 5.1 ; annexe 2.6]. La participation dans SIÉLOR, dont l'activité préexistante est plus importante que celle qui est apportée, modifie les flux attendus (annexe 2.7) et sa valeur est fixée par le traité (175 € par action) : actions inscrites pour **560 000 €** ; la fraction du coût des actions MOBALDINE échangée (192 000 €) sort de l'actif ; **profit d'échange 368 000 €**, en résultat financier.

**F8 — Annulation de la fraction des actions MOBALDINE et boni (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (20 % × 4 200 000) | 840 000 | |
| 261 Titres de participation (actions MOBALDINE, 480 000 × 60 %) | | 288 000 |
| 768 Autres produits financiers (boni : résultats accumulés non distribués) | | 300 000 |
| 1042 Primes de fusion (boni : surplus) | | 252 000 |

**F9 — Échange du solde des actions MOBALDINE contre 3 200 actions SIÉLOR (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 261 Titres de participation (actions SIÉLOR, 3 200 × 175) | 560 000 | |
| 6671 Valeurs comptables des immobilisations financières cédées | 192 000 | |
| 261 Titres de participation (actions MOBALDINE, solde) | | 192 000 |
| 7671 Produits des cessions d'immobilisations financières | | 560 000 |

Après F1, F2 et F8, le compte 4561 est soldé (3 360 000 + 840 000 = 4 200 000) ; après F9, il ne reste aucune action MOBALDINE.

---

### 2.10 Écritures complémentaires (2 pts)

**F10 — Frais de scission de VITRÈNE imputés sur la prime, nets d'impôt (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion – prime de scission (36 000 × 75 %) | 27 000 | |
| 444 État – Impôts sur les bénéfices (36 000 × 25 %) | 9 000 | |
| 512 Banques | | 36 000 |

**F11 — Frais de scission de SIÉLOR imputés sur la prime, nets d'impôt (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion – prime de scission (24 000 × 75 %) | 18 000 | |
| 444 État – Impôts sur les bénéfices (24 000 × 25 %) | 6 000 | |
| 512 Banques | | 24 000 |

Les frais d'une opération rémunérée par l'émission d'actions peuvent être imputés sur la prime, nets d'impôt ; l'économie d'impôt diminue l'IS dû [V PCG art. 212-9 ; avis CU CNC n° 2000-D, recueil p. 103, F01 § 7 ; annexe 2.8].

**F12 — Extinction du prêt chez SIÉLOR (0,5 pt).** Avec l'activité de sièges, SIÉLOR reçoit la dette de MOBALDINE envers elle-même : elle devient à la fois créancière et débitrice de la même obligation, qui s'éteint par **confusion** [V C. civ. art. 1349, F01 § 8].

| Compte | Débit | Crédit |
|---|---:|---:|
| 1687 Autres dettes (dette reçue avec l'apport) | 50 000 | |
| 2748 Autres prêts (prêt à MOBALDINE) | | 50 000 |

*Primes finales (0,5 pt).* VITRÈNE : 1 280 000 + 252 000 – 27 000 = **1 505 000 €** ; SIÉLOR : 2 000 000 – 18 000 = **1 982 000 €**.

---

### 2.11 Note à Mme CORVIÈRE, présidente de VITRÈNE (1 pt)

**Capitaux propres de VITRÈNE (0,5 pt)**

| Poste | 31/03/2027 | Effet de l'opération | 01/04/2027 |
|---|---:|---:|---:|
| Capital (actions de 120 €) | 7 200 000 | + 1 920 000 | 9 120 000 |
| Primes de fusion (prime de scission) | 0 | + 1 280 000 + 252 000 – 27 000 | 1 505 000 |
| Réserve légale | 720 000 | | 720 000 |
| Autres réserves | 1 380 000 | | 1 380 000 |
| Résultat de l'exercice en cours | 150 000 | + 300 000 + 368 000 | 818 000 |
| **Capitaux propres** | **9 450 000** | **+ 4 093 000** | **13 543 000** |

Rapprochement : 4 200 000 (actif net reçu) – 480 000 (actions MOBALDINE) + 560 000 (actions SIÉLOR) – 160 000 (soulte) – 27 000 (frais nets) = **+ 4 093 000 €**.

**Effets et conséquences (0,5 pt)**
- *Résultat de 2027.* Il augmente de **668 000 €** (boni de 300 000 € et profit d'échange de 368 000 €), sans encaissement et sans impôt : les deux montants sont déduits du résultat fiscal (2.2). La provision pour impôts de 100 000 € sera reprise à mesure que la plus-value du bâtiment sera réintégrée.
- *Bilan.* Le bilan s'élargit de l'activité d'agencement de MOBALDINE (fonds commercial de 700 000 €, bâtiment et terrain à leur valeur réelle, emprunt de 600 000 €) ; la trésorerie diminue de la soulte et des frais (196 000 €) mais reçoit les disponibilités de l'activité (400 000 €).
- *CORVIÈRE Participations.* Elle n'a rien à apporter et garde la valeur de ses actions (200 € chacune, 2.4) ; elle détient **71,05 %** du capital et des voix au lieu de 90 % : elle conserve le contrôle, la famille AUZANNEAU devenant associée minoritaire (21,05 %).
- *SIÉLOR.* VITRÈNE devient associée minoritaire de SIÉLOR (**6,96 %**, 560 000 €), son futur fournisseur de sièges, au lieu d'être associée de MOBALDINE ; cette participation ne lui donne aucun contrôle.

---

### Réponses tolérées
- **2.1** : comparaison qui met en avant la survie de MOBALDINE comme holding et la place des associés, sans évoquer les titres de participation qu'elle inscrirait : accordée ; mention du régime fiscal de faveur des deux opérations : acceptée, sans point supplémentaire.
- **2.2** : engagements présentés sans les fonds commerciaux : accordés si le terrain et les biens amortissables sont traités ; profit d'échange traité sans la valeur fiscale des actions SIÉLOR : item accordé pour moitié.
- **2.3** : parités exactes données en décimal (0,525 et 0,4) ; parité calculée sur l'action MOBALDINE entière (175 €), puis ventilée : accordée si les nombres d'actions sont justes.
- **2.4** : plafond calculé sur toutes les actions attribuées par les deux bénéficiaires, le texte visant « les actions attribuées » : 192 000 + 10 % × 16 000 × 50 = 272 000 € ; même conclusion, accordé.
- **2.5** : sens établi par la seule comparaison des pourcentages, sans rappeler que l'actionnaire principal est une personne morale : item accordé pour moitié ; pourcentages arrondis à une décimale.
- **2.6** : provision pour impôts présentée globalement (150 000 €) puis ventilée ; fonds commercial calculé par la différence entre la valeur retenue et l'actif net comptable réévalué : accordé si les montants sont justes.
- **2.7** : résultats accumulés calculés par la variation des autres réserves et du résultat de la période (3 600 000 – 1 400 000 + 300 000 = 2 500 000) : accordé.
- **2.8** : F1 sans la soulte, puis 4561 / 512 pour 160 000 € ; terrain en 211 ou 2111 ; dettes sociales en 431 ; une écriture par activité chez MOBALDINE ; F6 et F7 réunies ; débit direct du 778 (2 000 000 €) et du 120 (300 000 €) dans F6 ; autres comptes de tiers cohérents chez MOBALDINE.
- **2.9** : échange enregistré en une écriture nette (261 SIÉLOR 560 000 / 261 MOBALDINE 192 000 et 7671 ou 768 pour 368 000 €) : accordé ; actions SIÉLOR inscrites pour 192 000 €, sans profit, avec une justification fondée sur l'absence de substance commerciale : moitié de l'item, la valeur vénale étant fiable et l'échange modifiant les flux attendus (annexe 2.7).
- **2.10** : frais enregistrés bruts sur la prime (1042 / 512 pour 36 000 €), puis économie d'impôt 444 / 1042 pour 9 000 € : accordé.
- **2.11** : toute présentation exacte et cohérente des capitaux propres.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : calculée sur 4 200 000 € sans tenir compte de la part non rémunérée (2 120 000 €), ou sans déduire la soulte (1 440 000 €).
- `JUR-R05` Adaptation insuffisante à la scission et à la détention préalable : actions VITRÈNE émises pour 40 000 actions MOBALDINE ; actions SIÉLOR calculées sur 32 000 actions seulement, en oubliant que VITRÈNE en reçoit ; contrôle commun retenu parce que VITRÈNE détient 20 % de MOBALDINE ; une seule parité calculée sur la valeur totale de MOBALDINE.
- `JUR-R02` Boni mal analysé : calculé avec la totalité du coût des actions (840 000 – 480 000 = 360 000 €) ; résultats accumulés comptés à 100 % ou pour toute la société ; boni porté en totalité en résultat.
- `JUR-F04` F2, F4 et F5 non vérifiées (égalité des débits et des crédits).
- Propres au cas : provision pour impôts calculée sur la plus-value du terrain ou sur le fonds commercial ; immobilisations reprises avec les amortissements de MOBALDINE alors que les apports sont à la valeur réelle ; prêt de SIÉLOR laissé à la fois à l'actif et au passif ; profit d'échange laissé dans le résultat fiscal.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-18, L. 236-19, L. 236-3 (I et II 1°) ; PCG art. 710-1, 710-2, 740-1, 1212-26 | Définition et effets de la scission, soulte limitée à 10 % du nominal des actions attribuées, pas d'échange des actions détenues par la bénéficiaire, champ du titre VII, parité sur les valeurs fournies, titres reçus par l'apporteuse | [V] relus le 30/12/2026 ; PCG p. 81-82 et 160 | F01 § 1, § 4, § 5.1, § 6 et § 9 |
| PCG art. 741-1, 741-2, 742-1, 743-1, 744-1 ; IR 3 sous l'art. 741-1 (recueil ANC p. 390) | Contrôle distinct apprécié entre personnes morales, apports à l'endroit, valeur réelle, impôts différés et fonds commercial | [V] PCG p. 82-85 | F01 § 2, § 3.1 et § 3.3 |
| PCG art. 745-1, 745-2 | Boni, part en résultat financier et en capitaux propres | [V] p. 86 | F01 § 5.2 et § 9 |
| PCG art. 221-1 et 213-3 ; recueil ANC p. 42-43 | Titres reçus en échange évalués à la valeur vénale, sauf absence de substance commerciale ou de valeur fiable | [V] PCG p. 16 et 28, relus le 30/12/2026 | F01 § 5.1 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D (recueil p. 103) ; C. civ. art. 1349 | Frais imputés sur la prime nets d'impôt ; confusion | [V] | F01 § 7 et § 8 |
| CGI art. 210 C-1, 210-0 A (I 2° et 3°), 210 B-1 et 210 B-3, 210 A-1 et 210 A-3 ; BOI-IS-FUS-20-30-10 § 10, 20 et 50 ; BOI-IS-FUS-10-20-30 § 210 et 330 | Scission de plein droit, régime global, plus-values non imposées, résultat de la période imposé, engagements des bénéficiaires | [V] | F02 § 1 et § 2 |
| CGI art. 210 A-1, al. 2 ; BOI-IS-FUS-10-50-20 § 1 ; CGI art. 38, 7 bis ; CGI art. 150-0 B | Boni non imposé ; profit d'échange rattaché à l'exercice de cession des titres reçus, valeur fiscale des actions de la bénéficiaire ; associés personnes physiques | [V] 38, 7 bis relu le 30/12/2026 | F02 § 2 bis et § 2 quater |
| Corrigé du sujet zéro | Parité en fraction irréductible, équité, méthode avant / après, capitaux propres après l'opération | [V] p. imprimées 213-218 | F01 § 2.2, § 4 et § 10 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Société de commissaires aux comptes : droits de vote, dirigeants, organes ; signature du rapport | `3.1.a` Cadres d'exercice professionnel | 1 |
| 3.2 Pas de révocation ; relèvement judiciaire ; expiration du mandat, non-renouvellement et successeur | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Choix du directeur administratif et financier et de sa rémunération variable : immixtion, indépendance ; refus | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative à la continuité d'exploitation ; procédures ; application aux prévisions | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile envers la banque ; responsabilités pénale et professionnelle | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif de l'audit ; régularité, sincérité, image fidèle ; assurance raisonnable ; ni garantie ni appréciation de la gestion | `3.2.a` Notion d'audit | 2 |
| 3.7 Droit de communication ; secret inopposable ; délit d'obstacle ; conséquences d'un refus persistant | `3.2.b` Moyens d'action du CAC | 2 |
| 3.8 Cycle du personnel : risques et assertions ; risque inhérent et risque lié au contrôle | `3.2.c` Approche par les risques | 2,5 |
| 3.9 Procédure analytique ; rapprochement avec les DSN ; tests de détail ; écriture de correction | `3.2.d` Démarche d'audit | 3 |
| 3.10 Certification sans réserve, incertitude significative liée à la continuité d'exploitation ; autres opinions | `3.2.e` Portée des opinions | 1,5 |
| 3.11 EFRAG et actes délégués ; santé et sécurité dans la norme sur le personnel ; personnes couvertes et calcul du taux | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Impact sur la santé des salariés et des intérimaires ; caractéristiques qualitatives, comparabilité dans le temps | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectifs de la vérification, assurance limitée, comparaison avec la certification ; indépendance | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures ; recalcul du taux de fréquence et du comparatif ; importance ; demande de correction | `3.4.b` Démarche | 3 |
| 3.15 Avis de conformité assorti d'une observation ; autres avis ; comparaison avec le rapport sur les comptes | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 « Une société peut-elle vraiment exercer ce métier ? » (1 pt)

**Les conditions d'exercice en société (0,5 pt)**
- Une société peut être inscrite sur la liste des commissaires aux comptes si trois conditions sont réunies [V L. 821-16] :
  1. la **majorité des droits de vote** est détenue par des commissaires aux comptes (ou des sociétés de commissaires aux comptes) inscrits ;
  2. les fonctions de **direction** (gérant, président, directeur général, directeur général délégué, président du directoire ou du conseil de surveillance…) sont exercées par des commissaires aux comptes inscrits ;
  3. la **majorité au moins des membres** des organes de gestion, d'administration, de direction ou de surveillance sont des commissaires aux comptes.
- **Application** : les trois associés commissaires aux comptes détiennent 30 + 30 + 25 = **85 %** des droits de vote, plus que la majorité ; la présidente et le directeur général sont commissaires aux comptes ; le cabinet n'a pas d'autre organe. La présence de M. ROCHENARD, expert-comptable, avec 15 % des droits de vote, est donc régulière.

**Qui signe (0,5 pt)**
- Dans une société de commissaires aux comptes, la mission est exercée **au nom de la société** par les commissaires aux comptes **personnes physiques associés, actionnaires ou dirigeants**, qui **signent le rapport** destiné à l'organe appelé à statuer sur les comptes [V L. 821-25].
- Le titulaire du mandat est la société BRUNVALLE ; le rapport est signé par **Mme FRANCIOSI**, associée et présidente, commissaire aux comptes. Ni le collaborateur qui réalise les travaux ni M. ROCHENARD, qui n'est pas commissaire aux comptes, ne peuvent signer.
- Le cabinet comptant plusieurs associés, aucun suppléant n'est exigé [V L. 821-40 I al. 3].

**Réponses tolérées**
- Une réponse qui ne mentionne pas l'absence de suppléant : points complets.

**Erreurs fréquentes**
- Exiger que tous les associés soient commissaires aux comptes (`JUR-A01`).
- Faire signer le rapport par le collaborateur qui a réalisé les travaux (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-16, L. 821-25, L. 821-40 I al. 3 | Conditions d'inscription d'une société ; signature par un associé commissaire aux comptes ; suppléant | [V] ; application : [S] | F09 § 3.1, § 3.4, § 17, § 18, § 52 |

### 3.2 « Changer de commissaire aux comptes dès maintenant » (1,5 pt)

**Pas de révocation par l'assemblée (0,5 pt)**
- Le commissaire aux comptes est nommé pour **six exercices** ; ses fonctions expirent après l'assemblée qui statue sur les comptes du sixième exercice [V L. 821-44 al. 1]. Le mandat du cabinet couvre les exercices 2021 à 2026 : c'est **lui** qui certifie les comptes de 2026, et ses fonctions prennent fin après l'assemblée générale ordinaire de 2027 qui statuera sur ces comptes.
- Le Code ne prévoit **aucune révocation** par l'assemblée : une assemblée réunie en février ne peut ni mettre fin au mandat ni désigner un autre cabinet pour les comptes de 2026, quelle que soit la majorité [S, F09 § 3.7].

**Le relèvement de fonctions par décision de justice (0,5 pt)**
- Avant l'échéance, le commissaire aux comptes ne peut être **relevé** de ses fonctions que **par décision de justice**, en cas de **faute** ou d'**empêchement**, à la demande de l'organe collégial chargé de l'administration, de l'organe chargé de la direction (le directoire), d'actionnaires représentant au moins **5 %** du capital, du comité d'entreprise ou du ministère public [V L. 821-50 al. 1 ; R. 821-176].
- **Application** : s'entretenir avec la direction de la continuité d'exploitation et en apprécier les conséquences sur les comptes, c'est exécuter la mission, non commettre une faute ; aucun empêchement n'est allégué. Une demande de relèvement serait vouée à l'échec [S]. La récusation, qui doit être demandée dans les trente jours de la désignation, est hors délai depuis 2021 [V L. 821-49 ; R. 821-176].
- Le message est une **pression** sur le cabinet : celui-ci maintient sa position et documente l'échange [V A. 821-54 § 14 ; code de déontologie art. 4 ; S, F10 § 27].

**À l'expiration du mandat (0,5 pt)**
- LEVARÈNE dépasse les trois seuils (total du bilan 48 300 000 € > 5 000 000 € ; chiffre d'affaires 38 240 000 € > 10 000 000 € ; 250 salariés > 50) : l'assemblée générale ordinaire de 2027 **doit** désigner un commissaire aux comptes, pour **six exercices** (2027 à 2032) ; elle dépassait aussi les seuils en 2025 (49 900 000 €, 41 600 000 €, 240 salariés), au cours des deux exercices qui précèdent l'expiration du mandat [V L. 225-218 al. 2 ; D. 225-164-1 ; D. 221-5 ; L. 821-40 I ; L. 821-44].
- Elle peut ne pas renouveler le cabinet ; s'il est proposé de ne pas le renouveler, le cabinet est **entendu par l'assemblée s'il le demande** [V L. 821-51].
- Le cabinet de Niort, **avant d'accepter**, doit s'assurer auprès du cabinet BRUNVALLE que ce non-renouvellement n'est pas motivé par une volonté de **contourner les obligations légales** [V code de déontologie art. 26 I] : la chronologie (entretien sur la continuité, puis volonté de changer de cabinet) appelle cette vérification. Une fois désigné, il accède aux informations et documents pertinents de son prédécesseur [V L. 821-44 al. 3].

**Réponses tolérées**
- « Révocation judiciaire » à la place de « relèvement », si les conditions (faute ou empêchement, décision de justice) sont exactes : points complets.

**Erreurs fréquentes**
- Admettre une révocation par l'assemblée générale (`JUR-A01`).
- Oublier l'obligation de désigner un commissaire aux comptes à l'échéance, ou admettre un mandat de trois exercices (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-44, L. 821-49, L. 821-50, L. 821-51, R. 821-176 | Durée ; récusation ; relèvement ; droit d'être entendu | [V] ; contestation des travaux ni faute ni empêchement : [S] | F09 § 3.5, § 3.7, § 49, § 52 |
| C. com. L. 225-218, D. 225-164-1, D. 221-5, L. 821-40 I | Désignation obligatoire ; deux exercices précédant l'expiration ; six exercices | [V] | F09 § 3.3-3.5 |
| Code de déontologie art. 4, 26 I ; A. 821-54 § 14 | Pressions ; successeur et prédécesseur non renouvelé | [V] | F09 § 3.4, § 12 ; F10 § 27 |

### 3.3 Choisir le futur directeur administratif et financier (1,5 pt)

**Analyse (1 pt)**
- **Immixtion dans la gestion** : sélectionner les candidats, choisir le directeur administratif et financier et fixer sa rémunération sont des **décisions de gestion**, qui relèvent du directoire. Or la mission du commissaire aux comptes s'exerce « à l'exclusion de toute immixtion dans la gestion » [V L. 821-54 I].
- **Fonction sensible** : le directeur administratif et financier prépare les comptes annuels ; il occupe une **fonction sensible** au sens du code de déontologie [V code de déontologie art. 31 b)]. Le cabinet certifierait des comptes préparés par une personne qu'il a lui-même choisie : il aurait intérêt à la réussite de « son » candidat et serait perçu comme lié à lui [V code de déontologie art. 5 I-II ; A. 821-55 § 03, § 11].
- **Rémunération variable** : fondée sur l'excédent brut d'exploitation et sur le respect du ratio bancaire, elle porterait sur les chiffres mêmes que le cabinet certifie, et que la continuité d'exploitation rend sensibles (ratio de 15 170 000 / 4 100 000 = 3,70 pour un plafond de 3,00). Le cabinet se prononcerait sur des éléments influencés par sa propre prestation : c'est un risque d'**autorévision** et de **conflit d'intérêts** [V code de déontologie art. 5 II ; art. 19 I].
- **Aucune sauvegarde** ne convient : confier la prestation à une autre équipe du cabinet ne changerait pas le fait que la société choisit et rémunère le préparateur des comptes qu'elle certifie [S]. LEVARÈNE n'étant pas une entité d'intérêt public, le cabinet ne peut accepter ou poursuivre la certification si son indépendance est compromise sans sauvegarde possible [V L. 821-28 IV].

**Réponse du cabinet (0,5 pt)**
- **Refus motivé**, adressé par écrit à M. NAUDINEAU, et documentation de l'analyse [V A. 821-55 § 15, § 23-30, § 41-43]. Accepter l'obligerait à mettre fin à sa mission [V code de déontologie art. 5 III].
- Le directoire recrute lui-même, au besoin avec un cabinet de recrutement sans lien avec BRUNVALLE, et fixe la rémunération selon les règles de LEVARÈNE [S]. Le cabinet tient compte du changement de directeur administratif et financier dans son évaluation des risques (changement de personnel clé) [V NEP risques § 02].

**Réponses tolérées**
- Une analyse fondée sur la perte d'impartialité et l'apparence d'indépendance aux yeux d'un tiers objectif, raisonnable et informé, sans le mot « autorévision » : points complets.

**Erreurs fréquentes**
- Admettre la prestation parce que le cabinet est aussi expert-comptable (`JUR-A03`).
- Admettre une partie de la demande (choisir sans fixer la rémunération) sans justifier l'absence de risque (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-54 I, L. 821-28 IV ; code de déontologie art. 5, 19, 31 b) | Non-immixtion ; indépendance ; fonction sensible ; autorévision ; conflit d'intérêts | [V] ; application au recrutement et à la rémunération variable : [S] | F10 § 3, § 12, § 13, § 32, § 44 ; F11 § 1.1 |
| A. 821-55 § 03, § 11, § 15, § 23-30, § 41-43 | Tiers objectif ; vérification préalable ; refus ; documentation | [V] | F10 § 12 |

### 3.4 La norme relative à la continuité d'exploitation (1,5 pt)

**La norme (0,25 pt)** : la NEP relative à la **continuité d'exploitation**. Les comptes sont établis dans une perspective de continuité d'exploitation ; le commissaire aux comptes apprécie si cette convention est appropriée et s'il existe une **incertitude significative** susceptible de la mettre en cause, puis en tire les conséquences dans son rapport [V NEP continuité § 1-4].

**Les procédures qu'elle impose (0,75 pt)**
- Prendre en compte la continuité dès l'**évaluation du risque** et interroger la direction [§ 5].
- Prendre connaissance de l'**évaluation de la direction** ; si elle est formalisée, apprécier la démarche, les **hypothèses**, les actions envisagées et la **période couverte** (douze mois à compter de la clôture), et rester attentif aux événements postérieurs à cette période [§ 6-7].
- Rester vigilant pendant toute la mission face aux événements **financiers** (non-reconduction d'emprunts nécessaires, incidents) et **opérationnels** (perte d'un marché important) [§ 9].
- Mettre en œuvre des procédures pour **confirmer ou infirmer** l'incertitude, apprécier les **plans d'actions** et obtenir une **déclaration écrite** de la direction sur ces plans [§ 10 ; NEP déclarations].
- Conclure sur l'existence d'une incertitude significative et sur l'information donnée dans l'annexe ; communiquer la conclusion aux organes de direction et de surveillance [§ 11-12, § 17].

**Application à LEVARÈNE (0,5 pt)**
- **Événements et circonstances** : perte de **1 860 000 €** en 2026 ; ratio de **3,70** (15 170 000 / 4 100 000) pour un plafond de 3,00, qui permet à la banque d'exiger le remboursement immédiat de **6 300 000 €** (9 000 000 − 3 × 900 000) ; perte du principal client du transport exceptionnel, **5 350 000 €**, soit **14,0 %** du chiffre d'affaires de 2026.
- **Points des prévisions à examiner** :
  - la **renonciation** de la banque, hypothèse décisive : lettre de l'agence du 05/03/2027, décision du comité de crédit attendue fin avril, après le rapport ; si le remboursement était exigé à la fin du deuxième trimestre, la trésorerie passerait de 2 300 000 € à 2 300 000 − 6 300 000 + 450 000 = **− 3 550 000 €** ;
  - le **remplacement de 60 %** du chiffre d'affaires perdu : (2 100 000 + 1 110 000) / 5 350 000 = 60,0 % ; les contrats signés sont lus ; la négociation de 1 110 000 € est moins certaine ;
  - la **cession des grues** (1 200 000 €) : lecture de la promesse d'achat ; sans elle, la trésorerie de fin de deuxième trimestre tomberait à 1 100 000 € ;
  - la cohérence des flux de l'exploitation (1 650 000 € sur l'année) avec l'excédent brut d'exploitation de 2026 et les carnets de commandes ; la période couverte (2027, douze mois à compter de la clôture).
- Entretien avec le directoire, lecture des procès-verbaux et des courriers de la banque après la clôture, déclaration écrite sur les plans d'actions.

**Réponses tolérées**
- Une présentation des procédures dans l'ordre de la mission (planification, travaux, fin de mission) : points complets si les procédures sont présentes.

**Erreurs fréquentes**
- Réciter la norme sans exploiter les prévisions de l'annexe (`JUR-A06`).
- Conclure dès cette question à la cessation de l'exploitation (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP continuité § 1-12, § 17 ; NEP déclarations § 6-7 | Convention ; incertitude significative ; évaluation de la direction ; douze mois ; événements ; déclaration écrite ; communication | [V] ; application : [S] | F11 § 12.3, § 13.1, § 54 |

### 3.5 « Nous tiendrions votre cabinet pour responsable » (1,5 pt)

**La responsabilité civile envers un tiers (0,75 pt)**
- Le commissaire aux comptes est responsable, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de ses fonctions [V L. 821-37 al. 1]. La banque, qui prête à LEVARÈNE, est un tiers.
- Elle devrait prouver une **faute** (par exemple des procédures non mises en œuvre ou une incertitude passée sous silence), un **préjudice** (la perte de sa créance) et un **lien de causalité** entre les deux [S, F09 § 7.1]. Le commissaire aux comptes n'est pas garant de l'absence de toute anomalie ni de la solvabilité : il obtient une assurance raisonnable et la certification ne garantit pas la viabilité de l'entité [V L. 821-55 ; S].
- **Application** : la banque connaît le manquement au ratio, qu'elle a elle-même constaté, et les comptes comme le rapport décrivent l'incertitude (question 3.10) ; sa décision de renoncer serait prise en connaissance de cause, ce qui rend le lien de causalité difficile à établir [S]. L'action se prescrit par **trois ans** à compter du fait dommageable ou de sa révélation s'il a été dissimulé [V L. 821-38 ; L. 225-254]. Le cabinet est tenu d'être assuré [V R. 821-85 ; R. 821-109].
- La menace ne modifie pas les travaux : l'opinion ne dépend ni de la décision de la banque ni de ses conséquences.

**Les responsabilités pénale et professionnelle (0,75 pt)**
- **Pénale** : elle **punit** une infraction définie par la loi, au nom de la société tout entière ; par exemple, donner ou confirmer des **informations mensongères** sur la situation de l'entité est puni de cinq ans d'emprisonnement et de 75 000 € d'amende [V L. 821-9]. Elle suppose une infraction intentionnelle, non une simple erreur, et elle est personnelle à l'associée signataire [S].
- **Professionnelle** : un manquement aux conditions d'exercice, une négligence grave ou un fait contraire à la probité donnent lieu à des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction d'exercer, radiation, sanctions pécuniaires) [V L. 821-70 I ; L. 821-71]. Elle **sanctionne** un manquement aux devoirs de la profession.
- La responsabilité civile **répare** un préjudice par des dommages-intérêts ; les trois responsabilités peuvent se cumuler pour les mêmes faits [S, F09 § 7].

**Réponses tolérées**
- Une réponse qui qualifie l'obligation du commissaire aux comptes d'« obligation de moyens », en la reliant à l'assurance raisonnable : points complets.
- Une réponse qui ne cite pas la prescription : points complets.

**Erreurs fréquentes**
- Présenter la certification comme une garantie de solvabilité donnée à la banque (`JUR-A01`).
- Confondre les trois responsabilités ou développer la procédure (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-38, L. 225-254, L. 821-55, R. 821-85 | Responsabilité civile envers les tiers ; prescription ; ni garantie de viabilité ; assurance | [V] ; conditions de mise en cause et application : [S] | F09 § 6, § 7.1, § 13, § 49 |
| C. com. L. 821-9 (première infraction), L. 821-70 I, L. 821-71 | Informations mensongères ; sanctions professionnelles | [V] | F09 § 7.2-7.3, § 51 |

### 3.6 « Cela garantit-il que LEVARÈNE ne fera pas faillite ? » (2 pts)

**L'objectif de l'audit (0,5 pt)** : le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat de l'exercice, de la situation financière et du patrimoine à la fin de l'exercice ; il exprime pour cela une **opinion** après avoir mis en œuvre un audit [V L. 821-53 al. 1 ; NEP principes § 01].

**Les trois notions (0,5 pt)**
- **Régularité** : la comptabilité est **conforme aux règles et procédures en vigueur** [V PCG art. 121-3].
- **Sincérité** : ces règles sont **appliquées avec sincérité**, afin de traduire la connaissance que les responsables de l'établissement des comptes ont de la réalité et de l'importance relative des événements enregistrés [V PCG art. 121-3].
- **Image fidèle** : les états présentés reflètent le patrimoine, la situation financière et le résultat de l'entité à la date de clôture ; dans le cas exceptionnel où une règle est impropre à donner une image fidèle, il y est dérogé, avec une justification dans l'annexe [V PCG art. 121-1, 121-3]. Pour LEVARÈNE, l'image fidèle suppose notamment une information sur le ratio non respecté et sur l'incertitude qui en résulte.

**L'assurance obtenue (0,5 pt)** : une **assurance raisonnable**, élevée mais **non absolue**, que les comptes pris dans leur ensemble ne comportent pas d'**anomalies significatives**, c'est-à-dire d'informations inexactes, insuffisantes ou omises d'une importance telle qu'elles peuvent influencer le jugement de leurs utilisateurs ; les sondages et la nature des éléments collectés, qui conduisent davantage à des présomptions qu'à des certitudes, en sont les limites [V NEP principes § 04, § 08-09].

**Ce que la certification n'est pas (0,5 pt)**
- Elle **ne garantit ni la viabilité ni la qualité de la gestion** [V L. 821-55 ; NEP principes § 02]. Elle porte sur des comptes clos au 31/12/2026, non sur l'avenir : la banque et les clients restent seuls juges de leurs décisions.
- Elle **n'approuve pas la gestion du directoire** : la mission s'exerce à l'exclusion de toute immixtion dans la gestion [V L. 821-54 I].
- En revanche, le commissaire aux comptes apprécie si la convention de continuité d'exploitation est appropriée et si l'incertitude est correctement décrite ; s'il en existe une, son rapport **attire l'attention** sur elle (question 3.10) : la certification informe le lecteur, elle ne le rassure pas.

**Réponses tolérées**
- Des définitions de la régularité, de la sincérité et de l'image fidèle formulées sans référence au PCG, si leur sens est exact : points complets.

**Erreurs fréquentes**
- Présenter l'assurance comme absolue, ou la certification comme une garantie de solvabilité (`JUR-A01`).
- Définir les notions sans les appliquer à la situation de LEVARÈNE (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55 ; NEP principes § 01-02, § 04, § 08-09 | Objectif ; non-immixtion ; ni garantie ; assurance raisonnable ; anomalie significative | [V] | F09 § 6 ; F11 § 1.1 |
| PCG art. 121-1, 121-3 (p. 10) | Image fidèle ; régularité et sincérité | [V] (relu le 30/12/2026) | F11 § 54 |

### 3.7 Les dossiers du personnel refusés (2 pts)

**Le droit de communication et le secret (0,75 pt)**
- À toute époque, le commissaire aux comptes opère les vérifications et contrôles qu'il juge opportuns et peut se faire **communiquer sur place toutes les pièces** qu'il estime utiles à sa mission, notamment **tous contrats**, livres et documents comptables [V L. 821-60 al. 1]. Les dossiers individuels et les contrats de travail sont utiles pour vérifier l'existence des salariés et le montant de leurs rémunérations (question 3.8).
- Le **secret professionnel** ne peut lui être opposé, **sauf par les auxiliaires de justice** [V L. 821-61 al. 3] : une directrice des ressources humaines n'en est pas un. Le texte vise la communication **sur place** : le cabinet consulte les dossiers dans les locaux de LEVARÈNE.
- La confidentialité est préservée : le commissaire aux comptes, ses collaborateurs et ses experts sont eux-mêmes **astreints au secret professionnel** [V L. 821-35 al. 1]. Le fait que le cabinet ne soit pas l'employeur est sans portée : son droit vient de la loi.

**Le délit d'obstacle (0,5 pt)** : est puni de **cinq ans d'emprisonnement et de 75 000 € d'amende** le fait, pour tout dirigeant **ou toute personne au service** de l'entité, de faire obstacle aux vérifications du commissaire aux comptes ou de lui refuser la communication sur place des pièces utiles, notamment des contrats [V L. 821-6 3°]. Mme BRÉCHOTTE, salariée de LEVARÈNE, s'y expose personnellement.

**Si le refus persistait (0,75 pt)**
- Le cabinet en informe le directoire, qui peut ordonner la communication (c'est ce qui a été fait : pièces remises le 15/02/2027), et documente la situation [S].
- Faute de pièces, il chercherait d'autres éléments (DSN, virements bancaires, journal de paie), qui ne permettent pas de vérifier l'existence des contrats et les conditions de rémunération. Il ne pourrait pas obtenir d'éléments suffisants et appropriés sur des rémunérations de **12 550 000 €**, près de **42 fois** le seuil de signification : c'est une **limitation** de l'étendue de ses travaux [V NEP rapport § 11, § 14].
- Il la communiquerait au directoire et au conseil de surveillance [V L. 821-63 I] et en tirerait les conséquences dans son opinion : **réserve pour limitation** si les incidences sont circonscrites, **impossibilité de certifier** si elles ne le sont pas, ce qui serait vraisemblable pour le principal poste de charges, qui conditionne le résultat [V NEP rapport § 11, § 14 ; S].

**Réponses tolérées**
- La mention de la démission pour difficultés auxquelles il n'est pas possible de remédier, présentée comme une issue extrême, jamais pour se soustraire à l'émission de l'opinion : 0,25 pt en remplacement d'un autre élément de la dernière partie.

**Erreurs fréquentes**
- Admettre la confidentialité des données personnelles comme motif de refus (`JUR-A01`).
- Faire du refus une cause de réserve pour désaccord (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61 al. 3, L. 821-35 al. 1, L. 821-6 3°, L. 821-63 I | Communication sur place ; secret inopposable ; secret du commissaire aux comptes ; délit d'obstacle ; communication aux organes | [V] ; application aux dossiers du personnel : [S] | F09 § 5 ; F11 § 2, § 13.3, § 54 |
| NEP rapport § 11, § 14 | Limitation ; réserve ou impossibilité | [V] | F11 § 8.1 |

### 3.8 Le cycle du personnel : risques et assertions (2,5 pts)

**Risques et assertions (1,5 pt : 0,25 pt par risque relié à ses assertions et justifié par les annexes, dans la limite de 1,5 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Salariés fictifs ou virements détournés | La même gestionnaire crée les salariés, modifie les données bancaires et prépare les virements ; validation en bloc | Réalité ; mesure |
| Éléments variables non justifiés ou surévalués (heures supplémentaires et de nuit, déplacements, astreintes) | Relevés papier des chefs d'équipe, non rapprochés des bons de location | Réalité ; mesure |
| Primes de fin de chantier et congés payés mal rattachés | Primes des chantiers de décembre versées en janvier ; congés à payer à la clôture | Séparation des exercices ; exhaustivité des dettes |
| Primes exceptionnelles non conformes à l'accord | 250 primes de 1 000 € selon l'accord du 12/03/2026 | Réalité ; mesure |
| Écritures étrangères à la paie dans les comptes de personnel | Écritures manuelles sans visa des ressources humaines ; écart de 140 000 € avec les DSN | Classification ; réalité |
| Entrées et sorties mal traitées (salariés sortis encore payés, indemnités de départ) | 38 entrées et 28 sorties en 2026 | Réalité ; exhaustivité ; séparation des exercices |
| Charges sociales mal calculées | Assiettes comprenant les éléments variables et les primes | Mesure ; exhaustivité des dettes sociales |

**Évaluation des risques (1 pt)**
- **Risque inhérent élevé** : poste majeur (12 550 000 € de rémunérations attendues, près de 42 fois le seuil de signification) ; nombreux éléments variables ; rotation du personnel ; primes exceptionnelles ; pression sur l'excédent brut d'exploitation et sur le ratio bancaire, qui peut inciter à différer des charges ; départ prochain du directeur administratif et financier [V NEP risques § 02 ; S, application].
- **Risque lié au contrôle élevé** : absence de séparation des tâches entre la création des salariés, les données bancaires et les virements ; validation en bloc ; variables non rapprochés des bons de location ; écritures manuelles sans visa [V NEP principes § 11 ; NEP risques § 02].
- **Conséquence** : le cabinet ne s'appuie pas sur les procédures de l'entité ; il privilégie les **procédures de substance** (procédure analytique et tests de détail), plus nombreuses et plus probantes, pour réduire le risque de non-détection [V NEP principes § 13 ; NEP procédures § 03-13 ; NEP risques § 41].

**Réponses tolérées**
- Le vocabulaire des soldes (existence, exhaustivité, évaluation) pour les dettes sociales et les congés à payer, s'il est correctement employé : points complets.

**Erreurs fréquentes**
- Relier les salariés fictifs à l'exhaustivité plutôt qu'à la réalité (`JUR-A01`).
- Lister des risques génériques sans les rattacher aux annexes (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 9 ; NEP risques § 02, § 41 ; NEP principes § 11-13 ; NEP procédures § 03-13 | Assertions ; risque inhérent et lié au contrôle ; réponse aux risques | [V] ; application : [S] | F11 § 4.1, § 4.3, § 5 |

### 3.9 Procédure analytique, rapprochement avec les DSN et tests de détail (3 pts)

**La procédure analytique de substance (1,25 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Rémunération moyenne de 2025 | 11 520 000 / 240 | 48 000 |
| Rémunération moyenne attendue en 2026 | 48 000 × 1,025 | 49 200 |
| Rémunérations attendues hors primes | 49 200 × 250 | 12 300 000 |
| Primes exceptionnelles de fin de chantier | 250 × 1 000 | 250 000 |
| **Montant attendu** | 12 300 000 + 250 000 | **12 550 000** |
| Montant comptabilisé (compte 641) | | 12 690 000 |
| **Écart** | 12 690 000 − 12 550 000 | **140 000** |
| Écart rapporté au montant attendu | 140 000 / 12 550 000 | 1,1 % |
| Écart rapporté à l'écart acceptable | 140 000 / 50 000 | 2,80 |
| Écart rapporté au seuil de signification | 140 000 / 300 000 | 0,47 |

- Sur les 390 000 € d'augmentation par rapport à l'attente hors primes (12 690 000 − 12 300 000), 250 000 € s'expliquent par les primes ; **140 000 €** restent **inexpliqués**, soit **2,80 fois** l'écart acceptable [V NEP procédures analytiques § 05].
- Bien que l'écart soit inférieur au seuil de signification et au seuil de planification, il dépasse l'écart acceptable : la procédure **ne corrobore pas** le montant comptabilisé et le cabinet doit déterminer les procédures permettant d'**élucider** l'écart [V NEP procédures analytiques § 09].

**Le rapprochement avec les DSN (0,5 pt)**
- Les rémunérations déclarées dans les DSN (**12 550 000 €**) sont égales au montant attendu ; l'écart de 140 000 € se trouve entre les DSN et la comptabilité : la paie elle-même est cohérente avec l'attente, et l'écart provient de montants enregistrés au compte 641 **en dehors de la paie**, c'est-à-dire d'**écritures manuelles** [S].
- Ce rapprochement ne prouve pas pour autant la réalité des salariés et des éléments variables : un salarié fictif figurerait aussi dans les DSN. Les tests de détail restent nécessaires.

**Les tests de détail (0,75 pt : 0,25 pt par test relié à son objectif, dans la limite de 0,75 pt)**
- **Examen des écritures manuelles** du compte 641 et rapprochement mensuel du journal de paie avec la comptabilité — *classification, réalité ; origine des 140 000 €*.
- **Rapprochement du fichier du personnel avec la paie et les contrats** de travail, et examen d'un échantillon de bulletins (taux, heures, primes) — *réalité, mesure*.
- **Contrôle des entrées et sorties** (contrats, dernier bulletin, solde de tout compte, absence de paie après la sortie) — *réalité, exhaustivité, séparation des exercices*.
- **Rapprochement des heures variables** avec les bons de location signés par les clients — *réalité*.
- **Recalcul des primes** (250 × 1 000) à partir de l'accord et de la liste des chantiers achevés ; contrôle des primes de décembre et des congés à payer à la clôture — *mesure, séparation des exercices*.
- **Rapprochement des virements** avec le fichier du personnel (coordonnées bancaires en double) — *réalité*.

**L'écriture de correction et la conclusion (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6211 | Personnel intérimaire | 140 000 | |
| | 6411 | Salaires, appointements | | 140 000 |

  Libellé : factures d'intérim de novembre et décembre 2026 enregistrées par erreur en salaires, reclassées (écriture X1, équilibrée à 140 000 €).
- Après correction, les rémunérations s'élèvent à 12 690 000 − 140 000 = **12 550 000 €** : l'écart avec le montant attendu est **nul**, inférieur à l'écart acceptable ; la procédure corrobore le poste [V NEP procédures analytiques § 05].
- L'anomalie est une erreur de **classification** entre deux charges d'exploitation : elle est sans effet sur le résultat, sur l'excédent brut d'exploitation et donc sur le ratio bancaire ; elle modifiait la présentation des charges de personnel [S].

**Réponses tolérées**
- Une attente calculée par mois (4 000 × 1,025 = 4 100 € ; 4 100 × 12 × 250 = 12 300 000 €) : points complets.
- Le crédit porté au compte 641 plutôt qu'au compte 6411 : points complets pour l'écriture.

**Erreurs fréquentes**
- Conclure qu'un écart inférieur au seuil de signification n'appelle aucune procédure (`JUR-A06`).
- Oublier les primes dans l'attente, ou les appliquer aux deux exercices (`JUR-F07`).
- Écriture sans libellé ou non équilibrée (`JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 03-05, § 07, § 09 | Procédure analytique de substance ; écart acceptable ; élucidation | [V] ; application : [S] | F11 § 18.1, § 26.1 |
| NEP éléments probants § 9-10 ; liste des comptes du PCG 2026 | Tests de détail ; comptes 6211 et 6411 | [V] | F11 § 6.2, § 54 |

### 3.10 L'opinion sur les comptes de 2026 (1,5 pt)

**Opinion (0,75 pt)**
- Aucune anomalie significative ne subsiste (factures d'intérim reclassées) et aucune limitation n'a été subie (pièces communiquées le 15/02/2027) ; la convention de continuité d'exploitation est **appropriée** (hypothèses raisonnables et étayées) ; il existe une **incertitude significative** (remboursement exigible de 6 300 000 €, décision du comité de crédit postérieure au rapport, trésorerie négative si le remboursement était exigé), décrite de façon pertinente dans la note 2 de l'annexe.
- Le cabinet exprime une **certification sans réserve** [V NEP rapport § 08] et insère dans son rapport une **partie distincte** intitulée « **Incertitude significative liée à la continuité d'exploitation** », placée **avant la justification des appréciations**, qui attire l'attention sur la note 2 de l'annexe et précise que, sans remettre en cause l'opinion, ces événements indiquent l'existence d'une incertitude significative [V NEP continuité § 12-13 ; R. 821-180].
- Ce n'est **ni une réserve** (rien n'est contesté dans les comptes ni dans les travaux), **ni une observation**, simple faculté du commissaire aux comptes : la partie distincte est imposée par la norme dans cette situation [V NEP rapport § 07 ; NEP continuité § 13 ; S].

**Ce que le rapport expose et comment (0,25 pt)** : la conclusion et l'incidence sur le rapport sont communiquées **au préalable** au directoire et au conseil de surveillance [V NEP continuité § 17 ; L. 821-63 I] ; le rapport est daté du 26/03/2027 ; la pression de la banque (question 3.5) et celle du président (question 3.2) sont sans effet sur l'opinion.

**Ce qui aurait conduit à une autre opinion (0,5 pt)**
- Si la note 2 avait été **muette ou insuffisante** sur l'incertitude : **certification avec réserve** ou **refus de certifier**, selon l'importance du défaut d'information, en mentionnant l'incertitude et ce défaut dans le fondement de l'opinion [V NEP continuité § 14].
- Si la convention de continuité avait été **inappropriée** (par exemple remboursement exigé avant l'arrêté des comptes, sans financement de remplacement) : **refus de certifier** [V NEP continuité § 15].
- Si les dossiers du personnel n'avaient pas été communiqués : limitation, avec réserve ou impossibilité de certifier (question 3.7). Une erreur de classement de 140 000 € non corrigée, sans effet sur le résultat et inférieure au seuil de signification, n'aurait pas, à elle seule, modifié l'opinion [V NEP anomalies § 14 ; S].

**Réponses tolérées**
- Un intitulé voisin de la partie distincte, si sa place et son objet sont exacts : 0,25 pt de moins.

**Erreurs fréquentes**
- Émettre une réserve, ou une simple observation, pour une incertitude correctement décrite dans l'annexe (`JUR-A02`).
- Refuser de certifier parce que l'avenir de l'entreprise est incertain (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP continuité § 12-15, § 17 ; R. 821-180 ; NEP rapport § 07-08 ; L. 821-63 I | Partie distincte ; réserve ou refus ; continuité inappropriée ; communication | [V] ; qualification : [S] | F11 § 8, § 12.2, § 13.1, § 54 |
| NEP anomalies § 14 | Anomalies non corrigées | [V] | F11 § 14.1 |

---

### Partie B – Durabilité (12 points)

### 3.11 Qui écrit les ESRS, et où y trouve-t-on la santé et la sécurité ? (2,5 pts)

**Qui élabore les ESRS et comment elles deviennent applicables (1 pt)**
- L'**EFRAG**, conseiller technique de la Commission européenne, **prépare les projets** de normes et rend des avis techniques ; la **Commission européenne adopte** les ESRS par **actes délégués**, sur le fondement de la directive comptable, après l'avis technique de l'EFRAG [V F12 § 1 : règlement délégué 2026/1563, considérant 3 ; directive 2013/34, art. 29 ter].
- Adoptées par un **règlement délégué**, elles sont directement applicables aux entreprises que la loi soumet à la publication d'informations en matière de durabilité ; la version révisée est celle du règlement délégué (UE) 2026/1563 [V F12 § 1, § 3].
- LEVARÈNE n'y est pas soumise (hypothèse de l'énoncé) : les ESRS ne s'imposent pas à elle ; ce sont ses clients qui lui demandent, par contrat, des informations « dans l'esprit des ESRS », et sa note de méthode s'en inspire. Elle ne peut donc pas se dire conforme aux ESRS, mais seulement indiquer qu'elle s'en inspire [S, F12 § 43].

**La place de la santé et de la sécurité (0,75 pt)**
- Les ESRS comprennent deux **normes transversales** (exigences générales ; informations générales à publier) et des **normes thématiques** : environnement, **social** et gouvernance [V F12 § 3].
- Les normes sociales portent sur le **personnel de l'entreprise**, les **travailleurs de la chaîne de valeur**, les **communautés affectées** et les **consommateurs et utilisateurs finaux** [V F12 § 3 (titres de 2026)].
- La **santé et la sécurité** sont un sous-thème des conditions de travail dans la norme sur le **personnel de l'entreprise** [V norme sur le personnel (2026) § 6 ; ESRS 1 (2026) appendice A]. Une exigence de publication est consacrée aux **indicateurs de santé et de sécurité** ; elle vise à faire comprendre la couverture, la qualité et les performances du système de gestion de la santé et de la sécurité au travail [V norme sur le personnel (2026) § 36].

**Ce que l'extrait demande (0,75 pt)**
- **Personnes couvertes** : le personnel de l'entreprise comprend les **salariés** et les **non-salariés** assimilés, dont les personnes mises à disposition par les entreprises de travail temporaire : les **intérimaires** en font partie [V norme sur le personnel (2026) § 7 ; glossaire]. Le nombre et le taux d'accidents incluent les cas des non-salariés si l'exigence relative aux non-salariés concerne l'entreprise, c'est-à-dire si ces personnes sont concernées par des impacts, risques ou opportunités matériels ; les informations sont alors **ventilées** entre salariés et non-salariés [V § 1 b), § 37].
- **Définition** : un accident est **comptabilisable** s'il entraîne le **décès** ou **plus de trois jours d'absence** du travail [V glossaire].
- **Calcul** : nombre de cas / nombre total d'**heures de travail effectuées** par les membres du personnel × **1 000 000** [V AR 25].
- **Réponse sur les intérimaires** : ils montent sur les mêmes grues, représentent 90 000 / 430 000 = **20,9 %** des heures et ont eu 3 accidents comptabilisables : dans l'esprit des ESRS, ils seraient comptés, avec une ventilation [S]. LEVARÈNE peut retenir les seuls salariés dans une publication volontaire, à condition de le dire clairement (question 3.12).

**Réponses tolérées**
- La présentation de l'EFRAG comme « normalisateur » des ESRS, si l'adoption par la Commission est mentionnée : 0,75 pt sur 1.

**Erreurs fréquentes**
- Présenter l'EFRAG ou l'ISSB comme l'autorité qui rend les ESRS obligatoires (`JUR-A01`).
- Ranger les intérimaires parmi les travailleurs de la chaîne de valeur (`JUR-A01`).
- Développer le contenu détaillé des autres normes thématiques (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règlement délégué 2026/1563, considérant 3 ; directive 2013/34, art. 29 ter | EFRAG ; adoption par actes délégués | [V] | F12 § 1, § 3 |
| Norme sur le personnel (2026) § 1 b), § 6, § 7, § 36-37, AR 25, glossaire ; ESRS 1 (2026) appendice A | Sous-thèmes ; personnel et non-salariés ; indicateurs de santé et de sécurité ; calcul du taux | [V] (relu le 30/12/2026) ; application aux intérimaires de LEVARÈNE : [S] | F12 § 38, § 43, § 51 |

### 3.12 L'impact sur la santé des salariés et des intérimaires (2,5 pts)

**La notion (0,75 pt)**
- **Impacts** : effets positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement [V ESRS 1 (2026) § 39].
- La **matérialité d'impact** porte sur les impacts liés aux **activités propres** de l'entreprise et à sa **chaîne de valeur** en amont et en aval [V § 38-39].
- Un impact négatif s'apprécie par sa **gravité** : **ampleur**, **étendue** et **caractère irrémédiable** ; un impact potentiel, aussi par sa probabilité [V § 40].

**Application (1 pt)**
- **Quel impact** : un **impact négatif réel** de l'activité de LEVARÈNE sur la **santé et la sécurité** des personnes qui travaillent pour elle : 17 accidents inscrits au registre en 2026, dont 12 comptabilisables (9 de salariés, 3 d'intérimaires), et un impact **potentiel** grave (accident mortel lors d'un levage ou d'un convoi exceptionnel).
- **Gravité, appréciée qualitativement** : ampleur (chutes, écrasements, blessures lourdes) ; étendue (grutiers et convoyeurs de toutes les équipes) ; caractère irrémédiable possible (séquelles, décès) [S, application du § 40].
- **Place des intérimaires** : mis à disposition par des entreprises de travail temporaire, ce sont des **non-salariés** du **personnel de l'entreprise**, non des travailleurs de la chaîne de valeur ; l'impact sur eux relève des **activités propres** de LEVARÈNE [V norme sur le personnel (2026) § 7 ; S, F12 § 43]. Leurs 3 accidents pour 90 000 heures montrent qu'ils sont plus exposés encore que les salariés : les écarter masquerait une partie de l'impact.
- Cet impact peut devenir un **risque** (exigences des clients, contrats, réputation) [V ESRS 1 (2026) § 48 a) ; S].

**Le projet d'informations publiées au regard des caractéristiques qualitatives (0,75 pt)**
- **Représentation fidèle, exactitude** : le taux de 20,9 rapporte des accidents de salariés à des heures qui comprennent celles des intérimaires : il n'est pas exact [V ESRS 1 (2026) appendice B].
- **Neutralité** : le commentaire « recule » donne une image favorable que les données contredisent (question 3.14).
- **Comparabilité dans le temps et cohérence** : le taux de 2025 (21,9) comprend les intérimaires, celui de 2026 ne devrait pas les comprendre : les deux chiffres ne sont pas comparables. Lorsqu'un indicateur est redéfini, l'entreprise révise le comparatif, sauf impraticabilité, et indique la raison du changement et la différence entre les montants publiés et révisés [V ESRS 1 (2026) § 84, § 87 a) ; QC10-QC12].
- **Exhaustivité, compréhensibilité** : la note de méthode n'est pas reprise dans le document publié ; le lecteur ignore que les intérimaires sont exclus en 2026 et inclus en 2025. **Vérifiabilité** : le registre, les arrêts, la paie et les relevés des entreprises de travail temporaire permettent le recalcul [V QC13-QC20].

**Réponses tolérées**
- Une analyse qui relie les intérimaires à la seule « chaîne de valeur » en les rattachant à la matérialité d'impact : 0,25 pt de moins sur l'application.

**Erreurs fréquentes**
- Évaluer la matérialité par une note chiffrée, ou fixer une cible de taux de fréquence (`JUR-A05`).
- Exclure les intérimaires au motif qu'ils ne sont pas salariés de LEVARÈNE (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 38-40, § 48, § 84, § 87, appendice B | Impacts ; gravité ; risque ; cohérence dans le temps ; comparatifs ; caractéristiques qualitatives | [V] ; qualification : [S] | F12 § 6, § 19, § 27, § 30 |
| Norme sur le personnel (2026) § 7 | Intérimaires, non-salariés du personnel | [V] | F12 § 43 |

### 3.13 Les objectifs de la vérification et l'indépendance du cabinet (2 pts)

**Objectifs de la vérification (0,75 pt)**
- C'est une **prestation**, non une mission légale : LEVARÈNE n'est pas tenue de faire certifier ces informations ; la vérification est définie par une **lettre de mission** [V L. 821-2 IV ; R. 821-195 ; S, F13 § 11].
- Objectif : exprimer une conclusion sur la **conformité** des informations de 2026 sur la santé et la sécurité à la **note de méthode** de LEVARÈNE et à l'exigence dont elle s'inspire, en appliquant par analogie la démarche des LD 2026 [S, F13 § 11]. Seul l'axe des **informations** a un objet : LEVARÈNE ne conduit pas d'analyse de double matérialité, ne publie rien au titre de la taxonomie et n'est soumise à aucune règle de balisage [S, F13 § 11].

**Assurance et forme de la conclusion, comparées à la certification (0,75 pt)**
- **Assurance limitée** : vérifications moindres en **nature**, en **étendue** et en **durée** ; conclusion exprimée sous une **forme négative** (le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes) [V LD 2026, « Niveau d'assurance » ; F13 § 2.3].
- **Certification des comptes** : **mission légale**, **assurance raisonnable**, opinion de **forme positive** sur les comptes pris dans leur ensemble, rapport à l'assemblée générale [V L. 821-53 ; NEP principes § 08].
- La vérification porte sur quelques informations, au regard de critères choisis par LEVARÈNE, dans un rapport au conseil de surveillance transmissible aux clients ; l'une des conclusions ne se déduit pas de l'autre.

**Indépendance (0,5 pt)**
- Avant d'accepter, le cabinet vérifie qu'il peut réaliser la prestation **et poursuivre** la certification des comptes de façon indépendante [V A. 821-55 § 15].
- Il ne participe **ni à la collecte des données ni aux calculs** (risque d'**autorévision**), ce que prévoit la lettre de mission [V code de déontologie art. 5 II] ; ses honoraires ne dépendent pas de la conclusion [V code de déontologie art. 13].
- Il ne se place pas dans une situation de dépendance envers la direction : le refus de la demande relative au directeur administratif et financier (question 3.3) s'impose d'autant plus qu'il vérifie aussi des informations préparées par les ressources humaines [S].

**Réponses tolérées**
- Une présentation en tableau comparatif (fondement, objet, critères, assurance, forme, destinataire) : points complets pour la comparaison.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou comme une assurance raisonnable (`JUR-A01`).
- Ne pas examiner l'indépendance du cabinet qui certifie déjà les comptes (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195, L. 821-53 ; NEP principes § 08 ; LD 2026 « Niveau d'assurance », § 2 | Prestation ; lettre de mission ; assurance limitée et raisonnable | [V] ; application par analogie : [S] | F13 § 2, § 11 |
| A. 821-55 § 15 ; code de déontologie art. 5 II, 13 | Indépendance ; autorévision ; honoraires | [V] | F10 § 12 ; F13 § 16 |

### 3.14 Le taux de fréquence publié (3 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Lecture de la note de méthode** et comparaison avec l'extrait de l'annexe 3.5 et avec la méthode de 2025 — *identifier les critères, le périmètre et le changement de méthode* [V LD 2026 § 8.1].
- **Prise de connaissance du processus** (entretiens, tableau de calcul, sources) — *identifier les risques d'erreur : nouvelle personne, tableau de 2025 réutilisé* [V LD 2026 § 5-6].
- **Rapprochement du registre** des accidents avec les déclarations d'accident et les arrêts de travail (durée d'absence) — *exhaustivité et exactitude du nombre d'accidents comptabilisables* [V LD 2026 § 8].
- **Rapprochement des heures** avec le logiciel de paie (heures payées moins absences rémunérées) et sondage sur les bulletins ; heures des intérimaires avec les relevés des entreprises de travail temporaire — *exactitude du dénominateur*.
- **Recalcul** du taux de 2026 et du comparatif de 2025 — *exactitude des calculs, comparabilité*.
- **Cohérence avec les comptes** : 340 000 heures pour 250 salariés, soit 1 360 heures par salarié, comme en 2025 (326 400 / 240) ; heures des intérimaires cohérentes avec les charges d'intérim — *cohérence d'ensemble* [V LD 2026 § 3.2, § 11].
- **Lecture du commentaire** publié et **déclaration écrite** de la direction [V LD 2026 § 4].

**Recalcul (1,25 pt)**

| Taux | Calcul | Résultat |
|---|---|---:|
| Heures travaillées par les salariés en 2026 | 381 000 − 41 000 | 340 000 |
| 2026, selon la note de méthode (salariés seuls) | 9 × 1 000 000 / 340 000 | **26,5** |
| 2026, selon la méthode de 2025 (intérimaires compris) | (9 + 3) × 1 000 000 / (340 000 + 90 000) | **27,9** |
| 2026, publié | 9 × 1 000 000 / 430 000 | 20,9 |
| 2025, selon la note de méthode (salariés seuls) | 7 × 1 000 000 / 326 400 | **21,4** |
| 2025, publié (intérimaires compris) | 9 × 1 000 000 / 410 400 | 21,9 |

- Les 9 accidents publiés sont exacts : 14 accidents de salariés inscrits, dont 9 ayant entraîné plus de trois jours d'absence.
- **Origine de l'écart** : le numérateur ne retient que les accidents des **salariés**, conformément à la note, mais le dénominateur comprend encore les **90 000 heures des intérimaires** (cellule du tableau de 2025 non modifiée) : numérateur et dénominateur ne portent pas sur la même population. Le taux publié ne correspond à **aucune** des deux méthodes.

**Importance et demande (0,75 pt)**
- Écart : 26,5 − 20,9 = **5,6** ; rapporté à la valeur conforme : 5,6 / 26,5 = **21,1 %**, soit **4,23 fois** le seuil de 5 % de la lettre de mission : erreur **importante**. Les heures publiées (430 000) sont aussi erronées (340 000).
- Le **sens** de l'information est inversé : le projet affiche une baisse (20,9 contre 21,9), alors qu'à méthode constante le taux **augmente** nettement (26,5 contre 21,4, soit + 5,1 sur les taux arrondis).
- Le cabinet demande : le taux (**26,5**) et les heures (**340 000**) conformes à la note ; un **comparatif de 2025 révisé** (**21,4**) avec la raison du changement de méthode et la différence avec la valeur publiée (21,9 − 21,4 = 0,5) [V ESRS 1 (2026) § 84, § 87 a)] ; un commentaire **neutre** ; et, pour que l'exclusion des intérimaires soit comprise, l'indication de leurs accidents à part [S].

**Réponses tolérées**
- Un écart rapporté à la valeur publiée (5,6 / 20,9 = 26,8 %), si la base est indiquée : points complets.
- Une variation calculée sur les taux non arrondis (+ 5,0) : points complets.
- Un rapport au seuil de 4,22 (21,1 % / 5 %) ou de 4,19 (écart de 20,9 % calculé sur les taux non arrondis) : points complets.

**Erreurs fréquentes**
- Retenir 27,9 comme valeur conforme, contre la note de méthode publiée (`JUR-A05`).
- Comparer le taux de 2026 au taux publié de 2025 sans relever le changement de méthode (`JUR-A06`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 5-6, § 8, § 11 | Démarche ; techniques ; cohérence avec les comptes | [V] ; application par analogie : [S] | F13 § 3, § 31 |
| Norme sur le personnel (2026) § 37, AR 25 ; ESRS 1 (2026) § 84, § 87 a) | Taux d'accidents ; comparatif révisé | [V] | F12 § 30, § 51 |

### 3.15 La conclusion sur les informations publiées (2 pts)

**Conclusion (0,75 pt)** : après les corrections du 12/03/2027, plus aucune erreur, omission ou incohérence importante ne subsiste, et le cabinet a obtenu toutes les données : **avis de conformité**, exprimé sous une forme négative, par exemple « nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes de nature à remettre en cause la conformité des informations sur la santé et la sécurité de 2026 à la note de méthode » [V LD 2026 § 17, annexe 2 ; F13 § 4.2]. La correction faite avant le rapport ne laisse aucune matière à une réserve.

**Ce que le cabinet peut y ajouter (0,5 pt)** : une **observation**, possible **seulement avec un avis de conformité** (avec ou sans réserve), qui **renvoie à l'information publiée** par LEVARÈNE sur le **changement de méthode** (salariés seuls depuis 2026, comparatif de 2025 révisé, accidents des intérimaires présentés à part) ; elle relève du jugement du cabinet, figure dans un paragraphe distinct et **ne modifie pas l'avis** [V LD 2026 § 17 ; F13 § 4.4, § 12].

**Ce qui aurait conduit à une autre conclusion (0,25 pt)** : si LEVARÈNE avait refusé de corriger, l'erreur importante, isolée sur une information chiffrée (taux et heures), aurait conduit à un **avis de conformité assorti d'une réserve motivée** ; une observation ne peut pas remplacer une correction [V F13 § 4.3-4.4 ; S, F13 § 11-12].

**Comparaison avec le rapport sur les comptes (0,5 pt)**
- **Comptes** : mission légale, assurance raisonnable ; **certification sans réserve** avec une **partie distincte** sur l'incertitude significative liée à la continuité d'exploitation, **imposée** par la norme, qui renvoie à la note 2 de l'annexe (question 3.10).
- **Santé et sécurité** : prestation, assurance limitée ; **avis de conformité** assorti d'une **observation facultative** qui renvoie à la note sur le changement de méthode.
- Dans les deux cas, le professionnel **attire l'attention** sur une information fournie par l'entité sans modifier sa conclusion ; mais les deux rapports ont **deux objets** : l'incertitude ne concerne pas les informations sur la santé et la sécurité, et la correction du taux de fréquence est sans effet sur les comptes (les heures n'y figurent pas) [S].

**Réponses tolérées**
- Un avis de conformité sans observation, si le candidat explique que l'observation est une faculté et que le changement de méthode est déjà clairement décrit : 0,25 pt sur 0,5 pour l'observation.
- Dans l'hypothèse d'un refus de corriger, un avis de non-conformité justifié par l'inversion du sens du commentaire et par l'absence d'explication du changement de méthode : points complets si le caractère circonscrit est discuté.

**Erreurs fréquentes**
- Formuler une réserve sur une erreur déjà corrigée, ou une observation à la place d'une correction (`JUR-A02`).
- Assimiler l'observation à la partie sur l'incertitude significative du rapport sur les comptes (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; forme négative ; observations | [V] ; qualification : [S] | F13 § 4.2-4.4, § 12, § 31 |
| NEP continuité § 13 ; NEP rapport § 07 | Partie distincte ; observation sur les comptes | [V] | F11 § 12.2, § 13.1 |
