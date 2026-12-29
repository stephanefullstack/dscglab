# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 50

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 29/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.11 | `exercices/ex145_consolidation_anc_societe_europeenne_actions_preference_credit_bail_depreciation_intragroupe_ecart_non_amorti` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.10 | `exercices/ex146_fusion_envers_controle_distinct_valeur_comptable_detention_30_boni_decompose_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex147_audit_stocks_sarl_gilets_designation_justice_impossibilite_durabilite_climat` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 IASB, IFRS Interpretations Committee, EFRAG ; adoption et application en France | `2.1.a` Normalisateurs internationaux et leurs rôles | 2,5 |
| 1.2 Obligation de consolider d'une société européenne non cotée ; option pour les IFRS | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Périmètre : actions de préférence sans droit de vote, influence notable | `2.1.c` Périmètre de consolidation | 2,5 |
| 1.4 Entrée de SÉCAVEL selon les IFRS : goodwill partiel ou complet | `2.1.d` Conséquences du référentiel sur l'information | 2,5 |
| 1.5 Liasse de consolidation, étapes, retraitements à 100 % | `2.2.a` Processus d'élaboration d'une consolidation | 3 |
| 1.6 Amortissements dérogatoires de CALENVIS | `2.2.b` Retraitements préparatoires (provisions réglementées) | 2,5 |
| 1.7 Crédit-bail de l'élévateur à bateaux | `2.2.c` Retraitements d'homogénéisation (locations) | 4,5 |
| 1.8 Dépréciations intragroupe, avance, comptes réciproques non concordants | `2.2.f` Comptes réciproques et résultats internes | 4,5 |
| 1.9 a Coût d'acquisition, actif net réévalué, écart d'acquisition, minoritaires | `2.2.g` Écarts d'évaluation et d'acquisition | 3,5 |
| 1.9 b Écart non amorti ; terrain et frais d'acquisition | `2.2.g` Écarts d'évaluation et d'acquisition | 3,5 |
| 1.10 a QUILVÉNOR, CALENVIS et QUILVÉNOR Náutica | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.10 b Partage de SÉCAVEL | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.10 c Mise en équivalence de BORDÉLAN | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.10 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 a Comptes consolidés et annexe du groupe | `2.3.a` Documents de synthèse consolidés | 3 |
| 1.11 b Présentation au bilan consolidé | `2.3.a` Documents de synthèse consolidés | 2 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA` = écart d'acquisition ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.CALENVIS` : réserves de CALENVIS ; `261.QUILVENOR` : titres détenus par QUILVÉNOR). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Normalisateurs et application des normes de l'IASB (2,5 pts)

- **Qui écrit les normes : l'IASB (0,5).** Groupe indépendant d'experts au sein de l'IFRS Foundation, organisme sans but lucratif, il élabore et publie les normes IFRS selon une procédure publique : document de discussion, exposé-sondage soumis à commentaires, analyse des commentaires, publication, puis revue après quelques années d'application ; les administrateurs de la fondation veillent au respect de cette procédure [V pages ifrs.org ; F03 § 7.2, § 15].
- **Qui les interprète : l'IFRS Interpretations Committee, anciennement IFRIC (0,5).** Il travaille avec l'IASB à l'application cohérente des normes, répond aux questions d'application qui lui sont soumises et peut élaborer une interprétation, que l'IASB approuve, ou recommander une modification de portée limitée [V ; F03 § 7.2, § 15].
- **Comment elles deviennent applicables : EFRAG et Commission européenne (0,75).** Une norme ou une interprétation publiée ne s'applique pas d'elle-même dans l'Union. L'EFRAG, organisme européen, porte les positions européennes auprès de l'IASB puis **conseille la Commission** sur la conformité du texte aux critères du règlement IAS ; la Commission, assistée d'un comité de réglementation comptable, ne l'adopte que s'il n'est pas contraire au principe d'image fidèle, répond à l'intérêt public européen et satisfait aux critères d'intelligibilité, de pertinence, de fiabilité et de comparabilité ; le texte adopté est publié intégralement sous la forme d'un **règlement de la Commission** [V règlement (CE) n° 1606/2002, art. 2, 3 et 6 ; F03 § 15, § 24.2]. L'EFRAG ne rédige ni n'adopte les normes.
- **Application à QUILVÉNOR (0,75).**
  - Aujourd'hui, les règles de ses comptes consolidés sont celles d'un **règlement de l'Autorité des normes comptables**, le règlement ANC n° 2020-01 [V L. 233-20 ; F03 § 18.1]. Le Code de commerce ne lui ouvre que les **normes comptables internationales adoptées par règlement de la Commission européenne** [V L. 233-24 ; F03 § 19.1] : le groupe ne passerait pas « aux normes de l'IASB », mais aux **IFRS telles qu'adoptées par l'Union européenne**, interprétations adoptées comprises.
  - Une norme que l'IASB publierait l'an prochain ne pourrait donc pas être appliquée « aussitôt » : seulement après son adoption par un règlement de la Commission, à la date d'application qu'il fixe, et par anticipation seulement si le texte adopté le permet [S F03 § 15, § 24.2]. Le cadre conceptuel, qui guide l'IASB, n'est ni une norme ni une interprétation et n'est pas adopté [S F03 § 24.2].
  - Le fonds peut, lui, faire valoir ses positions pendant l'élaboration (réponse aux consultations de l'IASB, de l'IFRS Interpretations Committee ou de l'EFRAG).

**Réponses tolérées** : mention du comité de réglementation comptable sous son sigle anglais ; mention de la norme pour les PME de l'IASB, à condition de préciser qu'elle n'est pas adoptée dans l'Union et ne s'applique pas aux comptes consolidés français.

**Erreurs fréquentes** : présenter l'EFRAG ou l'ANC comme l'auteur des IFRS ; affirmer qu'une norme ou une interprétation s'applique dès sa publication par l'IASB ; confondre l'IASB et l'IFRS Foundation ; réponse générale sans application à la question du représentant du fonds (`JUR-F07`).

**Références** : règlement (CE) n° 1606/2002, art. 2, 3 et 6 [V] ; C. com. L. 233-20, L. 233-24 [V] ; pages ifrs.org et efrag.org [V pour ce qu'elles énoncent] ; F03 § 7.2, § 15, § 18.1, § 19.1, § 24.2.

---

### 1.2 Obligation de consolider et option pour les IFRS (2,5 pts)

- **Société commerciale (0,5).** Une société européenne immatriculée en France est régie par le règlement européen qui en fixe le statut, par le chapitre du Code de commerce qui lui est consacré et par les **dispositions applicables aux sociétés anonymes** non contraires [V L. 229-1 ; F03 § 39.1] ; la société anonyme est une société par actions, commerciale par sa forme quel que soit son objet [V L. 210-1]. Le statut de société européenne ne dispense donc de rien : les sociétés commerciales établissent et publient des comptes consolidés et un rapport sur la gestion du groupe, ici à la diligence du **directoire**, dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs entreprises [V L. 233-16 I ; F03 § 1.1, § 39.1]. QUILVÉNOR contrôle exclusivement CALENVIS, QUILVÉNOR Náutica et SÉCAVEL (question 1.3).
- **Pas d'exemption (1).**
  - **1° impossible** : QUILVÉNOR n'est contrôlée par aucune entreprise qui l'inclurait dans ses comptes consolidés : la famille GUÉRANNEC (65 %) n'est pas une entreprise consolidante et le fonds régional (35 %) ne la contrôle pas [V L. 233-17 1° ; F03 § 1.1].
  - **2° impossible** : l'ensemble est un **grand groupe** s'il dépasse à la clôture deux des trois seuils (total du bilan **30 000 000 €**, chiffre d'affaires net **60 000 000 €**, **250** salariés en moyenne), réputés franchis à la clôture de **deux exercices consécutifs** [V L. 230-2 3°, D. 230-2 ; F03 § 1.1, § 28.1].

| Clôture | Total du bilan | Chiffre d'affaires | Salariés | Seuils dépassés |
|---|---:|---:|---:|---:|
| 31/12/2025 | 34 200 000 | 41 380 000 | 284 | 2 (bilan, salariés) |
| 31/12/2026 | 38 650 000 | 45 960 000 | 310 | 2 (bilan, salariés) |

  Deux clôtures consécutives au-dessus de deux seuils : QUILVÉNOR est **tenue d'établir et de publier des comptes consolidés pour 2026**, même si son chiffre d'affaires reste sous le seuil. Les filiales ne sont pas d'un intérêt négligeable [V L. 233-17-1].
- **Référentiel (0,5).** Les IFRS adoptées ne sont obligatoires que pour les sociétés dont des titres sont admis sur un marché réglementé à la date de clôture [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 19.1]. QUILVÉNOR, non cotée, applique le **règlement ANC n° 2020-01**, comme elle le fait, ou peut **opter pour les IFRS adoptées** ; elle est alors dispensée des règles comptables du Code de commerce propres aux comptes consolidés [V L. 233-24 ; F03 § 19.1].
- **Ce qu'engage l'option (0,5).** Le groupe appliquerait **l'ensemble** des IFRS adoptées, non une sélection : méthodes propres aux IFRS (frais d'acquisition en charges, goodwill complet possible, question 1.4), présentation des participations ne donnant pas le contrôle dans les capitaux propres. Les comptes de 2027 devraient présenter des **informations comparatives de 2026 établies selon les mêmes normes**, ce qui oblige à préparer dès 2026 un second jeu de chiffres [S F03 § 17, § 24.1]. Le choix n'est pas annuel : la permanence des méthodes et la comparabilité d'un exercice à l'autre conduisent à le maintenir [S F03 § 12, § 17]. Les comptes individuels resteraient établis selon le PCG [S F03 § 27.1].

**Réponses tolérées** : mention du rapport sur la gestion du groupe et de la publication au greffe ; mention que le contrôle de CALENVIS et de QUILVÉNOR Náutica suffit à faire naître l'obligation.

**Erreurs fréquentes** : croire qu'une société européenne ou une société non cotée échappe à l'obligation ; ne retenir que le chiffre d'affaires et conclure à l'exemption ; présenter les IFRS comme obligatoires ; utiliser des seuils périmés (`JUR-F06`, `JUR-F07`).

**Références** : C. com. L. 210-1, L. 229-1, L. 230-2, L. 233-16, L. 233-17, L. 233-17-1, L. 233-24, D. 230-2 [V] ; règlement (CE) n° 1606/2002, art. 4 [V] ; F03 § 1.1, § 1.2, § 12, § 17, § 19.1, § 24.1, § 27.1, § 28.1, § 39.1.

---

### 1.3 Périmètre (2,5 pts)

**Tableau (1)**

| Société | Contrôle | Nature | Méthode | Intérêt du groupe | Intérêts minoritaires |
|---|---:|---|---|---:|---:|
| CALENVIS | 100 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 100 % | 0 % |
| QUILVÉNOR Náutica | 100 % | contrôle exclusif (majorité des droits de vote) | intégration globale | 100 % | 0 % |
| SÉCAVEL | 60 % | contrôle exclusif de droit | intégration globale depuis le 01/01/2026 | 48 % | 52 % |
| BORDÉLAN | 25 % | influence notable | mise en équivalence | 25 % | — |

- **SÉCAVEL (0,75).** Les actions de préférence peuvent être créées sans droit de vote, avec des droits particuliers fixés par les statuts [V L. 228-11 ; F03 § 39.2]. Le **pourcentage de contrôle** se calcule sur les droits de vote : 6 000 / 10 000 actions ordinaires = **60 %** ; la majorité des droits de vote donne le **contrôle exclusif de droit** (présumé, aucun pacte ne le contredit ; QUILVÉNOR nomme le président) [V L. 233-16 II 1° ; art. 211-3, p. 12-13 ; F03 § 2] : **intégration globale** depuis le 01/01/2026, date de la prise de contrôle [V art. 211-10, p. 16]. Le **pourcentage d'intérêt** se calcule sur le capital : les actions de préférence ont, selon les statuts, les mêmes droits que les actions ordinaires dans les bénéfices, les réserves et le boni de liquidation ; elles comptent donc dans les droits financiers : 6 000 / 12 500 = **48 %** ; minoritaires **52 %** (famille fondatrice 32 %, fonds de capital-développement 20 %) [S F03 § 2, § 4.1, § 39.2].
- **BORDÉLAN (0,75).** 25 % des droits de vote : l'influence notable est **présumée à partir de 20 %** [V art. 211-5, p. 13] ; elle est confirmée par un siège sur quatre au comité de direction qui arrête le budget, les investissements et les tarifs. Il n'y a ni contrôle exclusif (aucun associé n'a la majorité ni ne désigne la majorité du comité) ni contrôle conjoint, qui supposerait un accord contractuel prévoyant l'unanimité sur les décisions essentielles [V art. 211-4, p. 13] : les décisions se prennent à la majorité, sans pacte. **Mise en équivalence** [V art. 221-1, 221-4].

**Réponses tolérées** : « sans objet » dans la colonne des minoritaires pour BORDÉLAN ; détail des 52 % entre la famille et le fonds omis.

**Erreurs fréquentes** : retenir 48 % comme pourcentage de contrôle et conclure à une mise en équivalence de SÉCAVEL, ou 60 % comme pourcentage d'intérêt ; exclure les actions de préférence du calcul de l'intérêt ; qualifier BORDÉLAN de coentreprise et l'intégrer proportionnellement (`JUR-F07`).

**Références** : C. com. L. 228-11, L. 233-16 II [V] ; ANC 2020-01, art. 211-3, 211-4, 211-5, 211-10, 221-1, 221-4 [V p. 12-19] ; F03 § 2, § 4.1, § 39.2.

---

### 1.4 Entrée de SÉCAVEL selon les IFRS (2,5 pts)

L'actif net identifiable à la juste valeur est le même dans les deux référentiels : **4 200 000 €** (question 1.9 a). Les IFRS diffèrent sur le coût et sur l'évaluation des participations ne donnant pas le contrôle [V IFRS 3 § 19, 32, 53 ; F05 § 2, § 2.1, § 5].

| | ANC (question 1.9 a) | IFRS, goodwill partiel *(0,75)* | IFRS, goodwill complet *(0,75)* |
|---|---:|---:|---:|
| Coût retenu | 2 925 000 (frais nets inclus) | 2 880 000 (frais en charges) | 2 880 000 |
| + participations des minoritaires | — | 2 184 000 (52 % × 4 200 000) | 2 400 000 (juste valeur) |
| – actif net identifiable (ou quote-part 48 %) | – 2 016 000 | – 2 016 000 | – 4 200 000 |
| **Écart d'acquisition / goodwill** | **909 000** | **864 000** | **1 080 000** |
| Minoritaires à l'entrée | 2 184 000 | 2 184 000 | 2 400 000 |

**Effets et présentation (1).**
- **Frais** : selon les IFRS, les 60 000 € d'honoraires sont des charges de 2026 [V IFRS 3 § 53] : le résultat et les capitaux propres part du groupe sont inférieurs de **45 000 €** (net d'impôt) à ceux de l'ANC, qui les incorpore au coût, et le goodwill partiel est inférieur d'autant (909 000 – 864 000).
- **Option du goodwill complet** : les participations ne donnant pas le contrôle sont évaluées à leur juste valeur ; le goodwill comprend leur part, **216 000 €** (2 400 000 – 2 184 000), qui augmente d'autant le total des capitaux propres (participations ne donnant pas le contrôle) sans modifier la part du groupe. Ce choix se fait regroupement par regroupement [V IFRS 3 § 19].
- **Suivi** : le goodwill n'est jamais amorti en IFRS ; sa valeur est examinée chaque année ; selon le règlement ANC, l'écart n'est ici pas amorti non plus, parce que sa durée d'utilisation n'est pas limitée (question 1.9 b) : aucune différence de résultat sur ce point en 2026 [S F05 § 5].
- **Présentation** : en IFRS, les participations ne donnant pas le contrôle figurent **au sein des capitaux propres**, séparément de la part des propriétaires de la mère [V IFRS 10 § 22] ; en ANC, les **intérêts minoritaires** forment une rubrique distincte des capitaux propres part du groupe [V art. 281-1 ; F14 § 1.2].

**Réponses tolérées** : comparaison présentée en texte ; effet des frais exprimé avant impôt (60 000 €) si l'économie d'impôt est mentionnée.

**Erreurs fréquentes** : inclure les frais dans le coût selon les IFRS ; calculer le goodwill complet sur 48 % de l'actif net ; attribuer aux minoritaires une part du goodwill partiel ; affirmer que l'écart ANC est obligatoirement amorti (`JUR-G02`, `JUR-G04`).

**Références** : IFRS 3 § 19, 32, 53 [V] ; IFRS 10 § 22 [V] ; ANC 2020-01, art. 231-2, 231-9, 232-1, 281-1 [V p. 20-24, 66] ; F05 § 2, § 2.1, § 5 ; F14 § 1.2.

---

### 1.5 Processus : liasse de consolidation et retraitements à 100 % (3 pts)

- **Réponse à M. VILARIÑO : la liasse (1).** Les comptes approuvés de QUILVÉNOR Náutica sont le point de départ, mais ne suffisent pas. La liasse de consolidation, établie au 31/12/2026, la même date que les autres sociétés, doit :
  - reclasser ses comptes selon le **plan de comptes du groupe**, pour que les postes puissent être cumulés ;
  - appliquer les **méthodes du groupe** (ici identiques aux siennes : aucun retraitement d'homogénéisation, mais la confirmation doit en être donnée) ;
  - détailler ses **opérations et soldes avec le groupe**, à rapprocher de ceux de QUILVÉNOR : avance de 300 000 €, intérêts de 6 000 €, et signaler l'emprunt cautionné par QUILVÉNOR ;
  - fournir les informations utiles à l'annexe (effectif, engagements) [V art. 271-5, p. 52 ; S F04 § 1 ; manuel, annexe 1.3].
- **Étapes (1).** Le directoire part chaque année des comptes individuels de l'exercice et :
  1. retraite chaque liasse (élimination des écritures fiscales : dérogatoires de CALENVIS ; homogénéisation : crédit-bail ; correction des soldes non concordants : facture d'hivernage de SÉCAVEL), avec les impôts différés (questions 1.6 à 1.8) ;
  2. inscrit les écarts d'évaluation de la société acquise (terrain de SÉCAVEL) et le coût d'acquisition des titres (frais), puis détermine l'écart d'acquisition (question 1.9) ;
  3. cumule à 100 % les comptes des sociétés intégrées globalement ;
  4. élimine les opérations internes (avance et intérêts, dépréciations, hivernage, créances et dettes) ;
  5. élimine les titres contre les capitaux propres, partage ceux-ci entre le groupe et les minoritaires et met en équivalence BORDÉLAN (question 1.10) ;
  6. établit le bilan, le compte de résultat et l'annexe (question 1.11) [V art. 221-2, 251-1, 251-2 ; S F04 § 1].
- **Réponse à Mme LE BIHANNIC (1).** En intégration globale, le bilan consolidé reprend **100 %** des actifs et des passifs de SÉCAVEL, et non 48 % : QUILVÉNOR en contrôle l'emploi [V art. 221-2 ; F03 § 3]. Les retraitements corrigent ces montants : le terrain est inscrit pour toute sa valeur d'entrée et la facture pour toute la dette ; ils se calculent donc sur 100 % et modifient les capitaux propres de SÉCAVEL. Le pourcentage d'intérêt n'intervient qu'ensuite, au **partage** : 48 % des capitaux propres retraités au groupe, 52 % aux minoritaires, qui sont calculés sur l'actif net réévalué [V art. 232-1 ; F05 § 3]. L'**écart d'acquisition**, lui, n'est pas un actif de SÉCAVEL : c'est la différence entre le prix payé par QUILVÉNOR et sa quote-part de l'actif net ; il ne porte que sur la part de l'acquéreur [V art. 231-9, p. 22 ; F05 § 1.3] : les minoritaires n'ont rien payé.

**Réponses tolérées** : présentation en tableau (comptes individuels → liasse retraitée → cumul → éliminations → partage) ; autre ordre des étapes 1 et 2.

**Erreurs fréquentes** : calculer les retraitements de SÉCAVEL à 48 % ; partager l'écart d'acquisition avec les minoritaires ; croire que la liasse se limite à traduire les comptes (`JUR-G01`, `JUR-G04`).

**Références** : ANC 2020-01, art. 221-2, 231-9, 232-1, 251-1, 251-2, 271-5 [V p. 18-24, 45, 52] ; F03 § 3 ; F04 § 1 ; F05 § 1.3, § 3.

---

### 1.6 Amortissements dérogatoires de CALENVIS (2,5 pts)

**Justification (0,5).** L'incidence des écritures passées pour la seule application de la législation fiscale est éliminée [V art. 272-1, p. 53 ; F04 R1]. Les dérogatoires ont été déduits du résultat imposable et seront réintégrés à leur reprise : leur élimination fait naître un **impôt différé passif** [V art. 272-8, p. 57 ; F04 R1, § 21.1]. En 2026, la dotation (40 000 €) excède la reprise (10 000 €) : l'élimination **augmente** le résultat consolidé.

**Tableau des incidences (1)**

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Amortissements dérogatoires éliminés | + 120 000 | + 40 000 – 10 000 = + 30 000 | + 150 000 |
| Impôt différé passif (25 %) | – 30 000 | – 7 500 (charge) | – 37 500 |
| **Net** | **+ 90 000** | **+ 22 500** | + 112 500 |

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (solde au 31/12/2026) | 150 000 | |
| RSV.CALENVIS Réserves CALENVIS (120 000 × 75 %) | | 90 000 |
| RST.CALENVIS Résultat CALENVIS (30 000 × 75 %) | | 22 500 |
| IDP Impôt différé passif (150 000 × 25 %) | | 37 500 |
| *C1 – Élimination des amortissements dérogatoires (bilan), 0,5* | **150 000** | **150 000** |
| 78725 Reprises sur amortissements dérogatoires | 10 000 | |
| CH_ID Charge d'impôt différé (30 000 × 25 %) | 7 500 | |
| RES_CR Résultat | 22 500 | |
| 68725 Dotations aux amortissements dérogatoires | | 40 000 |
| *C1R – Annulation de la dotation et de la reprise de 2026 (compte de résultat), 0,5* | **40 000** | **40 000** |

CALENVIS étant détenue à 100 %, l'incidence revient en totalité au groupe.

**Réponses tolérées** : comptes 6872 et 7872 ; écriture de bilan en deux écritures (ouverture, exercice).

**Erreurs fréquentes** : porter le solde de clôture en réserves ; inverser le sens de l'incidence de l'exercice ; oublier l'impôt différé ou le calculer sur la seule dotation (`JUR-F05`, `JUR-G06`).

**Références** : ANC 2020-01, art. 272-1, 272-8 [V p. 53, 57] ; F04 R1, § 21.1.

---

### 1.7 Crédit-bail de l'élévateur à bateaux (4,5 pts)

**Justification (1).** Dans les comptes consolidés, les contrats de crédit-bail **sont comptabilisés** chez le preneur sous forme d'une immobilisation et d'un emprunt, et, au compte de résultat, d'une dotation aux amortissements et d'une charge financière ; le règlement ne laisse pas d'option [V art. 272-2, p. 53 ; F04 R2, § 22.1]. Le contrat de CALENVIS en relève : l'option d'achat à 1 €, dont la levée est hautement probable dès l'origine, rend le transfert de propriété hautement probable. Le bien est donc amorti sur sa **durée d'utilisation de dix ans** (manuel), et non sur la durée du contrat : 600 000 / 10 = **60 000 €** par an. La redevance est ventilée selon le tableau du crédit-bailleur en intérêts et remboursement de la dette. Les redevances ayant été déduites fiscalement, le bien et la dette ont une base fiscale nulle : l'écart entre la valeur nette et la dette est une différence imposable, d'où un **impôt différé passif** [V art. 272-8 ; S F04 § 22.1, § 27.1].

**Tableau des incidences (1,5)**

| | Exercice 2025 (réserves) | Exercice 2026 (résultat) | Clôture au 31/12/2026 |
|---|---:|---:|---:|
| Redevance annulée | + 114 457 | + 114 457 | |
| Dotation aux amortissements | – 60 000 | – 60 000 | Élévateur 600 000 – 120 000 = **480 000** |
| Intérêts | – 24 000 | – 20 382 | Dette **415 468** |
| Incidence avant impôt | **+ 30 457** | **+ 34 075** | **+ 64 532** (480 000 – 415 468) |
| Impôt différé passif (25 %) | – 7 614 | – 8 519 | – 16 133 |
| **Net** | **+ 22 843** | **+ 25 556** | + 48 399 |

Contrôle : la dette au 31/12/2026 est 600 000 – 90 457 – 94 075 = 415 468 € ; 22 843 + 25 556 = 48 399 = 64 532 – 16 133.

**Écritures (2)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2154 Matériels industriels – élévateur à bateaux | 600 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels (60 000 × 2) | | 120 000 |
| 168 Autres emprunts et dettes assimilées – dette de crédit-bail | | 415 468 |
| IDP Impôt différé passif (64 532 × 25 %) | | 16 133 |
| RSV.CALENVIS Réserves CALENVIS (30 457 × 75 %) | | 22 843 |
| RST.CALENVIS Résultat CALENVIS (34 075 × 75 %) | | 25 556 |
| *C2 – Retraitement du crédit-bail (bilan), 1,25* | **600 000** | **600 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 60 000 | |
| 6611 Intérêts des emprunts et dettes | 20 382 | |
| CH_ID Charge d'impôt différé (34 075 × 25 %) | 8 519 | |
| RES_CR Résultat | 25 556 | |
| 6122 Crédit-bail mobilier (redevance de 2026) | | 114 457 |
| *C2R – Redevance de 2026 remplacée (compte de résultat), 0,75* | **114 457** | **114 457** |

La redevance payée de 114 457 € devient, dans les comptes consolidés, 20 382 € de charge financière et 94 075 € de remboursement de la dette.

**Réponses tolérées** : dette au compte 164, 1681 ou 1687 ; amortissements au compte 28154 ; écriture de bilan présentée en deux temps (ouverture, exercice), si les montants de clôture sont justes.

**Erreurs fréquentes** : amortir sur six ans malgré la levée hautement probable de l'option ; porter en résultat de 2026 l'incidence cumulée ; inscrire la dette d'origine (600 000 €) ou celle d'ouverture ; oublier l'impôt différé ou en faire un actif ; recalculer les intérêts au lieu d'utiliser le tableau fourni (`JUR-F05`, `JUR-F07`, `JUR-G06`).

**Références** : ANC 2020-01, art. 272-2, 272-8 [V p. 53, 57] ; F04 R2, § 22.1, § 27.1.

---

### 1.8 Opérations internes (4,5 pts)

#### Dépréciations des titres et de l'avance de QUILVÉNOR Náutica

**Justification et calcul (1,25).** En intégration globale, les pertes de QUILVÉNOR Náutica figurent déjà dans le résultat consolidé, par le cumul de ses comptes ; les dépréciations constituées par QUILVÉNOR en raison de ces pertes les compteraient une seconde fois. Le règlement impose d'éliminer en totalité les dotations aux dépréciations des titres des entités consolidées et celles constituées en raison des pertes des entités contrôlées [V art. 251-2, p. 45 ; F04 R14] ; le manuel vise expressément les créances sur les sociétés consolidées. L'avance elle-même est d'ailleurs éliminée (ci-dessous) : le groupe ne peut déprécier une créance sur lui-même.

| | Ouverture (réserves) | Exercice 2026 (résultat) | Clôture (bilan) |
|---|---:|---:|---:|
| Titres (2025, non déductible) | + 100 000 | — | + 100 000 |
| Avance (2026, déduite) | — | + 120 000 | + 120 000 |
| Impôt différé passif (25 % de la seule dépréciation déduite) | — | – 30 000 | – 30 000 |
| **Net** | **+ 100 000** | **+ 90 000** | + 190 000 |

La dépréciation de l'avance, déduite, a réduit la base fiscale de la créance (180 000 €), alors que sa valeur consolidée n'est plus dépréciée : différence imposable, impôt différé passif de 30 000 €. La dépréciation des titres n'ayant pas été déduite, son élimination ne crée aucune différence : pas d'impôt différé [V art. 272-8 ; hypothèses de l'annexe 1.5]. L'élimination porte sur les comptes de QUILVÉNOR : tout revient au groupe.

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2961 Dépréciations des titres de participation | 100 000 | |
| 4951 Dépréciations des comptes du groupe | 120 000 | |
| IDP Impôt différé passif (120 000 × 25 %) | | 30 000 |
| RSV.QUILVENOR Réserves QUILVÉNOR | | 100 000 |
| RST.QUILVENOR Résultat QUILVÉNOR (120 000 × 75 %) | | 90 000 |
| *C3 – Élimination des dépréciations (bilan), 0,5* | **220 000** | **220 000** |
| CH_ID Charge d'impôt différé | 30 000 | |
| RES_CR Résultat | 90 000 | |
| 6866 Dotations pour dépréciation des éléments financiers | | 120 000 |
| *C3R – Annulation de la dotation de 2026 (compte de résultat), 0,5* | **120 000** | **120 000** |

**Avance et intérêts (0,5).** Créance et dette réciproques, produits et charges réciproques, éliminés en totalité, sans incidence sur le résultat [V art. 251-1, p. 45].

| Compte | Débit | Crédit |
|---|---:|---:|
| 451.NAUTICA Groupe – avance reçue de QUILVÉNOR | 300 000 | |
| 451.QUILVENOR Groupe – avance consentie à QUILVÉNOR Náutica | | 300 000 |
| *C4 – Élimination de l'avance (bilan)* | **300 000** | **300 000** |
| 768 Autres produits financiers (QUILVÉNOR) | 6 000 | |
| 6615 Intérêts des comptes courants et des dépôts créditeurs (QUILVÉNOR Náutica) | | 6 000 |
| *C4R – Élimination des intérêts (300 000 × 2 %) (compte de résultat)* | **6 000** | **6 000** |

#### Hivernage : comptes réciproques non concordants

**Analyse (0,75).** Les créances, dettes, produits et charges réciproques doivent s'éliminer pour des montants égaux [V art. 251-1]. Écart : 24 000 – 18 000 = **6 000 €**, une facture du 30/12/2026 pour des prestations exécutées en décembre, non enregistrée par SÉCAVEL. L'erreur est chez SÉCAVEL, débitrice, dont les comptes arrêtés omettent une charge de 2026 : sa liasse est corrigée (manuel). La correction constate une charge à payer de 6 000 €, que SÉCAVEL ne déduira qu'en 2027 : base fiscale nulle, dette consolidée de 6 000 € : **impôt différé actif** de 1 500 € [V art. 272-8 ; S F04 § 27.2]. Incidence nette : **– 4 500 €** sur le résultat de SÉCAVEL, donc partagée entre le groupe (48 %, – 2 160 €) et les minoritaires (52 %, – 2 340 €) au partage (question 1.10 b). Une élimination limitée aux 18 000 € laisserait 6 000 € de créance de CALENVIS sur une société du groupe, et le produit de 6 000 € de CALENVIS dans le chiffre d'affaires consolidé sans charge en face.

**Écritures (correction 0,5 ; éliminations 0,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.SECAVEL Résultat SÉCAVEL (6 000 × 75 %) | 4 500 | |
| IDA Impôt différé actif (6 000 × 25 %) | 1 500 | |
| 408.SECAVEL Fournisseurs – factures non parvenues (CALENVIS) | | 6 000 |
| *C5 – Correction de la liasse de SÉCAVEL (bilan)* | **6 000** | **6 000** |
| 604 Achats d'études et prestations de services (SÉCAVEL) | 6 000 | |
| CH_ID Produit d'impôt différé (6 000 × 25 %) | | 1 500 |
| RES_CR Résultat | | 4 500 |
| *C5R – Charge d'hivernage de décembre (compte de résultat)* | **6 000** | **6 000** |
| 401.SECAVEL Fournisseurs – dette envers CALENVIS | 18 000 | |
| 408.SECAVEL Fournisseurs – factures non parvenues | 6 000 | |
| 411.CALENVIS Clients – créance sur SÉCAVEL | | 24 000 |
| *C6 – Élimination des soldes réciproques (bilan)* | **24 000** | **24 000** |
| 706 Prestations de services (CALENVIS) | 80 000 | |
| 604 Achats d'études et prestations de services (SÉCAVEL, après correction) | | 80 000 |
| *C6R – Élimination des prestations d'hivernage (compte de résultat)* | **80 000** | **80 000** |

Les prestations, consommées en 2026, ne laissent aucune marge dans un actif du groupe : l'élimination de 80 000 € ne modifie pas le résultat consolidé ; seule la correction de la liasse (– 4 500 €) et l'élimination des dépréciations (+ 90 000 €) l'affectent.

**Réponses tolérées** : correction de la liasse sans impôt différé, si le candidat pose l'hypothèse d'une déduction en 2026 et en tire les conséquences (0,25 non attribué) ; dette de SÉCAVEL corrigée au compte 401.

**Erreurs fréquentes** : n'éliminer que 18 000 € ou constater l'écart en charge de CALENVIS ; calculer un impôt différé sur la dépréciation des titres ; laisser l'avance et sa dépréciation au bilan consolidé ; imputer la correction au groupe seul (`JUR-G01`, `JUR-F04`).

**Références** : ANC 2020-01, art. 251-1, 251-2, 272-8 [V p. 45, 57] ; F04 R14, § 27.2.

---

### 1.9 Entrée de SÉCAVEL (7 pts)

#### a. Coût d'acquisition, actif net réévalué, écart d'acquisition et minoritaires (3,5 pts)

| | Montant |
|---|---:|
| Prix des 6 000 actions ordinaires | 2 880 000 |
| Frais d'acquisition nets d'impôt (60 000 × 75 %) | 45 000 |
| **Coût d'acquisition (1)** | **2 925 000** |
| Capital | 1 250 000 |
| Réserves (dont résultat de 2025) | 2 350 000 |
| Écart d'évaluation du terrain | + 800 000 |
| Impôt différé passif (800 000 × 25 %) | – 200 000 |
| **Actif net réévalué au 01/01/2026 (1)** | **4 200 000** |
| Quote-part acquise (48 % × 4 200 000) | 2 016 000 |
| **Écart d'acquisition (1)** | **909 000** |
| **Intérêts minoritaires à l'entrée (52 % × 4 200 000) (0,5)** | **2 184 000** |

- Le coût d'acquisition comprend la rémunération remise au vendeur **et les coûts directement imputables, nets de l'économie d'impôt** (honoraires d'avocats et d'évaluateurs) [V art. 231-2, 231-3, p. 20 ; F05 § 1.1].
- Les actifs et passifs identifiables sont évalués en totalité à leur valeur d'entrée, impôt différé compris [V art. 232-1, p. 24 ; F05 § 1.2] ; l'écart d'acquisition ne porte que sur la part de l'acquéreur, calculée sur le capital (48 %), et non sur les droits de vote [V art. 231-9 ; F05 § 1.3] ; les minoritaires, dont le fonds titulaire des actions de préférence, sont calculés sur l'actif net réévalué [V art. 232-1].

#### b. Suivi de l'écart d'acquisition ; terrain et frais (3,5 pts)

**Écart d'acquisition non amorti (1,25).** La durée d'utilisation, limitée ou non, résulte d'une analyse documentée des aspects techniques, économiques et juridiques de l'opération ; une durée non limitée conduit à ne pas amortir l'écart, dont la valeur nette comptable est comparée au moins une fois par exercice à sa valeur actuelle [V art. 231-11 et IR3, p. 23 ; F05 § 1.3, § 9]. Ici, la clientèle renouvelée chaque année, l'emplacement et la convention d'usage de la cale, sans terme et renouvelée tacitement, ne fixent **aucune limite prévisible** : l'écart de 909 000 € **n'est pas amorti** ; aucune perte de valeur n'est à constater en 2026 (annexe 1.6) ; il reste inscrit pour 909 000 €, sans impôt différé (manuel). La durée n'est pas un choix de commodité : un horizon juridique ou contractuel borné (autorisation à échéance fixe) aurait imposé un amortissement [S F05 § 9].

**Écart d'évaluation du terrain (0,75).** Terrain non amortissable : aucun amortissement de l'écart ; impôt différé passif maintenu tant que le terrain est détenu.

| Compte | Débit | Crédit |
|---|---:|---:|
| 211 Terrains | 800 000 | |
| IDP Impôt différé passif (800 000 × 25 %) | | 200 000 |
| RSV.SECAVEL Réserves SÉCAVEL, à la date d'acquisition | | 600 000 |
| *C7 – Écart d'évaluation du terrain (bilan)* | **800 000** | **800 000** |

**Frais d'acquisition (1,5).** QUILVÉNOR les a passés en charges et déduits : en consolidation, ils sont retirés du résultat et incorporés au coût des titres pour leur montant net d'impôt ; l'économie d'impôt, qui a réduit l'impôt exigible de QUILVÉNOR, est rattachée au coût des titres : la charge d'impôt consolidée augmente de 15 000 € (0,5).

| Compte | Débit | Crédit |
|---|---:|---:|
| 261.QUILVENOR Titres de participation SÉCAVEL (60 000 × 75 %) | 45 000 | |
| RST.QUILVENOR Résultat QUILVÉNOR | | 45 000 |
| *C8 – Frais incorporés au coût des titres (bilan), 0,5* | **45 000** | **45 000** |
| 695 Impôts sur les bénéfices (économie d'impôt incorporée au coût des titres) | 15 000 | |
| RES_CR Résultat | 45 000 | |
| 6226 Honoraires | | 60 000 |
| *C8R – Annulation des frais et de l'économie d'impôt (compte de résultat), 0,5* | **60 000** | **60 000** |

L'écart d'acquisition est inscrit par l'élimination des titres (C11, question 1.10 b).

**Réponses tolérées** : frais incorporés directement dans l'écriture d'élimination des titres ; écart d'évaluation intégré à cette écriture.

**Erreurs fréquentes** : coût limité au prix (écart de 864 000 €) ou frais retenus bruts (écart de 924 000 €) ; quote-part calculée à 60 % (écart de 405 000 €) ; écart calculé sur les capitaux propres comptables (2 925 000 – 48 % × 3 600 000 = 1 197 000 €) ; terrain réévalué à 48 % ; écart amorti sur dix ans « par défaut » malgré l'analyse ; calcul d'une valeur actuelle non demandé (`JUR-G02`, `JUR-G04`, `JUR-F07`).

**Références** : ANC 2020-01, art. 211-10, 231-2, 231-3, 231-9, 231-11, 232-1, 272-8, 272-10 [V p. 16-24, 57-58] ; F05 § 1.1 à § 1.3, § 9.

---

### 1.10 Partage et capitaux propres consolidés (8,5 pts)

#### a. QUILVÉNOR, CALENVIS et QUILVÉNOR Náutica (2,5 pts)

**QUILVÉNOR retraitée (0,5)**

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 6 400 000 | 1 100 000 |
| C3 Dépréciations éliminées | + 100 000 | + 90 000 |
| C8 Frais d'acquisition incorporés aux titres | | + 45 000 |
| **QUILVÉNOR retraitée** | **6 500 000** | **1 235 000** |

Le capital de QUILVÉNOR (5 000 000 €) est le capital consolidé ; l'élimination des intérêts (C4R) est sans incidence sur son résultat.

**CALENVIS (0,5)** : réserves retraitées 2 600 000 + 90 000 (C1) + 22 843 (C2) = **2 712 843 €** ; résultat retraité 520 000 + 22 500 (C1) + 25 556 (C2) = **568 056 €**, entièrement au groupe ; après élimination des titres (1 000 000 €), réserves du groupe 2 712 843 €.

**QUILVÉNOR Náutica (0,5)** : aucun retraitement ; capital 100 000 €, réserves – 160 000 €, résultat – 150 000 € ; après élimination des titres pour leur **valeur brute** (100 000 €, la dépréciation étant éliminée en C3) : réserves du groupe **– 160 000 €**, résultat **– 150 000 €**. Les pertes de la filiale diminuent les capitaux propres consolidés au lieu des dépréciations.

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.CALENVIS Capital CALENVIS | 1 000 000 | |
| RSV.CALENVIS Réserves CALENVIS retraitées | 2 712 843 | |
| RST.CALENVIS Résultat CALENVIS retraité | 568 056 | |
| 261.QUILVENOR Titres de participation CALENVIS | | 1 000 000 |
| RSV_G Réserves consolidées – part du groupe | | 2 712 843 |
| RST_G Résultat consolidé – part du groupe | | 568 056 |
| *C9 – Élimination des titres CALENVIS (bilan), 0,5* | **4 280 899** | **4 280 899** |
| CAP_ELIM.NAUTICA Capital QUILVÉNOR Náutica | 100 000 | |
| RSV_G Réserves consolidées – part du groupe | 160 000 | |
| RST_G Résultat consolidé – part du groupe | 150 000 | |
| 261.QUILVENOR Titres de participation QUILVÉNOR Náutica (valeur brute) | | 100 000 |
| RSV.NAUTICA Réserves QUILVÉNOR Náutica (solde débiteur) | | 160 000 |
| RST.NAUTICA Résultat QUILVÉNOR Náutica (perte) | | 150 000 |
| *C10 – Élimination des titres QUILVÉNOR Náutica (bilan), 0,5* | **410 000** | **410 000** |

#### b. Partage de SÉCAVEL (2,5 pts)

**Capitaux propres retraités au 31/12/2026 (0,5)** : capital 1 250 000 € ; réserves 2 350 000 + 600 000 (C7) = 2 950 000 €, soit **4 200 000 €**, l'actif net réévalué d'entrée (aucun dividende) ; résultat 400 000 – 4 500 (C5) = **395 500 €**.

**Partage (1)**

| | Total | Groupe 48 % | Minoritaires 52 % |
|---|---:|---:|---:|
| Capital et réserves retraités | 4 200 000 | 2 016 000 | 2 184 000 |
| Élimination des titres (2 880 000 + 45 000) | | – 2 925 000 | |
| Écart d'acquisition | | + 909 000 | |
| **Réserves** | | **0** | **2 184 000** |
| Résultat individuel | 400 000 | 192 000 | 208 000 |
| Facture d'hivernage (C5) | – 4 500 | – 2 160 | – 2 340 |
| **Résultat retraité** | **395 500** | **189 840** | **205 660** |

Les réserves du groupe sont nulles : SÉCAVEL, acquise le 01/01/2026, n'apporte au groupe aucune réserve antérieure à l'entrée. Intérêts minoritaires au 31/12/2026 : 2 184 000 + 205 660 = **2 389 660 €**.

**Écriture (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.SECAVEL Capital SÉCAVEL | 1 250 000 | |
| RSV.SECAVEL Réserves SÉCAVEL retraitées | 2 950 000 | |
| RST.SECAVEL Résultat SÉCAVEL retraité | 395 500 | |
| EA Écart d'acquisition de SÉCAVEL | 909 000 | |
| 261.QUILVENOR Titres de participation SÉCAVEL (2 880 000 + 45 000) | | 2 925 000 |
| RSV_M Intérêts minoritaires – capital et réserves (52 % × 4 200 000) | | 2 184 000 |
| RST_G Résultat consolidé – part du groupe (48 % × 395 500) | | 189 840 |
| RST_M Intérêts minoritaires – résultat (52 % × 395 500) | | 205 660 |
| *C11 – Élimination des titres SÉCAVEL et partage (bilan)* | **5 504 500** | **5 504 500** |

#### c. Mise en équivalence de BORDÉLAN (1,5 pt)

- **Valeur des titres mis en équivalence** : 25 % × 1 200 000 = **300 000 €** ; aucun écart d'acquisition (créée sans écart) [V art. 221-4, 262-2, p. 19, 49 ; F05 § 4].
- **Quote-part de résultat** : 25 % × 160 000 = **40 000 €**, sur la ligne « résultat net lié aux entités mises en équivalence » [V art. 262-3].
- **Réserves du groupe** : 25 % × (600 000 + 440 000) – 150 000 = **110 000 €** (soit 300 000 – 150 000 – 40 000) *(1 pour ces trois montants)*.

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence (25 % × 1 200 000) | 300 000 | |
| 261.QUILVENOR Titres de participation BORDÉLAN | | 150 000 |
| RSV_G Réserves consolidées – part du groupe | | 110 000 |
| RST_G Résultat consolidé – part du groupe | | 40 000 |
| *C12 – Mise en équivalence de BORDÉLAN (bilan), 0,25* | **300 000** | **300 000** |
| RES_CR Résultat | 40 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence | | 40 000 |
| *C12R – Quote-part de résultat de BORDÉLAN (compte de résultat), 0,25* | **40 000** | **40 000** |

#### d. Capitaux propres consolidés au 31/12/2026 (2 pts)

| | Réserves | Résultat | Minoritaires (réserves + résultat) |
|---|---:|---:|---:|
| QUILVÉNOR retraitée | 6 500 000 | 1 235 000 | |
| CALENVIS | 2 712 843 | 568 056 | |
| QUILVÉNOR Náutica | – 160 000 | – 150 000 | |
| SÉCAVEL (après écart d'acquisition) | 0 | 189 840 | 2 184 000 + 205 660 |
| BORDÉLAN | 110 000 | 40 000 | |
| **Total** | **9 162 843** *(0,5)* | **1 882 896** *(0,5)* | **2 389 660** *(0,5)* |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital | 5 000 000 |
| Réserves consolidées | 9 162 843 |
| Résultat net part du groupe | 1 882 896 |
| **Capitaux propres part du groupe** *(0,25)* | **16 045 739** |
| **Intérêts minoritaires** (dont résultat 205 660) | **2 389 660** |
| Capitaux propres de l'ensemble | 18 435 399 |
| **Résultat net de l'ensemble consolidé** (1 882 896 + 205 660) *(0,25)* | **2 088 556** |

Contrôle par l'actif net : capitaux propres individuels (12 500 000 + 4 270 000 – 210 000 + 4 000 000 = 20 560 000) – impôt différé sur les dérogatoires 37 500 + crédit-bail net 48 399 + dépréciations éliminées nettes 190 000 – facture nette 4 500 + terrain net 600 000 + frais nets 45 000 – titres éliminés (1 000 000 + 100 000 + 2 925 000 + 150 000) + titres mis en équivalence 300 000 + écart d'acquisition 909 000 = **18 435 399 €**. Contrôle du résultat de l'ensemble : résultats individuels (1 100 000 + 520 000 – 150 000 + 400 000) + 22 500 + 25 556 + 90 000 + 45 000 – 4 500 + 40 000 = 2 088 556 €.

**Réponses tolérées** : réserves et résultat consolidés présentés sur une seule ligne (11 045 739 €) avec la mention du résultat ; écart d'acquisition présenté séparément des réserves de SÉCAVEL, si le total est juste.

**Erreurs fréquentes** : partager le résultat individuel de SÉCAVEL sans la correction de la facture ; calculer les minoritaires sur 40 % ; éliminer les titres de QUILVÉNOR Náutica pour leur valeur nette (zéro) en gardant les dépréciations ; inclure les intérêts minoritaires dans les capitaux propres part du groupe ; oublier les réserves de BORDÉLAN (`JUR-G03`, `JUR-G04`, `JUR-F04`).

**Références** : ANC 2020-01, art. 221-2, 221-4, 231-9, 232-1, 262-2, 262-3, 281-1 [V p. 18-24, 49, 66] ; F05 § 3, § 4 ; F14 § 1.2.

---

### 1.11 Comptes consolidés et annexe (5 pts)

#### a. Documents et informations de l'annexe (3 pts)

- **Documents (0,5).** Les comptes consolidés comprennent des **états de synthèse** (bilan et compte de résultat consolidés) et une **annexe**, qui forment un **tout indissociable** [V art. 111-4, p. 8 ; F14 § 1.1]. Le tableau des flux de trésorerie et l'analyse de la variation des capitaux propres figurent dans l'annexe [V art. 282-26, 282-41 ; F14 § 1.1]. L'annexe mentionne le règlement ANC comme cadre, donne les chiffres de 2026 et de 2025 et ne fournit pas les informations non significatives [V art. 282-1, p. 74 ; F14 § 1.4, § 23].
- **Périmètre (0,75).** Nom et siège de CALENVIS, QUILVÉNOR Náutica, SÉCAVEL et BORDÉLAN, fraction du capital détenue et méthode [V art. 282-3, p. 75 ; F14 § 19], et les critères retenus [V art. 282-4] ; pour SÉCAVEL, la note donne **48 % du capital et 60 % des droits de vote** et explique l'écart par les actions de préférence sans droit de vote : le lecteur comprend à la fois l'intégration globale et la part des minoritaires (52 %) [S F14 § 23]. Aucune justification particulière n'est requise pour BORDÉLAN (influence notable au-delà de 20 %).
- **Méthodes (0,5).** Méthodes retenues lorsqu'un choix est possible et significatif [V art. 282-2, p. 75] : approche directe, élimination des provisions réglementées, retraitement du crédit-bail et durée d'amortissement des biens dont la levée d'option est hautement probable, détermination de la durée d'utilisation des écarts d'acquisition, impôts différés ; les comptes de 2025 n'incluant pas SÉCAVEL, l'annexe signale ce qui empêche la comparaison des postes.
- **Entrée de SÉCAVEL et écart d'acquisition (0,5).** Coût d'acquisition (2 925 000 €, frais compris) et montant de l'écart (909 000 €), modalités de détermination de la valeur d'entrée du terrain et de la **durée d'utilisation non limitée** de l'écart, avec ses justifications (clientèle, emplacement, convention d'usage de la cale sans terme) ; incidence de l'entrée sur les postes, chiffre d'affaires et résultat de SÉCAVEL [V art. 282-7, p. 76-77 ; F14 § 19, § 22] ; ventilation des écarts amortis et non amortis et durée d'utilisation [V art. 282-22, p. 83].
- **Crédit-bail (0,25).** Montants inscrits en immobilisation (600 000 €), amortissements (120 000 €), dotation (60 000 €), dette (415 468 €), variation de la dette (509 543 € – 94 075 € remboursés ; 20 382 € de charge financière) et échéances des paiements [V art. 282-25, p. 84 ; F14 § 20].
- **Engagements (0,5).** Engagements donnés et reçus ventilés par nature [V art. 282-30, p. 87]. La caution de QUILVÉNOR sur l'emprunt de QUILVÉNOR Náutica est un engagement **réciproque, éliminé** : l'emprunt de 450 000 € figure déjà au passif consolidé ; elle n'est pas présentée parmi les engagements donnés du groupe [V art. 251-1, p. 45 ; S F14 § 23].

#### b. Présentation au bilan consolidé (2 pts)

| Poste du bilan consolidé (modèle de l'ANC) | Montant au 31/12/2026 |
|---|---:|
| Actif immobilisé – immobilisations incorporelles, **dont écarts d'acquisition positifs** | 909 000 |
| Actif immobilisé – **titres mis en équivalence** (BORDÉLAN) | 300 000 |
| Actif circulant – autres créances et comptes de régularisation, **dont impôts différés actifs** | néant |
| **Capitaux propres (part du groupe)** : capital 5 000 000 ; réserves et résultat consolidés 11 045 739 (dont résultat 1 882 896) | **16 045 739** |
| **Intérêts minoritaires** (rubrique distincte, entre les capitaux propres et les dettes) | **2 389 660** |
| Dettes – autres dettes et comptes de régularisation, **dont impôts différés passifs** (QUILVÉNOR 30 000 ; CALENVIS 37 500 + 16 133 = 53 633 ; SÉCAVEL 200 000 – 1 500 = 198 500) | 282 133 |

- **Capitaux propres et minoritaires (1).** Le capital consolidé est celui de QUILVÉNOR ; les intérêts minoritaires forment une rubrique distincte des capitaux propres part du groupe [V art. 281-1, p. 66 ; F14 § 1.2], à la différence des IFRS (question 1.4).
- **Écart d'acquisition et titres mis en équivalence (0,5).** L'écart de SÉCAVEL figure parmi les immobilisations incorporelles ; la participation dans BORDÉLAN remplace ses titres de participation par sa valeur d'équivalence [V art. 281-1 ; F14 § 1.2].
- **Impôts différés (0,5).** Présentés pour leur solde net par entité fiscale (chaque société, sans intégration fiscale) : l'actif de 1 500 € de SÉCAVEL (facture) est compensé avec son passif de 200 000 € (terrain) ; aucun impôt différé actif au bilan ; passif de 282 133 € [V art. 272-14, p. 59 ; art. 281-1, notes (4) et (5) ; F04 § 1]. La compensation ne joue qu'à la présentation : l'écriture C5 garde son impôt différé actif.

**Réponses tolérées** : dette de crédit-bail mentionnée parmi les emprunts et dettes financières.

**Erreurs fréquentes** : présenter les intérêts minoritaires dans les capitaux propres part du groupe ; mentionner la caution intragroupe parmi les engagements donnés ; présenter sans compensation l'actif et le passif d'impôt différé de SÉCAVEL, ou compenser ceux de sociétés différentes ; ne donner que le pourcentage de capital de SÉCAVEL ; demander l'information sur les secteurs comme une obligation de ce groupe (`JUR-F07`).

**Références** : ANC 2020-01, art. 111-4, 251-1, 281-1, 282-1 à 282-4, 282-7, 282-22, 282-25, 282-26, 282-30, 282-41 [V p. 8, 45, 66, 74-87, 90] ; F14 § 1.1, § 1.2, § 1.4, § 19, § 20, § 22, § 23.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption, effets, comparaison avec l'achat des actions ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : conditions, PIONVEL, engagements de ZÉPHIRANE, sort fiscal du boni | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Contrôle distinct, fusion à l'envers, valeur comptable ; détention directe par la famille ROZENNEC | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2,5 |
| 2.4 Valeurs d'échange, parité, actions à rémunérer et à émettre, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.5 Soulte, plafond légal, équité ; conseil sur la demande initiale | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.6 Valeur globale et composition des apports, quotes-parts, prime de fusion | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2 |
| 2.7 Boni, résultats accumulés non distribués, ventilation et analyse | `1.2.e` Calculer et analyser le boni ou mali de fusion | 3,5 |
| 2.8 a) ZÉPHIRANE : capital, prime, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 2,25 |
| 2.8 b) PIONVEL : transmission, droits et règlement | `1.3.a` | 1,75 |
| 2.9 Annulation des actions PIONVEL et boni | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2,5 |
| 2.10 Note à M. LÉVÉNEZ | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1 |
| **Total** | | **25** |

---

### 2.1 Fusion-absorption ou achat des actions de ROZENNEC Participations (2 pts)

- *Fusion-absorption (0,75 pt).* ZÉPHIRANE, société existante, reçoit tout le patrimoine de PIONVEL [V C. com. L. 236-1, al. 1, F01 § 1]. PIONVEL est **dissoute sans liquidation** ; son actif et son passif passent à ZÉPHIRANE **à titre universel**, dans l'état où ils se trouvent le 1er avril 2027 [V C. com. L. 236-3, I, F01 § 1] : l'atelier et l'entrepôt de Questembert, les machines, les stocks, les créances, la trésorerie, l'emprunt et les autres dettes sont transmis en bloc, sans être cédés un à un. ZÉPHIRANE **augmente son capital** pour rémunérer l'associé de PIONVEL autre qu'elle-même : ROZENNEC Participations devient associée de ZÉPHIRANE et reçoit une soulte en espèces [V L. 236-1, al. 3, et L. 236-3, I]. ZÉPHIRANE ne reçoit pas ses propres actions pour les 9 000 actions PIONVEL qu'elle détient : ces actions sont annulées (renonciation) [V L. 236-3, II, 1°, F01 § 5.1].
- *Achat des actions (0,75 pt).* Un achat de titres n'est pas une restructuration au sens du titre VII : ZÉPHIRANE paierait un **prix en numéraire** à ROZENNEC Participations, qui sortirait du capital ; PIONVEL **subsisterait** comme filiale (à 100 %) avec son patrimoine, et ZÉPHIRANE inscrirait seulement des titres de participation. Au prix de la valeur retenue par le traité, 70 % × 12 150 000 = **8 505 000 €**, à comparer aux 390 000 € de disponibilités de ZÉPHIRANE (annexe 2.5) : l'achat supposerait un financement considérable ; il est en outre exclu par ROZENNEC Participations, qui ne veut pas vendre (annexe 2.2). La fusion, elle, rémunère les apports **en actions** (et en une soulte limitée), sans endettement, mais elle fait entrer ROZENNEC Participations au capital de ZÉPHIRANE (2.4).
- *Effets pour les associés (0,25 pt).* Dans la fusion, la famille LÉVÉNEZ reste associée de ZÉPHIRANE mais n'en détient plus que 41,67 % (2.4) ; dans l'achat, elle garderait 100 % du capital.
- *Texte comptable (0,25 pt).* La fusion est enregistrée dans les comptes individuels des deux sociétés selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié) [V art. 710-1 et 710-2, F01 § 1]. Les aspects juridiques du traité (calendrier, décisions des associés) n'entrent pas dans la mission : aucun avis n'est attendu.

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions (0,5 pt).* Les deux sociétés participantes sont passibles de l'IS [V CGI art. 210 C-1, F02 § 1]. PIONVEL transmet tout son patrimoine, lors de sa dissolution sans liquidation, à une société préexistante, contre des actions de celle-ci et une **soulte qui ne dépasse pas 10 % de la valeur nominale des actions attribuées** (105 000 € pour un plafond de 140 000 €, 2.5) [V CGI art. 210-0 A, I, 1° a, F02 § 1] ; la renonciation de ZÉPHIRANE à recevoir ses propres actions ne la fait pas sortir de la définition fiscale de la fusion [V même art., I, 3°]. Le motif économique (distribution, logistique et catalogue communs) écarte la présomption de fraude ou d'évasion fiscales [V même art., III]. Pour une fusion, le régime spécial s'applique sans agrément, sauf option pour le droit commun, à condition que l'absorbante prenne dans le traité les engagements requis [V BOI-IS-FUS-10-10-10 § 10 et 20, F02 § 1] : c'est le cas (annexe 2.3).
- *Conséquences pour PIONVEL (0,5 pt).* Les plus-values latentes sur ses éléments apportés, en particulier sur sa marque et sa clientèle non inscrites au bilan (annexe 2.4), **ne sont pas imposées** [V CGI art. 210 A-1, F02 § 2]. Son résultat du 1er janvier au 31 mars 2027 (180 000 €) est imposé immédiatement, l'impôt figurant déjà dans ses dettes fiscales [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2]. Elle n'a ni provision réglementée, ni déficit à transférer (annexe 2.4).
- *Engagements de ZÉPHIRANE (0,5 pt)* [V CGI art. 210 A-3, F02 § 2] :
  - reprendre à son passif les provisions de PIONVEL dont l'imposition est différée : à la valeur comptable, les dépréciations des stocks (80 000 €) et des créances (30 000 €), déduites chez PIONVEL, sont reprises avec les apports [V 210 A-3 a] ;
  - calculer la plus-value d'une cession future du terrain et des éléments incorporels non inscrits (marque, clientèle) d'après leur valeur fiscale chez PIONVEL (260 000 € pour le terrain, zéro pour la marque et la clientèle) [V 210 A-3 c] ;
  - biens amortissables (bâtiment, machines) : à la valeur comptable, aucune plus-value n'est constatée ; ZÉPHIRANE poursuit les amortissements sur les valeurs de PIONVEL et n'a rien à réintégrer [V F02 § 2 ter, F01 § 3.2] ; les stocks sont repris à leur valeur fiscale chez PIONVEL [V 210 A-3 e].
- *Boni sous le régime de faveur (0,75 pt).* La plus-value dégagée par ZÉPHIRANE à l'annulation des actions PIONVEL qu'elle détient (le boni, 740 000 €, 2.7) **n'est pas soumise à l'IS** [V CGI art. 210 A-1, al. 2, F02 § 2 bis]. La part comptabilisée en résultat financier, **660 000 €**, est **déduite extra-comptablement** du résultat fiscal de 2027 [V BOI-IS-FUS-10-50-20 § 1, F02 § 2 bis] ; la part inscrite en capitaux propres (80 000 €) ne passe pas par le résultat : aucun retraitement.
- *Boni sous le droit commun (0,25 pt).* La plus-value d'annulation serait **imposable** ; les actions PIONVEL, titres de participation détenus depuis 2015 (plus de deux ans), relèveraient du **régime des plus-values à long terme** des titres de participation [V BOI-IS-FUS-10-50-20 § 10 ; CGI art. 219, I-a quinquies, F02 § 2 bis et § 2 ter]. À titre indicatif : plus-value fiscale 1 440 000 – 700 000 = 740 000 € ; taux de 0 %, avec une quote-part de frais et charges de 12 % du montant brut, soit 88 800 € imposés à 25 % (22 200 €). PIONVEL serait en outre imposée sur ses plus-values latentes.

---

### 2.3 Contrôle, sens et base d'évaluation (2,5 pts)

- *Contrôle avant l'opération (0,75 pt).* ZÉPHIRANE détient 30 % des actions et des voix de PIONVEL et désigne un administrateur sur cinq : elle peut avoir une influence sur sa gestion, mais **ne la contrôle pas**. PIONVEL est contrôlée de manière exclusive par **ROZENNEC Participations** (70 % des voix, quatre administrateurs sur cinq) [V PCG art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. ZÉPHIRANE est contrôlée par la famille LÉVÉNEZ, des personnes physiques, dont il n'est pas tenu compte. Aucune des deux sociétés ne contrôle l'autre et elles ne sont pas sous le contrôle d'une même entité : l'opération est réalisée **sous contrôle distinct** [V art. 741-1 et IR 3, F01 § 2.1 et § 2.2 ; annexe 2.6].
- *Sens (0,75 pt).* L'actionnaire principal de l'absorbée, ROZENNEC Participations, est une **personne morale** ; après l'opération, il détient 14 000 actions ZÉPHIRANE sur 24 000, soit **58,33 %** (2.4) : il **prend le contrôle de l'absorbante**. La fusion est réalisée **à l'envers** : la cible est ZÉPHIRANE, l'absorbante ; l'initiatrice est PIONVEL (et sa société mère) [V art. 742-2, F01 § 2.2 ; recueil ANC, annexe, 3e cas, 3)]. La famille LÉVÉNEZ, qui ne détient plus que 41,67 %, ne compte pas dans l'analyse, mais la prise de contrôle par une personne morale suffit.
- *Base d'évaluation et réponse à M. LÉVÉNEZ (0,5 pt).* Sous contrôle distinct, une fusion à l'envers est évaluée à la **valeur comptable** [V art. 743-1, cas (3), F01 § 2.3] : ZÉPHIRANE reprend chaque actif et chaque passif pour sa valeur dans les comptes de PIONVEL [V art. 744-2, F01 § 3.2], soit 4 800 000 € (2.6). Économiquement, c'est PIONVEL et son actionnaire qui prennent le contrôle de ZÉPHIRANE : réévaluer les apports reviendrait à réévaluer le patrimoine de l'initiatrice, ce que le PCG exclut. La valeur de 12 150 000 € ne sert qu'à la **parité** [V art. 740-1, F01 § 1]. L'actif net comptable apporté couvre largement l'augmentation de capital : aucune exception ne conduit à la valeur réelle [V art. 743-3, F01 § 2.4].
- *Détention directe par la famille ROZENNEC (0,5 pt).* Les deux sociétés seraient contrôlées par des personnes physiques, sans lien de contrôle entre elles : l'opération resterait sous contrôle distinct ; le sens s'appréciant au niveau des seules personnes morales, la prise de contrôle de ZÉPHIRANE par des personnes physiques ne serait pas prise en compte et la fusion serait **réputée réalisée à l'endroit** [V IR 3 sous l'art. 741-1, recueil p. 390 ; annexe, 3e cas, 1), F01 § 2.2]. Les apports seraient évalués à la **valeur réelle** : chaque élément identifié à sa valeur réelle, y compris la marque et les impôts différés (provision pour impôts sur les plus-values des biens amortissables, sous le régime de faveur), et un fonds commercial pour l'écart résiduel [V art. 743-1, cas (4), et 744-1, F01 § 3.1 et § 3.3]. Le boni serait calculé sur la quote-part de cet actif net réel, et non plus sur l'actif net comptable : il serait nettement plus élevé, mais l'énoncé ne fournit pas les valeurs réelles de chaque élément.

---

### 2.4 Parité, actions émises et répartition du capital (3 pts)

- *Valeurs unitaires (0,5 pt).* ZÉPHIRANE : 6 000 000 / 10 000 = **600 €** ; PIONVEL : 12 150 000 / 30 000 = **405 €**.
- *Parité exacte (0,5 pt).* 405 / 600 = **27 / 40**, soit 0,675 action ZÉPHIRANE par action PIONVEL [V méthode du corrigé du sujet zéro, F01 § 4]. Le traité retient 2 pour 3 (0,6667), un peu moins, compensé par une soulte. La parité se calcule sur les valeurs fournies, bien que les apports soient comptabilisés à la valeur comptable [V PCG art. 740-1, F01 § 1].
- *Actions à rémunérer (0,5 pt).* ZÉPHIRANE renonçant pour ses 9 000 actions, seules les **21 000** actions de ROZENNEC Participations sont rémunérées [V F01 § 5.1].
- *Actions à émettre et augmentation de capital (0,75 pt).* 21 000 × 2 / 3 = **14 000 actions** ZÉPHIRANE ; augmentation de capital : 14 000 × 100 = **1 400 000 €**, capital porté à 2 400 000 € [V F01 § 4].
- *Répartition du capital (0,75 pt).*

| Associé | Avant : actions | Avant : part | Après : actions | Après : part du capital et des voix |
|---|---:|---:|---:|---:|
| Famille LÉVÉNEZ | 10 000 | 100 % | 10 000 | **41,67 %** |
| ROZENNEC Participations | – | – | 14 000 | **58,33 %** |
| **Total** | **10 000** | **100 %** | **24 000** | **100 %** |

La majorité passe à ROZENNEC Participations : c'est ce qui fait de l'opération une fusion à l'envers (2.3).

---

### 2.5 Soulte, plafond légal et équité ; demande initiale de Mme ROZENNEC (2 pts)

- *Montant (0,5 pt).* Par action PIONVEL rémunérée : 405 – 2/3 × 600 = 405 – 400 = **5 €** ; au total : 21 000 × 5 = **105 000 €**, versés à ROZENNEC Participations.
- *Contrainte légale (0,5 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 14 000 × 100 = **140 000 €**. 105 000 € ≤ 140 000 € : la soulte est **légale**, et la condition fiscale de 2.2 est remplie. Le plafond se calcule sur les actions ZÉPHIRANE remises, non sur les actions PIONVEL apportées.
- *Équité (0,5 pt).* ROZENNEC Participations reçoit 14 000 × 600 + 105 000 = **8 505 000 €** = 21 000 × 405 [V F01 § 4, équité]. Après l'opération, ZÉPHIRANE vaut 6 000 000 – 3 645 000 (participation annulée, comprise dans sa valeur pour 30 % × 12 150 000) + 12 150 000 (patrimoine reçu) – 105 000 (soulte) = **14 400 000 €** pour 24 000 actions, soit **600 €** par action : la valeur des actions de la famille LÉVÉNEZ est inchangée.
- *Demande initiale (0,5 pt).* Avec PIONVEL à 420 € par action et la parité de 2 pour 3, la soulte serait de 420 – 400 = 20 € par action, soit 21 000 × 20 = **420 000 €**, triple du plafond de 140 000 € : elle serait **illégale** et ferait sortir l'opération de la définition fiscale de la fusion [V L. 236-1, al. 3 ; CGI art. 210-0 A, I, 1° a, F02 § 1]. Même au plafond, la soulte ne paierait que 140 000 / 21 000 = 6,67 € par action : la seule adaptation possible est de **revoir la parité**. Ici, 420 / 600 = **7 / 10** exactement : 21 000 × 7 / 10 = **14 700 actions** (augmentation de capital de 1 470 000 €), **sans soulte** ; ROZENNEC Participations détiendrait alors 14 700 / 24 700 = 59,51 % du capital. Le conseil porte sur la rémunération : les valeurs, elles, relèvent de la négociation des parties.

---

### 2.6 Apports, quotes-parts et prime de fusion (2 pts)

- *Valeur globale et composition (1,25 pt).* À la valeur comptable, ZÉPHIRANE reprend les valeurs brutes, les amortissements et les dépréciations de PIONVEL [V art. 744-2, F01 § 3.2] :

| Éléments apportés | Valeur brute | Amortissements et dépréciations | Valeur d'apport |
|---|---:|---:|---:|
| Terrain | 260 000 | | 260 000 |
| Bâtiment | 1 800 000 | 720 000 | 1 080 000 |
| Machines | 1 450 000 | 870 000 | 580 000 |
| Stocks de bois et de fournitures | 640 000 | | 640 000 |
| Stocks de jeux finis | 1 120 000 | 80 000 | 1 040 000 |
| Clients | 1 380 000 | 30 000 | 1 350 000 |
| Disponibilités | 1 210 000 | | 1 210 000 |
| Total de l'actif apporté | 7 860 000 | 1 700 000 | 6 160 000 |
| Dettes prises en charge (emprunt 520 000, fournisseurs 470 000, organismes sociaux 160 000, dettes fiscales 210 000) | | | – 1 360 000 |
| **Actif net apporté (valeur globale des apports)** | | | **4 800 000** |

  L'actif net apporté égale les capitaux propres de PIONVEL (1 500 000 + 150 000 + 2 970 000 + 180 000). La marque et la clientèle, non inscrites au bilan de PIONVEL, ne sont pas apportées pour une valeur : aucun fonds commercial, aucune plus-value, aucune provision pour impôts. Barème : tableau (0,75), reprise des valeurs brutes, amortissements et dépréciations et absence de réévaluation (0,5).
- *Quotes-parts (0,25 pt).* Part rémunérée (ROZENNEC Participations, 70 %) : 70 % × 4 800 000 = **3 360 000 €** ; part non rémunérée (ZÉPHIRANE, 30 %) : **1 440 000 €**, comparée aux titres annulés (2.7) [V F01 § 5.1].
- *Prime de fusion (0,5 pt).* 3 360 000 – 1 400 000 (augmentation de capital) – 105 000 (soulte) = **1 855 000 €** [V F01 § 4].

---

### 2.7 Boni de fusion (3,5 pts)

- *Boni (1 pt).*

| Élément | Montant |
|---|---:|
| Quote-part de l'actif net comptable reçu correspondant à la participation (30 % × 4 800 000) | 1 440 000 |
| Valeur comptable des 9 000 actions PIONVEL (non dépréciées) | – 700 000 |
| **Boni** | **740 000** |

  L'actif net reçu, à hauteur de la participation, dépasse la valeur comptable des titres : l'écart positif est un boni [V PCG art. 745-1 et 745-2, F01 § 5.2 ; annexe 2.6].
- *Résultats accumulés non distribués (0,75 pt).* Le capital de PIONVEL n'a pas changé, ses associés ne lui ont fait aucun apport et ses capitaux propres n'ont connu aucun autre mouvement (annexe 2.5) : leur augmentation depuis le 1er janvier 2015 provient des seuls bénéfices conservés, les dividendes étant déjà sortis des capitaux propres. 4 800 000 – 2 600 000 = **2 200 000 €** ; quote-part de ZÉPHIRANE : 30 % × 2 200 000 = **660 000 €** [V F01 § 5.2 ; méthode de BOI-IS-FUS-10-50-20 § 20, F02 § 2 bis].
- *Ventilation (0,75 pt).* Résultat financier (compte 768) : **660 000 €**, quote-part des résultats accumulés et non distribués, inférieure au boni ; capitaux propres (compte 1042) : 740 000 – 660 000 = **80 000 €** [V art. 745-2, F01 § 5.2 ; conventions de l'annexe 2.7].
- *Analyse des deux parts (1 pt).*
  - Les **660 000 €** sont la part de ZÉPHIRANE dans les bénéfices que PIONVEL a réalisés depuis 2015 et conservés : ZÉPHIRANE ne les a jamais comptabilisés, puisqu'elle n'enregistre que les dividendes reçus (761). Ils deviennent un produit financier de 2027 ; les bénéfices distribués, déjà comptés en dividendes, en sont exclus, ce qui évite de compter deux fois le même bénéfice [V F01 § 5.2].
  - Les **80 000 €** ne viennent pas des résultats : ils correspondent à l'écart, existant dès 2015, entre la quote-part des capitaux propres acquise (30 % × 2 600 000 = 780 000 €) et le prix payé (700 000 €), consenti par un vendeur pressé de se retirer (annexe 2.5). Ce gain sur le prix d'achat n'est pas un bénéfice dégagé par PIONVEL : il rejoint les capitaux propres.
  - Le boni est calculé sur l'actif net **comptable** : il ne mesure pas la plus-value réelle de la participation, qui vaut 3 645 000 € pour un coût de 700 000 € ; la marque et la clientèle de PIONVEL n'apparaissent pas dans les comptes de ZÉPHIRANE.

---

### 2.8 Écritures de base au 1er avril 2027 (4 pts)

**a) Chez ZÉPHIRANE (2,25 pts)**

**F1 — Augmentation de capital rémunérant ROZENNEC Participations et soulte (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (70 % × 4 800 000) | 3 360 000 | |
| 101 Capital (14 000 actions × 100 €) | | 1 400 000 |
| 1042 Primes de fusion | | 1 855 000 |
| 512 Banques (soulte versée à ROZENNEC Participations) | | 105 000 |

**F2 — Réalisation des apports de PIONVEL à la valeur comptable (1,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2115 Terrains bâtis (terrain de l'atelier de Questembert) | 260 000 | |
| 2131 Bâtiments (atelier et entrepôt) | 1 800 000 | |
| 2154 Matériels industriels (machines) | 1 450 000 | |
| 31 Matières premières et fournitures (bois et fournitures) | 640 000 | |
| 355 Produits finis (jeux) | 1 120 000 | |
| 411 Clients | 1 380 000 | |
| 512 Banques | 1 210 000 | |
| 2813 Amortissements des constructions | | 720 000 |
| 2815 Amortissements des installations, matériel et outillage industriels | | 870 000 |
| 395 Dépréciations des stocks de produits | | 80 000 |
| 491 Dépréciations des comptes de clients | | 30 000 |
| 164 Emprunts auprès des établissements de crédit | | 520 000 |
| 401 Fournisseurs | | 470 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 160 000 |
| 44 État et autres collectivités publiques (dettes fiscales) | | 210 000 |
| 4561 Associés – Comptes d'apport en société | | 4 800 000 |
| **Total** | **7 860 000** | **7 860 000** |

Barème : valeurs brutes et amortissements des immobilisations (0,5), dépréciations des stocks et des créances (0,25), dettes (0,25), compte 4561 et équilibre (0,25). Le compte 4561 reste débiteur de 1 440 000 € : la part non rémunérée, soldée par l'annulation des titres (2.9).

**b) Chez PIONVEL (1,75 pt)**

**F3 — Transmission du patrimoine à ZÉPHIRANE (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – ZÉPHIRANE (apport) | 4 800 000 | |
| 2813 Amortissements des constructions | 720 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 870 000 | |
| 395 Dépréciations des stocks de produits | 80 000 | |
| 491 Dépréciations des comptes de clients | 30 000 | |
| 164 Emprunts auprès des établissements de crédit | 520 000 | |
| 401 Fournisseurs | 470 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 160 000 | |
| 44 État et autres collectivités publiques (dettes fiscales) | 210 000 | |
| 2115 Terrains bâtis | | 260 000 |
| 2131 Bâtiments | | 1 800 000 |
| 2154 Matériels industriels | | 1 450 000 |
| 31 Matières premières et fournitures | | 640 000 |
| 355 Produits finis | | 1 120 000 |
| 411 Clients | | 1 380 000 |
| 512 Banques | | 1 210 000 |
| **Total** | **7 860 000** | **7 860 000** |

À la valeur comptable, la créance sur ZÉPHIRANE égale l'actif net transmis : PIONVEL ne constate aucun résultat de transmission.

**F4 — Droits des associés (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 1 500 000 | |
| 1061 Réserve légale | 150 000 | |
| 1068 Autres réserves | 2 970 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 31/03/2027) | 180 000 | |
| 456 Associés – Opérations sur le capital (ROZENNEC Participations, 70 %) | | 3 360 000 |
| 456 Associés – Opérations sur le capital (ZÉPHIRANE, 30 %) | | 1 440 000 |

**F5 — Règlement des droits par ZÉPHIRANE (0,5 pt).** ROZENNEC Participations reçoit directement 14 000 actions et 105 000 € ; ZÉPHIRANE renonce à recevoir des actions pour sa part.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (ROZENNEC Participations) | 3 360 000 | |
| 456 Associés – Opérations sur le capital (ZÉPHIRANE) | 1 440 000 | |
| 467 Divers comptes débiteurs et produits à recevoir – ZÉPHIRANE (apport) | | 4 800 000 |

Après F3 à F5, aucun compte de PIONVEL ne présente de solde.

---

### 2.9 Annulation des actions PIONVEL et boni chez ZÉPHIRANE (2,5 pts)

*Justification (0,75 pt).* Les 9 000 actions PIONVEL ne sont pas échangées : les éléments d'actif et de passif reçus pour la part non rémunérée de l'apport (1 440 000 €, débit restant au compte 4561) se substituent aux titres, qui sont annulés pour leur valeur comptable (700 000 €). L'écart, 740 000 €, est un boni (2.7), inscrit en résultat financier pour la quote-part des résultats accumulés et non distribués (660 000 €, compte 768) et en capitaux propres pour le surplus (80 000 €, compte 1042, prime de fusion) [V art. 745-2, F01 § 5.2 et § 9 ; conventions de l'annexe 2.7]. Le PCG ne prévoit aucun compte « boni de fusion » : les comptes retenus sont ceux de l'énoncé.

**F6 — Annulation des 9 000 actions PIONVEL et constatation du boni (1,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (30 % × 4 800 000) | 1 440 000 | |
| 261 Titres de participation (9 000 actions PIONVEL) | | 700 000 |
| 768 Autres produits financiers (boni : résultats accumulés non distribués) | | 660 000 |
| 1042 Primes de fusion (boni : surplus) | | 80 000 |
| **Total** | **1 440 000** | **1 440 000** |

Barème : 4561 (0,5), 261 (0,5), 768 (0,5), 1042 (0,25). Le compte 4561 est soldé (débit 3 360 000 + 1 440 000 ; crédit 4 800 000). La prime de fusion atteint 1 855 000 + 80 000 = **1 935 000 €**.

---

### 2.10 Note à M. LÉVÉNEZ, président de ZÉPHIRANE (1 pt)

**Capitaux propres de ZÉPHIRANE (0,5 pt)**

| Poste | 31/03/2027 | Effet de l'opération | 01/04/2027 |
|---|---:|---:|---:|
| Capital (actions de 100 €) | 1 000 000 | + 1 400 000 | 2 400 000 |
| Primes de fusion | 0 | + 1 855 000 + 80 000 | 1 935 000 |
| Réserve légale | 100 000 | | 100 000 |
| Autres réserves | 1 150 000 | | 1 150 000 |
| Résultat de l'exercice en cours | 40 000 | + 660 000 | 700 000 |
| **Capitaux propres** | **2 290 000** | **+ 3 995 000** | **6 285 000** |

Rapprochement : 4 800 000 (actif net reçu) – 700 000 (titres annulés) – 105 000 (soulte) = **+ 3 995 000 €**.

**Effets et conséquences (0,5 pt)**
- *Résultat et trésorerie.* Le résultat de 2027 augmente de 660 000 € (boni), sans encaissement et sans impôt, ce produit étant déduit du résultat fiscal (2.2). La trésorerie passe à 390 000 + 1 210 000 – 105 000 = **1 495 000 €** ; l'emprunt de PIONVEL (520 000 €) s'ajoute aux emprunts de ZÉPHIRANE.
- *Famille LÉVÉNEZ.* Elle garde la valeur de ses actions (600 € chacune, 2.5) mais ne détient plus que **41,67 %** du capital et des voix : ROZENNEC Participations, avec 58,33 %, dispose de la majorité des voix et contrôle désormais ZÉPHIRANE.
- *Créanciers de PIONVEL.* Leurs créances sont transmises avec le patrimoine : ZÉPHIRANE devient leur débitrice, avec un bilan plus large (capitaux propres de 6 285 000 €).
- *Administration fiscale.* Le boni n'est pas imposé (660 000 € déduits) ; les plus-values latentes de PIONVEL, notamment sur sa marque et sa clientèle, restent en sursis : elles seront imposées chez ZÉPHIRANE lors d'une cession, d'après les valeurs fiscales de PIONVEL.

---

### Réponses tolérées
- **2.1** : comparaison fondée sur le prix et la survie de PIONVEL sans le chiffrage de 8 505 000 € : item accordé si le candidat relève le refus de vendre de ROZENNEC Participations ou la trésorerie de ZÉPHIRANE ; mention qu'après un achat de 100 % ZÉPHIRANE pourrait réunir le patrimoine de sa filiale par une dissolution sans liquidation : acceptée, sans point supplémentaire.
- **2.2** : sort du boni en droit commun énoncé sans le chiffrage indicatif (taux de 0 % et quote-part de 12 %) : item accordé ; engagements présentés sans les dépréciations reprises : accordé si le terrain et les biens amortissables sont traités.
- **2.3** : sens établi par la seule comparaison des pourcentages (actionnaire principal de PIONVEL majoritaire après l'opération) sans rappeler que ROZENNEC Participations est une personne morale : item « sens » accordé pour moitié ; hypothèse de la détention directe limitée à « à l'endroit, valeur réelle », sans le boni : accordée.
- **2.4** : parité exacte donnée en décimal (0,675) ; pourcentages arrondis à une décimale (41,7 % / 58,3 %).
- **2.5** : conseil qui propose une autre parité arrondie respectant le plafond (par exemple 7 pour 10 avec une soulte nulle trouvée par tâtonnement) ou qui propose de renégocier les valeurs : accordé s'il est justifié par le plafond de 140 000 €. Candidat qui remarque que la valeur de ZÉPHIRANE comprend 30 % de PIONVEL et la porte à 6 135 000 €, soit 613,50 € par action : accordé si la conclusion sur le plafond est juste (soulte de 420 – 2/3 × 613,50 = 11 € par action, soit 231 000 € > 140 000 €).
- **2.6** : dettes fiscales et sociales regroupées ; actif net calculé par les capitaux propres de PIONVEL, avec la composition présentée en valeurs nettes : item « composition » accordé pour moitié.
- **2.7** : résultats accumulés calculés par la variation des autres réserves et du résultat de la période (2 970 000 – 950 000 + 180 000 = 2 200 000) : accordé.
- **2.8** : F1 présentée sans la soulte, puis 4561 / 512 pour 105 000 € ; terrain en 211 ou 2111 ; dépréciation des stocks de jeux en 3955 ; dettes sociales en 431 ; F4 et F5 réunies ; autres comptes de tiers cohérents chez PIONVEL.
- **2.9** : boni passé en une seule ligne puis ventilé par une seconde écriture : accordé si les montants finaux sont exacts.
- **2.10** : toute présentation exacte et cohérente des capitaux propres.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : calculée sur 4 800 000 € (3 295 000 €), sans déduire la soulte (1 960 000 €), ou en oubliant que la quote-part de 1 440 000 € n'est pas rémunérée.
- `JUR-R05` Adaptation insuffisante à la renonciation et à l'envers : 20 000 actions émises pour les 30 000 actions PIONVEL, répartition calculée sur 30 000 actions, plafond de la soulte calculé sur le nominal des actions PIONVEL ; contrôle commun retenu parce que ZÉPHIRANE détient déjà 30 % de PIONVEL ; fusion qualifiée « à l'endroit » parce que ZÉPHIRANE est l'absorbante.
- `JUR-R02` Boni mal analysé : boni calculé sur la valeur réelle de PIONVEL ; boni porté en totalité en résultat, ou en totalité en capitaux propres ; résultats accumulés comptés à 100 % (2 200 000 €) au lieu de la quote-part de 30 %.
- `JUR-F04` F2, F3 et F6 non vérifiées (égalité des débits et des crédits).
- Propres au cas : valeur réelle retenue parce que les valeurs réelles sont connues ; marque ou fonds commercial inscrits dans l'écriture d'apport ; immobilisations reprises pour leur valeur nette sans leurs amortissements ; boni inscrit en 761 Produits de participations ; part du boni en résultat financier laissée dans le résultat fiscal.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I et II 1°) ; PCG art. 710-1, 710-2, 740-1 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, pas d'échange des actions détenues par l'absorbante, champ du titre VII, parité calculée sur les valeurs fournies | [V] L. 236-1 relu le 29/12/2026 ; PCG p. 81-82 | F01 § 1, § 4 et § 5.1 |
| PCG art. 741-1, 741-2, 742-1, 742-2, 743-1, 743-3, 744-1, 744-2 ; IR 3 sous l'art. 741-1 et annexe, 3e cas (recueil ANC p. 390 et 411-413) | Contrôle distinct apprécié entre personnes morales, fusion à l'envers lorsque la holding de l'actionnaire principal de l'absorbée prend le contrôle de l'absorbante, valeur comptable ; fusion entre sociétés contrôlées par des personnes physiques réputée à l'endroit | [V] PCG p. 82-85 ; recueil relu le 29/12/2026 | F01 § 2 et § 3 |
| PCG art. 745-1, 745-2 | Boni, part en résultat financier (résultats accumulés non distribués) et en capitaux propres | [V] p. 86 | F01 § 5.2 et § 9 |
| CGI art. 210 C-1, 210-0 A (I 1° a, I 3° et III), 210 A-1 et 210 A-3 ; BOI-IS-FUS-10-10-10 § 10 et 20 ; BOI-IS-FUS-10-20-30 § 210 et 330 | Conditions du régime de faveur, soulte, fusion-renonciation, plus-values non imposées, résultat de la période imposé, engagements | [V] | F02 § 1 et § 2 |
| CGI art. 210 A-1, al. 2 ; BOI-IS-FUS-10-50-20 § 1, 10 et 20 ; CGI art. 219, I-a quinquies | Boni non imposé et déduction extra-comptable sous le régime de faveur ; imposable en droit commun, régime des plus-values à long terme des titres de participation | [V] | F02 § 2 bis et § 2 ter |
| Corrigé du sujet zéro | Parité en fraction irréductible, équité, capitaux propres après l'opération | [V] p. imprimées 213-218 | F01 § 4 et § 10 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 SARL sous les seuils : désignation en justice à la demande d'un associé du dixième ; six exercices ; pas de révocation | `3.1.b` Nomination et cessation | 2 |
| 3.2 Expert-comptable et commissaire aux comptes : titre, inscription, instances, missions ; l'expert-comptable de l'entité | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.3 Chef de mission dont l'épouse détient des parts de l'entité : liens financiers ; mesures | `3.1.c` Principes déontologiques | 2 |
| 3.4 Norme relative à l'inventaire physique ; commissaire aux comptes désigné après la clôture | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Responsabilité civile limitée aux missions exercées ; responsabilités pénale et professionnelle | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Audit légal et audit contractuel ; la désignation judiciaire n'est pas remplaçable | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Informations auprès des tiers ; demande de confirmation ; refus de la direction | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Stocks : risques, assertions, risque inhérent et risque lié au contrôle | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures sur les stocks et leurs limites ; reconstitution ; cartouches périmées ; écriture ; montant non vérifiable | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Impossibilité de certifier ; autres opinions ; cas d'une réserve pour limitation | `3.2.e` Portée des opinions | 1,5 |
| 3.11 TCFD, ISSB, EFRAG, ESRS et norme volontaire ; étendue et limites pour FLOTÉLIS | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Impacts, risques et opportunités ; sources ; application au climat | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectif et assurance limitée d'une vérification contractuelle ; ce qu'elle ne couvre pas ; opinion sur les comptes | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures et recalcul des émissions ; atelier omis ; importance | `3.4.b` Démarche | 3 |
| 3.15 Avis de conformité assorti d'une réserve motivée ; autres avis ; comparaison avec l'impossibilité de certifier | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Un commissaire aux comptes « imposé » (2 pts)

**FLOTÉLIS n'était pas tenue d'en désigner un (0,5 pt)**
- **Règle** : une SARL est tenue de désigner au moins un commissaire aux comptes lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils suivants : **5 000 000 €** de total du bilan, **10 000 000 €** de chiffre d'affaires hors taxes, **50** salariés en moyenne au cours de l'exercice [V L. 223-35 al. 2 ; D. 223-27 ; D. 221-5].
- **Application** : aucun seuil n'est dépassé, ni à la clôture de 2025 (4 350 000 € ; 8 140 000 € ; 46 salariés) ni à celle de 2026 (4 600 000 € ; 8 620 000 € ; 48 salariés). La gérante a raison sur ce point : la désignation n'est pas imposée par la taille de la société.

**Le fondement de la désignation (0,5 pt)**
- Même si les seuils ne sont pas atteints, la nomination d'un commissaire aux comptes peut être **demandée en justice** par un ou plusieurs associés représentant **au moins le dixième du capital** [V L. 223-35 al. 3].
- M. Erwan QUÉNÉHERVÉ détient 1 500 parts sur 10 000, soit **15 %** : il pouvait agir seul, sans l'accord de la gérante ni de la majorité. Le juge a fait droit à sa demande, motivée par le retour au bénéfice fondé sur des stocks en forte hausse : la désignation résulte de la **décision du juge du 18/01/2027**, non d'une décision des associés [V annexe 3.1].
- Il ne pouvait pas imposer la désignation par une simple demande motivée adressée à la société : cette voie est réservée aux associés représentant **au moins le tiers du capital** [V L. 223-35 al. 4]. Même avec sa mère (10 %) et sa cousine (5 %), il n'aurait réuni que 30 % du capital.

**Six exercices, et non trois (0,5 pt)**
- Le commissaire aux comptes est nommé pour **six exercices** ; ses fonctions expirent après la décision des associés qui statue sur les comptes du sixième exercice [V L. 821-44 al. 1]. La décision du juge applique cette règle : exercices **2026 à 2031**, fonctions expirant en 2032.
- Le mandat de **trois exercices** est prévu dans deux cas qui ne sont pas ceux de FLOTÉLIS : la désignation sur demande d'associés représentant le tiers du capital [V L. 223-35 al. 4], et la faculté laissée à la **société** de limiter à trois exercices une désignation **volontaire** ou liée à un petit groupe [V L. 821-46]. Une désignation ordonnée par le juge n'est pas une désignation volontaire de la société [S, F09 § 50].

**Mettre fin à la mission ? (0,5 pt)**
- **Non** : ni la gérante ni les associés ne peuvent révoquer le commissaire aux comptes. Il ne peut être **relevé de ses fonctions** que **par décision de justice**, en cas de **faute ou d'empêchement**, à la demande notamment de l'organe de direction ou d'associés représentant au moins 5 % du capital [V L. 821-50 al. 1]. Le désaccord de la gérante sur l'opportunité du contrôle n'est ni une faute ni un empêchement [S].
- Le cabinet ne peut lui-même démissionner que pour un **motif légitime**, jamais pour se soustraire à l'émission de son opinion ni dans des conditions préjudiciables à l'entité [V code de déontologie art. 28].
- À l'expiration du mandat, FLOTÉLIS ne sera tenue d'en désigner un autre que si elle dépasse alors les seuils ou si un associé le demande de nouveau dans les conditions de la loi [S, F09 § 3.3, § 50].

**Réponses tolérées**
- La mention de la récusation pour juste motif, demandée en justice dans les trente jours de la désignation par des associés représentant 5 % du capital, si le candidat relève que la gérante n'invoque aucun juste motif : points complets pour la dernière partie.

**Erreurs fréquentes**
- Appliquer les anciens seuils de désignation, périmés, et conclure que FLOTÉLIS était tenue de désigner un commissaire aux comptes (`JUR-A01`).
- Confondre la demande en justice du dixième du capital et la demande motivée du tiers, et retenir un mandat de trois exercices (`JUR-A05`).
- Admettre une révocation par les associés (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 223-35 al. 2 à 4, D. 223-27, D. 221-5 | Seuils ; désignation en justice (dixième du capital) ; demande motivée (tiers du capital, trois exercices) | [V] (L. 223-35 relu le 29/12/2026) | F09 § 3.3, § 18, § 50 |
| C. com. L. 821-44, L. 821-46, L. 821-50 ; code de déontologie art. 28 | Six exercices ; faculté de trois exercices ; relèvement ; démission | [V] (relus le 29/12/2026) ; application à la désignation judiciaire : [S] | F09 § 3.5, § 3.7, § 50 |

### 3.2 Pourquoi pas M. RIOUALEC ? (1,5 pt)

**L'expert-comptable (0,5 pt)**
- **Titre et inscription** : nul ne peut porter le titre d'expert-comptable ni en exercer la profession s'il n'est **inscrit au tableau de l'ordre** [V ord. 45-2138 art. 3 I].
- **Instances** : les **conseils régionaux** de l'ordre tiennent le tableau et surveillent l'exercice de la profession dans leur circonscription ; le **Conseil national** est à la tête de l'ordre et défend l'honneur et l'indépendance de la profession [V ord. 45-2138 art. 1, 28, 31, 33, 40].
- **Missions** : réviser et apprécier les comptabilités, les tenir, centraliser, arrêter et redresser, établir les comptes ; missions **contractuelles**, définies par une lettre de mission [V ord. 45-2138 art. 2 ; décret 2012-432 art. 151]. C'est ce que fait M. RIOUALEC pour FLOTÉLIS.

**Le commissaire aux comptes (0,5 pt)**
- **Titre et inscription** : la profession est exercée par des personnes physiques ou des sociétés **inscrites sur la liste établie par la H2A** [V L. 821-13 I] ; l'inscription au tableau de l'ordre n'en tient pas lieu [V F09 § 18].
- **Instances** : la **H2A**, autorité publique indépendante, inscrit les commissaires aux comptes, adopte les normes, organise les contrôles et prononce les sanctions ; la **CNCC** représente la profession et concourt à son bon exercice ; les **compagnies régionales** sont établies par ressort de cour d'appel [V L. 820-1 I ; L. 821-12].
- **Missions** : missions **légales**, d'abord la certification des comptes, et prestations [V L. 821-2 III-IV ; L. 821-53] ; exercice soumis à des incompatibilités et au code de déontologie [V L. 821-27].
- Un même professionnel peut avoir les **deux qualités** : l'expert-comptable peut exercer les fonctions de commissaire aux comptes dans les conditions du Code de commerce, donc après son inscription sur la liste de la H2A [V ord. 45-2138 art. 22 ; L. 821-13 I]. Le cabinet MORGAVEL est d'ailleurs une société d'expertise comptable et de commissariat aux comptes.

**M. RIOUALEC (0,5 pt)** : **non**, pour deux raisons.
- Il n'est **pas inscrit** sur la liste des commissaires aux comptes : il ne peut exercer aucune mission de commissaire aux comptes.
- Même inscrit, il ne pourrait certifier des comptes qu'il **tient et établit** lui-même : il se prononcerait sur son propre travail. Hors entité d'intérêt public, le commissaire aux comptes ne peut accepter une mission en cas de **risque d'autorévision** sans mesure de sauvegarde possible, et aucune mesure ne supprime ce risque pour l'établissement des comptes [V L. 821-28 IV ; code de déontologie art. 5 II ; F10 § 3, § 21]. Sa connaissance des comptes, mise en avant par la gérante, est précisément ce qui l'exclut ; elle ne fonde pas l'assurance indépendante que recherche l'associé minoritaire.

**Réponses tolérées**
- Une présentation en tableau (titre, inscription, instances, missions), si elle est appliquée à M. RIOUALEC : points complets.

**Erreurs fréquentes**
- Considérer que l'inscription au tableau de l'ordre permet d'exercer le commissariat aux comptes (`JUR-A01`).
- Confondre l'indépendance de l'expert-comptable, compatible avec l'établissement des comptes, et celle du commissaire aux comptes (`JUR-A03`).
- Développer les formalités d'inscription ou l'organisation interne des instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Ord. 45-2138 art. 1, 2, 3, 22, 28, 31, 33, 40 ; décret 2012-432 art. 151 | Titre, tableau, instances, missions de l'expert-comptable ; double qualité | [V] | F09 § 1, § 2, § 34 |
| C. com. L. 821-13, L. 820-1, L. 821-12, L. 821-2, L. 821-27, L. 821-28 IV ; code de déontologie art. 5 II | Liste de la H2A ; instances ; missions ; autorévision | [V] ; application : [S] | F09 § 3, § 18 ; F10 § 3, § 21 |

### 3.3 Le chef de mission et les parts de son épouse (2 pts)

**Analyse (1,25 pt)**
- **Règle** : sont incompatibles avec la mission de certification les **liens financiers** entre l'entité certifiée et toute **personne participant à la mission**, ainsi que les **personnes qui lui sont liées**, portant notamment sur la **détention** de titres donnant accès au capital ou aux droits de vote de l'entité [V code de déontologie art. 33 I 1°]. La loi interdit aussi aux personnes qui participent à la mission et à celles qui leur sont étroitement liées de détenir un intérêt substantiel et direct dans l'entité [V L. 821-31 II].
- **Application** :
  - Mme Gwenola PENHOËT détient **500 parts sociales** de FLOTÉLIS (**5 %** du capital) : ce sont des titres représentatifs du capital et des droits de vote ;
  - elle est l'**épouse** de M. PENHOËT : le conjoint est une personne liée [S, F10 § 25] ;
  - M. PENHOËT, chef de mission, **participe à la mission** : la situation est **incompatible**.
- Les arguments de M. PENHOËT sont inopérants : l'incompatibilité ne dépend ni du montant, ni des dividendes, ni de la fréquence des relations avec la gérante. La menace (qualifiée d'« intérêt personnel » dans le vocabulaire international [S]) tient à ce que la valeur des parts de son épouse dépend des comptes qu'il audite, et en particulier des stocks, qui commandent le résultat ; le lien familial avec la gérante ajoute une menace de familiarité (terme doctrinal) [S, F10 § 28].
- Le lien personnel, lui, n'est pas en cause au sens strict : Mme PENHOËT n'exerce aucune fonction sensible, et M. PENHOËT n'est uni à la gérante, cousine de son épouse, par aucun des liens énumérés par le code (ascendant et descendant au premier degré, collatéraux au premier degré, conjoints) [V code de déontologie art. 31, 32 I].
- **La proposition de Mme KERLOCH** ne règle rien : la règle vise **toute** personne participant à la mission, quelle que soit l'étendue de son rôle ; limiter M. PENHOËT aux stocks l'affecterait précisément au poste le plus sensible, sur lequel repose le retour au bénéfice contesté par un associé. La supervision par l'associée signataire n'est pas une mesure de sauvegarde suffisante face à une incompatibilité [V A. 821-55 § 23-30].

**Mesures (0,75 pt)**
- **Écarter M. PENHOËT de l'équipe FLOTÉLIS** avant tout travail, sans accès au dossier, et le remplacer par un autre chef de mission ; s'il avait déjà commencé des travaux, ceux-ci seraient revus [V code de déontologie art. 33, 35 ; S, F10 § 25].
- L'indépendance du **cabinet** n'est pas atteinte : M. PENHOËT n'en est ni associé ni membre de la direction, et il ne participe plus à la mission ; le mandat se poursuit [S].
- **Documenter** l'analyse et la mesure, et obtenir des membres de l'équipe une déclaration d'indépendance à jour [V A. 821-55 § 41-43].
- Rappeler à M. PENHOËT qu'une participation à la mission dans cette situation l'exposerait lui-même à des sanctions de la H2A [V L. 821-70 II 1° ; F10 § 25].

**Réponses tolérées**
- Une réponse qui retient comme mesure la cession des parts par Mme PENHOËT avant toute participation de son époux, si elle précise qu'à défaut il est écarté : points complets.

**Erreurs fréquentes**
- Admettre une détention « minime » ou sans dividende, ou un rôle limité aux stocks (`JUR-A05`).
- Fonder l'analyse sur le seul lien personnel avec la gérante, ou confondre ces règles avec celles de l'expert-comptable (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 31, 32, 33 I 1°, 35 ; C. com. L. 821-31 II, L. 821-70 II | Liens financiers des personnes participant à la mission et des personnes liées ; liens personnels ; survenance ; sanctions | [V] (art. 33 relu le 29/12/2026) ; conjoint, personne liée, et parts sociales de SARL comme titres visés : [S] | F10 § 4.1, § 25, § 42 |
| A. 821-55 § 23-30, § 41-43 | Situation interdite ; sauvegardes ; documentation | [V] | F10 § 12 |

### 3.4 La norme relative à l'inventaire physique (2 pts)

**La norme (0,25 pt)** : la NEP relative au **caractère probant des éléments collectés (applications spécifiques)**, dans sa partie consacrée à l'**inventaire physique des stocks**.

**Ce qu'elle impose (1 pt)**
- **Présence** : lorsque les stocks sont **significatifs**, le commissaire aux comptes **assiste à la prise d'inventaire physique** pour collecter des éléments sur leur **existence** et leur **état physique** ; sa présence lui permet de vérifier que les procédures de comptage définies par la direction sont appliquées et d'en apprécier la fiabilité [V NEP applications spécifiques § 3]. Sites multiples : choix selon le risque de chaque site [V § 4].
- **Empêchement à la date prévue** : si, en raison de circonstances imprévues, il ne peut être présent et **dans la mesure où il existe un inventaire permanent**, il intervient à une **autre date**, en procédant lui-même à des comptages ou en y assistant, et contrôle, s'il le juge nécessaire, les **mouvements intercalaires** [V § 5].
- **Impossibilité d'être présent** : il détermine s'il peut mettre en œuvre des **procédures alternatives** fournissant des éléments d'un caractère probant **équivalent** [V § 6].
- À défaut, il ne peut collecter les éléments nécessaires : c'est une **limitation** de ses travaux, dont il tire les conséquences dans son opinion [V NEP rapport § 11, § 14 ; F11 § 6.4, § 8.1].

**Application (0,75 pt)**
- Les stocks sont **significatifs** : 1 900 000 €, soit **41,3 %** du total du bilan et **34,55 fois** le seuil de signification de 55 000 € : la présence à l'inventaire était requise.
- L'inventaire a eu lieu le **31/12/2026** ; le cabinet a été désigné le **18/01/2027** : sa présence était **impossible**. Ce n'est pas l'empêchement imprévu du § 5, et la solution de ce paragraphe supposerait de toute façon un **inventaire permanent**, que FLOTÉLIS ne tient pas : un comptage postérieur ne peut être ramené au 31/12/2026 sans mouvements suivis en quantités.
- Les **fiches de comptage** ont été jetées : le cabinet ne peut même pas examiner les comptages de l'entreprise.
- Le cabinet doit donc rechercher des **procédures alternatives** d'un caractère probant équivalent (question 3.9) ; s'il n'en trouve pas, la limitation pèse sur son opinion (question 3.10).
- Première année de mandat : les comptes de 2025 n'ayant pas été certifiés, le stock d'ouverture (1 480 000 €) doit aussi être contrôlé, par exemple par l'observation d'un inventaire et le rapprochement avec les soldes d'ouverture ; ici, l'inventaire du 31/12/2025 n'est pas plus documenté [V NEP bilan d'ouverture § 9-12 ; F11 § 15.1].

**Réponses tolérées**
- La norme désignée comme « la NEP relative à l'inventaire physique », si son contenu est exact : points complets pour la norme.

**Erreurs fréquentes**
- Proposer un comptage à une autre date « avec contrôle des mouvements » sans relever l'absence d'inventaire permanent (`JUR-A06`).
- Réciter la norme sans l'appliquer à la date de la désignation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP applications spécifiques (A. 821-75) § 3-6 | Présence ; autre date si inventaire permanent ; procédures alternatives | [V] (texte relu le 29/12/2026) ; application à une désignation postérieure à l'inventaire : [S] | F11 § 6.4, § 15.2 |
| NEP bilan d'ouverture (A. 821-87) § 9-12 ; NEP rapport § 11, § 14 | Stocks d'ouverture non certifiés ; limitation | [V] | F11 § 8.1, § 15.1 |

### 3.5 Le cabinet doit-il répondre des pertes de 2024 et de 2025 ? (1,5 pt)

**Les conditions de la responsabilité civile (0,5 pt)**
- Les commissaires aux comptes sont responsables, envers l'entité et envers les tiers, des **conséquences dommageables des fautes et négligences** commises dans l'exercice de leur profession [V L. 821-37 al. 1].
- Le demandeur doit prouver une **faute** (manquement aux normes et diligences de la profession ; la mission, conduite avec une assurance raisonnable, est une obligation de moyens), un **préjudice** et un **lien de causalité** [S, F09 § 7.1]. L'action se prescrit par trois ans à compter du fait dommageable ou, s'il a été dissimulé, de sa révélation [V L. 821-38].

**Application (0,5 pt)**
- Le cabinet a été désigné le **18/01/2027**, à compter de l'exercice **2026** : il n'a exercé **aucune mission** sur les comptes de 2024 et de 2025, qui n'ont jamais été certifiés. Aucune faute ne peut lui être reprochée dans l'exercice d'une mission qu'il n'avait pas.
- Les pertes résultent de l'activité et de la gestion de FLOTÉLIS : la certification ne garantit ni la viabilité ni la qualité de la gestion, et le commissaire aux comptes ne s'immisce pas dans la gestion [V L. 821-55 ; L. 821-54 I]. Même pour 2026, une perte ne serait pas un préjudice causé par le cabinet.
- La responsabilité du cabinet ne pourra être recherchée que pour ses propres travaux à compter de 2026. Ceux qui ont établi les comptes de 2024 et de 2025 répondent de leurs propres travaux selon leurs règles ; l'expert-comptable, par exemple, assume la responsabilité de ses travaux [V ord. 45-2138 art. 12], sans qu'une faute soit établie ici.

**Responsabilité pénale et responsabilité professionnelle (0,5 pt)**
- **Pénale** : elle **punit** une infraction définie par la loi (amende, emprisonnement), par exemple le fait de donner ou de confirmer des informations mensongères sur la situation de l'entité, ou d'exercer malgré une incompatibilité ; elle ne suppose pas un préjudice à réparer [V L. 821-8, L. 821-9 ; S pour la comparaison].
- **Professionnelle** : manquement aux conditions légales d'exercice, négligence grave ou fait contraire à la probité ou à l'honneur, qui donne lieu à des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction temporaire, radiation, sanctions pécuniaires) [V L. 821-70 I, L. 821-71].
- La responsabilité civile, elle, **répare** un dommage par des dommages-intérêts ; les trois peuvent se cumuler pour les mêmes faits [S, F09 § 7].

**Réponses tolérées**
- Une réponse qui ne cite pas la prescription mais analyse correctement les trois conditions et la période de la mission : points complets.

**Erreurs fréquentes**
- Présenter la certification comme une garantie contre les pertes (`JUR-A01`).
- Développer les infractions pénales ou la procédure de sanction, que la question n'appelle pas (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-38, L. 821-54 I, L. 821-55 | Responsabilité civile ; prescription ; non-immixtion ; limites de la certification | [V] (L. 821-37 relu le 29/12/2026) ; conditions de mise en cause et application : [S] | F09 § 6, § 7.1, § 50 |
| C. com. L. 821-8, L. 821-9, L. 821-70, L. 821-71 ; ord. 45-2138 art. 12 | Infractions ; sanctions professionnelles ; responsabilité de l'expert-comptable | [V] | F09 § 7.1-7.3 |

### 3.6 Audit légal et audit contractuel (1,5 pt)

**La distinction (1 pt)**

| | Audit légal (certification) | Audit contractuel |
|---|---|---|
| Fondement | La loi : mission confiée au commissaire aux comptes, désigné par les associés ou, ici, par le juge | Un contrat : lettre de mission conclue avec l'entité ; pour un commissaire aux comptes, une **prestation** |
| Objet | Les comptes annuels pris dans leur ensemble : certification de leur régularité, de leur sincérité et de l'image fidèle | Défini par les parties : un poste, un cycle, une information (ici, les stocks) |
| Assurance | **Raisonnable** : élevée mais non absolue ; opinion de forme positive | Celle que fixe la lettre de mission |
| Destinataires | Les associés réunis en assemblée, et par eux les tiers (banques, fournisseurs) | Ceux que désigne le contrat (ici, M. Erwan QUÉNÉHERVÉ) |
| Indépendance | Règles strictes du Code de commerce et du code de déontologie ; moyens d'investigation légaux | Celle du professionnel choisi, selon ses propres règles ; pas de droits d'investigation légaux |

[V L. 821-2 III-IV ; L. 821-53 ; NEP principes § 01, § 08 ; A. 821-55 § 08 ; R. 821-195 ; ord. 45-2138 art. 2 ; S, F11 § 1.2, § 13.2].

**L'audit proposé peut-il remplacer la mission ? (0,5 pt)** : **non**.
- La mission du cabinet résulte d'une **décision** du juge : ni la gérante ni les associés ne peuvent y substituer un contrat ; seul un relèvement judiciaire pour faute ou empêchement y mettrait fin (question 3.1).
- Un audit contractuel peut coexister avec la certification, mais il n'en produit pas les effets : il ne certifie pas les comptes et n'est pas présenté aux associés comme le rapport du commissaire aux comptes.
- Confié à M. RIOUALEC, qui établit les comptes et valorise les stocks, il porterait sur son propre travail : il n'apporterait pas l'assurance **indépendante** que recherche l'associé minoritaire [S].

**Réponses tolérées**
- Une distinction rédigée sans tableau, si elle couvre au moins le fondement, l'objectif et les destinataires : points complets.

**Erreurs fréquentes**
- Présenter l'audit contractuel comme une alternative à la certification (`JUR-A01`).
- Réciter les définitions sans répondre à la proposition de la gérante (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 III-IV, L. 821-53, R. 821-195 ; NEP principes § 01, § 08 ; A. 821-55 § 08 | Mission légale ; prestation ; assurance raisonnable ; audit financier contractuel | [V] ; tableau comparatif : [S] | F11 § 1.1, § 1.2, § 13.2 |

### 3.7 Écrire aux quatre magasins (1,5 pt)

**Le droit du commissaire aux comptes et l'opposition de la gérante (0,5 pt)**
- Le commissaire aux comptes peut recueillir **toutes informations utiles** auprès des **tiers qui ont accompli des opérations pour le compte de l'entité** ; seule la communication des pièces détenues par ces tiers suppose une autorisation de justice [V L. 821-61 al. 2]. Les magasins dépositaires conservent et vendent des gilets qui restent la propriété de FLOTÉLIS : ils agissent pour son compte [S].
- Le tableur des dépôts est un document **interne**, tenu par l'entité d'après les relevés des magasins ; un élément obtenu directement d'un tiers est en principe plus fiable [V NEP éléments probants § 6].
- Lorsque la direction s'oppose aux demandes de confirmation, le commissaire aux comptes examine si ce refus se fonde sur des **motifs valables** et collecte des éléments sur ces motifs [V NEP confirmations § 10]. Le motif invoqué (ne pas révéler aux revendeurs l'existence d'un commissaire aux comptes) n'est pas valable : il ne traduit ni un litige ni un risque pour l'entité, et la demande ne porte que sur des quantités détenues pour son compte [S].

**La procédure (0,5 pt)**
- Une demande de confirmation consiste à obtenir d'un tiers une **déclaration directement adressée au commissaire aux comptes** ; elle est **ouverte** (le magasin indique lui-même le nombre de gilets détenus au 31/12/2026, ce qui convient ici) ou **fermée** (il approuve un nombre indiqué) [V NEP confirmations § 3-4].
- Le cabinet a la **maîtrise** de la sélection des tiers, de la rédaction, de l'envoi et de la réception des réponses [V § 9]. En pratique, la demande est établie au nom de FLOTÉLIS et **signée par la gérante**, qui autorise le magasin à répondre, puis envoyée par le cabinet ; la réponse lui est adressée directement [S].
- C'est ce qui a été fait : les quatre magasins ont confirmé **2 600 gilets** (117 000 €), conformément au tableur.

**Si la gérante avait maintenu son refus (0,5 pt)** : refus non fondé, le cabinet en tire les conséquences dans son rapport [V NEP confirmations § 12]. Faute d'élément probant sur ces gilets, c'est une **limitation** portant sur 117 000 €, soit **2,13 fois** le seuil de signification ; si le reste des stocks, à la clôture et à l'ouverture, avait été vérifié, elle aurait pu conduire à une réserve pour limitation, ses incidences étant circonscrites ; cumulée ici avec la limitation sur l'inventaire, elle aurait renforcé l'impossibilité de certifier (question 3.10). Le cabinet en informe la gérante [V L. 821-63 I] ; les associés en sont informés par le rapport sur les comptes, présenté à l'assemblée [S]. Un refus fondé aurait appelé des **procédures alternatives** (contrats de dépôt, bons de livraison, relevés de ventes et encaissements de janvier-février) [V § 11].

**Réponses tolérées**
- Une réponse qui fonde le droit du cabinet sur ses seuls pouvoirs généraux de vérification, si la procédure et les conséquences du refus sont exactes : 1,25 pt sur 1,5.

**Erreurs fréquentes**
- Accepter le tableur de l'entité comme élément suffisant (`JUR-A06`).
- Laisser la gérante envoyer elle-même les demandes et recevoir les réponses (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-61 al. 2, L. 821-63 I | Informations auprès des tiers ; communication à la direction | [V] (L. 821-61 relu le 29/12/2026) ; dépositaires agissant pour le compte de l'entité : [S] | F09 § 5 ; F11 § 2 |
| NEP confirmations (A. 821-76) § 3-4, § 9-12 ; NEP éléments probants § 6 | Confirmation ; maîtrise ; refus de la direction ; fiabilité | [V] (relue le 29/12/2026) ; signature de la demande par l'entité : [S] | F11 § 6.1, § 6.3, § 15.2 |

### 3.8 Stocks : risques et assertions (2 pts)

**Risques et assertions (1,25 pt : 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Quantités surestimées ou fictives au 31/12/2026 | Inventaire sans observateur, fiches jetées, aucun inventaire permanent ; retour au bénéfice reposant sur une hausse des stocks de 420 000 € | Existence |
| Matières périmées ou inutilisables non dépréciées | Cartouches à date limite d'utilisation ; aucun suivi des dates | Évaluation |
| Coût de production des produits finis mal calculé | Gamme renouvelée (gilets autogonflants) ; coûts par modèle | Évaluation (mesure) |
| Gilets en dépôt chez des tiers | 117 000 € hors de l'entrepôt, suivis sur un tableur interne | Existence ; droits et obligations |
| Gilets vendus comptés en stock | 180 gilets facturés le 22/12/2026, enlevés le 15/01/2027 | Droits et obligations ; séparation des exercices |
| Stock d'ouverture non vérifié | Comptes de 2025 non certifiés ; inventaire de 2025 non documenté | Existence et évaluation à l'ouverture, donc mesure de la variation des stocks |

**Risque inhérent et risque lié au contrôle (0,75 pt)**
- **Risque inhérent élevé** : stocks de 1 900 000 €, 41,3 % du total du bilan et 34,55 fois le seuil ; variation de **+ 420 000 €** (de 1 480 000 € à 1 900 000 €), supérieure au résultat de 180 000 €, qui explique à elle seule le passage d'une perte de 60 000 € à un bénéfice ; produits à date limite ; gamme nouvelle ; contexte familial tendu, la gérante majoritaire ayant annoncé un retour au bénéfice contesté par un associé [V NEP principes § 11 ; NEP risques § 02]. Ce contexte appelle l'esprit critique, sans qu'aucune fraude soit établie : l'élimination des fiches est une pratique ancienne et négligente.
- **Risque lié au contrôle élevé** : pas d'inventaire permanent, consommations non enregistrées, ordres de fabrication détruits, inventaire sans observateur indépendant, fiches non conservées, aucun suivi des dates limites. Le cabinet ne peut s'appuyer sur les procédures de l'entité : il doit réduire le risque de non-détection par des **procédures de substance** étendues, dont plusieurs sont ici impossibles (question 3.9) [V NEP principes § 12-13].

**Réponses tolérées**
- D'autres risques tirés des annexes (tissus de collections anciennes, mousses endommagées par l'eau), correctement reliés à des assertions.

**Erreurs fréquentes**
- Relier le risque de quantités fictives à l'exhaustivité plutôt qu'à l'existence (`JUR-A01`).
- Qualifier de fraude l'élimination des fiches de comptage (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02 ; NEP éléments probants § 9 | Composantes du risque ; facteurs ; assertions | [V] ; application : [S] | F11 § 4.1, § 4.3 |

### 3.9 Ce que les procédures ont permis d'établir (2,5 pts)

**Les procédures et leurs limites (1,25 pt : 0,5 pt pour la reconstitution chiffrée et commentée, 0,25 pt pour chacune des trois autres procédures reliée à son assertion et à sa limite)**
- **Comptage observé le 10/02/2027** — *existence et état physique* : il établit l'existence de **1 760 000 €** de stocks **au 10/02/2027** et a permis de repérer les cartouches périmées. Il ne permet pas de remonter au 31/12/2026 : il faudrait ajouter les sorties de la période (consommations et produits finis vendus) et retrancher les entrées (achats de 610 000 €, production), alors que ni les consommations ni la production ne sont connues en quantités (pas d'inventaire permanent, ordres de fabrication détruits) et que les ventes de la période (1 040 000 € hors taxes) sont importantes. **Non probant** pour le 31/12/2026.
- **Reconstitution par le taux de marge** (procédure analytique) — *existence et évaluation, globalement* :

| Élément | Taux de 38 % (2024) | Taux de 31 % (2025) |
|---|---:|---:|
| Coût de production des produits vendus : 8 620 000 × (1 − taux) | 5 344 400 | 5 947 800 |
| Stock final théorique : 1 480 000 + 3 950 000 + 2 270 000 − coût des ventes | 2 355 600 | 1 752 200 |

  **Amplitude** : 2 355 600 − 1 752 200 = **603 400 €**, soit 603 400 / 55 000 = **10,97 fois** le seuil de signification. Le stock du tableur (1 900 000 €) est compris dans cette fourchette, mais une fourchette aussi large ne permet de conclure à aucun montant ; elle repose en outre sur un stock d'ouverture et sur des taux de marge non audités, la gamme ayant changé en 2026. **Non probante**.
- **Tests de valorisation** — *évaluation* : prix et coûts conformes ; ils révèlent les cartouches périmées, mais ne disent rien des **quantités** : ils supposent l'existence établie.
- **Confirmations des dépositaires** — *existence et droits* : **117 000 €** confirmés, soit 6,2 % des stocks seulement.

**Les cartouches de gonflage (0,75 pt)**
- Les 3 400 cartouches dont la date limite est dépassée ne peuvent être ni montées ni vendues, et leur fournisseur les reprend sans contrepartie : leur **valeur actuelle est nulle**. Un actif est déprécié lorsque sa valeur actuelle, la plus élevée de la valeur vénale et de la valeur d'usage, devient inférieure à sa valeur nette comptable [V PCG art. 214-5, 214-6]. Dépréciation : 3 400 × 25 = **85 000 €**, soit 85 000 / 55 000 = **1,55 fois** le seuil : anomalie **significative**, que la gérante a corrigée.

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 68173 | Dotations pour dépréciations des actifs circulants - Stocks et en-cours | 85 000 | |
| | 391 | Dépréciations des matières premières et fournitures | | 85 000 |

  Libellé : dépréciation des cartouches de gonflage dont la date limite d'utilisation est dépassée (écriture X1, équilibrée à 85 000 €).
- **Résultat corrigé** (avant impôt, hypothèse de l'énoncé) : 180 000 − 85 000 = **95 000 €**. Total du bilan corrigé : 4 600 000 − 85 000 = **4 515 000 €**.

**Les stocks dont l'existence n'a pas pu être vérifiée (0,5 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Stocks non vérifiés (tout sauf les dépôts confirmés) | 1 900 000 − 117 000 | 1 783 000 |
| Rapport au seuil de signification | 1 783 000 / 55 000 | 32,42 |
| Part du total du bilan corrigé | 1 783 000 / 4 515 000 | 39,5 % |
| Rapport au résultat corrigé | 1 783 000 / 95 000 | 18,77 |

Une erreur de 5,3 % sur ces stocks (95 000 / 1 783 000) suffirait à effacer le bénéfice : c'est le sens même du résultat de 2026 qui ne peut être vérifié.

**Réponses tolérées**
- Les stocks non vérifiés calculés nets de la dépréciation des cartouches (1 783 000 − 85 000 = 1 698 000 €, soit 30,87 fois le seuil, 37,6 % du total du bilan corrigé et 17,87 fois le résultat corrigé) : points complets.
- Une reconstitution présentée sous forme de taux de marge implicite du projet (32,7 %), comparé aux taux de 2024 et 2025, si l'amplitude est discutée : points complets pour la reconstitution.

**Erreurs fréquentes**
- Considérer que le comptage du 10/02/2027 suffit à vérifier le stock du 31/12/2026 (`JUR-A06`).
- Conclure que la reconstitution « confirme » le stock parce qu'il est compris dans la fourchette (`JUR-A05`).
- Écriture sans libellé ou non équilibrée, ou dépréciation enregistrée au crédit du compte de stock (`JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 9-10 ; NEP applications spécifiques § 5-6 ; NEP confirmations | Techniques ; comptage à une autre date ; procédures alternatives ; confirmations | [V] ; application : [S] | F11 § 6.2-6.4, § 15.2 |
| PCG art. 214-5, 214-6 ; liste des comptes du PCG 2026 | Dépréciation ; valeur actuelle ; comptes 68173 et 391 | [V] | F11 § 15.3 |

### 3.10 L'opinion sur les comptes de 2026 (1,5 pt)

**Opinion (0,75 pt)** : le cabinet n'a pas pu collecter d'éléments suffisants et appropriés sur l'**existence** de 1 783 000 € de stocks au 31/12/2026 : présence à l'inventaire impossible, fiches jetées, aucun inventaire permanent, procédures alternatives non probantes. C'est une **limitation** de l'étendue de ses travaux. Ses incidences **ne peuvent pas être circonscrites** :
- elles portent sur **39,5 %** du total du bilan corrigé et **32,42 fois** le seuil de signification ;
- elles touchent plusieurs postes : stocks, variation des stocks, résultat, capitaux propres, et, par le stock d'ouverture non vérifié, la variation elle-même ;
- elles rendent incertain le **sens du résultat** : les stocks non vérifiés valent 18,77 fois le résultat corrigé de 95 000 €, et une erreur de 5,3 % suffirait à l'effacer ; or ce retour au bénéfice est au cœur du désaccord entre associés ;
- une réserve ne suffirait pas à l'utilisateur pour fonder son jugement en connaissance de cause.

**Impossibilité de certifier** [V NEP rapport § 14 ; F11 § 8.1-8.2].

**Pourquoi pas les autres (0,25 pt)** : ni **certification sans réserve** (éléments insuffisants) ; ni **réserve pour limitation** (incidences non circonscrites) ; ni **refus de certifier**, qui suppose des anomalies significatives non corrigées : la seule anomalie établie, les cartouches (85 000 €), a été **corrigée** et n'a pas d'effet sur l'opinion [V NEP rapport § 08-14].

**Ce que le rapport expose (0,25 pt)** : la partie « Opinion » formule l'impossibilité de certifier ; la partie « Fondement de l'opinion » en expose les motifs (désignation après l'inventaire, fiches de comptage non conservées, absence d'inventaire permanent, procédures alternatives non concluantes, montants en jeu) ; le rapport indique que les comptes de l'exercice précédent n'ont pas été certifiés ; les motifs sont communiqués **au préalable** à la gérante [V NEP rapport § 06, § 18 ; NEP bilan d'ouverture § 15 ; L. 821-63 I]. Le rapport est présenté aux associés qui statuent sur les comptes.

**Cas d'une réserve (0,25 pt)** : si le cabinet, désigné avant la clôture, avait assisté à l'inventaire de l'entrepôt au 31/12/2026 et avait obtenu des éléments suffisants sur le stock d'ouverture (par exemple par un inventaire observé en cours d'exercice rapproché des soldes d'ouverture et par l'examen de la marge), et que seuls les gilets en dépôt (117 000 €, **2,13 fois** le seuil) étaient restés invérifiables faute de confirmation des magasins, la limitation, chiffrée et limitée à un poste identifié, aurait été **clairement circonscrite** : **certification avec réserve pour limitation** [V NEP rapport § 11 ; NEP bilan d'ouverture § 11-12].

**Réponses tolérées**
- Le cas des seuls gilets en dépôt, sans mention du stock d'ouverture : 0,25 pt si la réserve est justifiée par le caractère circonscrit.
- Une certification avec réserve pour limitation, si le candidat discute le caractère circonscrit et chiffre la réserve : 0,25 pt sur 0,75 pour l'opinion.

**Erreurs fréquentes**
- Retenir un refus de certifier, qui suppose un désaccord (`JUR-A02`).
- Formuler une observation sur une limitation (`JUR-A02`).
- Retenir une opinion sans en exposer les motifs (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 08-14, § 18 ; C. com. R. 821-180, L. 821-63 I ; NEP bilan d'ouverture § 15 | Opinions ; motifs ; communication préalable ; comptes précédents non certifiés | [V] ; appréciation du caractère non circonscrit : [S] | F11 § 8.1-8.3, § 15.1 |

---

### Partie B – Durabilité (12 points)

### 3.11 TCFD, ISSB, ESRS ou norme volontaire ? (2,5 pts)

**Les organismes et leurs normes (1,25 pt)**

| Organisme | Rôle et normes | Perspective |
|---|---|---|
| **TCFD** (groupe de travail créé par le Conseil de stabilité financière) | Recommandations sur les informations financières liées au climat, organisées en quatre domaines : gouvernance, stratégie, gestion des risques, indicateurs et objectifs ; groupe **dissous** en octobre 2023, ses recommandations étant **reprises** dans les normes de l'ISSB ; le suivi des publications sur le climat est confié à l'ISSB | Financière (investisseurs) |
| **ISSB** (organe de normalisation de la Fondation IFRS) | IFRS S1 (exigences générales) et IFRS S2 (climat), publiées le 26/06/2023 ; base commune mondiale, applicable lorsqu'une juridiction l'adopte ou l'utilise | Financière : effets sur les flux de trésorerie, l'accès au financement, le coût du capital |
| **EFRAG** (conseiller technique de la Commission européenne) | Prépare les projets d'**ESRS**, adoptés par la Commission par actes délégués, obligatoires pour les entreprises soumises ; a préparé la norme pour les PME (« VSME »), sur la base de laquelle la Commission a adopté la **norme volontaire** (règlement délégué 2026/1560), et diffuse les orientations et modèles pour l'appliquer | **Double matérialité** (impacts et effets financiers) |

[S, F12 § 1, § 40, § 41 pour la TCFD et l'ISSB ; V règl. 2026/1563 consid. 3 pour les ESRS ; V règl. 2026/1560 art. 2 et annexe I § 5 pour la norme volontaire et les orientations de l'EFRAG ; S pour la préparation de la VSME par l'EFRAG ; F12 § 1, § 4, § 44].

**Réponse à la gérante (1,25 pt)**
- **La TCFD** n'existe plus comme groupe de travail, mais ses recommandations restent la référence du client : elles vivent dans IFRS S2. « Présenter selon la TCFD » signifie organiser l'information en gouvernance, stratégie, gestion des risques, indicateurs et objectifs.
- **Aucune norme n'est imposée** à FLOTÉLIS : elle n'est pas soumise aux ESRS, et les normes de l'ISSB ne s'appliquent que dans les juridictions qui les adoptent. Appliquer volontairement les ESRS serait disproportionné pour 48 salariés.
- **La norme volontaire** est conçue pour les entreprises non soumises de 1 000 salariés au plus et pour répondre aux demandes de leurs clients et de leurs financeurs [V règl. 2026/1560 art. 2 ; annexe I § 1-4]. **Étendue** pour le climat :
  - module de base, rubrique « Énergie et émissions de gaz à effet de serre » : consommation totale d'énergie en MWh, ventilée entre électricité et combustibles, et **estimation des émissions brutes** de gaz à effet de serre, en tonnes d'équivalent CO2, des sources détenues ou contrôlées et de l'énergie achetée [V annexe I § 32-33] ;
  - module complet, rubrique « Risques climatiques » : description des aléas climatiques et des événements liés à la transition qui créent des risques pour l'entreprise, manière dont l'exposition a été évaluée, horizons de temps, actions d'adaptation ; appréciation facultative de ces risques comme élevés, moyens ou faibles [V annexe I § 56-57].
- **Limites** :
  - pas d'analyse de double matérialité, ni d'informations aussi développées que celles de la TCFD et d'IFRS S2 sur la gouvernance, la stratégie et les effets financiers ; FLOTÉLIS ne pourra pas se dire conforme à IFRS S2 [S, F12 § 26, § 40] ;
  - publication sur une base individuelle, à partir de 2027 ; pour 2026, seul le tableau des émissions est transmis ;
  - aucune assurance n'est exigée par la norme [V considérant 5] : la vérification du cabinet est contractuelle (question 3.13) ;
  - FLOTÉLIS peut compléter sa réponse par les informations particulières demandées par le client, présentées comme telles [S].

**Réponses tolérées**
- Le sigle « VSME » pour la norme volontaire : points complets.

**Erreurs fréquentes**
- Présenter la TCFD comme un normalisateur toujours en activité, ou les normes de l'ISSB comme obligatoires dans l'Union (`JUR-A01`).
- Calculer l'assujettissement de FLOTÉLIS à la publication obligatoire, que l'énoncé écarte (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Pages TCFD, FSB et ISSB ; règl. 2026/1563 consid. 3 | Normalisateurs ; reprise des recommandations ; adoption par les juridictions | TCFD et ISSB : [S] ; EFRAG : [V] | F12 § 1, § 40, § 41 |
| Règl. délégué 2026/1560 art. 2, consid. 5, annexe I § 1-5, § 32-33, § 56-57 | Champ ; objectifs ; EFRAG ; émissions ; risques climatiques ; pas d'assurance exigée | [V] (relu le 29/12/2026) | F12 § 4, § 44, § 49 |

### 3.12 Les impacts, risques et opportunités liés au climat (2,5 pts)

**La notion (0,5 pt)**
- **Impacts** : effets positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement, liés à ses activités propres et à sa chaîne de valeur [V ESRS 1 (2026) § 39].
- **Risques et opportunités** : effets financiers, actuels ou raisonnablement attendus, sur le développement, la situation et les performances financières, les flux de trésorerie, l'accès au financement ou le coût du capital, à court, moyen et long terme [V § 47].

**Les sources des risques et des opportunités (0,5 pt)** : ils découlent a) des **impacts** de l'entreprise ; b) de ses **dépendances** à l'égard de ressources naturelles, humaines et sociales ; c) d'**autres facteurs**, comme l'exposition aux **aléas climatiques** ou les changements de réglementation [V § 48]. Des risques peuvent donc exister **sans impact préalable**, comme les risques physiques [V § 36].

**Application à FLOTÉLIS (1 pt : 0,25 pt par élément justifié)**

| Élément | Situation de FLOTÉLIS | Qualification |
|---|---|---|
| **Impact** négatif réel | Émissions de gaz à effet de serre du gaz naturel des ateliers et des presses, du gazole des camionnettes et de l'électricité achetée | Effet de l'entreprise sur l'environnement, mesuré par le tableau vérifié (questions 3.14-3.15) |
| **Risque physique** | Entrepôt inondé en février 2025 (48 000 € de mousses détruites), toiture endommagée par la tempête de novembre 2026, franchise relevée | Source c) : exposition aux aléas climatiques, sans lien avec ses impacts ; effets sur les stocks, les réparations, l'assurance, la continuité des livraisons |
| **Risque de transition** | Mousses et tissus enduits dérivés du pétrole, hausse de 14 % en 2026, répercussion annoncée du coût des émissions des fournisseurs | Sources b) et c) : dépendance à une ressource fossile et coût de la transition de l'économie ; effets sur la marge |
| **Opportunité** | Demande de gilets en matières biosourcées par les écoles de voile et le client britannique ; prototype en liège et fibres végétales | Nouveaux débouchés et fidélisation du client ; effet positif sur le chiffre d'affaires |

**Les liens entre ces éléments (0,5 pt)**
- Le risque physique naît sans impact de FLOTÉLIS : l'évaluation ne peut pas partir de ses seules émissions [V § 36].
- L'impact peut devenir un risque : un client attentif aux émissions de ses fournisseurs pourrait privilégier des concurrents moins émetteurs ; c'est la source a) [V § 48 a) ; S pour l'application].
- L'opportunité répond au même mouvement de transition que le risque lié aux matières : moins dépendre des dérivés du pétrole réduit le risque et ouvre un marché [S].

**Réponses tolérées**
- D'autres éléments tirés de l'annexe (risque de rupture de livraison des fournisseurs, opportunité de réduire la consommation de gaz des presses), correctement qualifiés : points complets.
- L'indication des horizons de temps (court terme pour les prix, moyen ou long terme pour les aléas) : valorisée dans la partie « liens ».

**Erreurs fréquentes**
- Qualifier les émissions de risque, ou l'inondation d'impact (`JUR-A01`).
- Évaluer la matérialité ou proposer des cibles de réduction, que la question n'appelle pas (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 36, § 39, § 47, § 48 | Impacts ; risques et opportunités ; sources ; risques sans impact préalable | [V] ; qualification des éléments : [S] | F12 § 6.1, § 26, § 49 |

### 3.13 Ce que vérifie le cabinet sur le tableau des émissions (2 pts)

**Objectif et assurance (0,75 pt)**
- La vérification est une **prestation** du commissaire aux comptes, définie par une **lettre de mission** [V L. 821-2 IV ; R. 821-195] : le cabinet exprime une conclusion sur la conformité du **tableau des émissions de 2026** aux critères retenus, la rubrique sur les émissions de la norme volontaire et la **note de méthode** de FLOTÉLIS, en appliquant par analogie la démarche des LD 2026 [S, F13 § 11, § 24].
- **Assurance limitée** : vérifications moindres en nature, en étendue et en durée que pour une assurance raisonnable ; conclusion de **forme négative** : le cabinet indique s'il n'a pas relevé d'erreurs, omissions ou incohérences importantes [V LD 2026, « Niveau d'assurance »]. Elle ne garantit pas l'exactitude de chaque chiffre.
- Avant d'accepter, le cabinet s'est assuré qu'il pouvait réaliser cette prestation et poursuivre sa mission de certification en restant indépendant : il ne prépare pas lui-même le tableau, ce qui exclut tout risque d'autorévision [V A. 821-55 § 15 ; code de déontologie art. 5 II].

**Ce qu'elle ne couvre pas par rapport à la certification légale (0,75 pt)** : la certification légale des informations en matière de durabilité porte, pour une entité soumise, sur quatre axes [V L. 821-54 II ; LD 2026 § 2] :
- le **processus** de détermination des informations (double matérialité, consultation du comité social et économique) : sans objet, FLOTÉLIS n'appliquant pas les ESRS et la norme volontaire ne prévoyant pas cette analyse ;
- la conformité de **toutes les informations** d'un état de durabilité : ici, le seul **tableau** des émissions ; les risques climatiques, que FLOTÉLIS ne présentera qu'à partir de 2027, ne sont pas couverts ;
- la **taxonomie** et le **balisage** : sans objet.
Le rapport est adressé à la **gérante**, qui le transmet au client, et non aux associés ; le cabinet n'a pas de mandat légal sur ces informations et n'y exerce pas ses droits d'investigation légaux : l'accès aux données résulte de la lettre de mission [S, F13 § 16].

**La différence avec l'opinion sur les comptes (0,5 pt)** : l'opinion sur les comptes est une **mission légale** fondée sur une **assurance raisonnable**, exprimée sous une **forme positive**, sur les comptes pris dans leur ensemble au regard du PCG, dans un rapport aux associés [V L. 821-53 ; NEP principes § 08]. La conclusion sur le tableau est **contractuelle**, d'assurance **limitée**, de forme **négative**, sur une seule information, au regard de critères choisis par l'entité. Ce sont deux rapports distincts, aux objets distincts : l'un ne se déduit pas de l'autre.

**Réponses tolérées**
- Une présentation en tableau comparatif (fondement, objet, critères, assurance, forme, destinataire) : points complets.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou comme une assurance raisonnable (`JUR-A01`).
- Inclure dans la mission le processus de double matérialité, la taxonomie ou le balisage (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195, L. 821-54 II, L. 821-53 ; A. 821-55 § 15 ; code de déontologie art. 5 II | Prestation ; lettre de mission ; axes de la certification légale ; indépendance | [V] | F10 § 12 ; F11 § 13.2 ; F13 § 2.1, § 11 |
| LD 2026, « Niveau d'assurance », § 2 ; NEP principes § 08 | Assurance limitée ; axes ; assurance raisonnable | [V] ; application par analogie à une prestation : [S] | F13 § 2.2-2.3, § 11, § 16, § 24 |

### 3.14 Le tableau des émissions (3 pts)

**Procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Lecture de la note de méthode** et comparaison avec la rubrique de la norme volontaire — *vérifier que les critères (périmètre de tous les sites et véhicules exploités, sources, facteurs) sont appropriés et décrits* [V LD 2026 § 8.1].
- **Prise de connaissance du processus de collecte** (entretiens avec le responsable de la maintenance et la gérante) — *identifier les risques d'omission* : un fichier de compteurs limité au site de Ploërmel [V LD 2026 § 5-6].
- **Rapprochement du périmètre** avec la liste des sites exploités, les baux et les contrats d'énergie (points de livraison) — *exhaustivité*.
- **Rapprochement des quantités avec les factures** des fournisseurs de gaz et d'électricité et avec les relevés des cartes de carburant — *exactitude et exhaustivité, à partir de documents externes* [V LD 2026 § 8.3.2].
- **Rapprochement avec les charges d'énergie comptabilisées**, en lien avec l'équipe d'audit des comptes — *cohérence avec les états financiers* [V LD 2026 § 3.2, § 11].
- **Contrôle des facteurs** avec la note de méthode et **recalcul** quantité × facteur — *exactitude*.
- **Procédure analytique** (évolution par rapport à 2025, émissions rapportées à l'activité) et **déclaration écrite** de la gérante — *vraisemblance ; exhaustivité des données communiquées* [V LD 2026 § 4, § 8.3.2].

**Recalcul (1,25 pt)**

| Source | Quantité × facteur | Émissions transmises (t) | Émissions conformes à la note (t) |
|---|---|---:|---:|
| Gaz naturel – site de Ploërmel | 1 400 MWh × 230 kg | 322 | 322 |
| Gaz naturel – atelier de découpe | 500 MWh × 230 kg | — | 115 |
| **Gaz naturel** | 1 900 MWh × 230 kg | 322 | **437** |
| Gazole – trois camionnettes | 40 000 l × 3,2 kg | 128 | 128 |
| Électricité – site de Ploërmel | 900 MWh × 50 kg | 45 | 45 |
| Électricité – atelier de découpe | 300 MWh × 50 kg | — | 15 |
| **Électricité** | 1 200 MWh × 50 kg | 45 | **60** |
| **Total** | | **495** | **625** |

| Élément | Calcul | Résultat |
|---|---|---:|
| Écart (atelier de découpe omis) | 625 − 495 | 130 t |
| Écart rapporté aux émissions conformes | 130 / 625 | 20,8 % |
| Seuil de la lettre de mission | 5 % × 625 | 31,25 t |
| Rapport de l'écart au seuil | 130 / 31,25 | 4,16 |

**Conclusion (0,5 pt)** : l'écart de **130 tonnes**, **20,8 %** des émissions conformes, soit **4,16 fois** le seuil de 5 %, est une **omission importante**. Elle tient au **périmètre** (fichier des compteurs du seul site de Ploërmel), non aux facteurs ni aux calculs, que le recalcul confirme. L'argument de la gérante est inopérant : la note de méthode retient **tous les sites exploités au cours de l'exercice**, et l'atelier, exploité par FLOTÉLIS (bail, machines, salariés), a émis ces 130 tonnes pendant l'exercice, même s'il n'a fonctionné que six mois. La comparaison avec 2025 s'obtient en expliquant l'ouverture de l'atelier, non en l'omettant. Le cabinet demande la correction (625 tonnes).

**Réponses tolérées**
- Un seuil arrondi à 31 tonnes (rapport de 4,19) : points complets.
- Un écart rapporté aux émissions transmises (130 / 495 = 26,3 %), si la base est indiquée : points complets.

**Erreurs fréquentes**
- Retenir six mois « annualisés », ou exclure l'atelier parce qu'il est loué (`JUR-A06`).
- Proposer à FLOTÉLIS d'autres informations au lieu de vérifier celle qu'elle transmet (`JUR-A05`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 5-6, § 8.1, § 8.3.2, § 11, § 12 | Démarche ; périmètre ; techniques ; cohérence avec les comptes | [V] ; application par analogie : [S] | F13 § 3, § 7, § 20, § 29 |
| Règl. délégué 2026/1560 annexe I § 32-33 | Émissions des sources détenues ou contrôlées et de l'énergie achetée | [V] | F12 § 44, § 49 |

### 3.15 La conclusion sur le tableau des émissions (2 pts)

**Conclusion (0,75 pt)** : l'omission de 130 tonnes est une erreur **importante** (question 3.14), **non corrigée** par la gérante le 13/03/2027. Elle est **circonscrite** : un site, deux sources, un montant chiffré ; le gazole, les facteurs et les calculs sont conformes, et une réserve exposant l'écart suffit au client pour fonder son jugement. **Avis de conformité assorti d'une réserve motivée**, formulé sous une forme négative, la réserve décrivant l'omission de l'atelier de découpe et son montant [V LD 2026 § 17 ; F13 § 4.2-4.3].

**Pourquoi pas les autres (0,5 pt)**
- **Avis de conformité** : il subsiste une erreur importante non corrigée ; une observation ne peut pas la remplacer [V F13 § 4.4].
- **Avis de non-conformité** : les incidences sont circonscrites.
- **Impossibilité d'émettre un avis** : aucune limitation ; le cabinet a obtenu toutes les factures.

**Cas d'un avis de non-conformité (0,25 pt)** : si les erreurs non corrigées avaient touché l'ensemble du tableau, de sorte que ses incidences ne puissent être circonscrites : par exemple des quantités tirées de compteurs internes non rapprochés pour toutes les sources, avec des écarts aux factures sur chacune, ou des facteurs erronés pour toutes les sources [S, F13 § 4.3].

**Comparaison avec l'opinion sur les comptes (0,5 pt)** : deux rapports, deux objets.
- Sur les **comptes**, le cabinet n'a pas pu vérifier l'existence des stocks : **limitation** non circonscrite, **impossibilité de certifier** (question 3.10) ; mission légale, assurance raisonnable, rapport aux associés.
- Sur le **tableau**, il a tous les éléments, mais la gérante refuse une correction : **désaccord** circonscrit, **avis de conformité assorti d'une réserve motivée** ; prestation, assurance limitée, rapport à la gérante transmis au client.
- La même grille s'applique (nature du problème, importance, caractère circonscrit). L'impossibilité de certifier ne s'étend pas au tableau : les émissions reposent sur les factures d'énergie et les relevés de carburant, non sur les stocks, et les charges d'énergie n'appellent aucune remarque dans les comptes.

**Réponses tolérées**
- Un avis de non-conformité, si le candidat soutient que l'omission d'un site dénature tout le tableau et discute le caractère circonscrit : 0,25 pt sur 0,75 pour la conclusion.

**Erreurs fréquentes**
- Reporter l'impossibilité de certifier les comptes sur la conclusion relative au tableau (`JUR-A02`).
- Formuler une observation sur une erreur non corrigée (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; réserve motivée ; forme négative | [V] ; qualification : [S] | F13 § 4.2-4.4, § 29 |
| NEP rapport § 14 | Impossibilité de certifier | [V] | F11 § 8.1 |
