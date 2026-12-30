# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 51

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 30/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.13 | `exercices/ex148_consolidation_ifrs_option_controle_fait_location_cout_amorti_conversion_sek_acquisition_avantageuse` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.11 | `exercices/ex149_fusion_controle_commun_valeur_comptable_detention_15_mali_terrain_soulte_plafond_reconstitution` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex150_audit_immobilisations_seml_biognv_expert_limitation_durabilite_pratiques_paiement` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Définitions de l'actif et du passif ; compétences des techniciens ; pertes futures | `2.1.a` Cadre conceptuel de l'IASB | 2,5 |
| 1.2 Obligation, option pour les IFRS et retour au règlement ANC ; exemption de TANKÉLIA | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Contrôle de fait de NÉTRALIS ; influence notable sur CAPTÉLIO ; périmètre | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Location de l'entrepôt selon les deux référentiels : EBE, endettement, ratio | `2.1.d` Conséquences du référentiel sur l'information financière | 2,5 |
| 1.5 Entrée de NÉTRALIS en cours d'exercice : comptes, résultat, étapes | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 Amortissements dérogatoires de TANKÉLIA et cession | `2.2.b` Retraitements préparatoires (écritures fiscales) | 2 |
| 1.7 Location de l'entrepôt de TANKÉLIA | `2.2.c` Retraitements communs (locations) | 3,5 |
| 1.8 Emprunt d'ORVÉLANDE au coût amorti | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 3,5 |
| 1.9 Monnaie fonctionnelle et conversion de STRÖMVIK | `2.2.e` Conversion des comptes | 4 |
| 1.10 Robot vendu par la mère ; autres opérations internes | `2.2.f` Comptes réciproques et résultats internes | 3,5 |
| 1.11 a Actif net identifiable de NÉTRALIS ; acquisition à des conditions avantageuses | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.11 b Écarts d'évaluation, élimination des titres, profit, relation clientèle | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.12 a Partage de TANKÉLIA, de STRÖMVIK et de NÉTRALIS | `2.2.h` Partage des capitaux propres | 3 |
| 1.12 b Mise en équivalence de CAPTÉLIO | `2.2.h` Partage des capitaux propres | 1 |
| 1.12 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.13 a Capitaux propres et passifs de l'état de la situation financière | `2.3.a` Documents de synthèse consolidés | 3 |
| 1.13 b Classement et différences avec le bilan consolidé du règlement ANC | `2.3.a` Documents de synthèse consolidés | 1,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `DU` / `AMO_DU` = droit d'utilisation / amortissements du droit d'utilisation ; `DL` = dette locative ; `PROFIT_ACQ` = profit sur acquisition à des conditions avantageuses ; `ECV` = écart de conversion du bilan converti, avant partage ; `ECV_G` = écart de conversion, part du groupe ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.TANKELIA` ; `261.ORVELANDE` : titres détenus par ORVÉLANDE).

---

### 1.1 Définitions de l'actif et du passif ; les deux propositions (2,5 pts)

**Définitions et critères (1 pt).**
- **Actif** : ressource économique **actuelle**, **contrôlée** par l'entité **du fait d'événements passés** ; une ressource économique est un **droit** qui a le potentiel de produire des avantages économiques ; il n'est pas nécessaire que ces avantages soient certains, ni même probables [V cadre de 2018, résumé officiel, p. 8 ; F03 § 29.1] (0,25 pt).
- **Passif** : obligation **actuelle** de l'entité de **transférer une ressource économique** du fait d'événements passés ; une obligation est un devoir ou une responsabilité que l'entité **n'a pas la capacité pratique d'éviter** [V cadre conceptuel, cité par IFRS 3 § 21B ; résumé officiel, p. 8 ; F03 § 27.3] (0,25 pt).
- **Comptabilisation** : un élément qui répond à la définition n'est comptabilisé que si sa comptabilisation fournit une information **pertinente** et une **représentation fidèle** ; l'incertitude d'existence, une faible probabilité d'avantages et l'incertitude d'évaluation peuvent l'empêcher ; la contrainte du coût s'applique aussi [V résumé officiel, p. 10 ; F03 § 40] (0,5 pt).

**« Valeur des compétences » des techniciens (0,75 pt).** Les compétences acquises par la formation appartiennent aux salariés, qui peuvent quitter l'entreprise : ORVÉLANDE ne détient aucun **droit** qui lui permette d'en obtenir les avantages et d'en interdire l'accès à d'autres ; elle ne les **contrôle** pas. Ce n'est pas un actif. Les normes en tirent la même conséquence : une entité a, en règle générale, un contrôle insuffisant des avantages attendus d'une équipe qualifiée et d'un effort de formation, et les dépenses de formation sont des charges [V IAS 38 § 15, § 69 b) ; F03 § 40]. L'estimation de 400 000 € par l'investisseur serait, de plus, très incertaine : son inscription ne donnerait pas une représentation fidèle. Les 150 000 € restent en charges.

**Provision pour les pertes du nouveau robot (0,75 pt).** Les pertes de 2027 et 2028 résulteront de l'activité future (fabrication et vente du robot) ; à la clôture de 2026, aucun événement passé n'a créé d'obligation de transférer une ressource à un tiers, et ORVÉLANDE peut encore modifier ou abandonner le lancement : elle a la capacité pratique d'éviter ces sorties. Ce n'est pas un passif ; une provision pour pertes opérationnelles futures est d'ailleurs interdite [V IAS 37 § 63, 64 ; F03 § 40]. Les prêteurs sont informés des perspectives par d'autres voies (rapport sur la gestion du groupe), non par une charge anticipée qui réduirait artificiellement le résultat de 2026.

**Réponses tolérées** : refus des compétences fondé sur la seule absence de contrôle, sans les critères de comptabilisation (0,25 pt perdu) ; mention du rapport sur la gestion du groupe absente.

**Erreurs fréquentes** : formation activée parce qu'elle « produira des avantages » ; provision admise au nom de la prudence ; définitions antérieures à 2018 (avantages « attendus ») présentées comme actuelles (`JUR-F01`, `JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel (2018), résumé officiel, p. 8 et 10 ; IFRS 3 § 21B | Définitions de l'actif et du passif ; critères de comptabilisation | [V] (résumé officiel) | F03 § 27.3, § 29.1, § 40 |
| IAS 38 § 15, § 69 b) ; IAS 37 § 63, 64 | Équipe qualifiée et formation ; pertes opérationnelles futures | [V] (application : S) | F03 § 40 |

---

### 1.2 Obligation, option pour les IFRS et exemption de TANKÉLIA (2,5 pts)

**Obligation d'ORVÉLANDE (0,75 pt).** Une société commerciale qui contrôle de manière exclusive ou conjointe une ou plusieurs entreprises établit et publie des comptes consolidés [V C. com. L. 233-16 ; F03 § 1.1, § 20.1] : ORVÉLANDE, SAS, contrôle TANKÉLIA, STRÖMVIK et NÉTRALIS. Exemptions : celle du 1° de L. 233-17 suppose qu'elle soit contrôlée par une entreprise qui la consolide, or aucun associé ne la contrôle ; celle du 2° vise l'ensemble qui n'est pas un **grand groupe**, c'est-à-dire qui ne dépasse pas deux des trois seuils (30 000 000 € de total du bilan, 60 000 000 € de chiffre d'affaires net, 250 salariés), réputés franchis à la clôture de **deux exercices consécutifs** [V L. 230-2, D. 230-2 ; F03 § 1.1]. L'ensemble ORVÉLANDE dépasse les trois seuils au 31/12/2025 et au 31/12/2026 (92 400 000 € et 99 800 000 € ; 103 400 000 € et 112 000 000 € ; 455 et 520 salariés) : pas d'exemption.

**Référentiel et retour au règlement ANC (0,75 pt).**
- Aucun titre du groupe n'est admis sur un marché réglementé : les IFRS adoptées ne sont pas imposées ; ORVÉLANDE choisit entre le **règlement ANC n° 2020-01** et, sur option, les **IFRS adoptées**, qui la dispensent alors des règles comptables françaises correspondantes [V règlement (CE) n° 1606/2002, art. 4 ; L. 233-24 ; F03 § 1.2].
- Retour au règlement ANC pour 2027 : possible selon l'hypothèse de l'annexe 1.3 ; l'obligation de consolider, elle, demeure. Le groupe appliquerait alors **l'intégralité** du règlement, qui s'impose à toute personne morale tenue d'établir des comptes consolidés : il ne pourrait pas en retenir une partie [V art. 111-1 ; F03 § 28.2]. Le choix doit tenir compte de la **comparabilité** d'une année sur l'autre et des besoins des prêteurs et de BRAVENCE Capital [S F03 § 25.5] : la location de l'entrepôt sortirait du bilan, les participations ne donnant pas le contrôle deviendraient des intérêts minoritaires hors des capitaux propres du groupe, les frais d'acquisition seraient inclus dans le coût des titres. S'il conserve les IFRS, le groupe présentera ses comptes de 2027 selon IFRS 18 [V F14 § 0].

**TANKÉLIA (1 pt).**
- Elle contrôle STRÖMVIK : L. 233-16 la vise. L'ensemble TANKÉLIA–STRÖMVIK dépasse deux seuils (total du bilan et salariés) aux deux clôtures : c'est un grand groupe, l'exemption du 2° est fermée (0,25 pt).
- **Exemption du 1° de L. 233-17** : TANKÉLIA est contrôlée par ORVÉLANDE, qui l'inclut dans ses comptes consolidés publiés ; elle n'émet ni valeurs mobilières admises sur un marché réglementé ni titres de créances négociables ; l'exemption ne tombe que si des associés représentant au moins le dixième du capital s'y opposent, or ORVÉLANDE est son associé unique [V L. 233-17 1° ; F03 § 1.1, § 22.1] (0,5 pt).
- Conditions : les comptes consolidés d'ORVÉLANDE sont établis conformément aux art. L. 233-16 à L. 233-28 (l'option pour les IFRS relève de L. 233-24), certifiés, publiés et mis à la disposition de l'associé ; TANKÉLIA justifie l'exemption dans l'annexe de ses comptes annuels [V R. 233-15 ; F03 § 22.1]. Elle n'établit donc pas de comptes consolidés (0,25 pt).

**Réponses tolérées** : seuils appréciés sans la condition des deux clôtures, si la conclusion est juste (0,25 pt perdu) ; référence à IFRS 10 § 4 a) pour TANKÉLIA, en plus du Code de commerce.

**Erreurs fréquentes** : IFRS présentées comme obligatoires parce que le groupe est grand ; option jugée irréversible sans hypothèse ; TANKÉLIA exemptée par le 2° alors que son ensemble est un grand groupe ; opposition d'associés évoquée pour une société à associé unique (`JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 230-2, D. 230-2, R. 233-15 | Obligation ; grand groupe ; exemptions et leurs conditions | [V] | F03 § 1.1, § 20.1, § 22.1 |
| Règlement (CE) n° 1606/2002, art. 4 ; C. com. L. 233-24 ; règlement ANC n° 2020-01, art. 111-1 | Option pour les IFRS d'une société non cotée ; application intégrale du règlement | [V] ; comparabilité : [S] | F03 § 1.2, § 25.5, § 28.2 |

---

### 1.3 Contrôle de fait de NÉTRALIS et périmètre (3 pts)

**NÉTRALIS : contrôle sans la majorité des droits de vote (1,5 pt).**
- Le contrôle suppose le **pouvoir** sur les activités pertinentes, l'**exposition à des rendements variables** et la capacité d'utiliser le pouvoir pour influer sur ces rendements [V IFRS 10 § 7 ; F03 § 2]. Un investisseur qui n'a pas la majorité des droits de vote a le pouvoir s'il a la **capacité pratique de diriger unilatéralement** les activités pertinentes, appréciée d'après la taille de sa participation par rapport à celles des autres et leur dispersion, et d'après la structure des votes aux assemblées précédentes [V B41, B42, B45 ; F03 § 25.1] (0,5 pt).
- Application : 42 % face à environ 300 éleveurs détenant chacun 2 % au plus, sans accord entre eux ; il en faudrait au moins **22**, agissant de concert, pour réunir plus de 42 %. Avec une présence moyenne de 70 %, les 42 % représentent **42 / 70 = 60 % des voix exprimées** : ORVÉLANDE emporte seule les décisions de l'assemblée ordinaire, dont la nomination des administrateurs ; elle a d'ailleurs fait nommer **cinq des neuf administrateurs**, ses salariés, et le directeur général ; le conseil arrête budget, investissements, gamme et tarifs (0,5 pt).
- Exposition aux rendements (dividendes, synergies avec ses robots) et capacité d'y influer par le conseil : **contrôle exclusif**, **intégration globale** à partir du 01/04/2026, avec **58 %** de participations ne donnant pas le contrôle [V IFRS 10 § 7, B88 ; F03 § 25.1] (0,5 pt).

**Critère du règlement ANC (0,25 pt).** Le contrôle exclusif y résulte aussi de la **désignation, pendant deux exercices successifs, de la majorité des membres des organes d'administration** ; elle est présumée lorsque la société a disposé, au cours de cette période, de plus de 40 % des droits de vote et qu'aucun autre associé ne détenait une fraction supérieure [V art. 211-3 ; F03 § 2]. Les conditions de la présomption sont réunies (42 % ; aucun éleveur au-delà de 2 %) ; le règlement apprécie la désignation sur deux exercices, alors qu'IFRS 10 retient la capacité pratique actuelle.

**CAPTÉLIO (0,5 pt).** 30 % des droits de vote (au moins 20 %), deux sièges sur sept au comité stratégique, opérations importantes (40 % du chiffre d'affaires de CAPTÉLIO) : **influence notable** ; aucun droit de veto ni accord : ni contrôle exclusif ni contrôle conjoint ; **mise en équivalence** [V IAS 28 § 5, 6, 16 ; F03 § 2, § 3].

**Périmètre au 31/12/2026 (0,75 pt).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe |
|---|---:|---|---|---:|
| TANKÉLIA | 100 % | Exclusif (majorité) | Intégration globale | 100 % |
| STRÖMVIK (par TANKÉLIA) | 100 % | Exclusif (par une filiale contrôlée) | Intégration globale | 100 % × 100 % = 100 % |
| NÉTRALIS (depuis le 01/04/2026) | 42 % | Exclusif (de fait) | Intégration globale | 42 % (PNC 58 %) |
| CAPTÉLIO | 30 % | Influence notable | Mise en équivalence | 30 % |

**Réponses tolérées** : contrôle de NÉTRALIS justifié par la seule majorité au conseil et par les voix exprimées, sans les trois critères d'IFRS 10 (0,25 pt perdu) ; ANC décrit sans la condition des deux exercices.

**Erreurs fréquentes** : NÉTRALIS mise en équivalence parce que la détention est inférieure à 50 % ; pourcentage d'intérêt de NÉTRALIS porté à 100 % parce qu'elle est intégrée globalement ; STRÖMVIK oubliée ou intégrée au pourcentage de TANKÉLIA seul (`JUR-G01`, `JUR-F07`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7, B41, B42, B45, B88 | Contrôle ; pouvoir sans la majorité des droits de vote ; date d'entrée | [V] (application : S) | F03 § 2, § 25.1, § 40 |
| Règlement ANC n° 2020-01, art. 211-3 | Désignation de la majorité des organes ; présomption au-delà de 40 % | [V] | F03 § 2 |
| IAS 28 § 5, 6, 16 | Influence notable ; mise en équivalence | [V] | F03 § 2, § 3 |

---

### 1.4 La location de l'entrepôt selon les deux référentiels (2,5 pts)

**Traitements (0,5 pt).** Selon IFRS 16, le preneur inscrit un **droit d'utilisation** et une **dette locative** pour toute location (hors exemptions) ; le loyer est remplacé par l'amortissement du droit et par les intérêts de la dette [V IFRS 16 § 22, 31, 36 ; F04 R2]. Le règlement ANC n'inscrit au bilan que le crédit-bail et les contrats assimilés ; aucune disposition ne prévoit l'inscription des locations simples : le loyer reste en **charges externes** [V art. 272-2 ; F04 R2]. Le bail de l'entrepôt (six ans, sans option d'achat) est une location simple pour le règlement ANC.

**Écarts de 2026 (IFRS – règlement ANC) (1 pt).**

| 2026 | Effet de la comptabilisation selon IFRS 16 |
|---|---:|
| Excédent brut d'exploitation (loyer supprimé) | **+ 120 000** |
| Dotation aux amortissements du droit d'utilisation | – 104 843 |
| Résultat opérationnel | **+ 15 157** |
| Intérêts de la dette locative | – 21 369 |
| Résultat avant impôt | **– 6 212** |
| Endettement financier (dette locative au 31/12/2026) | **+ 435 587** |
| Total de l'actif (droit d'utilisation net 419 370 + impôt différé actif 4 054) | **+ 423 424** |

Le résultat net ne baisse que de 4 659 € (question 1.7) ; les capitaux propres, de 12 163 € depuis 2025.

**Ratio sans l'effet de la location (0,5 pt).** Endettement : 15 492 094 – 435 587 = 15 056 507 € ; excédent brut d'exploitation : 12 120 000 – 120 000 = 12 000 000 € ; ratio : 15 056 507 / 12 000 000 = **1,25** (au lieu de 1,28).

**Conclusion (0,5 pt).** Les deux ratios ne sont pas comparables : celui d'ORVÉLANDE comprend une dette que le concurrent n'inscrit pas et un excédent brut d'exploitation qui n'est plus diminué du loyer. Ici, l'effet sur la dette (dette locative égale à 3,6 années de loyer) l'emporte : le ratio d'ORVÉLANDE se dégrade légèrement. Sur une base homogène, 1,25 contre 1,40, ORVÉLANDE reste moins endettée que son concurrent. L'inverse se ferait aussi : réintégrer dans les comptes du concurrent la valeur actualisée de ses loyers futurs, que la banque devrait lui demander.

**Réponses tolérées** : total de l'actif limité au droit d'utilisation (+ 419 370) ; ratio exprimé en pourcentage.

**Erreurs fréquentes** : excédent brut d'exploitation diminué de l'amortissement ; écart de résultat confondu avec l'écart d'excédent brut ; dette locative comptée à 629 056 (valeur initiale) ; location de l'entrepôt présentée comme un crédit-bail à retraiter en règlement ANC (`JUR-F07`, `JUR-G06`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 16 § 22, 31, 36 ; règlement ANC n° 2020-01, art. 272-2 | Modèle unique du preneur ; seules les locations assimilées au crédit-bail inscrites en règlement ANC | [V] (absence pour les locations simples : V par absence de disposition) | F04 R2 |

---

### 1.5 Entrée de NÉTRALIS en cours d'exercice (2,5 pts)

**Comptes à obtenir (1 pt).**
- Une **situation intermédiaire arrêtée au 31/03/2026**, veille de la prise de contrôle : elle donne les capitaux propres acquis (capital, réserves et **résultat du premier trimestre**, 200 000 €), base de l'actif net identifiable évalué à la juste valeur à la date d'acquisition [V IFRS 3 § 18, 32 ; F05 § 2, § 11] (0,5 pt).
- La **liasse au 31/12/2026**, établie dans le plan de comptes du groupe et retraitée aux méthodes du groupe, qui isole les produits et charges du 01/04 au 31/12 [V IFRS 10 § 19 ; F04 § 1 ; manuel, point 1] (0,5 pt).

**Résultat consolidé (0,75 pt).** Les produits et les charges d'une filiale entrent dans les comptes consolidés **à compter de la date de prise de contrôle**, d'après les valeurs comptabilisées à cette date (l'amortissement de la relation clientèle est fondé sur sa juste valeur) [V IFRS 10 B88 ; F05 § 13]. Seuls les 700 000 € réalisés du 01/04 au 31/12 entrent dans le résultat consolidé, après retraitements ; les 200 000 € du premier trimestre font partie des capitaux propres acquis et sont éliminés avec les titres (C10). Le chiffre d'affaires consolidé ne reprend que 10 800 000 € sur 14 400 000 €.

**Place dans les étapes (0,75 pt).**
1. Liasses retraitées des sociétés françaises, à 100 %, avec leurs impôts différés : dérogatoires et location de TANKÉLIA (C1, C2), emprunt d'ORVÉLANDE (C3) ; pour NÉTRALIS, écarts d'évaluation de la date d'acquisition dans son bilan retraité et leur suivi (C9, C11).
2. Conversion de la liasse de STRÖMVIK au cours de clôture (question 1.9).
3. Cumul des sociétés intégrées globalement, puis éliminations des opérations internes (C4 à C8).
4. Élimination des titres à la date d'acquisition et profit de NÉTRALIS (C10), puis partage de TANKÉLIA, de STRÖMVIK et du résultat de NÉTRALIS postérieur à l'acquisition (C12 à C14).
5. Mise en équivalence de CAPTÉLIO (C15), puis établissement des états.

**Réponses tolérées** : comptes intermédiaires datés du 01/04/2026 (date d'acquisition) ; ordre des étapes présenté sous forme de tableau.

**Erreurs fréquentes** : résultat annuel de 900 000 € entièrement consolidé ; élimination des titres calculée sur les capitaux propres de clôture ; résultat du premier trimestre attribué au groupe (`JUR-G01`, `JUR-G04`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 18, 32 ; IFRS 10 § 19, B88 | Évaluation à la date d'acquisition ; méthodes uniformes ; produits et charges depuis la prise de contrôle | [V] (situation intermédiaire : S) | F05 § 2, § 11, § 13 ; F04 § 1 |

---

### 1.6 Amortissements dérogatoires de TANKÉLIA (2 pts)

**Justification (0,5 pt).** Passés pour la seule application de la législation fiscale (mode dégressif), les amortissements dérogatoires ne répartissent pas le montant amortissable sur la durée d'utilité et ne traduisent aucune obligation : ils sont **éliminés** ; déduits du résultat imposable, ils seront imposés lors de leur reprise : **impôt différé passif** [V F04 R1, § 21.1 ; IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15].

**Incidence (0,5 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Dérogatoires éliminés | + 180 000 | – 20 000 (30 000 – 50 000) | Compte 145 : – 160 000 |
| Impôt différé passif (25 %) | – 45 000 | + 5 000 | IDP 40 000 |
| **Net** | **+ 135 000** | **– 15 000** | |

**Cession de la rouleuse (0,25 pt).** La reprise de 36 000 € liée à la vente est éliminée avec les autres : le résultat consolidé de 2026 la perd, mais le **résultat de cession reste de 22 000 €**, car la valeur nette comptable de la rouleuse (compte 657) n'est pas touchée par les dérogatoires, qui figuraient dans les capitaux propres ; l'impôt différé passif correspondant (9 000 €) est repris.

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires de TANKÉLIA** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires | 160 000 | |
| RST.TANKELIA | Résultat TANKÉLIA (20 000 × 75 %) | 15 000 | |
| IDP | Impôt différé passif (160 000 × 25 %) | | 40 000 |
| RSV.TANKELIA | Réserves TANKÉLIA (180 000 × 75 %) | | 135 000 |

**C1R – Compte de résultat – Annulation de la dotation et des reprises de 2026** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7872 | Reprises sur provisions réglementées (immobilisations) | 50 000 | |
| 6872 | Dotations aux provisions réglementées (immobilisations) | | 30 000 |
| CH_ID | Produit d'impôt différé (20 000 × 25 %) | | 5 000 |
| RES_CR | Résultat | | 15 000 |

**Réponses tolérées** : reprise de 36 000 € et autres reprises présentées sur deux lignes ; impôt différé décomposé (45 000 à l'ouverture, – 5 000 en 2026).

**Erreurs fréquentes** : reprise liée à la cession maintenue en résultat consolidé ; résultat de cession recalculé en ajoutant les dérogatoires à la valeur nette ; solde de clôture entier porté en résultat (`JUR-G04`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15 | Élimination ; impôt différé passif | [V] (application : S) | F04 R1, § 21.1 |

---

### 1.7 Location de l'entrepôt de pièces de TANKÉLIA (3,5 pts)

**Justification (1 pt).**
- Le bail confère le droit de contrôler l'utilisation d'un actif identifié pendant six ans moyennant des loyers : c'est un contrat de location ; ni de courte durée ni portant sur un bien de faible valeur. À la prise d'effet (01/01/2025), droit d'utilisation et dette locative égale à la **valeur actualisée des loyers**, au taux d'emprunt marginal faute de taux implicite (4 %) : **629 056 €** [V IFRS 16 § 9, 22, 26 ; F04 R2, § 9 ; manuel, point 3] (0,5 pt).
- Le droit d'utilisation est amorti sur la durée du bail (pas d'option d'achat) ; la dette augmente des intérêts et diminue des loyers [V § 31, 32, 36] ; le loyer des comptes individuels est annulé (0,25 pt).
- Loyers déduits à leur paiement : bases fiscales nulles ; l'exemption de comptabilisation initiale ne joue pas ; impôt différé sur l'écart entre le droit d'utilisation net et la dette (IDP de 104 843 € et IDA de 108 897 € selon IAS 12, présentés nets par convention du sujet) [V IAS 12 § 22A ; F04 R2] (0,25 pt).

**Calculs (1 pt).** Dotation annuelle : 629 056 / 6 = **104 843 €** ; droit d'utilisation net au 31/12/2026 : 629 056 – 2 × 104 843 = **419 370 €** ; dette au 31/12/2026 : 435 587 € (tableau fourni).

| | 2025 (réserves) | 2026 (résultat) | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Loyer annulé | + 120 000 | + 120 000 | |
| Amortissement du droit d'utilisation | – 104 843 | – 104 843 | DU net 419 370 |
| Intérêts de la dette locative | – 25 162 | – 21 369 | Dette – 435 587 |
| **Avant impôt** | **– 10 005** | **– 6 212** | – 16 217 |
| Impôt différé actif (25 %) | + 2 501 | + 1 553 | IDA 4 054 |
| **Net** | **– 7 504** | **– 4 659** | |

Contrôle : 419 370 – 435 587 = – 16 217 = – 10 005 – 6 212.

**C2 – Bilan, 31/12/2026 – Location de l'entrepôt de TANKÉLIA** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| DU | Droit d'utilisation – entrepôt | 629 056 | |
| IDA | Impôt différé actif (16 217 × 25 %) | 4 054 | |
| RSV.TANKELIA | Réserves TANKÉLIA (10 005 – 2 501) | 7 504 | |
| RST.TANKELIA | Résultat TANKÉLIA (6 212 – 1 553) | 4 659 | |
| AMO_DU | Amortissements du droit d'utilisation (2 × 104 843) | | 209 686 |
| DL | Dette locative au 31/12/2026 | | 435 587 |

**C2R – Compte de résultat – Loyer annulé, amortissement et intérêts de 2026** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles – droit d'utilisation | 104 843 | |
| 6618 | Intérêts des autres dettes – dette locative | 21 369 | |
| 6132 | Locations immobilières – loyer annulé | | 120 000 |
| CH_ID | Produit d'impôt différé (6 212 × 25 %) | | 1 553 |
| RES_CR | Résultat | | 4 659 |

Dans l'état des flux de trésorerie, le loyer de 120 000 € se répartit en intérêts (21 369 €) et en remboursement de la dette (98 631 €).

**Réponses tolérées** : écriture de bilan présentée en deux temps (constatation initiale, puis mouvements) ; impôt différé présenté par moitié à l'actif et au passif (IDP sur le droit d'utilisation, IDA sur la dette) si le net de 4 054 € est retrouvé.

**Erreurs fréquentes** : effet cumulé de 2025 et 2026 porté en résultat ; loyer de 2025 oublié dans les réserves ; dette locative de clôture prise à 534 218 € ; impôt différé passif au lieu d'actif (`JUR-G04`, `JUR-G06`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 16 § 9, 22, 26, 31, 32, 36 | Contrat de location ; évaluation initiale ; amortissement ; dette | [V] | F04 R2, § 9 |
| IAS 12 § 22A | Impôts différés d'un contrat de location | [V] | F04 R2, § 9 |

---

### 1.8 Emprunt d'ORVÉLANDE au coût amorti (3,5 pts)

**Catégorie et évaluation (0,75 pt).** Parmi les cinq catégories (actifs au coût amorti, actifs à la juste valeur par les autres éléments du résultat global, actifs à la juste valeur par le résultat, **passifs au coût amorti**, passifs à la juste valeur par le résultat), l'emprunt est un **passif financier évalué au coût amorti** : il n'est pas détenu à des fins de transaction [V IFRS 9 § 4.2.1 ; F04 R11]. Évaluation initiale à la juste valeur **minorée des coûts de transaction** : 8 000 000 – 200 000 = **7 800 000 €** [V § 5.1.1 ; F04 § 19 ; manuel, point 4].

**Taux d'intérêt effectif (0,5 pt).** C'est le taux qui actualise exactement les décaissements futurs (cinq intérêts de 320 000 € et le remboursement de 8 000 000 €) sur la durée de l'emprunt pour obtenir sa valeur initiale nette, 7 800 000 € ; il comprend les frais, d'où 4,5706 % au lieu de 4 % : les frais sont étalés sur cinq ans dans la charge d'intérêts [V IFRS 9, appendice A ; F04 § 19]. Le candidat ne le calcule pas (taux fourni).

**Incidence sur 2026 (1 pt).**

| | Comptes individuels | Comptes consolidés | Écart |
|---|---:|---:|---:|
| Frais de dossier et d'arrangement | 200 000 | – (déduits de la dette) | + 200 000 |
| Intérêts | 320 000 | 7 800 000 × 4,5706 % = 356 507 | – 36 507 |
| **Effet avant impôt** | | | **+ 163 493** |
| Dette au 31/12/2026 | 8 000 000 | 7 836 507 | – 163 493 |
| Impôt différé passif (163 493 × 25 %) | | | – 40 873 |
| **Effet net sur le résultat de 2026** | | | **+ 122 620** |

Les frais ont été déduits fiscalement en 2026 : la base fiscale de la dette (8 000 000 €) excède sa valeur consolidée ; cet écart, qui donnera lieu à des intérêts consolidés supérieurs aux intérêts déduits de 2027 à 2030, est une différence temporelle **imposable** [V IAS 12 § 15 ; F04 R11]. Effet attribuable au groupe seul (ORVÉLANDE).

**C3 – Bilan, 31/12/2026 – Emprunt au coût amorti** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 164 | Emprunts auprès des établissements de crédit (8 000 000 – 7 836 507) | 163 493 | |
| IDP | Impôt différé passif | | 40 873 |
| RST.ORVELANDE | Résultat ORVÉLANDE | | 122 620 |

**C3R – Compte de résultat – Frais annulés et intérêts au taux effectif** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6611 | Intérêts des emprunts et dettes (356 507 – 320 000) | 36 507 | |
| CH_ID | Charge d'impôt différé | 40 873 | |
| RES_CR | Résultat | 122 620 | |
| 6272 | Commissions et frais sur émission d'emprunts | | 200 000 |

**Réponses tolérées** : écriture présentant d'abord la dette à 7 800 000 € (annulation des frais), puis le complément d'intérêts ; frais présentés en déduction de l'emprunt sur une ligne distincte.

**Erreurs fréquentes** : intérêts calculés au taux de 4 % sur 7 800 000 € ; frais étalés en linéaire (40 000 € par an) ; impôt différé actif au lieu de passif ; emprunt classé à la juste valeur par le résultat (`JUR-G05`, `JUR-G07`, `JUR-G08`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 9 § 4.2.1, 5.1.1, appendice A | Passif au coût amorti ; coûts de transaction ; taux d'intérêt effectif | [V] | F04 R11, § 19 |
| Cinq catégories d'instruments financiers | Classement attendu par le sujet zéro | [V] (corrigé du sujet zéro) | F04 R11 |
| IAS 12 § 15 | Différence temporelle imposable | [V] (application : S) | F04 R11, § 28 |

---

### 1.9 Monnaie fonctionnelle et conversion de STRÖMVIK (4 pts)

**Monnaie fonctionnelle : la couronne suédoise (1 pt).**
- Facteurs principaux : les **prix de vente** sont fixés et facturés en couronnes, au vu de la concurrence suédoise ; les **coûts** de main-d'œuvre (38 techniciens), les loyers et la plupart des achats sont en couronnes [V IAS 21 § 9 ; F04 § 14.1] (0,5 pt).
- Facteurs complémentaires : emprunt et trésorerie en couronnes [V § 10] ; **autonomie** : direction qui décide seule, maintenance (60 % du chiffre d'affaires) assurée sur place, service de la dette assuré par ses propres encaissements, achats au groupe limités à environ 28 % du chiffre d'affaires [V § 11]. Les achats facturés en euros sont un indicateur contraire, mais la priorité va aux facteurs du § 9 [V § 12] (0,5 pt).

**Méthode (0,25 pt).** Monnaie fonctionnelle différente de la monnaie de présentation : **méthode du cours de clôture** [V IAS 21 § 39, 40 ; F04 R13, § 14.2 ; manuel, point 5].

**Bilan converti au 31/12/2026 (1,25 pt).**

| Poste | SEK | Cours | Euros |
|---|---:|---:|---:|
| Matériels et véhicules de maintenance | 4 620 000 | 11,00 | 420 000 |
| Stocks de pièces | 6 380 000 | 11,00 | 580 000 |
| Clients | 5 940 000 | 11,00 | 540 000 |
| Trésorerie | 1 650 000 | 11,00 | 150 000 |
| **Total de l'actif** | **18 590 000** | | **1 690 000** |
| Emprunt bancaire | 3 300 000 | 11,00 | 300 000 |
| Fournisseurs et autres dettes | 3 418 000 | 11,00 | 310 727 |
| **Total des dettes** | **6 718 000** | | **610 727** |
| Capital | 6 000 000 | 10,00 (historique) | 600 000 |
| Réserves (5 200 000 – 560 000) | 4 640 000 | contre-valeur historique | 480 000 – 50 000 = 430 000 |
| Résultat de 2026 | 1 232 000 | 11,20 (moyen) | 110 000 |
| Écart de conversion cumulé (solde) | | | **– 60 727** |
| **Total des capitaux propres** | **11 872 000** | | **1 079 273** |

Contrôle : 11 872 000 / 11,00 = 1 079 273 € = 1 690 000 – 610 727. Dividende converti au cours du jour : 560 000 / 11,20 = **50 000 €**. Chiffre d'affaires converti : 112 000 000 / 11,20 = 10 000 000 €.

**Écart né en 2026 (1 pt).**

| Origine | Calcul | Écart |
|---|---|---:|
| Capitaux propres d'ouverture (11 200 000 SEK) | 11 200 000 / 11,00 – 11 200 000 / 11,20 = 1 018 182 – 1 000 000 | + 18 182 |
| Résultat de 2026 (cours moyen → clôture) | 1 232 000 / 11,00 – 110 000 = 112 000 – 110 000 | + 2 000 |
| Dividende (cours du jour → clôture, à déduire) | – (560 000 / 11,00 – 50 000) = – (50 909 – 50 000) | – 909 |
| **Écart de conversion de 2026** | | **+ 19 273** |

Écart cumulé : – 80 000 + 19 273 = **– 60 727 €**, égal au solde du bilan converti.

**Présentation (0,5 pt).** L'écart de 2026 (+ 19 273 €) ne passe pas par le résultat net : il est présenté dans les **autres éléments du résultat global**, parmi ceux qui seront reclassés en résultat lors de la sortie de STRÖMVIK ; son cumul forme une composante distincte des capitaux propres ; STRÖMVIK étant détenue à 100 %, il revient **en totalité aux propriétaires d'ORVÉLANDE** [V IAS 21 § 39, 41, 48 ; F04 § 14.2].

**Réponses tolérées** : écart obtenu par différence, sans décomposition (0,5 pt perdu) ; décomposition qui convertit le capital et les réserves séparément, si le total est exact.

**Erreurs fréquentes** : euro retenu comme monnaie fonctionnelle à cause des achats à TANKÉLIA ; réserves converties au cours d'ouverture ; dividende oublié dans la décomposition ; écart cumulé (– 60 727) présenté comme l'autre élément du résultat global de 2026 (`JUR-G01`, `JUR-F07`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 9 à 12 | Monnaie fonctionnelle ; priorité des facteurs principaux | [V] | F04 § 14.1 |
| IAS 21 § 39 à 41, 48 | Cours de clôture ; écarts en autres éléments du résultat global ; reclassement à la sortie | [V] ; capitaux propres au cours historique : [S] | F04 R13, § 14.2 |

---

### 1.10 Robot de démonstration et autres opérations internes (3,5 pts)

**Calculs (1 pt).**

| | Comptes individuels | Comptes consolidés | Écart |
|---|---:|---:|---:|
| Marge d'ORVÉLANDE (180 000 – 120 000) | 60 000 | – (robot produit par le groupe) | – 60 000 |
| Amortissement de NÉTRALIS du 01/10 au 31/12/2026 | 180 000 / 5 × 3/12 = 9 000 | 120 000 / 5 × 3/12 = 6 000 | + 3 000 |
| Valeur nette du robot au 31/12/2026 | 171 000 | 114 000 | – 57 000 |
| Impôt différé actif (57 000 × 25 %) | | | + 14 250 |
| **Effet net sur le résultat de 2026** | | | **– 42 750** |

Le profit interne compris dans un actif est éliminé et le robot ramené au coût du groupe ; l'excédent d'amortissement est annulé ; la base fiscale chez NÉTRALIS (171 000 €) excède la valeur consolidée : impôt différé actif [V IFRS 10 B86 c) ; F04 R14].

**Qui la supporte (0,5 pt).** L'opération est **descendante** : la marge a été réalisée par **ORVÉLANDE**, société mère ; l'élimination, correction de l'amortissement comprise, est imputée à son résultat (manuel, point 7) et supportée **entièrement par le groupe**, même si le robot figure chez NÉTRALIS : les participations ne donnant pas le contrôle de NÉTRALIS ne sont pas touchées [V IFRS 10 B94 ; S F04 R14].

**C4 – Bilan – Marge interne sur le robot** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2815 | Amortissements du matériel industriel – robot (9 000 – 6 000) | 3 000 | |
| IDA | Impôt différé actif | 14 250 | |
| RST.ORVELANDE | Résultat ORVÉLANDE, société vendeuse | 42 750 | |
| 2154 | Matériels industriels – robot (180 000 – 120 000) | | 60 000 |

**C4R – Compte de résultat – Vente interne, production immobilisée, amortissement** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 701 | Ventes de produits finis (ORVÉLANDE) | 180 000 | |
| 722 | Production immobilisée – immobilisations corporelles | | 120 000 |
| 68112 | Dotations aux amortissements des immobilisations corporelles (NÉTRALIS) | | 3 000 |
| CH_ID | Produit d'impôt différé | | 14 250 |
| RES_CR | Résultat | | 42 750 |

Pour le groupe, le robot est une immobilisation qu'il a produite : la vente disparaît et les charges de production (120 000 €) sont neutralisées par la production immobilisée.

**Autres opérations (1 pt).**
- **C5 – Bilan** : débit 404 Fournisseurs d'immobilisations (NÉTRALIS) 180 000 ; crédit 411 Clients (ORVÉLANDE) 180 000 (0,25 pt).
- **C6 – Bilan** : débit 401 Fournisseurs (ORVÉLANDE) 300 000 ; crédit 411 Clients (TANKÉLIA) 300 000. **C6R – Compte de résultat** : débit 701 Ventes de produits finis (TANKÉLIA) 2 400 000 ; crédit 601 Achats stockés – Matières premières et fournitures (ORVÉLANDE) 2 400 000. Aucun tank en stock : pas de marge à éliminer (0,25 pt).
- **C7 – Bilan** : débit RST.TANKELIA 50 000 ; crédit RSV.TANKELIA 50 000. **C7R** : débit 7611 Revenus des titres de participation (TANKÉLIA) 50 000 ; crédit RES_CR 50 000. Le dividende de STRÖMVIK, prélevé sur des réserves déjà consolidées, ne crée pas de résultat pour le groupe (0,25 pt).
- **C8 – Bilan** : débit RST.ORVELANDE 30 000 ; crédit RSV.ORVELANDE 30 000. **C8R** : débit 7611 Revenus des titres de participation (ORVÉLANDE) 30 000 ; crédit RES_CR 30 000. En mise en équivalence, le dividende de CAPTÉLIO n'est pas un produit : il **réduit la valeur de la participation** ; la valeur d'équivalence, calculée sur les capitaux propres de CAPTÉLIO après la distribution, en tient déjà compte (question 1.12 b) [V IAS 28 § 10 ; F05 § 4] (0,25 pt).

**Réponses tolérées** : marge éliminée par le crédit de 701 et le débit de 2154 sans production immobilisée, si l'effet net est exact ; dividende de CAPTÉLIO éliminé par le crédit des titres mis en équivalence dans une écriture d'équivalence calculée avant distribution.

**Erreurs fréquentes** : marge partagée 42 / 58 comme si NÉTRALIS l'avait réalisée ; correction d'amortissement oubliée (effet – 45 000 au lieu de – 42 750) ; dividende de CAPTÉLIO éliminé pour 100 000 € ; ventes à STRÖMVIK éliminées en couronnes (`JUR-G01`, `JUR-G04`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c), B94 | Élimination des profits internes ; attribution | [V] | F04 R14 |
| Imputation à la société vendeuse | Manuel du groupe | [S] | F04 R14, § 21.3 |
| IAS 28 § 10 | Dividendes d'une entreprise associée | [V] | F05 § 4 |

---

### 1.11 a Actif net identifiable de NÉTRALIS et acquisition à des conditions avantageuses (2,5 pts)

**Contrepartie transférée et frais (0,5 pt).** Contrepartie : **2 900 000 €**, payés comptant. Les frais d'acquisition (70 000 €) sont des **charges** de la période ; déjà en charges chez ORVÉLANDE, ils n'appellent aucun retraitement [V IFRS 3 § 53 ; F05 § 2]. (Selon le règlement ANC, ils seraient inclus dans le coût des titres, nets d'impôt.)

**Actif net identifiable au 01/04/2026 (0,75 pt).**

| Éléments | Montant |
|---|---:|
| Capitaux propres de NÉTRALIS au 31/03/2026 (2 000 000 + 4 600 000 + 200 000) | 6 800 000 |
| Terrain (700 000 – 300 000) | + 400 000 |
| Relation clientèle (contrats de maintenance), à la juste valeur | + 600 000 |
| Impôt différé passif ((400 000 + 600 000) × 25 %) | – 250 000 |
| **Actif net identifiable à la juste valeur** | **7 550 000** |

La relation clientèle, contractuelle, est un actif identifiable que NÉTRALIS n'avait pas comptabilisé parce qu'elle l'avait développée elle-même ; le groupe la comptabilise séparément [V IFRS 3 § 13 ; F03 § 29.2] ; impôts différés selon IAS 12 [V IFRS 3 § 24].

**Écart et qualification (1 pt).**
- Quote-part acquise : 42 % × 7 550 000 = **3 171 000 €** > contrepartie 2 900 000 € : écart de **– 271 000 €**. Avec les PNC à la quote-part de l'actif net : 2 900 000 + 4 379 000 – 7 550 000 = – 271 000 € [V IFRS 3 § 32]. (0,25 pt)
- C'est une **acquisition à des conditions avantageuses**, cohérente avec la situation des vendeurs, contraints de vendre vite et sans concurrence [V § 34, 35 ; F05 § 11] (0,25 pt).
- **Avant de comptabiliser le profit**, le groupe **réexamine** l'identification de tous les actifs acquis et passifs repris et les procédures d'évaluation (actifs, passifs, PNC, contrepartie) [V § 36] : c'est ce qu'a fait le second évaluateur (0,25 pt).
- L'excédent confirmé est un **profit de 271 000 € comptabilisé en résultat à la date d'acquisition**, attribué à l'acquéreur, c'est-à-dire aux propriétaires d'ORVÉLANDE [V § 34 ; F05 § 11, § 16] ; il ne donne lieu à aucun impôt différé dans le dossier. Il n'y a pas de goodwill négatif au bilan [V F14 § 4] (0,25 pt).

**PNC à la date d'acquisition (0,25 pt).** 58 % × 7 550 000 = **4 379 000 €**, sans part du profit [S F05 § 11].

**Réponses tolérées** : profit présenté comme un « écart d'acquisition négatif » s'il est porté en résultat dès 2026 ; terrain et relation clientèle présentés nets d'impôt (300 000 + 450 000).

**Erreurs fréquentes** : frais ajoutés au coût (règle du règlement ANC, `JUR-G02` à rebours) ; écart négatif étalé ou inscrit au passif ; profit partagé avec les PNC ; actif net calculé sans le résultat du premier trimestre (7 350 000) ou sur les capitaux propres de clôture (`JUR-F07`, `JUR-G04`).

### 1.11 b Écarts d'évaluation, élimination des titres et relation clientèle (2,5 pts)

**C9 – Bilan de NÉTRALIS retraité – Écarts d'évaluation à la date d'acquisition** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 211 | Terrains – site de Chailland | 400 000 | |
| 208 | Autres immobilisations incorporelles – relation clientèle | 600 000 | |
| IDP | Impôt différé passif | | 250 000 |
| RSV.NETRALIS | Réserves NÉTRALIS – écarts d'évaluation nets | | 750 000 |

**C10 – Bilan – Élimination des titres NÉTRALIS à la date d'acquisition** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.NETRALIS | Capital NÉTRALIS | 2 000 000 | |
| RSV.NETRALIS | Réserves au 01/04/2026, écarts d'évaluation compris (4 600 000 + 750 000) | 5 350 000 | |
| RST.NETRALIS | Résultat du 01/01 au 31/03/2026 (capitaux propres acquis) | 200 000 | |
| 261.ORVELANDE | Titres de participation NÉTRALIS | | 2 900 000 |
| RSV_M | PNC à la date d'acquisition (58 % × 7 550 000) | | 4 379 000 |
| RST_G | Résultat consolidé – part du groupe : profit d'acquisition | | 271 000 |

**C10R – Compte de résultat** : débit RES_CR 271 000 ; crédit PROFIT_ACQ Profit sur acquisition à des conditions avantageuses 271 000.

**C11 – Bilan et C11R – Compte de résultat – Amortissement de la relation clientèle (600 000 / 5 × 9/12 = 90 000)** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDP | Impôt différé passif repris (90 000 × 25 %) | 22 500 | |
| RST.NETRALIS | Résultat NÉTRALIS (90 000 × 75 %) | 67 500 | |
| 2808 | Amortissements des autres immobilisations incorporelles | | 90 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68111 | Dotations aux amortissements des immobilisations incorporelles | 90 000 | |
| CH_ID | Produit d'impôt différé | | 22 500 |
| RES_CR | Résultat | | 67 500 |

L'amortissement, fondé sur la juste valeur, court à partir du 01/04/2026 [V IFRS 10 B88 ; F05 § 13] ; l'effet net (– 67 500 €) est partagé 42 / 58 avec le résultat de NÉTRALIS (question 1.12 a). Le terrain n'est pas amorti.

**Réponses tolérées** : C9 et C10 réunies en une seule écriture ; profit crédité directement en PROFIT_ACQ dans une écriture unique bilan–résultat, si le résultat du groupe est augmenté de 271 000 €.

**Erreurs fréquentes** : amortissement de douze mois (120 000) ; résultat du premier trimestre laissé dans le résultat à partager ; PNC créditées de 58 % des seuls capitaux propres comptables (3 944 000) (`JUR-F03`, `JUR-F04`, `JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 19, 24, 32, 34, 35, 36, 53 | Actifs identifiables ; PNC ; conditions avantageuses ; réexamen ; frais | [V] (PNC sans part du profit : S) | F05 § 2, § 11, § 16 ; F03 § 29.2 |
| IFRS 10 B88 | Amortissement fondé sur la juste valeur depuis la prise de contrôle | [V] | F05 § 13 |

---

### 1.12 a Partage de TANKÉLIA, de STRÖMVIK et de NÉTRALIS (3 pts)

**TANKÉLIA (0,75 pt).** Capitaux propres retraités : capital 4 000 000 ; réserves 9 800 000 + 135 000 (C1) – 7 504 (C2) + 50 000 (C7) = **9 977 496** ; résultat 1 650 000 – 15 000 – 4 659 – 50 000 = **1 580 341** ; les dérogatoires (160 000) ont été répartis par C1. Détenue à 100 %, titres souscrits au pair : réserves du groupe 9 977 496 ; résultat du groupe 1 580 341.

**C12 – Bilan – Élimination des titres TANKÉLIA et partage (100 %)** : débit CAP_ELIM.TANKELIA 4 000 000, RSV.TANKELIA 9 977 496, RST.TANKELIA 1 580 341 ; crédit 261.ORVELANDE 4 000 000, RSV_G 9 977 496, RST_G 1 580 341.

**STRÖMVIK (0,75 pt).** Capitaux propres convertis (question 1.9) : capital 600 000, réserves 430 000, résultat 110 000, écart de conversion – 60 727. Titres détenus par TANKÉLIA (600 000), éliminés en approche directe (manuel, point 2) : réserves du groupe 600 000 + 430 000 – 600 000 = **430 000** ; résultat **110 000** ; écart de conversion **– 60 727**, tout au groupe.

**C13 – Bilan – Élimination des titres STRÖMVIK et partage (100 %)**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.STROMVIK | Capital STRÖMVIK (6 000 000 / 10,00) | 600 000 | |
| RSV.STROMVIK | Réserves STRÖMVIK converties | 430 000 | |
| RST.STROMVIK | Résultat STRÖMVIK converti | 110 000 | |
| ECV_G | Écart de conversion – part du groupe | 60 727 | |
| 261.TANKELIA | Titres de participation STRÖMVIK | | 600 000 |
| RSV_G | Réserves consolidées – part du groupe | | 430 000 |
| RST_G | Résultat consolidé – part du groupe | | 110 000 |
| ECV.STROMVIK | Écart de conversion du bilan converti (solde débiteur) | | 60 727 |

**NÉTRALIS (1,5 pt).** Capitaux propres retraités au 31/12/2026 : capital 2 000 000 ; réserves 4 600 000 + 750 000 (C9) = 5 350 000 ; résultat 900 000 – 67 500 (C11) = 832 500, dont 200 000 acquis avec les titres et **632 500** réalisés depuis l'acquisition. La marge sur le robot est imputée à ORVÉLANDE (question 1.10).

| | Total | Groupe (42 %) | PNC (58 %) |
|---|---:|---:|---:|
| Capitaux propres à la date d'acquisition (C10) | 7 550 000 | 3 171 000 | 4 379 000 |
| Titres éliminés | | – 2 900 000 | – |
| Profit porté en résultat à la date d'acquisition | | – 271 000 (en résultat) | – |
| **Réserves** | | **0** | **4 379 000** |
| **Résultat depuis l'acquisition** | 632 500 | **265 650** | **366 850** |
| **PNC au 31/12/2026** | | | **4 745 850** |

Contribution de NÉTRALIS au résultat attribuable aux propriétaires : 271 000 + 265 650 = **536 650 €**.

**C14 – Bilan – Partage du résultat de NÉTRALIS depuis l'acquisition (42 / 58)**, à la suite de C10 et C11

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.NETRALIS | Résultat NÉTRALIS retraité du 01/04 au 31/12/2026 (900 000 – 200 000 – 67 500) | 632 500 | |
| RST_G | Résultat consolidé – part du groupe (42 %) | | 265 650 |
| RST_M | PNC – résultat (58 %) | | 366 850 |

**Réponses tolérées** : partage de NÉTRALIS présenté en une seule écriture à la clôture (C10 et C14 réunies), si les montants sont exacts ; écart de conversion de STRÖMVIK laissé dans une ligne « réserves et écart » s'il est identifié.

**Erreurs fréquentes** : résultat de NÉTRALIS partagé pour 900 000 € ; profit de 271 000 € laissé dans les réserves ; titres STRÖMVIK oubliés parce qu'ils sont détenus par TANKÉLIA ; dividende de STRÖMVIK laissé dans le résultat de TANKÉLIA (`JUR-G04`, `JUR-G01`).

### 1.12 b Mise en équivalence de CAPTÉLIO (1 pt)

- Valeur d'équivalence : 30 % × (1 000 000 + 600 000 + 250 000) = **555 000 €** ; aucun goodwill (titres souscrits au pair à la création) ; quote-part du résultat : 30 % × 250 000 = **75 000 €** ; réserves : 30 % × 1 600 000 – 300 000 = **180 000 €** [V IAS 28 § 3, 10 ; F05 § 4]. Avec le dividende reçu, reclassé dans les réserves d'ORVÉLANDE (C8), la contribution de CAPTÉLIO aux réserves est de 210 000 €, soit 30 % des réserves de CAPTÉLIO avant la distribution (700 000) (0,5 pt).

**C15 – Bilan et C15R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | Titres mis en équivalence CAPTÉLIO | 555 000 | |
| 261.ORVELANDE | Titres de participation CAPTÉLIO | | 300 000 |
| RSV_G | Réserves consolidées – part du groupe | | 180 000 |
| RST_G | Résultat consolidé – part du groupe | | 75 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 75 000 | |
| QP_MEE | Quote-part du résultat net des entreprises associées | | 75 000 |

**Erreurs fréquentes** : CAPTÉLIO cumulée ligne à ligne ; dividende ajouté à la quote-part de résultat (105 000) (`JUR-G03`).

### 1.12 c Capitaux propres consolidés au 31/12/2026 (2 pts)

**ORVÉLANDE retraitée (0,25 pt)** : réserves 26 400 000 + 30 000 (C8) = **26 430 000 €** ; résultat 4 380 000 + 122 620 (C3) – 42 750 (C4) – 30 000 (C8) = **4 429 870 €**.

**Tableau (1,25 pt).**

| Société | Réserves consolidées | Résultat part du groupe | Écart de conversion (groupe) | PNC | dont résultat des PNC |
|---|---:|---:|---:|---:|---:|
| ORVÉLANDE (retraitée) | 26 430 000 | 4 429 870 | – | – | – |
| TANKÉLIA | 9 977 496 | 1 580 341 | – | – | – |
| STRÖMVIK | 430 000 | 110 000 | – 60 727 | – | – |
| NÉTRALIS (profit d'acquisition compris) | 0 | 536 650 | – | 4 745 850 | 366 850 |
| CAPTÉLIO | 180 000 | 75 000 | – | – | – |
| **Total** | **37 017 496** | **6 731 861** | **– 60 727** | **4 745 850** | **366 850** |

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital (celui d'ORVÉLANDE) | 12 000 000 |
| Primes d'émission | 3 000 000 |
| Réserves consolidées | 37 017 496 |
| Résultat attribuable aux propriétaires d'ORVÉLANDE | 6 731 861 |
| Écart de conversion | – 60 727 |
| **Capitaux propres attribuables aux propriétaires d'ORVÉLANDE** | **58 688 630** |
| Participations ne donnant pas le contrôle (dont résultat 366 850) | 4 745 850 |
| **Total des capitaux propres** | **63 434 480** |

**Résultat net de l'ensemble consolidé (0,5 pt)** : 6 731 861 + 366 850 = **7 098 711 €**.

**Contrôle (non noté).** Capitaux propres individuels d'ORVÉLANDE, de TANKÉLIA et de NÉTRALIS (45 780 000 + 15 610 000 + 7 500 000 = 68 890 000) + actif net converti de STRÖMVIK (1 079 273) – impôt différé des dérogatoires (40 000) – location nette (12 163) + emprunt au coût amorti net (122 620) – marge sur le robot nette (42 750) + écarts d'évaluation de NÉTRALIS nets (750 000 – 67 500 = 682 500) – titres TANKÉLIA, NÉTRALIS et STRÖMVIK (7 500 000) + titres CAPTÉLIO réévalués (555 000 – 300 000 = 255 000) = **63 434 480 €**. Résultat : 4 380 000 + 1 650 000 + (900 000 – 200 000) + 110 000 – 15 000 – 4 659 + 122 620 – 42 750 – 67 500 – 50 000 – 30 000 + 271 000 + 75 000 = **7 098 711 €**.

**Réponses tolérées** : primes regroupées avec le capital ; profit d'acquisition présenté sur une ligne distincte du tableau des contributions.

**Erreurs fréquentes** : capital des filiales ajouté à celui de la mère ; PNC comprises dans les capitaux propres attribuables aux propriétaires ; profit d'acquisition compté en réserves et en résultat ; écart de conversion inclus dans le résultat (`JUR-G01`, `JUR-G04`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 b), B94 | Élimination des titres, partage, PNC dans les capitaux propres | [V] | F05 § 3 ; F03 § 3 |
| IAS 28 § 3, 10 | Mise en équivalence ; dividendes | [V] | F05 § 4 |
| IAS 21 § 41 | Écart de conversion dans une composante distincte des capitaux propres | [V] | F04 § 14.2 |

---

### 1.13 a Capitaux propres et passifs de l'état de la situation financière (3 pts)

| Au 31/12/2026 | Montant |
|---|---:|
| Capital | 12 000 000 |
| Primes d'émission | 3 000 000 |
| Réserves consolidées | 37 017 496 |
| Résultat attribuable aux propriétaires d'ORVÉLANDE | 6 731 861 |
| Autres éléments du résultat global accumulés (écart de conversion) | – 60 727 |
| **Capitaux propres attribuables aux propriétaires d'ORVÉLANDE** | **58 688 630** |
| Participations ne donnant pas le contrôle | 4 745 850 |
| **Total des capitaux propres** | **63 434 480** |
| Emprunt bancaire de 2026 (coût amorti) | 7 836 507 |
| Autres emprunts bancaires (part à plus d'un an) | 6 300 000 |
| Dette locative (part à plus d'un an : 435 587 – 102 577) | 333 010 |
| Provisions non courantes | 1 140 000 |
| Impôts différés passifs (40 000 + 40 873 + 100 000 + 127 500 + 386 000) | 694 373 |
| **Total des passifs non courants** | **16 303 890** |
| Emprunts bancaires (part à moins d'un an) | 920 000 |
| Dette locative (part à moins d'un an : remboursement de 2027) | 102 577 |
| Fournisseurs et autres créditeurs | 18 389 053 |
| Passifs d'impôt exigible | 412 000 |
| Provisions courantes | 238 000 |
| **Total des passifs courants** | **20 061 630** |
| **Total des capitaux propres et des passifs** | **99 800 000** |

Contrôle : total égal au total de l'actif (99 800 000 €). Impôts différés passifs du dossier : dérogatoires (40 000), emprunt (40 873), terrain (100 000), relation clientèle (600 000 – 90 000) × 25 % = 127 500 ; les impôts différés actifs (4 054 et 14 250) sont à l'actif, sans compensation (convention du sujet).

Barème : capitaux propres (0,75 pt) ; dette locative ventilée (0,75 pt) ; emprunt et impôts différés passifs (0,75 pt) ; autres postes, totaux et contrôle d'équilibre (0,75 pt).

### 1.13 b Classement et différences avec le règlement ANC (1,5 pt)

**Classement (0,75 pt).**
- **Dette locative** : un passif est courant s'il doit être réglé dans les douze mois ; pour un poste qui regroupe les deux, l'entité distingue les montants à moins et à plus de douze mois ; la part du capital remboursée en 2027 (102 577 €) est courante, le reste non courant [V IAS 1 § 61, 69, 71 ; F14 § 18].
- **Emprunt de 2026** : remboursable en 2030, il ne fait pas partie du fonds de roulement : non courant [V § 71] ; **impôts différés** : jamais classés en courant, présentés sur une ligne distincte [V § 54, 56 ; F14 § 2.2].
- **PNC** : au sein des capitaux propres, séparément de ceux des propriétaires de la mère [V IFRS 10 § 22 ; IAS 1 § 54 q)] ; **écart de conversion** : composante distincte des capitaux propres, cumul des autres éléments du résultat global [V IAS 21 § 41 ; F14 § 2.2].

**Différences avec un bilan consolidé selon le règlement ANC (0,75 pt).**
- Pas de distinction courant / non courant : actif immobilisé et actif circulant ; dettes non ventilées dans le modèle [V art. 281-1 ; F14 § 1.2, § 4].
- « Intérêts minoritaires » : rubrique distincte, hors des capitaux propres part du groupe [V art. 281-1 ; F14 § 4].
- Impôts différés en « dont » des autres créances et autres dettes ; pas d'état du résultat global, l'écart de conversion figurant dans les capitaux propres [V F14 § 4].
- Pas de droit d'utilisation ni de dette locative pour l'entrepôt (location simple) ; un écart d'acquisition négatif serait inscrit au passif et repris en résultat (immédiatement ici, l'acquisition étant faite dans des conditions avantageuses) [V F04 R2 ; F05 § 1, IR3 sous art. 231-12].

**Réponses tolérées** : présentation par ordre de liquidité si le candidat la justifie et donne les montants à moins et à plus d'un an ; écart de conversion intitulé « réserve de conversion ».

**Erreurs fréquentes** : dette locative entière en passif courant ; impôts différés en passif courant ; PNC présentées hors des capitaux propres ; impôts différés actifs déduits des passifs sans y être autorisé (`JUR-F07`).

**Références normatives (1.13)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 54, 56, 60, 61, 69, 71 ; IFRS 10 § 22 | Postes ; courant et non courant ; impôts différés ; PNC | [V] | F14 § 2.2, § 18 |
| Règlement ANC n° 2020-01, art. 281-1 | Modèle de bilan consolidé ; intérêts minoritaires ; impôts différés | [V] | F14 § 1.2, § 4 |
| IAS 1 en 2026, IFRS 18 à partir de 2027 | Norme de présentation | [V] | F14 § 0 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption, effets ; fusion simplifiée impossible ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : conditions, agrément, MOULÉVIA, engagements de KRAVELLE, mali technique et vrai mali | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Contrôle commun, valeur comptable, sens ; hypothèse d'un contrôle distinct | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.4 Valeurs d'échange, parité, actions émises, répartition du capital, équité | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.5 Soulte de la variante 4 pour 5, plafond, conséquences, conseil | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2,5 |
| 2.6 Apports, composition, quotes-parts, prime ; rapprochement | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2 |
| 2.7 a) Mali | `1.2.e` Calculer et analyser le boni ou mali de fusion | 0,75 |
| 2.7 b) Mali technique et vrai mali | `1.2.e` | 1,25 |
| 2.7 c) Affectation au terrain ; traitement au 31/12/2027 | `1.2.e` | 1 |
| 2.8 a) KRAVELLE : capital, prime, patrimoine reçu | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 1,75 |
| 2.8 b) MOULÉVIA : transmission, droits et règlement | `1.3.a` | 1,25 |
| 2.9 Vrai mali et annulation des actions MOULÉVIA | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.10 Reconstitution, frais, créance et dette réciproques ; prime finale | `1.3.c` Passer les écritures complémentaires | 2 |
| 2.11 Note à Mme TRÉMAUDAN | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1 |
| **Total** | | **25** |

---

### 2.1 Nature de l'opération et réponse à Mme TRÉMAUDAN (2 pts)

- *Fusion-absorption et effets (0,75 pt).* MOULÉVIA transmet tout son patrimoine à une société existante, KRAVELLE [V C. com. L. 236-1, al. 1, F01 § 1]. Elle est dissoute sans être liquidée et son actif et son passif passent à KRAVELLE à titre universel, dans l'état où ils se trouvent le 1er avril 2027 : le terrain et l'usine de Villaines-la-Juhel, les lignes de moulage, les stocks, les créances, la trésorerie, l'emprunt et les dettes sont transmis ensemble, sans cession élément par élément [V C. com. L. 236-3, I, F01 § 1]. KRAVELLE augmente son capital pour rémunérer GALDERIC Participations et M. BARDOUIL, qui deviennent ses associés à ce titre ; elle ne peut recevoir ses propres actions pour les 1 500 actions MOULÉVIA qu'elle détient, qui ne sont pas échangées et seront annulées (fusion-renonciation) [V L. 236-3, II, 1°, F01 § 5.1].
- *Condition d'une absorption sans émission d'actions (0,5 pt).* La voie suivie pour la cartonnerie est celle de la fusion simplifiée (ou de la dissolution d'une filiale dont toutes les actions sont réunies dans une seule main) : elle suppose que l'absorbante détienne en permanence **la totalité** des actions de l'absorbée, ou qu'une même société détienne en permanence la totalité du capital de l'absorbante et de l'absorbée ; les actions de l'absorbée ne sont alors pas échangées et l'absorbante n'émet aucune action [V C. com. L. 236-11 et L. 236-3, II, F01 § 1].
- *Pourquoi elle est fermée ici (0,5 pt).* KRAVELLE ne détient que 15 % de MOULÉVIA, et GALDERIC Participations ne détient ni la totalité de MOULÉVIA (70 %) ni celle de KRAVELLE (80 %) : M. BARDOUIL et les associés minoritaires de KRAVELLE ne sont pas les mêmes, dans les mêmes proportions, des deux côtés. Les actions MOULÉVIA détenues par GALDERIC et par M. BARDOUIL doivent donc être échangées contre des actions KRAVELLE nouvelles [V F01 § 4, fusion de deux filiales d'une même holding qui ne les détient pas en totalité]. L'appartenance au même groupe familial n'y change rien.
- *Texte comptable (0,25 pt).* L'opération est enregistrée dans les comptes individuels des deux sociétés selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié) [V PCG art. 710-1 et 710-2, F01 § 1]. Le contenu juridique du traité n'est pas à examiner.

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions et agrément (0,75 pt).* KRAVELLE et MOULÉVIA sont passibles de l'IS [V CGI art. 210 C-1, F02 § 1]. MOULÉVIA transmet l'ensemble de son patrimoine, au moment de sa dissolution sans liquidation, à une société préexistante, en échange d'actions KRAVELLE attribuées à ses associés, sans soulte (la limite de 10 % du nominal des titres attribués est respectée) [V CGI art. 210-0 A, I, 1° a, F02 § 1] ; la renonciation de KRAVELLE à recevoir ses propres actions ne fait pas sortir l'opération de la définition [V même art., I, 3°]. Le motif économique (emballage complet pour les clients communs, achats communs de papiers de récupération) écarte la présomption de fraude ou d'évasion fiscales [V même art., III]. Pour une fusion, le régime de faveur s'applique **sans agrément**, sauf option pour le droit commun [V BOI-IS-FUS-10-10-10 § 10 et 20, F02 § 1] ; un agrément ne serait nécessaire que pour transférer des déficits [V CGI art. 209, II, F02 § 3], et MOULÉVIA n'en a pas (annexe 2.2).
- *Conséquences pour MOULÉVIA (0,75 pt).*
  - La plus-value latente du terrain (1 100 000 – 220 000 = **880 000 €**) **n'est pas imposée** [V CGI art. 210 A-1, F02 § 2].
  - Le résultat du 1er janvier au 31 mars 2027 (150 000 €) est imposé immédiatement ; l'impôt figure déjà dans les dettes fiscales [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2].
  - Les **amortissements dérogatoires** (80 000 €), dont l'imposition est différée, ne sont pas imposés chez MOULÉVIA, à condition d'être reconstitués chez KRAVELLE et réintégrés dans les mêmes conditions [V BOI-IS-FUS-30-20 § 10, F02 § 1 et § 2].
  - La **subvention d'investissement** non encore rapportée (120 000 €) serait imposée chez MOULÉVIA sans option ; le traité exerce l'option qui en transfère l'imposition à KRAVELLE [V CGI art. 42 septies ; BOI-IS-FUS-10-20-30 § 360 et 380, F02 § 2].
- *Engagements de KRAVELLE (0,5 pt)* [V CGI art. 210 A-3, F02 § 4] :
  - reprendre à son passif les amortissements dérogatoires (provisions dont l'imposition est différée) et les réintégrer comme MOULÉVIA l'aurait fait (a) ; réintégrer la subvention au rythme du plan d'amortissement de la ligne de moulage suivi par MOULÉVIA, soit 20 000 € par an pendant les six années restantes [V BOI-IS-FUS-10-20-40-10 § 180, F02 § 2] ;
  - calculer la plus-value d'une cession future du terrain d'après sa valeur fiscale chez MOULÉVIA, 220 000 € (c) : c'est pourquoi un impôt latent est attaché à sa plus-value ;
  - biens amortissables et stocks repris à leur valeur comptable, égale à leur valeur fiscale : aucune plus-value à réintégrer, les amortissements se poursuivent sur les valeurs de MOULÉVIA (d et e sans objet) [V F02 § 2 ter].
- *Mali (0,5 pt).* Le **mali technique** (99 000 €, question 2.7) ne peut donner lieu à aucune déduction ultérieure : une dépréciation ou sa sortie avec le terrain seraient réintégrées [V CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 130, F02 § 2 ter]. Le **vrai mali** (78 000 €) porte sur des titres de participation détenus depuis plus de deux ans (2021), achetés dans des conditions normales, pour lesquels l'actif net réel reçu (408 € par action) est inférieur au prix payé (460 €) : c'est une **moins-value à long terme**, qui ne s'impute que sur des plus-values à long terme de la même catégorie [V BOI-IS-FUS-10-50-20 § 50 et 60 ; CGI art. 219, I-a quinquies, F02 § 2 ter]. KRAVELLE n'en réalisant aucune en 2027 (annexe 2.6), la charge est réintégrée, sans économie d'impôt.

---

### 2.3 Contrôle, sens et base d'évaluation (2 pts)

- *Contrôle commun (0,75 pt).* GALDERIC Participations détient 80 % des actions et des voix de KRAVELLE et 70 % de celles de MOULÉVIA, sans pacte ni droit particulier au profit des minoritaires : elle contrôle les deux sociétés de manière exclusive [V PCG art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. Les deux sociétés participantes sont donc **sous le contrôle commun d'une même entité mère** [V art. 741-1, F01 § 2.1 et § 4]. Le contrôle s'apprécie entre personnes morales : c'est GALDERIC, et non la famille TRÉMAUDAN, qui est retenue. Les 15 % que KRAVELLE détient dans MOULÉVIA ne lui en donnent pas le contrôle et ne changent pas l'analyse.
- *Base d'évaluation et sens (0,75 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable**, que l'opération soit réalisée à l'endroit ou à l'envers [V art. 743-1, cas (1) et (2), F01 § 2.3] : le sens n'a pas à être déterminé pour choisir la base. (Il est d'ailleurs à l'endroit : GALDERIC, actionnaire principal de KRAVELLE, en garde le contrôle avec 80,62 % du capital, question 2.4.) KRAVELLE reprend chaque élément pour sa valeur dans les comptes de MOULÉVIA [V art. 744-2, F01 § 3.2] ; les valeurs réelles ne servent qu'à la parité et au mali technique [V art. 740-1, F01 § 1].
- *Sans contrôle commun (0,5 pt).* Si les deux sociétés n'étaient pas contrôlées par une même société (et qu'aucune ne contrôlait l'autre), l'opération serait sous **contrôle distinct** et le sens deviendrait déterminant : à l'endroit, apports à la **valeur réelle** (chaque élément pour sa valeur réelle, impôts différés passifs compris) ; à l'envers, valeur comptable [V art. 743-1, cas (3) et (4), art. 744-1, F01 § 2.3 et § 3.1]. À la valeur réelle, la quote-part d'actif net reçue comprendrait déjà la plus-value du terrain nette d'impôt (15 % × 4 080 000 = 612 000 €) : l'écart avec les titres (690 000 €) serait **en totalité un vrai mali** de 78 000 €, sans mali technique [V F01 § 5.3, mali d'une fusion évaluée à la valeur réelle].

---

### 2.4 Parité, actions émises, répartition du capital et équité (3 pts)

- *Valeurs unitaires et parité (0,75 pt).* KRAVELLE : 9 600 000 / 20 000 = **480 €** ; MOULÉVIA : 4 080 000 / 10 000 = **408 €**. Parité exacte : 408 / 480 = **17 / 20** (0,85 action KRAVELLE par action MOULÉVIA) [V méthode du corrigé du sujet zéro, F01 § 4]. C'est celle du traité, qui n'a donc besoin d'aucune soulte.
- *Actions à rémunérer et à émettre (0,75 pt).* KRAVELLE renonçant pour ses 1 500 actions, 10 000 – 1 500 = **8 500** actions MOULÉVIA sont à rémunérer. Actions KRAVELLE à émettre : 8 500 × 17 / 20 = **7 225** ; augmentation de capital : 7 225 × 100 = **722 500 €**, capital porté à 2 722 500 € [F01 § 4 et § 5.1]. GALDERIC reçoit 7 000 × 17 / 20 = 5 950 actions et M. BARDOUIL 1 500 × 17 / 20 = 1 275 actions, sans rompu.
- *Répartition du capital de KRAVELLE (0,75 pt).*

| Associé | Avant : actions | Avant : % | Après : actions | Après : % |
|---|---:|---:|---:|---:|
| GALDERIC Participations | 16 000 | 80,00 % | 21 950 | **80,62 %** |
| Salariés et famille TRÉMAUDAN | 4 000 | 20,00 % | 4 000 | **14,69 %** |
| M. BARDOUIL | – | – | 1 275 | **4,68 %** |
| **Total** | **20 000** | **100 %** | **27 225** | **100 %** |

  (La somme des pourcentages arrondis fait 99,99 %.) GALDERIC garde le contrôle exclusif de KRAVELLE.
- *Équité (0,75 pt).* Après l'opération, KRAVELLE vaut 9 600 000 – 612 000 (participation annulée, déjà comprise dans sa valeur) + 4 080 000 (patrimoine reçu) = **13 068 000 €** pour 27 225 actions, soit **480 €** par action : la valeur de l'action est inchangée.
  - M. BARDOUIL : 1 275 × 480 = **612 000 €** = 1 500 × 408 ;
  - GALDERIC : avant, 16 000 × 480 + 7 000 × 408 = 7 680 000 + 2 856 000 = **10 536 000 €** ; après, 21 950 × 480 = **10 536 000 €** ;
  - salariés et famille : 4 000 × 480 = 1 920 000 € avant et après ; leur pourcentage baisse, pas la valeur de leurs actions.

  La parité exacte, sans soulte, ne transfère aucune valeur entre associés [V F01 § 4, équité].

---

### 2.5 Proposition de M. BARDOUIL : soulte au-delà du plafond (2,5 pts)

- *Soulte qui égalise les valeurs (0,5 pt).* Avec 4 actions KRAVELLE pour 5 actions MOULÉVIA, chaque action MOULÉVIA reçoit 4/5 × 480 = 384 € en actions ; soulte : 408 – 384 = **24 €** par action MOULÉVIA rémunérée (120 € par lot de 5), soit 8 500 × 24 = **204 000 €** (GALDERIC 168 000 €, M. BARDOUIL 36 000 €). KRAVELLE émettrait 8 500 × 4/5 = **6 800** actions.
- *Contrainte légale (0,5 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 6 800 × 100 = **68 000 €**. 204 000 € > 68 000 € : la soulte est **illégale** et la proposition ne peut être retenue en l'état. Le plafond se calcule sur le nominal des actions KRAVELLE remises, non sur celui des actions MOULÉVIA.
- *Conséquences fiscales (0,5 pt).* Une soulte supérieure à 10 % du nominal des titres attribués fait sortir l'opération de la définition fiscale de la fusion : le régime de faveur serait perdu et MOULÉVIA imposée notamment sur la plus-value du terrain [V CGI art. 210-0 A, I, 1° a, F02 § 1]. Pour M. BARDOUIL, la soulte (36 000 €) dépasserait 10 % du nominal des titres reçus (10 % × 1 200 × 100 = 12 000 €) : il perdrait le traitement qui exclut l'imposition de la plus-value au titre de l'année de l'échange [V CGI art. 150-0 B, al. 1 et 3, F02 § 2 quater].
- *Soulte ramenée au plafond (0,5 pt).* Avec 68 000 €, soit 8 € par action, chaque action MOULÉVIA recevrait 384 + 8 = 392 € au lieu de 408 € : à la valeur de 480 € de l'action KRAVELLE, il manquerait **16 €** par action, **136 000 €** au total, dont **24 000 €** pour M. BARDOUIL et 112 000 € pour GALDERIC. Cette valeur resterait dans KRAVELLE et profiterait à tous ses associés après l'opération : GALDERIC, présente des deux côtés, en récupérerait l'essentiel ; M. BARDOUIL supporterait la perte, au profit notamment des salariés et de la famille [V F01 § 4, équité de la soulte pour les minoritaires].
- *Conseil (0,5 pt).* La simplicité invoquée est illusoire : la parité exacte de 17 pour 20 donne déjà un nombre entier d'actions à chaque associé (5 950 et 1 275), sans rompu ni décaissement. Conseiller de **conserver la parité du traité, sans soulte** : elle respecte la loi, préserve le régime de faveur et le traitement fiscal de l'échange pour M. BARDOUIL, et ne transfère aucune valeur ; elle évite aussi à KRAVELLE de verser 204 000 € de trésorerie.

---

### 2.6 Apports, quotes-parts et prime (2 pts)

- *Valeur globale et composition (1 pt).* À la valeur comptable, KRAVELLE reprend les valeurs brutes, les amortissements et les dépréciations de MOULÉVIA [V art. 744-2 ; BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2] :

| Éléments apportés | Valeur brute | Amortissements et dépréciations | Valeur d'apport |
|---|---:|---:|---:|
| Terrain du site | 220 000 | | 220 000 |
| Constructions (usine de moulage) | 2 000 000 | 800 000 | 1 200 000 |
| Installations techniques et matériel industriel | 3 000 000 | 1 500 000 | 1 500 000 |
| Matières premières | 190 000 | | 190 000 |
| Produits finis | 300 000 | 25 000 | 275 000 |
| Clients | 720 000 | 35 000 | 685 000 |
| Disponibilités | 560 000 | | 560 000 |
| Total de l'actif apporté | 6 990 000 | 2 360 000 | 4 630 000 |
| Dettes prises en charge (emprunt 620 000, fournisseurs 340 000, dettes fiscales et sociales 250 000) | | | – 1 210 000 |
| **Actif net apporté** | | | **3 420 000** |

  L'actif net apporté égale les capitaux propres de MOULÉVIA (500 000 + 50 000 + 2 520 000 + 150 000 + 120 000 + 80 000). La subvention d'investissement et les amortissements dérogatoires, qui sont des capitaux propres, y sont compris ; ils seront reconstitués par prélèvement sur la prime (question 2.10) [V PCG art. 214-8 et 313-1, F01 § 8]. Aucune plus-value n'est inscrite.
- *Quotes-parts et prime (0,75 pt).* Quote-part rémunérée (85 %) : 3 420 000 × 8 500 / 10 000 = **2 907 000 €** ; quote-part non rémunérée (KRAVELLE, 15 %) : **513 000 €** [V F01 § 5.1]. Prime de fusion avant écritures complémentaires : 2 907 000 – 722 500 = **2 184 500 €** [V F01 § 4].
- *Rapprochement (0,25 pt).* 3 420 000 (actif net comptable) + 880 000 (plus-value du terrain) – 220 000 (impôt latent, 25 %) = **4 080 000 €**, valeur retenue par le traité ; aucun fonds commercial (annexe 2.3).

---

### 2.7 Mali de fusion (3 pts)

**a) Mali (0,75 pt)**

| Élément | Montant |
|---|---:|
| Valeur comptable des 1 500 actions MOULÉVIA (non dépréciées) | 690 000 |
| Quote-part de l'actif net comptable reçu (15 % × 3 420 000) | – 513 000 |
| **Mali** | **177 000** |

La quote-part d'actif net reçue, à hauteur de la participation, est inférieure à la valeur comptable des titres : l'écart négatif est un mali [V PCG art. 745-3, F01 § 5.3 ; annexe 2.5].

**b) Mali technique et vrai mali (1,25 pt)**

- *Mali technique (0,75 pt).* Quote-part de KRAVELLE dans la plus-value latente du terrain, déduction faite de l'impôt latent, passif que MOULÉVIA n'a pas comptabilisé faute d'obligation (seul passif non comptabilisé retenu par la convention de l'annexe 2.3 : aucun impôt latent sur la subvention ni sur les dérogatoires) : 15 % × (880 000 – 220 000) = 15 % × 660 000 = **99 000 €** [V art. 745-4, F01 § 5.3 et § 5.4]. L'impôt latent se justifie par le régime de faveur : la valeur fiscale de 220 000 € étant conservée, une cession du terrain serait imposée sur toute la plus-value (question 2.2).
- *Vrai mali (0,5 pt).* 177 000 – 99 000 = **78 000 €**. Vérification : 1 500 × (460 – 408) = **78 000 €** : c'est l'excédent du prix payé en 2021 sur la valeur actuelle des actions, qui comprend déjà la plus-value du terrain nette d'impôt ; il représente la dépréciation de la participation nécessaire au 1er avril 2027, que l'abandon du projet de seconde ligne a rendue définitive, et va dans le **résultat financier** de 2027 [V art. 745-4, F01 § 5.3].

**c) Affectation et traitement au 31 décembre 2027 (1 pt)**

- *Affectation (0,5 pt).* Quote-part de KRAVELLE dans la plus-value du terrain, avant impôt pour cet actif conservé (annexe 2.5) : 15 % × 880 000 = **132 000 €**. Le mali technique (99 000 €) lui est inférieur, l'impôt latent ayant été déduit : il est réparti au prorata des plus-values latentes ; le terrain étant le seul actif concerné, il reçoit **la totalité des 99 000 €** [V art. 745-5, F01 § 5.4, assiette de l'affectation].
- *Compte (0,25 pt).* **2187 Mali de fusion sur actifs corporels** (terrain) [V art. 745-6, F01 § 5.4].
- *Au 31 décembre 2027 (0,25 pt).* Le mali suit les règles du terrain, qui n'est pas amorti : il n'est pas amorti non plus. La valeur actuelle du terrain dépassant sa valeur nette comptable augmentée du mali (220 000 + 99 000 = 319 000 €) (annexe 2.6), aucune dépréciation n'est à constater : **aucune écriture** [V art. 745-7 et 745-8, F01 § 5.5].

---

### 2.8 Écritures de base au 1er avril 2027 (3 pts)

**a) KRAVELLE (1,75 pt)**

**F1 — Augmentation de capital (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (85 % × 3 420 000) | 2 907 000 | |
| 101 Capital (7 225 actions × 100 €) | | 722 500 |
| 1042 Primes de fusion | | 2 184 500 |

**F2 — Réception du patrimoine de MOULÉVIA aux valeurs comptables (1,25 pt)** : valeurs brutes, amortissements et dépréciations distingués (0,75) ; dettes et 4561 crédité de l'actif net entier (0,5). Ni la subvention ni les amortissements dérogatoires n'y figurent (question 2.10).

| Compte | Débit | Crédit |
|---|---:|---:|
| 2115 Terrains bâtis (site de Villaines-la-Juhel) | 220 000 | |
| 2131 Bâtiments (usine de moulage) | 2 000 000 | |
| 2154 Matériels industriels | 3 000 000 | |
| 31 Matières premières et fournitures | 190 000 | |
| 355 Produits finis | 300 000 | |
| 411 Clients | 720 000 | |
| 512 Banques | 560 000 | |
| 2813 Amortissements des constructions | | 800 000 |
| 2815 Amortissements des installations, matériel et outillage industriels | | 1 500 000 |
| 395 Dépréciations des stocks de produits | | 25 000 |
| 491 Dépréciations des comptes de clients | | 35 000 |
| 164 Emprunts auprès des établissements de crédit | | 620 000 |
| 401 Fournisseurs | | 340 000 |
| 44 État et autres collectivités publiques (dettes fiscales et sociales) | | 250 000 |
| 4561 Associés – Comptes d'apport en société | | 3 420 000 |
| **Total** | **6 990 000** | **6 990 000** |

Après F1, F2 et l'annulation des titres (F7, question 2.9), le compte 4561 est soldé.

**b) MOULÉVIA (1,25 pt)**

**F3 — Transmission de l'actif et du passif (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – KRAVELLE (apport) | 3 420 000 | |
| 2813 Amortissements des constructions | 800 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 1 500 000 | |
| 395 Dépréciations des stocks de produits | 25 000 | |
| 491 Dépréciations des comptes de clients | 35 000 | |
| 164 Emprunts auprès des établissements de crédit | 620 000 | |
| 401 Fournisseurs | 340 000 | |
| 44 État et autres collectivités publiques | 250 000 | |
| 2115 Terrains bâtis | | 220 000 |
| 2131 Bâtiments | | 2 000 000 |
| 2154 Matériels industriels | | 3 000 000 |
| 31 Matières premières et fournitures | | 190 000 |
| 355 Produits finis | | 300 000 |
| 411 Clients | | 720 000 |
| 512 Banques | | 560 000 |
| **Total** | **6 990 000** | **6 990 000** |

À la valeur comptable, la créance sur KRAVELLE égale l'actif net transmis : MOULÉVIA ne constate aucun résultat.

**F4 — Droits des associés (0,25 pt)** : tous les capitaux propres, subvention et dérogatoires compris, répartis à 70 %, 15 % et 15 %.

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 500 000 | |
| 1061 Réserve légale | 50 000 | |
| 1068 Autres réserves | 2 520 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 31/03/2027) | 150 000 | |
| 131 Subventions d'investissement octroyées | 200 000 | |
| 145 Amortissements dérogatoires | 80 000 | |
| 139 Subventions d'investissement inscrites au compte de résultat | | 80 000 |
| 456 Associés – Opérations sur le capital (GALDERIC Participations, 70 %) | | 2 394 000 |
| 456 Associés – Opérations sur le capital (KRAVELLE, 15 %) | | 513 000 |
| 456 Associés – Opérations sur le capital (M. BARDOUIL, 15 %) | | 513 000 |
| **Total** | **3 500 000** | **3 500 000** |

**F5 — Règlement des droits par KRAVELLE (0,25 pt).** GALDERIC reçoit 5 950 actions KRAVELLE et M. BARDOUIL 1 275 ; KRAVELLE renonce à recevoir des actions pour sa part.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (GALDERIC Participations) | 2 394 000 | |
| 456 Associés – Opérations sur le capital (KRAVELLE) | 513 000 | |
| 456 Associés – Opérations sur le capital (M. BARDOUIL) | 513 000 | |
| 467 Divers comptes débiteurs et produits à recevoir – KRAVELLE (apport) | | 3 420 000 |

Après F3 à F5, aucun compte de MOULÉVIA ne présente de solde.

---

### 2.9 Vrai mali et annulation des actions MOULÉVIA chez KRAVELLE (2 pts)

*Justification (0,5 pt).* Le vrai mali n'a aucune contrepartie dans les biens reçus : c'est une perte de valeur de la participation, constatée d'abord comme une dépréciation des titres, en charge financière (convention de l'annexe 2.6). Le mali technique, lui, n'est pas une charge : il représente la part de la plus-value du terrain payée en 2021 et effectivement reçue, que la valeur comptable ne fait pas apparaître ; il est inscrit à l'actif et suivra le terrain. Les titres sont ensuite annulés pour leur valeur nette contre la quote-part non rémunérée de l'apport [V art. 745-4 et 745-6, F01 § 5.3, § 5.4 et § 9].

**F6 — Dépréciation des titres à la date de la fusion (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 6866 Dotations pour dépréciation des éléments financiers (1 500 × (460 – 408)) | 78 000 | |
| 2961 Dépréciations des titres de participation (MOULÉVIA) | | 78 000 |

**F7 — Annulation des 1 500 actions MOULÉVIA et mali technique (1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (15 % × 3 420 000) | 513 000 | |
| 2961 Dépréciations des titres de participation (MOULÉVIA) | 78 000 | |
| 2187 Mali de fusion sur actifs corporels (terrain) | 99 000 | |
| 261 Titres de participation (1 500 actions MOULÉVIA) | | 690 000 |
| **Total** | **690 000** | **690 000** |

Le compte 4561 est soldé (débit 2 907 000 + 513 000 ; crédit 3 420 000) ; le compte 2961 aussi.

---

### 2.10 Écritures complémentaires chez KRAVELLE (2 pts)

- *Reconstitution (0,75 pt : justification 0,25, écriture 0,5).* Compris dans l'actif net apporté, la subvention et les amortissements dérogatoires ne figurent pas dans F2. Le régime de faveur oblige KRAVELLE à reprendre les dérogatoires, dont l'imposition est différée, et l'option du traité lui transfère l'imposition de la subvention (question 2.2) : elle les reconstitue à son bilan par **prélèvement sur la prime de fusion** [V corrigé du sujet zéro, p. imprimée 217 ; F01 § 8 ; F02 § 6 ; annexe 2.6]. La subvention est reconstituée pour son montant d'origine et la part déjà rapportée, ce qui permet à KRAVELLE d'en continuer la reprise au même rythme que MOULÉVIA.

**F8 — Reconstitution de la subvention et des amortissements dérogatoires**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 200 000 | |
| 139 Subventions d'investissement inscrites au compte de résultat | 80 000 | |
| 131 Subventions d'investissement octroyées (ligne de moulage) | | 200 000 |
| 145 Amortissements dérogatoires (lignes de moulage) | | 80 000 |

- *Frais (0,5 pt).* Les frais de fusion peuvent être inscrits en frais d'établissement ou imputés sur les primes de fusion [V PCG art. 212-9, F01 § 7] ; l'imputation se fait pour leur montant net d'impôt [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7 ; annexe 2.6] : 45 000 × 75 % = **33 750 €** ; l'économie d'impôt de 11 250 € diminue l'IS dû.

**F9 — Frais de l'opération**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (45 000 × 75 %) | 33 750 | |
| 444 État – Impôts sur les bénéfices (45 000 × 25 %) | 11 250 | |
| 512 Banques | | 45 000 |

- *Créance et dette réciproques (0,5 pt).* KRAVELLE a reçu de MOULÉVIA une dette fournisseur de 60 000 € envers elle-même, alors qu'elle détient la créance correspondante : réunissant les qualités de créancière et de débitrice, elle les éteint par **confusion** [V C. civ. art. 1349, F01 § 8].

**F10 — Extinction de la créance et de la dette réciproques**

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de MOULÉVIA envers KRAVELLE) | 60 000 | |
| 411 Clients (créance de KRAVELLE sur MOULÉVIA) | | 60 000 |

- *Prime de fusion finale (0,25 pt).* 2 184 500 – 200 000 – 33 750 = **1 950 750 €**.

---

### 2.11 Note à Mme TRÉMAUDAN, présidente de KRAVELLE (1 pt)

**Capitaux propres de KRAVELLE (0,5 pt)**

| Poste | 31/03/2027 | Effet de l'opération | 01/04/2027 |
|---|---:|---:|---:|
| Capital (actions de 100 €) | 2 000 000 | + 722 500 | 2 722 500 |
| Primes de fusion | 0 | + 2 184 500 – 200 000 – 33 750 | 1 950 750 |
| Réserve légale | 200 000 | | 200 000 |
| Autres réserves | 3 300 000 | | 3 300 000 |
| Résultat de l'exercice en cours | 210 000 | – 78 000 (vrai mali) | 132 000 |
| Subvention d'investissement (200 000 – 80 000) | 0 | + 120 000 | 120 000 |
| Amortissements dérogatoires | 0 | + 80 000 | 80 000 |
| **Capitaux propres** | **5 710 000** | **+ 2 795 250** | **8 505 250** |

Rapprochement : 2 907 000 (apport rémunéré) – 33 750 (frais nets) – 78 000 (vrai mali) = + 2 795 250 €.

**Enjeux (0,5 pt)**
- *GALDERIC Participations* : elle garde le contrôle exclusif de KRAVELLE (80,62 %) et la valeur de ses droits (10 536 000 €) ; elle détient désormais l'activité de moulage à travers KRAVELLE.
- *M. BARDOUIL* : il devient associé minoritaire de KRAVELLE (1 275 actions, 4,68 %) et retrouve exactement la valeur de ses actions MOULÉVIA (612 000 €), sans soulte ni imposition au titre de l'échange en 2027 ; il perd en revanche la place d'associé à 15 % qu'il avait dans MOULÉVIA.
- *Administration fiscale* : aucune imposition de la plus-value du terrain en 2027, mais KRAVELLE conserve la valeur fiscale de 220 000 € pour une cession future ; le mali technique (99 000 €) ne sera jamais déductible et le vrai mali (78 000 €) est réintégré en 2027 ; KRAVELLE réintégrera la subvention (20 000 € par an) et les dérogatoires comme MOULÉVIA l'aurait fait.
- *Créanciers de MOULÉVIA* : leur débiteur devient KRAVELLE, qui reprend l'emprunt, les dettes fournisseurs et les dettes fiscales et sociales, avec des capitaux propres de 8 505 250 € et un patrimoine plus large ; la dette envers KRAVELLE disparaît par confusion.

---

### Réponses tolérées
- **2.1** : réponse fondée sur la seule dissolution d'une filiale détenue en totalité (ou sur la seule fusion simplifiée), si la condition de détention de toutes les actions est appliquée au cas : item accordé.
- **2.2** : régime présenté comme une « option » du traité, si les conditions sont vérifiées et l'absence d'agrément justifiée : accordé ; vrai mali présenté comme une moins-value à long terme non déductible sans le détail de la règle d'imputation : accordé.
- **2.3** : hypothèse du contrôle distinct limitée à la base d'évaluation (valeur réelle à l'endroit, valeur comptable à l'envers), sans l'analyse du mali : item accordé pour moitié.
- **2.4** : parité exacte en décimal (0,85) si les 7 225 actions sont exactes ; pourcentages arrondis à une décimale (80,6 %, 14,7 %, 4,7 %) ; équité vérifiée associé par associé sans la valeur globale de KRAVELLE après l'opération : item accordé pour moitié.
- **2.5** : perte de M. BARDOUIL calculée à la valeur de l'action KRAVELLE après l'opération (13 000 000 / 26 800 = 485,07 € ; il recevrait 1 200 × 485,07 + 12 000 = 594 090 €, soit une perte nette d'environ 17 910 €), à la place du calcul à 480 € demandé : accordé ; conseil d'élever le nominal des actions KRAVELLE par incorporation de réserves pour relever le plafond, si le candidat constate qu'il faudrait le tripler (10 % × 6 800 × 300 = 204 000 €), donc incorporer 20 000 × 200 = 4 000 000 € de réserves, plus que KRAVELLE n'en a (3 500 000 €), et que la parité exacte reste la solution : accordé.
- **2.6 et 2.10** : subvention et dérogatoires repris directement dans F2, avec un actif net apporté diminué d'autant (3 220 000 €), si les conséquences sont cohérentes (quote-part rémunérée 2 737 000 €, prime 2 014 500 €, quote-part non rémunérée 483 000 €, mali 207 000 €, vrai mali 108 000 €) : méthode tolérée, non de référence [F01 § 8] ; l'item « valeur globale » n'est alors pas accordé.
- **2.7 c** : affectation présentée sans la comparaison à 132 000 €, si le candidat indique que le terrain est le seul actif porteur de plus-value : item « affectation » accordé pour moitié.
- **2.8** : terrain en 211 ou 2111 ; matériel en 2151 ; dettes fiscales et sociales réparties entre 43 et 44 ; F4 et F5 réunies ; autres comptes de tiers cohérents chez MOULÉVIA.
- **2.9** : vrai mali passé directement en 6866 dans l'écriture d'annulation (4561 513 000, 6866 78 000, 2187 99 000 au débit, 261 690 000 au crédit), présentation abrégée admise par la fiche : F6 et F7 accordées si la charge est qualifiée de dépréciation financière.
- **2.10** : subvention reconstituée pour son seul montant net (1042 / 131 pour 120 000 €), si la poursuite de la reprise annuelle est mentionnée ; confusion passée dans F2 (créance de 60 000 € non reprise et dette fournisseurs reçue pour 280 000 €), si elle est justifiée.
- **2.11** : capitaux propres présentés avant l'imputation des frais (8 539 000 €) si l'écart est expliqué.

### Erreurs fréquentes (rapports du jury)
- `JUR-R02` Mali mal analysé : 177 000 € traités en totalité comme un mali technique ou en totalité comme une charge ; mali technique calculé sans déduire l'impôt latent (132 000 €, vrai mali 45 000 €), qui ne correspond plus à la dépréciation des titres (1 500 × (460 – 408) = 78 000 €).
- `JUR-R03` Reconstitution de la subvention et des dérogatoires oubliée : prime laissée à 2 184 500 € (ou 2 150 750 € après frais) dans la note de synthèse.
- `JUR-R01` Prime fausse : calculée sur 3 420 000 € (2 697 500 €), ou sur la valeur de MOULÉVIA (85 % × 4 080 000 – 722 500 = 2 745 500 €).
- `JUR-R05` Adaptation insuffisante à la renonciation et à la variante : 8 500 actions émises pour les 10 000 actions MOULÉVIA, répartition calculée sur 28 500 actions ; plafond de la soulte calculé sur le nominal des actions MOULÉVIA (10 % × 8 500 × 50 = 42 500 €).
- `JUR-F04` F2, F3, F4 et F7 non vérifiées (égalité des débits et des crédits).
- Propres au cas : fusion simplifiée retenue parce que les deux sociétés appartiennent au même groupe familial ; contrôle apprécié au niveau de la famille TRÉMAUDAN ; valeur réelle retenue parce que M. BARDOUIL est extérieur au groupe ; plus-value du terrain inscrite dans F2 ; constructions et matériel repris pour leur valeur nette sans leurs amortissements ; mali technique amorti ; soulte de 204 000 € jugée légale parce qu'elle représente moins de 10 % de la valeur de MOULÉVIA ; créance et dette réciproques maintenues au bilan de KRAVELLE ; frais imputés pour leur montant brut.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I et II 1°), L. 236-11 ; PCG art. 710-1, 710-2, 740-1 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, pas d'échange des actions détenues par l'absorbante, fusion simplifiée réservée à la détention de toutes les actions, champ du titre VII, parité calculée sur les valeurs fournies | [V] relus le 30/12/2026 ; PCG p. 81-82 | F01 § 1, § 4 et § 5.1 |
| PCG art. 741-1, 741-2, 743-1, 744-1, 744-2 ; recueil ANC 2026 p. 390-396 ; BOI-IS-FUS-10-20-40-20 § 170-180 | Contrôle commun de deux filiales d'une même mère, valeur comptable quel que soit le sens, valeur réelle sous contrôle distinct à l'endroit, reprise des valeurs brutes, amortissements et dépréciations | [V] p. 82-85 | F01 § 2, § 3 et § 4 |
| PCG art. 745-3 à 745-8 ; recueil ANC p. 397-399 | Mali, mali technique après déduction d'un passif non comptabilisé, vrai mali en résultat financier, affectation au prorata sur la plus-value brute d'un actif conservé, compte 2187, suivi ; mali d'une fusion à la valeur réelle | [V] p. 86-87 | F01 § 5.3 à § 5.5 et § 9 |
| PCG art. 212-9, 214-8, 313-1 ; avis CU CNC n° 2000-D ; corrigé du sujet zéro ; C. civ. art. 1349 | Frais imputés sur la prime nets d'impôt ; provisions réglementées en capitaux propres et reconstitution sur la prime ; confusion des créances réciproques | [V] p. 15-16, 24, 32 ; recueil p. 103 ; p. imprimée 217 | F01 § 7 et § 8 |
| CGI art. 210 C-1, 210-0 A (I 1° a, I 3° et III), 209 II, 210 A-1, 210 A-2, 210 A-3 ; BOI-IS-FUS-10-10-10 § 10 et 20 ; BOI-IS-FUS-10-20-30 § 210, 330, 360 et 380 ; BOI-IS-FUS-30-20 § 10 ; BOI-IS-FUS-10-20-40-10 § 180 | Conditions du régime de faveur sans agrément, soulte, renonciation, plus-value non imposée, résultat de la période, dérogatoires reconstitués, option pour la subvention, engagements | [V] 210 A relu le 30/12/2026 | F02 § 1, § 2, § 3 et § 4 |
| CGI art. 210 A-1, al. 3 ; BOI-IS-FUS-10-50-20 § 50, 60 et 130 ; CGI art. 219, I-a quinquies | Mali technique sans déduction ultérieure ; vrai mali : moins-value à long terme sur titres de participation | [V] | F02 § 2 ter |
| CGI art. 150-0 B | Échange de titres d'un associé personne physique lors d'une fusion, condition de soulte | [V] | F02 § 2 quater |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 SA sous deux des trois seuils ; société d'économie mixte locale tenue de désigner un commissaire aux comptes ; fin du mandat ; six exercices ; pas de suppléant | `3.1.b` Nomination et cessation | 2 |
| 3.2 Normes applicables ; élaboration et homologation des NEP ; H2A, CNCC, compagnies régionales | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.3 Reconstitution et tenue du registre des immobilisations : autorévision sans sauvegarde ; refus ; solution | `3.1.c` Principes déontologiques | 2 |
| 3.4 Norme relative à l'intervention d'un expert ; fournisseur des compresseurs non indépendant ; ingénieur indépendant | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Responsabilité pénale (informations mensongères) ; responsabilités civile et professionnelle | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif de l'audit, assurance raisonnable ; risque d'audit et composantes ; seuil de signification | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Informations auprès des tiers ; pièces détenues par des tiers ; limitation | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Immobilisations corporelles : risques et assertions | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures ; études d'un projet abandonné ; écriture ; montant non vérifiable | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Certification avec réserve pour limitation ; autres opinions ; cas d'impossibilité | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Structure des ESRS ; conduite des affaires et pratiques de paiement ; conformité ; délai moyen | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Impacts ; chaîne de valeur amont ; exploitations agricoles ; caractéristiques qualitatives | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Qui vérifie ; acceptation ; assurance limitée ; différence avec la certification des comptes | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures ; recalcul de l'échantillon, du délai moyen et de la part payée dans le délai ; importance | `3.4.b` Démarche | 3 |
| 3.15 Avis de non-conformité, motivé ; autres avis ; cas d'une réserve ; comparaison avec l'opinion sur les comptes | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 « BIOVALDRE ne dépasse aucun seuil » (2 pts)

**Les seuils d'une société anonyme (0,5 pt)**
- **Règle** : une société anonyme est tenue de désigner au moins un commissaire aux comptes lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils suivants : **5 000 000 €** de total du bilan, **10 000 000 €** de chiffre d'affaires hors taxes, **50** salariés en moyenne au cours de l'exercice [V L. 225-218 al. 2 ; D. 225-164-1 ; D. 221-5].
- **Application** : à la clôture de 2024, de 2025 et de 2026, BIOVALDRE dépasse le seuil du **total du bilan** (7 420 000 € ; 9 260 000 € ; 9 800 000 €), mais ni celui du chiffre d'affaires (6 350 000 € en 2026) ni celui des salariés (18). M. VALLANCE se trompe donc sur les faits (un seuil est dépassé), mais pas sur la conclusion : **un seul critère** sur trois, les règles des sociétés anonymes ne lui imposeraient pas de commissaire aux comptes.

**L'obligation propre aux sociétés d'économie mixte locales (0,75 pt)**
- **Par dérogation** à la règle des sociétés anonymes, les sociétés d'économie mixte locales sont **tenues de désigner au moins un commissaire aux comptes** ; l'obligation s'étend aux sociétés qu'elles contrôlent [V CGCT L. 1524-8 al. 1-2].
- L'obligation ne dépend d'**aucun seuil** : la règle de sortie des sociétés anonymes (deux exercices sous les seuils avant l'expiration du mandat) est sans objet [S, F09 § 23]. Tant qu'elle reste une société d'économie mixte locale, BIOVALDRE ne pourra pas « se passer » de commissaire aux comptes.
- À défaut de désignation, les délibérations prises seraient nulles, sauf confirmation, [V L. 821-5] (les sanctions pénales des dirigeants ne sont pas attendues, hypothèse de l'énoncé).

**La fin du mandat et le prochain mandat (0,5 pt)**
- Le commissaire aux comptes est nommé pour **six exercices** ; ses fonctions expirent après l'assemblée qui statue sur les comptes du sixième exercice [V L. 821-44 al. 1]. Le mandat du cabinet couvre les exercices **2023 à 2028** : il expire après l'assemblée générale ordinaire de **2029**, qui approuvera les comptes de 2028. L'assemblée désignera alors un commissaire aux comptes, le cabinet ou un autre [V L. 821-40 I al. 2].
- **Pas de mandat de trois exercices** : cette faculté n'est ouverte qu'aux désignations volontaires et à celles des petits groupes [V L. 821-46] ; la désignation imposée par la loi à une société d'économie mixte locale n'est pas une désignation volontaire : le prochain mandat sera de **six exercices** [S, déduction des textes ; F09 § 51].

**Le suppléant (0,25 pt)** : un suppléant n'est obligatoire que si le titulaire est une **personne physique** ou une **société unipersonnelle** [V L. 821-40 I al. 3]. Le cabinet VAUBERNE est une société à plusieurs associés : l'absence de suppléant est régulière.

**Réponses tolérées**
- Une réponse qui ne mentionne pas les sanctions du défaut de désignation : points complets si l'obligation propre aux sociétés d'économie mixte locales est exacte.

**Erreurs fréquentes**
- Appliquer les anciens seuils de désignation, périmés (`JUR-A01`).
- S'arrêter aux règles des sociétés anonymes et conclure que la désignation est facultative (`JUR-A05`).
- Admettre un mandat de trois exercices (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 225-218 al. 2, D. 225-164-1, D. 221-5 | Seuils des sociétés anonymes | [V] | F09 § 3.3, § 27 |
| CGCT L. 1524-8 al. 1-2 | Désignation obligatoire dans une société d'économie mixte locale, par dérogation | [V] (relu le 30/12/2026) ; absence de règle de sortie : [S] | F09 § 23, § 51 |
| C. com. L. 821-5, L. 821-40 I, L. 821-44, L. 821-46 | Sanctions ; désignation ; six exercices ; faculté de trois exercices ; suppléant | [V] ; application à la société d'économie mixte locale : [S] | F09 § 3.3-3.5, § 51 |

### 3.2 Qui écrit les règles ? (1,5 pt)

**Les normes que le cabinet applique (0,5 pt)**
- Le commissaire aux comptes applique les **normes d'audit internationales adoptées par la Commission européenne**, complétées le cas échéant par des normes françaises, et, **à défaut**, les normes adoptées par la **H2A** et **homologuées par arrêté du garde des sceaux** [V L. 821-11 I].
- Aucune norme internationale n'ayant été adoptée par la Commission à ce titre, ce sont les **normes d'exercice professionnel** (NEP) homologuées qui s'appliquent [V F11 § 3.1]. S'y ajoutent le **code de déontologie**, pris par décret, et les normes de déontologie [V F10 § 1].

**Leur élaboration (0,5 pt)**
1. La H2A arrête un **programme de travail**, en tenant compte notamment des demandes du garde des sceaux, des autorités et de la **CNCC** [V L. 820-23 I-II].
2. Une **commission de normalisation** placée auprès de la H2A, où siègent deux commissaires aux comptes proposés par la CNCC, prépare le projet [V L. 820-4].
3. La **CNCC rend un avis** sur le projet, dans le délai d'un mois [V L. 820-23 IV ; R. 820-52 ; D. 820-53].
4. Le **collège de la H2A adopte** la norme [V L. 820-23 IV].
5. La norme est **homologuée par arrêté** du garde des sceaux, ce qui la rend obligatoire, puis codifiée dans la partie « Arrêtés » du Code de commerce [V L. 820-23 V ; L. 821-11 I].

**Les instances et la réponse à Mme MAUDELAIN (0,5 pt)**
- **H2A** : autorité publique indépendante ; elle inscrit les commissaires aux comptes, **adopte les normes**, définit le cadre des contrôles et prononce les sanctions [V L. 820-1 I].
- **CNCC** : établissement d'utilité publique qui représente la profession auprès des pouvoirs publics et concourt à son bon exercice ; elle **propose** des sujets et **donne un avis** sur les projets, sans pouvoir les adopter [V L. 821-12 ; L. 820-23 IV].
- **Compagnies régionales** : une par ressort de cour d'appel ; le commissaire aux comptes y est rattaché et leur président concilie les différends sur les honoraires [V L. 821-12 ; R. 821-44 ; R. 821-196].
- **Réponse** : la CNCC ne peut changer seule aucune norme ; les règles sont adoptées par une autorité publique indépendante et rendues obligatoires par le garde des sceaux. Le cabinet ne choisit pas ses règles : il applique des normes publiques.

**Réponses tolérées**
- Une présentation du processus en trois temps (projet de la H2A, avis de la CNCC, homologation) : points complets pour l'élaboration.

**Erreurs fréquentes**
- Présenter la CNCC comme l'auteur des normes, ou les normes internationales comme directement applicables (`JUR-A01`).
- Développer l'organisation interne des instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-11 I, L. 820-23, L. 820-4, R. 820-52, D. 820-53 | Hiérarchie ; programme ; commission ; avis ; adoption ; homologation | [V] | F11 § 3.1, § 3.2 |
| C. com. L. 820-1, L. 821-12, R. 821-44, R. 821-196 | H2A ; CNCC ; compagnies régionales | [V] | F09 § 3.2 |

### 3.3 Le registre des immobilisations (2 pts)

**Analyse (1,25 pt)**
- **Règles** : l'indépendance du commissaire aux comptes suppose l'absence de **risque d'autorévision**, qui le conduirait à se prononcer sur des éléments résultant de prestations fournies par **lui-même** ou par **la société à laquelle il appartient** [V code de déontologie art. 5 II ; art. 19 I 2°]. Dans une entité qui n'est pas d'intérêt public, il ne peut **accepter ni poursuivre** la certification en cas de risque d'autorévision sans mesure de sauvegarde appropriée [V L. 821-28 IV].
- **Application** : reconstituer le registre (dates de mise en service, durées, composants, amortissements), puis le tenir, revient à **établir** les montants des immobilisations et des amortissements que le cabinet certifiera, alors que ce poste est le principal de l'actif de BIOVALDRE. C'est l'autorévision à l'état pur : la remarque de M. PELTREAU (« vous n'aurez ensuite rien à vérifier ») décrit précisément ce que la certification ne peut pas être.
- **Aucune sauvegarde** ne convient : confier les travaux à une autre équipe du cabinet ne suffit pas, puisque la prestation serait fournie par la société elle-même [S, F10 § 35]. Choisir les durées d'utilisation et le découpage en composants relève en outre des **décisions de gestion** de BIOVALDRE, alors que la mission s'exerce à l'exclusion de toute immixtion dans la gestion [V L. 821-54 I].
- Que le cabinet soit aussi une société d'expertise comptable n'y change rien : le code de déontologie s'applique au commissaire aux comptes **quelle que soit la nature** des missions ou des prestations qu'il fournit [V code de déontologie art. 1er II 1°].

**Réponse du cabinet et solution (0,75 pt)**
- **Refus motivé**, adressé par écrit à M. PELTREAU, et documentation de l'analyse [V A. 821-55 § 23-30, § 41-43]. Accepter imposerait au cabinet de mettre fin à sa mission [V code de déontologie art. 5 III].
- BIOVALDRE reconstitue le registre **elle-même** (c'est ce qu'elle a fait avec une comptable intérimaire) ou le confie à un **autre professionnel**, sans lien avec le cabinet ; le cabinet le contrôle ensuite, comme tout élément des comptes [S, F10 § 35].
- Avant toute autre prestation, le cabinet vérifie qu'il pourra la réaliser et poursuivre sa mission de certification de façon indépendante [V A. 821-55 § 15].

**Réponses tolérées**
- La mention de l'apparence d'indépendance aux yeux d'un tiers objectif, raisonnable et informé, à la place de l'immixtion : points complets.

**Erreurs fréquentes**
- Admettre la prestation au motif que le cabinet est aussi expert-comptable (`JUR-A03`).
- Proposer une sauvegarde interne au cabinet (autre équipe, autre associé) (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 1er II 1°, 5 II-III, 19 I 2° ; C. com. L. 821-28 IV, L. 821-54 I | Autorévision ; interdiction hors entité d'intérêt public ; fin de mission ; non-immixtion | [V] ; application au registre des immobilisations : [S] | F10 § 3, § 5, § 17, § 35, § 43 |
| A. 821-55 § 15, § 23-30, § 41-43 | Vérification préalable ; absence de sauvegarde ; documentation | [V] | F10 § 12 |

### 3.4 La norme relative à l'intervention d'un expert (2 pts)

**La norme (0,25 pt)** : la NEP relative à l'**intervention d'un expert**.

**Ce qu'elle impose (1 pt)**
- **Recours** : le commissaire aux comptes peut faire appel à un expert de son choix lorsque des contrôles indispensables exigent une expertise dans un domaine **autre que l'audit et la comptabilité**, par exemple la valorisation d'outils de production ou l'état physique d'actifs ; il peut aussi utiliser les travaux d'un expert choisi par l'entité [V NEP expert § 01-02, § 05-06].
- **Choix** : l'expert qu'il choisit doit être **indépendant de l'entité** ; il apprécie sa **compétence** (qualifications, expérience, réputation) [V § 07-08]. S'il utilise les travaux d'un expert choisi par l'entité, il vérifie son indépendance, lit ses instructions et apprécie sa compétence ; à défaut d'indépendance, il demande le recours à un autre expert [V § 09-11].
- **Travaux** : le commissaire aux comptes apprécie leur conformité aux instructions, le caractère approprié des sources, le caractère raisonnable des hypothèses et des méthodes, leur cohérence avec sa connaissance de l'entité et ses autres procédures, et la traduction des conclusions dans les comptes ; en cas d'insuffisance, il s'entretient avec la direction et l'expert, met en œuvre des procédures supplémentaires ou recourt à un autre expert [V § 12-13]. Il définit lui-même les questions qu'il pose à l'expert qu'il a choisi [S].
- **Responsabilité** : les travaux de l'expert ne sont que des **éléments collectés à l'appui des conclusions** du commissaire aux comptes [V § 14] ; l'expert l'assiste **sous sa responsabilité**, et il le fait connaître nommément à l'entité [V L. 821-60 al. 2]. Le commissaire aux comptes reste **seul responsable** de son opinion.

**Application (0,75 pt)**
- **Recours justifié** : la station de Montsûrs a une valeur nette comptable de **1 920 600 €**, soit **environ 48 fois** le seuil de signification ; une utilisation à 20 % de la capacité et une usure accélérée des compresseurs sont des indices de perte de valeur et mettent en cause leur durée d'utilisation ; le cabinet n'a pas la compétence technique nécessaire.
- **Proposition de M. PELTREAU : à écarter**. La société qui a vendu les compresseurs et qui les entretient n'est **pas indépendante** de BIOVALDRE : elle est son fournisseur, rémunérée par un contrat de maintenance, et elle apprécierait l'état de ses propres matériels et la qualité de son propre entretien ; une attestation **gratuite** renforce l'apparence de complaisance. Ses rapports de maintenance restent des documents à examiner, mais ils ne remplacent pas l'avis d'un expert indépendant.
- **M. BRISSARD** remplit les conditions : aucun lien avec BIOVALDRE, ses actionnaires ou ses fournisseurs (indépendance) ; expérience de la maintenance de stations de gaz carburant (compétence, que le cabinet documente). Le cabinet lui demande l'état des compresseurs, l'effet des démarrages à faible charge et leur durée d'utilisation restante ; il en confronte les conclusions au rapport de maintenance, aux prévisions de fréquentation de la direction et à ses autres travaux sur la valeur de la station ; il informe BIOVALDRE de son nom.

**Réponses tolérées**
- La norme désignée comme « la NEP relative au recours à un expert », si son contenu est exact : points complets pour la norme.

**Erreurs fréquentes**
- Accepter l'attestation du fournisseur des compresseurs (`JUR-A06`).
- Présenter l'expert comme responsable de l'opinion, ou se décharger sur lui (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP expert (A. 821-90) § 01-02, § 05-14 ; C. com. L. 821-60 al. 2 | Recours ; indépendance et compétence ; appréciation des travaux ; responsabilité | [V] ; fournisseur et mainteneur des compresseurs non indépendant : [S] | F11 § 25, § 37, § 53 |
| PCG art. 214-15 à 214-17 | Indices de perte de valeur | [V] | F11 § 16 |

### 3.5 « Signez sans réserve » (1,5 pt)

**La responsabilité pénale (0,75 pt)**
- Est puni de **cinq ans d'emprisonnement et de 75 000 € d'amende** le fait, pour toute personne exerçant la profession de commissaire aux comptes, de **donner ou confirmer des informations mensongères** sur la situation de la personne morale [V L. 821-9].
- **Application** : certifier sans réserve des comptes dont Mme SAULNAY sait qu'elle n'a pas pu vérifier un poste de 250 000 € (situations n° 5 et n° 6), afin de permettre le versement d'une subvention, reviendrait à affirmer, auprès des actionnaires et de la Région, une assurance qu'elle sait ne pas avoir obtenue sur ce poste ; si les travaux se révélaient non exécutés, elle aurait confirmé en connaissance de cause un actif surévalué de 250 000 €, et s'exposerait à des poursuites pour informations mensongères. La responsabilité pénale est **personnelle** : c'est l'associée signataire qui serait poursuivie ; l'infraction suppose cette connaissance [S].
- Mme SAULNAY doit maintenir la position qu'elle estime appropriée, **quelles que soient les pressions** exercées pour qu'elle modifie son jugement [V A. 821-54 § 14 ; code de déontologie art. 4]. Elle répond à M. ROUVARD que l'opinion ne dépend pas du calendrier de la subvention.

**Les responsabilités civile et professionnelle (0,75 pt)**
- **Civile** : le commissaire aux comptes est responsable, envers l'entité **et les tiers**, des conséquences dommageables de ses **fautes et négligences** [V L. 821-37 al. 1]. La Région, qui verse sa subvention au vu des comptes certifiés, ou la banque actionnaire, pourraient demander réparation d'un préjudice, en prouvant une faute, un préjudice et un lien de causalité [S, F09 § 7.1] ; l'action se prescrit par trois ans [V L. 821-38]. Elle **répare** un dommage par des dommages-intérêts.
- **Professionnelle** : une négligence grave ou un fait contraire à la probité donne lieu à des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction d'exercer, radiation, sanctions pécuniaires) [V L. 821-70 I ; L. 821-71]. Elle **sanctionne** un manquement aux devoirs de la profession.
- La responsabilité pénale **punit** une infraction définie par la loi, au nom de la collectivité ; les trois peuvent se cumuler pour les mêmes faits [S, F09 § 7].

**Réponses tolérées**
- Une réponse qui ne cite pas la prescription de l'action civile : points complets.

**Erreurs fréquentes**
- Présenter le message de l'administrateur comme une décision qui lierait le cabinet (`JUR-A01`).
- Confondre les trois responsabilités ou développer la procédure pénale (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-9 (première infraction) ; A. 821-54 § 14 ; code de déontologie art. 4 | Informations mensongères ; maintien de la position malgré les pressions | [V] ; application et caractère intentionnel : [S] | F09 § 7.3, § 32, § 37 ; F10 § 22 |
| C. com. L. 821-37, L. 821-38, L. 821-70 I, L. 821-71 | Responsabilité civile ; prescription ; sanctions professionnelles | [V] | F09 § 7.1-7.2 |

### 3.6 « À quoi sert ce surcroît de travaux ? » (1,5 pt)

**L'objectif de l'audit (0,5 pt)**
- Le commissaire aux comptes certifie que les comptes annuels sont réguliers et sincères et donnent une image fidèle ; il obtient pour cela l'**assurance raisonnable**, élevée mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'**anomalies significatives** [V NEP principes § 08-09 ; F11 § 1.1].
- Il ne vérifie pas tout : il procède par sondages et autres méthodes de sélection [V NEP éléments probants § 8]. M. PELTREAU a raison sur ce point, mais c'est justement pourquoi les travaux se concentrent là où le risque est le plus élevé.

**Le risque d'audit et ses composantes, appliqués aux immobilisations (0,5 pt)**
- **Risque d'audit** : risque d'exprimer une opinion différente de celle qu'il aurait émise s'il avait identifié toutes les anomalies significatives ; il combine le **risque d'anomalies significatives**, propre à l'entité, et le **risque de non-détection**, propre à la mission [V NEP principes § 10-12].
- **Risque inhérent élevé** : poste principal du bilan (7 880 000 € bruts) ; 2 480 000 € d'immobilisations en cours ; construction dont l'entreprise générale a été mise en liquidation ; station de Montsûrs sous-utilisée, dont la valeur et la durée des compresseurs relèvent d'estimations ; projet abandonné ; subvention de la Région dépendant des dépenses [V NEP risques § 02].
- **Risque lié au contrôle élevé** : départ de la comptable, registre non tenu depuis juin 2026 et reconstitué après la clôture par une intérimaire, suivi du chantier sans maître d'œuvre après août 2026, puis départ du responsable technique [V NEP risques § 02].

**Ramener le risque à un niveau acceptable (0,5 pt)**
- Le cabinet n'agit pas sur le risque d'anomalies significatives : il réduit le **risque de non-détection** par la **nature**, le **calendrier** et l'**étendue** de ses procédures. Plus le risque d'anomalies significatives est élevé, plus les procédures doivent être nombreuses ou probantes : c'est la raison du doublement des heures [V NEP principes § 13 ; NEP procédures § 03-13].
- Le **seuil de signification** (40 000 €) fixe ce qui est significatif : il détermine, avec un seuil de planification inférieur, la nature et l'étendue des travaux, et sert à évaluer les anomalies relevées [V NEP caractère significatif § 6-7, § 20]. Les risques des immobilisations portent sur des montants très supérieurs à ce seuil.

**Réponses tolérées**
- Une évaluation du risque lié au contrôle qui relève que le cabinet ne peut s'appuyer sur les procédures de l'entité et privilégie les procédures de substance : points complets.

**Erreurs fréquentes**
- Présenter l'audit comme un contrôle exhaustif, ou l'assurance comme absolue (`JUR-A01`).
- Réciter les définitions sans les appliquer à BIOVALDRE (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 08-13 ; NEP risques § 02 ; NEP procédures § 03-13 ; NEP éléments probants § 8 | Objectif ; assurance raisonnable ; composantes du risque ; réponse aux risques ; sondages | [V] ; application : [S] | F11 § 1.1, § 4.1, § 5, § 6.1 |
| NEP caractère significatif § 6-7, § 20 | Seuils de signification et de planification | [V] | F11 § 4.2 |

### 3.7 Interroger le liquidateur et l'ancien maître d'œuvre (1,5 pt)

**Les moyens d'action et leurs limites (0,75 pt)**
- Le commissaire aux comptes peut recueillir **toutes informations utiles** à sa mission auprès des **tiers qui ont accompli des opérations pour le compte de l'entité** [V L. 821-61 al. 2]. L'entreprise générale, représentée par son liquidateur, a construit la station pour BIOVALDRE ; le maître d'œuvre en a suivi le chantier : ce sont de tels tiers [S].
- **Objection de M. PELTREAU** : le texte ne vise ni les seuls clients ni les seuls fournisseurs actuels, mais ceux qui **ont accompli** des opérations pour l'entité ; il n'exige pas que le tiers « doive » quelque chose à l'entité. Le cabinet peut donc les interroger ; il peut aussi leur adresser une demande de confirmation, dont il maîtrise l'envoi et la réception [V NEP confirmations § 9 ; F11 § 6.3].
- **Limites** : le droit d'information ne s'étend pas à la communication des **pièces, contrats et documents** détenus par ces tiers (comptes rendus de chantier, métrés), sauf autorisation par une **décision de justice**, donnée par le président du tribunal de commerce statuant en référé [V L. 821-61 al. 2 ; D. 821-175]. Et le tiers ne peut transmettre que ce qu'il sait. Les documents détenus par BIOVALDRE (marché, situations, procès-verbaux) sont, eux, communicables sur place [V L. 821-60].

**Si le cabinet n'obtient pas d'éléments probants (0,75 pt)**
- C'est le cas : le liquidateur ne dispose d'aucun état d'avancement après août 2026 et réclame le paiement, ce qui ne prouve pas l'exécution des travaux ; l'ancien maître d'œuvre avait quitté le chantier avant ces travaux ; les ouvrages sont recouverts ; les sondages n'auront lieu qu'en mai 2027, après le rapport.
- Faute d'autre procédure possible, le cabinet ne peut vérifier ni l'**existence** ni l'**évaluation** de 250 000 € de travaux : c'est une **limitation** de l'étendue de ses travaux [V NEP rapport § 11, § 14]. Il la communique au conseil d'administration [V L. 821-63 I] et en tire les conséquences dans son opinion (question 3.10).

**Réponses tolérées**
- Une réponse qui fonde le droit du cabinet sur ses seuls pouvoirs généraux d'investigation, si les limites et la limitation sont exactes : 1,25 pt sur 1,5.

**Erreurs fréquentes**
- Admettre l'objection de M. PELTREAU, ou au contraire exiger du liquidateur la remise de ses documents sans décision de justice (`JUR-A01`).
- Considérer la réclamation du liquidateur comme une preuve de l'exécution des travaux (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61 al. 2, D. 821-175, L. 821-63 I | Pièces de l'entité ; informations auprès des tiers ; autorisation de justice ; communication | [V] ; liquidateur et maître d'œuvre comme tiers ayant accompli des opérations pour l'entité : [S] | F11 § 2, § 23.2, § 53 |
| NEP confirmations § 9 ; NEP rapport § 11, § 14 | Maîtrise de la demande ; limitation | [V] | F11 § 6.3, § 8.1 |

### 3.8 Immobilisations corporelles : risques et assertions (2 pts)

**Risques et assertions (1,5 pt : 0,25 pt par risque relié à ses assertions et justifié par les annexes, dans la limite de 1,5 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Travaux facturés et non exécutés, ou surfacturés | Situations n° 5 et n° 6 (250 000 €) sans procès-verbal ni maître d'œuvre ; entreprise en liquidation | Existence et évaluation des immobilisations en cours ; existence de la dette (obligation) |
| Dépenses sans avantages économiques futurs maintenues à l'actif | Études de Pré-en-Pail (90 000 €), projet abandonné le 14/10/2026 | Existence ; évaluation ; classification de la charge |
| Perte de valeur non constatée ; durée d'utilisation trop longue | Montsûrs utilisée à 20 %, usure accélérée des compresseurs | Évaluation et imputation |
| Dates de mise en service, durées ou composants erronés ; biens sortis non retirés | Registre non tenu depuis juin 2026, reconstitué après la clôture | Évaluation et imputation (amortissements) ; existence |
| Coûts non incorporables portés en immobilisations en cours | Honoraires, frais de suivi, dépenses de Saint-Berthevin | Évaluation (mesure) ; classification |
| Engagements de travaux et différend avec le liquidateur non décrits dans l'annexe | Marché global inachevé ; réclamation du liquidateur | Présentation : exhaustivité de l'annexe |

**Qualification (0,5 pt)** : deux risques appellent une **démarche particulière** : les situations sans procès-verbal (opération non courante, à l'issue incertaine) et la valeur de Montsûrs (estimation, avec des indices de biais de la direction qui refuse toute dépréciation) [V NEP risques § 40 ; S, application]. Pour les études de Pré-en-Pail, le risque est une erreur d'analyse, sans indice d'intention.

**Réponses tolérées**
- Le risque d'une subvention d'investissement mal reprise en résultat, relié à la mesure et à la classification : 0,25 pt.
- Le vocabulaire des flux (réalité, exhaustivité, mesure) pour les acquisitions de l'exercice, s'il est correctement employé : points complets.

**Erreurs fréquentes**
- Relier les travaux non exécutés à l'exhaustivité plutôt qu'à l'existence (`JUR-A01`).
- Lister des risques génériques sans les rattacher aux annexes (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 9 ; NEP risques § 02, § 40 | Assertions ; risque inhérent élevé | [V] ; application : [S] | F11 § 4.1, § 4.3 |
| PCG art. 211-1, 213-8 à 213-13, 214-15 à 214-17 | Actif ; coûts incorporables ; indices de perte de valeur | [V] | F11 § 16, § 20.2 |

### 3.9 Procédures, études abandonnées et montant non vérifiable (2,5 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Rapprochement du registre reconstitué avec la comptabilité** et **recalcul des amortissements** — *évaluation et imputation ; exhaustivité*.
- **Inspection des factures, contrats et procès-verbaux de réception et de mise en service** des acquisitions — *existence, droits, mesure, date de début des amortissements* [V PCG 214-12].
- **Analyse du compte d'immobilisations en cours par projet**, rapprochée des délibérations du conseil d'administration — *existence d'avantages futurs ; repérage des projets abandonnés*.
- **Contrôle des coûts incorporés** au regard des coûts directement attribuables — *mesure ; classification* [V PCG 213-8 à 213-13].
- **Recherche d'indices de perte de valeur** et comparaison de la valeur nette comptable et de la valeur actuelle, avec l'appui d'un expert pour Montsûrs — *évaluation* [V PCG 214-15 à 214-17 ; question 3.4].
- **Inspection physique** des stations et du chantier ; **demandes d'informations** aux tiers et examen des dettes envers les fournisseurs d'immobilisations — *existence ; obligations* (question 3.7).
- **Déclarations écrites** de la direction sur l'exhaustivité des informations communiquées [V F11 § 5].

**Les études de Pré-en-Pail (1 pt)**
- **Analyse** : un actif est une ressource dont l'entité attend des **avantages économiques futurs** [V PCG 211-1]. Le projet de Pré-en-Pail a été **abandonné** le 14/10/2026 et les études ne peuvent servir à aucun autre projet : elles ne se rattachent à aucune immobilisation en état de fonctionner et ne sont pas nécessaires à un actif existant [V PCG 213-10, 213-11]. Ce sont des **charges de 2026**, l'exercice où elles ont été engagées et où le projet a été abandonné [S].
- **Importance** : 90 000 / 40 000 = **2,25 fois** le seuil de signification : anomalie **significative**, que la direction a corrigée le 10/03/2027 [V NEP anomalies § 11].

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 617 | Études et recherches | 90 000 | |
| | 231 | Immobilisations corporelles en cours | | 90 000 |

  Libellé : études de faisabilité du projet de station de Pré-en-Pail, abandonné le 14/10/2026 (écriture X1, équilibrée à 90 000 €).
- **Résultat corrigé** (avant impôt, hypothèse de l'énoncé) : 310 000 − 90 000 = **220 000 €**. **Total du bilan corrigé** : 9 800 000 − 90 000 = **9 710 000 €**.

**Le montant non vérifiable (0,5 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Situations n° 5 et n° 6 non vérifiables | 130 000 + 120 000 | 250 000 |
| Rapport au seuil de signification | 250 000 / 40 000 | 6,25 |
| Part du total du bilan corrigé | 250 000 / 9 710 000 | 2,6 % |

- **Postes concernés** : à l'actif, les **immobilisations corporelles en cours** (250 000 € sur 2 390 000 € après correction, soit 10,5 %) ; au passif, les **dettes envers les fournisseurs d'immobilisations**, les situations n'ayant pas été payées.
- Si les travaux n'avaient pas été exécutés, les deux postes seraient surévalués du **même montant** : ni le résultat ni les capitaux propres ne seraient touchés [S]. La limitation est significative (6,25 fois le seuil), mais limitée à un poste identifié et chiffré.

**Réponses tolérées**
- Les études enregistrées au compte 604 ou 6226, si l'écriture est équilibrée et justifiée : points complets pour l'écriture.
- Une part du total du bilan calculée avant correction (250 000 / 9 800 000 = 2,6 %) : points complets.

**Erreurs fréquentes**
- Proposer une dépréciation des études au lieu de leur sortie de l'actif, sans justification (`JUR-A06`).
- Écriture sans libellé ou non équilibrée (`JUR-F04`).
- Corriger les situations n° 5 et n° 6 par une écriture, alors qu'aucune erreur n'est établie (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 9-10 ; NEP anomalies § 11 | Techniques ; demande de correction | [V] ; application : [S] | F11 § 6.2, § 14.1 |
| PCG art. 211-1, 213-8 à 213-13, 214-12, 214-15 à 214-17 ; liste des comptes du PCG 2026 | Actif ; coûts incorporables ; amortissement ; dépréciation ; comptes 617 et 231 | [V] ; études d'un projet abandonné en charges : [S] | F11 § 16, § 20.2, § 53 |

### 3.10 L'opinion sur les comptes de 2026 (1,5 pt)

**Opinion (0,75 pt)** : le cabinet n'a pas pu collecter d'éléments suffisants et appropriés sur l'existence et l'évaluation de **250 000 €** de travaux (question 3.7) : c'est une **limitation**. Ses incidences sont **clairement circonscrites** :
- un seul poste identifié et chiffré, 2,6 % du total du bilan corrigé, même s'il dépasse 6,25 fois le seuil de signification ;
- une incidence symétrique sur l'actif et sur les dettes, sans effet sur le résultat ni sur les capitaux propres ;
- les autres immobilisations ont pu être vérifiées (registre, Montsûrs avec l'appui de l'expert) ;
- une réserve qui expose le montant et les postes suffit à l'utilisateur pour fonder son jugement.

**Certification avec réserve pour limitation** [V NEP rapport § 11 ; F11 § 8.1-8.2].

**Pourquoi pas les autres (0,25 pt)** : ni **certification sans réserve** (limitation significative) ; ni **refus de certifier**, qui suppose des anomalies significatives non corrigées : les études de Pré-en-Pail ont été **corrigées** et n'ont pas d'effet sur l'opinion, et le maintien des situations n'est pas une anomalie établie ; ni **impossibilité de certifier** (incidences circonscrites) [V NEP rapport § 08-14 ; NEP anomalies § 14].

**Ce que le rapport expose (0,25 pt)** : la partie « Opinion » certifie les comptes **sous la réserve** décrite ; la partie « Fondement de l'opinion » en expose le motif (situations de travaux sans procès-verbal, liquidation de l'entreprise générale, ouvrages recouverts, informations des tiers et sondages postérieurs au rapport) et le montant concerné ; les motifs sont communiqués **au préalable** au conseil d'administration [V NEP rapport § 06, § 18 ; L. 821-63 I]. Le message de M. ROUVARD n'a aucune incidence sur cette opinion (question 3.5).

**Cas d'une impossibilité de certifier (0,25 pt)** : si les incidences des limitations n'avaient pas pu être circonscrites, par exemple si le registre n'avait pu être reconstitué, de sorte que ni les immobilisations brutes (7 880 000 €) ni les amortissements et le résultat n'auraient pu être vérifiés, ou si plusieurs limitations avaient touché à la fois l'actif, le résultat et les capitaux propres [V NEP rapport § 14].

**Réponses tolérées**
- Une impossibilité de certifier, si le candidat soutient que la limitation de 250 000 € touche la valeur de toute la station en construction et discute le caractère circonscrit : 0,25 pt sur 0,75 pour l'opinion.

**Erreurs fréquentes**
- Retenir un refus de certifier, qui suppose un désaccord (`JUR-A02`).
- Formuler une observation sur une limitation (`JUR-A02`).
- Faire dépendre l'opinion de la subvention de la Région (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 08-14, § 18 ; C. com. R. 821-180, L. 821-63 I | Opinions ; motifs ; communication préalable | [V] ; appréciation du caractère circonscrit : [S] | F11 § 8.1-8.3, § 53 |
| NEP anomalies § 14 | Anomalies non corrigées | [V] | F11 § 14.1 |

---

### Partie B – Durabilité (12 points)

### 3.11 Les pratiques de paiement dans les ESRS (2,5 pts)

**La structure des ESRS (1 pt)**
- Les ESRS sont adoptées par la Commission européenne par actes délégués, sur les projets de l'EFRAG ; leur version révisée (règlement délégué 2026/1563) s'applique aux exercices ouverts à compter du 01/01/2027, et peut être choisie dès 2026 [V F12 § 3.2].
- **Normes transversales** : ESRS 1 « Exigences générales » (double matérialité, chaîne de valeur, caractéristiques des informations) et ESRS 2 « Informations générales à publier » (base de préparation, gouvernance, stratégie, gestion des impacts, risques et opportunités, exigences générales sur les politiques, actions, indicateurs et cibles), appliquées **conjointement** avec les normes thématiques [V ESRS 1 (2026) § 8-10].
- **Normes thématiques** : **environnement** (changement climatique, pollution, eau, biodiversité et écosystèmes, utilisation des ressources et économie circulaire), **social** (personnel de l'entreprise, travailleurs de la chaîne de valeur, communautés affectées, consommateurs et utilisateurs finaux) et **gouvernance** (conduite des affaires) [V F12 § 3.1].
- **Domaines** : gouvernance ; stratégie ; gestion des impacts, risques et opportunités ; indicateurs et cibles [V ESRS 1 (2026) § 5].

**La place des pratiques de paiement (0,75 pt)**
- La norme sur la **conduite des affaires**, seule norme thématique de gouvernance, couvre notamment la **gestion des relations avec les fournisseurs, y compris les pratiques en matière de paiement**, en particulier les **retards de paiement aux petites et moyennes entreprises** [V norme sur la conduite des affaires (2026) § 5 b) ; ESRS 1 (2026) appendice A].
- L'**extrait de l'annexe 3.5** (version révisée de 2026, retenue par la note de méthode) montre que l'exigence relative aux pratiques de paiement vise à faire comprendre les **délais de paiement standard** de l'entreprise et ses performances de paiement ; elle demande : a) les délais standard, en jours, par grandes catégories de fournisseurs, en indiquant ceux qui s'appliquent aux PME s'ils diffèrent ; b) le **pourcentage des paiements qui respectent ces délais** ; c) le **nombre de procédures judiciaires en cours** relatives à des retards de paiement [V norme sur la conduite des affaires (2026) § 17-18].
- La comparaison de l'extrait et du tableau publié montre que BIOVALDRE reprend ces trois éléments (lignes 1, 2 et 4), mais avec un seul délai standard pour toutes les catégories, et ajoute un délai moyen que l'extrait ne demande pas.

**Conformité et délai moyen (0,75 pt)**
- **Pas de déclaration de conformité aux ESRS** : une entreprise ne se dit conforme qu'en appliquant ESRS 2 et, pour les thèmes liés à des impacts, risques et opportunités matériels, les exigences générales et thématiques, à l'issue d'une analyse de double matérialité, et en le déclarant dans sa base de préparation [V ESRS 1 (2026) § 29 ; ESRS 2 (2026) BP-1 § 4-6]. BIOVALDRE publie une seule exigence, sans cette analyse : elle peut indiquer que ses informations sont **établies en s'inspirant** de l'exigence sur les pratiques de paiement, avec sa note de méthode [S, F12 § 43].
- **Le délai moyen** n'est pas demandé par l'exigence dans sa version révisée (extrait de l'annexe 3.5) ; la version de 2023 des ESRS le prévoyait [S], d'où la précision de version de la note de méthode. Lorsque les retards de paiement aux PME sont un thème matériel, la norme prévoit que l'entreprise fournisse un **indicateur qui lui est spécifique** [V norme sur la conduite des affaires (2026) AR 10 ; ESRS 1 (2026) § 11]. Demandé par la Région, il doit être présenté avec son unité, sa méthode, ses sources et ses limites, et ne doit pas obscurcir les autres informations [V ESRS 2 (2026) § 49 ; ESRS 1 (2026) § 107-109].

**Réponses tolérées**
- Une présentation de la structure sous forme de tableau (catégorie, normes, objet) : points complets.

**Erreurs fréquentes**
- Ranger les pratiques de paiement parmi les normes sociales (`JUR-A01`).
- Développer le contenu détaillé des autres normes thématiques, ou le champ de la publication obligatoire (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 5, § 8-11, § 29, § 107-109, appendice A ; ESRS 2 (2026) BP-1, § 49 | Structure ; thèmes ; conformité ; informations spécifiques et supplémentaires | [V] ; impossibilité de se dire conforme : [S] | F12 § 3.1, § 3.3, § 17, § 38, § 43, § 50 |
| Norme sur la conduite des affaires (2026) § 5 b), § 17-18, AR 10 | Pratiques de paiement ; trois informations ; indicateur spécifique | [V] (relu le 30/12/2026) | F12 § 50 |

### 3.12 L'impact sur les exploitations agricoles (2,5 pts)

**La notion (0,75 pt)**
- **Impacts** : effets positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement [V ESRS 1 (2026) § 39].
- La **matérialité d'impact** porte sur les impacts liés aux **activités propres** de l'entreprise et à sa **chaîne de valeur en amont et en aval**, y compris par ses relations d'affaires, qui ne se limitent pas aux relations contractuelles directes [V § 38-39].
- Un impact négatif réel s'apprécie par sa **gravité** : ampleur, étendue et caractère irrémédiable [V § 40].

**Application (1 pt)**
- **Qui est affecté** : les douze exploitations agricoles sont des **fournisseurs** de BIOVALDRE, dans sa **chaîne de valeur amont**, en relation d'affaires directe ; ce sont de petites sociétés d'éleveurs.
- **Quel impact** : un **impact négatif réel**, causé par les pratiques de paiement de BIOVALDRE elle-même : factures payées en **50 jours** en moyenne pour un délai contractuel de 30 jours ; 132 factures sur 144 payées en retard (question 3.14).
- **Gravité, appréciée qualitativement** : ampleur (2 400 000 €, 60 % des montants payés, découverts bancaires, échéances d'emprunt reportées) ; étendue (toutes les exploitations, tous les mois) ; caractère irrémédiable possible, la fragilité financière d'exploitations endettées et **dépendantes** de leur seul acheteur pouvant compromettre leur activité [S, application de § 40].
- Cet impact peut devenir un risque pour BIOVALDRE (approvisionnement, relation avec la Région qui la subventionne) : les risques peuvent découler des impacts [V ESRS 1 (2026) § 48 a) ; S, application].

**Le projet d'information au regard des caractéristiques qualitatives (0,75 pt)**
- **Représentation fidèle** : l'information doit être complète, neutre et exacte [V ESRS 1 (2026) § 19-20 ; appendice B]. Le délai de 24 jours n'est pas **exact** (dates de référence contraires à la note de méthode) ; le commentaire « notamment les exploitations agricoles » n'est pas **neutre** : il affirme le contraire de leur situation.
- **Pertinence** : la moyenne pondérée de toutes les catégories masque la catégorie que la Région vise ; l'exigence elle-même prévoit une présentation **par grandes catégories** de fournisseurs (extrait de l'annexe 3.5).
- **Comparabilité et cohérence** : deux dates de départ différentes selon les catégories rendent les délais incomparables entre eux.
- **Vérifiabilité** et **compréhensibilité** : les dates des factures et des paiements sont des pièces externes vérifiables, ce qui a permis le recalcul ; la note de méthode est publiée, mais elle n'est pas appliquée [V appendice B, QC1-QC20].

**Réponses tolérées**
- La qualification des exploitations comme « relations d'affaires » plutôt que « chaîne de valeur amont », si le rattachement à la matérialité d'impact est exact : points complets.

**Erreurs fréquentes**
- Évaluer la matérialité par une note chiffrée, ou proposer une cible de délai (`JUR-A05`).
- Exclure les exploitations au motif qu'elles ne font pas partie de l'entreprise (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 19-20, § 38-40, § 48, appendice B | Impacts ; chaîne de valeur ; gravité ; caractéristiques qualitatives | [V] ; qualification de l'impact : [S] | F12 § 6.2, § 17, § 27, § 32, § 50 |

### 3.13 Qui vérifie, et avec quelle assurance ? (2 pts)

**Qui peut réaliser la vérification (0,5 pt)**
- La **certification légale** des informations en matière de durabilité est réservée à un **commissaire aux comptes inscrit** au titre de cette certification ou à un **organisme tiers indépendant** accrédité ; l'entité peut choisir le commissaire aux comptes qui certifie ses comptes [V L. 232-6-3 III ; L. 822-1 ; F13 § 1].
- BIOVALDRE publie **volontairement** : la règle ne s'impose pas, mais seule une personne inscrite peut se présenter comme auditeur de durabilité [V L. 822-41 1° ; F09 § 32]. Mme SAULNAY est inscrite à ce titre : le cabinet peut réaliser la vérification, comme **prestation**, définie par une **lettre de mission** [V L. 821-2 IV ; R. 821-195].

**Avant d'accepter (0,5 pt)**
- **Indépendance** : vérifier qu'il peut réaliser la prestation et **poursuivre** la certification des comptes de façon indépendante [V A. 821-55 § 15] ; ne participer ni à la collecte des données ni aux calculs (autorévision), ce que prévoit la lettre de mission [V code de déontologie art. 5 II] ; honoraires sans caractère conditionnel [V code de déontologie art. 13].
- **Compétence et ressources**, **critères** identifiés (note de méthode et exigence de la norme sur la conduite des affaires) et **accès** aux données [V LD 2026 § 4 ; S].

**Objectif, assurance et étendue (0,5 pt)**
- Exprimer une conclusion sur la conformité des **informations sur les pratiques de paiement de 2026** à la note de méthode et à l'exigence dont elles s'inspirent, en appliquant par analogie la démarche des LD 2026 [S, F13 § 11].
- **Assurance limitée** : vérifications moindres en nature, en étendue et en durée ; conclusion de **forme négative** [V LD 2026, « Niveau d'assurance »].
- Elle ne couvre ni le **processus** de double matérialité (que BIOVALDRE ne conduit pas), ni la **taxonomie**, ni le **balisage**, ni d'autres informations de durabilité : seulement les quatre informations publiées [V LD 2026 § 2 ; S].

**Différence avec la certification des comptes (0,5 pt)** : la certification des comptes est une **mission légale**, fondée sur une **assurance raisonnable**, exprimée sous une **forme positive** sur les comptes pris dans leur ensemble, dans un rapport à l'assemblée [V L. 821-53 ; NEP principes § 08]. La vérification est une **prestation**, d'assurance **limitée**, de forme **négative**, sur quatre informations, au regard de critères choisis par l'entité, dans un rapport au conseil d'administration transmis à la Région. Les deux conclusions n'ont pas la même portée : l'une ne se déduit pas de l'autre.

**Réponses tolérées**
- Une présentation en tableau comparatif (fondement, objet, critères, assurance, forme, destinataire) : points complets pour la différence.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou comme une assurance raisonnable (`JUR-A01`).
- Ne pas examiner l'indépendance du cabinet qui certifie déjà les comptes (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 232-6-3 III, L. 822-1, L. 822-41 1°, L. 821-2 IV, R. 821-195, L. 821-53 | Qui certifie ; dénomination protégée ; prestation ; lettre de mission | [V] | F09 § 4.1, § 32 ; F13 § 1, § 11 |
| A. 821-55 § 15 ; code de déontologie art. 5 II, 13 ; LD 2026 § 2, § 4, « Niveau d'assurance » ; NEP principes § 08 | Indépendance ; axes ; assurance limitée et raisonnable | [V] ; application par analogie : [S] | F10 § 12 ; F13 § 2.2-2.3, § 3, § 11, § 30 |

### 3.14 Les délais de paiement publiés (3 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Lecture de la note de méthode** et comparaison avec l'exigence de la norme sur la conduite des affaires — *vérifier que les critères (champ, date de départ, pondération) sont appropriés et décrits* [V LD 2026 § 8.1].
- **Prise de connaissance du processus** (entretiens, paramétrage de la « date de référence ») — *identifier les risques d'erreur* [V LD 2026 § 5-6].
- **Tests de détail sur un échantillon** : rapprochement des dates d'émission avec les factures originales et des dates de paiement avec les relevés bancaires — *exactitude, à partir de documents externes* [V LD 2026 § 8.3.2].
- **Recalcul** des délais, du délai moyen et de la part des factures payées dans le délai — *exactitude des calculs*.
- **Rapprochement avec la comptabilité** (montant des factures, dettes envers les fournisseurs) et **procédure analytique** — *cohérence avec les états financiers* [V LD 2026 § 3.2, § 11] : 455 000 / 4 000 000 × 365 = **41,5 jours**. Ce ratio mesure un délai depuis la comptabilisation des achats (factures non parvenues comprises), non depuis l'émission des factures : c'est un **ordre de grandeur**, qui contredit les 24 jours publiés sans confirmer un chiffre précis.
- **Vérification de l'absence de procédures judiciaires** (entretiens, procès-verbaux du conseil) et **déclaration écrite** de la direction — *exhaustivité* [V LD 2026 § 4].

**Recalcul de l'échantillon (0,75 pt)**

| Facture | Délai selon le logiciel (jours) | Délai selon la note de méthode (jours) | Payée en retard selon la note |
|---|---:|---:|---|
| EA-02 | 20 | 47 | Oui |
| EA-05 | 24 | 50 | Oui |
| EA-09 | 23 | 51 | Oui |
| EA-11 | 21 | 48 | Oui |
| AU-14 | 24 | 24 | Non |
| AU-27 | 35 | 35 | Oui |
| AU-41 | 26 | 26 | Non |
| AU-58 | 27 | 27 | Non |

Factures payées en retard : **1 sur 8** selon le logiciel, **5 sur 8** selon la note de méthode. **Origine** : pour les quatre factures des exploitations agricoles, le logiciel compte le délai à partir de la **date de réception du relevé validé**, de 26 à 28 jours après l'émission de la facture, alors que la note de méthode retient la **date d'émission** ; pour les autres fournisseurs, les délais sont exacts. L'erreur est **systématique** sur une catégorie.

**Recalcul des informations publiées (0,75 pt)**

| Information | Publiée | Conforme à la note de méthode |
|---|---:|---:|
| Délai moyen pondéré | (2 400 000 × 22 + 1 600 000 × 27) / 4 000 000 = **24,0 jours** | (2 400 000 × 50 + 1 600 000 × 27) / 4 000 000 = **40,8 jours** |
| Factures payées en retard | 12 + 108 = 120 | 132 + 108 = 240 |
| Part des factures payées dans le délai standard | (1 200 − 120) / 1 200 = **90,0 %** | (1 200 − 240) / 1 200 = **80,0 %** |
| Dont exploitations agricoles | (144 − 12) / 144 = 91,7 % | (144 − 132) / 144 = **8,3 %** |

**Importance et conclusion (0,5 pt)**

| Information | Écart | Écart rapporté à la valeur conforme | Rapport au seuil de 10 % |
|---|---:|---:|---:|
| Délai moyen | 40,8 − 24,0 = 16,8 jours | 16,8 / 40,8 = 41,2 % | 4,12 |
| Part payée dans le délai | 90,0 − 80,0 = 10,0 points | 10,0 / 80,0 = 12,5 % | 1,25 |

Les deux informations chiffrées comportent des **erreurs importantes**, dues à une méthode non appliquée pour la principale catégorie de fournisseurs ; l'ordre de grandeur donné par la procédure analytique (environ 41 jours) contredit lui aussi les 24 jours publiés. Le délai standard et l'absence de procédure judiciaire sont exacts. Le cabinet demande la correction (40,8 jours, 80,0 %) et celle du commentaire.

**Réponses tolérées**
- Un délai moyen recalculé à partir de l'échantillon seul, si le candidat indique qu'il ne peut être extrapolé et utilise ensuite l'extraction de l'annexe 3.7 : points complets pour le recalcul.
- Un écart rapporté aux informations publiées (16,8 / 24,0 = 70,0 % ; 10,0 / 90,0 = 11,1 %), si la base est indiquée : points complets.

**Erreurs fréquentes**
- Calculer une moyenne simple des délais des catégories, sans pondération par les montants (`JUR-A06`).
- Accepter la date de réception du relevé comme « plus juste », contre la note de méthode publiée (`JUR-A05`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 5-6, § 8.1, § 8.3.2, § 11, § 12 | Démarche ; techniques ; cohérence avec les comptes | [V] ; application par analogie : [S] | F13 § 3, § 30 |
| Norme sur la conduite des affaires (2026) § 18 | Délais standard ; part des paiements dans le délai ; procédures judiciaires | [V] | F12 § 50 |

### 3.15 La conclusion sur les pratiques de paiement (2 pts)

**Conclusion (0,75 pt)** : les erreurs relevées (question 3.14) sont **importantes** et **non corrigées** (position du 12/03/2027). Leurs incidences **ne peuvent être circonscrites** :
- elles touchent **toutes les informations chiffrées** publiées, celles qui font l'objet même de la publication ;
- elles portent sur la catégorie que la Région vise expressément, 60 % des montants payés, dont la situation réelle (8,3 % des factures payées dans le délai) est à l'opposé de l'image donnée ;
- le commentaire publié transmet un message contraire aux faits : une réserve, même chiffrée, laisserait la Région face à une information dont le sens est inversé.

**Avis de non-conformité, motivé**, formulé par exemple : « nous estimons que les informations sur les pratiques de paiement de 2026 ne sont pas établies conformément à la note de méthode », suivi des motifs et des montants corrects [V LD 2026 § 17 ; F13 § 4.2-4.3]. L'argument de M. VALLANCE est inopérant : la note de méthode publiée retient la date d'émission, celle que prévoient aussi les contrats.

**Pourquoi pas les autres (0,5 pt)**
- **Avis de conformité** : des erreurs importantes subsistent ; une observation ne peut les remplacer [V F13 § 4.4].
- **Avis de conformité assorti d'une réserve motivée** : les incidences ne sont pas circonscrites.
- **Impossibilité d'émettre un avis** : aucune limitation, toutes les données ont été obtenues.

**Cas d'une réserve (0,25 pt)** : si l'erreur avait été isolée et chiffrée sur une seule information, sans changer le sens de l'ensemble : par exemple quelques factures mal datées faussant la seule part payée dans le délai d'un écart important, le délai moyen et le commentaire restant exacts [S, F13 § 4.3].

**Comparaison avec l'opinion sur les comptes (0,5 pt)** : deux rapports, deux objets.
- Sur les **comptes**, le cabinet n'a pas pu vérifier 250 000 € de travaux : **limitation circonscrite**, **certification avec réserve pour limitation** (question 3.10) ; mission légale, assurance raisonnable, rapport à l'assemblée.
- Sur les **pratiques de paiement**, il dispose de toutes les données, mais BIOVALDRE refuse une correction : **désaccord non circonscrit**, **avis de non-conformité** ; prestation, assurance limitée, rapport au conseil d'administration transmis à la Région.
- La même grille s'applique (nature du problème, importance, caractère circonscrit). La réserve sur les comptes ne s'étend pas aux pratiques de paiement (les situations n° 5 et n° 6, non payées et dues à un fournisseur d'immobilisations, sont hors du champ de la note de méthode) ; inversement, l'erreur de dates ne touche pas les comptes, les achats étant comptabilisés à la livraison.

**Réponses tolérées**
- Un avis de conformité assorti d'une réserve motivée, si le candidat soutient que l'erreur est circonscrite à une catégorie chiffrée et discute le caractère circonscrit : 0,25 pt sur 0,75 pour la conclusion.

**Erreurs fréquentes**
- Reporter la réserve pour limitation des comptes sur les informations de durabilité (`JUR-A02`).
- Formuler une observation sur une erreur non corrigée (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; non-conformité motivée ; forme négative | [V] ; qualification : [S] | F13 § 4.2-4.4, § 30 |
| NEP rapport § 11 | Réserve pour limitation | [V] | F11 § 8.1 |
