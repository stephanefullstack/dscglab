# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 46

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 22/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.11 | `exercices/ex133_consolidation_anc_volontaire_coentreprise_ip_demembrement_retraites_entree_cours_exercice` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.10 | `exercices/ex134_fusion_envers_holding_filiale_valeur_comptable_actions_propres_soulte` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex135_audit_ventes_sas_centre_equestre_petit_groupe_observation_durabilite_dechets_eau` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Comptes consolidés établis sans y être tenu | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Objectif de l'information financière et utilisateurs | `2.1.a` Normalisateurs et cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre : coentreprise, actions grevées d'usufruit, entrée dans l'exercice | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Méthodes et effets sur le chiffre d'affaires et l'endettement | `2.1.d` Conséquences du référentiel et des méthodes | 2 |
| 1.5 Rapprochement des comptes réciproques | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.6 Amortissements dérogatoires existant à la date d'acquisition | `2.2.b` Retraitements préparatoires (provisions réglementées) | 3 |
| 1.7 Engagements de retraite | `2.2.c` Retraitements d'homogénéisation (engagements de retraite) | 4 |
| 1.8 Compte courant, honoraires, opérations avec la coentreprise, dividendes | `2.2.f` Comptes réciproques et résultats internes | 4,5 |
| 1.9 a Actif net réévalué et écart d'acquisition de CASSÉVAL | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.9 b Amortissement au prorata, date d'entrée, écritures | `2.2.g` Écarts d'évaluation et d'acquisition | 3 |
| 1.10 a AUTRÉVAL retraitée, partage de DÉPANORE | `2.2.h` Partage des capitaux propres | 3 |
| 1.10 b Partage de CASSÉVAL | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.10 c Intégration proportionnelle de GARDOVIS | `2.2.h` Partage des capitaux propres | 2 |
| 1.10 d Mise en équivalence de PIÈCALIS | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.10 e Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.11 a Compte de résultat consolidé par nature | `2.3.a` Documents de synthèse consolidés | 4,5 |
| 1.11 b Note sur le périmètre et les méthodes | `2.3.a` Documents de synthèse consolidés | 1,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `CAP_ELIM` = capital de l'entité, à éliminer ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = intérêts minoritaires (réserves / résultat) ; `EA` = écart d'acquisition ; `AMO_EA` = amortissements de l'écart d'acquisition ; `DOT_EA` = dotation aux amortissements de l'écart d'acquisition (compte de résultat) ; `TME` = titres mis en équivalence ; `QP_MEE` = résultat net lié aux entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat. Le suffixe d'un compte désigne l'entité (`RSV.CASSEVAL` : réserves de CASSÉVAL ; `261.AUTREVAL` : titres détenus par AUTRÉVAL). Les comptes de GARDOVIS sont cumulés pour 50 % de leurs montants : les montants des écritures qui la concernent sont exprimés sur cette base. Toutes les écritures ci-dessous sont équilibrées.

---

### 1.1 Comptes consolidés établis sans y être tenu (2 pts)

- **Condition de l'obligation (0,5).** Les sociétés commerciales établissent et publient des comptes consolidés dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 I ; F03 § 1.1]. AUTRÉVAL contrôle exclusivement DÉPANORE (90 %) et CASSÉVAL (80 % depuis le 01/07/2026), et conjointement GARDOVIS : la condition de contrôle est remplie. Le contrôle ne suffit pas à créer l'obligation : l'exemption s'apprécie ensuite [S F03 § 28.1].
- **Exemption (0,75).** Est exempté l'ensemble formé par la société et les entreprises qu'elle contrôle qui ne constitue pas un **grand groupe** [V L. 233-17 2°], c'est-à-dire qui ne dépasse pas, à la clôture, les seuils d'au moins deux des trois critères [V L. 230-2 3°] : **30 000 000 €** de total du bilan, **60 000 000 €** de chiffre d'affaires net, **250** salariés en moyenne [V D. 230-2 2°], seuils réputés franchis à la clôture de deux exercices consécutifs [V D. 230-2, dernier alinéa ; F03 § 28.1].
  - L'ensemble (AUTRÉVAL, DÉPANORE, GARDOVIS sous contrôle conjoint et, depuis le 01/07/2026, CASSÉVAL ; PIÈCALIS, sous simple influence notable, n'en fait pas partie) ne dépasse **aucun** seuil au 31/12/2025 (16 900 000 € ; 24 600 000 € ; 164 salariés) ni au 31/12/2026 (23 800 000 € ; 32 280 000 € ; 210 salariés).
  - Aucune société de l'ensemble ne relève de l'art. L. 123-16-2 (établissements de crédit, assurances, entités dont les titres sont admis sur un marché réglementé, appel à la générosité du public) : l'exemption n'est pas écartée [V L. 233-17 ; F03 § 1.1].
  - Mme GOUVERAN a raison sur ce point : AUTRÉVAL **n'est pas tenue** d'établir et de publier des comptes consolidés.
- **Cesser de les publier (0,25).** Le droit comptable ne s'y oppose pas, mais les contrats d'emprunt imposent de communiquer chaque année aux prêteurs des comptes consolidés établis selon le règlement ANC n° 2020-01, sous peine de remboursement anticipé (annexe 1.2). Cesser suppose donc une renégociation avec les banques ; c'est une décision de financement, non une question de droit comptable.
- **Comptes « simplifiés » (0,5).** Une personne morale qui établit des comptes consolidés sans y être tenue, en se référant au règlement ANC n° 2020-01, **en applique l'intégralité des dispositions** [V art. 111-2, p. 7 ; F03 § 28.2]. AUTRÉVAL ne peut donc pas présenter des comptes « conformes au règlement » sans impôts différés ni engagements de retraite, alors que ses méthodes (provisionnement des retraites, impôts différés sur les retraitements) font partie de ce référentiel ; de tels comptes ne satisferaient d'ailleurs pas les contrats d'emprunt. Le groupe n'est pas libre de choisir ses règles au cas par cas [S F03 § 28.2].

**Réponses tolérées** : la mention de l'option pour les IFRS adoptées, sans être demandée ; le corrigé ne tranche pas la question de savoir si une société qui consolide sans y être tenue peut s'en prévaloir (L. 233-24 vise les comptes consolidés au sens de l'art. L. 233-16 ; [?] F03 § 28.2) ; la remarque que la méthode de référence pour les retraites pourrait être abandonnée en théorie, à condition d'être justifiée et appliquée de manière homogène, mais que les impôts différés restent obligatoires.

**Erreurs fréquentes** : citer les anciens seuils d'exemption, abrogés depuis 2024 ; compter PIÈCALIS dans l'ensemble ; conclure que le groupe est obligé de consolider parce qu'il contrôle des sociétés ; admettre des comptes consolidés « allégés » au motif qu'ils sont volontaires (`JUR-F06`).

**Références** : C. com. L. 230-2, L. 233-16, L. 233-17, L. 123-16-2, D. 230-2 [V] ; ANC 2020-01, art. 111-2 [V p. 7] ; F03 § 1.1, § 28.1, § 28.2.

---

### 1.2 Objectif de l'information financière et utilisateurs (2 pts)

- **Objectif (0,75).** Selon le cadre conceptuel de l'IASB, l'information financière à usage général a pour objectif de fournir une information utile aux utilisateurs pour prendre des **décisions relatives à l'apport de ressources** à l'entité : acheter, vendre ou conserver des instruments de capitaux propres ou de dette, accorder ou régler des prêts et d'autres formes de crédit, voter ou influer autrement sur les actes de la direction. Pour les prendre, les utilisateurs apprécient les **perspectives de flux nets de trésorerie futurs** de l'entité et la **gestion de ses ressources par la direction** ; ils ont besoin d'informations sur les ressources économiques de l'entité, les droits sur l'entité et leurs variations, et sur l'efficacité avec laquelle la direction s'est acquittée de ses responsabilités [V *Project Summary*, p. 5 ; F03 § 22.2].
- **Utilisateurs principaux (0,5).** Les **investisseurs, prêteurs et autres créanciers, actuels et potentiels**, qui doivent s'appuyer sur les rapports financiers pour une grande partie de l'information dont ils ont besoin [V p. 5 ; F03 § 22.2].
- **Application à AUTRÉVAL (0,5).** Les comptes consolidés ne sont pas faits d'abord pour les dirigeants, qui disposent de toute l'information interne :
  - les **banques** sont des prêteurs actuels ; elles financent l'acquisition de CASSÉVAL et les dépanneuses de DÉPANORE, et apprécient la capacité de l'ensemble à rembourser : les comptes individuels d'une holding animatrice (390 000 € de chiffre d'affaires) ne montrent ni le chiffre d'affaires, ni l'endettement, ni les engagements de retraite du groupe ;
  - les **associés** qui ne dirigent pas le groupe (plusieurs membres de la famille GOUVERAN, les héritiers futurs) et d'éventuels investisseurs ou prêteurs potentiels décident de conserver ou de céder leurs titres, de voter et d'apprécier la gestion de M. TALBRIÈRE : ils ont besoin d'une information sur les ressources et les droits de l'ensemble, que seuls les comptes consolidés fournissent.
- **Place du cadre dans des comptes ANC (0,25).** Le règlement ANC n° 2020-01 n'est pas fondé sur ce cadre, qui n'est ni une norme ni une interprétation et n'est pas adopté par l'Union européenne ; AUTRÉVAL n'est pas tenue de l'appliquer, mais peut s'y référer comme cadre de réflexion pour justifier l'utilité de ses comptes [S F03 § 24.2, § 28.4].

**Réponses tolérées** : la mention des caractéristiques qualitatives (pertinence, représentation fidèle), en complément, sans bonification au-delà du barème [S F03 § 7.2].

**Erreurs fréquentes** : répondre que les comptes consolidés servent à calculer le dividende d'AUTRÉVAL (il est fixé sur ses comptes individuels) ; limiter les utilisateurs aux associés actuels ; présenter le cadre conceptuel comme applicable aux comptes ANC.

**Références** : IFRS Foundation, *Conceptual Framework — Project Summary*, mars 2018, p. 5 [V] ; F03 § 7.2, § 22.2, § 24.2, § 28.4.

---

### 1.3 Périmètre (3 pts)

| Société | Contrôle | Nature | Méthode | Intérêt du groupe | Intérêts minoritaires |
|---|---:|---|---|---:|---:|
| DÉPANORE | 90 % | contrôle exclusif | intégration globale | 90 % | 10 % |
| CASSÉVAL | 80 % | contrôle exclusif depuis le 01/07/2026 | intégration globale à compter du 01/07/2026 | 80 % | 20 % |
| GARDOVIS | 50 % | contrôle conjoint | intégration proportionnelle | 50 % | — |
| PIÈCALIS | 15 % + 9 % = **24 %** | influence notable | mise en équivalence | **15 %** | — |

- **DÉPANORE et CASSÉVAL (0,5).** Majorité des droits de vote détenue directement : contrôle exclusif [V art. 211-3, p. 12-13 ; F03 § 2]. CASSÉVAL entre dans le périmètre à la date de prise de contrôle, le **01/07/2026** [V art. 211-10, p. 16 ; F03 § 2].
- **GARDOVIS (1).** Le contrôle conjoint est le partage du contrôle d'une entité exploitée en commun par un nombre limité d'associés, de sorte qu'aucun ne peut seul imposer ses décisions, en vertu d'un accord contractuel qui exige l'unanimité pour les décisions essentielles [V art. 211-4, p. 13 ; F03 § 2]. Deux associés à parts égales, un pacte qui soumet le budget, les investissements, les emprunts, la désignation du président et les appels d'offres à l'unanimité, une présidence alternée : aucun des deux ne contrôle seul. Méthode : **intégration proportionnelle**, à 50 %, **sans intérêts minoritaires** [V art. 221-1, 221-3, p. 18-19 ; F03 § 3, § 18.3].
- **PIÈCALIS, contrôle (0,75).** Le pourcentage de contrôle se lit sur les droits de vote dans les décisions qui désignent les dirigeants et approuvent les comptes (manuel). La loi donne le vote au nu-propriétaire, sauf pour l'affectation des bénéfices, mais nu-propriétaire et usufruitier peuvent convenir que l'usufruitier votera pour les autres décisions, et les statuts peuvent déroger à cette répartition [V C. civ. art. 1844, al. 3 et 4 ; F03 § 26.1] : l'article 11 des statuts donne à l'usufruitier le vote dans toutes les décisions ordinaires, dont la désignation du président. AUTRÉVAL dispose donc de 15 % + 9 % = **24 %** des voix. À partir de 20 % des droits de vote, l'influence notable est présumée [V art. 211-5, p. 13 ; F03 § 2] ; AUTRÉVAL désigne un des cinq membres du comité stratégique ; le fonds (34 %) ne contrôle pas non plus PIÈCALIS. Méthode : **mise en équivalence** [V art. 221-1].
- **PIÈCALIS, intérêt (0,75).** Selon la **convention du manuel** (le règlement ANC ne traite pas des actions démembrées : ce n'est pas une règle de l'ANC [S F03 § 26.1, § 6]), le pourcentage d'intérêt retient la pleine propriété et la nue-propriété ; l'usufruit temporaire ne donne droit qu'aux bénéfices distribués pendant sa durée, et PIÈCALIS ne distribue rien : intérêt **15 %**. Le pourcentage d'intérêt ne suit donc pas le pourcentage de contrôle.

**Réponses tolérées** : « sans objet » dans la colonne des minoritaires pour GARDOVIS et PIÈCALIS ; pour PIÈCALIS, 9 % présentés comme la différence entre contrôle et intérêt, à condition d'indiquer qu'il ne s'agit pas d'intérêts minoritaires.

**Erreurs fréquentes** : retenir 15 % de contrôle pour PIÈCALIS (clause statutaire ignorée) ou 24 % d'intérêt (usufruit traité comme une propriété) ; présenter la convention sur l'usufruit comme une règle du règlement ANC ; intégrer globalement GARDOVIS ou y constater des intérêts minoritaires de 50 % ; consolider CASSÉVAL depuis le 01/01/2026 (`JUR-F07`).

**Références** : ANC 2020-01, art. 211-3, 211-4, 211-5, 211-10, 221-1, 221-3 [V p. 12-19] ; C. civ. art. 1844 [V] ; F03 § 2, § 3, § 18.3, § 26.1.

---

### 1.4 Méthodes et effets sur le chiffre d'affaires et l'endettement (2 pts)

- **Intégration globale, principe (0,5).** DÉPANORE et CASSÉVAL sont reprises pour **100 %** de leurs actifs, passifs, produits et charges, après élimination des opérations internes ; la part des associés minoritaires apparaît dans les **intérêts minoritaires**, rubrique distincte des capitaux propres part du groupe [V art. 221-2 ; F03 § 3 ; F14 § 1.2].
- **GARDOVIS, intégration proportionnelle (0,75).** Le groupe intègre la **fraction représentative de ses intérêts** dans chaque poste, sans intérêts minoritaires [V art. 221-3 ; F03 § 18.3] : **3 200 000 €** de chiffre d'affaires (50 % × 6 400 000) avant éliminations (dont 150 000 € de ventes à CASSÉVAL, éliminés, question 1.8) et **700 000 €** d'emprunts (50 % × 1 400 000). La fourrière apporte ainsi sa part réelle d'activité et de dette, sans gonfler les agrégats de la part du coparticipant.
- **PIÈCALIS, mise en équivalence (0,5).** Ni son chiffre d'affaires (9 600 000 €) ni ses emprunts (2 200 000 €) ne sont repris : le bilan ne montre que les titres mis en équivalence (360 000 €) et, dans les écarts d'acquisition, 60 000 € ; le compte de résultat, une ligne « Résultat net lié aux entités mises en équivalence » (30 000 €) [V art. 221-4, 262-2, 262-3 ; F05 § 4 ; F03 § 30.2].
- **CASSÉVAL, entrée en cours d'exercice (0,25).** Seuls les produits et charges du **second semestre** sont repris : **7 200 000 €** de chiffre d'affaires, et non 14 000 000 € ; ses emprunts (**1 800 000 €**) le sont en totalité au 31/12/2026, comme tous ses actifs et passifs [V art. 211-10].

Emprunts et dettes financières consolidés : 2 000 000 + 3 600 000 + 1 800 000 + 700 000 = **8 100 000 €** (l'avance d'AUTRÉVAL à DÉPANORE est éliminée). Chiffre d'affaires consolidé : **32 280 000 €** (question 1.11).

**Réponses tolérées** : un chiffre d'affaires de GARDOVIS donné après éliminations (3 200 000 – 150 000 = 3 050 000 €), si les éliminations sont expliquées.

**Erreurs fréquentes** : reprendre 100 % du chiffre d'affaires de GARDOVIS avec 50 % d'intérêts minoritaires ; ajouter le chiffre d'affaires de PIÈCALIS à hauteur de 15 % ; intégrer le chiffre d'affaires annuel de CASSÉVAL.

**Références** : ANC 2020-01, art. 211-10, 221-2, 221-3, 221-4, 262-2, 262-3 [V] ; F03 § 3, § 18.3, § 30.2 ; F05 § 4 ; F14 § 1.2.

---

### 1.5 Rapprochement des comptes réciproques (2 pts)

- **Place dans le processus (0,75).** Le manuel fixe les méthodes et le calendrier ; chaque société transmet sa liasse en y déclarant ses soldes et opérations avec les autres sociétés du groupe ; après les retraitements d'homogénéisation, la direction financière **rapproche** les comptes réciproques (créances et dettes, produits et charges, dividendes, ventes de stocks), **explique et corrige** les écarts, puis seulement procède aux éliminations, au partage et à l'établissement des états. Le rapprochement conditionne l'élimination : les créances et dettes réciproques s'éliminent en totalité entre sociétés intégrées globalement [V art. 251-1, p. 45 ; F04 R14], ce qui suppose des montants concordants [S].
- **Écart AUTRÉVAL / DÉPANORE (0,75).** Écart de 500 000 – 470 000 = **30 000 €** : DÉPANORE a comptabilisé le 30/12/2026 son virement (dette diminuée, banque créditée) ; AUTRÉVAL ne l'a reçu que le 04/01/2027. Ce ne sont pas des erreurs : pour le groupe, ces fonds sont une **trésorerie en transit** au 31/12/2026. Correction dans les comptes consolidés, sans modifier les comptes individuels : trésorerie (virements internes) + 30 000 €, créance d'AUTRÉVAL – 30 000 € ; puis élimination des 470 000 € réciproques (écriture C3, question 1.8).
- **Opérations avec GARDOVIS (0,5).** Entre une entité intégrée proportionnellement et une entité intégrée globalement, les créances, dettes, produits et charges réciproques sont éliminés **dans la limite du pourcentage d'intégration** de l'entité contrôlée conjointement ; la différence est assimilée à une opération avec les entités extérieures au groupe, ici le coparticipant [V art. 261-3, p. 48 ; F03 § 18.3]. Honoraires : 30 000 € éliminés sur 60 000 € ; ventes de véhicules : 150 000 € éliminés sur les 300 000 € d'achats de CASSÉVAL ; dividende : les 50 000 € reçus par AUTRÉVAL, égaux à la part intégrée du dividende de GARDOVIS. Le rapprochement porte donc sur la quote-part intégrée.

**Erreurs fréquentes** : éliminer la créance de 500 000 € contre la dette de 470 000 € et passer l'écart en charges ou en résultat ; corriger les comptes individuels ; éliminer en totalité les opérations avec GARDOVIS (`JUR-G01`).

**Références** : ANC 2020-01, art. 251-1, 261-3 [V p. 45 et 48] ; F03 § 18.3 ; F04 R14.

---

### 1.6 Amortissements dérogatoires de CASSÉVAL (3 pts)

**Sort des dérogatoires existant à la date d'acquisition (1).** L'incidence des écritures passées pour la seule application de la législation fiscale est éliminée [V art. 272-1, p. 53 ; F04 R1]. Au 01/07/2026, les 240 000 € de dérogatoires font partie des **capitaux propres acquis** (3 940 000 €) : leur élimination ne crée aucun produit pour le groupe ; elle les reclasse en réserves de CASSÉVAL et fait apparaître un **impôt différé passif de 60 000 €** (les dérogatoires ont été déduits fiscalement ; la provision réglementée, inscrite dans les comptes individuels, disparaît des comptes consolidés : cette différence fait naître un impôt différé passif [V art. 272-8, p. 57]), qui diminue l'actif net réévalué (question 1.9). Seule la dotation du second semestre, postérieure à l'acquisition, touche le résultat consolidé, et elle est partagée entre le groupe et les minoritaires de CASSÉVAL.

**Tableau des incidences (0,75)**

| | Capitaux propres acquis (01/07/2026) | Résultat (second semestre) | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Amortissements dérogatoires éliminés | + 240 000 | + 30 000 | + 270 000 |
| Impôt différé passif (25 %) | – 60 000 | – 7 500 | – 67 500 |
| **Net** | **+ 180 000** | **+ 22 500** | |

Partage du résultat : groupe 80 % × 22 500 = 18 000 € ; minoritaires 4 500 € (question 1.10 b).

**Écritures (1,25)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires | 270 000 | |
| RSV.CASSEVAL Réserves CASSÉVAL (240 000 × 75 %) | | 180 000 |
| RST.CASSEVAL Résultat CASSÉVAL (30 000 × 75 %) | | 22 500 |
| IDP Impôt différé passif (270 000 × 25 %) | | 67 500 |
| *C1 – Élimination des amortissements dérogatoires (bilan), 0,75* | **270 000** | **270 000** |
| RES_CR Résultat | 22 500 | |
| CH_ID Charge d'impôt différé (30 000 × 25 %) | 7 500 | |
| 68725 Dotations aux provisions réglementées – amortissements dérogatoires | | 30 000 |
| *C1R – Annulation de la dotation du second semestre (compte de résultat), 0,5* | **30 000** | **30 000** |

**Réponses tolérées** : contrepartie au compte 6872 ; impôt différé sur les dérogatoires acquis présenté dans l'écriture des écarts d'évaluation (question 1.9), si les montants sont justes.

**Erreurs fréquentes** : porter les 240 000 € en résultat consolidé de 2026 ou en réserves du groupe ; oublier l'impôt différé de 60 000 € dans l'actif net acquis ; attribuer la dotation du second semestre au groupe seul (`JUR-F05`, `JUR-G06`).

**Références** : ANC 2020-01, art. 272-1, 272-8 [V p. 53, 57] ; F04 R1.

---

### 1.7 Engagements de retraite (4 pts)

**Justification (0,75).** Le provisionnement des engagements de retraite est une méthode de référence du PCG [V PCG art. 324-1, 121-5 ; F04 § 1, R8] et, sauf disposition contraire, les méthodes de référence du PCG sont des méthodes de référence pour les comptes consolidés [V art. 271-3, p. 51] ; le groupe l'a retenue et l'applique de manière homogène à toutes les sociétés consolidées [V art. 271-5, p. 52 ; F03 § 18.3]. AUTRÉVAL, DÉPANORE et CASSÉVAL, qui ne provisionnent pas, voient leurs comptes retraités ; GARDOVIS provisionne déjà. Pour CASSÉVAL, l'engagement existant à la date d'acquisition est un **passif identifiable**, qui doit être comptabilisé dans l'actif net acquis même si le groupe n'avait pas opté pour le provisionnement [V art. 232-1, p. 24 ; F04 R8]. Les indemnités n'étant déductibles qu'à leur versement, la provision crée un **impôt différé actif** [V art. 272-8, p. 57].

**Tableau des incidences (1,25)**

| | AUTRÉVAL | DÉPANORE | CASSÉVAL | Total |
|---|---:|---:|---:|---:|
| Provision à l'ouverture ou à l'acquisition | 60 000 | 180 000 | 96 000 | 336 000 |
| Dotation de 2026 (CASSÉVAL : second semestre) | 6 000 | 24 000 | 6 000 | 36 000 |
| **Provision au 31/12/2026** | **66 000** | **204 000** | **102 000** | **372 000** |
| Impôt différé actif au 31/12/2026 (25 %) | 16 500 | 51 000 | 25 500 | **93 000** |
| Réserves, nettes d'impôt | – 45 000 | – 135 000 | – 72 000 | – 252 000 |
| Résultat, net d'impôt | – 4 500 | – 18 000 | – 4 500 | – 27 000 |

**CASSÉVAL (0,5).** Les 96 000 € (72 000 € nets d'impôt différé actif de 24 000 €) diminuent les **capitaux propres acquis** : ils entrent dans l'actif net réévalué (question 1.9) et donc dans le calcul de l'écart d'acquisition, non dans les réserves du groupe ; seule la dotation de 6 000 € du second semestre (4 500 € nets) touche le résultat consolidé, partagée 80 / 20. Pour AUTRÉVAL et DÉPANORE, l'engagement d'ouverture (240 000 €, soit 180 000 € nets d'impôt différé actif de 60 000 €) diminue les réserves ; la dotation de 2026 (30 000 €, 22 500 € nets) le résultat.

**Écritures (1,5)**

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.AUTREVAL Réserves AUTRÉVAL (60 000 × 75 %) | 45 000 | |
| RSV.DEPANORE Réserves DÉPANORE (180 000 × 75 %) | 135 000 | |
| RSV.CASSEVAL Réserves CASSÉVAL, à la date d'acquisition (96 000 × 75 %) | 72 000 | |
| RST.AUTREVAL Résultat AUTRÉVAL (6 000 × 75 %) | 4 500 | |
| RST.DEPANORE Résultat DÉPANORE (24 000 × 75 %) | 18 000 | |
| RST.CASSEVAL Résultat CASSÉVAL (6 000 × 75 %) | 4 500 | |
| IDA Impôt différé actif (372 000 × 25 %) | 93 000 | |
| 1521 Provisions pour pensions et obligations similaires | | 372 000 |
| *C2 – Provision pour indemnités de départ à la retraite (bilan), 1* | **372 000** | **372 000** |
| 6815 Dotations aux provisions d'exploitation (6 000 + 24 000 + 6 000) | 36 000 | |
| CH_ID Produit d'impôt différé (36 000 × 25 %) | | 9 000 |
| RES_CR Résultat | | 27 000 |
| *C2R – Dotation de 2026 (compte de résultat), 0,5* | **36 000** | **36 000** |

**Réponses tolérées** : une écriture par société ; la provision de CASSÉVAL à la date d'acquisition présentée dans l'écriture des écarts d'évaluation (question 1.9).

**Erreurs fréquentes** : passer en charges de 2026 la totalité de la provision de clôture ; porter l'engagement de CASSÉVAL au 01/07/2026 en diminution des réserves du groupe ; oublier l'impôt différé actif ; retraiter GARDOVIS (`JUR-G06`, `JUR-F05`).

**Références** : PCG art. 121-5, 324-1 [V] ; ANC 2020-01, art. 232-1, 271-3, 271-5, 272-8 [V p. 24, 51-52, 57] ; F03 § 18.3 ; F04 § 1, R8.

---

### 1.8 Opérations internes (4,5 pts)

**Compte courant**

| Compte | Débit | Crédit |
|---|---:|---:|
| 58 Virements internes – fonds en transit au 31/12/2026 | 30 000 | |
| 451.DEPANORE Groupe – dette de DÉPANORE envers AUTRÉVAL | 470 000 | |
| 451.AUTREVAL Groupe – créance d'AUTRÉVAL sur DÉPANORE | | 500 000 |
| *C3 – Fonds en transit et élimination du compte courant (bilan), 0,75* | **500 000** | **500 000** |

Les 30 000 € en transit figurent dans la trésorerie consolidée ; l'avance non rémunérée ne donne lieu à aucune élimination au compte de résultat.

**Honoraires d'animation (analyse 0,25 ; écriture 0,5).** Éliminés en totalité avec les filiales intégrées globalement (240 000 + 90 000), dans la limite de 50 % avec GARDOVIS (30 000), dont la charge n'est intégrée que pour 30 000 € : **360 000 €**. Les 30 000 € restants du chiffre d'affaires d'AUTRÉVAL correspondent à la part du coparticipant [V art. 261-3 ; F03 § 18.3]. Sans incidence sur le résultat (réglés au 31/12/2026, aucun solde au bilan).

| Compte | Débit | Crédit |
|---|---:|---:|
| 706 Prestations de services (AUTRÉVAL) | 360 000 | |
| 6226 Honoraires (DÉPANORE) | | 240 000 |
| 6226 Honoraires (CASSÉVAL) | | 90 000 |
| 6226 Honoraires (GARDOVIS, 50 % × 60 000) | | 30 000 |
| *C4 – Élimination des honoraires internes (compte de résultat), 0,5* | **360 000** | **360 000** |

**Ventes de véhicules de GARDOVIS à CASSÉVAL (analyse 0,25 ; écriture 0,25).** Les ventes de GARDOVIS ne sont intégrées que pour 150 000 € : on élimine 150 000 € de ventes et autant d'achats de CASSÉVAL ; les 150 000 € d'achats restants sont réputés faits auprès du coparticipant.

| Compte | Débit | Crédit |
|---|---:|---:|
| 707 Ventes de marchandises (GARDOVIS, 50 % × 300 000) | 150 000 | |
| 601 Achats stockés – matières premières (CASSÉVAL) | | 150 000 |
| *C5 – Élimination des ventes internes (compte de résultat), 0,25* | **150 000** | **150 000** |

**Marge en stock (calcul et imputation 0,75 ; écritures 0,75).** Marge comprise dans le stock de CASSÉVAL : 80 000 × 25 % = 20 000 € ; élimination limitée au pourcentage d'intégration de la vendeuse, GARDOVIS [V art. 261-4, p. 48 ; F03 § 18.3] : 20 000 × 50 % = **10 000 €** ; impôt différé actif 2 500 € ; incidence nette – 7 500 €, imputée à GARDOVIS, donc **au groupe seul** (aucun minoritaire en intégration proportionnelle). Aucun stock interne à l'ouverture (CASSÉVAL n'en détenait pas au 01/07/2026).

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.GARDOVIS Résultat GARDOVIS (10 000 × 75 %) | 7 500 | |
| IDA Impôt différé actif (10 000 × 25 %) | 2 500 | |
| 31 Matières premières – véhicules en stock chez CASSÉVAL | | 10 000 |
| *C6 – Élimination de la marge en stock (bilan), 0,5* | **10 000** | **10 000** |
| 6031 Variation des stocks de matières premières | 10 000 | |
| CH_ID Produit d'impôt différé | | 2 500 |
| RES_CR Résultat | | 7 500 |
| *C6R – Élimination de la marge en stock (compte de résultat), 0,25* | **10 000** | **10 000** |

**Dividendes (analyse 0,5 ; écritures 0,5).** AUTRÉVAL a reçu 180 000 € de DÉPANORE et 50 000 € de GARDOVIS : **230 000 €** éliminés de son résultat et reclassés en réserves [V art. 251-2, p. 45 ; F04 R14]. Le dividende de GARDOVIS, intégré pour la quote-part de 50 % (50 000 €), égale à ce qu'AUTRÉVAL a reçu, disparaît en totalité [S F03 § 18.3] ; les 20 000 € versés aux minoritaires de DÉPANORE ont réduit leurs droits.

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.AUTREVAL Résultat AUTRÉVAL (180 000 + 50 000) | 230 000 | |
| RSV.AUTREVAL Réserves AUTRÉVAL | | 230 000 |
| *C7 – Élimination des dividendes internes (bilan), 0,25* | **230 000** | **230 000** |
| 7611 Revenus des titres de participation | 230 000 | |
| RES_CR Résultat | | 230 000 |
| *C7R – Élimination des dividendes internes (compte de résultat), 0,25* | **230 000** | **230 000** |

**Réponses tolérées** : correction de la trésorerie en transit et élimination du compte courant en deux écritures ; marge éliminée par le compte 603 ou par les achats consommés.

**Erreurs fréquentes** : éliminer 60 000 € d'honoraires et 300 000 € de ventes avec GARDOVIS ; éliminer toute la marge de 20 000 € ; partager la marge entre le groupe et des minoritaires de GARDOVIS ou l'imputer à CASSÉVAL ; oublier le dividende de GARDOVIS (`JUR-G01`, `JUR-F04`).

**Références** : ANC 2020-01, art. 251-1, 251-2, 261-3, 261-4 [V p. 45 et 48] ; F03 § 18.3 ; F04 R14.

---

### 1.9 Acquisition de CASSÉVAL (6 pts)

#### a. Actif net réévalué et écart d'acquisition (3 pts)

| | Montant |
|---|---:|
| Capital | 1 500 000 |
| Réserves | 1 900 000 |
| Résultat du premier semestre 2026 | 300 000 |
| Amortissements dérogatoires | 240 000 |
| **Capitaux propres au 30/06/2026 (0,5)** | **3 940 000** |
| Écart d'évaluation du terrain (1 100 000 – 600 000) | + 500 000 |
| Écart d'évaluation du bâtiment (1 100 000 – 900 000) | + 200 000 |
| Engagement de retraite non provisionné | – 96 000 |
| *Écarts et passif identifiable (1)* | *+ 604 000* |
| Impôt différé sur les écarts et la provision (604 000 × 25 %) | – 151 000 |
| Impôt différé passif sur les dérogatoires (240 000 × 25 %) | – 60 000 |
| *Impôts différés (0,5)* | *– 211 000* |
| **Actif net réévalué au 01/07/2026** | **4 333 000** |
| Quote-part acquise (80 %) | 3 466 400 |
| Coût d'acquisition (aucun frais à incorporer) | 4 400 000 |
| **Écart d'acquisition (0,75)** | **933 600** |

- Coût d'acquisition : rémunération remise au vendeur, augmentée des coûts directement imputables nets d'impôt [V art. 231-2, p. 20 ; F05 § 1.1] ; ici les frais ont été supportés par la cédante.
- Actifs et passifs identifiables à leur valeur d'entrée, impôts différés compris, y compris sur le terrain (manuel) et sur la provision pour retraites, comptabilisée même si le groupe n'avait pas opté [V art. 231-7, 232-1, 272-13, p. 21-24, 59 ; F05 § 1.2] ; l'écart d'acquisition porte sur la seule part de l'acquéreur [V art. 231-9, p. 22 ; F05 § 1.3].
- **Minoritaires (0,25)** : leurs droits sont calculés sur l'actif net réévalué [V art. 232-1] : 20 % × 4 333 000 = **866 600 €** à la date d'acquisition ; ils ne reçoivent aucune part de l'écart d'acquisition.

#### b. Amortissement, date d'entrée et écritures (3 pts)

- **Amortissement (0,75).** La durée d'utilisation de l'écart d'acquisition résulte d'une analyse documentée ; limitée, elle conduit à un amortissement linéaire sur cette durée [V art. 231-11 et IR3, p. 23 ; F05 § 1.3]. L'agrément suppose le terrain voisin, loué jusqu'au 30/06/2036 sans renouvellement : durée **limitée à dix ans**. Amortissement de 2026, au prorata des six mois (manuel) : 933 600 / 10 × 6 / 12 = **46 680 €**, imputé au groupe seul, sans impôt différé (manuel ; aucun impôt différé sur l'écart d'acquisition positif non déductible [V art. 272-10, p. 58]). Il figure sur la ligne des dotations aux amortissements des écarts d'acquisition, dans le résultat d'exploitation [V art. 281-2, p. 67 ; F05 § 1.3].
- **Date d'entrée (0,5).** CASSÉVAL entre dans le périmètre le **01/07/2026**, date de prise de contrôle [V art. 211-10, p. 16] : seul le résultat du second semestre (352 500 € avant retraitements) entre dans le résultat consolidé ; le résultat du premier semestre (300 000 €) fait partie des capitaux propres acquis et se reclasse en réserves de CASSÉVAL, éliminées avec les titres ; au compte de résultat, seuls les produits et charges du second semestre sont cumulés.
- **Écart d'évaluation du bâtiment** : 200 000 / 10 × 6 / 12 = 10 000 € d'amortissement ; impôt différé repris 2 500 € ; incidence nette – 7 500 €, partagée 80 / 20.

**Écritures (1,75)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 211 Terrains (1 100 000 – 600 000) | 500 000 | |
| 2131 Bâtiments (1 100 000 – 900 000) | 200 000 | |
| RST.CASSEVAL Résultat CASSÉVAL (10 000 × 75 %) | 7 500 | |
| 2813 Amortissements des constructions (200 000 / 10 × 6 / 12) | | 10 000 |
| IDP Impôt différé passif ((500 000 + 190 000) × 25 %) | | 172 500 |
| RSV.CASSEVAL Réserves CASSÉVAL, à la date d'acquisition (700 000 × 75 %) | | 525 000 |
| *C8 – Écarts d'évaluation du terrain et du bâtiment (bilan), 0,75* | **707 500** | **707 500** |
| 68112 Dotations aux amortissements des immobilisations corporelles | 10 000 | |
| CH_ID Produit d'impôt différé (10 000 × 25 %) | | 2 500 |
| RES_CR Résultat | | 7 500 |
| *C8R – Amortissement de l'écart d'évaluation du bâtiment (compte de résultat), 0,25* | **10 000** | **10 000** |
| RST.CASSEVAL Résultat CASSÉVAL – premier semestre 2026 | 300 000 | |
| RSV.CASSEVAL Réserves CASSÉVAL, à la date d'acquisition | | 300 000 |
| *C9 – Reclassement du résultat antérieur à l'acquisition (bilan), 0,25* | **300 000** | **300 000** |
| RST_G Résultat consolidé – part du groupe | 46 680 | |
| AMO_EA Amortissements de l'écart d'acquisition de CASSÉVAL | | 46 680 |
| *C10 – Amortissement de l'écart d'acquisition (bilan), 0,25* | **46 680** | **46 680** |
| DOT_EA Dotations aux amortissements des écarts d'acquisition | 46 680 | |
| RES_CR Résultat | | 46 680 |
| *C10R – Amortissement de l'écart d'acquisition (compte de résultat), 0,25* | **46 680** | **46 680** |

L'engagement de retraite à la date d'acquisition est enregistré par C2 (question 1.7) et l'écart d'acquisition par l'élimination des titres (C12, question 1.10 b).

**Réponses tolérées** : écarts d'évaluation constatés à l'entrée par une écriture distincte de l'amortissement du second semestre ; amortissement de l'écart d'acquisition enregistré dans l'écriture d'élimination des titres.

**Erreurs fréquentes** : calculer l'écart sur les capitaux propres sans les dérogatoires ou sans impôt différé (4 400 000 – 80 % × 3 700 000 = 1 440 000 €) ; omettre l'engagement de retraite ; amortir l'écart sur douze mois ou le partager avec les minoritaires ; garder le résultat du premier semestre dans le résultat consolidé (`JUR-G02`, `JUR-G04`).

**Références** : ANC 2020-01, art. 211-10, 231-2, 231-7, 231-9, 231-11, 232-1, 272-10, 272-13, 281-2 [V p. 16-24, 58-59, 67] ; F05 § 1.1 à § 1.3.

---

### 1.10 Partage et capitaux propres consolidés (10,5 pts)

#### a. AUTRÉVAL retraitée et partage de DÉPANORE (3 pts)

**AUTRÉVAL retraitée (1)**

| | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels | 4 100 000 | 245 000 |
| C2 Engagements de retraite (nets d'impôt) | – 45 000 | – 4 500 |
| C7 Dividendes reçus de DÉPANORE et de GARDOVIS | + 230 000 | – 230 000 |
| **AUTRÉVAL retraitée** | **4 285 000** | **10 500** |

Le capital d'AUTRÉVAL (3 000 000 €) est le capital consolidé. Les honoraires éliminés (C4) sont sans incidence sur son résultat, les charges correspondantes étant éliminées chez les autres sociétés.

**Partage de DÉPANORE (1)** : réserves retraitées 2 300 000 – 135 000 = 2 165 000 € ; résultat retraité 600 000 – 18 000 = 582 000 €.

| | Total | Groupe 90 % | Minoritaires 10 % |
|---|---:|---:|---:|
| Capital et réserves retraités (1 000 000 + 2 165 000) | 3 165 000 | 2 848 500 | 316 500 |
| Élimination des titres | | – 900 000 | |
| **Réserves** | | **1 948 500** | **316 500** |
| **Résultat retraité** | 582 000 | **523 800** | **58 200** |

**Écriture (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.DEPANORE Capital DÉPANORE | 1 000 000 | |
| RSV.DEPANORE Réserves DÉPANORE retraitées | 2 165 000 | |
| RST.DEPANORE Résultat DÉPANORE retraité | 582 000 | |
| 261.AUTREVAL Titres de participation DÉPANORE | | 900 000 |
| RSV_G Réserves consolidées – part du groupe | | 1 948 500 |
| RST_G Résultat consolidé – part du groupe | | 523 800 |
| RSV_M Intérêts minoritaires – capital et réserves | | 316 500 |
| RST_M Intérêts minoritaires – résultat | | 58 200 |
| *C11 – Élimination des titres DÉPANORE et partage (bilan)* | **3 747 000** | **3 747 000** |

#### b. Partage de CASSÉVAL (2,5 pts)

**Capitaux propres retraités au 31/12/2026 (0,5)** : réserves 1 900 000 + 300 000 (C9) + 180 000 (C1) + 525 000 (C8) – 72 000 (C2) = **2 833 000 €** (avec le capital : 4 333 000 €, l'actif net réévalué) ; résultat du second semestre 352 500 + 22 500 (C1) – 7 500 (C8) – 4 500 (C2) = **363 000 €**.

**Partage (1)**

| | Total | Groupe 80 % | Minoritaires 20 % |
|---|---:|---:|---:|
| Capital et réserves retraités (actif net réévalué) | 4 333 000 | 3 466 400 | 866 600 |
| Élimination des titres | | – 4 400 000 | |
| Écart d'acquisition | | + 933 600 | |
| **Réserves** | | **0** | **866 600** |
| **Résultat retraité du second semestre** | 363 000 | **290 400** | **72 600** |

Intérêts minoritaires de CASSÉVAL au 31/12/2026 : 866 600 + 72 600 = **939 200 €** ; le groupe ne retient aucune réserve, CASSÉVAL ayant été acquise dans l'exercice. Contrôle : capitaux propres retraités au 31/12/2026 = 4 696 000 € = 4 333 000 + 363 000.

**Écriture (1)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.CASSEVAL Capital CASSÉVAL | 1 500 000 | |
| RSV.CASSEVAL Réserves CASSÉVAL retraitées | 2 833 000 | |
| RST.CASSEVAL Résultat CASSÉVAL retraité (second semestre) | 363 000 | |
| EA Écart d'acquisition de CASSÉVAL | 933 600 | |
| 261.AUTREVAL Titres de participation CASSÉVAL | | 4 400 000 |
| RSV_M Intérêts minoritaires – capital et réserves (20 % × 4 333 000) | | 866 600 |
| RST_G Résultat consolidé – part du groupe (80 % × 363 000) | | 290 400 |
| RST_M Intérêts minoritaires – résultat (20 % × 363 000) | | 72 600 |
| *C12 – Élimination des titres CASSÉVAL, écart d'acquisition et partage (bilan)* | **5 629 600** | **5 629 600** |

#### c. Intégration proportionnelle de GARDOVIS (2 pts)

**Intégration (1)** : les capitaux propres de GARDOVIS sont cumulés pour 50 % : capital 200 000 € ; réserves 260 000 € ; résultat 180 000 – 7 500 (C6) = 172 500 €.

| | Cumulé (50 %) | Groupe | Minoritaires |
|---|---:|---:|---:|
| Capital et réserves (50 % × 920 000) | 460 000 | 460 000 | — |
| Élimination des titres | | – 200 000 | |
| **Réserves** | | **260 000** | — |
| **Résultat retraité** | 172 500 | **172 500** | — |

Tout revient au groupe : la part du coparticipant n'est pas intégrée, il n'y a pas d'intérêts minoritaires [V art. 221-3, 261-1, p. 19 et 48 ; F03 § 18.3].

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.GARDOVIS Capital GARDOVIS (50 % × 400 000) | 200 000 | |
| RSV.GARDOVIS Réserves GARDOVIS (50 % × 520 000) | 260 000 | |
| RST.GARDOVIS Résultat GARDOVIS retraité (180 000 – 7 500) | 172 500 | |
| 261.AUTREVAL Titres de participation GARDOVIS | | 200 000 |
| RSV_G Réserves consolidées – part du groupe | | 260 000 |
| RST_G Résultat consolidé – part du groupe | | 172 500 |
| *C13 – Élimination des titres GARDOVIS (bilan), 1* | **632 500** | **632 500** |

#### d. Mise en équivalence de PIÈCALIS (1,5 pt)

- **Valeur d'équivalence (0,75 pour ce point et le suivant)** : 15 % × 2 400 000 = **360 000 €**. **Écart d'acquisition** : 300 000 – 15 % × 1 600 000 = **60 000 €**, non amorti (durée non limitée), aucune perte de valeur ; en règlement ANC, il est présenté parmi les écarts d'acquisition, non dans les titres mis en équivalence [V art. 262-2, 262-3, p. 49 ; F03 § 30.2].
- **Réserves du groupe** : 15 % × 2 200 000 – 300 000 + 60 000 = **90 000 €** (soit 15 % des réserves accumulées depuis 2023 : 15 % × (2 200 000 – 1 600 000)) ; **résultat** : 15 % × 200 000 = **30 000 €**. Aucune part ne revient à des minoritaires : PIÈCALIS est détenue directement par AUTRÉVAL. L'usufruit reste à sa valeur des comptes individuels (manuel).

| Compte | Débit | Crédit |
|---|---:|---:|
| TME Titres mis en équivalence (15 % × 2 400 000) | 360 000 | |
| EA Écart d'acquisition de PIÈCALIS | 60 000 | |
| 261.AUTREVAL Titres de participation PIÈCALIS | | 300 000 |
| RSV_G Réserves consolidées – part du groupe | | 90 000 |
| RST_G Résultat consolidé – part du groupe | | 30 000 |
| *C14 – Mise en équivalence de PIÈCALIS (bilan), 0,5* | **420 000** | **420 000** |
| RES_CR Résultat | 30 000 | |
| QP_MEE Résultat net lié aux entités mises en équivalence | | 30 000 |
| *C14R – Quote-part de résultat de PIÈCALIS (compte de résultat), 0,25* | **30 000** | **30 000** |

#### e. Capitaux propres consolidés au 31/12/2026 (1,5 pt)

| | Réserves | Résultat | Minoritaires (réserves + résultat) |
|---|---:|---:|---:|
| AUTRÉVAL retraitée | 4 285 000 | 10 500 | |
| DÉPANORE | 1 948 500 | 523 800 | 316 500 + 58 200 |
| CASSÉVAL (après écart d'acquisition) | 0 | 290 400 | 866 600 + 72 600 |
| Amortissement de l'écart d'acquisition de CASSÉVAL | | – 46 680 | |
| GARDOVIS | 260 000 | 172 500 | |
| PIÈCALIS (écart d'acquisition compris) | 90 000 | 30 000 | |
| **Total** | **6 583 500** | **980 520** | **1 313 900** |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital | 3 000 000 |
| Réserves consolidées | 6 583 500 |
| Résultat net part du groupe | 980 520 |
| **Capitaux propres part du groupe** | **10 564 020** |
| **Intérêts minoritaires** (dont résultat 130 800) | **1 313 900** |
| Capitaux propres de l'ensemble | 11 877 920 |
| **Résultat net de l'ensemble consolidé** (980 520 + 130 800) | **1 111 320** |

Contrôle par l'actif net : capitaux propres individuels (7 345 000 + 3 900 000 + 4 322 500 + 50 % × 1 280 000 = 16 207 500) – retraites nettes 279 000 – impôt différé sur les dérogatoires 67 500 + écarts d'évaluation nets 517 500 – marge nette 7 500 – titres éliminés 5 800 000 + titres mis en équivalence 360 000 + écarts d'acquisition (933 600 – 46 680 + 60 000) = **11 877 920 €**.

**Réponses tolérées** : écart d'acquisition de PIÈCALIS compris dans la valeur d'équivalence (420 000 €), à condition de le signaler : la présentation change, pas les capitaux propres ; résultat d'AUTRÉVAL non retraité présenté avec les dividendes en déduction dans un tableau d'ensemble.

**Erreurs fréquentes** : calculer des réserves du groupe pour CASSÉVAL ou partager son résultat annuel ; constater 50 % d'intérêts minoritaires sur GARDOVIS ; mettre PIÈCALIS en équivalence à 24 % ; oublier de déduire l'amortissement de l'écart d'acquisition du résultat du groupe ; présenter les intérêts minoritaires dans les capitaux propres part du groupe (`JUR-G03`, `JUR-G04`).

**Références** : ANC 2020-01, art. 221-2, 221-3, 232-1, 261-1, 262-2, 262-3, 281-1 [V] ; F03 § 18.3, § 30.2 ; F05 § 3, § 4 ; F14 § 1.2.

---

### 1.11 États de synthèse (6 pts)

#### a. Compte de résultat consolidé de 2026 (4,5 pts)

Cumul : AUTRÉVAL, DÉPANORE, CASSÉVAL pour le second semestre, GARDOVIS pour 50 % ; puis éliminations et retraitements.

| Poste (modèle par nature) | Calcul | Montant |
|---|---|---:|
| Chiffre d'affaires *(0,75)* | 390 000 + 22 000 000 + 7 200 000 + 3 200 000 – 360 000 (C4) – 150 000 (C5) | **32 280 000** |
| Achats consommés | – 3 200 000 – 2 900 000 – 300 000 + 150 000 (C5) – 10 000 (C6R) | – 6 260 000 |
| Charges de personnel | – 240 000 – 9 600 000 – 1 900 000 – 1 550 000 | – 13 290 000 |
| Autres charges d'exploitation *(0,75 pour ces trois lignes)* | – 90 000 – 6 500 000 – 1 350 000 – 900 000 + 360 000 (C4) | – 8 480 000 |
| Dotations aux amortissements, dépréciations et provisions *(0,5)* | – 10 000 – 1 850 000 – 510 000 – 210 000 – 36 000 (C2R) – 10 000 (C8R) | – 2 626 000 |
| **Résultat d'exploitation avant dotations aux amortissements des écarts d'acquisition** | | **1 624 000** |
| Dotations aux amortissements des écarts d'acquisition | C10R | – 46 680 |
| **Résultat d'exploitation après dotations aux amortissements des écarts d'acquisition** *(0,5 pour ces trois lignes)* | | **1 577 320** |
| Charges et produits financiers | 200 000 – 50 000 – 40 000 – 230 000 (C7R) | – 120 000 |
| Charges et produits exceptionnels *(0,5 pour ces deux lignes)* | – 30 000 + 30 000 (C1R) | 0 |
| Impôts sur les résultats *(0,5)* | exigible – 382 500 (5 000 + 200 000 + 117 500 + 60 000) ; différé + 6 500 (+ 9 000 – 7 500 + 2 500 + 2 500) | – 376 000 |
| **Résultat net des entités intégrées** | | **1 081 320** |
| Résultat net lié aux entités mises en équivalence *(0,5 pour ces trois lignes)* | 15 % × 200 000 | 30 000 |
| **Résultat net de l'ensemble consolidé** | | **1 111 320** |
| Intérêts minoritaires *(0,5 pour ces deux lignes)* | DÉPANORE 10 % × 582 000 + CASSÉVAL 20 % × 363 000 | – 130 800 |
| **Résultat net (part du groupe)** | | **980 520** |

Le modèle est celui de l'art. 281-2 : les dotations aux amortissements des écarts d'acquisition des entités intégrées figurent dans le résultat d'exploitation, sur une ligne propre ; la quote-part de PIÈCALIS vient après le résultat net des entités intégrées [V art. 281-2, p. 67 ; F14 § 1.3]. Le résultat de l'ensemble concorde avec la question 1.10 e.

**Réponses tolérées** : impôts exigibles et différés présentés sur deux lignes ; impôts et taxes isolés si le candidat l'indique (l'énoncé les comprend dans les autres charges) ; marge interne éliminée sur une ligne de variation de stocks distincte.

**Erreurs fréquentes** : retenir le chiffre d'affaires annuel de CASSÉVAL ou 100 % de celui de GARDOVIS ; laisser les dividendes internes dans le résultat financier ; placer l'amortissement de l'écart d'acquisition après le résultat net des entités intégrées ; intégrer une quote-part du chiffre d'affaires de PIÈCALIS.

#### b. Note sur le périmètre et les méthodes (1,5 pt)

*Note X – Périmètre et méthodes de consolidation*

Les comptes consolidés de l'exercice 2026 sont établis selon le règlement ANC n° 2020-01. Le périmètre comprend, outre la SAS AUTRÉVAL, société consolidante :
- **DÉPANORE** (90 %), intégrée globalement ;
- **CASSÉVAL Recyclage**, dont AUTRÉVAL a acquis 80 % le 1er juillet 2026 pour 4 400 000 €, intégrée globalement à compter de cette date : elle contribue au chiffre d'affaires consolidé pour 7 200 000 € et son résultat retraité du second semestre s'élève à 363 000 €, avant amortissement de l'écart d'acquisition ; l'écart d'acquisition (933 600 €) est amorti sur dix ans, durée d'utilisation limitée par le terme du bail du terrain nécessaire à l'agrément du centre (30/06/2036) ; dotation de 2026 : 46 680 € *(0,5)* ;
- **FOURRIÈRES GARDOVIS** (50 %), contrôlée conjointement avec la SAS BRANDELOT Dépannage en vertu d'un pacte qui soumet les décisions essentielles à l'unanimité, intégrée proportionnellement *(0,5)* ;
- **PIÈCALIS**, mise en équivalence : AUTRÉVAL détient 15 % des actions en pleine propriété et l'usufruit temporaire de 9 %, auquel les statuts attachent le vote dans les décisions ordinaires ; elle dispose de 24 % des voix et exerce une influence notable ; selon la règle du groupe, le pourcentage d'intérêt (15 %) ne retient pas l'usufruit, qui ne donne droit qu'aux bénéfices distribués pendant sa durée *(0,5)*.

L'annexe expose les méthodes et le périmètre de consolidation [V art. 282-2 à 282-8, intitulés ; F14 § 1.4].

**Réponses tolérées** : note présentée sous forme de tableau (société, pourcentages, méthode, date d'entrée) complété des justifications.

**Erreurs fréquentes** : omettre la date d'entrée de CASSÉVAL ou sa contribution ; ne pas justifier le contrôle conjoint ni le traitement de l'usufruit.

**Références** : ANC 2020-01, art. 281-2 [V p. 67], 282-1 à 282-8 [V p. 74 et suivantes] ; F14 § 1.3, § 1.4 ; F05 § 1.3.

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption de la holding, effets, texte comptable ; absorption inverse | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur, plus-value latente, résultat de la holding, engagements, annulation, associés | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Contrôle, sens, base d'évaluation ; réponse sur la valeur réelle | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.4 Actif net apporté, composition, écart avec la valeur d'échange | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2,5 |
| 2.5 Valeurs d'échange, parité, actions émises, équité, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3,5 |
| 2.6 Soulte, plafond légal, rôle | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.7 a) TRAVELLIS : prime, capital, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 2 |
| 2.7 b) SÉQUANOR : transmission et droits des associés | `1.3.a` | 1,5 |
| 2.8 a) Annulation des actions propres reçues, réduction de capital | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.8 b) Écart d'annulation et conservation des actions | `1.3.b` | 1 |
| 2.9 Compte courant et honoraires | `1.3.c` Passer les écritures complémentaires | 2 |
| 2.10 Note de synthèse pour M. MARGEVAL | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 L'opération et son sens juridique (2 pts)

- *Fusion-absorption (0,5 pt).* TRAVELLIS, société existante, reçoit l'ensemble du patrimoine de SÉQUANOR [V C. com. L. 236-1, al. 1, F01 § 1]. SÉQUANOR est dissoute sans liquidation ; son actif et son passif sont transmis à TRAVELLIS à titre universel, dans l'état où ils se trouvent le 1er avril 2027 [V C. com. L. 236-3, I, F01 § 1]. Le patrimoine transmis est celui d'une holding : 7 500 actions TRAVELLIS, une avance à TRAVELLIS, un peu de trésorerie, le reliquat de l'emprunt de rachat et quelques dettes.
- *Effets pour les associés (0,5 pt).* M. MARGEVAL et Mme VILLERAND deviennent directement associés de TRAVELLIS, selon le traité : 7 000 actions nouvelles et une soulte de 42 000 € (voir 2.5 et 2.6) [V L. 236-3, I]. TRAVELLIS reçoit dans l'apport ses propres actions, que le traité annule (voir 2.8). M. BALDINEAU n'apporte rien et ne reçoit rien : il garde ses 2 500 actions, dont la part dans le capital passe de 25 % à 26,32 %.
- *Texte comptable (0,25 pt).* L'opération est enregistrée dans les comptes individuels selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié) [V art. 710-1 et 710-2, F01 § 1].
- *Absorption de TRAVELLIS par SÉQUANOR (0,75 pt).* C'est alors TRAVELLIS qui disparaîtrait : tout son patrimoine (parc de matériel de tournage, créances clients, contrats en cours, emprunts et autres dettes) serait transmis à SÉQUANOR, qui deviendrait la société d'exploitation. Le volume des éléments à transmettre serait sans commune mesure avec celui de la holding, alors que la fusion prévue laisse dans TRAVELLIS l'activité, la clientèle et les financements du matériel. SÉQUANOR ne recevrait pas ses propres actions en échange des 7 500 actions TRAVELLIS qu'elle détient [V L. 236-3, II, 1°, F01 § 5.1] : seules les 2 500 actions de M. BALDINEAU seraient échangées, et il deviendrait associé minoritaire de l'ancienne holding, qui garderait l'emprunt de rachat. La taille relative des sociétés ne commande pas le choix de l'absorbante (F01 § 1). La transmissibilité des contrats de TRAVELLIS relève des aspects juridiques, hors de la mission : aucun avis n'est attendu sur ce point.

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions (0,75 pt).* Les deux sociétés sont passibles de l'IS [V CGI art. 210 C-1, F02 § 1]. L'opération entre dans la définition fiscale de la fusion : SÉQUANOR transmet tout son patrimoine, lors de sa dissolution sans liquidation, à une société préexistante, contre des actions de celle-ci remises à ses associés et une **soulte au plus égale à 10 % du nominal des actions attribuées** : 42 000 € pour un plafond de 70 000 € (voir 2.6) [V CGI art. 210-0 A, I, 1° a, F02 § 1]. L'opération doit avoir un motif économique valable, faute de quoi elle est présumée avoir un objectif principal de fraude ou d'évasion fiscales [V même art., III] : ici, la suppression d'une société sans activité propre et la détention directe de la société d'exploitation (annexe 2.2). Aucune condition de branche complète d'activité n'est exigée pour une fusion.
- *Plus-value latente et annulation des actions (0,5 pt).* Les titres TRAVELLIS valent 7 500 × 1 200 = 9 000 000 € pour une valeur fiscale de 4 500 000 € : la plus-value latente de **4 500 000 €** n'est pas imposée chez SÉQUANOR [V CGI art. 210 A-1, al. 1, F02 § 2]. La plus-value éventuellement dégagée par TRAVELLIS lors de l'annulation des actions de son propre capital qu'elle reçoit n'est pas non plus soumise à l'IS [V CGI art. 210 A-1, al. 2, F02 § 2 bis] ; comptablement, l'annulation passe d'ailleurs par les capitaux propres, sans effet sur le résultat (voir 2.8).
- *Résultat de SÉQUANOR et engagements (0,5 pt).* Le régime de faveur ne couvre pas le résultat courant de SÉQUANOR : le résultat de sa dernière période d'imposition, du 1er janvier au 31 mars 2027 (bénéfice comptable de 286 000 €), est imposé immédiatement selon le droit commun, sur une déclaration spéciale [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] ; le montant de l'impôt n'est pas demandé (annexe 2.3). SÉQUANOR n'a aucun déficit reportable (annexe 2.3) : la question de leur transfert ne se pose pas. Le traité doit comporter les engagements de TRAVELLIS [V CGI art. 210 A-3, F02 § 4] ; ils sont ici presque sans objet : SÉQUANOR n'a ni provision, ni bien amortissable, ni élément d'actif circulant à valeur fiscale différente, et son seul élément non amortissable, la participation, est annulé.
- *Associés de SÉQUANOR (0,75 pt).* M. MARGEVAL et Mme VILLERAND, personnes physiques, ne sont pas imposés au titre de l'année de l'échange sur la plus-value réalisée en échangeant leurs actions SÉQUANOR contre des actions TRAVELLIS [V CGI art. 150-0 B, al. 1, F02 § 2 quater]. Ce traitement vaut avec une soulte qui **n'excède pas 10 % du nominal des titres reçus** (42 000 € pour 70 000 € ; M. MARGEVAL 29 400 € pour 49 000 €, Mme VILLERAND 12 600 € pour 21 000 €), mais la plus-value est **imposée à concurrence de la soulte** dès 2027 [V même art., al. 3]. Leur plus-value (402 – 100 = 302 € par action SÉQUANOR) dépassant la soulte (2 € par action), sont imposables en 2027 **29 400 €** pour M. MARGEVAL et **12 600 €** pour Mme VILLERAND.

---

### 2.3 Contrôle, sens et base d'évaluation des apports (2 pts)

- *Contrôle (0,5 pt).* SÉQUANOR détient 75 % des voix de TRAVELLIS, sans pacte ni droit particulier de M. BALDINEAU : elle la contrôle **de manière exclusive** [V PCG art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. L'une des sociétés participantes contrôle l'autre avant l'opération : celle-ci est réalisée **sous contrôle commun**, que la société qui contrôle soit l'absorbée ou l'absorbante [V art. 741-1, F01 § 2.1].
- *Sens (0,5 pt).* Avant l'opération, la personne morale actionnaire principal de l'absorbante est SÉQUANOR ; la fusion la fait disparaître : elle ne conserve pas le contrôle de TRAVELLIS, ce qui exclut la fusion à l'endroit (annexe 2.5) [V PCG art. 742-1, F01 § 2.2]. La cible est l'absorbante, la société d'exploitation, et l'initiatrice l'absorbée, la société qui la contrôlait : c'est le schéma de la fusion à l'envers [V art. 742-2]. Le contrôle direct que prend M. MARGEVAL (51,58 %, voir 2.5) ne suffit pas, à lui seul, à le démontrer : le sens s'apprécie au niveau des seules personnes morales, et il ne peut être tenu compte du contrôle pris par un actionnaire personne physique pour conclure à une opération à l'envers [V recueil ANC, IR 3 sous l'art. 741-1, p. 390, F01 § 2.2].
- *Base d'évaluation (0,5 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable**, à l'endroit comme à l'envers : l'opération maintient un contrôle déjà établi et il convient de ne pas réévaluer [V art. 743-1, cas (1) et (2), F01 § 2.3]. Le sens n'a donc pas d'incidence sur la conclusion. TRAVELLIS reprend chaque élément pour sa valeur dans la situation de SÉQUANOR au 31 mars 2027 [V art. 744-2, F01 § 3.2]. L'actif net comptable apporté (3 942 000 €) couvre largement l'augmentation de capital (700 000 €) : l'exception de l'actif net insuffisant ne joue pas [V art. 743-3, F01 § 2.4].
- *Réponse à M. MARGEVAL (0,5 pt).* La valeur réelle est exclue par le PCG sous contrôle commun. Elle ne ferait d'ailleurs pas apparaître la valeur de TRAVELLIS : le traité ne porte que sur les éléments de SÉQUANOR, et les actifs de TRAVELLIS (matériel, clientèle) resteraient à leur valeur comptable. Le seul élément réévalué serait la participation (9 000 000 € au lieu de 4 500 000 €), qui est faite d'actions TRAVELLIS aussitôt annulées : la prime de fusion passerait à 7 700 000 €, l'écart d'annulation à 8 250 000 €, et le prélèvement sur les autres réserves resterait de 550 000 € ; les capitaux propres de TRAVELLIS diminueraient du même montant, 600 000 € (voir 2.10). La valeur de TRAVELLIS ne peut pas entrer dans ses propres capitaux propres.

---

### 2.4 Actif net apporté (2,5 pts)

- *Calcul (1 pt).*

| Élément apporté par SÉQUANOR | Montant |
|---|---:|
| Titres TRAVELLIS (7 500 actions, coût d'acquisition) | 4 500 000 |
| Avance en compte courant à TRAVELLIS | 200 000 |
| Disponibilités | 82 000 |
| Emprunt bancaire | – 820 000 |
| Autres dettes | – 20 000 |
| **Actif net comptable apporté** | **3 942 000** |

  Recoupement : capitaux propres de SÉQUANOR, 2 100 000 + 80 000 + 1 476 000 + 286 000 = 3 942 000 €.
- *Composition (0,5 pt).* L'essentiel de l'apport est constitué d'actions TRAVELLIS : pour TRAVELLIS, ce sont ses propres actions, annulées dès la réalisation, et non un actif. Le reste de l'apport (282 000 € d'actifs et 840 000 € de dettes) est négatif de 558 000 €, dont une créance de 200 000 € sur TRAVELLIS elle-même, éteinte par confusion (voir 2.9).
- *Écart avec la valeur d'échange (0,5 pt).* 8 442 000 – 3 942 000 = **4 500 000 €** : c'est la plus-value latente sur les titres TRAVELLIS (7 500 × 1 200 – 4 500 000), les autres éléments ayant une valeur réelle égale à leur valeur comptable (annexe 2.2).
- *Ni écart d'évaluation ni provision pour impôts (0,5 pt).* À la valeur comptable, les éléments sont repris pour leur valeur dans les comptes de SÉQUANOR [V art. 744-2, F01 § 3.2] : aucune plus-value n'est inscrite, et les valeurs comptables reprises sont égales aux valeurs fiscales (annexe 2.3). Une provision pour impôts n'est intégrée aux apports qu'en cas de réévaluation sous le régime de faveur, sur des plus-values qui seront imposées plus tard chez l'absorbante [F01 § 3.3 ; F02 § 6] ; ici, la seule plus-value latente porte sur des actions annulées, dont l'annulation n'est pas imposable (voir 2.2).

---

### 2.5 Parité, actions émises, équité et répartition du capital (3,5 pts)

**a) Valeurs et parité (1,25 pt)**
- *Valeur de SÉQUANOR (0,75 pt).* 7 500 × 1 200 = 9 000 000 € ; + 200 000 + 82 000 – 820 000 – 20 000 = **8 442 000 €**, conforme au projet de traité.
- *Valeurs unitaires et parité exacte (0,5 pt).* TRAVELLIS : 12 000 000 / 10 000 = **1 200 €** ; SÉQUANOR : 8 442 000 / 21 000 = **402 €**. Parité exacte : 402 / 1 200 = **67 / 200** (402 = 2 × 3 × 67 ; 1 200 = 2⁴ × 3 × 5²), soit 0,335 action TRAVELLIS par action SÉQUANOR [V méthode du corrigé du sujet zéro, F01 § 4]. Le traité retient 1 pour 3 (0,3333), un peu moins, compensé par une soulte.

**b) Actions émises (0,75 pt).** TRAVELLIS ne détient aucune action SÉQUANOR : les **21 000** actions SÉQUANOR sont toutes rémunérées. 21 000 / 3 = **7 000 actions** TRAVELLIS nouvelles ; augmentation de capital : 7 000 × 100 = **700 000 €** [F01 § 4]. M. MARGEVAL reçoit 14 700 / 3 = **4 900** actions, Mme VILLERAND 6 300 / 3 = **2 100** actions.

**c) Équité (0,75 pt)**
- *Associés de SÉQUANOR.* Par lot : 3 × 402 = **1 206 €** = 1 200 (une action TRAVELLIS) + 6 (soulte). Au total : 7 000 × 1 200 + 42 000 = 8 442 000 € = 21 000 × 402. M. MARGEVAL : 4 900 × 1 200 + 29 400 = 5 909 400 € = 14 700 × 402 ; Mme VILLERAND : 2 100 × 1 200 + 12 600 = 2 532 600 € = 6 300 × 402 [V F01 § 4, équité].
- *M. BALDINEAU.* Après l'opération, TRAVELLIS vaut 12 000 000 + 200 000 (dette de compte courant éteinte) + 82 000 – 820 000 – 20 000 – 42 000 (soulte) = **11 400 000 €** pour 10 000 + 7 000 – 7 500 = **9 500** actions, soit **1 200 €** par action : ses 2 500 actions valent toujours 3 000 000 €. Les actions reçues puis annulées n'apportent aucune valeur ; l'emprunt de la holding, désormais à la charge de TRAVELLIS, est payé par M. MARGEVAL et Mme VILLERAND, qui reçoivent moins d'actions (7 000) qu'ils n'en détenaient indirectement (7 500).

**d) Répartition du capital (0,75 pt)**

| Associé | Actions | Part du capital et des voix |
|---|---:|---:|
| M. MARGEVAL | 4 900 | **51,58 %** |
| Mme VILLERAND | 2 100 | **22,11 %** |
| M. BALDINEAU | 2 500 | **26,32 %** |
| **Total** | **9 500** | **100 %** |

M. MARGEVAL détient seul la majorité des voix : il **contrôle directement** TRAVELLIS, qu'il contrôlait auparavant par l'intermédiaire de SÉQUANOR (70 % d'une société qui en détenait 75 %). M. MARGEVAL et Mme VILLERAND détiennent ensemble 73,68 % du capital, contre 75 % indirectement ; la part de M. BALDINEAU passe de 25 % à 26,32 %.

---

### 2.6 Soulte (2 pts)

- *Montant (0,75 pt).* Par lot de 3 actions SÉQUANOR : 3 × 402 – 1 200 = **6 €**, soit 2 € par action ; au total : 21 000 × 2 = **42 000 €** ; M. MARGEVAL : 14 700 × 2 = **29 400 €** ; Mme VILLERAND : 6 300 × 2 = **12 600 €**.
- *Contrainte légale (0,75 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 7 000 × 100 = **70 000 €**. Avec 42 000 €, elle est **légale** (60 % du plafond). Le plafond se calcule sur les actions TRAVELLIS remises, non sur le nominal des actions SÉQUANOR. La même limite conditionne la définition fiscale de la fusion et le sursis d'imposition des associés (voir 2.2).
- *Rôle (0,5 pt).* La parité retenue (1 pour 3) est inférieure à la parité exacte : sans soulte, les associés de SÉQUANOR recevraient 8 400 000 € pour 8 442 000 € apportés, et les 42 000 € resteraient dans TRAVELLIS, au profit de tous ses associés, dont M. BALDINEAU (l'action vaudrait 11 442 000 / 9 500, soit environ 1 204 €). La soulte rétablit l'égalité des valeurs tout en gardant une parité simple et un nombre entier d'actions.

---

### 2.7 Écritures du 1er avril 2027 (3,5 pts)

**a) TRAVELLIS (2 pts)**

*Prime de fusion (0,5 pt).* Actif net comptable apporté – augmentation de capital – soulte : 3 942 000 – 700 000 – 42 000 = **3 200 000 €** [F01 § 4 et § 9]. La prime se calcule sur la valeur d'inscription des apports (valeur comptable), non sur leur valeur d'échange.

**F1 — Augmentation de capital et soulte (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (actif net comptable de SÉQUANOR) | 3 942 000 | |
| 101 Capital (7 000 actions × 100 €) | | 700 000 |
| 1042 Primes de fusion | | 3 200 000 |
| 512 Banques (soulte versée à M. MARGEVAL et à Mme VILLERAND) | | 42 000 |

**F2 — Patrimoine de SÉQUANOR repris à la valeur comptable (1 pt).** Actions propres reçues en 2772 (0,5 pt) ; autres actifs et dettes, 4561 crédité de l'actif net (0,5 pt).

| Compte | Débit | Crédit |
|---|---:|---:|
| 2772 Actions propres ou parts propres en voie d'annulation (7 500 actions TRAVELLIS) | 4 500 000 | |
| 451 Groupe (créance de SÉQUANOR sur TRAVELLIS, reçue) | 200 000 | |
| 512 Banques (disponibilités de SÉQUANOR) | 82 000 | |
| 164 Emprunts auprès des établissements de crédit (emprunt de rachat) | | 820 000 |
| 401 Fournisseurs (autres dettes de SÉQUANOR) | | 20 000 |
| 4561 Associés – Comptes d'apport en société | | 3 942 000 |
| **Total** | **4 782 000** | **4 782 000** |

Les actions TRAVELLIS comprises dans l'apport sont inscrites pour leur valeur d'apport, la valeur comptable de 4 500 000 €, au compte des actions propres en voie d'annulation [V PCG art. 1212-27, F01 § 6], puisque le traité en décide l'annulation. Le compte 4561 est soldé.

**b) SÉQUANOR (1,5 pt)**

À la valeur comptable, l'apport fait naître sur TRAVELLIS une créance égale à l'actif net comptable : SÉQUANOR ne constate aucun résultat d'apport.

**F3 — Transmission de l'actif et du passif (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – TRAVELLIS (apport) | 3 942 000 | |
| 164 Emprunts auprès des établissements de crédit | 820 000 | |
| 401 Fournisseurs (autres dettes) | 20 000 | |
| 261 Titres de participation (7 500 actions TRAVELLIS) | | 4 500 000 |
| 451 Groupe (avance consentie à TRAVELLIS) | | 200 000 |
| 512 Banques | | 82 000 |
| **Total** | **4 782 000** | **4 782 000** |

**F4 — Droits des associés (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 2 100 000 | |
| 1061 Réserve légale | 80 000 | |
| 1068 Autres réserves | 1 476 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 31/03/2027) | 286 000 | |
| 456 Associés – Opérations sur le capital (M. MARGEVAL, 70 %) | | 2 759 400 |
| 456 Associés – Opérations sur le capital (Mme VILLERAND, 30 %) | | 1 182 600 |

**F5 — Règlement des droits par TRAVELLIS (0,25 pt).** M. MARGEVAL reçoit 4 900 actions et 29 400 € ; Mme VILLERAND 2 100 actions et 12 600 €, remis directement par TRAVELLIS.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (M. MARGEVAL) | 2 759 400 | |
| 456 Associés – Opérations sur le capital (Mme VILLERAND) | 1 182 600 | |
| 467 Divers comptes débiteurs et produits à recevoir – TRAVELLIS (apport) | | 3 942 000 |

Après F3 à F5, aucun compte de SÉQUANOR ne présente de solde.

---

### 2.8 Actions propres reçues (3 pts)

**a) Annulation et réduction de capital (2 pts)**
- *Montants (1 pt).* Réduction de capital au nominal : 7 500 × 100 = **750 000 €**. Excédent de la valeur d'apport sur le nominal : 4 500 000 – 750 000 = **3 750 000 €**, imputé, selon le traité, sur la prime de fusion à hauteur de **3 200 000 €** (prime ramenée à zéro), puis sur les autres réserves pour **550 000 €** (3 350 000 → 2 800 000 €) [V PCG art. 1212-27 : excédent imputé sur un compte distribuable de situation nette ; choix des comptes fixé par le traité, F01 § 6].
- *F6 — Annulation des 7 500 actions (0,5 pt)*

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital (7 500 actions × 100 €) | 750 000 | |
| 1042 Primes de fusion | 3 200 000 | |
| 1068 Autres réserves (3 750 000 – 3 200 000) | 550 000 | |
| 2772 Actions propres ou parts propres en voie d'annulation | | 4 500 000 |
| **Total** | **4 500 000** | **4 500 000** |

- *Capital après l'opération (0,5 pt).* 1 000 000 + 700 000 – 750 000 = **950 000 €**, en **9 500 actions** de 100 €. La réserve légale (100 000 €) reste supérieure au dixième du capital.

**b) Nature de l'écart et conservation (1 pt)**
- *Pas un mali (0,5 pt).* L'annulation de ses propres actions reçues par l'absorbante ne donne **aucun mali** [V PCG art. 745-3, F01 § 5.3]. Elle se fait par les capitaux propres, selon les règles du rachat d'actions en vue de leur annulation ; inscrire l'écart à l'actif reviendrait à reconnaître un élément incorporel généré en interne, la valeur de TRAVELLIS elle-même [V recueil ANC, IR 3 sous l'art. 745-3, p. 398, F01 § 6]. TRAVELLIS ne détient d'ailleurs aucune action SÉQUANOR : il n'y a ni boni ni mali dans cette fusion.
- *Conservation (0,5 pt).* Les actions entièrement libérées acquises par une transmission de patrimoine à titre universel échappent à l'interdiction et aux procédures du rachat d'actions propres (L. 225-206, L. 225-209-2), mais la société qui possède plus de 10 % de son capital doit les **céder dans les deux ans**, puis les **annuler** à l'expiration de ce délai [V C. com. L. 225-213]. TRAVELLIS en posséderait 7 500 sur 17 000, soit **44,12 %**. Ces actions seraient en outre **privées de droit de vote et de dividende** [V L. 225-210, al. 4]. Ces règles des sociétés anonymes s'appliquent à la SAS, L. 225-210 et L. 225-213 ne figurant pas parmi les articles écartés [V L. 227-1, al. 3, F01 § 6]. La conservation n'aurait donc qu'un intérêt provisoire, en vue d'une cession ; le traité retient l'annulation immédiate.

---

### 2.9 Écritures complémentaires chez TRAVELLIS (2 pts)

- *Compte courant (1 pt : justification 0,5, écriture 0,5).* TRAVELLIS a reçu en F2 la créance de 200 000 € que SÉQUANOR détenait sur elle, alors que la dette correspondante figure à son compte courant. La réunion des qualités de créancier et de débiteur dans la même personne éteint l'obligation par **confusion** [V C. civ. art. 1349, F01 § 8], sans effet sur le résultat.

**F7 — Dette et créance réciproques éteintes**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4551 Associés – Comptes courants – Principal (dette envers SÉQUANOR) | 200 000 | |
| 451 Groupe (créance de SÉQUANOR sur TRAVELLIS, reçue en F2) | | 200 000 |

- *Honoraires (0,75 pt : justification 0,5, écriture 0,25).* Les frais de fusion peuvent être inscrits en frais d'établissement ou imputés sur les primes d'émission et de fusion ; en cas d'insuffisance, ils sont comptabilisés en charges [V PCG art. 212-9, F01 § 7]. TRAVELLIS n'inscrit pas de frais d'établissement (annexe 2.4) ; elle n'a pas de prime d'émission, et la prime de fusion est nulle après l'annulation des actions reçues (2.8 a), qui précède la comptabilisation des honoraires (annexe 2.6) : les **36 000 €** sont des **charges** de 2027, fiscalement déductibles, soit une économie d'IS de 9 000 € et une incidence nette de 27 000 € sur le résultat.

**F8 — Honoraires de l'opération**

| Compte | Débit | Crédit |
|---|---:|---:|
| 6226 Honoraires | 36 000 | |
| 512 Banques | | 36 000 |

- *Autres écritures (0,25 pt).* Aucune : SÉQUANOR n'a ni amortissement dérogatoire, ni provision réglementée, ni subvention d'investissement à reconstituer (annexe 2.3), et aucune provision pour impôts n'est intégrée aux apports (2.4).

---

### 2.10 Note de synthèse pour M. MARGEVAL (2 pts)

**Capitaux propres de TRAVELLIS au 1er avril 2027 (1 pt)**

| Poste | 31/03/2027 | Effet de la fusion | 01/04/2027 |
|---|---:|---:|---:|
| Capital (9 500 actions de 100 € au lieu de 10 000) | 1 000 000 | + 700 000 – 750 000 | 950 000 |
| Primes de fusion | 0 | + 3 200 000 – 3 200 000 | 0 |
| Réserve légale | 100 000 | | 100 000 |
| Autres réserves | 3 350 000 | – 550 000 | 2 800 000 |
| Résultat du 01/01 au 31/03/2027 | 250 000 | | 250 000 |
| **Capitaux propres** | **4 700 000** | **– 600 000** | **4 100 000** |

Rapprochement : 3 942 000 (actif net apporté) – 42 000 (soulte) – 4 500 000 (actions propres annulées) = **– 600 000 €**. Les capitaux propres baissent parce que la holding apporte surtout des actions TRAVELLIS, qui ne valent rien pour TRAVELLIS, et des dettes supérieures à ses autres actifs. Les honoraires diminueront en outre le résultat de 2027 de 36 000 € (27 000 € après impôt). Barème : tableau (0,5), rapprochement et explication (0,5).

**Bilan et enjeux (1 pt)**
- *Bilan (0,25 pt).* Les emprunts passent de 2 600 000 € à **3 420 000 €** (reliquat de l'emprunt de rachat) ; le compte courant de SÉQUANOR disparaît ; la trésorerie passe de 800 000 € à 804 000 € après la soulte et les honoraires. Le rapport des emprunts aux capitaux propres passe de 0,55 à 0,84 (3 420 000 / 4 064 000 après honoraires).
- *M. MARGEVAL et Mme VILLERAND (0,25 pt).* Ils détiennent directement leurs actions : M. MARGEVAL contrôle seul TRAVELLIS (51,58 %), Mme VILLERAND en détient 22,11 % ; leurs droits gardent leur valeur (2.5 c) et ils encaissent la soulte, imposable à leur niveau à concurrence de son montant (2.2). Les dividendes de TRAVELLIS ne transitent plus par une holding.
- *M. BALDINEAU (0,25 pt).* Sa part passe de 25 % à 26,32 % et la valeur de son action reste de 1 200 € : l'opération ne lui retire rien. TRAVELLIS supporte désormais l'emprunt de rachat, mais il est compté dans la valeur de SÉQUANOR et payé par ses associés par un nombre d'actions réduit.
- *Banque prêteuse de SÉQUANOR (0,25 pt).* Son débiteur devient TRAVELLIS, qui dégage les flux de trésorerie : le remboursement ne dépend plus des dividendes, dont un quart revenait à M. BALDINEAU. Elle partage en revanche la société avec les autres créanciers de TRAVELLIS et voit disparaître les actions qui constituaient l'actif de son emprunteur : elle a intérêt à réexaminer les garanties de son prêt.

---

### Réponses tolérées
- **2.1** : absorption inverse présentée sans le détail de la renonciation de SÉQUANOR à ses propres actions, si le candidat indique que seul M. BALDINEAU recevrait des actions.
- **2.2** : résultat du premier trimestre de SÉQUANOR présenté comme « imposé dans les conditions de droit commun » sans mention de la déclaration spéciale ; imposition des associés décrite sans chiffrer la part de chacun : item accordé pour moitié ; mention du régime des sociétés mères pour le dividende reçu de TRAVELLIS : non exigée.
- **2.3** : opération qualifiée « à l'envers » par la prise de contrôle de M. MARGEVAL, sans examen de la position de SÉQUANOR : item « sens » accordé pour moitié, la conclusion sur la valeur comptable restant exacte ; sens non tranché si le candidat montre que la valeur comptable s'applique dans les deux sens sous contrôle commun : item accordé.
- **2.5** : parité exacte donnée en décimal (0,335) si la parité retenue et les 7 000 actions sont exactes ; équité vérifiée par lot (1 206 €) et par action après l'opération (1 200 €) sans le calcul par associé.
- **2.7** : F1 présentée sans la soulte, puis 4561 / 512 pour 42 000 € ; F4 et F5 réunies ; autres comptes de tiers cohérents chez SÉQUANOR.
- **2.8 a** : réduction de capital et imputation présentées en deux écritures (101 / 2772, puis 1042 et 1068 / 2772).
- **2.9** : imputation des honoraires sur la prime de fusion avant l'annulation, nette d'impôt (27 000 €), avec un prélèvement de 577 000 € sur les autres réserves : item « honoraires » accordé pour moitié, l'annexe 2.6 fixant l'ordre de comptabilisation.
- **2.7 a / 2.9** : créance de 200 000 € reçue portée directement au débit de 4551 dans F2, avec la justification par la confusion : écriture F7 accordée ; autres dettes de SÉQUANOR inscrites en 408 Fournisseurs – Factures non parvenues chez TRAVELLIS comme chez SÉQUANOR.
- **2.10** : capitaux propres au 1er avril 2027 présentés après les honoraires (4 064 000 €, ou 4 073 000 € après leur effet d'impôt), si la variation due à la fusion (– 600 000 €) est isolée : item accordé ; toute autre présentation exacte et cohérente.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : calculée sur la valeur d'échange (8 442 000 – 700 000 – 42 000 = 7 700 000 €) alors que les apports sont inscrits à la valeur comptable, ou sans déduire la soulte (3 242 000 €).
- `JUR-R05` Adaptation insuffisante à une absorption de la société mère : répartition du capital calculée sur 17 000 actions en oubliant l'annulation (M. MARGEVAL 28,82 %, M. BALDINEAU 14,71 %) ; actions propres reçues laissées à l'actif ou en titres de participation ; plafond de la soulte calculé sur le nominal des actions SÉQUANOR (10 % × 2 100 000 = 210 000 €) ; parité inversée (3 actions TRAVELLIS pour 1 action SÉQUANOR).
- `JUR-R02` Écart d'annulation de 3 750 000 € analysé comme un mali et inscrit en 2081 ou 2187, ou passé en charge financière.
- `JUR-F04` F2, F3 et F6 non vérifiées (égalité des débits et des crédits).
- Propres au cas : valeur réelle retenue parce que M. MARGEVAL prend le contrôle de TRAVELLIS ; contrôle commun nié au motif que la holding disparaît ; réduction de capital à la valeur d'apport (4 500 000 €) au lieu du nominal ; honoraires imputés sur une prime déjà nulle ; créance et dette de compte courant maintenues chez TRAVELLIS ; soulte de 42 000 € présentée comme imposable chez TRAVELLIS.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I et II 1°) ; PCG art. 710-1, 710-2, 720-1, 740-1 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, pas d'échange des titres détenus par la bénéficiaire, champ du titre VII, parité indépendante de l'évaluation des apports | [V] relus le 22/12/2026 ; PCG p. 81-82 | F01 § 1, § 4 et § 5.1 |
| PCG art. 741-1, 741-2, 742-1, 742-2 ; recueil ANC, IR 3 sous l'art. 741-1 | Contrôle commun ; sens de l'opération apprécié entre personnes morales | [V] p. 82-83 ; recueil p. 390-391, relu le 22/12/2026 | F01 § 2.1 et § 2.2 |
| PCG art. 743-1, 743-3, 744-2 | Valeur comptable sous contrôle commun dans les deux sens, exception de l'actif net insuffisant, reprise des valeurs de l'absorbée | [V] p. 83-85 | F01 § 2.3, § 2.4 et § 3.2 |
| Corrigé du sujet zéro | Parité en fraction irréductible, égalité des valeurs échangées | [V] p. imprimée 213-214 | F01 § 4 |
| PCG art. 745-3 et IR 3 ; art. 1212-27 | Aucun mali sur les actions propres reçues, annulation par les capitaux propres au nominal, excédent sur un compte distribuable de situation nette, compte 2772 | [V] p. 86 et 161 ; recueil p. 398 | F01 § 5.3 et § 6 |
| C. com. L. 225-210, al. 4, L. 225-213, L. 227-1, al. 3 | Conservation des actions reçues : cession dans les deux ans au-delà de 10 % puis annulation, privation du vote et du dividende, application à la SAS | [V] relus le 22/12/2026 | F01 § 6 |
| PCG art. 212-9 | Frais de fusion : frais d'établissement, imputation sur les primes ou, en cas d'insuffisance, charges | [V] p. 15-16 | F01 § 7 |
| C. civ. art. 1349 | Extinction par confusion des créances réciproques | [V] | F01 § 8 |
| CGI art. 210 C-1, 210-0 A (I 1° a et III), 210 A-1 (al. 1 et 2), 210 A-3 ; BOI-IS-FUS-10-20-30 § 210 et 330 | Conditions du régime de faveur, soulte, motif économique, plus-values non imposées, annulation des actions propres reçues non imposée, engagements, imposition du résultat de la période close par la fusion | [V] relus le 22/12/2026 | F02 § 1, § 2, § 2 bis et § 4 |
| CGI art. 150-0 B | Échange de titres d'un associé personne physique lors d'une fusion, condition de soulte et imposition à concurrence de la soulte | [V] relu le 22/12/2026 | F02 § 2 quater |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Société contrôlée par la tête d'un petit groupe ; mandat de trois exercices ; incidences sur les travaux | `3.1.b` Nomination et cessation | 2 |
| 3.2 Conditions d'inscription sur les deux listes ; parcours du collaborateur ; signature | `3.1.a` Cadres d'exercice professionnel | 2 |
| 3.3 Remise sur la pension du cheval de la cheffe de mission | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative aux déclarations de la direction ; refus de signer la lettre d'affirmation | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Sanctions professionnelles prononcées par la H2A ; absence de responsabilité civile et pénale | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Audit et examen limité demandés par la banque | `3.2.a` Notion d'audit | 2 |
| 3.7 Investigations auprès de la société contrôlante ; commissaire aux comptes de la holding | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Chiffre d'affaires : risques, assertions, risque inhérent et risque lié au contrôle | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures ; produits constatés d'avance ; écriture ; procédure analytique sur les pensions | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Certification sans réserve avec observation ; réserve pour désaccord à défaut de correction | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Norme volontaire et plafond de la chaîne de valeur ; questionnaire et clause du groupe d'assurance | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Estimations et incertitudes de mesure ; activités propres et chaîne de valeur | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Vérification volontaire, assurance limitée, certification légale, compatibilité avec le mandat | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur les déchets et l'eau ; recalculs | `3.4.b` Démarche | 2,5 |
| 3.15 Avis de conformité assorti d'une réserve motivée pour limitation ; comparaison avec l'opinion | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 La désignation du commissaire aux comptes de CAVALENNE (2 pts)

**Pourquoi en 2025 (1 pt)**
- **La règle du petit groupe** : une personne ou une entité qui contrôle une ou plusieurs sociétés, sans être tenue de publier des comptes consolidés ni être une entité d'intérêt public, désigne au moins un commissaire aux comptes lorsque l'**ensemble** qu'elle forme avec les sociétés contrôlées dépasse deux des trois seuils de droit commun (5 000 000 € de total du bilan, 10 000 000 € de chiffre d'affaires hors taxes, 50 salariés), en **cumulant** les chiffres des entités, sans éliminer les opérations entre elles [V L. 821-43 al. 1 ; D. 821-171 al. 1-2 ; D. 221-5]. Les sociétés qu'elle contrôle désignent elles-mêmes un commissaire aux comptes si elles dépassent deux des trois **seuils réduits** : 2 500 000 € de total du bilan, 5 000 000 € de chiffre d'affaires hors taxes, 25 salariés [V L. 821-43 al. 3 ; D. 821-172 al. 1].
- **Application** : avec l'acquisition de la société fourragère en janvier 2024, BRÉSOLLE Participations devient la tête d'un petit groupe. À la clôture de 2024, l'ensemble dépasse deux seuils : total du bilan cumulé **9 920 000 €** (3 900 000 + 2 620 000 + 3 400 000) et **52** salariés (2 + 31 + 19) ; le chiffre d'affaires cumulé (**8 610 000 €**) reste en deçà. L'exception de la tête de groupe elle-même contrôlée par une entité dotée d'un commissaire aux comptes ne joue pas : BRÉSOLLE Participations appartient à des personnes physiques [V L. 821-43 al. 2].
- CAVALENNE, contrôlée à 100 %, dépasse deux seuils réduits en 2024 : total du bilan **2 620 000 €** > 2 500 000 € et **31** salariés > 25 ; son chiffre d'affaires (3 250 000 €) reste en deçà de 5 000 000 €. Elle doit donc désigner un commissaire aux comptes, alors qu'elle ne dépasse **aucun** des seuils de droit commun d'une SAS : c'est ce qui explique l'étonnement de la présidente. La désignation relève des associés, ici de l'associée unique [V L. 227-9 al. 2].

**Pourquoi trois exercices (0,5 pt)** : le mandat est en principe de six exercices [V L. 821-44 al. 1], mais une société dont le commissaire aux comptes est désigné en application du **dernier alinéa** de L. 821-43 peut le limiter à **trois exercices** [V L. 821-46] : c'est le choix fait le 23/06/2025 (2025 à 2027). Les fonctions expirent après la décision qui statue sur les comptes de 2027. CAVALENNE ne sera plus tenue de désigner un commissaire aux comptes que si elle n'a pas dépassé deux des seuils réduits pendant les deux exercices précédant l'expiration (2026 et 2027) [V D. 821-172 al. 2] : en 2026, elle les dépasse encore (2 900 000 € ; 34 salariés), l'ensemble restant au-dessus des seuils (10 500 000 € ; 57 salariés) ; l'obligation subsistera donc.

**Ce que cela change aux travaux (0,5 pt)**
- Le cabinet applique la **NEP trois exercices**, qui vise la société contrôlée par la tête d'un petit groupe : diligences **proportionnées** à la taille et à la complexité de la « petite entreprise », mais **assurance raisonnable** inchangée sur les comptes pris dans leur ensemble et mêmes opinions possibles [V A. 821-94, NEP trois exercices § 01, § 05, § 09, § 12, § 43].
- Il établit, à destination des **dirigeants** (Mme BRÉSOLLE), un **rapport identifiant les risques financiers, comptables et de gestion** auxquels CAVALENNE est exposée ; ce rapport ne porte pas sur l'ensemble du groupe, réservé au commissaire aux comptes de la tête de groupe [V L. 821-57 al. 1].
- Il est **dispensé** de certaines diligences et de certains rapports prévus par le droit des sociétés, énumérés par la loi [V L. 821-57 al. 2].

**Réponses tolérées**
- La mention qu'un même commissaire aux comptes aurait pu être désigné pour la holding et pour CAVALENNE [V L. 821-43 al. 3] : bonifiée dans la limite des points.
- Une réponse fondée sur les chiffres de 2025 plutôt que de 2024, si la règle est exacte : points complets.

**Erreurs fréquentes**
- Appliquer à CAVALENNE les seuils de droit commun et conclure qu'elle n'avait pas à désigner de commissaire aux comptes, ou éliminer les opérations internes pour calculer les cumuls (`JUR-A01`).
- Affirmer que le mandat de trois exercices allège l'assurance ou l'opinion (`JUR-A01`).
- Détailler la liste des diligences dispensées (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-43, D. 821-171, D. 821-172, D. 221-5, L. 227-9 | Petit groupe ; cumul ; seuils réduits ; exception ; fin de l'obligation ; désignation par les associés | [V] (relus le 22/12/2026) | F09 § 3.3, § 13, § 21, § 46 |
| C. com. L. 821-44, L. 821-46, L. 821-57 ; NEP trois exercices (A. 821-94) § 01, § 05, § 09, § 12 | Trois exercices ; rapport sur les risques ; dispenses ; diligences proportionnées | [V] | F09 § 3.5, § 13 ; F11 § 33 |

### 3.2 L'accès aux deux listes et la signature (2 pts)

**Liste des commissaires aux comptes (1 pt)**
- Conditions : nationalité, absence de condamnation pour des faits contraires à l'honneur ou à la probité, absence de radiation disciplinaire pour de tels faits, absence de faillite personnelle, d'interdiction ou de déchéance, **stage professionnel** jugé satisfaisant, et réussite au **certificat d'aptitude aux fonctions de commissaire aux comptes** ou **diplôme d'expertise comptable** [V L. 821-14]. Le DSCG ne suffit pas : M. DURVELLE remplit les conditions d'honorabilité, mais il lui manque le diplôme.
- **Par le diplôme d'expertise comptable** : il doit achever son stage d'expertise comptable (trois ans) et réussir les épreuves du diplôme ; le diplôme le dispense du certificat d'aptitude, et le stage du commissaire aux comptes est réputé accompli si les **deux tiers au moins** du stage d'expertise comptable l'ont été chez une personne inscrite sur la liste et habilitée à recevoir des stagiaires [V R. 821-47 al. 1]. Ici : 12 mois dans un cabinet sans commissariat aux comptes, 24 mois chez ARVÉMONT, habilité : 24 / 36 = **2/3** exactement. La condition est remplie **s'il accomplit chez ARVÉMONT les vingt-quatre mois** restants ; s'il partait plus tôt, il pourrait être autorisé à accomplir deux années de stage supplémentaires [V R. 821-47 al. 2].
- Une fois inscrit sur la liste tenue par la H2A [V L. 821-13 I], il sera soumis à la formation continue [V L. 821-24].

**Liste des commissaires aux comptes habilités à certifier les informations en matière de durabilité (0,5 pt)** : être inscrit sur la première liste, avoir accompli le stage **pendant au moins huit mois** auprès d'un commissaire aux comptes inscrit sur cette seconde liste ou d'un auditeur des informations en matière de durabilité, et avoir réussi une **épreuve** portant sur la certification de ces informations [V L. 821-18 I]. Le cabinet peut organiser huit de ses vingt-quatre mois auprès de Mme MARNEFFE, inscrite sur les deux listes.

**Signature (0,5 pt)** : dans une société de commissaires aux comptes, les rapports sont signés, au nom de la société, par les commissaires aux comptes personnes physiques **associés, actionnaires ou dirigeants** ; pour la certification des informations en matière de durabilité, par ceux qui sont inscrits sur la seconde liste [V L. 821-25 al. 1 ; L. 821-26]. Même inscrit, M. DURVELLE ne signera qu'en devenant associé, actionnaire ou dirigeant d'ARVÉMONT ; salarié, il participera aux missions sans signer.

**Réponses tolérées**
- La voie du certificat d'aptitude (stage de trois ans chez un commissaire aux comptes et épreuves du certificat, accessible à un titulaire d'un master ayant validé au moins quatre épreuves du DSCG [V R. 821-45, R. 821-46]) présentée comme une alternative : points complets si les conditions sont exactes.

**Erreurs fréquentes**
- Confondre l'inscription au tableau de l'ordre des experts-comptables et l'inscription sur la liste des commissaires aux comptes (`JUR-A01`).
- Développer les formalités d'inscription ou l'organisation des instances (`JUR-A05`).
- Admettre la signature d'un salarié inscrit (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-13, L. 821-14, L. 821-18, L. 821-24, L. 821-25, L. 821-26 ; R. 821-45 à R. 821-47 | Conditions d'inscription ; deux tiers du stage ; seconde liste ; signature | [V] (L. 821-14, L. 821-18, L. 821-25, R. 821-47 relus le 22/12/2026) ; durée du stage d'expertise comptable : [S] | F09 § 3.1, § 18, § 29, § 46 |

### 3.3 La remise sur la pension du cheval de Mme CHAMPEAUX (1,5 pt)

**Analyse (1 pt)**
- **Faveur** : il est interdit au commissaire aux comptes, à la société de commissaires aux comptes, aux membres de sa direction et aux personnes qui participent à la mission (dont Mme CHAMPEAUX, salariée et cheffe de mission) d'**accepter des faveurs** de l'entité certifiée au-delà d'un plafond fixé par arrêté [V code de déontologie art. 14 I ; L. 821-31 II]. La remise de 50 % (325 € par mois, 650 € déjà perçus, 3 900 € sur une année) dépasse ce plafond, par hypothèse : elle est interdite.
- **Lien professionnel** : la pension est une relation d'affaires avec l'entité certifiée. Au tarif de 650 € appliqué à tous les propriétaires, ce serait une opération courante conclue à des conditions habituelles de marché ; avec une remise réservée aux salariés et aux « cavaliers maison », elle ne l'est plus et devient un **lien professionnel** [V code de déontologie art. 34 I]. Pour un membre de l'équipe, ce lien est incompatible si un tiers objectif, raisonnable et informé conclurait que l'indépendance est compromise malgré les sauvegardes [V art. 34 III ; A. 821-55 § 11].
- **Risque** : Mme CHAMPEAUX a contrôlé en février les pensions, y compris la remise des « cavaliers maison », dont elle bénéficie elle-même ; elle a un intérêt personnel à ne pas la remettre en cause. Un tiers objectif douterait de son impartialité et de l'indépendance de la mission, appréciée en réalité et en apparence, à l'occasion comme en dehors de son exercice [V code de déontologie art. 4, art. 5 I-II]. Son argument (« je ne m'occupe pas de la gestion ») est inopérant.

**Mesures (0,5 pt)** : en tirer **sans délai** les conséquences [V code de déontologie art. 35, art. 5 III] :
- renoncer à la remise : tarif normal à compter de mars et régularisation des 650 € de janvier et de février ; ou fin de la pension ;
- faire revoir par un autre membre de l'équipe, sous la supervision de Mme MARNEFFE, les travaux de Mme CHAMPEAUX sur le chiffre d'affaires, en particulier les pensions et les remises ; si la pension se poursuit, même au tarif normal, ne plus lui confier ce cycle, voire la remplacer comme cheffe de mission si le tiers objectif continuait de douter ;
- documenter les faits, l'analyse et les mesures [V A. 821-55 § 41-43].

**Réponses tolérées**
- Une analyse conduite au seul titre de la faveur (art. 14), aboutissant aux mêmes mesures : 1,25 pt.

**Erreurs fréquentes**
- Admettre la remise au motif qu'elle est accordée à d'autres personnes (`JUR-A06`).
- Proposer de conserver la remise moyennant une simple mention au dossier (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 14, 34, 35 ; C. com. L. 821-31 II ; A. 821-55 § 11, § 41-43 | Faveur ; lien professionnel ; impartialité ; sauvegardes ; documentation | [V] (art. 5, 14, 34 et 35 relus le 22/12/2026) ; plafond : hypothèse de l'énoncé ; application : [S] | F10 § 13, § 15, § 38 |

### 3.4 Les déclarations de la direction (1,5 pt)

**Norme (0,25 pt)** : la NEP relative aux **déclarations de la direction** : utilisation des déclarations obtenues au cours de l'audit, déclarations écrites que le commissaire aux comptes estime nécessaires, conséquences d'un refus.

**Réponse à Mme BRÉSOLLE (0,75 pt)**
- Les déclarations sont des **éléments collectés** parmi d'autres (§ 1) ; le cabinet cherche à les **corroborer** (§ 4) : la lettre ne remplace pas ses travaux, elle les complète.
- Le cabinet n'a pas « tout vérifié » et ne « garantit » rien : il exprime une opinion avec une **assurance raisonnable**, élevée mais non absolue [V NEP principes § 08-09 ; L. 821-55]. Certains éléments ne peuvent être confirmés que par la direction : les **intentions** et la capacité qui sous-tendent les hypothèses des engagements de retraite, l'exhaustivité de l'information sur les opérations avec la holding, l'absence d'événement postérieur connu.
- La lettre est demandée au **représentant légal** (§ 6), Mme BRÉSOLLE, qui **arrête les comptes** et en est responsable : elle précise qu'elle l'établit à ce titre, la date et la signe (§ 9) ; elle est émise au plus près de la signature du rapport, le 24/03/2027, et jamais après (§ 10). Ce n'est pas une attestation à la place du cabinet, mais la confirmation de ses propres responsabilités.

**Refus maintenu (0,5 pt)** : le cabinet s'enquiert des raisons (§ 13) ; ici, une mauvaise compréhension de la mission, qu'un entretien peut lever. Maintenu, le refus prive le cabinet d'éléments nécessaires pour conclure sur plusieurs assertions (hypothèses des engagements de retraite, événements postérieurs, information sur les opérations avec la holding) et fait douter de la fiabilité des autres déclarations : **limitation**. Selon que les incidences peuvent ou non être circonscrites, réserve pour limitation ou, plus vraisemblablement ici, impossibilité de certifier [V NEP rapport § 11, § 14 ; S], après communication des motifs à la présidente [V NEP rapport § 06].

**Réponses tolérées**
- Une conclusion limitée à la « réserve pour limitation » si le caractère circonscrit est discuté : points complets.

**Erreurs fréquentes**
- Réciter la norme sans répondre à l'argument de la présidente (`JUR-A06`).
- Conclure à un refus de certifier, qui sanctionne un désaccord (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP déclarations (A. 821-79) § 1, 4, 6, 9, 10, 13 | Éléments collectés ; corroboration ; représentant légal ; date ; refus | [V] (texte relu le 22/12/2026) | F11 § 12.3, § 27, § 49 |
| NEP principes § 08-09 ; L. 821-55 ; NEP rapport § 06, § 11, § 14 | Assurance raisonnable ; absence de garantie ; limitation | [V] ; qualification : [S] | F11 § 1.1, § 8.1 |

### 3.5 Les sanctions professionnelles (1,5 pt)

**Qui et quelles sanctions (0,75 pt)**
- **Mme MARNEFFE** et le **cabinet** : le manquement aux règles d'indépendance (faveur acceptée par un membre de l'équipe et non traitée sans délai) est un **manquement aux conditions légales d'exercice**, faute disciplinaire [V L. 821-70 I 1°]. Sanctions : avertissement, blâme, interdiction d'exercer pour trois ans au plus, radiation, retrait de l'honorariat ; en outre, notamment, sanction pécuniaire (250 000 € au plus pour une personne physique ; pour la société, le plus élevé d'un million d'euros ou de la moyenne annuelle des honoraires de la mission) [V L. 821-71 I-II].
- **Mme CHAMPEAUX**, salariée qui participe à la mission, peut elle-même être sanctionnée pour manquement aux dispositions du code relatives aux **liens professionnels** [V L. 821-70 II 1°] : interdiction pour trois ans au plus d'exercer des fonctions de commissaire aux comptes, sanction pécuniaire de 50 000 € au plus [V L. 821-72 I].
- Les sanctions tiennent compte de la gravité, du degré d'implication et de la coopération [V L. 821-83] : une faveur de 650 €, régularisée dès sa découverte par le cabinet, appellerait sans doute une sanction légère [S].

**Comment (0,5 pt)** : le contrôle périodique porte notamment sur le respect des règles d'**indépendance** dans les missions sélectionnées [V R. 820-45 I] ; les faits relevés peuvent conduire la **H2A** à ouvrir une enquête et à arrêter des griefs ; la **commission des sanctions** de la H2A statue après une **audience publique** ; la décision, motivée, est **publiée sur le site internet de la H2A**, sous forme anonyme dans certains cas ; elle peut être contestée devant le Conseil d'État ; les faits de plus de six ans sans acte de poursuite ne peuvent plus être sanctionnés [V L. 821-73, L. 821-77, L. 821-79, L. 821-80, L. 821-84, L. 821-85].

**Ni civile ni pénale (0,25 pt)** : la responsabilité civile suppose une faute, un **préjudice** et un lien de causalité [V L. 821-37 ; S] : CAVALENNE, qui a accordé la remise et en sera remboursée, ne subit aucun préjudice, et l'opinion n'est pas affectée. Aucune infraction pénale : le seul délit envisageable, l'exercice de la profession malgré une incompatibilité légale, vise celui qui exerce la profession de commissaire aux comptes [V L. 821-8] ; Mme CHAMPEAUX, salariée non inscrite, ne l'exerce pas ; pour Mme MARNEFFE et le cabinet, le lien professionnel noué par un membre de l'équipe n'est incompatible que si un tiers objectif conclut à une indépendance compromise malgré les sauvegardes (code de déontologie art. 34 III), et le cabinet en tire les conséquences sans délai (art. 35, question 3.3) : il n'exerce pas en dépit d'une incompatibilité [S]. L'acceptation d'une faveur n'est pas en elle-même incriminée [S].

**Réponses tolérées**
- La responsabilité de Mme CHAMPEAUX non distinguée de celle du cabinet, si les sanctions de la H2A sont exactes : 1,25 pt.

**Erreurs fréquentes**
- Confondre sanctions professionnelles et dommages-intérêts (`JUR-A01`).
- Détailler la procédure au-delà de ses étapes principales (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-70, L. 821-71, L. 821-72, L. 821-73, L. 821-77, L. 821-79, L. 821-80, L. 821-83 à L. 821-85 ; R. 820-45 | Fautes ; sanctions ; personnes participant à la mission ; procédure ; publicité | [V] (relus le 22/12/2026) ; appréciation de la gravité : [S] | F09 § 7.2, § 19, § 31, § 46 |
| C. com. L. 821-37 | Responsabilité civile | [V] ; absence de préjudice : [S] | F09 § 7.1 |
| C. com. L. 821-8 ; code de déontologie art. 34 III, 35 | Exercice malgré une incompatibilité légale ; lien professionnel d'un membre de l'équipe | [V] (L. 821-8 relu le 22/12/2026) ; absence d'infraction : [S] | F09 § 7.3, § 46 ; F10 § 38 |

### 3.6 Audit et examen limité (2 pts)

**Audit des comptes et examen limité (1,25 pt)**

| | Audit d'une situation au 30/06/2027 | Examen limité |
|---|---|---|
| Objectif | Opinion sur la régularité, la sincérité et l'image fidèle de la situation prise dans son ensemble | Conclusion sur l'absence d'anomalies significatives relevées |
| Assurance | **Raisonnable** : élevée, non absolue (sondages, éléments plus souvent présomptifs que certains) | **Modérée** : moins élevée que celle de l'audit |
| Travaux | Procédures en réponse aux risques : tests de détail, confirmations, inventaire, séparation des périodes | Moins étendus : **essentiellement entretiens avec la direction et procédures analytiques**, rapprochement avec la comptabilité, lecture des procès-verbaux, déclarations écrites |
| Conclusion | Forme **positive** (« la situation est régulière et sincère et donne une image fidèle ») | Forme **négative** (« nous n'avons pas relevé d'anomalies significatives ») |

[V NEP principes § 08-09 ; NEP examen limité § 07-10, § 19, § 21-24 ; F11 § 1.1, § 24.2]. Ni l'un ni l'autre ne garantit l'absence de fraude ni la viabilité de l'entreprise [V L. 821-55 ; NEP principes § 09].

**Cadre de l'intervention et réponse à la banque (0,75 pt)**
- La certification des comptes annuels ne porte pas sur une situation au 30/06/2027 : l'audit ou l'examen demandé serait une **prestation** [V L. 821-2 IV ; A. 821-55 § 08, qui cite l'audit financier contractuel], fournie à **CAVALENNE**, sur **lettre de mission** précisant les engagements et les honoraires [V R. 821-195]. L'examen limité serait conduit par référence aux principes de la NEP examen limité, qui ne vise que les examens imposés par un texte [S].
- Avant d'accepter, le cabinet vérifie qu'il peut la fournir en restant indépendant [V A. 821-55 § 15] : CAVALENNE n'est pas une entité d'intérêt public et c'est elle qui établit la situation ; aucun risque d'autorévision n'apparaît [V L. 821-28 IV ; S].
- Le rapport est remis à CAVALENNE, qui peut le transmettre à la banque ; tenu au **secret professionnel**, le cabinet ne répond pas « directement » à la banque [V L. 821-35 al. 1]. Il ne lui dira pas si elle peut « prêter sans risque » : la décision de crédit et l'appréciation du projet de manège appartiennent à la banque ; ni l'audit ni l'examen ne portent sur l'avenir ou sur la solvabilité [S].

**Réponses tolérées**
- Une présentation sans tableau couvrant les quatre critères : points complets.

**Erreurs fréquentes**
- Présenter l'examen limité comme un audit allégé procurant la même assurance, ou l'une ou l'autre comme une garantie (`JUR-A01`).
- Accepter de répondre directement à la banque (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 08-09 ; NEP examen limité (A. 821-96) § 01, § 07-10, § 19, § 21-24 ; L. 821-55 | Assurance raisonnable ; assurance modérée ; procédures ; forme de la conclusion | [V] (NEP examen limité relue le 22/12/2026) ; application à une prestation : [S] | F11 § 1.1, § 24.2, § 42, § 49 |
| C. com. L. 821-2 IV, R. 821-195, L. 821-28 IV, L. 821-35 ; A. 821-55 § 08, § 15 | Prestation ; lettre de mission ; indépendance ; secret | [V] | F10 § 12 ; F11 § 1.2 |

### 3.7 Les investigations auprès de BRÉSOLLE Participations (1,5 pt)

**Moyens d'action (0,5 pt)** : à toute époque, le commissaire aux comptes opère toutes vérifications et se fait communiquer **sur place** toutes pièces utiles, notamment les contrats et documents comptables [V L. 821-60] ; ces investigations peuvent être faites auprès des **entités qui contrôlent** l'entité certifiée [V L. 821-61 al. 1]. BRÉSOLLE Participations, qui détient 100 % de CAVALENNE, la contrôle [V L. 233-3 I].

**Appréciation de la réponse (0,75 pt)**
- Le refus est **sans fondement** : le commissaire aux comptes de la holding certifie les comptes de la holding ; il ne collecte pas les éléments sur lesquels ARVÉMONT doit fonder sa propre opinion sur CAVALENNE. Les pièces demandées sont **utiles** : les frais de direction (120 000 €, 2,00 fois le seuil de signification) et le prêt (300 000 €, 5,00 fois le seuil) sont des charges et des dettes de CAVALENNE, et des opérations avec une partie liée dont l'annexe doit rendre compte ; CAVALENNE ne détient ni le calcul de la clé ni les pièces des frais répartis.
- **Rôle du commissaire aux comptes de la holding** : les commissaires aux comptes de la tête d'un petit groupe et ceux des sociétés qu'elle contrôle sont **libérés du secret professionnel** les uns à l'égard des autres [V L. 821-35 al. 4] : ARVÉMONT peut s'entretenir avec lui et prendre connaissance de ses travaux sur la clé et sur le prêt. Ces échanges complètent les investigations du cabinet, ils ne les remplacent pas.
- Mme BRÉSOLLE, qui préside aussi CAVALENNE, en est la dirigeante : faire obstacle aux vérifications ou refuser la communication des pièces utiles peut constituer un délit [V L. 821-6 3°], dont la qualification n'est pas à développer.

**Refus maintenu (0,25 pt)** : procédures alternatives (copie de la convention, factures, relevés bancaires du versement du prêt, recalcul des intérêts : 300 000 × 4 % × 9/12 = 9 000 €) ; si elles ne suffisaient pas à justifier les frais de direction, **limitation** circonscrite à ces frais et à l'information de l'annexe : certification avec **réserve pour limitation**, motifs communiqués au préalable à la présidente [V NEP rapport § 06, § 11]. L'accès obtenu le 15/02/2027 lève la limitation.

**Réponses tolérées**
- L'échange avec le commissaire aux comptes de la holding présenté sans la levée du secret, mais par l'intermédiaire de la direction : 1,25 pt.

**Erreurs fréquentes**
- Admettre que la holding, distincte de l'entité certifiée, peut refuser toute communication (`JUR-A01`).
- Se contenter des travaux de l'autre commissaire aux comptes (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61 al. 1, L. 821-35 al. 4, L. 821-6 3°, L. 233-3 | Investigations auprès de l'entité contrôlante ; levée du secret dans un petit groupe ; obstacle | [V] (L. 821-35, L. 821-60 et L. 821-61 relus le 22/12/2026) ; application : [S] | F09 § 5, § 21, § 46 ; F10 § 7 ; F11 § 2 |
| NEP rapport § 06, § 11 | Communication des motifs ; réserve pour limitation | [V] | F11 § 8.1 |

### 3.8 Le chiffre d'affaires : risques et assertions (2 pts)

**Risques d'anomalies significatives et assertions (1,25 pt ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Forfaits annuels de la saison 2026-2027 entièrement pris en produits en 2026 (720 000 €, dont six mois de cours en 2027) | Nouveau logiciel qui comptabilise les forfaits à l'encaissement | Séparation des exercices, mesure du chiffre d'affaires ; exhaustivité des produits constatés d'avance (passif) |
| Inscriptions perdues, doublées ou fictives lors du changement de logiciel | Logiciel changé le 01/03/2026 ; aucun rapprochement des inscriptions, des encaissements et des présences | Réalité, exhaustivité |
| Pensions non facturées ou mal facturées | Tableur non rapproché du registre des entrées et sorties ni des contrats | Exhaustivité, mesure |
| Remises non autorisées | Remises « cavaliers maison » sur décision orale du directeur | Mesure ; réalité des remises |
| Journées, concours et partenariats rattachés au mauvais exercice | Factures établies après l'événement ; partenariats annuels | Séparation des exercices, exhaustivité |
| Ventes de chevaux enregistrées avant la livraison | Contrats signés par le directeur, factures à la livraison | Réalité, séparation des exercices |

**Risque inhérent et risque lié au contrôle (0,75 pt)**
- **Risque inhérent élevé** sur les forfaits : montant encaissé d'avance important (720 000 €, 12,00 fois le seuil), activité saisonnière à cheval sur deux exercices, changement de logiciel en cours d'année ; **moyen** sur les autres prestations, nombreuses et de faible montant unitaire [V NEP principes § 10-13 ; S].
- **Risque lié au contrôle élevé** : aucun rapprochement entre le logiciel, la banque et les présences ; pensions facturées depuis un tableur non rapproché ; remises orales ; la séparation des tâches est faible dans une petite équipe administrative. Le cabinet ne s'appuie pas sur ces procédures.
- Le risque d'anomalies significatives étant élevé, le risque de non-détection doit être faible : procédures de substance étendues (question 3.9).

**Réponses tolérées**
- D'autres risques tirés des annexes, correctement reliés à des assertions.

**Erreurs fréquentes**
- Confondre réalité et exhaustivité, ou ne pas relier la séparation des exercices aux forfaits (`JUR-A01`).
- Énumérer des assertions sans lien avec le cas (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP éléments probants § 9 | Composantes du risque ; assertions | [V] ; application : [S] | F11 § 4.1, § 4.3 |

### 3.9 Procédures, forfaits annuels et pensions (2,5 pts)

**Procédures (0,75 pt : 0,25 pt par procédure reliée à son assertion, dans la limite de 0,75 pt)**
- **Rapprochement** des forfaits du logiciel d'inscription avec les encaissements bancaires de septembre et avec les listes de présence aux cours — *réalité, exhaustivité*.
- **Recalcul** de la part des forfaits acquise en 2026 et des produits constatés d'avance — *séparation des exercices, mesure*.
- **Procédure analytique de substance** sur les pensions, à partir du registre des entrées et sorties et du tarif — *exhaustivité, mesure*.
- **Inspection** des contrats de pension et des autorisations de remise — *mesure, réalité*.
- **Contrôle de la séparation des exercices** sur les journées, concours et partenariats de fin d'année (devis, factures, dates des événements) — *séparation des exercices*.
- **Inspection** des contrats de vente de chevaux et des bons de livraison — *réalité, séparation des exercices*.

**Forfaits annuels (0,75 pt)** : produits de 2026 = 720 000 × 4/10 = **288 000 €** ; produits constatés d'avance omis = 720 000 × 6/10 = **432 000 €** [V PCG art. 1214-48].

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 706 | Prestations de services | 432 000 | |
| | 487 | Produits constatés d'avance | | 432 000 |

Libellé : forfaits annuels de la saison 2026-2027 encaissés en septembre 2026, part des cours de janvier à juin 2027 (écriture X1, équilibrée à 432 000 €).

Appréciation : 432 000 € = **7,20 fois** le seuil de signification : anomalie **significative**, désormais corrigée ; le chiffre d'affaires passe de 3 600 000 € à **3 168 000 €** et le résultat de 520 000 € à **88 000 €** (– 83,1 %), avant incidence fiscale ; le cabinet revoit le caractère approprié du seuil de signification au vu du résultat corrigé [S]. Sa cause (paramétrage du logiciel) est générale : le cabinet vérifie qu'aucun autre encaissement d'avance (cartes de leçons, stages, partenariats) n'est traité de la même manière.

**Procédure analytique sur les pensions (1 pt)**

| Étape | Calcul | Résultat |
|---|---|---:|
| Boxes occupés en moyenne | 48 × 92 % | 44,16 |
| Attente initiale | 44,16 × 650 × 12 | 344 448 |
| Écart | 330 000 – 344 448 | – 14 448 (– 4,2 %) |
| Rapport à l'écart acceptable | 14 448 / 10 000 | 1,44 |
| Attente révisée : tarif normal | (44,16 – 4) × 650 × 12 | 313 248 |
| Attente révisée : cavaliers maison | 4 × 325 × 12 | 15 600 |
| Attente révisée | 313 248 + 15 600 | 328 848 |
| Écart révisé | 330 000 – 328 848 | + 1 152 (+ 0,4 %) |
| Rapport à l'écart acceptable | 1 152 / 10 000 | 0,12 |

L'écart initial, inférieur au seuil de signification mais supérieur à l'écart acceptable et dans le sens d'un chiffre d'affaires **inférieur** à l'attente (près de deux boxes non facturés pendant un an), ne corrobore pas les pensions : le cabinet doit l'élucider [V NEP procédures analytiques § 05, § 09]. Les investigations l'expliquent par la remise de 50 % de quatre boxes ; l'écart révisé est **acceptable** : les pensions sont corroborées pour l'exhaustivité et la mesure. Reste à vérifier que la remise est autorisée et appliquée à des bénéficiaires prévus ; ce contrôle doit être revu par un autre membre de l'équipe que Mme CHAMPEAUX (question 3.3).

**Réponses tolérées**
- Une attente révisée calculée par différence (344 448 – 4 × 325 × 12 = 328 848) : points complets.
- Les produits constatés d'avance calculés en considérant que les cours de septembre ne sont pas complets, si l'hypothèse est écrite et contraire à aucune donnée : 0,25 pt de moins au plus.

**Erreurs fréquentes**
- Écriture sans libellé ou non équilibrée, ou correction portée au compte de résultat de 2027 (`JUR-F03`, `JUR-F04`).
- Conclure qu'un écart inférieur au seuil de signification n'appelle aucune investigation (`JUR-A06`).
- Négliger les données du registre (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 10 ; NEP procédures analytiques (A. 821-77) § 03-05, § 09 | Techniques ; attente ; écart acceptable ; élucidation | [V] ; application : [S] | F11 § 6.2, § 18.1, § 26.1 |
| PCG art. 1214-48 ; liste des comptes du PCG 2026 | Produits constatés d'avance ; comptes 706 et 487 | [V] | F11 § 18.2, § 39 |

### 3.10 L'opinion (1,5 pt)

**Opinion (1 pt)**
- La seule anomalie significative (432 000 €) est **corrigée** ; l'écart sur les pensions est expliqué ; la holding a donné accès à ses documents (question 3.7) et la présidente a signé la lettre d'affirmation (question 3.4) : aucune limitation ne subsiste. **Certification sans réserve** [V NEP rapport § 08].
- **Observation** : le passage au provisionnement des engagements de retraite est un **changement de méthode**, l'adoption de la méthode de référence, qui n'a pas à être justifié [V PCG art. 121-5, art. 324-1]. Son effet à l'ouverture (186 000 €, 3,10 fois le seuil) est imputé sur le report à nouveau et décrit dans l'annexe [V PCG art. 122-3 ; L. 123-17]. Correctement traduit et décrit, il impose au commissaire aux comptes de formuler une **observation** attirant l'attention sur la note de l'annexe [V NEP changements comptables § 07]. Placée dans une partie distincte, avant la justification des appréciations, elle **ne modifie pas l'opinion** ; ses motifs sont communiqués au préalable [V NEP rapport § 07].

**Si la présidente avait refusé de corriger les forfaits (0,5 pt)** : anomalie significative non corrigée (7,20 fois le seuil), **circonscrite** à un poste identifié et chiffré (chiffre d'affaires et résultat surévalués, produits constatés d'avance omis de 432 000 €) : **certification avec réserve pour désaccord**, motivée et chiffrée dans le fondement de l'opinion [V NEP rapport § 09-10]. L'observation sur le changement de méthode subsisterait.

**Réponses tolérées**
- Un refus de certifier, si le candidat soutient que la réserve serait insuffisante au regard de la baisse du résultat (– 83,1 %) : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Formuler une réserve sur le changement de méthode, ou omettre l'observation (`JUR-A02`).
- Présenter l'observation comme une limitation de l'opinion (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06-10 ; NEP changements comptables (A. 821-86) § 05-07 ; L. 123-17 ; PCG art. 121-5, 122-3, 324-1 | Opinions ; observation obligatoire ; méthode de référence ; effet à l'ouverture | [V] ; qualification : [S] | F11 § 8.1, § 12.2, § 34 |

---

### Partie B – Durabilité (12 points)

### 3.11 La norme volontaire et le plafond de la chaîne de valeur (2,5 pts)

**Place de la norme volontaire (1 pt)**
- Les **ESRS**, préparées par l'EFRAG et adoptées par la Commission, s'appliquent aux entreprises tenues de publier des informations en matière de durabilité, comme le groupe d'assurance [S, F12 § 1].
- La **norme volontaire**, adoptée par la Commission par le règlement délégué (UE) 2026/1560 sur la base des travaux de l'EFRAG, s'adresse aux entreprises **non soumises** d'au plus 1 000 salariés ; elle traite les mêmes questions de façon proportionnée, en deux modules (module de base, module complet), n'impose aucune publication et n'exige aucune assurance [V règl. 2026/1560 art. 2, considérant 5 ; norme volontaire § 1-7]. CAVALENNE, non soumise, l'applique volontairement (module de base).
- Elle sert aussi de **plafond de la chaîne de valeur** : une entreprise soumise ne peut exiger d'une entreprise de sa chaîne de valeur d'au plus 1 000 salariés (« entreprise protégée ») que les informations de l'annexe II du règlement, pour les exercices commençant à compter du 01/01/2027 [V règl. 2026/1560 art. 1, 3, 4, annexe II ; ESRS 1 (2026) § 66 ; dir. 2013/34 art. 19 bis § 3, rédaction de la directive (UE) 2026/470].

**Classement des demandes (1 pt)** : le groupe d'assurance interroge CAVALENNE (34 salariés, fournisseur de journées d'entreprise) pour son état de l'exercice 2027 : le plafond s'applique.

| Demandes | Classement | Motif |
|---|---|---|
| 1 à 4 (énergie, émissions estimées, prélèvements d'eau, déchets) | Dans le plafond | Points de données de l'annexe II pour les entreprises de plus de 10 salariés |
| 5 à 7 (salariés par contrat et par sexe, accidents comptabilisables, heures de formation) | Dans le plafond | Idem |
| 8 (inventaire de la biodiversité et plan d'action) | Au-delà | La norme ne demande que la mention des sites situés dans ou près d'une zone sensible, et pas dans l'annexe II |
| 9 (émissions des déplacements des clients, trajet par trajet) | Au-delà | Seule une estimation des émissions brutes est couverte |
| 10 (plan de transition et cibles chiffrées) | Au-delà | Hors de l'annexe II |
| 11 (audits sociaux des fournisseurs) | Au-delà | Hors de l'annexe II |

**Portée de la clause (0,5 pt)** : l'entreprise protégée peut **refuser** de communiquer les informations au-delà du plafond ; une disposition contractuelle qui exige davantage **n'est pas contraignante** sur ce point, sans affecter le reste du contrat ; le groupe d'assurance doit l'informer des demandes qui dépassent la norme et de son droit de refus [V dir. 2013/34 art. 19 bis § 3, rédaction 2026/470]. CAVALENNE peut fournir les demandes 1 à 7 (son rapport en couvre une partie) et choisir de partager volontairement le reste ; la menace de résiliation fondée sur un refus de répondre aux demandes 8 à 11 ne peut s'appuyer sur la clause.

**Réponses tolérées**
- La demande 4 classée dans le plafond sans distinguer déchets dangereux et non dangereux : points complets.

**Erreurs fréquentes**
- Présenter la norme volontaire comme obligatoire pour CAVALENNE ou le plafond comme déjà applicable aux exercices 2026 (`JUR-A01`).
- Développer le contenu des exigences thématiques (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. délégué 2026/1560 art. 1-4, considérants 4-5, annexe I § 1-7, § 35-39, annexe II ; ESRS 1 (2026) § 66 | Norme volontaire ; modules ; plafond ; points de données couverts | [V] (annexe II relue le 22/12/2026) | F12 § 4, § 29, § 31, § 45 |
| Dir. 2013/34 art. 19 bis § 3 (rédaction 2026/470) | Entreprise protégée ; droit de refus ; clause non contraignante | [V] | F12 § 31 |

### 3.12 Estimations et incertitudes de mesure ; périmètre (2,5 pts)

**Exigences (0,75 pt)**
- La norme volontaire demande des informations **pertinentes, fidèles, comparables, compréhensibles et vérifiables** [V norme volontaire § 11] ; elle ne comporte pas de règle générale sur les estimations, que l'on éclaire par les ESRS [S, F12 § 42].
- L'entreprise publie les **principales incertitudes**, notamment liées aux estimations, et les **principales hypothèses et limites** des estimations ; des estimations raisonnables, dont les hypothèses sont expliquées, ne privent pas les informations de leur utilité, même avec une incertitude de mesure élevée [V ESRS 1 (2026) § 88, AR 42-43].
- Une information peut être exacte sans être parfaitement précise, à condition que les estimations soient **clairement signalées** comme telles, avec leurs limites et l'incertitude qui les entoure ; l'entreprise facilite la vérification en indiquant ses **sources et méthodes de calcul** [V ESRS 1 (2026) appendice B, QC9, QC14].

**Application (1 pt)**
- **Fumier** (600 t, 96,8 % des déchets) : il est entièrement **estimé** (75 chevaux × 8 t), alors que le projet le présente comme une mesure. CAVALENNE doit le signaler, indiquer la méthode (nombre moyen de chevaux tiré du registre, coefficient retenu et sa source), les hypothèses (stock de la fumière constant) et les limites (coefficient moyen, litière variable) ; les bons d'enlèvement (588 t, bennes non pesées) peuvent être cités comme recoupement.
- **Eau du forage** : la note « relevés des compteurs » est **inexacte** : 3 000 m³, soit 20,5 % des prélèvements et 35,7 % de l'eau du forage, sont estimés. CAVALENNE doit indiquer la panne (juin à août 2026), la méthode (relevés de l'été 2025) et sa **limite** principale : la base de 2025 ne comprend pas l'arrosage de la nouvelle carrière, ce qui conduit probablement à **sous-estimer** l'été 2026, dans une mesure inconnue. Sans ces précisions, l'information n'est ni fidèle ni vérifiable.

**Activités propres et chaîne de valeur pour le fumier (0,75 pt)** : le rapport est établi sur **base individuelle** [V norme volontaire § 27] ; par analogie avec les ESRS [V ESRS 1 (2026) § 60-65 ; S] :
- **activités propres** : tout le fumier produit sur le site de CAVALENNE, y compris celui des chevaux des propriétaires en pension, dont elle assure le soin et la litière (les chevaux venus en concours, absents de l'estimation, devraient aussi y entrer ; leur effet est faible, les concours étant ponctuels), et son stockage sur la fumière ;
- **chaîne de valeur aval** : l'épandage par l'exploitant agricole ; CAVALENNE en rend compte par la destination du fumier (part redirigée vers le recyclage ou le réemploi), mais les effets de l'épandage sur les cultures et les sols se produisent dans les activités de l'exploitant ;
- **chaîne de valeur amont** : les fournisseurs de paille de litière, y compris la société fourragère, filiale de la même holding, qui n'entre pas dans un rapport individuel.

**Réponses tolérées**
- Une réponse fondée sur la version de 2023 des ESRS (sources d'estimation et incertitude de mesure) : points complets.

**Erreurs fréquentes**
- Proposer de construire un autre indicateur ou de mesurer différemment, au lieu de dire ce que l'information publiée doit indiquer (`JUR-A05`).
- Exclure le fumier des chevaux de propriétaires au motif qu'ils n'appartiennent pas à CAVALENNE (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Norme volontaire § 11, § 27, § 36, § 39 ; ESRS 1 (2026) § 60-65, § 88, AR 42-43, appendice B QC9, QC14 | Caractéristiques ; estimations ; incertitudes ; base individuelle ; activités propres et chaîne de valeur | [V] ; application par analogie : [S] | F12 § 7, § 14, § 24, § 42, § 45 |

### 3.13 La vérification volontaire et la certification légale (2,5 pts)

**Objectif et assurance (1 pt)**
- La vérification est une **prestation** [V L. 821-2 IV], définie par la lettre de mission du 06/10/2026 [V R. 821-195] : le cabinet conclut sur la **conformité** des informations sur l'eau et les déchets à la norme volontaire et à la note de méthode de CAVALENNE ; les autres informations ne sont pas vérifiées.
- Appliquées par analogie, les lignes directrices de la H2A ne laissent ici qu'un axe pertinent, celui des **informations** : la norme volontaire ne prévoit pas d'analyse de double matérialité, CAVALENNE ne publie rien au titre de la taxonomie et aucune règle de balisage ne s'applique [V LD 2026 § 2 ; S, F13 § 11].
- **Assurance limitée** : vérifications moins étendues que dans un audit, en nature, en étendue et en durée ; conclusion sous une **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… ») [V LD 2026, « Niveau d'assurance »]. La norme volontaire n'exige aucune assurance [V règl. 2026/1560 considérant 5].

**Distinction avec la certification légale (0,75 pt)** : la certification imposée par la loi vise les entités **tenues de publier**, ce que n'est pas CAVALENNE : le cabinet ne peut pas « certifier de la même manière ».

| | Certification légale (groupe d'assurance) | Vérification de CAVALENNE |
|---|---|---|
| Fondement | La loi | La lettre de mission, à la demande d'un client |
| Désignation, durée | Organe compétent, six exercices, relèvement judiciaire | Lettre de mission, résiliable avec préavis de deux mois |
| Professionnel | Commissaire aux comptes inscrit sur la seconde liste ou organisme tiers indépendant | Libre choix (le cabinet a confié la mission à une associée inscrite) |
| Étendue | Processus, informations, taxonomie, balisage à terme | Trois informations choisies |
| Rapport | Rapport de certification destiné à l'organe appelé à statuer sur les comptes | Rapport adressé à la présidente, transmissible au client |

[V L. 232-6-3 III ; L. 821-40 ; L. 821-44 ; L. 821-54 II ; LD 2026 § 2, § 17 ; F13 § 1, § 2]. Le rapport ne présente pas la vérification comme une certification [S].

**Compatibilité avec le mandat (0,75 pt)**
- Le commissaire aux comptes peut fournir des prestations à l'entité dont il certifie les comptes, si elles ne compromettent pas son indépendance : avant d'accepter, il vérifie qu'il peut les réaliser de façon indépendante et poursuivre sa mission de certification [V A. 821-55 § 15 ; L. 821-28 IV].
- Il **n'établit pas** les informations qu'il vérifie (pas d'autorévision) ; ses honoraires (4 800 €) sont fixés selon les diligences et ne dépendent pas de la conclusion [V code de déontologie art. 12-13] ; le code de déontologie s'applique à la prestation [V code de déontologie art. 1er II 1°] et sa responsabilité civile la couvre [V L. 821-37].
- Les deux interventions restent distinctes (lettres de mission, dossiers, rapports) ; l'équipe utilise la connaissance acquise dans l'audit et vérifie la cohérence avec les comptes [V LD 2026 § 3.2, § 11 ; S]. Tenu au secret, le cabinet ne communique pas directement avec le groupe d'assurance [V L. 821-35 al. 1].

**Réponses tolérées**
- La distinction présentée sans tableau, si le fondement, la désignation, l'étendue et le rapport sont couverts : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une garantie ou comme une assurance raisonnable (`JUR-A01`).
- Accepter de « certifier » le rapport comme une mission légale (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195, L. 232-6-3 III, L. 821-28 IV, L. 821-35, L. 821-37, L. 821-40, L. 821-44, L. 821-54 II ; code de déontologie art. 1er, 12, 13 ; A. 821-55 § 15 | Prestation ; certification légale ; indépendance ; honoraires ; responsabilité | [V] ; application : [S] | F09 § 4, § 32 ; F10 § 12 ; F13 § 1, § 2, § 11, § 16 |
| LD 2026 § 2, § 3.2, § 11, § 17, « Niveau d'assurance » ; règl. 2026/1560 considérant 5 | Axes ; assurance limitée ; cohérence avec les comptes | [V], appliquées par analogie | F13 § 2, § 4, § 10 |

### 3.14 Procédures sur les déchets et l'eau ; recalculs (2,5 pts)

**Procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Lecture de la note de méthode** et entretien avec M. QUENTAREL — *comprendre la définition, les sources et les estimations retenues*.
- **Recalcul du fumier** (chevaux × coefficient) et **rapprochement** du nombre moyen de chevaux avec le registre des entrées et sorties — *exactitude de l'estimation*.
- **Rapprochement** avec les bons d'enlèvement de l'exploitant agricole et la convention d'épandage — *corroboration par une source externe ; destination du fumier*.
- **Rapprochement** des autres déchets avec les tickets de pesée et les factures du prestataire ; vérification de l'absence de déchets dangereux (reprise des emballages par le vétérinaire) — *exhaustivité, exactitude*.
- **Rapprochement** de l'eau du réseau avec les factures du distributeur et ses relevés — *exactitude, exhaustivité*.
- **Contrôle des relevés** du compteur du forage et de la date de remplacement ; **procédure analytique** comparant les mois mesurés de 2026 et de 2025 — *exactitude ; caractère raisonnable de l'estimation*.
- **Examen de l'estimation** de l'été 2026 (base, hypothèses, autres sources possibles) ; **déclarations écrites** de la direction — *vérifiabilité, corroboration*.

**Recalculs (0,75 pt)**

| Information | Calcul | Résultat |
|---|---|---:|
| Fumier estimé | 75 × 8 | 600 t |
| Fumier enlevé (bons) | 147 × 4 | 588 t |
| Écart | 600 – 588 = 12 t, soit 12 / 600 | 2,0 % (seuil : 5 %, 30 t) |
| Part des déchets redirigés | 600 / (600 + 20) | 96,8 % |
| Mois mesurés du forage : 2026 / 2025 | 5 400 / 4 500 – 1 | + 20,0 % |
| Part estimée des prélèvements d'eau | 3 000 / 14 600 | 20,5 % |
| Seuil retenu par le cabinet | 14 600 × 5 % | 730 m³ |
| Rapport de la part estimée au seuil | 3 000 / 730 | 4,11 |

**Conclusions par information (0,5 pt)**
- **Poids des déchets** et **part redirigée** : l'estimation du fumier est exacte selon la méthode et corroborée par les bons (écart de 2,0 %, sous le seuil de 5 %) ; avec le complément de la note de méthode, ces informations n'appellent pas de remarque.
- **Prélèvements d'eau** : le réseau (6 200 m³) et les neuf mois mesurés du forage (5 400 m³) sont vérifiés ; l'estimation de l'été (3 000 m³) ne l'est pas : la base de 2025 ne comprend pas l'arrosage de la carrière, les mois mesurés montrent une hausse de 20,0 %, et aucune source ne permet d'en évaluer le montant. Le cabinet ne peut obtenir d'éléments suffisants et appropriés sur 20,5 % de l'information, soit 4,11 fois son seuil : **limitation** [V LD 2026 § 12 ; S].

**Réponses tolérées**
- Une part des déchets calculée en tonnes et en pourcentage avec un arrondi différent, si la méthode est juste : points complets.

**Erreurs fréquentes**
- Recalculer l'eau de l'été par une autre méthode et la présenter comme le bon chiffre : le vérificateur ne construit pas l'information (`JUR-A05`).
- Négliger la carrière arrosée depuis mai 2026 (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 8, § 11, § 12 | Informations vérifiées ; techniques ; éléments suffisants et appropriés | [V], appliquées par analogie ; application : [S] | F13 § 3, § 14, § 25 |
| Norme volontaire § 36, § 39 | Prélèvements d'eau ; poids des déchets ; part redirigée | [V] | F12 § 45 |

### 3.15 La conclusion sur les informations vérifiées (2 pts)

**Conclusion (1 pt)** : la limitation porte sur **une seule information** (les prélèvements d'eau), **une seule source** (le forage) et **trois mois** ; sa part est identifiée (3 000 m³ sur 14 600, 20,5 %) et les deux informations sur les déchets n'en sont pas affectées : ses incidences sont **clairement circonscrites** et une réserve suffit à éclairer l'utilisateur. **Avis de conformité assorti d'une réserve motivée** sur l'axe des informations, le rapport exposant que l'eau prélevée au forage de juin à août 2026, estimée à 3 000 m³ d'après l'été 2025, n'a pu être vérifiée faute de relevé et de toute autre source [V LD 2026 § 17 ; F13 § 4.2, § 4.3, § 10]. Le cabinet peut signaler parmi les éléments ayant fait l'objet d'une attention particulière l'estimation du fumier, désormais décrite [V LD 2026 § 17 ; S].

**Pourquoi pas les autres conclusions (0,5 pt)**
- **Avis de conformité**, avec ou sans observation : une limitation importante subsiste (4,11 fois le seuil) ; une observation renvoie à une information de l'entité et ne peut suppléer des vérifications impossibles, même si la note de méthode décrit désormais l'estimation [V LD 2026 § 17 ; F13 § 4.4].
- **Avis de non-conformité** : il suppose des erreurs non corrigées dont les incidences ne sont pas circonscrites ; aucune erreur n'est établie.
- **Impossibilité d'émettre un avis** : elle suppose une limitation dont les incidences ne peuvent être circonscrites ; ce n'est pas le cas.

**Comparaison avec l'opinion sur les comptes (0,5 pt)** : sur les comptes, aucune limitation ne subsiste et l'anomalie est corrigée : certification **sans réserve**, assortie d'une **observation** qui ne modifie pas l'opinion (question 3.10) ; sur l'eau, la limitation demeure : la **réserve** modifie la conclusion. Les deux décisions suivent la même grille (désaccord ou limitation, importance, caractère circonscrit), avec des assurances différentes (raisonnable, limitée) et des rapports distincts ; l'eau du forage n'a pas de contrepartie dans les comptes, de sorte que la limitation ne s'étend pas à eux.

**Réponses tolérées**
- Un avis de conformité assorti d'une réserve motivée fondée sur une erreur (estimation qui ignore l'arrosage de la carrière), si le candidat montre que le montant ne peut être chiffré : 0,75 pt sur 1 pour la conclusion.
- Un avis de conformité assorti d'une observation sur l'estimation de l'eau, si le candidat soutient que l'estimation est raisonnable et décrite : 0,5 pt sur 1 pour la conclusion, si la limite de la base de 2025 est discutée.

**Erreurs fréquentes**
- Formuler un avis de non-conformité pour une limitation (`JUR-A02`).
- Étendre la réserve aux déchets ou à l'ensemble du rapport (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 12, § 17 | Avis ; réserve motivée ; observation ; éléments d'attention particulière | [V], appliquées par analogie ; qualification : [S] | F13 § 4.2-4.4, § 10, § 18, § 25 |
| NEP rapport § 07-08 ; NEP changements comptables § 07 | Certification sans réserve ; observation | [V] | F11 § 8.1, § 12.2, § 34 |
