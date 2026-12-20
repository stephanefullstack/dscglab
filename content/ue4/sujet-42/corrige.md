# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 42

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 20/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex121_consolidation_anc_conversion_cours_cloture_usd_derogatoire_mee_indirecte_flux` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.11 | `exercices/ex122_fusion_filiale_70_valeur_comptable_mali_fonds_commercial_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex123_audit_achats_scic_bois_energie_impossibilite_durabilite_observation` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider et seuils du grand groupe | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Normalisateurs, adoption des normes et des interprétations | `2.1.a` Normalisateurs et cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre, pourcentages, entreprise associée détenue directement et par une filiale | `2.1.c` Périmètre de consolidation | 2 |
| 1.4 Lecture des méthodes, effets d'une option pour les IFRS | `2.1.d` Conséquences du référentiel et des méthodes | 2 |
| 1.5 Place de la conversion dans le processus | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.6 Amortissements dérogatoires nés de la durée d'usage | `2.2.b` Retraitements préparatoires (provisions réglementées) | 3 |
| 1.7 Coûts d'emprunt de l'atelier d'enduction | `2.2.c` Retraitements d'homogénéisation (coûts d'emprunt) | 3 |
| 1.8 a Autonomie et méthode de conversion | `2.2.e` Conversion des comptes établis en devises | 1,5 |
| 1.8 b Conversion au cours de clôture, écart de conversion | `2.2.e` Conversion des comptes établis en devises | 5,5 |
| 1.9 Marge descendante, dividendes, opérations réciproques | `2.2.f` Comptes réciproques et résultats internes | 3,5 |
| 1.10 a Actif net réévalué et écart d'acquisition | `2.2.g` Écarts d'évaluation et d'acquisition | 2 |
| 1.10 b Écart d'acquisition non amorti | `2.2.g` Écarts d'évaluation et d'acquisition | 1 |
| 1.10 c Suivi de l'écart d'évaluation et écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 1,5 |
| 1.11 a MURANDÈLE retraitée | `2.2.h` Partage des capitaux propres | 1 |
| 1.11 b Partage de la filiale américaine | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 c Partage de TISSELANE | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.11 d Mise en équivalence d'ENCRÉVAL | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.11 e Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.12 a Incidence des variations de cours, bas du tableau des flux | `2.3.a` Documents de synthèse consolidés | 2,5 |
| 1.12 b Note de l'annexe sur la conversion | `2.3.a` Documents de synthèse consolidés | 2,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `ECV` = écart de conversion de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `ECV_G` = écarts de conversion, part du groupe ; `RSV_M` / `RST_M` / `ECV_M` = intérêts minoritaires (réserves / résultat / écart de conversion) ; `EA` = écart d'acquisition ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.TISSELANE` : réserves de TISSELANE ; `261.TISSELANE` : titres détenus par TISSELANE ; `WALLCOVERINGS` : la filiale américaine). Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Obligation de consolider (2 pts)

- **Principe (0,5).** Les sociétés commerciales établissent et publient des comptes consolidés dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. MURANDÈLE détient la majorité des droits de vote de la filiale américaine (80 %) et de TISSELANE (70 %) : elle les contrôle de manière exclusive [V L. 233-16 II 1°]. L'absence de cotation ne joue aucun rôle dans cette obligation, qui vise toutes les sociétés commerciales.
- **Première exemption, sans objet (0,25).** MURANDÈLE n'est pas sous le contrôle d'une entreprise qui l'inclut dans ses comptes consolidés : ses fondateurs détiennent leurs actions directement et le fonds n'en a que 30 % [V L. 233-17 1°].
- **Seconde exemption (1).** Elle vaut pour l'ensemble formé par la société et les entreprises qu'elle contrôle qui ne constitue pas un **grand groupe** [V L. 233-17 2°]. Est un grand groupe l'ensemble qui dépasse, à la clôture, les seuils d'au moins deux des trois critères [V L. 230-2 3°] : **30 000 000 €** de total du bilan, **60 000 000 €** de chiffre d'affaires net, **250** salariés en moyenne [V D. 230-2 2°], seuils réputés franchis à la clôture de deux exercices consécutifs [V D. 230-2, dernier alinéa].
  - L'ensemble se mesure sur MURANDÈLE, la filiale américaine et TISSELANE ; ENCRÉVAL, simplement sous influence notable, n'en fait pas partie (annexe 1.2).
  - Il dépasse les **trois** seuils au 31/12/2025 (61 800 000 € ; 89 700 000 € ; 612 salariés) et au 31/12/2026 (66 400 000 € ; 96 300 000 € ; 640) : c'est un grand groupe, et il l'est depuis au moins deux clôtures.
  - M. ORCIÈRES se trompe doublement : l'exemption n'est pas réservée aux petits groupes, elle couvre aussi les groupes moyens ; mais MURANDÈLE n'est ni l'un ni l'autre. Elle **doit continuer** à établir et à publier des comptes consolidés et un rapport sur la gestion du groupe.
- **Autre choix (0,25).** Aucun titre de MURANDÈLE n'est admis sur un marché réglementé : les IFRS ne lui sont pas imposées, et elle peut établir ses comptes consolidés selon le règlement ANC n° 2020-01 ou, sur option, selon les IFRS adoptées par l'Union européenne [V règlement (CE) n° 1606/2002, art. 4 ; L. 233-24 ; F03 § 1.2]. Le choix du référentiel ne dispense pas de consolider.

**Réponses tolérées** : un raisonnement qui ne constate que deux seuils dépassés ; la mention de l'exclusion de l'exemption pour les entités de l'art. L. 123-16-2 (établissements de crédit, assurances, entités cotées sur un marché réglementé…), sans objet ici.

**Erreurs fréquentes** : citer les anciens seuils d'exemption, abrogés depuis 2024 ; lier l'obligation de consolider à la cotation ; compter ENCRÉVAL dans l'ensemble ; apprécier les seuils sur la seule société MURANDÈLE ; oublier la condition des deux exercices (`JUR-F06`).

**Références** : C. com. L. 230-2, L. 233-16, L. 233-17, L. 233-24, D. 230-2 [V] ; règlement (CE) n° 1606/2002, art. 4 [V] ; F03 § 1.1, § 1.2.

---

### 1.2 Normalisateurs et adoption des normes (2 pts)

La note de Mme TALOIRE contient deux erreurs : les IFRS ne sont pas rédigées par la Commission européenne, et les interprétations ne s'appliquent pas dans l'Union sans adoption.

- **IASB (0,5).** Groupe indépendant d'experts, au sein de l'IFRS Foundation, organisme sans but lucratif ; ses membres sont responsables de l'**élaboration et de la publication des normes IFRS** ; il **approuve les interprétations** élaborées par l'IFRS Interpretations Committee [V page ifrs.org ; F03 § 7.2]. Il suit une procédure publique : document de discussion, exposé-sondage soumis à commentaires, analyse des commentaires avant publication, revue après quelques années d'application [V « How we set IFRS Standards » ; F03 § 15].
- **IFRS Interpretations Committee, anciennement IFRIC (0,5).** Il travaille avec l'IASB au maintien et à l'application cohérente des normes, répond aux **questions d'application** qui lui sont soumises et peut élaborer une **interprétation** ou recommander une modification de portée limitée, qui suit la procédure normale de l'IASB ; l'interprétation est approuvée par l'IASB [V ; F03 § 15 et § 7.2].
- **EFRAG (0,5).** Il veille à la prise en compte des positions européennes dans les travaux de l'IASB et **conseille la Commission européenne** sur la conformité des normes nouvelles ou modifiées aux critères du règlement IAS, y compris l'intérêt public européen [V page efrag.org ; F03 § 7.2 et § 15]. Il ne rédige pas les normes.
- **Adoption, interprétations comprises (0,5).** Les normes comptables internationales visées par le règlement IAS comprennent les IAS, les IFRS **et les interprétations s'y rapportant** (SIC et IFRIC) [V règlement (CE) n° 1606/2002, art. 2] : la Commission décide de leur applicabilité selon une procédure de comité ; une norme n'est adoptée que si elle n'est pas contraire au principe d'image fidèle, répond à l'intérêt public européen et satisfait aux critères d'intelligibilité, de pertinence, de fiabilité et de comparabilité ; les textes adoptés sont publiés intégralement sous la forme d'un **règlement de la Commission** [V art. 3 ; F03 § 15 et § 24.2]. Une interprétation non adoptée ne s'impose donc pas, pas plus qu'une norme ; c'est pourquoi les comptes se réfèrent aux « IFRS telles qu'adoptées par l'Union européenne » [S F03 § 24.2].

**Réponses tolérées** : la mention du cadre conceptuel, qui n'est ni une norme ni une interprétation et n'est pas adopté [S F03 § 24.2] (sans bonification au-delà du barème).

**Erreurs fréquentes** : attribuer à l'EFRAG la rédaction des normes ou leur adoption ; confondre l'IFRS Interpretations Committee avec un organe de l'Union ; affirmer que les interprétations sont adoptées par l'EFRAG.

**Références** : règlement (CE) n° 1606/2002, art. 2 et 3 [V] ; pages ifrs.org et efrag.org [V pour ce qu'elles énoncent] ; F03 § 7.2, § 15, § 24.2.

---

### 1.3 Périmètre (2 pts)

Les droits de vote détenus par les entités contrôlées de manière exclusive s'ajoutent à ceux de la consolidante pour le pourcentage de contrôle ; le pourcentage d'intérêt est la somme, sur chaque chaîne, des produits des pourcentages de capital [V ANC 2020-01, art. 211-6 ; S F03 § 4.1, corrigé du sujet zéro].

| Société | Contrôle | Nature | Méthode | Intérêt du groupe | Intérêts minoritaires |
|---|---:|---|---|---:|---:|
| Filiale américaine | 80 % | contrôle exclusif | intégration globale | 80 % | 20 % |
| TISSELANE | 70 % | contrôle exclusif | intégration globale | 70 % | 30 % |
| ENCRÉVAL | 20 % + 15 % = **35 %** | influence notable | mise en équivalence | 20 % + 70 % × 15 % = **30,5 %** | 35 % – 30,5 % = **4,5 %** |

- Filiale américaine (0,25) et TISSELANE (0,25) : majorité des droits de vote, détenue directement ; MURANDÈLE nomme leurs dirigeants.
- **ENCRÉVAL, contrôle (0,5)** : MURANDÈLE détient 20 % des voix et TISSELANE, qu'elle contrôle exclusivement, 15 % ; les voix s'additionnent sans multiplication : 35 %.
- **ENCRÉVAL, nature et méthode (0,5)** : 35 % des voix ne donnent pas la majorité ; le groupe est le premier associé (les imprimeurs détiennent 25 %, 25 % et 15 %), mais il n'atteint pas 40 % des voix : la présomption de contrôle exclusif par la désignation de la majorité des dirigeants ne joue pas ; il ne désigne d'ailleurs que deux des six membres du comité stratégique, et aucun pacte ne lui donne de droit particulier. À partir de 20 % des voix, l'influence notable est présumée [V art. 211-5, p. 13 ; F03 § 2] : ENCRÉVAL est mise en équivalence [V art. 221-1, p. 18 ; F03 § 3].
- **ENCRÉVAL, intérêt (0,5)** : 20 % directement + 70 % × 15 % par TISSELANE = 30,5 % ; les 4,5 % restants de la participation du groupe (30 % × 15 %) reviennent à l'ancien dirigeant de TISSELANE, minoritaire de la société qui détient les titres [S F03 § 26.3, convention du sujet zéro].

**Réponses tolérées** : pour ENCRÉVAL, 69,5 % hors groupe ou « sans objet » dans la colonne des intérêts minoritaires, si les 30,5 % d'intérêt du groupe sont justes ; les 4,5 % des minoritaires de TISSELANE sont attendus à la question 1.11 d.

**Erreurs fréquentes** : multiplier les pourcentages pour le contrôle (20 % + 10,5 % = 30,5 %) ; retenir 35 % comme intérêt du groupe ; intégrer ENCRÉVAL au motif qu'elle est « détenue par le groupe » ; ignorer les titres détenus par TISSELANE.

**Références** : ANC 2020-01, art. 211-5, 211-6, 221-1 [V] ; F03 § 2, § 3, § 4.1, § 26.3.

---

### 1.4 Lecture des méthodes et effets d'une option pour les IFRS (2 pts)

- **Filiale américaine, intégration globale (0,5).** Les comptes consolidés reprennent **100 %** de ses actifs (usine, stocks, créances, trésorerie en dollars convertis), de ses passifs (dont l'emprunt bancaire de 1 000 000 €) et de ses produits et charges (chiffre d'affaires de 14 000 000 €), après élimination des opérations internes [V art. 221-2 ; F03 § 21.2]. Le droit du distributeur américain (20 %) apparaît dans les **intérêts minoritaires**, rubrique distincte des capitaux propres part du groupe, y compris sa part du résultat (240 000 €) et de l'écart de conversion (– 60 000 €) ; la part du groupe de l'écart (– 240 000 €) figure au poste « Écarts de conversion » des capitaux propres [V art. 281-1, 272-21 ; F14 § 1.2].
- **ENCRÉVAL, mise en équivalence (0,5).** Ni ses actifs, ni ses dettes, ni son chiffre d'affaires ne sont repris : le bilan ne montre qu'une ligne, « **Titres mis en équivalence** » (quote-part des capitaux propres retraités : 630 000 €), et le compte de résultat une ligne, « **Résultat net lié aux entités mises en équivalence** » (175 000 €), après le résultat net des entités intégrées [V art. 262-3, 281-1, 281-2 ; F14 § 1.2, § 1.3].
- **Option pour les IFRS, trois points (1)** :
  - **écart d'acquisition de TISSELANE (0,25)** : le goodwill pourrait être calculé **partiel ou complet**, au choix pour chaque acquisition (intérêts minoritaires à la juste valeur ou à la quote-part de l'actif net) ; il ne serait **jamais amorti**, quelle que soit sa durée, et ferait l'objet d'un test annuel de perte de valeur [V IFRS 3 § 19 ; S F05 § 5] ;
  - **écarts de conversion (0,25)** : ils seraient comptabilisés en **autres éléments du résultat global** et cumulés dans une composante distincte des capitaux propres, puis **reclassés en résultat** à la sortie de la filiale américaine [V IAS 21 § 39, 41, 48 ; F04 R13] ;
  - **présentation (0,5)** : jeu complet de cinq états, dont un **état du résultat net et des autres éléments du résultat global** (inexistant en ANC), un tableau des flux et un tableau des variations des capitaux propres qui deviennent des états à part entière (ils figurent dans l'annexe en ANC) ; les minoritaires deviennent des « participations ne donnant pas le contrôle », présentées **au sein des capitaux propres** ; bilan classé en courant / non courant ; plus de résultat exceptionnel [V IAS 1 § 10, 54 q), 60, 81A, 87 ; IFRS 10 § 22 ; F14 § 4]. Pour les exercices ouverts à compter du 01/01/2027, IFRS 18 remplace IAS 1 [S F14, F99].

**Réponses tolérées** : d'autres effets exacts sur le cas (mise en équivalence d'ENCRÉVAL inchangée, goodwill d'une entité associée inclus dans la valeur de la participation [V F05 § 4]), en remplacement de l'un des trois points.

**Erreurs fréquentes** : n'intégrer que 80 % des actifs de la filiale américaine ; présenter les intérêts minoritaires comme une dette ; croire qu'en IFRS l'écart de conversion passe directement en résultat.

**Références** : ANC 2020-01, art. 221-2, 262-3, 272-21, 281-1, 281-2 [V] ; F03 § 21.2 ; F04 R13 ; F05 § 4, § 5 ; F14 § 1.2, § 1.3, § 4.

---

### 1.5 Place de la conversion dans le processus (2 pts)

**Étapes pour la filiale américaine (1)** :
1. **Réception de la liasse** de clôture en dollars, établie selon les règles comptables locales.
2. **Retraitements d'homogénéisation** selon les méthodes du groupe, **en dollars**, effectués par la filiale dans sa liasse (annexe 1.5) ; la direction financière vérifie leur conformité au manuel [V art. 271-5 ; F04 § 1].
3. **Conversion** de la liasse retraitée en euros, au cours de clôture (question 1.8).
4. **Cumul** avec les comptes des autres sociétés, puis **élimination des opérations internes** : ici le dividende versé à MURANDÈLE (question 1.9).
5. **Élimination des titres et partage** des capitaux propres convertis entre le groupe et les minoritaires, écart de conversion compris (question 1.11).
6. **États consolidés et annexe**, dont l'incidence des variations de cours sur la trésorerie et la note sur la conversion (question 1.12).

**Justification de l'ordre (0,5).** Les retraitements portent sur des montants qui naissent en dollars (amortissements, provisions, impôts différés de la filiale) : les faire avant la conversion permet de convertir les comptes retraités par une seule méthode, aux mêmes cours que les autres postes. Les éliminations supposent au contraire des montants exprimés dans la même monnaie : elles se font en euros, après conversion, pour que les comptes réciproques et les dividendes concordent (le dividende reçu par MURANDÈLE, 320 000 €, est égal à la part du dividende converti de la filiale) [S].

**Rôle de la liasse et du manuel (0,5).** Le **manuel de consolidation** fixe les méthodes du groupe (homogénéisation, conversion, éliminations, calendrier) et s'impose à toutes les sociétés ; la **liasse** est le support normalisé par lequel chaque société transmet ses comptes retraités et les informations nécessaires (opérations internes, cours, mouvements des capitaux propres, trésorerie) ; elle permet la conversion et le rapprochement des comptes réciproques [S ; F04 § 1].

**Erreurs fréquentes** : convertir avant de retraiter ; éliminer les opérations internes avant la conversion ; partager l'écart de conversion avant de l'avoir calculé.

**Références** : ANC 2020-01, art. 271-5 [V] ; F04 § 1, R13.

---

### 1.6 Amortissements dérogatoires de la ligne de gaufrage (3 pts)

**Calcul (0,75).** Le CGI admet les amortissements d'après les usages de chaque profession, et la somme des amortissements pratiqués ne peut être inférieure aux amortissements linéaires calculés sur la durée d'usage ; quand la durée d'utilisation comptable est plus longue, l'entreprise constate un amortissement dérogatoire [V CGI art. 39, 1, 2°, 39 B ; BOI-BIC-AMT-10-40-10 § 30 ; F04 § 21.1].

| Exercice | Comptable (960 000 / 12) | Fiscal (960 000 / 8) | Dérogatoire | Stock à la clôture |
|---|---:|---:|---:|---:|
| 2024 | 80 000 | 120 000 | 40 000 | 40 000 |
| 2025 | 80 000 | 120 000 | 40 000 | 80 000 |
| 2026 | 80 000 | 120 000 | 40 000 | 120 000 |

Au 01/01/2026 : **80 000 €** ; dotation de 2026 : **40 000 €** ; stock au 31/12/2026 : **120 000 €**.

**Incidences (0,75).** L'incidence des écritures passées pour la seule application de la législation fiscale est éliminée [V ANC art. 272-1, p. 53 ; F04 R1]. La ligne est déjà amortie sur douze ans dans les comptes individuels, comme pour le groupe : seul le dérogatoire est en cause. Les amortissements dérogatoires ayant été déduits, la base fiscale de la ligne (600 000 €) est inférieure à sa valeur consolidée (720 000 €) : **impôt différé passif** [V art. 272-8 ; F04 R1].

| | Réserves (2024-2025) | Résultat (2026) | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Amortissements dérogatoires éliminés | + 80 000 | + 40 000 | + 120 000 |
| Impôt différé passif (25 %) | – 20 000 | – 10 000 | – 30 000 |
| **Net** | **+ 60 000** | **+ 30 000** | |

**Écritures (1,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (40 000 × 3) | 120 000 | |
| RSV.MURANDELE Réserves MURANDÈLE (80 000 × 75 %) | | 60 000 |
| RST.MURANDELE Résultat MURANDÈLE (40 000 × 75 %) | | 30 000 |
| IDP Impôt différé passif (120 000 × 25 %) | | 30 000 |
| *C1 – Élimination des amortissements dérogatoires (bilan), 1* | **120 000** | **120 000** |
| RES_CR Résultat | 30 000 | |
| CH_ID Charge d'impôt différé (40 000 × 25 %) | 10 000 | |
| 68725 Dotations aux provisions réglementées – amortissements dérogatoires | | 40 000 |
| *C1R – Annulation de la dotation de 2026 (compte de résultat), 0,5* | **40 000** | **40 000** |

MURANDÈLE étant la consolidante, l'incidence revient en totalité au groupe.

**Réponses tolérées** : impôt différé calculé séparément sur l'ouverture et sur la dotation ; contrepartie du compte de résultat au compte 6872.

**Erreurs fréquentes** : éliminer tout le stock en résultat ; oublier l'impôt différé ou le présenter à l'actif ; recalculer l'amortissement comptable sur huit ans (`JUR-F05`, `JUR-G06`).

**Références** : ANC 2020-01, art. 272-1, 272-8 [V] ; CGI art. 39, 39 B [V] ; F04 R1, § 21.1.

---

### 1.7 Coûts d'emprunt de l'atelier d'enduction (3 pts)

**Justification (0,5).** Le PCG autorise deux méthodes pour les coûts d'emprunt d'un actif qui exige une longue période de préparation ou de construction : les charges ou l'incorporation au coût, pour la période de production jusqu'à la réception [V PCG art. 213-9, p. 17-18 ; F04 R6]. L'atelier a été construit en dix-huit mois avec un emprunt contracté pour lui seul : c'est un actif éligible. TISSELANE a retenu les charges, le manuel du groupe l'incorporation : les méthodes du groupe s'appliquent de manière homogène [V ANC art. 271-5 ; F04 § 1].

**Calcul (0,75).**

| | Montant |
|---|---:|
| Intérêts de 2025 : 1 200 000 × 4 % | 48 000 |
| Intérêts de janvier à juin 2026 : 1 200 000 × 4 % × 6 / 12 | 24 000 |
| **Total incorporé** | **72 000** |
| Amortissement complémentaire de 2026 : 72 000 / 25 × 6 / 12 | 1 440 |

Les intérêts de juillet à décembre 2026 (24 000 €) courent après la mise en service : ils restent en charges.

**Tableau des incidences (0,5)**

| | Réserves (2025) | Résultat (2026) | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Intérêts incorporés à l'atelier | + 48 000 | + 24 000 | + 72 000 |
| Amortissement complémentaire | — | – 1 440 | – 1 440 |
| Avant impôt | + 48 000 | + 22 560 | + 70 560 |
| Impôt différé passif (25 %) | – 12 000 | – 5 640 | – 17 640 |
| **Net** | **+ 36 000** | **+ 16 920** | |

Valeur consolidée de l'atelier : 3 072 000 – 61 440 = 3 010 560 € ; valeur fiscale : 2 940 000 € ; écart de 70 560 € : impôt différé passif, les intérêts ayant été déduits à mesure qu'ils couraient (hypothèse de l'énoncé) [V art. 272-8 ; F04 R6].

**Écritures (1,25)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2131 Bâtiments – atelier d'enduction (48 000 + 24 000) | 72 000 | |
| 2813 Amortissements des constructions (72 000 / 25 × 6 / 12) | | 1 440 |
| IDP Impôt différé passif (70 560 × 25 %) | | 17 640 |
| RSV.TISSELANE Réserves TISSELANE (48 000 × 75 %) | | 36 000 |
| RST.TISSELANE Résultat TISSELANE ((24 000 – 1 440) × 75 %) | | 16 920 |
| *C2 – Coûts d'emprunt incorporés (bilan), 0,75* | **72 000** | **72 000** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 1 440 | |
| CH_ID Charge d'impôt différé (22 560 × 25 %) | 5 640 | |
| RES_CR Résultat | 16 920 | |
| 6611 Intérêts des emprunts et dettes (janvier à juin 2026) | | 24 000 |
| *C2R – Coûts d'emprunt incorporés (compte de résultat), 0,5* | **24 000** | **24 000** |

Le retraitement modifie les capitaux propres de TISSELANE, partagés à 70 % / 30 % (question 1.11 c).

**Erreurs fréquentes** : incorporer les intérêts de toute l'année 2026 ; porter en résultat de 2026 les intérêts de 2025 ; amortir le complément sur douze mois ; imputer tout le retraitement au groupe (`JUR-G06`).

**Références** : PCG art. 213-9 [V p. 17-18] ; ANC 2020-01, art. 271-5, 272-8 [V] ; F04 R6.

---

### 1.8 Conversion des comptes de la filiale américaine (7 pts)

#### a. Méthode de conversion (1,5 pt)

- **Autonomie (0,75).** Une entité est non autonome lorsque son exploitation fait partie intégrante des activités d'une autre entité, notamment lorsque la monnaie de la consolidante est prépondérante pour ses opérations ou son financement, ou lorsqu'elle a avec elle des liens commerciaux ou financiers prépondérants [V art. 272-15, commentaires IR3 et IR4, p. 59 ; F04 R13]. La filiale américaine achète et vend en dollars, à ses propres clients nord-américains et à des prix qu'elle fixe ; ses salaires sont en dollars ; elle se finance par ses résultats et par un emprunt américain sans garantie de MURANDÈLE ; sa direction locale prend les décisions courantes ; elle n'a aucune transaction avec MURANDÈLE hors dividende. Elle est **autonome** : sa monnaie de fonctionnement est le **dollar**.
- **Méthode (0,5).** Les comptes sont convertis de la monnaie de fonctionnement dans la monnaie de la consolidante selon la **méthode du cours de clôture** [V art. 272-18, p. 60] (la conversion de la monnaie locale dans la monnaie de fonctionnement est sans objet : elles se confondent) : tous les actifs et passifs au cours de clôture, produits et charges (dotations comprises) au cours moyen [V art. 272-17, p. 60].
- **Si elle n'était pas autonome (0,25).** Sa monnaie de fonctionnement serait l'euro et ses comptes seraient convertis selon la méthode du **cours historique** : éléments non monétaires (immobilisations, stocks, capitaux propres) au cours historique, éléments monétaires au cours de clôture, dotations au cours historique des actifs [V art. 272-16 ; F04 R13].

#### b. Conversion et écart de conversion (5,5 pts)

**Bilan au 31/12/2026 (1,25)**

| Poste | USD | Cours | € |
|---|---:|---:|---:|
| Immobilisations nettes | 4 320 000 | 1,20 | 3 600 000 |
| Stocks | 2 160 000 | 1,20 | 1 800 000 |
| Créances clients | 1 848 000 | 1,20 | 1 540 000 |
| Trésorerie | 792 000 | 1,20 | 660 000 |
| **Total de l'actif** | **9 120 000** | | **7 600 000** |
| Emprunt bancaire | 1 200 000 | 1,20 | 1 000 000 |
| Fournisseurs et autres dettes | 1 320 000 | 1,20 | 1 100 000 |
| **Total des dettes** | **2 520 000** | | **2 100 000** |
| **Capitaux propres convertis (actif net)** | **6 600 000** | | **5 500 000** |

**Compte de résultat de 2026 (1)**

| Poste | USD | Cours | € |
|---|---:|---:|---:|
| Chiffre d'affaires | 15 400 000 | 1,10 | 14 000 000 |
| Achats consommés | – 9 680 000 | 1,10 | – 8 800 000 |
| Charges de personnel | – 3 300 000 | 1,10 | – 3 000 000 |
| Dotations aux amortissements | – 660 000 | 1,10 | – 600 000 |
| Impôt sur les bénéfices | – 440 000 | 1,10 | – 400 000 |
| **Résultat net** | **1 320 000** | | **1 200 000** |

**Capitaux propres et écart de conversion (2)**

| Poste | USD | Conversion | € |
|---|---:|---|---:|
| Capital (souscrit le 01/01/2019) | 2 300 000 | cours historique 1,15 | 2 000 000 |
| Réserves au 31/12/2025 | 3 420 000 | contrevaleur historique fournie | 3 000 000 |
| – Dividende du 15/06/2026 | – 440 000 | cours du jour 1,10 | – 400 000 |
| Réserves au 31/12/2026 | 2 980 000 | | 2 600 000 |
| Résultat de 2026 | 1 320 000 | cours moyen 1,10 | 1 200 000 |
| **Écart de conversion** (solde : 5 500 000 – 2 000 000 – 2 600 000 – 1 200 000) | — | | **– 300 000** |
| **Total** | **6 600 000** | | **5 500 000** |

Capital, réserves, résultat : 1 ; écart de conversion : 1.

**Partage (0,5).** L'écart de conversion, tant sur le bilan d'ouverture que sur le résultat, est porté pour la part de la consolidante au poste « Écarts de conversion » des capitaux propres et pour la part des tiers aux intérêts minoritaires [V art. 272-21, p. 61] : groupe 80 % × – 300 000 = **– 240 000 €** ; intérêts minoritaires 20 % × – 300 000 = **– 60 000 €**. Il n'affecte pas le résultat ; il serait réintégré au résultat en cas de cession ou de liquidation de la filiale, pour la part cédée [V art. 272-21].

**Origine (0,75).** L'écart naît de ce que l'actif net est converti au cours de clôture (1,20) alors que ses composantes l'ont été à d'autres cours : le capital à 1,15, les résultats mis en réserve à leurs cours historiques, le résultat de 2026 et le dividende à 1,10. Le dollar s'est **déprécié** : il fallait 1,15 USD puis 1,10 USD pour 1 €, il en faut 1,20 au 31/12/2026 ; l'actif net de 6 600 000 USD vaut moins en euros que la somme de ses composantes historiques. L'écart, positif au 31/12/2025 (+ 200 000 €, le dollar valant alors plus qu'à la souscription), est devenu négatif sous l'effet de la baisse de 2026 (– 500 000 €). C'est une **perte latente** de valeur en euros de l'investissement net, sans incidence sur la trésorerie ni sur le résultat : elle reste en capitaux propres.

**Réponses tolérées** : écart calculé en convertissant aussi les réserves au cours de clôture précédent puis en ajoutant l'écart antérieur fourni (même total) ; décomposition de l'écart né en 2026 (– 433 333 € sur les capitaux propres d'ouverture, – 100 000 € sur le résultat, + 33 333 € sur le dividende), non exigée.

**Erreurs fréquentes** : convertir le capital ou les réserves au cours de clôture (écart nul) ; convertir le dividende au cours de clôture ; convertir le résultat au cours de clôture au compte de résultat et au cours moyen au bilan sans faire ressortir l'écart ; porter l'écart en résultat ; l'attribuer en totalité au groupe.

**Références** : ANC 2020-01, art. 272-15 et commentaires, 272-16, 272-17, 272-18, 272-21 [V p. 59-61] ; F04 R13, § 6.

---

### 1.9 Opérations internes (3,5 pts)

**Marge sur les papiers intissés (0,75).** Les profits internes compris dans les actifs sont éliminés en totalité, puis répartis selon les pourcentages de l'entité qui les a réalisés, avec correction de l'impôt [V art. 251-2, p. 45 ; F04 R14]. Vendeuse, MURANDÈLE est la consolidante : l'élimination revient en totalité au groupe (marge descendante).

| | 31/12/2025 | 31/12/2026 | Variation 2026 |
|---|---:|---:|---:|
| Stock chez TISSELANE | 240 000 | 360 000 | |
| Marge comprise (30 % du prix de vente) | 72 000 | 108 000 | 36 000 |
| Impôt différé actif (25 %) | 18 000 | 27 000 | 9 000 |
| **Effet net** | **réserves – 54 000** | | **résultat – 27 000** |

La marge éliminée ramène le stock à son coût pour le groupe, inférieur à sa base fiscale chez TISSELANE (le prix payé) : impôt différé **actif** de 27 000 € à la clôture.

**Écritures (2,75)**

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.MURANDELE Réserves MURANDÈLE (72 000 × 75 %) | 54 000 | |
| RST.MURANDELE Résultat MURANDÈLE (36 000 × 75 %) | 27 000 | |
| IDA Impôt différé actif (108 000 × 25 %) | 27 000 | |
| 31 Matières premières et fournitures – stock de TISSELANE (360 000 × 30 %) | | 108 000 |
| *C3 – Marge en stock (bilan), 0,5* | **108 000** | **108 000** |
| 6031 Variation des stocks de matières premières (108 000 – 72 000) | 36 000 | |
| CH_ID Produit d'impôt différé (36 000 × 25 %) | | 9 000 |
| RES_CR Résultat | | 27 000 |
| *C3R – Marge en stock (compte de résultat), 0,5* | **36 000** | **36 000** |
| RST.MURANDELE Résultat MURANDÈLE (320 000 + 350 000) | 670 000 | |
| RSV.MURANDELE Réserves MURANDÈLE | | 670 000 |
| *C4 – Dividendes reçus (bilan)* | **670 000** | **670 000** |
| 7611 Revenus des titres de participation | 670 000 | |
| RES_CR Résultat | | 670 000 |
| *C4R – Dividendes reçus (compte de résultat) ; C4 et C4R : 0,75* | **670 000** | **670 000** |
| 401.TISSELANE Fournisseurs – dette envers MURANDÈLE | 60 000 | |
| 411.MURANDELE Clients – créance sur TISSELANE | | 60 000 |
| *C5 – Créance et dette réciproques (bilan), 0,25* | **60 000** | **60 000** |
| 701 Ventes de produits finis (MURANDÈLE) | 1 500 000 | |
| 751 Redevances pour licences (MURANDÈLE) | 180 000 | |
| 601 Achats stockés – matières premières (TISSELANE) | | 1 500 000 |
| 651 Redevances pour licences (TISSELANE) | | 180 000 |
| *C5R – Ventes et redevances internes (compte de résultat), 0,75* | **1 680 000** | **1 680 000** |

- **Dividendes.** Les dividendes reçus de sociétés consolidées sont éliminés en totalité [V art. 251-2 ; F04 R14] : ils sortent du résultat de MURANDÈLE et retournent aux réserves consolidées, car ils proviennent de résultats déjà consolidés. Le dividende de la filiale américaine est reçu en euros (320 000 €) au cours du jour, égal au cours retenu pour le prélèvement sur ses réserves (440 000 USD / 1,10 × 80 %) : l'élimination ne laisse aucun écart. Les parts versées au distributeur (80 000 €) et à l'ancien dirigeant de TISSELANE (150 000 €) ont réduit les capitaux propres des filiales, donc les intérêts minoritaires : elles n'appellent pas d'écriture. Aucun impôt n'y est attaché (manuel).
- **Réciproques.** Les ventes et les redevances internes sont éliminées sans effet sur le résultat [V art. 251-1] ; seule la marge encore en stock a un effet.

**Réponses tolérées** : marge en stock éliminée en une seule écriture de bilan par les stocks au 31/12/2026 et une écriture de compte de résultat sur le stock initial et le stock final (même effet) ; élimination des ventes internes portée sur les achats consommés.

**Erreurs fréquentes** : partager la marge 70 / 30 alors que la vendeuse est MURANDÈLE ; éliminer la marge sur 1 500 000 € de ventes au lieu du stock ; oublier la marge du stock d'ouverture ; éliminer le dividende de la filiale américaine pour 400 000 € (`JUR-G01`).

**Références** : ANC 2020-01, art. 251-1, 251-2 [V p. 45] ; F04 R14.

---

### 1.10 Acquisition de TISSELANE (4,5 pts)

#### a. Actif net réévalué et écart d'acquisition (2 pts)

Coût d'acquisition : le prix, MURANDÈLE n'ayant supporté aucun frais : **4 900 000 €** [V art. 231-2 ; F05 § 1.1].

**Actif net réévalué au 01/01/2024 (1)** [V art. 231-9, 232-1, 272-13 ; F05 § 1.2]

| Élément | Montant |
|---|---:|
| Capital | 1 000 000 |
| Réserves | 3 200 000 |
| Écart d'évaluation du bâtiment (1 500 000 – 900 000) | + 600 000 |
| Impôt différé passif (600 000 × 25 %) | – 150 000 |
| **Actif net réévalué** | **4 650 000** |

**Écart d'acquisition (1)** : 4 900 000 – 70 % × 4 650 000 = 4 900 000 – 3 255 000 = **1 645 000 €** [V art. 231-9 ; F05 § 1.3]. Les droits des minoritaires sont calculés sur l'actif net réévalué (30 % × 4 650 000 = 1 395 000 €) ; l'écart d'acquisition ne porte que sur la part du groupe.

#### b. Écart d'acquisition non amorti (1 pt)

- **Absence d'amortissement (0,5).** La durée d'utilisation de l'écart d'acquisition, limitée ou non, résulte d'une analyse documentée des caractéristiques de l'opération (aspects techniques, économiques et juridiques) ; si elle est non limitée, l'écart **n'est pas amorti** ; si elle est limitée, il est amorti sur cette durée, ou sur dix ans à défaut de détermination fiable [V art. 231-11 et commentaire IR3, p. 23 ; F05 § 1.3 et § 9]. L'analyse retient un savoir-faire et une position commerciale sans limite juridique, contractuelle ou technologique prévisible : l'écart reste inscrit pour 1 645 000 € au 31/12/2026. Ce n'est pas une option : la conclusion dépend des faits analysés.
- **Ce que cela impose chaque année (0,5).** Quand la durée est non limitée, le groupe compare **au moins une fois par exercice** la valeur nette comptable de l'écart à sa valeur actuelle, et constate une perte de valeur si celle-ci est inférieure ; une perte de valeur n'est jamais reprise [V art. 231-11, p. 23 ; F05 § 9]. Aucune perte de valeur n'a été constatée de 2024 à 2026 (annexe 1.7) ; le calcul de la valeur actuelle n'est pas demandé.

#### c. Suivi de l'écart d'évaluation et écritures (1,5 pt)

**Suivi (0,5)**

| | 2024 | 2025 | 2026 | Cumul au 31/12/2026 |
|---|---:|---:|---:|---:|
| Amortissement de l'écart (600 000 / 20) | 30 000 | 30 000 | 30 000 | 90 000 |
| Impôt différé correspondant (25 %) | – 7 500 | – 7 500 | – 7 500 | – 22 500 |
| **Net** | **22 500** | **22 500** | **22 500** | **67 500** |

Au 31/12/2026 : écart net 600 000 – 90 000 = 510 000 € ; impôt différé passif 127 500 € ; réserves de TISSELANE + 450 000 (écart net à l'entrée) – 45 000 (amortissements nets de 2024 et 2025) = **+ 405 000 €** ; résultat – **22 500 €**.

**Écritures (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2131 Bâtiments (1 500 000 – 900 000) | 600 000 | |
| RST.TISSELANE Résultat TISSELANE (30 000 × 75 %) | 22 500 | |
| 2813 Amortissements des constructions (30 000 × 3) | | 90 000 |
| IDP Impôt différé passif (510 000 × 25 %) | | 127 500 |
| RSV.TISSELANE Réserves TISSELANE (450 000 – 2 × 22 500) | | 405 000 |
| *C6 – Écart d'évaluation du bâtiment (bilan), 0,5* | **622 500** | **622 500** |
| 68112 Dotations aux amortissements des immobilisations corporelles (600 000 / 20) | 30 000 | |
| CH_ID Produit d'impôt différé (30 000 × 25 %) | | 7 500 |
| RES_CR Résultat | | 22 500 |
| *C6R – Amortissement de 2026 de l'écart (compte de résultat), 0,5* | **30 000** | **30 000** |

**Réponses tolérées** : écart d'évaluation constaté à l'entrée par une écriture distincte (débit 2131, crédit IDP 150 000, crédit RSV.TISSELANE 450 000), puis amortissements dans une seconde écriture.

**Erreurs fréquentes** : calculer l'écart d'acquisition sur l'actif net comptable (4 900 000 – 70 % × 4 200 000 = 1 960 000) ou sans impôt différé sur l'écart d'évaluation ; amortir l'écart d'acquisition sur dix ans ; oublier les amortissements de 2024 et 2025 de l'écart d'évaluation (`JUR-G04`).

**Références** : ANC 2020-01, art. 231-2, 231-9, 231-11, 232-1, 272-13 [V p. 20-24, 59] ; F05 § 1.1 à 1.3, § 9.

---

### 1.11 Partage et capitaux propres consolidés (9 pts)

#### a. MURANDÈLE retraitée (1 pt)

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 8 400 000 | 2 100 000 |
| C1 Amortissements dérogatoires éliminés | + 60 000 | + 30 000 |
| C3 Marge sur les papiers intissés en stock | – 54 000 | – 27 000 |
| C4 Dividendes reçus de sociétés consolidées | + 670 000 | – 670 000 |
| **MURANDÈLE retraitée** | **9 076 000** | **1 433 000** |

Le capital de MURANDÈLE (5 000 000 €) est le capital consolidé. Sa participation dans ENCRÉVAL est traitée au d.

#### b. Filiale américaine (2 pts)

**Partage (1)**

| | Total | Groupe 80 % | Minoritaires 20 % |
|---|---:|---:|---:|
| Capital | 2 000 000 | 1 600 000 | 400 000 |
| Réserves | 2 600 000 | 2 080 000 | 520 000 |
| Écart de conversion | – 300 000 | – 240 000 | – 60 000 |
| Résultat | 1 200 000 | 960 000 | 240 000 |
| **Capitaux propres convertis** | **5 500 000** | **4 400 000** | **1 100 000** |
| Titres éliminés (1 840 000 USD au cours de souscription) | | – 1 600 000 | |
| **Revient au groupe / aux minoritaires** | | **2 800 000** | **1 100 000** |

Les titres ont été souscrits à la création (80 % × 2 300 000 USD / 1,15 = 1 600 000 €) : leur coût égale la part du groupe dans le capital converti, il n'y a ni écart d'évaluation ni écart d'acquisition. Groupe : réserves **2 080 000 €**, écarts de conversion **– 240 000 €**, résultat **960 000 €** ; intérêts minoritaires **1 100 000 €**, dont résultat 240 000 € et écart de conversion – 60 000 €.

**Écriture (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.WALLCOVERINGS Capital (2 300 000 USD / 1,15) | 2 000 000 | |
| RSV.WALLCOVERINGS Réserves converties | 2 600 000 | |
| RST.WALLCOVERINGS Résultat converti | 1 200 000 | |
| ECV_G Écarts de conversion – part du groupe | 240 000 | |
| ECV_M Intérêts minoritaires – écart de conversion | 60 000 | |
| ECV.WALLCOVERINGS Écart de conversion de la filiale | | 300 000 |
| 261.MURANDELE Titres de la filiale américaine | | 1 600 000 |
| RSV_G Réserves consolidées – part du groupe (80 % × 4 600 000 – 1 600 000) | | 2 080 000 |
| RST_G Résultat consolidé – part du groupe | | 960 000 |
| RSV_M Intérêts minoritaires – capital et réserves (20 % × 4 600 000) | | 920 000 |
| RST_M Intérêts minoritaires – résultat | | 240 000 |
| *C7 – Élimination des titres et partage (bilan)* | **6 100 000** | **6 100 000** |

#### c. TISSELANE (2,5 pts)

**Capitaux propres retraités (0,75)**

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 3 800 000 | 700 000 |
| C6 Écart d'évaluation du bâtiment, net | + 405 000 | – 22 500 |
| C2 Coûts d'emprunt incorporés, nets | + 36 000 | + 16 920 |
| **TISSELANE retraitée** | **4 241 000** | **694 420** |

**Partage (0,75)**

| | Total | Groupe 70 % | Minoritaires 30 % |
|---|---:|---:|---:|
| Capital et réserves retraités (1 000 000 + 4 241 000) | 5 241 000 | 3 668 700 | 1 572 300 |
| Titres éliminés | | – 4 900 000 | |
| Écart d'acquisition | | + 1 645 000 | |
| **Réserves** | | **413 700** | **1 572 300** |
| Résultat retraité | 694 420 | 486 094 | 208 326 |
| **Total** | | **899 794** | **1 780 626** |

Contrôle : réserves du groupe = 70 % des réserves retraitées acquises depuis le 01/01/2024 (4 241 000 – 3 200 000 – 450 000 = 591 000 ; 70 % = 413 700 €).

**Écriture (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.TISSELANE Capital TISSELANE | 1 000 000 | |
| RSV.TISSELANE Réserves retraitées | 4 241 000 | |
| RST.TISSELANE Résultat retraité | 694 420 | |
| EA Écart d'acquisition TISSELANE | 1 645 000 | |
| 261.MURANDELE Titres TISSELANE | | 4 900 000 |
| RSV_G Réserves consolidées – part du groupe | | 413 700 |
| RSV_M Intérêts minoritaires – capital et réserves | | 1 572 300 |
| RST_G Résultat consolidé – part du groupe | | 486 094 |
| RST_M Intérêts minoritaires – résultat | | 208 326 |
| *C8 – Élimination des titres, écart d'acquisition et partage (bilan)* | **7 580 420** | **7 580 420** |

#### d. Mise en équivalence d'ENCRÉVAL (1,5 pt)

**Valeur des titres mis en équivalence (0,5).** La valeur des titres est, à chaque clôture, la quote-part des capitaux propres retraités [V art. 262-3, p. 49] ; quelle que soit la méthode de consolidation retenue, les capitaux propres, le résultat, les titres mis en équivalence et les intérêts minoritaires doivent être identiques à ceux d'une consolidation successive des sous-ensembles [V art. 262-2, p. 49 ; S F03 § 26.3]. Les titres détenus par MURANDÈLE (20 %) et par TISSELANE (15 %) sont tous remplacés : **35 % × 1 800 000 = 630 000 €**, dont 30,5 % pour le groupe (549 000 €) et 4,5 % pour les minoritaires de TISSELANE (81 000 €). ENCRÉVAL a été créée par souscription au pair : aucun écart d'évaluation ni d'acquisition.

**Partage (0,5)**

| | Total ENCRÉVAL | Groupe 30,5 % | Minoritaires 4,5 % |
|---|---:|---:|---:|
| Capital et réserves (1 000 000 + 300 000) | 1 300 000 | 396 500 | 58 500 |
| Titres éliminés : MURANDÈLE 200 000 ; TISSELANE 150 000 (70 % / 30 %) | | – 305 000 | – 45 000 |
| **Réserves** | | **91 500** | **13 500** |
| Résultat | 500 000 | 152 500 | 22 500 |
| **Valeur d'équivalence** (35 % × 1 800 000) | | | **630 000** |

Groupe : 20 % × 300 000 + 70 % × 15 % × 300 000 = 60 000 + 31 500 = 91 500 € de réserves ; 100 000 + 52 500 = 152 500 € de résultat.

**Écritures (0,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence (35 % × 1 800 000) | 630 000 | |
| 261.MURANDELE Titres ENCRÉVAL détenus par MURANDÈLE | | 200 000 |
| 261.TISSELANE Titres ENCRÉVAL détenus par TISSELANE | | 150 000 |
| RSV_G Réserves consolidées – part du groupe | | 91 500 |
| RST_G Résultat consolidé – part du groupe | | 152 500 |
| RSV_M Intérêts minoritaires – réserves | | 13 500 |
| RST_M Intérêts minoritaires – résultat | | 22 500 |
| *C9 – Mise en équivalence (bilan)* | **630 000** | **630 000** |
| RES_CR Résultat | 175 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence (35 % × 500 000) | | 175 000 |
| *C9R – Quote-part de résultat (compte de résultat)* | **175 000** | **175 000** |

**Réponses tolérées** : quotes-parts d'ENCRÉVAL rattachées aux sociétés détentrices (MURANDÈLE retraitée : réserves 9 136 000 €, résultat 1 533 000 € ; TISSELANE : réserves depuis l'acquisition 636 000 €, résultat 769 420 €, partagés 70 / 30), si la valeur des titres mis en équivalence est de 630 000 € : les capitaux propres consolidés sont identiques.

#### e. Capitaux propres consolidés au 31/12/2026 (2 pts)

| | Réserves consolidées | Écarts de conversion | Résultat part du groupe | Intérêts minoritaires | dont résultat |
|---|---:|---:|---:|---:|---:|
| MURANDÈLE retraitée | 9 076 000 | | 1 433 000 | | |
| Filiale américaine | 2 080 000 | – 240 000 | 960 000 | 1 100 000 | 240 000 |
| TISSELANE (écart d'acquisition compris) | 413 700 | | 486 094 | 1 780 626 | 208 326 |
| ENCRÉVAL | 91 500 | | 152 500 | 36 000 | 22 500 |
| **Total** | **11 661 200** | **– 240 000** | **3 031 594** | **2 916 626** | **470 826** |

| Capitaux propres consolidés au 31/12/2026 | € |
|---|---:|
| Capital (celui de MURANDÈLE) | 5 000 000 |
| Réserves consolidées | 11 661 200 |
| Écarts de conversion | – 240 000 |
| Résultat net (part du groupe) | 3 031 594 |
| **Capitaux propres (part du groupe)** | **19 452 794** |
| **Intérêts minoritaires** (dont résultat 470 826) | **2 916 626** |
| **Total de l'ensemble** | **22 369 420** |
| Résultat net de l'ensemble consolidé : 3 031 594 + 470 826 | **3 502 420** |

**Contrôle par l'actif net consolidé** : capitaux propres individuels de MURANDÈLE (amortissements dérogatoires compris) 15 620 000 + TISSELANE 5 500 000 + filiale américaine convertie 5 500 000 – impôt différé sur les dérogatoires 30 000 + coûts d'emprunt nets 52 920 – marge nette 81 000 + écart d'évaluation net 382 500 – titres éliminés 6 850 000 + titres mis en équivalence 630 000 + écart d'acquisition 1 645 000 = **22 369 420 €**.

**Erreurs fréquentes** : ajouter le capital des filiales à celui de MURANDÈLE ; laisser l'écart de conversion dans les réserves ou l'attribuer en totalité au groupe ; mettre ENCRÉVAL en équivalence pour 549 000 € en éliminant la totalité des titres de TISSELANE contre le groupe (`JUR-G04`) ; partager les titres ENCRÉVAL de TISSELANE en totalité au groupe ; oublier l'écart d'acquisition dans les réserves consolidées (`JUR-G04`).

**Références** : ANC 2020-01, art. 221-2, 232-1, 262-2, 262-3, 272-21, 281-1 [V] ; F03 § 26.3 ; F05 § 3, § 4 ; F14 § 1.2.

---

### 1.12 Tableau des flux de trésorerie et annexe (5 pts)

#### a. Incidence des variations de cours et bas du tableau (2,5 pts)

**Incidence (1)**, selon la convention du manuel :

| Filiale américaine | USD | Cours | € |
|---|---:|---:|---:|
| Trésorerie d'ouverture (31/12/2025) | 660 000 | 1,10 | 600 000 |
| Variation de l'exercice (792 000 – 660 000) | 132 000 | 1,10 (moyen) | 120 000 |
| Trésorerie de clôture (31/12/2026) | 792 000 | 1,20 | 660 000 |
| **Incidence des variations de cours** : 660 000 – 600 000 – 120 000 | | | **– 60 000** |

**Bas du tableau des flux de trésorerie consolidé de 2026 (0,75)**

| | Sociétés françaises | Filiale américaine | Consolidé |
|---|---:|---:|---:|
| Variation de trésorerie (flux liés à l'activité, à l'investissement et au financement) | 530 000 | 120 000 | **650 000** |
| Trésorerie d'ouverture | 2 920 000 | 600 000 | **3 520 000** |
| Trésorerie de clôture | 3 450 000 | 660 000 | **4 110 000** |
| Incidence des variations de cours des devises | — | – 60 000 | **– 60 000** |

Contrôle : 3 520 000 + 650 000 – 60 000 = 4 110 000 €. Sociétés françaises : MURANDÈLE 2 140 000 → 2 860 000 et TISSELANE 780 000 → 590 000. ENCRÉVAL, mise en équivalence, n'entre pas dans la trésorerie consolidée. Les flux internes (dividende de 320 000 € versé par la filiale américaine à MURANDÈLE, au même cours) se compensent dans la somme des variations. L'ordre des lignes suit le modèle du règlement [V art. 282-43, p. 92].

**Pourquoi ce n'est pas un flux (0,75).** Les flux liés à l'activité, à l'investissement et au financement sont des encaissements et des décaissements réels, classés selon leur nature : les activités de financement modifient l'ampleur et la composition des capitaux propres et des capitaux empruntés, les activités d'exploitation sont les activités génératrices de revenus [V art. 282-41, p. 90 ; F14 § 19]. L'incidence des variations de cours n'est ni un encaissement ni un décaissement : elle provient de la conversion, à des cours différents, du solde d'ouverture, des flux de l'exercice et du solde de clôture d'une trésorerie détenue en dollars. Elle sert seulement à rapprocher la trésorerie d'ouverture de la trésorerie de clôture exprimées en euros ; le modèle lui réserve une ligne distincte [V art. 282-43 ; S F14 § 17] (en IFRS : présentation séparée de l'effet des variations des cours de change, IAS 7 § 28 [V F14 § 3]).

#### b. Note de l'annexe sur la conversion (2,5 pts)

Exemple de note (contenu attendu : méthode et motif 0,5 ; cours 0,5 ; montant et variation 0,75 ; partage et destination 0,75) :

> **Conversion des comptes des entités étrangères.** MURANDÈLE Wallcoverings Inc. (États-Unis), détenue à 80 %, est une entité **autonome** : elle produit, vend, fixe ses prix, paie ses charges et se finance en dollars, sous la direction de sa propre équipe. Sa monnaie de fonctionnement est le dollar américain, et ses comptes sont convertis en euros selon la **méthode du cours de clôture** : actifs et passifs au cours de clôture du 31/12/2026 (1 € = 1,20 USD) ; produits et charges au cours moyen de 2026 (1 € = 1,10 USD) ; capitaux propres au cours historique (capital souscrit en 2019 : 1,15 ; dividende de 2026 au cours du jour : 1,10).
>
> Les écarts de conversion sont inscrits dans les capitaux propres consolidés, au poste « Écarts de conversion » pour la part du groupe, et dans les intérêts minoritaires pour la part des tiers ; ils ne sont repris en résultat qu'en cas de cession ou de liquidation de la filiale, pour la part cédée.
>
> | Écarts de conversion (en €) | Groupe (80 %) | Intérêts minoritaires (20 %) | Total |
> |---|---:|---:|---:|
> | Au 31/12/2025 | + 160 000 | + 40 000 | + 200 000 |
> | Variation de 2026 (baisse du dollar) | – 400 000 | – 100 000 | – 500 000 |
> | Au 31/12/2026 | **– 240 000** | **– 60 000** | **– 300 000** |
>
> Aucun écart ne provient de la zone euro. L'incidence des variations de cours sur la trésorerie de 2026 s'élève à – 60 000 €.

Fondements : l'annexe énonce les méthodes retenues lorsqu'un choix existe et a des incidences significatives [V art. 282-2, p. 75 ; F14 § 10] ; pour les entités qui tiennent leurs comptes en monnaie étrangère, elle analyse les écarts de conversion résultant de leur intégration, en précisant ceux qui proviennent de la zone euro [V art. 282-21, p. 83 ; F14 § 15] ; l'incidence des variations de taux de conversion figure aussi parmi les mouvements de l'analyse de la variation des capitaux propres [V art. 282-26 ; F14 § 1.4].

**Réponses tolérées** : note sans tableau si les montants y figurent ; mention de l'incidence sur la trésorerie omise (sans pénalité).

**Erreurs fréquentes** : classer l'incidence de change parmi les flux de financement ou d'activité ; convertir toute la trésorerie au cours de clôture et en déduire une variation de 660 000 – 600 000 = 60 000 € sans incidence ; inclure la trésorerie d'ENCRÉVAL ; présenter la note sans la part des minoritaires.

**Références** : ANC 2020-01, art. 272-21, 282-2, 282-21, 282-26, 282-41, 282-43 [V] ; F14 § 1.4, § 1.5, § 3, § 10, § 15, § 17, § 19.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion ou rachat puis dissolution : condition, rémunération, conséquences ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Conditions du régime de faveur, plus-values latentes, sort fiscal du mali | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2 |
| 2.3 Liens de contrôle, base d'évaluation, rôle des valeurs réelles | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 1,5 |
| 2.4 Valeurs d'échange, parité, actions émises, capital, équité | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.5 Soulte, plafond légal, rôle | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 1,5 |
| 2.6 Actif net apporté, parts rémunérée et non rémunérée, prime | `1.2.d` Calculer et composer les apports | 2 |
| 2.7 a) Mali et test du mali technique | `1.2.e` Calculer et analyser le boni ou mali de fusion | 1,5 |
| 2.7 b) Affectation du mali et comptes | `1.2.e` | 2 |
| 2.7 c) Nature du mali | `1.2.e` | 0,5 |
| 2.8 a) TINTEVAL : capital, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 1,5 |
| 2.8 b) ARVÉSIA : transmission et droits des associés | `1.3.a` | 1 |
| 2.9 a) Annulation des titres et mali | `1.3.b` Adapter les écritures aux détentions préalables ; suivi du mali la première année | 1 |
| 2.9 b) Suivi du mali au 31/12/2027 | `1.3.b` | 1,5 |
| 2.10 Honoraires et dette réciproque | `1.3.c` Passer les écritures complémentaires | 2 |
| 2.11 Note de synthèse pour M. TINTEVAL | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Fusion ou rachat des actions des fondateurs (2 pts)

- *Fusion par absorption (0,5 pt).* TINTEVAL, société existante, reçoit l'ensemble du patrimoine d'ARVÉSIA [V C. com. L. 236-1, al. 1, F01 § 1]. ARVÉSIA est dissoute sans liquidation ; son actif et son passif passent à TINTEVAL par transmission universelle, dans l'état où ils se trouvent le 1er avril 2027, et ses associés deviennent associés de TINTEVAL selon le traité [V C. com. L. 236-3, I, F01 § 1]. TINTEVAL ne se remet pas d'actions à elle-même pour les 3 500 actions ARVÉSIA qu'elle détient [V L. 236-3, II, 1°, F01 § 5.1] : seuls les deux fondateurs reçoivent des actions nouvelles, avec une soulte.
- *Rachat puis dissolution (0,5 pt).* La dissolution d'une société entraîne la transmission universelle de son patrimoine à son associé, sans liquidation, seulement lorsque toutes les actions sont réunies en une seule main [V C. civ. art. 1844-5 ; PCG art. 710-2, F01 § 1]. Avec 70 %, TINTEVAL doit d'abord acheter les 1 500 actions des fondateurs : 1 500 × 536 = **804 000 €**, payés comptant (annexe 2.2). Aucune action TINTEVAL n'est alors émise.
- *Conséquences pour les fondateurs (0,5 pt).* Par la fusion, ils restent investis dans l'activité : ils deviennent associés minoritaires de TINTEVAL (875 actions chacun, 8,05 % du capital à eux deux, voir 2.4) et reçoivent 8 250 € chacun en espèces ; leur revenu dépendra des dividendes décidés par la famille, et ils ne peuvent vendre facilement des actions d'une société non cotée. Par le rachat, ils encaissent 402 000 € chacun et quittent l'entreprise. Les deux voies leur donnent la même valeur (804 000 €) sous deux formes.
- *Conséquences pour la trésorerie de TINTEVAL (0,25 pt).* La fusion ne coûte que la soulte (16 500 €), plus les honoraires. Le rachat exige 804 000 €, alors que TINTEVAL n'en a que 420 000 (annexe 2.5) : il faut emprunter au moins 384 000 €.
- *Texte comptable (0,25 pt).* Dans les deux cas, l'opération est enregistrée dans les comptes individuels selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui vise les fusions comme les dissolutions par réunion de toutes les actions en une seule main [V art. 710-1 et 710-2, F01 § 1].

---

### 2.2 Régime fiscal de faveur (2 pts)

- *Conditions (0,75 pt).* Les deux sociétés sont passibles de l'IS [V CGI art. 210 C-1, F02 § 1]. L'opération entre dans la définition fiscale de la fusion : transmission de tout le patrimoine d'ARVÉSIA, lors de sa dissolution sans liquidation, à une société préexistante, contre des actions remises aux associés et une **soulte au plus égale à 10 % du nominal des actions attribuées** ; ici 16 500 € pour un plafond de 17 500 € (voir 2.5) [V CGI art. 210-0 A, I, 1° a, F02 § 1]. La renonciation de TINTEVAL à ses propres actions n'empêche pas cette qualification [V même art., I, 3°]. Le motif (réunir fabrication et entretien des cloches) est un motif économique valable [V même art., III]. Le traité comporte les engagements de l'absorbante [V CGI art. 210 A-3, F02 § 4].
- *Plus-values latentes d'ARVÉSIA (0,5 pt).* Elles atteignent 2 680 000 – 1 600 000 = **1 080 000 €** nets des engagements de retraite et de l'impôt latent, ou 1 195 000 € avant ces déductions (120 000 + 180 000 + 40 000 + 855 000). Elles ne sont pas imposées chez ARVÉSIA [V CGI art. 210 A-1, F02 § 2]. L'impôt n'est que différé : les apports étant repris aux valeurs comptables, TINTEVAL garde les valeurs fiscales d'ARVÉSIA pour le terrain et le fonds (plus-value de cession future calculée sur ces valeurs) et pour les stocks (profit de leur vente imposé chez TINTEVAL sur cette base) [V CGI art. 210 A-3, c et e, F02 § 2], et poursuit l'amortissement du bâtiment sur la base d'ARVÉSIA, sans plus-value à réintégrer.
- *Mali (0,75 pt).* Sous le régime de faveur, le mali technique ne peut donner lieu à **aucune déduction ultérieure** [V CGI art. 210 A-1, F02 § 2 ter] : son amortissement, sa dépréciation et la charge constatée lorsque l'actif auquel il est affecté est vendu sont réintégrés au résultat fiscal [V BOI-IS-FUS-10-50-20 § 130, F02 § 2 ter]. C'est vrai aussi de la part affectée aux stocks : rapportée au résultat avec les stocks vendus, elle n'est pas déductible, car le profit de la vente est imposé sur la valeur fiscale d'ARVÉSIA. En 2027, TINTEVAL réintégrera 21 000 + 6 300 = **27 300 €** (voir 2.9). Justification : le mali représente des plus-values qui n'ont pas été imposées chez ARVÉSIA.

---

### 2.3 Contrôle et base d'évaluation des apports (1,5 pt)

- *Contrôle (0,5 pt).* TINTEVAL détient 70 % des voix d'ARVÉSIA, sans pacte ni droit particulier des fondateurs : elle exerce un **contrôle exclusif** [V PCG art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. Une société participante contrôle l'autre avant l'opération : celle-ci intervient **sous contrôle commun** [V art. 741-1, F01 § 2.1].
- *Base d'évaluation (0,5 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable**, quel que soit le sens de l'opération : il n'y a pas de prise de contrôle à traduire par une réévaluation [V art. 743-1, tableau, F01 § 2.3]. TINTEVAL reprend chaque actif et chaque passif pour sa valeur dans la situation d'ARVÉSIA, valeurs brutes et amortissements distingués [V art. 744-2 ; BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2]. L'exception de l'actif net insuffisant ne joue pas : la part rémunérée (480 000 €) couvre largement l'augmentation de capital (175 000 €) [V art. 743-3, F01 § 2.4]. Pour mémoire, la famille garde 91,95 % de TINTEVAL : l'opération est à l'endroit, ce qui ne change rien sous contrôle commun.
- *Rôle des valeurs réelles (0,5 pt).* Elles fixent la parité, le nombre d'actions émises et la soulte [V art. 740-1, F01 § 1], et elles servent à analyser et à affecter le mali (rapport de l'expert, question 2.7). Elles n'entrent pas dans l'inscription des apports : ni les plus-values latentes ni le fonds commercial d'ARVÉSIA ne sont inscrits comme tels au bilan de TINTEVAL.

---

### 2.4 Parité, actions émises et équité (3 pts)

- *Valeurs unitaires (0,5 pt).* TINTEVAL : 9 000 000 / 20 000 = **450 €** ; ARVÉSIA : 2 680 000 / 5 000 = **536 €** (annexe 2.2).
- *Parité exacte (0,5 pt).* 536 / 450 = **268 / 225** (fraction irréductible : 268 = 2² × 67 ; 225 = 3² × 5²), soit 1,1911 action TINTEVAL par action ARVÉSIA [V méthode du corrigé du sujet zéro, F01 § 4]. Le traité retient 7 pour 6 (1,1667), un peu moins, compensé par une soulte.
- *Actions à rémunérer et actions émises (0,75 pt).* Seules les **1 500** actions des fondateurs sont échangées (5 000 – 3 500). 1 500 / 6 = 250 lots, d'où 250 × 7 = **1 750 actions** TINTEVAL nouvelles ; chaque fondateur apporte 750 actions, soit 125 lots et **875 actions**.
- *Capital (0,5 pt).* Augmentation de capital : 1 750 × 100 = **175 000 €** ; capital après l'opération : 2 000 000 + 175 000 = **2 175 000 €**, en 21 750 actions.
- *Équité (0,75 pt).*
  - Associés de TINTEVAL : la valeur de TINTEVAL comprend déjà 70 % d'ARVÉSIA (3 500 × 536 = 1 876 000 €). Après l'opération, ces actions sont remplacées par 100 % d'ARVÉSIA et TINTEVAL a payé la soulte : 9 000 000 – 1 876 000 + 2 680 000 – 16 500 = **9 787 500 €**, soit 9 787 500 / 21 750 = **450 €** par action : la valeur de l'action de la famille ne change pas.
  - Fondateurs : 1 750 × 450 + 16 500 = 787 500 + 16 500 = **804 000 €**, égal à la valeur de leurs 1 500 actions ARVÉSIA (1 500 × 536) [V F01 § 4, équité].

---

### 2.5 Soulte (1,5 pt)

- *Montant (0,5 pt).* Par lot : 6 × 536 – 7 × 450 = 3 216 – 3 150 = **66 €** ; au total : 250 × 66 = **16 500 €** ; par fondateur : 125 × 66 = **8 250 €**.
- *Contrainte légale (0,5 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 1 750 × 100 = **17 500 €**. Avec 16 500 €, elle est **légale** (94,29 % du plafond). Le plafond se calcule sur les seules actions remises aux fondateurs, pas sur l'ensemble des actions ARVÉSIA ni sur la valeur des actions.
- *Rôle (0,5 pt).* La parité retenue (7 pour 6) est inférieure à la parité exacte ; sans soulte, les fondateurs recevraient 787 500 € pour 804 000 € apportés, et les 16 500 € resteraient dans TINTEVAL au profit de la famille. La soulte rétablit l'égalité des valeurs échangées (voir 2.4) tout en gardant un nombre entier d'actions par lot. Son respect du plafond conditionne aussi le régime fiscal de faveur (voir 2.2).

---

### 2.6 Actif net apporté et prime de fusion (2 pts)

- *Actif net apporté (0,75 pt).* À la valeur comptable : actifs nets 2 050 000 – dettes (180 000 + 140 000 + 70 000 + 60 000 = 450 000) = **1 600 000 €**, égal aux capitaux propres d'ARVÉSIA (500 000 + 50 000 + 1 000 000 + 50 000). Les engagements de retraite (60 000 €), non comptabilisés par ARVÉSIA ni par TINTEVAL, ne sont pas repris : aucune harmonisation n'est nécessaire (annexe 2.1) [V art. 744-3, F01 § 3.2].
- *Ventilation (0,75 pt).* Part rémunérée, correspondant aux 1 500 actions des fondateurs : 30 % × 1 600 000 = **480 000 €** ; part non rémunérée, correspondant aux 3 500 actions de TINTEVAL : 70 % × 1 600 000 = **1 120 000 €** [F01 § 5.1].
- *Prime de fusion (0,5 pt).* 480 000 – 175 000 (augmentation de capital) – 16 500 (soulte) = **288 500 €** [F01 § 4 et § 9].

---

### 2.7 Mali de fusion (4 pts)

**a) Mali et mali technique (1,5 pt)**
- *Mali (0,5 pt).* Part non rémunérée de l'actif net (1 120 000 €) – valeur comptable des 3 500 actions annulées (1 610 000 €) = **– 490 000 €** : écart négatif, donc **mali** [V PCG art. 745-3, F01 § 5.3].
- *Quote-part des plus-values latentes nettes (0,75 pt).*

| Élément (annexe 2.4) | Montant | Observation |
|---|---:|---|
| Terrain | 120 000 | conservé : plus-value brute |
| Bâtiment | 180 000 | conservé : plus-value brute |
| Stocks : 40 000 – 25 % × 40 000 | 30 000 | vendus en 2027 : plus-value nette d'impôt |
| Fonds commercial non inscrit | 855 000 | conservé, sans impôt latent |
| Engagements de retraite non provisionnés | – 60 000 | passif non comptabilisé |
| Impôt latent sur le bâtiment : 25 % × 180 000 | – 45 000 | passif non comptabilisé (impôt différé passif) |
| **Plus-values latentes nettes** | **1 080 000** | = 2 680 000 – 1 600 000 |
| **Quote-part de TINTEVAL (70 %)** | **756 000** | |

  [V PCG art. 745-4 et IR 3, F01 § 5.3 et § 5.4]. Le total se recoupe avec l'écart entre valeur globale et actif net comptable d'ARVÉSIA.
- *Conclusion (0,25 pt).* 490 000 ≤ 756 000 : le mali est **entièrement technique**, le vrai mali est nul et aucune dépréciation n'est à constater en résultat financier. C'est cohérent avec l'absence de dépréciation des titres : 70 % d'ARVÉSIA valent 1 876 000 €, plus que leur coût de 1 610 000 €.

**b) Affectation (2 pts)**
- *Plus-values des actifs identifiés hors fonds commercial (1 pt).* Pour l'affectation, la plus-value d'un actif est nette d'impôt seulement si sa cession est envisagée à brève échéance (annexe 2.6) [V IR 3 sous l'art. 745-5, recueil p. 399, F01 § 5.4] : terrain 70 % × 120 000 = **84 000 €** ; bâtiment 70 % × 180 000 = **126 000 €** (conservé : plus-value brute, l'impôt latent ne réduit que le total du mali technique) ; stocks 70 % × 30 000 = **21 000 €**. Total : **231 000 €**.
- *Règle et résidu (0,5 pt).* Le mali technique (490 000 €) dépasse cette somme : chaque actif reçoit sa quote-part entière et le reste va au fonds commercial [V art. 745-5, F01 § 5.4] : 490 000 – 231 000 = **259 000 €**, inférieur à la quote-part du fonds commercial (70 % × 855 000 = 598 500 €).
- *Comptes (0,5 pt).*

| Actif | Mali affecté | Compte |
|---|---:|---|
| Terrain | 84 000 | 2187 Mali de fusion sur actifs corporels |
| Bâtiment | 126 000 | 2187 Mali de fusion sur actifs corporels |
| Stocks de marchandises | 21 000 | 4781 Mali de fusion sur actif circulant |
| Fonds commercial | 259 000 | 2081 Mali de fusion sur actifs incorporels |
| **Total** | **490 000** | |

  [V art. 745-6, F01 § 5.4].

**c) Nature du mali (0,5 pt)**

En 2023, TINTEVAL a payé ses 3 500 actions 1 610 000 €, prix qui rémunérait la quote-part des capitaux propres d'ARVÉSIA à cette date et celle de ses plus-values latentes (immobilier, stocks, clientèle). La fusion à la valeur comptable ne lui apporte que l'actif net comptable : la part du prix qui payait les plus-values réapparaît sous forme de mali. Ces plus-values existent toujours (2.7 a) ; le mali est donc un **complément de valeur des actifs reçus**, inscrit à l'actif, et non une perte. Il ne devient une charge qu'au rythme de la consommation des actifs (stocks vendus, amortissement du bâtiment) ou en cas de dépréciation.

---

### 2.8 Écritures du 1er avril 2027 (2,5 pts)

**a) TINTEVAL (1,5 pt)**

**S1 — Actions nouvelles et soulte (0,5 pt).** Seuls les droits des fondateurs (30 %) sont rémunérés.

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (30 % × 1 600 000) | 480 000 | |
| 101 Capital (1 750 actions × 100 €) | | 175 000 |
| 1042 Primes de fusion | | 288 500 |
| 512 Banques (soulte versée aux deux fondateurs) | | 16 500 |

**S2 — Patrimoine d'ARVÉSIA repris à la valeur comptable (1 pt).** Valeurs brutes et amortissements distingués (0,5 pt) ; dettes (0,25 pt) ; 4561 crédité de l'actif net entier (0,25 pt).

| Compte | Débit | Crédit |
|---|---:|---:|
| 2115 Terrains bâtis (terrain de l'atelier de Pontcharra) | 90 000 | |
| 2131 Bâtiments (atelier et bureaux) | 750 000 | |
| 2154 Matériels industriels (matériel et outillage d'électrification) | 460 000 | |
| 2182 Matériel de transport (véhicules d'intervention) | 240 000 | |
| 37 Stocks de marchandises | 230 000 | |
| 411 Clients (créance sur TINTEVAL comprise) | 560 000 | |
| 512 Banques | 400 000 | |
| 28131 Amortissements des bâtiments | | 300 000 |
| 28154 Amortissements des matériels industriels | | 240 000 |
| 28182 Amortissements du matériel de transport | | 140 000 |
| 164 Emprunts auprès des établissements de crédit | | 180 000 |
| 401 Fournisseurs | | 140 000 |
| 431 Sécurité sociale | | 70 000 |
| 44551 TVA à décaisser | | 60 000 |
| 4561 Associés – Comptes d'apport en société | | 1 600 000 |
| **Total** | **2 730 000** | **2 730 000** |

**b) ARVÉSIA (1 pt)**

Évalué à la valeur comptable, l'apport fait naître sur TINTEVAL une créance égale à l'actif net comptable : ARVÉSIA ne constate aucun résultat d'apport.

**S3 — Transmission de l'actif et du passif (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – TINTEVAL (apport) | 1 600 000 | |
| 28131 Amortissements des bâtiments | 300 000 | |
| 28154 Amortissements des matériels industriels | 240 000 | |
| 28182 Amortissements du matériel de transport | 140 000 | |
| 164 Emprunts auprès des établissements de crédit | 180 000 | |
| 401 Fournisseurs | 140 000 | |
| 431 Sécurité sociale | 70 000 | |
| 44551 TVA à décaisser | 60 000 | |
| 2115 Terrains bâtis | | 90 000 |
| 2131 Bâtiments | | 750 000 |
| 2154 Matériels industriels | | 460 000 |
| 2182 Matériel de transport | | 240 000 |
| 37 Stocks de marchandises | | 230 000 |
| 411 Clients | | 560 000 |
| 512 Banques | | 400 000 |
| **Total** | **2 730 000** | **2 730 000** |

**S4 — Droits des associés (0,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 500 000 | |
| 1061 Réserve légale | 50 000 | |
| 1068 Autres réserves | 1 000 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 31/03/2027) | 50 000 | |
| 456 Associés – Opérations sur le capital (TINTEVAL, 70 %) | | 1 120 000 |
| 456 Associés – Opérations sur le capital (M. CHALAMONT, 15 %) | | 240 000 |
| 456 Associés – Opérations sur le capital (Mme BRUSSET, 15 %) | | 240 000 |

**S5 — Règlement des droits (0,25 pt).** Les fondateurs reçoivent de TINTEVAL 875 actions et 8 250 € chacun ; TINTEVAL, qui renonce à ses propres actions, voit son droit d'associée s'éteindre contre sa dette d'apport.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (TINTEVAL) | 1 120 000 | |
| 456 Associés – Opérations sur le capital (M. CHALAMONT) | 240 000 | |
| 456 Associés – Opérations sur le capital (Mme BRUSSET) | 240 000 | |
| 467 Divers comptes débiteurs et produits à recevoir – TINTEVAL (apport) | | 1 600 000 |

Après S3 à S5, aucun compte d'ARVÉSIA ne présente de solde.

---

### 2.9 Mali dans les écritures et suivi en 2027 (2,5 pts)

**a) S6 — Annulation des actions ARVÉSIA et mali, 1er avril 2027 (1 pt).** Part non rémunérée imputée sur 4561 et titres sortis (0,5 pt) ; mali par catégorie d'actif (0,5 pt).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (70 % × 1 600 000) | 1 120 000 | |
| 2187 Mali de fusion sur actifs corporels (terrain) | 84 000 | |
| 2187 Mali de fusion sur actifs corporels (bâtiment) | 126 000 | |
| 4781 Mali de fusion sur actif circulant (stocks de marchandises) | 21 000 | |
| 2081 Mali de fusion sur actifs incorporels (fonds commercial) | 259 000 | |
| 261 Titres de participation (3 500 actions ARVÉSIA) | | 1 610 000 |
| **Total** | **1 610 000** | **1 610 000** |

Le compte 4561, débité de 480 000 € (S1) et de 1 120 000 € (S6) et crédité de 1 600 000 € (S2), est soldé.

**b) Suivi au 31 décembre 2027 (1,5 pt).** Le mali suit l'actif auquel il est affecté [V art. 745-7 et 745-10, F01 § 5.5 ; annexe 2.6].

**S7 — Stocks vendus (0,5 pt).** Les stocks reçus ont tous été vendus en 2027 : la quote-part de mali qui leur est affectée sort avec eux, en charge.

| Compte | Débit | Crédit |
|---|---:|---:|
| 6037 Variation des stocks de marchandises (mali des stocks vendus) | 21 000 | |
| 4781 Mali de fusion sur actif circulant | | 21 000 |

**S8 — Amortissement du mali affecté au bâtiment (0,5 pt).** Même rythme que le bâtiment : 126 000 / 15 ans × 9 / 12 = **6 300 €** (avril à décembre 2027).

| Compte | Débit | Crédit |
|---|---:|---:|
| 6811 Dotations aux amortissements sur immobilisations incorporelles et corporelles | 6 300 | |
| 28187 Amortissement du mali de fusion sur actifs corporels | | 6 300 |

*Autres actifs (0,5 pt).* Le terrain n'est pas amortissable : le mali de 84 000 € qui lui est affecté ne s'amortit pas non plus. Le fonds commercial est présumé avoir une durée d'utilisation non limitée, ce que TINTEVAL retient (annexe 2.7) : le mali de 259 000 € n'est pas amorti [V PCG art. 214-3, F01 § 5.5]. Aucune dépréciation : la valeur actuelle du terrain, du bâtiment et du fonds commercial couvre leur valeur nette comptable augmentée du mali [V art. 745-8, F01 § 5.5]. Ces 21 000 € et 6 300 € sont réintégrés au résultat fiscal (voir 2.2). L'annexe des comptes de 2027 détaille le mali par actif et son suivi [V art. 838-14, F01 § 5.5].

---

### 2.10 Écritures complémentaires chez TINTEVAL (2 pts)

- *Honoraires (1 pt : justification 0,5, écriture 0,5).* Le PCG permet d'inscrire les frais de fusion en frais d'établissement, de les imputer sur la prime de fusion ou, si elle est insuffisante, de les passer en charges [V PCG art. 212-9, F01 § 7]. TINTEVAL impute (annexe 2.7). L'opération donnant lieu à émission d'actions, l'imputation se fait **nette de l'économie d'impôt** [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7] : 27 000 × 75 % = **20 250 €** sur la prime, 6 750 € en diminution de l'IS dû, les 27 000 € étant déduits extra-comptablement. La prime (288 500 €) suffit ; elle est ramenée à **268 250 €**.

**S9 — Honoraires imputés sur la prime**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (27 000 × 75 %) | 20 250 | |
| 444 État – Impôts sur les bénéfices (27 000 × 25 %) | 6 750 | |
| 512 Banques | | 27 000 |

- *Créance d'ARVÉSIA sur TINTEVAL (1 pt : justification 0,5, écriture 0,5).* TINTEVAL a reçu, dans les clients d'ARVÉSIA (S2), une créance de 45 000 € sur elle-même, alors que ses fournisseurs comprennent la dette correspondante. La réunion des qualités de créancier et de débiteur éteint l'obligation par **confusion** [V C. civ. art. 1349, F01 § 8] : les deux comptes se compensent, sans effet sur le résultat.

**S10 — Créance et dette réciproques éteintes**

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de TINTEVAL envers ARVÉSIA) | 45 000 | |
| 411 Clients (créance d'ARVÉSIA sur TINTEVAL, reçue en S2) | | 45 000 |

Aucune autre écriture complémentaire : ARVÉSIA n'a ni provision réglementée ni subvention d'investissement à reconstituer (annexe 2.3).

---

### 2.11 Note de synthèse pour M. TINTEVAL (2 pts)

**Capitaux propres et bilan au 1er avril 2027 (1 pt)**

| Poste | 31/03/2027 | Effet de l'opération | 01/04/2027 |
|---|---:|---:|---:|
| Capital (21 750 actions de 100 € au lieu de 20 000) | 2 000 000 | + 175 000 | 2 175 000 |
| Primes de fusion | 0 | + 288 500 – 20 250 | 268 250 |
| Réserve légale | 200 000 | | 200 000 |
| Autres réserves | 2 640 000 | | 2 640 000 |
| Résultat du 01/01 au 31/03/2027 | 130 000 | | 130 000 |
| **Capitaux propres** | **4 970 000** | **+ 443 250** | **5 413 250** |

Rapprochement : 480 000 (part rémunérée) – 16 500 (soulte) – 20 250 (honoraires nets d'impôt) = 443 250 €. Barème : tableau (0,5), rapprochement (0,25), bilan (0,25).

Principaux changements du bilan : les titres ARVÉSIA (1 610 000 €) disparaissent au profit des biens d'ARVÉSIA (860 000 € d'immobilisations corporelles nettes, 230 000 € de stocks, 515 000 € de créances après extinction de la créance réciproque, 400 000 € de trésorerie) et d'un mali de 490 000 € à l'actif (210 000 € sur le terrain et le bâtiment, 259 000 € sur le fonds commercial, 21 000 € sur les stocks) ; les emprunts passent de 1 400 000 € à 1 580 000 € ; la trésorerie atteint 776 500 € après soulte et honoraires.

**Résultat de 2027 (0,5 pt).** Les honoraires ne touchent pas le résultat (imputés sur la prime). Le mali diminue le résultat de 21 000 € (stocks vendus) et de 6 300 € (amortissement), soit **27 300 €**, sans économie d'impôt puisque ces charges sont réintégrées. Le terrain et le fonds commercial ne coûtent rien tant que leur valeur se maintient. Le résultat de 2027 comprend en revanche l'activité du pôle campanaire depuis le 1er avril, l'amortissement du bâtiment se poursuivant sur le plan d'ARVÉSIA.

**Répartition du capital et comparaison (0,5 pt).**
- Famille TINTEVAL : 20 000 / 21 750 = **91,95 %** ; M. CHALAMONT et Mme BRUSSET : 875 actions chacun, 4,02 % chacun, **8,05 %** ensemble. La famille garde le contrôle ; la valeur de son action reste de 450 €.
- Rachat suivi de la dissolution : la famille garderait 100 % de TINTEVAL, mais la société décaisserait 804 000 €, dont au moins 384 000 € empruntés, contre 16 500 € de soulte dans la fusion. Le mali serait plus élevé : 1 610 000 + 804 000 – 1 600 000 = 814 000 €, encore couvert par les plus-values latentes (1 080 000 €). La fusion préserve la trésorerie et associe les fondateurs au pôle campanaire, au prix d'une dilution de 8,05 %.

---

### Réponses tolérées
- **2.1** : mention de la fusion simplifiée, ouverte après le rachat des 30 % : acceptée, le rachat préalable restant la condition.
- **2.2** : sort fiscal du mali décrit sans chiffrer la réintégration de 2027.
- **2.3** : sens de l'opération non étudié, si le candidat énonce que la valeur comptable s'applique sous contrôle commun dans les deux sens.
- **2.4** : parité exacte donnée en décimal (1,1911), si la parité retenue et les 1 750 actions sont exactes ; équité vérifiée par action (450 € avant et après) sans le calcul global.
- **2.6** : prime de 305 000 € avant soulte, si la soulte est ensuite prélevée sur la prime de façon cohérente.
- **2.7 a** : quote-part calculée à partir de l'écart global (70 % × (2 680 000 – 1 600 000) = 756 000 €), avec la justification du recoupement ; stocks retenus nets d'impôt **et** impôt latent de 55 000 € déduit en plus (70 % × 1 070 000 = 749 000 €) : item « quote-part » accordé pour 0,25 sur 0,75, conclusion accordée (749 000 ≥ 490 000).
- **2.8 et 2.9** : S1 et S6 réunies (4561 débité de 1 600 000 €) ; terrain en 2111 ; S4 et S5 réunies ; autres comptes de tiers cohérents chez ARVÉSIA ; S3 présentée par rubriques regroupées (amortissements, dettes, actifs), si les totaux sont justes.
- **2.9 b** : mali des stocks inscrit dans un autre compte de charges d'exploitation, avec la justification ; amortissement du mali sur 15 ans sans prorata : item accordé pour moitié.
- **2.10** : honoraires en deux temps (1042 / 512 pour 27 000 €, puis 444 / 1042 pour 6 750 €), ou passage par 6226 Honoraires avant transfert sur la prime.
- **2.11** : toute présentation exacte et cohérente.

### Erreurs fréquentes (rapports du jury)
- `JUR-R02` Mali mal analysé : mali technique limité aux actifs identifiés, sans le fonds commercial (70 % × (330 000 – 105 000) = 157 500 €, d'où un faux vrai mali de 332 500 €) ; impôt latent du bâtiment déduit de sa part dans l'affectation (94 500 € au lieu de 126 000 €) ; plus-value des stocks retenue brute pour l'affectation (28 000 € et 252 000 € au fonds commercial), malgré la règle de l'annexe 2.6 ; plus-values affectées pour 100 % (terrain 120 000, bâtiment 180 000, stocks 30 000, d'où 160 000 au fonds commercial) au lieu de la quote-part de 70 % ; affectation au prorata alors que le mali dépasse les plus-values identifiées.
- `JUR-R04` Suivi du mali mal traité alors que l'annexe donnait la règle : mali du fonds commercial ou du terrain amorti ; amortissement du mali du bâtiment sur 12 mois ; mali des stocks laissé à l'actif.
- `JUR-R01` Prime fausse : calculée sur la valeur réelle des actions échangées (804 000 – 175 000 – 16 500 = 612 500 €), sur l'actif net entier (1 600 000 – 175 000 – 16 500 = 1 408 500 €) ou sans déduire la soulte (305 000 €).
- `JUR-R05` Adaptation insuffisante : 5 833 actions émises comme si les 5 000 actions ARVÉSIA étaient toutes échangées ; dissolution sans liquidation jugée possible avec 70 % ; plafond de la soulte calculé sur le nominal des actions ARVÉSIA (10 % × 1 500 × 100 = 15 000 €, d'où un faux dépassement).
- `JUR-F04` S2, S3 et S6 non vérifiées (égalité des débits et des crédits).
- Propres au cas : valeur réelle adoptée parce que l'expert a évalué les actifs ; mali porté en charge financière ou déduit fiscalement ; créance et dette de 45 000 € maintenues chez TINTEVAL.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1, L. 236-3 I et II 1° ; C. civ. art. 1844-5 ; PCG art. 710-1, 710-2, 720-1, 740-1 | Définition et effets de la fusion, renonciation, dissolution réservée à l'associé unique, champ du titre VII, parité indépendante de l'évaluation des apports | [V] p. 81-82 | F01 § 1 et § 5.1 ; F02 § 1 |
| PCG art. 741-1, 741-2, 743-1, 743-3, 744-2, 744-3 ; BOI-IS-FUS-10-20-40-20 § 170-180 | Contrôle commun, valeur comptable, exception de l'actif net insuffisant, reprise des valeurs brutes et des amortissements | [V] p. 82-86 | F01 § 2 et § 3.2 |
| C. com. L. 236-1, al. 3 ; corrigé du sujet zéro | Soulte limitée à 10 % du nominal des actions attribuées ; égalité des valeurs échangées | [V] ; p. imprimée 214 | F01 § 4 |
| PCG art. 745-3, 745-4 et IR 3 | Mali, mali technique net des passifs non comptabilisés, plus-values des actifs revendus à brève échéance nettes d'impôt, vrai mali | [V] p. 86-87 ; recueil p. 398-399, relus le 20/12/2026 | F01 § 5.3 |
| PCG art. 745-5 et IR 3, 745-6 | Affectation aux actifs identifiés puis au fonds commercial ; plus-values nettes d'impôt pour l'affectation seulement en cas de cession à brève échéance ; comptes 2081, 2187, 4781 | [V] p. 87 ; recueil p. 399, relus le 20/12/2026 | F01 § 5.4 |
| PCG art. 745-7, 745-8, 745-10, 214-3, 838-14 | Suivi du mali : amortissement, sortie avec l'actif, dépréciation, fonds commercial à durée non limitée, annexe | [V] p. 22-23, 87, 125 | F01 § 5.5 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais imputés sur la prime de fusion, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| C. civ. art. 1349 | Extinction par confusion des créances réciproques | [V] | F01 § 8 |
| CGI art. 210 C-1, 210-0 A (I 1° a, I 3°, III), 210 A-1 et 210 A-3 | Conditions du régime de faveur, soulte, plus-values non imposées, valeurs fiscales conservées, mali technique non déductible | [V] | F02 § 1, § 2 et § 4 |
| BOI-IS-FUS-10-50-20 § 130 et 150 | Amortissement, dépréciation et sortie du mali réintégrés, y compris avec les stocks vendus | [V] | F02 § 2 ter |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Obligation de désigner un commissaire aux comptes ; durée du mandat ; fin de l'obligation | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Professionnels habilités à certifier les informations en matière de durabilité ; H2A ; vérification confiée à un bureau d'études | `3.1.a` Cadres d'exercice professionnel | 2 |
| 3.3 Reconstitution des achats et passation des écritures demandées au cabinet ; autorévision | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative à la sélection des éléments à contrôler ; sondage | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile envers une commune associée | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif de la certification ; assurance raisonnable ; limites | `3.2.a` Notion d'audit | 2 |
| 3.7 Moyens d'investigation ; refus du directeur général | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Achats et fournisseurs : risques, assertions, composantes du risque d'audit | `3.2.c` Approche par les risques | 2 |
| 3.9 Programme de travail ; confirmations ; dettes non comptabilisées ; écriture | `3.2.d` Démarche d'audit | 2 |
| 3.10 Impossibilité de certifier ; rapport | `3.2.e` Portée des opinions | 2,5 |
| 3.11 ISSB et EFRAG ; réponse à la société gestionnaire de réseaux de chaleur | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Caractéristiques qualitatives ; indicateur redéfini | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objet de la vérification volontaire ; assurance limitée ; certification légale | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur la part des salariés en CDI ; recalculs | `3.4.b` Démarche | 2 |
| 3.15 Avis de conformité assorti d'une observation | `3.4.c` Portée des avis | 2,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 La désignation du commissaire aux comptes de FAGONELLE (1,5 pt)

**Pourquoi en 2025 (0,5 pt)** : par hypothèse, FAGONELLE suit les règles des SAS. Une SAS est **tenue** de désigner au moins un commissaire aux comptes si elle dépasse, **à la clôture d'un exercice**, deux des trois seuils : 5 000 000 € de total du bilan, 10 000 000 € de chiffre d'affaires hors taxes, 50 salariés en moyenne [V L. 227-9-1 al. 2 ; D. 227-1 ; D. 221-5]. À la clôture de 2024, FAGONELLE les dépasse **tous les trois** (5 600 000 €, 10 400 000 €, 54 salariés), alors que deux suffisaient : la désignation est devenue obligatoire et a été faite en 2025 par décision collective des associés, compétente pour nommer le commissaire aux comptes [V L. 227-9 al. 2], pour les comptes de 2025.

**Pour combien de temps (0,5 pt)** : pour **six exercices** (2025 à 2030) ; les fonctions expirent après la décision qui statue sur les comptes de 2030 [V L. 821-44 al. 1]. La faculté de limiter le mandat à trois exercices n'est ouverte qu'à une désignation volontaire ou fondée sur les règles des petits groupes, pas à une désignation imposée par les seuils [V L. 821-46].

**L'obligation cessera-t-elle si l'activité baisse ? (0,5 pt)** : **non, pas avant le terme**. Le mandat en cours va jusqu'à son terme : une baisse d'activité n'est ni une faute ni un empêchement, seuls cas de relèvement par décision de justice [V L. 821-50]. À l'expiration du mandat, FAGONELLE ne sera plus tenue de désigner un commissaire aux comptes si elle n'a pas dépassé deux des trois seuils **pendant les deux exercices précédant l'expiration**, soit 2029 et 2030 [V D. 227-1 al. 3 ; D. 221-5 al. 2]. « Dès l'an prochain » est donc exclu ; en 2026, elle dépasse encore les trois seuils (6 200 000 €, 11 800 000 €, 58 salariés). Elle pourra toujours, ensuite, en désigner un volontairement [V L. 227-9-1 al. 1].

**Réponses tolérées**
- Le constat que deux seuils suffisent, sans relever que les trois sont dépassés : points complets.
- L'absence de mention de la décision collective des associés : points complets.

**Erreurs fréquentes**
- Appliquer d'anciens seuils ou des seuils exprimés en effectif au 31 décembre (`JUR-A01`).
- Admettre une fin anticipée du mandat par décision des associés parce que les seuils ne sont plus dépassés (`JUR-A01`).
- Discuter le régime propre aux sociétés coopératives, écarté par l'énoncé (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 227-9, L. 227-9-1, D. 227-1, D. 221-5 | Seuils de désignation d'une SAS ; organe ; fin de l'obligation | [V] (relus le 20/12/2026) ; application à une SCIC : hypothèse de l'énoncé | F09 § 3.3, § 21, § 28, § 31, § 42 |
| C. com. L. 821-44, L. 821-46, L. 821-50 | Six exercices ; pas de mandat de trois exercices ; relèvement | [V] | F09 § 3.5, § 3.7, § 31 |

### 3.2 Les professionnels habilités à certifier les informations en matière de durabilité (2 pts)

**Qui peut certifier lorsque la loi l'impose (0,75 pt)**
- Un **commissaire aux comptes** inscrit sur la liste spéciale des commissaires aux comptes habilités à certifier les informations en matière de durabilité, ou un **organisme tiers indépendant** inscrit sur la liste prévue à cet effet [V L. 232-6-3 III ; L. 821-13 II ; L. 822-1 I].
- Conditions : pour le commissaire aux comptes, être inscrit sur la liste des commissaires aux comptes, avoir accompli un stage d'au moins **huit mois** auprès d'un professionnel habilité et réussi une **épreuve** sur la certification des informations en matière de durabilité [V L. 821-18 I] ; l'organisme tiers indépendant est une personne morale **accréditée** par le comité français d'accréditation ; ses auditeurs des informations en matière de durabilité, personnes physiques inscrites, remplissent des conditions d'honorabilité, de diplôme (master), de stage d'au moins huit mois et d'épreuve [V L. 822-3, L. 822-4].

**Rôle de la H2A (0,5 pt)** : la Haute Autorité de l'audit **inscrit** ces professionnels sur les listes, adopte les normes, définit le cadre des **contrôles** périodiques de leur activité, mène les enquêtes et prononce les **sanctions** [V L. 820-1 I]. Ils appliquent le **code de déontologie** des commissaires aux comptes (indépendance, absence d'autorévision) [V L. 822-7 ; code de déontologie art. 1er, art. 5 IV].

**Appréciation de la proposition (0,75 pt)**
- La règle légale ne vise que la certification **imposée par la loi** ; FAGONELLE publie volontairement et la vérification résulte d'une **convention** : rien n'interdisait, en droit, de la confier au bureau d'études [S, F09 § 32].
- Mais ce bureau ne peut pas se présenter comme organisme tiers indépendant ou auditeur des informations en matière de durabilité, faire usage de ces dénominations sans être inscrit étant un délit [V L. 822-41 1°] ; il n'est soumis ni au code de déontologie, ni à la H2A, ni à ses contrôles.
- Surtout, la convention exige un **tiers indépendant** : le bureau établit les plans de gestion de 31 propriétaires associés, qui sont des fournisseurs de FAGONELLE, et a conseillé FAGONELLE sur ses approvisionnements ; il se prononcerait sur des informations liées à ses propres conseils. Un tiers objectif douterait de son indépendance, et la Région pourrait refuser son rapport [S].
- Sa compétence, forestière, ne couvre pas l'ensemble de l'état (informations sociales, de gouvernance, processus d'évaluation de la double matérialité).
- **Conclusion** : la proposition n'est pas interdite, mais elle expose FAGONELLE à ne pas remplir la convention ; le choix d'un commissaire aux comptes inscrit sur la liste de la durabilité est plus sûr, l'argument du prix étant secondaire [S].

**Réponses tolérées**
- Une conclusion qui admet le bureau d'études si la convention ne précise rien, à condition de relever l'absence de statut et le doute sur son indépendance : points complets.

**Erreurs fréquentes**
- Affirmer que la loi réserve toute vérification, même volontaire, aux professionnels inscrits (`JUR-A01`).
- Développer les formalités d'inscription ou la composition de la H2A (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 232-6-3 III, L. 821-13, L. 821-18, L. 822-1, L. 822-3, L. 822-4, L. 822-7, L. 822-41, L. 820-1 | Professionnels habilités ; conditions ; H2A ; usage du titre | [V] (L. 232-6-3, L. 821-13 et L. 822-41 relus le 20/12/2026) ; application à une vérification volontaire : [S] | F09 § 4.1, § 28, § 32, § 42 |

### 3.3 La reconstitution des achats demandée au cabinet (1,5 pt)

**Analyse (0,75 pt)**
- Reconstituer les achats de mars à août et **passer les écritures détaillées** dans la comptabilité de FAGONELLE, c'est **établir** une partie de ses comptes : une prestation au sens du Code de commerce [V L. 821-2 IV].
- Le cabinet devrait ensuite certifier les comptes de 2026, dont ces achats représentent 3 300 000 € (47,8 % des achats de bois et de transport, 30,00 fois le seuil de signification) : il se prononcerait sur des éléments résultant de **sa propre prestation**. C'est le **risque d'autorévision**, que l'indépendance du commissaire aux comptes doit exclure ; le texte vise aussi les prestations fournies par la société à laquelle il appartient [V code de déontologie art. 5 II ; art. 19 I 2°].
- FAGONELLE n'est pas une entité d'intérêt public : le commissaire aux comptes ne peut accepter ou poursuivre la certification lorsqu'il existe un risque d'autorévision et que des mesures de sauvegarde appropriées **ne peuvent être mises en œuvre** [V L. 821-28 IV]. Ici, aucune sauvegarde ne suffit : la reconstitution porterait sur le principal risque de l'audit, et confier le travail à une autre équipe du cabinet ne supprime pas l'autorévision, puisque c'est la société elle-même qui fournirait la prestation [S].
- Les arguments du directeur général sont inopérants : la connaissance des fournisseurs a été acquise pour l'audit, et une prestation qui « facilite l'audit » est justement celle que l'auditeur ne peut pas contrôler avec un regard indépendant.

**Suite à donner (0,5 pt)** : **refus**, par écrit, motivé. FAGONELLE doit reconstituer elle-même ses achats (comptables, responsable des achats, éditeur du logiciel) ou faire appel à un autre professionnel, qui ne soit pas son commissaire aux comptes ; le cabinet contrôlera ensuite cette reconstitution comme un élément probant, avec esprit critique [S]. Il documente l'analyse et la réponse [V A. 821-55 § 41-43] et en informe la présidente.

**S'il acceptait (0,25 pt)** : son indépendance serait compromise sans sauvegarde possible : il devrait **mettre fin** à sa mission de certification [V code de déontologie art. 5 III ; L. 821-28 IV] et s'exposerait à des **sanctions professionnelles prononcées par la H2A**, pour manquement aux conditions légales d'exercice [V L. 821-70 I, L. 821-71].

**Réponses tolérées**
- Une analyse en termes d'impartialité et d'apparence d'indépendance, aboutissant au refus : points complets si l'autorévision est nommée.

**Erreurs fréquentes**
- Admettre la prestation au motif que le cabinet est aussi une société d'expertise comptable (`JUR-A03`).
- Proposer une simple séparation des équipes comme sauvegarde suffisante (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 5, 19 ; C. com. L. 821-2, L. 821-28 IV ; A. 821-55 § 41-43 | Autorévision ; prestation ; interdiction hors EIP ; documentation | [V] (art. 5 et 19 et L. 821-28 relus le 20/12/2026) ; application : [S] | F10 § 3, § 12, § 17, § 21, § 35 |
| C. com. L. 821-70, L. 821-71 | Faute et sanctions professionnelles | [V] | F09 § 7.2 |

### 3.4 La norme relative à la sélection des éléments à contrôler (1,5 pt)

**Norme (0,25 pt)** : la NEP relative à la **sélection des éléments à contrôler** (annexe 3.3). Elle s'applique aux tests de détail sur les achats aux propriétaires forestiers ; la **population** est l'ensemble des 1 870 factures établies pour le compte des 340 propriétaires (2 760 000 €) sur lesquelles le cabinet veut conclure (§ 03).

**Sélection proposée (0,75 pt)**
- **Tous les éléments** : méthode réservée à une petite population (§ 05) ; inadaptée aux 340 propriétaires.
- **Éléments spécifiques** (§ 06) :
  - couverture en valeur : les **14 propriétaires** dont les achats atteignent 40 000 € (montant fixé au regard du seuil de signification, dont il représente 36,4 %) totalisent **1 050 000 €**, soit **38,0 %** de la population ;
  - éléments **inhabituels par leur nature** : les **trois administrateurs** qui arrêtent le barème des prix qu'ils perçoivent (236 000 €), les propriétaires créés dans l'exercice, la personne qui crée les fiches validant aussi les factures ; contrôle des prix appliqués au regard du barème et des pesées.
- **Sondage** sur le reste de la population (§ 07) : chaque facture des propriétaires de moins de 40 000 € a une chance d'être tirée ; technique statistique ou non.
- **Limite** : les factures de mars à août (1 320 000 €) n'ont plus de pesées ni de détail : aucune méthode de sélection ne permet de les contrôler ; il faudra en tirer les conséquences (question 3.10) [S].

**Conséquences du sondage (0,5 pt)**
- Anomalies : 3 400 € sur 68 000 € contrôlés, soit **5,0 %** ; **nature** : une pesée facturée deux fois, donc des achats surévalués (réalité, mesure) ; **cause** : la ressaisie manuelle des tickets, sans contrôle des doublons, depuis le 14/09/2026 (§ 09).
- La cause n'est pas un événement isolé : elle touche toutes les factures depuis le 14/09/2026. Le cabinet tire une conclusion sur **toute la population** sondée (§ 09) : à titre indicatif, 5,0 % × 410 000 = **20 500 €** (0,19 fois le seuil), à cumuler avec les autres anomalies (NEP anomalies).
- Il réévalue le risque lié au contrôle (§ 08) et étend ses travaux : rapprochement par la direction de tous les tickets du pont-bascule de septembre à décembre avec les factures, y compris pour les 14 propriétaires contrôlés en détail, et correction des doublons [S].

**Réponses tolérées**
- Un autre montant de sélection justifié par le seuil, ou la sélection de tous les propriétaires associés comme éléments inhabituels : points complets.
- Une projection rapportée aux factures de septembre à décembre de tous les propriétaires (5,0 % × 1 060 000 = 53 000 €) avec la même conclusion : points complets.

**Erreurs fréquentes**
- Réciter la norme sans l'appliquer aux propriétaires, ou traiter l'erreur du sondage comme une anomalie isolée (`JUR-A06`).
- Sélectionner des factures de la période dont les données sont perdues sans relever qu'elles ne peuvent pas être contrôlées (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP sélection (A. 821-78) § 01-09 | Population ; méthodes ; éléments spécifiques ; sondages ; nature et cause des anomalies ; extension | [V] (texte relu le 20/12/2026, coquille du § 08 corrigée dans l'extrait) ; montant de sélection et projection : [S] | F11 § 21, § 46 |

### 3.5 La responsabilité civile envers la commune (1,5 pt)

**Conditions (0,75 pt)**
- Les commissaires aux comptes sont responsables, **envers l'entité et envers les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de leur profession [V L. 821-37 al. 1]. Leur responsabilité ne peut être engagée à raison des informations ou divulgations faites en exécution de leur mission [V L. 821-37 al. 2].
- La commune, associée mais sans lien contractuel avec le cabinet, agirait comme un tiers ; elle devrait prouver une **faute**, un **préjudice** et un **lien de causalité** [S, droit commun].
- La mission est une **obligation de moyens** : le commissaire aux comptes applique les normes et exprime une opinion avec une assurance raisonnable ; il n'est pas garant d'un résultat [S, F09 § 7.1].

**Réponse au maire (0,75 pt)**
- **Pas de faute** : émettre l'opinion qu'imposent les éléments collectés (question 3.10) est l'exécution même de la mission. Certifier pour préserver une aide serait au contraire une faute, et pourrait relever du délit consistant à donner ou confirmer des **informations mensongères** sur la situation de la société [V L. 821-9], mentionné ici seulement pour le distinguer de la responsabilité civile.
- **Préjudice et causalité** : la perte de l'aide (85 000 €) résulte des conditions fixées par la convention de la Région et, à l'origine, des **carences de FAGONELLE** (données perdues, refus du directeur général), non d'un fait du cabinet : le lien de causalité fait défaut.
- **Attitude** : la menace est une pression sur l'opinion ; le cabinet n'en tient aucun compte (impartialité), la documente et répond par écrit sans dévoiler le contenu de ses travaux, les associés étant informés par le rapport [V code de déontologie art. 4 ; L. 821-35 ; S].

**Réponses tolérées**
- La responsabilité professionnelle évoquée pour souligner qu'une certification de complaisance exposerait aussi à des sanctions professionnelles prononcées par la H2A : points complets.

**Erreurs fréquentes**
- Admettre une responsabilité du seul fait que le préjudice existe (`JUR-A01`).
- Développer la procédure ou la prescription au lieu d'appliquer les conditions (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-9 ; code de déontologie art. 4 | Responsabilité envers les tiers ; informations mensongères ; impartialité | [V] (L. 821-37 relu le 20/12/2026) ; conditions de droit commun et application : [S] | F09 § 7.1, § 7.3, § 32, § 42 ; F10 § 12 |

### 3.6 L'objectif de la certification (2 pts)

**Objectif (0,75 pt)** : le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels de FAGONELLE sont **réguliers et sincères** et donnent une **image fidèle** du résultat de l'exercice, de la situation financière et du patrimoine [V L. 821-53 al. 1]. Il exprime une opinion sur les comptes **pris dans leur ensemble**, avec une **assurance raisonnable**, élevée mais non absolue, qu'ils ne comportent pas d'anomalies significatives, appréciées au seuil de signification (110 000 €) [V NEP principes § 08].

**Limites (0,5 pt)** : mission permanente, **à l'exclusion de toute immixtion dans la gestion** [V L. 821-54 I] ; la certification ne consiste pas à **garantir la viabilité ou la qualité de la gestion** [V L. 821-55]. Ses limites tiennent aux sondages et au caractère plus souvent présomptif que certain des éléments probants [V NEP principes § 09].

**Réponse à Mme BOUVERAT (0,75 pt)**
- « **Bien gérée** » : juger de la gestion relève du conseil d'administration et des associés, parmi lesquels la communauté de communes, qui reçoivent les comptes et le rapport ; le commissaire aux comptes ne se prononce pas sur l'opportunité des décisions.
- « **Utilise bien l'argent public** » : la certification vérifie que les aides sont **correctement comptabilisées** (montant, rattachement à l'exercice, classement, information de l'annexe), pas qu'elles ont été employées conformément à leur objet. Ce contrôle relève des **financeurs**, selon leurs conventions, ou d'une **mission distincte** confiée par lettre de mission (prestation, par exemple une attestation sur un compte rendu d'emploi) [V L. 821-2 IV ; R. 821-195 ; S].
- « **C'est pour cela que nous vous payons** » : les honoraires sont à la charge de FAGONELLE [V L. 821-66 I] ; le commissaire aux comptes exerce une mission d'intérêt général au profit de tous les utilisateurs des comptes, pas pour le compte d'un financeur [V code de déontologie art. 1er ; S].

**Réponses tolérées**
- La mention de la responsabilité de la direction dans l'établissement des comptes : bonifiée dans la limite des points de la question.

**Erreurs fréquentes**
- Présenter la certification comme une garantie ou un contrôle de gestion (`JUR-A01`).
- Développer le régime des aides publiques ou de la révision coopérative, écartés par l'énoncé (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55, L. 821-66 ; NEP principes § 08-09 | Objectif ; assurance raisonnable ; non-immixtion ; absence de garantie ; honoraires | [V] (relus le 20/12/2026) ; application : [S] | F09 § 6 ; F11 § 1.1, § 1.2, § 2 |
| C. com. L. 821-2 IV, R. 821-195 ; code de déontologie art. 1er | Prestation et lettre de mission ; mission d'intérêt général | [V] | F10 § 2.1, § 5 |

### 3.7 Les moyens d'investigation et le refus du directeur général (1,5 pt)

**Moyens (0,75 pt)**
- **À toute époque**, le commissaire aux comptes opère **toutes vérifications** et tous contrôles qu'il juge opportuns et se fait communiquer **sur place toutes les pièces** qu'il estime utiles, notamment contrats, livres, documents comptables et registres des procès-verbaux [V L. 821-60 al. 1] ; les documents sous **forme électronique** en font partie [V NEP éléments probants § 10].
- Il peut **interroger les personnes** de l'entité : la demande d'information auprès de personnes internes est une technique de contrôle [V NEP éléments probants § 10] ; il peut se faire assister d'experts, par exemple un informaticien [V L. 821-60 al. 2].
- Il peut recueillir des informations auprès des **tiers** qui ont accompli des opérations pour le compte de l'entité, mais pas obtenir les pièces qu'ils détiennent sans décision de justice [V L. 821-61 al. 2].

**Appréciation (0,5 pt)**
- Les échanges avec l'éditeur et les sauvegardes partielles sont des **pièces utiles** : elles expliquent la perte et pourraient permettre de reconstituer une partie des achats. Le litige avec l'éditeur ne les soustrait pas au droit de communication.
- Interdire à la responsable des achats de répondre prive le cabinet de la personne qui crée les fiches des propriétaires, saisit les pesées et valide les factures.
- Ces décisions font **obstacle** aux vérifications : le fait, pour un dirigeant, de faire obstacle aux vérifications ou de refuser la communication des pièces utiles est un délit (cinq ans d'emprisonnement, 75 000 € d'amende) [V L. 821-6 3°], dont la procédure n'est pas à traiter. Le texte vise aussi les personnes au service de l'entité ; la situation de Mme MARCELLIN, qui exécute un ordre du directeur général, n'est pas à analyser ici.

**Réaction du cabinet (0,25 pt)** : demande écrite au directeur général et à la présidente, rappelant les droits du cabinet ; information du conseil d'administration [S] ; documentation au dossier ; autres procédures si possible ; à défaut, **limitation** des travaux, dont le cabinet tient compte dans son opinion (question 3.10), après en avoir communiqué les motifs à la présidente et au directeur général [V NEP rapport § 06].

**Réponses tolérées**
- L'éditeur présenté comme un tiers auprès duquel le cabinet peut recueillir des informations, sans obtenir ses pièces sans décision de justice : points complets.

**Erreurs fréquentes**
- Admettre que les documents d'un litige avec un tiers peuvent être refusés au commissaire aux comptes (`JUR-A01`).
- Détailler la procédure pénale (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61, L. 821-6 3° ; NEP éléments probants § 10 ; NEP rapport § 06 | Vérifications à toute époque ; pièces ; personnes de l'entité ; tiers ; obstacle ; communication des motifs | [V] (L. 821-6, L. 821-60 et L. 821-61 relus le 20/12/2026) ; application : [S] | F09 § 5 ; F11 § 2, § 13.3, § 31, § 46 |

### 3.8 Achats et fournisseurs : risques et assertions (2 pts)

**a. Risques d'anomalies significatives et assertions (1,25 pt ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Achats de mars à août non justifiés (3 300 000 €) | Perte des pesées, des bons de réception et du détail des factures ; écritures récapitulatives | Réalité, mesure, exhaustivité des achats |
| Factures établies pour des propriétaires fictifs, ou pour des quantités ou des prix surévalués | Une seule personne crée les fiches, saisit les pesées et valide ; administrateurs qui arrêtent le barème et vendent leur bois | Réalité, mesure des achats |
| Pesées facturées deux fois | Ressaisie manuelle depuis le 14/09/2026, sans contrôle des doublons | Réalité, mesure |
| Factures de fin d'exercice comptabilisées en 2027 | Aucun rapprochement avec les réceptions ni recensement des factures non parvenues | Séparation des exercices ; exhaustivité des achats et des dettes fournisseurs |
| Coût des stocks faussé | Coût moyen d'achat par tonne calculé sur des achats non justifiés | Évaluation des stocks |
| Dettes fournisseurs mal évaluées | Écarts avec les fournisseurs non expliqués | Exhaustivité, existence et évaluation des dettes |

**b. Composantes du risque d'audit (0,75 pt)**
- **Risque inhérent élevé** : volume (achats de 6 900 000 €, soit 60,5 % des charges d'exploitation) ; changement de système d'information qui a échoué ; factures établies par l'acheteur lui-même pour le compte de 340 fournisseurs ; prix arrêtés par des administrateurs qui sont aussi vendeurs [V NEP risques § 02 ; F11 § 4.1].
- **Risque lié au contrôle élevé** : données perdues, absence de séparation des tâches, aucun rapprochement des factures et des réceptions depuis septembre, ressaisies sans contrôle, pas de recensement des factures non parvenues. Le cabinet ne s'appuie pas sur les procédures de l'entité.
- **Risque de non-détection** : le risque d'anomalies significatives étant élevé, il doit être ramené à un niveau **faible** par des **procédures de substance étendues** (confirmations directes, sélection d'éléments spécifiques, recherche des dettes non comptabilisées, travaux à la clôture) [V NEP principes § 13].

**Réponses tolérées**
- D'autres risques tirés des annexes, correctement reliés à des assertions.
- « Existence » pour les achats au lieu de « réalité », si le raisonnement est juste : 0,25 pt de moins au plus.

**Erreurs fréquentes**
- Confondre réalité (flux) et existence (soldes) (`JUR-A01`).
- Énumérer des assertions sans lien avec le cas (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 37-40 ; NEP éléments probants § 9 | Composantes du risque ; facteurs de risque inhérent ; assertions | [V] ; application : [S] | F11 § 4.1, § 4.3 |

### 3.9 Programme de travail, confirmations et dettes non comptabilisées (2 pts)

**Programme de travail (0,75 pt : 0,25 pt par procédure reliée à son assertion, dans la limite de 0,75 pt)**
- **Demandes de confirmation** des livraisons facturées et des soldes auprès des principaux fournisseurs — *réalité, mesure, existence des dettes*.
- **Tests de détail** sur les factures établies pour le compte des propriétaires (sélection de la question 3.4) : rapprochement des pesées, du barème arrêté par le conseil et des règlements — *réalité, mesure*.
- **Rapprochement** de la balance des fournisseurs et des relevés — *existence, exhaustivité des dettes*.
- **Recherche de dettes non comptabilisées** par l'examen des règlements et des factures reçues après la clôture — *exhaustivité, séparation des exercices*.
- **Procédure analytique** : tonnes achetées, produites et vendues ; prix moyen par tonne par mois et par catégorie — *réalité, mesure*.
- **Contrôle du coût moyen d'achat** retenu pour les stocks — *évaluation des stocks*.
- **Lecture des procès-verbaux** (barème) et des fichiers de propriétaires créés dans l'exercice — *réalité*.

**Exploitation des confirmations (0,5 pt)**

| Élément | Montant | Rapport au seuil (110 000) |
|---|---:|---:|
| Achats de la période des données perdues | 3 300 000 | 30,00 |
| Achats confirmés (vingt fournisseurs) | 1 254 000 (38,0 %) | 11,40 |
| Écart non expliqué (1 254 000 – 1 180 000) | 74 000 (5,90 % des achats confirmés) | 0,67 |
| Achats non confirmés (3 300 000 – 1 254 000) | 2 046 000 (62,0 %) | 18,60 |
| dont achats aux autres fournisseurs, non confirmés | 726 000 | 6,60 |
| dont achats aux propriétaires, non confirmables | 1 320 000 | 12,00 |

L'écart, inférieur au seuil, n'est pas expliqué et va dans le sens d'achats **surévalués** (achats comptabilisés supérieurs aux livraisons déclarées) ; il porte sur des éléments spécifiques, les plus importants, et ne peut être extrapolé mécaniquement au reste de la population. Les confirmations laissent **2 046 000 € (62,0 %)** des achats de la période sans confirmation : 726 000 € d'achats aux autres exploitants, scieries et transporteurs ne reposent que sur leurs factures et les règlements, sans preuve de la réception des quantités ; 1 320 000 € d'achats aux propriétaires ne reposent que sur des factures établies par FAGONELLE elle-même, dont le détail a disparu, et sur les règlements. Une confirmation des propriétaires n'apporterait aucun élément indépendant.

**Écriture de correction acceptée par la direction (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 601 | Achats stockés - Matières premières et fournitures | 118 000 | |
| | 6241 | Transports sur achats | 28 000 | |
| | 44586 | Taxes sur le chiffre d'affaires sur factures non parvenues | 29 200 | |
| | 408 | Fournisseurs - Factures non parvenues | | 175 200 |

Libellé : factures de novembre et de décembre 2026 d'une scierie et de deux transporteurs, reçues en janvier 2027 (écriture X1, équilibrée à 175 200 €).

**Appréciation (0,25 pt)** : 146 000 € hors taxes, soit **1,33 fois** le seuil : anomalie significative, désormais **corrigée** ; le résultat net passe de 186 000 € à **40 000 €** (– 78,5 %, hors incidence fiscale, ignorée par l'énoncé). Sa cause, l'absence de recensement des factures non parvenues, est générale : le cabinet étend la recherche aux factures reçues jusqu'à la date de son rapport [S].

**Réponses tolérées**
- La TVA enregistrée au compte 44566, avec un libellé indiquant que la facture n'est pas encore reçue à la clôture : points complets si le compte 408 est utilisé.
- Le bois acheté aux scieries enregistré à un sous-compte de matières premières : points complets.

**Erreurs fréquentes**
- Écriture sans libellé, non équilibrée, ou passée au compte 401 (`JUR-F03`, `JUR-F04`).
- Conclure que les confirmations suffisent à valider les achats de la période (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 10 ; NEP confirmations § 4-13 ; NEP anomalies § 14 | Techniques ; confirmations ; cumul des anomalies | [V] ; application : [S] | F11 § 6.2, § 6.3, § 14.1 |
| Liste des comptes du PCG 2026 | Comptes 601, 6241, 44586, 408 | [V] | F11 § 36 |

### 3.10 L'opinion (2,5 pts)

**Analyse (1,25 pt)**
- **Limitations** : (1) la perte des données prive de toute preuve de réception (pesées, bons de réception) 3 300 000 € d'achats (47,8 % de l'année, 30,00 fois le seuil) ; pour les 1 320 000 € d'achats aux propriétaires, il ne reste aucune pièce d'origine externe autre que les règlements, et aucune autre procédure n'est possible (question 3.9) ; (2) le directeur général refuse l'accès aux sauvegardes et aux échanges avec l'éditeur et l'audition de la responsable des achats, ce qui empêche même d'apprécier si une reconstitution partielle était possible (question 3.7).
- **Incidences possibles non circonscrites** : les achats représentent 60,5 % des charges d'exploitation ; ils déterminent le **coût moyen** des stocks (1 380 000 €, 12,55 fois le seuil) ; ils commandent les dettes fournisseurs et le résultat, ramené à 40 000 € après correction, qu'une anomalie de 40 000 €, soit 1,2 % des achats de la période des données perdues, suffirait à annuler. Le refus du directeur général met en outre en doute la fiabilité des déclarations de la direction.
- **Opinion** : le cabinet n'a pas pu mettre en œuvre toutes les procédures nécessaires et les incidences des limitations **ne peuvent être clairement circonscrites** : **impossibilité de certifier** [V NEP rapport § 14].

**Pourquoi pas une réserve pour limitation (0,5 pt)** : elle suppose des incidences **clairement circonscrites** et une réserve **suffisante** pour que l'utilisateur fonde son jugement [V NEP rapport § 11]. Ici, les éléments non vérifiés touchent les achats, les stocks, les dettes et le résultat ; aucun montant ne peut borner l'anomalie possible. Une réserve laisserait croire que le reste des comptes est fiable.

**Pourquoi pas un refus de certifier (0,25 pt)** : le refus sanctionne un **désaccord** sur des anomalies significatives identifiées et non corrigées [V NEP rapport § 12]. La seule anomalie significative identifiée (146 000 €) est corrigée ; la projection du sondage (20 500 €) est inférieure au seuil. Le cabinet ne manque pas d'accord avec la direction sur un traitement comptable : il manque d'éléments probants.

**Rapport (0,5 pt)** : titre ; destinataire : les associés appelés à statuer sur les comptes ; **opinion** : origine de la désignation, entité, comptes annuels de 2026, date de clôture, déclaration d'impossibilité de certifier ; **fondement de l'opinion** : référentiel d'audit, indépendance, **motifs** de l'impossibilité (données de mars à août perdues et non reconstituées, montants concernés, absence de procédure alternative, refus du directeur général) ; puis les autres parties prévues par la norme : justification des appréciations, vérification du rapport de gestion et des documents adressés aux associés, responsabilités de la direction et du commissaire aux comptes ; date et signature de Mme FERRAZIN [V NEP rapport § 18 ; R. 821-180]. Les motifs ont été communiqués au préalable à la présidente et au directeur général (05/03/2027) [V NEP rapport § 06].

**Réponses tolérées**
- Une réserve pour limitation limitée aux achats aux propriétaires, accompagnée d'une analyse des incidences : 0,25 pt sur 0,5 pour la discussion, si le caractère diffus est discuté.

**Erreurs fréquentes**
- Refus de certifier retenu pour une limitation (`JUR-A02`).
- Opinion sans motifs ni structure du rapport (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 11, § 12, § 14, § 18 ; R. 821-180 | Communication des motifs ; réserve pour limitation ; refus ; impossibilité ; structure | [V] (relus le 20/12/2026) ; qualification : [S] | F11 § 8.1-8.3, § 46 |

---

### Partie B – Durabilité (12 points)

### 3.11 L'ISSB et l'EFRAG (2,5 pts)

**L'ISSB (1 pt)**
- L'**International Sustainability Standards Board**, créé en 2021 au sein de la Fondation IFRS, élabore des normes de durabilité destinées aux **investisseurs** : elles portent sur les risques et opportunités liés à la durabilité susceptibles d'affecter les flux de trésorerie, l'accès au financement ou le coût du capital (approche **financière**) [S].
- Normes : **IFRS S1** (exigences générales) et **IFRS S2** (climat), publiées le 26/06/2023, applicables aux exercices ouverts à compter du 01/01/2024 [S].
- Elles forment une **base commune mondiale** et n'ont de force obligatoire que si une **juridiction** les adopte ou les reprend dans sa réglementation ; en juin 2025, trente-six juridictions l'avaient fait ou étaient en train de le faire [S, Fondation IFRS, 12/06/2025]. Elles ne sont pas applicables en tant que telles dans l'Union européenne.

**L'EFRAG (0,75 pt)** : conseiller technique de la Commission européenne, il prépare les projets d'**ESRS**, que la Commission adopte par **actes délégués** (ESRS révisées adoptées en 2026) ; les ESRS retiennent la **double matérialité** (impact et matérialité financière) [V règlement délégué 2026/1563, consid. 3 ; F12 § 1]. La **norme volontaire** (VSME), adoptée par la Commission, s'adresse aux entreprises qui ne sont pas tenues de publier [V règlement délégué 2026/1560 art. 2].

**Réponse à la société gestionnaire (0,75 pt)**
- FAGONELLE applique les ESRS parce que la **convention** de la Région l'impose ; ses utilisateurs (Région, communes, propriétaires, salariés) attendent aussi des informations sur ses **impacts**, que la seule approche financière de l'ISSB ne couvre pas.
- Les deux corps de normes sont **interopérables** : le guide publié en 2024 par la Fondation IFRS et l'EFRAG aligne la matérialité financière et les informations sur le climat ; un état établi selon les ESRS répond pour l'essentiel aux exigences climatiques de l'ISSB, à quelques points près [V page ifrs.org du 02/05/2024 ; F12 § 33].
- FAGONELLE peut fournir à son associé ses informations climatiques et, au besoin, ajouter dans l'état des **informations supplémentaires** propres à la norme de l'ISSB, signalées comme ne résultant pas de son évaluation de la matérialité [V ESRS 1 (2026) § 107-109] ; elle ne pourrait se dire conforme aux normes de l'ISSB que si elle en respectait toutes les exigences. Aucun second document n'est nécessaire.

**Réponses tolérées**
- La comparaison des approches présentée par la formule « ISSB : investisseurs ; ESRS : double matérialité » : points complets si elle est appliquée à FAGONELLE.

**Erreurs fréquentes**
- Présenter les normes de l'ISSB comme applicables dans l'Union européenne ou les confondre avec les ESRS (`JUR-A01`).
- Décrire le contenu de la norme climatique (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Pages ifrs.org (2021 à 2025) ; guide d'interopérabilité du 02/05/2024 | ISSB ; IFRS S1 et S2 ; adoption par les juridictions ; interopérabilité | [S] ; guide : [V] (lu le 03/12/2026) | F12 § 1, § 33, § 41 |
| Règlement délégué 2026/1563 consid. 3 ; 2026/1560 art. 2 ; ESRS 1 (2026) § 107-109 | EFRAG ; ESRS ; norme volontaire ; informations supplémentaires | [V] | F12 § 1, § 4, § 33 |

### 3.12 Les caractéristiques qualitatives (2,5 pts)

**Caractéristiques (1 pt)** : pour donner une image fidèle, les informations doivent être pertinentes et fidèles ; elles doivent aussi être comparables, vérifiables et compréhensibles [V ESRS 1 (2026) § 19-20 ; appendice B].
- **Pertinence** : susceptibles d'influer sur les décisions des utilisateurs, par leur valeur prédictive ou de confirmation ; la matérialité en est un aspect propre à l'entité (QC1-QC4).
- **Représentation fidèle** : informations **complètes, neutres et exactes** ; une information neutre n'est ni orientée, ni accentuée, ni minimisée ; elle couvre les aspects favorables et défavorables (QC5-QC9).
- **Comparabilité** : rapprochement avec les **périodes précédentes** et avec d'autres entreprises ; la **cohérence** (mêmes méthodes de période en période) y contribue ; la comparabilité n'est pas l'uniformité : des éléments différents ne doivent pas paraître similaires (QC10-QC12).
- **Vérifiabilité** : possibilité de corroborer l'information ou les données utilisées ; des observateurs avertis et indépendants peuvent s'accorder sur sa fidélité (QC13-QC15).
- **Compréhensibilité** : informations claires et concises, présentées comme un ensemble cohérent (QC16-QC19).

**Extrait 1 – part des CDI (1 pt)**
- 2026 est calculé sur l'effectif **au 31 décembre** (61), 2025 sur l'effectif **moyen** (56) : la définition de l'indicateur a changé, et la stabilité apparente (85,2 % contre 85,7 %) compare des éléments différents présentés comme similaires.
- La définition et le calcul des indicateurs doivent rester **cohérents dans le temps** ; si l'entreprise redéfinit un indicateur, elle fournit des informations contextuelles et des **chiffres comparatifs révisés**, sauf si c'est **impraticable** [V ESRS 1 (2026) § 84 a)] ; elle indique les **raisons** et la **différence** avec le montant publié [V § 87 a)] et signale la modification dans sa **base de préparation** [V ESRS 2 (2026) § 6, AR 2].
- Ici, la révision est praticable : le registre unique du personnel donne l'effectif au 31/12/2025. Le projet ne donne ni motif ni comparatif révisé.

**Extrait 2 – « la précarité a disparu » (0,5 pt)** : affirmation **non neutre** (accentuée, sans les aspects défavorables) et **inexacte** : selon le projet lui-même, 9 salariés sur 61 (14,8 %) ne sont pas en CDI ; « précarité » n'est pas défini et « stable pour tous » n'est pas **vérifiable**. FAGONELLE doit la remplacer par une description factuelle des contrats.

**Réponses tolérées**
- Les caractéristiques présentées dans l'ordre de la directive (compréhensibles, pertinentes, vérifiables, comparables, fiables) : points complets si elles sont définies.

**Erreurs fréquentes**
- Qualifier le changement de définition d'erreur à corriger, ou se contenter d'une note sans comparatif révisé (`JUR-A01`).
- Réciter les caractéristiques sans les appliquer aux extraits (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 19-20, § 84-87, appendice B QC1-QC20, définition d'« impraticable » ; ESRS 2 (2026) § 6, AR 2 | Caractéristiques qualitatives ; cohérence dans le temps ; comparatif révisé ; base de préparation | [V] (relus le 20/12/2026) ; application : [S] | F12 § 5, § 17, § 27, § 30, § 41 |

### 3.13 L'objet de la vérification et la certification légale (2,5 pts)

**Objet de la vérification (1 pt)**
- C'est une **prestation** (services et attestations qui ne relèvent pas d'une mission légale), définie par la **lettre de mission** du 06/10/2026 [V L. 821-2 IV ; R. 821-195].
- Le cabinet exprime deux avis : sur la **conformité aux ESRS du processus** de détermination des informations publiées (évaluation de la double matérialité) et sur la **conformité aux ESRS des informations** publiées, selon les lignes directrices de la H2A appliquées par analogie [V lettre de mission ; LD 2026 § 2, par analogie]. La taxonomie, le balisage et la consultation du comité social et économique sont hors du champ.
- Il renforce la crédibilité de l'état auprès de la Région, qui l'exige, et des associés.

**Assurance limitée (0,5 pt)** : vérifications moins étendues que dans un audit, en **nature**, en **étendue** et en **durée** ; conclusion exprimée sous une **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… »), alors que l'assurance raisonnable de la certification des comptes s'exprime sous une forme positive [V LD 2026, « Niveau d'assurance »].

**Ce qui la distingue de la certification légale (1 pt)**

| | Certification légale | Vérification de FAGONELLE |
|---|---|---|
| Fondement | La loi, pour les entités tenues de publier | La convention avec la Région et la lettre de mission |
| Professionnel | Commissaire aux comptes inscrit sur la liste de la durabilité ou organisme tiers indépendant | Libre choix ; FAGONELLE a retenu un commissaire aux comptes inscrit |
| Désignation, durée | Organe compétent, six exercices, relèvement judiciaire | Lettre de mission, résiliable avec préavis |
| Étendue | Avis sur tous les points prévus par la loi : processus (y compris la consultation du comité social et économique lorsque l'entité y est soumise), informations, taxonomie, balisage à terme | Points retenus par la lettre de mission : processus et informations |
| Rapport | Rapport de certification destiné à l'organe appelé à statuer sur les comptes | Rapport destiné au conseil et aux associés, transmis à la Région |

[V L. 232-6-3 III ; L. 821-40 ; L. 821-44 ; L. 821-54 II ; LD 2026 § 2, § 17 ; F13 § 1, § 2]. Points communs : le code de déontologie s'applique quelle que soit la nature de la mission ou de la prestation [V code de déontologie art. 1er II 1°], le cabinet vérifie avant d'accepter qu'il peut l'exercer de façon indépendante [V A. 821-55 § 15], et sa responsabilité civile couvre aussi ses prestations [V L. 821-37]. Le rapport ne doit pas présenter la vérification comme une certification légale [S].

**Réponses tolérées**
- La distinction présentée sans tableau, si les critères (fondement, désignation, étendue, destinataires) sont couverts : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une assurance raisonnable ou une garantie (`JUR-A01`).
- Présenter la vérification volontaire comme une mission légale de six exercices (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195, L. 232-6-3 III, L. 821-54 II, L. 821-37 ; code de déontologie art. 1er ; A. 821-55 § 15 | Prestation ; lettre de mission ; certification légale ; déontologie ; responsabilité | [V] ; application : [S] | F09 § 4, § 32 ; F10 § 5, § 12 ; F13 § 1, § 2, § 11, § 16 |
| LD 2026 § 2, « Niveau d'assurance », § 17 | Axes ; assurance limitée ; rapport | [V], appliquées par analogie | F13 § 2, § 4 |

### 3.14 Procédures sur la part des salariés en CDI ; recalculs (2 pts)

**Procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Lecture de la note de méthode** : définition du CDI, salariés comptés (présents au 31 décembre, en nombre de personnes), sources — *comprendre la définition retenue et sa conformité*.
- **Rapprochement nominatif** de la liste du logiciel de paie au 31/12/2026 avec le **registre unique du personnel** — *exhaustivité et existence de l'effectif*.
- **Inspection des contrats de travail** des 61 salariés, population assez petite pour être contrôlée en totalité, en particulier des salariés entrés dans l'exercice — *exactitude du type de contrat*.
- **Recalcul** du taux publié et du comparatif — *exactitude*.
- **Contrôle du comparatif de 2025** : rapprochement avec le registre au 31/12/2025, lecture du motif et de la base de préparation — *comparabilité et présentation*.
- **Cohérence** avec les autres informations de l'état (effectif total) et avec les bulletins de décembre et les charges de personnel — *cohérence*.
- **Entretien** avec le gestionnaire de la paie et **déclarations écrites** de la direction — *corroboration*.

**Recalculs (0,75 pt)**

| Information | Calcul | Résultat |
|---|---|---:|
| 2026, projet | 52 / 61 | 85,2 % |
| 2026, corrigée (registre : 49 CDI) | 49 / 61 | 80,3 % |
| 2025, publiée (effectif moyen) | 48 / 56 | 85,7 % |
| 2025, comparatif révisé (au 31/12/2025) | 47 / 58 | 81,0 % |

L'erreur du projet (3 saisonniers codés en CDI) atteint **4,9 points**, au-delà du seuil de 1,0 point : elle est importante. Avec l'ancien comparatif, la part semblerait baisser de 5,4 points (85,7 % → 80,3 %) ; sur la même définition, elle baisse de **0,7 point** (81,0 % → 80,3 %).

**Réponses tolérées**
- Le contrôle des contrats limité aux salariés codés « CDI » entrés en 2026 : points complets si le rapprochement avec le registre est fait.

**Erreurs fréquentes**
- Construire l'indicateur au lieu de le contrôler (`JUR-A05`).
- Comparer 80,3 % à 85,7 % sans relever le changement de définition (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 8.3, § 11 ; ESRS 1 (2026) § 84, § 87 | Informations vérifiées ; techniques ; comparatif révisé | [V] ; application : [S] | F13 § 3, § 7 ; F12 § 30 |

### 3.15 La conclusion sur les informations publiées (2,5 pts)

**Avis (1 pt)**
- L'erreur sur la part des CDI est **corrigée** avant la date du rapport (49 sur 61, soit 80,3 %) ; le changement de définition est expliqué dans la base de préparation, avec le **comparatif révisé** (81,0 %), la part publiée l'an dernier (85,7 %), la différence et le motif ; l'extrait 2 est remplacé par une description factuelle ; le processus et les autres informations n'appellent aucune remarque.
- Aucune limitation : les données sociales et environnementales proviennent de sources que l'incident n'a pas touchées ; l'impossibilité de certifier les comptes ne s'étend pas à l'état [S, F13 § 16].
- Aucune erreur, omission ou incohérence ne reste d'une importance telle qu'elle remette en cause la conformité : **avis de conformité** sur le processus et sur les informations, exprimé sous une forme négative [V LD 2026 § 17 ; F13 § 4.2].

**Observation (0,75 pt)** : le cabinet **attire l'attention** sur la note de la base de préparation relative au **changement de méthode de calcul** de la part des salariés en CDI (effectif au 31 décembre au lieu de l'effectif moyen) et au comparatif de 2025 recalculé (81,0 % au lieu de 85,7 %). L'observation, possible avec un avis de conformité, renvoie à une information donnée par FAGONELLE (méthodes de préparation) ; elle figure dans la partie relative aux informations et **ne modifie pas l'avis** [V LD 2026 § 17 ; F13 § 4.4, § 12].

**Pourquoi ni réserve ni non-conformité (0,5 pt)** : une **réserve** suppose une erreur ou une omission **non corrigée**, ou une limitation, à l'incidence circonscrite ; un **avis de non-conformité** suppose des erreurs non corrigées dont l'incidence n'est pas circonscrite [V LD 2026 § 17 ; F13 § 4.3]. Ici, rien ne reste à corriger et aucune vérification n'a été empêchée. Si FAGONELLE avait maintenu 85,2 % ou n'avait pas révisé son comparatif, l'erreur, circonscrite à un indicateur, aurait conduit à un avis de conformité assorti d'une réserve motivée ; l'observation ne peut suppléer une information absente.

**Rapport (0,25 pt)** : titre ; destinataires prévus par la lettre de mission (conseil d'administration et associés ; transmis à la Région) ; partie introductive : nature volontaire et contractuelle de la vérification, référentiel (ESRS), lignes directrices appliquées par analogie, assurance limitée et limites ; une partie par avis (processus, informations), avec la nature des vérifications, la conclusion et, dans la partie relative aux informations, l'observation ; le cas échéant, les éléments ayant fait l'objet d'une attention particulière (correction de la part des CDI) ; date et signature de Mme FERRAZIN [V LD 2026 § 17, par analogie ; F13 § 4.1].

**Réponses tolérées**
- L'avis de conformité sans observation, si le changement de méthode est analysé et le choix de ne pas formuler d'observation justifié : 0,25 pt sur 0,75 pour l'observation.

**Erreurs fréquentes**
- Formuler une réserve sur l'erreur alors qu'elle est corrigée (`JUR-A02`).
- Étendre l'impossibilité de certifier les comptes à l'état de durabilité (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17 ; ESRS 1 (2026) § 84, § 87 ; ESRS 2 (2026) § 6 | Avis ; observation ; réserve ; non-conformité ; comparatif révisé | [V] ; application : [S] | F13 § 4.2-4.4, § 12, § 16, § 22 ; F12 § 30 |
