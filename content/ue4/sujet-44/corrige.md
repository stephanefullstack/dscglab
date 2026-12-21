# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 44

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 21/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.11 | `exercices/ex127_consolidation_anc_detention_indirecte_derogatoires_plus_value_interne_ecart_negatif` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex128_fusion_filiales_meme_holding_valeur_comptable_detention_20_boni_reparti_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex129_audit_paie_gie_rosiers_limitation_durabilite_effectifs` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider et référentiel | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.2 Prudence et neutralité ; provision pour mauvaises récoltes | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre, pourcentages et méthodes | `2.1.c` Périmètre de consolidation | 2,5 |
| 1.4 Effets des méthodes et de l'exclusion de la SCI | `2.1.d` Conséquences des méthodes de consolidation | 2 |
| 1.5 Filiale qui clôture au 30 septembre | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.6 a Amortissements dérogatoires : justification et incidences | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.6 b Écritures | `2.2.b` Retraitements préparatoires (provisions réglementées) | 1,5 |
| 1.7 a Droits de mutation et honoraires | `2.2.c` Retraitements d'homogénéisation (frais d'acquisition, droits de mutation) | 2,5 |
| 1.7 b Frais de premier établissement | `2.2.c` Retraitements d'homogénéisation (frais d'établissement) | 2 |
| 1.8 a Plus-value interne sur la ligne d'emballage | `2.2.f` Comptes réciproques et résultats internes | 2,5 |
| 1.8 b Ventes, dette et dividendes internes | `2.2.f` Comptes réciproques et résultats internes | 2 |
| 1.9 a Actif net évalué, écart d'acquisition et marque | `2.2.g` Écarts d'évaluation et d'acquisition | 2,5 |
| 1.9 b Origine et traitement de l'écart négatif | `2.2.g` Écarts d'évaluation et d'acquisition | 1,5 |
| 1.9 c Écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 2 |
| 1.10 a Partage de CAVÉLINE | `2.2.h` Partage des capitaux propres | 2 |
| 1.10 b Partage de SUBRÉVAL (détention directe et indirecte) | `2.2.h` Partage des capitaux propres | 3 |
| 1.10 c Partage de GALVENNE | `2.2.h` Partage des capitaux propres | 2 |
| 1.10 d Mise en équivalence d'ÉTALMIRE | `2.2.h` Partage des capitaux propres | 1 |
| 1.10 e Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 a Extrait du bilan consolidé | `2.3.a` Documents de synthèse consolidés | 3,5 |
| 1.11 b Notes de l'annexe | `2.3.a` Documents de synthèse consolidés | 2,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA_NEG` = écart d'acquisition négatif (passif) ; `REP_EA_NEG` = reprise de l'écart d'acquisition négatif (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.CAVELINE` : réserves de CAVÉLINE ; `261.MORCEVE` : titres détenus par MORCÈVE). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Obligation de consolider et référentiel (2,5 pts)

- **Obligation légale (0,75).** Les sociétés commerciales établissent et publient chaque année des comptes consolidés et un rapport sur la gestion du groupe dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. MORCÈVE, SA, est une société commerciale ; elle détient directement ou indirectement la majorité des droits de vote de CAVÉLINE (70 %), de SUBRÉVAL (45 % + 20 % par CAVÉLINE, soit 65 %) et de GALVENNE (80 %) : elle les contrôle de manière exclusive [V L. 233-16 II 1°]. Elle entre donc dans le champ de l'obligation, sous réserve des exemptions.
- **L'exemption de la société contrôlée ne joue pas (1).** Une société est exemptée lorsqu'elle est elle-même sous le contrôle d'une entreprise **qui l'inclut dans ses comptes consolidés publiés** (et qu'elle n'émet pas de titres admis sur un marché réglementé ni de titres de créances négociables) [V L. 233-17 1°] ; les comptes de l'ensemble plus grand doivent en outre être établis selon les textes applicables, certifiés, publiés et mis à la disposition des associés de la société exemptée [V R. 233-15 ; F03 § 22.1]. Être contrôlée ne suffit donc pas : il faut que la société qui contrôle consolide. Or TERCELIN Patrimoine est une société civile, sans activité commerciale : elle n'est pas une société commerciale au sens de L. 233-16 et n'est pas tenue de consolider [S, F03 § 20.1] ; elle n'établit d'ailleurs aucun compte consolidé. Aucun ensemble plus grand ne présentant MORCÈVE et ses filiales, l'exemption est impossible et M. TERCELIN a tort. (De surcroît, l'exemption pourrait être écartée par l'opposition d'associés représentant au moins le dixième du capital, seuil que les salariés actionnaires, qui en détiennent 42 %, pourraient atteindre.)
- **Autres exemptions (0,25).** L'ensemble dépasse les trois seuils du grand groupe à chaque clôture depuis 2021, donc sur deux exercices consécutifs : l'exemption du petit ensemble ne joue pas [V L. 233-17 2° ; F03 § 1.1 et § 28.1]. CAVÉLINE, SUBRÉVAL et GALVENNE ne présentent pas un intérêt négligeable : l'exemption de L. 233-17-1 est exclue [V L. 233-17-1].
- **Référentiel (0,5).** Aucun titre de MORCÈVE n'est admis aux négociations sur un marché réglementé : les IFRS adoptées ne sont pas obligatoires [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2]. Le groupe établit ses comptes consolidés selon le **règlement ANC n° 2020-01** ou, **sur option**, selon les IFRS adoptées dans l'Union [V L. 233-24 ; F03 § 1.2]. Il applique le règlement ANC (manuel, annexe 1.3) ; le projet d'option pour les IFRS à partir de 2028 est possible.

---

### 1.2 Prudence et neutralité ; provision pour mauvaises récoltes (2 pts)

**Le cadre de 2018 (1)** [V Project Summary, p. 6 ; F03 § 20.2]
- Une information utile doit être pertinente et donner une image fidèle ; l'image fidèle suppose une information, dans toute la mesure du possible, **complète, neutre et exempte d'erreurs** (0,25).
- La **neutralité** est l'absence de parti pris dans le choix ou la présentation de l'information [V IAS 8 § 10 b) iii) ; F03 § 12] ; elle est **soutenue par l'exercice de la prudence** (0,25).
- La **prudence** est l'exercice de la précaution lorsque des jugements sont portés dans des conditions d'incertitude (0,25).
- Elle **ne permet ni la surévaluation ni la sous-évaluation** des actifs, des passifs, des produits ou des charges : le cadre n'interdit donc pas d'être prudent, il interdit d'être délibérément pessimiste. Le cadre de 2018 a précisé le rôle de la prudence sans revoir en profondeur le chapitre consacré aux caractéristiques qualitatives de l'information (0,25).

**Application à la provision envisagée (1)**
- Un passif est une **obligation actuelle** de l'entité de transférer une ressource économique **du fait d'événements passés** ; une obligation est un devoir ou une responsabilité que l'entité n'a pas la capacité pratique d'éviter [V Project Summary, p. 8 ; F03 § 27.3 et § 35.2]. Aucune contamination n'a été constatée, aucun contrat n'oblige le groupe à indemniser qui que ce soit : il n'existe ni événement passé ni obligation envers un tiers. La « provision pour mauvaises récoltes futures » n'est pas un passif (0,5).
- La constituer reviendrait à surévaluer les passifs et les charges de 2026 et, symétriquement, à améliorer le résultat de l'année où la récolte serait mauvaise : c'est un parti pris contraire à la neutralité, que la prudence du cadre n'autorise pas ; une incertitude ne justifie pas de provisions excessives [V IAS 37 § 43 ; F03 § 12] (0,25).
- La réponse est la même selon le règlement ANC, qui s'applique aujourd'hui : un passif suppose une obligation à l'égard d'un tiers existant à la clôture, et les pertes d'exploitation futures, qui ne répondent pas à cette définition, ne sont pas provisionnées [V PCG art. 321-1, 322-2 et 322-12 ; F03 § 35.2]. Le passage aux IFRS ne fait donc « perdre » aucune provision : elle est interdite dans les deux référentiels. Le risque sanitaire relève d'une information dans le rapport sur la gestion du groupe ou dans l'annexe (0,25).

---

### 1.3 Périmètre, pourcentages et méthodes (2,5 pts)

| Société | Nature du lien | % de contrôle | % d'intérêt | Méthode |
|---|---|---:|---:|---|
| CAVÉLINE | Contrôle exclusif | 70 % | 70 % | Intégration globale ; minoritaires 30 % |
| SUBRÉVAL | Contrôle exclusif | 45 % + 20 % = 65 % | 45 % + 70 % × 20 % = 59 % | Intégration globale ; minoritaires 41 % |
| GALVENNE | Contrôle exclusif (depuis le 01/01/2026) | 80 % | 80 % | Intégration globale ; minoritaires 20 % |
| ÉTALMIRE | Influence notable | 25 % | 25 % | Mise en équivalence |
| SCI MORCÈVE Foncier | Contrôle exclusif | 100 % | 100 % | Laissée hors du périmètre (intérêt négligeable) |

Tableau complet et cohérent : 0,25.

- **CAVÉLINE et GALVENNE (0,25)** : majorité des droits de vote, contrôle exclusif présumé [V art. 211-3 ; F03 § 2] ; GALVENNE entre dans le périmètre à la date de la prise de contrôle, le 01/01/2026 [V art. 211-10 ; F03 § 2].
- **SUBRÉVAL (1)** : pour le contrôle, on additionne les droits de vote détenus par la consolidante et par les entités qu'elle contrôle de manière exclusive [V art. 211-6 ; F03 § 2 et § 4.1] ; CAVÉLINE étant contrôlée, ses 20 % s'ajoutent aux 45 % de MORCÈVE : 65 %, majorité des voix, qui désigne le président ; contrôle exclusif, bien que MORCÈVE ne détienne directement que 45 %. Le pourcentage d'intérêt est la somme, sur chaque chaîne, des produits des pourcentages de capital [S, F03 § 4.1] : 45 % + 70 % × 20 % = **59 %** (0,5). Les intérêts minoritaires, **41 %**, se décomposent en **35 %** directs (PAILLANCE) et **6 %** indirects : la part de SAULVENCE, minoritaire de CAVÉLINE, dans les 20 % que détient CAVÉLINE (30 % × 20 %) (0,25). Contrôle 0,25.
- **ÉTALMIRE (0,5)** : 25 % des droits de vote, au-delà du seuil de présomption de l'influence notable (20 %) [V art. 211-5 ; F03 § 2], confirmée par deux sièges sur huit au conseil et la participation aux décisions sur le budget, les investissements et les tarifs ; ni contrôle exclusif ni contrôle conjoint (aucune décision n'exige l'accord de MORCÈVE).
- **SCI MORCÈVE Foncier (0,5)** : contrôlée à 100 %, elle devrait être intégrée globalement ; mais une filiale peut être laissée en dehors de la consolidation lorsqu'elle ne représente qu'un intérêt négligeable par rapport à l'objectif d'image fidèle, **sous réserve d'en justifier dans l'annexe** [V art. 212-1, texte de L. 233-19 II 2° ; F03 § 2]. C'est une faculté, pas une obligation ; un terrain loué 24 000 € par an et un bilan de 170 000 € sont négligeables au regard d'un groupe de 92,5 M€ de chiffre d'affaires. Ses titres figurent au bilan consolidé en **titres de participation**, à leur coût de 150 000 € [V art. 212-3 ; F03 § 2].

---

### 1.4 Effets des méthodes et de l'exclusion de la SCI (2 pts)

- **SUBRÉVAL, intégration globale (0,75).** Le groupe contrôle SUBRÉVAL : les comptes consolidés présentent l'ensemble qu'il dirige comme une seule entité. Ils reprennent donc **100 %** de ses actifs, passifs, produits et charges, dont son chiffre d'affaires réalisé hors du groupe (ses ventes à MORCÈVE, internes, sont éliminées), alors que le groupe n'a droit qu'à 59 % de ses résultats et de son actif net [V art. 221-2 ; F03 § 3 ; S, F03 § 21.2] (0,5). La part des autres associés (41 %) n'est pas une dette : elle apparaît dans les **intérêts minoritaires**, rubrique du passif distincte des capitaux propres part du groupe, et sur la ligne « intérêts minoritaires » qui sépare le résultat de l'ensemble du résultat part du groupe [V art. 281-1, 281-2 ; F14 § 1.2 et § 1.3] (0,25).
- **ÉTALMIRE, mise en équivalence (0,5).** Le groupe n'en a pas le contrôle : aucun de ses actifs, passifs, produits ou charges n'est repris ; son chiffre d'affaires n'apparaît donc pas. Ses titres sont remplacés par la quote-part des capitaux propres (une seule ligne, « titres mis en équivalence », à l'actif) et la quote-part de son résultat figure sur la ligne « résultat net lié aux entités mises en équivalence », **après** le résultat d'exploitation et les impôts des entités intégrées [V art. 221-4, 262-3 ; F03 § 3 ; F14 § 1.3]. C'est ce qui répond à Mme FONTENOY : le chiffre d'affaires suit le contrôle, non le pourcentage détenu.
- **SCI laissée hors du périmètre (0,75).** Ses titres restent à l'actif à leur coût (150 000 €) dans les titres de participation, au lieu du terrain et de ses dettes éventuelles ; son résultat (16 000 €) n'entre pas dans le résultat consolidé, seuls ses dividendes y entreraient s'ils étaient distribués ; le loyer de 24 000 € versé par MORCÈVE **n'est pas éliminé** et reste une charge du groupe, comme si la SCI était un tiers. Ces effets sont négligeables, ce qui justifie l'exclusion, et doivent être justifiés dans l'annexe (question 1.11).

---

### 1.5 Filiale qui clôture au 30 septembre (2 pts)

- **Règle du règlement ANC (0,5).** Les comptes consolidés couvrent douze mois et sont établis, en règle générale, à la date de clôture de l'entité consolidante, ici le 31/12/2026. Une entité qui clôture à une autre date est consolidée sur la base de **comptes intérimaires** ; ils ne sont pas nécessaires si sa clôture n'est pas décalée de plus de trois mois, **à condition de prendre en compte les opérations significatives** survenues entre les deux dates [V art. 111-6, p. 8 ; F03 § 35.1]. Le 30 septembre précède de trois mois le 31 décembre : en principe, la règle n'interdit pas d'utiliser les comptes annuels de GALVENNE.
- **Mais pas pour 2026 (0,75).** GALVENNE a été acquise le 01/01/2026 : seuls les résultats postérieurs à la prise de contrôle entrent dans le résultat consolidé [V art. 211-10 ; F03 § 2]. Ses comptes annuels au 30/09/2026 couvrent la période du 01/10/2025 au 30/09/2026 : ils comprennent trois mois **antérieurs** à l'acquisition (perte de 40 000 €, qui appartient aux capitaux propres acquis) et omettent octobre à décembre 2026 (perte de 170 000 €, plus du quart de la perte de l'année, donc significative). Le groupe a besoin en outre des capitaux propres de GALVENNE au 01/01/2026 pour calculer l'écart d'acquisition. La proposition est donc refusée : GALVENNE transmet sa situation au 01/01/2026 et des **comptes intérimaires au 31/12/2026**, établis selon les méthodes du groupe (annexe 1.5). Pour les exercices suivants, le groupe pourrait admettre les comptes au 30 septembre complétés des opérations significatives ; il peut aussi exiger des comptes au 31 décembre dans son manuel, ce qui est préférable pour une filiale en pertes dont la reprise de l'écart négatif suit l'année civile.
- **Montants (0,5).** Résultat consolidé de GALVENNE pour 2026 : – 480 000 (janvier-septembre) – 170 000 (octobre-décembre) = **– 650 000 €**, et non la perte de l'exercice social (– 520 000 €). Capitaux propres à la date d'acquisition : 2 440 000 – 40 000 = **2 400 000 €** (capital 1 500 000 € ; réserves et résultat de la période 900 000 €). Contrôle : 2 400 000 – 650 000 = 1 750 000 €, capitaux propres au 31/12/2026. Dans la liasse de consolidation, la situation au 31/12/2026 est donc présentée sur l'année civile : réserves 420 000 + 480 000 (perte de janvier à septembre 2026, déjà imputée sur le report à nouveau par l'assemblée du 15/12/2026) = **900 000 €** ; résultat – 170 000 – 480 000 = **– 650 000 €** ; total inchangé, 1 750 000 € (écriture C16, question 1.10 c).
- **Place dans le processus (0,25).** Après la définition du périmètre et l'envoi des instructions (manuel, calendrier, liasse), la **remontée des comptes** de chaque entité à la date de consolidation précède les retraitements (dont l'écart d'évaluation de GALVENNE), le cumul, les éliminations des opérations internes, l'élimination des titres avec la détermination de l'écart d'acquisition et le partage, puis la mise en équivalence et l'établissement des états et de l'annexe.

---

### 1.6 Amortissements dérogatoires (3 pts)

#### a. Justification et incidences (1,5 pt)

**Justification (0,5).** Les amortissements dérogatoires sont des écritures passées pour la seule application de la législation fiscale (amortissement dégressif fiscal au-delà de l'amortissement linéaire des comptes) : leur incidence est **éliminée** dans les comptes consolidés [V art. 272-1, p. 53 ; F04 R1 ; manuel]. ÉTALMIRE, mise en équivalence, n'a aucune provision réglementée (annexe 1.4) : le retraitement ne concerne que MORCÈVE et CAVÉLINE. La dotation a été déduite fiscalement et sera réintégrée lors de la reprise : la valeur consolidée des immobilisations dépasse leur base fiscale, d'où un **impôt différé passif** [V art. 272-8, p. 57]. Le solde d'ouverture va en réserves, le mouvement de 2026 en résultat.

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| **MORCÈVE** – élimination | + 240 000 | + 60 000 | 300 000 |
| Impôt différé passif (25 %) | – 60 000 | – 15 000 | IDP 75 000 |
| **Net** | **+ 180 000** | **+ 45 000** | **225 000** |
| **CAVÉLINE** – élimination | + 80 000 | – 20 000 (reprise annulée) | 60 000 |
| Impôt différé passif (25 %) | – 20 000 | + 5 000 | IDP 15 000 |
| **Net** | **+ 60 000** | **– 15 000** | **45 000** |

Tableaux : 0,75 (0,25 par ligne nette et 0,25 pour les impôts différés). La reprise de CAVÉLINE avait augmenté son résultat individuel de 2026 : l'annuler diminue le résultat consolidé.

**Minoritaires (0,25).** L'élimination chez MORCÈVE revient au seul groupe. Celle de CAVÉLINE est partagée : réserves + 42 000 au groupe (70 %) et + 18 000 aux minoritaires (30 %) ; résultat – 10 500 au groupe et – 4 500 aux minoritaires.

#### b. Écritures (1,5 pt)

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (240 000 + 60 000) | 300 000 | |
| RSV.MORCEVE Réserves MORCÈVE (240 000 × 75 %) | | 180 000 |
| RST.MORCEVE Résultat MORCÈVE (60 000 × 75 %) | | 45 000 |
| IDP Impôt différé passif (300 000 × 25 %) | | 75 000 |
| *C1 – Dérogatoires de MORCÈVE (bilan)* | **300 000** | **300 000** |
| CH_ID Charge d'impôt différé (60 000 × 25 %) | 15 000 | |
| RES_CR Résultat | 45 000 | |
| 68725 Dotations aux amortissements dérogatoires | | 60 000 |
| *C1R – Annulation de la dotation de 2026 (compte de résultat)* | **60 000** | **60 000** |
| 145 Amortissements dérogatoires (80 000 – 20 000) | 60 000 | |
| RST.CAVELINE Résultat CAVÉLINE (20 000 × 75 %) | 15 000 | |
| RSV.CAVELINE Réserves CAVÉLINE (80 000 × 75 %) | | 60 000 |
| IDP Impôt différé passif (60 000 × 25 %) | | 15 000 |
| *C2 – Dérogatoires de CAVÉLINE (bilan)* | **75 000** | **75 000** |
| 78725 Reprises sur amortissements dérogatoires | 20 000 | |
| CH_ID Produit d'impôt différé (20 000 × 25 %) | | 5 000 |
| RES_CR Résultat | | 15 000 |
| *C2R – Annulation de la reprise de 2026 (compte de résultat)* | **20 000** | **20 000** |

C1 et C1R : 0,75 ; C2 et C2R : 0,75.

---

### 1.7 Droits de mutation et frais de premier établissement (4,5 pts)

#### a. Droits de mutation et honoraires du bâtiment de conditionnement (2,5 pts)

**Justification (0,5).** Dans les comptes individuels, les droits de mutation, honoraires, commissions et frais d'actes liés à l'acquisition d'une immobilisation peuvent être passés en charges, leur incorporation au coût étant la méthode de référence [V PCG art. 213-8 et 121-5 ; F04 R4 et § 1]. Dans les comptes consolidés en règlement ANC, leur **comptabilisation à l'actif est obligatoire** [V art. 272-6 ; F04 R4], conformément au manuel. MORCÈVE a passé 72 000 € en charges et les a déduits fiscalement : leur incorporation crée une différence entre la valeur consolidée et la base fiscale (nulle), donc un **impôt différé passif** [V art. 272-8].

| Calcul | Montant |
|---|---:|
| Frais incorporés (54 000 + 18 000) | 72 000 |
| dont terrain, non amortissable (72 000 × 20 %) | 14 400 |
| dont construction (72 000 × 80 %) | 57 600 |
| Amortissement de 2026 (57 600 / 20 × 6 / 12) | 1 440 |
| **Incidence sur le résultat avant impôt** (72 000 – 1 440) | **+ 70 560** |
| Impôt différé passif (70 560 × 25 %) | – 17 640 |
| **Incidence nette sur le résultat de MORCÈVE** | **+ 52 920** |

Tableau : 1. L'acquisition date de 2026 : aucune incidence sur les réserves. Valeur consolidée des frais au 31/12/2026 : 70 560 €.

| Compte | Débit | Crédit |
|---|---:|---:|
| 2115 Terrains bâtis (72 000 × 20 %) | 14 400 | |
| 2131 Bâtiments (72 000 × 80 %) | 57 600 | |
| 2813 Amortissements des constructions | | 1 440 |
| IDP Impôt différé passif | | 17 640 |
| RST.MORCEVE Résultat MORCÈVE | | 52 920 |
| *C3 – Frais d'acquisition incorporés (bilan), 0,5* | **72 000** | **72 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 1 440 | |
| CH_ID Charge d'impôt différé | 17 640 | |
| RES_CR Résultat | 52 920 | |
| 63541 Droits de mutation | | 54 000 |
| 6226 Honoraires | | 18 000 |
| *C3R – Annulation des charges et amortissement (compte de résultat), 0,5* | **72 000** | **72 000** |

#### b. Frais de premier établissement de SUBRÉVAL (2 pts)

**Justification (0,5).** Les frais de premier établissement peuvent être inscrits à l'actif dans les comptes individuels, leur passage en charges étant la méthode de référence [V PCG art. 212-9 et 121-5 ; F04 R5] ; dans les comptes consolidés en règlement ANC, ils sont **comptabilisés en charges** [V art. 272-5 ; F04 R5]. On annule donc l'actif : la part déjà amortie en 2025 l'avait été en charges, le solde à l'ouverture (64 000 €) diminue les réserves ; la dotation de 2026, déjà constatée à l'origine, est annulée. Selon l'hypothèse de l'énoncé, ces frais sont déduits fiscalement au rythme de leur amortissement : leur base fiscale (valeur nette restant à déduire) dépasse leur valeur consolidée (nulle), d'où un **impôt différé actif** [V art. 272-8 ; F04 R5].

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture |
|---|---:|---:|---:|
| Annulation (80 000 – 16 000 ; dotation 16 000) | – 64 000 | + 16 000 | Actif – 48 000 |
| Impôt différé actif (25 %) | + 16 000 | – 4 000 | IDA 12 000 |
| **Net** | **– 48 000** | **+ 12 000** | **– 36 000** |

Tableau : 0,75. Ces incidences sont partagées entre le groupe (59 %) et les minoritaires de SUBRÉVAL (41 %) avec ses capitaux propres (question 1.10 b).

| Compte | Débit | Crédit |
|---|---:|---:|
| 2801 Amortissements des frais d'établissement (2 × 16 000) | 32 000 | |
| IDA Impôt différé actif (48 000 × 25 %) | 12 000 | |
| RSV.SUBREVAL Réserves SUBRÉVAL (64 000 × 75 %) | 48 000 | |
| 2012 Frais de premier établissement | | 80 000 |
| RST.SUBREVAL Résultat SUBRÉVAL (16 000 × 75 %) | | 12 000 |
| *C4 – Annulation des frais de premier établissement (bilan)* | **92 000** | **92 000** |
| CH_ID Charge d'impôt différé (16 000 × 25 %) | 4 000 | |
| RES_CR Résultat | 12 000 | |
| 68111 Dotations aux amortissements des immobilisations incorporelles et frais d'établissement | | 16 000 |
| *C4R – Annulation de la dotation de 2026 (compte de résultat)* | **16 000** | **16 000** |

Écritures : 0,75.

---

### 1.8 Opérations internes (4,5 pts)

#### a. Plus-value interne sur la ligne d'emballage (2,5 pts)

**Calculs (1).** Valeur nette comptable chez CAVÉLINE au 01/07/2026 : 360 000 – 360 000 / 10 × 5 = **180 000 €** ; plus-value interne : 300 000 – 180 000 = **120 000 €**. MORCÈVE amortit 300 000 / 5 × 6 / 12 = 30 000 € en 2026 ; le groupe, pour qui la ligne n'a pas changé de mains, continue le plan d'origine : 180 000 / 5 × 6 / 12 = 18 000 € (360 000 / 10 × 6 / 12). L'excédent d'amortissement, **12 000 €**, est annulé. Plus-value restant à éliminer au 31/12/2026 : 120 000 – 12 000 = **108 000 €** [V art. 251-2, p. 45 ; F04 R14 et § 20.3].

| Résultat de 2026 | Montant |
|---|---:|
| Annulation de la plus-value (prix 300 000 – valeur nette 180 000) | – 120 000 |
| Annulation de l'excédent d'amortissement de MORCÈVE | + 12 000 |
| **Effet avant impôt** | **– 108 000** |
| Impôt différé actif (108 000 × 25 %) | + 27 000 |
| **Effet net** | **– 81 000** |

L'impôt a été payé par CAVÉLINE sur une plus-value que le groupe ne reconnaît pas, et MORCÈVE déduira des amortissements calculés sur 300 000 € : la base fiscale de la ligne chez MORCÈVE (270 000 €) dépasse sa valeur consolidée (162 000 €), d'où un impôt différé actif de 27 000 € [V art. 272-8 ; F04 R14].

**Imputation (0,5).** La plus-value a été réalisée par CAVÉLINE, société **vendeuse** : son élimination, y compris la correction de l'amortissement qui figure dans les comptes de MORCÈVE, lui est imputée et partagée entre le groupe (70 %) et SAULVENCE (30 %) [V art. 251-2 ; F04 § 20.3 ; manuel] : **– 56 700 €** pour le groupe et **– 24 300 €** pour les minoritaires, en résultat de 2026.

| Compte | Débit | Crédit |
|---|---:|---:|
| 2154 Matériels industriels (retour à la valeur d'origine : 360 000 – 300 000) | 60 000 | |
| IDA Impôt différé actif | 27 000 | |
| RST.CAVELINE Résultat CAVÉLINE | 81 000 | |
| 2815 Amortissements du matériel industriel ((180 000 + 18 000) – 30 000) | | 168 000 |
| *C5 – Plus-value interne (bilan), 0,5* | **168 000** | **168 000** |
| 757 Produits des cessions d'immobilisations incorporelles et corporelles (CAVÉLINE) | 300 000 | |
| 657 Valeurs comptables des immobilisations incorporelles et corporelles cédées (CAVÉLINE) | | 180 000 |
| 68112 Dotations aux amortissements des immobilisations corporelles (MORCÈVE) | | 12 000 |
| CH_ID Produit d'impôt différé | | 27 000 |
| RES_CR Résultat | | 81 000 |
| *C5R – Annulation de la cession interne (compte de résultat), 0,5* | **300 000** | **300 000** |

Pour le groupe, il n'y a eu ni produit de cession ni sortie d'immobilisation : le prix (757) et la valeur comptable (657) sont annulés pour leurs montants bruts [S, F04 § 20.3]. La ligne figure au bilan consolidé pour 360 000 € bruts et 198 000 € d'amortissements, soit 162 000 € nets.

#### b. Ventes, dette et dividendes internes (2 pts)

| Compte | Débit | Crédit |
|---|---:|---:|
| 701 Ventes de produits finis (SUBRÉVAL) | 1 800 000 | |
| 601 Achats stockés – matières premières et fournitures (MORCÈVE) | | 1 800 000 |
| *C6 – Ventes de substrat (compte de résultat), 0,5* | **1 800 000** | **1 800 000** |
| 401 Fournisseurs (MORCÈVE) | 210 000 | |
| 411 Clients (SUBRÉVAL) | | 210 000 |
| *C7 – Dette de MORCÈVE envers SUBRÉVAL (bilan), 0,25* | **210 000** | **210 000** |
| RST.MORCEVE Résultat MORCÈVE (140 000 + 45 000 + 10 000) | 195 000 | |
| RSV.MORCEVE Réserves MORCÈVE | | 195 000 |
| *C8 – Dividendes reçus par MORCÈVE (bilan)* | **195 000** | **195 000** |
| 7611 Revenus des titres de participation (MORCÈVE) | 195 000 | |
| RES_CR Résultat | | 195 000 |
| *C8R – Dividendes reçus par MORCÈVE (compte de résultat), C8 et C8R : 0,5* | **195 000** | **195 000** |
| RST.CAVELINE Résultat CAVÉLINE | 20 000 | |
| RSV.CAVELINE Réserves CAVÉLINE | | 20 000 |
| *C9 – Dividende de SUBRÉVAL reçu par CAVÉLINE (bilan)* | **20 000** | **20 000** |
| 7611 Revenus des titres de participation (CAVÉLINE) | 20 000 | |
| RES_CR Résultat | | 20 000 |
| *C9R – Dividende reçu par CAVÉLINE (compte de résultat), C9 et C9R : 0,5* | **20 000** | **20 000** |

**Commentaires (0,25).** Les ventes et la dette réciproques sont éliminées sans effet sur le résultat [V art. 251-1 ; F04 R14] : le substrat a été consommé dans l'exercice, il ne reste aucune marge en stock. Les dividendes reçus de sociétés consolidées sont éliminés du résultat de la société qui les reçoit et portés dans ses réserves [V art. 251-2, 262-3 ; F04 R14 ; manuel] : le groupe a déjà constaté sa part des bénéfices de 2025 distribués. Celui d'ÉTALMIRE est éliminé comme les autres ; il a réduit les capitaux propres d'ÉTALMIRE, donc la valeur d'équivalence (question 1.10 d). Celui de SUBRÉVAL reçu par CAVÉLINE est reclassé dans les réserves de CAVÉLINE et partagé 70 / 30 avec elles. Les dividendes versés à SAULVENCE, PAILLANCE et aux associés d'ÉTALMIRE sont sortis du groupe : aucune écriture.

---

### 1.9 Écart d'acquisition négatif de GALVENNE (6 pts)

#### a. Actif net évalué, écart d'acquisition et marque (2,5 pts)

Coût d'acquisition : le prix, **1 260 000 €**, MORCÈVE n'ayant supporté aucun frais [V art. 231-2 ; F05 § 1.1] (0,25).

| Élément au 01/01/2026 | Montant |
|---|---:|
| Capitaux propres de GALVENNE (question 1.5) | 2 400 000 |
| Écart d'évaluation des chambres de culture et aménagements de la carrière | + 400 000 |
| Impôt différé passif (400 000 × 25 %) | – 100 000 |
| Marque GALVENNE | non comptabilisée |
| **Actif net évalué** | **2 700 000** |
| Quote-part acquise (80 %) | 2 160 000 |

Tableau : 1,25. Les actifs et passifs identifiables sont inscrits à leur valeur d'entrée à la date d'acquisition, les écarts d'évaluation donnant lieu à impôt différé [V art. 231-7, 231-9, 232-1 ; F05 § 1.2 ; manuel].

**Écart d'acquisition (0,5)** : 1 260 000 – 80 % × 2 700 000 = **– 900 000 €**, négatif. Avant de le constater, le groupe a réexaminé l'identification et l'évaluation des actifs et passifs, sans les modifier.

**Marque (0,5).** Une marque peut être un actif identifiable même si l'acquise ne l'a pas inscrite à son bilan [V art. 231-7 ; F05 § 1.2]. Mais les actifs incorporels identifiés qui ne peuvent être évalués par référence à un **marché actif** ne sont pas comptabilisés s'ils ont pour effet de créer ou d'augmenter un écart d'acquisition négatif [V art. 231-12, p. 24 ; F05 § 1.3]. Aucune marque comparable ne s'échange sur un marché actif ; la comptabiliser augmenterait l'écart négatif de 80 % × 150 000 × 75 % = 90 000 € (– 990 000 €). Elle n'est donc pas comptabilisée : le règlement évite de gonfler un écart négatif, qui deviendra un produit, par une évaluation incertaine.

#### b. Origine et traitement de l'écart négatif (1,5 pt)

- **Origine (0,5).** Un écart négatif correspond généralement soit à une acquisition dans des **conditions avantageuses**, soit à une **rentabilité insuffisante** de l'entité acquise [V commentaire IR4 sous l'art. 231-12, p. 24 ; F05 § 8]. Le prix a été négocié sur un plan d'affaires qui prévoit 1 000 000 € de pertes avant le retour à l'équilibre ; la famille vendeuse n'était soumise à aucune contrainte de vente et l'absence d'autre offre ne suffit pas à établir un avantage : l'écart traduit la **rentabilité insuffisante** attendue, non une bonne affaire. La reprise immédiate en résultat, réservée aux acquisitions avantageuses [V IR3 sous l'art. 231-12 ; F05 § 1.3], est exclue.
- **Bilan (0,25).** L'écart est inscrit **au passif**, parmi les autres dettes et comptes de régularisation (« dont écarts d'acquisition négatifs ») [V art. 231-12, 281-1 ; F05 § 1.3 ; F14 § 1.2].
- **Plan de reprise (0,5).** Il est rapporté au résultat sur une durée qui reflète les hypothèses retenues et les conditions déterminées lors de l'acquisition [V art. 231-12 ; F05 § 1.3] ; selon le manuel, au rythme des pertes prévues : 2026, 900 000 × 600 000 / 1 000 000 = **540 000 €** ; 2027, **360 000 €**. Solde au passif au 31/12/2026 : **360 000 €**. Le plan reste celui de l'acquisition, même si la perte réelle de 2026 diffère de la perte prévue : aucun ajustement des valeurs déterminées à la date d'acquisition.
- **Compte de résultat (0,25).** La reprise figure sur la ligne propre aux dotations et reprises des écarts d'acquisition des entités intégrées, entre le résultat d'exploitation « avant » et « après » ces dotations et reprises [V IR3 sous l'art. 231-12 ; art. 281-2 ; F05 § 1.3 ; F14 § 1.3] ; elle revient en totalité au groupe, l'écart ne portant que sur sa quote-part. En 2026, elle compense presque la part du groupe dans la perte retraitée de GALVENNE (– 544 000 €, question 1.10 c).

#### c. Écritures (2 pts)

Écart d'évaluation : amortissement de 2026, 400 000 / 10 = **40 000 €** ; reprise d'impôt différé 10 000 € ; impôt différé passif au 31/12/2026 : (400 000 – 40 000) × 25 % = 90 000 €. L'acquisition date du 01/01/2026 : l'écart net (300 000 €) entre dans les réserves de GALVENNE éliminées avec les titres.

| Compte | Débit | Crédit |
|---|---:|---:|
| 213 Constructions – chambres de culture et aménagements de la carrière (écart d'évaluation) | 400 000 | |
| RST.GALVENNE Résultat GALVENNE (40 000 × 75 %) | 30 000 | |
| 2813 Amortissements des constructions | | 40 000 |
| IDP Impôt différé passif | | 90 000 |
| RSV.GALVENNE Réserves GALVENNE (400 000 × 75 %) | | 300 000 |
| *C10 – Écart d'évaluation et suites (bilan), 0,5* | **430 000** | **430 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 40 000 | |
| CH_ID Produit d'impôt différé (40 000 × 25 %) | | 10 000 |
| RES_CR Résultat | | 30 000 |
| *C10R – Amortissement de l'écart d'évaluation (compte de résultat), 0,5* | **40 000** | **40 000** |
| EA_NEG.GALVENNE Écart d'acquisition négatif GALVENNE | 540 000 | |
| RST_G Résultat consolidé – part du groupe | | 540 000 |
| *C14 – Reprise de 2026 de l'écart négatif (bilan), 0,5* | **540 000** | **540 000** |
| RES_CR Résultat | 540 000 | |
| REP_EA_NEG Reprise de l'écart d'acquisition négatif | | 540 000 |
| *C14R – Reprise de 2026 de l'écart négatif (compte de résultat), 0,5* | **540 000** | **540 000** |

L'écart négatif de 900 000 € est inscrit par l'élimination des titres (C13, question 1.10 c). Aucun impôt différé n'est calculé sur l'écart d'acquisition ni sur sa reprise.

---

### 1.10 Partage, mise en équivalence et capitaux propres consolidés (10 pts)

#### a. CAVÉLINE (2 pts)

Résultat retraité : 800 000 – 20 000 (dividende de SUBRÉVAL, C9) – 15 000 (dérogatoires, C2) – 81 000 (plus-value interne, C5) = **684 000 €**. Réserves retraitées : 1 400 000 + 20 000 (C9) + 60 000 (C2) = **1 480 000 €**.

| | Total retraité | Groupe (70 %) | Minoritaires (30 %) |
|---|---:|---:|---:|
| Capital | 1 000 000 | 700 000 | 300 000 |
| Réserves retraitées | 1 480 000 | 1 036 000 | 444 000 |
| **Capitaux propres retraités hors résultat** | **2 480 000** | **1 736 000** | **744 000** |
| Élimination des titres (souscrits au nominal) | | – 700 000 | |
| **Réserves** | | **1 036 000** | **744 000** |
| **Résultat retraité** | **684 000** | **478 800** | **205 200** |

Tableau : 1,25. Les titres égalent 70 % du capital souscrit à la création : aucun écart d'acquisition, toutes les réserves accumulées depuis 2019 sont consolidées.

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.CAVELINE Capital CAVÉLINE | 1 000 000 | |
| RSV.CAVELINE Réserves retraitées | 1 480 000 | |
| RST.CAVELINE Résultat retraité | 684 000 | |
| 261.MORCEVE Titres de participation CAVÉLINE | | 700 000 |
| RSV_G Réserves consolidées – part du groupe | | 1 036 000 |
| RSV_M Intérêts minoritaires – capital et réserves | | 744 000 |
| RST_G Résultat consolidé – part du groupe | | 478 800 |
| RST_M Intérêts minoritaires – résultat | | 205 200 |
| *C11 – Élimination des titres CAVÉLINE et partage, 0,75* | **3 164 000** | **3 164 000** |

Intérêts minoritaires de CAVÉLINE : 744 000 + 205 200 = 949 200 € (30 % × 3 164 000).

#### b. SUBRÉVAL (3 pts)

Résultat retraité : 400 000 + 12 000 (frais de premier établissement, C4) = **412 000 €** ; réserves retraitées : 900 000 – 48 000 = **852 000 €**.

Titres éliminés : 225 000 € détenus par MORCÈVE et 100 000 € détenus par CAVÉLINE. Ces derniers appartiennent à une filiale détenue à 70 % : leur élimination revient au groupe pour 70 % × 100 000 = 70 000 € et aux minoritaires de CAVÉLINE pour 30 000 € (approche directe) [S, F03 § 4.1 et § 26.3] ; part du groupe dans les titres : 225 000 + 70 000 = **295 000 €**.

| | Total retraité | Groupe (59 %) | Minoritaires (41 %) |
|---|---:|---:|---:|
| Capital | 500 000 | 295 000 | 205 000 |
| Réserves retraitées | 852 000 | 502 680 | 349 320 |
| **Capitaux propres retraités hors résultat** | **1 352 000** | **797 680** | **554 320** |
| Titres détenus par MORCÈVE | | – 225 000 | |
| Titres détenus par CAVÉLINE (70 % / 30 %) | | – 70 000 | – 30 000 |
| **Réserves** | | **502 680** | **524 320** |
| **Résultat retraité** | **412 000** | **243 080** | **168 920** |

Tableau : 1,75 (capitaux propres retraités 0,5 ; partage à 59 / 41 0,5 ; titres de CAVÉLINE partagés 0,5 ; résultat 0,25). Les minoritaires (41 %) réunissent PAILLANCE (35 %) et SAULVENCE, par CAVÉLINE (6 %) ; ils supportent leur part des titres détenus par CAVÉLINE, qui n'est qu'un détour de la détention : 41 % × 1 352 000 – 30 000 = 524 320 € (0,25). Contrôle : groupe 797 680 – 295 000 = 59 % × 1 352 000 – (225 000 + 70 000) ; titres souscrits au nominal, aucun écart d'acquisition.

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.SUBREVAL Capital SUBRÉVAL | 500 000 | |
| RSV.SUBREVAL Réserves retraitées | 852 000 | |
| RST.SUBREVAL Résultat retraité | 412 000 | |
| 261.MORCEVE Titres de participation SUBRÉVAL (MORCÈVE) | | 225 000 |
| 261.CAVELINE Titres de participation SUBRÉVAL (CAVÉLINE) | | 100 000 |
| RSV_G Réserves consolidées – part du groupe | | 502 680 |
| RSV_M Intérêts minoritaires – capital et réserves | | 524 320 |
| RST_G Résultat consolidé – part du groupe | | 243 080 |
| RST_M Intérêts minoritaires – résultat | | 168 920 |
| *C12 – Élimination des titres SUBRÉVAL et partage, 1* | **1 764 000** | **1 764 000** |

Intérêts minoritaires de SUBRÉVAL : 524 320 + 168 920 = 693 240 €.

#### c. GALVENNE (2 pts)

La situation au 31/12/2026 transmise par GALVENNE (réserves 420 000 ; résultat de la période depuis le 1er octobre – 170 000) est d'abord reclassée sur l'année civile (question 1.5) : la perte de janvier à septembre 2026 (480 000), imputée sur le report à nouveau, revient au résultat de 2026.

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.GALVENNE Résultat GALVENNE (perte de janvier à septembre 2026) | 480 000 | |
| RSV.GALVENNE Réserves GALVENNE (perte imputée sur le report à nouveau) | | 480 000 |
| *C16 – Présentation sur l'année civile de la situation de GALVENNE (bilan), comprise dans les 0,75 de C13* | **480 000** | **480 000** |

Résultat retraité de 2026 : – 650 000 (année civile, question 1.5) – 40 000 + 10 000 (écart d'évaluation, C10) = **– 680 000 €**. Réserves retraitées : 900 000 (capitaux propres à l'acquisition hors capital) + 300 000 (écart d'évaluation net) = **1 200 000 €**. Les capitaux propres de GALVENNE à l'acquisition sont des capitaux propres acquis : aucune réserve consolidée n'en vient au groupe.

| | Total retraité | Groupe (80 %) | Minoritaires (20 %) |
|---|---:|---:|---:|
| Capital | 1 500 000 | 1 200 000 | 300 000 |
| Réserves retraitées (actif net évalué à l'acquisition) | 1 200 000 | 960 000 | 240 000 |
| **Capitaux propres retraités hors résultat** | **2 700 000** | **2 160 000** | **540 000** |
| Élimination des titres | | – 1 260 000 | |
| Écart d'acquisition négatif | | – 900 000 | |
| **Réserves** | | **0** | **540 000** |
| **Résultat retraité** | **– 680 000** | **– 544 000** | **– 136 000** |

Tableau : 1. Les droits des minoritaires sont calculés sur l'actif net réévalué [V art. 232-1 ; F05 § 1.2] ; leur part reste positive, aucune perte ne revient au groupe à leur place [V art. 252-1 ; F05 § 3].

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.GALVENNE Capital GALVENNE | 1 500 000 | |
| RSV.GALVENNE Réserves retraitées (900 000 + 300 000) | 1 200 000 | |
| RST_G Résultat consolidé – part du groupe (80 % × – 680 000) | 544 000 | |
| RST_M Intérêts minoritaires – résultat (20 % × – 680 000) | 136 000 | |
| RST.GALVENNE Résultat retraité (perte) | | 680 000 |
| 261.MORCEVE Titres de participation GALVENNE | | 1 260 000 |
| EA_NEG.GALVENNE Écart d'acquisition négatif | | 900 000 |
| RSV_M Intérêts minoritaires – capital et réserves | | 540 000 |
| *C13 – Élimination des titres GALVENNE et partage, 0,75* | **3 380 000** | **3 380 000** |

**Intérêts minoritaires de GALVENNE au 31/12/2026 (0,25)** : 540 000 – 136 000 = **404 000 €**, soit 20 % des capitaux propres retraités (20 % × (1 750 000 + 360 000 × 75 %) = 20 % × 2 020 000).

#### d. Mise en équivalence d'ÉTALMIRE (1 pt)

| ÉTALMIRE | Montant |
|---|---:|
| Capitaux propres au 31/12/2026 (1 000 000 + 240 000 – 40 000) | 1 200 000 |
| **Titres mis en équivalence (25 %)**, au lieu de 100 000 | **300 000** |
| Quote-part des réserves (25 % × (1 000 000 – 40 000) – 100 000) | **140 000** |
| Quote-part du résultat de 2026 (25 % × 240 000) | **60 000** |

Calculs : 0,5. Titres souscrits au nominal à la création : aucun écart d'acquisition [V art. 262-2 ; F05 § 4].

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence | 300 000 | |
| 261.MORCEVE Titres de participation ÉTALMIRE | | 100 000 |
| RSV_G Réserves consolidées – part du groupe | | 140 000 |
| RST_G Résultat consolidé – part du groupe | | 60 000 |
| *C15 – Mise en équivalence (bilan)* | **300 000** | **300 000** |
| RES_CR Résultat | 60 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence | | 60 000 |
| *C15R – Quote-part du résultat (compte de résultat)* | **60 000** | **60 000** |

Écritures : 0,25. **Incidence sur les réserves (0,25)** : + 140 000 € par la mise en équivalence et + 10 000 € par le dividende reclassé dans les réserves de MORCÈVE (C8), soit + 150 000 € = 25 % des réserves accumulées par ÉTALMIRE depuis sa création (25 % × 600 000).

#### e. Capitaux propres consolidés au 31/12/2026 (2 pts)

| | Réserves consolidées | Résultat part du groupe |
|---|---:|---:|
| MORCÈVE : capitaux propres individuels (hors capital et dérogatoires) | 21 200 000 | 3 150 000 |
| Dérogatoires éliminés, nets d'impôt (C1) | + 180 000 | + 45 000 |
| Droits de mutation et honoraires, nets d'impôt (C3) | | + 52 920 |
| Dividendes reçus reclassés (C8) | + 195 000 | – 195 000 |
| **MORCÈVE** | **21 575 000** | **3 052 920** |
| **CAVÉLINE** | **1 036 000** | **478 800** |
| **SUBRÉVAL** | **502 680** | **243 080** |
| **GALVENNE** : partage (900 000 ; – 544 000), écart négatif (– 900 000) et reprise de 2026 (+ 540 000) | **0** | **– 4 000** |
| **ÉTALMIRE** | **140 000** | **60 000** |
| **Total** | **23 253 680** | **3 830 800** |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital (MORCÈVE ; le capital des filiales est éliminé avec les titres) | 6 000 000 |
| Réserves consolidées | 23 253 680 |
| Résultat de l'exercice, part du groupe | 3 830 800 |
| **Capitaux propres, part du groupe** | **33 084 480** |
| **Intérêts minoritaires** (CAVÉLINE 949 200 ; SUBRÉVAL 693 240 ; GALVENNE 404 000), dont résultat 238 120 | **2 046 440** |
| Capitaux propres de l'ensemble consolidé | 35 130 920 |

Réserves 0,75 ; résultat 0,75 ; intérêts minoritaires présentés dans une rubrique distincte des capitaux propres part du groupe 0,5 [V art. 281-1 ; F14 § 1.2].

Contrôle global : capitaux propres individuels (30 650 000 + 3 260 000, dérogatoires compris, + 1 800 000 + 1 750 000 = 37 460 000) – impôt différé passif sur les dérogatoires (90 000) + droits de mutation nets (52 920) – frais de premier établissement nets (36 000) – plus-value interne nette (81 000) + écart d'évaluation net restant (270 000) – titres éliminés (2 385 000) + titres mis en équivalence (300 000) – écart négatif restant (360 000) = **35 130 920 €**.

---

### 1.11 Bilan consolidé et annexe (6 pts)

#### a. Extrait du bilan consolidé au 31/12/2026 (3,5 pts)

Impôts différés compensés par société (manuel) [V art. 272-14 ; F04 § 1] : MORCÈVE, passif de 75 000 + 17 640 – 27 000 = **65 640 €** (l'impôt différé actif de la plus-value interne appartient à MORCÈVE, qui détient la ligne et en déduira les amortissements, même si l'élimination est imputée à CAVÉLINE) ; CAVÉLINE, passif de **15 000 €** ; GALVENNE, passif de **90 000 €** ; SUBRÉVAL, actif de **12 000 €**. Total : impôts différés passifs **170 640 €**, actifs **12 000 €** (net 158 640 €).

| Poste (modèle du règlement ANC n° 2020-01) | Cumul | Retraitements et éliminations | Consolidé | Points |
|---|---:|---|---:|---:|
| **Actif immobilisé** | | | | |
| Immobilisations incorporelles | 218 000 | – 48 000 frais de premier établissement (C4) ; marque non comptabilisée | **170 000** | 0,25 |
| Immobilisations corporelles | 36 800 000 | + 70 560 frais d'acquisition (C3) ; – 108 000 plus-value interne (C5 : + 60 000 – 168 000) ; + 360 000 écart d'évaluation net d'amortissement (C10) | **37 122 560** | 0,75 |
| Titres mis en équivalence | — | ÉTALMIRE (C15) | **300 000** | 0,25 |
| Immobilisations financières : titres de participation | 2 535 000 | – 2 385 000 titres éliminés ou mis en équivalence ; restent ceux de la SCI MORCÈVE Foncier | **150 000** | 0,25 |
| **Actif circulant** | | | | |
| Clients et comptes rattachés | 15 400 000 | – 210 000 créance de SUBRÉVAL sur MORCÈVE (C7) | **15 190 000** | 0,25 |
| Autres créances et comptes de régularisation | 2 600 000 | + 12 000 | **2 612 000**, dont impôts différés actifs 12 000 | 0,25 |
| **Passif** | | | | |
| Capitaux propres (part du groupe) : capital 6 000 000 ; réserves et résultat consolidés 27 084 480, dont résultat net de l'exercice 3 830 800 | | question 1.10 e | **33 084 480** | 0,25 |
| Intérêts minoritaires, dont résultat 238 120 | | rubrique distincte des capitaux propres part du groupe | **2 046 440** | 0,25 |
| Provisions réglementées | 360 000 | éliminées (C1, C2) : le modèle consolidé n'a pas de rubrique pour elles | **—** | 0,25 |
| Fournisseurs et comptes rattachés | 11 900 000 | – 210 000 dette de MORCÈVE envers SUBRÉVAL (C7) | **11 690 000** | 0,25 |
| Autres dettes et comptes de régularisation | 4 300 000 | + 360 000 écart négatif restant ; + 170 640 impôts différés passifs | **4 830 640**, dont écarts d'acquisition négatifs 360 000 et impôts différés passifs 170 640 | 0,5 |

Le modèle classe l'actif en immobilisé et circulant, présente l'écart négatif et les impôts différés passifs dans les autres dettes et comptes de régularisation, les impôts différés actifs dans les autres créances, et place les intérêts minoritaires entre les capitaux propres part du groupe et les dettes [V art. 281-1, p. 66 ; F14 § 1.2].

#### b. Notes de l'annexe (2,5 pts)

**Note « Écart d'acquisition négatif de GALVENNE » (1,5)** [V art. 282-7 et 282-22 ; F14 § 19 et § 22]
- Le 01/01/2026, MORCÈVE a acquis 80 % de GALVENNE (champignonnière de La Ferté-sous-Jouarre) pour un coût d'acquisition de 1 260 000 €, sans frais ; GALVENNE est intégrée globalement depuis cette date (0,25).
- Actif net évalué à la date d'acquisition : 2 700 000 € (capitaux propres de 2 400 000 € établis au 01/01/2026, chambres de culture et aménagements de la carrière réévalués de 400 000 € sur rapport d'un consultant, impôt différé de 100 000 €) ; quote-part acquise 2 160 000 € ; **écart d'acquisition négatif de 900 000 €** (0,25).
- Justification : l'écart traduit la rentabilité insuffisante attendue de GALVENNE (pertes prévues de 600 000 € en 2026 et de 400 000 € en 2027, avant le retour à l'équilibre), non une acquisition dans des conditions avantageuses (0,25).
- Méthode et durée de reprise : écart inscrit au passif et repris en résultat sur 2026 et 2027 au rythme des pertes prévues par le plan d'affaires de l'acquisition (60 % et 40 %), sur la ligne des reprises des écarts d'acquisition du résultat d'exploitation (0,25).
- Montant repris en 2026 : **540 000 €** ; solde au 31/12/2026 : **360 000 €**, à reprendre en 2027 (0,25).
- La marque GALVENNE, estimée à 150 000 € mais sans marché actif de référence, n'a pas été comptabilisée, puisqu'elle aurait augmenté l'écart négatif (0,25).

**Note « Entité laissée hors du périmètre » (1)** [V art. 282-5 et 212-3 ; F14 § 22]
- SCI MORCÈVE Foncier, siège à Nangis, détenue directement à 100 % par MORCÈVE (0,25).
- Motif : intérêt négligeable au regard de l'image fidèle de l'ensemble consolidé ; elle possède un seul terrain nu, loué à MORCÈVE pour 24 000 € par an (total du bilan 170 000 € ; résultat de 2026 16 000 €) (0,5).
- Ses titres figurent au bilan consolidé parmi les titres de participation, pour leur coût de 150 000 € ; le loyer versé par MORCÈVE n'est pas éliminé (0,25).

---

### Réponses tolérées
- **1.1** : obligation justifiée par le contrôle exclusif de CAVÉLINE et de GALVENNE seulement, si l'exemption du 1° est correctement écartée ; mention de l'opposition possible des salariés actionnaires non exigée.
- **1.2** : définition du passif donnée selon IAS 37 ou selon le PCG, si l'absence d'obligation actuelle est démontrée ; neutralité présentée sans la définition d'IAS 8.
- **1.3** : pourcentage des minoritaires de SUBRÉVAL donné globalement (41 %) : – 0,25 ; SCI mentionnée comme « exclue » sans le caractère facultatif de l'exclusion : – 0,25.
- **1.5** : acceptation des comptes au 30/09/2026 complétés des opérations significatives, si le candidat retranche la perte d'octobre à décembre 2025, ajoute celle d'octobre à décembre 2026 et retient – 650 000 € : lecture juste de l'art. 111-6, aucune pénalité ; – 0,25 seulement s'il ne demande pas la situation au 01/01/2026, indispensable pour l'écart d'acquisition.
- **1.10 c** : partage effectué à partir de la situation non reclassée (réserves 420 000 et résultat – 170 000, ou 720 000 et – 200 000 après l'écart d'évaluation), total des capitaux propres juste mais résultat de GALVENNE faux : – 0,25 ; le reste suit la règle de l'erreur non sanctionnée deux fois.
- **1.7 a** : frais de 72 000 € entièrement affectés à la construction (amortissement de 1 800 €, résultat net + 52 650 €) : – 0,25 (l'énoncé impose la répartition).
- **1.8 a** : élimination présentée par la valeur nette (crédit 2154 de 108 000 €) au lieu de rétablir la valeur brute et les amortissements, si l'effet est juste ; plus-value imputée au groupe seul : – 0,5 (le manuel impose l'imputation au vendeur).
- **1.9 b** : reprise linéaire sur deux ans (450 000 € en 2026), si le candidat justifie la durée par le plan d'affaires mais ignore le manuel : – 0,25.
- **1.10** : écart négatif et sa reprise portés dans une seule écriture d'élimination des titres (passif de 360 000 €), si les montants sont justes ; titres de SUBRÉVAL détenus par CAVÉLINE éliminés en totalité contre le groupe, avec le partage de SUBRÉVAL à 65 % (pourcentage de contrôle) : non accepté (le partage suit le pourcentage d'intérêt).
- **1.11 a** : impôts différés présentés sans compensation (actifs 39 000 ; passifs 197 640), avec mention de la règle du manuel : – 0,25.
- **Tous** : montants cohérents avec les erreurs antérieures du candidat (erreur non sanctionnée deux fois).

### Erreurs fréquentes
- **Obligation de consolider** : exemption accordée parce que MORCÈVE est contrôlée, sans vérifier que l'entité qui la contrôle consolide ; société civile tenue de consolider à sa place ; IFRS jugées obligatoires (`JUR-F06`).
- **Prudence** : provision pour pertes futures admise « par prudence » ; prudence présentée comme supprimée par le cadre de 2018.
- **Périmètre** : contrôle de SUBRÉVAL limité aux 45 % directs (mise en équivalence) ; pourcentage d'intérêt de 65 % ; SCI intégrée sans examen de l'intérêt négligeable, ou exclue sans justification dans l'annexe (`JUR-F07`).
- **Clôture décalée** : résultat de l'exercice social (– 520 000) retenu ; perte d'octobre à décembre 2025 comprise dans le résultat consolidé ; écart d'acquisition calculé sur les capitaux propres au 30/09/2025.
- **Dérogatoires** : dotation ou solde d'ouverture placés du mauvais côté ; impôt différé actif au lieu de passif ; reprise de CAVÉLINE traitée comme une dotation ; élimination non partagée avec les minoritaires de CAVÉLINE (`JUR-F05`, `JUR-G06`).
- **Droits de mutation et frais d'établissement** : frais du terrain amortis ; amortissement sur une année entière ; frais d'établissement maintenus à l'actif ; impôt différé passif au lieu d'actif sur leur annulation (`JUR-G06`).
- **Plus-value interne** : excédent d'amortissement calculé sur douze mois ; 757 et 657 laissés au compte de résultat ; impôt différé omis ; élimination imputée à MORCÈVE ; dividendes versés aux associés extérieurs éliminés.
- **Écart négatif** : marque comptabilisée ; écart repris immédiatement comme profit ; écart présenté en diminution des immobilisations incorporelles ; reprise partagée avec les minoritaires ; impôt différé sur l'écart d'évaluation omis (`JUR-G01`).
- **Partage** : partage sur des capitaux propres non retraités (`JUR-G04`) ; titres de SUBRÉVAL détenus par CAVÉLINE omis ou imputés au seul groupe ; capitaux propres de GALVENNE à l'acquisition comptés en réserves consolidées ; dividende d'ÉTALMIRE laissé en produit ; montants sans justification (`JUR-F02`) ; écritures non équilibrées (`JUR-F04`).

### Références
- Code de commerce : L. 233-16 I et II, L. 233-17 1° et 2°, L. 233-17-1, R. 233-15 [V, F03 § 1.1, § 22.1 et § 35] ; L. 233-24 [V, F03 § 1.2] ; L. 233-19 [V, texte reproduit sous l'art. 212-1 du règlement ANC, F03 § 2].
- Règlement (CE) n° 1606/2002, art. 4 [V, F03 § 1.2].
- Cadre conceptuel de l'IASB (2018) : image fidèle, neutralité, prudence ; définition du passif et de l'obligation [V Project Summary, p. 6 et 8, F03 § 20.2, § 27.3 et § 35.2] ; IAS 8 § 10 b) iii), IAS 37 § 43 [V, F03 § 12].
- PCG : art. 121-5, 212-9, 213-8 [V, F04 § 1, R4 et R5] ; art. 321-1, 321-5, 322-2, 322-12 [V, F03 § 35.2].
- Règlement ANC n° 2020-01 : art. 111-6 [V p. 8, F03 § 35.1] ; art. 211-3, 211-5, 211-6, 211-10, 212-1, 212-3, 221-2, 221-4 [V, F03 § 2 et § 3] ; art. 251-1, 251-2, 272-1, 272-5, 272-6, 272-8, 272-14 [V, F04 R1, R4, R5, R14 et § 1] ; art. 231-2, 231-7, 231-9, 231-12 et ses commentaires, 232-1, 252-1, 262-2, 262-3 [V, F05 § 1, § 3, § 4 et § 8] ; art. 281-1, 281-2, 282-5, 282-7, 282-22 [V, F14 § 1.2, § 1.3, § 19 et § 22].

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Nature et effets de l'opération, échange des actions, règles comptables ; fusion ou rachat de titres | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Liens de contrôle, sens, base d'évaluation des apports | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 1,5 |
| 2.3 a) Valeurs d'échange, parité, actions à rémunérer et à émettre, capital, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.3 b) Soulte, plafond légal, équité pour M. TERVAIL, les cadres et la holding | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.4 Actif net apporté, provisions réglementées et subvention, ventilation, prime de fusion | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2 |
| 2.5 Boni, résultats accumulés non distribués, répartition, analyse, dividende de mars 2027 | `1.2.e` Calculer et analyser le boni ou mali de fusion | 4 |
| 2.6 Régime de faveur : FEUTRALBE, LUMERCE, boni, soulte de M. TERVAIL | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.7 a) LUMERCE : augmentation de capital, soulte, réception du patrimoine ; ordre des écritures | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1,5 |
| 2.7 b) LUMERCE : annulation des actions FEUTRALBE et boni | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 1,5 |
| 2.7 c) FEUTRALBE : transmission du patrimoine, droits des associés, règlement | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1 |
| 2.8 Reconstitution des amortissements dérogatoires et de la subvention ; prêt et créance réciproques | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.9 Note de synthèse pour M. QUINCELLE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Nature de l'opération et réponse à M. QUINCELLE (2 pts)

- *Fusion par absorption (0,5 pt).* LUMERCE, société existante, reçoit l'ensemble du patrimoine de FEUTRALBE [V C. com. L. 236-1, al. 1 ; PCG art. 710-2, F01 § 1]. FEUTRALBE est **dissoute sans liquidation** et son patrimoine est **transmis à titre universel** à LUMERCE, dans l'état où il se trouve à la réalisation, le 1er avril 2027 ; dans le même temps, ses associés deviennent associés de LUMERCE dans les conditions du traité [V C. com. L. 236-3, I, F01 § 1]. LUMERCE rémunère les apports en émettant des actions nouvelles, assorties d'une soulte en espèces.
- *Échange des actions (0,5 pt).* Les associés des deux sociétés ne sont pas les mêmes dans les mêmes proportions (la holding détient 80 % de LUMERCE mais 60 % de FEUTRALBE ; M. TERVAIL n'est associé que de FEUTRALBE ; les deux cadres ne le sont que de LUMERCE), et la holding ne détient la totalité d'aucune des deux sociétés : les cas où la loi écarte l'échange pour ces motifs ne s'appliquent pas [V C. com. L. 236-3, II, 3° et 4°, F01 § 4]. L'échange est seulement écarté pour les 1 000 actions FEUTRALBE que détient LUMERCE, qui ne peut se remettre ses propres actions [V L. 236-3, II, 1°, F01 § 5.1] : seules les **4 000 actions** de la holding et de M. TERVAIL sont échangées (fusion-renonciation pour 20 %).
- *Règles comptables (0,25 pt).* Chaque société enregistre l'opération dans ses comptes individuels selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui fixe les valeurs d'inscription des apports [V PCG art. 710-1 et 720-1, F01 § 1] ; la parité, elle, se calcule sur les valeurs réelles fournies, indépendamment de ces valeurs d'inscription [V art. 740-1, F01 § 1].
- *Réponse à M. QUINCELLE (0,75 pt).* Le rachat des 4 000 actions n'est pas une restructuration mais une **acquisition de titres** :
  - il coûterait à LUMERCE 4 000 × 486 = **1 944 000 €** en espèces, alors qu'elle n'a que 400 000 € de disponibilités (annexe 2.2) : il faudrait l'emprunter presque en totalité, et ses emprunts bancaires (1 000 000 €) feraient plus que doubler ; la fusion, elle, ne lui coûte que 24 000 € de soulte ;
  - **FEUTRALBE subsisterait**, comme filiale à 100 % de LUMERCE : deux sociétés, deux comptabilités, et la réunion des équipes et des moyens ne serait pas faite ; il faudrait une seconde opération pour fondre les deux patrimoines ;
  - la holding et M. TERVAIL sortiraient de FEUTRALBE contre de l'argent, et M. TERVAIL **ne deviendrait pas associé de LUMERCE**, contrairement à ce qu'il souhaite ; sa plus-value serait imposée dès la cession, alors que l'échange lors d'une fusion bénéficie d'un sursis (voir 2.6).
  La fusion répond donc mieux à l'objectif du groupe familial : un seul ensemble industriel, sans endettement supplémentaire, avec M. TERVAIL au capital.

---

### 2.2 Liens de contrôle, sens et base d'évaluation (1,5 pt)

- *Contrôle commun (0,5 pt).* QUINCELLE Participations détient 80 % des voix de LUMERCE et 60 % de celles de FEUTRALBE, sans pacte ni droit particulier au profit des autres associés : elle exerce sur chacune un **contrôle exclusif** [V PCG art. 741-2, qui renvoie à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. Les deux sociétés sont donc, avant l'opération, sous le contrôle d'une même entité mère : la fusion intervient **sous contrôle commun** [V art. 741-1, F01 § 2.1 et § 4].
- *Participation de LUMERCE (0,25 pt).* Les 20 % que LUMERCE détient dans FEUTRALBE ne lui en donnent pas le contrôle et ne changent rien à l'analyse : le contrôle s'apprécie au niveau de la personne morale qui contrôle (la holding), et la famille QUINCELLE, qui détient la holding, n'intervient pas directement [V art. 741-1, F01 § 2.1].
- *Sens (0,25 pt).* La holding, actionnaire principal de LUMERCE, en détient 80 % avant l'opération et **78,57 %** après (voir 2.3 a) : elle conserve le contrôle de l'absorbante ; l'opération est **à l'endroit** [V art. 742-1, F01 § 2.2].
- *Base d'évaluation (0,5 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable**, quel que soit le sens de l'opération : la holding ne fait que réorganiser des sociétés qu'elle contrôle déjà, rien ne justifie une réévaluation [V art. 743-1, tableau, cas (1), F01 § 2.3]. L'exception de l'actif net comptable insuffisant ne joue pas : la quote-part rémunérée de l'actif net (1 320 000 €, voir 2.4) couvre largement l'augmentation de capital (400 000 €) [V art. 743-3, F01 § 2.4]. LUMERCE reprend donc chaque élément pour sa valeur brute, ses amortissements et ses dépréciations dans les comptes de FEUTRALBE [V art. 744-2 ; BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2].

---

### 2.3 Rémunération des associés de FEUTRALBE (5 pts)

**a) Parité, actions à émettre et répartition du capital (3 pts)**

- *Valeurs d'échange et parité exacte (0,75 pt).* Action LUMERCE : 4 800 000 / 10 000 = **480 €** ; action FEUTRALBE : 2 430 000 / 5 000 = **486 €** (annexe 2.4). Parité exacte : 486 / 480 = **81 / 80** action LUMERCE pour une action FEUTRALBE (1,0125) [V méthode du corrigé du sujet zéro, F01 § 4]. Le traité retient 1 pour 1 et compense la différence par une soulte.
- *Actions à rémunérer (0,5 pt).* 5 000 – 1 000 (détenues par LUMERCE, qui renonce) = **4 000 actions** : 3 000 à la holding et 1 000 à M. TERVAIL.
- *Actions émises et augmentation de capital (0,75 pt).* 4 000 × 1 = **4 000 actions** LUMERCE nouvelles ; augmentation de capital : 4 000 × 100 = **400 000 €**, portant le capital à 1 400 000 € (14 000 actions).
- *Répartition du capital de LUMERCE (1 pt)* :

| Associé | Avant : actions | Avant : % | Actions reçues | Après : actions | Après : % |
|---|---:|---:|---:|---:|---:|
| QUINCELLE Participations | 8 000 | 80,00 % | 3 000 | 11 000 | 78,57 % |
| Deux cadres dirigeants | 2 000 | 20,00 % | – | 2 000 | 14,29 % |
| M. Rémi TERVAIL | – | – | 1 000 | 1 000 | 7,14 % |
| **Total** | **10 000** | **100 %** | **4 000** | **14 000** | **100 %** |

  La holding garde la majorité des voix ; les cadres passent de 20 % à 14,29 %, sans perte de valeur (voir b).

**b) Soulte, plafond et équité (2 pts)**

- *Soulte (0,5 pt).* Par action FEUTRALBE échangée : 486 – 1 × 480 = **6 €** ; au total : 4 000 × 6 = **24 000 €**, dont 18 000 € pour la holding et 6 000 € pour M. TERVAIL.
- *Contrainte légale (0,5 pt).* Une soulte en espèces ne peut dépasser **10 % de la valeur nominale des actions attribuées** [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 4 000 × 100 = **40 000 €**. Avec 24 000 €, la soulte est légale ; elle respecte aussi la limite que pose la définition fiscale de la fusion (voir 2.6).
- *Équité (1 pt).* Valeur de LUMERCE après l'opération : 4 800 000 – 486 000 (sa participation de 20 %, qui disparaît avec l'annulation des titres) + 2 430 000 (FEUTRALBE entière) – 24 000 (soulte payée) = 4 800 000 + 80 % × 2 430 000 – 24 000 = **6 720 000 €**, soit 6 720 000 / 14 000 = **480 € par action** : la valeur de l'action LUMERCE est **inchangée** [F01 § 4, fusion de deux filiales d'une même holding].

| Associé | Valeur avant | Valeur après |
|---|---:|---:|
| M. TERVAIL | 1 000 × 486 = 486 000 | 1 000 × 480 + 6 000 = 486 000 |
| Deux cadres de LUMERCE | 2 000 × 480 = 960 000 | 2 000 × 480 = 960 000 |
| QUINCELLE Participations | 8 000 × 480 + 3 000 × 486 = 5 298 000 | 11 000 × 480 + 18 000 = 5 298 000 |

  Chacun retrouve exactement la valeur de ses droits : la dilution des cadres (20 % → 14,29 %) est une dilution en pourcentage, pas en valeur, puisque les nouveaux associés apportent une valeur égale à celle qu'ils reçoivent. Sans la soulte, les 24 000 € resteraient dans LUMERCE et se partageraient entre tous ses associés : M. TERVAIL perdrait 6 000 – 1 000 / 14 000 × 24 000 ≈ 4 286 €, les cadres gagneraient 2 000 / 14 000 × 24 000 ≈ 3 429 € et la holding, présente des deux côtés, 11 000 / 14 000 × 24 000 – 18 000 ≈ 857 € (4 286 = 3 429 + 857) [F01 § 4]. Barème : valeur après l'opération (0,5), vérification pour les trois catégories d'associés (0,5).

---

### 2.4 Actif net apporté et prime de fusion (2 pts)

- *Actif net comptable apporté (0,75 pt).* Actifs nets (2 450 000 €) – dettes (300 000 + 150 000 + 190 000 + 90 000 + 70 000 = 800 000 €) = **1 650 000 €**. Vérification par les capitaux propres : 500 000 + 50 000 + 930 000 + 30 000 + 60 000 + 80 000 = 1 650 000 €.
- *Provisions réglementées et subvention (0,25 pt).* Les amortissements dérogatoires (80 000 €) et la subvention d'investissement (60 000 €) sont des **capitaux propres**, ni actifs ni passifs de FEUTRALBE : ils sont compris dans l'actif net apporté, égal aux capitaux propres à la valeur comptable, et ne figurent pas dans l'écriture de réception des apports ; LUMERCE les reconstitue ensuite par prélèvement sur la prime de fusion (voir 2.8) [V PCG art. 214-8 et 313-1 ; F01 § 8]. Le dividende payé le 25 mars 2027 est déjà sorti des réserves et de la trésorerie : rien à retrancher (voir 2.5).
- *Ventilation (0,5 pt).* Quote-part **rémunérée**, correspondant aux 4 000 actions de la holding et de M. TERVAIL : 80 % × 1 650 000 = **1 320 000 €** ; quote-part **non rémunérée**, correspondant aux 1 000 actions de LUMERCE : 20 % × 1 650 000 = **330 000 €** [F01 § 5.1].
- *Prime de fusion (0,5 pt).* 1 320 000 – 400 000 (augmentation de capital) – 24 000 (soulte) = **896 000 €** [F01 § 4 et § 9]. Elle se calcule sur l'actif net comptable, base d'inscription des apports, et non sur la valeur réelle des actions échangées (4 000 × 486 = 1 944 000 €).

---

### 2.5 Boni de fusion (4 pts)

- *Boni (0,5 pt).* Quote-part non rémunérée de l'actif net (330 000 €) – valeur comptable des 1 000 actions annulées (200 000 €) = **+ 130 000 €** : écart positif, donc **boni** [V PCG art. 745-1 et 745-2, F01 § 5.2 ; annexe 2.5].
- *Résultats accumulés depuis l'achat et non distribués (0,75 pt).* Les titres ont été achetés le 2 janvier 2019 : tous les résultats du tableau sont postérieurs à l'achat.

| Calcul | Montant |
|---|---:|
| Résultats 2019 à 2026 : 70 000 + 15 000 + 110 000 + 135 000 + 120 000 + 150 000 + 165 000 + 180 000 | 945 000 |
| Résultat du 01/01 au 31/03/2027 | 30 000 |
| **Résultats depuis l'achat** | **975 000** |
| Dividendes payés de 2022 à 2027 : 50 000 + 60 000 + 60 000 + 75 000 + 80 000 + 100 000 | – 425 000 |
| **Résultats accumulés non distribués** | **550 000** |

- *Autre voie (0,5 pt).* Le capital n'a pas changé, aucun apport n'a eu lieu et les réserves de 2019 n'ont pas été distribuées (annexe 2.3) : la variation des réserves et du résultat mesure les résultats conservés, soit (50 000 + 930 000 + 30 000) – (50 000 + 410 000) = 1 010 000 – 460 000 = **550 000 €**. La subvention (– 33 000 €) et les amortissements dérogatoires (+ 33 000 €) sont laissés hors du calcul : ce ne sont pas des résultats, et leurs dotations, reprises et quotes-parts virées au résultat sont déjà comprises dans les résultats du tableau. Leurs variations se compensant, la variation de l'ensemble des capitaux propres (1 650 000 – 1 100 000) donne ici le même montant.
- *Répartition (0,75 pt).* En **résultat financier** : 20 % × 550 000 = **110 000 €** (inférieur au boni) ; en **capitaux propres** : 130 000 – 110 000 = **20 000 €** [V art. 745-2, F01 § 5.2]. Comptes : 768 et 1042, selon la convention de l'annexe 2.4.
- *Ce que représente chaque part (0,75 pt).*
  - Les **110 000 €** sont la part de LUMERCE dans les bénéfices que FEUTRALBE a réalisés depuis 2019 et qu'elle a gardés au lieu de les distribuer : LUMERCE ne les a jamais perçus en dividendes ; la fusion les lui fait recevoir sous forme d'actifs, d'où leur inscription en produits financiers.
  - Les **20 000 €** ne proviennent d'aucun bénéfice réalisé depuis l'achat : 20 % × (1 650 000 – 550 000) – 200 000 = 220 000 – 200 000. Les capitaux propres hors résultats conservés (capital, réserves anciennes, subvention et dérogatoires) s'élevaient déjà à 1 100 000 € le 1er janvier 2019 : LUMERCE a payé **200 000 €** une quote-part de **220 000 €**, le fondateur, pressé de se retirer, ayant accepté un prix inférieur (annexe 2.3). Ce gain d'achat n'est pas un revenu de 2027 : il reste en capitaux propres.
  L'opération étant évaluée à la valeur comptable, le boni ignore les 780 000 € de plus-values latentes de FEUTRALBE (2 430 000 – 1 650 000).
- *Dividende du 25 mars 2027 (0,75 pt).* Payé avant la date d'effet, il a réduit de 100 000 € les capitaux propres de FEUTRALBE, donc l'actif net reçu par LUMERCE et les résultats non distribués [F01 § 5.2]. Sans lui, le boni aurait été de 20 % × 1 750 000 – 200 000 = **150 000 €**, dont 20 % × 650 000 = 130 000 € en résultat financier. Mais LUMERCE a déjà inscrit **20 000 €** de dividende au compte 761 au premier trimestre (annexe 2.2) : ses produits financiers de 2027 tirés de FEUTRALBE s'élèvent à 20 000 + 110 000 = **130 000 €**, comme sans distribution. La règle qui limite la part du boni en résultat aux résultats **non distribués** évite de compter deux fois le même bénéfice, une fois comme dividende et une fois comme boni.

---

### 2.6 Régime fiscal de faveur (2,5 pts)

- *Éligibilité (0,5 pt).* Les deux sociétés relèvent de l'IS. L'opération entre dans la définition fiscale de la fusion : transmission de tout le patrimoine d'une société dissoute sans liquidation à une société préexistante, contre des actions de celle-ci et une soulte qui ne dépasse pas 10 % de leur nominal (24 000 € pour un plafond de 40 000 €) [V CGI art. 210-0 A, I, 1° a, F02 § 1]. La renonciation de LUMERCE à recevoir ses propres actions ne l'en fait pas sortir [V même art., I, 3°, F02 § 1]. L'opération a un motif économique (approvisionnement, regroupement des équipes) [V même art., III] et le traité comporte les engagements de LUMERCE [V CGI art. 210 A-3, F02 § 4].
- *Conséquences pour FEUTRALBE (0,75 pt).*
  - Les **plus-values latentes** (780 000 €) ne sont pas imposées chez FEUTRALBE [V CGI art. 210 A-1, F02 § 2] ; l'imposition est différée, LUMERCE reprenant les valeurs comptables. Seul le résultat de la dernière période (1er janvier – 31 mars 2027) est imposé au nom de FEUTRALBE ; l'impôt correspondant, 10 000 €, figure dans les dettes reprises par LUMERCE [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2].
  - **Amortissements dérogatoires** (80 000 €) : leur reprise n'est pas imposée chez FEUTRALBE parce que LUMERCE les reconstitue et les réintégrera dans les mêmes conditions [V BOI-IS-FUS-30-20 § 10 ; CGI art. 210 A-3, a, F02 § 2].
  - **Subvention d'investissement** (60 000 € restant à rapporter) : sans option, ce solde serait imposé en totalité chez FEUTRALBE ; le traité exerce l'option qui en transfère l'imposition à LUMERCE [V BOI-IS-FUS-10-20-30 § 360 et 380, F02 § 2].
- *Engagements et obligations de LUMERCE (0,5 pt).* Reprendre à son passif les amortissements dérogatoires et les réintégrer comme FEUTRALBE l'aurait fait (engagement a) ; réintégrer la subvention selon le plan d'amortissement de l'atelier suivi par FEUTRALBE, 4 000 € par an pendant les quinze ans qui restent [V BOI-IS-FUS-10-20-40-10 § 180, F02 § 2] ; calculer les plus-values de cession futures du terrain d'après sa valeur fiscale chez FEUTRALBE et inscrire les stocks à leur valeur fiscale (engagements c et e) ; les biens amortissables étant repris à leur valeur comptable, aucune plus-value n'est à réintégrer, LUMERCE poursuivant les amortissements sur les bases de FEUTRALBE [V CGI art. 210 A-3, F02 § 4 et § 2 ter].
- *Boni (0,5 pt).* La plus-value que LUMERCE dégage en annulant ses actions FEUTRALBE, égale au boni (330 000 – 200 000 = 130 000 €, la valeur fiscale des titres étant leur coût), **n'est pas soumise à l'IS** [V CGI art. 210 A-1, al. 2, F02 § 2 bis]. La part inscrite en produits financiers, **110 000 €**, est **déduite extra-comptablement** du résultat fiscal de 2027 ; les 20 000 € portés en capitaux propres ne passent pas par le résultat et n'appellent aucun retraitement [V BOI-IS-FUS-10-50-20 § 1, F02 § 2 bis].
- *Soulte de M. TERVAIL (0,25 pt).* L'échange de ses actions FEUTRALBE contre des actions LUMERCE n'est pas imposé l'année de l'échange, la soulte (6 000 €) ne dépassant pas 10 % du nominal des actions reçues (10 % × 1 000 × 100 = 10 000 €) ; sa plus-value, latente puisqu'il a souscrit au nominal (486 – 100 = 386 € par action), est toutefois imposée **à concurrence de la soulte**, soit 6 000 €, en 2027 [V CGI art. 150-0 B, al. 1 et 3, F02 § 2 quater].

---

### 2.7 Écritures du 1er avril 2027 (4 pts)

*Ordre des écritures (0,25 pt, noté avec la partie a).* LUMERCE constate d'abord l'augmentation de capital qui rémunère les associés de FEUTRALBE (S1), puis la réception du patrimoine (S2), et enfin l'annulation des titres FEUTRALBE (S3), qui ne peut intervenir qu'une fois reçus les actifs et passifs qu'ils représentent ; le compte 4561 est alors soldé. Les écritures complémentaires (2.8) viennent ensuite : la reconstitution suppose la prime constituée, la confusion suppose la dette et la créance réunies chez LUMERCE. L'ordre S2, S1, S3 est également accepté.

**a) LUMERCE : augmentation de capital, soulte et réception du patrimoine (1,5 pt)**

**S1 — Rémunération de la holding et de M. TERVAIL (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (80 % × 1 650 000) | 1 320 000 | |
| 101 Capital (4 000 actions × 100 €) | | 400 000 |
| 1042 Primes de fusion | | 896 000 |
| 512 Banques (soulte : 4 000 × 6 €) | | 24 000 |

**S2 — Réception du patrimoine de FEUTRALBE aux valeurs comptables (0,75 pt)** : valeurs brutes et amortissements distingués (0,5) ; dettes et 4561 crédité de l'actif net entier (0,25). Ni les amortissements dérogatoires ni la subvention n'y figurent (voir 2.8).

| Compte | Débit | Crédit |
|---|---:|---:|
| 211 Terrains | 90 000 | |
| 2131 Bâtiments (atelier de feutrage) | 600 000 | |
| 2154 Matériels industriels (cardes, machines de foulage) | 1 400 000 | |
| 31 Matières premières et fournitures (laine, poils) | 220 000 | |
| 355 Produits finis (feutre) | 300 000 | |
| 411 Clients (dont LUMERCE : 85 000) | 520 000 | |
| 512 Banques | 420 000 | |
| 28131 Amortissements des bâtiments | | 300 000 |
| 28154 Amortissements des matériels industriels | | 800 000 |
| 164 Emprunts auprès des établissements de crédit | | 300 000 |
| 1687 Autres dettes (prêt consenti par LUMERCE) | | 150 000 |
| 401 Fournisseurs | | 190 000 |
| 43 Sécurité sociale et autres organismes sociaux (dettes sociales) | | 90 000 |
| 44 État et autres collectivités publiques (dettes fiscales, dont IS de la période 10 000) | | 70 000 |
| 4561 Associés – Comptes d'apport en société | | 1 650 000 |
| **Total** | **3 550 000** | **3 550 000** |

**b) LUMERCE : annulation des actions FEUTRALBE et boni (1,5 pt)**

**S3 — Titres annulés et boni réparti** : quote-part non rémunérée imputée sur 4561 et titres sortis (0,75) ; boni ventilé entre 768 et 1042 (0,75).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (20 % × 1 650 000) | 330 000 | |
| 261 Titres de participation (1 000 actions FEUTRALBE) | | 200 000 |
| 768 Autres produits financiers (boni : 20 % × 550 000) | | 110 000 |
| 1042 Primes de fusion (boni, part en capitaux propres) | | 20 000 |

Le compte 4561, débité de 1 320 000 € (S1) et de 330 000 € (S3), crédité de 1 650 000 € (S2), est soldé. Le PCG ne prévoyant aucun compte de boni, les comptes 768 et 1042 suivent la convention de l'annexe 2.4 [F01 § 5.2, convention de rédaction]. S3 traduit la détention préalable : les 20 % non rémunérés de l'actif net remplacent au bilan les titres FEUTRALBE, et l'écart est le boni [V art. 745-1 et 745-2, F01 § 5].

**c) FEUTRALBE : transmission du patrimoine, droits des associés et règlement (1 pt)**

L'apport étant évalué à la valeur comptable, FEUTRALBE acquiert sur LUMERCE une créance égale à son actif net comptable et ne constate aucun résultat d'apport.

**S4 — Sortie des actifs et des passifs (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – LUMERCE (créance née de l'apport) | 1 650 000 | |
| 28131 Amortissements des bâtiments | 300 000 | |
| 28154 Amortissements des matériels industriels | 800 000 | |
| 164 Emprunts auprès des établissements de crédit | 300 000 | |
| 1687 Autres dettes (prêt de LUMERCE) | 150 000 | |
| 401 Fournisseurs | 190 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 90 000 | |
| 44 État et autres collectivités publiques | 70 000 | |
| 211 Terrains | | 90 000 |
| 2131 Bâtiments | | 600 000 |
| 2154 Matériels industriels | | 1 400 000 |
| 31 Matières premières et fournitures | | 220 000 |
| 355 Produits finis | | 300 000 |
| 411 Clients | | 520 000 |
| 512 Banques | | 420 000 |
| **Total** | **3 550 000** | **3 550 000** |

**S5 — Droits des associés (0,25 pt)** : capitaux propres, subvention et dérogatoires compris, répartis selon les actions détenues (60 %, 20 %, 20 %).

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 500 000 | |
| 1061 Réserve légale | 50 000 | |
| 1068 Autres réserves | 930 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 31/03/2027) | 30 000 | |
| 131 Subventions d'investissement octroyées | 120 000 | |
| 145 Amortissements dérogatoires | 80 000 | |
| 139 Subventions d'investissement inscrites au compte de résultat | | 60 000 |
| 456 Associés – Opérations sur le capital (QUINCELLE, 60 %) | | 990 000 |
| 456 Associés – Opérations sur le capital (LUMERCE, 20 %) | | 330 000 |
| 456 Associés – Opérations sur le capital (M. TERVAIL, 20 %) | | 330 000 |
| **Total** | **1 710 000** | **1 710 000** |

**S6 — Règlement des droits et renonciation (0,25 pt).** La holding reçoit de LUMERCE 3 000 actions et 18 000 € (3 000 × 480 + 18 000 = 1 458 000 € en valeur réelle, 990 000 € en valeur comptable) ; M. TERVAIL 1 000 actions et 6 000 € ; le droit de LUMERCE, qui renonce à ses propres actions, s'éteint avec sa dette d'apport.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (QUINCELLE : 3 000 actions et 18 000 €) | 990 000 | |
| 456 Associés – Opérations sur le capital (M. TERVAIL : 1 000 actions et 6 000 €) | 330 000 | |
| 456 Associés – Opérations sur le capital (LUMERCE) | 330 000 | |
| 467 Divers comptes débiteurs et produits à recevoir – LUMERCE (créance née de l'apport) | | 1 650 000 |

Après S4 à S6, tous les comptes de FEUTRALBE sont soldés.

---

### 2.8 Écritures complémentaires chez LUMERCE (2 pts)

- *Reconstitution (0,75 pt : justification 0,25, écriture 0,5).* Les amortissements dérogatoires et la subvention, compris dans l'actif net apporté, ne sont pas repris par S2. Le régime de faveur oblige LUMERCE à reprendre les provisions dont l'imposition est différée, et le traité lui transfère l'imposition de la subvention (voir 2.6) : elle les reconstitue à son bilan par **prélèvement sur la prime de fusion** [V corrigé du sujet zéro, p. imprimée 217 ; F01 § 8 ; F02 § 6 ; convention de l'annexe 2.4]. La subvention est reconstituée pour son montant d'origine et ses quotes-parts déjà rapportées, ce qui permet de poursuivre la reprise de 4 000 € par an.

**S7 — Reconstitution des amortissements dérogatoires et de la subvention**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (80 000 + 60 000) | 140 000 | |
| 139 Subventions d'investissement inscrites au compte de résultat (déjà rapportées par FEUTRALBE) | 60 000 | |
| 131 Subventions d'investissement octroyées (atelier de feutrage) | | 120 000 |
| 145 Amortissements dérogatoires (cardes, machines de foulage) | | 80 000 |

- *Prime après reconstitution (0,25 pt).* Prime de fusion : 896 000 – 140 000 = **756 000 €** ; avec la part du boni portée au même compte, le compte 1042 présente un solde de 756 000 + 20 000 = **776 000 €**.
- *Prêt de LUMERCE (0,5 pt).* La dette de FEUTRALBE (150 000 €, compte 1687, reçue en S2) et la créance de LUMERCE (compte 2671) appartiennent désormais à la même société : la réunion des qualités de créancier et de débiteur **éteint l'obligation par confusion** [V C. civ. art. 1349, F01 § 8]. Aucun intérêt couru n'est à éliminer (annexe 2.2).

**S8 — Extinction du prêt**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1687 Autres dettes (prêt de LUMERCE à FEUTRALBE, reçu par l'apport) | 150 000 | |
| 2671 Créances rattachées à des participations – groupe (prêt à FEUTRALBE) | | 150 000 |

- *Créance commerciale (0,5 pt).* Même raisonnement pour les 85 000 € de feutre livré : la créance client de FEUTRALBE, reçue en S2, et la dette fournisseur de LUMERCE s'éteignent par confusion ; le résultat n'est pas touché.

**S9 — Extinction de la créance commerciale**

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de LUMERCE envers FEUTRALBE) | 85 000 | |
| 411 Clients (créance de FEUTRALBE sur LUMERCE, reçue par l'apport) | | 85 000 |

---

### 2.9 Note de synthèse pour M. QUINCELLE (2 pts)

**Capitaux propres de LUMERCE au 1er avril 2027 (0,75 pt)**

| Poste | 31/03/2027 | Effet de l'opération | 01/04/2027 |
|---|---:|---:|---:|
| Capital (14 000 actions de 100 € au lieu de 10 000) | 1 000 000 | + 400 000 | 1 400 000 |
| Primes de fusion (prime 756 000 et boni 20 000) | – | + 896 000 + 20 000 – 140 000 | 776 000 |
| Réserve légale | 100 000 | | 100 000 |
| Autres réserves | 1 450 000 | | 1 450 000 |
| Résultat de 2027 (premier trimestre, puis boni en produits financiers) | 60 000 | + 110 000 | 170 000 |
| Subvention d'investissement (120 000 – 60 000) | – | + 60 000 | 60 000 |
| Amortissements dérogatoires | – | + 80 000 | 80 000 |
| **Capitaux propres** | **2 610 000** | **+ 1 426 000** | **4 036 000** |

Rapprochement : 1 650 000 (actif net reçu) – 200 000 (titres annulés) – 24 000 (soulte) = 1 426 000 €. Barème : tableau (0,5), total et rapprochement (0,25).

**Actif, endettement et capital (0,5 pt)**
- *Actif* : les titres FEUTRALBE (200 000 €) et le prêt (150 000 €) disparaissent au profit des biens de FEUTRALBE : 990 000 € d'immobilisations nettes (immobilisations corporelles portées à 2 890 000 €), 520 000 € de stocks (1 420 000 €), 435 000 € de créances après confusion (1 185 000 €), 396 000 € de trésorerie nette de la soulte (796 000 €) ; total du bilan : 6 291 000 € au lieu de 4 300 000 €.
- *Endettement* : les emprunts bancaires passent de 1 000 000 € à **1 300 000 €** (emprunt de FEUTRALBE repris), mais rapportés aux capitaux propres ils baissent de 0,38 à **0,32** ; la dette de FEUTRALBE envers LUMERCE est éteinte.
- *Capital* : holding 78,57 %, cadres 14,29 %, M. TERVAIL 7,14 % ; la holding garde le contrôle (barème : actif et endettement 0,25, capital 0,25).

**Enjeux pour les parties prenantes (0,5 pt)**
- *M. TERVAIL* : il échange 20 % d'une société de feutre contre 7,14 % d'une société plus grande, qui réunit le fabricant et son principal client, et 6 000 € d'espèces ; la valeur de ses droits est intacte (486 000 €) ; il devient minoritaire d'une société contrôlée par la holding et seule la soulte est imposée en 2027.
- *Cadres de LUMERCE* : leur pourcentage baisse (20 % → 14,29 %) mais pas la valeur de leurs actions (480 €) ; ils détiennent désormais une part d'une société intégrée, dont l'approvisionnement en feutre est assuré.
- *Créanciers de FEUTRALBE* : la banque, les fournisseurs, les salariés et l'administration ont désormais LUMERCE pour débitrice, avec 4 036 000 € de capitaux propres au lieu de 1 650 000 € ; les créanciers de LUMERCE voient s'ajouter l'emprunt de 300 000 € mais aussi les actifs de FEUTRALBE.

**Lecture du résultat de 2027 (0,25 pt)** : le boni gonfle le résultat de 110 000 €, sans encaissement, sans impôt (déduction extra-comptable) et sans lendemain ; avec le dividende de 20 000 € reçu en mars, FEUTRALBE procure 130 000 € de produits financiers en 2027. Ces montants sont à neutraliser pour juger la performance de l'activité et fixer les prochains dividendes ; les 20 000 € de boni portés en capitaux propres, eux, n'ont jamais transité par le résultat.

---

### Réponses tolérées
- **2.1** : comparaison avec le rachat limitée au financement et à la survie de FEUTRALBE comme filiale : 0,5 pt sur 0,75.
- **2.2** : sens non étudié, si le candidat énonce que la valeur comptable s'impose sous contrôle commun dans les deux sens.
- **2.3 a** : parité exacte donnée en décimal (1,0125), si la parité retenue et les 4 000 actions sont exactes.
- **2.4** : prime de 920 000 € avant soulte, si la soulte est ensuite prélevée de façon cohérente sur la prime (prime nette de 896 000 €).
- **2.4 et 2.8** : provisions réglementées et subvention reprises directement dans l'écriture de réception des apports, avec un actif net apporté diminué d'autant (1 510 000 €), si le candidat en tire des conséquences cohérentes (quote-part rémunérée 1 208 000 €, prime 784 000 €, quote-part non rémunérée 302 000 €, boni 102 000 € tout entier en résultat financier) : méthode tolérée, non de référence [F01 § 8] ; l'item « actif net apporté » n'est alors pas accordé.
- **2.5** : résultats non distribués obtenus seulement par la variation des capitaux propres (1 650 000 – 1 100 000), sans explication sur la subvention et les dérogatoires : item « autre voie » accordé pour moitié.
- **2.7** : S1 et S3 réunies (4561 débité de 1 650 000 €) ; ordre S2, S1, S3 ; dettes fiscales et sociales réparties entre d'autres comptes des classes 42 à 44 ; terrain en 2111 ; produits finis en 35.
- **2.7 b** : tout compte de la classe 76 pour la part du boni en résultat.
- **2.7 c** : autres comptes de tiers cohérents pour la créance sur LUMERCE et les droits des associés ; S5 et S6 réunies.
- **2.8** : subvention reconstituée pour son seul montant net (1042 / 131 pour 60 000 €), si la reprise annuelle de 4 000 € est mentionnée ; prêt inscrit chez LUMERCE en 2674 ou 2748 et chez FEUTRALBE en 168 ou 171, si les deux comptes se répondent.
- **2.9** : toute présentation exacte et cohérente.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : calculée sur la valeur réelle des actions échangées (1 944 000 – 400 000 – 24 000 = 1 520 000 €), sur l'actif net entier (1 650 000 – 400 000 – 24 000 = 1 226 000 €) ou sans déduire la soulte (920 000 €).
- `JUR-R03` Reconstitution des amortissements dérogatoires et de la subvention oubliée : prime laissée à 896 000 € dans la note de synthèse.
- `JUR-R05` Adaptation insuffisante : 5 000 actions émises, comme si LUMERCE recevait ses propres actions ; boni porté en bloc en résultat ou en capitaux propres ; dividende de mars 2027 retranché une seconde fois de l'actif net (1 550 000 €).
- `JUR-F07` Annexes mal lues : plafond de la soulte calculé sur la valeur réelle des actions remises ; dividendes retranchés de la variation des réserves, dont ils sont déjà sortis (20 % × 125 000 = 25 000 € en résultat) ; résultats comptés depuis 2018 ; dividende de 20 000 € reçu par LUMERCE oublié dans l'analyse.
- `JUR-F04` Écritures S2 et S4 non équilibrées (subvention ou dérogatoires inscrits dans la réception des apports en plus de l'actif net).
- `JUR-F06` Hypothèses tues (comptes du boni, sort du dividende de mars 2027).
- Propres au cas : valeur réelle retenue parce que M. TERVAIL est un associé extérieur au groupe ; opération jugée sous contrôle distinct à cause des 20 % de LUMERCE ; fusion confondue avec un rachat de titres ; équité appréciée sur le pourcentage de capital des cadres et non sur la valeur de leurs actions ; boni imposé malgré le régime de faveur ; subvention imposée chez FEUTRALBE alors que le traité exerce l'option ; prêt et créance réciproques maintenus au bilan de LUMERCE.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 ; L. 236-3, I et II ; PCG art. 710-1, 710-2, 720-1, 740-1 | Définition et effets de la fusion ; titres détenus par l'absorbante non échangés, autres cas d'exclusion de l'échange inapplicables ; champ du titre VII ; parité indépendante de l'évaluation des apports | [V] L. 236-1 et L. 236-3 relus le 21/12/2026 ; PCG p. 81-82 | F01 § 1, § 4 et § 5.1 |
| PCG art. 741-1, 741-2, 742-1, 743-1, 743-3, 744-2 ; BOI-IS-FUS-10-20-40-20 § 170-180 | Contrôle commun de deux filiales d'une même mère, sens, valeur comptable, exception de l'actif net insuffisant, reprise des valeurs brutes et des amortissements | [V] p. 82-85 ; recueil ANC 2026 p. 390-396 | F01 § 2, § 3.2 et § 4 |
| C. com. L. 236-1, al. 3 ; corrigé du sujet zéro | Soulte limitée à 10 % du nominal des actions attribuées ; égalité des valeurs échangées ; équité pour les minoritaires des deux sociétés | [V] relu le 21/12/2026 ; p. imprimée 214 | F01 § 4 |
| PCG art. 214-8, 313-1 | Provisions réglementées classées en capitaux propres, comprises dans l'actif net apporté | [V] p. 24 et 32 | F01 § 8 |
| PCG art. 745-1, 745-2 | Quote-part non rémunérée ; boni en résultat financier à hauteur des résultats accumulés non distribués, surplus en capitaux propres ; dividende distribué juste avant la fusion | [V] p. 86 ; recueil ANC 2026 p. 397 | F01 § 5.1 et § 5.2 |
| Comptes 768 et 1042 pour le boni | Aucun compte dédié dans le PCG 2026 : convention de rédaction | [V] absence de compte ; choix = convention | F01 § 5.2 |
| Corrigé du sujet zéro ; BOI-IS-FUS-30-20 § 10 ; BOI-IS-FUS-10-20-40-10 § 180 | Reconstitution des provisions réglementées et de la subvention par prélèvement sur la prime de fusion | [V] p. imprimée 217 | F01 § 8 ; F02 § 2 et § 6 |
| C. civ. art. 1349 | Extinction par confusion des créances et dettes réciproques | [V] | F01 § 8 |
| CGI art. 210-0 A, I, 1° a et 3°, III ; art. 210 A-1, A-2, A-3 | Définition fiscale de la fusion et limite de la soulte, renonciation, motifs économiques ; plus-values non imposées, engagements de l'absorbante | [V] | F02 § 1, § 2 et § 4 |
| BOI-IS-FUS-10-20-30 § 210, 330, 360 et 380 | Imposition du résultat de la dernière période ; option pour le transfert de l'imposition de la subvention | [V] | F02 § 2 |
| CGI art. 210 A-1, al. 2 ; BOI-IS-FUS-10-50-20 § 1 | Boni non imposé sous le régime de faveur, déduction extra-comptable de la part en résultat | [V] | F02 § 2 bis |
| CGI art. 150-0 B, al. 1 et 3 | Échange de titres lors d'une fusion non imposé l'année de l'échange ; soulte limitée à 10 % du nominal des titres reçus, plus-value imposée à concurrence de la soulte | [V] | F02 § 2 quater |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Commissaire aux comptes d'un GIE : critère de cent salariés à la clôture, durée, cessation | `3.1.b` Nomination et cessation | 2 |
| 3.2 Trois interventions du cabinet : certification, expertise comptable, vérification contractuelle | `3.1.a` Cadres d'exercice professionnel | 2 |
| 3.3 Paie et calcul d'indicateurs proposés au cabinet ; missions auprès de deux membres | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Sélection des bulletins de paie | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile et prescription ; action d'un membre | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif de la certification d'un GIE au résultat nul ; clés de refacturation | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Informations auprès du prestataire de paie ; limites | `3.2.b` Moyens d'action du CAC | 2 |
| 3.8 Cycle du personnel : risques, assertions, composantes du risque d'audit | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures, procédure analytique, congés payés des saisonniers et refacturation | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Certification avec réserve pour limitation | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Architecture des ESRS ; sélection d'exigences et base de préparation | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Périmètre du personnel de l'entreprise ; chaîne de valeur | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectif, assurance limitée, acceptation ; distinction avec la certification légale | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur les informations relatives au personnel ; recalculs | `3.4.b` Démarche | 2,5 |
| 3.15 Avis de non-conformité ; comparaison avec l'opinion sur les comptes | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Le commissaire aux comptes d'un GIE et l'effectif de cent salariés (2 pts)

**La règle (0,75 pt)**
- En principe, le contrôle des comptes d'un GIE est exercé dans les conditions prévues par le **contrat constitutif** ; c'est ce que faisait ROSAVERT jusqu'en 2022 (contrôle confié à un membre de l'assemblée) [V L. 251-12 al. 1].
- Mais dans les groupements qui comptent **cent salariés ou plus à la clôture d'un exercice**, le contrôle des comptes doit être exercé par un ou plusieurs **commissaires aux comptes** inscrits sur la liste de la H2A, **nommés par l'assemblée** pour **six exercices** ; les règles des commissaires aux comptes des SA (incompatibilités, pouvoirs, fonctions, obligations, responsabilité, récusation, révocation, rémunération) leur sont applicables, sous réserve des règles propres aux GIE [V L. 251-12 al. 3].
- Le critère est l'**effectif présent à la date de clôture**, apprécié exercice par exercice ; ni l'effectif moyen ni l'effectif à une autre date de l'année n'entrent dans le texte [V lecture de L. 251-12 al. 3 ; application : S, F09 § 16].

**Application à ROSAVERT (0,5 pt)** : l'effectif atteint **104 salariés au 31/12/2022** (jamais cent aux clôtures précédentes) : à partir de cette clôture, le GIE devait avoir un commissaire aux comptes. L'assemblée des membres du 15/06/2023 a nommé le cabinet pour six exercices, **2023 à 2028** ; ses fonctions expirent à l'issue de l'assemblée qui statue sur les comptes de 2028 [V L. 251-12 al. 3 ; L. 821-44 al. 1 par renvoi]. Le cabinet étant une société à cinq associés, aucun suppléant n'était requis [V L. 821-40 I al. 3 par renvoi ; S].

**Réponse à M. GOURVENEC (0,75 pt)**
- Son raisonnement repose sur un **mauvais critère** : l'effectif moyen (68,1 en 2025, 69,3 en 2026) et l'effectif de mi-année (41) sont sans portée. Aux clôtures, l'effectif est de 104, 111, 108, **103** et **118** : le seuil a été atteint à chaque clôture depuis 2022. La nomination était donc obligatoire, et elle l'est toujours.
- Une baisse de l'effectif en cours de mandat **ne met pas fin au mandat** : le GIE ne cesse d'être assujetti à l'obligation que s'il compte **moins de cent salariés pendant les deux exercices qui précèdent l'expiration du mandat** [V R. 251-1 al. 1]. Lu avec L. 251-12, ce critère s'apprécie aux clôtures de **2027 et de 2028** [S, F09 § 16]. Même alors, le mandat va à son terme : le GIE ne serait simplement plus tenu, en 2029, de nommer un commissaire aux comptes et reviendrait au contrôle prévu par son contrat constitutif.
- Les membres ne peuvent pas mettre fin au mandat avant terme : la « révocation » visée par L. 251-12 renvoie au relèvement par décision de justice, pour faute ou empêchement [V L. 821-50 ; S, F09 § 3.7].

**Réponses tolérées**
- Une lecture de R. 251-1 qui retient l'effectif « pendant » chacun des deux derniers exercices (à toute date de l'exercice), si elle conclut que le mandat se poursuit jusqu'en 2028 : points complets.
- Une réponse qui ne traite pas du suppléant : pas de pénalité.

**Erreurs fréquentes**
- Appliquer les seuils de désignation des sociétés commerciales (total du bilan, chiffre d'affaires, 50 salariés en moyenne) à un GIE (`JUR-R05`).
- Admettre que le mandat cesse à la première clôture sous cent salariés, ou dès que l'effectif moyen est inférieur à cent (`JUR-A05`).
- Écrire que l'assemblée peut révoquer le commissaire aux comptes (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 251-12 al. 1 et 3 ; R. 251-1 al. 1 | Commissaire aux comptes d'un GIE ; cessation de l'obligation | [V] (relus le 21/12/2026) ; appréciation à la clôture : [S] | F09 § 16, § 44 |
| C. com. L. 821-40 I, L. 821-44, L. 821-50 | Désignation ; durée ; relèvement | [V] ; application au GIE par renvoi : [S] | F09 § 3.4, § 3.5, § 3.7 |

### 3.2 Les trois interventions du cabinet (2 pts)

**Cadre de chaque intervention (1,25 pt)**

| | Certification des comptes du GIE | Expertise comptable de deux SARL membres | Vérification du rapport de durabilité du GIE |
|---|---|---|---|
| Nature et fondement | **Mission légale** imposée par L. 251-12 ; certifier que les comptes sont réguliers, sincères et donnent une image fidèle [V L. 251-12 al. 3, L. 821-53] | **Missions contractuelles** : tenir la comptabilité, établir les comptes [V ord. n° 45-2138 art. 2] ; contrat écrit (lettre de mission) [V décret n° 2012-432 art. 151] | **Prestation** du commissaire aux comptes (service qui ne relève pas d'une mission légale) [V L. 821-2 IV, L. 821-3] ; lettre de mission obligatoire [V R. 821-195] ; ce n'est **pas** la certification légale des informations en matière de durabilité, réservée aux entités tenues de publier [V L. 232-6-3 III, L. 821-54 II ; F13 § 11] |
| Qui peut intervenir | Commissaire aux comptes inscrit sur la liste de la H2A (I de L. 821-13) [V] | Membre de l'ordre inscrit au tableau [V ord. art. 3 I] | Aucune inscription n'est imposée pour une vérification volontaire ; confiée ici à un commissaire aux comptes inscrit sur les deux listes, elle relève de sa profession [S, F09 § 32] |
| Instances | **H2A** (inscription, normes, contrôles, sanctions), CNCC et compagnie régionale [V L. 820-1, L. 821-12] | Conseil national et conseils régionaux de l'**ordre** [V ord. art. 1, 28, 33] | Celles du commissaire aux comptes : le code de déontologie s'applique quelle que soit la nature des missions ou des prestations [V code de déontologie art. 1er II 1°] |
| Normes | **NEP** homologuées ; code de déontologie [V L. 820-1 I, L. 821-36] | Règles professionnelles de l'ordre ; décret n° 2012-432 [V art. 151 ; contenu des normes de l'ordre : S] | Lettre de mission ; LD 2026 de la H2A appliquées **par analogie** [S, F13 § 11] |

Le cabinet, inscrit à la fois sur la liste des commissaires aux comptes et au tableau de l'ordre, doit remplir les deux séries de conditions de détention des droits de vote et de direction [V L. 821-16 ; ord. art. 7 ; cumul : S, F09 § 17].

**Conséquences de l'exercice des trois interventions (0,75 pt)**
- **Trois contrats ou mandats distincts** : lettres de mission séparées, dossiers séparés, rapports distincts ; la vérification volontaire prend fin selon sa lettre de mission, sans effet sur le mandat légal [S, F09 § 32].
- **Indépendance** : le commissaire aux comptes doit l'être en réalité et en apparence pour toutes ses missions et prestations ; il ne peut accepter aucune intervention qui le conduirait à se prononcer sur ses propres travaux (question 3.3) [V code de déontologie art. 5 I-II].
- **Secret** : ce que le cabinet apprend comme commissaire aux comptes du GIE ne peut être communiqué aux SARL qu'il assiste comme expert-comptable, au-delà de ce que le GIE leur communique lui-même [S, F10 § 7].
- **Responsabilités** : chaque intervention engage la responsabilité civile du cabinet, y compris la prestation volontaire [V L. 821-37 al. 1-2 ; ord. art. 12 ; F09 § 32].

**Réponses tolérées**
- Une présentation en texte plutôt qu'en tableau, si les quatre éléments sont traités pour chaque intervention : points complets.

**Erreurs fréquentes**
- Présenter la vérification du rapport de durabilité comme une certification légale, avec ses quatre axes et un mandat de six exercices (`JUR-A01`).
- Confondre l'indépendance du commissaire aux comptes et celle de l'expert-comptable (`JUR-A03`).
- Décrire les formalités d'inscription (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 251-12, L. 820-1, L. 821-2 IV, L. 821-3, L. 821-12, L. 821-13, L. 821-16, L. 821-36, L. 821-37, L. 821-53, L. 821-54 II, L. 232-6-3 III ; R. 821-195 | Mission légale ; prestation ; inscription ; instances ; responsabilité | [V] | F09 § 1, § 3, § 17, § 32 |
| Ord. n° 45-2138 art. 1, 2, 3, 7, 12 ; décret n° 2012-432 art. 151 | Expert-comptable | [V] | F09 § 2 |
| Code de déontologie art. 1er II 1°, art. 5 | Champ du code ; indépendance | [V] | F10 § 2.1 |

### 3.3 La paie, les indicateurs et les missions auprès de deux membres (1,5 pt)

**La proposition de Mme VAUBRIAC (1 pt)**
- ROSAVERT n'est pas une entité d'intérêt public : la liste fermée des services interdits (qui comprend la paie) ne s'applique qu'aux entités d'intérêt public [V L. 821-28 II ; règl. (UE) n° 537/2014 art. 5 ; F10 § 5, § 16]. Hors entité d'intérêt public, le commissaire aux comptes ne peut accepter ou poursuivre la certification lorsqu'il existe un **risque d'autorévision** et que des mesures de sauvegarde appropriées ne peuvent être mises en œuvre [V L. 821-28 IV].
- Établir les bulletins et les déclarations sociales, c'est produire les **charges de personnel** (3 245 480 € sur 5 000 000 € de charges en 2026) et les **dettes sociales** que le cabinet certifiera à partir de 2027 : il se prononcerait sur des éléments résultant de prestations fournies par la société à laquelle il appartient [V code de déontologie art. 5 II, art. 19 I 2°]. Une autre équipe ou un autre associé du même cabinet ne supprime pas le risque, puisque la prestation serait fournie par le cabinet lui-même : **aucune sauvegarde possible** [S, F10 § 21, § 35].
- Calculer les effectifs et les heures de formation publiés reviendrait aussi à **établir les informations** que le cabinet vérifie : même autorévision pour la vérification du rapport de durabilité [V code de déontologie art. 5 II ; S, F13 § 16].
- **Réponse** : refus écrit et motivé des deux propositions ; le GIE confie la paie à un autre prestataire ou à son personnel, et établit lui-même ses indicateurs ; le cabinet examinera la nouvelle organisation dans le cadre de son audit. Il documente son analyse [V code de déontologie art. 19 I 4° ; A. 821-55 § 41-43]. S'il acceptait, il devrait mettre fin à sa mission de certification [V code de déontologie art. 5 III].

**Les missions auprès d'ARQUEBRUN et de LUZERNAY (0,5 pt)**
- Ces SARL sont des **entités distinctes** du GIE : aucune ne contrôle le GIE ni n'est contrôlée par lui ; les règles propres aux entités qui contrôlent l'entité certifiée ou qu'elle contrôle ne s'appliquent pas [V code de déontologie art. 22 I ; L. 821-61 al. 1 ; application : S]. Le cabinet n'établit pas les comptes du GIE : pas d'autorévision sur les comptes qu'il certifie.
- Ces missions créent toutefois des **liens professionnels indirects** avec deux membres, dont les comptes enregistrent les refacturations du GIE ; le cabinet doit identifier le risque de **conflit d'intérêts**, notamment en cas de différend sur les clés entre l'un de ces membres et le GIE [V code de déontologie art. 5 II, art. 19 I 2°]. Sauvegardes en place : associée et équipe distinctes, aucun échange d'informations entre les équipes, honoraires faibles (0,4 % du chiffre d'affaires, pas de dépendance financière) [S, par analogie avec le code de déontologie art. 36]. Analyse documentée ; à reprendre si un de ces membres contestait les clés comme ÉPIVANNE.

**Réponses tolérées**
- Une réponse qui qualifie la paie de service « interdit » en invoquant la liste des entités d'intérêt public, si elle conclut au refus par l'autorévision : 0,75 pt sur 1.

**Erreurs fréquentes**
- Admettre la paie moyennant une équipe séparée (`JUR-A05`).
- Confondre l'indépendance du commissaire aux comptes et celle de l'expert-comptable, qui peut établir la paie de ses clients (`JUR-A03`).
- Conclure à l'incompatibilité des missions d'expertise comptable auprès des membres, sans analyse (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-28 II et IV ; règl. (UE) n° 537/2014 art. 5 | Services interdits aux entités d'intérêt public ; autorévision hors entité d'intérêt public | [V] (L. 821-28 relu le 21/12/2026) | F10 § 5, § 16, § 21 |
| Code de déontologie art. 5, 19, 22, 36 ; A. 821-55 § 41-43 | Indépendance ; identification des risques ; documentation | [V] (`DSC-578/annexe81.txt`, relu le 21/12/2026) ; absence de sauvegarde et liens avec les membres : [S] | F10 § 12, § 13, § 21, § 36 |

### 3.4 La sélection des bulletins de paie (1,5 pt)

**Appréciation de la proposition (0,75 pt)**
- La **population** est l'ensemble des éléments sur lesquels le cabinet veut conclure [V NEP sélection § 03] : les **832 bulletins** de 2026, puisqu'il doit conclure sur toutes les rémunérations. En se limitant aux permanents, M. CARVERAN écarte **340 bulletins** de saisonniers (40,9 %), ceux qui comportent les heures supplémentaires, les indemnités de congés payés, c'est-à-dire les éléments les plus risqués (question 3.8).
- Ce n'est pas un **sondage** : un sondage donne à **tous** les éléments de la population une chance d'être sélectionnés [V § 07] ; les saisonniers n'en ont aucune, et le choix est guidé par la commodité (dossiers complets). Les résultats ne permettraient pas de conclure sur l'ensemble des bulletins [V § 09].
- La taille (« une vingtaine ») n'est justifiée ni par le risque ni par les seuils ; la méthode relève du jugement professionnel, selon les caractéristiques de la population [V § 04].

**Sélection adaptée (0,5 pt)**
- **Éléments spécifiques** [V § 06] : bulletins inhabituels par leur importance ou leur nature : bulletins de l'encadrement, bulletins de novembre et décembre des saisonniers qui ont effectué le plus d'heures supplémentaires (notamment à Guignes), derniers bulletins de mars (indemnité de congés payés), bulletins des entrées et sorties.
- **Sondage** sur le reste de la population, en distinguant les permanents (opérations répétitives, risque faible) et les saisonniers (risque élevé, échantillon plus large), avec une technique statistique ou non [V § 07 ; stratification et tailles : S].
- Ces tests de détail complètent les procédures globales (rapprochement des déclarations sociales, procédure analytique, question 3.9).

**Exploitation des anomalies (0,25 pt)** : le cabinet apprécie leur **nature** et leur **cause** ; une anomalie **représentative** (taux d'heures supplémentaires mal paramétré, par exemple) est projetée sur toute la population et conduit à étendre les travaux ; une anomalie **ponctuelle** est traitée isolément [V § 09]. Il réexamine son évaluation du risque et tire les conséquences des anomalies selon les normes relatives au seuil de signification et à l'évaluation des anomalies [V § 08] : « faire corriger » l'erreur trouvée ne suffit pas.

**Réponses tolérées**
- Toute stratification cohérente (par plateforme, par mois, par montant) : points complets.

**Erreurs fréquentes**
- Confondre sélection d'éléments spécifiques et sondage (`JUR-A01`).
- Exiger le contrôle des 832 bulletins (`JUR-A05`).
- Citer un numéro de norme au lieu d'en appliquer le contenu (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| A. 821-78 (NEP sélection) § 03 à 09 | Population ; méthodes ; sondage ; anomalies | [V] (relu le 21/12/2026) ; stratification : [S] | F11 § 21 |

### 3.5 La responsabilité civile et l'action de la SARL ÉPIVANNE (1,5 pt)

**Conditions et prescription (0,75 pt)**
- Les règles de responsabilité des commissaires aux comptes des SA s'appliquent au commissaire aux comptes d'un GIE [V L. 251-12 al. 3]. Il est responsable, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de sa profession [V L. 821-37 al. 1]. L'action suppose une **faute**, un **préjudice** et un **lien de causalité** ; le commissaire aux comptes est tenu d'une obligation de moyens et n'est pas garant de l'absence de toute anomalie [S, F09 § 7.1].
- **Prescription** : les actions en responsabilité contre les commissaires aux comptes se prescrivent dans les conditions de L. 225-254 [V L. 821-38], soit **trois ans à compter du fait dommageable** ou, **s'il a été dissimulé, de sa révélation** (dix ans si le fait est qualifié crime) [V L. 225-254 al. 1].

**Appréciation (0,75 pt)**
- **Délai** : le fait dommageable reproché est la certification des comptes de 2023, dont le rapport est daté du **10/04/2024** (au plus tard, sa présentation à l'assemblée du 16/05/2024) [S, point de départ]. L'action se prescrit donc le **10/04/2027** (au plus tard le 16/05/2027). Une assignation à l'automne 2027 serait **prescrite**. La découverte de juin 2026 ne déplace pas le point de départ : le report à la révélation suppose un fait **dissimulé**, et rien n'indique que le cabinet ait dissimulé quoi que ce soit [V L. 225-254 ; application : S].
- **Fond** : la faute n'est pas établie. L'erreur vient du tableur de l'administratrice ; elle ne modifie ni le total des charges ni celui des produits, seulement leur répartition entre les membres, pour 26 000 €, sous le seuil de signification de 45 000 € ; le cabinet a rapproché les clés de la décision de l'assemblée et ne garantit pas leur calcul (question 3.6). Le **préjudice** n'est pas définitif : le contrat constitutif prévoit la régularisation entre les membres ; le lien de causalité avec une éventuelle faute du cabinet fait défaut.
- Conseil : ÉPIVANNE doit demander à l'assemblée la **régularisation** des 26 000 € par le GIE ; le cabinet, tenu au secret, ne discute pas du fond avec elle et vérifiera le traitement de cette régularisation dans les comptes.

**Réponses tolérées**
- Un point de départ fixé à la date de l'assemblée qui approuve les comptes : points complets (la conclusion est la même).
- Une réponse qui admet une faute de négligence (clés non recalculées), si elle conclut à la prescription et discute le préjudice : points complets.

**Erreurs fréquentes**
- Appliquer la prescription de droit commun de cinq ans à compter de la découverte (`JUR-A01`).
- Affirmer que le commissaire aux comptes garantit chaque refacturation (`JUR-A05`).
- Décrire la procédure judiciaire (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 251-12 al. 3, L. 821-37, L. 821-38, L. 225-254 al. 1 | Responsabilité ; prescription | [V] (relus le 21/12/2026) ; conditions et point de départ : [S] | F09 § 7.1, § 44 |

### 3.6 L'objectif de la certification d'un GIE au résultat nul (1,5 pt)

**Objectif, assurance et limites (0,75 pt)** : le commissaire aux comptes certifie, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine [V L. 821-53 al. 1] ; il formule une **opinion** à l'issue d'un audit qui procure une **assurance raisonnable**, élevée mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives ; limites : sondages, limites des procédures de l'entité, éléments qui conduisent davantage à des présomptions qu'à des certitudes [V NEP principes § 01, § 08-09]. La mission s'exerce sans immixtion dans la gestion et ne garantit ni la viabilité ni la qualité de la gestion [V L. 821-54 I, L. 821-55].

**Réponse à M. GOURVENEC (0,5 pt)** : un résultat nul ne rend pas l'audit inutile. Les comptes portent sur **5 000 000 €** de charges et de produits, qui sont **refacturés aux membres** et entrent dans leurs propres comptes ; ils présentent des dettes (dettes sociales), des créances sur les membres et une trésorerie. Une anomalie sur les charges (les congés payés de la question 3.9) fausse les produits, les créances sur les membres et les charges de chacun d'eux, même si le résultat reste nul. Le seuil retenu (50 000 €, soit 1 % des produits) ne dépend d'ailleurs pas du résultat [S, application ; norme relative au seuil de signification : F11 § 4.2].

**Réponse à Mme DORMIEUX (0,25 pt)** : fixer et calculer les clés relève de l'administratrice et de l'assemblée, c'est-à-dire de la gestion. Le cabinet vérifie que les refacturations sont comptabilisées et conformes aux clés approuvées, dans la mesure où une anomalie serait significative pour les comptes pris dans leur ensemble ; il ne garantit ni l'exactitude de chaque répartition ni l'équité des clés [V L. 821-54 I, L. 821-55 ; S].

**Réponses tolérées**
- Une réponse qui mentionne l'intérêt des banques et des salariés pour les comptes du GIE, en plus de celui des membres : pas de point supplémentaire, pas de pénalité.

**Erreurs fréquentes**
- Parler d'assurance « absolue » ou de garantie (`JUR-A01`).
- Juger l'audit inutile faute de bénéfice (`JUR-R05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55 | Objectif ; non-immixtion ; gestion | [V] (relus le 21/12/2026) | F09 § 6, F11 § 1.1 |
| NEP principes § 01, 08-09 | Opinion ; assurance raisonnable ; limites | [V] | F11 § 1.1 |

### 3.7 Les informations auprès du prestataire de paie (2 pts)

**Moyens d'action et limites (0,75 pt)**
- **Auprès du GIE** : à toute époque, toutes vérifications et contrôles ; communication **sur place** de toutes les pièces utiles (contrats, livres, documents comptables, registres) [V L. 821-60]. Le GIE doit fournir les relevés qu'il détient et obtenir ceux que son contrat lui permet d'exiger.
- **Auprès des tiers** : le commissaire aux comptes peut recueillir **toutes informations utiles** auprès des tiers qui ont accompli des opérations **pour le compte** de l'entité ; ce droit ne s'étend pas à la communication des **pièces, contrats et documents** qu'ils détiennent, sauf autorisation par une **décision de justice** [V L. 821-61 al. 2]. Le **secret professionnel** ne peut lui être opposé, sauf par les auxiliaires de justice [V L. 821-61 al. 3].
- Le prestataire n'est ni une entité qui contrôle le GIE ni une entité qu'il contrôle : les investigations de L. 821-60 ne peuvent pas être menées chez lui [V L. 821-61 al. 1].

**Appréciation de la réponse du 18/01/2027 (0,5 pt)**
- Le prestataire, qui établit la paie et conserve les relevés pour le compte du GIE, est un **tiers** au sens de L. 821-61. Il **doit répondre aux questions** du cabinet sur ses traitements : une clause de confidentialité, qui n'est même pas un secret professionnel, et un litige commercial ne justifient pas son refus [V L. 821-61 al. 2-3 ; application : S].
- Il peut en revanche refuser de **remettre lui-même** les relevés au cabinet, faute de décision de justice.

**Obtenir les éléments, et à défaut (0,75 pt)**
- Le cabinet demande au **GIE** d'obtenir et de lui communiquer les relevés : c'est ce qui a été fait pour Mormant, dont les relevés concordent, et tenté pour Guignes (demande écrite de l'administratrice, refusée par le prestataire). Il recherche des **procédures alternatives** : plannings (aucun), volumes expédiés (suivis par mois et par site, sans lien avec les heures par salarié), entretiens avec des saisonniers (confirment l'existence d'heures supplémentaires, pas leur nombre) : aucune ne permet de vérifier les 64 000 € [S, F11 § 30.2, § 40].
- Si les relevés restent inaccessibles à la date du rapport, le cabinet ne peut pas mettre en œuvre une procédure qu'il estime nécessaire : c'est une **limitation** de ses travaux, dont il tire les conséquences dans son opinion (question 3.10). Il en informe l'administratrice [V L. 821-63 I ; NEP rapport § 06].

**Réponses tolérées**
- Une réponse qui évoque une autorisation judiciaire demandée par le cabinet ou le GIE, sans en décrire la procédure : points complets.

**Erreurs fréquentes**
- Écrire que le cabinet peut exiger toutes les pièces du prestataire comme celles du GIE (`JUR-A01`).
- Admettre la clause de confidentialité comme un secret opposable (`JUR-A05`).
- Oublier la conséquence sur l'opinion (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61 al. 1-3, L. 821-63 I | Investigations ; tiers ; secret ; communication | [V] (L. 821-60 et L. 821-61 relus le 21/12/2026) ; application au prestataire : [S] | F11 § 2, § 23.2, § 40 |

### 3.8 Les risques du cycle du personnel (2 pts)

**Principaux risques d'anomalies significatives (1 pt)**

| Risque | Facteurs dans le cas | Assertions |
|---|---|---|
| Dettes de congés payés des saisonniers omises | État des congés à payer du prestataire qui n'inclut plus les contrats à durée déterminée depuis septembre 2026 ; contrats en cours au 31/12/2026 | Exhaustivité (charges et dettes), séparation des exercices |
| Heures supplémentaires fictives ou surévaluées | Heures saisies par les chefs de plateforme ; relevés conservés par le prestataire ; 84 300 € concentrés sur deux mois ; aucun rapprochement par l'administratrice | Réalité, mesure |
| Salariés fictifs ou mal payés | 77 saisonniers recrutés localement ; fichier des virements validé sans rapprochement avec les contrats | Réalité, mesure |
| Rémunérations mal calculées | Revalorisation des permanents au 01/01/2026 ; indemnité de congés payés versée en fin de contrat ; changement de version du logiciel | Mesure |
| Refacturations aux membres erronées | Toute charge omise ou surévaluée se répercute sur les produits et sur les créances sur les membres ; clés appliquées par activité | Exhaustivité et mesure des produits ; évaluation des créances |
| Éléments probants inaccessibles | Prestataire en litige, dont le contrat prend fin le 31/03/2027 | Toutes assertions sur les heures supplémentaires |

**Composantes du risque d'audit (1 pt)**
- **Risque inhérent** : **élevé** sur l'exhaustivité des dettes sociales et sur la réalité et la mesure des heures supplémentaires (saisonnalité, rémunérations des saisonniers égales à 36,1 % des rémunérations attendues, changement de logiciel, litige avec le prestataire) ; plus faible sur les salaires des permanents (opérations répétitives) [V NEP risques § 02 ; application : S].
- **Risque lié au contrôle** : **élevé**. L'administratrice valide les virements sans les rapprocher des contrats ni des relevés ; aucune vérification de l'état des congés à payer ; les heures dépendent du seul chef de plateforme. Le cabinet ne s'appuiera pas sur ces procédures de l'entité : le risque d'anomalies significatives au niveau des assertions correspond au risque inhérent [V NEP risques § 02, § 41].
- **Risque de non-détection** : il doit être **faible** pour ramener le risque d'audit à un niveau acceptable ; le cabinet met en œuvre des procédures de substance étendues (rapprochements, procédure analytique, tests de détail sur les heures et les dettes) [V NEP principes § 10-13].

**Réponses tolérées**
- La séparation des exercices retenue pour les heures supplémentaires de décembre, si elle est justifiée : acceptée.

**Erreurs fréquentes**
- Confondre risque inhérent et risque lié au contrôle (`JUR-A01`).
- Citer les assertions sans les relier aux faits du cas (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 37-41 ; NEP éléments probants § 9 | Composantes du risque ; assertions | [V] | F11 § 4.1, § 4.3 |

### 3.9 Procédures, procédure analytique et congés payés des saisonniers (2,5 pts)

**Procédures et objectifs (0,75 pt)**
- Rapprocher les **déclarations sociales nominatives** des journaux de paie et de la comptabilité (comptes 641, 645, 421, 431) : exhaustivité, réalité.
- Rapprocher le **registre unique du personnel**, les contrats et les bulletins (entrées et sorties, saisonniers) : réalité des salariés.
- **Procédure analytique de substance** sur les rémunérations (ci-dessous) : exhaustivité, mesure.
- Tests sur les **bulletins** sélectionnés (question 3.4) : taux, revalorisation, heures supplémentaires rapprochées des **relevés d'heures**, indemnités : réalité, mesure.
- Contrôle des **dettes de congés payés** et des charges à payer au 31/12/2026, rapprochées des contrats en cours : exhaustivité, séparation des exercices, évaluation.
- Rapprochement des charges de personnel et des **refacturations** (clé « expédition » pour les saisonniers) : exhaustivité et mesure des produits.

**Procédure analytique sur les rémunérations de 2026 (1 pt)**

| Élément | Calcul | Montant |
|---|---|---:|
| Permanents | 41 × 3 000 × 1,02 × 12 | 1 505 520 |
| Saisonniers de la saison 2025-2026 | 62 × 2 000 × 3 | 372 000 |
| Saisonniers de la saison 2026-2027 | 77 × 2 050 × 2 | 315 700 |
| Heures supplémentaires | 20 300 + 64 000 | 84 300 |
| Indemnité de congés payés, janvier à mars 2026 | 10 % × 372 000 | 37 200 |
| Indemnité de congés payés, novembre et décembre 2026 | 10 % × (315 700 + 84 300) | 40 000 |
| **Attente des rémunérations de 2026** | | **2 354 720** |
| Rémunérations comptabilisées | | 2 318 200 |
| **Écart** | 2 318 200 – 2 354 720 | **– 36 520** |
| Écart en % de l'attente | – 36 520 / 2 354 720 | – 1,6 % |
| **Rapport à l'écart acceptable** | 36 520 / 15 000 | **2,43** |

Conclusion : l'écart dépasse l'écart acceptable : la procédure ne corrobore pas le montant comptabilisé ; le cabinet doit déterminer les procédures qui élucident l'écart [V NEP procédures analytiques § 05, § 09]. Le contrôle de l'état des congés à payer montre que l'indemnité de novembre et décembre (**40 000 €**) manque. Après correction, l'écart n'est plus que de **3 480 €** (0,1 % ; 0,23 fois l'écart acceptable) : la procédure corrobore alors les rémunérations. Elle ne valide pas les heures supplémentaires, reprises du journal de paie, qui relèvent de tests de détail (question 3.7).

**Anomalie, écritures et incidences (0,75 pt)**
- Indemnité de congés payés afférente à novembre et décembre 2026 : 10 % × 400 000 = **40 000 €** ; cotisations patronales : 40 % × 40 000 = **16 000 €** ; total **56 000 €**, soit **1,12 fois** le seuil de signification : anomalie significative, que l'administratrice accepte de corriger [V NEP anomalies § 11 ; PCG art. 1214-42].

Écriture X1 au 31/12/2026 :

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6412 | Congés payés | 40 000 | |
| 645 | Cotisations de sécurité sociale et de prévoyance | 16 000 | |
| 4282 | Dettes provisionnées pour congés à payer | | 40 000 |
| 4382 | Charges sociales sur congés à payer | | 16 000 |
| | *Congés payés des saisonniers de novembre et décembre 2026* | | |

Écriture X2 au 31/12/2026 :

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4181 | Clients - Factures à établir | 56 000 | |
| 706 | Prestations de services | | 56 000 |
| | *Refacturation aux membres des charges de la correction X1* | | |

- **Incidences** : charges de personnel portées à **3 301 480 €**, produits à **5 056 000 €**, **résultat inchangé (nul)** ; dettes sociales + 56 000 € ; créances sur les membres + 56 000 €, à répartir selon la clé « expédition » des saisonniers (par exemple 27 % × 56 000 = 15 120 € pour ÉPIVANNE). Chaque membre supportera une charge supplémentaire dans ses comptes de 2026.

**Réponses tolérées**
- Une procédure analytique qui inclut aussi les cotisations patronales (40 %), si l'écart est apprécié correctement : points complets.
- Une refacturation inscrite au compte 4581 (opérations courantes avec les membres) plutôt qu'au compte 4181, si l'écriture est équilibrée et justifiée : acceptée.
- La répartition entre membres non chiffrée : pas de pénalité.

**Erreurs fréquentes**
- Oublier la refacturation et modifier le résultat du GIE (`JUR-R05`).
- Oublier les cotisations patronales sur les congés payés (`JUR-F02`).
- Conclure sans comparer l'écart à l'écart acceptable (`JUR-A06`).
- Écriture déséquilibrée ou sans libellé (`JUR-F03`, `JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 03-05, § 09 | Attente ; écart acceptable ; élucidation | [V] | F11 § 18.1 |
| PCG art. 1214-42 ; liste des comptes (6412, 645, 4282, 4382, 4181, 706) | Congés à payer ; refacturation | [V] | F11 § 18.2 |
| NEP anomalies § 8, § 11 | Récapitulation ; demande de correction | [V] | F11 § 14.1 |

### 3.10 L'opinion sur les comptes de 2026 (1,5 pt)

**Opinion retenue (0,75 pt)**
- L'anomalie des congés payés est **corrigée** (X1, X2) : aucune anomalie significative ne subsiste.
- Les heures supplémentaires de Guignes ne peuvent pas être vérifiées : relevés retenus par le prestataire, aucune procédure alternative concluante. Montant non vérifiable : 64 000 € d'heures et 25 600 € de cotisations patronales (40 %), soit **89 600 €**, **1,79 fois** le seuil de signification : la limitation est **significative**.
- Ses incidences sont **clairement circonscrites** : un élément identifié (heures supplémentaires d'une plateforme sur deux mois), un montant connu, des postes précis (charges de personnel, produits de refacturation, créances sur les membres), 2,7 % des charges de personnel corrigées ; le reste du cycle et les autres cycles ont été vérifiés. Le cabinet émet une **certification avec réserve pour limitation** [V NEP rapport § 11 ; R. 821-180].

**Pourquoi pas les autres opinions (0,5 pt)**
- **Sans réserve** : impossible, le cabinet n'a pas obtenu les éléments suffisants et appropriés sur un montant significatif [V NEP rapport § 08].
- **Réserve pour désaccord** et **refus de certifier** : ils supposent des anomalies significatives non corrigées ; l'anomalie des congés payés est corrigée, et rien ne montre que les heures supplémentaires soient erronées [V NEP rapport § 09-13].
- **Impossibilité de certifier** : elle suppose une limitation dont les incidences ne peuvent être circonscrites, ou des incertitudes multiples ; ce n'est pas le cas [V NEP rapport § 14].

**Ce que le rapport mentionne (0,25 pt)** : partie **Opinion** : certification « sous la réserve décrite dans la partie Fondement de l'opinion » ; partie **Fondement de l'opinion** : motif de la réserve (heures supplémentaires de la plateforme de Guignes de novembre et décembre 2026, 64 000 € et 25 600 € de cotisations, refacturés aux membres, relevés d'heures non communiqués par le prestataire) ; le motif est communiqué au préalable à l'administratrice ; puis les autres parties du rapport, destiné à l'assemblée des membres [V NEP rapport § 06, § 18 ; L. 821-63 I].

**Réponses tolérées**
- Un montant non vérifiable de 64 000 € seulement (1,28 fois le seuil), si la conclusion est la même : 0,25 pt de moins.

**Erreurs fréquentes**
- Confondre limitation et désaccord (`JUR-A02`).
- Retenir l'impossibilité de certifier pour une limitation circonscrite (`JUR-A02`).
- Opinion annoncée sans motif ni place dans le rapport (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 08-14, § 18 ; R. 821-180 ; L. 821-63 I | Opinions ; motifs ; structure | [V] | F11 § 8, § 43 |

---

### Partie B – Durabilité (12 points)

### 3.11 L'architecture des ESRS et le rapport de ROSAVERT (2,5 pts)

**Architecture des ESRS (1,25 pt)**
- **Normes transversales**, appliquées conjointement : **ESRS 1 « Exigences générales »** (principes de préparation, double matérialité, entreprise déclarante et chaîne de valeur, horizons de temps, présentation de l'état de durabilité) et **ESRS 2 « Informations générales à publier »** (base de préparation, gouvernance, stratégie, gestion des impacts, risques et opportunités, exigences générales de publication sur les politiques, les actions, les indicateurs et les cibles) [V ESRS 1 (2026) § 8-10 ; F12 § 3.1].
- **Normes thématiques**, qui complètent ESRS 2 : **environnement** (cinq normes : changement climatique, pollution, eau, biodiversité et écosystèmes, utilisation des ressources et économie circulaire), **social** (quatre normes : personnel de l'entreprise, travailleurs de la chaîne de valeur, communautés affectées, consommateurs et utilisateurs finaux), **gouvernance** (conduite des affaires) [V F12 § 3.1]. La catégorie de normes propres à des secteurs, prévue en 2023, a disparu de la version révisée.
- Les informations portent sur quatre domaines : gouvernance ; stratégie ; gestion des impacts, risques et opportunités ; indicateurs et cibles [V ESRS 1 (2026) § 5].
- Articulation : ESRS 2 s'applique toujours ; une norme thématique s'applique aux thèmes liés à des impacts, risques et opportunités **matériels**, identifiés par l'analyse de **double matérialité** [V ESRS 1 (2026) § 29].

**Le rapport de ROSAVERT (0,75 pt)** : le GIE n'applique que certaines exigences de deux normes thématiques (personnel, eau), sans ESRS 2 complète et **sans analyse de double matérialité**. Il s'inspire des ESRS, mais ne peut pas déclarer que son rapport est **établi conformément aux ESRS**, déclaration qui suppose l'application des normes transversales et des normes thématiques retenues par l'analyse de matérialité [V ESRS 2 (2026) BP-1 § 5 ; ESRS 1 (2026) § 29 ; application : S]. C'est possible pour une entité qui n'est pas tenue de publier : la publication est volontaire et son référentiel est celui qu'elle déclare [S, F12 § 11]. Il aurait aussi pu retenir la norme volontaire destinée aux entreprises non soumises [V F12 § 4].

**Ce que la base de préparation doit indiquer (0,5 pt)** : la base individuelle et la période (exercice 2026) ; la **version** des ESRS retenue (révisée de 2026) [V règl. délégué (UE) 2026/1563 art. 2] ; la **liste exacte des exigences appliquées** ; l'absence d'analyse de double matérialité, donc l'absence de déclaration de conformité aux ESRS ; les définitions et méthodes de la note de méthode. Ces éléments constituent les critères sur lesquels porte la vérification du cabinet (question 3.13).

**Réponses tolérées**
- Une présentation de l'architecture des ESRS dans la version de 2023 (trois catégories, dont celle des normes propres à des secteurs), si les normes transversales et thématiques sont correctement décrites : 0,25 pt de moins.

**Erreurs fréquentes**
- Présenter le rapport du GIE comme conforme aux ESRS (`JUR-A05`).
- Développer le champ de la publication obligatoire, hors sujet (`JUR-A05`).
- Détailler le contenu d'une norme thématique, non attendu (`JUR-F01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 5, § 8-10, § 29 ; ESRS 2 (2026) BP-1 § 4-6 | Architecture ; domaines ; articulation ; déclaration de conformité | [V] (`DSC-578/esrs2026.txt`, BP-1 relu le 21/12/2026) ; application au GIE : [S] | F12 § 3.1, § 11, § 43 |
| Règl. délégué (UE) 2026/1563 art. 2 | Version indiquée | [V] | F12 § 3.2 |

### 3.12 Le périmètre du personnel de l'entreprise (2,5 pts)

**Principes (1,25 pt)**
- **Entreprise déclarante** : les informations portent sur la même entreprise que les états financiers, ici le GIE seul (base individuelle) [V ESRS 1 (2026) § 60-61].
- **Personnel de l'entreprise** : les **salariés**, c'est-à-dire les personnes liées à l'entreprise par une relation de travail, quelle que soit la durée de leur contrat, et les **non-salariés** assimilés au personnel : travailleurs indépendants qui travaillent pour l'entreprise et personnes **mises à sa disposition** par des entreprises de travail temporaire [V glossaire des ESRS (2026), « Personnel de l'entreprise », « Non-salarié » ; norme sur le personnel (2026) § 7]. Les salariés temporaires font partie des salariés, distingués des permanents [V norme sur le personnel (2026) § 20 c)].
- **Chaîne de valeur** : les travailleurs des fournisseurs, des prestataires et des clients sont des **travailleurs de la chaîne de valeur**, en amont ou en aval ; ils ne font pas partie du personnel de l'entreprise et relèvent, s'ils sont matériels, d'une autre norme thématique [V norme sur le personnel (2026) § 7 ; ESRS 1 (2026) § 62-65].
- **Date de référence et méthode** : l'entreprise indique si elle publie des données de fin d'exercice ou des moyennes [V norme sur le personnel (2026) AR 8] ; ROSAVERT a choisi l'effectif **au 31 décembre** : il doit compter **toutes** les personnes présentes à cette date. La durée du contrat ne change pas la qualification.

**Classement (1 pt)**

| Personnes | Classement | Justification |
|---|---|---|
| 41 salariés permanents | Personnel : **salariés** | Contrat à durée indéterminée avec le GIE |
| 77 saisonniers | Personnel : **salariés** (temporaires) | Contrat de travail conclu avec le GIE, en cours au 31/12/2026 ; « cinq mois » de présence ne les exclut pas |
| 9 intérimaires | Personnel : **non-salariés** | Mis à disposition par une entreprise de travail temporaire ; le GIE a raison de dire qu'ils ne sont pas ses salariés, mais ils font partie de son personnel, présentés à part |
| 212 salariés des membres | **Chaîne de valeur** | Salariés de leurs propres employeurs, qui sont les clients du GIE et les producteurs des rosiers qu'il expédie et vend |
| 6 salariés du prestataire de paie | **Chaîne de valeur en amont** | Salariés d'un fournisseur de services, qui travaillent dans leurs locaux, sans mise à disposition |

**Appréciation (0,25 pt)** : la note de méthode annonce le personnel « au sens des ESRS », mais les chiffres n'en retiennent que les salariés permanents : la méthode appliquée contredit la définition déclarée.

**Réponses tolérées**
- Les salariés des membres classés en chaîne de valeur en amont ou en aval, si la justification est cohérente : points complets.
- Une réponse qui emploie le terme « effectifs de l'entreprise » (version de 2023) : points complets.

**Erreurs fréquentes**
- Exclure les saisonniers parce que leur contrat est temporaire (`JUR-R05`).
- Compter les intérimaires parmi les salariés du GIE, ou les exclure du personnel (`JUR-A01`).
- Inclure les salariés des membres dans le personnel du GIE parce qu'il travaille pour eux (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 60-65 ; glossaire des ESRS (2026) ; norme sur le personnel (2026) § 7, § 20, AR 8 | Entreprise déclarante ; personnel ; non-salariés ; chaîne de valeur ; méthode | [V] (relus le 21/12/2026) ; classement des membres et du prestataire : [S] | F12 § 7, § 43 |

### 3.13 Objectif, assurance limitée et acceptation de la mission (2,5 pts)

**Objectif et nature de l'assurance (1 pt)**
- La lettre de mission confie au cabinet une **prestation** contractuelle [V L. 821-2 IV ; R. 821-195]. Son objectif : exprimer une **conclusion** sur le fait que les informations du rapport sont établies, dans tous leurs aspects significatifs, **conformément aux critères déclarés** (exigences des ESRS énumérées dans la base de préparation et définitions de la note de méthode), avec les formes d'avis des LD 2026 appliquées par analogie [S, F13 § 11]. Le cabinet vérifie les modalités d'établissement (périmètre, définitions, méthodes), la présentation et les informations retenues pour leur risque ou pour les attentes des utilisateurs : ici les informations sur le personnel, demandées par les banques et les clients [V LD 2026 § 8 ; application : S].
- **Assurance limitée** : travaux moins étendus qu'en assurance raisonnable (nature, étendue, durée) ; conclusion de conformité exprimée sous une **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… ») [V LD 2026, « Niveau d'assurance » ; F13 § 2.3]. La mission ne garantit ni l'exactitude de chaque donnée ni la qualité de la gestion [V L. 821-55].

**Points examinés avant l'acceptation (0,75 pt)**
- **Indépendance** : analyse des risques avant d'accepter [V A. 821-55 § 15] ; le cabinet ne doit pas établir les informations qu'il vérifie (refus des calculs proposés par Mme VAUBRIAC, question 3.3) [V code de déontologie art. 5 II].
- **Référentiel identifié et approprié** : « s'inspirer des ESRS » n'est pas un critère ; la base de préparation doit énumérer les exigences appliquées et la note de méthode définir les informations (question 3.11) [S, F13 § 16].
- **Accès aux données**, y compris celles que détiennent les prestataires : pour une prestation, le cabinet n'a pas de droit propre auprès des tiers ; le GIE s'engage à organiser cet accès (clause de la lettre de mission) [S, F13 § 16].
- **Compétence** et moyens (signataire inscrit sur la liste de la durabilité), destinataires et usage du rapport (banques, clients, appel d'offres), lettre d'affirmation [V LD 2026 § 4 ; S].

**Distinction avec la certification légale (0,75 pt)**

| | Certification légale | Vérification de ROSAVERT |
|---|---|---|
| Fondement | Loi, pour les entités tenues de publier [V L. 232-6-3 III, L. 821-54 II] | Lettre de mission (prestation) |
| Qui et pour combien de temps | Commissaire aux comptes inscrit sur la liste de la durabilité ou organisme tiers indépendant, désigné par l'assemblée pour six exercices [V F13 § 1] | Professionnel choisi par le GIE ; durée fixée par le contrat |
| Étendue | Avis sur le processus de double matérialité (y compris la consultation du comité social et économique), sur les informations, sur la taxonomie et, à terme, sur le balisage [V LD 2026 § 2] | Seulement les informations publiées : pas de double matérialité, pas de taxonomie, pas de balisage |
| Rapport | Rapport de certification destiné à l'organe qui statue sur les comptes [V L. 821-54 II] | Rapport de vérification, à ne pas présenter comme une certification légale |

**Réponses tolérées**
- Une réponse qui présente les quatre axes avant d'indiquer que seul celui des informations a un objet : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une assurance raisonnable allégée, sans en tirer la forme négative de la conclusion (`JUR-A01`).
- Invoquer le droit d'investigation légal du commissaire aux comptes pour la prestation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, L. 821-54 II, L. 821-55, L. 232-6-3 III ; R. 821-195 | Prestation ; avis légal ; limites | [V] | F13 § 2.1, § 11 |
| LD 2026 § 2, § 4, § 8, « Niveau d'assurance » ; A. 821-55 § 15 ; code de déontologie art. 5 II | Axes ; lettre de mission ; informations ; assurance limitée ; indépendance | [V] ; acceptation d'une vérification volontaire : [S] | F13 § 2, § 3, § 16 |

### 3.14 Les procédures sur les informations relatives au personnel (2,5 pts)

**Procédures et objectifs (1 pt)**
- Confronter la **note de méthode** à la définition du personnel des ESRS et à son application réelle : conformité de la méthode et du périmètre.
- Rapprocher l'effectif publié du **registre unique du personnel**, des **contrats** et des **déclarations sociales** au 31/12/2026 : exhaustivité, exactitude ; vérifier la date de référence et les catégories (permanents, temporaires).
- Rapprocher les **contrats et relevés des entreprises de travail temporaire** des personnes présentes au 31/12 : exhaustivité des non-salariés.
- Recalculer le taux de rotation à partir des départs du registre : exactitude.
- Rapprocher les heures de formation des **feuilles d'émargement** et des conventions de formation ; les accidents des **déclarations d'accident** et du registre : exhaustivité, exactitude.
- Vérifier la **cohérence avec les comptes** audités par le cabinet (rémunérations des saisonniers, factures d'intérim) et échanger avec l'équipe d'audit des comptes [V LD 2026 § 3.2, § 11] ; demander une lettre d'affirmation [V LD 2026 § 4].
- Le cabinet contrôle les informations ; il ne les établit pas.

**Recalculs (1 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| **Effectif salarié au 31/12/2026** | 41 permanents + 77 saisonniers | **118** |
| dont part des contrats à durée indéterminée | 41 / 118 | 34,7 % (publié : 100 %) |
| Non-salariés (à présenter à part) | intérimaires | 9 |
| **Part des salariés omis** | 77 / 118 | **65,3 %** |
| **Rapport au seuil d'importance** | 77 / (5 % × 118) | **13,05** |
| Heures de formation corrigées | 984 + 77 × 7 | 1 523 |
| **Heures de formation par salarié** | 1 523 / 118 | **12,9** (publié : 24,0) |
| Accidents du travail avec arrêt | 2 + 5 salariés (+ 1 non-salarié) | 7 salariés (publié : 2) |

Le nombre moyen d'heures publié surévalue la valeur corrigée de 86 % ((24,0 – 12,9) / 12,9) ; il est aussi incohérent avec les comptes, dont les rémunérations comprennent 849 200 € de rémunérations des saisonniers (36,1 % des rémunérations attendues).

**Informations affectées (0,5 pt)** : l'effectif salarié, la répartition par type de contrat, l'absence des non-salariés, les heures de formation par salarié et les accidents du travail sont **faussés** par l'exclusion des saisonniers et des intérimaires ; le **taux de rotation**, défini sur les seuls permanents, est exact ; les **prélèvements d'eau** n'appellent pas de remarque.

**Réponses tolérées**
- Un rapport au seuil calculé sur l'effectif (77 / (5 % × 118) = 13,05) : même résultat, points complets.
- Une part des omis exprimée par rapport à l'effectif publié (187,8 %), si la base est indiquée : 0,25 pt de moins.

**Erreurs fréquentes**
- Ajouter les intérimaires à l'effectif salarié (127) (`JUR-A01`).
- Ajouter les salariés des membres ou du prestataire (`JUR-R05`).
- Proposer d'établir soi-même les informations corrigées à la place du GIE (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 8, § 11 | Techniques ; cohérence avec les comptes ; lettre d'affirmation | [V] | F13 § 3, § 23 |
| Glossaire des ESRS (2026) ; norme sur le personnel (2026) § 7, § 20 | Personnel ; catégories de salariés | [V] | F12 § 43 |

### 3.15 La conclusion du cabinet (2 pts)

**Conclusion retenue (1 pt)** : le GIE refuse de corriger. L'exclusion des saisonniers et des intérimaires est une **erreur non corrigée** d'une importance telle qu'elle remet en cause la conformité des informations aux critères déclarés (65,3 % des salariés omis, 13,05 fois le seuil d'importance). Ses incidences **ne sont pas circonscrites** : elle porte sur la définition même du personnel, qui commande l'effectif, les catégories de contrats, les non-salariés, la formation et les accidents, soit l'essentiel du thème social, celui que les banques et les clients ont demandé en priorité (conditions d'emploi et sécurité des saisonniers) ; une réserve ne permettrait pas à l'utilisateur de se faire un jugement sur un rapport qui affirme 100 % de contrats à durée indéterminée. Le cabinet émet un **avis de non-conformité, motivé** : « nous estimons que les informations relatives au personnel… ne sont pas établies conformément aux exigences des ESRS énumérées dans la base de préparation », en exposant les motifs et en indiquant que la rotation des permanents et les prélèvements d'eau n'appellent pas de remarque [V LD 2026 § 17, appliquées par analogie ; table de décision F13 § 4.3 ; application : S].

**Pourquoi pas les autres conclusions (0,5 pt)**
- **Avis de conformité** : impossible, l'erreur demeure ; une **observation** ne peut suppléer une correction refusée [V LD 2026 § 17 ; F13 § 4.4].
- **Avis de conformité assorti d'une réserve motivée** : il conviendrait à une erreur isolée et chiffrée (un indicateur), non à une erreur de périmètre qui touche presque toutes les informations sociales [V LD 2026 § 17 ; S].
- **Impossibilité d'émettre un avis** : aucune limitation, toutes les données ont été obtenues.

**Comparaison avec l'opinion sur les comptes (0,5 pt)**
- Sur les comptes : **limitation** circonscrite → **réserve pour limitation** ; sur le rapport de durabilité : **désaccord** non circonscrit → **avis de non-conformité**, l'équivalent d'un refus de certifier. Les deux conclusions reposent sur la même grille : nature du problème (désaccord ou limitation), importance, caractère circonscrit.
- Les missions restent **distinctes** : assurance raisonnable et opinion de forme positive pour les comptes ; assurance limitée pour le rapport, dont la conclusion de conformité aurait été de forme négative, la non-conformité étant, elle, affirmée ; rapports et destinataires distincts. La limitation sur les heures de Guignes n'affecte pas les effectifs, établis à partir du registre et des contrats ; à l'inverse, les comptes du GIE sont corrects sur les saisonniers, que le rapport omet.

**Réponses tolérées**
- Un avis de conformité assorti d'une réserve motivée, argumenté par le caractère chiffrable de l'erreur et sa limitation aux informations sur le personnel : 0,5 pt sur 1 pour la conclusion.
- « Conclusion défavorable » ou « conclusion adverse » au lieu d'« avis de non-conformité », si la portée est correctement décrite : points complets.

**Erreurs fréquentes**
- Proposer une observation pour une erreur non corrigée (`JUR-A02`).
- Retenir la même opinion pour les comptes et pour le rapport de durabilité sans analyser chaque mission (`JUR-R05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17 et modèle de rapport ; NEP rapport § 11-13 | Avis ; formulations ; comparaison avec les opinions | [V] ; qualification de l'erreur et application par analogie : [S] | F13 § 4, § 23 ; F11 § 8 |
