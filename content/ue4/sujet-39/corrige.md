# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 39

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 13/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex112_consolidation_ifrs_cotee_activite_conjointe_juste_valeur_oci_recyclage_resultat_global` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex113_tup_mali_prorata_actifs_financiers_vrai_mali_suivi` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.14 | `exercices/ex114_audit_provisions_litiges_scs_forages_textes_legaux_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider, IFRS obligatoires, comptes annuels selon le PCG, retrait de la cote | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Résultat net et autres éléments du résultat global dans le cadre conceptuel ; application | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre ; contrôle conjoint ; actions cotées hors périmètre | `2.1.c` Périmètre de consolidation | 1,5 |
| 1.4 Activité conjointe ou coentreprise ; traitement ; lecture des comptes | `2.1.d` Conséquences des méthodes sur l'information financière | 2,5 |
| 1.5 Phases du processus et place de chaque entité | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 a Contrat de l'opéra : avancement, chiffre d'affaires, marge, incidence | `2.2.c` Retraitements communs (contrats à long terme) | 1,75 |
| 1.6 b Contrat de l'opéra : écritures | `2.2.c` Retraitements communs (contrats à long terme) | 1,25 |
| 1.7 a Indemnités de fin de carrière : intérêts nets, écart actuariel, incidence | `2.2.c` Retraitements communs (engagements de retraite) | 1,25 |
| 1.7 b Indemnités de fin de carrière : écritures | `2.2.c` Retraitements communs (engagements de retraite) | 1,25 |
| 1.8 a Classement des actifs financiers ; principe du taux d'intérêt effectif | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1 |
| 1.8 b Obligations : comptes individuels et consolidés, incidence | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1,5 |
| 1.8 c Obligations : écritures | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1 |
| 1.8 d Actions détenues à des fins de transaction | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1 |
| 1.9 a Marge interne sur les palans | `2.2.f` Comptes réciproques et résultats internes | 2,5 |
| 1.9 b Dividende, ventes et comptes réciproques | `2.2.f` Comptes réciproques et résultats internes | 1,5 |
| 1.10 a Actif net identifiable, brevet, goodwill partiel | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.10 b Suivi des écarts d'évaluation : écritures | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.11 a Capitaux propres retraités de TREUILLAC | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 b Partage de TREUILLAC, élimination des titres et goodwill | `2.2.h` Partage des capitaux propres | 4,5 |
| 1.11 c Mise en équivalence de SCÈNALVE ; titres OPTIRAMPE | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.11 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.12 a État du résultat net et des autres éléments du résultat global | `2.3.a` Documents de synthèse consolidés | 4,25 |
| 1.12 b Cet état en règlement ANC | `2.3.a` Documents de synthèse consolidés | 0,75 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la société éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat des entités mises en équivalence ; `AERG` = autres éléments du résultat global cumulés en capitaux propres (réserve de juste valeur, réévaluations IAS 19) ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.HERSANDE`, `261.HERSANDE` : titres détenus par HERSANDE ; `TREUILLAC` ; `OPTIRAMPE`).

---

### 1.1 « Deux comptabilités » et retrait de la cote (2 pts)

**Obligation de consolider (0,5 pt).**
- Les sociétés commerciales établissent des comptes consolidés dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. HERSANDE, société anonyme, contrôle exclusivement TREUILLAC et conjointement OPTIRAMPE et SCÈNALVE (question 1.3) (0,25 pt).
- Aucune exemption : celle du 1° de L. 233-17 suppose que la société soit contrôlée par une **entreprise** qui l'inclut dans ses comptes consolidés et qu'elle n'émette pas de valeurs mobilières admises sur un marché réglementé ; or ses actionnaires de contrôle sont **quatre personnes physiques** et ses actions sont admises sur Euronext Paris. Celle du 2° (ensemble qui n'est pas un grand groupe) est fermée par la présence d'une entité dont les titres sont admis sur un marché réglementé [V L. 233-17 ; L. 123-16-2 3° ; F03 § 21.3, § 32.1] et, en tout état de cause, par le dépassement des trois seuils en 2025 et en 2026 (annexe 1.1) (0,25 pt).

**IFRS obligatoires (0,5 pt).** Les sociétés régies par le droit d'un État membre établissent leurs comptes consolidés selon les normes comptables internationales **adoptées** si, **à la date de clôture**, leurs titres sont admis à la négociation sur un marché réglementé d'un État membre [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 24.1]. Les actions de HERSANDE sont admises sur Euronext Paris au 31/12/2026 : les comptes consolidés de 2026 suivent les IFRS adoptées ; ce n'est pas un choix du groupe, et L. 233-24 le dispense des règles comptables françaises correspondantes.

**Comptes annuels (0,5 pt).** L'obligation ne vise que les comptes consolidés. Le plan comptable général s'applique à toute personne tenue d'établir des comptes annuels, et la seule disposition du Code de commerce qui vise les normes internationales, L. 233-24, est limitée aux comptes consolidés : HERSANDE ne peut pas établir ses comptes annuels selon les IFRS [V PCG art. 111-1 ; L. 233-24 ; F03 § 27.1]. Les « deux comptabilités » n'en sont pas : la direction financière tient une seule comptabilité, selon le PCG, et passe chaque année aux IFRS par les **retraitements de consolidation** (contrat à l'avancement, indemnités de fin de carrière, juste valeur des placements : questions 1.6 à 1.8), avec les impôts différés qui en découlent.

**Retrait de la cote (0,5 pt).**
- L'obligation des IFRS s'apprécie à la clôture : si plus aucun titre de HERSANDE n'est admis sur un marché réglementé au 31/12/2027, les comptes consolidés de 2027 n'y sont plus soumis [V art. 4 ; F03 § 25.5] (0,25 pt).
- L'obligation de consolider demeure : HERSANDE contrôle toujours ses filiales, n'est toujours contrôlée par aucune entreprise, et l'ensemble dépasse les seuils du grand groupe à la clôture de 2026 et, d'après les prévisions, de 2027. Le groupe pourra **conserver les IFRS adoptées** (L. 233-24) ou établir ses comptes selon le **règlement ANC n° 2020-01** ; le choix tient compte de la comparabilité des comptes d'un exercice à l'autre, des besoins des prêteurs et du coût de chaque référentiel [S F03 § 25.5] (0,25 pt).

**Réponses tolérées** : mention du « règlement IAS » sans numéro ; seuils du grand groupe examinés pour 2027 seulement, si l'obligation de consolider est maintenue.

**Erreurs fréquentes** : IFRS présentées comme un choix ; comptes annuels déclarés établis en IFRS « puisque la société est cotée » ; retrait de la cote présenté comme mettant fin à l'obligation de consolider ; développements sur l'offre publique, hors sujet (`JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 123-16-2 | Obligation de consolider et exemptions | [V] | F03 § 1.1, § 21.3, § 32.1 |
| Règlement (CE) n° 1606/2002, art. 4 ; C. com. L. 233-24 ; PCG art. 111-1 | IFRS adoptées à la clôture ; option après le retrait ; PCG pour les comptes annuels | [V] (choix après le retrait : S) | F03 § 1.2, § 24.1, § 25.5, § 27.1 |

---

### 1.2 Résultat net et autres éléments du résultat global (2 pts)

**Ce que prévoit le cadre conceptuel de 2018 (1 pt, 0,25 pt par idée).**
- L'**état du résultat net** est la source principale d'information sur la performance financière de l'entité pour la période ; en principe, **tous les produits et toutes les charges** y sont inclus [V résumé officiel du cadre de 2018, chapitre 7 ; F03 § 21.1].
- **Dans des circonstances exceptionnelles**, l'IASB peut décider d'exclure du résultat net des produits ou des charges qui résultent d'une **variation de la valeur actuelle** d'un actif ou d'un passif et de les inclure dans les **autres éléments du résultat global**, lorsque le résultat net en devient plus pertinent ou plus fidèle [V id.].
- Ce choix appartient à l'IASB, **dans une norme**, et non à l'entité ; les autres éléments du résultat global sont les produits et charges que les autres IFRS imposent ou autorisent de ne pas comptabiliser en résultat net [V IAS 1 § 7 ; F03 § 21.1].
- **En principe**, ces montants sont **reclassés (recyclés)** en résultat net d'une période future, quand cela améliore la pertinence ou la fidélité du résultat ; à défaut, l'IASB peut décider qu'ils ne le seront pas [V id.].

**Application aux trois cas de HERSANDE (1 pt).**
- **Obligations** (juste valeur par les autres éléments du résultat global, question 1.8 a) : le résultat net reçoit ce qu'il recevrait si les obligations étaient au coût amorti (intérêts au taux effectif) ; les variations de cours, latentes, vont en autres éléments du résultat global ; à la **cession**, le cumul relatif aux obligations vendues est **reclassé en résultat** : c'est le gain qui « revient plus tard », 12 018 € en 2026 [V IFRS 9 § 5.7.10, 5.7.11, B5.7.1A ; F04 R11] (0,5 pt).
- **Écarts actuariels** : réévaluations du passif d'indemnités de fin de carrière, nées de changements d'hypothèses, en autres éléments du résultat global ; **jamais recyclées** en résultat, elles peuvent seulement être transférées vers une autre composante des capitaux propres, ce que fait le manuel [V IAS 19 § 122 ; F04 § 7] : le gain de 19 400 € de 2026 n'entrera jamais dans le bénéfice (0,25 pt).
- **Actions cotées** : détenues à des fins de transaction, elles sont à la juste valeur **par le résultat** : leur hausse (26 000 €) est déjà dans le bénéfice ; pour des titres achetés pour être revendus à court terme, la variation de cours est la performance même, et l'option de présentation en autres éléments du résultat global est fermée aux titres détenus à des fins de transaction [V IFRS 9 § 4.1.4, 5.7.5 ; F04 § 9] (0,25 pt).

**Réponses tolérées** : présentation du cadre de 2010 sur les éléments des états financiers, si la règle du résultat net et du recyclage est donnée ; recyclage des obligations expliqué sans le montant.

**Erreurs fréquentes** : entité présentée comme libre de choisir ce qu'elle porte en autres éléments du résultat global ; écarts actuariels présentés comme recyclables au départ des salariés ; actions classées en juste valeur par les autres éléments du résultat global (`JUR-G07`, `JUR-G08`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel de 2018 (résumé officiel, chapitre 7) ; IAS 1 § 7 | Résultat net, autres éléments du résultat global, recyclage | [V] (résumé officiel) | F03 § 21.1 |
| IFRS 9 § 4.1.4, 5.7.5, 5.7.10, 5.7.11, B5.7.1A ; IAS 19 § 122 | Traitement des trois catégories | [V] | F04 R11, § 7, § 9 |

---

### 1.3 Périmètre au 31/12/2026 (1,5 pt)

| Société | % de contrôle | Nature du contrôle | Méthode (question 1.4) | % d'intérêt du groupe | % des PNC |
|---|---:|---|---|---:|---:|
| TREUILLAC | 80 % | Exclusif | Intégration globale | 80 % | 20 % |
| OPTIRAMPE | 50 % | Conjoint (activité conjointe) | Quote-part des actifs, passifs, produits et charges | 50 % | – |
| SCÈNALVE | 50 % | Conjoint (coentreprise) | Mise en équivalence | 50 % | – |

(0,25 pt par ligne.) Les trois participations sont directes ; les pourcentages n'ont pas changé depuis l'entrée de chaque société.

**Contrôle conjoint (0,5 pt).** Le contrôle conjoint est le partage **contractuellement convenu** du contrôle, qui n'existe que si les décisions concernant les **activités pertinentes** requièrent le **consentement unanime** des parties [V IFRS 11 § 7 ; F03 § 2]. Les statuts et le pacte d'OPTIRAMPE, comme les statuts de SCÈNALVE, soumettent à l'accord unanime des deux associés les décisions qui orientent leurs rendements (budget, production ou parc de matériel, investissements, financement, prix) : aucun associé ne peut décider seul, et HERSANDE ne contrôle exclusivement ni l'une ni l'autre malgré ses 50 %.

**Actions cotées (0,25 pt).** 10 000 actions sur 10 000 000, soit **0,1 %** du capital, sans siège ni droit particulier : ni contrôle, ni influence notable (présumée à partir de 20 % des droits de vote, IAS 28 § 5) ; ce sont des actifs financiers relevant d'IFRS 9 (question 1.8), **hors périmètre**.

**Erreurs fréquentes** : OPTIRAMPE et SCÈNALVE présentées comme sous influence notable ; contrôle conjoint déduit du seul pourcentage de 50 % ; actions cotées mises en équivalence (`JUR-F07`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 11 § 7 ; IFRS 10 § 7 ; IAS 28 § 5 | Contrôle conjoint ; contrôle ; présomption d'influence notable | [V] | F03 § 2 |

---

### 1.4 Activité conjointe ou coentreprise (2,5 pts)

**Définitions (0,5 pt).** Dans une **activité conjointe**, les parties qui exercent le contrôle conjoint ont des **droits sur les actifs** et des **obligations au titre des passifs** ; dans une **coentreprise**, elles ont des **droits sur l'actif net** [V IFRS 11, appendice A ; F03 § 18.4].

**Forme juridique (0,25 pt).** OPTIRAMPE et SCÈNALVE sont des SAS, véhicules distincts dont les actifs et les passifs sont les leurs, et non ceux des associés : cette forme indique **a priori une coentreprise** pour les deux ; les statuts ne donnent aux associés aucun droit direct sur les actifs ni obligation au titre des passifs. Il faut donc examiner les **autres faits et circonstances** [V B19, B21 à B24].

**OPTIRAMPE : activité conjointe (0,75 pt).**
- Elle a été conçue pour fournir **toute sa production à ses deux associés**, qui l'achètent à son coût et lui interdisent de vendre à des tiers : les associés ont droit à la quasi-totalité des avantages économiques de ses actifs [V B31] (0,25 pt).
- Les sommes qu'ils paient sont la **seule source de trésorerie** qui lui permet de régler ses dettes, dont son emprunt : ils ont en fait une obligation au titre de ses passifs [V B32] (0,25 pt).
- Malgré la forme de société, OPTIRAMPE est une **activité conjointe** (0,25 pt).

**SCÈNALVE : coentreprise (0,25 pt).** Elle loue à des **clients tiers**, à des tarifs qu'elle fixe, supporte les risques de demande, d'entretien et d'impayé, rembourse son emprunt avec ses loyers, sans garantie ni engagement d'achat des associés : ceux-ci n'ont droit qu'à son **actif net** ; c'est une **coentreprise** (situation de l'exemple 5 de la norme) [V exemple 5 suivant B32].

**Traitement (0,25 pt).** Pour OPTIRAMPE, HERSANDE comptabilise **ses** actifs, passifs, produits et charges, c'est-à-dire sa **quote-part de 50 %** de ceux d'OPTIRAMPE [V IFRS 11 § 20, 21 ; F03 § 3] ; SCÈNALVE est **mise en équivalence** [V § 24 ; IAS 28 § 10].

**Lecture des comptes consolidés (0,5 pt).**
- **Chiffre d'affaires** : aucune vente de SCÈNALVE n'y figure ; sa performance n'apparaît que sur la ligne « quote-part du résultat des coentreprises », et son actif net sur une ligne de titres mis en équivalence. OPTIRAMPE ne vend qu'à ses deux associés, à son coût : le chiffre d'affaires consolidé ne comprend aucune vente d'OPTIRAMPE à un client extérieur. La quote-part de ses ventes à HERSANDE est éliminée avec les achats correspondants ; la quote-part de ses ventes à VERDIRAC y figure, sans marge, HERSANDE comptabilisant sa quote-part des produits de la vente de la production [V IFRS 11 § 20 d)]. Le lecteur trouve surtout la moitié de ses **charges de production**, de son usine et de ses stocks parmi les postes du groupe, ligne à ligne (S) (0,25 pt).
- **Endettement** : la **moitié de l'emprunt bancaire d'OPTIRAMPE** figure parmi les passifs financiers consolidés ; l'emprunt de SCÈNALVE n'y figure pas : le risque du groupe se limite à la valeur de sa participation, ce que la mise en équivalence traduit (0,25 pt).

**Réponses tolérées** : qualification d'OPTIRAMPE fondée sur B31 et B32 sans citer l'exemple ; lecture du chiffre d'affaires d'OPTIRAMPE limitée à « pas de chiffre d'affaires externe, quote-part des charges » ; conclusion qu'aucune vente d'OPTIRAMPE ne figure dans le chiffre d'affaires consolidé, si elle est justifiée par le fait que chaque associé achète la part de la production qui lui revient (les deux lectures rapportent le point).

**Erreurs fréquentes** : qualification fondée sur la seule forme juridique (deux coentreprises) ; intégration proportionnelle d'OPTIRAMPE présentée comme une option de la norme pour les coentreprises ; OPTIRAMPE intégrée à 100 % (`JUR-R05`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 11 appendice A, § 20, 21, 24, B19 à B24, B31, B32, exemple 5 | Classement des partenariats ; traitement | [V] (lecture des comptes : S) | F03 § 3, § 18.4 |
| IAS 28 § 10 | Mise en équivalence | [V] | F05 § 4 |

---

### 1.5 Phases du processus de consolidation (2,5 pts)

**Phases dans l'ordre et place de chaque entité (1,5 pt ; 0,25 pt par phase bien placée et décrite).**
1. **Remontée des informations** : comptes individuels au 31/12/2026 établis selon le PCG (HERSANDE, TREUILLAC, OPTIRAMPE, SCÈNALVE) et informations nécessaires aux retraitements et éliminations (données actuarielles, contrat, placements, opérations internes, soldes réciproques, données de l'acquisition de TREUILLAC).
2. **Retraitements d'homogénéisation**, société par société, pour passer des comptes PCG aux méthodes IFRS du groupe, avec les impôts différés : HERSANDE (contrat, indemnités de fin de carrière, placements) ; TREUILLAC (écarts d'évaluation et leur amortissement) ; comptes d'OPTIRAMPE et de SCÈNALVE déjà conformes. Ces retraitements sont à refaire **chaque année**, aucune société ne tenant ses comptes selon les IFRS [F03 § 27.1].
3. **Cumul** des comptes retraités : HERSANDE et TREUILLAC pour **100 %** de leurs postes ; OPTIRAMPE pour **50 %** de ses actifs, passifs, produits et charges ; SCÈNALVE n'est **pas cumulée**.
4. **Élimination des opérations internes** : ventes, marge sur les palans, dette et dividende entre TREUILLAC et HERSANDE ; achats de modules de HERSANDE à OPTIRAMPE à hauteur de la quote-part intégrée ; aucune avec SCÈNALVE.
5. **Élimination des titres et partage** : titres TREUILLAC contre 80 % de ses capitaux propres retraités, goodwill, **participations ne donnant pas le contrôle** (20 %) ; titres OPTIRAMPE contre 50 % de son capital, sans PNC ; **mise en équivalence** de SCÈNALVE : titres remplacés par 50 % de ses capitaux propres, quote-part de résultat sur une ligne.
6. **États de synthèse** : état de la situation financière, état du résultat net et des autres éléments du résultat global, état des variations des capitaux propres, tableau des flux de trésorerie et notes.

**Pourquoi les retraitements précèdent le partage (0,75 pt).** Le groupe applique des **méthodes comptables uniformes** [V IFRS 10 § 19 ; F04 § 1] : le partage porte sur les capitaux propres **retraités**, sinon la part des PNC de TREUILLAC serait calculée sur des comptes PCG et les retraitements (marge interne, amortissement du brevet) seraient attribués au seul groupe, alors qu'ils concernent 100 % de la filiale et se partagent 80 / 20 [V F05 § 3 ; F04 § 21.3]. De même, la valeur d'équivalence de SCÈNALVE est une quote-part de capitaux propres déterminés selon les méthodes du groupe (S).

**Délai de publication (0,25 pt).** Les retraitements récurrents peuvent être préparés avant la clôture (évaluation actuarielle, tableau du coût amorti, état d'avancement du contrat), et les opérations internes rapprochées en amont, pour que la phase 5 ne commence qu'avec des données fiables (S).

**Réponses tolérées** : cumul et éliminations présentés en une phase ; mention de l'harmonisation des dates de clôture, sans objet ici.

**Erreurs fréquentes** : partage avant les retraitements ; SCÈNALVE cumulée ligne à ligne ; OPTIRAMPE traitée par mise en équivalence ; PNC calculées pour OPTIRAMPE (`JUR-G01`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 19, B86 ; IFRS 11 § 20, 24 | Méthodes uniformes ; procédures de consolidation ; méthodes des partenariats | [V] (ordre des phases : S) | F04 § 1 ; F03 § 3, § 27.1 ; F05 § 3 |

---

### 1.6 a Contrat de l'opéra : calculs et incidence (1,75 pt)

**Méthode (0,25 pt).** Le client obtient le contrôle de la machinerie au fur et à mesure de son installation dans sa salle : le produit est comptabilisé **progressivement**, selon le degré d'avancement [V norme sur les produits des contrats conclus avec des clients, § 35 b), 39 ; F04 R9], mesuré par les coûts engagés rapportés au coût total prévu (manuel, point 3). Les comptes individuels, à l'achèvement, ne constatent ni chiffre d'affaires ni marge avant la réception.

**Calculs (0,75 pt).**

| | 31/12/2025 | 31/12/2026 |
|---|---:|---:|
| Pourcentage d'avancement | 1 000 000 / 4 000 000 = **25 %** | 3 200 000 / 4 000 000 = **80 %** |
| Chiffre d'affaires cumulé (4 800 000 × %) | **1 200 000** | **3 840 000** |
| Coûts engagés cumulés | 1 000 000 | 3 200 000 |
| **Marge cumulée** (800 000 × %) | **200 000** | **640 000** |

Chiffre d'affaires consolidé de 2026 : 3 840 000 – 1 200 000 = **2 640 000 €** ; la production stockée de 2026 (3 200 000 – 1 000 000 = 2 200 000 €) est annulée.

**Incidence au 31/12/2026 (0,5 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Marge à l'avancement | + 200 000 | + 440 000 | actif sur contrat 3 840 000 – travaux en cours 3 200 000 = 640 000 |
| Impôt différé passif (25 %) | – 50 000 | – 110 000 | IDP 160 000 |
| **Net** | **+ 150 000** | **+ 330 000** | |

**Impôt différé (0,25 pt).** Le résultat est imposé à l'achèvement (annexe 1.4) : la base fiscale du contrat reste les travaux en cours (3 200 000 €), inférieure à l'actif sur contrat consolidé (3 840 000 €) : différence temporelle **imposable** de 640 000 €, **impôt différé passif** de 160 000 €, qui sera repris à l'achèvement, quand la marge sera imposée [V F04 R9 ; IAS 12 § 15]. Retraitement propre à la mère : tout au groupe.

**Erreurs fréquentes** : marge de 2026 calculée sur 80 % sans déduire celle de 2025 (440 000 et non 640 000 en résultat) ; en-cours laissés à l'actif à côté de l'actif sur contrat ; impôt différé actif (`JUR-G06`).

### 1.6 b Écritures (1,25 pt)

**C1 – Bilan, 31/12/2026 – Contrat de l'opéra comptabilisé à l'avancement** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4181 | Clients – factures à établir : actif sur contrat (4 800 000 × 80 %) | 3 840 000 | |
| 335 | Travaux en cours | | 3 200 000 |
| IDP | Impôt différé passif (640 000 × 25 %) | | 160 000 |
| RSV.HERSANDE | Réserves HERSANDE (200 000 × 75 %) | | 150 000 |
| RST.HERSANDE | Résultat HERSANDE (440 000 × 75 %) | | 330 000 |

**C1R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7133 | Variation des en-cours de production de biens (3 200 000 – 1 000 000) | 2 200 000 | |
| CH_ID | Charge d'impôt différé (440 000 × 25 %) | 110 000 | |
| RES_CR | Résultat | 330 000 | |
| 704 | Travaux (3 840 000 – 1 200 000) | | 2 640 000 |

**Réponses tolérées** : actif sur contrat présenté sur un compte « actifs sur contrats » distinct, avec un libellé explicite ; écritures de l'ouverture et de l'exercice séparées.

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Norme sur les produits des contrats conclus avec des clients, § 35, 39 ; PCG art. 622-2 | Comptabilisation progressive ; méthodes du PCG | [V] | F04 R9 |
| IAS 12 § 15 | Impôt différé passif | [V] | F04 § 1 |

---

### 1.7 a Indemnités de fin de carrière : calculs et incidence (1,25 pt)

**Intérêts nets (0,25 pt).** Aucun actif du régime : 1 240 000 × 3,5 % = **43 400 €**, obligation et taux du début de l'exercice ; les indemnités, versées le 31/12/2026, ne modifient pas ce calcul [V IAS 19 § 123, 123A ; F04 § 7].

**Écart actuariel (0,25 pt).**

| Élément | Montant |
|---|---:|
| Obligation au 31/12/2025 | 1 240 000 |
| + Coût des services rendus | 96 000 |
| + Intérêts nets | 43 400 |
| – Indemnités versées | – 70 000 |
| = Obligation attendue au 31/12/2026 | 1 309 400 |
| Obligation évaluée au 31/12/2026 | 1 290 000 |
| **Écart actuariel (gain)** | **– 19 400** |

C'est une **réévaluation**, en autres éléments du résultat global non recyclables [V IAS 19 § 120, 127, 128 ; F04 § 19 point 4].

**Incidence au 31/12/2026 (0,5 pt).**

| | Brut | Impôt différé (25 %) | Net |
|---|---:|---:|---:|
| Réserves : obligation au 31/12/2025 (y compris les réévaluations antérieures, transférées en réserves par le manuel) | – 1 240 000 | + 310 000 | **– 930 000** |
| Résultat : 96 000 + 43 400 – 70 000 | – 69 400 | + 17 350 | **– 52 050** |
| Autres éléments du résultat global (non recyclables) : gain actuariel | + 19 400 | – 4 850 | **+ 14 550** |
| Passif au 31/12/2026 / impôt différé actif | 1 290 000 | 322 500 | 967 500 |

Les 70 000 € d'indemnités versées, déjà en charges de personnel dans les comptes individuels, sont imputés sur la provision : le résultat consolidé ne supporte que le coût de 2026.

**Impôt différé (0,25 pt).** Indemnités déductibles au versement : base fiscale de la provision nulle, différence temporelle déductible de 1 290 000 €, **impôt différé actif** de 322 500 €, ventilé comme l'élément sous-jacent : 310 000 en réserves, 17 350 en résultat, et **– 4 850 en autres éléments du résultat global** (le gain actuariel réduit l'impôt différé actif) [V IAS 12 § 61A ; F04 R8, § 19 point 4]. Retraitement de la mère : tout au groupe.

**Erreurs fréquentes** : gain actuariel en résultat ; indemnités versées laissées en charges en plus du coût des services ; obligation de clôture entièrement en résultat de 2026 ; impôt différé du gain en résultat (`JUR-G04`, `JUR-G06`).

### 1.7 b Écritures (1,25 pt)

**C2 – Bilan, 31/12/2026 – Provision pour indemnités de fin de carrière de HERSANDE** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RSV.HERSANDE | Réserves HERSANDE (1 240 000 × 75 %) | 930 000 | |
| RST.HERSANDE | Résultat HERSANDE (69 400 × 75 %) | 52 050 | |
| IDA | Impôt différé actif (1 290 000 × 25 %) | 322 500 | |
| 1521 | Provisions pour pensions et obligations similaires | | 1 290 000 |
| AERG | Autres éléments du résultat global – gain actuariel net (19 400 × 75 %) | | 14 550 |

**C2R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6815 | Dotations aux provisions d'exploitation – coût des services rendus | 96 000 | |
| 6865 | Dotations aux provisions financières – intérêts nets | 43 400 | |
| 6414 | Indemnités et avantages divers – indemnités versées en 2026 | | 70 000 |
| CH_ID | Produit d'impôt différé (69 400 × 25 %) | | 17 350 |
| RES_CR | Résultat | | 52 050 |

**Réponses tolérées** : coût total de 139 400 € sur un seul compte de dotation (– 0,25 pt si la présentation du manuel n'est pas suivie) ; gain actuariel porté sur un compte « réserve de réévaluation des avantages du personnel » explicitement libellé.

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 19 § 120, 122, 123, 123A, 127, 128 ; PCG art. 324-1 | Composantes du coût, réévaluations non recyclables ; option du PCG | [V] | F04 R8, § 7, § 19 point 4 |
| IAS 12 § 61A | Impôt différé suivant les autres éléments du résultat global | [V] | F04 R8 |

---

### 1.8 a Classement et taux d'intérêt effectif (1 pt)

- **Obligations (0,5 pt).** Leurs flux contractuels sont uniquement des remboursements de principal et des versements d'intérêts sur le principal restant dû (0,25 pt) ; elles sont gérées dans un modèle économique dont l'objectif est atteint **à la fois par la perception des flux et par la vente** (coupons encaissés, ventes selon les besoins de liquidité, performance suivie sur le rendement et sur la valeur de marché) : **juste valeur par les autres éléments du résultat global** (0,25 pt) [V IFRS 9 § 4.1.1, 4.1.2A ; F04 § 9 point 1].
- **Actions (0,25 pt).** Acquises principalement pour être **revendues à court terme** : actifs **détenus à des fins de transaction**, à la **juste valeur par le résultat** ; une action ne donne droit ni à un principal ni à des intérêts, et l'option de présentation en autres éléments du résultat global est fermée aux titres de transaction [V IFRS 9, appendice A, § 4.1.4, 5.7.5 ; F04 § 9 points 1 et 2].
- **Taux d'intérêt effectif (0,25 pt).** C'est le taux qui égalise le prix payé (1 916 000 €) et la valeur actualisée des flux futurs (coupons de 40 000 € et remboursement de 2 000 000 € en 2029) ; appliqué chaque année au coût amorti, il répartit la **décote** (2 000 000 – 1 916 000 = 84 000 €) sur la durée de détention : les intérêts de 2025 (55 756 €) excèdent le coupon de 15 756 € [V IFRS 9 appendice A, § 5.4.1 ; F04 § 9 point 3, § 19 point 3]. Le taux est fourni : son calcul n'est pas demandé.

**Erreurs fréquentes** : obligations au coût amorti (le modèle comporte des ventes) ; actions en juste valeur par les autres éléments du résultat global ; taux d'intérêt effectif présenté comme le taux nominal (`JUR-G07`, `JUR-G08`).

### 1.8 b Obligations : comptes individuels et comptes consolidés (1,5 pt)

**Comparaison (0,75 pt).**

| | Comptes individuels (PCG) | Comptes consolidés (IFRS 9) |
|---|---:|---:|
| Intérêts de 2026 | coupon 40 000 | 56 214 (taux effectif), dont décote 16 214 |
| Résultat de cession des 1 200 obligations | 1 180 800 – 1 149 600 (coût) = **31 200** | 1 180 800 – 1 168 782 (coût amorti : 1 947 970 × 60 %) = **12 018** |
| **Résultat de 2026 avant impôt** | **71 200** | **68 232** |
| Valeur au bilan des 800 obligations conservées | 766 400 (coût) | **787 200** (800 × 984) |

Le profit de cession IFRS est le **reclassement** des autres éléments du résultat global de la fraction vendue : 60 % × (1 968 000 – 1 947 970) = **12 018 €**, les obligations ayant été vendues à leur juste valeur.

**Incidence du retraitement (0,75 pt).**

| | Réserves (ouverture) | Autres éléments du résultat global | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|---:|
| Décote de 2025 (55 756 – 40 000) | + 15 756 | | | |
| Juste valeur au 31/12/2025 : 1 942 000 – 1 931 756 | | + 10 244 (ouverture) | | |
| Décote de 2026 | | | + 16 214 | |
| Réévaluation de 2026 : (1 968 000 – 1 947 970) – 10 244 | | + 9 786 | | |
| Reclassement en résultat (fraction vendue) | | – 12 018 | + 12 018 | |
| Plus-value des comptes individuels annulée | | | – 31 200 | |
| **Total avant impôt** | **+ 15 756** | **+ 8 012** (dont 2026 : – 2 232) | **– 2 968** | titres + 20 800 |
| Impôt différé passif (25 %) | – 3 939 | – 2 003 (dont 2026 : + 558) | + 742 | IDP 5 200 |
| **Net** | **+ 11 817** | **+ 6 009** (ouverture 7 683 ; 2026 – 1 674) | **– 2 226** | |

Contrôle : 15 756 + 8 012 – 2 968 = 20 800 € = 800 × (984 – 958). L'impôt différé passif passe de 6 500 € au 31/12/2025 (1 942 000 – 1 916 000 = 26 000 × 25 %) à 5 200 € (base fiscale : coût, décote et plus-values imposées à la cession ou au remboursement) [V IAS 12 § 20, 61A ; F04 § 9 point 5]. Le résultat de 2026 diminue : la plus-value individuelle comprenait des décotes et des hausses de cours déjà constatées dans les comptes consolidés en 2025 et 2026.

**Erreurs fréquentes** : réserve de juste valeur de la fraction vendue laissée en capitaux propres en plus du profit de cession (double comptage) ; plus-value individuelle maintenue en résultat ; décote de 2025 portée en résultat de 2026 (`JUR-G05`, `JUR-G07`).

### 1.8 c Écritures relatives aux obligations (1 pt)

**C3 – Bilan, 31/12/2026 – 800 obligations à la juste valeur par les autres éléments du résultat global** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 5061 | Obligations – titres cotés (787 200 – 766 400) | 20 800 | |
| RST.HERSANDE | Résultat HERSANDE (2 968 × 75 %) | 2 226 | |
| IDP | Impôt différé passif (20 800 × 25 %) | | 5 200 |
| RSV.HERSANDE | Réserves HERSANDE – décote de 2025 (15 756 × 75 %) | | 11 817 |
| AERG | Réserve de juste valeur (7 683 au 01/01/2026 – 1 674 en 2026) | | 6 009 |

**C3R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 767 | Produits sur cession d'éléments financiers – plus-value des comptes individuels annulée | 31 200 | |
| 764 | Revenus des valeurs mobilières de placement – décote de 2026 | | 16 214 |
| 767 | Produits sur cession d'éléments financiers – profit IFRS, reclassé des autres éléments du résultat global | | 12 018 |
| CH_ID | Produit d'impôt différé (2 968 × 25 %) | | 742 |
| RES_CR | Résultat | | 2 226 |

**Réponses tolérées** : une seule ligne nette au compte 767 (19 182 au débit) si le reclassement de 12 018 € est expliqué ; écriture de bilan décomposée en ouverture et exercice.

### 1.8 d Actions détenues à des fins de transaction (1 pt)

**Incidence (0,5 pt).** Juste valeur 10 000 × 33,60 = 336 000 € ; coût 310 000 € : **+ 26 000 €** en résultat ; base fiscale au coût, plus-value imposée à la cession : **impôt différé passif** de 6 500 €, en résultat ; effet net **+ 19 500 €**, au groupe [V IFRS 9 § 5.7.1 ; IAS 12 § 20 ; F04 § 9 points 3 et 5].

**C4 – Bilan, 31/12/2026** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 5031 | Actions – titres cotés (336 000 – 310 000) | 26 000 | |
| IDP | Impôt différé passif (26 000 × 25 %) | | 6 500 |
| RST.HERSANDE | Résultat HERSANDE (26 000 × 75 %) | | 19 500 |

**C4R – Compte de résultat** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CH_ID | Charge d'impôt différé | 6 500 | |
| RES_CR | Résultat | 19 500 | |
| 768 | Autres produits financiers – variation de juste valeur | | 26 000 |

**Erreurs fréquentes** : gain porté en autres éléments du résultat global ; impôt différé omis (`JUR-G08`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 9 § 4.1.1, 4.1.2A, 4.1.4, 5.4.1, 5.7.1, 5.7.5, 5.7.10, 5.7.11, B5.7.1A, appendice A | Classement, taux effectif, juste valeur par OCI recyclable, transaction | [V] | F04 R11, § 9, § 19 point 3 |
| IAS 12 § 20, 61A | Impôt différé sur la juste valeur, en OCI pour la part en OCI | [V] | F04 § 9 point 5 |

---

### 1.9 a Marge interne sur les palans (2,5 pts)

**Calculs (0,5 pt).** Marge de 25 % du prix de vente : 360 000 × 25 % = **90 000 €** au 31/12/2025 ; 480 000 × 25 % = **120 000 €** au 31/12/2026 ; effet sur le résultat de 2026 : 120 000 – 90 000 = **30 000 €** ; impôt différé actif de clôture : 120 000 × 25 % = **30 000 €** (le stock consolidé est inférieur à sa base fiscale chez HERSANDE). Net : réserves **– 67 500**, résultat **– 22 500**.

**Société corrigée (0,5 pt).** Les profits intragroupe compris dans les stocks sont éliminés en totalité, et le résultat net est attribué aux propriétaires de la mère et aux PNC [V IFRS 10 B86 c), B94 ; F04 § 21.3]. La marge a été réalisée par **TREUILLAC**, société vendeuse, dont 20 % appartiennent au fondateur : le manuel impute l'élimination à ses réserves et à son résultat, partagés **80 / 20** (groupe – 54 000 et – 18 000 ; PNC – 13 500 et – 4 500) (question 1.11).

**C5 – Bilan, 31/12/2026 – Élimination de la marge sur les palans en stock** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RSV.TREUILLAC | Réserves TREUILLAC – marge d'ouverture (90 000 × 75 %) | 67 500 | |
| RST.TREUILLAC | Résultat TREUILLAC (30 000 × 75 %) | 22 500 | |
| IDA | Impôt différé actif (120 000 × 25 %) | 30 000 | |
| 31 | Stocks de palans chez HERSANDE | | 120 000 |

**C5R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6031 | Variation des stocks de matières premières (120 000 – 90 000) | 30 000 | |
| CH_ID | Produit d'impôt différé (30 000 × 25 %) | | 7 500 |
| RES_CR | Résultat | | 22 500 |

**Erreurs fréquentes** : marge calculée sur le coût (33 % au lieu de 25 %) ; marge d'ouverture portée en résultat de 2026 ; élimination imputée au groupe seul, ou à HERSANDE (`JUR-G01`, `JUR-G04`).

### 1.9 b Dividende, ventes et comptes réciproques (1,5 pt)

**C6 – Bilan – Élimination du dividende reçu de TREUILLAC (500 000 × 80 %)** et **C6R** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.HERSANDE | Résultat HERSANDE | 400 000 | |
| RSV.HERSANDE | Réserves HERSANDE | | 400 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7611 | Revenus des titres de participation (HERSANDE) | 400 000 | |
| RES_CR | Résultat | | 400 000 |

Le dividende distribue des résultats de TREUILLAC déjà compris dans les réserves consolidées : réserves + 400 000 €, résultat – 400 000 €. Les 100 000 € versés au fondateur sortent du groupe : ils ont réduit les réserves de TREUILLAC, donc les PNC.

**C7 – Bilan – Dette de HERSANDE envers TREUILLAC** et **C7R – Ventes de palans de 2026** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 401 | Fournisseurs (HERSANDE) | 210 000 | |
| 411 | Clients (TREUILLAC) | | 210 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 701 | Ventes de produits finis (TREUILLAC) | 1 920 000 | |
| 601 | Achats stockés – matières premières (HERSANDE) | | 1 920 000 |

Ces éliminations sont sans incidence sur le résultat [V IFRS 10 B86 c) ; F04 R14].

**Erreurs fréquentes** : élimination des 500 000 € de dividende ; ventes internes éliminées pour la seule marge (`JUR-G01`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c), B94 ; IAS 12 | Élimination des opérations et profits internes ; attribution aux PNC ; impôt différé | [V] (imputation à la vendeuse : manuel, S) | F04 R14, § 21.3 |

---

### 1.10 a Actif net identifiable et goodwill partiel (2,5 pts)

**Brevet (0,5 pt).** L'acquéreur comptabilise les immobilisations incorporelles identifiables acquises que l'entreprise acquise n'avait pas comptabilisées parce qu'elle les avait développées en interne et en avait passé les coûts en charges, par exemple un brevet [V IFRS 3 § 13 ; F03 § 29.2]. Le brevet est identifiable (protégé juridiquement, cessible séparément) et son évaluation est fiable (900 000 €) : il entre dans l'actif net identifiable, à sa juste valeur, distinctement du goodwill.

**Actif net identifiable au 01/01/2025 (0,75 pt).**

| Élément | € |
|---|---:|
| Capital | 2 000 000 |
| Réserves | 3 200 000 |
| Brevet | 900 000 |
| Terrain | 300 000 |
| Stock de palans | 120 000 |
| Impôt différé passif ((900 000 + 300 000 + 120 000) × 25 %) | – 330 000 |
| **Actif net identifiable à la juste valeur** | **6 190 000** |

**Goodwill partiel (0,5 pt).** PNC évaluées à leur quote-part de l'actif net identifiable (manuel, point 6) [V IFRS 3 § 19, 32 ; F05 § 2.1] : quote-part du groupe 80 % × 6 190 000 = **4 952 000 €** ; goodwill = 6 400 000 – 4 952 000 = **1 448 000 €**, attribué en totalité au groupe ; PNC à l'acquisition : 20 % × 6 190 000 = 1 238 000 €.

**Frais (0,25 pt).** Les honoraires de 180 000 € sont des frais connexes, en **charges** de 2025 [V IFRS 3 § 53 ; F05 § 2] : déjà en charges chez HERSANDE, ils n'appellent aucun retraitement et n'entrent ni dans le coût ni dans le goodwill.

**Pourquoi le goodwill n'est pas amorti (0,5 pt).** Le goodwill représente les avantages économiques futurs attendus des éléments acquis qui ne peuvent être identifiés ni comptabilisés séparément (synergies, savoir-faire des équipes, position commerciale) ; leur durée ne peut être estimée de façon fiable, de sorte qu'un amortissement serait arbitraire. Les IFRS le maintiennent donc à son montant initial, diminué des pertes de valeur, dont l'existence est appréciée au moins chaque année [S ; F05 § 2] ; la direction n'en a constaté aucune au 31/12/2026, et aucun calcul n'est demandé.

**Erreurs fréquentes** : brevet écarté parce que TREUILLAC ne l'avait pas inscrit ; écarts retenus bruts d'impôt différé (goodwill de 1 184 000) ; frais ajoutés au prix ; goodwill complet (`JUR-G02`, `JUR-G04`).

### 1.10 b Suivi des écarts d'évaluation et écritures (2,5 pts)

**Suivi au 31/12/2026 (1 pt).**

| Élément | Écart au 01/01/2025 | 2025 | 2026 | Au 31/12/2026 |
|---|---:|---:|---:|---:|
| Brevet (900 000 / 6 = 150 000 par an) | 900 000 | – 150 000 | – 150 000 | 600 000 |
| Terrain (non amorti) | 300 000 | – | – | 300 000 |
| Stock de palans (vendu en 2025) | 120 000 | – 120 000 | – | 0 |
| Total brut | 1 320 000 | – 270 000 | – 150 000 | 900 000 |
| Impôt différé passif (25 %) | – 330 000 | + 67 500 | + 37 500 | – 225 000 |
| **Net** | **990 000** | **– 202 500** | **– 112 500** | **675 000** |

Réserves de TREUILLAC retraitées au 31/12/2026 : + 990 000 – 202 500 = **+ 787 500** ; résultat de 2026 : **– 112 500**. Le stock réévalué, vendu en 2025, est entré dans le coût des ventes consolidé de 2025 à sa juste valeur [V IFRS 10 B88 ; F05 § 13].

**C8 – Bilan, 31/12/2026 – Écarts d'évaluation de TREUILLAC** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 205 | Brevets – brevet de motorisation silencieuse | 900 000 | |
| 2111 | Terrains nus – écart d'évaluation | 300 000 | |
| RST.TREUILLAC | Résultat TREUILLAC (150 000 × 75 %) | 112 500 | |
| 2805 | Amortissements des brevets (2 × 150 000) | | 300 000 |
| IDP | Impôt différé passif (900 000 × 25 %) | | 225 000 |
| RSV.TREUILLAC | Réserves TREUILLAC – écarts nets (990 000 – 202 500) | | 787 500 |

**C8R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68111 | Dotations aux amortissements des immobilisations incorporelles | 150 000 | |
| CH_ID | Produit d'impôt différé (150 000 × 25 %) | | 37 500 |
| RES_CR | Résultat | | 112 500 |

**Réponses tolérées** : écart du stock inscrit en réserves puis sorti par une ligne distincte (effet net nul) ; écarts inscrits sur une ligne de réserves d'évaluation distincte, éliminée avec les titres.

**Erreurs fréquentes** : amortissement d'une seule année ; stock réévalué maintenu au bilan ; amortissement du brevet attribué au groupe seul (il se partage 80 / 20 avec le résultat de TREUILLAC) (`JUR-G03`, `JUR-G04`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 19, 32, 53 ; IAS 12 § 19, 66 | Brevet non comptabilisé par l'acquise ; goodwill partiel ; frais ; impôt différé | [V] | F03 § 29.2 ; F05 § 2, § 2.1 |
| IFRS 10 B88 ; règle de non-amortissement du goodwill | Suivi des écarts ; goodwill non amorti | [V] (justification : S) | F05 § 2, § 13 |

---

### 1.11 a Capitaux propres retraités de TREUILLAC (2 pts)

| Élément | Réserves | Résultat 2026 |
|---|---:|---:|
| Comptes individuels | 3 900 000 | 760 000 |
| Écarts d'évaluation nets (question 1.10 b) | + 787 500 | – 112 500 |
| Marge interne nette (question 1.9 a) | – 67 500 | – 22 500 |
| **Retraités** | **4 620 000** | **625 000** |

Capitaux propres retraités : 2 000 000 + 4 620 000 + 625 000 = **7 245 000 €** (0,5 pt par ligne de retraitement, réserves et résultat compris ensemble ; 0,5 pt pour chacun des deux totaux retraités ; le total des capitaux propres n'est pas noté à part).

### 1.11 b Partage de TREUILLAC (4,5 pts)

**Tableau de partage au 31/12/2026** (2 pts)

| Élément | Total | Groupe (80 %) | PNC (20 %) |
|---|---:|---:|---:|
| Capital | 2 000 000 | 1 600 000 | 400 000 |
| Réserves retraitées | 4 620 000 | 3 696 000 | 924 000 |
| Capitaux propres hors résultat | 6 620 000 | 5 296 000 | 1 324 000 |
| Élimination des titres | | – 6 400 000 | |
| Goodwill | | + 1 448 000 | |
| **Réserves consolidées / PNC hors résultat** | | **344 000** | **1 324 000** |
| **Résultat retraité** | **625 000** | **500 000** | **125 000** |

Vérification : les réserves du groupe (344 000 €) sont sa part des résultats accumulés depuis l'acquisition et non distribués, retraités : 80 % × (4 620 000 – (3 200 000 + 990 000)) = 80 % × 430 000. **PNC de TREUILLAC au 31/12/2026** : 1 324 000 + 125 000 = **1 449 000 €** = 20 % × 7 245 000 (0,5 pt).

**C9 – Bilan – Élimination des titres TREUILLAC, goodwill et partage (80 / 20)** (2 pts)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.TREUILLAC | Capital TREUILLAC | 2 000 000 | |
| RSV.TREUILLAC | Réserves TREUILLAC retraitées | 4 620 000 | |
| RST.TREUILLAC | Résultat TREUILLAC retraité | 625 000 | |
| EA | Goodwill de TREUILLAC | 1 448 000 | |
| 261.HERSANDE | Titres TREUILLAC | | 6 400 000 |
| RSV_G | Réserves consolidées – part du groupe (5 296 000 – 6 400 000 + 1 448 000) | | 344 000 |
| RST_G | Résultat consolidé – part du groupe (80 % × 625 000) | | 500 000 |
| RSV_M | Participations ne donnant pas le contrôle – réserves (20 % × 6 620 000) | | 1 324 000 |
| RST_M | Participations ne donnant pas le contrôle – résultat (20 % × 625 000) | | 125 000 |

**Réponses tolérées** : écriture du goodwill séparée de celle du partage ; présentation en deux écritures (titres et réserves, puis résultat).

**Erreurs fréquentes** : partage des capitaux propres individuels (6 660 000) ; goodwill partagé avec les PNC ; titres partagés entre le groupe et les PNC (`JUR-G04`).

### 1.11 c SCÈNALVE et OPTIRAMPE (1,5 pt)

**SCÈNALVE (1 pt).** Valeur d'équivalence : 50 % × (1 000 000 – 40 000 + 180 000) = **570 000 €**, à la place des titres (500 000 €) ; réserves **– 20 000 €** (50 % de la perte de 2025), résultat **+ 90 000 €** [V IAS 28 § 10 ; F05 § 4]. Aucun goodwill : SCÈNALVE a été constituée par ses associés, au pair.

**C10 – Bilan – Mise en équivalence de SCÈNALVE**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | Titres mis en équivalence – SCÈNALVE | 570 000 | |
| RSV_G | Réserves consolidées – part du groupe (50 % × – 40 000) | 20 000 | |
| 261.HERSANDE | Titres SCÈNALVE | | 500 000 |
| RST_G | Résultat consolidé – part du groupe (50 % × 180 000) | | 90 000 |

**C10R – Compte de résultat**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 90 000 | |
| QP_MEE | Quote-part du résultat des entités mises en équivalence | | 90 000 |

**OPTIRAMPE (0,5 pt).** Sa quote-part de 50 % des actifs, passifs, produits et charges étant cumulée, les titres sont éliminés contre la quote-part de son capital ; elle n'a ni réserves ni résultat (production cédée au coût) : sa contribution aux capitaux propres consolidés est nulle, et il n'y a pas de PNC.

**C11 – Bilan – Élimination des titres OPTIRAMPE**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.OPTIRAMPE | Capital OPTIRAMPE – quote-part intégrée (50 % × 800 000) | 400 000 | |
| 261.HERSANDE | Titres OPTIRAMPE | | 400 000 |

**Erreurs fréquentes** : quote-part de SCÈNALVE limitée au résultat de 2026 (titres à 590 000) ; PNC de 50 % constatées pour OPTIRAMPE (`JUR-G03`).

### 1.11 d Capitaux propres consolidés au 31/12/2026 (2,5 pts)

| Élément | € |
|---|---:|
| Capital | 9 000 000 |
| Réserves consolidées : 38 400 000 + 150 000 (C1) – 930 000 (C2) + 11 817 (C3) + 400 000 (C6) + 344 000 (TREUILLAC) – 20 000 (SCÈNALVE) | 38 355 817 |
| Autres éléments du résultat global cumulés : réserve de juste valeur 6 009 + gain actuariel de 2026 14 550 | 20 559 |
| Résultat de l'exercice : 7 200 000 + 330 000 – 52 050 – 2 226 + 19 500 – 400 000 + 500 000 + 90 000 | 7 685 224 |
| **Capitaux propres attribuables aux propriétaires de HERSANDE** | **55 061 600** |
| Participations ne donnant pas le contrôle (TREUILLAC, dont résultat 125 000) | 1 449 000 |
| **Total des capitaux propres** | **56 510 600** |

(0,5 pt pour chacune des lignes réserves, autres éléments du résultat global, résultat et PNC, et pour le total.) Contrôle global : capitaux propres individuels (54 600 000 + 6 660 000 + 800 000 + 1 140 000 = 63 200 000) – titres éliminés (7 300 000) – capitaux propres de SCÈNALVE (1 140 000) + valeur d'équivalence (570 000) – capital d'OPTIRAMPE non intégré (400 000) + retraitements nets (1 580 600, dont goodwill 1 448 000) = 56 510 600 €. Les PNC sont présentées dans les capitaux propres, séparément de ceux des propriétaires de la mère [V IFRS 10 § 22 ; F14 § 2.2].

**Réponses tolérées** : autres éléments du résultat global compris dans une ligne « réserves et autres éléments » si leur montant est donné ; écarts actuariels antérieurs présentés parmi les autres éléments cumulés, si le transfert prévu par le manuel est signalé.

**Erreurs fréquentes** : goodwill oublié dans les réserves (réserves – 1 104 000 au titre de TREUILLAC) ; dividende éliminé du résultat sans contrepartie en réserves ; PNC présentées hors des capitaux propres (`JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 b), B94 ; IFRS 3 § 19, 32 | Élimination des titres, goodwill partiel, PNC | [V] | F05 § 2.1, § 3 ; F14 § 2.2 |
| IAS 28 § 10 ; IFRS 11 § 20, 24 | Mise en équivalence ; activité conjointe | [V] | F05 § 4 ; F03 § 3 |

---

### 1.12 a État du résultat net et des autres éléments du résultat global de 2026 (4,25 pts)

| Extrait (en euros) | Montant |
|---|---:|
| Chiffre d'affaires | 186 000 000 |
| Achats consommés | – 84 300 000 |
| Charges de personnel | – 58 900 000 |
| Charges externes | – 24 100 000 |
| Impôts et taxes | – 1 900 000 |
| Dotations aux amortissements et aux provisions | – 5 600 000 |
| **Résultat opérationnel** | **11 200 000** |
| Produits financiers (dont profit de cession des obligations 12 018) | 412 224 |
| Charges financières | – 1 292 000 |
| Quote-part du résultat de la coentreprise SCÈNALVE | 90 000 |
| Impôt sur les résultats | – 2 600 000 |
| **Résultat net de l'ensemble consolidé** | **7 810 224** |
| – attribuable aux propriétaires de HERSANDE | 7 685 224 |
| – attribuable aux participations ne donnant pas le contrôle | 125 000 |
| *Éléments qui ne seront pas reclassés en résultat net* | |
| Réévaluation du passif d'indemnités de fin de carrière (gain actuariel) | 19 400 |
| Impôt sur ces éléments | – 4 850 |
| *Éléments qui seront reclassés en résultat net* | |
| Obligations à la juste valeur par les autres éléments du résultat global : variation de juste valeur de 2026 | 9 786 |
| Ajustement de reclassement en résultat (obligations vendues) | – 12 018 |
| Impôt sur ces éléments | + 558 |
| **Autres éléments du résultat global, nets d'impôt** | **12 876** |
| **Résultat global de l'exercice** | **7 823 100** |
| – attribuable aux propriétaires de HERSANDE | 7 698 100 |
| – attribuable aux participations ne donnant pas le contrôle | 125 000 |

**Barème.** Quote-part de SCÈNALVE sur sa ligne et résultat net de 7 810 224 € (égal au résultat consolidé de la question 1.11 d augmenté de la part des PNC) : 1 pt ; répartition du résultat net : 0,5 pt ; éléments non reclassés (gain actuariel et son impôt) : 0,75 pt ; éléments reclassés, avec l'ajustement de reclassement et l'impôt (– 2 232 × 25 % = – 558, d'où + 558) : 1,25 pt ; total des autres éléments, résultat global et sa répartition : 0,75 pt.

L'état présente le résultat net, les autres éléments du résultat global et le résultat global, chacun attribué aux propriétaires de la mère et aux PNC [V IAS 1 § 81A, 81B ; IFRS 10 B94 ; F14 § 2.3] ; la quote-part du résultat des coentreprises mises en équivalence est un poste minimal [V IAS 1 § 82] ; les autres éléments sont classés en éléments qui ne seront pas reclassés et éléments qui le seront [V § 82A], présentés avant impôt avec l'impôt de chaque groupe, comme le prévoit le manuel [V § 91] ; l'**ajustement de reclassement** (12 018 €) est présenté et déduit des autres éléments de la période pour éviter de compter deux fois le gain, déjà inclus dans le résultat net [V § 7, 92, 93]. Tous les autres éléments concernent HERSANDE : ils reviennent en totalité aux propriétaires de la mère.

**Réponses tolérées** : présentation des autres éléments nets d'impôt (– 1 674 et + 14 550) avec l'ajustement de reclassement indiqué dans le texte ; présentation en deux états (état du résultat net, puis état du résultat global commençant par le résultat net) ; état présenté à partir du résultat net si la quote-part de SCÈNALVE est ajoutée aux soldes de l'annexe.

**Erreurs fréquentes** : quote-part de SCÈNALVE omise (résultat net 7 720 224) ; gain actuariel classé parmi les éléments recyclables ; réévaluation des obligations présentée sans le reclassement (+ 9 786 seulement) ; résultat global attribué en partie aux PNC pour des éléments de la mère (`JUR-F07`).

### 1.12 b Et en règlement ANC ? (0,75 pt)

En règlement ANC n° 2020-01, les états de synthèse consolidés sont le bilan et le compte de résultat, complétés par l'annexe ; le règlement ne connaît ni autres éléments du résultat global ni résultat global [V art. 111-4 ; F14 § 1.1, § 7 point 1] : l'**état disparaîtrait** ; le compte de résultat consolidé s'arrêterait au résultat net, et les variations directes des capitaux propres seraient décrites dans l'analyse de la variation des capitaux propres de l'annexe [V art. 282-26]. Les placements et les indemnités de fin de carrière suivraient alors les règles nationales, sans réserve de juste valeur (S).

**Réponses tolérées** : mention du seul compte de résultat consolidé, sans l'annexe (0,5 pt).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 7, 81A, 81B, 82, 82A, 91, 92, 93 ; IFRS 10 B94 | Structure de l'état, attribution, reclassement | [V] | F14 § 2.3 |
| Règlement ANC n° 2020-01, art. 111-4, 282-26 | États de synthèse ANC ; variation des capitaux propres dans l'annexe | [V] | F14 § 1.1, § 7 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification de l'opération, distinction avec une fusion simplifiée et une liquidation amiable, date d'enregistrement, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2,5 |
| 2.2 Régime de faveur : conséquences pour les deux sociétés, sort fiscal du mali technique et du vrai mali | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 1,5 |
| 2.3 Contrôle commun, valeur comptable, réponse au directeur financier, ce que traduit le mali technique | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.4 Actif net transmis, composition, absence de provision pour impôts | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3 |
| 2.5 Mali, mali technique et vrai mali, analyse, affectation au prorata | `1.2.e` Calculer et analyser le boni ou mali de fusion | 5,5 |
| 2.6 a) ORZÉLIS : transmission du patrimoine, droits de l'associée unique | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1 |
| 2.6 b) ROUVIÉRAC : réception des actifs et des dettes | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1,5 |
| 2.6 c) ROUVIÉRAC : dépréciation des titres, annulation, mali technique | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.7 Dette réciproque et frais de l'opération | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 1,5 |
| 2.8 ROUVIÉRAC au 31/12/2027 : suivi du mali technique | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.9 Note à Mme ROUVIÉRAC | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2,5 |
| **Total** | | **25** |

---

### 2.1 Qualification de l'opération, date et référentiel (2,5 pts)

- *Qualification (1 pt).*
  - ROUVIÉRAC, personne morale, détient la **totalité des actions** d'ORZÉLIS (annexe 2.1). Associée unique, elle décide la **dissolution d'une société dont toutes les actions sont réunies en une seule main** : la dissolution entraîne la **transmission universelle du patrimoine** d'ORZÉLIS à ROUVIÉRAC, **sans qu'il y ait lieu à liquidation** ; les créanciers peuvent faire opposition, et la transmission n'a lieu qu'à l'issue du délai d'opposition (trente jours) [V C. civ. art. 1844-5, F01 § 1, F02 § 1]. C'est une **transmission universelle de patrimoine** (TUP), ou dissolution par confusion de patrimoine (0,5).
  - Tout le patrimoine passe à ROUVIÉRAC dans l'état où il se trouve : terrain, bâtiment, chaînes de zingage, actions CADORIS, stocks, créances, trésorerie, mais aussi l'emprunt, les autres dettes et les obligations non inscrites au bilan (indemnités de fin de carrière). **L'associée unique ne reçoit aucune action nouvelle** : ses 8 000 actions ORZÉLIS disparaissent et l'actif net reçu les remplace dans son bilan. Le plan comptable général range cette confusion de patrimoine parmi les opérations du titre VII [V PCG art. 710-1 et 710-2, F01 § 1] (0,5).
- *Différence avec une fusion simplifiée par absorption (0,5 pt).* La fusion repose sur un **traité** arrêté par les deux sociétés, qui fixe les conditions de l'opération et peut fixer sa date d'effet dans les limites légales ; lorsque l'absorbante détient en permanence toutes les actions de l'absorbée, la fusion est simplifiée [V C. com. L. 236-11 et L. 236-4, F01 § 1]. La TUP résulte de la **seule décision de l'associée unique**, sans traité, et le patrimoine n'est transmis qu'à l'expiration du délai d'opposition des créanciers. Dans les deux cas, ROUVIÉRAC enregistre l'opération à la valeur comptable et annule ses titres avec un boni ou un mali selon les mêmes règles [V PCG art. 760-1 et 760-2, F01 § 1] : c'est pourquoi Mme ROUVIÉRAC entend parler des deux.
- *Différence avec une liquidation amiable (0,5 pt).* Dans une liquidation, un liquidateur **réalise les actifs** (vente du bâtiment, des machines, des actions CADORIS), **paie les dettes** avec le produit des ventes, puis l'associée reçoit le boni de liquidation en numéraire ou en nature ; l'activité de l'atelier s'arrête. La TUP évite ces opérations : les actifs et les dettes passent **ensemble** à ROUVIÉRAC, qui continue d'exploiter l'atelier. C'est ce que souhaite Mme ROUVIÉRAC, qui ne veut rien vendre pour payer les dettes d'ORZÉLIS.
- *Date et référentiel (0,5 pt).* ROUVIÉRAC enregistre l'opération le **1er avril 2027**, date de la transmission, sur la base des comptes d'ORZÉLIS au 31 mars 2027 : le code civil ne prévoyant **aucun effet antérieur** pour ces opérations, le plan comptable général exclut d'en remonter la date [V PCG art. 760-3, F01 § 1 et § 2.4]. L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **plan comptable général, livre II, titre VII** (règlement ANC n° 2014-03 modifié) [V PCG art. 710-1, 720-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur et sort fiscal du mali (1,5 pt)

- *Régime applicable (0,25 pt).* Les deux sociétés sont soumises à l'IS [V CGI art. 210 C-1, F02 § 1]. Fiscalement, la dissolution sans liquidation d'une filiale par son associée unique est une **fusion** : elle relève du régime spécial des fusions, qui s'applique sauf option pour le droit commun ; ce n'est pas un régime optionnel propre à la TUP [V CGI art. 210-0 A, I, 1° et 3°, F02 § 1 et Corrections du 22/10/2026, point 3]. La décision le retient (annexe 2.3).
- *ORZÉLIS (0,25 pt).* Les **plus-values latentes** sur les éléments transmis (1 200 000 € : terrain 240 000 €, bâtiment 480 000 €, actions CADORIS 480 000 €) **ne sont pas imposées** [V CGI art. 210 A-1, F02 § 2]. Son **bénéfice du 1er janvier au 31 mars 2027** est imposé, quel que soit le régime [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] : l'impôt correspondant figure dans ses dettes fiscales, reprises par ROUVIÉRAC. ORZÉLIS n'a aucun déficit (annexe 2.3) : la question de leur transfert ne se pose pas.
- *ROUVIÉRAC (0,5 pt).* Elle reprend les éléments à leurs valeurs comptables, égales à leurs valeurs fiscales (annexe 2.4), et respecte les engagements du régime [V CGI art. 210 A-3, F02 § 4] :
  - plus-value de cession future du **terrain** et des **actions CADORIS**, immobilisations non amortissables, calculée d'après leur valeur fiscale chez ORZÉLIS (180 000 € et 150 000 €) [V 210 A-3 c] ;
  - **bâtiment** et **machines** : aucune plus-value n'est constatée, ROUVIÉRAC poursuit les amortissements sur les valeurs d'ORZÉLIS (réintégration de 210 A-3 d sans objet) ; **stocks** repris à leur valeur fiscale (240 000 €) [V 210 A-3 e] ; aucune provision ni aucun produit dont l'imposition aurait été différée (210 A-3 a et b sans objet).
- *Sort fiscal du mali (0,5 pt).*
  - **Mali technique** (1 050 000 €, 2.5) : son inscription à l'actif ne peut donner lieu à **aucune déduction ultérieure** ; l'amortissement de la quote-part affectée au bâtiment, la dépréciation de celle du terrain et la sortie du mali lors de la cession du terrain ou des actions CADORIS ne diminuent pas le résultat imposable : ils sont **réintégrés** (105 750 € en 2027, 2.8) [V CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 130 et 150, F02 § 2 ter] (0,25).
  - **Vrai mali** (650 000 €) : la perte est réelle (actions achetées en 2022 à des tiers dans des conditions normales, annexe 2.6, actif net réel de 2 950 000 € inférieur au prix de 3 600 000 €) ; les actions ORZÉLIS étant des titres de participation détenus **depuis plus de deux ans** (1er juillet 2022), elle est traitée comme une **moins-value à long terme** [V BOI-IS-FUS-10-50-20 § 50 et 60, F02 § 2 ter]. Elle n'est déductible que par compensation avec des plus-values à long terme de la même catégorie : ROUVIÉRAC n'en réalise aucune en 2027 (annexe 2.6), les 650 000 € **ne diminuent pas** son résultat imposable [V CGI art. 219, I, a quinquies, F02 § 2 ter] (0,25).

---

### 2.3 Mode d'évaluation et réponse au directeur financier (2 pts)

- *Situation de contrôle (0,5 pt).* ROUVIÉRAC détient 100 % des droits de vote d'ORZÉLIS et en désigne seule le président (annexe 2.1) : elle la **contrôle de manière exclusive** avant l'opération [V PCG art. 741-2, F01 § 2.1]. Une des sociétés participantes contrôlant l'autre, l'opération est réalisée **sous contrôle commun** [V PCG art. 741-1, annexe 2.8] ; le contrôle s'apprécie au niveau des personnes morales, peu importe que la famille ROUVIÉRAC soit derrière ROUVIÉRAC.
- *Valeur comptable obligatoire (0,75 pt).* Les opérations de confusion de patrimoine sont **toujours** réalisées entre sociétés sous contrôle commun : les actifs et passifs de la société dissoute sont **toujours** transmis à leur **valeur comptable** [V PCG art. 743-1 et 760-1, F01 § 2.3 et § 2.4] (0,5). Il n'y a ni prise de contrôle ni changement de contrôle : réévaluer les actifs reviendrait à constater, sans transaction avec un tiers, des plus-values que l'opération ne réalise pas, y compris la hausse des actions CADORIS postérieure au prix payé en 2022. L'exception de l'actif net comptable insuffisant ne peut pas jouer : ROUVIÉRAC n'émet aucune action, il n'y a **aucun capital à libérer**, et le texte écarte d'ailleurs cette exception pour les confusions de patrimoine [V PCG art. 743-3, F01 § 2.4] (0,25). **La proposition de M. Paul ROUVIÉRAC ne peut pas être retenue** : les actions CADORIS entrent au bilan de ROUVIÉRAC pour 150 000 €, leur valeur dans les comptes d'ORZÉLIS.
- *Ce que traduira le mali technique (0,75 pt).* ROUVIÉRAC a payé, en 2022, des actions dont le prix comprenait des plus-values latentes absentes de l'actif net comptable. À l'annulation des titres, la part du prix qui correspond à ces plus-values (après déduction du passif non comptabilisé) apparaît à l'actif sous la forme d'un **mali technique**, affecté aux actifs concernés : terrain et bâtiment (compte 2187), actions CADORIS (compte 278) (2.5). Le mali ne réévalue pas les actifs : il est plafonné à ce que ROUVIÉRAC a payé (1 050 000 € pour 1 200 000 € de plus-values), il suit le sort de chaque actif (amortissement, dépréciation, sortie) et il n'est pas déductible. Les actions CADORIS figureront pour 150 000 € + 420 000 € de mali = 570 000 €, moins que leur valeur réelle (630 000 €).

---

### 2.4 Actif net transmis (3 pts)

- *Montant (1 pt).* Actif (valeurs nettes comptables) 3 660 000 € – dettes 1 760 000 € = **1 900 000 €**, égal aux capitaux propres d'ORZÉLIS (800 000 + 80 000 + 920 000 + 100 000) (0,5). Il **comprend le bénéfice du premier trimestre 2027** (100 000 €), la transmission ayant lieu le 1er avril 2027 sur la base des comptes du 31 mars. ORZÉLIS n'ayant ni provisions réglementées ni subvention d'investissement, rien n'est à reconstituer chez ROUVIÉRAC. La totalité de l'actif net correspond aux actions détenues par ROUVIÉRAC : elle n'est pas rémunérée (0,5).
- *Composition (1 pt).* Chaque élément est repris pour sa valeur dans les comptes d'ORZÉLIS [V PCG art. 744-2, F01 § 3.2], **valeurs d'origine, amortissements et dépréciations compris** [V BOI-IS-FUS-10-20-40-20 § 170 à 180, F01 § 3.2] (0,5) :

| Élément | Brut | Amortissements | Net |
|---|---:|---:|---:|
| Terrain de l'atelier | 180 000 | | 180 000 |
| Bâtiment de l'atelier | 1 350 000 | 450 000 | 900 000 |
| Chaînes de zingage et autres matériels | 2 100 000 | 840 000 | 1 260 000 |
| Actions CADORIS (titres de participation) | 150 000 | | 150 000 |
| Stocks de matières | 240 000 | | 240 000 |
| Clients (dont 96 000 sur ROUVIÉRAC) | 520 000 | | 520 000 |
| Disponibilités | 410 000 | | 410 000 |
| Emprunt, fournisseurs, dettes sociales et fiscales | | | – 1 760 000 |
| **Actif net transmis** | | | **1 900 000** |

  Les **indemnités de fin de carrière** (150 000 €) n'y figurent pas : ORZÉLIS ne les comptabilise pas, et ROUVIÉRAC, qui ne provisionne pas non plus les siennes, n'a pas à harmoniser cette méthode [V PCG art. 744-3, F01 § 3.2] ; elles seront mentionnées dans l'annexe de ROUVIÉRAC et déduites dans le calcul du mali technique (2.5) (0,5).
- *Absence de provision pour impôts (1 pt).* La provision pour impôts intégrée à l'apport traduit l'impôt latent sur les plus-values **inscrites** dans les apports évalués à la valeur réelle, au-dessus de la valeur fiscale des biens, lorsque le régime de faveur les exonère au moment de l'opération [V F01 § 3.3] (0,5). Ici, les éléments sont repris à leur **valeur comptable**, égale à leur **valeur fiscale** (annexe 2.4) : aucune plus-value n'est inscrite, il n'existe aucun écart entre valeurs comptables et fiscales, donc aucun impôt différé à constater. L'imposition différée des plus-values latentes est assurée par les engagements de ROUVIÉRAC (valeurs fiscales d'ORZÉLIS, 2.2), et le mali technique, non déductible, ne crée aucune base d'impôt (0,5).

---

### 2.5 Mali, mali technique et vrai mali, affectation (5,5 pts)

- *Mali (0,75 pt).* Valeur comptable des titres : 3 600 000 €, coût d'achat du 1er juillet 2022 (frais en charges, aucune dépréciation, annexe 2.6). Actif net reçu à hauteur de la participation (100 %) – valeur comptable des titres : 1 900 000 – 3 600 000 = **– 1 700 000 €**, soit un **mali de 1 700 000 €** [V PCG art. 745-3, F01 § 5.3].
- *Éléments retenus (1 pt).* Le terrain, le bâtiment et les actions CADORIS sont conservés ; aucun n'est destiné à être revendu à brève échéance (annexe 2.5) : leurs plus-values latentes sont retenues pour leur **montant brut** (0,5). Les machines et les stocks n'ont pas de plus-value ; l'expert ne reconnaît **aucun fonds commercial**. Les **indemnités de fin de carrière** sont un passif que l'absorbée n'a pas comptabilisé faute d'obligation comptable : elles sont **déduites** [V PCG art. 745-4, annexe 2.8, F01 § 5.3] (0,5).

| Élément | Valeur réelle | Valeur nette comptable | Plus-value latente (passif) |
|---|---:|---:|---:|
| Terrain de l'atelier | 420 000 | 180 000 | 240 000 |
| Bâtiment de l'atelier | 1 380 000 | 900 000 | 480 000 |
| Actions CADORIS | 630 000 | 150 000 | 480 000 |
| *Total des plus-values latentes* | | | *1 200 000* |
| Indemnités de fin de carrière non provisionnées | | | – 150 000 |
| **Mali technique** | | | **1 050 000** |

- *Mali technique et vrai mali (1 pt).* Mali technique, à hauteur de la participation (100 %) : 1 200 000 – 150 000 = **1 050 000 €** (0,5). **Vrai mali** : 1 700 000 – 1 050 000 = **650 000 €** ; il correspond à une **dépréciation de la participation**, comptabilisée dans le **résultat financier** de l'exercice de l'opération [V PCG art. 745-4, F01 § 5.3] (0,5).
- *Ce que révèle le vrai mali (1 pt).* La valeur d'ORZÉLIS au 1er avril 2027 est son actif net comptable augmenté des plus-values latentes et diminué du passif non comptabilisé (annexe 2.5) : 1 900 000 + 1 200 000 – 150 000 = **2 950 000 €**, soit 368,75 € par action, contre 450 € payés en 2022 (0,5). Contrôle : 3 600 000 – 2 950 000 = 650 000 €. ROUVIÉRAC a payé en 2022 une rentabilité (un fonds commercial) que la perte du principal client tiers a fait disparaître ; une fois le plan de reconquête abandonné, rien ne justifie plus cette part du prix : elle n'est rattachable à aucun actif et constitue une **perte**, à constater en charges et non à l'actif (0,5).
- *Affectation (1,75 pt).*
  - Le mali technique (1 050 000 €) est **inférieur** à la somme des plus-values latentes, estimées de manière fiable, sur les actifs identifiés hors fonds commercial (1 200 000 €), parce que le passif non comptabilisé en a été déduit : il est affecté **au prorata** de ces plus-values, soit 1 050 000 / 1 200 000 = **7/8 (87,5 %)** de chacune [V PCG art. 745-5, F01 § 5.4] (0,5).
  - Chaque quote-part est inscrite dans le compte propre à la catégorie de l'actif : actifs corporels (terrain et bâtiment) au compte 2187, actifs financiers (actions CADORIS) au compte **278** [V PCG art. 745-6, F01 § 5.4] (0,5).

| Actif | Calcul | Mali affecté | Compte |
|---|---|---:|---|
| Terrain de l'atelier | 240 000 × 7/8 | 210 000 | 2187 Mali de fusion sur actifs corporels |
| Bâtiment de l'atelier | 480 000 × 7/8 | 420 000 | 2187 Mali de fusion sur actifs corporels |
| Actions CADORIS | 480 000 × 7/8 | 420 000 | 278 Mali de fusion sur actifs financiers |
| **Total** | | **1 050 000** | |

  Montants exacts (0,75).

---

### 2.6 Écritures du 1er avril 2027 (4,5 pts)

**a) ORZÉLIS (1 pt)**

**S1 — Transmission du patrimoine (0,5 pt).** ORZÉLIS constate une créance sur ROUVIÉRAC et sort ses actifs et ses dettes pour leur valeur comptable.

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – ROUVIÉRAC, patrimoine transmis | 1 900 000 | |
| 2813 Amortissements des constructions (bâtiment de l'atelier) | 450 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 840 000 | |
| 164 Emprunts auprès des établissements de crédit | 1 100 000 | |
| 401 Fournisseurs | 330 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 190 000 | |
| 44 État et autres collectivités publiques | 140 000 | |
| 211 Terrains | | 180 000 |
| 2131 Bâtiments | | 1 350 000 |
| 2154 Matériels industriels | | 2 100 000 |
| 261 Titres de participation (actions CADORIS) | | 150 000 |
| 31 Matières premières et fournitures | | 240 000 |
| 411 Clients (dont ROUVIÉRAC 96 000) | | 520 000 |
| 512 Banques | | 410 000 |
| **Total** | **4 950 000** | **4 950 000** |

**S2 et S3 — Droits de l'associée unique (0,5 pt).** Les capitaux propres reviennent à ROUVIÉRAC, seule associée ; ses droits s'éteignent avec la transmission : elle ne reçoit aucune action nouvelle.

| S2 — Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 800 000 | |
| 1061 Réserve légale | 80 000 | |
| 1068 Autres réserves | 920 000 | |
| 120 Résultat de l'exercice (période du 01/01 au 31/03/2027) | 100 000 | |
| 456 Associés – Opérations sur le capital (ROUVIÉRAC, 100 %) | | 1 900 000 |

| S3 — Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (ROUVIÉRAC) | 1 900 000 | |
| 467 Divers comptes débiteurs – ROUVIÉRAC, patrimoine transmis | | 1 900 000 |

Tous les comptes d'ORZÉLIS sont soldés. Les comptes 456 et 467 relèvent d'une convention de rédaction : le plan comptable général ne donne pas d'écriture pour la société qui disparaît [F01 § 9].

**b) ROUVIÉRAC : réception des actifs et des dettes (1,5 pt)**

**S5.** Valeurs d'origine et amortissements repris (0,5) ; tous les éléments d'actif, dont les actions CADORIS et la créance de 96 000 € sur ROUVIÉRAC elle-même, éteinte en 2.7 (0,5) ; toutes les dettes et crédit du compte d'apport pour l'actif net transmis (0,5).

| Compte | Débit | Crédit |
|---|---:|---:|
| 211 Terrains (terrain de l'atelier) | 180 000 | |
| 2131 Bâtiments (bâtiment de l'atelier), valeur d'origine | 1 350 000 | |
| 2154 Matériels industriels (chaînes de zingage), valeur d'origine | 2 100 000 | |
| 261 Titres de participation (actions CADORIS, 12 %) | 150 000 | |
| 31 Matières premières et fournitures | 240 000 | |
| 411 Clients | 520 000 | |
| 512 Banques | 410 000 | |
| 2813 Amortissements des constructions | | 450 000 |
| 2815 Amortissements des installations, matériel et outillage industriels | | 840 000 |
| 164 Emprunts auprès des établissements de crédit | | 1 100 000 |
| 401 Fournisseurs | | 330 000 |
| 43 Sécurité sociale et autres organismes sociaux | | 190 000 |
| 44 État et autres collectivités publiques | | 140 000 |
| 4561 Associés – Comptes d'apport en société (actif net transmis) | | 1 900 000 |
| **Total** | **4 950 000** | **4 950 000** |

**c) ROUVIÉRAC : dépréciation, annulation des actions ORZÉLIS et mali technique (2 pts)**

**S4 — Vrai mali (0,5 pt).** La part du mali qui n'est pas technique est une dépréciation des titres, constatée dans le résultat financier [V PCG art. 745-4, F01 § 5.3 et § 9] : les titres sont ramenés à 2 950 000 €.

| Compte | Débit | Crédit |
|---|---:|---:|
| 68662 Dotations pour dépréciation des éléments financiers – immobilisations financières | 650 000 | |
| 2961 Dépréciations des titres de participation (actions ORZÉLIS) | | 650 000 |

**S6 — Annulation des titres et mali technique (1,5 pt).** Aucune action n'est émise : l'actif net reçu, non rémunéré, solde le compte d'apport (0,25) ; les titres sont annulés pour leur valeur brute et leur dépréciation (0,25) ; le mali technique est inscrit par catégorie d'actifs : 2187 pour le terrain et le bâtiment, 278 pour les actions CADORIS (0,75) ; équilibre : 1 900 000 + 650 000 + 1 050 000 = 3 600 000 (0,25) [V PCG art. 745-3 à 745-6, F01 § 5 et § 9].

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société | 1 900 000 | |
| 2961 Dépréciations des titres de participation (actions ORZÉLIS) | 650 000 | |
| 2187 Mali de fusion sur actifs corporels (terrain de l'atelier) | 210 000 | |
| 2187 Mali de fusion sur actifs corporels (bâtiment de l'atelier) | 420 000 | |
| 278 Mali de fusion sur actifs financiers (actions CADORIS) | 420 000 | |
| 261 Titres de participation (8 000 actions ORZÉLIS) | | 3 600 000 |
| **Total** | **3 600 000** | **3 600 000** |

La détention de la totalité des actions change la structure des écritures : ni compte 101 ni compte 1042, un compte d'apport soldé uniquement par l'annulation des titres, et un écart d'annulation réparti entre une charge (vrai mali) et un actif (mali technique).

---

### 2.7 Dette réciproque et frais de l'opération (1,5 pt)

**S7 — Dette envers ORZÉLIS (0,75 pt).** ROUVIÉRAC reçoit dans le patrimoine d'ORZÉLIS la créance de 96 000 € sur elle-même (S5) et doit toujours ces 96 000 € au compte 401 : elle devient à la fois créancière et débitrice de la même obligation, qui est **éteinte par confusion** [V C. civ. art. 1349, F01 § 8] (0,5). La créance et la dette sont soldées l'une par l'autre, sans effet sur le résultat ni sur la trésorerie (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (ORZÉLIS, factures de zingage de mars 2027) | 96 000 | |
| 411 Clients (créance d'ORZÉLIS sur ROUVIÉRAC, reçue) | | 96 000 |

**S8 — Frais de l'opération (0,75 pt).** Les frais d'une fusion ou d'une opération assimilée peuvent être inscrits en frais d'établissement ou imputés sur les primes d'émission et de fusion ; à défaut, ils sont comptabilisés en charges [V PCG art. 212-9, F01 § 7]. ROUVIÉRAC n'émet aucune action, ne constate donc aucune prime de fusion, n'a aucune autre prime et n'inscrit pas de frais d'établissement (annexe 2.6) : les 36 000 € sont des **charges** de 2027 (0,5). Ils sont déductibles : 9 000 € d'impôt économisé (0,25 avec l'écriture).

| Compte | Débit | Crédit |
|---|---:|---:|
| 6226 Honoraires | 36 000 | |
| 512 Banques | | 36 000 |

Aucune provision réglementée n'est à reconstituer : ORZÉLIS n'en a pas (annexe 2.4).

---

### 2.8 Suivi du mali technique au 31 décembre 2027 (2 pts)

Chaque quote-part du mali suit l'actif auquel elle est affectée : amortie à son rythme, dépréciée si la valeur actuelle de l'actif devient inférieure à sa valeur nette comptable augmentée du mali, la dépréciation étant imputée en priorité sur le mali [V PCG art. 745-7 et 745-8, F01 § 5.5 ; annexe 2.8]. Le programme limite ce suivi à la clôture de l'exercice de l'opération.

**S9 — Mali affecté au bâtiment (0,75 pt).** Le bâtiment, mis en service le 1er avril 2017 pour 30 ans, a encore **20 ans** à courir au 1er avril 2027 (450 000 = 1 350 000 × 10 / 30) ; ROUVIÉRAC poursuit le plan d'ORZÉLIS. La quote-part du mali s'amortit au même rythme : 420 000 / 20 × 9 / 12 = **15 750 €** pour les neuf mois d'avril à décembre 2027.

| Compte | Débit | Crédit |
|---|---:|---:|
| 68112 Dotations aux amortissements des immobilisations corporelles | 15 750 | |
| 28187 Amortissement du mali de fusion sur actifs corporels (bâtiment) | | 15 750 |

**S10 — Mali affecté au terrain (0,75 pt).** Valeur actuelle 300 000 € < valeur nette comptable 180 000 € + mali 210 000 € = 390 000 € : dépréciation de **90 000 €**, imputée **en priorité sur le mali** (90 000 € ≤ 210 000 €) ; le terrain lui-même n'est pas déprécié (sa valeur actuelle dépasse 180 000 €).

| Compte | Débit | Crédit |
|---|---:|---:|
| 68162 Dotations pour dépréciations des immobilisations corporelles | 90 000 | |
| 29187 Dépréciation du mali de fusion sur actifs corporels (terrain) | | 90 000 |

- *Actions CADORIS (0,25 pt).* Valeur actuelle 680 000 € > 150 000 € + 420 000 € = 570 000 € : aucune dépréciation ; les actions ne s'amortissent pas, le mali qui leur est affecté non plus. Il restera à l'actif jusqu'à leur cession, où il sortira avec elles.
- *Fiscalité (0,25 pt).* Les 105 750 € de S9 et S10 sont **réintégrés** au résultat fiscal de 2027 (2.2). Au 31 décembre 2027, le mali technique net s'élève à **944 250 €** : terrain 120 000 €, bâtiment 404 250 €, actions CADORIS 420 000 €. ROUVIÉRAC amortit par ailleurs le bâtiment lui-même (1 350 000 / 30 × 9 / 12 = 33 750 €), écriture courante qui n'est pas demandée.

---

### 2.9 Note à Mme ROUVIÉRAC, présidente de ROUVIÉRAC (2,5 pts)

*Objet : effets de la dissolution sans liquidation d'ORZÉLIS sur les comptes de ROUVIÉRAC et sur ses partenaires.*

- *Bilan (1 pt).*
  - *Au 1er avril 2027, juste après l'opération* : les **actions ORZÉLIS** (3 600 000 €) disparaissent. À leur place entrent les actifs d'ORZÉLIS (immobilisations corporelles nettes 2 340 000 €, actions CADORIS 150 000 €, stocks 240 000 €, créances sur les tiers 424 000 €, trésorerie 410 000 €), ses dettes (1 760 000 €, dont l'emprunt de 1 100 000 €) et le **mali technique** (1 050 000 € : 630 000 € en immobilisations corporelles, 420 000 € en immobilisations financières). La dette de 96 000 € envers ORZÉLIS s'éteint.
  - Les **capitaux propres** passent de 6 900 000 € à **6 214 000 €** (vrai mali 650 000 €, frais 36 000 €), 6 223 000 € compte tenu de l'impôt économisé sur les frais ; aucune action n'est émise et le capital reste de 1 500 000 €.
  - Le total du bilan passe de 14 200 000 € à **15 178 000 €**. Les emprunts passent de 3 600 000 € à **4 700 000 €**, soit 0,76 fois les capitaux propres (0,52 avant).
- *Résultat de 2027 (0,75 pt).* Vrai mali (charge financière) – 650 000 € ; frais – 36 000 € ; amortissement du mali du bâtiment – 15 750 € ; dépréciation du mali du terrain – 90 000 € : **– 791 750 € avant impôt**. Seuls les frais sont déductibles (9 000 € d'impôt économisé) : incidence de **– 782 750 €** après impôt, sans effet sur la trésorerie autre que le paiement des frais. Ces charges traduisent surtout la perte de valeur d'ORZÉLIS depuis 2022 ; à compter du 1er avril, le résultat de l'atelier entre dans celui de ROUVIÉRAC.
- *Enjeux pour les partenaires (0,75 pt).*
  - **Créanciers d'ORZÉLIS** : ils ont pu faire opposition pendant le délai légal ; aucun ne l'a fait. Leur débiteur est désormais ROUVIÉRAC, dont le patrimoine est plus large (capitaux propres de 6,2 M€), mais qui porte aussi ses propres dettes.
  - **Banque prêteuse d'ORZÉLIS** : son emprunt de 1 100 000 € est dû par ROUVIÉRAC, dont l'endettement augmente ; elle réexaminera ses garanties et les ratios suivis.
  - **Clients tiers de l'atelier** : leurs commandes sont exécutées par ROUVIÉRAC, qui reprend les droits et obligations d'ORZÉLIS ; certains pourraient hésiter à confier leurs pièces à un négociant en fixations, alors que l'atelier a déjà perdu son principal client tiers.
  - **Administration fiscale** : le régime de faveur reporte l'imposition des plus-values d'ORZÉLIS (1 200 000 €) : à la cession du terrain ou des actions CADORIS, sur leurs valeurs fiscales (180 000 € et 150 000 €), et par la poursuite des amortissements du bâtiment sur les valeurs d'ORZÉLIS ; les charges liées au mali (105 750 € en 2027) sont réintégrées, et le vrai mali ne réduit pas l'impôt de 2027.

---

### Réponses tolérées
- **2.1** : TUP qualifiée par la seule réunion des actions et la transmission sans liquidation, si la date du 1er avril 2027 est justifiée par l'expiration du délai d'opposition ; distinction avec la fusion simplifiée limitée à l'existence d'un traité, si l'identité des écritures de ROUVIÉRAC est mentionnée.
- **2.2** : sort du vrai mali présenté comme une moins-value à long terme non imputable, sans le détail des conditions de la perte réelle.
- **2.4** : composition présentée en valeurs nettes, si les valeurs d'origine et les amortissements sont repris dans l'écriture S5.
- **2.5** : coefficient de prorata exprimé en pourcentage (87,5 %) ; vrai mali calculé directement (3 600 000 – 2 950 000).
- **2.6** : S2 et S3 réunies (débit des capitaux propres, crédit 467) ; S4 et S6 réunies (débit 68662 de 650 000 € dans l'écriture d'annulation, sans passer par le compte 2961), si le vrai mali est présenté comme une dépréciation des titres en résultat financier ; S5 et S6 réunies, sans le compte 4561 ; amortissements portés sur les sous-comptes 28131 et 28154 ; dotation au compte 6866 ; actions CADORIS reçues au compte 271 Titres immobilisés avec un intitulé explicite (le mali reste au compte 278).
- **2.7** : dette réciproque éteinte dans l'écriture de réception (créance de 96 000 € non reprise et dette 401 soldée), si l'extinction par confusion est expliquée.
- **2.8** : dépréciation du mali du terrain au compte 6816 ; amortissement calculé en jours, si le résultat est arrondi à l'euro.
- **2.9** : bilan présenté au 31 décembre 2027 compte tenu des seules écritures liées à l'opération (capitaux propres 6 108 250 €, ou 6 117 250 € après l'impôt économisé sur les frais ; mali technique net 944 250 €), si la date est indiquée.

### Erreurs fréquentes (rapports du jury)
- `JUR-R02` Mali mal calculé ou non analysé : mali présenté comme entièrement technique (1 700 000 €), au-delà des plus-values ; indemnités de fin de carrière oubliées (mali technique de 1 200 000 €, vrai mali de 500 000 €, aucune nécessité de prorata) ; plus-values retenues nettes d'impôt alors que les actifs sont conservés (900 000 €, puis 750 000 €) ; mali affecté plus-value par plus-value jusqu'à épuisement au lieu du prorata ; vrai mali affecté au fonds commercial alors que l'expert n'en reconnaît aucun.
- `JUR-R04` Suivi du mali mal traité alors que l'annexe donne la règle : mali du bâtiment amorti sur 30 ans ou sur douze mois ; dépréciation du terrain imputée sur le terrain lui-même ; dépréciation constatée sur les actions CADORIS ; charges présentées comme déductibles.
- `JUR-R05` Difficulté à s'adapter à la détention de la totalité des actions : augmentation de capital ou prime de fusion constatée ; frais imputés sur une prime inexistante ; titres ORZÉLIS laissés à l'actif ; mali technique inscrit au compte 2187 pour les actions CADORIS.
- `JUR-F07` Annexes mal exploitées : bénéfice du premier trimestre exclu de l'actif net transmis ; dette de 96 000 € oubliée ; valeur réelle retenue à la demande du directeur financier.
- `JUR-F04` Absence de contrôle d'équilibre des écritures S1, S5 et S6.
- Erreurs propres à ce cas : opération qualifiée de liquidation ou de fusion-renonciation ; date d'effet fixée au 1er janvier 2027 ; provision pour impôts intégrée à l'actif net transmis ; exception de l'actif net comptable insuffisant invoquée pour retenir la valeur réelle.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. civ. art. 1844-5 | Dissolution par réunion de toutes les actions en une seule main, transmission universelle sans liquidation, opposition des créanciers | [V] | F01 § 1 ; F02 § 1 |
| C. civ. art. 1349 | Extinction de la dette réciproque par confusion | [V] | F01 § 8 |
| C. com. L. 236-4, L. 236-11 | Date d'effet de la fusion, fusion simplifiée | [V] | F01 § 1 |
| PCG art. 710-1, 710-2, 720-1, 760-1 à 760-3 | Champ du titre VII, confusion de patrimoine, valeur comptable, règles du mali, aucun effet antérieur | [V] p. 81 et 90-91 | F01 § 1 et § 2.4 |
| PCG art. 741-1, 741-2, 743-1, 743-3 | Contrôle commun, valeur comptable, exception écartée pour les confusions de patrimoine | [V] p. 82-85 | F01 § 2 |
| PCG art. 744-2, 744-3 ; BOI-IS-FUS-10-20-40-20 § 170 à 180 | Valeurs comptables, valeurs d'origine et amortissements repris, harmonisation | [V] p. 85-86 | F01 § 3.2 |
| PCG art. 745-3 à 745-8 | Mali, mali technique net du passif non comptabilisé, vrai mali en résultat financier, affectation au prorata, comptes 2187 et 278, amortissement et dépréciation du mali | [V] p. 86-87 | F01 § 5 |
| PCG art. 212-9 | Frais de l'opération en charges à défaut de prime | [V] p. 15-16 | F01 § 7 |
| CGI art. 210-0 A, 210 A-1 et A-3, 210 C ; BOI-IS-FUS-10-20-30 § 210 et 330 | TUP placée sous le régime des fusions, exonération des plus-values, dernier résultat de l'absorbée, engagements | [V] | F02 § 1, § 2 et § 4 |
| CGI art. 210 A-1, al. 3 ; art. 219, I, a quinquies ; BOI-IS-FUS-10-50-20 § 50, 60, 130 et 150 | Mali technique non déductible ; vrai mali traité comme une moins-value à long terme | [V] | F02 § 2 ter |
| Comptes 456 et 467 (société dissoute) | Droits de l'associée unique, patrimoine transmis | Convention de rédaction (le PCG ne donne pas d'écriture pour la société qui disparaît) | F01 § 9 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Désignation obligatoire du commissaire aux comptes d'une société en commandite simple ; fin de l'obligation | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Contrôles périodiques de l'activité des commissaires aux comptes | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.3 Ancien chef de mission recruté comme directeur administratif et financier | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative au non-respect des textes légaux et réglementaires ; courrier de l'administration | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Responsabilités civile, pénale et professionnelle ; menace d'un associé | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Définition et objectif de la certification ; assurance raisonnable ; rôle de l'avocat | `3.2.a` Notion d'audit | 2 |
| 3.7 Provisions et litiges : risques et assertions ; informations auprès des tiers et de l'avocat | `3.2.c` Approche par les risques ; `3.2.b` Moyens d'action du CAC | 3,5 |
| 3.8 Procédures ; recalcul de la provision pour garantie ; programme de travail | `3.2.d` Démarche d'audit | 2,5 |
| 3.9 Écriture de correction ; réserve pour désaccord ; observation ; parties du rapport | `3.2.e` Portée des opinions | 2 |
| 3.10 Normalisateurs, publics, matérialité ; interopérabilité ; réponse au fonds | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.11 Périmètre de reporting : activités propres, contrôle opérationnel, chaîne de valeur | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.12 Objectifs de la vérification de la conformité des informations ; assurance limitée ; autres axes | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.13 Procédures sur le taux de valorisation des boues ; recalculs | `3.4.b` Démarche | 2 |
| 3.14 Avis de conformité assorti d'une réserve motivée (limitation) ; contenu du rapport | `3.4.c` Portée des avis | 2,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Pourquoi un commissaire aux comptes, et jusqu'à quand (1,5 pt)

**Règles applicables (0,5 pt)**
- Les dispositions relatives aux sociétés en nom collectif s'appliquent aux sociétés en commandite simple, sous réserve des règles propres à ces dernières [V L. 222-2], qui ne traitent pas du commissaire aux comptes [V, lecture des art. L. 222-1 à L. 222-12].
- Les associés **peuvent** toujours nommer un commissaire aux comptes ; la société est **tenue** d'en désigner un lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils : **5 000 000 €** de total du bilan, **10 000 000 €** de chiffre d'affaires hors taxes, **50** salariés en moyenne [V L. 221-9 al. 1-2 ; D. 221-5 al. 1]. L'entrée dans l'obligation ne suppose pas deux exercices consécutifs de dépassement.

**Application (0,5 pt)**

| Clôture | Total du bilan | Chiffre d'affaires HT | Salariés | Seuils dépassés |
|---|---:|---:|---:|---|
| 2024 | 7 960 000 (> 5 000 000) | 9 720 000 (< 10 000 000) | 47 (< 50) | 1 : pas d'obligation |
| 2025 | 9 140 000 (> 5 000 000) | 13 380 000 (> 10 000 000) | 68 (> 50) | 3 : obligation |

- À la clôture de 2025, pour la première fois, SOURDÈVE dépasse deux seuils (et même les trois) : elle **devait** désigner un commissaire aux comptes. La désignation relève de la **collectivité des associés**, organe qui statue sur les comptes [V L. 221-9 al. 1 ; L. 821-40 I ; S, qualification de « l'organe analogue »] : c'est la décision collective du 22/06/2026.
- Le mandat est de **six exercices** (2026 à 2031) ; il expire après la décision des associés qui statue sur les comptes de 2031 [V L. 821-44 al. 1]. La faculté de le limiter à trois exercices est réservée aux désignations volontaires ou à celles fondées sur le régime des petits groupes [V L. 821-46] : elle n'est pas ouverte ici.

**Réponse pour 2028 (0,5 pt)** : **non**. Une baisse d'activité en 2027 ne met pas fin au mandat, qui court jusqu'à son terme ; aucun texte n'en permet l'interruption pour ce motif (la fin anticipée suppose une démission pour motif légitime, un empêchement ou un relèvement judiciaire pour faute ou empêchement) [V L. 821-44 ; F09 § 3.7]. La société ne sera plus tenue de désigner un commissaire aux comptes que si elle **n'a pas dépassé deux des trois seuils pendant les deux exercices qui précèdent l'expiration du mandat**, soit **2030 et 2031** [V D. 221-5 al. 2]. Même alors, les associés pourront décider d'en conserver un ; et des associés représentant au moins le tiers du capital pourraient en obtenir la désignation pour trois exercices [V L. 221-9 al. 4].

**Réponses tolérées**
- La désignation présentée comme une décision des associés, sans le terme « collectivité des associés » : points complets.

**Erreurs fréquentes**
- Retenir les anciens seuils de total du bilan et de chiffre d'affaires, périmés depuis 2024, ou exiger deux exercices consécutifs de dépassement pour l'entrée (`JUR-A01`).
- Affirmer que la société pourra se passer de commissaire aux comptes dès que ses chiffres baissent (`JUR-A06`).
- Décrire la convocation et les formalités de la décision (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 222-2, L. 221-9, D. 221-5 | Renvoi aux règles de la SNC ; seuils ; fin de l'obligation | [V] (relus le 13/12/2026) | F09 § 11, § 31, § 39 |
| C. com. L. 821-40, L. 821-44, L. 821-46 | Organe qui désigne ; durée ; mandat de trois exercices | [V] ; qualification de l'organe : [S] | F09 § 3.4, § 3.5, § 11 |

### 3.2 Les contrôles périodiques et l'inquiétude du gérant (1,5 pt)

**Autorités (0,25 pt)** : la **H2A** définit le cadre, les orientations et les modalités des contrôles de l'activité professionnelle des commissaires aux comptes [V L. 820-1 I ; R. 820-49 I]. Pour un cabinet qui n'exerce aucune mission auprès d'une entité d'intérêt public, comme ARVÈZE, les contrôles peuvent être réalisés par des contrôleurs de la H2A ou **délégués à la CNCC** par une convention homologuée [V L. 820-14 al. 2]. Le détail de l'organisation de ces instances n'est pas attendu.

**Périodicité et objet (0,5 pt)**
- Contrôle **au moins tous les six ans** (trois ans pour les commissaires aux comptes de certaines entités d'intérêt public) [V R. 820-49 I].
- Contrôle mené en fonction d'une **analyse des risques**, proportionné à l'activité du cabinet ; il porte notamment sur : les **missions de certification sélectionnées** par le contrôleur, dont il vérifie le respect des règles d'**indépendance**, la conformité aux **normes**, l'**adéquation des ressources** et les **honoraires** ; le **système de contrôle de qualité** mis en place par le cabinet ; les autres missions ou prestations fournies aux entités dont il certifie les comptes [V R. 820-45 I].

**Moyens des contrôleurs (0,25 pt)** : les contrôleurs peuvent obtenir du cabinet tout document ou toute information sur ses missions et en exiger copie, procéder à des contrôles sur place, recourir à des experts, et obtenir de toute autre personne des informations liées à la mission ; le secret professionnel ne leur est pas opposable [V L. 820-17]. Les dossiers et documents de chaque mission sont conservés six ans à la disposition des autorités de contrôle [V R. 820-42] ; les contrôleurs peuvent exiger toutes explications sur ces dossiers et sur l'exécution des missions, obtenir copie des pièces, et le cabinet justifie des diligences accomplies pour respecter son indépendance [V R. 820-46].

**Réponse à M. SOURDÈVE (0,5 pt)**
- Le contrôle porte sur le **cabinet**, non sur SOURDÈVE : il vise la qualité du travail du commissaire aux comptes [V R. 820-45 I].
- Si la mission SOURDÈVE est sélectionnée, le contrôleur examinera le **dossier de travail du cabinet** (qui contient des copies de pièces de SOURDÈVE) et interrogera l'équipe. Il ne contrôle pas les comptes de SOURDÈVE ; il pourrait, au plus, lui demander des informations liées à la mission du cabinet [V L. 820-17 2° ; S, application].
- SOURDÈVE n'est pas la personne contrôlée : elle n'a **aucune obligation** de documentation propre ; les conclusions et recommandations sont adressées au cabinet et ne remettent pas en cause, par elles-mêmes, les comptes approuvés [S]. Le contrôle est plutôt, pour les associés et le fonds, une garantie de la qualité de la certification.

**Réponses tolérées**
- Le contrôle présenté comme réalisé par la CNCC par délégation de la H2A, sans mention de la convention : points complets.

**Erreurs fréquentes**
- Confondre ce contrôle avec un contrôle de l'entité (fiscal ou administratif) ou avec une enquête disciplinaire (`JUR-A01`).
- Décrire la composition et le fonctionnement des instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 820-1, L. 820-14, L. 820-17, R. 820-42, R. 820-45, R. 820-46, R. 820-49 | Autorités ; délégation ; périodicité ; objet ; moyens des contrôleurs | [V] (relus le 13/12/2026) ; application à l'entité : [S] | F09 § 3.2, § 31, § 39 |

### 3.3 Le recrutement de M. CASTEILLAN (1,5 pt)

**Analyse (0,75 pt)**
- **Fonction sensible** : directeur administratif et financier, il dirige le service comptable et prépare les comptes et l'état de durabilité ; il exerce une fonction dite « sensible » au sens du code de déontologie [V code de déontologie art. 31 b) et c)].
- **Interdiction légale** : les signataires ne peuvent occuper un poste de direction dans l'entité moins de trois ans après la fin de la mission, et les autres personnes **inscrites** sur les listes de commissaires aux comptes ne le peuvent pendant un an suivant leur participation à la mission [V L. 821-32 al. 1-3]. M. CASTEILLAN n'est **pas inscrit** : aucune interdiction légale ne le vise [V, lecture du texte]. S'il avait été inscrit, il n'aurait pu prendre ce poste avant l'automne 2027.
- **Risques pour l'indépendance** : le code impose d'identifier les risques qui peuvent affecter la mission, y compris ceux qui résultent de liens professionnels [V code de déontologie art. 19 I 1° et 2°] et d'apprécier l'indépendance en réalité et en apparence [V art. 5 I-II]. Ici :
  - il **connaît la démarche** de l'audit 2026 (seuils, sondages, calendrier, programme des provisions et des litiges), qu'il a lui-même conçue, alors qu'il prépare les comptes audités : il pourrait anticiper les contrôles ;
  - il a **négocié son embauche** avec le gérant (entretien du 25/09/2026, acceptation le 06/10/2026) **pendant** qu'il planifiait l'audit : conflit d'intérêts sur ses travaux de septembre et d'octobre ;
  - deux membres de l'équipe ont travaillé **sous sa direction** : risque de familiarité ou d'influence sur ses anciens subordonnés.
- Un tiers objectif, raisonnable et informé pourrait douter de l'indépendance de l'équipe [V A. 821-55 § 03, § 11] : la situation n'est pas interdite, mais elle est **à risque** et appelle des sauvegardes.

**Mesures (0,75 pt)**
- **Revue** par M. ROUVEYROL et Mme FABREGOUL de la planification établie par M. CASTEILLAN (évaluation des risques, seuils, programme), en particulier sur les provisions et les litiges [V code de déontologie art. 5 III ; S, choix de la sauvegarde].
- **Modification de la démarche** : sondages, calendrier et procédures nouvelles non prévues au programme initial (élément d'imprévisibilité) [S].
- **Composition de l'équipe** : confier les provisions et les litiges à un membre qui n'a pas travaillé sous sa direction, ou renforcer la supervision ; revue du dossier par un associé extérieur à la mission [S].
- **Documentation** de l'analyse, des risques et des mesures [V code de déontologie art. 19 I 4° ; A. 821-55 § 41-43].
- Si ces mesures étaient insuffisantes, le cabinet devrait mettre fin à la mission ; en cas de doute sérieux, il peut saisir la H2A pour avis [V code de déontologie art. 5 III, art. 19 II]. Ici, elles suffisent : la mission se poursuit.

**Réponses tolérées**
- Une application, présentée comme telle, du délai d'un an aux collaborateurs non inscrits, si les sauvegardes sont correctement proposées : 0,25 pt de moins sur l'analyse.

**Erreurs fréquentes**
- Conclure à une incompatibilité imposant la démission du cabinet, ou à l'absence de tout risque faute d'interdiction légale (`JUR-A05`).
- Appliquer les règles d'indépendance de l'expert-comptable (`JUR-A03`).
- Réciter une liste de principes sans l'appliquer (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-32 ; code de déontologie art. 5, 19, 31 ; A. 821-55 § 03, § 11, § 41-43 | Interdiction des inscrits ; risques ; fonction sensible ; sauvegardes ; documentation | [V] ; choix des sauvegardes : [S] | F10 § 12, § 14, § 19, § 32 |

### 3.4 La norme relative au non-respect des textes légaux et réglementaires (2 pts)

**Identification (0,5 pt)** : l'extrait est tiré de la norme relative à la **prise en compte du risque d'anomalies significatives dans les comptes résultant du non-respect des textes légaux et réglementaires** [V A. 821-81]. Elle définit les procédures permettant d'identifier et d'évaluer ce risque, celles à mettre en œuvre lorsqu'un cas de non-respect est identifié, et l'incidence sur l'opinion [V § 2-3]. Le commissaire aux comptes ne vérifie pas le respect de tous les textes : il s'intéresse à ceux dont le non-respect peut affecter les comptes.

**Deux catégories de textes (0,5 pt)**

| Catégorie | Textes de SOURDÈVE | Procédures (extrait) |
|---|---|---|
| Textes relatifs à l'**établissement et à la présentation des comptes** | Code de commerce et plan comptable général (provisions, passifs éventuels, annexe) | Connaissance suffisante pour vérifier leur application ; éléments suffisants et appropriés justifiant leur respect (§ 6) |
| **Autres textes** dont le non-respect peut avoir des conséquences financières (amendes, indemnités) ou mettre en cause la continuité d'exploitation | Police de l'eau (déclarations, rapports de fin de travaux), réglementation des forages géothermiques, sécurité des chantiers, commande publique | Demandes à la direction sur leur respect ; lecture de la correspondance des autorités administratives et de contrôle (§ 7) |

**Procédures à la suite du courrier du 14/01/2027 (0,75 pt)**
- **Prise de connaissance** de l'environnement réglementaire et des moyens mis en œuvre pour s'y conformer (§ 4-5) : l'absence d'envoi du rapport de fin de travaux révèle une faiblesse des procédures de l'entité ; le cabinet demande au gérant comment sont suivies les déclarations des autres forages d'eau, qui peuvent présenter le même défaut.
- **Lecture du courrier** et de toute autre correspondance des services de l'État et des communes ; entretien avec le gérant et avec M. CASTEILLAN (§ 7, § 9).
- **Doute** sur le respect des règles : recueil d'informations complémentaires (déclaration préalable, relevés de cimentation, rapport de fin de travaux, suites de l'enquête jusqu'à la date du rapport, avis de l'avocat obtenu par l'intermédiaire de la direction) (§ 9) [S, choix des pièces].
- **Déclaration écrite** du gérant, représentant légal, sur l'application des textes légaux et réglementaires (§ 10).
- Communication au gérant des cas de non-respect relevés [V A. 821-81 § 12 ; S, le gérant étant l'organe de direction de la société].

**Conséquences possibles (0,25 pt)** : si le cabinet ne peut lever l'incertitude ni en évaluer l'effet, il apprécie la nécessité d'une **observation** lorsque l'annexe décrit l'incertitude de façon pertinente ; à défaut d'information ou si elle n'est pas pertinente, il en évalue l'incidence sur son **opinion** (§ 13). Une anomalie significative non corrigée résultant d'un non-respect avéré aurait, elle aussi, une incidence sur l'opinion [V § 14]. Ici, l'annexe décrit l'incertitude de façon pertinente (annexe 3.3) : voir la question 3.9.

**Réponses tolérées**
- Toute formulation exacte de l'objet de la norme, sans son intitulé complet : points complets.

**Erreurs fréquentes**
- Faire appliquer par le commissaire aux comptes les règles de la police de l'eau ou juger lui-même de la faute de SOURDÈVE (`JUR-A05`).
- Confondre les deux catégories de textes (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| A. 821-81 (NEP textes légaux) § 2-7, 9-14 | Objet ; deux catégories ; procédures ; incidences | [V] (relue le 13/12/2026) ; application : [S] | F11 § 32 |

### 3.5 La menace du fonds (1,5 pt)

**Trois responsabilités (0,75 pt)**
- **Civile** : réparation, par des **dommages-intérêts**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de la profession, envers l'entité **et les tiers** [V L. 821-37 al. 1] ; elle suppose une **faute**, un **préjudice** et un **lien de causalité** [S]. Le commissaire aux comptes n'est pas civilement responsable des infractions des dirigeants, sauf s'il ne les a pas signalées alors qu'il en avait connaissance [V L. 821-37 al. 3].
- **Pénale** : peines d'amende et d'emprisonnement pour une **infraction** prévue par un texte, par exemple donner ou confirmer des informations mensongères sur la situation de l'entité, exercer malgré une incompatibilité, violer le secret professionnel [V L. 821-7 à L. 821-9].
- **Professionnelle** : **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction temporaire, radiation, sanction pécuniaire) pour un manquement aux conditions légales d'exercice, une négligence grave ou un fait contraire à la probité ou à l'honneur [V L. 821-70 I, L. 821-71].

**Application (0,75 pt)**
- **Aucune faute possible au titre de l'investissement** : le fonds a souscrit le 15/09/2026 au vu des comptes de 2025, que personne n'a certifiés, et d'un plan d'affaires du gérant ; le cabinet, désigné pour les exercices 2026 à 2031, n'avait aucune mission sur les comptes de 2025 et n'a pas été associé à l'opération.
- **Aucun lien de causalité** : le cabinet n'a appris la réclamation que le 28/09/2026, après la souscription ; sa connaissance ne pouvait influencer une décision déjà prise. Même informé plus tôt, il n'aurait pu « alerter » un investisseur : il est tenu au **secret professionnel** et s'exprime par son rapport, destiné aux associés [V L. 821-35 al. 1 ; S, application].
- **Ni infraction ni manquement** : aucun rapport n'a été émis ; la responsabilité pénale et la responsabilité professionnelle ne sont pas en cause.
- **Pour l'avenir** : le fonds, désormais associé, pourra se fonder sur les comptes de 2026 certifiés. Si le cabinet les certifiait sans réserve alors que la provision est insuffisante (question 3.9), sa responsabilité civile pourrait être recherchée [S]. Les griefs du fonds sur l'information reçue lors de son entrée concernent le gérant, question qui ne relève pas du dossier.

**Réponses tolérées**
- Une analyse qui situe le fonds comme tiers à la date de la souscription, puis comme associé : points complets.

**Erreurs fréquentes**
- Confondre la responsabilité professionnelle et la responsabilité civile, ou viser une juridiction ordinale de l'expert-comptable (`JUR-A01`).
- Détailler la procédure de mise en cause (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-7 à L. 821-9, L. 821-70, L. 821-71, L. 821-35 | Trois responsabilités ; secret professionnel | [V] ; conditions de la responsabilité civile et application : [S] | F09 § 7, § 37 |

### 3.6 « Garantir qu'aucun procès ne viendra plomber les comptes » (2 pts)

**Définition et objectif (0,5 pt)** : le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat de l'exercice, de la situation financière et du patrimoine de l'entité [V L. 821-53 al. 1] ; il formule une **opinion** après avoir mis en œuvre un audit des comptes [V NEP principes § 01]. La certification renforce la confiance des associés, du fonds, des banques et des communes clientes dans les comptes ; les comptes eux-mêmes restent établis sous la responsabilité du gérant.

**Assurance raisonnable (0,5 pt)** : l'audit procure une assurance **élevée mais non absolue** que les comptes pris dans leur ensemble ne comportent pas d'**anomalies significatives**, compte tenu des limites de l'audit : sondages, limites des procédures de l'entité, éléments qui conduisent davantage à des présomptions qu'à des certitudes [V NEP principes § 08-09]. Le seuil de signification (120 000 €) délimite ce qui est significatif.

**Limites de la mission (0,5 pt)**
- Mission permanente, « à l'exclusion de toute immixtion dans la gestion » ; la certification ne garantit ni la viabilité ni la qualité de la gestion [V L. 821-54 I ; L. 821-55].
- Le cabinet ne peut donc garantir ni l'issue d'un procès ni l'absence de litiges futurs : il vérifie qu'à la date d'arrêté des comptes les obligations existant à la clôture sont provisionnées pour leur **meilleure estimation** et que les incertitudes sont décrites dans l'annexe [V PCG art. 322-2, 323-2 ; S, application]. Une condamnation future supérieure à une estimation raisonnable à cette date n'est pas une erreur de certification.
- Les honoraires rémunèrent les diligences nécessaires à la certification, non une garantie [V code de déontologie art. 12 ; S].

**Commissaire aux comptes et avocat (0,5 pt)**
- L'**avocat** conseille SOURDÈVE, apprécie ses chances, la défend et peut négocier une transaction : la consultation juridique et la défense relèvent de lui [S]. Le commissaire aux comptes ne donne de consultations juridiques que dans les conditions de la loi qui les réglemente et ne peut, sans compromettre son impartialité, défendre les intérêts de SOURDÈVE dans un litige dont il apprécie ensuite l'incidence dans les comptes [V code de déontologie art. 4, art. 17 I 1° ; S, application].
- Les informations de l'avocat sont pour le cabinet un **élément probant** sur l'existence et l'évaluation du passif, obtenu par l'intermédiaire de la direction (question 3.7 b).

**Réponses tolérées**
- La distinction présentée comme celle d'une mission de certification et d'une mission de conseil : points complets si le rôle de chacun est décrit.

**Erreurs fréquentes**
- Présenter l'assurance comme absolue ou la certification comme une garantie de la gestion (`JUR-A01`).
- Ignorer le rôle du seuil de signification (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54, L. 821-55 ; NEP principes § 01, § 08-09 | Définition ; objectif ; assurance raisonnable ; limites | [V] | F09 § 6 ; F11 § 1.1 |
| PCG art. 322-2, 323-2 ; code de déontologie art. 4, 12, 17 | Meilleure estimation ; impartialité ; honoraires ; consultations juridiques | [V] ; application : [S] | F10 § 17 ; F11 § 12.5 |

### 3.7 Provisions et litiges : risques et moyens d'action (3,5 pts)

**a. Risques, assertions et composantes du risque d'audit (2 pts)**

*Risques et assertions (1,25 pt : 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1,25 pt)*

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Provision du litige de Saint-Aubrièges insuffisante (montant de transaction au lieu de la meilleure estimation) | 100 000 € pour une demande de 420 000 € ; estimation fixée par le gérant | Évaluation (estimation, indice de biais) |
| Litiges ou réclamations non recensés | Registre tenu par le seul gérant, sans rapprochement ; courrier de l'administration absent du registre | Exhaustivité |
| Provision constatée sans obligation à la clôture, ou pour une réclamation née après la clôture | Réclamations et expertises en cours | Existence ; droits et obligations |
| Provision pour garantie mal évaluée | Taux historique, base de chiffre d'affaires géothermique | Évaluation |
| Indemnité d'assurance comptabilisée ou compensée à tort | Assurance décennale, refus de garantie | Existence ; droits et obligations (actif) |
| Information de l'annexe insuffisante sur les litiges et sur le passif éventuel lié à la pollution | Courrier du 14/01/2027, enquête en cours | Présentation : exhaustivité, présentation et intelligibilité |

*Composantes du risque d'audit (0,5 pt)* : le risque d'audit se décompose en risque d'anomalies significatives et risque de non-détection [V NEP principes § 10-12].
- **Risque inhérent élevé** : estimations fondées sur le jugement, issue judiciaire incertaine, réglementation des forages, chantiers dispersés sur deux agences, forte croissance depuis 2025, gérant peu enclin à réduire le résultat devant le fonds (indice de biais) [V NEP principes § 11 ; S, application].
- **Risque lié au contrôle élevé** : une seule personne recense, évalue et décide les provisions, sans rapprochement ; directeur financier arrivé en novembre 2026 [V NEP principes § 11 ; S].
- **Risque de non-détection** : propre au cabinet, il doit être réduit par des procédures plus nombreuses et plus probantes (éléments externes : avocat, courtier, administration ; procédures de substance) [V NEP principes § 12-13].

*Seuil de signification (0,25 pt)* : 120 000 €, montant au-delà duquel le jugement des utilisateurs peut être influencé [V NEP caractère significatif § 6] ; une anomalie s'apprécie aussi par sa nature (provision fixée pour des raisons de négociation). Le seuil de planification (90 000 €) détermine l'étendue des travaux ; les anomalies inférieures à 6 000 € ne sont pas récapitulées [V NEP caractère significatif § 7 ; NEP anomalies § 8].

**b. Informations auprès des tiers et de l'avocat (1,5 pt)**

*Principe (0,5 pt)* : le commissaire aux comptes peut recueillir **toutes informations utiles** auprès des **tiers qui ont accompli des opérations pour le compte** de l'entité ; ce droit ne s'étend pas à la communication des **pièces, contrats et documents** détenus par ces tiers, sauf **autorisation de justice** (président du tribunal de commerce statuant en référé) ; le **secret professionnel** ne peut lui être opposé, **sauf par les auxiliaires de justice** [V L. 821-61 al. 2-3 ; D. 821-175].

*Courtier et assureur (0,5 pt)*
- Le **courtier**, qui place les contrats de SOURDÈVE et déclare ses sinistres, accomplit des opérations pour son compte : le cabinet peut l'interroger directement (chantiers déclarés, motifs du refus, autres sinistres déclarés) [S, qualification]. Il ne peut exiger de lui des copies de pièces sans autorisation de justice ; le contrat et la lettre de refus détenus par SOURDÈVE lui sont communiqués sur place [V L. 821-60].
- L'**assureur** est le cocontractant de SOURDÈVE plutôt qu'un tiers agissant pour son compte : le cabinet passe par SOURDÈVE ou par le courtier, ou adresse une demande de confirmation dont il maîtrise l'envoi et la réception [S ; V NEP confirmations § 9].

*Avocat (0,5 pt)* : l'avocat, **auxiliaire de justice**, peut opposer son secret à une demande directe du cabinet [V L. 821-61 al. 3 ; S, qualification]. Le cabinet **demande donc à la direction d'obtenir de ses avocats** des informations sur les litiges et de les lui communiquer ; si la direction refuse, il en tire les conséquences dans son rapport [V NEP litiges § 7-8]. SOURDÈVE, qui n'est pas auxiliaire de justice, ne peut opposer au cabinet le secret de ses échanges avec l'avocat [S]. C'est la démarche suivie : lettre de l'avocat du 18/02/2027.

**Réponses tolérées**
- D'autres risques tirés des annexes, correctement reliés à des assertions (par exemple, la séparation des exercices pour les coûts de reprise de décembre).
- L'assureur traité comme un tiers interrogé directement, si les limites du droit d'information sont exposées : points complets.

**Erreurs fréquentes**
- Confondre « réalité » (flux) et « existence » (solde) (`JUR-A01`).
- Écrire que l'avocat ne peut jamais opposer son secret, ou que le cabinet peut exiger les pièces du courtier sans décision de justice (`JUR-A01`).
- Lister les composantes du risque sans les appliquer au cas (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP caractère significatif § 6-7 ; NEP anomalies § 8 ; NEP caractère probant § 9 | Risque d'audit ; seuils ; assertions | [V] ; application : [S] | F11 § 4.1-4.3 |
| C. com. L. 821-60, L. 821-61, D. 821-175 ; NEP litiges § 7-8 ; NEP confirmations § 9 | Tiers ; pièces ; secret des auxiliaires de justice ; circuit par la direction | [V] ; qualification du courtier, de l'assureur et de l'avocat : [S] | F11 § 2, § 12.4, § 22, § 23.2 |

### 3.8 Procédures, recalcul et programme de travail (2,5 pts)

**Procédures (1,25 pt : 0,25 pt par procédure reliée à ses assertions, dans la limite de 1,25 pt)**
- **Entretiens** avec le gérant et M. CASTEILLAN ; **lecture du registre** et rapprochement avec les courriers reçus, les **factures d'avocats** et d'experts et les procès-verbaux des **décisions des associés** — *exhaustivité*.
- **Lecture de la correspondance** des administrations et des clients publics (dont le courrier du 14/01/2027) — *exhaustivité, présentation* [V NEP textes légaux § 7].
- **Demande à la direction d'obtenir de ses avocats** des informations sur tous les litiges en cours (issue probable, montant), et examen de leur réponse — *existence, évaluation, exhaustivité* [V NEP litiges § 7].
- **Revue de l'estimation** du litige : comparaison du montant comptabilisé avec la lettre de l'avocat, l'assignation et le détail de la demande ; appréciation du biais (montant de transaction) — *évaluation* [V NEP estimations].
- **Couverture d'assurance** : lecture du contrat, de la lettre de refus et interrogation du courtier ; contrôle qu'aucune indemnité n'est comptabilisée — *existence, droits et obligations*.
- **Provision pour garantie** : rapprochement de la base avec le chiffre d'affaires géothermique comptabilisé ; examen du fichier des reprises et du dénouement des estimations antérieures (1,18 %, 1,22 %, 1,19 %) ; recalcul — *évaluation, mesure* [V NEP estimations].
- **Événements postérieurs** jusqu'à la date du rapport : jugement, transaction, suites de l'enquête, nouvelles réclamations, coûts de reprise de 2027 — *existence, évaluation, exhaustivité* [V NEP événements postérieurs § 06].
- **Contrôle de l'annexe** (tableau des provisions, passif éventuel) — *présentation* ; **déclarations écrites** du gérant sur l'exhaustivité des litiges et les estimations — *corroboration* [V NEP déclarations].

**Recalcul de la provision pour garantie (0,75 pt)**

| Élément | Montant |
|---|---:|
| Chiffre d'affaires géothermique de 2026 | 8 400 000 |
| Taux historique de reprise | 1,2 % |
| Provision attendue (8 400 000 × 1,2 %) | 100 800 |
| Provision comptabilisée | 96 000 |
| **Écart (insuffisance)** | **4 800** |

L'écart représente **0,04 fois** le seuil de signification et reste inférieur au seuil des anomalies manifestement insignifiantes (6 000 €) : il n'est pas récapitulé et n'appelle pas de correction [V NEP anomalies § 8]. Le taux est corroboré par les reprises des trois exercices précédents (de 1,18 % à 1,22 %) ; une garantie d'un an justifie une base limitée au chiffre d'affaires de l'exercice.

**Programme de travail (0,5 pt)** : document qui définit la **nature et l'étendue des diligences** à mettre en œuvre sur le cycle et le **nombre d'heures** affectées à chacune, au regard du plan de mission (approche générale, seuils) [V NEP planification § 11 ; D. 821-187]. Il est revu après le départ de M. CASTEILLAN (question 3.3) ; les résultats de chaque contrôle sont consignés dans des feuilles de travail du dossier [S].

**Réponses tolérées**
- D'autres procédures pertinentes (procédure analytique du coût des reprises, examen des chantiers d'eau livrés en 2024 et 2025), reliées aux assertions.

**Erreurs fréquentes**
- Proposer des procédures générales sans lien avec le registre, l'avocat ou l'assurance (`JUR-A06`).
- Proposer une correction pour l'écart de 4 800 € sans le comparer aux seuils (`JUR-F02`).
- Confondre plan de mission et programme de travail (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP litiges § 7 ; NEP textes légaux § 7 ; NEP estimations ; NEP événements postérieurs § 06 ; NEP déclarations ; NEP anomalies § 8 | Procédures ; seuil des anomalies manifestement insignifiantes | [V] ; choix des procédures : [S] | F11 § 12, § 14.1, § 17.1, § 22, § 32 |
| NEP planification § 10-11 ; D. 821-187 | Plan de mission ; programme de travail | [V] | F11 § 7 |

### 3.9 Écriture, opinion, observation et rapport (2 pts)

**Anomalie et écriture de correction (0,5 pt)** : meilleure estimation de 250 000 € (appréciation de l'avocat, jugée fondée) ; provision de 100 000 € : insuffisance de **150 000 €**, soit **1,25 fois** le seuil de signification et 12,5 % du résultat avant impôt (1 200 000 €) ; l'anomalie est **significative** [V PCG art. 323-2 ; NEP anomalies § 14].

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6815 | Dotations aux provisions d'exploitation | 150 000 | |
| | 1511 | Provisions pour litiges | | 150 000 |

Libellé : complément de la provision pour le litige de la commune de Saint-Aubrièges, porté à la meilleure estimation de 250 000 € (écriture X1, équilibrée à 150 000 €). Présentée sans incidence d'impôt (hypothèse de l'énoncé).

**Opinion si le gérant maintient sa position (0,75 pt)**
- Anomalie significative **non corrigée** : **désaccord**. Son incidence est **clairement circonscrite** : une seule provision, un montant chiffré par l'avocat ; le résultat reste bénéficiaire (1 050 000 € avant impôt après correction) ; la continuité d'exploitation n'est pas en cause ; l'écart de 4 800 € sur la garantie, manifestement insignifiant, ne change rien. Une réserve qui décrit et chiffre l'anomalie suffit à l'utilisateur : **certification avec réserve pour désaccord** [V NEP rapport § 09-10].
- Pas de **certification sans réserve** : l'anomalie dépasse le seuil. Pas de **refus de certifier** : l'incidence n'est pas diffuse et la réserve est suffisante [V NEP rapport § 12-13]. Pas d'**impossibilité de certifier** : le cabinet a obtenu les éléments nécessaires (aucune limitation) et l'incertitude née du courrier de l'administration est unique et décrite [V NEP rapport § 14].

**Courrier du service chargé de la police de l'eau (0,5 pt)** : incertitude sur l'application d'un texte que le cabinet ne peut lever ni chiffrer ; l'annexe la décrit de façon pertinente : le cabinet formule une **observation** qui attire l'attention du lecteur sur cette information de l'annexe, sans modifier son opinion, dans une partie distincte placée avant la justification des appréciations [V NEP textes légaux § 13 ; NEP rapport § 07]. Ce n'est pas une réserve ; sans information pertinente dans l'annexe, le cabinet en évaluerait l'incidence sur son opinion. Le cabinet ne peut pas fournir lui-même l'information qui incombe au gérant [V NEP rapport § 07].

**Parties du rapport (0,25 pt)** : opinion (certification avec réserve) ; fondement de l'opinion (référentiel d'audit, indépendance, **motif de la réserve**, chiffré) ; observation ; justification des appréciations (dont l'estimation des provisions) ; vérifications du rapport de gestion et des documents adressés aux associés ; responsabilités de la direction et du commissaire aux comptes ; date et signature de Mme FABREGOUL ; rapport destiné à la collectivité des associés qui statue sur les comptes [V NEP rapport § 18 ; R. 821-180].

**Réponses tolérées**
- Le complément de provision au crédit du compte 1518 « Autres provisions pour risques » : points complets.
- Un refus de certifier justifié par l'importance du litige pour une société de cette taille, si la notion d'incidence circonscrite est discutée : 0,25 pt sur 0,75.

**Erreurs fréquentes**
- Écriture sans libellé ou sans numéro de compte, ou non équilibrée (`JUR-F03`, `JUR-F04`).
- Formuler une réserve sur l'incertitude de la police de l'eau ou une observation à la place de la réserve pour désaccord (`JUR-A02`).
- Retenir une opinion sans en exposer les motifs (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Liste des comptes du PCG 2026 ; PCG art. 322-2, 323-2, 323-10 | Comptes 6815, 1511 ; meilleure estimation | [V] | F11 § 12.5, § 41 |
| NEP anomalies § 14 ; NEP rapport § 07-14, § 18 ; NEP textes légaux § 13 ; R. 821-180 | Caractère significatif ; opinions ; observation ; structure du rapport | [V] ; qualification : [S] | F11 § 8, § 12.2, § 14.1, § 32 |

---

### Partie B – Durabilité (12 points)

### 3.10 Les normes de l'ISSB et la question du fonds (2,5 pts)

**Acteurs, normes, publics et matérialité (1 pt)**

| Acteur | Normes | Publics et conception de la matérialité |
|---|---|---|
| **EFRAG** | Prépare les projets de normes européennes (**ESRS**), adoptées par la Commission européenne par actes délégués [V règlement 2026/1563, consid. 3] | **Double matérialité** : impacts de l'entreprise sur la population et l'environnement, et risques et opportunités financiers ; utilisateurs : investisseurs, prêteurs et autres créanciers, mais aussi partenaires commerciaux, partenaires sociaux, société civile [V ESRS 1 (2026) § 4 ; S pour la synthèse] |
| **ISSB** (au sein de la Fondation IFRS) | **IFRS S1** (exigences générales) et **IFRS S2** (climat), publiées en juin 2023 [S] | **Matérialité financière** : risques et opportunités qui peuvent affecter les flux de trésorerie, l'accès au financement ou le coût du capital ; destinées aux investisseurs [S] |
| **GRI** | Normes universelles, sectorielles et thématiques [S] | **Matérialité d'impact** : impacts sur l'économie, l'environnement et la population ; toutes les parties prenantes [S] |

Les recommandations de la TCFD sur le climat ont été reprises dans les normes de l'ISSB [S].

**Interopérabilité (0,75 pt)**
- La matérialité financière des ESRS est alignée sur la définition d'IFRS S1 ; le **guide d'interopérabilité** publié le 02/05/2024 par la Fondation IFRS et l'EFRAG montre qu'une entreprise qui publie selon les ESRS peut aussi respecter les normes de l'ISSB sur le climat avec un nombre très limité de points supplémentaires [V page ifrs.org du 02/05/2024 ; F12 § 33].
- La déclaration commune EFRAG-GRI de 2023 aligne les définitions relatives aux impacts : une entreprise qui publie selon les ESRS est considérée comme publiant « with reference to » les normes GRI [V page GRI du 05/09/2023 ; F12 § 27].
- Les ESRS révisées visent à tenir compte, dans toute la mesure du possible, de cette interopérabilité [V règlement 2026/1563, consid. 2].

**Réponse au fonds (0,75 pt)**
- Les ESRS ne sont pas « moins financières » : leur double matérialité **englobe** l'angle financier des normes de l'ISSB (par exemple, le risque de mise en cause pour la pollution d'un aquifère, ou la demande de pompes à chaleur) et y ajoute les impacts [S, synthèse].
- **Pas de second rapport** : SOURDÈVE peut ajouter à son état des informations issues d'autres normes, ou demandées par un utilisateur, **clairement identifiées** et signalées comme ne résultant pas de son évaluation de la matérialité, sans masquer les informations matérielles [V ESRS 1 (2026) § 107-109].
- Elle ne pourrait se dire **conforme** aux normes de l'ISSB que si elle en respectait toutes les exigences [S]. La lettre de mission du cabinet porte sur la conformité aux ESRS : une information ajoutée pour le fonds n'en change pas l'objet.

**Réponses tolérées**
- La GRI présentée sans la date de la déclaration commune : points complets.

**Erreurs fréquentes**
- Présenter les ESRS comme limitées à la matérialité d'impact, ou les normes de l'ISSB comme obligatoires dans l'Union européenne (`JUR-A01`).
- Ne pas répondre à la question du second rapport (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règlement 2026/1563, consid. 2-3 ; ESRS 1 (2026) § 4, § 107-109 | EFRAG ; utilisateurs ; informations supplémentaires | [V] | F12 § 1, § 2, § 33 |
| Guide d'interopérabilité du 02/05/2024 ; déclaration EFRAG-GRI | Interopérabilité | [V] | F12 § 27, § 33 |
| Pages ISSB et GRI ; TCFD | Normes, publics, matérialité | [S] | F12 § 1 |

### 3.11 Le périmètre des informations publiées (2,5 pts)

**Principes (1 pt)**
- **Entreprise déclarante** : la même que celle des états financiers, ici SOURDÈVE seule, qui n'a pas de filiale ; ses actifs, passifs, produits et charges relèvent de ses **activités propres** [V ESRS 1 (2026) § 60-61].
- **Chaîne de valeur amont et aval** : les informations vont au-delà des activités propres dans la mesure nécessaire à la compréhension des impacts, risques et opportunités **matériels** liés à l'entreprise par ses **relations d'affaires** directes et indirectes ; elles suivent le résultat de l'évaluation de la double matérialité ; seules les informations matérielles sont attendues, non des informations sur chaque acteur ; l'entreprise utilise des données collectées auprès des contreparties ou des **estimations** [V ESRS 1 (2026) § 62-65].
- **Contrôle opérationnel** : possibilité de diriger les activités opérationnelles et les relations d'une entité, d'un site, d'une activité ou d'un actif [V glossaire des ESRS de 2023] ; il sert à rattacher aux activités propres ce que l'entreprise dirige sans en être l'employeur ou le propriétaire, et à la chaîne de valeur ce qu'elle ne dirige pas [S].

**Classement (1 pt : 0,25 pt par élément justifié)**

| Élément | Classement | Justification |
|---|---|---|
| Chantiers de SOURDÈVE avec des intérimaires | **Activités propres** | SOURDÈVE dirige ces chantiers (ses chefs de chantier, ses foreuses) : contrôle opérationnel ; l'absence de contrat de travail est sans effet sur le rattachement [S] |
| Chantiers sous-traités (22 % des mètres forés) | **Chaîne de valeur amont** | Foreuses, équipes et modes opératoires des sous-traitants : pas de contrôle opérationnel ; mais impacts liés aux services que SOURDÈVE vend et facture, sur des thèmes matériels (boues, aquifères) : informations à fournir [V § 62-63 ; S] |
| Transporteurs et centres de traitement | **Chaîne de valeur** (amont : prestataires dont SOURDÈVE achète les services) | Relations d'affaires directes ; le traitement des boues conditionne l'information publiée (attestations de valorisation) [S] |
| Clients (particuliers, collectivités, communes, agriculteurs) | **Chaîne de valeur aval** | Utilisation des forages et des pompes à chaleur ; prélèvements d'eau [S] |

**Appréciation de la note de méthode (0,5 pt)**
- Le **critère retenu** (le personnel employé) n'est pas celui des ESRS : le périmètre se fonde sur les activités de l'entreprise déclarante et sur le contrôle opérationnel, puis sur les relations d'affaires ; la note est ambiguë, même si, en pratique, les 3 860 t couvrent les chantiers avec intérimaires.
- L'**exclusion par principe** des sous-traitants, des transporteurs et des centres méconnaît l'obligation d'informer sur la chaîne de valeur quand les impacts sont matériels, ce qu'établit l'analyse de SOURDÈVE elle-même [V ESRS 1 (2026) § 62-63].
- La note doit décrire le périmètre et la couverture de la chaîne de valeur, au besoin par des estimations [V § 65] ; le cabinet vérifie cette description au titre de la conformité des informations [V LD 2026 § 8.1]. C'est ce que fait la version du 05/03/2027 (annexe 3.7).

**Réponses tolérées**
- Les transporteurs ou les centres de traitement classés en aval, avec une justification (traitement de déchets issus des activités) : points complets.

**Erreurs fréquentes**
- Rattacher les chantiers sous-traités aux activités propres parce que SOURDÈVE les facture, ou les exclure sans information (`JUR-A01`).
- Confondre le périmètre de l'état et la double matérialité (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 60-65 | Entreprise déclarante ; activités propres ; chaîne de valeur ; estimations | [V] (relus le 13/12/2026) | F12 § 7, § 25 |
| ESRS 2023, glossaire ; LD 2026 § 8.1 | Contrôle opérationnel ; vérification du périmètre | [V] ; application : [S] | F12 § 7 ; F13 § 7 |

### 3.12 Objectifs de la vérification et nature de l'assurance (2,5 pts)

**Cadre (0,5 pt)** : SOURDÈVE n'étant pas tenue de faire certifier ses informations, la vérification est une **prestation** définie par une **lettre de mission** [V L. 821-2 IV ; R. 821-195 ; S, qualification] ; elle est conduite selon la démarche de la certification légale et les lignes directrices de la H2A, appliquées par analogie, sur le seul axe retenu par la lettre.

**Objectifs de l'axe des informations publiées (0,75 pt)** : conclure que le cabinet **n'a pas relevé d'erreurs, d'omissions ou d'incohérences** d'une importance telle qu'elles remettent en cause la **conformité des informations publiées** aux ESRS [V LD 2026 § 8]. Le cabinet vérifie notamment :
- les **modalités d'établissement** (base de préparation), dont le **périmètre** et les informations sur la **chaîne de valeur** [V LD 2026 § 8.1] ;
- la **présentation** (section distincte du rapport de gestion, lien avec les comptes) [V § 8.2] ;
- de façon spécifique, les informations qui présentent un **risque important de non-conformité** ou font l'objet d'**attentes fortes** des utilisateurs, comme le taux de valorisation suivi par le fonds [V § 8.3.1].

Sans se prononcer sur le processus, il tient compte du résultat de l'analyse de double matérialité pour apprécier la pertinence des informations [V LD 2026 § 8 ; S].

**Assurance limitée (0,5 pt)** : vérifications moins étendues qu'en assurance raisonnable par leur **nature**, leur **étendue** et leur **durée** ; conclusion exprimée sous une **forme négative** (« nous n'avons pas relevé… »), alors que la certification des comptes, d'assurance raisonnable, s'exprime sous une forme positive [V LD 2026, « Niveau d'assurance »].

**Autres axes, non retenus (0,75 pt : 0,25 pt par axe)**
- **Processus** : conformité aux ESRS du processus mis en œuvre pour déterminer les informations publiées (analyse de double matérialité), y compris, lorsque l'entité y est soumise, la consultation du comité social et économique [V LD 2026 § 2 ; L. 821-54 II].
- **Taxonomie** : respect des exigences de publication de l'article 8 du règlement européen sur la taxonomie (part des activités considérées comme durables) [V LD 2026 § 2].
- **Balisage** : conformité au format électronique d'information, qui ne pourra être vérifiée qu'une fois les règles de balisage adoptées [V LD 2026 § 2, § 10].

**Réponses tolérées**
- La vérification qualifiée de « mission contractuelle » sans le terme « prestation » : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une assurance raisonnable « allégée » sans en tirer la forme négative de la conclusion (`JUR-A01`).
- Faire porter l'avis sur le processus alors que la lettre de mission l'exclut (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, § 8 à 8.3.1, § 10, « Niveau d'assurance » ; L. 821-54 II | Axes ; objectifs ; assurance limitée | [V] | F13 § 2, § 7 |
| C. com. L. 821-2 IV, R. 821-195 | Prestation ; lettre de mission | [V] ; qualification : [S] | F13 § 11 |

### 3.13 Procédures sur le taux de valorisation des boues (2 pts)

**Procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Définition et méthode** : comparer la définition publiée (boues valorisées selon l'attestation du centre, tonnages des bordereaux) à la pratique des agences et aux exigences des ESRS — *pertinence, cohérence de la méthode*.
- **Exhaustivité** : rapprocher la liste des chantiers facturés en 2026 (ventes comptabilisées) des bordereaux de suivi des déchets ; chaque chantier doit avoir donné lieu à une évacuation — *exhaustivité, lien avec les comptes*.
- **Exactitude des tonnages** : rapprocher, par sondage, les bordereaux des **factures des centres** (tonnages pesés) et des transporteurs — *exactitude* [V LD 2026 § 8.3.2, inspection de documents externes].
- **Réalité de la valorisation** : examiner les **attestations de valorisation** des centres et, au besoin, les interroger (tiers de la chaîne de valeur) — *réalité* [V LD 2026 § 8.3.2].
- **Procédure analytique** : boues par mètre foré, comparées aux usages de la profession et entre agences ou entre mois — *vraisemblance*.
- **Séparation des périodes** : chantiers de fin décembre évacués en janvier 2027 — *rattachement à l'exercice*.
- **Cohérence avec les comptes** : charges d'évacuation comptabilisées, échanges avec l'équipe d'audit des comptes ; **lettre d'affirmation** du gérant [V LD 2026 § 3.2, § 4 ; S].

**Recalculs (0,75 pt)**
- Taux publié : 2 393 / 3 860 = **62,0 %** : conforme au taux publié (62 %) (0,25 pt).
- Boues par mètre foré : 3 860 000 kg / 48 250 m = **80 kg par mètre**, dans la fourchette habituelle de 70 à 90 kg : pas d'incohérence apparente (0,25 pt).
- Conclusion : ces recalculs ne dispensent pas de rapprocher les tonnages de leurs justificatifs (0,25 pt).

**Réponses tolérées**
- Le ratio exprimé en tonnes par mètre (0,08 t) : points complets.

**Erreurs fréquentes**
- Recalculer le taux sans contrôler les tonnages qui le composent (`JUR-A06`).
- Proposer d'établir ou de modifier l'information à la place de l'entité (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 8.3.1-8.3.2 | Techniques de vérification ; échanges avec l'audit des comptes ; lettre d'affirmation | [V] ; choix des procédures : [S] | F13 § 3, § 7, § 14 |

### 3.14 La conclusion sur les informations publiées (2,5 pts)

**Constat (0,5 pt)** : la destruction des bordereaux de septembre et d'octobre de l'agence du Vigan, sans autre source possible, empêche de vérifier **410 t** évacuées (410 / 3 860 = **10,6 %** des boues) et **260 t** déclarées valorisées : c'est une **limitation** des vérifications, non une erreur constatée. L'affirmation du gérant ne remplace pas des éléments suffisants et appropriés [V LD 2026 § 12].

**Importance (0,5 pt)** : les 260 t représentent 260 / 3 860 = **6,7 points** du taux publié, plus de trois fois le seuil de 2 points retenu par le cabinet ; si elles n'avaient pas été valorisées, le taux serait de 2 133 / 3 860 = 55,3 %. L'incertitude est **importante** : un avis de conformité sans réserve n'est pas possible.

Les tonnages vérifiés donnent 2 133 / 3 450 = 61,8 %, mais ce rapprochement suppose que les 410 t non vérifiées sont semblables aux autres, ce que rien ne permet d'établir : selon leur contenu réel, le taux serait compris entre 55,3 % (aucune des 260 t valorisée) et 65,9 % (les 410 t valorisées, 2 543 / 3 860), soit un écart supérieur à 2 points dans les deux sens. Le ratio du tableau de suivi (410 t pour 5 125 m, soit 80 kg par mètre) est vraisemblable, mais une procédure analytique sur un document interne ne remplace ni les bordereaux ni les attestations de valorisation, et elle ne dit rien des 260 t déclarées valorisées : la limitation demeure.

**Avis (0,75 pt)** : la limitation est **clairement circonscrite** (une information, une agence, deux mois, un tonnage chiffré ; 3 450 t, soit 89,4 % des boues, vérifiées sans écart ; aucune autre anomalie) ; une réserve qui la décrit suffit à l'utilisateur : **avis de conformité assorti d'une réserve motivée** sur les informations publiées [V LD 2026 § 17 ; F13 § 4.3].
- Pas d'**impossibilité d'émettre un avis** : la limitation n'est pas généralisée.
- Pas d'**avis de non-conformité** : il suppose une erreur non corrigée dont l'incidence n'est pas circonscrite ; aucune erreur n'est établie.
- Pas d'**avis de conformité** : l'incertitude dépasse le seuil retenu.

**Contenu du rapport (0,75 pt)**
- Titre ; destinataires (gérant et associés) ; partie introductive : origine contractuelle de la vérification, informations couvertes et leur emplacement, responsabilités respectives, références aux lignes directrices appliquées par analogie, **limites de la mission** (assurance limitée, processus non couvert) [V LD 2026 § 17].
- Une partie consacrée à l'axe des informations publiées : **nature des vérifications** ; **conclusion** sous forme négative, « sous la réserve décrite » ; **motif de la réserve** (bordereaux détruits, 410 t dont 260 t déclarées valorisées, 6,7 points du taux) ; le cas échéant, éléments ayant fait l'objet d'une attention particulière (taux de valorisation, chaîne de valeur) [V LD 2026 § 17].
- Date et signature de Mme FABREGOUL, inscrite sur la liste des commissaires aux comptes habilités à certifier les informations en matière de durabilité [V L. 821-26 ; S, application à une vérification volontaire].

**Réponses tolérées**
- La mention que SOURDÈVE pourrait publier le taux sur les seuls tonnages justifiés, en décrivant la limite de périmètre, ce qui changerait l'analyse : remarque valorisée dans la limite des points de la question.

**Erreurs fréquentes**
- Retenir une non-conformité pour une limitation, ou une impossibilité pour une limitation circonscrite (`JUR-A02`).
- Céder au gérant et émettre un avis de conformité (`JUR-A02`).
- Conclure à un avis de conformité parce que les tonnages vérifiés donnent 61,8 % (`JUR-A02`).
- Formuler l'avis sous une forme positive (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 12, § 17 ; C. com. L. 821-26 | Éléments suffisants et appropriés ; avis ; structure du rapport ; signature | [V] ; qualification : [S] | F13 § 4.1-4.3, § 10, § 18 |
