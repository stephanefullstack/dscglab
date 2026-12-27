# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 49

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 27/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.13 | `exercices/ex142_consolidation_ifrs_cotee_coentreprise_composants_change_latent_conversion_gbp_goodwill_partiel_resultat_par_action` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.9 | `exercices/ex143_apport_partiel_branche_complete_valeur_reelle_controle_distinct_soulte_derogatoires` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex144_audit_achats_sa_parasols_refus_durabilite_esrs_economie_circulaire` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 IFRS obligatoires pour les comptes consolidés, PCG pour les comptes individuels ; IAS 1 puis IFRS 18 | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.2 Pertinence et importance relative ; deux simplifications proposées | `2.1.a` Cadre conceptuel de l'IASB | 2,5 |
| 1.3 Périmètre ; ORBIVISION coentreprise | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Coentreprise : mise en équivalence et intégration proportionnelle comparées | `2.1.d` Conséquences du référentiel sur l'information financière | 2,5 |
| 1.5 Processus et niveau de chaque retraitement | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 Amortissements dérogatoires de VERRIALE | `2.2.b` Retraitements préparatoires (écritures fiscales) | 2,5 |
| 1.7 Four de VERRIALE amorti par composants | `2.2.c` Retraitements communs (immobilisations corporelles) | 3,5 |
| 1.8 a Gain de change latent sur la créance en yens | `2.2.d` Retraitements propres aux IFRS (change latent) | 2,5 |
| 1.8 b Variante : perte de change latente | `2.2.d` Retraitements propres aux IFRS (change latent) | 1 |
| 1.9 Monnaie fonctionnelle et conversion de STARVALE | `2.2.e` Conversion des comptes | 4 |
| 1.10 a Contrepartie en actions, actif net identifiable, goodwill partiel | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.10 b Écarts d'évaluation, élimination des titres, brevet, passif éventuel | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.11 Cession interne montante du banc ; autres opérations internes | `2.2.f` Comptes réciproques et résultats internes | 3,5 |
| 1.12 a Partage de VERRIALE, d'ÉCLIPTA et de STARVALE | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.12 b Mise en équivalence d'ORBIVISION | `2.2.h` Partage des capitaux propres | 1 |
| 1.12 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.13 a Résultat par action | `2.3.a` Documents de synthèse consolidés | 2,5 |
| 1.13 b État du résultat net et des autres éléments du résultat global | `2.3.a` Documents de synthèse consolidés | 2 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `ECV` = écart de conversion du bilan converti, avant partage ; `ECV_G` / `ECV_M` = écarts de conversion, part du groupe / des PNC ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.VERRIALE` ; `261.LUNAVERE` : titres détenus par LUNAVÈRE).

---

### 1.1 Référentiel des comptes consolidés et des comptes individuels (2,5 pts)

**Obligation de consolider (0,5 pt).** Une société commerciale qui contrôle de manière exclusive ou conjointe une ou plusieurs entreprises établit et publie des comptes consolidés [V C. com. L. 233-16 ; F03 § 1.1]. LUNAVÈRE, société anonyme, contrôle VERRIALE, ÉCLIPTA et STARVALE. Aucune exemption ne lui est ouverte : celle du 1° de L. 233-17 suppose une société contrôlée par une entreprise qui la consolide (LUNAVÈRE est contrôlée par une famille) et ne vaut pas pour un émetteur de valeurs mobilières admises sur un marché réglementé ; celle du 2° est refusée dès qu'une société de l'ensemble a des titres admis sur un tel marché [V L. 233-17, L. 123-16-2 ; F03 § 1.1].

**Référentiel des comptes consolidés (0,75 pt).** Les sociétés régies par le droit d'un État membre dont les titres sont admis, **à la date de clôture**, à la négociation sur un marché réglementé d'un État membre établissent leurs comptes consolidés selon les **normes IFRS adoptées par l'Union européenne** [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 24.1]. Euronext Paris est un marché réglementé : les IFRS s'imposent, sans option ; L. 233-24 dispense alors LUNAVÈRE des règles comptables françaises correspondantes [V L. 233-24 ; F03 § 19.1]. Une société non cotée qui établit des comptes consolidés pourrait, elle, choisir entre le règlement ANC n° 2020-01 et les IFRS adoptées [V F03 § 1.2].

**Comptes individuels et ÉCLIPTA (0,75 pt).**
- Le PCG s'applique à toute personne morale tenue d'établir des comptes annuels ; dans le Code de commerce, seul L. 233-24 vise les normes internationales, et seulement pour les **comptes consolidés** [V PCG art. 111-1 ; L. 233-24 ; F03 § 27.1]. Le règlement IAS laissait aux États membres la faculté d'autoriser ces normes pour les comptes annuels ; le droit français lu ne l'a pas fait [V art. 5 ; S F03 § 27.1]. LUNAVÈRE et VERRIALE établissent donc leurs comptes individuels selon le PCG, même si le groupe est coté.
- **ÉCLIPTA** ne peut pas établir ses comptes annuels en IFRS, qu'elle soit cotée ou non : le critère est la nature des comptes (individuels), non la cotation. Elle ne contrôle aucune société : elle n'établit pas de comptes consolidés, pour lesquels l'option ANC / IFRS d'une société non cotée aurait joué.
- Le moyen de « faciliter les travaux » est la **liasse de consolidation** : établie dans le plan de comptes du groupe, elle reçoit les retraitements qui mettent les comptes d'ÉCLIPTA aux méthodes uniformes du groupe [V IFRS 10 § 19, B87 ; F04 § 1 ; manuel, point 1]. Deux référentiels coexistent donc chaque année.

**Norme de présentation (0,5 pt).** Les états de 2026 sont présentés selon **IAS 1** ; **IFRS 18** la remplace pour les exercices ouverts à compter du **01/01/2027**, une application anticipée étant permise, ce que le groupe ne fait pas [V règlement (UE) 2026/338 ; IFRS 18 § C1 ; F14 § 0]. Les comptes de 2027 seront présentés selon IFRS 18, avec des informations comparatives de 2026 établies selon les mêmes règles [S F03 § 24.1].

**Réponses tolérées** : obligation de consolider justifiée par le seul contrôle des filiales, sans examen des exemptions (0,25 pt perdu) ; réponse sur ÉCLIPTA fondée sur L. 233-24 sans citer le PCG.

**Erreurs fréquentes** : IFRS présentées comme un choix du groupe ; comptes individuels de LUNAVÈRE en IFRS parce qu'elle est cotée ; IFRS 18 appliquée aux comptes de 2026 ; ÉCLIPTA autorisée à établir ses comptes annuels en IFRS parce qu'elle appartient à un groupe coté (`JUR-F07`, `JUR-G01`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 123-16-2 | Obligation ; exemptions fermées à un émetteur coté | [V] | F03 § 1.1 |
| Règlement (CE) n° 1606/2002, art. 4 et 5 ; C. com. L. 233-24 | IFRS adoptées obligatoires pour les comptes consolidés d'une société cotée | [V] | F03 § 1.2, § 19.1, § 24.1 |
| PCG art. 111-1 ; IFRS 10 § 19, B87 | Comptes annuels selon le PCG ; méthodes uniformes | [V] (absence d'option en droit français : S) | F03 § 27.1 ; F04 § 1 |
| Règlement (UE) 2026/338 ; IFRS 18 § C1 | IFRS 18 pour les exercices ouverts à compter du 01/01/2027 | [V] | F14 § 0 |

---

### 1.2 Pertinence, importance relative et simplifications proposées (2,5 pts)

**Pertinence (0,5 pt).** Pour être utile, l'information doit être **pertinente** et donner une **image fidèle** de ce qu'elle prétend représenter (caractéristiques fondamentales). Elle est pertinente si elle est **capable de faire une différence dans les décisions** des utilisateurs (investisseurs, prêteurs et autres créanciers, actuels et potentiels) ; elle l'est si elle a une **valeur prédictive**, une **valeur de confirmation**, ou les deux [V cadre conceptuel, Project Summary, p. 5 et 6 ; F03 § 17, § 22.2]. L'avantage de l'information doit justifier son coût [V p. 6].

**Importance relative (0,75 pt).**
- Une information est significative si l'on peut raisonnablement s'attendre à ce que son **omission, son inexactitude ou son obscurcissement** influence les décisions que les principaux utilisateurs prennent sur la base des états financiers ; elle dépend de la **nature ou de l'ampleur** de l'information, ou des deux, et s'apprécie dans le contexte des états **pris dans leur ensemble**, l'information étant considérée isolément ou **avec d'autres** [V IAS 1 § 7 ; F03 § 18.2]. Dans le cadre conceptuel, c'est un aspect de la pertinence **propre à l'entité**, sans seuil uniforme [S F03 § 18.2].
- Une méthode des IFRS n'a pas à être appliquée lorsque l'effet de son application n'est pas significatif ; mais il est inapproprié de faire ou de ne pas corriger des écarts non significatifs pour parvenir à une présentation particulière [V IAS 8 § 8 ; F03 § 38].

**Four de VERRIALE (0,75 pt).**
- Ampleur : la décomposition réduit le résultat de 2026 de 75 000 € net d'impôt, environ 1 % du résultat de l'ensemble (7,3 M€), la valeur nette du four de 300 000 € et les capitaux propres de 225 000 € (question 1.7) ; l'écart grandit jusqu'au renouvellement du réfractaire.
- Nature : le revêtement réfractaire représente 25 % du coût du four et dure quatre ans au lieu de douze ; or chaque partie dont le coût est significatif par rapport au coût total **doit** être amortie séparément [V IAS 16 § 43, 44 ; F04 § 21.2], ce que le manuel prévoit (annexe 1.3, point 5). L'information a une **valeur prédictive** : elle annonce le remplacement du réfractaire début 2028 et la dépense qui l'accompagnera.
- **Conclusion** : la proposition est à écarter ; la méthode du manuel s'applique de manière uniforme.

**Créance en yens (0,5 pt).**
- Ampleur : le gain de change latent est de 12 500 €, environ 0,2 % du résultat ; la créance figure déjà au cours de clôture dans les comptes individuels (question 1.8) : seul le classement du gain change (compte 477 au passif au lieu du résultat). Pris isolément, l'écart n'est pas significatif.
- Mais l'importance relative s'apprécie avec les autres écarts non corrigés, et le compte 477 n'est pas une dette du groupe envers un tiers. La correction ne coûte presque rien (contrainte du coût). **Conclusion** : recommander d'appliquer le manuel (point 6) ; l'absence de correction ne serait admissible qu'après une appréciation d'ensemble des écarts non corrigés, et jamais pour présenter un résultat particulier [V IAS 8 § 8].

**Réponses tolérées** : conclusion inverse sur la créance si elle repose sur l'appréciation de l'ampleur avec les autres écarts et sur IAS 8 § 8 ; seuil chiffré présenté comme un repère interne du groupe, non comme une règle.

**Erreurs fréquentes** : importance relative réduite à un pourcentage du résultat ; pertinence confondue avec la représentation fidèle ou avec la prudence ; composants présentés comme une option du groupe ; caractéristiques auxiliaires citées à la place des fondamentales (`JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel (2018), Project Summary, p. 5 et 6 | Utilisateurs ; pertinence, valeur prédictive et de confirmation ; contrainte du coût | [V] (résumé officiel) | F03 § 17, § 22.2 |
| IAS 1 § 7 ; cadre conceptuel | Importance relative : nature, ampleur, contexte d'ensemble ; aspect de la pertinence propre à l'entité | [V] ; cadre : [S] | F03 § 18.2 |
| IAS 8 § 8 ; IAS 16 § 43, 44 | Méthodes non appliquées si l'effet n'est pas significatif ; composants | [V] (application : S) | F03 § 38 ; F04 § 21.2 |

---

### 1.3 Périmètre au 31/12/2026 (3 pts)

**Tableau du périmètre (1,25 pt : 0,25 pt par ligne, 0,25 pt pour les dates d'entrée).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe |
|---|---:|---|---|---:|
| VERRIALE | 100 % | Exclusif | Intégration globale | 100 % |
| ÉCLIPTA (depuis le 01/01/2026) | 70 % | Exclusif | Intégration globale | 70 % (PNC 30 %) |
| STARVALE (depuis sa création, le 01/01/2026) | 80 % | Exclusif | Intégration globale | 80 % (PNC 20 %) |
| ORBIVISION | 50 % | Conjoint (coentreprise) | Mise en équivalence | 50 % |

**Filiales (0,5 pt).** La majorité des droits de vote, sans droit particulier des autres associés, donne le pouvoir sur les activités pertinentes, l'exposition aux rendements variables et la capacité d'utiliser ce pouvoir : contrôle [V IFRS 10 § 7 ; F03 § 2]. ÉCLIPTA entre dans le périmètre à la date d'acquisition : ses produits et charges de toute l'année 2026 sont consolidés [V IFRS 10 B88 ; F05 § 13].

**ORBIVISION (1,25 pt).**
- **Contrôle conjoint** : le budget, les investissements, la gamme et la nomination du directeur général, qui sont les activités pertinentes, exigent le **consentement unanime** des deux associés ; aucun ne peut décider seul [V IFRS 11 § 7 ; F03 § 2] (0,5 pt).
- **Coentreprise, et non activité conjointe** : le partenariat est structuré en une société distincte, seule propriétaire de ses actifs et seule tenue de ses dettes, sans garantie des associés ; elle vend ses viseurs à des tiers et se finance par ses propres emprunts : les associés n'ont pas de droits sur ses actifs ni d'obligations au titre de ses passifs, mais des **droits sur son actif net** [V IFRS 11, appendice A, § 16, B22, B31, B32 ; F03 § 18.4] (0,5 pt).
- **Méthode** : un coentrepreneur comptabilise ses intérêts dans une coentreprise selon la **mise en équivalence** ; l'intégration proportionnelle n'existe pas en IFRS [V IFRS 11 § 24 ; F03 § 3] (0,25 pt).

**Réponses tolérées** : « contrôle » sans l'adjectif « exclusif » ; ORBIVISION qualifiée de coentreprise sans le mot « partenariat », si les droits sur l'actif net sont justifiés.

**Erreurs fréquentes** : ORBIVISION intégrée proportionnellement (règle du règlement ANC) ou intégrée globalement à 50 % ; contrôle conjoint déduit du seul pourcentage de 50 % sans examen de l'unanimité ; ÉCLIPTA consolidée sur une partie de l'année (`JUR-F07`, `JUR-G01`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7, B88 | Contrôle ; date d'entrée | [V] | F03 § 2 ; F05 § 13 |
| IFRS 11 § 7, 16, 24, appendice A, B22, B31, B32 | Contrôle conjoint ; coentreprise ; mise en équivalence | [V] (application : S) | F03 § 2, § 3, § 18.4 |

---

### 1.4 Mise en équivalence et intégration proportionnelle comparées (2,5 pts)

**Traitement du concurrent (0,25 pt).** Selon le règlement ANC n° 2020-01, une entité sous contrôle conjoint est **intégrée proportionnellement** : la fraction représentative des intérêts de la consolidante dans ses éléments est intégrée ligne à ligne, sans intérêts minoritaires [V art. 221-1, 221-3 ; F03 § 3, § 18.3].

**Indicateurs de LUNAVÈRE recalculés (1,25 pt).**

| Au 31/12/2026 ou pour 2026 | IFRS (mise en équivalence) | Si ORBIVISION était intégrée à 50 % | Écart |
|---|---:|---:|---:|
| Chiffre d'affaires | 128 200 000 | 128 200 000 + 50 % × 9 600 000 = **133 000 000** | + 4 800 000 (+ 3,7 %) |
| Endettement financier | 21 400 000 | 21 400 000 + 50 % × 2 400 000 = **22 600 000** | + 1 200 000 |
| Total de l'actif | 152 600 000 | 152 600 000 – 900 000 + 50 % × 6 000 000 = **154 700 000** | + 2 100 000 |

Contrôle : l'actif augmente de la moitié des dettes d'ORBIVISION, 50 % × (2 400 000 + 1 800 000) = 2 100 000 ; la valeur d'équivalence (900 000, question 1.12 b) est remplacée par 50 % de l'actif net (900 000).

**Capitaux propres, PNC et résultat (0,5 pt).** Les capitaux propres attribuables aux propriétaires sont identiques (50 % de l'actif net dans les deux cas) ; l'intégration proportionnelle ne crée **aucune** participation ne donnant pas le contrôle ; le résultat attribuable aux propriétaires ne change pas en principe : la quote-part de 120 000 € figure sur une seule ligne en IFRS, alors qu'elle est répartie entre les produits et charges en ANC [S F03 § 29.3].

**Conclusion pour l'analyste (0,5 pt).** Le résultat et les capitaux propres sont comparables ; le chiffre d'affaires, l'endettement, le total du bilan et les ratios qui en dépendent (marge opérationnelle, endettement sur capitaux propres, rotation de l'actif) ne le sont pas : chez le concurrent, ils comprennent la moitié de l'activité et des dettes de sa coentreprise. Il faut retraiter l'un des deux groupes avant de comparer, par exemple en ajoutant aux comptes de LUNAVÈRE la quote-part des montants d'ORBIVISION, ou en retirant des comptes du concurrent la part de sa coentreprise.

**Réponses tolérées** : comparaison menée en sens inverse (comptes du concurrent remis en mise en équivalence) ; total de l'actif recalculé sans retirer la valeur d'équivalence, si l'écart est ensuite corrigé (0,25 pt perdu).

**Erreurs fréquentes** : intérêts minoritaires constatés en intégration proportionnelle ; résultat attribuable présenté comme différent ; endettement d'ORBIVISION repris à 100 % (`JUR-F07`, `JUR-G04`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règlement ANC n° 2020-01, art. 221-1, 221-3 | Intégration proportionnelle, sans intérêts minoritaires | [V] | F03 § 3, § 18.3 |
| IFRS 11 § 24 | Mise en équivalence de la coentreprise | [V] | F03 § 3 |
| Même entité dans les deux référentiels | Résultat attribuable inchangé en principe | [S] | F03 § 29.3 |

---

### 1.5 Processus : ordre des travaux et niveau de chaque retraitement (2,5 pts)

**Ordre des travaux (1,5 pt : 0,25 pt par étape).**
1. **Liasses retraitées des sociétés françaises** (manuel, point 1) : élimination des écritures fiscales et homogénéisation, à 100 %, avec leurs impôts différés, dans la liasse de la société concernée : dérogatoires et four de VERRIALE (C1, C2), gain de change de LUNAVÈRE (C3). Pour ÉCLIPTA, la direction financière inscrit dans son bilan retraité les écarts d'évaluation de la date d'acquisition (brevet, passif éventuel : C4) et leur suivi (amortissement du brevet : C6).
2. **Liasse de STARVALE** : reçue en livres, déjà conforme aux méthodes du groupe, elle est **convertie** en euros au cours de clôture (question 1.9).
3. **Cumul** des comptes retraités des sociétés intégrées globalement (LUNAVÈRE, VERRIALE, ÉCLIPTA, STARVALE convertie), à 100 %.
4. **Éliminations des opérations internes**, dans le journal de consolidation : banc de contrôle (C7), dividende d'ÉCLIPTA (C8), ventes et dette entre VERRIALE et LUNAVÈRE (C9), ventes à STARVALE (C10R) ; un résultat interne est imputé à la société qui l'a réalisé.
5. **Élimination des titres et partage**, dans le journal de consolidation : goodwill d'ÉCLIPTA (C5), partage de VERRIALE, d'ÉCLIPTA et de STARVALE, écart de conversion compris (C11 à C13).
6. **Mise en équivalence d'ORBIVISION** (C14), sans cumul de ses comptes ; puis établissement des états (capitaux propres, résultat global, résultat par action).

**Justification (1 pt).**
- Les retraitements précèdent le partage : les capitaux propres et le résultat partagés sont ceux des comptes **retraités** ; un retraitement oublié fausserait la part des PNC d'ÉCLIPTA et de STARVALE [S F04 § 1 ; F05 § 3] (0,25 pt).
- La conversion précède les éliminations : les montants réciproques doivent être exprimés dans la même monnaie ; les ventes à STARVALE s'éliminent sur les achats convertis au cours moyen [S F04 R13] (0,25 pt).
- Les écarts d'évaluation d'ÉCLIPTA sont fixés à la date d'acquisition, avant l'élimination des titres qui détermine le goodwill [V IFRS 3 § 32 ; F05 § 2] (0,25 pt).
- La consolidation repart chaque année des comptes individuels : les effets des exercices antérieurs (dérogatoires, four) sont repassés en réserves, ceux de 2026 en résultat ; le niveau d'une écriture (liasse ou journal) ne change pas son effet sur le partage, mais la liasse retraitée de chaque société sert de base à son partage (0,25 pt).

**Réponses tolérées** : présentation en un tableau « retraitement – étape – niveau » ; mise en équivalence placée avant les éliminations, l'entité n'ayant aucune opération avec le groupe.

**Erreurs fréquentes** : conversion après le partage ; écarts d'évaluation d'ÉCLIPTA traités comme des retraitements de la liasse établis par la filiale elle-même ; ORBIVISION cumulée ligne à ligne (`JUR-G01`).

---

### 1.6 Amortissements dérogatoires de VERRIALE (2,5 pts)

**Justification (0,75 pt).** Les amortissements dérogatoires sont comptabilisés pour la seule application de la législation fiscale (mode dégressif) ; ils ne répartissent pas le montant amortissable sur la durée d'utilité et ne traduisent aucune obligation : aucune norme IFRS ne les prévoit, ils sont **éliminés** [V F04 R1 ; IAS 16 § 50 ; IAS 37 § 14]. Déduits du résultat imposable, ils seront imposés lors de leur reprise : **impôt différé passif** sur le solde éliminé [V IAS 12 § 15 ; F04 R1, § 21.1].

**Incidence (0,75 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Dérogatoires éliminés | + 280 000 | + 60 000 (80 000 – 20 000) | Compte 145 : – 340 000 |
| Impôt différé passif (25 %) | – 70 000 | – 15 000 | IDP 85 000 |
| **Net** | **+ 210 000** | **+ 45 000** | |

VERRIALE étant détenue à 100 %, l'effet revient en totalité au groupe.

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires de VERRIALE** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires | 340 000 | |
| IDP | Impôt différé passif (340 000 × 25 %) | | 85 000 |
| RSV.VERRIALE | Réserves VERRIALE (280 000 × 75 %) | | 210 000 |
| RST.VERRIALE | Résultat VERRIALE (60 000 × 75 %) | | 45 000 |

**C1R – Compte de résultat – Annulation de la dotation et de la reprise de 2026** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7872 | Reprises sur provisions réglementées (immobilisations) | 20 000 | |
| CH_ID | Charge d'impôt différé (60 000 × 25 %) | 15 000 | |
| RES_CR | Résultat | 45 000 | |
| 6872 | Dotations aux provisions réglementées (immobilisations) | | 80 000 |

**Réponses tolérées** : écriture unique de bilan avec le détail du compte de résultat en libellé ; impôt différé présenté en deux lignes (ouverture 70 000, exercice 15 000).

**Erreurs fréquentes** : solde de clôture entier porté en résultat ; reprise oubliée (résultat + 60 000 au lieu de + 45 000 net) ; impôt différé présenté à l'actif ; dérogatoires maintenus dans les capitaux propres consolidés (`JUR-G04`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15 | Élimination ; impôt différé passif | [V] (application : S) | F04 R1, § 21.1 |

---

### 1.7 Four de VERRIALE amorti par composants (3,5 pts)

**Justification (1 pt).**
- Chaque partie d'une immobilisation corporelle dont le coût est significatif par rapport au coût total doit être amortie séparément ; l'entité ventile le coût en ses parties significatives [V IAS 16 § 43, 44 ; F04 § 21.2]. Le réfractaire (25 % du coût, durée de quatre ans) est une telle partie ; la structure et les équipements forment le reste, amorti sur douze ans [V § 46] (0,5 pt).
- VERRIALE amortit le four comme un seul élément dans ses comptes individuels ; le groupe applique des méthodes uniformes : ses comptes sont retraités selon la décomposition du manuel (annexe 1.3, point 5) [V IFRS 10 § 19, B87 ; F04 § 1, § 8] (0,25 pt).
- Les amortissements fiscaux suivent les comptes individuels : la base fiscale du four excède sa valeur consolidée, d'où un **impôt différé actif** [V IAS 12 § 24 ; F04 R3, § 21.2] (0,25 pt).

**Calculs (1,25 pt).**

| Four (01/01/2024) | Dotation annuelle | Cumul au 31/12/2025 | Cumul au 31/12/2026 | Valeur nette au 31/12/2026 |
|---|---:|---:|---:|---:|
| Réfractaire : 600 000 / 4 ans | 150 000 | 300 000 | 450 000 | 150 000 |
| Structure et équipements : 1 800 000 / 12 ans | 150 000 | 300 000 | 450 000 | 1 350 000 |
| **Comptes consolidés** | **300 000** | 600 000 | 900 000 | **1 500 000** |
| Comptes individuels : 2 400 000 / 12 ans | 200 000 | 400 000 | 600 000 | 1 800 000 |
| **Écart** | **100 000** | 200 000 | 300 000 | – 300 000 |

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Amortissements complémentaires | – 200 000 | – 100 000 | Amortissements + 300 000 |
| Impôt différé actif (25 %) | + 50 000 | + 25 000 | IDA 75 000 |
| **Net** | **– 150 000** | **– 75 000** | |

**C2 – Bilan, 31/12/2026 – Four de VERRIALE amorti par composants** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDA | Impôt différé actif (300 000 × 25 %) | 75 000 | |
| RSV.VERRIALE | Réserves VERRIALE (200 000 × 75 %) | 150 000 | |
| RST.VERRIALE | Résultat VERRIALE (100 000 × 75 %) | 75 000 | |
| 2815 | Amortissements du matériel industriel – four | | 300 000 |

**C2R – Compte de résultat – Amortissement complémentaire de 2026** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles | 100 000 | |
| CH_ID | Produit d'impôt différé (100 000 × 25 %) | | 25 000 |
| RES_CR | Résultat | | 75 000 |

**Réponses tolérées** : présentation des deux composants en deux comptes d'immobilisation distincts (reclassement de 600 000 € du compte 2154), si les montants sont exacts ; impôt différé décomposé (50 000 à l'ouverture, 25 000 en 2026).

**Erreurs fréquentes** : écart cumulé de 300 000 € porté en résultat de 2026 ; impôt différé passif au lieu d'actif ; réfractaire amorti sur douze ans avec le reste ; référence à l'amortissement fiscal pour refuser le retraitement (`JUR-G04`, `JUR-G06`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 43, 44, 46 | Composants significatifs amortis séparément | [V] | F04 § 21.2 |
| IFRS 10 § 19, B87 | Méthodes uniformes : retraitement des comptes de la filiale | [V] | F04 § 1 |
| IAS 12 § 24 | Différence temporelle déductible : impôt différé actif | [V] (application : S) | F04 R3 |

---

### 1.8 a Gain de change latent sur la créance en yens (2,5 pts)

**Comptes individuels (0,5 pt).** Selon le PCG, les créances en monnaie étrangère sont converties au dernier cours ; l'écart est inscrit dans un **compte transitoire** : compte 476 à l'actif pour une perte latente, compte 477 au passif pour un **gain latent**, qui n'est pas comptabilisé en résultat ; une perte latente est couverte par une provision pour risques [V PCG art. 420-5 ; F04 R12]. Créance : 30 000 000 / 150 = **200 000 €** ; enregistrement initial 30 000 000 / 160 = 187 500 € ; écart de conversion passif **12 500 €**.

**Comptes consolidés (0,5 pt).** La créance est un élément monétaire : convertie au cours de clôture, son écart de change est comptabilisé **en résultat** de la période [V IAS 21 § 23 a), 28 ; F04 R12 ; manuel, point 6]. La créance reste à 200 000 € ; le gain de **12 500 €** passe en résultat consolidé.

**Différence et impôt différé (1 pt).**
- Le PCG, prudent, ne retient pas un gain qui n'est pas réalisé ; les IFRS retiennent le gain de change dès la clôture, comme la perte (0,25 pt).
- **Impôt différé** : selon l'hypothèse de l'énoncé, l'écart est compris dans le résultat imposable de 2026 ; la base fiscale de la créance est donc 200 000 €, égale à sa valeur IFRS : **aucune différence temporelle**, aucun impôt différé ; l'impôt sur le gain est déjà dans l'impôt exigible de LUNAVÈRE [V CGI art. 38, 4, rappelé par F04 § 17 ; S F04 § 17, § 26] (0,5 pt).
- Effet sur le résultat consolidé : **+ 12 500 €**, au groupe seul (LUNAVÈRE) (0,25 pt).

**C3 – Bilan, 31/12/2026 – Gain de change latent porté en résultat (LUNAVÈRE)** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 477 | Différences de conversion – Passif | 12 500 | |
| RST.LUNAVERE | Résultat LUNAVÈRE | | 12 500 |

**C3R – Compte de résultat – Gain de change** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 12 500 | |
| 766 | Gains de change financiers | | 12 500 |

**Réponses tolérées** : impôt différé passif de 3 125 € si le candidat écrit explicitement l'hypothèse inverse (écart non imposable avant le règlement) et la justifie, l'énoncé étant mal lu (0,25 pt perdu).

**Erreurs fréquentes** : créance réévaluée une seconde fois (+ 12 500 € à l'actif en plus du compte 477) ; gain porté en autres éléments du résultat global ; impôt différé constaté malgré l'hypothèse fiscale (`JUR-F06`, `JUR-F07`).

### 1.8 b Variante : cours de clôture de 192 yens pour un euro (1 pt)

- Créance : 30 000 000 / 192 = 156 250 € ; **perte latente 31 250 €** (0,25 pt).
- Comptes individuels : créance à 156 250 €, écart de conversion actif (compte 476) de 31 250 € et **provision pour perte de change** (compte 1515) de 31 250 €, dotée en charges financières (compte 6865) ; le résultat individuel diminue de 31 250 € [V PCG art. 420-5 ; F04 R12] (0,25 pt).
- Comptes consolidés : **perte de change** de 31 250 € en résultat (compte 666), sans provision ; le retraitement annule la provision et le compte 476 et remplace la dotation par la perte. Le résultat consolidé supporte une perte de 31 250 €, comme le résultat individuel (dotation de 31 250 €) : le retraitement est **sans incidence** sur le résultat (0,25 pt).
- Impôt : la perte latente est déduite dans le résultat imposable de 2026 et la provision, non déductible, réintégrée (hypothèse de l'énoncé) ; base fiscale de la créance égale à sa valeur IFRS : aucun impôt différé (0,25 pt) [S F04 § 17].

**Erreurs fréquentes** : provision maintenue en plus de la perte (charge comptée deux fois) ; impôt différé actif constaté sur la provision.

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 420-5 ; comptes 476, 477, 1515 | Conversion au dernier cours ; écarts transitoires ; provision des pertes latentes | [V] | F04 R12 |
| IAS 21 § 23 a), 28 | Élément monétaire au cours de clôture ; écart en résultat | [V] | F04 R12 |
| CGI art. 38, 4 | Écarts de conversion pris en compte dans le résultat imposable | [V] (impôt différé : S) | F04 § 17, § 26 |

---

### 1.9 Monnaie fonctionnelle et conversion des comptes de STARVALE (4 pts)

**Monnaie fonctionnelle : la livre sterling (1 pt).**
- Facteurs principaux : la livre est la monnaie qui influence le plus les **prix de vente** (fixés et facturés en livres, au vu de la concurrence britannique) et les **coûts** (salaires, loyers, 70 % des achats) [V IAS 21 § 9 ; F04 § 14.1] (0,5 pt).
- Facteurs complémentaires : emprunt et trésorerie en livres [V § 10] ; **autonomie** : direction qui décide seule, trois autres marques distribuées, achats au groupe limités à environ 30 % [V § 11]. Les achats facturés en euros sont un indicateur contraire, mais la priorité va aux facteurs du § 9 [V § 12] (0,5 pt).

**Méthode (0,25 pt).** Monnaie fonctionnelle (livre) différente de la monnaie de présentation (euro) : **méthode du cours de clôture** ; actifs et passifs au cours de clôture, produits et charges au cours des transactions (cours moyen, approximation admise), capital au cours de souscription, écarts en autres éléments du résultat global [V IAS 21 § 39, 40, 41 ; F04 R13, § 14.2 ; manuel, point 4].

**Bilan converti au 31/12/2026 (1,25 pt).**

| Poste | GBP | Cours | Euros |
|---|---:|---:|---:|
| Agencements et matériels | 420 000 | 1,14 | 478 800 |
| Stocks | 980 000 | 1,14 | 1 117 200 |
| Clients | 640 000 | 1,14 | 729 600 |
| Trésorerie | 210 000 | 1,14 | 239 400 |
| **Total de l'actif** | **2 250 000** | | **2 565 000** |
| Emprunt bancaire | 600 000 | 1,14 | 684 000 |
| Fournisseurs et autres dettes | 500 000 | 1,14 | 570 000 |
| **Total des dettes** | **1 100 000** | | **1 254 000** |
| Capital | 1 000 000 | 1,18 | 1 180 000 |
| Résultat de 2026 | 150 000 | 1,16 | 174 000 |
| Écart de conversion (solde) | | | **– 43 000** |
| **Total des capitaux propres** | **1 150 000** | | **1 311 000** |

Contrôle : 2 565 000 – 1 254 000 = 1 311 000 = 1 150 000 × 1,14. Chiffre d'affaires converti : 5 000 000 × 1,16 = 5 800 000 €.

**Décomposition de l'écart (0,75 pt).**

| Origine | Calcul | Écart |
|---|---|---:|
| Capital (souscrit au cours de 1,18) | 1 000 000 × (1,14 – 1,18) | – 40 000 |
| Résultat de 2026 (cours moyen) | 150 000 × (1,14 – 1,16) | – 3 000 |
| **Écart de conversion de 2026** | | **– 43 000** |

**Répartition (0,75 pt).** Groupe 80 % : **– 34 400 €** ; PNC 20 % : **– 8 600 €** [V IAS 21 § 41 : la part attribuable aux PNC leur est affectée]. L'écart ne passe pas par le résultat net : il est présenté dans les autres éléments du résultat global et cumulé dans une composante distincte des capitaux propres jusqu'à la sortie de STARVALE [V IAS 21 § 41, 48 ; F04 § 14.2]. Filiale créée par le groupe : aucun goodwill, ni écart d'évaluation.

**Réponses tolérées** : écart obtenu par différence seulement (0,25 pt perdu sur la décomposition) ; méthode justifiée par l'autonomie seule, si les prix et les coûts sont cités.

**Erreurs fréquentes** : euro retenu comme monnaie fonctionnelle à cause des achats au groupe ; résultat converti au cours de clôture ; capital converti au cours de clôture (écart limité à – 3 000) ; écart porté en résultat ou attribué en totalité au groupe (`JUR-G01`, `JUR-G04`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 9 à 12 | Monnaie fonctionnelle ; priorité des facteurs principaux | [V] | F04 § 14.1 |
| IAS 21 § 39 à 41, 48 | Cours de clôture ; écarts en OCI ; part des PNC ; reclassement à la sortie | [V] | F04 R13, § 14.2 |
| Capital au cours historique | Usage des sujets | [S] | F04 § 14.2 |

---

### 1.10 a Contrepartie transférée, actif net identifiable et goodwill partiel (2,5 pts)

**Contrepartie transférée (0,75 pt).** Elle est évaluée à la **juste valeur à la date d'acquisition** et comprend les parts de capitaux propres émises par l'acquéreur [V IFRS 3 § 37 ; F05 § 12] : numéraire 2 400 000 + 200 000 actions × 18 € (cours de bourse du 01/01/2026) 3 600 000 = **6 000 000 €**, égale à la valeur des titres dans les comptes individuels de LUNAVÈRE.

**Frais d'acquisition (0,25 pt).** Les coûts connexes à l'acquisition (honoraires d'avocats et d'évaluateurs, 90 000 €) sont des **charges** de la période [V IFRS 3 § 53 ; F05 § 2] : ils ne sont pas inclus dans la contrepartie ; déjà en charges chez LUNAVÈRE, ils n'appellent aucun retraitement. (Selon le règlement ANC, ils seraient inclus dans le coût d'acquisition des titres, nets d'impôt.)

**Actif net identifiable à la juste valeur au 01/01/2026 (0,75 pt).**

| Éléments | Montant |
|---|---:|
| Capitaux propres d'ÉCLIPTA (2 000 000 + 4 400 000) | 6 400 000 |
| Brevet non comptabilisé, à la juste valeur | + 800 000 |
| Impôt différé passif (800 000 × 25 %, base fiscale nulle) | – 200 000 |
| Passif éventuel (litige : obligation actuelle, juste valeur fiable) | – 120 000 |
| Impôt différé actif (120 000 × 25 %, indemnité déductible au paiement) | + 30 000 |
| **Actif net identifiable à la juste valeur** | **6 910 000** |

Le brevet est un actif identifiable même si ÉCLIPTA ne l'avait pas comptabilisé [S F03 § 29.2] ; le passif éventuel est comptabilisé à la date d'acquisition parce qu'il s'agit d'une **obligation actuelle** dont la juste valeur est fiable, même si une sortie de ressources n'est pas probable [V IFRS 3 § 23 ; F05 § 15] ; les impôts différés sont déterminés selon IAS 12 [V IFRS 3 § 24 ; IAS 12 § 66].

**Goodwill partiel et PNC (0,5 pt).**

| | Montant |
|---|---:|
| Contrepartie transférée | 6 000 000 |
| PNC à la quote-part de l'actif net (30 % × 6 910 000) | 2 073 000 |
| Actif net identifiable | – 6 910 000 |
| **Goodwill partiel** | **1 163 000** |

Soit 6 000 000 – 70 % × 6 910 000 = 1 163 000 [V IFRS 3 § 19, 32 ; F05 § 2.1]. PNC à la date d'acquisition : **2 073 000 €**.

**Ce que deviendra le goodwill (0,25 pt).** Non amorti ; examiné chaque année pour une perte de valeur, dont le calcul est hors programme (aucune perte en 2026 selon la direction financière) ; une perte de valeur du goodwill n'est jamais reprise [V F05 § 2]. Aucun impôt différé n'est constaté sur le goodwill [V IAS 12 § 15 a)].

**Réponses tolérées** : actions évaluées à 18 € avec la mention de la juste valeur, sans citer le cours de bourse ; écart d'évaluation présenté net (brevet + 600 000, passif – 90 000).

**Erreurs fréquentes** : frais de 90 000 € ajoutés au coût (règle du règlement ANC, `JUR-G02` à rebours) ; actions évaluées au nominal (1 000 000 €) ; passif éventuel écarté parce que la sortie n'est pas probable ; impôt différé oublié sur le brevet ; goodwill calculé sur les capitaux propres comptables (`JUR-F07`, `JUR-G04`).

### 1.10 b Écarts d'évaluation, élimination des titres et suivi en 2026 (2,5 pts)

**C4 – Bilan d'ÉCLIPTA retraité – Écarts d'évaluation à la date d'acquisition** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 205 | Brevets – traitement antireflet | 800 000 | |
| IDA | Impôt différé actif (120 000 × 25 %) | 30 000 | |
| IDP | Impôt différé passif (800 000 × 25 %) | | 200 000 |
| 1511 | Provisions pour litiges – passif éventuel repris | | 120 000 |
| RSV.ECLIPTA | Réserves ÉCLIPTA – écarts d'évaluation nets | | 510 000 |

**C5 – Bilan – Élimination des titres ÉCLIPTA et goodwill partiel, à la date d'acquisition** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.ECLIPTA | Capital ÉCLIPTA | 2 000 000 | |
| RSV.ECLIPTA | Réserves au 01/01/2026, écarts d'évaluation compris (4 400 000 + 510 000) | 4 910 000 | |
| EA | Goodwill partiel | 1 163 000 | |
| 261.LUNAVERE | Titres de participation ÉCLIPTA | | 6 000 000 |
| RSV_M | PNC à la date d'acquisition (30 % × 6 910 000) | | 2 073 000 |

Contrôle : 70 % × 6 910 000 + 1 163 000 = 6 000 000 : les réserves consolidées issues d'ÉCLIPTA sont nulles à la date d'acquisition.

**C6 – Bilan et C6R – Compte de résultat – Amortissement de 2026 du brevet (800 000 / 8 = 100 000)** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDP | Impôt différé passif repris (100 000 × 25 %) | 25 000 | |
| RST.ECLIPTA | Résultat ÉCLIPTA (100 000 × 75 %) | 75 000 | |
| 2805 | Amortissements des brevets | | 100 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68111 | Dotations aux amortissements des immobilisations incorporelles | 100 000 | |
| CH_ID | Produit d'impôt différé | | 25 000 |
| RES_CR | Résultat | | 75 000 |

Les charges d'amortissement consolidées sont fondées sur les justes valeurs de la date d'acquisition [V IFRS 10 B88 ; F05 § 13] ; l'effet (– 75 000 €) est partagé 70 / 30 avec le résultat d'ÉCLIPTA (question 1.12 a).

**Passif lié au litige au 31/12/2026 (0,5 pt).** Jusqu'à son extinction, le passif éventuel comptabilisé lors du regroupement est évalué au plus élevé du montant qu'imposerait IAS 37 et du montant initialement comptabilisé [V IFRS 3 § 56 ; F05 § 15]. La sortie de ressources restant improbable, IAS 37 ne conduirait à aucune provision : le passif reste à **120 000 €**, l'impôt différé actif à 30 000 € ; aucune écriture en 2026. Ce n'est pas un ajustement des valeurs de la date d'acquisition : le goodwill est inchangé.

**Réponses tolérées** : écarts d'évaluation et élimination des titres réunis dans une seule écriture ; brevet porté au compte 2051 ou 205 ; passif présenté sur un compte de provisions pour risques (151).

**Erreurs fréquentes** : élimination des titres passée sur les réserves de clôture sans traiter le dividende de 2026 ; PNC créditées de 30 % des seuls capitaux propres comptables (1 920 000) ; passif éventuel repris en résultat parce qu'aucun paiement n'est probable ; amortissement du goodwill comptabilisé (`JUR-F03`, `JUR-F04`, `JUR-G04`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 19, 32, 37, 53 | PNC à la quote-part ; goodwill ; contrepartie en actions à la juste valeur ; frais en charges | [V] | F05 § 2, § 2.1, § 12 |
| IFRS 3 § 23, 24, 56 ; IAS 12 § 15 a), 66 | Passif éventuel repris et suivi ; impôts différés du regroupement | [V] | F05 § 2, § 15 |
| IFRS 10 B88 | Amortissement fondé sur les justes valeurs | [V] | F05 § 13 |

---

### 1.11 Cession interne du banc et autres opérations internes (3,5 pts)

**Calculs (1 pt).**

| | Comptes individuels | Comptes consolidés | Écart |
|---|---:|---:|---:|
| Résultat de cession chez ÉCLIPTA (380 000 – 260 000) | 120 000 | – | – 120 000 |
| Amortissement de LUNAVÈRE du 01/07 au 31/12/2026 | 380 000 / 5 × 6/12 = 38 000 | 260 000 / 5 × 6/12 = 26 000 | + 12 000 |
| Valeur nette du banc au 31/12/2026 | 342 000 | 234 000 | – 108 000 |
| Impôt différé actif (108 000 × 25 %) | | | + 27 000 |
| **Effet net sur le résultat de 2026** | | | **– 81 000** |

La plus-value interne est éliminée et le banc ramené au coût du groupe ; l'excédent d'amortissement de l'acquéreur est annulé ; la base fiscale chez LUNAVÈRE (342 000) excède la valeur consolidée (234 000) : impôt différé actif [V IFRS 10 B86 c) ; F04 R14, § 20.3].

**Répartition : opération montante (0,5 pt).** Le résultat interne a été réalisé par **ÉCLIPTA**, filiale à 70 % : son élimination, nette d'impôt, est imputée à ÉCLIPTA, y compris la correction de l'amortissement pratiqué par LUNAVÈRE (manuel, point 7), et partagée : groupe 70 % **– 56 700 €**, PNC 30 % **– 24 300 €** [V IFRS 10 B94 ; S F04 § 21.3].

**C7 – Bilan – Élimination de la plus-value interne sur le banc** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2815 | Amortissements du matériel industriel – banc (38 000 – 26 000) | 12 000 | |
| IDA | Impôt différé actif (108 000 × 25 %) | 27 000 | |
| RST.ECLIPTA | Résultat ÉCLIPTA (108 000 × 75 %) | 81 000 | |
| 2154 | Matériels industriels – banc (380 000 – 260 000) | | 120 000 |

**C7R – Compte de résultat – Cession interne et amortissement excédentaire** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 757 | Produits des cessions d'immobilisations (ÉCLIPTA) | 380 000 | |
| 657 | Valeurs comptables des immobilisations cédées (ÉCLIPTA) | | 260 000 |
| 68112 | Dotations aux amortissements des immobilisations corporelles (LUNAVÈRE) | | 12 000 |
| CH_ID | Produit d'impôt différé | | 27 000 |
| RES_CR | Résultat | | 81 000 |

**Dividende d'ÉCLIPTA (0,5 pt).** Les 210 000 € reçus par LUNAVÈRE sont internes : éliminés de son résultat et reclassés en réserves (C8, C8R). Les 90 000 € versés au fondateur sortent du groupe : les réserves d'ÉCLIPTA étant présentées après distribution, ils diminuent déjà les PNC (question 1.12 a).

**C8 – Bilan et C8R – Compte de résultat – Dividende reçu d'ÉCLIPTA**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.LUNAVERE | Résultat LUNAVÈRE | 210 000 | |
| RSV.LUNAVERE | Réserves LUNAVÈRE | | 210 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7611 | Revenus des titres de participation (LUNAVÈRE) | 210 000 | |
| RES_CR | Résultat | | 210 000 |

**Ventes et dette entre VERRIALE et LUNAVÈRE (0,25 pt).** Aucune marge interne (aucun article de VERRIALE en stock chez LUNAVÈRE) : seules les opérations réciproques sont éliminées.

**C9 – Bilan** : débit 401 Fournisseurs (LUNAVÈRE) 640 000 ; crédit 411 Clients (VERRIALE) 640 000.
**C9R – Compte de résultat** : débit 701 Ventes de produits finis (VERRIALE) 4 800 000 ; crédit 601 Achats stockés – Matières premières et fournitures (LUNAVÈRE) 4 800 000.

**Ventes de LUNAVÈRE à STARVALE (0,25 pt).** Après la conversion, sans marge ni solde à la clôture :

**C10R – Compte de résultat** : débit 701 Ventes de produits finis (LUNAVÈRE) 1 160 000 ; crédit 607 Achats de marchandises (STARVALE, 1 000 000 GBP × 1,16) 1 160 000.

**Réponses tolérées** : banc reconstitué à sa valeur brute chez ÉCLIPTA, si la valeur nette de 234 000 € est obtenue ; élimination des ventes internes réunie dans une seule écriture.

**Erreurs fréquentes** : plus-value imputée à LUNAVÈRE et laissée au seul groupe ; plus-value éliminée sans corriger l'amortissement (effet – 90 000 au lieu de – 81 000) ; dividende éliminé pour 300 000 € ; ventes à STARVALE éliminées pour 1 000 000 € (montant en livres) (`JUR-G01`, `JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c), B94 | Élimination des opérations et profits internes ; attribution aux PNC | [V] | F04 R14, § 21.3 |
| Imputation à la société vendeuse, correction des amortissements | Manuel du groupe ; comptes 657, 757 | [S] ; comptes : [V] | F04 § 20.3, § 21.3 |

---

### 1.12 a Partage des capitaux propres de VERRIALE, d'ÉCLIPTA et de STARVALE (2,5 pts)

**VERRIALE (0,5 pt).** Capitaux propres retraités : capital 3 000 000 ; réserves 5 200 000 + 210 000 (C1) – 150 000 (C2) = **5 260 000** ; résultat 1 450 000 + 45 000 – 75 000 = **1 420 000** ; les dérogatoires (340 000) ont été répartis par C1. Détenue à 100 %, titres souscrits au pair : réserves du groupe 3 000 000 + 5 260 000 – 3 000 000 = 5 260 000 ; résultat du groupe 1 420 000.

**C11 – Bilan – Élimination des titres VERRIALE et partage (100 %)** : débit CAP_ELIM.VERRIALE 3 000 000, RSV.VERRIALE 5 260 000, RST.VERRIALE 1 420 000 ; crédit 261.LUNAVERE 3 000 000, RSV_G 5 260 000, RST_G 1 420 000.

**ÉCLIPTA (1,25 pt).** Capitaux propres retraités au 31/12/2026 : capital 2 000 000 ; réserves 4 100 000 (après le dividende de 300 000) + 510 000 (C4) = **4 610 000** ; résultat 900 000 – 75 000 (C6) – 81 000 (C7) = **744 000**.

| | Total | Groupe (70 %) | PNC (30 %) |
|---|---:|---:|---:|
| Capital et réserves retraités | 6 610 000 | 4 627 000 | 1 983 000 |
| Titres éliminés / goodwill partiel | | – 6 000 000 + 1 163 000 | – |
| **Réserves** | | **– 210 000** | **1 983 000** |
| **Résultat retraité** | 744 000 | **520 800** | **223 200** |
| **Total** | 7 354 000 | | **2 206 200** |

Les réserves du groupe (– 210 000) correspondent à sa part du dividende prélevé sur les réserves de la date d'acquisition ; l'élimination du dividende chez LUNAVÈRE (C8, + 210 000) les compense : depuis l'acquisition, ÉCLIPTA n'a apporté au groupe que son résultat de 2026. Contrôle des PNC : 2 073 000 + 223 200 – 90 000 = 2 206 200.

**C12 – Bilan – Partage du résultat d'ÉCLIPTA et du dividende versé depuis l'acquisition (70 / 30)**, à la suite de C5

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.ECLIPTA | Résultat ÉCLIPTA retraité | 744 000 | |
| RSV_G | Réserves consolidées – part du groupe (70 % × 300 000) | 210 000 | |
| RSV_M | PNC – dividende reçu (30 % × 300 000) | 90 000 | |
| RSV.ECLIPTA | Réserves ÉCLIPTA – dividende de 2026 | | 300 000 |
| RST_G | Résultat consolidé – part du groupe (70 % × 744 000) | | 520 800 |
| RST_M | PNC – résultat (30 % × 744 000) | | 223 200 |

**STARVALE (0,75 pt).** Capitaux propres convertis : capital 1 180 000, résultat 174 000, écart de conversion – 43 000 (question 1.9).

| | Groupe (80 %) | PNC (20 %) |
|---|---:|---:|
| Capital (1 180 000) | 944 000 | 236 000 |
| Titres éliminés | – 944 000 | – |
| **Réserves** | **0** | **236 000** |
| **Écart de conversion** (– 43 000) | **– 34 400** | **– 8 600** |
| **Résultat** (174 000) | **139 200** | **34 800** |
| **PNC au 31/12/2026** | | **262 200** |

**C13 – Bilan – Élimination des titres STARVALE et partage (80 / 20)**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.STARVALE | Capital STARVALE (1 000 000 × 1,18) | 1 180 000 | |
| RST.STARVALE | Résultat STARVALE converti | 174 000 | |
| ECV_G | Écarts de conversion – part du groupe | 34 400 | |
| ECV_M | Écarts de conversion – PNC | 8 600 | |
| 261.LUNAVERE | Titres de participation STARVALE | | 944 000 |
| RSV_M | PNC – capital (20 % × 1 180 000) | | 236 000 |
| RST_G | Résultat consolidé – part du groupe | | 139 200 |
| RST_M | PNC – résultat | | 34 800 |
| ECV.STARVALE | Écart de conversion du bilan converti (solde débiteur) | | 43 000 |

**Réponses tolérées** : partage d'ÉCLIPTA présenté en une seule écriture à la clôture (C5 et C12 réunies : débit des réserves retraitées 4 610 000, crédit des réserves du groupe pour – 210 000), si les montants sont exacts.

**Erreurs fréquentes** : résultat d'ÉCLIPTA partagé avant les retraitements C6 et C7 (900 000) ; dividende versé au fondateur oublié dans les PNC (2 296 200) ; écart de conversion laissé en totalité au groupe ; capital des filiales réparti sans élimination des titres (`JUR-G04`).

### 1.12 b Mise en équivalence d'ORBIVISION (1 pt)

- Valeur d'équivalence : 50 % × (1 000 000 + 560 000 + 240 000) = **900 000 €** ; aucun goodwill (titres souscrits au pair à la création) ; quote-part du résultat : 50 % × 240 000 = **120 000 €** ; réserves : 50 % × 1 560 000 – 500 000 = **280 000 €** [V IAS 28 § 3, 10 ; F05 § 4] (0,5 pt).

**C14 – Bilan et C14R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | Titres mis en équivalence ORBIVISION | 900 000 | |
| 261.LUNAVERE | Titres de participation ORBIVISION | | 500 000 |
| RSV_G | Réserves consolidées – part du groupe | | 280 000 |
| RST_G | Résultat consolidé – part du groupe | | 120 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 120 000 | |
| QP_MEE | Quote-part du résultat net des coentreprises mises en équivalence | | 120 000 |

**Erreurs fréquentes** : ORBIVISION cumulée ligne à ligne ; valeur d'équivalence calculée sur les seuls capital et réserves (780 000) (`JUR-G03`).

### 1.12 c Capitaux propres consolidés au 31/12/2026 (2 pts)

**LUNAVÈRE retraitée (0,25 pt)** : réserves 22 400 000 + 210 000 (C8) = **22 610 000 €** ; résultat 5 017 500 + 12 500 (C3) – 210 000 (C8) = **4 820 000 €**.

**Tableau (1,25 pt).**

| Société | Réserves consolidées | Résultat part du groupe | Écarts de conversion (groupe) | PNC | dont résultat des PNC |
|---|---:|---:|---:|---:|---:|
| LUNAVÈRE (retraitée) | 22 610 000 | 4 820 000 | – | – | – |
| VERRIALE | 5 260 000 | 1 420 000 | – | – | – |
| ÉCLIPTA (goodwill compris) | – 1 373 000 + 1 163 000 = – 210 000 | 520 800 | – | 2 206 200 | 223 200 |
| STARVALE | 0 | 139 200 | – 34 400 | 262 200 | 34 800 |
| ORBIVISION | 280 000 | 120 000 | – | – | – |
| **Total** | **27 940 000** | **7 020 000** | **– 34 400** | **2 468 400** | **258 000** |

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital (celui de LUNAVÈRE) | 21 000 000 |
| Primes d'émission | 12 600 000 |
| Réserves consolidées | 27 940 000 |
| Résultat attribuable aux propriétaires de LUNAVÈRE | 7 020 000 |
| Écarts de conversion | – 34 400 |
| **Capitaux propres attribuables aux propriétaires de LUNAVÈRE** | **68 525 600** |
| Participations ne donnant pas le contrôle (dont résultat 258 000) | 2 468 400 |
| **Total des capitaux propres** | **70 994 000** |

**Résultat net de l'ensemble consolidé (0,5 pt)** : 7 020 000 + 258 000 = **7 278 000 €** ; part des PNC dans le résultat : 223 200 + 34 800 = 258 000 €.

**Contrôle (non noté).** Capitaux propres individuels de LUNAVÈRE, VERRIALE et ÉCLIPTA (61 017 500 + 9 990 000 + 7 000 000 = 78 007 500) + actif net converti de STARVALE (1 311 000) – impôt différé des dérogatoires (85 000) – four net (225 000) + gain de change (12 500) + brevet net (800 000 – 100 000 – 175 000 = 525 000) – passif éventuel net (90 000) – banc net (81 000) – titres VERRIALE, ÉCLIPTA et STARVALE (9 944 000) + goodwill (1 163 000) + titres ORBIVISION réévalués (900 000 – 500 000 = 400 000) = **70 994 000 €**. Résultat : 5 017 500 + 1 450 000 + 900 000 + 174 000 + 12 500 – 210 000 + 45 000 – 75 000 – 75 000 – 81 000 + 120 000 = **7 278 000 €**.

**Réponses tolérées** : primes d'émission regroupées avec le capital ; écart de conversion inclus dans les réserves s'il est identifié.

**Erreurs fréquentes** : capital des filiales ajouté à celui de la mère ; PNC comprises dans les capitaux propres attribuables aux propriétaires ; écart de conversion des PNC laissé dans la part du groupe ; goodwill oublié dans les réserves d'ÉCLIPTA (– 1 373 000) (`JUR-G01`, `JUR-G04`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 b), B94 | Élimination des titres, partage, PNC dans les capitaux propres | [V] | F05 § 3 ; F03 § 3 |
| IAS 28 § 3, 10 | Mise en équivalence de la coentreprise | [V] | F05 § 4 |
| IAS 21 § 41 | Part des PNC dans l'écart de conversion | [V] | F04 § 14.2 |

---

### 1.13 a Résultat par action (2,5 pts)

**Numérateur (0,5 pt).** Résultat attribuable aux porteurs d'actions ordinaires de la société mère : **7 020 000 €** (question 1.12 c), sans la part des PNC ; aucune action de préférence [V IAS 33 § 9, 10, 12 ; F14 § 5].

**Nombre moyen pondéré d'actions (0,75 pt).** Les actions sont prises en compte à partir de leur date d'émission, pondérées par le temps [V IAS 33 § 19 à 21 ; F14 § 5] :

| Actions | Nombre | Pondération | Nombre pondéré |
|---|---:|---:|---:|
| En circulation au 01/01/2026 | 3 600 000 | 12/12 | 3 600 000 |
| Remises aux vendeurs d'ÉCLIPTA le 01/01/2026 | 200 000 | 12/12 | 200 000 |
| Émises en numéraire le 01/10/2026 | 400 000 | 3/12 | 100 000 |
| **Nombre moyen pondéré** | | | **3 900 000** |

**Résultats par action (0,5 pt).** Résultat de base : 7 020 000 / 3 900 000 = **1,80 €** ; aucun instrument donnant accès au capital, donc aucune action ordinaire potentielle dilutive : résultat dilué = **1,80 €** [V IAS 33 § 30 à 32 ; F14 § 5].

**Présentation (0,75 pt).** Obligatoire pour LUNAVÈRE, dont les actions sont négociées sur un marché réglementé [V IAS 33 § 2 ; F14 § 4, § 5], calculé sur la base consolidée [V § 4] ; présenté dans l'état du résultat net et des autres éléments du résultat global, pour le résultat attribuable aux propriétaires de la mère, pour chaque période présentée ; une seule ligne suffit lorsque les résultats de base et dilué sont égaux [V § 66, 67]. Selon le règlement ANC, il ne serait obligatoire que pour certaines sociétés (Euronext Growth), sans règle de calcul [V F14 § 4].

**Réponses tolérées** : pondération en jours (même nombre, les émissions ayant lieu un premier du mois) ; résultat par action exprimé à 1,8 €.

**Erreurs fréquentes** : nombre d'actions de clôture (4 200 000 : 1,67 €) ; actions remises aux vendeurs d'ÉCLIPTA omises (3 700 000 : 1,90 €) ; résultat de l'ensemble au numérateur (7 278 000 : 1,87 €) (`JUR-F02`).

### 1.13 b État du résultat net et des autres éléments du résultat global (2 pts)

**Extrait (1,25 pt).**

| 2026 | Montant |
|---|---:|
| **Résultat net de l'ensemble consolidé** | **7 278 000** |
| dont attribuable aux propriétaires de LUNAVÈRE | 7 020 000 |
| dont attribuable aux participations ne donnant pas le contrôle | 258 000 |
| *Résultat de base et dilué par action attribuable aux propriétaires* | *1,80 €* |
| Autres éléments du résultat global – éléments qui seront reclassés en résultat net : écarts de conversion de STARVALE | – 43 000 |
| Autres éléments du résultat global – éléments qui ne seront pas reclassés | – |
| **Résultat global de l'ensemble consolidé** | **7 235 000** |
| dont attribuable aux propriétaires de LUNAVÈRE (7 020 000 – 34 400) | 6 985 600 |
| dont attribuable aux participations ne donnant pas le contrôle (258 000 – 8 600) | 249 400 |

**Classement de l'écart de conversion (0,75 pt).** L'état présente le résultat net, le total des autres éléments du résultat global et le résultat global, chacun attribué aux propriétaires de la mère et aux PNC [V IAS 1 § 81A, 81B ; IFRS 10 B94 ; F14 § 2.3]. L'écart de conversion d'un établissement à l'étranger est un autre élément du résultat global **qui sera reclassé en résultat** lors de la sortie de STARVALE [V IAS 21 § 48 ; IAS 1 § 82A ; F14 § 2.3] ; son cumul forme une composante distincte des capitaux propres [V IAS 21 § 41]. La présentation suit IAS 1 en 2026 ; IFRS 18 s'appliquera aux comptes de 2027 [V F14 § 0].

**Réponses tolérées** : présentation en deux états distincts (résultat net, puis autres éléments du résultat global), si les totaux et les attributions sont exacts ; résultat par action placé sous l'extrait.

**Erreurs fréquentes** : écart de conversion présenté comme non recyclable ou inclus dans le résultat net ; écart attribué en totalité aux propriétaires ; quote-part d'ORBIVISION présentée en autres éléments du résultat global (`JUR-F07`, `JUR-G04`).

**Références normatives (1.13)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 33 § 2, 4, 9, 10, 12, 19 à 21, 30 à 32, 66, 67 | Champ ; résultat de base et dilué ; présentation | [V] | F14 § 4, § 5 |
| IAS 1 § 81A, 81B, 82A ; IFRS 10 B94 | Résultat global et son attribution ; éléments recyclables | [V] | F14 § 2.3 |
| IAS 21 § 41, 48 ; règlement (UE) 2026/338 | Écart de conversion recyclable ; IFRS 18 à partir de 2027 | [V] | F04 § 14.2 ; F14 § 0 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification, distinction avec une cession, bénéficiaire de la rémunération, cadre choisi, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2,5 |
| 2.2 Régime de faveur de plein droit, conséquences pour BOULÈVRE, valeur fiscale des actions reçues, engagements de CARAMBEL | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 a) Nombre d'actions, augmentation de capital, prime d'apport | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1,5 |
| 2.3 b) Répartition du capital de CARAMBEL après l'opération | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1,5 |
| 2.4 Situation de contrôle, sens, mode d'évaluation, hypothèse d'une majorité pour BOULÈVRE | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2,5 |
| 2.5 Soulte du projet, limite légale, tolérance fiscale, variante de M. LOUVRIOT, conseil | `1.2.b` Déterminer une soulte simple et vérifier sa légalité ; `1.1.b` | 2 |
| 2.6 Provision pour impôts, amortissements dérogatoires, fonds commercial, composition de l'apport | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 4 |
| 2.7 a) BOULÈVRE : apport, actions et soulte reçues | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2 |
| 2.7 b) CARAMBEL : augmentation de capital, soulte, réalisation des apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 3 |
| 2.8 Amortissements dérogatoires chez les deux sociétés, frais, prime après l'opération | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.9 Note à M. LOUVRIOT | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1,5 |
| **Total** | | **25** |

---

### 2.1 Qualification de l'opération et cadre (2,5 pts)

- *Qualification et bénéficiaire de la rémunération (1 pt).* L'opération envisagée est un **apport partiel d'actif** : BOULÈVRE transmet à CARAMBEL, société existante, un ensemble d'actifs et de passifs formant une **branche autonome** (l'atelier des billards de Valdahon, avec ses machines, ses stocks, ses créances, ses dettes et son emprunt) et reçoit en échange des **titres de la bénéficiaire** [V PCG art. 710-2, F01 § 1]. C'est **BOULÈVRE elle-même**, et non la famille LOUVRIOT, qui reçoit les actions nouvelles de CARAMBEL et la soulte d'arrondi (0,5). BOULÈVRE **n'est pas dissoute** : elle garde la fonderie et le métier des boules, et l'atelier des billards est remplacé, à son actif, par une participation dans CARAMBEL ; ses actionnaires ne reçoivent rien et gardent leurs actions BOULÈVRE (0,5).
- *Différence avec une cession (0,75 pt).* Dans une **vente**, CARAMBEL paierait un **prix en numéraire**, qu'elle devrait financer ; BOULÈVRE encaisserait de la trésorerie, n'aurait plus aucun lien avec l'activité et serait **imposée immédiatement** sur la plus-value de cession, comme pour une cessation partielle d'entreprise [V BOI-IS-FUS-20-40-30 § 100, F02 § 1]. Dans l'apport, la branche est payée **en actions émises** par CARAMBEL, sans sortie de trésorerie (hors soulte de 210 €, 2.3), BOULÈVRE reste exposée, par sa participation, à la réussite des billards au sein d'une gamme complète de jeux de café, et le régime fiscal de faveur permet de **reporter** l'imposition de la plus-value (2.2).
- *Cadre choisi (0,5 pt).* D'un commun accord, les deux sociétés soumettent l'apport au **régime juridique des scissions**, ce que le Code de commerce autorise [V C. com. L. 236-27, al. 1, relu le 27/12/2026, F01 § 4] : l'opération reste un apport partiel d'actif (BOULÈVRE n'est pas dissoute), mais suit les règles de la scission, notamment la **limite de la soulte** à 10 % du nominal des actions attribuées (2.5). Sur le plan fiscal, elle est placée sous le régime de faveur (2.2).
- *Référentiel (0,25 pt).* L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié), qui vise les apports partiels d'actif rémunérés par des titres et retracés dans un traité et fixe le mode d'évaluation des apports [V PCG art. 710-1, 720-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions et plein droit (0,75 pt).* Les deux sociétés sont **soumises à l'IS** [V CGI art. 210 C-1, F02 § 1]. L'atelier forme une **branche complète d'activité**, c'est-à-dire une exploitation autonome, capable de fonctionner par ses propres moyens, appréciée dans l'organisation de l'apporteuse [V BOI-IS-FUS-20-20 § 10 à 90, F02 § 1] : site et bâtiment propres où aucune autre activité n'est exercée, 18 salariés affectés au seul atelier et compris dans la branche, clientèle distincte (particuliers, cafés, clubs de billard), machines, stocks, créances, dettes et emprunt de l'atelier ; les services communs restés au siège ne lui retirent pas son autonomie (annexe 2.3). L'opération répond à un **motif économique** (recentrage de BOULÈVRE sur les boules, gamme complète pour CARAMBEL) [V CGI art. 210-0 A, III, F02 § 1]. Le régime de l'art. 210 A s'applique alors **de plein droit** à l'apport d'une branche complète, **sans agrément** [V CGI art. 210 B-1, F02 § 1] ; l'engagement de conserver trois ans les titres reçus a été supprimé pour les apports non soumis à agrément réalisés depuis le 1er janvier 2018 [V BOI-IS-FUS-20-40, remarque, F02 § 1] : l'agrément et cet engagement ne concernent plus que les apports qui ne forment pas une branche complète [V CGI art. 210 B-3, F02 § 1]. Seule réserve : la soulte doit rester inférieure à la valeur d'une action de CARAMBEL (2.5).
- *Conséquences pour BOULÈVRE (0,75 pt).* La **plus-value d'apport** de 2 450 210 – 1 400 210 = **1 050 000 €**, comptabilisée en produit exceptionnel (2.7), **n'est pas soumise à l'IS** en 2027 [V CGI art. 210 A-1, applicable aux apports par 210 B-1, F02 § 2] : elle est déduite de manière extra-comptable. Les **amortissements dérogatoires** des machines (60 000 €), repris en résultat chez BOULÈVRE puisque les machines sortent de son bilan (2.8), ne sont pas imposés non plus : CARAMBEL les reconstitue et les reprendra dans les mêmes conditions (annexe 2.5) [V BOI-IS-FUS-30-20 § 10, transposé à l'apport à la valeur réelle par le traité, F02 § 1]. Les résultats propres de la branche ne sont pas imposés immédiatement [V BOI-IS-FUS-20-40-30 § 100, F02 § 1]. Il s'agit d'un **report**, non d'une exonération définitive.
- *Valeur fiscale des actions reçues (0,5 pt).* La plus-value de cession future des actions CARAMBEL sera calculée par référence à la **valeur fiscale des biens apportés** dans les écritures de BOULÈVRE [V CGI art. 210 B-2, F02 § 1] : 1 400 210 – 60 000 (amortissements dérogatoires déduits fiscalement, valeur fiscale des machines 300 000 – 60 000 = 240 000 €) = **1 340 210 €**, pour une valeur comptable de 2 450 000 € (2.7 a). L'écart de 1 109 790 € correspond à la plus-value d'apport en sursis (1 050 000 €) et aux dérogatoires repris sans impôt (60 000 €), diminués de la soulte encaissée (210 €).
- *Engagements de CARAMBEL (0,5 pt)* [V CGI art. 210 A-3, F02 § 2 et § 4] : reprendre à son passif les **amortissements dérogatoires** des machines et les réintégrer dans les mêmes conditions que BOULÈVRE (a) ; calculer la plus-value de cession future du **terrain** d'après sa valeur fiscale chez BOULÈVRE, 300 000 € (c) ; **réintégrer** dans son résultat imposable les plus-values sur biens amortissables, par parts égales : bâtiment 300 000 / 15 = **20 000 €** par an, machines 60 000 / 5 = **12 000 €** par an (la plus-value sur la construction, environ 83 % du total, ne dépasse pas 90 % : pas de durée moyenne pondérée), en amortissant ces biens sur leur valeur d'apport (d) ; inscrire les **stocks** à leur valeur fiscale chez BOULÈVRE (e), ce que fait l'apport, valeur réelle et valeur fiscale étant égales. Le fonds commercial, non amorti, relève du c, avec une valeur fiscale nulle chez BOULÈVRE, qui l'a créé [V CGI art. 210 A-3 d, al. 2, F02 § 4].

---

### 2.3 Rémunération et répartition du capital (3 pts)

**a) Nombre d'actions, augmentation de capital et prime d'apport (1,5 pt)**
- *Nombre d'actions (0,5 pt).* Valeur d'une action CARAMBEL : 7 000 000 / 20 000 = **350 €**. Dans un apport partiel d'actif, le nombre d'actions se déduit de la valeur de la branche et de la valeur unitaire de la bénéficiaire, sur les valeurs réelles du traité quel que soit le mode d'évaluation des apports [V PCG art. 740-1, F01 § 1 et § 4] : 2 450 210 / 350 = **7 000,60**, soit **7 000 actions** entières.
- *Soulte (0,25 pt).* 2 450 210 – 7 000 × 350 = 2 450 210 – 2 450 000 = **210 €** (0,60 action), payée par CARAMBEL.
- *Augmentation de capital (0,25 pt).* 7 000 × 100 = **700 000 €**.
- *Prime d'apport (0,5 pt).* Valeur des apports – augmentation de capital – soulte : 2 450 210 – 700 000 – 210 = **1 750 000 €** ; contrôle : 7 000 × (350 – 100) = 1 750 000 €. La soulte ne rémunère aucune action : elle diminue la prime [V F01 § 4 et § 9]. Ce montant précède la reconstitution des dérogatoires et l'imputation des frais (2.8).

**b) Répartition du capital de CARAMBEL après l'opération (1,5 pt)**

| Associé | Actions avant | Actions émises | Actions après | % du capital et des droits de vote |
|---|---:|---:|---:|---:|
| Mme Agnès MOUILLARD | 12 000 | | 12 000 | 44,44 % |
| M. Joël MOUILLARD | 5 000 | | 5 000 | 18,52 % |
| Mme Lise MOUILLARD | 3 000 | | 3 000 | 11,11 % |
| SA BOULÈVRE | – | 7 000 | 7 000 | 25,93 % |
| **Total** | **20 000** | **7 000** | **27 000** | **100 %** |

Tableau (1) ; commentaire (0,5) : le capital de CARAMBEL passe à 27 000 × 100 = **2 700 000 €**. La famille MOUILLARD passe de 100 % à **74,07 %** des droits de vote et Mme Agnès MOUILLARD reste la première associée (44,44 %) et la présidente ; BOULÈVRE devient un associé **minoritaire** (25,93 %), sans pacte ni dirigeant désigné. Cette répartition fonde l'analyse du sens de l'opération (2.4).

---

### 2.4 Mode d'évaluation des apports (2,5 pts)

- *Situation de contrôle (0,75 pt).* Aucune des deux sociétés ne détient d'action de l'autre ; CARAMBEL est détenue par la famille MOUILLARD, BOULÈVRE par la famille LOUVRIOT, sans lien entre elles, et aucune entité ne contrôle les deux sociétés (annexe 2.1). Le contrôle s'apprécie au niveau des personnes morales, sans tenir compte du contrôle ultime exercé par des personnes physiques [V PCG art. 741-1 et son IR 3, recueil ANC p. 390, F01 § 2.1 et § 2.2]. L'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1, 741-2, F01 § 2.1], situation appréciée à la **date de réalisation**, le 1er avril 2027 (annexe 2.6).
- *Sens (0,75 pt).* Après l'opération, BOULÈVRE détient **25,93 %** de CARAMBEL (2.3 b) : elle **perd le contrôle** de la branche apportée, exploitée désormais par une société qu'elle ne dirige pas, et **ne prend pas le contrôle** de la bénéficiaire, dont la famille MOUILLARD garde 74,07 % des droits de vote et la présidence. L'apport est **à l'endroit** [V PCG art. 742-1, F01 § 2.2] : la branche est la cible, CARAMBEL l'initiatrice.
- *Mode d'évaluation (0,5 pt).* Apport à l'endroit sous contrôle distinct : **valeur réelle** [V PCG art. 743-1, cas (4), F01 § 2.3]. CARAMBEL prend le contrôle d'une activité qu'elle ne contrôlait pas : l'opération est traitée comme une acquisition.
- *Si BOULÈVRE obtenait la majorité (0,5 pt).* L'apport serait **à l'envers** : l'apporteuse prendrait le contrôle de la bénéficiaire [V PCG art. 742-2, F01 § 2.2] ; sous contrôle distinct, les apports seraient évalués à la **valeur comptable** [V PCG art. 743-1, cas (3), F01 § 2.3]. CARAMBEL reprendrait les valeurs brutes, les amortissements et les valeurs nettes de BOULÈVRE (actif net comptable de 1 400 210 €), sans fonds commercial ni provision pour impôts ; le nombre d'actions resterait calculé sur les valeurs réelles, mais la prime serait égale à l'actif net comptable diminué de l'augmentation de capital et de la soulte ; BOULÈVRE ne constaterait aucune plus-value d'apport [V F01 § 4, ajout du 11/12/2026]. Il faudrait pour cela que la branche vaille plus que CARAMBEL (plus de 20 000 actions à émettre, soit plus de 7 000 000 €), ce qui n'est pas le cas.

---

### 2.5 Soulte (2 pts)

- *Soulte du projet et limite légale (0,75 pt).* La soulte est de **210 €** (2.3 a). L'apport étant soumis au régime juridique des scissions, la soulte en espèces ne peut dépasser **10 % de la valeur nominale des actions attribuées** [V C. com. L. 236-27, al. 1, et L. 236-18, al. 3, relus le 27/12/2026, F01 § 4] : 10 % × 7 000 × 100 = **70 000 €**. La soulte du projet est **légale**.
- *Tolérance fiscale (0,25 pt).* Le régime de faveur n'est pas refusé lorsque la soulte perçue par l'apporteuse est **inférieure à la valeur d'une action** de la bénéficiaire [V BOI-IS-FUS-20-20 § 130, F02 § 1] : 210 € < **350 €**. Le projet préserve le régime.
- *Variante de M. LOUVRIOT (0,75 pt).* Avec **6 500 actions** (2 275 000 €), la soulte serait de 2 450 210 – 2 275 000 = **175 210 €** :
  - elle dépasserait le **plafond légal** de 10 % × 6 500 × 100 = **65 000 €** : le traité ne pourrait pas être conclu sous le régime juridique des scissions choisi par les deux sociétés ;
  - elle dépasserait très largement la **valeur d'une action** (350 €) : l'apport procurerait de la liquidité à BOULÈVRE et le **régime de faveur** serait refusé. L'apport deviendrait une cessation partielle d'entreprise imposée immédiatement : plus-value fiscale de 2 450 210 – 1 340 210 = **1 110 000 €**, soit environ **277 500 €** d'IS (ordre de grandeur), plus que la trésorerie obtenue.
- *Conseil (0,25 pt).* Garder la rémunération du projet (**7 000 actions et 210 €**) et financer la ligne d'usinage autrement (emprunt bancaire, autofinancement). BOULÈVRE, qui n'a pris aucun engagement de conservation, pourra céder tout ou partie des actions plus tard, en acceptant l'imposition de la plus-value calculée sur la valeur fiscale (2.2). Avec 6 500 actions, BOULÈVRE resterait de toute façon minoritaire (24,53 %).

---

### 2.6 Valeur des apports et provision pour impôts (4 pts)

- *Actif net comptable et écarts (0,75 pt).* Actif net comptable de la branche : 2 130 210 – 730 000 = **1 400 210 €**.

| Élément (en €) | Valeur nette comptable | Valeur fiscale | Valeur réelle | Écart valeur réelle – valeur nette comptable |
|---|---:|---:|---:|---:|
| Terrain | 300 000 | 300 000 | 500 000 | + 200 000 |
| Bâtiment de l'atelier | 700 000 | 700 000 | 1 000 000 | + 300 000 |
| Machines | 300 000 | 240 000 | 360 000 | + 60 000 |
| Stocks, clients | 830 210 | 830 210 | 830 210 | – |
| Emprunt, fournisseurs | – 730 000 | – 730 000 | – 730 000 | – |
| **Total** | **1 400 210** | **1 340 210** | **1 960 210** | **+ 560 000** |

- *Impôt différé sur les biens amortissables (0,75 pt).* Le bâtiment et les machines sont **amortissables** : leurs plus-values, non imposées chez BOULÈVRE, seront réintégrées dans le résultat imposable de CARAMBEL [V CGI art. 210 A-3 d, F02 § 4], qui les amortira sur leur valeur d'apport. L'apport comprend donc un **passif d'impôt différé** : bâtiment 300 000 × 25 % = **75 000 €** ; machines 60 000 × 25 % = **15 000 €** [V PCG art. 744-1, F01 § 3.3].
- *Amortissements dérogatoires (0,75 pt).* Ils sont des **provisions réglementées**, classées en capitaux propres : ils ne sont pas déduits de l'actif net apporté [V PCG art. 214-8 et 313-1, F01 § 8]. CARAMBEL les **reconstitue** et les reprendra dans son résultat imposable (annexe 2.5) : ils portent un impôt futur de 60 000 × 25 % = **15 000 €**, intégré à l'apport comme dans le corrigé du sujet zéro pour une provision réglementée reconstituée [V F01 § 3.3, F02 § 6]. Contrôle : pour les machines, l'impôt latent porte sur l'écart entre leur valeur réelle et leur **valeur fiscale**, (360 000 – 240 000) × 25 % = 30 000 € = 15 000 + 15 000.
- *Écarts sans impôt différé (0,25 pt).* **Terrain** : bien non amortissable dont la plus-value ne sera imposée qu'à sa cession, que CARAMBEL n'envisage pas : aucun impôt différé, selon la convention de l'annexe 2.6 [F01 § 3.3]. **Stocks, clients, dettes** : valeur réelle égale à la valeur fiscale. **Fonds commercial** : écart résiduel, non amorti, sans impôt différé (annexe 2.6).
- *Provision pour impôts (0,25 pt).* Base (300 000 + 60 000 + 60 000) = 420 000 € ; provision : 75 000 + 15 000 + 15 000 = **105 000 €**, au compte 1523 Provisions pour impôts.
- *Actif net identifié et fonds commercial (0,5 pt).* Actif net réel identifié : 2 690 210 – 730 000 – 105 000 = **1 855 210 €** (ou 1 400 210 + 560 000 – 105 000) ; fonds commercial : 2 450 210 – 1 855 210 = **595 000 €** (compte 207) [V PCG art. 744-1, F01 § 3.1]. Il représente la clientèle, la notoriété et le savoir-faire de l'atelier, non identifiables séparément.
- *Composition de l'apport (0,75 pt).*

| Élément (en €) | Valeur d'apport |
|---|---:|
| Fonds commercial | 595 000 |
| Terrain | 500 000 |
| Bâtiment de l'atelier | 1 000 000 |
| Machines | 360 000 |
| Stocks de matières premières | 150 210 |
| Stocks de produits finis | 300 000 |
| Clients | 380 000 |
| **Total des actifs** | **3 285 210** |
| Provision pour impôts | – 105 000 |
| Emprunt | – 400 000 |
| Fournisseurs | – 330 000 |
| **Valeur des apports** | **2 450 210** |

---

### 2.7 Écritures au 1er avril 2027 (5 pts)

Toutes les écritures ci-dessous sont équilibrées.

**a) BOULÈVRE (2 pts)**

**F1 — Apport de l'activité de billards (1,5 pt).** Sortie des immobilisations pour leur valeur brute et de leurs amortissements (0,5) ; sortie des stocks, des clients, de l'emprunt et des fournisseurs (0,5) ; créance sur CARAMBEL pour la valeur d'apport et **plus-value d'apport** de 2 450 210 – 1 400 210 = 1 050 000 €, présentée en résultat exceptionnel (annexe 2.6) (0,5) [V PCG art. 1212-26 et 513-5, F01 § 9]. Les amortissements dérogatoires ne figurent pas dans cette écriture (2.8).

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – CARAMBEL, compte d'apport | 2 450 210 | |
| 2813 Amortissements des constructions (bâtiment de l'atelier) | 500 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels (machines) | 600 000 | |
| 164 Emprunts auprès des établissements de crédit (atelier) | 400 000 | |
| 401 Fournisseurs (atelier) | 330 000 | |
| 211 Terrains (atelier) | | 300 000 |
| 2131 Bâtiments (atelier) | | 1 200 000 |
| 2154 Matériels industriels (machines de l'atelier) | | 900 000 |
| 31 Matières premières et fournitures (bois, ardoises, draps) | | 150 210 |
| 355 Produits finis (billards) | | 300 000 |
| 411 Clients (atelier) | | 380 000 |
| 778 Autres produits exceptionnels (plus-value d'apport) | | 1 050 000 |
| **Total** | **4 280 210** | **4 280 210** |

**F2 — Réception des actions et de la soulte (0,5 pt).** Les actions reçues sont inscrites en titres de participation pour leur **valeur d'apport** [V PCG art. 1212-26, F01 § 9] : 7 000 × 350 = **2 450 000 €**, soit la valeur de la branche diminuée de la soulte encaissée [V F01 § 4].

| Compte | Débit | Crédit |
|---|---:|---:|
| 261 Titres de participation (7 000 actions CARAMBEL) | 2 450 000 | |
| 512 Banques (soulte reçue) | 210 | |
| 467 Divers comptes débiteurs – CARAMBEL, compte d'apport | | 2 450 210 |

**b) CARAMBEL (3 pts)**

**F3 — Augmentation de capital et soulte (1 pt).** Capital et prime d'apport (0,75) ; soulte et compte d'apport (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (BOULÈVRE) | 2 450 210 | |
| 101 Capital (7 000 × 100) | | 700 000 |
| 1043 Primes d'apport | | 1 750 000 |
| 512 Banques (soulte versée à BOULÈVRE) | | 210 |

**F4 — Réalisation des apports à la valeur réelle (2 pts).** Immobilisations inscrites pour leur **valeur réelle**, qui devient leur valeur brute, sans reprise des amortissements de BOULÈVRE (0,5) ; fonds commercial (0,5) ; stocks et clients (0,25) ; **provision pour impôts** (0,5) ; emprunt, fournisseurs et compte d'apport (0,25).

| Compte | Débit | Crédit |
|---|---:|---:|
| 207 Fonds commercial | 595 000 | |
| 211 Terrains | 500 000 | |
| 2131 Bâtiments (atelier de Valdahon) | 1 000 000 | |
| 2154 Matériels industriels (machines de l'atelier) | 360 000 | |
| 31 Matières premières et fournitures | 150 210 | |
| 355 Produits finis (billards) | 300 000 | |
| 411 Clients | 380 000 | |
| 164 Emprunts auprès des établissements de crédit | | 400 000 |
| 401 Fournisseurs | | 330 000 |
| 1523 Provisions pour impôts | | 105 000 |
| 4561 Associés – Comptes d'apport en société (BOULÈVRE) | | 2 450 210 |
| **Total** | **3 285 210** | **3 285 210** |

CARAMBEL reprendra la provision pour impôts en résultat en fonction de son utilisation [V PCG art. 744-1, F01 § 3.3], à mesure que les fractions de plus-values et les dérogatoires reconstitués seront compris dans son résultat imposable.

---

### 2.8 Écritures complémentaires (2 pts)

**F5 — CARAMBEL : reconstitution des amortissements dérogatoires (0,75 pt).** *Justification (0,25).* Les dérogatoires, compris dans l'actif net apporté et donc dans la prime, sont reconstitués **par prélèvement sur la prime d'apport**, comme le prévoit le traité, pour être repris dans les mêmes conditions que chez BOULÈVRE [V CGI art. 210 A-3 a ; BOI-IS-FUS-30-20 § 10 ; corrigé du sujet zéro, F01 § 8, F02 § 2]. *Écriture (0,5).*

| Compte | Débit | Crédit |
|---|---:|---:|
| 1043 Primes d'apport | 60 000 | |
| 145 Amortissements dérogatoires (machines reçues de BOULÈVRE) | | 60 000 |

**F6 — CARAMBEL : frais de l'opération (0,5 pt).** Les frais d'augmentation de capital peuvent être imputés sur la prime [V PCG art. 212-9, F01 § 7], pour leur montant **net d'impôt**, méthode de référence retenue par l'annexe 2.7 [V avis CU CNC n° 2000-D, recueil ANC p. 103, F01 § 7] : 15 000 × 75 % = **11 250 €** sur la prime ; économie d'impôt 15 000 × 25 % = 3 750 €.

| Compte | Débit | Crédit |
|---|---:|---:|
| 1043 Primes d'apport | 11 250 | |
| 444 État – Impôts sur les bénéfices | 3 750 | |
| 512 Banques | | 15 000 |

**F7 — BOULÈVRE : reprise des amortissements dérogatoires (0,5 pt).** Les machines étant sorties du bilan de BOULÈVRE, les dérogatoires qui s'y rattachent n'ont plus d'objet et sont repris en résultat ; ce produit est déduit extra-comptablement, puisqu'ils sont reconstitués chez CARAMBEL (annexe 2.5) [V BOI-IS-FUS-30-20 § 10, F02 § 1].

| Compte | Débit | Crédit |
|---|---:|---:|
| 145 Amortissements dérogatoires (machines de l'atelier) | 60 000 | |
| 78725 Reprises sur provisions réglementées – amortissements dérogatoires | | 60 000 |

**Prime d'apport après l'opération (0,25 pt).** 1 750 000 – 60 000 – 11 250 = **1 678 750 €**. Capitaux propres de CARAMBEL : capital 2 700 000 + prime d'apport 1 678 750 + amortissements dérogatoires 60 000 + réserve légale 200 000 + autres réserves 2 100 000 = **6 738 750 €** (4 300 000 + 2 450 210 – 210 – 11 250).

---

### 2.9 Note à M. LOUVRIOT (1,5 pt)

*Objet : effets de l'apport de l'activité de billards sur les comptes de BOULÈVRE.*

| BOULÈVRE (en €) | Avant | Apport | Après |
|---|---:|---:|---:|
| Terrains | 520 000 | – 300 000 | 220 000 |
| Constructions nettes | 1 600 000 | – 700 000 | 900 000 |
| Matériel industriel net | 1 100 000 | – 300 000 | 800 000 |
| Titres de participation CARAMBEL | – | + 2 450 000 | 2 450 000 |
| Stocks | 1 150 210 | – 450 210 | 700 000 |
| Clients | 900 000 | – 380 000 | 520 000 |
| Disponibilités | 329 790 | + 210 | 330 000 |
| **Total de l'actif** | **5 600 000** | **+ 320 000** | **5 920 000** |
| Capital et réserves | 3 310 000 | | 3 310 000 |
| Amortissements dérogatoires | 90 000 | – 60 000 | 30 000 |
| Résultat de 2027 (effets de l'apport) | – | + 1 110 000 | 1 110 000 |
| *Total des capitaux propres* | *3 400 000* | *+ 1 050 000* | *4 450 000* |
| Emprunts auprès des établissements de crédit | 1 100 000 | – 400 000 | 700 000 |
| Fournisseurs | 720 000 | – 330 000 | 390 000 |
| Dettes fiscales et sociales | 380 000 | | 380 000 |
| **Total du passif** | **5 600 000** | **+ 320 000** | **5 920 000** |

- *Bilan (0,5 pt)* : tableau ci-dessus. L'atelier (2 130 210 € d'actifs, 730 000 € de dettes) est remplacé par une participation de **2 450 000 €** (25,93 % de CARAMBEL), qui représente 41,39 % de l'actif.
- *Résultat, capitaux propres et trésorerie (0,5 pt)* : le résultat de 2027 comprend **1 110 000 €** de produits liés à l'apport (plus-value d'apport 1 050 000 € et reprise des dérogatoires 60 000 €), **non encaissés, non renouvelables et non imposés** en 2027 (régime de faveur). Les capitaux propres passent de 3 400 000 € à **4 450 000 €** ; seule la plus-value les augmente, les dérogatoires passant des provisions réglementées au résultat. La trésorerie ne gagne que la soulte de **210 €** : l'apport ne finance pas la nouvelle ligne d'usinage, et les billards ne rapporteront plus à BOULÈVRE que des dividendes de CARAMBEL.
- *Enjeux (0,5 pt)* :
  - *Banque* : l'emprunt de l'atelier (400 000 €) suit la branche et devient une dette de CARAMBEL ; l'endettement bancaire de BOULÈVRE baisse à 700 000 € et le rapport emprunts / capitaux propres passe de 0,32 à 0,16, mais la hausse des capitaux propres vient d'une plus-value latente et une partie de l'actif productif est remplacée par une participation minoritaire non cotée, difficile à céder ou à donner en garantie. Le financement de la ligne d'usinage reposera sur les seuls flux des boules.
  - *Administration fiscale* : aucun engagement de conservation n'est exigé, mais une cession des actions CARAMBEL fera tomber le sursis : la plus-value sera calculée sur la **valeur fiscale de 1 340 210 €**, et non sur 2 450 000 € (2.2). CARAMBEL réintégrera 20 000 € par an pour le bâtiment et 12 000 € par an pour les machines, reprendra les dérogatoires reconstitués et gardera la valeur fiscale de 300 000 € pour le terrain. La soulte, inférieure à la valeur d'une action, préserve le régime.

---

### Réponses tolérées
- **2.1** : distinction avec une scission de BOULÈVRE présentée en plus de la cession ; option pour le régime des scissions mentionnée sans sa conséquence sur la soulte, si celle-ci est traitée à la question 2.5.
- **2.2** : sursis présenté comme une « exonération sous condition » si la valeur fiscale des actions est indiquée ; valeur fiscale des actions de 1 400 210 € si les dérogatoires ne sont pas évoqués, avec une pénalité limitée à l'item ; engagements de CARAMBEL présentés sans les durées de réintégration.
- **2.3 a** : nombre théorique arrondi à 7 000,6 ; prime calculée en deux temps (2 450 210 – 700 000 = 1 750 210, puis – 210).
- **2.4** : contrôle distinct justifié sans le niveau des personnes morales, si l'absence de lien entre les deux sociétés est relevée ; hypothèse d'une majorité traitée sans le calcul de la valeur nécessaire.
- **2.5** : IS de la variante non chiffré si l'imposition immédiate de la plus-value d'apport est expliquée ; IS calculé sur la seule plus-value comptable (1 050 000 × 25 % = 262 500 €).
- **2.6** : provision pour impôts présentée par élément (bâtiment 75 000, machines 30 000) avec la base « valeur réelle – valeur fiscale » des machines ; présentation de l'apport en partant de l'actif net comptable.
- **2.6, 2.7 et 2.8** : amortissements dérogatoires déduits de l'actif net apporté et repris directement au crédit du compte 145 dans l'écriture de réalisation, sans prélèvement ultérieur sur la prime, si la présentation reste cohérente dans tout le dossier [F01 § 8, réponse tolérée] ; l'item de l'écriture F5 est alors compté à moitié. Provision de 90 000 € (dérogatoires non retenus dans la base) et fonds commercial de 580 000 €, si le raisonnement sur les seules plus-values amortissables est explicite : seul l'item des dérogatoires de la question 2.6 est perdu, les écritures cohérentes sont acceptées.
- **2.7** : F1 et F2 réunies ; écriture de l'apporteuse sans compte d'apport ; F3 et F4 réunies ; stocks regroupés sur un seul compte de stocks.
- **2.9** : capitaux propres présentés sans distinguer la plus-value et la reprise des dérogatoires, si le total est juste.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime d'apport calculée sans déduire la soulte (1 750 210 €), sur l'actif net comptable ou sur l'actif net identifié sans le fonds commercial ; frais imputés pour leur montant brut (15 000 €).
- `JUR-R03` Reconstitution des amortissements dérogatoires oubliée chez CARAMBEL, ou dérogatoires déduits de l'actif net apporté puis prélevés encore sur la prime (double prise en compte).
- `JUR-R05` Difficulté à s'adapter à l'apport partiel d'actif : actions attribuées à la famille LOUVRIOT au lieu de BOULÈVRE ; engagement de conservation de trois ans présenté comme une condition du régime de faveur d'une branche complète ; amortissements de BOULÈVRE repris chez CARAMBEL alors que les apports sont à la valeur réelle.
- `JUR-F07` Annexes mal exploitées : impôt différé calculé sur le terrain malgré la convention de l'annexe 2.6, ou sur le fonds commercial ; dérogatoires oubliés dans la valeur fiscale des actions ; variante jugée acceptable parce qu'elle procure de la trésorerie.
- `JUR-F04` Absence de contrôle d'équilibre des écritures F1 et F4.
- Erreurs propres à ce cas : plus-value d'apport non constatée chez BOULÈVRE, ou provision pour impôts constatée chez elle ; dérogatoires laissés dans les capitaux propres de BOULÈVRE après la sortie des machines ; emprunt de l'atelier laissé chez BOULÈVRE ; titres reçus inscrits pour 2 450 210 € (soulte comprise).

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 710-1, 710-2, 720-1, 740-1 | Champ du titre VII, apport partiel d'actif, inscription pour les valeurs du traité, rémunération sur les valeurs réelles | [V] p. 81-82 | F01 § 1 |
| C. com. L. 236-18, L. 236-27 | Apport soumis, d'un commun accord, au régime des scissions ; soulte limitée à 10 % de la valeur nominale des titres attribués | [V] `DSC-200/ccom.xml`, relu le 27/12/2026 | F01 § 4 |
| PCG art. 741-1 (et IR 3), 741-2, 742-1, 742-2, 743-1 | Contrôle distinct apprécié au niveau des personnes morales, à la date de réalisation ; sens ; valeur réelle ou comptable | [V] p. 82-84 ; recueil p. 390 | F01 § 2 |
| PCG art. 744-1 | Valeur réelle des éléments identifiés, impôts différés, fonds commercial, reprise en fonction de l'utilisation | [V] p. 85 | F01 § 3.1 et § 3.3 |
| PCG art. 214-8, 313-1 ; corrigé du sujet zéro | Amortissements dérogatoires en capitaux propres, reconstitués sur la prime et retenus dans la base d'impôt différé | [V] p. 24, 32 ; corrigé p. imprimées 216-217 | F01 § 3.3 et § 8 |
| Convention de l'énoncé (annexe 2.6) | Aucun impôt différé sur la plus-value d'un bien non amortissable dont la cession n'est pas envisagée ; présentation du résultat d'apport | Convention du corrigé du sujet zéro, posée en hypothèse | F01 § 3.3 et § 9 |
| PCG art. 1212-26, 513-5 ; comptes 778 et 78725 | Titres reçus à la valeur d'apport ; résultat d'apport en résultat exceptionnel (convention de l'énoncé) | [V] p. 160, p. 42-43 | F01 § 9 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| CGI art. 210-0 A (I, 4° ; III), 210 A-1, 210 A-3, 210 B-1, 210 B-2, 210 B-3, 210 C-1 | Définition fiscale, motif économique, report d'imposition, engagements de la bénéficiaire, plein droit pour une branche complète, valeur fiscale des titres reçus, agrément hors branche complète | [V] 210 B relu le 13/12/2026 | F02 § 1, § 2 et § 4 |
| BOI-IS-FUS-20-40 (remarque) | Suppression de l'engagement de conservation pour les apports non soumis à agrément depuis le 01/01/2018 | [V] jeu `bofip-vigueur` | F02 § 1 |
| BOI-IS-FUS-20-20 § 10 à 90 et § 130 | Branche complète d'activité ; soulte inférieure à la valeur d'une action | [V] jeu `bofip-vigueur` | F02 § 1 |
| BOI-IS-FUS-20-40-30 § 100 | Résultats de la branche non imposés immédiatement | [V] jeu `bofip-vigueur` | F02 § 1 |
| BOI-IS-FUS-30-20 § 10 | Reprise des dérogatoires déduite s'ils sont reconstitués chez la bénéficiaire (position citée pour les valeurs comptables, retenue par le traité) | [V] relu le 16/11/2026 | F02 § 1 et § 2 |
| BOI-IS-FUS-10-20-40-20 § 100 et 110 | Réintégration par parts égales sur 15 ans (constructions) et 5 ans (autres biens), seuil de 90 % | [V] jeu `bofip-vigueur` | F02 § 2 et § 4 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 SA au-delà des seuils : obligation, organe, six exercices ; pas de remplacement par l'assemblée | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Professionnels habilités à certifier l'état de durabilité ; cadre commun ; désignation ; signataire | `3.1.a` Cadres d'exercice professionnel | 2 |
| 3.3 Ancien directeur financier proposé comme membre de l'équipe, associé et signataire : délai de viduité | `3.1.c` Principes déontologiques | 2 |
| 3.4 Évaluation des anomalies relevées : récapitulation, communication, correction, déclarations | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Responsabilité civile envers l'entité ; assurance ; responsabilité de la direction | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif et assurance de l'audit légal ; audit interne ; utilisation de ses travaux | `3.2.a` Notion d'audit | 2 |
| 3.7 Honoraires : barème, travaux non prévus, conciliation ; diligences non limitées par le budget | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Achats et dettes fournisseurs : risques, assertions, risque inhérent et risque lié au contrôle | `3.2.c` Approche par les risques | 1,5 |
| 3.9 Procédures ; factures non parvenues et avoir saisi deux fois ; écritures ; caractère significatif | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Refus de certifier pour désaccord ; autres opinions ; cas d'une réserve | `3.2.e` Portée des opinions | 1,5 |
| 3.11 EFRAG, GRI, ISSB : perspectives et interopérabilité ; réponse au client et au fonds ; norme volontaire | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Périmètre : activités propres, chaîne de valeur, contrôle opérationnel ; atelier et sous-traitant | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objet de l'avis, assurance limitée, axes pour ABRIVÈLE, informations vérifiées spécifiquement | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures et recalcul de la part des toiles en fils recyclés ; rapprochement avec les achats | `3.4.b` Démarche | 3 |
| 3.15 Avis de conformité après correction ; réserve à défaut ; comparaison avec le refus de certifier | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 La désignation du commissaire aux comptes d'ABRIVÈLE (1,5 pt)

**Pourquoi un commissaire aux comptes (0,75 pt)**
- **Règle** : une société anonyme est tenue de désigner au moins un commissaire aux comptes lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils suivants : **5 000 000 €** de total du bilan, **10 000 000 €** de chiffre d'affaires hors taxes, **50** salariés en moyenne au cours de l'exercice [V L. 225-218 al. 2 ; D. 225-164-1 ; D. 221-5]. Le caractère familial de la société est sans effet : seule sa taille compte.
- **Application** : à la clôture de 2025 comme de 2026, ABRIVÈLE dépasse les **trois** seuils (total du bilan 25 900 000 € puis 26 800 000 € ; chiffre d'affaires 39 840 000 € puis 41 360 000 € ; 224 puis 230 salariés) : la désignation est obligatoire.
- L'obligation ne cesserait que si deux des trois seuils n'étaient pas dépassés pendant les **deux exercices précédant l'expiration du mandat** [V D. 221-5 al. 2, D. 225-164-1].

**Qui et pour combien de temps (0,25 pt)** : l'**assemblée générale ordinaire** du 26/06/2025 [V L. 821-40 I al. 2], pour **six exercices** (2025 à 2030) ; les fonctions expirent après l'assemblée qui statuera sur les comptes de 2030, en 2031 [V L. 821-44 al. 1]. La désignation étant imposée par les seuils, le mandat ne pouvait être limité à trois exercices [V L. 821-46]. Société de commissaires aux comptes à plusieurs associés : pas de suppléant [V L. 821-40 I al. 3].

**L'assemblée de juin pourrait-elle remplacer le cabinet ? (0,5 pt)**
- **Non** : le Code ne prévoit pas de révocation du commissaire aux comptes par l'assemblée. Il ne peut être **relevé de ses fonctions** avant l'expiration du mandat que **par décision de justice**, en cas de **faute ou d'empêchement**, à la demande notamment du conseil d'administration, de la direction ou d'actionnaires représentant au moins 5 % du capital [V L. 821-50 al. 1 ; F09 § 3.7]. Des travaux qui « ne conviennent pas » à la présidente, parce qu'ils relèvent des anomalies, ne sont ni une faute ni un empêchement [S].
- La **récusation** pour juste motif devait être demandée dans les trente jours de la désignation : le délai est expiré [V L. 821-49 ; R. 821-176 ; F09 § 21]. Au surplus, une divergence d'appréciation sur un traitement comptable ne peut constituer un motif fondé de récusation [V L. 821-49 al. 3] : c'est précisément le désaccord de la présidente.
- L'assemblée pourra choisir un autre cabinet à l'**expiration** du mandat, en 2031 ; s'il est proposé de ne pas le renouveler, le cabinet est entendu à sa demande [V L. 821-51]. Le cabinet, lui, ne peut démissionner que pour un motif légitime, jamais pour se soustraire à l'émission de son opinion [V code de déontologie art. 28].

**Réponses tolérées**
- Les seuils présentés sans le critère de la clôture de l'exercice, si l'application est juste : points complets.

**Erreurs fréquentes**
- Appliquer les seuils périmés, ou ceux d'une société contrôlée par la tête d'un petit groupe (`JUR-A01`).
- Admettre une révocation libre par l'assemblée, ou un mandat de trois exercices (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 225-218, D. 225-164-1, D. 221-5 | Seuils de désignation d'une SA ; fin de l'obligation | [V] (L. 225-218 relu le 27/12/2026) | F09 § 3.3, § 27 |
| C. com. L. 821-40 I, L. 821-44, L. 821-46, L. 821-49, L. 821-50, L. 821-51 ; code de déontologie art. 28 | Organe ; six exercices ; récusation ; relèvement ; non-renouvellement ; démission | [V] (L. 821-44 et L. 821-50 relus le 27/12/2026) ; travaux contestés ni faute ni empêchement : [S] | F09 § 3.4, § 3.5, § 3.7, § 32 |

### 3.2 Qui pouvait certifier l'état de durabilité, et qui signe (2 pts)

**Les professionnels habilités (0,75 pt)**
- La certification légale des informations en matière de durabilité est réservée à un **commissaire aux comptes inscrit sur la liste spéciale** des commissaires aux comptes habilités à certifier ces informations, ou à un **organisme tiers indépendant** (personne morale accréditée), dont les **auditeurs des informations en matière de durabilité**, personnes physiques, sont inscrits sur une liste de la H2A [V L. 232-6-3 III ; L. 821-13 II ; L. 822-1 ; L. 822-3 ; L. 822-4].
- L'inscription sur la liste spéciale suppose d'être commissaire aux comptes, d'avoir accompli un stage d'au moins huit mois en durabilité et réussi une épreuve sur la certification de ces informations [V L. 821-18 I].
- Le choix est laissé à l'entité : le commissaire aux comptes des comptes, un **autre** commissaire aux comptes inscrit sur la liste spéciale, ou un organisme tiers indépendant [V LD 2026, propos liminaires § 1 ; FAQ H2A p. 1-2]. ABRIVÈLE n'était donc pas tenue de choisir le cabinet CUSANCE.

**Un cadre commun (0,5 pt)**
- Mêmes **autorités** : la H2A tient les listes, adopte les normes et lignes directrices, organise les contrôles et prononce les sanctions [V L. 820-1 I ; L. 822-30].
- Mêmes **règles déontologiques** : l'organisme tiers indépendant et ses auditeurs appliquent le code de déontologie des commissaires aux comptes pour cette mission [V L. 822-7 ; code de déontologie art. 1er II].
- Mêmes **moyens d'action** et même **responsabilité** envers l'entité et les tiers [V L. 822-26, L. 822-27 ; L. 821-37, L. 822-14].

**La désignation d'ABRIVÈLE (0,5 pt)**
- ABRIVÈLE n'étant pas tenue de publier, la loi ne lui impose ni la certification ni un vérificateur ; elle peut néanmoins désigner volontairement un professionnel pour une mission conduite **dans les conditions de la certification légale** [V FAQ H2A p. 3 ; F12 § 11, point 3 b].
- Désignation par l'**assemblée générale ordinaire** [V L. 821-40 I ; L. 822-17] ; mandat de six exercices, ou de **trois** lorsque la désignation n'est pas imposée par la loi : d'où les exercices 2026 à 2028 [V L. 821-44, L. 821-46 ; L. 822-20].
- Si ABRIVÈLE avait choisi un autre professionnel, le commissaire aux comptes des comptes et le certificateur de l'état auraient été libérés du secret professionnel l'un envers l'autre [V L. 821-35 al. 3 ; L. 822-2].

**M. PÉCLARD (0,25 pt)** : **non**. Dans une société de commissaires aux comptes, le rapport sur les informations en matière de durabilité est signé par les commissaires aux comptes personnes physiques **associés, actionnaires ou dirigeants** de la société et **inscrits sur la liste spéciale** [V L. 821-26 ; F09 § 4.3]. M. PÉCLARD est salarié du cabinet et n'est inscrit que sur la liste des commissaires aux comptes : il ne remplit aucune des deux conditions. Il peut participer aux travaux comme collaborateur, sous la responsabilité de Mme GIROUDET, qui signe.

**Réponses tolérées**
- Pour M. PÉCLARD, une réponse qui ne retient que l'une des deux conditions (inscription sur la liste spéciale, ou qualité d'associé, actionnaire ou dirigeant) : 0,25 pt.
- Une réponse qui mentionne aussi qu'une vérification purement contractuelle pouvait être confiée à un prestataire non inscrit, à condition de préciser qu'elle ne serait pas conduite dans les conditions de la certification légale : points complets.

**Erreurs fréquentes**
- Réserver la certification au seul commissaire aux comptes des comptes (`JUR-A01`).
- Développer les formalités d'inscription ou l'organisation interne de la H2A (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 232-6-3 III, L. 821-13 II, L. 821-18 I, L. 822-1, L. 822-3, L. 822-4, L. 820-1, L. 822-7, L. 822-26, L. 822-27, L. 821-37, L. 822-14, L. 821-26 | Professionnels habilités ; cadre commun ; signature | [V] | F09 § 4.1-4.3, § 32 ; F13 § 1 |
| C. com. L. 821-40, L. 821-44, L. 821-46, L. 822-17, L. 822-20, L. 821-35 ; FAQ H2A ; LD 2026 | Désignation volontaire ; trois exercices ; levée du secret | [V] ; application à une entité volontaire : [S] | F12 § 11 ; F13 § 1 |

### 3.3 L'ancien directeur financier d'ABRIVÈLE (2 pts)

**Analyse (1,25 pt)**
- **Règle légale** : les personnes qui ont été **dirigeants ou salariés** d'une entité ne peuvent exercer des missions de commissaire aux comptes pour elle **moins de cinq années** après la cessation de leurs fonctions ; cette interdiction s'applique aussi aux **sociétés de commissaires aux comptes dont elles sont associées**, actionnaires ou dirigeantes [V L. 821-33 al. 1 et 3].
- **Signature** : M. FOURCHEROT a quitté ses fonctions de directeur administratif et financier le **30/06/2023** : le délai court jusqu'au **30/06/2028**. Signer en mars 2028 le rapport sur les comptes de 2027 serait exercer la mission pendant le délai : **impossible**.
- **Association** : devenu associé du cabinet le 01/07/2027, il étendrait l'interdiction au cabinet lui-même : CUSANCE ne pourrait plus exercer ses missions auprès d'ABRIVÈLE (certification des comptes et de l'état de durabilité) jusqu'au 30/06/2028. La proposition met en cause le mandat du cabinet, et non la seule signature.
- **Participation à l'équipe dès maintenant** : même salarié et non signataire, son intervention ferait naître des risques que le tiers objectif, raisonnable et informé percevrait [V code de déontologie art. 5 I-II ; A. 821-55 § 03, § 11] :
  - **autorévision** : l'audit des achats de 2026 porte sur les procédures d'achat et de réception qu'il a conçues en 2021 et qui sont encore appliquées, précisément celles dont les faiblesses expliquent les anomalies (question 3.9) ;
  - **familiarité** (terme doctrinal) avec la présidente et avec les équipes de la direction financière et du magasin, qu'il a dirigées jusqu'en 2023 [S, F10 § 28] ;
  - la question de savoir si un inscrit qui participe à l'équipe « exerce » la mission au sens de la loi peut se poser ; elle n'a pas à être tranchée, les risques suffisant à l'écarter [S].
- L'argument « il connaît nos achats mieux que personne » est précisément la source du risque.

**Mesures (0,75 pt)**
- **Refus de l'affecter** à l'équipe ABRIVÈLE pour 2026 et 2027 ; aucun accès au dossier ; Mme GIROUDET reste signataire des deux rapports [V code de déontologie art. 5 III ; A. 821-55 § 23-30].
- **Report de son association** après le 30/06/2028 ; à défaut, si le cabinet maintenait l'association au 01/07/2027, il devrait mettre fin à ses missions auprès d'ABRIVÈLE, l'événement compromettant le respect des règles d'indépendance étant un motif légitime de démission [V L. 821-33 al. 3 ; code de déontologie art. 28].
- **Après le 30/06/2028** : nouvelle analyse des risques avant toute affectation à la mission (autorévision et familiarité appréciées à cette date).
- **Documentation** de la situation et des mesures ; information de la présidente, qui avait approuvé la proposition ; avis de la H2A en cas de doute sérieux [V A. 821-55 § 41-43 ; code de déontologie art. 19 II].

**Réponses tolérées**
- Une réponse qui n'examine que la signature et l'équipe, mais conclut à l'impossibilité de signer avant le 30/06/2028 et à l'éviction de l'équipe : 1,25 pt sur 2.

**Erreurs fréquentes**
- Appliquer le délai de trois ans qui vise le commissaire aux comptes devenu dirigeant de l'entité, c'est-à-dire la situation inverse (`JUR-A01`).
- Confondre l'indépendance du commissaire aux comptes et celle de l'expert-comptable, qui conseille l'entité (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-33 al. 1 et 3 | Délai de cinq ans ; extension à la société de commissaires aux comptes dont la personne est associée | [V] (relu le 27/12/2026) ; application à l'associé proposé : [S] | F10 § 4.1, § 15, § 41 |
| Code de déontologie art. 5, 19, 28 ; A. 821-55 § 03, § 11, § 23-30, § 41-43 | Risques ; sauvegardes ; démission pour motif légitime ; documentation | [V] ; qualification des risques : [S] | F10 § 12, § 28 ; F09 § 3.7 |

### 3.4 Les anomalies se communiquent au fil de l'audit (2 pts)

**La norme pertinente (0,25 pt)** : la NEP relative à l'**évaluation des anomalies relevées au cours de l'audit**.

**Ce qu'elle impose (1 pt)**
- **Récapitulation** de toutes les anomalies relevées, autres que celles qui sont manifestement insignifiantes, y compris celles des exercices antérieurs dont les effets perdurent [V NEP anomalies § 8] ; ici, au-delà de **4 500 €**.
- **Révision de l'approche** si la nature des anomalies laisse craindre l'existence d'autres anomalies, ou si leur cumul approche le seuil de signification [V § 9].
- **Communication en temps utile** à la direction, au niveau approprié, et **demande de correction** ; si la direction refuse, le commissaire aux comptes prend connaissance de ses motifs et en tient compte pour évaluer si les comptes comportent des anomalies significatives [V § 11-12].
- **Évaluation** des anomalies non corrigées, individuellement et en cumulé, selon leur montant, leur nature et les circonstances [V § 13-14].
- **Communication aux organes** (ici le conseil d'administration) des anomalies non corrigées et de leur incidence sur l'opinion, avec une demande de correction [V § 15-16 ; L. 821-63 I].
- **Déclaration écrite** du représentant légal, à laquelle est joint l'état des anomalies non corrigées [V § 17 ; NEP déclarations] ; **documentation** [V § 18].

**Application (0,75 pt)**
- La demande de la présidente n'est pas conforme à la norme : présenter « la liste complète » le **25 mars**, après l'arrêté des comptes du **16/03/2027**, ôterait à ABRIVÈLE la possibilité de corriger ses comptes avant leur arrêté. Le cabinet communique chaque anomalie dès qu'elle est établie : il l'a fait le **16/02/2027**.
- Les deux anomalies (260 000 € et 40 000 €, question 3.9) dépassent le seuil des anomalies manifestement insignifiantes : elles sont récapitulées. Leur nature (aucune liste des réceptions non facturées, avoirs non rapprochés) laissait craindre d'autres omissions : le cabinet a **étendu** ses travaux à toutes les réceptions de novembre et décembre, sans autre anomalie.
- La présidente refuse de corriger (09/03/2027) : le cabinet consigne ses motifs (« factures arrivées en 2027 »), qui ne changent pas la règle de rattachement, communique au **conseil d'administration**, avant le 16/03/2027, les anomalies non corrigées et leur incidence sur l'opinion (question 3.10), et demande une **déclaration écrite** à laquelle est joint l'état des deux anomalies (300 000 €).

**Réponses tolérées**
- Les obligations présentées sans le nom de la norme, si leur régime est exact : 1,5 pt sur 2.

**Erreurs fréquentes**
- Admettre que le commissaire aux comptes réserve ses remarques au rapport final (`JUR-A01`).
- Réciter la norme sans l'appliquer au calendrier d'ABRIVÈLE (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP anomalies (A. 821-71) § 8-18 ; NEP déclarations ; C. com. L. 821-63 I | Récapitulation ; communication ; correction ; organes ; déclaration écrite | [V] ; application : [S] | F11 § 5, § 14.1, § 27 |

### 3.5 Le cabinet « paiera »-t-il la facture oubliée ? (1,5 pt)

**Conditions de la responsabilité civile (0,75 pt)**
- Les commissaires aux comptes sont responsables, envers l'entité et envers les tiers, des **conséquences dommageables des fautes et négligences** commises dans l'exercice de leur profession [V L. 821-37 al. 1].
- Trois conditions, à prouver par le demandeur : une **faute** (manquement aux normes et diligences de la profession : la mission, conduite avec une assurance raisonnable, est une obligation de moyens), un **préjudice**, un **lien de causalité** entre les deux [S, F09 § 7.1].
- **Application** : la facture d'un fournisseur qui a livré est une **dette d'ABRIVÈLE**, qu'elle doit payer quoi qu'il arrive ; son omission dans les comptes ne crée pas la dette et ne cause pas de préjudice que le cabinet aurait à réparer. Au surplus, le cabinet a mis en œuvre les procédures prévues par les normes et a **relevé** l'omission (question 3.9) : aucune faute.

**L'assurance (0,25 pt)** : tout commissaire aux comptes inscrit, et la société de commissaires aux comptes, doivent être couverts par une assurance qui garantit la **responsabilité de L. 821-37** [V R. 821-85 ; R. 821-109]. Elle répare les conséquences des fautes du cabinet ; elle ne prend pas en charge les dettes de l'entité.

**La responsabilité de la direction (0,5 pt)** : ABRIVÈLE établit ses comptes ; le conseil d'administration les **arrête** ; la direction organise les procédures de l'entité, notamment le recensement des réceptions non facturées, que l'auditrice interne a recommandé [V NEP principes § 02, § 08-09 ; F11 § 1.1]. Le commissaire aux comptes ne s'immisce pas dans la gestion, et sa certification ne garantit ni la viabilité ni la qualité de la gestion [V L. 821-54 I ; L. 821-55]. La certification n'est pas une garantie de l'exactitude de chaque dette : c'est l'opinion d'un professionnel sur les comptes pris dans leur ensemble.

**Réponses tolérées**
- Une réponse qui n'évoque pas l'assurance mais qui analyse correctement faute, préjudice et lien de causalité : 1,25 pt sur 1,5.

**Erreurs fréquentes**
- Présenter la certification comme une garantie, ou l'assurance du cabinet comme une assurance de l'entité (`JUR-A01`).
- Développer la responsabilité pénale ou les sanctions professionnelles, que la question n'appelle pas (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, R. 821-85, R. 821-109, L. 821-54 I, L. 821-55 | Responsabilité civile ; assurance ; non-immixtion ; limites | [V] ; conditions de mise en cause et application : [S] | F09 § 6, § 7.1, § 13, § 38, § 41 |
| NEP principes § 02, § 08-09 | Assurance raisonnable ; rôle de la direction | [V] | F11 § 1.1 |

### 3.6 Audit légal et audit interne (2 pts)

**L'audit légal (0,75 pt)**
- Le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine ; il exprime une **opinion** au terme d'un audit [V L. 821-53 al. 1 ; NEP principes § 01].
- **Assurance raisonnable** : élevée, mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives [V NEP principes § 08-09].
- Mission **légale** et **indépendante** de l'entité, exercée dans l'intérêt des utilisateurs des comptes (actionnaires, banques, fournisseurs, futur investisseur) ; obligatoire pour ABRIVÈLE au-delà des seuils (question 3.1).

**L'audit interne (0,5 pt)** : une **fonction de l'entité**, rattachée ici à la présidente-directrice générale, dont la direction fixe les objectifs et le programme ; il évalue les procédures de l'entité et formule des recommandations à la direction ; il n'exprime pas d'opinion sur les comptes à l'intention des tiers et n'est pas indépendant de l'entité [S, F11 § 1.2]. Les deux sont **complémentaires** : l'audit interne ne peut ni remplacer la certification, imposée par la loi, ni dispenser le cabinet de ses propres travaux.

**Utiliser les travaux de Mme MAILLOTTE (0,5 pt)** : le commissaire aux comptes prend connaissance de l'audit interne et **peut** utiliser ses travaux comme éléments collectés au titre des assertions qu'il vérifie [V NEP audit interne § 1]. Il apprécie d'abord la **place** de l'audit interne et son **objectivité**, la nature et l'étendue de ses travaux [V § 3], puis les qualifications des auditeurs, l'organisation, la documentation et la **prise en compte des recommandations** par la direction [V § 4] ; pour les travaux qu'il retient, il apprécie s'ils répondent à ses besoins, s'ils ont été revus et documentés, et si une **solution** a été apportée aux problèmes relevés ; il en tire les conséquences sur ses propres travaux [V § 5-7]. Il reste seul responsable de son opinion [S].

**Application (0,25 pt)**
- Points favorables : auditrice qualifiée, travaux documentés.
- Limites : rattachée à la présidente, objectivité à apprécier ; recommandations **non mises en œuvre** au 31/12/2026, aucune solution n'ayant été apportée aux faiblesses relevées.
- Son rapport est utile pour **identifier** les risques (absence de liste des réceptions non facturées, avoirs non rapprochés : question 3.8) ; il ne peut tenir lieu des tests de séparation des exercices à la clôture, que le cabinet réalise lui-même (question 3.9). La proposition de M. VUILLEMEY est donc doublement infondée.

**Réponses tolérées**
- Une distinction présentée en tableau (objectif, rattachement, destinataires, caractère obligatoire), si elle est appliquée au cas : points complets.

**Erreurs fréquentes**
- Présenter l'audit interne comme une alternative au commissaire aux comptes (`JUR-A01`).
- Réciter l'objectif de l'audit sans répondre à l'administrateur (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53 ; NEP principes § 01, § 08-09 | Objectif ; assurance raisonnable | [V] | F11 § 1.1 |
| NEP audit interne (A. 821-89) § 1, § 3-7 | Prise de connaissance ; conditions d'utilisation ; conséquences | [V] ; définition de l'audit interne et responsabilité de l'opinion : [S] | F11 § 1.2, § 19.1 |

### 3.7 Les honoraires des 64 heures supplémentaires (1,5 pt)

**Les règles (0,75 pt)**
- Les honoraires sont supportés par l'entité et fixés selon les modalités d'un décret [V L. 821-66 I].
- **Barème** en heures, selon le total du bilan augmenté des produits d'exploitation et des produits financiers hors taxes [V D. 821-188] : 26 800 000 + 41 920 000 + 40 000 = **68 760 000 €**, tranche de **300 à 700 heures**. ABRIVÈLE n'entre dans aucune exclusion du barème (montant inférieur à 122 000 000 €, titres non admis sur un marché réglementé) [V R. 821-194]. Vacation horaire fixée d'un commun accord avant la mission [V R. 821-192].
- La rémunération est en rapport avec l'importance des diligences ; le commissaire aux comptes ne peut accepter un niveau d'honoraires qui risque de compromettre la qualité de ses travaux ; le mode de calcul des honoraires des travaux **non prévus** mais nécessaires est convenu à l'acceptation de la mission ou, à défaut, au moment où ils apparaissent nécessaires [V code de déontologie art. 12] ; aucune rémunération conditionnelle [V art. 13].
- Désaccord sur le montant : **conciliation** par le président de la compagnie régionale, saisi par écrit [V R. 821-196].
- Les honoraires de la certification de l'état de durabilité, hors barème, sont fixés d'un commun accord selon l'importance effective du travail [V R. 821-194 dernier al.].

**Application (0,5 pt)** : la lettre de mission a convenu du mode de calcul des travaux non prévus (taux horaire de 135 €, après information préalable), et Mme GIROUDET a informé la présidente le 10/02/2027 : **64 × 135 = 8 640 €** hors taxes sont dus. Avec 520 + 64 = **584 heures**, la mission reste dans la tranche du barème : aucune dérogation n'est à demander. Si la présidente maintient son refus, le cabinet saisit par écrit le président de la compagnie régionale.

**« Arrêtez vos recherches » (0,25 pt)** : le budget n'est pas une limite aux diligences. Le commissaire aux comptes opère les vérifications et contrôles **qu'il juge opportuns** [V L. 821-60 al. 1] et met en œuvre les procédures nécessaires pour obtenir l'assurance raisonnable ; il ne peut accepter que les honoraires compromettent la qualité de ses travaux [V code de déontologie art. 12 al. 2]. Il poursuit ses travaux ; une limitation imposée par l'entité serait traitée dans son opinion.

**Réponses tolérées**
- Une réponse qui ne calcule pas la base du barème mais en expose correctement le principe et l'application : 1,25 pt sur 1,5.

**Erreurs fréquentes**
- Admettre que l'entité peut limiter les travaux en refusant de payer, ou que le commissaire aux comptes peut subordonner ses honoraires au résultat (`JUR-A01`).
- Développer la procédure de dérogation au barème, inutile ici (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-66 I, D. 821-188, D. 821-190, R. 821-192, R. 821-194, R. 821-196, L. 821-60 | Charge ; barème ; vacation ; exclusions ; conciliation ; vérifications | [V] (relus le 27/12/2026) | F11 § 2, § 28 ; F09 § 3.2 |
| Code de déontologie art. 12, 13 | Honoraires en rapport avec les diligences ; travaux non prévus ; pas d'honoraires conditionnels | [V] (art. 12 relu le 27/12/2026) | F10 § 4.1, § 12, § 41 |

### 3.8 Achats et dettes fournisseurs : risques et assertions (1,5 pt)

**Risques et assertions (1 pt ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Réceptions de fin d'année non facturées, entrées en stock mais absentes des achats et des dettes | Forte activité en décembre ; aucune liste des réceptions non facturées ; factures saisies à leur arrivée | Exhaustivité et séparation des exercices (achats) ; exhaustivité des dettes |
| Avoir saisi deux fois, ou avoir non obtenu enregistré | Avoirs reçus par courriel puis par courrier, non rapprochés | Réalité des remises obtenues ; exhaustivité des dettes |
| Facture saisie deux fois ou sans réception | Saisie manuelle par une comptable récemment recrutée | Réalité des achats ; existence des dettes |
| Achats évalués au prix de la commande, différent de la facture | Entrées en stock valorisées au prix de la commande | Mesure ; évaluation |

**Risque inhérent et risque lié au contrôle (0,5 pt)**
- **Risque inhérent élevé** sur la séparation des exercices : volumes de réceptions importants à la clôture (préparation de la saison des terrasses), une quarantaine de fournisseurs, remises de fin d'année, départ de la comptable expérimentée, résultat proche de l'équilibre (210 000 € pour 41 360 000 € de chiffre d'affaires) qui rend toute erreur sensible [V NEP principes § 10-13 ; F11 § 4.1].
- **Risque lié au contrôle élevé** : aucune liste des réceptions non facturées, avoirs non rapprochés ; l'auditrice interne l'a relevé et ses recommandations ne sont pas appliquées en 2026. Le cabinet ne s'appuie pas sur ces procédures : il maintient le risque de non-détection faible par des **procédures de substance** (question 3.9).

**Réponses tolérées**
- D'autres risques tirés des annexes (fournisseurs débiteurs, classement des pieds lestés), correctement reliés à des assertions.

**Erreurs fréquentes**
- Relier les réceptions non facturées à la réalité plutôt qu'à l'exhaustivité et à la séparation des exercices (`JUR-A01`).
- Énumérer des assertions sans lien avec le cas (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP éléments probants § 9 | Composantes du risque ; assertions | [V] ; application : [S] | F11 § 4.1, § 4.3 |

### 3.9 Procédures, anomalies et écritures (2,5 pts)

**Procédures (0,75 pt : 0,25 pt par procédure reliée à son assertion, dans la limite de 0,75 pt)**
- **Rapprochement des bons de réception** de la fin d'exercice (et des premiers bons de janvier) avec les factures — *séparation des exercices, exhaustivité des achats et des dettes*.
- **Revue des paiements postérieurs** à la clôture (janvier-février 2027) et des factures reçues en 2027 — *exhaustivité des dettes*.
- **Demandes de confirmation** des soldes, en incluant des **fournisseurs à solde nul** ou faible, que la seule sélection des gros soldes ignorerait — *exhaustivité des dettes* [V NEP confirmations ; S pour le choix des soldes nuls].
- **Rapprochement des avoirs** saisis avec les originaux et les relevés des fournisseurs — *réalité des remises obtenues*.
- **Relevé des derniers numéros de bons de réception** lors de l'inventaire du 31/12 et rapprochement avec le stock — *séparation des exercices*.
- **Procédure analytique** (achats consommés par rapport à la production, délai de paiement des fournisseurs) — *exhaustivité*.

**Exploitation des travaux et chiffrage (0,75 pt)**
- **Bons de réception** : cinq bons de décembre, pour **260 000 €**, ne correspondent à aucune facture de 2026 ; les marchandises sont reçues et comprises dans le stock inventorié : la charge et la dette de 2026 manquent. Ce sont des **factures non parvenues** : les achats sont rattachés à l'exercice de la **réception**, quelle que soit la date d'arrivée de la facture. L'argument de la présidente (« factures arrivées en 2027 ») est inopérant.
- **Paiements de 2027** : 260 000 € règlent ces cinq bons ; aucun autre paiement ne se rapporte à une réception de 2026 : pas d'autre omission.
- **Confirmations** :
  - FRN-03 : 532 000 − 412 000 = **120 000 €** = bons R-2612-031 et R-2612-044 (72 000 + 48 000), factures datées du 30/12/2026 ;
  - FRN-09 : soldes concordants, alors que le bon R-2612-058 (60 000 €) n'est pas facturé : le fournisseur ayant facturé en 2027, son solde ne le comprend pas. **Limite** de la confirmation, que seul le rapprochement des réceptions révèle ;
  - FRN-14 (solde nul) : 120 000 € = 80 000 € de réceptions non facturées (56 000 + 24 000, facture datée du 31/12/2026, donc comprise dans le solde du fournisseur) + **40 000 €** de l'avoir AV-1187 saisi une seconde fois ;
  - FRN-21 et les autres fournisseurs : concordants.
- **Total des anomalies** : 260 000 + 40 000 = **300 000 €**, qui surévaluent le résultat.

**Écritures de correction (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 601 | Achats stockés - Matières premières et fournitures | 260 000 | |
| | 408 | Fournisseurs - Factures non parvenues | | 260 000 |

Libellé : toiles et armatures reçues en décembre 2026, factures parvenues en janvier 2027 (écriture X1, équilibrée à 260 000 €). Le stock, déjà compris dans l'inventaire, n'est pas modifié.

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 609 | Rabais, remises et ristournes obtenus sur achats | 40 000 | |
| | 401 | Fournisseurs | | 40 000 |

Libellé : annulation de la seconde saisie de l'avoir AV-1187 du fournisseur FRN-14 (écriture X2, équilibrée à 40 000 €).

**Caractère significatif et incidence (0,5 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Factures non parvenues / seuil | 260 000 / 90 000 | 2,89 |
| Avoir saisi deux fois / seuil | 40 000 / 90 000 | 0,44 |
| Cumul / seuil | 300 000 / 90 000 | 3,33 |
| Résultat corrigé | 210 000 − 300 000 | − 90 000 |
| Dettes fournisseurs corrigées | 3 960 000 + 300 000 | 4 260 000 |
| Capitaux propres corrigés | 6 850 000 − 300 000 | 6 550 000 |

Les anomalies sont **significatives**, individuellement pour les factures non parvenues et **en cumulé** [V NEP anomalies § 14] : l'avoir, inférieur au seuil à lui seul, dépasse le seuil des anomalies manifestement insignifiantes et s'ajoute au cumul. Le résultat **change de signe** : un bénéfice de 210 000 € pour une perte de 90 000 €. Ce sont des erreurs de rattachement et de saisie, non une fraude.

**Réponses tolérées**
- Une écriture qui enregistre aussi la TVA sur les factures non parvenues (compte 44586), malgré l'hypothèse de l'énoncé, si elle est équilibrée : points complets.

**Erreurs fréquentes**
- Corriger aussi le stock, qui comprend déjà les marchandises reçues (`JUR-A06`).
- Corriger l'avoir par le compte 4098 « Rabais, remises, ristournes à obtenir », alors que l'avoir a déjà été obtenu et que seule sa seconde saisie est à annuler (`JUR-A01`).
- Conclure que les confirmations concordantes établissent l'exhaustivité des dettes (`JUR-A01`).
- Écriture sans libellé ou non équilibrée (`JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 9-10 ; NEP confirmations § 4-5, § 9 ; NEP anomalies § 14 | Techniques ; confirmations ouvertes ; évaluation en cumulé | [V] ; application : [S] | F11 § 4.3, § 6.2, § 6.3, § 14.1 |
| Liste des comptes du PCG 2026 | Comptes 601, 408, 609, 401 | [V] | F11 |

### 3.10 L'opinion sur les comptes de 2026 (1,5 pt)

**Opinion (0,75 pt)** : anomalies significatives **non corrigées** (le conseil a arrêté les comptes en l'état le 16/03/2027) : **désaccord**. Leurs incidences ne peuvent pas être considérées comme clairement circonscrites, et une réserve ne suffirait pas à l'utilisateur pour fonder son jugement en connaissance de cause :
- elles touchent **plusieurs postes** : achats consommés, remises obtenues, dettes fournisseurs, résultat, capitaux propres ;
- elles **changent le sens du résultat** : un bénéfice de 210 000 € est publié pour une perte de 90 000 € ;
- l'assemblée est appelée à distribuer 150 000 € « prélevés sur le bénéfice de l'exercice », bénéfice qui n'existe pas ;
- elles résultent d'une **absence de procédure** de recensement à la clôture, non d'une erreur isolée.

**Refus de certifier pour désaccord** : les comptes pris dans leur ensemble ne sont pas réguliers et sincères et ne donnent pas une image fidèle [V NEP rapport § 12-13 ; S, appréciation du caractère diffus].

**Pourquoi pas les autres (0,25 pt)** : ni **certification sans réserve** (anomalies significatives) ; ni **impossibilité de certifier** (aucune limitation : le cabinet a obtenu tous les éléments, et aucune incertitude multiple) ; ni **réserve**, pour les raisons ci-dessus [V NEP rapport § 08-14].

**Ce que le rapport expose (0,25 pt)** : partie « Opinion » qui formule le refus ; partie « Fondement de l'opinion » qui décrit et chiffre les motifs (factures non parvenues de 260 000 €, avoir de 40 000 € compté deux fois, perte de 90 000 € au lieu d'un bénéfice de 210 000 €) ; motifs communiqués **au préalable** au conseil d'administration [V NEP rapport § 06, § 18 ; L. 821-63 I].

**Cas d'une réserve (0,25 pt)** : si seul l'avoir saisi deux fois était resté non corrigé, l'anomalie, inférieure au seuil à elle seule, n'aurait pas justifié une opinion modifiée ; si une anomalie significative mais sans effet sur le sens du résultat était restée non corrigée (par exemple 150 000 € de factures non parvenues, le résultat restant un bénéfice de 60 000 €), ses incidences, chiffrées et limitées aux achats et aux dettes, auraient été **clairement circonscrites** : **certification avec réserve pour désaccord** [V NEP rapport § 09-10].

**Réponses tolérées**
- Une certification avec réserve pour désaccord, si le candidat discute le caractère circonscrit et chiffre la réserve : 0,25 pt sur 0,75 pour l'opinion.

**Erreurs fréquentes**
- Retenir une impossibilité de certifier, qui suppose une limitation (`JUR-A02`).
- Formuler une observation sur des anomalies non corrigées (`JUR-A02`).
- Retenir une opinion sans en exposer les motifs (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 08-14, § 18 ; C. com. R. 821-180, L. 821-63 I | Opinions ; motifs ; communication préalable | [V] ; appréciation du caractère diffus : [S] | F11 § 8.1-8.3 |

---

### Partie B – Durabilité (12 points)

### 3.11 ESRS, GRI, ISSB : faut-il trois rapports ? (2,5 pts)

**Les normalisateurs et leur perspective (1 pt)**

| Organisme | Normes | Perspective de matérialité |
|---|---|---|
| **EFRAG** (conseiller technique de la Commission européenne) | Prépare les projets d'**ESRS**, adoptés par la Commission par actes délégués, et a préparé la norme volontaire pour les PME | **Double matérialité** : impacts de l'entreprise sur les personnes et l'environnement, et risques et opportunités financiers |
| **ISSB** (organe de normalisation de la Fondation IFRS) | Normes générales et climat (IFRS S1, IFRS S2), appliquées lorsqu'une juridiction les adopte | **Financière** : informations utiles aux investisseurs (flux de trésorerie, accès au financement, coût du capital) |
| **GRI** (Global Reporting Initiative) | Normes universelles, sectorielles et thématiques | **Impact** sur l'économie, l'environnement et les personnes |

[V règl. 2026/1563 consid. 3 ; S, F12 § 1, § 41]. Formule de synthèse : GRI = impact ; ISSB = financier ; ESRS = double matérialité, qui englobe les deux angles [S, F12 § 1].

**L'interopérabilité (0,75 pt)**
- **ESRS et GRI** : déclaration commune de l'EFRAG et de la GRI (fin août et début septembre 2023) : définitions et informations sur les impacts entièrement ou étroitement alignées ; une entité qui publie selon les ESRS est considérée comme publiant « with reference to » les normes GRI ; un index d'interopérabilité facilite les correspondances [V page GRI du 05/09/2023 ; S pour l'index ; F12 § 27].
- **ESRS et ISSB** : guide d'interopérabilité de la Fondation IFRS et de l'EFRAG du 02/05/2024 : matérialité financière alignée, forte convergence sur le climat ; une entité qui applique les ESRS peut aussi respecter les normes de l'ISSB sur le climat avec un nombre très limité de points à examiner [V page ifrs.org du 02/05/2024 ; F12 § 33].
- L'état de durabilité peut comprendre des **informations supplémentaires** issues d'autres référentiels ou demandées par un utilisateur, clairement identifiées, signalées comme ne résultant pas de l'évaluation de la matérialité et n'obscurcissant pas les informations matérielles [V ESRS 1 (2026) § 107-109].

**Réponse à la présidente (0,5 pt)** : **un seul** état, établi selon les ESRS.
- Au **groupe hôtelier** : ABRIVÈLE répond à partir de son état, avec un index de correspondance qui renvoie aux informations de la GRI (publication « with reference to ») ; elle ne peut se déclarer conforme (« in accordance with ») aux normes GRI que si elle en respecte toutes les exigences [S, F12 § 27].
- Au **fonds d'investissement** : l'état fournit les informations sur les risques et opportunités financiers ; les éléments propres aux normes de l'ISSB qu'il demanderait peuvent être ajoutés comme informations supplémentaires identifiées ; aucune conformité à ces normes ne peut être déclarée sans en respecter toutes les exigences [S, F12 § 33].

**La norme volontaire pour les PME (0,25 pt)** : adoptée par la Commission (règlement délégué (UE) 2026/1560), elle permet aux entreprises **non soumises** de 1 000 salariés au plus de publier volontairement, selon un **module de base** et un **module complet**, des informations proportionnées, sans analyse de double matérialité comparable à celle des ESRS [V règl. 2026/1560 art. 2 pour le champ et les modules ; S pour l'absence d'analyse de double matérialité, F12 § 4, § 29]. ABRIVÈLE (230 salariés) pouvait l'utiliser : publication plus simple ; mais le conseil a retenu les ESRS pour une information comparable à celle des grandes chaînes hôtelières, ce qui l'engage à en appliquer toutes les exigences.

**Réponses tolérées**
- Le sigle « VSME » pour la norme volontaire : points complets.

**Erreurs fréquentes**
- Présenter les trois référentiels comme concurrents et exiger trois rapports (`JUR-A05`).
- Calculer l'assujettissement d'ABRIVÈLE à la publication obligatoire, que l'énoncé écarte (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. 2026/1563 consid. 2-3 ; ESRS 1 (2026) § 107-109 ; déclaration EFRAG-GRI ; guide d'interopérabilité du 02/05/2024 | Normalisateurs ; interopérabilité ; informations supplémentaires | [V] ; perspectives de la GRI et de l'ISSB, GRI 1 : [S] | F12 § 1, § 27, § 33, § 41, § 48 |
| Règl. délégué 2026/1560 art. 2 | Norme volontaire | [V] | F12 § 4, § 29 |

### 3.12 Le périmètre de l'état de durabilité (2,5 pts)

**Les règles (1 pt)**
- **Entreprise déclarante** : l'état porte sur le même périmètre que les états financiers ; ABRIVÈLE, sans filiale, l'établit sur une **base individuelle**, ce que sa base de préparation indique, avec les différences éventuelles de périmètre avec les états financiers et ce qui est couvert dans la chaîne de valeur [V ESRS 1 (2026) § 60-61 ; ESRS 2 (2026) BP-1 § 4-6 ; F12 § 7, § 14].
- **Activités propres** : les activités de l'entreprise elle-même ; pour un actif loué, le preneur déclare dans ses activités propres les impacts de son utilisation [V ESRS 1 (2026) § 71, § 73].
- **Chaîne de valeur** amont et aval : l'état s'étend au-delà des activités propres dans la mesure nécessaire à la compréhension des impacts, risques et opportunités **matériels** liés par des relations d'affaires directes ou indirectes, au moyen de données collectées ou d'estimations [V ESRS 1 (2026) § 62-65]. Le **travailleur de la chaîne de valeur** est une personne qui exécute un travail dans la chaîne de valeur, quelle que soit sa relation contractuelle avec l'entreprise [V ESRS 1 (2026), glossaire].
- **Contrôle opérationnel** : possibilité de diriger les activités opérationnelles et les relations d'une entité, d'un site, d'une activité ou d'un actif ; il sert à rattacher aux activités propres ou à la chaîne de valeur des sites ou entités qui ne sont pas des filiales [V ESRS 2023, glossaire ; S, F12 § 7].

**L'atelier de Seloncourt (0,75 pt)**
- ABRIVÈLE y exploite elle-même l'atelier : salariés, machines, programmes, achats, contrats d'électricité et d'eau. Elle en a le **contrôle opérationnel** : ses impacts (énergie, eau, déchets, flux de matières) et son personnel relèvent de ses **activités propres** [S, F12 § 27 par analogie avec ESRS 1 (2026) § 71].
- La propriété du bâtiment par la commune, mis à disposition sans loyer et sans bail, est sans effet : un preneur déclarerait déjà les impacts de l'actif loué qu'il utilise ; a fortiori l'occupant qui exploite le site avec ses moyens.
- Exclure 46 des 230 salariés et un site de production rend l'état **incomplet** et non neutre ; le périmètre du personnel serait aussi incohérent avec celui des comptes (charges de personnel des 230 salariés).

**Le sous-traitant marocain (0,75 pt)**
- Atelier indépendant, sans lien de capital, travaillant pour d'autres clients, dont ABRIVÈLE ne dirige ni le personnel ni l'organisation : pas de contrôle opérationnel ; c'est une **relation d'affaires** de la **chaîne de valeur amont** [V ESRS 1 (2026) § 62-65].
- Ses 52 couturières sont des **travailleurs de la chaîne de valeur**, non du personnel d'ABRIVÈLE : les compter dans le personnel surestime l'effectif et mêle deux catégories.
- L'analyse de double matérialité a retenu les conditions de travail chez ce sous-traitant comme matérielles : ABRIVÈLE doit publier des informations à leur sujet dans la partie consacrée aux travailleurs de la chaîne de valeur, à partir des audits sociaux annuels ou d'estimations, et indiquer dans la base de préparation ce qui est couvert dans la chaîne de valeur.
- Conclusion : la base de préparation inverse la règle (site exploité exclu, sous-traitant intégré) ; elle doit être corrigée, ainsi que les informations concernées. ABRIVÈLE n'a pas à concevoir de nouvel indicateur, mais à appliquer le périmètre du référentiel.

**Réponses tolérées**
- Une analyse de l'atelier fondée sur les seules activités propres, sans le terme « contrôle opérationnel », si elle relève que la propriété du bâtiment est sans effet : points complets.

**Erreurs fréquentes**
- Faire dépendre le périmètre de la propriété des bâtiments (`JUR-A01`).
- Intégrer le sous-traitant aux activités propres au motif qu'il travaille sur les toiles d'ABRIVÈLE (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 60-65, § 71, § 73, glossaire ; ESRS 2 (2026) BP-1 § 4-6 ; glossaire ESRS 2023 | Entreprise déclarante ; activités propres ; chaîne de valeur ; actif loué ; travailleur de la chaîne de valeur ; contrôle opérationnel | [V] ; installation exploitée sans être détenue ni louée et application : [S] | F12 § 7, § 14, § 27, § 33, § 48 |

### 3.13 Ce que vérifie le cabinet sur l'état de durabilité (2 pts)

**Objet et assurance (0,75 pt)**
- La mission est conduite dans les conditions de la certification légale, appliquées à une publication volontaire : le cabinet émet un **avis** sur la conformité de l'état aux ESRS, dans un **rapport de certification** destiné à l'assemblée, organe appelé à statuer sur les comptes [V L. 821-54 II ; LD 2026 § 17 ; S pour l'application à une entité volontaire, F12 § 11].
- **Assurance limitée** : vérifications moindres en nature, en étendue et en durée que pour l'audit des comptes ; conclusion de forme **négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… »), alors que l'opinion sur les comptes, fondée sur une **assurance raisonnable**, est de forme positive [V LD 2026, « Niveau d'assurance » ; NEP principes § 08 ; F13 § 2.3].
- Réponse à M. VUILLEMEY : le cabinet ne vérifie pas chacun des chiffres et ne dira pas que l'état est « sincère et donne une image fidèle » ; il se prononce sur sa **conformité** aux ESRS. Il ne refait pas l'analyse de double matérialité : il apprécie si la démarche suit les ESRS [V LD 2026 § 7].

**Les axes pour ABRIVÈLE (0,75 pt)**
- **Processus** : l'analyse de double matérialité (impacts, risques et opportunités ; matérialité de l'économie circulaire, du personnel et des travailleurs de la chaîne de valeur). La consultation du comité social et économique, que la loi n'impose pas à une entité volontaire et à laquelle ABRIVÈLE ne s'est pas engagée, n'entre pas dans l'avis [V LD 2026 § 2, § 7 ; F12 § 11, point 3 b ; F13 § 4.5].
- **Informations** : conformité des informations publiées aux ESRS, y compris la **base de préparation** et le **périmètre** (atelier de Seloncourt, sous-traitant : question 3.12) [V LD 2026 § 8.1 ; F13 § 7].
- **Taxonomie** : sans objet, ABRIVÈLE ne publiant aucune information à ce titre.
- **Balisage** : sans objet, aucune règle n'étant adoptée [V LD 2026 § 2, § 10 ; F12 § 8].

**Les informations vérifiées spécifiquement (0,5 pt)** : en assurance limitée, le cabinet sélectionne, par son jugement, les informations qui présentent un **risque important de non-conformité** et celles qui font l'objet d'**attentes fortes des utilisateurs** [V LD 2026 § 8.3.1 ; F13 § 7]. La part des toiles en fils recyclés réunit les deux : attentes du groupe hôtelier (questionnaire d'achats responsables) et du fonds d'investissement ; risque lié au recours à des tiers (certificats des fournisseurs) et à une extraction réalisée pour la première fois. Les autres informations font l'objet d'une lecture de cohérence [V LD 2026 § 11].

**Réponses tolérées**
- Une présentation de l'assurance en tableau comparé avec l'audit des comptes : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une assurance raisonnable, ou l'avis comme une certification de sincérité (`JUR-A01`).
- Inclure la taxonomie, le balisage ou la consultation du comité dans l'avis (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-54 II ; LD 2026 § 2, § 7, § 8.1, § 8.3.1, § 10, § 11, § 17, « Niveau d'assurance » ; NEP principes § 08 | Avis ; axes ; assurance limitée ; sélection des informations | [V] ; application à une publication volontaire : [S] | F12 § 8, § 11 ; F13 § 2, § 4.5, § 7, § 28 |

### 3.14 La part des toiles achetées en fils recyclés (3 pts)

**Procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Lecture de la note de méthode** et entretien avec la direction financière — *vérifier que la définition (date de réception, certificat par lot) est conforme et appliquée* [V LD 2026 § 8.1].
- **Rapprochement des données sources** (fichier des commandes) avec les **bons de réception** de l'exercice — *exhaustivité et réalité des quantités, rattachement à la bonne période*.
- **Rapprochement des réceptions avec les factures** et avec les **factures non parvenues** relevées par l'équipe de l'audit des comptes — *cohérence avec les états financiers* (connectivité) [V LD 2026 § 3.2, § 11].
- **Inspection des certificats** par lot des fournisseurs et **demandes d'information** aux fournisseurs — *réalité du caractère recyclé* [V LD 2026 § 8.3.2].
- **Recalcul** de la part publiée et de la part conforme à la note de méthode — *exactitude*.
- **Procédure analytique** (évolution par fournisseur et par type de toile) et **lecture de l'information** dans l'état — *vraisemblance et présentation*.
- **Déclarations écrites** de la direction — *exhaustivité des données communiquées*.

**Recalcul (1,25 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Part publiée (commandes) | 190 000 / 500 000 | 38,0 % |
| Toiles reçues en 2026 | 500 000 − 20 000 | 480 000 m |
| dont en fils recyclés | 190 000 − 20 000 | 170 000 m |
| dont certifiées | 170 000 − 14 000 | 156 000 m |
| **Part conforme à la note de méthode** | 156 000 / 480 000 | **32,5 %** |
| Rapprochement avec les factures | 450 000 + (12 000 + 8 000 + 10 000) | 480 000 m |
| Écart | 38,0 − 32,5 | 5,5 points |
| Écart rapporté à l'information conforme | 5,5 / 32,5 | 16,9 % |

- La commande non reçue (20 000 m) est une toile de 2027 : la note de méthode retient la **date de réception**. Les 14 000 m sans certificat ne répondent pas à la définition (« certifiées par leur fournisseur ») : ils restent au dénominateur, mais sortent du numérateur.
- Les **30 000 m** reçus en décembre 2026 et facturés en 2027 sont bien des achats de 2026 : la part se calcule sur les réceptions, ce qui la rend cohérente avec le stock inventorié et avec les achats **corrigés** des factures non parvenues (question 3.9). Calculée sur les seules factures de 2026 (450 000 m), elle serait aussi erronée.
- Chaque erreur, prise isolément, aurait ramené la part à 35,4 % (toiles non reçues) ou à 35,2 % (lots sans certificat).

**Conclusion (0,5 pt)** : la part publiée surestime de 5,5 points la part conforme ; l'écart, de **16,9 %** de l'information conforme, dépasse le seuil de **5 %** du plan de mission : erreur **importante**, qui procède de la source de données (commandes au lieu des réceptions) et de l'absence de contrôle des certificats. Le cabinet demande la correction (32,5 %) ; à défaut, son avis en serait modifié (question 3.15).

**Réponses tolérées**
- Un écart relatif rapporté à la part publiée (5,5 / 38,0 = 14,5 %), si la base est indiquée : points complets.

**Erreurs fréquentes**
- Retirer les lots sans certificat du dénominateur (`JUR-A06`).
- Proposer à ABRIVÈLE un autre indicateur au lieu de vérifier celui qu'elle publie (`JUR-A05`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 8.1, § 8.3.1-8.3.2, § 11, § 12 | Démarche ; informations vérifiées spécifiquement ; techniques ; échanges avec l'audit des comptes | [V] ; application : [S] | F13 § 3, § 7, § 8, § 28 |
| ESRS 1 (2026) § 112-116, appendice A | Connectivité avec les états financiers ; thème de l'économie circulaire | [V] | F12 § 9, § 30, § 48 |

### 3.15 L'avis sur l'état de durabilité (2 pts)

**Avis (0,75 pt)** : ABRIVÈLE a **corrigé**, avant la publication et avant la date du rapport, la part des toiles en fils recyclés (32,5 %), la base de préparation et les informations concernées par le périmètre ; les travaux sur le processus et les autres informations n'appellent aucune remarque ; aucune limitation. Il ne subsiste aucune erreur, omission ou incohérence importante : **avis de conformité** sur le processus et sur les informations, formulé sous une forme négative (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… ») [V LD 2026 § 17, annexe 2 ; F13 § 4.2-4.3, § 21]. Le cabinet peut présenter la part des toiles en fils recyclés parmi les éléments qui ont fait l'objet d'une attention particulière, avec ses principales diligences [V F13 § 4.4].

**Pourquoi pas les autres (0,5 pt)**
- **Réserve** et **non-conformité** : elles supposent une erreur importante **non corrigée** ; les erreurs ont été corrigées.
- **Impossibilité d'émettre un avis** : elle suppose une limitation ; le cabinet a eu accès à tout. Les 14 000 m sans certificat ne sont pas une limitation : l'information corrigée les exclut conformément à la note de méthode.
- Une **observation** est facultative et ne modifierait pas l'avis.

**Si ABRIVÈLE avait refusé de corriger la part (0,25 pt)** : erreur importante non corrigée, circonscrite à une information chiffrée et identifiée (38,0 % publiés pour 32,5 %), les autres informations étant conformes : **avis de conformité assorti d'une réserve motivée** sur les informations, la réserve exposant l'écart [V LD 2026 § 17 ; F13 § 4.3].

**Comparaison avec l'opinion sur les comptes (0,5 pt)** : deux rapports, deux objets. Sur les comptes, les anomalies ne sont **pas corrigées** et leurs incidences ne sont pas circonscrites : **refus de certifier** (question 3.10) ; sur l'état, les erreurs sont **corrigées** : **avis de conformité**. Les deux conclusions suivent la même grille (erreur corrigée ou non, importance, caractère circonscrit), avec des assurances différentes (raisonnable, limitée), des référentiels différents (règles comptables, ESRS) et des conclusions de forme différente. Le refus ne se reporte pas sur l'avis : l'état ne publie que des quantités, établies à partir des réceptions, qui concordent avec le stock inventorié ; les factures non parvenues faussent les montants des achats dans les comptes, non les mètres reçus. Les deux rapports sont adressés à l'assemblée.

**Réponses tolérées**
- Un avis de conformité assorti d'une observation sur le changement de source des données, si le candidat ne retient aucune réserve : points complets.

**Erreurs fréquentes**
- Reporter le refus de certifier les comptes sur l'avis relatif à l'état de durabilité (`JUR-A02`).
- Retenir une réserve sur une erreur corrigée (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; forme négative ; éléments ayant fait l'objet d'une attention particulière | [V] ; qualification : [S] | F13 § 4.2-4.4, § 21, § 28 |
| NEP rapport § 12-13 | Refus de certifier | [V] | F11 § 8.1 |
