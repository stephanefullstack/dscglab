# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 53

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 31/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.13 | `exercices/ex154_consolidation_ifrs_obligations_cotees_rupture_chaine_couts_emprunt_jv_oci_investissement_net_ron_goodwill_complet` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.10 | `exercices/ex155_fusion_endroit_valeur_reelle_controle_distinct_actions_propres_reduction_capital_soulte_deficit_agrement` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex156_audit_emprunts_sca_helicopteres_cocommissariat_desaccord_durabilite_ecart_remuneration` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Bases d'évaluation du cadre conceptuel ; atelier, emprunt obligataire et titres EXOVALD | `2.1.a` Cadre conceptuel de l'IASB | 2,5 |
| 1.2 Obligation de consolider ; IFRS imposées par l'admission des obligations ; après 2031 | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Rupture de chaîne pour ADAPTÉO ; périmètre | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Goodwill complet ou partiel : conséquences du choix | `2.1.d` Conséquences des choix sur l'information financière | 2,5 |
| 1.5 Instructions de consolidation et liasse de la filiale roumaine | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 Amortissements dérogatoires de TABLÉVIA | `2.2.b` Retraitements préparatoires (écritures fiscales) | 2 |
| 1.7 Coûts d'emprunt de l'atelier de TABLÉVIA | `2.2.c` Retraitements communs (coûts d'emprunt) | 3,5 |
| 1.8 Catégories d'instruments financiers ; titres EXOVALD à la juste valeur par les autres éléments du résultat global | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 3,5 |
| 1.9 Conversion de MOVÉLIANE Romania ; prêt faisant partie de l'investissement net | `2.2.e` Conversion des comptes | 4 |
| 1.10 Marge montante ; autres opérations internes | `2.2.f` Comptes réciproques et résultats internes | 3,5 |
| 1.11 a Actif net identifiable d'ÉLECTROVANE ; goodwill complet | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.11 b Écarts d'évaluation, élimination des titres, amortissement | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.12 a Partage de TABLÉVIA, de MOVÉLIANE Romania et d'ÉLECTROVANE | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.12 b Mise en équivalence de KINÉTRA et d'ADAPTÉO | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.12 c Capitaux propres consolidés et résultat net | `2.2.h` Partage des capitaux propres | 2 |
| 1.13 État du résultat net et des autres éléments du résultat global | `2.3.a` Documents de synthèse consolidés | 4,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `AERG` = autres éléments du résultat global cumulés (réserve de juste valeur) ; `ECV` = écart de conversion du bilan converti, avant partage ; `ECV_G` = écart de conversion, part du groupe ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.TABLEVIA` ; `261.MOVELIANE` : titres détenus par MOVÉLIANE).

---

### 1.1 Les bases d'évaluation et la proposition de l'administratrice (2,5 pts)

**Les bases d'évaluation du cadre de 2018 (1 pt).**
- **Coût historique** : information tirée, au moins en partie, du prix de la transaction ou de l'événement à l'origine de l'élément ; il est réduit quand un actif se déprécie ; le **coût amorti** est la manière de l'appliquer aux actifs et passifs financiers [V résumé officiel du cadre, p. 12 ; F03 § 25.4] (0,25 pt).
- **Valeur actuelle** : information mise à jour pour refléter les conditions à la date d'évaluation : **juste valeur** (prix de vente d'un actif ou de transfert d'un passif entre participants de marché), **valeur d'utilité** d'un actif ou **valeur d'exécution** d'un passif (attentes propres à l'entité), **coût actuel** (prix d'acquisition actuel d'un actif équivalent) [V p. 12 ; F03 § 13, § 25.4] (0,25 pt).
- **Choix** : la base retenue doit fournir une information **pertinente** et donner une **représentation fidèle**, sous la contrainte du **coût** ; la pertinence dépend des **caractéristiques de l'élément** (variabilité de ses flux, sensibilité aux facteurs de marché) et de **la manière dont il contribue aux flux de trésorerie futurs** ; le cadre prévoit que cet examen conduise à retenir **des bases différentes pour des éléments différents** [V p. 13 ; F03 § 25.4] (0,5 pt).

**Application aux trois éléments (1 pt).**
- **Atelier de TABLÉVIA : coût historique** (modèle du coût, manuel, point 3). Il est utilisé avec d'autres actifs pour produire des tables ; il ne génère pas de flux par lui-même et TABLÉVIA ne compte pas le vendre : le coût, amorti sur la durée d'utilité, rattache sa consommation aux produits de chaque période et donne une information pertinente sur la marge [V p. 13 ; S F03 § 25.4]. La norme permet le modèle de la réévaluation, mais pour toute une **catégorie** d'immobilisations et non pour un bien choisi [V IAS 16 § 29-30 ; F04 R3] ; le groupe ne l'a pas retenu (0,25 pt).
- **Emprunt obligataire : coût amorti** (famille du coût historique). C'est un **passif financier évalué au coût amorti** [V IFRS 9 § 4.2.1 ; F04 R11] : MOVÉLIANE paie les intérêts puis rembourse 20 000 000 € en 2031 ; ces flux contractuels, et non le cours de bourse de l'obligation, intéressent les lecteurs pour un passif conservé jusqu'à l'échéance [S F03 § 42] (0,25 pt).
- **Titres EXOVALD : juste valeur** (valeur actuelle). Un placement en instruments de capitaux propres n'a pas de flux contractuels de principal et d'intérêts : il est évalué à la juste valeur ; l'option exercée en 2025 ne change que la présentation des variations (autres éléments du résultat global au lieu du résultat) [V IFRS 9 § 4.1.4, 5.7.5 ; F04 R11]. Leur valeur dépend du succès de la technologie et des prix des levées de fonds : le coût de 2025 n'en dirait plus rien (0,5 pt).

**Appréciation de la proposition (0,5 pt).** Le mélange n'est pas une incohérence : il résulte de l'application des normes, chaque élément étant évalué selon sa nature et sa contribution aux flux. Les normes l'organisent : des actifs évalués selon des bases différentes sont présentés dans des **postes distincts** [V IAS 1 § 59 ; F03 § 13], et les notes indiquent les bases retenues [V IFRS 7 § 21]. Le groupe ne peut pas porter **tous** ses actifs à leur valeur de marché : il n'applique une valeur actuelle que là où une norme l'impose ou lui ouvre une option, dans ses conditions (catégorie entière pour les immobilisations, choix à la comptabilisation initiale pour les titres). Pour l'atelier, bâtiment spécialisé sans marché actif, une juste valeur serait de surcroît très incertaine, au détriment de la représentation fidèle.

**Réponses tolérées** : présentation des bases sans le coût actuel (0,25 pt perdu) ; mention de la valeur recouvrable d'un actif sans calcul.

**Erreurs fréquentes** : juste valeur présentée comme la seule base « fidèle » ; emprunt obligataire évalué au cours de bourse ; option des titres EXOVALD présentée comme un choix de base d'évaluation (elle ne touche que la présentation des variations) ; définitions de l'actif et du passif récitées au lieu des bases d'évaluation (`JUR-F01`, `JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel (2018), résumé officiel, p. 12 et 13 | Coût historique, valeur actuelle ; facteurs de choix ; bases différentes | [V] (résumé officiel) ; application : [S] | F03 § 13, § 25.4, § 42 |
| IAS 1 § 59 ; IFRS 7 § 21 | Postes distincts ; information sur les bases | [V] | F03 § 13 |
| IAS 16 § 29-30 ; IFRS 9 § 4.1.4, 4.2.1, 5.7.5 | Modèle du coût ou de la réévaluation par catégorie ; passif au coût amorti ; titres de capitaux propres | [V] | F04 R3, R11 |

---

### 1.2 Obligation de consolider et référentiel imposé (2,5 pts)

**Obligation (0,75 pt).** Une société commerciale qui contrôle de manière exclusive ou conjointe une ou plusieurs entreprises établit et publie des comptes consolidés [V C. com. L. 233-16 ; F03 § 1.1] : MOVÉLIANE, SA, contrôle TABLÉVIA, MOVÉLIANE Romania et ÉLECTROVANE. Aucune exemption :
- le 1° de L. 233-17 suppose qu'elle soit contrôlée par une entreprise qui la consolide (aucune entreprise ne la contrôle) et qu'elle n'ait pas de valeurs mobilières admises sur un marché réglementé (ses obligations le sont) ;
- le 2° vise l'ensemble qui n'est pas un **grand groupe** : l'ensemble MOVÉLIANE dépasse les trois seuils (30 000 000 € de total du bilan, 60 000 000 € de chiffre d'affaires net, 250 salariés) aux clôtures de 2025 et de 2026 (88 600 000 € et 104 200 000 € ; 89 400 000 € et 98 000 000 € ; 575 et 640 salariés), et il comprend une entité dont des titres financiers sont admis sur un marché réglementé [V L. 230-2, D. 230-2, L. 233-17, L. 123-16-2 ; F03 § 1.1, § 31.1].

**Référentiel : les IFRS s'imposent (1 pt).**
- Les sociétés d'un État membre dont **les titres** sont admis à la négociation sur un marché réglementé **à la date de clôture** établissent leurs comptes consolidés selon les IFRS adoptées ; le texte ne distingue pas les actions des titres de créance, et il a prévu une mesure transitoire pour les sociétés dont **seules les obligations** étaient admises, ce qui confirme qu'elles sont visées [V règlement (CE) n° 1606/2002, art. 4, art. 9 a) et considérant 17 ; F03 § 19.1, § 24.1] (0,5 pt).
- Les obligations de MOVÉLIANE sont admises sur Euronext Paris, marché réglementé, aux clôtures de 2026 et de 2027 : les comptes consolidés de ces exercices **doivent** suivre les IFRS adoptées ; le retour au règlement ANC n° 2020-01 est impossible, quel qu'en soit le coût. L'option ouverte aux sociétés non cotées (L. 233-24) ne la concerne pas tant qu'un titre est admis [V F03 § 1.2, § 31.1] (0,5 pt).

**Après le remboursement de 2031 (0,75 pt).** Si, à la clôture d'un exercice, plus aucun titre du groupe n'est admis sur un marché réglementé (remboursement le 15/06/2031, donc dès la clôture du 31/12/2031, sauf nouvelle émission admise d'ici là), l'obligation d'appliquer les IFRS tombe ; l'obligation de consolider demeure tant que l'ensemble est un grand groupe. MOVÉLIANE pourra alors **conserver les IFRS adoptées** (L. 233-24) ou appliquer le **règlement ANC n° 2020-01**, dans son intégralité [V art. 111-1 ; F03 § 25.5, § 28.2]. Le choix tiendra compte de la **comparabilité** des comptes d'une année sur l'autre et des attentes du fonds et des prêteurs [S F03 § 25.5].

**Réponses tolérées** : seuils appréciés sans la condition des deux clôtures, si la conclusion est juste (0,25 pt perdu) ; date de 2031 discutée sans préciser l'exercice concerné.

**Erreurs fréquentes** : IFRS jugées facultatives parce que les **actions** ne sont pas cotées ; option de L. 233-24 présentée comme ouverte ; obligation de consolider confondue avec l'obligation d'appliquer les IFRS (elle survit au remboursement) (`JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 230-2, D. 230-2, L. 123-16-2 | Obligation ; grand groupe ; exemptions fermées | [V] | F03 § 1.1, § 31.1 |
| Règlement (CE) n° 1606/2002, art. 4, art. 9 a), considérant 17 ; C. com. L. 233-24 | IFRS obligatoires pour une société dont seules les obligations sont admises ; appréciation à la clôture ; option | [V] ; application : [S] | F03 § 1.2, § 19.1, § 24.1, § 25.5 |
| Règlement ANC n° 2020-01, art. 111-1 | Application intégrale du règlement | [V] | F03 § 28.2 |

---

### 1.3 Rupture de chaîne et périmètre (3 pts)

**ADAPTÉO : pourcentage de contrôle (0,75 pt).** On additionne les droits de vote détenus par la consolidante et par les entités **qu'elle contrôle exclusivement** [V F03 § 2, § 4.1]. KINÉTRA n'est pas contrôlée par MOVÉLIANE (30 %, deux sièges sur sept, décisions à la majorité, aucun pacte) : ses 20 % ne s'ajoutent pas ; elle vote selon ses propres dirigeants. Pourcentage de contrôle : **22 %**. Avec plus de 20 % des droits de vote, un siège sur cinq au comité de direction et la distribution d'une partie de la gamme, MOVÉLIANE exerce une **influence notable**, sans contrôle (aucun accord, aucun veto, les fondateurs gardent 58 %) : **mise en équivalence** [V IAS 28 § 5, 6, 16 ; F03 § 2, § 3].

**Pourcentage d'intérêt (1 pt).**
- Selon les IFRS, la part du groupe dans une entreprise associée agrège les participations de la société mère et de ses **filiales** ; celles des **autres entreprises associées** du groupe ne sont pas prises en compte [V IAS 28 § 27 ; F03 § 4.2] : intérêt **22 %** (0,5 pt).
- Par la méthode directe appliquée à toutes les chaînes, sans cette règle : 22 % + 30 % × 20 % = **28 %**. C'est le calcul retenu par le corrigé du sujet zéro selon le règlement ANC, qui ne contient pas de disposition équivalente [V F03 § 4.1, § 4.2] (0,25 pt).
- Raison : la même phrase de la norme précise que, lorsqu'une entreprise associée a elle-même des entreprises associées, le résultat et l'actif net retenus pour sa mise en équivalence sont ceux de **ses** états financiers, quote-part de ses propres entreprises associées comprise [V IAS 28 § 27]. Les 20 % d'ADAPTÉO détenus par KINÉTRA sont donc déjà dans l'actif net et le résultat de KINÉTRA (annexe 1.10), dont le groupe prend 30 % : ajouter 6 % à la participation directe compterait cette part **deux fois** (0,25 pt).

**Autres liens (0,5 pt).** ÉLECTROVANE : 80 % des droits de vote, trois membres sur quatre du comité de direction qui arrête budget, investissements et prix : **contrôle exclusif**, intégration globale, intérêt 80 %, PNC 20 % [V IFRS 10 § 7 ; F03 § 2]. KINÉTRA : 30 %, deux sièges sur sept : **influence notable**, mise en équivalence [V IAS 28 § 5, 6]. EXOVALD : 8 %, aucun siège ni opération : présomption d'absence d'influence notable non renversée ; **hors périmètre**, titres traités comme un actif financier selon IFRS 9 (question 1.8).

**Périmètre au 31/12/2026 (0,75 pt).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe |
|---|---:|---|---|---:|
| TABLÉVIA | 100 % | Exclusif | Intégration globale | 100 % |
| MOVÉLIANE Romania | 100 % | Exclusif | Intégration globale | 100 % |
| ÉLECTROVANE (depuis le 01/01/2026) | 80 % | Exclusif | Intégration globale | 80 % (PNC 20 %) |
| KINÉTRA | 30 % | Influence notable | Mise en équivalence | 30 % |
| ADAPTÉO | 22 % | Influence notable | Mise en équivalence | 22 % |
| EXOVALD | 8 % | Aucun | Hors périmètre (actif financier) | – |

**Réponses tolérées** : intérêt d'ADAPTÉO présenté à 22 % sans l'explication du double comptage (0,25 pt perdu) ; EXOVALD omise du tableau si elle est exclue dans le texte.

**Erreurs fréquentes** : contrôle d'ADAPTÉO porté à 42 % en additionnant les voix de KINÉTRA ; intérêt de 28 % retenu en IFRS ; contrôle conjoint d'ADAPTÉO imaginé avec KINÉTRA sans accord contractuel ; EXOVALD mise en équivalence (`JUR-G01`, `JUR-F07`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 28 § 5, 6, 16, 27 | Influence notable ; mise en équivalence ; part du groupe et actif net de l'entreprise associée | [V] ; application : [S] | F03 § 2, § 4.2, § 42 |
| IFRS 10 § 7 | Contrôle | [V] | F03 § 2 |
| Corrigé du sujet zéro (règlement ANC) | Chaînes par une entité mise en équivalence incluses | [V] (corrigé) | F03 § 4.1, § 4.2 |

---

### 1.4 Goodwill complet ou partiel : conséquences du choix (2,5 pts)

**Les deux options, à la date d'acquisition (0,75 pt).** Pour chaque regroupement, le groupe évalue les PNC soit à leur **juste valeur**, soit à leur **quote-part de l'actif net identifiable** [V IFRS 3 § 19 ; F05 § 2] ; actif net identifiable à la juste valeur : 5 700 000 € (question 1.11 a).

| | Goodwill complet (choix du groupe) | Goodwill partiel |
|---|---:|---:|
| PNC à la date d'acquisition | 1 500 000 (juste valeur) | 20 % × 5 700 000 = 1 140 000 |
| Goodwill = 6 400 000 + PNC – 5 700 000 | **2 200 000** | **1 840 000** |
| dont attribuable aux propriétaires de MOVÉLIANE | 1 840 000 | 1 840 000 |
| dont attribuable aux PNC | 360 000 | – |

**Ce que le choix change (1 pt).**
- **État de la situation financière** : goodwill et PNC majorés de **360 000 €** ; le total de l'actif et le **total des capitaux propres** augmentent d'autant ; les **capitaux propres attribuables aux propriétaires** de MOVÉLIANE sont **inchangés** (la différence revient aux PNC) [V F05 § 2.1] (0,5 pt).
- **Résultat** : aucun effet en 2026, le goodwill n'étant pas amorti ; la répartition du résultat (80 / 20) est la même. Si une perte de valeur du goodwill devait un jour être constatée, une partie en serait imputée aux PNC avec le goodwill complet [S F05 § 13] (0,25 pt).
- **Lecture par la banque** : des capitaux propres totaux plus élevés améliorent légèrement un ratio d'endettement calculé sur le total des capitaux propres, sans rien changer à la trésorerie, aux dettes ni à la part des propriétaires ; un banquier qui raisonne sur les capitaux propres attribuables, ou qui retranche le goodwill, ne voit aucune différence. L'option est donc de présentation ; les notes indiquent la base d'évaluation retenue pour les PNC et les données de la juste valeur [V IFRS 3 B64 o) ; F05 § 13] (0,25 pt).

**Pourquoi la juste valeur (0,5 pt).** Le goodwill complet représente celui de **l'entreprise entière**, et les PNC figurent pour leur valeur, établie par un évaluateur. La juste valeur des 20 % (1 500 000 €) est inférieure à la quote-part du prix payé (6 400 000 / 80 % × 20 % = 1 600 000 €) : le prix payé par MOVÉLIANE comprend une prime de contrôle, que les actions du fondateur n'ont pas ; le goodwill complet n'est donc pas une simple extrapolation du goodwill du groupe.

**Règlement ANC n° 2020-01 (0,25 pt).** Les intérêts minoritaires sont calculés sur la quote-part de l'actif net réévalué ; l'écart d'acquisition ne porte que sur la quote-part acquise (pas de goodwill complet), et le coût d'acquisition des titres comprend les frais d'acquisition nets d'impôt [V art. 231-2, 232-1 ; F05 § 2.1, § 5].

**Réponses tolérées** : comparaison présentée par le seul écart de 360 000 €, si son effet sur les capitaux propres attribuables est indiqué.

**Erreurs fréquentes** : goodwill complet calculé comme 6 400 000 / 80 % – 5 700 000 = 2 300 000 (juste valeur des PNC remplacée par une extrapolation du prix) ; écart de 360 000 € attribué aux propriétaires ; effet sur le résultat annoncé (`JUR-F07`, `JUR-G04`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 19, 32, B64 o) | Option d'évaluation des PNC ; goodwill ; informations | [V] ; lecture par la banque : [S] | F05 § 2, § 2.1, § 13 |
| Règlement ANC n° 2020-01, art. 231-2, 232-1 | Écart d'acquisition sur la quote-part acquise ; frais dans le coût | [V] | F05 § 2.1, § 5 |

---

### 1.5 Instructions de consolidation et liasse de MOVÉLIANE Romania (2,5 pts)

**Pourquoi des instructions (1 pt).**
- **Calendrier** : les comptes consolidés sont arrêtés en mars ; la direction financière doit recevoir toutes les liasses à la même date (15 janvier) et rapprocher les opérations internes (20 janvier) avant de cumuler, éliminer et partager (manuel, point 1) (0,25 pt).
- **Référentiel et méthodes du groupe** : les comptes consolidés sont établis selon des **méthodes comptables uniformes** ; une filiale qui applique d'autres méthodes voit ses états retraités [V IFRS 10 § 19, B87 ; F04 § 1, § 21.2]. Des comptes conformes au droit roumain ne suffisent pas : la liasse est établie selon les méthodes du groupe (IFRS), d'où le mot « retraitée » (0,25 pt).
- **Plan de comptes du groupe** : chaque filiale classe ses montants dans les mêmes postes, par une table de passage du plan de comptes roumain vers celui du groupe ; le cumul et les états consolidés en dépendent (0,25 pt).
- **Opérations avec le groupe** : pour éliminer complètement les soldes, produits, charges et résultats internes, chaque société déclare ses opérations avec les autres ; les deux déclarations sont rapprochées [V IFRS 10 B86 c) ; F04 R14]. Ici, la dette envers MOVÉLIANE (10 200 000 RON) et les intérêts (306 000 RON, soit 60 000 €) doivent correspondre à la créance et au produit de MOVÉLIANE (0,25 pt).

**Place de la liasse dans les étapes (0,75 pt).**
1. Liasse en lei, retraitée aux méthodes du groupe par la filiale ; retraitements des sociétés françaises par la direction financière (C1, C2, C3) et évaluation à la juste valeur des actifs d'ÉLECTROVANE (C10, C12).
2. **Conversion** de la liasse de MOVÉLIANE Romania en euros par la méthode du cours de clôture, puis reclassement de la perte de change sur le prêt (C4).
3. Cumul des sociétés intégrées et élimination des opérations internes (C5 à C9).
4. Élimination des titres et partage (C11, C13 à C15), puis mise en équivalence de KINÉTRA et d'ADAPTÉO (C16, C17) et établissement des états.

**Contrôles avant intégration (0,75 pt).** Équilibre de la liasse et concordance avec les comptes roumains vérifiés par l'auditeur local (résultat, capitaux propres) ; table de passage complète ; capitaux propres d'ouverture égaux à ceux retenus en 2025 (4 650 000 RON de capital, 3 000 000 RON de réserves) ; concordance des soldes et des flux internes avec MOVÉLIANE, la dette en lei divisée par le cours de clôture devant redonner 2 000 000 € ; cohérence des variations d'une année sur l'autre (chiffre d'affaires, marge, effectifs). Les écarts sont expliqués et corrigés avant le cumul.

**Réponses tolérées** : étapes présentées sous forme de tableau ; contrôles regroupés en trois catégories (exhaustivité, concordance, cohérence).

**Erreurs fréquentes** : conversion placée après les éliminations ; liasse jugée inutile parce que les comptes sont audités localement ; élimination des opérations internes faite sans rapprochement préalable (`JUR-G01`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 19, B86 c), B87 | Méthodes uniformes ; éliminations | [V] ; organisation des travaux : [S] | F04 § 1, § 21.2, R14 |

---

### 1.6 Amortissements dérogatoires de TABLÉVIA (2 pts)

**Justification (0,5 pt).** Passés pour la seule application de la législation fiscale (mode dégressif), les amortissements dérogatoires ne répartissent pas le montant amortissable sur la durée d'utilité et ne traduisent aucune obligation : ils sont **éliminés** ; déduits du résultat imposable, ils seront imposés lors de leur reprise : **impôt différé passif** [V F04 R1 ; IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15].

**Incidence (0,75 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Dérogatoires éliminés | + 240 000 | + 30 000 (50 000 – 20 000) | Compte 145 : – 270 000 |
| Impôt différé passif (25 %) | – 60 000 | – 7 500 | IDP 67 500 |
| **Net** | **+ 180 000** | **+ 22 500** | |

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires de TABLÉVIA** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires | 270 000 | |
| IDP | Impôt différé passif (270 000 × 25 %) | | 67 500 |
| RSV.TABLEVIA | Réserves TABLÉVIA (240 000 × 75 %) | | 180 000 |
| RST.TABLEVIA | Résultat TABLÉVIA (30 000 × 75 %) | | 22 500 |

**C1R – Compte de résultat – Annulation de la dotation et de la reprise de 2026** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7872 | Reprises sur provisions réglementées (immobilisations) | 20 000 | |
| CH_ID | Charge d'impôt différé (30 000 × 25 %) | 7 500 | |
| RES_CR | Résultat | 22 500 | |
| 6872 | Dotations aux provisions réglementées (immobilisations) | | 50 000 |

**Réponses tolérées** : impôt différé présenté en deux temps (60 000 à l'ouverture, 7 500 en 2026).

**Erreurs fréquentes** : solde de clôture entier porté en résultat ; dotation nette prise avec le mauvais signe (résultat diminué) ; impôt différé actif (`JUR-G04`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15 | Élimination ; impôt différé passif | [V] (application : S) | F04 R1 |

---

### 1.7 Coûts d'emprunt de l'atelier de TABLÉVIA (3,5 pts)

**Justification (1 pt).**
- Les coûts d'emprunt directement attribuables à la construction d'un **actif qualifié**, actif qui exige une longue période de préparation avant de pouvoir être utilisé, sont **obligatoirement** incorporés à son coût [V IAS 23 § 5, 8 ; F04 R6] ; l'atelier, construit en douze mois, en est un. Le plan comptable général laisse le choix entre l'incorporation et les charges [V PCG art. 213-9 ; F04 R6] : TABLÉVIA a choisi les charges, le groupe incorpore (manuel, point 3) : retraitement d'homogénéisation (0,5 pt).
- Emprunt **spécifique** : on incorpore les intérêts réels de la période, sans produit de placement à déduire [V § 12] ; période : du début des travaux et du déblocage (01/10/2025) à l'achèvement (30/09/2026) [V § 17, 22] ; les intérêts du quatrième trimestre 2026 restent en charges (0,25 pt).
- Intérêts déduits fiscalement à mesure : la base fiscale de l'atelier est inférieure à sa valeur consolidée : **impôt différé passif** [V IAS 12 § 15 ; F04 R6] (0,25 pt).

**Calculs (1 pt).**

| | Montant |
|---|---:|
| Intérêts de 2025 (3 200 000 × 3,75 % × 3/12) : réserves | 30 000 |
| Intérêts de 2026 incorporés (3 200 000 × 3,75 % × 9/12) | 90 000 |
| Intérêts incorporés au coût de l'atelier | **120 000** |
| Intérêts du 01/10 au 31/12/2026, restés en charges | 30 000 |
| Amortissement complémentaire de 2026 (120 000 / 25 × 3/12) | **1 200** |

| | Réserves (2025) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Intérêts incorporés | + 30 000 | + 90 000 | Atelier + 120 000 |
| Amortissement complémentaire | – | – 1 200 | Amortissements – 1 200 |
| **Avant impôt** | **+ 30 000** | **+ 88 800** | + 118 800 |
| Impôt différé passif (25 %) | – 7 500 | – 22 200 | IDP 29 700 |
| **Net** | **+ 22 500** | **+ 66 600** | |

Valeur nette consolidée de l'atelier au 31/12/2026 : 3 320 000 – (32 000 + 1 200) = 3 286 800 € (comptes individuels : 3 168 000 €).

**C2 – Bilan, 31/12/2026 – Intérêts incorporés au coût de l'atelier** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2131 | Bâtiments – atelier de Chalais (30 000 + 90 000) | 120 000 | |
| 2813 | Amortissements des constructions – complément | | 1 200 |
| IDP | Impôt différé passif (118 800 × 25 %) | | 29 700 |
| RSV.TABLEVIA | Réserves TABLÉVIA (30 000 × 75 %) | | 22 500 |
| RST.TABLEVIA | Résultat TABLÉVIA (88 800 × 75 %) | | 66 600 |

**C2R – Compte de résultat** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles – complément | 1 200 | |
| CH_ID | Charge d'impôt différé (88 800 × 25 %) | 22 200 | |
| RES_CR | Résultat | 66 600 | |
| 6611 | Intérêts des emprunts et dettes – intérêts du 01/01 au 30/09/2026 incorporés | | 90 000 |

**Réponses tolérées** : écriture de bilan présentée en deux temps (incorporation, puis amortissement).

**Erreurs fréquentes** : intérêts de 2026 incorporés en totalité (120 000) ; intérêts de 2025 portés au résultat de 2026 ; amortissement complémentaire calculé sur douze mois ; impôt différé actif (`JUR-G04`, `JUR-G06`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 23 § 5, 8, 12, 17, 22 ; PCG art. 213-9 | Actif qualifié ; incorporation obligatoire ; emprunt spécifique ; période ; option du PCG | [V] | F04 R6, § 29 |
| IAS 12 § 15 | Différence temporelle imposable | [V] (application : S) | F04 R6 |

---

### 1.8 Catégories d'instruments financiers et titres EXOVALD (3,5 pts)

**Catégories et classement (1,25 pt).** Les cinq catégories retenues par le sujet zéro sont : actifs au coût amorti ; actifs à la juste valeur par les autres éléments du résultat global ; actifs à la juste valeur par le résultat ; passifs au coût amorti ; passifs à la juste valeur par le résultat [V F04 R11] (0,25 pt). Un actif est au coût amorti s'il est détenu pour en percevoir les flux contractuels et que ces flux sont uniquement du principal et des intérêts ; la juste valeur par le résultat est la catégorie par défaut [V IFRS 9 § 4.1.1, 4.1.2, 4.1.4] ; les passifs sont au coût amorti, sauf exceptions [V § 4.2.1].

| Élément | Catégorie | Évaluation |
|---|---|---|
| Créances clients | Actif au coût amorti (encaissement des flux, principal seul) | Coût amorti : montant facturé, sans actualisation à 60 jours |
| Prêt à MOVÉLIANE Romania (chez MOVÉLIANE) | Actif au coût amorti (principal et intérêts, détenu pour les encaisser) | Coût amorti ; **éliminé** dans les comptes consolidés (question 1.10) |
| Parts du fonds d'actions d'ÉLECTROVANE | Actif à la juste valeur par le résultat (flux qui ne sont pas uniquement du principal et des intérêts ; parts rachetables, qui ne sont pas des instruments de capitaux propres : option exclue) | Juste valeur (150 000 € au 31/12/2026, égale au coût : aucun retraitement) |
| Titres EXOVALD | Actif à la juste valeur par les autres éléments du résultat global, sur option | Juste valeur |
| Emprunt obligataire | Passif au coût amorti | 20 000 000 € (annexe 1.3) |
| Emprunt bancaire de TABLÉVIA | Passif au coût amorti | 3 200 000 € |
| Dettes fournisseurs | Passif au coût amorti | Montant facturé |
| Passifs à la juste valeur par le résultat | Aucun (ni dérivé, ni passif de transaction) | – |

(1 pt pour le tableau.)

**Titres EXOVALD : traitement (0,75 pt).** Placement en instruments de capitaux propres, ni détenu à des fins de transaction ni consolidé : sans option, juste valeur par le résultat ; le groupe a exercé à l'acquisition l'**option irrévocable**, titre par titre, de présenter les variations de juste valeur dans les **autres éléments du résultat global** [V IFRS 9 § 4.1.4, 5.7.5 ; F04 R11]. Les titres sont portés à leur juste valeur (520 000 €) au lieu du coût des comptes individuels ; l'impôt différé sur l'écart entre juste valeur et base fiscale suit l'élément sous-jacent et va lui aussi en autres éléments du résultat global [V IAS 12 § 61A a) ; F04 R11]. Ces titres ne font l'objet d'aucune dépréciation selon IFRS 9 ; un dividende éventuel irait en résultat [V § 5.5.1, 5.7.6].

**Montants au 31/12/2026 (0,5 pt).**

| | Réserve de juste valeur (2025) | Autres éléments du résultat global 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Juste valeur – coût | + 60 000 (460 000 – 400 000) | + 60 000 (520 000 – 460 000) | Titres + 120 000 |
| Impôt différé passif | – 15 000 | – 15 000 | IDP 30 000 |
| **Net** | **+ 45 000** | **+ 45 000** | Réserve de juste valeur 90 000 |

Aucun effet sur le résultat net.

**En cas de cession (0,5 pt).** Les montants présentés dans les autres éléments du résultat global ne sont **jamais transférés au résultat net**, même lors de la cession ; le cumul peut être viré à une autre composante des capitaux propres (réserves) [V IFRS 9 B5.7.1 ; F04 R11]. La plus-value de cession des comptes individuels (prix – 400 000 €) serait donc sortie du résultat consolidé : c'est un élément « qui ne sera pas reclassé » [V F14 § 2.3].

**C3 – Bilan, 31/12/2026 – Titres EXOVALD à la juste valeur** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 271 | Titres immobilisés EXOVALD (520 000 – 400 000) | 120 000 | |
| IDP | Impôt différé passif (120 000 × 25 %) | | 30 000 |
| AERG.MOVELIANE | Réserve de juste valeur – variation de 2025 nette d'impôt | | 45 000 |
| AERG.MOVELIANE | Réserve de juste valeur – autres éléments du résultat global de 2026 | | 45 000 |

Aucune écriture au compte de résultat.

**Réponses tolérées** : variation de 2025 inscrite en « réserves consolidées » si elle est identifiée comme un cumul d'autres éléments du résultat global ; parts du fonds rangées en juste valeur par le résultat sans justification détaillée.

**Erreurs fréquentes** : variation de 2026 portée au résultat ; impôt différé en charge du résultat ; plus-value future annoncée comme « recyclée » ; titres EXOVALD mis en équivalence ; prêt à la filiale laissé dans l'actif consolidé (`JUR-G07`, `JUR-G08`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 9 § 4.1.1, 4.1.2, 4.1.4, 4.2.1, 5.5.1, 5.7.5, 5.7.6, B5.7.1 | Classement ; option irrévocable ; absence de reclassement ; dividendes | [V] | F04 R11 |
| Cinq catégories | Classement attendu par le sujet zéro | [V] (corrigé du sujet zéro) | F04 R11 |
| IAS 12 § 61A a) | Impôt différé dans les autres éléments du résultat global | [V] | F04 R11 |

---

### 1.9 Conversion de MOVÉLIANE Romania et prêt faisant partie de l'investissement net (4 pts)

**Monnaie fonctionnelle et méthode (0,75 pt).** Les **prix de vente** sont fixés au vu de la concurrence roumaine et facturés en lei (sauf 15 % en euros) ; les **coûts** (160 salariés, acier, aluminium, mousses) sont payés en lei [V IAS 21 § 9 ; F04 § 14.1] ; la trésorerie est conservée en lei et la direction décide seule ; elle n'achète rien au groupe [V § 10, 11]. Le prêt en euros de MOVÉLIANE est un indicateur contraire, mais la priorité va aux facteurs du § 9 [V § 12] : monnaie fonctionnelle = **leu**. Elle diffère de la monnaie de présentation : **méthode du cours de clôture** [V § 39 ; F04 R13, § 14.2 ; manuel, point 5].

**Bilan et résultat convertis (1 pt).**

| Poste | RON | Cours | Euros |
|---|---:|---:|---:|
| Immobilisations corporelles | 10 200 000 | 5,10 | 2 000 000 |
| Stocks | 5 100 000 | 5,10 | 1 000 000 |
| Clients | 4 080 000 | 5,10 | 800 000 |
| Trésorerie | 1 530 000 | 5,10 | 300 000 |
| **Total de l'actif** | **20 910 000** | | **4 100 000** |
| Dette envers MOVÉLIANE | 10 200 000 | 5,10 | 2 000 000 |
| Fournisseurs et autres dettes | 2 050 000 | 5,10 | 401 961 |
| Capital | 4 650 000 | 4,65 (historique) | 1 000 000 |
| Réserves | 3 000 000 | contre-valeur historique | 620 000 |
| Résultat de 2026 | 1 010 000 | voir ci-dessous | 200 594 |
| Écart de conversion cumulé (solde) | | | – 122 555 |
| **Total des capitaux propres** | **8 660 000** | | **1 698 039** |

Contrôle : 8 660 000 / 5,10 = 1 698 039 € = 4 100 000 – 2 000 000 – 401 961.

| Résultat converti | RON | Cours | Euros |
|---|---:|---:|---:|
| Chiffre d'affaires | 25 250 000 | 5,05 | 5 000 000 |
| Charges d'exploitation | – 23 397 000 | 5,05 | – 4 633 069 |
| Impôt sur les bénéfices | – 337 000 | 5,05 | – 66 733 |
| Intérêts du prêt (cours du jour du paiement, manuel) | – 306 000 | 5,10 | – 60 000 |
| Perte de change sur le prêt | – 200 000 | 5,05 | – 39 604 |
| **Résultat net** | **1 010 000** | | **200 594** |

**Écart né en 2026 (0,75 pt).**

| Origine | Calcul | Écart |
|---|---|---:|
| Capitaux propres d'ouverture (7 650 000 RON) | 7 650 000 / 5,10 – 7 650 000 / 5,00 = 1 500 000 – 1 530 000 | – 30 000 |
| Résultat de 2026 | 1 010 000 / 5,10 – 200 594 = 198 039 – 200 594 | – 2 555 |
| **Écart de conversion de 2026** | | **– 32 555** |

Écart cumulé avant reclassement : – 90 000 – 32 555 = – 122 555 €, égal au solde du bilan converti. Les capitaux propres d'ouverture convertis à 5,00 (1 530 000 €) diffèrent de leur contre-valeur historique (1 620 000 €) de l'écart d'ouverture, – 90 000 €.

**Prêt faisant partie de l'investissement net (1 pt).**
- Un prêt intragroupe dont le règlement **n'est ni planifié ni probable** dans un avenir prévisible constitue en substance une part de l'**investissement net** de MOVÉLIANE dans sa filiale [V IAS 21 § 15 ; F04 § 19, point 5] : c'est le cas ici (décision du conseil, aucune échéance). Libellé en euros, monnaie de la mère, il fait naître l'écart de change dans les comptes de la filiale [V § 33] ; dans ses comptes, la perte reste en résultat ; dans les **comptes consolidés**, elle est comptabilisée en **autres éléments du résultat global**, puis reclassée en résultat lors de la sortie de l'investissement net [V § 32, 48]. Le prêt et la créance s'éliminent, mais l'effet du change ne disparaît pas : il est présenté en écart de conversion [V § 45] (0,5 pt).
- Montants : perte reclassée **39 604 €** (200 000 / 5,05) ; contribution au résultat consolidé : 200 594 + 39 604 = **240 198 €** ; autres éléments du résultat global de 2026 : – 32 555 – 39 604 = **– 72 159 €**, reclassables ; écart de conversion cumulé au 31/12/2026 : – 90 000 – 72 159 = **– 162 159 €**, entièrement attribuable aux propriétaires (filiale à 100 %) ; aucun impôt (convention de l'annexe 1.7) (0,5 pt).

Pour le groupe, la baisse du leu ne touche pas une dette envers un tiers : elle réduit la valeur en euros de l'investissement dans la filiale, comme pour ses capitaux propres ; c'est pourquoi la perte suit le même traitement que l'écart de conversion.

**C4 – Bilan – Perte de change sur le prêt reclassée en écart de conversion** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| ECV.ROMANIA | Écart de conversion de MOVÉLIANE Romania | 39 604 | |
| RST.ROMANIA | Résultat converti de MOVÉLIANE Romania | | 39 604 |

**C4R – Compte de résultat** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 39 604 | |
| 666 | Pertes de change financières (MOVÉLIANE Romania) | | 39 604 |

**Réponses tolérées** : perte convertie au cours de clôture (200 000 / 5,10 = 39 216 €) dans le résultat converti et reclassée pour ce montant : la contribution (240 198 €) et les autres éléments du résultat global (– 72 159 €) sont inchangés ; écart de 2026 obtenu par différence, sans décomposition (0,25 pt perdu).

**Erreurs fréquentes** : euro retenu comme monnaie fonctionnelle à cause du prêt ; perte de change maintenue en résultat consolidé ; perte éliminée sans être reportée en écart de conversion ; écart cumulé (– 162 159) présenté comme l'autre élément du résultat global de 2026 ; intérêts convertis au cours moyen, d'où un écart avec le produit de MOVÉLIANE (`JUR-G01`, `JUR-F07`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 9 à 12 | Monnaie fonctionnelle | [V] | F04 § 14.1 |
| IAS 21 § 39 à 41, 48 | Cours de clôture ; écarts en autres éléments du résultat global ; reclassement à la sortie | [V] ; capitaux propres au cours historique : [S] | F04 R13, § 14.2 |
| IAS 21 § 15, 32, 33, 45 | Élément monétaire faisant partie de l'investissement net | [V] ; application : [S] | F04 § 19, point 5, § 29 |

---

### 1.10 Marge montante et autres opérations internes (3,5 pts)

**Marge sur les appareils en stock (1 pt).** Marge comprise dans le stock de MOVÉLIANE : 300 000 × 25 % = **75 000 €**, éliminée à 100 % ; la base fiscale du stock chez MOVÉLIANE (300 000 €) excède sa valeur consolidée (225 000 €) : impôt différé actif **18 750 €** ; effet net sur le résultat : **– 56 250 €** [V IFRS 10 B86 c) ; F04 R14]. L'opération est **montante** : la marge a été réalisée par ÉLECTROVANE, filiale à 80 % ; l'élimination est imputée à son résultat (manuel, point 7) et **partagée 80 / 20** : – 45 000 € pour le groupe, – 11 250 € pour les PNC [V IFRS 10 B94 ; S F04 § 21.3].

**C5 – Bilan – Marge interne sur stocks** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDA | Impôt différé actif (75 000 × 25 %) | 18 750 | |
| RST.ELECTROVANE | Résultat ÉLECTROVANE, société vendeuse | 56 250 | |
| 37 | Stocks de marchandises (MOVÉLIANE) | | 75 000 |

**C5R – Compte de résultat** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6037 | Variation des stocks de marchandises (MOVÉLIANE) | 75 000 | |
| CH_ID | Produit d'impôt différé | | 18 750 |
| RES_CR | Résultat | | 56 250 |

**Ventes et dettes réciproques (0,5 pt).**
- **C6 – Bilan** : débit 401 Fournisseurs (MOVÉLIANE) 180 000 ; crédit 411 Clients (ÉLECTROVANE) 180 000. **C6R** : débit 701 Ventes de produits finis (ÉLECTROVANE) 1 800 000 ; crédit 607 Achats de marchandises (MOVÉLIANE) 1 800 000.
- **C7 – Bilan** : débit 401 Fournisseurs (MOVÉLIANE) 250 000 ; crédit 411 Clients (TABLÉVIA) 250 000. **C7R** : débit 701 (TABLÉVIA) 2 400 000 ; crédit 607 (MOVÉLIANE) 2 400 000. Aucune table en stock : pas de marge à éliminer.

**Prêt et intérêts (0,5 pt).**
- **C8 – Bilan** : débit 171 Dettes rattachées à des participations – groupe (MOVÉLIANE Romania, 10 200 000 RON / 5,10) 2 000 000 ; crédit 2671 Créances rattachées à des participations – groupe (MOVÉLIANE) 2 000 000. Les deux montants concordent après conversion : l'effet du change est déjà dans l'écart de conversion (question 1.9).
- **C8R** : débit 7617 Revenus des créances rattachées à des participations (MOVÉLIANE) 60 000 ; crédit 66117 Intérêts des dettes rattachées à des participations (MOVÉLIANE Romania, 306 000 RON / 5,10) 60 000. La conversion des intérêts au cours du jour du paiement (manuel) assure la concordance.

**Dividende d'ÉLECTROVANE (0,75 pt).** Prélevé sur des réserves comprises dans les capitaux propres acquis, il ne crée pas de résultat pour le groupe : les 160 000 € reçus par MOVÉLIANE sont retirés de son résultat et reclassés dans ses réserves, où ils compensent la baisse des réserves d'ÉLECTROVANE attribuable au groupe ; les 40 000 € versés au fondateur réduisent les PNC (question 1.12 a) ; aucun effet d'impôt (hypothèse de l'annexe 1.9) [V F04 R14 ; IFRS 10 B86 c)].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.MOVELIANE | C9 – Bilan : résultat MOVÉLIANE | 160 000 | |
| RSV.MOVELIANE | Réserves MOVÉLIANE | | 160 000 |
| 7611 | C9R – Revenus des titres de participation (MOVÉLIANE) | 160 000 | |
| RES_CR | Résultat | | 160 000 |

**Réponses tolérées** : marge éliminée en diminuant le chiffre d'affaires et les achats sans passer par 6037, si l'effet net est exact ; dividende éliminé pour 200 000 € si le candidat réduit les PNC de 40 000 € par ailleurs.

**Erreurs fréquentes** : marge imputée au groupe seul comme une opération descendante ; marge calculée sur le coût (300 000 × 25 / 75 = 100 000) alors que le taux porte sur le prix de vente ; impôt différé passif ; dividende éliminé pour 200 000 € dans le résultat de MOVÉLIANE ; prêt éliminé en lei (`JUR-G01`, `JUR-G04`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c), B94 | Élimination des profits internes ; attribution | [V] | F04 R14, § 21.3 |
| Imputation à la société vendeuse | Manuel du groupe | [S] | F04 § 21.3 |
| IAS 21 § 45 | Élimination d'un élément monétaire intragroupe | [V] | F04 § 19, point 5 |

---

### 1.11 a Actif net identifiable d'ÉLECTROVANE et goodwill complet (2,5 pts)

**Actif net identifiable au 01/01/2026 (0,75 pt).**

| Éléments | Montant |
|---|---:|
| Capitaux propres d'ÉLECTROVANE (1 500 000 + 3 300 000) | 4 800 000 |
| Technologie brevetée, à la juste valeur | + 800 000 |
| Bâtiment (1 500 000 – 1 100 000) | + 400 000 |
| Impôt différé passif ((800 000 + 400 000) × 25 %) | – 300 000 |
| **Actif net identifiable à la juste valeur** | **5 700 000** |

La technologie, protégée par des brevets, est un actif identifiable que la filiale n'avait pas comptabilisé parce qu'elle l'avait développée elle-même : le groupe la comptabilise séparément [V IFRS 3 § 13 ; F03 § 29.2] ; impôts différés selon IAS 12 [V IFRS 3 § 24 ; F05 § 2].

**Goodwill complet (0,75 pt).** Goodwill = contrepartie transférée + PNC – actif net identifiable [V IFRS 3 § 32 ; F05 § 2.1] = 6 400 000 + 1 500 000 – 5 700 000 = **2 200 000 €**.

**Répartition (0,5 pt).** Propriétaires de MOVÉLIANE : 6 400 000 – 80 % × 5 700 000 = **1 840 000 €** ; PNC : 1 500 000 – 20 % × 5 700 000 = **360 000 €** [V F05 § 2.1].

**Frais et suivi (0,5 pt).** Les frais d'acquisition (120 000 €) sont des **charges** de la période ; déjà en charges chez MOVÉLIANE, ils n'appellent aucun retraitement et n'entrent pas dans le goodwill [V IFRS 3 § 53 ; F05 § 2]. Le goodwill **n'est pas amorti** ; il fait l'objet d'un examen annuel dont le calcul n'est pas au programme ; aucune perte de valeur n'est à constater en 2026 (manuel, point 6) [V F05 § 2]. Les écarts d'évaluation sont amortis à partir du 01/01/2026 [V IFRS 10 B88 ; F05 § 13].

**Réponses tolérées** : écarts d'évaluation présentés nets d'impôt (600 000 + 300 000).

**Erreurs fréquentes** : frais ajoutés au prix (règle du règlement ANC, `JUR-G02` à rebours) ; impôt différé oublié (actif net de 6 000 000, goodwill de 1 900 000) ; goodwill entièrement attribué au groupe ; amortissement du goodwill (`JUR-F07`, `JUR-G04`).

### 1.11 b Écarts d'évaluation, élimination des titres et amortissement (2,5 pts)

**C10 – Bilan d'ÉLECTROVANE retraité – Écarts d'évaluation à la date d'acquisition** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 205 | Brevets – technologie de stimulation par ondes de choc | 800 000 | |
| 2131 | Bâtiments – usine de Ruffec | 400 000 | |
| IDP | Impôt différé passif | | 300 000 |
| RSV.ELECTROVANE | Réserves ÉLECTROVANE – écarts d'évaluation nets | | 900 000 |

**C11 – Bilan – Élimination des titres ÉLECTROVANE à la date d'acquisition** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.ELECTROVANE | Capital ÉLECTROVANE | 1 500 000 | |
| RSV.ELECTROVANE | Réserves au 01/01/2026, écarts d'évaluation compris (3 300 000 + 900 000) | 4 200 000 | |
| EA | Goodwill | 2 200 000 | |
| 261.MOVELIANE | Titres de participation ÉLECTROVANE | | 6 400 000 |
| RSV_M | PNC à la date d'acquisition (juste valeur) | | 1 500 000 |

**C12 – Bilan et C12R – Compte de résultat – Amortissement des écarts de 2026 (800 000 / 8 + 400 000 / 20 = 120 000)** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDP | Impôt différé passif repris (120 000 × 25 %) | 30 000 | |
| RST.ELECTROVANE | Résultat ÉLECTROVANE (120 000 × 75 %) | 90 000 | |
| 2805 | Amortissements des brevets – technologie | | 100 000 |
| 2813 | Amortissements des constructions – écart sur le bâtiment | | 20 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68111 | Dotations aux amortissements des immobilisations incorporelles | 100 000 | |
| 68112 | Dotations aux amortissements des immobilisations corporelles | 20 000 | |
| CH_ID | Produit d'impôt différé | | 30 000 |
| RES_CR | Résultat | | 90 000 |

L'effet net (– 90 000 €) diminue le résultat d'ÉLECTROVANE, partagé 80 / 20 : – 72 000 € pour le groupe, – 18 000 € pour les PNC.

**Réponses tolérées** : C10 et C11 réunies en une seule écriture ; goodwill présenté sur deux lignes (part du groupe 1 840 000, part des PNC 360 000).

**Erreurs fréquentes** : PNC créditées de 20 % de l'actif net (1 140 000) alors que le groupe a choisi la juste valeur ; élimination faite sur les capitaux propres de clôture ; amortissement des écarts imputé au groupe seul (`JUR-F03`, `JUR-F04`, `JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 19, 24, 32, 53 | Actifs identifiables ; PNC à la juste valeur ; goodwill ; frais | [V] | F05 § 2, § 2.1 ; F03 § 29.2 |
| IFRS 10 B88 | Amortissement fondé sur les justes valeurs | [V] | F05 § 13 |

---

### 1.12 a Partage de TABLÉVIA, de MOVÉLIANE Romania et d'ÉLECTROVANE (2,5 pts)

**TABLÉVIA (0,5 pt).** Capitaux propres retraités : capital 2 000 000 ; réserves 5 000 000 + 180 000 (C1) + 22 500 (C2) = **5 202 500** ; résultat 900 000 + 22 500 + 66 600 = **989 100** ; les dérogatoires (270 000) ont été répartis par C1. Détenue à 100 %, titres souscrits au pair : tout au groupe.

**C13 – Bilan** : débit CAP_ELIM.TABLEVIA 2 000 000, RSV.TABLEVIA 5 202 500, RST.TABLEVIA 989 100 ; crédit 261.MOVELIANE 2 000 000, RSV_G 5 202 500, RST_G 989 100.

**MOVÉLIANE Romania (0,75 pt).** Capitaux propres convertis après le reclassement de C4 : capital 1 000 000 ; réserves 620 000 ; résultat **240 198** ; écart de conversion **– 162 159** ; titres 1 000 000 éliminés contre le capital ; tout au groupe.

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.ROMANIA | C14 – Capital MOVÉLIANE Romania (4 650 000 RON / 4,65) | 1 000 000 | |
| RSV.ROMANIA | Réserves à leur contre-valeur historique | 620 000 | |
| RST.ROMANIA | Résultat converti après reclassement | 240 198 | |
| ECV_G | Écarts de conversion – part du groupe | 162 159 | |
| 261.MOVELIANE | Titres de participation MOVÉLIANE Romania | | 1 000 000 |
| RSV_G | Réserves consolidées – part du groupe | | 620 000 |
| RST_G | Résultat consolidé – part du groupe | | 240 198 |
| ECV.ROMANIA | Écart de conversion du bilan converti (solde débiteur après C4) | | 162 159 |

**ÉLECTROVANE (1,25 pt).** Capitaux propres retraités au 31/12/2026 : capital 1 500 000 ; réserves 3 100 000 + 900 000 (C10) = 4 000 000 ; résultat 700 000 – 90 000 (C12) – 56 250 (C5) = **553 750**.

| | Total | Groupe (80 %) | PNC (20 %) |
|---|---:|---:|---:|
| Actif net identifiable à la date d'acquisition | 5 700 000 | 4 560 000 | 1 140 000 |
| Goodwill complet | 2 200 000 | 1 840 000 | 360 000 |
| Titres éliminés | | – 6 400 000 | – |
| **À la date d'acquisition** | | **0** | **1 500 000** |
| Dividende de juin 2026 prélevé sur les réserves acquises | – 200 000 | – 160 000 | – 40 000 |
| Résultat retraité de 2026 | 553 750 | 443 000 | 110 750 |
| **Au 31/12/2026** | | réserves – 160 000 ; résultat 443 000 | **1 570 750** |

Les réserves du groupe (– 160 000 €) sont compensées par le dividende reclassé dans les réserves de MOVÉLIANE (C9) : la contribution nette d'ÉLECTROVANE aux réserves consolidées est nulle, comme il se doit l'année de son entrée. PNC au 31/12/2026 : 20 % × 5 500 000 + 360 000 + 110 750 = **1 570 750 €**.

**C15 – Bilan – Partage des variations depuis l'acquisition (80 / 20)**, à la suite de C10 à C12

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.ELECTROVANE | Résultat ÉLECTROVANE retraité | 553 750 | |
| RSV_G | Réserves consolidées – part du groupe (80 % × 200 000) | 160 000 | |
| RSV_M | PNC – dividende versé au fondateur (20 % × 200 000) | 40 000 | |
| RSV.ELECTROVANE | Réserves ÉLECTROVANE : solde après C11 (4 000 000 – 4 200 000) | | 200 000 |
| RST_G | Résultat consolidé – part du groupe | | 443 000 |
| RST_M | PNC – résultat | | 110 750 |

**Réponses tolérées** : partage d'ÉLECTROVANE présenté en une seule écriture à la clôture (C11 et C15 réunies), si les montants sont exacts ; écart de conversion laissé dans une ligne « réserves et écart » s'il est identifié.

**Erreurs fréquentes** : PNC de clôture calculées sans leur part du goodwill (1 210 750) ; dividende oublié dans le partage ; résultat de MOVÉLIANE Romania partagé pour 200 594 € alors que la perte a été reclassée (`JUR-G04`, `JUR-G01`).

### 1.12 b Mise en équivalence de KINÉTRA et d'ADAPTÉO (1,5 pt)

| | KINÉTRA (30 %) | ADAPTÉO (22 %) |
|---|---:|---:|
| Capitaux propres au 31/12/2026 | 1 600 000 | 900 000 |
| **Valeur d'équivalence** | **480 000** | **198 000** |
| Titres (souscrits au pair, sans goodwill) | 300 000 | 110 000 |
| **Quote-part du résultat** | 30 % × 200 000 = **60 000** | 22 % × 100 000 = **22 000** |
| **Réserves** (quote-part des capitaux propres hors résultat – titres) | 30 % × 1 400 000 – 300 000 = **120 000** | 22 % × 800 000 – 110 000 = **66 000** |

La participation est comptabilisée au coût, puis ajustée de la quote-part de l'actif net ; la quote-part du résultat entre dans le résultat [V IAS 28 § 3, 10 ; F05 § 4]. Les capitaux propres de KINÉTRA retenus comprennent déjà sa quote-part dans ADAPTÉO (question 1.3) [V IAS 28 § 27]. (0,75 pt par société, écritures comprises.)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | C16 – Titres mis en équivalence KINÉTRA | 480 000 | |
| 261.MOVELIANE | Titres de participation KINÉTRA | | 300 000 |
| RSV_G | Réserves consolidées – part du groupe | | 120 000 |
| RST_G | Résultat consolidé – part du groupe | | 60 000 |
| RES_CR | C16R – Résultat | 60 000 | |
| QP_MEE | Quote-part du résultat net des entreprises associées | | 60 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | C17 – Titres mis en équivalence ADAPTÉO | 198 000 | |
| 261.MOVELIANE | Titres de participation ADAPTÉO | | 110 000 |
| RSV_G | Réserves consolidées – part du groupe | | 66 000 |
| RST_G | Résultat consolidé – part du groupe | | 22 000 |
| RES_CR | C17R – Résultat | 22 000 | |
| QP_MEE | Quote-part du résultat net des entreprises associées | | 22 000 |

**Erreurs fréquentes** : ADAPTÉO mise en équivalence à 28 % (252 000 et 28 000) ; KINÉTRA intégrée ligne à ligne (`JUR-G03`).

### 1.12 c Capitaux propres consolidés au 31/12/2026 (2 pts)

**MOVÉLIANE retraitée** : réserves 21 300 000 + 160 000 (C9) = **21 460 000 €** ; résultat 2 400 000 – 160 000 = **2 240 000 €** ; réserve de juste valeur des titres EXOVALD (C3) : **90 000 €**.

**Tableau (1,5 pt).**

| Société | Réserves consolidées | Résultat part du groupe | Écart de conversion | Réserve de juste valeur | PNC | dont résultat des PNC |
|---|---:|---:|---:|---:|---:|---:|
| MOVÉLIANE (retraitée) | 21 460 000 | 2 240 000 | – | 90 000 | – | – |
| TABLÉVIA | 5 202 500 | 989 100 | – | – | – | – |
| MOVÉLIANE Romania | 620 000 | 240 198 | – 162 159 | – | – | – |
| ÉLECTROVANE (goodwill du groupe compris) | – 160 000 | 443 000 | – | – | 1 570 750 | 110 750 |
| KINÉTRA | 120 000 | 60 000 | – | – | – | – |
| ADAPTÉO | 66 000 | 22 000 | – | – | – | – |
| **Total** | **27 308 500** | **3 994 298** | **– 162 159** | **90 000** | **1 570 750** | **110 750** |

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital (celui de MOVÉLIANE) | 12 000 000 |
| Primes d'émission | 3 500 000 |
| Réserves consolidées | 27 308 500 |
| Résultat attribuable aux propriétaires de MOVÉLIANE | 3 994 298 |
| Écart de conversion | – 162 159 |
| Réserve de juste valeur | 90 000 |
| **Capitaux propres attribuables aux propriétaires de MOVÉLIANE** | **46 730 639** |
| Participations ne donnant pas le contrôle (dont résultat 110 750) | 1 570 750 |
| **Total des capitaux propres** | **48 301 389** |

**Résultat net de l'ensemble consolidé (0,5 pt)** : 3 994 298 + 110 750 = **4 105 048 €**.

**Contrôle (non noté).** Capitaux propres individuels de MOVÉLIANE, de TABLÉVIA et d'ÉLECTROVANE (39 200 000 + 8 170 000 + 5 300 000 = 52 670 000) + actif net converti de MOVÉLIANE Romania (1 698 039) – impôt différé des dérogatoires (67 500) + coûts d'emprunt nets (89 100) + titres EXOVALD nets (90 000) + écarts d'évaluation nets après amortissement (900 000 – 90 000 = 810 000) – marge nette (56 250) + goodwill complet (2 200 000) – titres éliminés (2 000 000 + 1 000 000 + 6 400 000 = 9 400 000) + titres mis en équivalence réévalués (180 000 + 88 000) = **48 301 389 €**. Résultat : 2 400 000 + 900 000 + 700 000 + 200 594 – 160 000 + 22 500 + 66 600 – 90 000 – 56 250 + 39 604 + 60 000 + 22 000 = **4 105 048 €**.

**Réponses tolérées** : primes regroupées avec le capital ; écart de conversion et réserve de juste valeur regroupés sur une ligne « autres éléments du résultat global accumulés » s'ils sont détaillés.

**Erreurs fréquentes** : capital des filiales ajouté à celui de la mère ; PNC comprises dans les capitaux propres attribuables aux propriétaires ; goodwill des PNC oublié ; écart de conversion ou réserve de juste valeur inclus dans le résultat (`JUR-G01`, `JUR-G04`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 b), B94 | Élimination des titres ; partage ; PNC dans les capitaux propres | [V] | F05 § 3 ; F03 § 3 |
| IAS 28 § 3, 10, 27 | Mise en équivalence | [V] | F05 § 4 ; F03 § 4.2 |
| IAS 21 § 41 | Écart de conversion dans une composante distincte | [V] | F04 § 14.2 |

---

### 1.13 État du résultat net et des autres éléments du résultat global (4,5 pts)

**État de 2026 (3 pts).**

| État consolidé du résultat net et des autres éléments du résultat global – 2026 (extrait) | Montant |
|---|---:|
| **Résultat net de l'ensemble consolidé** (section du résultat net non détaillée) | **4 105 048** |
| *Éléments qui ne seront pas reclassés en résultat net* | |
| Variation de juste valeur des titres EXOVALD (instruments de capitaux propres sur option), nette d'impôt (60 000 – 15 000) | 45 000 |
| *Éléments qui pourront être reclassés en résultat net* | |
| Écarts de conversion de MOVÉLIANE Romania : conversion des états (– 32 555) et perte de change sur le prêt faisant partie de l'investissement net (– 39 604) | – 72 159 |
| **Total des autres éléments du résultat global, nets d'impôt** | **– 27 159** |
| **Résultat global de l'exercice** | **4 077 889** |
| Résultat net attribuable aux propriétaires de MOVÉLIANE | 3 994 298 |
| Résultat net attribuable aux participations ne donnant pas le contrôle | 110 750 |
| Résultat global attribuable aux propriétaires de MOVÉLIANE (3 994 298 – 27 159) | 3 967 139 |
| Résultat global attribuable aux participations ne donnant pas le contrôle | 110 750 |

Barème : résultat net (0,25 pt) ; élément non reclassable et sa justification (0,75 pt) ; éléments reclassables et leur justification (0,75 pt) ; totaux (0,5 pt) ; répartitions (0,75 pt).

- **Classement** : les variations de juste valeur des titres sur option ne seront jamais reclassées en résultat, même à la cession [V IFRS 9 B5.7.1 ; F14 § 2.3] ; les écarts de conversion le seront lors de la sortie de l'établissement, comme la perte sur le prêt faisant partie de l'investissement net [V IAS 21 § 32, 48 ; F14 § 2.3]. Les autres éléments du résultat global sont présentés par nature et répartis entre ces deux groupes [V IAS 1 § 82A].
- **Impôt** : montants présentés nets d'impôt ; l'impôt de chaque composante (15 000 € pour les titres EXOVALD ; aucun pour la conversion) est indiqué dans l'état ou dans les notes [V IAS 1 § 90, 91 ; IAS 12 § 61A].
- **Répartition** : le résultat net et le résultat global sont attribués aux propriétaires de la mère et aux PNC [V IAS 1 § 81B ; IFRS 10 B94]. Les deux autres éléments concernent MOVÉLIANE et sa filiale détenue à 100 % : ils reviennent en totalité aux propriétaires ; les PNC d'ÉLECTROVANE n'ont que leur part du résultat. KINÉTRA et ADAPTÉO n'ont pas d'autres éléments du résultat global : aucune quote-part à présenter.

**Formes de présentation (0,5 pt).** Totaux obligatoires : résultat net, total des autres éléments du résultat global, résultat global [V IAS 1 § 81A]. L'entité présente **un seul état en deux sections** (résultat net, puis autres éléments du résultat global) ou **deux états** (état du résultat net, suivi immédiatement d'un état commençant par le résultat net) [V IAS 1 § 10A ; F14 § 2.1].

**À partir de 2027 (0,5 pt).** IAS 1 est remplacée par IFRS 18 pour les exercices ouverts à compter du 01/01/2027 ; le groupe ne l'applique pas par anticipation en 2026 : les comptes de 2027, et leurs comparatifs de 2026, seront présentés selon IFRS 18 [V règlement (UE) 2026/338 ; F14 § 0 ; S F03 § 24.1].

**Règlement ANC n° 2020-01 (0,5 pt).** Il ne prévoit **aucun état des autres éléments du résultat global** : les états de synthèse sont le bilan et le compte de résultat ; l'écart de conversion figure directement dans les capitaux propres et son évolution dans l'analyse de la variation des capitaux propres de l'annexe ; l'évaluation à la juste valeur des titres EXOVALD relève des retraitements propres aux IFRS [V art. 111-4, 272-21, 282-26 ; F14 § 1.1, § 4 ; F04 § 0, R11].

**Réponses tolérées** : présentation en deux états ; montants bruts avec une ligne d'impôt répartie entre les deux groupes d'éléments.

**Erreurs fréquentes** : écart de conversion cumulé (– 162 159) ou réserve de juste valeur cumulée (90 000) présentés au lieu des montants de 2026 ; titres EXOVALD classés parmi les éléments reclassables ; autres éléments du résultat global partagés 80 / 20 ; résultat global des PNC diminué de l'écart de conversion (`JUR-F07`).

**Références normatives (1.13)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 10A, 81A, 81B, 82A, 90, 91 ; IFRS 10 B94 | Un ou deux états ; totaux ; attribution ; classement ; impôt | [V] | F14 § 2.1, § 2.3 |
| IFRS 9 B5.7.1 ; IAS 21 § 32, 48 | Non-reclassement ; reclassement à la sortie | [V] | F14 § 2.3 ; F04 R11, § 19 |
| Règlement (UE) 2026/338 ; règlement ANC n° 2020-01, art. 111-4, 282-26 | IFRS 18 à partir de 2027 ; aucun état des autres éléments du résultat global | [V] | F14 § 0, § 1.1, § 4 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption, effets pour JALONNEL, ses associés et LUMÉRAC ; différence avec une cession des actions ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : rémunération, conséquences pour JALONNEL, engagements de LUMÉRAC ; déficit et agrément | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Valeurs unitaires, parité exacte, actions émises, augmentation de capital, prime, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.4 Soulte, plafond légal, équité, choix d'une parité simple | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2,5 |
| 2.5 Contrôle distinct, fusion à l'endroit, valeur réelle | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.6 Provision pour impôts, actif net identifié, fonds commercial, composition des apports | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3,5 |
| 2.7 a) LUMÉRAC : capital, prime, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2 |
| 2.7 b) JALONNEL : transmission, droits et règlement | `1.3.a` | 1,5 |
| 2.8 Actions LUMÉRAC reçues : conservation ou annulation, réduction de capital | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2,5 |
| 2.9 Frais, dérogatoires, subvention, dette réciproque, prime finale | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2,5 |
| 2.10 Note à Mme MARCILLAUD | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1 |
| **Total** | | **25** |

---

### 2.1 Fusion ou cession des actions JALONNEL (2 pts)

- *Nature et effets de la fusion (0,75 pt).* LUMÉRAC absorbe JALONNEL : JALONNEL lui transmet l'ensemble de son patrimoine, actifs et dettes, **à titre universel**, dans l'état où il se trouve le 1er avril 2027, et elle est **dissoute sans liquidation** [V C. com. L. 236-1, al. 1, et L. 236-3, I, F01 § 1]. En contrepartie, LUMÉRAC **augmente son capital** et remet directement ses actions nouvelles aux associés de JALONNEL, qui **deviennent associés de LUMÉRAC** (13 500 actions, 2.3), avec une soulte en espèces limitée par la loi (54 000 €, 2.4) [V L. 236-1, al. 3, et L. 236-3, I]. Les 12 000 actions JALONNEL disparaissent avec la société ; les 2 800 actions LUMÉRAC que JALONNEL détenait font partie du patrimoine transmis : LUMÉRAC les reçoit et les annule (2.8).
- *Différence avec une cession (0,75 pt).* Dans une cession, LUMÉRAC **paierait aux associés** le prix de leurs actions (4 104 000 €) ; JALONNEL **subsisterait** comme filiale à 100 % de LUMÉRAC, et la famille LACOMBRET sortirait entièrement de l'affaire, avec de la trésorerie et une plus-value imposable. Dans la fusion, **aucun prix n'est versé**, hors la soulte : la famille **échange** ses actions contre des actions LUMÉRAC et reste associée, minoritaire, de l'ensemble réuni (26,63 %, 2.3). Complément non exigé : elle n'est pas imposée sur cet échange l'année de l'opération, sauf à concurrence de la soulte [V CGI art. 150-0 B, al. 1 et 3, F02 § 2 quater]. **Réponse à M. LACOMBRET : la famille ne vend pas JALONNEL**, elle en apporte la valeur à LUMÉRAC.
- *Pour LUMÉRAC (0,25 pt).* La cession l'obligerait à financer 4 104 000 € ; la fusion ne lui coûte en trésorerie que la soulte et les frais, élargit son bilan au patrimoine de JALONNEL et renforce ses capitaux propres, au prix de l'entrée d'un nouvel associé à son capital.
- *Texte comptable (0,25 pt).* LUMÉRAC enregistre l'opération selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui régit les fusions rémunérées par des titres [V PCG art. 710-1 et 710-2, F01 § 1]. Les aspects juridiques du traité ne relèvent pas de la mission : aucun avis n'est attendu.

---

### 2.2 Régime fiscal de faveur et déficit de JALONNEL (2,5 pts)

- *Rémunération compatible avec le régime (0,5 pt).* Les deux sociétés sont soumises à l'IS [V CGI art. 210 C-1, F02 § 1]. L'opération répond à la définition fiscale de la fusion : transmission de l'ensemble du patrimoine de JALONNEL à LUMÉRAC lors de sa dissolution sans liquidation, contre des actions LUMÉRAC attribuées à ses associés et une soulte de **54 000 €, inférieure à 10 % de la valeur nominale des actions attribuées (67 500 €)** [V CGI art. 210-0 A, I, 1° a, relu le 31/12/2026, F02 § 1]. Elle répond à un motif économique (adossement de JALONNEL à son fournisseur, regroupement de deux activités voisines) [V même art., III].
- *Conséquences pour JALONNEL (0,75 pt).*
  - Le **résultat de fusion** (1 804 000 €, 2.7 b), qui traduit les plus-values sur les éléments apportés, **n'est pas soumis à l'IS** : il est déduit extra-comptablement [V CGI art. 210 A-1, F02 § 2]. Le résultat de la période du 1er janvier au 31 mars 2027 est imposé immédiatement, dans la déclaration spéciale exigée quel que soit le régime [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2].
  - **Amortissements dérogatoires** (60 000 €) : LUMÉRAC les reconstitue et les reprendra dans les mêmes conditions ; leur reprise n'est pas imposée chez JALONNEL (hypothèse de l'annexe 2.3) [V BOI-IS-FUS-30-20 § 10, F02 § 2].
  - **Subvention d'investissement** : faute d'option dans le traité, son solde non encore rapporté, **90 000 €**, est compris **en totalité** dans le résultat imposable de JALONNEL de l'exercice de la fusion [V BOI-IS-FUS-10-20-30 § 350 et 380, F02 § 2] ; il s'impute sur ses déficits.
- *Engagements de LUMÉRAC (0,5 pt)* [V CGI art. 210 A-3, F02 § 4] :
  - reprendre à son passif les **amortissements dérogatoires**, dont l'imposition est différée (a) ;
  - calculer la plus-value d'une cession future du **terrain** d'après sa valeur fiscale chez JALONNEL, **300 000 €**, et non 500 000 € (c) ; le **fonds commercial**, non amorti, relève aussi du c, avec une valeur fiscale nulle [V 210 A-3 d, al. 2, F02 § 4] ;
  - **réintégrer** la plus-value de la construction par parts égales : seule plus-value sur biens amortissables, elle l'est sur la durée moyenne pondérée d'amortissement des constructions, soit 500 000 / 20 = **25 000 € par an** (impôt de **6 250 €** par an), l'exercice 2027 compris, LUMÉRAC amortissant la construction sur sa valeur d'apport de 1 400 000 € (d) [V 210 A-3 d, relu le 31/12/2026 ; BOI-IS-FUS-10-20-40-20 § 100 et 110] ;
  - inscrire les stocks à leur valeur fiscale chez JALONNEL (e), égale ici à leur valeur réelle.
- *Déficit et réponse à la seconde question de M. LACOMBRET (0,75 pt).*
  - Déficit qui resterait à reporter à la date de la fusion : 370 000 – 20 000 (bénéfice du premier trimestre) – 90 000 (solde de la subvention) = **260 000 €** [V CGI art. 209 I, F02 § 3].
  - Une fusion fait en principe perdre le report des déficits de l'absorbée ; sous le régime de faveur, ils sont transférés à LUMÉRAC **sous réserve d'un agrément** [V CGI art. 209 II-1, relu le 31/12/2026 ; BOI-SJ-AGR-20-30-10-10 § 1, F02 § 3]. La **dispense** exige un montant transféré **inférieur à 200 000 €** : elle ne joue pas pour 260 000 € [V 209 II-2 a].
  - Conditions, toutes réunies ici : opération justifiée économiquement, sans motivation principalement fiscale ; activité à l'origine des déficits sans changement significatif pendant leur constatation (annexe 2.5) ; poursuite de cette activité par LUMÉRAC **pendant au moins trois ans**, sans changement significatif, engagement souscrit dans la demande ; déficits nés de l'exploitation, et non de la gestion d'un patrimoine [V 209 II-1, a à d, F02 § 3]. La demande, établie par LUMÉRAC et contresignée par JALONNEL, doit être déposée **avant le 1er avril 2027** [V CGI art. 1649 nonies, I ; BOI-SJ-AGR-20-30-10-10 § 250 et 280, F02 § 3].
  - LUMÉRAC imputera alors ce déficit sur ses bénéfices dans la limite de 1 000 000 € majorée de 50 % de l'excédent [V 209 I, F02 § 3] (économie d'impôt totale : 65 000 €). Sans agrément, il serait **définitivement perdu**. Ce déficit appartient à JALONNEL et non aux associés : il ne peut en aucun cas s'imputer sur leurs revenus personnels.

---

### 2.3 Valeurs d'échange, parité et répartition du capital (3 pts)

- *Valeurs unitaires (0,5 pt).* LUMÉRAC : 12 000 000 / 40 000 = **300 €** ; JALONNEL : 4 104 000 / 12 000 = **342 €**, y compris ses 2 800 actions LUMÉRAC (840 000 €). La parité se calcule sur les valeurs fournies, indépendamment du mode d'évaluation des apports [V PCG art. 740-1, F01 § 1 et § 4].
- *Parité exacte (0,5 pt).* 342 / 300 = 1,14 = **57 actions LUMÉRAC pour 50 actions JALONNEL** ; LUMÉRAC ne détenant aucune action JALONNEL, les **12 000** actions sont rémunérées : 12 000 × 57 / 50 = **13 680 actions**.
- *Parité du traité (1 pt).* 9 pour 8 : 12 000 × 9 / 8 = **13 500 actions** nouvelles ; augmentation de capital : 13 500 × 50 = **675 000 €** ; prime de fusion avant imputations : 4 104 000 – 675 000 – 54 000 (soulte, 2.4) = **3 375 000 €** ; contrôle : 13 500 × (300 – 50) = 3 375 000 € [V F01 § 4].
- *Répartition du capital (1 pt).*

| Associés de LUMÉRAC | Avant : actions | % | Après : actions | % |
|---|---:|---:|---:|---:|
| MARCILLAUD Participations | 30 000 | 75,00 | 30 000 | **59,17** |
| Cadres de LUMÉRAC | 7 200 | 18,00 | 7 200 | 14,20 |
| JALONNEL | 2 800 | 7,00 | — (actions annulées) | — |
| M. Pierre LACOMBRET (7 200 × 9 / 8) | — | — | 8 100 | 15,98 |
| Autres membres de la famille LACOMBRET (4 800 × 9 / 8) | — | — | 5 400 | 10,65 |
| **Total** | **40 000** | **100** | **50 700** | **100** |

40 000 + 13 500 – 2 800 = 50 700 actions ; la famille LACOMBRET détient **26,63 %**. Chaque action donnant une voix, la répartition des voix est la même.

---

### 2.4 Soulte, plafond légal et équité (2,5 pts)

- *Calcul (1 pt).* Pour un lot de 8 actions JALONNEL : 8 × 342 = 2 736 € reçus ; 9 actions LUMÉRAC remises : 9 × 300 = 2 700 € ; soulte **36 € par lot**, soit **4,50 € par action** JALONNEL ; total : 1 500 lots × 36 = **54 000 €**. M. LACOMBRET : 900 lots, **32 400 €** ; les autres membres de la famille : 600 lots, **21 600 €** (7 200 € chacun). Tous les avoirs étant des multiples de 8, il n'y a aucun rompu.
- *Contrainte légale (0,5 pt).* Plafond : 10 % de la valeur nominale des actions attribuées, 10 % × 13 500 × 50 = **67 500 €** ; 54 000 € ≤ 67 500 € : soulte **légale** [V C. com. L. 236-1, al. 3, relu le 31/12/2026, F01 § 4]. Elle respecte aussi la limite de la définition fiscale (2.2).
- *Équité (0,5 pt).* La famille reçoit 13 500 × 300 + 54 000 = **4 104 000 €**, la valeur de JALONNEL. Pour les associés de LUMÉRAC, la valeur de l'action reste **300 €** : (12 000 000 + 4 104 000 – 840 000 d'actions annulées – 54 000 de soulte) / 50 700 = 15 210 000 / 50 700 = 300 € [V F01 § 4, méthode du corrigé du sujet zéro].
- *Comparaison avec la parité exacte et souhaits des parties (0,5 pt).* Ici, la parité exacte (57 pour 50, 13 680 actions) ne créerait **aucun rompu** : tous les avoirs (7 200 et 1 600 actions) sont des multiples de 50. La parité 9 pour 8 émet **180 actions de moins**, dont la valeur (180 × 300 = 54 000 €) est payée en espèces. Elle répond aux deux souhaits de l'annexe 2.3 : MARCILLAUD Participations est un peu moins diluée (59,17 % au lieu de 30 000 / 50 880 = 58,96 %), ce que voulait Mme MARCILLAUD ; la famille LACOMBRET reçoit 54 000 € en numéraire, comme le demandait M. LACOMBRET (somme imposable chez les associés, 2.1). Le coût pour LUMÉRAC est une sortie de trésorerie de 54 000 €. Parité plus simple à appliquer : argument accepté en complément.

---

### 2.5 Contrôle, sens et mode d'évaluation (2 pts)

- *Contrôle (0,75 pt).* LUMÉRAC est contrôlée de manière exclusive par **MARCILLAUD Participations** (75 % des voix) ; JALONNEL par la **famille LACOMBRET**, personnes physiques. JALONNEL ne détient que 7 % de LUMÉRAC, sans aucun droit particulier, et LUMÉRAC ne détient aucune action JALONNEL : aucune ne contrôle l'autre, et elles n'ont pas de mère commune. Les sociétés sont sous **contrôle distinct** [V PCG art. 741-1 et 741-2 ; IR 3 sous l'art. 741-1, recueil ANC p. 390 : le contrôle ultime de personnes physiques n'est pas pris en compte ; F01 § 2.1 et § 2.2].
- *Sens (0,75 pt).* MARCILLAUD Participations, **personne morale actionnaire principal de LUMÉRAC**, passe de 75 % à **59,17 %** des voix (2.3) : diluée, elle **conserve le contrôle** de l'absorbante ; la famille LACOMBRET (26,63 %) ne prend pas le contrôle de LUMÉRAC et perd celui de JALONNEL, qui disparaît. La fusion est **à l'endroit** : la cible est JALONNEL, l'initiatrice LUMÉRAC [V PCG art. 742-1, F01 § 2.2]. C'est le cas de l'exemple de l'ANC où l'absorbante, contrôlée par une personne morale qui en garde le contrôle, absorbe une société contrôlée par des personnes physiques [V recueil ANC p. 412, F01 § 2.2].
- *Mode d'évaluation (0,5 pt).* Contrôle distinct et opération à l'endroit : les apports sont évalués à la **valeur réelle** ; LUMÉRAC prend le contrôle d'une activité, traitée comme une acquisition [V PCG art. 743-1, cas (4), F01 § 2.3].

---

### 2.6 Provision pour impôts, fonds commercial et composition des apports (3,5 pts)

- *Traitement de chaque écart entre la valeur d'apport et la valeur fiscale (1,5 pt)* [V PCG art. 744-1, F01 § 3.1 et § 3.3 ; annexe 2.5] :

| Élément | Valeur comptable | Valeur fiscale | Valeur d'apport | Base d'impôt différé | Impôt différé (25 %) | Motif |
|---|---:|---:|---:|---:|---:|---|
| Frais d'établissement | 40 000 | 40 000 | 0 | – 40 000 | – 10 000 | Actif fictif, non apporté, encore déductible chez LUMÉRAC |
| Terrain | 300 000 | 300 000 | 500 000 | 0 | 0 | Bien non amortissable conservé : plus-value en sursis (convention) |
| Construction | 900 000 | 900 000 | 1 400 000 | 500 000 | 125 000 | Bien amortissable : plus-value réintégrée sur 20 ans (2.2) |
| Matériel industriel | 400 000 | 340 000 | 400 000 | 60 000 | 15 000 | Valeur fiscale 340 000 € : dérogatoires reconstitués, imposés plus tard chez LUMÉRAC |
| Actions LUMÉRAC | 280 000 | 280 000 | 840 000 | 0 | 0 | Annulées ; leur plus-value d'annulation n'est pas imposée [V CGI art. 210 A-1, al. 2, F02 § 2 bis] |
| Engagement de retraite | 0 | 0 | – 180 000 | – 180 000 | – 45 000 | Passif identifié non inscrit ; déductible au versement |
| **Total** | | | | **340 000** | **85 000** | |

Aucun impôt différé n'est calculé sur le fonds commercial (élément résiduel, non amorti) ni sur la subvention, dont le solde est imposé chez JALONNEL (2.2), ni sur le déficit (convention de l'annexe 2.5).
- *Provision pour impôts (0,5 pt).* Impôt différé net passif : 340 000 × 25 % = **85 000 €**, inscrit au passif des apports en **provision pour impôts** (compte 1523) [V F01 § 3.3 ; méthode du corrigé du sujet zéro].
- *Actif net identifié et fonds commercial (0,75 pt).* Actifs identifiés à la valeur réelle : 500 000 + 1 400 000 + 400 000 + 840 000 + 150 000 + 210 000 + 520 000 + 180 000 = **4 200 000 €** ; passifs identifiés : 680 000 (dettes) + 180 000 (retraite) + 85 000 (impôt différé) = **945 000 €** ; actif net identifié : **3 255 000 €** ; **fonds commercial** : 4 104 000 – 3 255 000 = **849 000 €**, inscrit au traité et au bilan de LUMÉRAC (compte 207) [V art. 744-1, F01 § 3.1]. Rapprochement : 2 300 000 – 40 000 + 200 000 + 500 000 + 560 000 – 180 000 – 85 000 + 849 000 = 4 104 000 €.
- *Composition des apports (0,75 pt).*

| Actif apporté | Valeur d'apport | Passif pris en charge | Valeur d'apport |
|---|---:|---|---:|
| Fonds commercial | 849 000 | Provision pour indemnités de départ à la retraite | 180 000 |
| Terrain | 500 000 | Provision pour impôts | 85 000 |
| Construction | 1 400 000 | Emprunt | 300 000 |
| Matériel industriel | 400 000 | Fournisseurs (dont LUMÉRAC 45 000) | 260 000 |
| Actions LUMÉRAC (2 800) | 840 000 | Dettes sociales | 70 000 |
| Matières premières | 150 000 | Dettes fiscales | 50 000 |
| Produits finis | 210 000 | *Total du passif* | *945 000* |
| Clients | 520 000 | | |
| Banques | 180 000 | **Actif net apporté** | **4 104 000** |
| *Total de l'actif* | *5 049 000* | | |

Barème : écarts justifiés (0,25 par élément : frais d'établissement, terrain, construction, matériel, actions LUMÉRAC, retraite ; soit 1,5) ; provision (0,5) ; fonds commercial (0,75) ; composition (0,75). Les immobilisations entrent pour leur valeur réelle, sans les amortissements de JALONNEL.

---

### 2.7 Écritures de base au 1er avril 2027 (3,5 pts)

**a) Chez LUMÉRAC (2 pts)**

**F1 — Augmentation de capital et soulte (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (associés de JALONNEL) | 4 104 000 | |
| 101 Capital (13 500 actions × 50 €) | | 675 000 |
| 1042 Primes de fusion | | 3 375 000 |
| 512 Banques (soulte : 12 000 × 4,50 €) | | 54 000 |

**F2 — Réalisation des apports à la valeur réelle (1,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 207 Fonds commercial | 849 000 | |
| 211 Terrains | 500 000 | |
| 2131 Bâtiments | 1 400 000 | |
| 2154 Matériels industriels | 400 000 | |
| 2772 Actions propres ou parts propres en voie d'annulation (2 800 × 300 €) | 840 000 | |
| 31 Matières premières et fournitures | 150 000 | |
| 355 Produits finis | 210 000 | |
| 411 Clients | 520 000 | |
| 512 Banques | 180 000 | |
| 1521 Provisions pour pensions et obligations similaires | | 180 000 |
| 1523 Provisions pour impôts | | 85 000 |
| 164 Emprunts auprès des établissements de crédit | | 300 000 |
| 401 Fournisseurs | | 260 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 70 000 |
| 44 État et autres collectivités publiques | | 50 000 |
| 4561 Associés – Comptes d'apport en société | | 4 104 000 |
| **Total** | **5 049 000** | **5 049 000** |

Barème : immobilisations et fonds commercial à la valeur réelle, sans amortissements (0,5) ; actions reçues au compte 2772 pour leur valeur d'apport (0,25) ; provisions pour retraite et pour impôts (0,5) ; dettes, 4561 et équilibre (0,25). Les actions LUMÉRAC ne sont pas des titres de participation pour LUMÉRAC : elles sont destinées à être annulées [V PCG art. 1212-27, F01 § 6].

**b) Chez JALONNEL (1,5 pt)**

**F3 — Transmission du patrimoine (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – LUMÉRAC, valeur d'apport | 4 104 000 | |
| 2801 Amortissements des frais d'établissement | 60 000 | |
| 2813 Amortissements des constructions | 500 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 500 000 | |
| 164 Emprunts auprès des établissements de crédit | 300 000 | |
| 401 Fournisseurs | 260 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 70 000 | |
| 44 État et autres collectivités publiques | 50 000 | |
| 201 Frais d'établissement | | 100 000 |
| 211 Terrains | | 300 000 |
| 2131 Bâtiments | | 1 400 000 |
| 2154 Matériels industriels | | 900 000 |
| 261 Titres de participation (actions LUMÉRAC) | | 280 000 |
| 31 Matières premières et fournitures | | 150 000 |
| 355 Produits finis | | 210 000 |
| 411 Clients | | 520 000 |
| 512 Banques | | 180 000 |
| 778 Autres produits exceptionnels (4 104 000 – 2 300 000) | | 1 804 000 |
| **Total** | **5 844 000** | **5 844 000** |

**F4 — Droits des associés sur l'actif net transmis (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 1 200 000 | |
| 1061 Réserve légale | 120 000 | |
| 1068 Autres réserves | 1 000 000 | |
| 131 Subventions d'investissement octroyées | 150 000 | |
| 145 Amortissements dérogatoires | 60 000 | |
| 120 Résultat de l'exercice (20 000 + 1 804 000) | 1 824 000 | |
| 119 Report à nouveau (solde débiteur) | | 190 000 |
| 139 Subventions d'investissement inscrites au compte de résultat | | 60 000 |
| 456 Associés – Opérations sur le capital (M. Pierre LACOMBRET, 60 %) | | 2 462 400 |
| 456 Associés – Opérations sur le capital (autres membres, 40 %) | | 1 641 600 |
| **Total** | **4 354 000** | **4 354 000** |

**F5 — Règlement des droits des associés (0,25 pt).** LUMÉRAC remet directement aux associés les actions nouvelles et la soulte : M. LACOMBRET 8 100 × 300 + 32 400 = 2 462 400 € ; autres membres 5 400 × 300 + 21 600 = 1 641 600 €.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (M. Pierre LACOMBRET) | 2 462 400 | |
| 456 Associés – Opérations sur le capital (autres membres) | 1 641 600 | |
| 467 Divers comptes débiteurs – LUMÉRAC | | 4 104 000 |

Le compte 778 est la convention de l'annexe 2.4 (événement majeur et inhabituel) [V PCG art. 513-5, F01 § 9]. La subvention et les amortissements dérogatoires, éléments des capitaux propres, sont soldés avec les droits des associés.

---

### 2.8 Actions LUMÉRAC reçues avec le patrimoine de JALONNEL (2,5 pts)

- *Conservation possible (0,75 pt).* Ces actions, entièrement libérées, sont acquises à la suite d'une transmission de patrimoine à titre universel : les règles du rachat d'actions propres ne s'appliquent pas ; elles ne doivent être cédées dans les deux ans, puis annulées, que si la société possède **plus de 10 %** de son capital [V C. com. L. 225-213, relu le 31/12/2026, applicable à la SAS par L. 227-1, al. 3, F01 § 6]. Ici, 2 800 / 53 500 = **5,23 %** : LUMÉRAC **pourrait les conserver**. Elles seraient alors **privées de droit de vote et de dividende** [V L. 225-210, al. 4, F01 § 6] : MARCILLAUD Participations aurait 30 000 / 53 500 = 56,07 % du capital, mais toujours 59,17 % des voix ; LUMÉRAC immobiliserait 840 000 € dans ses propres actions. Le traité retient l'**annulation**.
- *Écriture (0,75 pt).*

**F6 — Annulation des 2 800 actions reçues**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital (2 800 × 50 €) | 140 000 | |
| 1042 Primes de fusion (840 000 – 140 000) | 700 000 | |
| 2772 Actions propres ou parts propres en voie d'annulation | | 840 000 |

- *Situation après annulation (0,5 pt).* Capital : 2 000 000 + 675 000 – 140 000 = **2 535 000 €**, soit **50 700 actions** ; prime de fusion : 3 375 000 – 700 000 = **2 675 000 €**.
- *Ni mali, ni charge (0,5 pt).* La fusion ne donne lieu à **aucun mali** sur l'annulation des propres actions de l'absorbante [V PCG art. 745-3, F01 § 5.3 et § 6] : l'écart représente la valeur de LUMÉRAC elle-même, et l'inscrire à l'actif reviendrait à reconnaître un fonds commercial créé en interne [V IR 3 sous l'art. 745-3, recueil ANC p. 398, F01 § 6]. L'annulation suit les règles du rachat d'actions propres en vue de leur annulation : c'est une opération sur le capital, entre la société et ses associés, qui se traite **en capitaux propres** — réduction du capital au nominal, excédent sur un compte distribuable de situation nette, ici la prime de fusion [V PCG art. 1212-27, F01 § 6]. Aucune somme n'étant due à un associé, le compte 4567 ne convient pas.

---

### 2.9 Écritures complémentaires chez LUMÉRAC (2,5 pts)

**F7 — Frais de fusion imputés sur la prime, nets d'impôt (0,5 pt).** Méthode de l'annexe 2.6 : imputation pour 38 000 × 75 % = 28 500 € ; l'économie d'impôt (9 500 €) diminue l'IS de 2027 [V PCG art. 212-9 ; avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7].

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 28 500 | |
| 444 État – Impôts sur les bénéfices | 9 500 | |
| 512 Banques | | 38 000 |

**F8 — Reconstitution des amortissements dérogatoires (0,75 pt).** *Justification (0,25).* Les dérogatoires sont des provisions réglementées, classées en capitaux propres : compris dans l'actif net apporté, donc dans la prime, ils sont reconstitués **par prélèvement sur la prime de fusion**, comme le prévoit le traité, pour que LUMÉRAC les reprenne dans les mêmes conditions que JALONNEL [V PCG art. 214-8 et 313-1 ; CGI art. 210 A-3 a ; BOI-IS-FUS-30-20 § 10 ; F01 § 8, F02 § 2]. *Écriture (0,5).*

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 60 000 | |
| 145 Amortissements dérogatoires | | 60 000 |

**Subvention d'investissement : aucune écriture (0,5 pt).** La reconstitution de la subvention n'est pas automatique : elle n'a lieu que si le traité comporte l'option qui met à la charge de l'absorbante l'imposition du solde [V CGI art. 42 septies ; BOI-IS-FUS-10-20-30 § 360 à 380, F01 § 8, F02 § 2]. Sans option, le solde de 90 000 € est imposé chez JALONNEL (2.2) ; LUMÉRAC n'a rien à reconstituer et n'aura rien à réintégrer. Une reconstitution 1042 / 131 serait ici une erreur.

**F9 — Créance et dette réciproques (0,5 pt).** Avec le patrimoine de JALONNEL, LUMÉRAC reçoit la dette de 45 000 € envers elle-même : créancière et débitrice de la même obligation, elle voit cette obligation s'éteindre par **confusion** [V C. civ. art. 1349, F01 § 8].

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de JALONNEL reçue avec l'apport) | 45 000 | |
| 411 Clients (créance sur JALONNEL) | | 45 000 |

**Prime de fusion finale (0,25 pt).** 3 375 000 – 700 000 – 28 500 – 60 000 = **2 586 500 €**.

---

### 2.10 Note à Mme MARCILLAUD, présidente de LUMÉRAC (1 pt)

**Capitaux propres de LUMÉRAC (0,5 pt)**

| Poste | 31/03/2027 | Effet de l'opération | 01/04/2027 |
|---|---:|---:|---:|
| Capital (actions de 50 €) | 2 000 000 | + 675 000 – 140 000 | 2 535 000 |
| Primes de fusion | 0 | + 3 375 000 – 700 000 – 28 500 – 60 000 | 2 586 500 |
| Réserve légale | 200 000 | | 200 000 |
| Autres réserves | 3 300 000 | | 3 300 000 |
| Résultat de la période | 150 000 | | 150 000 |
| Amortissements dérogatoires | 0 | + 60 000 | 60 000 |
| **Capitaux propres** | **5 650 000** | **+ 3 181 500** | **8 831 500** |

Rapprochement : 4 104 000 (apports) – 840 000 (actions annulées) – 54 000 (soulte) – 28 500 (frais nets) = **+ 3 181 500 €**.

**Conséquences et enjeux (0,5 pt)**
- *MARCILLAUD Participations* garde le contrôle de LUMÉRAC avec **59,17 %** des voix, sans rien apporter ; la valeur de son action reste de 300 € (2.4).
- *Famille LACOMBRET* : associée minoritaire (**26,63 %**, dont 15,98 % pour M. LACOMBRET), sans contrôle ; elle reçoit 54 000 € et n'est imposée que sur cette soulte ; elle partage désormais les résultats et les risques de l'ensemble.
- *Administration fiscale* : LUMÉRAC devra respecter les engagements du régime de faveur (réintégration de 25 000 € par an, dérogatoires repris dans les mêmes conditions, terrain à sa valeur fiscale de 300 000 €) et, pour imputer le déficit de 260 000 €, obtenir l'agrément demandé avant le 1er avril 2027 et poursuivre l'activité de Chabanais pendant trois ans ; à défaut, l'agrément serait retiré et les impôts économisés exigibles [V CGI art. 1649 nonies A, F02 § 3]. La provision pour impôts de 85 000 € sera reprise en résultat au fur et à mesure de son utilisation.
- *Prêteurs de LUMÉRAC* : les capitaux propres augmentent de 3 181 500 € ; LUMÉRAC reprend l'emprunt de JALONNEL (300 000 €), ses dettes d'exploitation et son engagement de retraite (180 000 €), désormais provisionné ; la trésorerie diminue de la soulte et des frais (92 000 €) mais reçoit les disponibilités de JALONNEL (180 000 €). L'actionnariat de contrôle est inchangé.

---

### Réponses tolérées
- **2.1** : comparaison centrée sur le sort de JALONNEL et des associés, sans le point de vue de LUMÉRAC : item correspondant non accordé, les autres oui ; mention de la date d'effet (1er avril 2027, sans effet antérieur) : acceptée, sans point supplémentaire.
- **2.2** : déficit transférable présenté à 350 000 € faute d'avoir imputé le solde de la subvention : item du déficit accordé pour moitié si l'agrément et ses conditions sont exacts ; réintégration annuelle calculée sur 15 ans (33 333 €) : moitié de l'item, l'annexe 2.5 donnant la durée moyenne pondérée.
- **2.3** : parité exacte en décimal (1,14) ; pourcentages calculés pour la famille LACOMBRET en bloc ; répartition présentée avant l'annulation (53 500 actions) puis corrigée : accordées.
- **2.4** : soulte calculée par différence 4 104 000 – 13 500 × 300 : accordée. Comparaison des parités : tout argument pertinent (simplicité, moindre dilution, liquidité pour la famille) est accepté s'il est rattaché aux souhaits de l'annexe 2.3.
- **2.2 et 2.3** : soulte calculée dès ces questions (compatibilité avec le régime de faveur, prime de fusion) : accordée ; elle est notée en 2.4.
- **2.5** : sens établi par la seule comparaison des pourcentages, sans rappeler que l'actionnaire principal est une personne morale : item accordé pour moitié.
- **2.6** : provision pour impôts présentée par éléments (125 000 + 15 000 – 45 000 – 10 000) ; impôt différé du matériel calculé par l'écart entre sa valeur réelle et sa valeur fiscale (400 000 – 340 000) : accordés. Provision limitée à la construction (125 000 €, fonds commercial 889 000 €) : item de la provision non accordé, fonds commercial accordé s'il est cohérent avec la provision retenue.
- **2.7** : F1 avec une soulte d'abord inscrite au 468, puis 468 / 512 ; réception des actions LUMÉRAC dans une écriture distincte (2772 / 4561) ; terrain en 2111 ou 2115 ; dettes sociales en 431 ; F4 et F5 réunies ; subvention présentée pour son montant net de 90 000 € au débit du 131 : accordés.
- **2.8** : excédent imputé sur les autres réserves (1068), compte distribuable de situation nette : accordé si la justification est donnée.
- **2.9** : frais imputés bruts (1042 / 512 pour 38 000 €), puis économie d'impôt 444 / 1042 : accordé.
- **2.10** : toute présentation exacte et cohérente des capitaux propres.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime de fusion fausse : calculée sans déduire la soulte (3 429 000 €), ou sur 12 000 – 2 800 actions rémunérées, comme si les actions LUMÉRAC détenues par JALONNEL réduisaient le nombre d'actions JALONNEL à rémunérer.
- `JUR-R03` Amortissements dérogatoires non reconstitués sur la prime ; à l'inverse, subvention reconstituée alors que le traité ne comporte pas l'option.
- `JUR-R05` Adaptation insuffisante à la situation : actions LUMÉRAC reçues comptabilisées en titres de participation, ou annulées avec un mali ou une charge ; mali ou boni calculés alors que LUMÉRAC ne détient aucune action JALONNEL ; contrôle commun retenu parce que JALONNEL détient 7 % de LUMÉRAC.
- `JUR-F04` F2, F3 et F4 non équilibrées.
- Propres au cas : frais d'établissement repris à l'actif de LUMÉRAC ; engagement de retraite oublié, ce qui gonfle le fonds commercial ; impôt différé calculé sur la plus-value du terrain, des actions LUMÉRAC ou sur le fonds commercial ; déficit présenté comme transférable sans agrément parce que l'activité est poursuivie ; dette réciproque laissée au bilan.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I) ; PCG art. 710-1, 710-2, 740-1 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, champ du titre VII, parité sur les valeurs fournies | [V] L. 236-1 relu le 31/12/2026 ; PCG p. 81-82 | F01 § 1 et § 4 |
| PCG art. 741-1, 741-2, 742-1, 743-1 ; IR 3 sous l'art. 741-1 et exemple de l'annexe (recueil ANC p. 390 et 412) | Contrôle distinct apprécié entre personnes morales, fusion à l'endroit, valeur réelle | [V] PCG p. 82-84 | F01 § 2 |
| PCG art. 744-1 | Valeur réelle, éléments identifiés non inscrits (retraite, impôts différés), fonds commercial | [V] p. 85 | F01 § 3.1 et § 3.3 |
| Corrigé du sujet zéro | Impôt différé intégré aux apports (actif fictif, retraite, provision réglementée reconstituée), parité, équité, capitaux propres après l'opération | [V] p. imprimées 213-218 | F01 § 3.3, § 4 et § 10 |
| PCG art. 745-3, 1212-27 ; IR 3 sous l'art. 745-3 (recueil ANC p. 398) ; C. com. L. 225-210, L. 225-213, L. 227-1 | Actions propres reçues : aucun mali, annulation par capitaux propres, conservation possible sous 10 %, sans vote ni dividende | [V] L. 225-213 relu le 31/12/2026 | F01 § 5.3 et § 6 |
| PCG art. 212-9, 214-8, 313-1 ; avis CU CNC n° 2000-D (recueil p. 103) ; C. civ. art. 1349 | Frais imputés nets d'impôt, dérogatoires reconstitués, confusion | [V] | F01 § 7 et § 8 |
| CGI art. 210 C-1, 210-0 A (I 1° a et III), 210 A-1 et 210 A-3 ; BOI-IS-FUS-10-20-30 § 210, 330, 350 à 380 ; BOI-IS-FUS-30-20 § 10 ; BOI-IS-FUS-10-20-40-20 § 100 et 110 ; CGI art. 150-0 B | Régime de faveur, définition fiscale et soulte, plus-values non imposées, subvention sans option, engagements, réintégration sur la durée moyenne pondérée, associés personnes physiques | [V] 210-0 A et 210 A relus le 31/12/2026 | F02 § 1, § 2, § 2 bis, § 2 quater et § 4 |
| CGI art. 209 I et II, 1649 nonies, 1649 nonies A ; BOI-SJ-AGR-20-30-10-10 | Transfert du déficit sur agrément, seuil de dispense de 200 000 €, conditions, demande préalable, limite d'imputation | [V] 209 relu le 31/12/2026 | F02 § 3 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Conditions d'exercice d'une personne physique ; liste et tableau ; inscription de la directrice de mission ; signature | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Au moins deux commissaires aux comptes ; assemblée ; six exercices ; échéance des mandats | `3.1.b` Nomination et cessation | 2 |
| 3.3 Menace de non-renouvellement et de réduction des honoraires ; conduite du cabinet | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme sur l'audit par plusieurs commissaires aux comptes ; répartition et revue ; réponse au second cabinet | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Responsabilité disciplinaire ; responsabilité civile | `3.1.e` Mise en cause de la responsabilité | 1 |
| 3.6 Objectif commun ; comptes annuels et comptes consolidés ; comptes des filiales | `3.2.a` Notion d'audit | 2 |
| 3.7 Investigations auprès d'une filiale ; limites ; démarche ; refus persistant | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Emprunts : risques et assertions ; risque inhérent et risque lié au contrôle ; seuil de signification | `3.2.c` Approche par les risques | 2,5 |
| 3.9 Procédures ; recalculs ; écritures de correction ; rapports au seuil ; résultat selon le cabinet | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Certification avec réserve pour désaccord ; rapport commun ; refus de certifier | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Écart de rémunération dans les ESRS et dans la norme volontaire ; extrait ; étendue et limites | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Matérialité d'impact et financière ; représentation fidèle et neutralité | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Vérification contractuelle et axes de la mission légale ; assurance limitée ; indépendance | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures ; recalcul de l'écart ; importance ; demande de correction | `3.4.b` Démarche | 3 |
| 3.15 Avis de conformité assorti d'une réserve motivée pour limitation ; impossibilité ; comparaison avec l'opinion sur les comptes | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 « Pourquoi ne signerais-je pas le rapport ? » (1,5 pt)

**Les conditions d'exercice d'une personne physique (0,5 pt)**
- La profession de commissaire aux comptes est exercée par des personnes physiques ou des sociétés inscrites sur une **liste établie par la H2A** [V L. 821-13 I], qui peut déléguer l'inscription à la CNCC [V L. 820-1 II].
- Une personne physique est inscrite si elle remplit six conditions : nationalité (France, Union européenne, Espace économique européen ou réciprocité) ; absence de condamnation pénale et de radiation disciplinaire pour des faits contraires à l'honneur ou à la probité ; absence de faillite personnelle ou d'interdiction ; **stage professionnel** jugé satisfaisant ; réussite au **certificat d'aptitude aux fonctions de commissaire aux comptes** ou **diplôme d'expertise comptable** [V L. 821-14]. Le stage dure trois ans chez une personne inscrite et habilitée [V R. 821-46].
- L'inscrit est tenu à une formation professionnelle continue [V L. 821-24].

**Liste et tableau ; application à Mme GAUTRANDE (0,5 pt)**
- L'inscription au **tableau de l'ordre**, prononcée par le conseil régional de l'ordre des experts-comptables, permet d'exercer l'expertise comptable ; elle **ne vaut pas** inscription sur la liste des commissaires aux comptes, qui relève de la H2A [V ord. 45-2138 art. 3 ; L. 821-13 ; S, F09 § 18].
- Le diplôme d'expertise comptable dispense du certificat d'aptitude, non du stage. Le stage est réputé accompli si les **deux tiers** au moins du stage d'expertise comptable l'ont été chez un commissaire aux comptes habilité [V R. 821-47] : 30 / 36 = **83,3 %**, plus que 66,7 %. Mme GAUTRANDE remplit donc les conditions (l'énoncé ne contredit ni la nationalité ni l'honorabilité) et peut être inscrite sur la liste, sans nouveau stage ; elle ne l'est pas aujourd'hui.

**Qui signe (0,5 pt)**
- Dans une société de commissaires aux comptes, la mission est exercée au nom de la société par les commissaires aux comptes personnes physiques **associés, actionnaires ou dirigeants** de cette société, qui **signent le rapport** [V L. 821-25 al. 1].
- Mme GAUTRANDE, **salariée**, ne peut pas signer, ni aujourd'hui (elle n'est pas inscrite) ni après son inscription tant qu'elle n'est ni associée ni dirigeante du cabinet. Le rapport est signé par **M. FORTANEL**, associé et directeur général, commissaire aux comptes inscrit, et, pour l'autre cabinet, par son associé signataire. Signer sans être inscrite exposerait à la sanction de l'exercice illégal de la profession (un an d'emprisonnement et 15 000 € d'amende) [V L. 821-7 2°].
- Elle continue de diriger les travaux, sous la responsabilité de l'associé signataire [V L. 821-60 al. 2].

**Réponses tolérées**
- Une réponse qui ne cite pas la formation continue ou l'exercice illégal : points complets.

**Erreurs fréquentes**
- Confondre l'inscription au tableau de l'ordre et l'inscription sur la liste des commissaires aux comptes (`JUR-A01`).
- Admettre la signature d'une salariée inscrite, ou d'une directrice de mission par délégation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-13, L. 821-14, L. 821-24, L. 821-25 al. 1, L. 821-7 2°, R. 821-46, R. 821-47, L. 820-1 II ; ord. 45-2138 art. 3 | Liste de la H2A ; conditions ; stage et diplôme d'expertise comptable ; signature ; exercice illégal | [V] ; application : [S] | F09 § 3.1, § 18, § 24, § 37 |

### 3.2 « N'en garder qu'un, pour trois exercices » (2 pts)

**Le nombre de commissaires aux comptes (0,75 pt)**
- Les personnes et entités **astreintes à publier des comptes consolidés** désignent **au moins deux commissaires aux comptes** pour la certification des comptes [V L. 821-41 al. 1].
- ROTAVELLE est tenue d'établir et de publier des comptes consolidés (hypothèse de l'énoncé) : le projet de M. CHARMOLIN est **impossible**, à l'échéance comme aujourd'hui. Les deux commissaires aux comptes appartiennent à des **structures distinctes** [V code de déontologie art. 24 I] et se livrent ensemble à un **examen contradictoire** des comptes [V L. 821-62].
- Une assemblée qui ne désignerait qu'un commissaire aux comptes exposerait les délibérations prises sans commissaire aux comptes régulièrement désigné à la **nullité** [V L. 821-5], et le dirigeant qui ne provoque pas la désignation à une sanction pénale [V L. 821-6 1°].

**L'organe compétent (0,5 pt)**
- Dans une société en commandite par actions, l'**assemblée générale ordinaire** des actionnaires désigne les commissaires aux comptes [V L. 226-6 al. 1 ; L. 821-40 I al. 2]. La gérance peut proposer des candidats, mais elle ne « choisit » pas : l'affirmation de M. CHARMOLIN est inexacte.

**La durée du mandat (0,25 pt)**
- **Six exercices** ; les fonctions expirent après l'assemblée qui statue sur les comptes du sixième exercice [V L. 821-44 al. 1]. La limitation à **trois exercices** n'est ouverte qu'à une désignation **volontaire** ou fondée sur le régime des petits groupes [V L. 821-46] : elle ne l'est pas à une désignation imposée par L. 821-41.

**À l'échéance des mandats en cours (0,5 pt)**
- Les mandats couvrent les exercices **2022 à 2027** : ils expirent après l'assemblée générale ordinaire de **2028** qui statuera sur les comptes de 2027. Les deux cabinets certifient donc les comptes de 2026 et de 2027 ; aucun ne peut être écarté avant, sauf relèvement en justice pour faute ou empêchement [V L. 821-50].
- Cette assemblée devra désigner **deux** commissaires aux comptes pour six exercices (2028 à 2033), en renouvelant les cabinets en place ou en les remplaçant. S'il est proposé de ne pas renouveler un cabinet, celui-ci est **entendu par l'assemblée s'il le demande** [V L. 821-51] ; le cabinet pressenti pour le remplacer s'assure auprès de lui que le non-renouvellement ne vise pas à contourner les obligations légales [V code de déontologie art. 26 I].
- Le souci d'économie n'est pas un motif : les honoraires de chaque cabinet sont en rapport avec ses diligences, que la répartition partage entre eux (question 3.4) [V code de déontologie art. 12 ; S].

**Réponses tolérées**
- Une réponse qui ne mentionne ni la nullité ni la sanction pénale du défaut de désignation : points complets.

**Erreurs fréquentes**
- Admettre un seul commissaire aux comptes parce que les seuils de désignation sont dépassés « une fois » (`JUR-A04`).
- Admettre un mandat de trois exercices, ou une désignation par la gérance (`JUR-A04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-41 al. 1, L. 821-62, L. 821-5, L. 821-6 1° ; code de déontologie art. 24 I | Au moins deux commissaires aux comptes ; examen contradictoire ; structures distinctes ; sanctions du défaut de désignation | [V] | F09 § 3.3, § 3.6, § 10, § 24 |
| C. com. L. 226-6, L. 821-40 I, L. 821-44, L. 821-46, L. 821-50, L. 821-51 ; code de déontologie art. 12, 26 I | Assemblée générale ordinaire de la société en commandite par actions ; six exercices ; trois exercices exclus ; échéance ; successeur | [V] ; application : [S] | F09 § 3.4-3.7, § 53 |

### 3.3 « Il ne sera pas reconduit » (1,5 pt)

**Analyse (1 pt)**
- Le message lie le renouvellement du mandat et le montant des honoraires à la conclusion du cabinet sur la provision : c'est une **pression** (une menace d'**intimidation**, selon le vocabulaire des codes internationaux) qui crée un risque d'atteinte à l'**impartialité** et à l'**indépendance** : le cabinet aurait un intérêt personnel à céder pour conserver le mandat et ses honoraires [V code de déontologie art. 4, art. 5 I, art. 19 I ; S, F10 § 27].
- Le commissaire aux comptes **maintient les positions** qu'il a de bonnes raisons d'estimer appropriées, quelles que soient les pressions exercées, et réalise sa mission indépendamment des conclusions que l'entité souhaiterait [V A. 821-54 § 14, § 16].
- **Honoraires** : ils sont en rapport avec les diligences et ne peuvent être ni proportionnels ni conditionnels [V code de déontologie art. 12, 13] ; un désaccord sur leur montant relève de la conciliation du président de la compagnie régionale [V R. 821-196]. Une réduction liée à la conclusion serait une rémunération conditionnelle, interdite.
- **Non-renouvellement** : il n'est possible qu'à l'échéance (assemblée de 2028), par une décision de l'assemblée et non du gérant ; le cabinet peut alors être entendu [V L. 821-51]. Avant l'échéance, la conclusion d'un audit n'est ni une faute ni un empêchement permettant un relèvement [V L. 821-50 ; S].

**Conduite du cabinet (0,5 pt)**
- Répondre **par écrit** que la demande de provision est maintenue et que l'opinion ne dépend ni du renouvellement ni des honoraires ; **documenter** la situation et l'analyse [V A. 821-55 § 41-43].
- Informer le **cabinet TARDIVAL** et communiquer avec la gérance et le conseil de surveillance **ensemble et de manière concertée** [V NEP plusieurs commissaires § 17-18 ; L. 821-63 I].
- Mesure de sauvegarde : faire revoir la conclusion sur la provision par un associé extérieur à la mission [S, F10 § 22 et § 27] ; en cas de doute sérieux sur son indépendance, demander l'avis de la H2A [V code de déontologie art. 19 II].
- **Ne pas démissionner** : la démission ne peut servir à se soustraire à l'émission de l'opinion [V code de déontologie art. 28]. Céder exposerait le cabinet à sa responsabilité (question 3.5).

**Réponses tolérées**
- Une analyse en termes d'« intérêt personnel » ou de « dépendance financière » plutôt que d'intimidation : points complets si les règles sur les honoraires et le maintien des positions sont présentes.

**Erreurs fréquentes**
- Proposer de renoncer à la provision ou de « négocier » l'opinion (`JUR-A03`).
- Admettre que le gérant puisse mettre fin au mandat ou réduire unilatéralement les honoraires (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 12, 13, 19, 28 ; A. 821-54 § 14, § 16 ; A. 821-55 § 41-43 | Impartialité ; indépendance ; honoraires non conditionnels ; sauvegardes ; maintien des positions ; démission interdite pour se soustraire à l'opinion | [V] ; qualification d'intimidation : [S] | F10 § 2.1, § 12, § 22, § 27, § 45 |
| C. com. L. 821-50, L. 821-51, L. 821-63 I, R. 821-196 ; NEP plusieurs commissaires § 17-18 | Relèvement ; non-renouvellement ; communication concertée ; conciliation des honoraires | [V] | F09 § 3.7 ; F11 § 2 |

### 3.4 La norme sur l'audit par plusieurs commissaires aux comptes (2 pts)

**La norme (0,25 pt)** : la NEP relative à l'**audit des comptes réalisé par plusieurs commissaires aux comptes**, prise pour l'application de l'examen contradictoire imposé par la loi [V L. 821-62 ; NEP plusieurs commissaires § 01-03].

**Les principes qu'elle impose (1 pt)**
- Les commissaires aux comptes constituent ensemble l'organe de contrôle légal ; **chacun** met en œuvre les travaux qui lui permettent de formuler **son opinion**, en tenant compte des éléments qu'il a collectés et de ceux des co-commissaires [§ 01, § 04].
- **Chacun** prend connaissance de l'entité, évalue le risque au niveau des comptes et détermine les seuils, pour définir **de manière concertée** l'approche, le plan de mission et le programme de travail ; les procédures sont réparties de manière concertée [§ 05-06].
- La répartition est **équilibrée**, sur des critères **quantitatifs** (volume d'heures, sans disproportion entre les commissaires) et **qualitatifs** (expérience et qualification des équipes) ; elle est **modifiée régulièrement** au cours du mandat [§ 07-08].
- **Chacun revoit les travaux** des co-commissaires (conformité à la répartition, caractère suffisant et approprié des éléments, pertinence des conclusions), documente cette revue et décide d'éventuelles procédures supplémentaires [§ 10-14] ; chacun met en œuvre la revue de cohérence d'ensemble des comptes [§ 15].
- Communication **concertée** avec les organes et la direction ; rapports **signés par chaque commissaire** ; en cas d'**opinions divergentes**, le rapport commun les mentionne ; les différends se règlent selon la confraternité (conciliation du président de la compagnie régionale) [§ 17-21 ; D. 821-184 ; code de déontologie art. 8].

**Appréciation de la proposition (0,5 pt)**
- **Quantitativement**, 1 200 × 85 % = **1 020 heures** pour TARDIVAL contre **180 heures** pour MAUVELLE, soit **5,67 fois** plus : la répartition est disproportionnée, alors qu'elle était de 55 % / 45 % jusqu'en 2025.
- **Qualitativement**, confier l'emprunt en dollars, zone de risque élevée (question 3.8), à MAUVELLE est concevable, mais l'exclure de tous les autres cycles l'empêcherait de forger son opinion sur les comptes pris dans leur ensemble.
- **Signer sans revoir** les travaux de l'autre méconnaît les § 04 et § 10-12 : chaque commissaire répond de l'opinion qu'il signe ; la « confiance » ne remplace pas la revue documentée.

**Réponse du cabinet MAUVELLE (0,25 pt)** : refus écrit ; proposition d'une répartition équilibrée, par exemple proche de 50 % chacun, avec échange de cycles, l'emprunt en dollars pouvant revenir à MAUVELLE ; maintien de la revue réciproque des travaux ; en cas de désaccord persistant sur les contributions, saisine du président de la compagnie régionale [V code de déontologie art. 24 I].

**Réponses tolérées**
- Une répartition proposée différente de 50 / 50, si elle est équilibrée et justifiée par des critères quantitatifs et qualitatifs : points complets.

**Erreurs fréquentes**
- Accepter une répartition fondée sur la seule taille des cabinets ou sur la « confiance » (`JUR-A04`).
- Réciter la norme sans chiffrer ni apprécier la proposition (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP plusieurs commissaires § 01-21 ; C. com. L. 821-62, D. 821-184 ; code de déontologie art. 8, 24 I | Opinion de chacun ; répartition équilibrée ; revue ; rapport commun et opinions divergentes ; différends | [V] ; application : [S] | F09 § 3.6, § 10 ; F11 § 3.3 |

### 3.5 « Que risquerait le cabinet s'il cédait ? » (1 pt)

**La responsabilité disciplinaire (0,75 pt)**
- Constitue une faute disciplinaire tout **manquement aux conditions légales d'exercice** de la profession, toute **négligence grave** et tout **fait contraire à la probité ou à l'honneur** [V L. 821-70 I]. Certifier sans réserve des comptes que l'on sait affectés d'une anomalie significative, pour conserver un mandat, méconnaîtrait les normes d'exercice professionnel (opinion adaptée aux anomalies non corrigées) et les principes d'impartialité et d'indépendance [S].
- Les **sanctions professionnelles prononcées par la H2A** (commission des sanctions) sont l'avertissement, le blâme, l'interdiction d'exercer pour trois ans au plus, la radiation, le retrait de l'honorariat et des sanctions pécuniaires (pour une société, jusqu'au plus élevé d'un million d'euros ou de la moyenne annuelle des honoraires de la mission) [V L. 821-71]. Elles peuvent viser l'associé signataire et la société ; la prescription est de six ans [V L. 821-73].
- Elles sanctionnent un manquement aux devoirs de la profession, **sans qu'un préjudice soit exigé** : que le dollar baisse ou non est indifférent.

**La responsabilité civile (0,25 pt)** : elle **répare** par des dommages-intérêts le préjudice causé à l'entité ou à un tiers par une **faute** ou une **négligence** du commissaire aux comptes, ce qui suppose une faute, un **préjudice** et un lien de causalité [V L. 821-37 al. 1 ; S, F09 § 7.1]. L'argument de Mme GAUTRANDE ne vaut que pour elle : un commanditaire ou une banque qui aurait décidé sur la foi d'un résultat surévalué pourrait d'ailleurs subir un préjudice. Les deux responsabilités peuvent se cumuler [S].

**Réponses tolérées**
- La mention de la responsabilité pénale (confirmation d'informations mensongères sur la situation de l'entité) en complément : sans points supplémentaires, sans pénalité si elle est exacte.

**Erreurs fréquentes**
- Subordonner la sanction professionnelle à l'existence d'un préjudice (`JUR-A01`).
- Confondre les instances de l'ordre des experts-comptables et la H2A (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-70 I, L. 821-71, L. 821-73, L. 821-37 al. 1 | Faute disciplinaire ; sanctions ; prescription ; responsabilité civile | [V] ; application : [S] | F09 § 7.1, § 7.2, § 19, § 37, § 46 |

### 3.6 « Pourquoi deux rapports ? » (2 pts)

**L'objectif commun (0,75 pt)**
- Dans les deux cas, les commissaires aux comptes **certifient**, en justifiant de leurs appréciations, que les comptes sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine [V L. 821-53 al. 1-2].
- Ils expriment une **opinion** fondée sur une **assurance raisonnable**, élevée mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives ; la certification ne garantit ni la viabilité ni la qualité de la gestion [V NEP principes § 08-09 ; L. 821-55].

**Ce qui distingue les deux certifications (0,75 pt)**
- **Comptes annuels** : ceux de la seule SCA ROTAVELLE, établis selon le PCG ; ils déterminent le résultat de la société, sur lequel l'assemblée statue, et les droits des commanditaires.
- **Comptes consolidés** : ceux de l'**ensemble** constitué par ROTAVELLE et les entités comprises dans la consolidation, établis selon le règlement ANC n° 2020-01 ; ils reposent sur la détermination du périmètre, les retraitements d'homogénéité et l'élimination des opérations internes (par exemple, s'il en existe, des travaux d'entretien facturés par ROTAVELLE Maintenance ou des formations dispensées par l'école) [V L. 821-53 al. 2 ; S].
- Deux objets, donc **deux rapports** distincts [V NEP rapport § 04]. La certification des comptes consolidés est délivrée notamment après examen des travaux des commissaires aux comptes des entités consolidées ou, à défaut, des professionnels chargés de leur contrôle [V L. 821-53 al. 3]. Ses particularités techniques ne sont pas à développer.

**Les comptes des filiales (0,5 pt)**
- Le rapport sur les comptes consolidés **ne certifie pas** les comptes annuels des filiales : il porte sur l'ensemble consolidé, apprécié au regard du seuil de signification de cet ensemble.
- Les filiales ont leurs **propres obligations** : elles ne sont tenues de désigner un commissaire aux comptes que si elles dépassent les seuils légaux, ce qui n'est pas le cas ; elles **peuvent** en désigner un volontairement [V L. 223-35 al. 1 ; L. 227-9-1 al. 1]. Leurs comptes annuels ne sont donc certifiés par personne.
- Les commissaires aux comptes de ROTAVELLE peuvent mener des investigations auprès des filiales (question 3.7), mais pour les besoins de leur propre mission. Si le fonds souhaite une assurance sur les comptes d'une filiale, il faut une désignation volontaire ou un audit contractuel [S].

**Réponses tolérées**
- Une présentation sous forme de tableau comparatif (objet, référentiel, périmètre, destinataire) : points complets.

**Erreurs fréquentes**
- Affirmer que le rapport sur les comptes consolidés vaut certification des comptes de chaque filiale (`JUR-A01`).
- Développer la démarche technique de la certification des comptes consolidés (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-55 ; NEP principes § 08-09 ; NEP rapport § 04 | Objectif ; ensemble consolidé ; examen des travaux des autres professionnels ; assurance raisonnable ; deux rapports | [V] | F09 § 6 ; F11 § 1.1, § 8.3, § 26.3 |
| C. com. L. 223-35 al. 1, L. 227-9-1 al. 1 | Désignation facultative dans une SARL et une SAS | [V] | F09 § 3.3 |

### 3.7 « Un auditeur qui n'est pas le sien » (1,5 pt)

**Le droit d'investigation et ses limites (0,75 pt)**
- À toute époque, les commissaires aux comptes opèrent les vérifications et contrôles qu'ils jugent opportuns et peuvent se faire communiquer sur place toutes les pièces utiles [V L. 821-60]. Ces investigations peuvent être faites auprès de l'entité **et des entités qu'elle contrôle** au sens de L. 233-3 et, pour la certification des comptes consolidés, auprès de toutes les entités comprises dans la consolidation [V L. 821-61 al. 1].
- ROTAVELLE détient **100 %** de ROTAVELLE Maintenance, qu'elle contrôle [V L. 233-3 I] : l'argument de la « société distincte » est sans portée. Le registre des heures de vol est nécessaire pour vérifier l'**amortissement** de l'hélicoptère, calculé en fonction de ses heures de vol, et son existence et son état (10 434 783 € à l'entrée, près de 30 fois le seuil de signification). Le secret professionnel ne peut être opposé aux commissaires aux comptes [V L. 821-61 al. 3].
- **Limites** : les investigations servent la mission confiée par ROTAVELLE ; elles ne font pas des commissaires aux comptes de ROTAVELLE ceux de la filiale, ne les conduisent à aucune opinion sur ses comptes et s'exercent sans immixtion dans sa gestion [V L. 821-54 I ; S]. Les pièces détenues par de véritables tiers ne seraient communiquées que sur décision de justice [V L. 821-61 al. 2] : la filiale contrôlée n'est pas un tiers.

**Démarche (0,5 pt)** : demande écrite précisant les pièces et leur objet ; information de la gérance de ROTAVELLE, qui contrôle la filiale et peut obtenir la communication (ce qui a été fait le 11/02/2027 ; pièces remises le 17/02/2027) ; coordination avec le cabinet TARDIVAL ; consultation du registre et des dossiers de visite sur place ; documentation [S].

**Si le refus avait persisté (0,25 pt)** : faute d'autres éléments sur les heures de vol, le cabinet n'aurait pu vérifier ni l'amortissement ni l'état de l'hélicoptère : **limitation** de l'étendue des travaux, communiquée aux organes [V L. 821-63 I], conduisant à une **certification avec réserve pour limitation** si ses incidences étaient circonscrites, à une **impossibilité de certifier** sinon [V NEP rapport § 11, § 14].

**Réponses tolérées**
- La mention du délit d'obstacle, présentée avec prudence (le texte vise les dirigeants et les personnes au service de l'entité qui a désigné le commissaire aux comptes) : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Traiter la filiale comme un tiers dont les pièces exigent une décision de justice (`JUR-A01`).
- Faire du refus une cause de réserve pour désaccord (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61 al. 1-3, L. 233-3 I, L. 821-54 I, L. 821-63 I | Investigations auprès des entités contrôlées et consolidées ; secret inopposable ; tiers ; non-immixtion ; communication | [V] ; application à l'atelier de maintenance : [S] | F09 § 5, § 21 ; F11 § 2 |
| NEP rapport § 11, § 14 | Limitation ; réserve ou impossibilité | [V] | F11 § 8.1 |

### 3.8 Les emprunts : risques, assertions et seuil de signification (2,5 pts)

**Risques et assertions (1,25 pt : 0,25 pt par risque relié à ses assertions et justifié par les annexes, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Intérêts courus de l'emprunt en dollars non enregistrés | Intérêts enregistrés au paiement ; première échéance le 30/06/2027 | Séparation des exercices et exhaustivité (charges financières) ; exhaustivité (dettes) |
| Dette mal convertie (cours d'entrée ou de clôture) | Première dette en devise ; dollar en hausse (1,15 → 1,10) | Évaluation et imputation |
| Perte latente de change non provisionnée | Augmentation de la dette inscrite à l'actif, aucune provision | Évaluation et imputation ; exhaustivité (provisions) |
| Capital restant dû erroné ou emprunt omis | Quatre emprunts, tableau établi par ROTAVELLE | Existence ; droits et obligations ; exhaustivité |
| Information de l'annexe insuffisante | Dette en devise, remboursable en une fois en 2031, sûreté sur l'hélicoptère | Exhaustivité ; présentation et intelligibilité ; mesure et évaluation |

**Risque inhérent et risque lié au contrôle (0,75 pt)**
- **Risque inhérent élevé** : opération nouvelle et non courante ; dette de **10 909 091 €**, **31,2 fois** le seuil de signification ; règles de conversion et de provision à appliquer ; dollar en hausse ; résultat de 2026 en forte baisse (1 900 000 € contre 4 700 000 €), qui peut inciter à ne pas l'alourdir [V NEP risques § 02 ; S].
- **Risque lié au contrôle élevé** : comptable unique, sans expérience des dettes en devise ; intérêts enregistrés au seul paiement ; aucune revue des écritures de clôture par la gérance [V NEP principes § 11 ; NEP risques § 02].
- **Conséquence** : le cabinet ne s'appuie pas sur les procédures de l'entité et met en œuvre des **procédures de substance** étendues sur cette dette (question 3.9) [V NEP procédures § 03-13].

**Le seuil de signification (0,5 pt)**
- Le seuil est le montant au-delà duquel les décisions économiques ou le jugement fondé sur les comptes sont susceptibles d'être influencés ; il relève du **jugement professionnel** et se détermine à partir de critères adaptés (résultat, chiffre d'affaires, capitaux propres…), sans pourcentage fixé par les normes [V NEP caractère significatif § 6, § 10, § 17-18]. Les deux cabinets le déterminent chacun puis de manière concertée [V NEP plusieurs commissaires § 05].
- **Justification** : 2 % × 17 500 000 = **350 000 €**. Les capitaux propres sont un critère stable, pertinent pour les commanditaires et pour les banques, qui prêtent 22 109 091 € ; le résultat de 2026 est anormalement bas (été pluvieux) et ne serait pas représentatif : le seuil représente 18,4 % du résultat de 2026, mais **10,0 %** du résultat moyen de 2024 à 2026 (3 500 000 €) et environ **0,75 %** du chiffre d'affaires de 2026 (46 700 000 €), des ordres de grandeur usuels [S].

**Réponses tolérées**
- Le vocabulaire des flux (réalité, mesure) pour les charges d'intérêts, s'il est correctement employé : points complets.
- Une justification fondée sur le résultat moyen plutôt que sur les capitaux propres : points complets si le choix est argumenté.

**Erreurs fréquentes**
- Relier l'omission des intérêts courus à la réalité plutôt qu'à l'exhaustivité et à la séparation des exercices (`JUR-A01`).
- Présenter le taux de 2 % comme imposé par une norme (`JUR-A01`).
- Lister des risques génériques sans les rattacher aux annexes (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 9 ; NEP risques § 02 ; NEP principes § 11 ; NEP procédures § 03-13 | Assertions ; risque inhérent et lié au contrôle ; réponse aux risques | [V] ; application : [S] | F11 § 4.1, § 4.3, § 5 |
| NEP caractère significatif § 6, § 10, § 17-18 ; NEP plusieurs commissaires § 05 | Seuil de signification ; critères ; jugement ; détermination par chaque commissaire | [V] ; ordres de grandeur : [S] | F11 § 4.2 ; F09 § 10 |

### 3.9 Procédures, recalculs et écritures de correction (2,5 pts)

**Les procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Rapprochement du tableau des emprunts** avec la balance et les contrats — *existence, exhaustivité, droits et obligations*.
- **Demande de confirmation à la banque** (capital restant dû en dollars, taux, échéances, sûretés, autres concours) — *existence, exhaustivité, information sur les sûretés* [V NEP confirmations].
- **Lecture du contrat** (devise, taux fixe, remboursement en une fois en 2031, date de paiement des intérêts, sûreté, absence d'opération de couverture) — *évaluation, présentation*.
- **Recalcul de la conversion** à l'entrée et à la clôture, à partir de cours obtenus d'une source externe — *évaluation*.
- **Recalcul des intérêts courus** du 01/07 au 31/12/2026 — *séparation des exercices, exhaustivité*.
- **Examen de l'annexe** (dette en devise, échéance à plus de cinq ans, sûreté consentie) — *présentation, exhaustivité de l'information* [V PCG art. 832-16, 836-1].
- **Déclaration écrite** de la gérance sur les anomalies non corrigées [V NEP déclarations § 6-7].

**Recalculs (0,5 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Dette à l'entrée (01/07/2026) | 12 000 000 / 1,15 | 10 434 783 |
| Dette au cours de clôture (31/12/2026) | 12 000 000 / 1,10 | **10 909 091** |
| Augmentation de la dette (perte latente) | 10 909 091 − 10 434 783 | **474 308** |
| Intérêts courus en dollars | 12 000 000 × 5 % × 6 / 12 | 300 000 USD |
| Intérêts courus en euros | 300 000 / 1,10 | **272 727** |

- La conversion et l'écart inscrit à l'actif sont exacts ; les dettes en monnaie étrangère sont converties sur la base du dernier cours et les différences inscrites dans des comptes transitoires [V PCG art. 420-5].
- Les **pertes latentes de change** entraînent la constitution d'une **provision pour risques** [V PCG art. 420-5] ; seuls une couverture ou une position globale de change permettraient de la réduire [V PCG art. 420-6], et ROTAVELLE n'en a pas. L'argument « le dollar va baisser » est une anticipation sans effet sur l'évaluation à la clôture : la provision est revue à chaque clôture [V PCG art. 323-10 ; S].

**Écritures de correction (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6611 | Intérêts des emprunts et dettes | 272 727 | |
| | 1648 | Intérêts courus sur emprunts auprès des établissements de crédit | | 272 727 |
| 31/12/2026 | 6865 | Dotations aux provisions financières | 474 308 | |
| | 1515 | Provisions pour pertes de change | | 474 308 |

  Libellés : intérêts courus de l'emprunt de 12 000 000 USD du 01/07 au 31/12/2026, convertis au cours de clôture (écriture X1, équilibrée à 272 727 €, enregistrée par la gérance) ; provision pour la perte latente de change sur l'emprunt en dollars (écriture X2, équilibrée à 474 308 €, refusée par la gérance).

**Rapports au seuil et résultat selon le cabinet (0,5 pt)**

| Anomalie | Calcul | Rapport au seuil |
|---|---|---:|
| Intérêts courus non enregistrés (corrigés) | 272 727 / 350 000 | 0,78 |
| Provision pour perte de change non constituée (non corrigée) | 474 308 / 350 000 | **1,36** |
| Cumul avant correction | 747 035 / 350 000 | 2,13 |

- Résultat arrêté par la gérance : 1 900 000 − 272 727 = **1 627 273 €** ; résultat selon le cabinet : 1 627 273 − 474 308 = **1 152 965 €** (incidence fiscale des corrections ignorée, par convention). La provision représente 29,1 % du résultat arrêté.
- Les intérêts courus, inférieurs au seuil mais corrigés, n'appellent plus de suite ; la provision non constituée dépasse le seuil : c'est une **anomalie significative non corrigée** [V NEP anomalies § 14].

**Réponses tolérées**
- Les intérêts imputés au compte 66116 « Intérêts des emprunts et dettes assimilées » : points complets.
- Les intérêts convertis au cours du jour de l'enregistrement de la dette (300 000 / 1,15 = 260 870 €), si la convention est explicitée : 0,25 pt de moins sur les recalculs.

**Erreurs fréquentes**
- Convertir la dette au cours historique, ou passer la perte latente directement en charge financière (`JUR-A01`).
- Écriture sans libellé ou non équilibrée (`JUR-F04`).
- Ne pas rapporter les anomalies au seuil de signification (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 420-5, 420-6 (p. 39), 323-10 ; liste des comptes du PCG 2026 (476, 4762, 1515, 6865, 6611, 1648) | Conversion au dernier cours ; comptes transitoires ; provision pour perte latente ; couverture et position globale ; comptes | [V] (relu le 31/12/2026) ; application : [S] | F04 R12 ; F11 § 19.2, § 35, § 55 |
| NEP confirmations ; NEP éléments probants § 9-10 ; NEP déclarations § 6-7 ; NEP anomalies § 14 ; PCG art. 832-16, 836-1 | Confirmation ; techniques ; déclaration écrite ; anomalies non corrigées ; dettes garanties et sûretés | [V] | F11 § 6.2-6.3, § 12.3, § 14.1, § 19.2 |

### 3.10 L'opinion sur les comptes annuels de 2026 (1,5 pt)

**Opinion (0,75 pt)**
- Après les corrections acceptées, une anomalie significative subsiste : la provision pour perte de change de **474 308 €**, **1,36 fois** le seuil, n'est pas constituée ; le résultat et les capitaux propres sont surévalués de ce montant (avant impôt). Aucune limitation ne subsiste (pièces de la filiale communiquées).
- Ses incidences sont **clairement circonscrites** : un poste identifié, un montant chiffré, sans autre effet sur les comptes (le résultat reste bénéficiaire, l'écart représente 2,7 % des capitaux propres au 31/12/2025), et une réserve peut être formulée de façon suffisante pour l'utilisateur.
- Les deux cabinets expriment une **certification avec réserve pour désaccord** [V NEP rapport § 09-10 ; R. 821-180].

**Ce que le rapport expose et comment il est établi (0,5 pt)**
- Le motif figure dans la partie « **Fondement de l'opinion avec réserve** » : absence de provision pour la perte latente de change sur l'emprunt de 12 000 000 USD, avec l'incidence chiffrée (474 308 € sur le résultat et les capitaux propres) ; il est communiqué au préalable à la gérance et au conseil de surveillance [V NEP rapport § 06, § 10 ; L. 821-63 I].
- Le rapport est **commun** et **signé par chaque cabinet** [V D. 821-184 ; NEP plusieurs commissaires § 19] ; le cabinet TARDIVAL partage l'analyse. S'il ne l'avait pas partagée, le rapport aurait mentionné les **opinions divergentes** [V NEP plusieurs commissaires § 20]. La pression du gérant (question 3.3) est sans effet sur l'opinion.

**Ce qui aurait conduit à un refus de certifier (0,25 pt)** : des anomalies significatives non corrigées dont les incidences ne peuvent être circonscrites, ou pour lesquelles la réserve ne suffirait pas à éclairer l'utilisateur, par exemple plusieurs anomalies touchant de nombreux postes et rendant les comptes trompeurs pris dans leur ensemble [V NEP rapport § 12-13 ; S].

**Réponses tolérées**
- Une observation présentée en complément sur l'information de l'annexe relative à la dette en dollars : sans points supplémentaires, sans pénalité si la réserve est retenue.

**Erreurs fréquentes**
- Émettre une réserve pour limitation, ou une simple observation, pour une anomalie identifiée et non corrigée (`JUR-A02`).
- Retenir une réserve pour les intérêts courus, corrigés avant l'arrêté (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 09-10, § 12-13 ; R. 821-180 ; L. 821-63 I | Réserve pour désaccord ; refus ; fondement de l'opinion ; communication préalable | [V] ; qualification : [S] | F11 § 8.1-8.3, § 55 |
| D. 821-184 ; NEP plusieurs commissaires § 19-20 | Rapport commun ; signatures ; opinions divergentes | [V] | F09 § 3.6, § 10 |

---

### Partie B – Durabilité (12 points)

### 3.11 « Un seul chiffre devrait suffire » (2,5 pts)

**La place de l'écart de rémunération (1 pt)**
- Les ESRS comprennent des **normes transversales** (exigences générales, informations générales à publier) et des **normes thématiques** environnementales, **sociales** et de gouvernance ; les normes sociales portent sur le **personnel de l'entreprise**, les travailleurs de la chaîne de valeur, les communautés affectées et les consommateurs et utilisateurs finaux [V F12 § 3].
- L'écart de rémunération figure dans la norme sur le **personnel de l'entreprise**, dans l'exigence de publication relative aux **indicateurs de rémunération**, avec le ratio de rémunération de la personne la mieux payée [V norme sur le personnel (2026) § 40-41].
- Dans la **norme volontaire**, il figure au **module de base**, rubrique B10, mais seulement pour l'entreprise déjà tenue de le déclarer par le droit de l'Union ou par une réglementation nationale [V norme volontaire § 42 b)]. ROTAVELLE n'y est pas tenue (hypothèse) : elle peut le publier comme **information supplémentaire** [V norme volontaire § 12-13 ; S, F12 § 42]. Ses clients et ses banques lui demandent un écart « dans l'esprit des ESRS » : la méthode de l'extrait est la référence pertinente. Les ESRS révisées s'appliquant aux exercices ouverts à partir du 01/01/2027, ROTAVELLE suit volontairement, pour 2026, la méthode de cette version, à la demande de ses clients [S, F12 § 3.2].

**Ce que demande l'extrait (0,75 pt)**
- Un écart **non ajusté**, calculé sur le **niveau moyen de rémunération horaire brute** : (hommes − femmes) / hommes × 100 [V norme sur le personnel (2026) AR 31].
- **Tous les salariés** hommes et femmes, leur **salaire de base** et **toutes les autres rémunérations**, en espèces ou en nature (composantes variables ou complémentaires) [V AR 32] : les primes de vol et les astreintes en font partie.
- L'indication de la **méthode** de compilation des données ; un écart ajusté par catégorie peut donner un contexte utile [V AR 33-34].

**Étendue et limites d'une information isolée (0,75 pt)**
- Le projet publié se réduit à **un chiffre** : sans méthode (rémunération retenue, calcul de la moyenne), sans **périmètre** (permanents et saisonniers), sans **comparaison** (premier exercice publié ; la norme volontaire prévoit des comparatifs à partir de la deuxième année [V norme volontaire § 14]) et sans contexte (répartition des femmes entre les métiers, écart ajusté par catégorie).
- Un écart non ajusté n'explique pas ses causes (part des femmes parmi les pilotes, primes de vol) : il ne permet ni de conclure à une discrimination ni, à l'inverse, de se dire « parmi les plus égalitaires du secteur », affirmation sans fondement dans le document.
- Une information isolée ne constitue ni un rapport selon la norme volontaire ni un état selon les ESRS : ROTAVELLE ne peut pas se déclarer conforme à ces normes, seulement indiquer la méthode qu'elle suit [S, F12 § 43].

**Réponses tolérées**
- La mention du ratio de rémunération de la personne la mieux payée comme information que ROTAVELLE ne publie pas : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Proposer à ROTAVELLE de concevoir ou de sélectionner d'autres indicateurs, ou de fixer une cible d'écart (`JUR-A05`).
- Développer le contenu détaillé d'autres normes thématiques (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Norme sur le personnel (2026) § 40-41, AR 31-34 | Indicateurs de rémunération ; écart non ajusté ; calcul horaire ; composantes variables ; méthode | [V] (relu le 31/12/2026) | F12 § 3, § 52 |
| Norme volontaire § 12-14, § 42 b) | B10 conditionnel ; informations supplémentaires ; comparatifs | [V] ; application : [S] | F12 § 4, § 29, § 34, § 42, § 52 |

### 3.12 Matérialité et caractéristiques de l'information (2,5 pts)

**Les deux dimensions (0,75 pt)**
- **Matérialité d'impact** : impacts positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement, liés à ses activités propres et à sa chaîne de valeur ; un impact négatif réel s'apprécie par sa **gravité** (ampleur, étendue, caractère irrémédiable) [V ESRS 1 (2026) § 39-40].
- **Matérialité financière** : effets financiers matériels, actuels ou raisonnablement attendus, sur le développement, la situation et les performances financières, les flux de trésorerie, l'**accès au financement** ou le **coût du capital**, appréciés selon leur probabilité et leur ampleur potentielle [V ESRS 1 (2026) § 47, § 50]. Un thème est matériel s'il l'est au titre de l'une ou de l'autre, ou des deux [V § 35].

**Application à ROTAVELLE (1 pt)**
- **Impact** : un **impact négatif réel** sur les **58 salariées** (écart de 19,5 % selon la méthode, question 3.14), lié aux métiers et à l'accès aux primes de vol ; son ampleur est importante, son étendue concerne toutes les salariées, il est réversible.
- **Risques** (matérialité financière), qualitatifs, sans notation chiffrée :
  - perte de **marchés publics** de lutte contre les feux de forêt, dont les appels d'offres de 2028 apprécieront l'égalité de rémunération ;
  - difficultés de **recrutement** (douze postes de pilotes et de mécaniciens vacants en 2026), le vivier féminin restant peu attiré ;
  - **accès au financement** : la banque sollicitée pour l'hélicoptère de 2027 conditionne l'examen du dossier à l'information ;
  - réputation auprès des clients qui l'ont demandée.
- Le thème est matériel au titre des deux dimensions [S].

**Le projet publié au regard des caractéristiques qualitatives (0,75 pt)**
- **Représentation fidèle** : une information fidèle est **complète**, **neutre** et **exacte** [V ESRS 1 (2026) appendice B, QC5-QC9]. L'écart de 6,2 % n'est ni complet ni exact : il omet les primes et astreintes, qui représentent 6,80 € par heure pour les hommes contre 2,15 € pour les femmes.
- **Neutralité** : l'omission joue toujours dans le même sens (elle réduit l'écart) et le commentaire « parmi les employeurs les plus égalitaires » met en avant un aspect favorable sans le justifier ; une information neutre équilibre les aspects favorables et défavorables [V QC7-QC8].
- **Comparabilité, compréhensibilité, vérifiabilité** : un calcul propre à ROTAVELLE n'est pas comparable aux écarts des autres entreprises établis selon la méthode des ESRS ; la note de méthode n'est pas publiée ; les données sont vérifiables (fichier de paie, bulletins), sauf celles des saisonniers (question 3.15) [V QC10-QC20].

**Réponses tolérées**
- Une présentation de l'impact comme potentiel (risque d'inégalité de traitement), si la gravité et la probabilité sont analysées : points complets.

**Erreurs fréquentes**
- Évaluer la matérialité par une note chiffrée, ou fixer une cible d'écart (`JUR-A05`).
- Ne retenir que la matérialité d'impact et ignorer l'accès au financement (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 35, § 39-40, § 47, § 50, appendice B (QC5-QC20) | Double matérialité ; gravité ; effets financiers ; représentation fidèle, neutralité, comparabilité | [V] ; qualification : [S] | F12 § 6.2, § 27 |

### 3.13 La vérification confiée au cabinet et son indépendance (2 pts)

**Ce que couvre la vérification (0,75 pt)**
- C'est une **prestation**, non une mission légale : ROTAVELLE n'est pas tenue de publier ni de faire vérifier l'information ; la vérification est définie par une **lettre de mission** [V L. 821-2 IV ; R. 821-195 ; S, F13 § 11].
- La **mission légale** de certification des informations en matière de durabilité s'organise en **quatre axes** : conformité du **processus** de détermination des informations (double matérialité, consultation du comité social et économique) ; conformité des **informations** aux normes ; respect des exigences de publication relatives à la **taxonomie** ; à terme, **balisage** [V F13 § 2.1-2.2 ; LD 2026 § 2].
- Ici, seul l'axe des **informations** a un objet, et il est réduit à **une information**, appréciée au regard de la **note de méthode** de ROTAVELLE : pas d'analyse de double matérialité à vérifier, aucune publication relative à la taxonomie, aucune règle de balisage [S, F13 § 11].

**Nature de l'assurance (0,5 pt)** : **assurance limitée** : vérifications moindres en nature, en étendue et en durée qu'une assurance raisonnable ; conclusion exprimée sous une **forme négative** (le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes) ; à la différence de la certification des comptes, mission légale d'assurance raisonnable à l'opinion de forme positive [V LD 2026, « Niveau d'assurance » ; F13 § 2.3 ; L. 821-53].

**Indépendance (0,75 pt)**
- Avant d'accepter, le cabinet vérifie qu'il peut réaliser la prestation de façon indépendante et impartiale **et poursuivre** la certification des comptes dans le respect de ces principes [V A. 821-55 § 15].
- Il ne participe **ni à la collecte des données ni aux calculs** : le faire créerait un risque d'**autorévision**, interdit sans sauvegarde possible pour une entité qui n'est pas d'intérêt public [V code de déontologie art. 5 II ; L. 821-28 IV].
- Ses honoraires sont fixés d'après le temps passé, **sans lien avec la conclusion** [V code de déontologie art. 13] ; dans le contexte des pressions du gérant sur les honoraires (question 3.3), le cabinet veille à ce que l'ensemble des honoraires ne crée aucune dépendance [V code de déontologie art. 36 ; S].
- Il documente cette analyse [V A. 821-55 § 41-43].

**Réponses tolérées**
- Une présentation en tableau comparatif avec la certification des comptes (fondement, objet, critères, assurance, forme, destinataire) : points complets pour la comparaison.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou comme une assurance raisonnable (`JUR-A01`).
- Ne pas examiner l'indépendance du cabinet qui certifie déjà les comptes (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195, L. 821-53 ; LD 2026 § 2, « Niveau d'assurance » | Prestation ; lettre de mission ; quatre axes ; assurance limitée | [V] ; application par analogie : [S] | F13 § 2, § 11 |
| A. 821-55 § 15, § 41-43 ; code de déontologie art. 5 II, 13, 36 ; L. 821-28 IV | Indépendance ; autorévision ; honoraires ; dépendance financière | [V] | F10 § 12 ; F13 § 16 |

### 3.14 L'écart publié (3 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Lecture de la note de méthode** et comparaison avec l'extrait de l'annexe 3.5 — *identifier les critères : rémunération totale, tous les salariés, calcul horaire* [V LD 2026 § 8].
- **Prise de connaissance du processus** (entretiens, tableau de calcul, sources) — *identifier les risques d'erreur : colonne retenue, données externes des saisonniers* [V LD 2026 § 5-6].
- **Rapprochement du fichier annuel** des permanents avec le journal de paie et les déclarations sociales nominatives — *exhaustivité et exactitude des données*.
- **Sondage sur les bulletins** (heures, salaire de base, primes de vol, astreintes) rapprochés du fichier — *exactitude ; existence des composantes variables*.
- **Recalcul de l'écart** selon la note de méthode — *conformité du calcul*.
- **Examen de l'état du prestataire** et rapprochement avec les totaux des déclarations sociales et les charges de personnel des comptes — *cohérence des données des saisonniers* [V LD 2026 § 3.2, § 11].
- **Lecture du texte publié** et **déclaration écrite** de la gérance — *neutralité du commentaire, exhaustivité des informations fournies* [V LD 2026 § 4].

**Recalcul (1,25 pt)**

| Élément | Hommes | Femmes |
|---|---:|---:|
| Heures rémunérées (permanents + saisonniers) | 256 000 + 24 000 = 280 000 | 74 000 + 6 000 = 80 000 |
| Salaires de base | 6 472 000 + 528 000 = 7 000 000 | 1 744 000 + 132 000 = 1 876 000 |
| Salaire de base horaire moyen | 7 000 000 / 280 000 = 25,00 | 1 876 000 / 80 000 = 23,45 |
| Rémunération brute totale | 8 179 200 + 724 800 = 8 904 000 | 1 896 620 + 151 380 = 2 048 000 |
| **Rémunération horaire brute moyenne** | 8 904 000 / 280 000 = **31,80** | 2 048 000 / 80 000 = **25,60** |

- Écart sur le seul salaire de base : (25,00 − 23,45) / 25,00 × 100 = **6,2 %** : c'est l'écart publié.
- **Écart selon la note de méthode** : (31,80 − 25,60) / 31,80 × 100 = **19,5 %**.
- Les primes de vol, astreintes et autres éléments représentent 1 904 000 / 280 000 = 6,80 € par heure pour les hommes et 172 000 / 80 000 = 2,15 € pour les femmes. Le sondage le confirme : le pilote perçoit 51,50 € de l'heure au total pour 36,00 € de salaire de base ; la mécanicienne 29,50 € pour 26,00 €.

**Origine, importance et demande (0,75 pt)**
- **Origine** : le calcul a retenu la seule colonne « salaire de base », alors que la note de méthode, comme l'extrait des ESRS, vise la rémunération brute totale. Les données elles-mêmes sont exactes (fichier rapproché, sondage sans écart).
- **Importance** : 19,5 − 6,2 = **13,3 points**, soit 13,3 / 19,5 = **68,2 %** de la valeur conforme, **13,64 fois** le seuil de 5 % de la lettre de mission : erreur **importante**, qui inverse le message du commentaire publié.
- **Demande** : publier l'écart de **19,5 %**, avec la note de méthode (rémunération retenue, population, calcul, sources, dont l'état du prestataire pour les saisonniers) ; supprimer l'affirmation « parmi les employeurs les plus égalitaires » ; éventuellement, présenter à titre de contexte l'écart du salaire de base ou un écart par catégorie, clairement désignés [V AR 33-34 ; S].

**Réponses tolérées**
- Un écart rapporté à la valeur publiée (13,3 / 6,2), si la base est indiquée : points complets pour l'importance.
- Une moyenne des taux horaires individuels, si le candidat montre qu'elle s'écarte de la note de méthode : 0,25 pt de moins sur le recalcul.

**Erreurs fréquentes**
- Calculer l'écart en pourcentage de la rémunération des femmes (`JUR-A01`).
- Exclure les saisonniers du recalcul, contre la note de méthode (`JUR-F07`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 5-6, § 8, § 11 | Démarche ; techniques ; cohérence avec les comptes | [V] ; application par analogie : [S] | F13 § 3 |
| Norme sur le personnel (2026) AR 31-34 | Calcul horaire ; rémunération totale ; écart non ajusté ; méthode | [V] | F12 § 52 |

### 3.15 La conclusion sur l'écart publié (2 pts)

**Conclusion (1 pt)**
- Après la correction du 12/03/2027, l'écart publié (19,5 %) est conforme à la note de méthode pour les **permanents**, dont les données sont vérifiées. Pour les **40 saisonniers**, les heures et les rémunérations de l'état récapitulatif **n'ont pas pu être vérifiées** : le prestataire refuse l'accès aux bulletins et au fichier individuel, et aucune autre source ne le permet. Le cabinet, qui intervient dans le cadre d'une prestation, ne dispose d'aucun droit propre envers ce prestataire : c'est une **limitation** [S, F13 § 16].
- Ses incidences sont **clairement circonscrites** : une population identifiée, **8,3 %** des heures ((24 000 + 6 000) / 360 000) et **8,0 %** des rémunérations (876 180 / 10 952 000) ; l'écart calculé sur les seuls permanents, vérifiés, est de (31,95 − 25,63) / 31,95 = **19,8 %**, proche de l'écart publié ; la réserve peut décrire précisément la limite.
- Conclusion : **avis de conformité assorti d'une réserve motivée** (limitation), exprimé sous une forme négative : à l'exception de l'incidence éventuelle de la limitation décrite, le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes de nature à remettre en cause la conformité de l'écart publié à la note de méthode [V LD 2026 § 17 ; F13 § 4.2-4.3]. Ce n'est ni une observation, qui ne peut suppléer une vérification impossible, ni un avis de non-conformité, aucune erreur n'étant établie sur ces données [S, F13 § 25].

**Ce qui aurait conduit à une impossibilité d'émettre un avis (0,5 pt)** : une limitation dont les incidences ne peuvent être circonscrites, par exemple si la paie de tous les salariés, permanents compris, avait été confiée au prestataire qui refuse l'accès : **impossibilité d'émettre un avis, motivée** [V LD 2026 § 17 ; F13 § 4.3].

**Comparaison avec l'opinion sur les comptes (0,5 pt)**
- **Comptes** : mission légale, assurance raisonnable ; **certification avec réserve pour désaccord**, motivée par une anomalie **identifiée et non corrigée** (provision pour perte de change, question 3.10).
- **Écart de rémunération** : prestation, assurance limitée ; **avis de conformité assorti d'une réserve motivée pour limitation**, motivée par des données **non vérifiables**, sans erreur établie.
- Deux rapports, deux objets : la provision est sans effet sur l'écart ; la limitation ne s'étend pas aux comptes, où les charges de personnel des saisonniers ont été vérifiées dans leur ensemble par d'autres procédures, alors que l'écart exige des heures et des rémunérations par salarié et par sexe [S].

**Réponses tolérées**
- Une réserve motivée analysée sur l'axe des « informations » du rapport, en indiquant que les autres axes sont sans objet : points complets.

**Erreurs fréquentes**
- Formuler une observation, ou un avis de non-conformité, pour une limitation circonscrite (`JUR-A02`).
- Étendre la limitation aux comptes ou la réserve pour désaccord à l'écart de rémunération (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; réserve motivée pour limitation ; impossibilité ; forme négative | [V] ; qualification : [S] | F13 § 4.2-4.4, § 16, § 25, § 32 |
| NEP rapport § 09-10 | Réserve pour désaccord sur les comptes | [V] | F11 § 8.1 |
