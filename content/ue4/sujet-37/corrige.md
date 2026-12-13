# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 37

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 13/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex106_consolidation_ifrs_cotation_autre_etat_droits_protectifs_location_cout_amorti_passif_eventuel` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex107_apport_partiel_endroit_valeur_reelle_diagnostics_retraite_soulte_action` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex108_audit_capitaux_propres_sca_granit_examen_limite_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider, exemptions fermées, IFRS imposées par la cotation à Bruxelles ; comptes annuels selon le PCG | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Bases d'évaluation du cadre conceptuel et facteurs de choix, appliqués à quatre éléments | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Droits protectifs des fondateurs, projet d'avenant, périmètre | `2.1.c` Périmètre de consolidation | 1,5 |
| 1.4 Lecture de l'intégration globale de PESKAVI ; méthode et lecture si l'avenant était signé | `2.1.d` Conséquences des méthodes sur l'information financière | 2 |
| 1.5 Clôture au 30 septembre de PESKAVI ; étapes de la consolidation | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 a Dérogatoires sur frais d'acquisition des titres : nature, calcul, incidence | `2.2.b` Élimination des écritures fiscales | 1 |
| 1.6 b Dérogatoires : écritures | `2.2.b` Élimination des écritures fiscales | 1 |
| 1.7 a Droits de mutation de l'atelier de Landerneau | `2.2.c` Retraitements communs (frais d'acquisition et droits de mutation) | 2 |
| 1.7 b Location du téléport chez le preneur | `2.2.c` Retraitements communs (locations) | 2,5 |
| 1.8 a Principe du taux effectif fourni ; évaluation initiale | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1 |
| 1.8 b Emprunt : comptes individuels / coût amorti, incidence | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1,5 |
| 1.8 c Emprunt : écritures | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1,5 |
| 1.9 a Antennes produites par le groupe et immobilisées | `2.2.f` Comptes réciproques et résultats internes | 3 |
| 1.9 b Terminaux, solde réciproque et dividende | `2.2.f` Comptes réciproques et résultats internes | 1 |
| 1.10 a Actif net identifiable, marque, passif éventuel, frais ; goodwill partiel | `2.2.g` Écarts d'évaluation et goodwill | 3 |
| 1.10 b Marque et frais d'acquisition des titres : écritures | `2.2.g` Écarts d'évaluation et goodwill | 1,5 |
| 1.10 c Passif lié au litige et son règlement | `2.2.g` Écarts d'évaluation et goodwill | 1,5 |
| 1.11 a Partage des capitaux propres de PESKAVI | `2.2.h` Partage des capitaux propres | 5 |
| 1.11 b Partage des capitaux propres de THALVÉSIS Industrie | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.12 a État de la situation financière consolidé | `2.3.a` Documents de synthèse consolidés | 4,5 |
| 1.12 b Norme de présentation à compter de 2027 | `2.3.a` Documents de synthèse consolidés | 0,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `DU` / `AMO_DU` = droit d'utilisation et ses amortissements ; `DL` = dette locative ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.THALVESIS`, `261.THALVESIS` : titres détenus par la SA THALVÉSIS ; `INDUSTRIE` : THALVÉSIS Industrie ; `PESKAVI` : PESKAVI).

---

### 1.1 Obligation de consolider et référentiel (2 pts)

**Obligation de consolider (0,5 pt).** Une société commerciale établit des comptes consolidés dès lors qu'elle contrôle de manière exclusive ou conjointe une ou plusieurs entreprises ; le contrôle exclusif résulte notamment de la détention de la majorité des droits de vote [V C. com. L. 233-16 I et II ; F03 § 1.1]. La SA THALVÉSIS détient 100 % des droits de vote de THALVÉSIS Industrie et 60 % de ceux de PESKAVI (annexe 1.1) : elle est tenue d'établir des comptes consolidés.

**Aucune exemption (0,5 pt).**
- L'exemption de la société elle-même contrôlée suppose qu'elle soit **sous le contrôle d'une entreprise qui l'inclut dans ses comptes consolidés et publiés** ; elle est en outre fermée aux sociétés qui émettent des valeurs mobilières admises sur un marché réglementé [V L. 233-17 1° ; F03 § 32.1]. Or aucun actionnaire ne contrôle la SA THALVÉSIS et aucune entreprise ne la consolide : l'argument de M. DELSAERT se retourne, l'absence d'actionnaire de contrôle **ferme** cette exemption au lieu de l'ouvrir. L'obligation naît du contrôle que la SA exerce sur ses filiales, non de la façon dont elle est elle-même détenue (0,25 pt).
- L'exemption des ensembles qui ne forment pas un grand groupe est refusée lorsqu'une société de l'ensemble a des titres admis aux négociations sur un marché réglementé [V L. 233-17 2° ; L. 123-16-2 3°] : c'est le cas de la SA THALVÉSIS. De surcroît, l'ensemble dépasse, aux clôtures de 2025 et de 2026, les trois seuils du grand groupe (total du bilan supérieur à 30 M€, chiffre d'affaires supérieur à 60 M€, plus de 250 salariés) [V L. 230-2, D. 230-2 ; F03 § 1.1] (0,25 pt).

**Pourquoi les IFRS (0,75 pt).**
- Pour chaque exercice ouvert depuis le 01/01/2005, les sociétés **régies par le droit d'un État membre** établissent leurs comptes consolidés selon les normes comptables internationales **adoptées** si, **à la date de clôture**, leurs titres sont admis à la négociation **sur le marché réglementé d'un État membre** [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 24.1, § 32.1]. Le texte n'exige pas que ce marché soit situé dans l'État dont la société relève (0,25 pt).
- La SA THALVÉSIS est une société de droit français ; ses actions sont admises sur Euronext Brussels, marché réglementé, au 31/12/2026 : ses comptes consolidés de 2026 relèvent obligatoirement des IFRS adoptées par l'Union. Ce n'est ni un choix du groupe ni l'effet de « règles belges » : c'est un règlement européen, directement applicable en France, qui l'impose ; une admission sur Euronext Paris produirait exactement le même résultat. Le droit français en tire les conséquences en dispensant les sociétés qui appliquent ces normes des règles comptables du Code de commerce sur les comptes consolidés [V L. 233-24 ; F03 § 19.1] (0,5 pt).

**Comptes annuels (0,25 pt).** L'obligation du règlement ne vise que les **comptes consolidés** ; il laissait aux États membres la faculté d'autoriser les normes internationales pour les comptes annuels [V art. 5 ; F03 § 24.1], que le droit français n'a pas utilisée : le plan comptable général s'applique à toute personne tenue d'établir des comptes annuels et L. 233-24 ne vise que les comptes consolidés [V PCG art. 111-1 ; F03 § 27.1]. Les comptes annuels de la SA THALVÉSIS restent donc établis selon le PCG ; les retraitements de consolidation (questions 1.6 à 1.10) font chaque année passer des uns aux autres.

**Réponses tolérées** : mention du « règlement IAS » ou du « règlement européen de 2002 » sans numéro ; justification de l'obligation de consolider par les seuls seuils du grand groupe, si l'exemption du 1° est correctement écartée (0,25 pt sur 0,5 pour l'absence d'exemption).

**Erreurs fréquentes** : IFRS présentées comme une option, ou comme imposées par le droit belge ; obligation de consolider écartée faute d'actionnaire de contrôle ; exemption du 1° jugée applicable ; comptes annuels déclarés établis selon les IFRS « puisque la société est cotée » (`JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 123-16-2, L. 230-2, D. 230-2 | Obligation de consolider ; exemptions et exclusions ; seuils du grand groupe | [V] (application : S) | F03 § 1.1, § 32.1 |
| Règlement (CE) n° 1606/2002, art. 4 et 5 ; C. com. L. 233-24 ; PCG art. 111-1 | IFRS adoptées pour les comptes consolidés des sociétés dont les titres sont admis sur le marché réglementé d'un État membre ; comptes annuels selon le PCG | [V] | F03 § 1.2, § 19.1, § 24.1, § 27.1, § 32.1 |

---

### 1.2 Prix payé et valeur du jour : les bases d'évaluation (2 pts)

**Les bases d'évaluation du cadre conceptuel (0,75 pt).**
- **Coût historique** : information tirée, au moins en partie, du prix de la transaction ou de l'événement à l'origine de l'élément ; il est réduit si l'actif se déprécie, augmenté si le passif devient déficitaire ; le **coût amorti** est une façon de l'appliquer aux actifs et passifs financiers (0,25 pt).
- **Valeur actuelle** : information mise à jour pour refléter les conditions à la date d'évaluation ; elle comprend la **juste valeur** (prix qui serait reçu pour vendre un actif ou payé pour transférer un passif lors d'une transaction normale entre participants de marché), la **valeur d'utilité** des actifs ou la **valeur d'exécution** des passifs (attentes propres à l'entité) et le **coût actuel** (coût d'un actif équivalent à la date d'évaluation) (0,5 pt) [V Project Summary du cadre de 2018, p. 12 ; F03 § 25.4].

**Le choix (0,5 pt).** Le choix d'une base tient compte de la **pertinence** et de la **représentation fidèle** de l'information produite, à la fois dans l'état de la situation financière et dans les états de la performance, dans la limite de son **coût** ; l'examen de ces facteurs conduit vraisemblablement à retenir **des bases différentes pour des actifs, des passifs, des produits et des charges différents** [V p. 13 ; F03 § 25.4]. Le mélange relevé par M. DELSAERT n'est donc pas une incohérence : il est voulu par le cadre.

**Application aux quatre éléments (0,75 pt).**
- **Téléport et emprunt bancaire : coût historique (0,25 pt).** Le droit d'utilisation du téléport est évalué au coût (valeur actuelle des loyers au 01/01/2025), puis amorti (question 1.7 b) : utilisé avec d'autres actifs pour rendre le service de relais, il rattache sa consommation aux produits de chaque période. L'emprunt est au coût amorti (question 1.8), application du coût historique aux passifs financiers : ses flux sont contractuels et le groupe entend le rembourser à l'échéance.
- **Marque et passif lié au litige : juste valeur à la date d'acquisition (0,25 pt).** Dans un regroupement, les actifs identifiables et les passifs repris sont évalués à leur juste valeur à la date d'acquisition [V IFRS 3 § 18 ; F05 § 11] : c'est la seule façon de répartir le prix payé pour PESKAVI entre ses éléments ; le passif lié au litige est comptabilisé à sa juste valeur, même si une sortie n'était pas probable [V IFRS 3 § 23 ; F05 § 15].
- **Après l'acquisition (0,25 pt).** Cette juste valeur devient, pour le groupe, le **coût** des éléments acquis : la marque n'est pas réévaluée à chaque clôture (elle n'est pas amortie, sa durée d'utilité étant indéterminée), et le passif est maintenu à son montant initial tant qu'IAS 37 ne conduit pas à un montant supérieur [V IFRS 3 § 56]. L'état de la situation financière ne mêle donc pas « prix payé » et « valeur du jour » au hasard : chaque élément suit la base qui donne l'information la plus utile [application, S].

**Réponses tolérées** : présentation des bases à partir de la seule distinction coût historique / juste valeur, si les facteurs de choix sont exposés (0,5 pt sur 0,75) ; mention de la valeur d'exécution pour le passif lié au litige après l'acquisition.

**Erreurs fréquentes** : « la juste valeur est la règle en IFRS » ; marque réévaluée à chaque clôture ; confusion entre valeur d'utilité et juste valeur ; réponse limitée au principe de prudence (`JUR-F01`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel de 2018, chapitre 6 (résumé officiel, p. 12-13) | Coût historique, valeur actuelle (juste valeur, valeur d'utilité ou d'exécution, coût actuel), facteurs de choix | [V] (résumé officiel ; application : S) | F03 § 25.4 |
| IFRS 3 § 18, 23, 56 | Juste valeur à la date d'acquisition ; passif éventuel et son évaluation ultérieure | [V] | F05 § 11, § 15 |

---

### 1.3 Droits des fondateurs de PESKAVI et périmètre (1,5 pt)

**Droits actuels : protectifs (0,75 pt).**
- Pour déterminer qui a le pouvoir, seuls comptent les droits substantiels **qui ne sont pas protectifs** [V IFRS 10 B9]. Les droits protectifs ont pour but de protéger les intérêts de leur détenteur sans lui donner le pouvoir ; ils portent sur des **changements fondamentaux** des activités ou s'appliquent dans des **circonstances exceptionnelles** ; exemple de la norme : le droit d'un détenteur de participation ne donnant pas le contrôle d'approuver l'émission d'instruments de capitaux propres [V appendice A, B26, B28 b) ; F03 § 19.2] (0,25 pt).
- Les vetos des fondateurs (augmentation de capital, cession de la marque, changement d'activité) entrent dans ces catégories. Les **activités pertinentes** de PESKAVI (abonnements et tarifs, budget, investissements, recrutement des cadres, financements, nomination du président et, par lui, du directeur général) sont décidées à la majorité, donc par la SA THALVÉSIS seule [V B11, B12] (0,25 pt).
- La SA THALVÉSIS a le pouvoir, elle est exposée aux rendements variables de PESKAVI (60 % des dividendes et de la valeur) et peut utiliser son pouvoir pour influer sur eux : elle **contrôle exclusivement** PESKAVI [V IFRS 10 § 7] ; des droits protectifs ne peuvent empêcher une autre partie d'avoir le pouvoir [V B27] (0,25 pt).

**Projet d'avenant (0,25 pt).** Le budget, les investissements, les tarifs, les recrutements des cadres, les financements et la nomination des dirigeants sont les décisions relatives aux activités pertinentes [V B12] : avec l'avenant, toutes exigeraient l'accord unanime de la SA THALVÉSIS et des fondateurs, ce qui caractérise un **contrôle conjoint** [V IFRS 11 § 7 ; F03 § 2]. L'avenant n'étant pas signé au 31/12/2026, il est sans effet sur le périmètre de 2026 ; le contrôle sera réapprécié s'il l'est.

**Périmètre au 31/12/2026 (0,5 pt, 0,25 pt par ligne).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe | % des PNC |
|---|---:|---|---|---:|---:|
| THALVÉSIS Industrie | 100 % | Exclusif | Intégration globale | 100 % | 0 % |
| PESKAVI | 60 % | Exclusif | Intégration globale | 60 % | 40 % |

**Réponses tolérées** : appellation « droits protecteurs » ; raisonnement fondé sur la majorité des droits de vote, si les vetos sont expressément écartés.

**Erreurs fréquentes** : contrôle conjoint retenu dès 2026 à cause des vetos ; avenant appliqué par anticipation ; pourcentage de contrôle de 60 % présenté comme insuffisant parce que les fondateurs disposent d'une minorité de blocage (`JUR-F07`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7, B9, B11, B12, B26 à B28, appendice A ; IFRS 11 § 7 | Pouvoir, activités pertinentes, droits protectifs ; contrôle conjoint | [V] (application : S) | F03 § 2, § 19.2 |

---

### 1.4 Ce que montre l'intégration globale ; et si l'avenant était signé (2 pts)

**Intégration globale de PESKAVI (1 pt).**
- Les comptes consolidés combinent **100 %** des actifs, des passifs, des produits et des charges de PESKAVI avec ceux de la mère, après élimination des opérations internes ; les titres détenus par la SA THALVÉSIS sont éliminés contre sa part des capitaux propres de PESKAVI [V IFRS 10 B86 ; F03 § 21.2]. Le lecteur voit donc tout le chiffre d'affaires des logiciels de PESKAVI, sa trésorerie et ses dettes, ainsi que la marque PESKAVI et le goodwill nés de l'acquisition, qui n'apparaissent pas dans les comptes de la mère (0,5 pt).
- La part des fondateurs (40 %) est présentée en **participations ne donnant pas le contrôle**, **dans les capitaux propres**, séparément des capitaux propres attribuables aux propriétaires de la SA THALVÉSIS [V IFRS 10 § 22] ; le résultat net est réparti entre le **résultat attribuable aux propriétaires de la société mère** et celui des PNC (1 460 000 € en 2026, question 1.11 a). Le droit des fondateurs sur l'actif net n'est pas une dette du groupe (0,5 pt).

**Si l'avenant était signé (1 pt).**
- PESKAVI ne serait plus contrôlée de manière exclusive : elle serait contrôlée conjointement par la SA THALVÉSIS et les fondateurs. Structurée en société distincte, elle donnerait vraisemblablement aux associés des droits sur son actif net, non sur ses actifs et ses passifs : elle serait une **coentreprise** [V IFRS 11 § 16], comptabilisée par **mise en équivalence**, seule méthode admise ; l'intégration proportionnelle n'existe pas en IFRS pour une coentreprise [V IFRS 11 § 24 ; F03 § 3] (0,5 pt).
- Lecture des comptes (0,5 pt) : les actifs, les dettes, le chiffre d'affaires et les charges de PESKAVI ne figureraient plus ligne à ligne ; une **seule ligne** « participations mises en équivalence » à l'actif (goodwill compris) et une **seule ligne** de quote-part de résultat ; le chiffre d'affaires, l'endettement et le total du bilan consolidés diminueraient ; les PNC de PESKAVI disparaîtraient ; le résultat attribuable aux propriétaires de la SA THALVÉSIS resterait en principe le même (60 % du résultat de PESKAVI dans les deux cas). Le traitement de l'exercice au cours duquel le contrôle exclusif cesserait n'est pas demandé.

**Réponses tolérées** : coentreprise retenue sans analyse de la structure juridique, si la mise en équivalence est justifiée.

**Erreurs fréquentes** : intégration proportionnelle (référentiel français) ; maintien de l'intégration globale avec 60 % ; PNC présentées hors des capitaux propres ; comparaison chiffrée non demandée (`JUR-F01`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 ; IFRS 11 § 16, 24 | Intégration globale et PNC ; coentreprise et mise en équivalence | [V] (effets sur la lecture : S) | F03 § 2, § 3, § 21.2 |

---

### 1.5 Clôture au 30 septembre de PESKAVI et étapes de la consolidation (2,5 pts)

**Règle (0,75 pt).** Les états financiers de la mère et des filiales utilisés pour la consolidation sont arrêtés **à la même date** ; si les dates de clôture diffèrent, la filiale prépare, pour la consolidation, des **informations financières supplémentaires à la date de clôture de la mère**, sauf si c'est impraticable [V IFRS 10 B92]. Ce n'est qu'à défaut que la mère consolide les derniers états financiers de la filiale, **ajustés de l'effet des transactions et événements importants** survenus entre les deux dates, l'intervalle n'excédant jamais **trois mois** et restant le même d'une période à l'autre [V B93 ; F03 § 25.2].

**Application (0,75 pt).**
- PESKAVI établit chaque mois une situation complète et peut arrêter des comptes à toute date : établir des comptes au 31 décembre n'est pas impraticable. La proposition des fondateurs est **écartée** ; PESKAVI est consolidée sur la base de ses comptes au 31/12/2026 (annexe 1.9) (0,25 pt).
- Même si ces comptes avaient été impraticables, les comptes au 30/09/2026 n'auraient pas pu être pris « tels quels » : ils auraient dû être ajustés au moins du contrat de licence signé le 12/12/2026 (0,25 pt).
- Le résultat de PESKAVI intégré au résultat consolidé de 2026 est donc celui de l'**année civile 2026** (3 200 000 € avant retraitements), non celui de son exercice social (2 980 000 €) ; de même, ses réserves au 31/12/2026 comprennent son résultat de l'année civile 2025, et ses capitaux propres à la date d'acquisition ont été arrêtés au 31/12/2024 (0,25 pt).

**Étapes de la consolidation de 2026 (1 pt, 0,25 pt par étape bien placée, quatre étapes au moins).**
1. **Remontée des comptes individuels** des trois sociétés, établis au 31/12/2026 (pour PESKAVI, comptes établis pour la consolidation).
2. **Retraitements préparatoires et d'homogénéisation**, société par société, avec leurs impôts différés : élimination des amortissements dérogatoires (question 1.6) ; droits de mutation, location et coût amorti (questions 1.7 et 1.8) ; inscription dans les comptes retraités de PESKAVI de la marque et du passif lié au litige (question 1.10).
3. **Cumul** des comptes retraités et **élimination des opérations internes** : antennes, terminaux et solde réciproque, dividende (question 1.9).
4. **Élimination des titres**, constatation du **goodwill** et **partage** des capitaux propres et du résultat entre le groupe et les PNC (questions 1.10 et 1.11) ; puis établissement des **états de synthèse** (question 1.12).

**Réponses tolérées** : cumul placé avant les retraitements, si ceux-ci sont faits sur les comptes de chaque société avant les éliminations ; écarts d'évaluation rattachés à l'étape 4.

**Erreurs fréquentes** : comptes au 30/09 acceptés parce que l'écart est de trois mois au plus ; résultat de l'exercice social retenu ; partage avant les retraitements (`JUR-G01`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86, B92, B93 | Procédures de consolidation ; date de clôture de la filiale | [V] (ordre des étapes : S) | F03 § 21.2, § 25.2 |

---

### 1.6 a Dérogatoires sur frais d'acquisition des titres PESKAVI (1 pt)

**Nature (0,25 pt).** L'amortissement fiscal sur cinq ans des frais incorporés au coût des titres [V CGI art. 209, VII ; F04 § 15] n'a pas d'objet comptable : les titres ne sont pas amortis. Il est comptabilisé en amortissements dérogatoires, provision réglementée, **écriture passée pour la seule application de la législation fiscale**. En IFRS, aucune norme ne prévoit de provision réglementée : elle ne traduit ni une obligation actuelle ni la consommation d'un actif ; elle est éliminée (manuel, point 2) [V F04 R1].

**Calcul (0,25 pt).** 240 000 / 5 = **48 000 €** par an, à compter du 01/01/2025 : dérogatoires de 48 000 € au 31/12/2025 (ouverture), dotation de 48 000 € en 2026, **96 000 €** au 31/12/2026.

**Incidence de l'élimination (0,5 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Annulation des dérogatoires | + 48 000 | + 48 000 | – 96 000 (compte 145) |
| Impôt différé passif (25 %) | – 12 000 | – 12 000 | IDP 24 000 |
| **Net** | **+ 36 000** | **+ 36 000** | |

Les dérogatoires correspondent à des frais déjà déduits fiscalement : leur élimination fait naître un impôt différé passif de 25 % de leur montant, égal à l'économie d'impôt déjà obtenue par l'impôt exigible. Selon la convention du manuel (point 7), il est présenté net avec l'impôt différé actif de 60 000 € constaté sur la totalité des frais (question 1.10 b) : impôt différé actif net de **36 000 €**, soit 25 % des 144 000 € de frais qui restent à déduire (240 000 – 96 000). Les effets reviennent en totalité au groupe (SA THALVÉSIS).

**Erreurs fréquentes** : dérogatoires conservés en capitaux propres consolidés ; dotation de l'exercice portée en réserves ; impôt différé actif sur les dérogatoires (`JUR-F05`, `JUR-G06`).

### 1.6 b Écritures (1 pt)

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires des frais d'acquisition des titres PESKAVI** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires (48 000 × 2) | 96 000 | |
| IDP | Impôt différé passif (96 000 × 25 %) | | 24 000 |
| RSV.THALVESIS | Réserves SA THALVÉSIS (48 000 × 75 %) | | 36 000 |
| RST.THALVESIS | Résultat SA THALVÉSIS (48 000 × 75 %) | | 36 000 |

**C1R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CH_ID | Charge d'impôt différé (48 000 × 25 %) | 12 000 | |
| RES_CR | Résultat | 36 000 | |
| 68725 | Dotations aux provisions réglementées – amortissements dérogatoires | | 48 000 |

**Réponses tolérées** : compte 6872 au lieu de 68725 ; impôt différé directement présenté net avec celui de la question 1.10 b (IDA 36 000), si la convention est expliquée.

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| CGI art. 209, VII | Frais d'acquisition de titres de participation non déductibles immédiatement, amortissables sur cinq ans | [V] (comptabilisation en dérogatoires : hypothèse de l'énoncé) | F04 § 15 |
| IAS 37 § 14 ; IAS 16 § 50 ; IAS 12 § 15 | Absence de provision réglementée en IFRS ; impôt différé passif | [V] (élimination : V par absence de disposition) | F04 R1 |

---

### 1.7 a Atelier de Landerneau : droits de mutation et frais d'acte (2 pts)

**Principe (0,25 pt).** Le coût d'une immobilisation corporelle comprend les taxes non remboursables liées à l'achat et les coûts directement attribuables, dont les honoraires de professionnels [V IAS 16 § 16 a) et b), § 17 f) ; F04 R4, § 13] ; le manuel l'impose (point 3). L'option du PCG retenue par THALVÉSIS Industrie (frais en charges) [V PCG art. 213-8] est donc retraitée.

**Calcul (0,75 pt).**
- Frais : 185 600 + 38 400 = **224 000 €**, répartis au prorata des prix : terrain 224 000 × 800 000 / 3 200 000 = **56 000 €**, non amortis ; bâtiment **168 000 €** (0,25 pt).
- Amortissement de 2026 : 168 000 / 20 × 9 / 12 = **6 300 €** (avril à décembre) ; valeur nette des frais activés : 224 000 – 6 300 = **217 700 €** (0,25 pt).
- Les frais ont été déduits fiscalement en 2026 : leur base fiscale est nulle, d'où un **impôt différé passif** de 217 700 × 25 % = **54 425 €** ; effet sur le résultat de 2026 : 217 700 × 75 % = **+ 163 275 €**, revenant en totalité au groupe ; aucun effet sur les réserves (0,25 pt).

**C2 – Bilan, 31/12/2026 – Frais d'acquisition de l'atelier inclus dans son coût** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 211 | Terrains | 56 000 | |
| 2131 | Bâtiments | 168 000 | |
| 2813 | Amortissements des constructions (168 000 / 20 × 9 / 12) | | 6 300 |
| IDP | Impôt différé passif (217 700 × 25 %) | | 54 425 |
| RST.INDUSTRIE | Résultat THALVÉSIS Industrie (217 700 × 75 %) | | 163 275 |

**C2R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles | 6 300 | |
| CH_ID | Charge d'impôt différé | 54 425 | |
| RES_CR | Résultat | 163 275 | |
| 6354 | Droits d'enregistrement et de timbre (droits de mutation) | | 185 600 |
| 6226 | Honoraires (frais d'acte) | | 38 400 |

**Réponses tolérées** : frais inscrits en totalité au bâtiment si le candidat le justifie par une hypothèse (amortissement alors de 8 400 €, à corriger d'autant) ; frais inscrits dans un seul compte 213.

**Erreurs fréquentes** : amortissement sur douze mois ; amortissement de la part du terrain ; impôt différé actif ; frais laissés en charges parce que le PCG les autorise (`JUR-G06`).

### 1.7 b Téléport de Guipavas : location chez le preneur (2,5 pts)

**Principe.** Pour un contrat dans lequel il est preneur, le groupe comptabilise, à la date de prise d'effet, un **droit d'utilisation** et une **dette locative** égale à la valeur actuelle des loyers non versés, au taux implicite ou, à défaut, au **taux d'emprunt marginal** ; le droit d'utilisation est amorti, la dette augmente des intérêts et diminue des loyers payés [V IFRS 16 § 22, 26, 31, 36 ; F04 R2, § 9.6]. Le droit d'utilisation du terrain et du bâtiment est amorti sur la durée du contrat (dix ans), terme antérieur à leur durée d'utilité, aucune option d'achat n'existant [V § 32].

**Calcul (1,25 pt).**

| | 2025 | 2026 |
|---|---:|---:|
| Droit d'utilisation : 3 349 800 / 10 = amortissement annuel | 334 980 | 334 980 |
| Valeur nette du droit d'utilisation au 31 décembre | 3 014 820 | **2 679 840** |
| Dette locative au 31 décembre (tableau de l'annexe 1.6) | 3 070 792 | **2 780 624** |
| Loyer annulé | + 413 000 | + 413 000 |
| Amortissement | – 334 980 | – 334 980 |
| Intérêts | – 133 992 | – 122 832 |
| **Effet avant impôt** | **– 55 972** | **– 44 812** |
| Écart dette – droit d'utilisation (cumulé) | 55 972 | 100 784 |
| Impôt différé actif (25 %) | 13 993 | **25 196** |

- Valeur nette du droit d'utilisation **2 679 840 €** (0,25 pt) ; dette locative **2 780 624 €**, dont **301 775 €** à moins d'un an (413 000 – 111 225, part en capital du loyer de 2027) et 2 478 849 € à plus d'un an (0,25 pt).
- **Réserves** : – 55 972 + 13 993 = **– 41 979 €** (0,25 pt) ; **résultat 2026** : – 44 812 + 11 203 = **– 33 609 €** (0,25 pt).
- **Impôt différé (0,25 pt)** : les loyers sont déduits à leur paiement ; le droit d'utilisation (base fiscale nulle) fait naître une différence imposable et la dette (base nulle) une différence déductible, toutes deux comptabilisées [V IAS 12 § 22A ; F04 § 9.6] ; selon le manuel (point 4), l'impôt différé est calculé sur leur écart : **actif de 25 196 €**. En début de contrat, la charge retraitée (amortissement + intérêts) dépasse le loyer : le groupe constate plus de charges que l'administration fiscale n'en a admises.

**C3 – Bilan, 31/12/2026 – Droit d'utilisation et dette locative du téléport** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| DU | Droit d'utilisation – téléport de Guipavas | 3 349 800 | |
| IDA | Impôt différé actif ((2 780 624 – 2 679 840) × 25 %) | 25 196 | |
| RSV.THALVESIS | Réserves SA THALVÉSIS (55 972 – 13 993) | 41 979 | |
| RST.THALVESIS | Résultat SA THALVÉSIS (44 812 – 11 203) | 33 609 | |
| AMO_DU | Amortissements du droit d'utilisation (334 980 × 2) | | 669 960 |
| DL | Dette locative au 31/12/2026 | | 2 780 624 |

**C3R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements – droit d'utilisation | 334 980 | |
| 6618 | Intérêts des autres dettes – dette locative (3 070 792 × 4 %) | 122 832 | |
| 6132 | Locations immobilières (loyer de 2026) | | 413 000 |
| CH_ID | Produit d'impôt différé (25 196 – 13 993) | | 11 203 |
| RES_CR | Résultat | | 33 609 |

**Réponses tolérées** : impôt différé présenté en deux montants (IDP de 669 960 sur le droit d'utilisation, IDA de 695 156 sur la dette) ; dette locative inscrite au compte 167 ou 168 ; intérêts au compte 66116.

**Erreurs fréquentes** : loyer laissé en charges en plus de l'amortissement et des intérêts ; dette initiale égale à la somme des loyers (4 130 000) ; effet de 2025 porté en résultat de 2026 ; dette non ventilée entre part courante et non courante à la question 1.12 (`JUR-G04`, `JUR-F05`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 16, 17 ; PCG art. 213-8 | Coût d'une immobilisation : taxes non remboursables, honoraires ; option du PCG | [V] (répartition terrain / bâtiment : convention du manuel) | F04 R4, § 13 |
| IFRS 16 § 22, 26, 31, 32, 36 ; IAS 12 § 22A | Droit d'utilisation et dette locative ; amortissement ; impôts différés | [V] | F04 R2, § 9.6 |

---

### 1.8 a Taux d'intérêt effectif et évaluation initiale (1 pt)

**Principe (0,5 pt).** Le taux d'intérêt effectif est le taux qui **actualise exactement les sorties de trésorerie futures** (intérêts de 342 000 € de 2025 à 2029 et remboursement de 12 000 000 € en 2029) de manière à obtenir la valeur de la dette lors de sa comptabilisation initiale ; son calcul inclut les commissions et frais payés et les coûts de transaction [V IFRS 9, appendice A ; F04 § 19.3]. Le taux de 3,10 % est fourni par les banques : le candidat n'a pas à le recalculer ; il peut vérifier que 11 863 000 × 1,031 – 342 000 = 11 888 753 (tableau de l'annexe 1.6).

**Taux supérieur au nominal (0,25 pt).** La SA THALVÉSIS n'a disposé que de 11 863 000 € mais remboursera 12 000 000 € : les **frais de 137 000 €** sont un coût supplémentaire de l'emprunt, réparti sur sa durée au taux effectif, d'où un taux de 3,10 % contre 2,85 %.

**Évaluation initiale (0,25 pt).** Un passif financier qui n'est pas évalué à la juste valeur par le résultat est évalué initialement à sa juste valeur **minorée des coûts de transaction** directement attribuables [V IFRS 9 § 5.1.1] : 12 000 000 – 137 000 = **11 863 000 €** au 01/01/2025, puis au coût amorti [V § 4.2.1].

### 1.8 b Comptes individuels et coût amorti (1,5 pt)

**Comparaison (0,75 pt).**

| | Comptes individuels | Comptes consolidés (coût amorti) | Écart |
|---|---:|---:|---:|
| Dette nette au 31/12/2025 : 12 000 000 – (137 000 – 27 400) | 11 890 400 | 11 888 753 | 1 647 |
| Charge de 2026 : 342 000 + 137 000 / 5 | 369 400 | 368 551 | 849 |
| Dette nette au 31/12/2026 : 12 000 000 – (137 000 – 54 800) | 11 917 800 | 11 915 304 | 2 496 |

La répartition linéaire des frais des comptes individuels [V PCG art. 212-11 ; F04 § 19.2] est plus rapide, au début de l'emprunt, que leur répartition au taux effectif : la charge consolidée est plus faible (1 647 € en 2025, 849 € en 2026) et la dette consolidée plus faible que la dette nette des comptes individuels.

**Incidence (0,75 pt).**

| | Réserves (2025) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Charges financières diminuées | + 1 647 | + 849 | dette – 2 496 |
| Impôt différé passif (25 %, arrondi à l'euro) | – 412 | – 212 | IDP 624 |
| **Net** | **+ 1 235** | **+ 637** | |

La base fiscale de la dette est sa valeur dans les comptes individuels (charges déduites à leur rythme) : la valeur consolidée du passif, inférieure, fait naître une différence temporelle **imposable** et un impôt différé **passif** de 2 496 × 25 % = **624 €** [V IAS 12 § 15 ; F04 R11]. L'écart s'annulera d'ici 2029, les deux méthodes répartissant le même total de frais.

**Erreurs fréquentes** : impôt différé actif ; écart de 2025 porté en résultat ; dette consolidée de 12 000 000 € ; calcul d'un nouveau taux (`JUR-G05`, `JUR-G07`).

### 1.8 c Écritures (1,5 pt)

**C4 – Bilan, 31/12/2026 – Emprunt bancaire au coût amorti** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 164 | Emprunts auprès des établissements de crédit (12 000 000 – 11 915 304) | 84 696 | |
| 481 | Frais d'émission des emprunts (137 000 – 27 400 × 2) | | 82 200 |
| IDP | Impôt différé passif (2 496 × 25 %) | | 624 |
| RSV.THALVESIS | Réserves SA THALVÉSIS (1 647 – 412) | | 1 235 |
| RST.THALVESIS | Résultat SA THALVÉSIS (849 – 212) | | 637 |

**C4R – Compte de résultat** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 66116 | Intérêts des emprunts – complément au taux effectif (368 551 – 342 000) | 26 551 | |
| CH_ID | Charge d'impôt différé (624 – 412) | 212 | |
| RES_CR | Résultat | 637 | |
| 6862 | Dotations aux amortissements des frais d'émission des emprunts | | 27 400 |

**Réponses tolérées** : impôt différé de 411,75 € et 624 €, si l'arrondi est signalé ; présentation de la dette consolidée par une seule ligne au crédit d'un compte 164 « retraité ».

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 9 § 4.2.1, 5.1.1, appendice A | Passif au coût amorti ; évaluation initiale nette des coûts de transaction ; taux d'intérêt effectif | [V] | F04 R11, § 19.3 |
| PCG art. 212-11 ; IAS 12 § 15 | Répartition des frais d'émission ; impôt différé passif | [V] | F04 § 19.2, R11 |

---

### 1.9 a Antennes de poursuite produites par le groupe (3 pts)

**Calcul (1 pt).**

| | SA THALVÉSIS | Groupe | Écart |
|---|---:|---:|---:|
| Valeur brute | 1 800 000 | 1 350 000 | 450 000 |
| Amortissement 2026 (10 ans, 6 mois) | 90 000 | 67 500 | 22 500 |
| Valeur nette au 31/12/2026 | 1 710 000 | 1 282 500 | **427 500** |

- Résultat interne à éliminer au 31/12/2026 : marge de 450 000 € diminuée de l'excédent d'amortissement de 22 500 € = **427 500 €** (0,5 pt).
- La base fiscale des antennes est leur valeur chez la SA THALVÉSIS (1 710 000) : la valeur consolidée, inférieure, fait naître un **impôt différé actif** de 427 500 × 25 % = **106 875 €** ; effet net sur le résultat : – 427 500 × 75 % = **– 320 625 €**, imputé à THALVÉSIS Industrie, société qui a réalisé le résultat (manuel, point 8), et revenant en totalité au groupe (0,5 pt).

**Présentation (0,5 pt).** Le coût d'un actif produit par l'entité pour elle-même se détermine comme celui d'un actif acquis, après élimination de **tous les profits internes** [V IAS 16 § 22 ; F04 § 17.3] : les antennes figurent pour leur coût de production de 1 350 000 €. Au compte de résultat par nature, la vente interne de 1 800 000 € disparaît ; les coûts de production des antennes, qui restent dans les charges par nature de THALVÉSIS Industrie (matières, personnel, amortissements), sont neutralisés par une **production immobilisée** de 1 350 000 € (compte 722) ; la dotation aux amortissements du groupe est calculée sur ce coût.

**C5 – Bilan, 31/12/2026 – Élimination du résultat interne sur les antennes** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2815 | Amortissements des matériels industriels (90 000 – 67 500) | 22 500 | |
| IDA | Impôt différé actif (427 500 × 25 %) | 106 875 | |
| RST.INDUSTRIE | Résultat THALVÉSIS Industrie (427 500 × 75 %) | 320 625 | |
| 2154 | Matériels industriels (1 800 000 – 1 350 000) | | 450 000 |

**C5R – Compte de résultat** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 701 | Ventes de produits finis (THALVÉSIS Industrie) | 1 800 000 | |
| 722 | Production immobilisée – immobilisations corporelles | | 1 350 000 |
| 68112 | Dotations aux amortissements des immobilisations corporelles (SA THALVÉSIS) | | 22 500 |
| CH_ID | Produit d'impôt différé | | 106 875 |
| RES_CR | Résultat | | 320 625 |

**Réponses tolérées** : correction de l'amortissement imputée à la SA THALVÉSIS (résultat de THALVÉSIS Industrie – 337 500, de la SA + 16 875), sans effet sur le partage puisque les deux sociétés reviennent en totalité au groupe ; vente interne éliminée contre les charges par nature si la production immobilisée est expliquée.

**Erreurs fréquentes** : marge éliminée sans correction de l'amortissement ; amortissement sur douze mois ; impôt différé passif ; vente interne laissée dans le chiffre d'affaires consolidé (`JUR-G01`, `JUR-F04`).

### 1.9 b Terminaux et dividende (1 pt)

**C6 / C6R – Ventes de terminaux et solde réciproque** (0,5 pt). Tous les terminaux ont été revendus avant la clôture : aucune marge interne ne subsiste en stock ; seuls les produits, les charges et le solde réciproques sont éliminés, sans effet sur le résultat [V IFRS 10 B86 c) ; F04 R14].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 401 | Fournisseurs (SA THALVÉSIS) | 3 120 000 | |
| 411 | Clients (THALVÉSIS Industrie) | | 3 120 000 |
| 701 | Ventes de produits finis (THALVÉSIS Industrie) | 26 400 000 | |
| 607 | Achats de marchandises (SA THALVÉSIS) | | 26 400 000 |

**C7 / C7R – Dividende de PESKAVI** (0,5 pt). Le dividende de 600 000 € reçu par la SA THALVÉSIS provient de résultats déjà compris dans les réserves consolidées : il est retiré de son résultat et reclassé en réserves ; les 400 000 € versés aux fondateurs ont déjà diminué les capitaux propres de PESKAVI, donc les PNC.

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.THALVESIS | Résultat SA THALVÉSIS | 600 000 | |
| RSV.THALVESIS | Réserves SA THALVÉSIS | | 600 000 |
| 7611 | Revenus des titres de participation (SA THALVÉSIS) | 600 000 | |
| RES_CR | Résultat | | 600 000 |

**Erreurs fréquentes** : élimination du dividende total (1 000 000) ; marge éliminée sur des terminaux qui ne sont plus en stock.

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 22 ; IFRS 10 B86 c) | Actif produit pour soi-même : profits internes éliminés ; élimination des opérations intragroupe | [V] (présentation par nature : S) | F04 § 17.3, R14 |

---

### 1.10 a Actif net identifiable et goodwill de PESKAVI (3 pts)

**Marque PESKAVI (0,5 pt).** L'acquéreur comptabilise les immobilisations incorporelles identifiables acquises que l'acquise n'avait pas comptabilisées parce qu'elle les avait développées en interne, par exemple une marque [V IFRS 3 § 13 ; F03 § 29.2] ; il les évalue à leur juste valeur à la date d'acquisition [V § 18] : **4 000 000 €**. Sa durée d'utilité étant indéterminée, elle n'est pas amortie [V IAS 38 § 88, 107 ; F05 § 11]. Base fiscale nulle : impôt différé passif de 1 000 000 €, soit un écart d'évaluation net de **3 000 000 €** (l'exception du goodwill ne s'applique pas à une marque).

**Litige (0,5 pt).** Au 01/01/2025, PESKAVI avait une **obligation actuelle** née d'un événement passé (rupture sans préavis du contrat en novembre 2024), non provisionnée parce qu'une sortie de trésorerie n'était pas probable : c'est un passif éventuel [V IAS 37 § 10]. Dans un regroupement, il est comptabilisé à sa **juste valeur** dès lors que celle-ci est évaluable de manière fiable, **même si la sortie n'est pas probable** [V IFRS 3 § 23 ; F05 § 15] : passif de **600 000 €**, impôt différé actif de 150 000 € (charge déductible au paiement), soit **– 450 000 €** net.

**Frais d'acquisition des titres (0,5 pt).** Les frais connexes à l'acquisition sont des **charges** de la période où les services sont reçus [V IFRS 3 § 53 ; F05 § 2] : les 240 000 € sont des charges de 2025 dans les comptes consolidés ; la contrepartie transférée est le seul prix de **11 400 000 €** (et non 11 640 000 €). Leur effet fiscal est traité selon la convention du manuel (point 7 ; questions 1.6 et 1.10 b).

**Goodwill partiel (1,5 pt).**

| Élément | Montant |
|---|---:|
| Capitaux propres de PESKAVI au 01/01/2025 (1 500 000 + 6 900 000) | 8 400 000 |
| + Marque, nette d'impôt différé (4 000 000 × 75 %) | 3 000 000 |
| – Passif lié au litige, net d'impôt différé (600 000 × 75 %) | – 450 000 |
| = **Actif net identifiable à la juste valeur** | **10 950 000** |
| Quote-part acquise (60 %) | 6 570 000 |
| Contrepartie transférée (prix, hors frais) | 11 400 000 |
| **Goodwill partiel** (11 400 000 – 6 570 000) | **4 830 000** |

(0,5 pt pour l'actif net identifiable, 0,5 pt pour la quote-part et le coût, 0,5 pt pour le goodwill.) Le goodwill est égal à la contrepartie transférée augmentée des PNC, diminuée de l'actif net identifiable [V IFRS 3 § 32] ; avec la méthode retenue par le manuel, les PNC sont évaluées à leur quote-part de l'actif net identifiable (40 % × 10 950 000 = 4 380 000 € au 01/01/2025) [V § 19] : seul le goodwill du groupe est comptabilisé. Aucun impôt différé n'est constaté sur le goodwill [V IAS 12 § 15 a)]. Il n'est pas amorti et n'a pas perdu de valeur (manuel, point 6).

**Réponses tolérées** : goodwill présenté comme coût – quote-part de l'actif net comptable – quote-part des écarts d'évaluation nets (même résultat).

**Erreurs fréquentes** : frais inclus dans le coût d'acquisition (règle française) ; marque ou passif retenus pour leur montant brut ; passif lié au litige écarté parce que la sortie n'était pas probable ; impôt différé sur le goodwill (`JUR-G02`, `JUR-F07`).

### 1.10 b Marque et frais d'acquisition des titres : écritures (1,5 pt)

**C8 – Bilan de PESKAVI retraité, 31/12/2026 – Marque PESKAVI** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 205 | Concessions et droits similaires – marque PESKAVI | 4 000 000 | |
| IDP | Impôt différé passif (4 000 000 × 25 %) | | 1 000 000 |
| RSV.PESKAVI | Réserves PESKAVI – écart d'évaluation net | | 3 000 000 |

La marque n'étant pas amortie, l'écriture est identique à chaque clôture ; l'écart d'évaluation figure dans les réserves de PESKAVI à la date d'acquisition, éliminées avec les titres.

**C9 – Bilan, 31/12/2026 – Frais d'acquisition des titres PESKAVI en charges de 2025** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RSV.THALVESIS | Réserves SA THALVÉSIS (240 000 × 75 %) | 180 000 | |
| IDA | Impôt différé actif (240 000 × 25 %, convention du manuel) | 60 000 | |
| 261.THALVESIS | Titres de participation PESKAVI (frais incorporés) | | 240 000 |

Contrôle de la convention : avec C1, les réserves diminuent de 180 000 – 36 000 = 144 000 € et l'impôt différé net est un actif de 60 000 – 24 000 = 36 000 €. En 2025, les comptes consolidés supportent la charge de 240 000 € et son économie d'impôt totale de 60 000 € (12 000 € dans l'impôt exigible de 2025, 48 000 € d'impôt différé), soit – 180 000 €, contre – 36 000 € (dotation de 48 000 € nette de 12 000 €) dans les comptes individuels : écart de – 144 000 €. En 2026, le résultat consolidé n'est pas touché par les frais (dotation annulée, économie exigible de 12 000 € compensée par la reprise de 12 000 € d'impôt différé).

**Réponses tolérées** : écritures C1 et C9 regroupées en une écriture (IDA net de 36 000 €).

### 1.10 c Passif lié au litige et son règlement (1,5 pt)

**Traitement (0,75 pt).**
- **2025** : après l'acquisition, le passif éventuel est évalué au plus élevé du montant qui serait comptabilisé selon IAS 37 et du montant initial [V IFRS 3 § 56 ; F05 § 15]. Au 31/12/2025, la sortie restant peu probable, le montant IAS 37 est nul : le passif reste à **600 000 €** et le résultat consolidé de 2025 n'est pas touché (0,25 pt).
- **2026** : PESKAVI a versé 750 000 € et les a passés en charges. Dans les comptes consolidés, l'indemnité **éteint le passif** constaté à l'acquisition à hauteur de 600 000 € : cette part n'est pas une charge du groupe, qui l'a déjà prise en compte dans le prix payé et le goodwill ; seuls **150 000 €** restent en charges. L'impôt différé actif de 150 000 € est repris, l'indemnité ayant été déduite dans l'impôt exigible de PESKAVI de 2026. Effet sur le résultat retraité de PESKAVI : + 600 000 – 150 000 = **+ 450 000 €**, partagé 60 / 40 (0,25 pt).
- Le goodwill n'est pas modifié : le règlement est un événement postérieur à l'acquisition et les valeurs déterminées à cette date ne font l'objet d'aucun ajustement (manuel, point 6) (0,25 pt).

**C10 – Bilan de PESKAVI retraité, 31/12/2026 – Passif lié au litige, éteint en 2026** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RSV.PESKAVI | Réserves PESKAVI – écart d'évaluation net du passif (600 000 × 75 %) | 450 000 | |
| RST.PESKAVI | Résultat PESKAVI – charge annulée à hauteur du passif (600 000 × 75 %) | | 450 000 |

Le passif et l'impôt différé actif constatés à l'acquisition n'existent plus au 31/12/2026 : l'écriture de bilan se réduit au transfert entre les réserves (écart d'évaluation à l'acquisition) et le résultat de 2026.

**C10R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CH_ID | Charge d'impôt différé (impôt différé actif repris) | 150 000 | |
| RES_CR | Résultat | 450 000 | |
| 658 | Pénalités et autres charges – indemnité couverte par le passif | | 600 000 |

**Réponses tolérées** : présentation en deux temps (passif porté à 750 000 € selon IAS 37 lors de l'assignation, charge de 150 000 €, puis paiement imputé sur le passif), même effet ; reprise de provision au compte 7815 au lieu de la diminution du compte 658.

**Erreurs fréquentes** : indemnité laissée en charges pour 750 000 € (le passif serait compté deux fois) ; goodwill diminué de 600 000 € en 2026 ; impôt différé actif maintenu au bilan (`JUR-G06`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 18, 19, 32, 53 ; IAS 38 § 88, 107 ; IAS 12 § 15 a) | Marque non comptabilisée par l'acquise ; juste valeur ; goodwill partiel ; frais connexes ; durée indéterminée ; pas d'impôt différé sur le goodwill | [V] | F03 § 29.2 ; F05 § 2, § 11 |
| IFRS 3 § 22, 23, 56 ; IAS 37 § 10, 27 | Passif éventuel repris : comptabilisation à la juste valeur, évaluation ultérieure | [V] (règlement en 2026 : S) | F05 § 15 |
| CGI art. 209, VII ; convention du manuel | Frais d'acquisition des titres déductibles sur cinq ans ; impôt différé actif net | [V] / convention | F04 § 15, § 18.1 |

---

### 1.11 a Partage des capitaux propres de PESKAVI (5 pts)

**Tableau de partage (2,5 pt).**

| | Total | Groupe (60 %) | PNC (40 %) |
|---|---:|---:|---:|
| Capital | 1 500 000 | 900 000 | 600 000 |
| Réserves retraitées : 9 300 000 + 3 000 000 – 450 000 | 11 850 000 | 7 110 000 | 4 740 000 |
| Capitaux propres hors résultat | 13 350 000 | 8 010 000 | 5 340 000 |
| Élimination des titres (11 640 000 – 240 000) | | – 11 400 000 | |
| Goodwill | | + 4 830 000 | |
| **Réserves consolidées / PNC hors résultat** | | **1 440 000** | **5 340 000** |
| Résultat retraité : 3 200 000 + 450 000 | 3 650 000 | **2 190 000** | **1 460 000** |
| **Total** | | | **6 800 000** |

(0,5 pt pour les réserves retraitées, 0,5 pt pour le résultat retraité, 0,5 pt pour l'élimination des titres et le goodwill, 0,5 pt pour la part du groupe, 0,5 pt pour les PNC.) Contrôle : les réserves consolidées issues de PESKAVI (1 440 000) sont égales à 60 % de l'augmentation des capitaux propres retraités hors résultat depuis l'acquisition : 60 % × (13 350 000 – 10 950 000) = 1 440 000 € ; les PNC au 31/12/2026 (6 800 000 = 40 % × 17 000 000) sont égales aux PNC à l'acquisition (4 380 000), augmentées de 40 % de cette augmentation (960 000) et de 40 % du résultat retraité de 2026 (1 460 000).

**C11 – Bilan, 31/12/2026 – Élimination des titres PESKAVI, goodwill partiel et partage** (2,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.PESKAVI | Capital PESKAVI | 1 500 000 | |
| RSV.PESKAVI | Réserves PESKAVI retraitées | 11 850 000 | |
| RST.PESKAVI | Résultat PESKAVI retraité | 3 650 000 | |
| EA | Goodwill partiel de PESKAVI | 4 830 000 | |
| 261.THALVESIS | Titres PESKAVI (11 640 000 – 240 000) | | 11 400 000 |
| RSV_G | Réserves consolidées – part du groupe | | 1 440 000 |
| RST_G | Résultat consolidé – part du groupe | | 2 190 000 |
| RSV_M | Participations ne donnant pas le contrôle – réserves | | 5 340 000 |
| RST_M | Participations ne donnant pas le contrôle – résultat | | 1 460 000 |

**Réponses tolérées** : élimination des titres pour 11 640 000 € si l'écriture C9 n'a pas été passée, à condition que les frais soient sortis des réserves consolidées par une écriture distincte (même résultat) ; goodwill constaté dans une écriture séparée.

**Erreurs fréquentes** : partage des capitaux propres non retraités ; goodwill recalculé sur les capitaux propres de clôture ; dividende déduit une seconde fois des réserves ; PNC calculées sur le goodwill (`JUR-G04`).

### 1.11 b Partage des capitaux propres de THALVÉSIS Industrie (2 pts)

**Tableau de partage (1 pt).**

| | Total | Groupe (100 %) |
|---|---:|---:|
| Capital | 8 000 000 | 8 000 000 |
| Réserves | 21 600 000 | 21 600 000 |
| Élimination des titres (souscription au pair en 2016) | | – 8 000 000 |
| **Réserves consolidées** | | **21 600 000** |
| Résultat retraité : 4 380 000 + 163 275 – 320 625 | 4 222 650 | **4 222 650** |

Aucun goodwill (filiale constituée par la SA THALVÉSIS), aucune PNC ; le résultat retraité comprend les droits de mutation de l'atelier (question 1.7 a) et le résultat interne sur les antennes (question 1.9 a).

**C12 – Bilan, 31/12/2026 – Élimination des titres THALVÉSIS Industrie et partage** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.INDUSTRIE | Capital THALVÉSIS Industrie | 8 000 000 | |
| RSV.INDUSTRIE | Réserves THALVÉSIS Industrie | 21 600 000 | |
| RST.INDUSTRIE | Résultat THALVÉSIS Industrie retraité | 4 222 650 | |
| 261.THALVESIS | Titres THALVÉSIS Industrie | | 8 000 000 |
| RSV_G | Réserves consolidées – part du groupe | | 21 600 000 |
| RST_G | Résultat consolidé – part du groupe | | 4 222 650 |

### 1.11 c Capitaux propres consolidés au 31/12/2026 (2,5 pts)

| | Réserves | Résultat 2026 |
|---|---:|---:|
| SA THALVÉSIS, comptes individuels | 52 800 000 | 9 640 000 |
| C1 dérogatoires éliminés | + 36 000 | + 36 000 |
| C3 location du téléport | – 41 979 | – 33 609 |
| C4 emprunt au coût amorti | + 1 235 | + 637 |
| C7 dividende de PESKAVI | + 600 000 | – 600 000 |
| C9 frais d'acquisition des titres | – 180 000 | |
| **SA THALVÉSIS retraitée** | **53 215 256** | **9 043 028** |
| THALVÉSIS Industrie (question 1.11 b) | 21 600 000 | 4 222 650 |
| PESKAVI, part du groupe, goodwill compris (question 1.11 a) | 1 440 000 | 2 190 000 |
| **Total attribuable aux propriétaires de la SA THALVÉSIS** | **76 255 256** | **15 455 678** |

(1 pt pour les réserves consolidées, 0,75 pt pour le résultat.)

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital | 18 000 000 |
| Primes d'émission | 6 500 000 |
| Réserves consolidées | 76 255 256 |
| Résultat de l'exercice | 15 455 678 |
| **Capitaux propres attribuables aux propriétaires de la SA THALVÉSIS** | **116 210 934** |
| **Participations ne donnant pas le contrôle** (dont résultat 1 460 000) | **6 800 000** |
| **Total des capitaux propres** | **123 010 934** |

(0,75 pt.) Résultat net de l'ensemble consolidé : 15 455 678 + 1 460 000 = 16 915 678 €. Le capital et les primes consolidés sont ceux de la mère ; les PNC font partie des capitaux propres [V IFRS 10 § 22 ; F03 § 3]. Contrôle global : capitaux propres individuels (86 940 000 + 33 980 000 + 14 000 000) – titres pour leur valeur individuelle (8 000 000 + 11 640 000) + retraitements nets d'impôt au bilan (dérogatoires 72 000, impôt différé actif sur les frais 60 000, location – 75 588, emprunt 1 872, atelier 163 275, antennes – 320 625, marque 3 000 000) + goodwill 4 830 000 = 123 010 934 €.

**Erreurs fréquentes** : capital des filiales ajouté à celui de la mère ; PNC présentées hors des capitaux propres ; goodwill oublié dans les réserves consolidées ; dividende éliminé sans contrepartie en réserves (`JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86, B94 | Élimination des titres, PNC dans les capitaux propres, attribution du résultat | [V] | F03 § 3, § 21.2 ; F05 § 3 |

---

### 1.12 a État de la situation financière consolidé au 31/12/2026 (4,5 pts)

**Impôts différés, compensés par société (manuel, point 1)** [V IAS 12 § 74 ; F04 § 1] :
- SA THALVÉSIS : 60 000 (frais) – 24 000 (dérogatoires) + 25 196 (location) + 106 875 (antennes, dont la base fiscale est chez la SA) – 624 (emprunt) = **actif net de 167 447 €** ;
- THALVÉSIS Industrie : **passif de 54 425 €** (atelier) ;
- PESKAVI : **passif de 1 000 000 €** (marque ; l'impôt différé actif du litige a été repris en 2026) ;
- soit un actif d'impôt différé de 167 447 € et un passif d'impôt différé de 1 054 425 €.

| ACTIF | 31/12/2026 |
|---|---:|
| Goodwill | 4 830 000 |
| Autres immobilisations incorporelles (marque PESKAVI 4 000 000, logiciels 6 420 000) | 10 420 000 |
| Immobilisations corporelles | 58 760 000 |
| Droit d'utilisation (téléport) | 2 679 840 |
| Actifs financiers non courants | 1 180 000 |
| Actifs d'impôt différé | 167 447 |
| **Actifs non courants** | **78 037 287** |
| Stocks | 38 950 000 |
| Clients et autres débiteurs | 46 300 000 |
| Trésorerie et équivalents de trésorerie | 21 234 000 |
| **Actifs courants** | **106 484 000** |
| **Total de l'actif** | **184 521 287** |

| CAPITAUX PROPRES ET PASSIF | 31/12/2026 |
|---|---:|
| Capital | 18 000 000 |
| Primes d'émission | 6 500 000 |
| Réserves consolidées | 76 255 256 |
| Résultat de l'exercice | 15 455 678 |
| **Capitaux propres attribuables aux propriétaires de la société mère** | **116 210 934** |
| Participations ne donnant pas le contrôle | 6 800 000 |
| **Total des capitaux propres** | **123 010 934** |
| Emprunt bancaire (coût amorti) | 11 915 304 |
| Dette locative – part à plus d'un an | 2 478 849 |
| Passifs d'impôt différé | 1 054 425 |
| Provisions – part à plus d'un an | 2 140 000 |
| **Passifs non courants** | **17 588 578** |
| Dette locative – part à moins d'un an | 301 775 |
| Provisions – part à moins d'un an | 980 000 |
| Fournisseurs et autres créditeurs | 41 260 000 |
| Dettes d'impôt exigible | 1 380 000 |
| **Passifs courants** | **43 921 775** |
| **Total des capitaux propres et du passif** | **184 521 287** |

**Barème (4,5 pt)** : classement courant / non courant et structure de l'état (1 pt) [V IAS 1 § 60, 66, 69 ; F14 § 2.2] ; impôts différés compensés par société, en non courant (1 pt) [V IAS 1 § 56] ; dette locative ventilée (part en capital du loyer de 2027 en courant) (0,5 pt) ; emprunt remboursable en 2029 en non courant (0,25 pt) ; goodwill, marque et droit d'utilisation, ce dernier présenté séparément [V IFRS 16 § 47] (0,5 pt) ; capitaux propres attribuables aux propriétaires et PNC au sein des capitaux propres [V IAS 1 § 54 ; IFRS 10 § 22] (0,75 pt) ; totaux et équilibre (0,5 pt). L'équilibre avec la trésorerie fournie (21 234 000 €) confirme l'ensemble des réponses précédentes.

**Réponses tolérées** : goodwill inclus dans les immobilisations incorporelles ; droit d'utilisation inclus dans les immobilisations corporelles s'il est mentionné en note ; impôts différés présentés sans compensation (actif 192 071 €, passif 1 079 049 €) si le candidat ne retient pas le point 1 du manuel en le signalant (0,5 pt sur 1) ; impôt différé actif des antennes compensé chez THALVÉSIS Industrie, société à laquelle le manuel impute le résultat interne (actif net de la SA 60 572 €, actif net de THALVÉSIS Industrie 52 450 €, passif de PESKAVI 1 000 000 € ; actif total 113 022 €, passif 1 000 000 €, même solde net de 886 978 €) (0,75 pt sur 1).

**Erreurs fréquentes** : PNC entre les capitaux propres et les dettes ; impôts différés en courant ; dette locative entièrement non courante ; état intitulé « bilan » avec les rubriques du règlement ANC (`JUR-F07`).

### 1.12 b Présentation à compter de 2027 (0,5 pt)

La norme **IFRS 18** « Présentation et informations à fournir dans les états financiers », adoptée par le règlement (UE) 2026/338, remplace IAS 1 pour les exercices ouverts à compter du 01/01/2027 : elle régira la présentation des comptes consolidés du groupe à partir de l'exercice 2027 [V F14 § 0 ; F99].

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 54, 56, 60, 61, 66, 69 ; IAS 12 § 74 ; IFRS 16 § 47 ; IFRS 10 § 22 | Postes, classement courant / non courant, impôts différés non courants et compensés, droit d'utilisation, PNC | [V] | F14 § 2.2 ; F04 § 1, § 9.6 |
| Règlement (UE) 2026/338 ; IFRS 18 § C1 | IFRS 18 applicable aux exercices ouverts à compter du 01/01/2027 | [V] | F14 § 0 ; F99 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification, distinction avec une cession et une scission, branche complète, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur de plein droit, absence d'engagement de conservation, sursis, provision pour litige, plus-value de cession future | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 3 |
| 2.3 a) Nombre d'actions, augmentation de capital, prime d'apport | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1,25 |
| 2.3 b) Répartition du capital de MÉRIVANE après l'opération | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1,25 |
| 2.4 Soulte du projet, limite légale, tolérance fiscale, conseil | `1.2.b` Déterminer une soulte simple et vérifier sa légalité ; `1.1.b` | 1,5 |
| 2.5 Situation de contrôle, sens et mode d'évaluation des apports | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2,5 |
| 2.6 Provision pour impôts, fonds commercial, composition de l'apport | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 4 |
| 2.7 a) KERDALEC : apport, actions et soulte reçues, participation | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2 |
| 2.7 b) MÉRIVANE : augmentation de capital, soulte, réalisation des apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 3 |
| 2.8 MÉRIVANE : frais de l'opération, dette réciproque | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.9 Note à M. KERDALEC | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2,5 |
| **Total** | | **25** |

---

### 2.1 Qualification et référentiel (2 pts)

- *Qualification (0,75 pt).* L'opération n'est pas une vente : c'est un **apport partiel d'actif**. KERDALEC transmet à MÉRIVANE, société existante, un ensemble d'actifs et de passifs qui forme une **branche autonome** (les diagnostics immobiliers de l'agence de Morlaix) et c'est **KERDALEC elle-même** qui reçoit en échange des actions nouvelles de MÉRIVANE, avec une soulte d'arrondi [V PCG art. 710-2, F01 § 1]. KERDALEC **n'est pas dissoute** : elle garde les vérifications réglementaires, et la branche est remplacée, à son actif, par une participation dans MÉRIVANE. L'option des deux sociétés pour le régime juridique des scissions est permise par le Code de commerce [V C. com. L. 236-27, al. 1, F01 § 4] : l'opération reste un apport partiel d'actif, mais elle suit les règles de la scission, notamment la limite de la soulte (2.4).
- *Différence avec une cession (0,25 pt).* Dans une **cession**, MÉRIVANE paierait un **prix en numéraire** : KERDALEC encaisserait de la trésorerie, serait imposée immédiatement sur la plus-value et ne deviendrait pas associée de MÉRIVANE, qui devrait financer le prix. Dans l'apport, la branche est payée **en actions émises** par MÉRIVANE, sans sortie de trésorerie (hors soulte d'arrondi), et KERDALEC reste exposée, par sa participation, à l'activité qu'elle apporte.
- *Différence avec une scission (0,25 pt).* Dans une **scission**, KERDALEC transmettrait **tout son patrimoine** à plusieurs sociétés et **disparaîtrait**, et ce sont **ses associés**, la famille KERDALEC, qui recevraient les titres des bénéficiaires [V C. com. L. 236-18, al. 1 et 3, F01 § 1]. Ici, une partie seulement du patrimoine est transmise, à une seule société, et KERDALEC subsiste et reçoit elle-même les titres.
- *Branche complète d'activité (0,5 pt).* Fiscalement, la branche complète est l'ensemble des éléments d'actif et de passif d'une division qui constituent, du point de vue de l'organisation, une **exploitation autonome**, capable de fonctionner par ses propres moyens ; elle s'apprécie dans l'organisation de l'**apporteuse** [V BOI-IS-FUS-20-20 § 10 à 90, F02 § 1]. L'agence de Morlaix a ses **locaux propres** (terrain et local où aucune autre activité n'est exercée), son **personnel** (14 salariés affectés à la seule agence, qui font partie de la branche), sa **clientèle** distincte (notaires, agences, particuliers, aucun client commun avec les vérifications), son **matériel**, ses véhicules et son logiciel de planification, ses créances et ses dettes, et même le litige qui s'y rattache. Les services communs (comptabilité, paie, trésorerie) peuvent rester à Quimper sans priver la branche de son autonomie, et aucun élément étranger à l'exploitation n'est apporté.
- *Référentiel (0,25 pt).* L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié), qui vise les apports partiels d'actif rémunérés par des titres et retracés dans un traité et fixe le mode d'évaluation des apports [V PCG art. 710-1, 720-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur (3 pts)

- *Conditions et plein droit (0,5 pt).* Les deux sociétés sont **soumises à l'IS** [V CGI art. 210 C-1, F02 § 1] ; l'opération est un apport partiel d'actif au sens fiscal, c'est-à-dire l'apport, sans dissolution, d'une **branche complète d'activité** contre des titres de la bénéficiaire [V CGI art. 210-0 A, I, 4°, F02 § 1], ce que montre la question 2.1 ; elle répond à un **motif économique** valable (recentrage de KERDALEC sur les vérifications, croissance de MÉRIVANE) [V CGI art. 210-0 A, III, F02 § 1]. Le régime de l'art. 210 A s'applique alors **de plein droit** à l'apport d'une branche complète [V CGI art. 210 B-1, texte relu le 13/12/2026, F02 § 1], sous réserve que la soulte reste inférieure à la valeur d'une action (2.4).
- *Pas d'engagement de conservation (0,75 pt).* M. KERDALEC se trompe : depuis le **1er janvier 2018**, l'apport d'une branche complète n'exige plus l'engagement de conserver pendant trois ans les titres reçus, que la loi de finances rectificative pour 2017 a supprimé pour les apports non soumis à agrément [V BOFiP BOI-IS-FUS-20-40, remarque, F02 § 1]. L'**agrément**, et l'engagement de conservation de **trois ans** qui l'accompagne, ne visent que les apports qui **ne forment pas une branche complète** [V CGI art. 210 B-3, F02 § 1]. KERDALEC pourra donc céder les actions MÉRIVANE en 2029 sans remettre en cause le régime de faveur de l'apport.
- *Sursis d'imposition chez KERDALEC (0,5 pt).* La **plus-value d'apport** de 1 013 000 – 452 000 = **561 000 €** n'est **pas soumise à l'IS** en 2027 [V CGI art. 210 A-1, sur renvoi de l'art. 210 B-1, F02 § 2] : comptabilisée en produit exceptionnel (2.7), elle est **déduite de manière extra-comptable** du résultat imposable de 2027. Ce n'est pas une exonération définitive : la plus-value est mise en **sursis** et sera rattrapée lors de la cession des actions reçues (ci-dessous). Les résultats propres de la branche ne sont pas imposés immédiatement, alors même que l'apport constitue une cessation partielle d'entreprise [V BOI-IS-FUS-20-40-30 § 100, F02 § 1].
- *Provision pour litige (0,5 pt).* La provision de 40 000 €, déduite lors de sa constitution, quitte le bilan de KERDALEC avec la branche ; elle **n'est pas imposée chez l'apporteuse**, les provisions de la branche n'étant soumises à l'IS que **si elles sont devenues sans objet** [V BOI-IS-FUS-20-40-30 § 110, F02 § 1], ce qui n'est pas le cas (l'expert la juge toujours adaptée). MÉRIVANE la reprend à son passif et s'engage à la rapporter à son résultat si elle devient sans objet [V CGI art. 210 A-2 et 3 a, F02 § 2 et § 4].
- *Cession des actions en 2029 (0,75 pt).* Les plus-values de cession des titres remis en contrepartie de l'apport sont calculées par référence à la **valeur fiscale des biens apportés** dans les écritures de KERDALEC [V CGI art. 210 B-2, F02 § 1], soit **452 000 €** (valeurs fiscales égales aux valeurs comptables, annexe 2.4) :
  - plus-value imposable : 1 160 000 – 452 000 = **708 000 €** (0,25) ;
  - plus-value comptable : 1 160 000 – 1 012 968 = **147 032 €**, les actions figurant au bilan pour leur valeur d'apport (2.7 a) (0,25) ;
  - écart : 708 000 – 147 032 = **560 968 €**, soit la plus-value d'apport en sursis (561 000 €) diminuée de la soulte encaissée (32 €) : la cession fait tomber le sursis et l'impôt « économisé » en 2027 devient exigible, selon le régime d'imposition de la cession, qui n'est pas à traiter (0,25).

---

### 2.3 Rémunération et répartition du capital (2,5 pts)

**a) Nombre d'actions, augmentation de capital et prime d'apport (1,25 pt)**
- *Nombre d'actions (0,5 pt).* Dans un apport partiel d'actif, le nombre d'actions se déduit directement de la valeur de la branche et de la valeur d'une action de la bénéficiaire [V F01 § 4] : 1 013 000 / 72 = **14 069,44 actions**, soit **14 069 actions** entières de 10 €. Cette valeur est celle du traité, quel que soit le mode d'évaluation des apports [V PCG art. 740-1, F01 § 1]. La fraction de 0,44 action est payée en espèces : 1 013 000 – 14 069 × 72 = 1 013 000 – 1 012 968 = **32 €** de soulte d'arrondi.
- *Augmentation de capital (0,25 pt).* 14 069 × 10 = **140 690 €**.
- *Prime d'apport (0,5 pt).* Valeur des apports – augmentation de capital – soulte : 1 013 000 – 140 690 – 32 = **872 278 €**. Contrôle : 14 069 × (72 – 10) = 872 278 €. La soulte, payée par MÉRIVANE, ne rémunère pas une part du capital : elle diminue la prime [V F01 § 4 et § 9].

**b) Répartition du capital de MÉRIVANE après l'opération (1,25 pt)**

| Associé | Actions avant | Actions émises | Actions après | % du capital et des droits de vote |
|---|---:|---:|---:|---:|
| Mme Rozenn TALÉVEC | 20 000 | | 20 000 | 51,19 % |
| Mme Klervi TALÉVEC | 2 500 | | 2 500 | 6,40 % |
| M. Maël TALÉVEC | 2 500 | | 2 500 | 6,40 % |
| SA KERDALEC Contrôle | – | 14 069 | 14 069 | 36,01 % |
| **Total** | **25 000** | **14 069** | **39 069** | **100 %** |

Tableau (0,75) ; commentaire (0,5) : la famille TALÉVEC passe de 100 % à **63,99 %** et Mme Rozenn TALÉVEC garde seule la **majorité des droits de vote** (51,19 %) et la présidence ; KERDALEC devient un associé important, mais **minoritaire** (36,01 %), sans pacte ni dirigeant désigné. Le capital de MÉRIVANE passe à 39 069 × 10 = **390 690 €**. Cette répartition fonde l'analyse du sens de l'opération (2.5).

---

### 2.4 Soulte du projet de traité (1,5 pt)

- *Soulte du projet (0,25 pt).* Arrondi à la dizaine inférieure : **14 060 actions**, soit 1 012 320 € ; soulte : 1 013 000 – 1 012 320 = **680 €** (9,44 actions).
- *Limite légale (0,5 pt).* L'apport étant soumis au régime juridique des scissions, la soulte en espèces ne peut dépasser **10 % de la valeur nominale des actions attribuées** [V C. com. L. 236-27, al. 1, et L. 236-18, al. 3, relus le 13/12/2026, F01 § 4] : 10 % × 14 060 × 10 = **14 060 €**. La soulte de 680 € est **légale**.
- *Tolérance fiscale (0,5 pt).* Le régime de faveur est réservé aux apports qui ne procurent aucune liquidité à l'apporteuse ; il n'est pas refusé lorsque la soulte est **inférieure à la valeur d'une seule action** de la bénéficiaire [V BOI-IS-FUS-20-20 § 130, F02 § 1]. Or 680 € > **72 €** : contrairement à ce que pense M. KERDALEC, la soulte du projet n'est pas sans importance, car elle **expose l'apport à la perte du régime de faveur**, c'est-à-dire à l'imposition immédiate de la plus-value d'apport (561 000 × 25 % = 140 250 € d'IS, ordre de grandeur), pour un arrondi de 680 €. La condition fiscale est plus stricte que la limite légale.
- *Conseil (0,25 pt).* Émettre **9 actions de plus**, soit **14 069 actions**, avec une soulte d'arrondi de **32 €**, inférieure à la valeur d'une action et au plafond légal (14 069 €) ; la valeur reçue par KERDALEC (1 012 968 + 32 = 1 013 000 €) reste égale à celle de la branche, sans transfert de valeur [V BOI-IS-FUS-30-20 § 20 et 30, F02 § 1], et la répartition du capital est celle de la question 2.3 b.

---

### 2.5 Mode d'évaluation des apports (2,5 pts)

- *Situation de contrôle (0,75 pt).* Aucune des deux sociétés ne détient d'action de l'autre ; MÉRIVANE est contrôlée par Mme Rozenn TALÉVEC (80 %), KERDALEC par la famille KERDALEC (100 %), sans lien entre les deux familles ; aucune entité ne contrôle les deux sociétés ; il n'existe aucun pacte, aucune situation de contrôle partagé (annexe 2.1). L'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1 et 741-2, F01 § 2.1].
- *Sens de l'opération (0,75 pt).* Après l'opération, KERDALEC détient **36,01 %** de MÉRIVANE (2.3 b) : elle **perd le contrôle** de la branche apportée, désormais exploitée par une société qu'elle ne dirige pas, et **ne prend pas le contrôle** de MÉRIVANE, dont Mme TALÉVEC garde la majorité (51,19 %) et la présidence, la famille détenant 63,99 %. L'apport est réalisé **à l'endroit** [V PCG art. 742-1, F01 § 2.2] : la branche est la cible, MÉRIVANE l'initiatrice. Avec la rémunération du projet (14 060 actions, 36,00 %), la conclusion est identique.
- *Mode d'évaluation (0,5 pt).* Apport **à l'endroit sous contrôle distinct** : **valeur réelle** [V PCG art. 743-1, F01 § 2.3]. MÉRIVANE acquiert une activité qu'elle ne contrôlait pas : l'opération est traitée comme une acquisition.
- *Date d'appréciation (0,5 pt).* La situation de contrôle s'apprécie à la **date de réalisation** de l'opération (annexe 2.8) [V PCG art. 741-1, F01 § 2.1], soit le **1er avril 2027**, qui est aussi la date d'effet comptable et fiscale (aucun effet antérieur). À cette date, aucune des deux sociétés ne contrôle l'autre ni n'est contrôlée par une même entité, et aucun pacte ni aucune décision antérieure ne modifie cette situation : la conclusion est nette.

---

### 2.6 Valeur des apports et provision pour impôts (4 pts)

- *Actif net comptable et écarts (0,75 pt).* Actif net comptable de la branche : 652 000 – 200 000 = **452 000 €**.

| Élément (en €) | Valeur nette comptable = valeur fiscale | Valeur réelle | Écart |
|---|---:|---:|---:|
| Logiciel de planification et de facturation | 24 000 | 24 000 | – |
| Terrain | 70 000 | 110 000 | + 40 000 |
| Local de l'agence (construction) | 228 000 | 330 000 | + 102 000 |
| Analyseurs et matériel de mesure | 84 000 | 108 000 | + 24 000 |
| Véhicules d'intervention | 60 000 | 72 000 | + 12 000 |
| Clients, provision pour litige, dettes | – 14 000 | – 14 000 | – |
| Engagements de départ à la retraite (non comptabilisés) | 0 | – 64 000 | – 64 000 |
| **Total** | **452 000** | **566 000** | **+ 114 000** |

- *Impôt différé passif (0,75 pt).* Le local, le matériel et les véhicules sont **amortissables** : leurs plus-values, non imposées chez KERDALEC, seront réintégrées dans le résultat imposable de MÉRIVANE [V CGI art. 210 A-3 d, F02 § 4] alors que MÉRIVANE les amortira sur leur valeur d'apport. L'apport comprend donc un **passif d'impôt différé** : (102 000 + 24 000 + 12 000) × 25 % = 25 500 + 6 000 + 3 000 = **34 500 €** [V PCG art. 744-1, F01 § 3.3].
- *Impôt différé actif sur les engagements de retraite (0,5 pt).* Les engagements de départ à la retraite du personnel de l'agence, que KERDALEC ne provisionne pas (faculté du Code de commerce [V C. com. L. 123-13, al. 3, F09 § 29]), sont une obligation qui suit la branche : ils figurent au traité comme **passif identifié** pour 64 000 € [V PCG art. 744-1 : passifs identifiés « figurant ou non » au bilan de l'apporteuse, F01 § 3.1]. Les indemnités ne seront déductibles qu'au versement : ce passif donne un **actif d'impôt différé** de 64 000 × 25 % = **16 000 €**.
- *Provision pour impôts nette (0,25 pt).* 34 500 – 16 000 = **18 500 €**, inscrits en **provision pour impôts** (compte 1523), base nette (102 000 + 24 000 + 12 000 – 64 000) = 74 000 € [F01 § 3.3, méthode du corrigé du sujet zéro].
- *Écarts sans impôt différé (0,5 pt).* **Terrain** : bien non amortissable dont la plus-value ne sera imposée qu'à sa cession, que MÉRIVANE n'envisage pas : aucun impôt différé, selon la convention de l'annexe 2.6 [F01 § 3.3]. **Logiciel, clients, dettes** : valeur réelle égale à la valeur fiscale. **Provision pour litige** : déjà déduite chez KERDALEC, sa valeur fiscale est égale à son montant ; sa reprise sans objet serait imposée chez MÉRIVANE, son utilisation ne serait pas déductible une seconde fois : aucun écart. **Fonds commercial** : écart résiduel, non amorti ni en comptabilité ni fiscalement, aucun impôt différé (annexe 2.6) [F01 § 3.3].
- *Actif net identifié et fonds commercial (0,5 pt).* Actif net réel identifié : 830 000 – (40 000 + 64 000 + 70 000 + 26 000 + 64 000 + 18 500) = 830 000 – 282 500 = **547 500 €** (ou 452 000 + 114 000 – 18 500) ; fonds commercial : 1 013 000 – 547 500 = **465 500 €** (compte 207) [V PCG art. 744-1, F01 § 3.1]. Il représente la clientèle de l'agence et la notoriété acquise auprès des notaires et des agences, non identifiables séparément.
- *Composition de l'apport (0,75 pt).*

| Élément (en €) | Valeur d'apport |
|---|---:|
| Fonds commercial | 465 500 |
| Logiciel de planification et de facturation | 24 000 |
| Terrain | 110 000 |
| Local de l'agence | 330 000 |
| Analyseurs et matériel de mesure | 108 000 |
| Véhicules d'intervention | 72 000 |
| Clients | 186 000 |
| **Total des actifs** | **1 295 500** |
| Provision pour litige | – 40 000 |
| Engagements de départ à la retraite | – 64 000 |
| Provision pour impôts | – 18 500 |
| Fournisseurs | – 64 000 |
| Dettes provisionnées pour congés à payer et charges sociales | – 96 000 |
| **Valeur des apports** | **1 013 000** |

---

### 2.7 Écritures au 1er avril 2027 (5 pts)

Toutes les écritures ci-dessous sont équilibrées.

**a) KERDALEC (2 pts)**

**S1 — Apport de la branche (1,25 pt).** Sortie des immobilisations pour leur valeur brute et de leurs amortissements, et des clients (0,5) ; sortie de la provision pour litige et des dettes (0,25) ; créance sur MÉRIVANE pour la valeur d'apport et **plus-value d'apport** de 1 013 000 – 452 000 = 561 000 €, présentée en résultat exceptionnel (annexe 2.6) (0,5) [V PCG art. 1212-26, art. 513-5, F01 § 9]. Les engagements de retraite, non comptabilisés chez KERDALEC, ne donnent lieu à aucune écriture : ils sortent seulement de l'annexe de ses comptes.

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – MÉRIVANE, compte d'apport | 1 013 000 | |
| 2805 Amortissements des concessions, licences, solutions informatiques | 36 000 | |
| 2813 Amortissements des constructions | 152 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 126 000 | |
| 2818 Amortissements des autres immobilisations corporelles (véhicules) | 90 000 | |
| 1511 Provisions pour litiges | 40 000 | |
| 401 Fournisseurs | 64 000 | |
| 4282 Dettes provisionnées pour congés à payer | 70 000 | |
| 4382 Charges sociales sur congés à payer | 26 000 | |
| 205 Concessions, licences, solutions informatiques (logiciel) | | 60 000 |
| 211 Terrains | | 70 000 |
| 2131 Bâtiments (local de l'agence) | | 380 000 |
| 2154 Matériels industriels (analyseurs et matériel de mesure) | | 210 000 |
| 2182 Matériel de transport | | 150 000 |
| 411 Clients | | 186 000 |
| 778 Autres produits exceptionnels (plus-value d'apport) | | 561 000 |
| **Total** | **1 617 000** | **1 617 000** |

**S2 — Réception des actions et de la soulte (0,5 pt).** Les actions reçues sont inscrites en titres de participation pour leur **valeur d'apport** [V PCG art. 1212-26, F01 § 9] : 14 069 × 72 = 1 012 968 € ; la soulte est encaissée.

| Compte | Débit | Crédit |
|---|---:|---:|
| 261 Titres de participation (14 069 actions MÉRIVANE) | 1 012 968 | |
| 512 Banques (soulte) | 32 | |
| 467 Divers comptes débiteurs – MÉRIVANE, compte d'apport | | 1 013 000 |

**Participation dans MÉRIVANE (0,25 pt).** **1 012 968 €** pour 14 069 actions (36,01 % du capital). Sa valeur fiscale est de 452 000 € (2.2) : l'écart de 560 968 € est suivi hors comptabilité, sans impôt différé dans les comptes individuels de KERDALEC.

**b) MÉRIVANE (3 pts)**

**S3 — Augmentation de capital et soulte (1 pt).** Capital et prime (0,75) ; soulte et compte d'apport (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (KERDALEC) | 1 013 000 | |
| 101 Capital (14 069 × 10) | | 140 690 |
| 1043 Primes d'apport | | 872 278 |
| 512 Banques (soulte versée à KERDALEC) | | 32 |

**S4 — Réalisation des apports à la valeur réelle (2 pts).** Immobilisations inscrites pour leur **valeur réelle**, qui devient leur valeur brute, sans reprise des amortissements de KERDALEC (0,5) ; fonds commercial (0,25) ; clients (0,25) ; **engagements de retraite** en provision pour pensions (0,5) ; **provision pour impôts** (0,25) ; provision pour litige, dettes et compte d'apport (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 205 Concessions, licences, solutions informatiques (logiciel) | 24 000 | |
| 207 Fonds commercial | 465 500 | |
| 211 Terrains | 110 000 | |
| 2131 Bâtiments (local de l'agence) | 330 000 | |
| 2154 Matériels industriels (analyseurs et matériel de mesure) | 108 000 | |
| 2182 Matériel de transport | 72 000 | |
| 411 Clients | 186 000 | |
| 1511 Provisions pour litiges | | 40 000 |
| 1521 Provisions pour pensions et obligations similaires | | 64 000 |
| 1523 Provisions pour impôts | | 18 500 |
| 401 Fournisseurs (dont dette envers MÉRIVANE 18 000) | | 64 000 |
| 4282 Dettes provisionnées pour congés à payer | | 70 000 |
| 4382 Charges sociales sur congés à payer | | 26 000 |
| 4561 Associés – Comptes d'apport en société (KERDALEC) | | 1 013 000 |
| **Total** | **1 295 500** | **1 295 500** |

MÉRIVANE, qui ne provisionne pas les engagements envers son propre personnel, reprendra la provision de 64 000 € et la provision pour impôts en résultat en fonction de leur utilisation [V PCG art. 744-1, F01 § 3.1 ; annexe 2.6].

---

### 2.8 Écritures complémentaires chez MÉRIVANE (2 pts)

**S5 — Frais de l'opération (1 pt).** Les frais d'augmentation de capital peuvent être imputés sur la prime [V PCG art. 212-9, F01 § 7], pour leur montant **net d'impôt**, comme le prévoit l'annexe 2.7 [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7] : 28 000 × 75 % = **21 000 €** sur la prime (0,5) ; économie d'impôt de 28 000 × 25 % = 7 000 € (0,25) ; écriture (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 1043 Primes d'apport | 21 000 | |
| 444 État – Impôts sur les bénéfices | 7 000 | |
| 512 Banques | | 28 000 |

Prime d'apport après l'opération : 872 278 – 21 000 = **851 278 €**.

**S6 — Dette de la branche envers MÉRIVANE (1 pt).** Par l'apport, MÉRIVANE reçoit la dette de 18 000 € que la branche avait envers elle pour les licences du logiciel de rapports : elle devient à la fois **créancière et débitrice** de la même obligation, qui s'éteint par **confusion** [V C. civ. art. 1349, F01 § 8] (0,5). Elle solde sa créance client par la dette fournisseur reçue (0,5) :

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de la branche envers MÉRIVANE) | 18 000 | |
| 411 Clients (licences du premier trimestre 2027 de l'agence de Morlaix) | | 18 000 |

Chez KERDALEC, la dette est sortie avec la branche (S1) : rien n'est à éteindre. Aucune provision réglementée n'est à reconstituer : la branche n'en comporte pas (annexe 2.4), et l'apport est évalué à la valeur réelle.

---

### 2.9 Note à M. KERDALEC (2,5 pts)

*Objet : effets de l'apport de la branche de diagnostics immobiliers sur les comptes de KERDALEC et de MÉRIVANE.*

| KERDALEC (en €) | Avant | Apport | Après |
|---|---:|---:|---:|
| Immobilisations incorporelles nettes | 90 000 | – 24 000 | 66 000 |
| Immobilisations corporelles nettes | 2 640 000 | – 442 000 | 2 198 000 |
| Titres de participation MÉRIVANE | – | + 1 012 968 | 1 012 968 |
| Clients | 1 230 000 | – 186 000 | 1 044 000 |
| Disponibilités | 540 000 | + 32 | 540 032 |
| **Total de l'actif** | **4 500 000** | **+ 361 000** | **4 861 000** |
| Capitaux propres (dont plus-value d'apport 561 000) | 2 550 000 | + 561 000 | 3 111 000 |
| Provisions pour risques | 70 000 | – 40 000 | 30 000 |
| Emprunts bancaires | 980 000 | | 980 000 |
| Fournisseurs | 380 000 | – 64 000 | 316 000 |
| Dettes fiscales et sociales | 520 000 | – 96 000 | 424 000 |
| **Total du passif** | **4 500 000** | **+ 361 000** | **4 861 000** |

- *Bilan (0,75 pt)* : tableau ci-dessus. La branche (652 000 € d'actifs, 200 000 € de provision et de dettes) est remplacée par une participation de **1 012 968 €**, qui représente 20,84 % de l'actif ; la trésorerie ne bouge presque pas (soulte de 32 €).
- *Résultat, capitaux propres et participation (0,5 pt)* : le résultat de 2027 comprend un **produit exceptionnel de 561 000 €**, non encaissé, non renouvelable et non imposé en 2027 (sursis) ; les capitaux propres passent à **3 111 000 €**. Avec **36,01 %** des droits de vote, sans pacte ni dirigeant, KERDALEC est un associé important mais **minoritaire** d'une société qu'elle ne contrôle pas : elle n'en tirera de trésorerie que par des dividendes ou une cession. Les engagements de retraite indiqués dans l'annexe de ses comptes baissent de 210 000 € à 146 000 €.
- *MÉRIVANE (0,25 pt)* : capitaux propres après l'opération : capital 390 690 + prime d'apport 851 278 + réserve légale 25 000 + autres réserves 610 000 = **1 876 968 €** (885 000 + 1 013 000 – 32 – 21 000) ; son bilan comprend désormais un fonds commercial de 465 500 €, des provisions pour litige (40 000 €), pour retraites (64 000 €) et pour impôts (18 500 €).
- *Enjeux (1 pt)* :
  - *Banque de KERDALEC* : aucun emprunt ne suit la branche ; la dette bancaire reste de 980 000 € et le rapport emprunts / capitaux propres passe de 0,38 à 0,32, mais la hausse des capitaux propres vient d'une plus-value latente, non d'une ressource encaissée. Une partie de l'actif productif et des créances clients est remplacée par une participation minoritaire non cotée, moins facile à céder ou à donner en garantie ; en revanche, les flux de remboursement reposent désormais sur la seule activité des vérifications réglementaires, que l'opération recentre.
  - *Clients de l'agence de Morlaix* : ils traitent désormais avec MÉRIVANE, qui exploite la branche avec la même équipe et le même matériel et reçoit ses créances, ses dettes et le litige en cours, provisionné à son passif ; le diagnostiqueur est plus solide (capitaux propres de 1,88 M€ au lieu de 0,89 M€) et la continuité du service est assurée par la même équipe.
  - *Administration fiscale* : aucun engagement de conservation n'est exigé (2.2), mais une cession des actions MÉRIVANE fera tomber le sursis : la plus-value sera calculée sur la valeur fiscale de 452 000 € (708 000 € pour une cession à 1 160 000 €). Chez MÉRIVANE, les plus-values sur biens amortissables seront réintégrées par parts égales (102 000 / 15 = 6 800 € par an pour le local ; 36 000 / 5 = 7 200 € par an pour le matériel et les véhicules), le terrain gardera sa valeur fiscale de 70 000 € et la provision pour litige sera imposée si elle devient sans objet [V CGI art. 210 A-3, a, c et d, F02 § 2 et § 4]. La soulte doit rester inférieure à la valeur d'une action (2.4).

---

### Réponses tolérées
- **2.1** : distinction avec la scission fondée sur la seule disparition de la société scindée, si la remise des titres aux associés est implicite dans le raisonnement ; critères de la branche complète présentés sans la référence à l'organisation de l'apporteuse.
- **2.2** : sursis présenté comme une « exonération sous condition » si la contrepartie (valeur fiscale des actions) est indiquée ; plus-value comptable calculée avec la rémunération du projet (1 160 000 – 1 012 320 = 147 680 €, écart 560 320 € = 561 000 – 680) ; écart expliqué par la seule plus-value d'apport en sursis, sans mention de la soulte.
- **2.3 a** : nombre théorique arrondi à 14 069,4 ; prime calculée en deux temps (1 013 000 – 140 690 = 872 310, puis – 32).
- **2.4** : limite légale vérifiée avec la règle de la fusion (même plafond de 10 % du nominal des actions attribuées) ; conseil formulé comme un arrondi « à l'unité inférieure ».
- **2.5** : sens apprécié avec les 14 060 actions du projet (36,00 %).
- **2.6** : impôt différé passif et actif présentés séparément, si le montant net inscrit en provision pour impôts est exact ; présentation de l'apport en partant de l'actif net comptable.
- **2.7** : écritures construites sur la rémunération du projet (14 060 actions, capital 140 600, prime 871 720, soulte 680, titres 1 012 320), si le candidat l'a retenue de façon cohérente et a signalé le risque fiscal à la question 2.4 ; S1 et S2 réunies ; écriture de l'apporteuse sans compte d'apport ; véhicules amortis au compte 28182 ; S3 et S4 réunies.
- **2.8** : extinction de la réciproque dans un compte 467 ou 4561 de liaison si le raisonnement est juste.
- **2.9** : capitaux propres de KERDALEC présentés sans la plus-value, si le candidat le signale et chiffre son effet à part.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime d'apport calculée sans déduire la soulte (872 310 €), sur l'actif net comptable ou sur l'actif net identifié sans le fonds commercial ; frais imputés pour leur montant brut (28 000 €).
- `JUR-R05` Difficulté à s'adapter à l'apport partiel d'actif : actions attribuées aux associés de KERDALEC au lieu de KERDALEC ; parité calculée entre deux valeurs unitaires alors que le nombre d'actions se déduit de la valeur de la branche ; engagement de conservation de trois ans présenté comme une condition du régime de faveur d'une branche complète.
- `JUR-F07` Annexes mal exploitées : engagements de retraite oubliés parce qu'ils ne figurent pas au bilan de la branche ; impôt différé calculé sur le terrain malgré la convention de l'annexe 2.6, ou sur le fonds commercial ; soulte du projet jugée sans importance parce qu'elle respecte le plafond légal.
- `JUR-F04` Absence de contrôle d'équilibre des écritures S1 et S4.
- Erreurs propres à ce cas : amortissements de KERDALEC repris chez MÉRIVANE alors que les apports sont à la valeur réelle ; plus-value d'apport non constatée chez KERDALEC, ou provision pour impôts constatée chez elle ; provision pour litige imposée chez KERDALEC lors de l'apport ; engagements de retraite comptabilisés chez KERDALEC dans l'écriture S1 ; dette réciproque éliminée chez KERDALEC.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 710-1, 710-2, 720-1, 740-1 | Champ du titre VII, apport partiel d'actif, inscription pour les valeurs du traité, rémunération sur les valeurs d'échange | [V] p. 81-82 | F01 § 1 |
| C. com. L. 236-18, L. 236-27 | Scission ; apport soumis, d'un commun accord, au régime des scissions ; soulte limitée à 10 % de la valeur nominale des titres attribués | [V] `DSC-200/ccom.xml`, relu le 13/12/2026 | F01 § 1 et § 4 |
| PCG art. 741-1, 741-2, 742-1, 743-1 | Contrôle distinct apprécié à la date de réalisation, apport à l'endroit, valeur réelle | [V] p. 82-84 | F01 § 2 |
| PCG art. 744-1 | Valeur réelle des éléments identifiés, figurant ou non au bilan (provisions pour retraites, impôts différés), fonds commercial, reprise en résultat en fonction de leur utilisation | [V] p. 85 | F01 § 3.1 et § 3.3 |
| C. com. L. 123-13, al. 3 | Engagements de retraite : provision facultative, montant indiqué en annexe | [V] | F09 § 29 |
| Convention de l'énoncé (annexe 2.6) | Aucun impôt différé sur la plus-value d'un bien non amortissable dont la cession n'est pas envisagée ; présentation du résultat d'apport | Convention du corrigé du sujet zéro, à poser en hypothèse | F01 § 3.3 et § 9 |
| PCG art. 1212-26, 513-5 ; compte 778 | Titres reçus à la valeur d'apport ; résultat d'apport en résultat exceptionnel (convention de l'énoncé) | [V] p. 160, p. 42-43 | F01 § 9 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| C. civ. art. 1349 | Extinction par confusion de la dette réciproque | [V] | F01 § 8 |
| CGI art. 210-0 A (I, 4° ; III), 210 A-1, 210 A-2, 210 A-3, 210 B-1, 210 B-2, 210 B-3, 210 C-1 | Définition fiscale, motif économique, sursis, provisions, engagements de la bénéficiaire, plein droit pour une branche complète, valeur fiscale des titres reçus, agrément et conservation hors branche complète | [V] 210 B relu le 13/12/2026 | F02 § 1, § 2 et § 4 |
| BOI-IS-FUS-20-40 (remarque) | Suppression de l'engagement de conservation pour les apports non soumis à agrément réalisés depuis le 01/01/2018 | [V] jeu `bofip-vigueur`, relu le 13/12/2026 | F02 § 1 |
| BOI-IS-FUS-20-20 § 10 à 90 et § 130 | Branche complète d'activité ; soulte inférieure à la valeur d'une action | [V] jeu `bofip-vigueur`, relu le 13/12/2026 | F02 § 1 |
| BOI-IS-FUS-20-40-30 § 100 et § 110 | Résultats de la branche non imposés immédiatement ; provisions de l'apporteuse imposées seulement si elles sont devenues sans objet | [V] jeu `bofip-vigueur`, relu le 13/12/2026 | F02 § 1 |
| BOI-IS-FUS-30-20 § 20 et 30 | Rémunération sur les valeurs réelles, absence de transfert de valeur | [V] | F02 § 1 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Conditions d'inscription sur la liste des commissaires aux comptes ; collaboratrice stagiaire | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Menace de révocation ; relèvement des fonctions | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Défense d'une valorisation dans une négociation ; impartialité et autorévision | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative aux déclarations de la direction ; refus du gérant | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Confirmation de capitaux propres surévalués : responsabilités et conduite à tenir | `3.1.e` Mise en cause de la responsabilité | 2 |
| 3.6 Certification des comptes annuels et examen limité | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Droit de communication, informations auprès des tiers, demandes de confirmation | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Capitaux propres : risques, assertions, composantes du risque d'audit | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures, recalculs, programme de travail | `3.2.d` Démarche d'audit | 3 |
| 3.10 Écritures, caractère significatif, certification sans réserve, structure du rapport | `3.2.e` Portée des opinions | 2 |
| 3.11 Architecture des ESRS ; informations spécifiques à l'entité | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Informations connectées et liens avec les états financiers | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectifs, assurance limitée, articulation avec la certification des comptes | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur le taux de fréquence et les délais de paiement ; recalculs | `3.4.b` Démarche | 2 |
| 3.15 Limitation circonscrite ou non ; impossibilité d'émettre un avis ; rapport | `3.4.c` Portée des avis | 2,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Qui peut signer le rapport (1,5 pt)

**Conditions d'inscription (0,75 pt)** : la profession est exercée par des personnes physiques ou des sociétés inscrites sur la **liste établie par la H2A** [V L. 821-13 I]. Une personne physique doit [V L. 821-14] :
- être de nationalité française, d'un État de l'Union ou de l'Espace économique européen, ou d'un État qui admet les Français à réciprocité ;
- remplir des conditions d'**honorabilité** : aucune condamnation pénale pour des faits contraires à l'honneur ou à la probité, aucune radiation disciplinaire pour de tels faits, aucune faillite personnelle ni interdiction ;
- avoir accompli un **stage professionnel** jugé satisfaisant, de **trois ans**, chez un commissaire aux comptes inscrit et habilité à recevoir des stagiaires [V L. 821-14 5° ; R. 821-46] ;
- avoir réussi le **certificat d'aptitude aux fonctions de commissaire aux comptes** ou être titulaire du **diplôme d'expertise comptable** ; le titulaire de ce diplôme doit avoir accompli les **deux tiers au moins** de son stage d'expertise comptable chez un commissaire aux comptes habilité [V L. 821-14 6° ; R. 821-47].

**Réponse au gérant (0,75 pt)**
- Mme TANGUY est titulaire du DSCG et effectue son stage d'expertise comptable depuis septembre 2025 : elle n'a ni le diplôme d'expertise comptable ni le certificat d'aptitude, et son stage n'est pas achevé. Elle **ne peut pas être inscrite** sur la liste et ne peut donc pas signer de rapport de certification [V L. 821-14].
- Même inscrite, elle ne signerait pas : dans une société de commissaires aux comptes, les missions sont exercées au nom de la société par les commissaires aux comptes personnes physiques **associés, actionnaires ou dirigeants**, qui signent le rapport [V L. 821-25]. Le mandat appartient au cabinet ; Mme KERNÉIS signe.
- Ce qu'elle **peut faire** : participer à la mission comme **collaboratrice** que le cabinet fait connaître à CARVÉNOU, avec les mêmes droits d'investigation, **sous la responsabilité** du commissaire aux comptes [V L. 821-60 al. 2] : diriger l'équipe sur le terrain, mettre en œuvre et documenter les procédures, préparer la note de synthèse, sous la revue de l'associée. Son stage au cabinet habilité compte pour une inscription future (diplôme d'expertise comptable puis inscription si les deux tiers du stage sont accomplis chez un commissaire aux comptes habilité) [V R. 821-47 ; S].
- Ce qu'elle **ne peut pas faire** : signer le rapport, se prononcer sur l'opinion, engager le cabinet.
- Les honoraires sont fonction des **diligences** nécessaires, non de la personne qui signe : la signature d'une collaboratrice ne réduirait pas le travail et ne justifierait aucune baisse [V code de déontologie art. 12 ; S].

**Réponses tolérées**
- La mention de l'obtention future du diplôme d'expertise comptable sans la règle des deux tiers du stage : points complets.

**Erreurs fréquentes**
- Décrire les formalités de l'inscription ou le fonctionnement des instances de la profession (`JUR-A05`).
- Admettre qu'une salariée inscrite puisse signer au nom de la société (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-13 I, L. 821-14, L. 821-25, L. 821-60, R. 821-46, R. 821-47 ; code de déontologie art. 12 | Liste ; conditions ; stage ; signature au nom de la société ; collaborateurs ; honoraires | [V] (relus le 13/12/2026) ; application : [S] | F09 § 3.1, § 18, § 29, § 37 |

### 3.2 La menace de révocation (1,5 pt)

**Aucune révocation (0,25 pt)** : le Code de commerce ne prévoit pas la révocation du commissaire aux comptes par l'assemblée. Désigné en 2024 pour six exercices, le cabinet exerce ses fonctions jusqu'à l'assemblée qui statuera sur les comptes de **2029** [V L. 821-44 ; F09 § 3.7].

**Le relèvement (0,75 pt)** [V L. 821-50 al. 1]
- **Motif** : une **faute** ou un **empêchement** du commissaire aux comptes ;
- **Décision** : une **décision de justice**, non une décision de l'assemblée ou de la gérance ;
- **Demandeurs** : l'organe collégial chargé de l'administration, l'organe chargé de la direction (ici la gérance), un ou plusieurs actionnaires représentant au moins **5 % du capital**, le comité d'entreprise (terme du texte ; aujourd'hui le comité social et économique), le ministère public ; l'AMF seulement pour les entités dont les titres sont admis sur un marché réglementé, ce qui n'est pas le cas de CARVÉNOU.

**Application (0,5 pt)**
- Demander la correction d'une écriture contraire aux statuts est l'exercice normal de la mission : le cabinet communique les anomalies et en demande la correction [V NEP anomalies § 11]. Un **désaccord** sur un traitement comptable n'est **ni une faute ni un empêchement** : une demande de relèvement fondée sur ce motif n'aurait pas de chance d'aboutir [S].
- Le cabinet maintient sa position malgré la pression [V A. 821-54 § 14], documente l'échange et en informe le conseil de surveillance, qui contrôle la gestion [S]. La menace est d'autant plus vaine que le gérant a finalement accepté la correction (annexe 3.5).

**Réponses tolérées**
- « Révocation judiciaire » employée pour le relèvement, si le motif (faute ou empêchement) et la décision de justice sont présentés : points complets.

**Erreurs fréquentes**
- Admettre la révocation par l'assemblée ou le remplacement du cabinet à la prochaine assemblée (`JUR-A01`).
- Développer la procédure du relèvement ou la récusation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-44, L. 821-50 ; NEP anomalies § 11 ; A. 821-54 § 14 | Durée ; relèvement ; demande de correction ; maintien des positions | [V] (L. 821-50 relu le 13/12/2026) ; application : [S] | F09 § 3.7, § 15, § 29 ; F10 § 22 ; F11 § 14.1 |

### 3.3 Défendre une valorisation élevée (1,5 pt)

**Analyse (1 pt)**
- La demande est une **prestation**, à laquelle le code de déontologie s'applique comme aux missions [V code de déontologie art. 1er II 1° ; L. 821-3]. Avant de l'accepter, le cabinet vérifie qu'il pourra la réaliser et **poursuivre sa mission de certification** en toute indépendance et impartialité [V A. 821-55 § 15].
- **Impartialité en réalité et en apparence** : défendre une valorisation élevée, c'est plaider pour la famille et l'associé commandité contre le futur actionnaire, dans une négociation dont l'enjeu est le prix payé par TÉVENNEC Développement. Un tiers objectif, raisonnable et informé verrait le cabinet chercher à satisfaire un intérêt particulier, alors que le fonds deviendra actionnaire, membre du conseil de surveillance et utilisateur des comptes certifiés [V code de déontologie art. 4 ; A. 821-54 § 16-19 ; A. 821-55 § 03, § 11].
- **Conflit d'intérêts** : le fonds, futur actionnaire, s'appuiera sur les comptes certifiés par le cabinet (il lui demandera d'ailleurs en août un examen limité de la situation intermédiaire), et le cabinet certifierait ensuite les comptes qui retracent l'opération [V code de déontologie art. 5 II, art. 19 I 2°].
- **Autorévision** : le cabinet apprécierait ensuite l'augmentation de capital (prime d'émission, libération, frais) et, le cas échéant, la valeur des carrières et des réserves de granit qu'il aurait lui-même mises en avant : il se prononcerait sur des éléments résultant de sa propre prestation [V code de déontologie art. 5 II, art. 19 I 2° ; L. 821-28 IV].
- Le code de 2026 ne contient plus de liste de situations dans lesquelles le commissaire aux comptes « défendrait les intérêts » de l'entité : la réponse se fonde sur les principes et sur la démarche risques et sauvegardes [V F10 § 17, absence constatée].

**Sauvegarde et conclusion (0,5 pt)**
- Une équipe distincte ou un autre associé ne supprimeraient ni l'apparence de parti pris, qui s'attache au cabinet lui-même, ni l'autorévision : **aucune mesure de sauvegarde** n'est suffisante [V A. 821-55 § 23-30 ; S].
- CARVÉNOU n'étant pas une entité d'intérêt public, le commissaire aux comptes ne peut accepter ou poursuivre la certification lorsqu'il existe un risque d'autorévision ou que son indépendance est compromise sans sauvegarde appropriée [V L. 821-28 IV] : le cabinet **refuse** la prestation, par écrit, et documente son analyse [V A. 821-55 § 41-43]. Le gérant peut se faire assister par un conseil indépendant du cabinet (banque d'affaires, évaluateur). La facturation séparée des honoraires ne change rien.

**Réponses tolérées**
- Une analyse fondée sur la seule perte d'indépendance en apparence, conduisant au refus : 0,75 pt sur 1 pour l'analyse.

**Erreurs fréquentes**
- Réciter une liste de principes sans l'appliquer à la négociation (`JUR-A06`).
- Accepter la prestation avec une équipe distincte, ou appliquer les règles d'indépendance de l'expert-comptable (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 1er, 4, 5, 19 ; A. 821-54 § 16-19 ; A. 821-55 § 03, § 11, § 15, § 23-30, § 41-43 ; L. 821-3, L. 821-28 IV | Impartialité ; conflit d'intérêts ; autorévision ; sauvegardes ; refus | [V] (art. 4, 5 et 19 relus le 13/12/2026) ; application : [S] | F10 § 12, § 13, § 17, § 30 |

### 3.4 Les déclarations écrites du gérant (1,5 pt)

**Identification (0,25 pt)** : la norme reproduite est la **norme d'exercice professionnel relative aux déclarations de la direction** : les déclarations sont des éléments collectés (§ 1), à corroborer (§ 4), demandées par écrit au représentant légal (§ 6), certaines dans tous les cas (§ 7) [V NEP déclarations]. Son numéro n'est pas attendu.

**Déclarations demandées pour les capitaux propres (0,75 pt)**, au représentant légal de CARVÉNOU, la gérance, signées par le président de la SAS CARVÉNOU Gérance (§ 6) :
- **exhaustivité des accords** conclus avec TÉVENNEC Développement : bulletin de souscription, pacte d'actionnaires, et absence de tout autre engagement (promesse de rachat de ses actions, garantie de sortie, complément de prix, émission d'autres titres donnant accès au capital) ;
- **exhaustivité des décisions** des actionnaires, de l'associé commandité et du conseil de surveillance communiquées au cabinet ; conformité de l'affectation du résultat de 2025 aux décisions de l'assemblée et aux statuts ;
- les déclarations du § 7, notamment : les **anomalies non corrigées** ne sont pas significatives, **état joint** (ici, le capital souscrit non appelé présenté parmi les autres créances : 200 000 €), le gérant pouvant indiquer les éléments qu'il ne considère pas comme des anomalies ; les parties liées (associé commandité) ; les événements postérieurs à la clôture.
- Ces déclarations ne remplacent pas les procédures : le cabinet les **corrobore** par le registre, les procès-verbaux et les confirmations, et vérifie qu'elles émanent de la personne la plus compétente (§ 4-5). Elles prennent la forme d'une **lettre d'affirmation** datée au plus près de la signature du rapport, et jamais après (§ 8, § 10).

**Conséquences d'un refus (0,5 pt)** (§ 13)
- Le cabinet s'enquiert des **raisons** du refus. Une déclaration sur l'absence d'autres accords avec le fonds ne peut être obtenue que du gérant : sans elle, le cabinet ne peut conclure sur l'exhaustivité ; un refus circonscrit à ce point conduirait à une **réserve pour limitation** [V NEP rapport § 11 ; S].
- Le refus de principe du 06/03/2027 (« je ne vois pas à quoi elle sert ») porte sur l'ensemble des déclarations écrites, y compris celles que la norme exige dans tous les cas : il conduit à reconsidérer la fiabilité des autres déclarations (§ 5) et, ses incidences ne pouvant être circonscrites, à une **impossibilité de certifier** [V NEP rapport § 14 ; S].
- Le gérant ayant finalement accepté de signer la lettre avec l'état des anomalies non corrigées, la question ne se pose plus (annexe 3.5).

**Réponses tolérées**
- La seule réserve pour limitation, si le candidat justifie que le refus porte sur des déclarations circonscrites : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Considérer qu'une déclaration écrite suffit à établir l'exhaustivité, sans procédure qui la corrobore (`JUR-A06`).
- Exiger le numéro de la norme ou réciter la liste du § 7 sans l'appliquer (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP déclarations § 1, 4 à 8, 10, 13 ; NEP rapport § 11, § 14 | Éléments collectés ; corroboration ; déclarations écrites ; anomalies non corrigées ; refus ; opinion | [V] (texte relu le 13/12/2026) ; qualification de l'opinion : [S] | F11 § 8.1, § 12.3, § 27, § 42 |

### 3.5 « Confirmer » les capitaux propres au 30/06/2026 (2 pts)

**La situation (0,25 pt)** : l'équipe sait depuis le 01/09/2026 que les capitaux propres de 10 550 000 € sont surévalués de 863 000 € (distributions décidées le 24/06/2026, non comptabilisées ; montants de la gérance, 859 850 € avec la part statutaire recalculée à la question 3.9). Les confirmer au fonds, qui fonde son prix d'émission sur ce chiffre, reviendrait à **confirmer sciemment une information inexacte** sur la situation de la société, avant la fin des travaux.

**Responsabilité pénale (0,5 pt)** : est puni de **cinq ans d'emprisonnement et de 75 000 € d'amende** le fait, pour toute personne exerçant la profession de commissaire aux comptes, de **donner ou de confirmer des informations mensongères** sur la situation de la personne morale [V L. 821-9]. Le délit suppose la connaissance de l'inexactitude, ici établie par les constats de l'équipe [S]. Mme KERNÉIS, qui confirmerait le chiffre, serait personnellement exposée [S].

**Responsabilité civile (0,5 pt)** : le commissaire aux comptes est responsable, envers l'entité **et les tiers**, des conséquences dommageables de ses fautes et négligences commises dans l'exercice de sa profession, prestations comprises [V L. 821-37 al. 1-2]. TÉVENNEC Développement, tiers, pourrait demander réparation au cabinet en établissant une **faute** (confirmation d'un chiffre que l'équipe savait faux), un **préjudice** (prix d'émission surpayé) et un **lien de causalité** (prix fixé sur la base du chiffre confirmé) [S]. L'immunité prévue pour les informations et les révélations faites en exécution de la mission ou de la prestation ne couvre pas la confirmation fautive d'un chiffre que le cabinet sait inexact [V L. 821-37 al. 2 ; S].

**Responsabilité professionnelle (0,25 pt)** : un fait contraire à la probité ou à l'honneur, ou un manquement aux conditions d'exercice, est une faute disciplinaire [V L. 821-70 I] : **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction d'exercer pour trois ans au plus, radiation de la liste, sanction pécuniaire plafonnée à 250 000 € pour une personne physique et, pour le cabinet, à la plus élevée des deux sommes suivantes : un million d'euros ou la moyenne annuelle des honoraires facturés à l'entité) [V L. 821-71].

**Conduite à tenir (0,5 pt)**
- **Refuser** de confirmer le chiffre, même « simplement » par courriel : aucune information n'est donnée au fonds en dehors du rapport prévu par la lettre de mission, qui lui est communiqué avec l'accord de la société [V A. 821-54 § 14 ; S].
- Informer **par écrit** le gérant de l'erreur et lui demander de corriger la situation (10 550 000 − 863 000 = 9 687 000 € après comptabilisation des distributions, avant l'écart de 3 150 € sur la part du commandité relevé lors de l'audit des comptes) ; achever l'examen limité et ne conclure que sur la situation corrigée, ou formuler une conclusion avec réserve si elle ne l'est pas [V NEP examen limité § 27-29 ; S].
- Répondre au fonds que les travaux sont en cours et que le rapport lui parviendra par la société ; **résister à la pression** du gérant, la documenter et en informer la présidente du conseil de surveillance [S]. La menace du gérant est sans portée sur le mandat (question 3.2).

**Réponses tolérées**
- Une conduite à tenir qui prévoit d'informer le fonds de l'existence d'un écart sans en donner le montant : 0,25 pt sur 0,5 (le cabinet ne communique pas en dehors de son rapport).

**Erreurs fréquentes**
- Confondre les trois responsabilités ou leurs sanctions (`JUR-A01`).
- Citer d'autres infractions ou développer la procédure de mise en cause (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-9, L. 821-37, L. 821-70, L. 821-71 ; A. 821-54 § 14 ; NEP examen limité § 27-29 | Informations mensongères ; responsabilité civile ; faute disciplinaire et sanctions ; intégrité ; conclusion | [V] (relus le 13/12/2026 ; seule la première infraction de L. 821-9 est utilisée, F99) ; conditions et application : [S] | F09 § 7, § 32, § 37 ; F10 § 22 ; F11 § 24.2 |

### 3.6 Audit et examen limité (1,5 pt)

**Certification des comptes annuels (0,5 pt)** : mission **légale** confiée par la loi au commissaire aux comptes ; il certifie, en justifiant de ses appréciations, que les comptes annuels sont réguliers et sincères et donnent une image fidèle [V L. 821-53]. Audit complet ; **assurance raisonnable**, élevée mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives ; **opinion** exprimée de façon positive dans un rapport destiné à l'assemblée [V NEP principes § 01, § 08-09 ; F11 § 1.1].

**Examen limité de la situation au 30/06/2026 (0,5 pt)**
- **Prestation**, aucun texte ne l'imposant à CARVÉNOU, fournie sur **lettre de mission** [V L. 821-2 IV, L. 821-3 ; R. 821-195] ; le cabinet se réfère aux principes de la norme relative à l'examen limité de comptes intermédiaires, qui vise les examens imposés par un texte [V NEP examen limité § 01 ; S].
- Procédures **moins étendues** qu'un audit, consistant essentiellement en **entretiens avec la direction** et **procédures analytiques**, complétées notamment par la lecture des procès-verbaux et le rapprochement avec la comptabilité ; **assurance modérée** ; conclusion **sous forme négative** : le cabinet n'a pas relevé d'anomalies significatives dans la situation prise dans son ensemble [V NEP examen limité § 07-10, § 19, § 21-24].

**Ce que l'examen limité apporte au fonds, et ce qu'il ne lui apporte pas (0,5 pt)**
- **Apporte** : l'avis d'un professionnel indépendant qui connaît l'entité, avec une assurance modérée, sur une situation récente, utile pour fixer le prix ; le cabinet a d'ailleurs relevé l'omission des distributions.
- **N'apporte pas** : ni certification ni « audit » au sens demandé par le fonds ; aucune assurance raisonnable ; aucune appréciation du **prix d'émission**, des perspectives ou de la valeur des carrières ; aucune garantie de la viabilité ou de la qualité de la gestion [V L. 821-55]. Le fonds n'est pas le destinataire du rapport : il le reçoit avec l'accord de la société.

**Réponses tolérées**
- La qualification d'« audit contractuel » pour l'examen limité, si la différence de niveau d'assurance est présentée : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Présenter l'examen limité comme une certification de la situation intermédiaire (`JUR-A01`).
- Oublier la forme négative de la conclusion (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2, L. 821-3, L. 821-53, L. 821-55, R. 821-195 ; NEP principes § 01, § 08-09 ; NEP examen limité § 01, § 07-10, § 19, § 21-24 | Certification ; prestation ; assurance raisonnable et modérée ; procédures | [V] (NEP examen limité relue le 13/12/2026) ; application à un examen non imposé : [S] | F11 § 1.1, § 1.2, § 24.2 |

### 3.7 Obtenir les preuves de l'augmentation de capital (1,5 pt)

**Les moyens et leurs limites (0,75 pt)**
- **Droit de communication et d'investigation** : à toute époque, toutes vérifications ; communication sur place de toutes pièces utiles, notamment contrats, livres, documents comptables et registres des procès-verbaux [V L. 821-60] : statuts, procès-verbaux de l'assemblée du 24/06/2026, de l'assemblée extraordinaire du 15/09/2026 et du conseil de surveillance, accord de l'associé commandité, **registre des mouvements de titres**, bulletin de souscription, certificat de la banque dépositaire, pacte d'actionnaires.
- **Informations auprès des tiers** : le cabinet peut recueillir toutes informations utiles auprès des tiers qui ont accompli des opérations **pour le compte** de CARVÉNOU, mais la communication des **pièces** qu'ils détiennent suppose une décision de justice (président du tribunal de commerce statuant en référé) [V L. 821-61 al. 2 ; D. 821-175]. La **banque dépositaire**, qui a reçu les fonds pour le compte de CARVÉNOU, entre dans ce texte ; le secret professionnel ne peut être opposé au cabinet, sauf par les auxiliaires de justice [V L. 821-61 al. 3]. **TÉVENNEC Développement**, souscripteur agissant pour son propre compte, n'y entre pas : sa réponse est volontaire [S].
- **Demande de confirmation** : déclaration d'un tiers adressée directement au cabinet, fermée ou ouverte ; le cabinet maîtrise la sélection, la rédaction, l'envoi et la réception [V NEP confirmations § 3-4, § 9]. Elle est fiable pour la réalité de la souscription et des versements, et pour l'absence d'autres accords (§ 5, § 7).

**Le refus du gérant (0,5 pt)** : le cabinet examine si le refus repose sur des **motifs valables** [V NEP confirmations § 10]. Ni l'un ni l'autre ne l'est : le fonds est partie à l'opération et a lui-même demandé une vérification ; la banque connaît déjà l'opération, dont elle a reçu les fonds et délivré le certificat, et ne peut opposer le secret au cabinet. Le refus **n'est pas fondé**.

**Si le refus avait persisté (0,25 pt)** : le cabinet en aurait tiré les conséquences dans son rapport [V NEP confirmations § 12] : limitation, conduisant à une **réserve pour limitation** si les autres éléments (certificat, relevés bancaires du 15/09 et du 22/09/2026, registre) ne suffisaient pas sur des points circonscrits, voire à une **impossibilité** s'ils n'étaient pas circonscriptibles [V NEP rapport § 11, § 14 ; S]. Il en aurait informé le conseil de surveillance ; un refus de communiquer les pièces elles-mêmes exposerait les dirigeants au délit d'obstacle [V L. 821-6 3° ; F11 § 13.3]. En l'espèce, l'intervention de la présidente du conseil de surveillance a levé le refus.

**Réponses tolérées**
- Une réponse qui applique le droit d'information de L. 821-61 au souscripteur comme à la banque : 0,5 pt sur 0,75 pour les moyens.

**Erreurs fréquentes**
- Affirmer que le cabinet peut exiger du fonds la communication de ses documents (`JUR-A01`).
- Conclure d'emblée au refus de certifier, sans procédures alternatives ni appréciation des motifs (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-6 3°, L. 821-60, L. 821-61, D. 821-175 ; NEP confirmations § 3-5, § 7, § 9-12 ; NEP rapport § 11, § 14 | Communication ; tiers ; secret ; confirmation ; refus ; opinion | [V] (relus le 13/12/2026) ; souscripteur hors du champ de L. 821-61 : [S] | F09 § 5 ; F11 § 2, § 6.3, § 13.3, § 23.2, § 29 |

### 3.8 Risques et assertions sur les capitaux propres (2 pts)

**Principaux risques et assertions (1,25 pt)**

| Risque d'anomalies significatives | Assertions |
|---|---|
| **Augmentation de capital** : souscription, libération et fonds reçus non conformes aux décisions ; actions ou engagements non recensés (accords avec le fonds) | Réalité (flux) ; existence et droits et obligations (capital, prime, créance sur l'actionnaire) ; exhaustivité |
| Répartition erronée entre capital appelé, capital non appelé et prime ; frais d'augmentation de capital mal recensés ou mal traités | Mesure ; classification |
| **Affectation du résultat de 2025** : réserve légale, part du commandité et dividende non conformes aux statuts et aux décisions ; part calculée par le gérant, qui en bénéficie | Mesure ; droits et obligations (dette envers le commandité) ; évaluation et imputation (report à nouveau) |
| **Présentation** : capital souscrit non appelé, compte courant du commandité, provisions réglementées ; information de l'annexe sur les actions émises et la variation des capitaux propres | Présentation et intelligibilité ; exhaustivité ; mesure et évaluation |

La provision pour remise en état est une provision pour charges, hors des capitaux propres (classification) ; les amortissements dérogatoires, provisions réglementées, sont dans les capitaux propres, sans anomalie (annexe 3.4).

**Composantes du risque d'audit (0,75 pt)**
- **Risque inhérent élevé** (0,25 pt) : opération **non courante**, d'un montant important (3 800 000 €, plus du quart des capitaux propres), libération partielle ; affectation calculée par le gérant, qui bénéficie de la part du commandité (indice de biais) ; pressions du gérant [V NEP principes § 11 ; NEP risques § 02, § 40].
- **Risque lié au contrôle élevé** (0,25 pt) : opération préparée par le gérant et l'avocat seuls ; écritures passées sans relecture ; aucune vérification de la part du commandité ; le conseil de surveillance n'examine pas les écritures.
- **Risque de non-détection faible** (0,25 pt) : le risque d'anomalies significatives étant élevé, le cabinet accepte un risque de non-détection faible : contrôles de substance **exhaustifs** (opérations peu nombreuses et importantes), éléments **externes** (confirmations, certificat), sans s'appuyer sur les procédures de l'entité [V NEP principes § 12-13 ; NEP risques § 41].

**Réponses tolérées**
- Les assertions de la NEP formulées sur les soldes (existence, évaluation) pour l'augmentation de capital : points complets si elles sont reliées aux risques.

**Erreurs fréquentes**
- Confondre réalité (flux) et existence (soldes), ou lister les assertions sans les rattacher aux risques (`JUR-A01`).
- Évaluer le risque inhérent sans tenir compte du caractère non courant de l'opération (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 40-41 ; assertions (NEP relative au caractère probant § 9) | Composantes du risque ; risque inhérent élevé ; assertions | [V] | F11 § 4.1, § 4.3 |

### 3.9 Procédures, recalculs et programme de travail (3 pts)

**Procédures (1,25 pt)**

| Procédure | Technique | Assertion visée |
|---|---|---|
| Lecture des statuts (article 32), des procès-verbaux des assemblées du 24/06 et du 15/09/2026, de l'accord du commandité et du conseil de surveillance | Inspection de documents | Réalité ; droits et obligations ; mesure |
| Rapprochement du registre des mouvements de titres avec le capital (500 000 actions × 4 €) et avec la répartition annoncée | Inspection ; vérification de calcul | Exhaustivité ; réalité |
| Bulletin de souscription, certificat de la banque dépositaire, relevés bancaires du 15/09 et du 22/09/2026 | Inspection de documents externes | Réalité ; mesure |
| Demandes de confirmation à la banque dépositaire (fonds reçus et libérés) et au fonds (actions souscrites, sommes versées, solde non appelé, absence d'autre accord) | Confirmation des tiers | Existence ; droits et obligations ; exhaustivité |
| Recalcul de la réserve légale, de la part du commandité, du dividende et du report à nouveau | Vérification de calcul | Mesure ; droits et obligations |
| Factures des frais d'augmentation de capital : lien direct avec l'opération, recensement, comptes utilisés, permanence du traitement retenu | Inspection ; demande d'information | Mesure ; classification |
| Tableau de passage des capitaux propres du 31/12/2025 au 31/12/2026 rapproché des comptes | Procédure analytique ; vérification de calcul | Exhaustivité |
| Lecture du pacte d'actionnaires (engagements à traduire dans les comptes ou l'annexe) | Inspection | Exhaustivité ; présentation |
| Contrôle du bilan et de l'annexe : capital non appelé sur sa ligne, compte courant du commandité en dettes, actions émises | Inspection | Présentation et intelligibilité |
| Déclarations écrites de la gérance (question 3.4) | Demande d'information | Exhaustivité |

**Recalculs (1,25 pt)**
- **Réserve légale** (0,25 pt) : plafond = 1 600 000 × 10 % = 160 000 € ; dotation = 1 260 000 × 5 % = **63 000 €**, réserve portée à 153 000 €, sous le plafond : écriture **conforme**.
- **Part du commandité** (0,25 pt) : (1 260 000 − 63 000) × 5 % = 1 197 000 × 5 % = **59 850 €**, contre 63 000 € comptabilisés (calcul avant la réserve légale) : **écart de 3 150 €**, dette envers le commandité surévaluée.
- **Report à nouveau** (0,25 pt) : 1 260 000 − 63 000 − 59 850 − 800 000 (2,00 € × 400 000 actions, les actions nouvelles n'existant pas lors de l'assemblée) = **337 150 €**, contre 334 000 € ; report à nouveau au 31/12/2026 : 140 000 + 337 150 = 477 150 € (474 000 € dans le projet).
- **Augmentation de capital** (0,5 pt) : capital 100 000 × 4 = **400 000 €** (capital total 2 000 000 € = 500 000 × 4) ; prime 100 000 × (38 − 4) = **3 400 000 €** ; fonds versés 3 400 000 + 400 000 / 2 = 3 600 000 €, concordant avec la banque ; **capital souscrit non appelé 200 000 €**. Contrôle d'ensemble : 9 820 000 − 863 000 + 3 800 000 + 1 520 000 + 65 000 = 14 342 000 €, égal au projet.

**Programme de travail (0,5 pt)** : document qui décline, pour le cycle, le plan de mission : risques identifiés et assertions visées, **nature** des procédures, **calendrier**, **étendue** (ici exhaustive), seuils retenus, répartition entre les membres de l'équipe et références des feuilles de travail ; il permet la supervision et la revue des travaux par l'associée et la conclusion sur le cycle [V F11 § 7 ; programme 3.2.d].

**Réponses tolérées**
- Les procédures regroupées par assertion plutôt que par technique : points complets.

**Erreurs fréquentes**
- Calculer la part du commandité sur le bénéfice avant la réserve légale, comme l'entité (`JUR-F07`).
- Accorder le dividende de 2025 aux actions nouvelles (`JUR-F07`) ; procédures sans assertion (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Techniques de contrôle (NEP relative au caractère probant § 10) ; NEP confirmations ; statuts et décisions (annexe 3.4) ; PCG art. 1211-10 (compte 109), art. 832-11 | Procédures ; capital souscrit non appelé ; information sur le capital | [V] | F11 § 6.2, § 7, § 14.2, § 42 |

### 3.10 Anomalies, écritures et opinion (2 pts)

**Écritures de correction au 31/12/2026 (0,5 pt)**

| N° | Comptes | Débit | Crédit |
|---|---|---:|---:|
| X1 | 4551 Associés – Comptes courants : principal (SAS CARVÉNOU Gérance) | 3 150 | |
| | 110 Report à nouveau – solde créditeur | | 3 150 |
| | *Part du commandité ramenée au montant statutaire (corrigée par la gérance)* | | |
| X2 | 109 Actionnaires : capital souscrit – non appelé | 200 000 | |
| | 467 Divers comptes débiteurs et produits à recevoir | | 200 000 |
| | *Reclassement du capital souscrit non appelé (proposée, non passée)* | | |

**Caractère significatif (0,5 pt)**
- **X1** : 3 150 €, soit 0,01 fois le seuil ; faible par son montant, elle porte toutefois sur un avantage attribué au gérant au-delà des statuts, au détriment des commanditaires : sa **nature** la rend sensible [V NEP anomalies § 14]. Elle est **corrigée**.
- **X2** : 200 000 €, soit 0,74 fois le seuil ; anomalie de **classement** entre deux rubriques de l'actif, sans incidence sur le résultat, les capitaux propres ou le total du bilan : **non significative** [V NEP anomalies § 14 ; PCG art. 821-1, ligne « Capital souscrit non appelé »].
- **Frais d'augmentation de capital en charges** : **pas une anomalie**. Le PCG permet (« peuvent ») de les inscrire en frais d'établissement ou de les imputer sur la prime ; à défaut, les dépenses qui ne sont pas des actifs vont en charges [V PCG art. 212-9, art. 511-1]. Le traitement retenu, constant (aucun frais d'établissement inscrit), est admis ; la suggestion du fonds n'est qu'une autre option.

**Opinion (0,5 pt)** : seule X2 reste non corrigée (0,74 fois le seuil, non significative) ; les confirmations ont été obtenues et la lettre d'affirmation, avec l'état des anomalies non corrigées, est signée : aucune limitation. Le cabinet a obtenu l'assurance raisonnable que les comptes ne comportent pas d'anomalies significatives : **certification sans réserve** [V NEP rapport § 08]. Aucune réserve n'est nécessaire, faute d'anomalie significative non corrigée et de limitation.

**Si le gérant avait refusé toute correction (0,25 pt)** : anomalies non corrigées de 203 150 € (0,75 fois le seuil), non significatives par leur montant. Mais X1, avantage au gérant contraire aux statuts, est significative par sa **nature** et les circonstances (entrée d'un nouvel actionnaire) [V NEP anomalies § 14 ; NEP principes § 04] : **réserve pour désaccord**, ses incidences étant clairement circonscrites et chiffrées [V NEP rapport § 09-10 ; S]. Le refus de principe de signer la lettre d'affirmation aurait, lui, conduit à une impossibilité de certifier (question 3.4).

**Structure du rapport (0,25 pt)** : rapport destiné à l'assemblée générale : **Opinion** ; **Fondement de l'opinion** (référentiel d'audit, indépendance) ; **Justification des appréciations** ; vérifications du rapport de gestion et des documents adressés aux actionnaires ; responsabilités de la gérance et du commissaire aux comptes ; date et signature de Mme KERNÉIS [V NEP rapport § 18 ; R. 821-180].

**Réponses tolérées**
- Pour le cas d'un refus de toute correction, une certification sans réserve, si le candidat apprécie la nature de X1 et la juge non significative de façon argumentée : points complets (`JUR-F08`).
- Une écriture X1 portée au compte 1068 « Autres réserves » au lieu du report à nouveau : points complets.

**Erreurs fréquentes**
- Traiter les frais passés en charges comme une anomalie (`JUR-F07`).
- Réserver pour une anomalie de classement inférieure au seuil, ou ne pas justifier l'opinion (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP anomalies § 14 ; NEP principes § 04 ; NEP rapport § 08-10, § 18 ; R. 821-180 ; PCG art. 212-9 (p. 16), 511-1, 821-1 | Appréciation des anomalies ; opinions ; rapport ; frais d'augmentation de capital ; modèle de bilan | [V] (PCG relu le 13/12/2026) ; qualification de X1 : [S] | F11 § 8, § 14.1, § 29, § 42 |

---

### Partie B – Durabilité (12 points)

### 3.11 Architecture des ESRS et informations spécifiques à l'entité (2,5 pts)

**Architecture (1 pt)**
- Deux normes **transversales** : ESRS 1 (exigences générales) et ESRS 2 (informations générales à publier), appliquées **conjointement** avec les **normes thématiques** (environnement, social, gouvernance) [V ESRS 1 (2026) § 7-10].
- Les informations sont organisées par thème et portent sur la **gouvernance**, la **stratégie**, la **gestion des impacts, risques et opportunités** (politiques et actions) et les **indicateurs et cibles** [V ESRS 1 (2026) § 5].
- Les informations générales d'ESRS 2 sont toujours publiées ; pour chaque thème **matériel** au regard de la double matérialité : exigences générales de publication, exigences thématiques pertinentes et, si besoin, informations spécifiques ; aucune information thématique n'est publiée sur un thème non matériel [V ESRS 1 (2026) § 24, § 29 ; F12 § 5].

**Informations spécifiques à l'entité (0,75 pt)** : si un thème lié à des impacts, risques et opportunités matériels **n'est pas couvert, ou pas de manière suffisamment détaillée**, par une norme, l'entreprise fournit des **informations spécifiques**, conformes à l'image fidèle, notamment en raison de spécificités sectorielles [V ESRS 1 (2026) § 11] ; elle tient compte de leur **comparabilité** dans le temps et avec le secteur [V § 12]. Elles couvrent les domaines de reporting (politiques, actions, indicateurs, cibles) ; un indicateur spécifique doit être pertinent, fidèle, **vérifiable** et accompagné d'informations contextuelles (définition, méthode, périmètre) [V AR 2 à AR 4].

**Application (0,75 pt)** : la proposition du gérant ne respecte pas les ESRS :
- les informations générales (gouvernance, stratégie, double matérialité) et, pour chaque thème matériel, les politiques, actions et cibles doivent être publiées, pas seulement des indicateurs chiffrés ;
- **poussières de silice** : enjeu matériel de santé des tailleurs, que les normes thématiques ne détaillent pas (annexe 3.6) : informations spécifiques sur la politique de prévention, les mesures d'empoussièrement et la part des postes au-dessus de la valeur de référence, les investissements de captage, une cible de réduction ;
- **remise en état des carrières** : enjeu matériel, attendu par la population, non détaillé : informations spécifiques sur les obligations des autorisations, les surfaces dégradées et réaménagées, le calendrier, les dépenses et leur lien avec la provision (question 3.12), le dialogue avec les associations.
- Taire ces enjeux pour « ne pas donner des armes » priverait l'état de son **image fidèle** ; le cabinet ne pourrait conclure à la conformité de l'état sur ces points.

**Réponses tolérées**
- Le vocabulaire des ESRS de 2023 (« double importance », « incidences ») : points complets.

**Erreurs fréquentes**
- Oublier les normes transversales, ou détailler le contenu des normes thématiques (`JUR-A01`).
- Admettre l'omission d'un enjeu matériel parce qu'aucune norme thématique ne le détaille (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 5, § 7-12, § 24, § 29, AR 2 à AR 4 | Architecture ; informations spécifiques ; comparabilité ; vérifiabilité | [V] (texte relu le 13/12/2026) ; version révisée : [S] au regard du programme (architecture seule) | F12 § 3, § 5, § 20, § 37 |

### 3.12 Informations connectées et liens avec les états financiers (2,5 pts)

**Exigences (1 pt)**
- L'entreprise permet de comprendre les **connexions** au sein de l'état et entre l'état et ses autres documents, **y compris les états financiers** [V ESRS 1 (2026) § 112].
- **Connexion directe** : un montant présent aussi dans les états financiers donne lieu à un **renvoi** à ceux-ci [V § 114] ; **connexion indirecte** : un montant qui est une somme ou une partie de montants des états financiers donne lieu à une **explication du lien** [V § 115].
- **Cohérence des hypothèses** : les données et hypothèses concordent, dans la mesure du possible, avec celles des états financiers ; toute différence significative est **expliquée** [V § 116] ; même monnaie [V AR 50].

**Application (1,5 pt)**
- **Cible de remise en état** (0,5 pt) : 30 ha d'ici 2030 à 45 000 € par hectare, contre une provision de 1 440 000 € pour 24 ha à 60 000 € par hectare, aux échéances des autorisations (2034 et 2041). Surface, coût unitaire et calendrier ne concordent pas : l'état doit renvoyer à la note sur la provision, distinguer les 24 ha obligatoires (provisionnés) des 6 ha réaménagés volontairement, et expliquer l'écart de coût et l'accélération du calendrier. Si 45 000 € par hectare est l'estimation à jour, la provision serait surévaluée : le constat est transmis à l'équipe d'audit des comptes.
- **Investissements** (0,5 pt) : 1 150 000 € = 780 000 € d'installations inscrites en immobilisations en 2026 + 370 000 € de commande signée, livrée en 2027 et absente des comptes. Renvoi aux comptes pour les 780 000 € (connexion directe) ; présentation distincte des 370 000 € comme investissement **engagé**, avec explication : présenter le tout comme « investissements de 2026 » est trompeur.
- **Délais de paiement** (0,5 pt) : 93 % sans base ni périmètre. L'état doit préciser la population (factures reçues et échues en 2026, en nombre, fournisseurs concernés), la source (comptabilité fournisseurs) et le lien avec les **dettes fournisseurs** du bilan (2 640 000 €, dont 175 000 € de factures non parvenues), dont les factures non payées sont une partie (connexion indirecte), selon les mêmes données que les comptes.

**Réponses tolérées**
- La remise en état traitée comme connexion indirecte plutôt que directe, si le renvoi et l'explication des hypothèses sont demandés : points complets.

**Erreurs fréquentes**
- Recalculer la provision ou l'indicateur au lieu d'exiger la concordance et l'explication des écarts (`JUR-A06`).
- Oublier l'incidence possible du constat sur l'audit des comptes (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 112, § 114-117, AR 50 ; PCG art. 617-6-32 | Connexions directes et indirectes ; cohérence des hypothèses ; provision constituée au fur et à mesure de la dégradation | [V] (relus le 13/12/2026) ; application : [S] | F12 § 9, § 22, § 37 ; F11 § 42 |

### 3.13 Objectifs de la vérification et articulation avec la certification des comptes (2,5 pts)

**Objectifs et nature de l'assurance (1 pt)**
- La vérification reprend, par analogie, l'objet de la certification légale : exprimer un avis sur la **conformité aux ESRS du processus** de détermination des informations publiées (double matérialité) et un avis sur la **conformité des informations publiées** [V L. 821-54 II, par analogie ; LD 2026 § 2]. Les axes relatifs à la taxonomie et au balisage, ainsi que la consultation du comité social et économique, sont hors de la mission (lettre de mission ; balisage non exigible) [V LD 2026 § 2 ; F13 § 2.2].
- **Assurance limitée** : procédures moins étendues en nature, en étendue et en durée que pour une assurance raisonnable ; conclusion exprimée **sous forme négative** (le cabinet n'a pas relevé d'erreurs, omissions ou incohérences importantes) [V LD 2026, niveau d'assurance]. La mission ne garantit ni la viabilité ni la qualité de la gestion [V L. 821-55].
- Vérification volontaire : **prestation** sur lettre de mission, soumise au code de déontologie [V L. 821-3 ; R. 821-195 ; code de déontologie art. 1er II 1°] ; Mme KERNÉIS est inscrite sur la liste de la durabilité, comme l'exigerait une certification légale [V L. 821-26, par analogie].

**Articulation avec la certification des comptes (1,5 pt)**
- **Deux engagements distincts** (0,5 pt) : mandat légal de six exercices désigné par l'assemblée, d'une part ; prestation contractuelle pour 2026, d'autre part ; lettres de mission, dossiers, rapports et destinataires distincts (assemblée ; gérance, conseil de surveillance et publication). La fin de l'une n'emporte pas celle de l'autre.
- **Indépendance** (0,25 pt) : avant d'accepter, le cabinet a vérifié que la vérification ne compromettait pas sa mission de certification [V A. 821-55 § 15] ; il ne collecte ni ne consolide les données (ARVELIN Environnement) : pas d'autorévision.
- **Connaissance et échanges** (0,5 pt) : l'équipe utilise la connaissance acquise lors de l'audit (provision pour remise en état, immobilisations de captage, paie, comptabilité fournisseurs) ; les deux équipes échangent et la lecture d'ensemble de l'état comprend les états financiers [V LD 2026 § 3.2, § 11] ; les constats de connectivité nourrissent les deux missions (coût par hectare et provision).
- **Ce que chaque mission ne couvre pas** (0,25 pt) : le rapport sur les comptes n'apporte aucune assurance sur l'état ; le rapport sur l'état ne certifie pas les comptes ; les niveaux d'assurance diffèrent (raisonnable, limitée) ; une limitation sur l'une ne s'étend pas d'elle-même à l'autre (question 3.15).

**Réponses tolérées**
- La présentation des quatre axes de la certification légale, en précisant que seuls deux sont retenus par la lettre de mission : points complets.

**Erreurs fréquentes**
- Confondre assurance limitée et assurance raisonnable, ou présenter la conclusion sous forme positive (`JUR-A01`).
- Considérer que la certification des comptes couvre l'état de durabilité (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-3, L. 821-26, L. 821-54 II, L. 821-55, R. 821-195 ; code de déontologie art. 1er ; A. 821-55 § 15 ; LD 2026 § 2, § 3.2, § 11, niveau d'assurance | Objet de l'avis ; assurance limitée ; prestation ; acceptation ; échanges entre équipes | [V] ; application à une vérification volontaire : [S] | F13 § 2, § 3, § 10, § 16, § 18 |

### 3.14 Procédures sur deux informations publiées (2 pts)

**Taux de fréquence des accidents du travail (0,75 pt)**
- Prise de connaissance de la **méthode publiée** (accidents avec arrêt ; heures réellement travaillées ; salariés de CARVÉNOU) et de la collecte par ARVELIN Environnement.
- **Exhaustivité** des accidents : rapprochement du registre et des déclarations d'accidents avec les absences pour accident du travail enregistrées dans la paie et avec les arrêts transmis par les ateliers.
- **Réalité** : inspection, par sondage, des déclarations et des arrêts.
- **Heures** : rapprochement avec la paie, conformément à la méthode publiée.
- **Recalcul** du taux et procédures analytiques (par atelier, évolution).

**Recalculs sur le taux (0,5 pt)** : heures retenues = 128 × 1 607 = 205 696 ; taux publié = 7 × 1 000 000 / 205 696 = **34,0**, calcul exact. Avec les heures de la paie : 7 × 1 000 000 / 188 160 = **37,2**. Les heures « théoriques » ne sont pas les heures réellement travaillées de la méthode publiée : le taux est **sous-évalué** de 3,2 points ; correction à demander.

**Part des factures payées dans les délais convenus (0,5 pt)**
- Prise de connaissance de la définition (échéance convenue au contrat ou sur la facture, date du paiement).
- **Exhaustivité** de l'extraction : rapprochement du nombre et du montant des factures avec le journal des achats et les comptes fournisseurs ; rapprochement des factures non payées au 31/12/2026 avec les **dettes fournisseurs** du bilan et la **balance âgée**.
- **Exactitude** : sondage de factures, échéance comparée au contrat ou à la facture, date de paiement comparée au relevé bancaire ; recalcul.

**Recalculs sur les délais (0,25 pt)** : 4 520 / 4 860 = **93,0 %**, concordant avec l'information publiée ; dettes fournisseurs 2 640 000 − factures non parvenues 175 000 = **2 465 000 €**, égal aux factures non payées du fichier : extraction exhaustive.

**Réponses tolérées**
- Des procédures formulées par assertion (exhaustivité, exactitude, présentation) plutôt que par étape : points complets.

**Erreurs fréquentes**
- Recalculer le taux avec les heures du bureau d'études sans les rapprocher de la paie (`JUR-A06`).
- Construire soi-même l'information au lieu de vérifier celle de l'entité (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 8, § 12 ; méthode publiée (annexe 3.6) | Informations vérifiées ; éléments suffisants et appropriés | [V] ; procédures : [S] | F13 § 3, § 16, § 18 |

### 3.15 La conclusion après la disparition des fichiers (2,5 pts)

**Principes (0,75 pt)** [V LD 2026 § 17 ; F13 § 4.2-4.3]
- Une **limitation** (vérifications nécessaires impossibles) dont les incidences sont **clairement circonscrites**, et décrite de façon suffisante pour l'utilisateur, conduit à un **avis de conformité assorti d'une réserve motivée**.
- Une limitation dont les incidences **ne peuvent être circonscrites** conduit à une **impossibilité d'émettre un avis, motivée**. La non-conformité, elle, sanctionne des erreurs, omissions ou incohérences non corrigées, non une limitation.
- Les avis sont émis **axe par axe**.

**Application (1,25 pt)**
- **Processus** (0,25 pt) : analyse documentée par la direction, vérifiée sans remarque, indépendante d'ARVELIN Environnement : **avis de conformité**.
- **Informations** (0,75 pt) : 11 des 14 informations chiffrées (78,6 %), dont **toutes** les informations sociales et environnementales et celles des enjeux principaux (poussières, accidents, remise en état), reposent sur des fichiers et des pièces disparus, sans procédure alternative ; seules trois informations tirées de la comptabilité restent vérifiables. La limitation touche la plupart des informations et n'est pas circonscriptible : **impossibilité d'émettre un avis, motivée**, sur les informations. La bonne foi de la gérance ne remplace pas les éléments suffisants et appropriés qu'exige l'assurance, même limitée [V LD 2026 § 12]. L'erreur d'heures relevée en décembre aurait dû être corrigée, mais elle ne change pas la conclusion.
- **Contraste** (0,25 pt) : si seules les données d'eau avaient disparu, la limitation, limitée à une information identifiée, aurait été circonscrite : avis de conformité assorti d'une réserve motivée sur les informations.

**Contenu du rapport (0,5 pt)** : partie introductive (qualité du cabinet, informations couvertes, responsabilités respectives, référentiel et **limites de la mission**) ; une partie par axe retenu, avec la nature des vérifications et la conclusion : **avis de conformité** sur le processus ; sur les informations, **impossibilité d'émettre un avis** et ses **motifs** (disparition des fichiers et des pièces, informations concernées, absence d'autre moyen de vérification) ; aucune observation sur cet axe ; date et signature de Mme KERNÉIS [V LD 2026 § 17 ; F13 § 4.1, § 4.4]. Cette impossibilité est sans effet sur la certification sans réserve des comptes, qui ne reposent pas sur ces données (question 3.13).

**Réponses tolérées**
- Une réserve motivée sur les informations, si le candidat applique la table de décision en jugeant la limitation circonscrite : 0,25 pt sur 0,75.

**Erreurs fréquentes**
- Conclure à une non-conformité pour une limitation (`JUR-A02`).
- Émettre un avis unique pour l'ensemble de l'état, ou une observation au lieu d'une impossibilité (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 12, § 17 | Éléments suffisants et appropriés ; avis par axe ; réserve motivée ; impossibilité d'émettre un avis | [V] ; qualification : [S] | F13 § 4.1-4.4, § 10, § 18 |
