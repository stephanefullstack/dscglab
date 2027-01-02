# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 57

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10/2026 et le 02/01/2027). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.13 | `exercices/ex166_consolidation_ifrs_cotee_normalisateurs_droits_vote_potentiels_cout_amorti_location_conversion_thb_historique_goodwill_complet_actions_resultat_par_action` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.10 | `exercices/ex167_fusion_envers_controle_distinct_valeur_comptable_parite_soulte_plafond_derogatoires` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex168_audit_achats_snc_fruits_legumes_procedures_analytiques_limitation_durabilite_approvisionnement_local` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 IASB, EFRAG, adoption par l'Union européenne ; IFRS Interpretations Committee | `2.1.a` Normalisation comptable internationale | 2,5 |
| 1.2 Obligation de consolider ; IFRS obligatoires ; comptes individuels selon le PCG | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Droits de vote potentiels sur AMPLÉRIS ; périmètre | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Intégration globale ou mise en équivalence d'AMPLÉRIS | `2.1.d` Conséquences des choix sur l'information financière | 2,5 |
| 1.5 Étapes de l'établissement des comptes consolidés | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 Amortissements dérogatoires d'AMPLÉRIS | `2.2.b` Retraitements préparatoires (écritures fiscales) | 2 |
| 1.7 Location de l'entrepôt | `2.2.c` Retraitements communs (contrats de location) | 3,5 |
| 1.8 Classement des instruments financiers ; emprunt au coût amorti | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 4 |
| 1.9 Monnaie fonctionnelle et conversion de SONÉVRAL Thailand | `2.2.e` Conversion des comptes | 4,5 |
| 1.10 Marge montante, marge sur l'entreprise associée, autres opérations internes | `2.2.f` Comptes réciproques et résultats internes | 3,5 |
| 1.11 a Contrepartie transférée, actif net identifiable, goodwill complet | `2.2.g` Écarts d'évaluation et goodwill | 3 |
| 1.11 b Actifs identifiés, amortissements, élimination des titres ÉCHOLÈNE | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.12 a Partage d'AMPLÉRIS, de SONÉVRAL Thailand et d'ÉCHOLÈNE | `2.2.h` Partage des capitaux propres | 3 |
| 1.12 b Mise en équivalence d'ESTRADEL | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.12 c Capitaux propres consolidés et résultat net | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.13 Résultat de base et dilué par action | `2.3.a` Documents de synthèse consolidés | 3 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `DU` / `AMO_DU` = droit d'utilisation / amortissements du droit d'utilisation ; `DL` = dette locative ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.AMPLERIS` ; `261.SONEVRAL` : titres détenus par SONÉVRAL ; `THAI` : SONÉVRAL Thailand).

---

### 1.1 Normalisateurs et adoption des normes dans l'Union (2,5 pts)

**L'IASB élabore les normes (0,5 pt).** L'IASB, groupe indépendant d'experts au sein de l'IFRS Foundation, organisme sans but lucratif, est responsable de l'élaboration et de la publication des normes IFRS ; il suit une procédure de consultation publique (document de discussion, exposé-sondage, analyse des commentaires) avant de publier une norme [V pages ifrs.org ; F03 § 7.2, § 15]. Une norme publiée par l'IASB n'est pas pour autant applicable dans l'Union.

**Adoption par l'Union et rôle de l'EFRAG (1,25 pt).**
- Le règlement IAS impose aux sociétés dont les titres sont admis sur un marché réglementé d'établir leurs comptes consolidés selon les normes internationales **adoptées** selon sa procédure [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 15]. La **Commission européenne** décide de l'applicabilité de chaque norme, assistée d'un comité de réglementation comptable ; elle ne peut l'adopter que si la norme n'est pas contraire au principe d'image fidèle, répond à l'intérêt public européen et satisfait aux critères d'intelligibilité, de pertinence, de fiabilité et de comparabilité ; la norme adoptée est publiée intégralement, sous la forme d'un **règlement de la Commission** au Journal officiel [V art. 3 et 6 ; F03 § 15] (0,5 pt).
- L'**EFRAG** veille à la prise en compte des positions européennes dans les travaux de l'IASB et **conseille la Commission** sur la conformité des normes nouvelles ou modifiées aux critères du règlement IAS [V page efrag.org ; F03 § 7.2, § 15] (0,25 pt).
- **Réponse à l'administratrice** : à l'arrêté des comptes de 2026, la norme évoquée n'a pas été adoptée par l'Union (annexe 1.2) ; elle ne fait pas partie des « IFRS adoptées dans l'Union européenne » que le groupe est tenu d'appliquer et ne s'applique pas à ses comptes de 2026. Elle ne s'imposera qu'après son adoption par règlement, pour les exercices qu'il fixera [S F03 § 15, § 24.2] (0,5 pt).

**Question d'application (0,75 pt).** La direction financière peut soumettre sa question à l'**IFRS Interpretations Committee** (anciennement IFRIC), qui travaille avec l'IASB au maintien et à l'application cohérente des normes et répond aux questions d'application qui lui sont soumises ; il peut élaborer une **interprétation IFRIC**, approuvée par l'IASB, ou recommander une modification de portée limitée [V pages ifrs.org ; F03 § 7.2, § 15]. Une interprétation entre dans le champ du règlement IAS : elle ne s'impose au groupe **qu'après son adoption par l'Union**, comme une norme [V art. 2 ; F03 § 15]. En attendant, la direction exerce son jugement en se référant aux normes qui traitent de questions similaires, puis au cadre conceptuel [V IAS 8 § 11 ; F03 § 7.2]. Pour l'option sur AMPLÉRIS, la norme sur les états financiers consolidés traite d'ailleurs expressément des droits de vote potentiels (question 1.3) : la difficulté tient à leur appréciation, non à l'absence de règle.

**Réponses tolérées** : procédure d'adoption décrite sans le comité de réglementation comptable ; rôle de l'IFRS Interpretations Committee présenté avec les décisions d'agenda, sans en préciser la portée.

**Erreurs fréquentes** : norme de l'IASB présentée comme applicable dès sa publication ; EFRAG présenté comme l'organisme qui adopte les normes ; Autorité des normes comptables présentée comme l'auteur des interprétations des IFRS (`JUR-F01`, `JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Pages ifrs.org (IASB, IFRS Interpretations Committee, procédure) ; page efrag.org | Rôles de l'IASB, de l'IFRS Interpretations Committee et de l'EFRAG | [V] (pages officielles) | F03 § 7.2, § 15 |
| Règlement (CE) n° 1606/2002, art. 2, 3, 4, 6 | Champ des normes, adoption, obligation, comité | [V] ; non-application d'une norme non adoptée : [S] | F03 § 15, § 24.2 |
| IAS 8 § 11 | Jugement en l'absence de norme applicable | [V] | F03 § 7.2 |

---

### 1.2 Obligation de consolider et référentiel (2,5 pts)

**Obligation (0,5 pt).** Une société commerciale qui contrôle de manière exclusive ou conjointe une ou plusieurs entreprises établit et publie des comptes consolidés [V C. com. L. 233-16 ; F03 § 1.1] : SONÉVRAL, SA, contrôle SONÉVRAL Thailand, ÉCHOLÈNE et AMPLÉRIS (question 1.3).

**Aucune exemption (0,5 pt).** L'exemption accordée à la société elle-même contrôlée par une entité qui la consolide ne joue pas : aucune personne ni aucune entreprise ne contrôle SONÉVRAL (annexe 1.1) ; elle est de toute façon refusée à une société qui émet des valeurs mobilières admises sur un marché réglementé. L'exemption des ensembles qui ne forment pas un grand groupe est refusée dès qu'une société de l'ensemble a des titres admis sur un marché réglementé : inutile d'examiner les seuils [V L. 233-17, L. 123-16-2 ; F03 § 1.1].

**Règlement ANC ou IFRS (1 pt).** Les actions de SONÉVRAL sont admises sur **Euronext Paris, marché réglementé**, à la date de clôture : ses comptes consolidés sont **obligatoirement** établis selon les normes IFRS adoptées par l'Union européenne [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 24.1]. L'option entre le règlement ANC n° 2020-01 et les IFRS n'est ouverte qu'aux sociétés dont aucun titre n'est admis sur un marché réglementé, comme la PME citée par l'actionnaire [V F03 § 1.2, § 19.1] : SONÉVRAL ne peut pas appliquer le règlement ANC tant que ses actions restent admises.

**Comptes individuels (0,5 pt).** L'obligation du règlement IAS ne vise que les comptes consolidés ; le droit français ne permet pas d'établir les comptes annuels selon les IFRS : SONÉVRAL établit ses comptes individuels selon le **plan comptable général**, comme AMPLÉRIS, ÉCHOLÈNE et ESTRADEL [V PCG art. 111-1, L. 233-24 ; S application ; F03 § 27.1]. Deux référentiels coexistent : les retraitements de ce dossier (questions 1.6 à 1.8) font passer des comptes individuels aux comptes consolidés.

**Réponses tolérées** : exemptions écartées par la seule cotation sur un marché réglementé (0,25 pt perdu si aucune n'est nommée).

**Erreurs fréquentes** : IFRS présentées comme une option du conseil d'administration ; comptes individuels en IFRS ; obligation de consolider fondée sur la cotation plutôt que sur le contrôle (`JUR-F01`, `JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 123-16-2 | Obligation ; exemptions refusées aux émetteurs cotés | [V] | F03 § 1.1 |
| Règlement (CE) n° 1606/2002, art. 4 ; C. com. L. 233-24 | IFRS obligatoires sur un marché réglementé ; option réservée aux autres sociétés | [V] | F03 § 1.2, § 19.1, § 24.1 |
| PCG art. 111-1 | Comptes individuels selon le PCG | [V] ; application : [S] | F03 § 27.1 |

---

### 1.3 Droits de vote potentiels et périmètre (3 pts)

**Option d'achat sur AMPLÉRIS (1,25 pt).**
- L'investisseur tient compte de ses **droits de vote potentiels** (options, instruments convertibles) pour apprécier le pouvoir, s'ils sont **substantiels**, c'est-à-dire si leur détenteur a la capacité pratique de les exercer [V IFRS 10 B22, B47 ; F03 § 7.1]. Sont à examiner les obstacles à l'exercice (pénalités, prix créant une barrière financière, conditions ou périodes restreintes), l'intérêt du détenteur à exercer (instrument dans le cours, synergies) et la possibilité de l'exercer lorsque les décisions doivent être prises, en règle générale actuellement [V B23, B24 ; F03 § 7.1, § 27.2] (0,5 pt).
- Application : l'option est **levable à tout moment** jusqu'en 2029, par simple notification, **sans pénalité ni condition** ; le prix, égal à la valeur des actions, ne crée pas de barrière financière et SONÉVRAL dispose de la trésorerie nécessaire ; elle a intérêt à lever l'option (AMPLÉRIS fabrique l'essentiel des amplificateurs de ses systèmes, gamme 2028 développée en commun) : les droits potentiels sont **substantiels** (0,5 pt).
- Combinés aux droits actuels, ils donnent à SONÉVRAL (4 500 + 1 500) / 10 000 = **60 % des voix** si elle levait l'option : elle peut à tout moment imposer le budget et remplacer le président ; face à un associé qui n'a que 55 % des voix et dont la majorité peut lui être retirée à tout moment, elle a le **pouvoir** sur AMPLÉRIS, à laquelle elle est exposée par ses dividendes et ses achats : **contrôle exclusif**, intégration globale [V IFRS 10 § 7, B50 ; F03 § 7.1] (0,25 pt).

**Pourcentages d'AMPLÉRIS (0,5 pt).** Les voix détenues au 31/12/2026 restent de **45 %** (60 % en tenant compte de l'option, ce qui fonde le contrôle). Le **pourcentage d'intérêt** se calcule sur les seules actions existantes : le résultat et les capitaux propres sont attribués à la mère et aux PNC selon le pourcentage de participation actuel, sans tenir compte de l'exercice possible de l'option [V B89 ; F03 § 7.1] : **intérêt 45 %, PNC 55 %**.

**Autres liens (0,75 pt).** SONÉVRAL Thailand : 100 %, tous les administrateurs : contrôle exclusif, intégration globale, intérêt 100 %. ÉCHOLÈNE : 80 % des voix depuis le 01/07/2026, nomination du président et arrêté du budget : contrôle exclusif à compter de cette date, intégration globale, intérêt 80 %. ESTRADEL : 30 % des voix (présomption de 20 %), un siège sur quatre au comité de direction, mise à disposition de techniciens, aucun contrôle (deux associés à 35 % chacun) : **influence notable**, mise en équivalence [V IAS 28 § 5, 6 ; F03 § 2].

**Périmètre au 31/12/2026 (0,5 pt).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe |
|---|---:|---|---|---:|
| SONÉVRAL Thailand | 100 % | Exclusif | Intégration globale | 100 % |
| AMPLÉRIS | 45 % (60 % avec l'option) | Exclusif (droits de vote potentiels substantiels) | Intégration globale | 45 % (PNC 55 %) |
| ÉCHOLÈNE (depuis le 01/07/2026) | 80 % | Exclusif | Intégration globale | 80 % (PNC 20 %) |
| ESTRADEL | 30 % | Influence notable | Mise en équivalence | 30 % |

**Réponses tolérées** : pourcentage de contrôle d'AMPLÉRIS présenté à 60 % si le pourcentage d'intérêt reste de 45 %.

**Erreurs fréquentes** : AMPLÉRIS mise en équivalence au vu des seuls 45 % ; pourcentage d'intérêt porté à 60 % ; option écartée parce qu'elle n'est pas exercée ; ESTRADEL intégrée à cause des techniciens mis à disposition (`JUR-G01`, `JUR-G03`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7, B22 à B24, B47, B50 | Contrôle ; droits de vote potentiels substantiels | [V] ; application à l'option : [S] | F03 § 7.1, § 27.2 |
| IFRS 10 B89 | Pourcentage d'intérêt sur les droits actuels | [V] | F03 § 7.1 |
| IAS 28 § 5, 6 | Influence notable | [V] | F03 § 2 |

---

### 1.4 Intégration globale ou mise en équivalence d'AMPLÉRIS (2,5 pts)

**Principe des deux méthodes (0,75 pt).** En **intégration globale**, les actifs, les dettes, les produits et les charges d'AMPLÉRIS sont repris **à 100 %**, ligne par ligne, après élimination des opérations internes ; les titres sont éliminés et les 55 % qui ne reviennent pas au groupe figurent en **participations ne donnant pas le contrôle**, dans les capitaux propres [V IFRS 10 B86, § 22 ; F03 § 21.2]. En **mise en équivalence**, les titres sont remplacés par la quote-part du groupe (45 %) dans les capitaux propres d'AMPLÉRIS, sur une seule ligne du bilan, et la quote-part de son résultat figure sur une seule ligne du compte de résultat [V IAS 28 § 3, 10 ; F05 § 4].

**Chiffre d'affaires (0,5 pt).** Le chiffre d'affaires d'AMPLÉRIS (14 800 000 €) disparaîtrait, mais ses ventes à SONÉVRAL (2 200 000 €), éliminées en intégration globale, ne le seraient plus : la baisse se limite aux ventes d'AMPLÉRIS à des tiers, 14 800 000 – 2 200 000 = **12 600 000 €** ; chiffre d'affaires consolidé **105 400 000 €** au lieu de 118 000 000 € (– 10,7 %).

**Endettement financier (0,5 pt).** Les emprunts d'AMPLÉRIS (**3 200 000 €**) sortiraient du bilan consolidé, comme tous ses autres actifs et dettes : l'endettement financier du groupe diminuerait d'autant ; la dette de SONÉVRAL envers AMPLÉRIS (260 000 €, commerciale) resterait au bilan.

**Résultat et capitaux propres (0,75 pt).** Le **résultat attribuable aux propriétaires de SONÉVRAL et leurs capitaux propres seraient inchangés** : la quote-part de 45 % du résultat et des capitaux propres d'AMPLÉRIS remplace les mêmes 45 % repris ligne à ligne (la marge d'AMPLÉRIS sur le stock de SONÉVRAL ne serait éliminée qu'à 45 %, soit la part du groupe de l'élimination). En revanche, le **résultat net de l'ensemble consolidé** perdrait la part des PNC d'AMPLÉRIS, et les **PNC** d'AMPLÉRIS disparaîtraient des capitaux propres : total des capitaux propres plus faible. Les ratios changeraient : marge (résultat / chiffre d'affaires), endettement rapporté aux capitaux propres. Pour information, avec les chiffres de la question 1.12 : résultat de l'ensemble 6 151 055 – 310 200 = 5 840 855 € ; part du groupe 5 790 855 € dans les deux cas.

**Réponses tolérées** : baisse du chiffre d'affaires chiffrée à 14 800 000 € avec la mention des ventes internes non éliminées (0,25 pt perdu) ; effet sur l'endettement présenté avec la dette commerciale.

**Erreurs fréquentes** : résultat part du groupe présenté comme plus faible en mise en équivalence ; PNC maintenues en mise en équivalence ; ventes à SONÉVRAL oubliées (`JUR-G01`, `JUR-F07`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86, § 22 | Intégration à 100 % ; PNC dans les capitaux propres | [V] ; chiffrage : [S] | F03 § 21.2 |
| IAS 28 § 3, 10, 28 | Mise en équivalence ; résultats internes à hauteur de la participation | [V] | F05 § 4 ; F03 § 36.1 |

---

### 1.5 Étapes de l'établissement des comptes consolidés (2,5 pts)

**Ordre des travaux et place des questions (1,5 pt).**

| Étape | Travaux du dossier |
|---|---|
| 1. Réception et contrôle des liasses, établies dans le plan de comptes du groupe, avec les opérations et soldes avec les autres sociétés (manuel, point 1) | Liasses françaises en euros ; liasse de SONÉVRAL Thailand en THB ; comptes annuels d'ESTRADEL |
| 2. Retraitements d'homogénéisation et élimination des écritures fiscales, **dans la monnaie de la liasse**, avec leurs impôts différés | Dérogatoires d'AMPLÉRIS (1.6, C1) ; location (1.7, C2) ; emprunt au coût amorti (1.8, C3) ; actifs identifiés d'ÉCHOLÈNE et leur amortissement (1.11 b, C9, C10) |
| 3. **Conversion** de la liasse retraitée de la filiale étrangère | SONÉVRAL Thailand au cours historique, écart en résultat (1.9) |
| 4. Cumul des comptes des sociétés intégrées globalement | SONÉVRAL, SONÉVRAL Thailand, AMPLÉRIS, ÉCHOLÈNE (second semestre) |
| 5. Élimination des opérations internes | Ventes, dettes, marges, dividendes (1.10, C4 à C8) |
| 6. Élimination des titres, goodwill et partage des capitaux propres | ÉCHOLÈNE (1.11 b, C11, C12) ; AMPLÉRIS et SONÉVRAL Thailand (1.12 a, C13, C14) |
| 7. Mise en équivalence | ESTRADEL (1.12 b, C15, avec la marge C7) |
| 8. États consolidés et informations | Capitaux propres et résultat (1.12 c), résultat par action (1.13) |

Les retraitements précèdent la conversion : la filiale thaïlandaise, conforme aux méthodes du groupe, n'en demande pas, mais un retraitement d'une liasse en devise se calculerait en THB avant d'être converti.

**Liasse et contrôles (1 pt).** La **liasse de consolidation** présente, dans un format et un plan de comptes communs, les comptes de chaque société et le détail de ses opérations et soldes avec les autres sociétés du groupe ; elle rend les comptes cumulables et permet d'identifier ce qui doit être éliminé [S F04 § 1]. Contrôles : **réciprocité** des soldes et des flux internes avant élimination (dette de SONÉVRAL envers la filiale 300 000 € = 11 700 000 THB / 39,00 ; 260 000 € envers AMPLÉRIS ; ventes de 3 000 000 € et de 2 200 000 €) ; **équilibre** de chaque liasse et de chaque écriture ; capitaux propres consolidés d'ouverture égaux à ceux publiés ; contrôle global de la variation des capitaux propres (question 1.12 c).

**Réponses tolérées** : conversion placée avant les retraitements pour une liasse déjà conforme, si la règle générale est indiquée ; mise en équivalence placée avec le partage.

**Erreurs fréquentes** : conversion après le cumul ; éliminations avant les retraitements ; créance d'ESTRADEL incluse dans les réciproques à éliminer (`JUR-G01`, `JUR-G04`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 19, B86, B87 | Méthodes uniformes ; combinaison, éliminations | [V] ; ordre des étapes : [S] | F04 § 1 ; F03 § 21.2 |
| IAS 28 § 33, 35 | Comptes de l'entreprise associée | [V] | F03 § 36.1 |

---

### 1.6 Amortissements dérogatoires d'AMPLÉRIS (2 pts)

**Justification (0,5 pt).** Passés pour la seule application de la législation fiscale, les amortissements dérogatoires ne répartissent pas le montant amortissable sur la durée d'utilité et ne traduisent aucune obligation : ils sont **éliminés** ; déduits du résultat imposable, ils seront imposés lors de leur reprise : **impôt différé passif** [V F04 R1 ; IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15]. La **reprise de 14 000 € liée à la machine cédée** disparaît aussi : dans les comptes consolidés, les dérogatoires n'ont jamais existé et la plus-value de cession, calculée sur la valeur nette comptable, est la même (annexe 1.4) ; la reprise est annulée avec les autres.

**Incidence (0,75 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Dérogatoires éliminés | + 80 000 | – 8 000 (12 000 – 20 000) | Compte 145 : – 72 000 |
| Impôt différé passif (25 %) | – 20 000 | + 2 000 | IDP 18 000 |
| **Net** | **+ 60 000** | **– 6 000** | |

Ces montants sont partagés 45 / 55 avec les capitaux propres d'AMPLÉRIS (question 1.12 a) : résultat – 2 700 € pour le groupe, – 3 300 € pour les PNC.

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires d'AMPLÉRIS** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires (solde au 31/12/2026) | 72 000 | |
| RST.AMPLERIS | Résultat AMPLÉRIS ((20 000 – 12 000) × 75 %) | 6 000 | |
| IDP | Impôt différé passif (72 000 × 25 %) | | 18 000 |
| RSV.AMPLERIS | Réserves AMPLÉRIS (80 000 × 75 %) | | 60 000 |

**C1R – Compte de résultat – Annulation de la dotation et des reprises de 2026** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7872 | Reprises sur provisions réglementées (immobilisations), cession comprise | 20 000 | |
| 6872 | Dotations aux provisions réglementées (immobilisations) | | 12 000 |
| CH_ID | Produit d'impôt différé (8 000 × 25 %) | | 2 000 |
| RES_CR | Résultat | | 6 000 |

**Réponses tolérées** : impôt différé présenté en deux temps (20 000 à l'ouverture, – 2 000 en 2026).

**Erreurs fréquentes** : reprise liée à la cession laissée en résultat (résultat + 4 500 au lieu de – 6 000) ; solde de clôture porté en réserves ; impôt différé actif (`JUR-G04`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15 | Élimination ; impôt différé passif | [V] (application : S) | F04 R1 |

---

### 1.7 Location de l'entrepôt (3,5 pts)

**Justification (1 pt).** Le contrat confère à SONÉVRAL le droit de contrôler l'utilisation d'un actif identifié (l'entrepôt) pendant 10 ans moyennant des loyers : c'est un contrat de location [V IFRS 16 § 9 ; F04 § 9]. Chez le preneur, la norme applique un **modèle unique** : à la date de prise d'effet, un **actif au titre du droit d'utilisation** et un **passif locatif** égal à la valeur actualisée des loyers non encore versés, au taux implicite ou, à défaut, au **taux d'emprunt marginal** ; ensuite, le droit d'utilisation est amorti et le passif augmenté des intérêts et diminué des loyers payés [V § 22, 23, 26, 31, 36 ; F04 R2, § 9]. Les exemptions (courte durée, faible valeur) ne jouent pas (dix ans, entrepôt ; manuel, point 3). Le PCG laisse le loyer en charges : retraitement. Le loyer étant déduit fiscalement, les bases fiscales du droit et de la dette sont nulles : **impôts différés** sur l'écart (IAS 12 § 22A).

**Calculs (1 pt).**

| | Montant |
|---|---:|
| Droit d'utilisation et dette locative au 01/01/2026 (annexe 1.5) | 1 620 000 |
| Intérêts de 2026 (1 620 000 × 4 %) | 64 800 |
| Dette locative au 31/12/2026 (1 620 000 + 64 800 – 200 000) | **1 484 800** |
| Amortissement de 2026 (1 620 000 / 10) | 162 000 |
| Droit d'utilisation net au 31/12/2026 | **1 458 000** |
| Charges IFRS (162 000 + 64 800) – loyer annulé (200 000) | 26 800 |
| **Incidence sur le résultat avant impôt** | **– 26 800** |
| Impôt différé actif ((1 484 800 – 1 458 000) × 25 %) | 6 700 |
| **Incidence sur le résultat net** | **– 20 100** |

Le contrat ayant pris effet en 2026, aucun effet n'est porté en réserves. L'excédent brut d'exploitation augmente de 200 000 € ; les charges d'intérêts apparaissent dans le résultat financier.

**C2 – Bilan, 31/12/2026 – Contrat de location inscrit au bilan** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| DU | Droit d'utilisation – entrepôt | 1 620 000 | |
| IDA | Impôt différé actif (26 800 × 25 %) | 6 700 | |
| RST.SONEVRAL | Résultat SONÉVRAL (26 800 × 75 %) | 20 100 | |
| AMO_DU | Amortissements du droit d'utilisation (1 620 000 / 10) | | 162 000 |
| DL | Dette locative au 31/12/2026 | | 1 484 800 |

**C2R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles – droit d'utilisation | 162 000 | |
| 6618 | Intérêts des autres dettes – dette locative | 64 800 | |
| 6132 | Locations immobilières – loyer de 2026 annulé | | 200 000 |
| CH_ID | Produit d'impôt différé | | 6 700 |
| RES_CR | Résultat | | 20 100 |

**Réponses tolérées** : impôts différés présentés bruts (IDP 364 500 sur le droit, IDA 371 200 sur la dette) ; dette locative enregistrée en deux écritures (prise d'effet puis clôture) ; valeur actualisée recalculée par le candidat (1 622 179 €) si l'écart avec la donnée est signalé.

**Erreurs fréquentes** : loyer maintenu en charges en plus de l'amortissement ; intérêts calculés sur la dette de clôture ; dette de clôture diminuée de l'amortissement ; impôt différé passif (`JUR-G06`, `JUR-F07`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 16 § 5, 9, 22, 23, 26, 31, 36, 37 | Preneur : droit d'utilisation, passif, amortissement, intérêts | [V] | F04 R2, § 9 |
| IAS 12 § 22A | Impôts différés d'un contrat de location | [V] | F04 R2, § 9 |

---

### 1.8 Instruments financiers et emprunt au coût amorti (4 pts)

**Classement des trois instruments (1 pt).** Un actif financier est classé au coût amorti, à la juste valeur par les autres éléments du résultat global ou à la juste valeur par le résultat, selon le **modèle économique** et les **caractéristiques des flux contractuels** [V IFRS 9 § 4.1.1 ; F04 R11, § 9].
- **Créances clients** : détenues pour en percevoir les flux (aucune cession), flux limités au principal : **actifs financiers au coût amorti** [V § 4.1.2] (0,25 pt).
- **Titres de la jeune entreprise** : une action ne donne droit ni à un principal ni à des intérêts ; faute d'avoir choisi, à la comptabilisation initiale, l'option irrévocable de présentation en autres éléments du résultat global, ils sont **à la juste valeur par le résultat** [V § 4.1.4, 5.7.5 ; F04 R11, § 9] ; leur juste valeur égale leur prix : aucun retraitement en 2026 (0,25 pt).
- **Emprunt bancaire** : **passif financier au coût amorti**, aucune exception ne jouant [V § 4.2.1 ; F04 § 19] (0,5 pt).

**Coût amorti et taux effectif (0,75 pt).** Le passif est évalué initialement à sa juste valeur **minorée des coûts de transaction** directement attribuables (frais de dossier et commissions), puis au coût amorti : valeur initiale majorée des intérêts calculés au **taux d'intérêt effectif** et diminuée des sommes versées [V IFRS 9 § 5.1.1, appendice A ; F04 § 19]. Le taux effectif est le taux qui **actualise exactement les sorties de trésorerie futures** (intérêts et remboursement) pour obtenir le montant reçu net des frais ; il excède le taux nominal (3 %) parce qu'il répartit les frais sur la durée de l'emprunt [V appendice A ; F04 § 19]. Il est fourni : son calcul n'est pas demandé. Le PCG permet de passer les frais en charges (SONÉVRAL) : retraitement.

**Calculs (1 pt).**

| | Montant |
|---|---:|
| Valeur initiale (4 000 000 – 120 000) | **3 880 000** |
| Intérêts de 2026 au taux effectif (3 880 000 × 3,6676 %) | **142 303** |
| Intérêts versés (4 000 000 × 3 %) | 120 000 |
| **Coût amorti au 31/12/2026** (3 880 000 + 142 303 – 120 000) | **3 902 303** |
| Frais annulés (+ 120 000) et complément d'intérêts (– 22 303) : **incidence avant impôt** | **+ 97 697** |
| Impôt différé passif ((4 000 000 – 3 902 303) × 25 %) | 24 424 |
| **Incidence sur le résultat net** | **+ 73 273** |

La base fiscale de l'emprunt (4 000 000 €, les frais ayant été déduits en 2026) excède sa valeur consolidée : différence imposable, impôt différé **passif**, repris de 2027 à 2030 avec les compléments d'intérêts [V IAS 12 § 15 ; S F04 § 28.1].

**C3 – Bilan, 31/12/2026 – Emprunt ramené à son coût amorti** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 164 | Emprunts auprès des établissements de crédit (4 000 000 – 3 902 303) | 97 697 | |
| IDP | Impôt différé passif | | 24 424 |
| RST.SONEVRAL | Résultat SONÉVRAL | | 73 273 |

**C3R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6611 | Intérêts des emprunts et dettes (142 303 – 120 000) | 22 303 | |
| CH_ID | Charge d'impôt différé | 24 424 | |
| RES_CR | Résultat | 73 273 | |
| 6272 | Commissions et frais sur émission d'emprunts – frais annulés | | 120 000 |

Pour information, le tableau se poursuit au même taux : coût amorti 3 925 424 € fin 2027, 3 949 393 € fin 2028, 3 974 241 € fin 2029 et 4 000 000 € au remboursement.

**Réponses tolérées** : intérêts au taux effectif présentés en une ligne (142 303) avec l'annulation des intérêts comptabilisés (120 000) ; titres de la jeune entreprise classés « à la juste valeur par le résultat net » avec la mention qu'ils ne sont pas détenus à des fins de transaction.

**Erreurs fréquentes** : frais maintenus en charges ; intérêts au taux effectif calculés sur 4 000 000 € (146 704) ; impôt différé actif ; titres classés au coût amorti ; créances classées à la juste valeur (`JUR-G05`, `JUR-G07`, `JUR-G08`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 9 § 4.1.1, 4.1.2, 4.1.4, 5.7.5 | Classement des actifs financiers ; option pour les capitaux propres | [V] | F04 R11, § 9 |
| IFRS 9 § 4.2.1, 5.1.1, appendice A | Passif au coût amorti ; frais ; taux d'intérêt effectif | [V] ; retraitement : [S] | F04 § 19, § 28.1 |
| IAS 12 § 15 | Impôt différé passif | [V] | F04 R11 |

---

### 1.9 Conversion de SONÉVRAL Thailand (4,5 pts)

**Monnaie fonctionnelle et méthode (1,25 pt).** La monnaie fonctionnelle est celle de l'environnement économique principal : facteurs principaux, la monnaie qui influence le plus les **prix de vente** et celle qui influence le plus les **coûts** ; facteurs complémentaires, monnaie des financements et des encaissements ; pour un établissement à l'étranger, prolongement des activités de l'entité ou autonomie [V IAS 21 § 9 à 12 ; F04 § 14.1].
- Prix de vente : toute la production est vendue à SONÉVRAL, à des prix **fixés en euros** par la mère (la facturation en bahts n'est qu'une modalité) : **euro**.
- Coûts : les matières, près des trois quarts des charges, sont **achetées en euros** ; seuls le personnel et les fournisseurs locaux sont payés en bahts : l'euro l'emporte.
- Financement par SONÉVRAL, aucun emprunt ; investissements et volumes décidés par la mère ; trésorerie limitée aux dépenses locales : activité menée **en prolongement** de celle de SONÉVRAL, sans autonomie [V § 10, 11].
- Monnaie fonctionnelle = **euro**. La filiale tient sa comptabilité dans une autre monnaie : ses montants sont convertis **comme s'ils avaient été comptabilisés en euros** : éléments monétaires au cours de clôture, éléments non monétaires au cours historique, écart de change **en résultat** [V § 21 à 23, 28, 34 ; F04 § 33] : **méthode du cours historique** (manuel, point 4).

**Bilan converti au 31/12/2026 (1 pt).**

| Poste | THB | Cours | Euros |
|---|---:|---:|---:|
| Machines brutes | 60 000 000 | 37,50 (historique) | 1 600 000 |
| Amortissements | – 48 000 000 | 37,50 (historique) | – 1 280 000 |
| Machines nettes | 12 000 000 | | 320 000 |
| Stocks | 7 800 000 | 39,00 (constitution en décembre 2026) | 200 000 |
| Créance sur SONÉVRAL | 11 700 000 | 39,00 (clôture) | 300 000 |
| Trésorerie | 3 900 000 | 39,00 (clôture) | 100 000 |
| **Total de l'actif** | **35 400 000** | | **920 000** |
| Capital | 18 750 000 | 37,50 (historique) | 500 000 |
| Réserves | 7 937 500 | contre-valeur historique | 208 618 |
| Résultat de 2026 (solde) | 2 862 500 | | 61 382 |
| Fournisseurs locaux | 5 850 000 | 39,00 (clôture) | 150 000 |
| **Total du passif** | **35 400 000** | | **920 000** |

**Compte de résultat converti (1 pt).**

| Poste | THB | Cours | Euros |
|---|---:|---:|---:|
| Ventes à SONÉVRAL | 115 500 000 | 38,50 (moyen) | 3 000 000 |
| Achats de matières | – 80 850 000 | 38,50 (moyen) | – 2 100 000 |
| Stock final | 7 800 000 | 39,00 | 200 000 |
| Stock initial | – 7 600 000 | 38,00 | – 200 000 |
| Charges de personnel et charges externes | – 25 025 000 | 38,50 (moyen) | – 650 000 |
| Dotations aux amortissements | – 6 000 000 | 37,50 (historique) | – 160 000 |
| Impôt sur les bénéfices | – 962 500 | 38,50 (moyen) | – 25 000 |
| **Résultat avant écart de conversion** | **2 862 500** | | **65 000** |
| Écart de conversion (perte de change) | | | **– 3 618** |
| **Résultat net converti** | | | **61 382** |

La variation des stocks, positive en bahts (+ 200 000 THB), est nulle en euros : les deux stocks valent 200 000 € à leur cours de constitution.

**Écart de conversion (0,75 pt).** Écart = résultat du bilan (920 000 – 150 000 – 500 000 – 208 618 = 61 382) – résultat converti avant écart (65 000) = **– 3 618 €**. Il naît des **éléments monétaires** en bahts, seuls convertis au cours de clôture : la position monétaire nette est **positive** et le baht s'est **déprécié** en 2026 (38,00, puis 38,50 en moyenne, puis 39,00 THB pour 1 €) : les créances et la trésorerie en bahts valent moins d'euros, d'où une **perte**. Vérification par la position monétaire nette (créances + trésorerie – fournisseurs) : au 01/01/2026, 26 687 500 – 18 000 000 – 7 600 000 = 1 087 500 THB (capitaux propres d'ouverture moins machines nettes et stock), soit 28 618 € au cours de 38,00 ; flux monétaires de 2026 (ventes – achats – charges – impôt) 8 662 500 THB, soit 225 000 € au cours moyen ; à la clôture, 9 750 000 THB, soit 250 000 € au cours de 39,00 ; écart 250 000 – 28 618 – 225 000 = **– 3 618 €** (– 734 sur la position d'ouverture, – 2 885 sur les flux de l'exercice, avant arrondi). Il est comptabilisé **en résultat** (perte de change), comme tout écart sur un élément monétaire d'une entité dont la monnaie fonctionnelle est l'euro, et non en autres éléments du résultat global [V IAS 21 § 28, 34 ; F04 § 33 ; manuel, point 4]. La filiale étant détenue à 100 %, il revient en totalité au groupe ; aucun impôt différé (convention du manuel).

**Comparaison (0,5 pt).** Avec la méthode du cours de clôture (réservée à une filiale dont le baht serait la monnaie fonctionnelle), les machines et les stocks seraient convertis au cours de clôture (machines 307 692 €), le résultat au cours moyen (74 351 €), l'actif net converti vaudrait 757 692 € au lieu de 770 000 €, et l'écart, calculé sur tout l'actif net, irait en **autres éléments du résultat global**, sans toucher le résultat.

**Réponses tolérées** : écart calculé directement par la position monétaire (– 734 – 2 885 = – 3 619 €, écart d'arrondi) ; stock converti au cours de clôture avec la mention que le cours de constitution est le même (39,00).

**Erreurs fréquentes** : baht retenu comme monnaie fonctionnelle parce que la comptabilité est tenue en bahts ; machines converties au cours de clôture ; écart porté en autres éléments du résultat global ; dotation convertie au cours moyen (155 844) (`JUR-F07`, `JUR-G06`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 9 à 12 | Monnaie fonctionnelle | [V] ; application : [S] | F04 § 14.1 |
| IAS 21 § 16, 17, 21 à 23, 28, 34 | Éléments monétaires et non monétaires ; conversion dans la monnaie fonctionnelle ; écarts en résultat | [V] ; application : [S] | F04 § 33 |
| IAS 21 § 39, 41 | Méthode du cours de clôture (comparaison) | [V] | F04 § 14.2 |

---

### 1.10 Marges internes et autres opérations internes (3,5 pts)

**Marge d'AMPLÉRIS sur le stock de SONÉVRAL (0,75 pt).** Les profits internes compris dans des actifs (stocks) sont éliminés en totalité [V IFRS 10 B86 c) ; F04 R14]. Marge **40 000 €**, impôt différé actif 10 000 € (la base fiscale du stock, chez SONÉVRAL, excède sa valeur consolidée) [V IAS 12 § 24], **résultat – 30 000 €**. L'opération est **montante** : la vendeuse est AMPLÉRIS ; l'élimination est imputée à son résultat (manuel, point 6) et **partagée 45 / 55** : – 13 500 € pour le groupe, – 16 500 € pour les PNC [V B94 ; S F04 § 21.3].

**C6 – Bilan** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDA | Impôt différé actif (40 000 × 25 %) | 10 000 | |
| RST.AMPLERIS | Résultat AMPLÉRIS, société vendeuse | 30 000 | |
| 31 | Matières premières et fournitures (stock de SONÉVRAL) | | 40 000 |

**C6R – Compte de résultat** (0,25 pt) : débit 6031 Variation des stocks de matières premières et fournitures 40 000 ; crédit CH_ID 10 000 ; crédit RES_CR 30 000.

**Marge de SONÉVRAL sur le stock d'ESTRADEL (0,75 pt).** ESTRADEL est une entreprise associée : la vente est une **transaction d'aval** ; le profit n'est comptabilisé qu'à concurrence des intérêts des investisseurs non liés, la **quote-part du groupe (30 %)** est éliminée [V IAS 28 § 28 ; F03 § 36.1 ; F04 R14] : 100 000 × 30 % = **30 000 €**, impôt différé actif 7 500 €, **résultat – 22 500 €**, en diminution des titres mis en équivalence et de la quote-part du résultat d'ESTRADEL (manuel, point 6). SONÉVRAL étant détenue à 100 % par les propriétaires de la mère, l'élimination est **supportée en totalité par le groupe**.

**C7 – Bilan** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDA | Impôt différé actif (30 000 × 25 %) | 7 500 | |
| RST_G | Résultat consolidé – part du groupe (quote-part d'ESTRADEL) | 22 500 | |
| TME | Titres mis en équivalence ESTRADEL (100 000 × 30 %) | | 30 000 |

**C7R – Compte de résultat** (0,25 pt) : débit QP_MEE Quote-part du résultat net des entreprises associées 22 500 ; crédit RES_CR 22 500.

**Autres opérations (1 pt).**
- **C4** : débit 401 Fournisseurs (SONÉVRAL) 300 000 ; crédit 411 Clients (SONÉVRAL Thailand) 300 000. **C4R** : débit 701 Ventes de produits finis (SONÉVRAL Thailand) 3 000 000 ; crédit 601 Achats stockés – matières premières et fournitures (SONÉVRAL) 3 000 000. Aucun moteur ni aucune membrane en stock : aucune marge à éliminer.
- **C5** : débit 401 Fournisseurs (SONÉVRAL) 260 000 ; crédit 411 Clients (AMPLÉRIS) 260 000. **C5R** : débit 701 Ventes de produits finis (AMPLÉRIS) 2 200 000 ; crédit 601 Achats stockés (SONÉVRAL) 2 200 000.
- **C8 – Dividendes** : ils proviennent de résultats déjà compris dans les réserves consolidées (AMPLÉRIS) ou dans la valeur d'équivalence (ESTRADEL) ; les 105 000 € reçus (45 000 + 60 000) sont retirés du résultat de SONÉVRAL et reclassés dans ses réserves ; aucun effet d'impôt (hypothèse de l'annexe 1.8) [V F04 R14 ; IAS 28 § 10].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.SONEVRAL | C8 – Bilan : résultat SONÉVRAL | 105 000 | |
| RSV.SONEVRAL | Réserves SONÉVRAL | | 105 000 |
| 7611 | C8R – Revenus des titres de participation (SONÉVRAL) | 105 000 | |
| RES_CR | Résultat | | 105 000 |

- **Non éliminés** : les ventes de SONÉVRAL à ESTRADEL (1 500 000 €) et la créance sur ESTRADEL (180 000 €) : les comptes d'une entreprise associée ne sont pas cumulés, il n'y a rien à éliminer en face ; seule la quote-part de la marge interne l'est [S F03 § 36.1].

**Réponses tolérées** : titres ESTRADEL diminués de la marge nette (22 500), sans impôt différé actif distinct, sans perte de points ; marge descendante imputée au résultat de SONÉVRAL plutôt qu'à la quote-part, si le montant est juste (0,25 pt perdu).

**Erreurs fréquentes** : marge d'AMPLÉRIS imputée au groupe seul ; marge sur ESTRADEL éliminée à 100 % (– 75 000) ; ventes à ESTRADEL éliminées ; dividendes éliminés pour 300 000 € (`JUR-G01`, `JUR-G04`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c), B94 ; IAS 12 § 24 | Élimination des profits internes ; attribution ; impôt différé actif | [V] ; imputation à la vendeuse : [S] | F04 R14, § 21.3 |
| IAS 28 § 10, 28 | Transactions d'aval avec une entreprise associée ; dividendes | [V] ; écritures : [S] | F03 § 15, § 36.1 |

---

### 1.11 a Contrepartie transférée, actif net identifiable et goodwill complet (3 pts)

**Contrepartie transférée (0,75 pt).** Elle est évaluée à la juste valeur à la date d'acquisition, y compris les **parts de capitaux propres émises par l'acquéreur** ; pour des actions cotées, la juste valeur est le cours de bourse de cette date [V IFRS 3 § 37 ; S F05 § 12] : 2 400 000 + 50 000 × 24 = **3 600 000 €**, dont augmentation de capital 50 000 × 2 = 100 000 € et prime d'émission 50 000 × 22 = 1 100 000 €, comme dans les comptes individuels : aucun retraitement.

**Actif net identifiable au 01/07/2026 (1 pt).**

| Éléments | Montant |
|---|---:|
| Capitaux propres d'ÉCHOLÈNE (300 000 + 1 300 000 + 200 000) | 1 800 000 |
| Logiciel de simulation, à la juste valeur | + 800 000 |
| Carnet de commandes, à la juste valeur | + 120 000 |
| Impôt différé passif ((800 000 + 120 000) × 25 % ; bases fiscales nulles) | – 230 000 |
| **Actif net identifiable à la juste valeur** | **2 490 000** |

Le logiciel développé en interne et le carnet de commandes (contrats signés avec des clients) sont des actifs identifiables de l'entreprise acquise, comptabilisés séparément du goodwill même si elle ne les avait pas comptabilisés [V IFRS 3 § 13, 18 ; F03 § 29.2 ; S F05 § 14] ; ils donnent lieu à un impôt différé passif [V IFRS 3 § 24 ; IAS 12 § 15 ; F05 § 2]. Le résultat du premier semestre fait partie des capitaux propres acquis.

**Goodwill complet (0,75 pt).** PNC évaluées à leur **juste valeur** (manuel, point 5) : 850 000 € [V IFRS 3 § 19 ; F05 § 2]. Goodwill = 3 600 000 + 850 000 – 2 490 000 = **1 960 000 €** [V § 32 ; F05 § 2.1], dont :
- part du groupe : 3 600 000 – 80 % × 2 490 000 = **1 608 000 €** ;
- part des PNC : 850 000 – 20 % × 2 490 000 = **352 000 €**.

**Frais et suivi (0,5 pt).** Les frais d'acquisition (90 000 €) sont des **charges** de la période, déjà comptabilisées par SONÉVRAL : aucun retraitement, ils n'entrent pas dans le goodwill [V IFRS 3 § 53 ; F05 § 2]. Le goodwill **n'est pas amorti** ; il fait l'objet d'un examen annuel, dont le calcul n'est pas au programme ; aucune perte de valeur en 2026 (manuel, point 5) [V F05 § 2].

**Réponses tolérées** : goodwill partiel (1 608 000 €) présenté en complément du goodwill complet ; actifs identifiés présentés nets d'impôt (690 000).

**Erreurs fréquentes** : actions évaluées à leur nominal (contrepartie 2 500 000) ; frais ajoutés au coût (règle du règlement ANC) ; impôt différé oublié (goodwill 1 730 000) ; PNC à la quote-part d'actif net (498 000) malgré le choix du groupe (`JUR-G02`, `JUR-G04`).

### 1.11 b Actifs identifiés, amortissements et élimination des titres (2,5 pts)

**C9 – Bilan d'ÉCHOLÈNE retraité – Actifs identifiés au 01/07/2026** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 205 | Logiciel de simulation (juste valeur) | 800 000 | |
| 208 | Autres immobilisations incorporelles – carnet de commandes | 120 000 | |
| IDP | Impôt différé passif (920 000 × 25 %) | | 230 000 |
| RSV.ECHOLENE | Réserves ÉCHOLÈNE – écarts d'évaluation nets | | 690 000 |

**Amortissements de 2026 (0,75 pt).** Logiciel : 800 000 / 5 × 6/12 = 80 000 € ; carnet de commandes, entièrement exécuté : 120 000 € ; total 200 000 €, impôt différé passif repris 50 000 €, **résultat – 150 000 €**.

**C10 – Bilan**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.ECHOLENE | Résultat ÉCHOLÈNE (200 000 × 75 %) | 150 000 | |
| IDP | Impôt différé passif repris (200 000 × 25 %) | 50 000 | |
| 2805 | Amortissements du logiciel | | 80 000 |
| 2808 | Amortissements des autres immobilisations incorporelles – carnet de commandes | | 120 000 |

**C10R – Compte de résultat** : débit 68111 Dotations aux amortissements des immobilisations incorporelles 200 000 ; crédit CH_ID 50 000 ; crédit RES_CR 150 000.

**C11 – Bilan – Élimination des titres ÉCHOLÈNE à la date d'acquisition** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.ECHOLENE | Capital ÉCHOLÈNE | 300 000 | |
| RSV.ECHOLENE | Réserves au 01/07/2026, écarts d'évaluation nets compris (1 300 000 + 690 000) | 1 990 000 | |
| RST.ECHOLENE | Résultat du premier semestre 2026, acquis | 200 000 | |
| EA | Goodwill complet | 1 960 000 | |
| 261.SONEVRAL | Titres de participation ÉCHOLÈNE | | 3 600 000 |
| RSV_M | PNC à la juste valeur au 01/07/2026 | | 850 000 |

**Résultat retraité d'ÉCHOLÈNE (0,5 pt).** Seul le résultat postérieur au 01/07/2026 entre dans le résultat consolidé [V IFRS 10 B88 ; F05 § 13] : 400 000 – 150 000 = **250 000 €**, dont 200 000 € pour le groupe et 50 000 € pour les PNC (partage : question 1.12 a).

**Réponses tolérées** : C9 et C11 réunies en une écriture ; amortissement du carnet de commandes étalé sur la durée des contrats si ceux-ci sont dits exécutés au 31/12/2026 (même montant).

**Erreurs fréquentes** : logiciel amorti sur une année pleine (160 000) ; résultat annuel (600 000) partagé ; élimination faite sur les capitaux propres de clôture ; PNC inscrites pour 498 000 € (goodwill partiel) (`JUR-F03`, `JUR-F04`, `JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 18, 19, 24, 32, 37, 53 | Actifs identifiables ; PNC à la juste valeur ; goodwill ; contrepartie en actions ; frais | [V] | F05 § 2, § 2.1, § 12 ; F03 § 29.2 |
| IAS 12 § 15 ; IFRS 10 B88 | Impôt différé ; date d'entrée des produits et charges | [V] | F05 § 2, § 13 |
| Carnet de commandes | Relation contractuelle avec les clients, amortie à l'exécution | [S] | F05 § 14 |

---

### 1.12 a Partage d'AMPLÉRIS, de SONÉVRAL Thailand et d'ÉCHOLÈNE (3 pts)

**AMPLÉRIS (1,25 pt).** Capitaux propres retraités : capital 1 000 000 ; réserves 2 400 000 + 60 000 (C1) = **2 460 000** ; résultat 600 000 – 6 000 (C1) – 30 000 (C6) = **564 000**. Titres souscrits au pair à la création : aucun goodwill.

| | Total | Groupe (45 %) | PNC (55 %) |
|---|---:|---:|---:|
| Capital et réserves | 3 460 000 | 1 557 000 | 1 903 000 |
| Titres éliminés | | – 450 000 | – |
| **Réserves** | | **1 107 000** | **1 903 000** |
| **Résultat** | 564 000 | **253 800** | **310 200** |
| PNC au 31/12/2026 | | | **2 213 200** |

**C13 – Bilan**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.AMPLERIS | Capital AMPLÉRIS | 1 000 000 | |
| RSV.AMPLERIS | Réserves AMPLÉRIS retraitées | 2 460 000 | |
| RST.AMPLERIS | Résultat AMPLÉRIS retraité | 564 000 | |
| 261.SONEVRAL | Titres de participation AMPLÉRIS | | 450 000 |
| RSV_G | Réserves consolidées – part du groupe | | 1 107 000 |
| RST_G | Résultat consolidé – part du groupe | | 253 800 |
| RSV_M | PNC – réserves | | 1 903 000 |
| RST_M | PNC – résultat | | 310 200 |

**SONÉVRAL Thailand (0,5 pt).** Capitaux propres convertis : capital 500 000 ; réserves 208 618 ; résultat 61 382 (écart compris) ; titres 500 000 (souscription au même cours de 37,50) : réserves du groupe 208 618 €, résultat 61 382 €, aucune PNC, aucun écart de conversion en capitaux propres.

**C14 – Bilan** : débit CAP_ELIM.THAI 500 000, RSV.THAI 208 618, RST.THAI 61 382 ; crédit 261.SONEVRAL 500 000, RSV_G 208 618, RST_G 61 382.

**ÉCHOLÈNE (1,25 pt).** Après C9 à C11, il reste le résultat retraité du second semestre, partagé 80 / 20.

**C12 – Bilan**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.ECHOLENE | Résultat du second semestre retraité (400 000 – 150 000) | 250 000 | |
| RST_G | Résultat consolidé – part du groupe (80 %) | | 200 000 |
| RST_M | PNC – résultat (20 %) | | 50 000 |

Réserves du groupe : 80 % × 2 490 000 – 3 600 000 = – 1 608 000 €, compensées par la part du groupe dans le goodwill (1 608 000 €) : contribution nulle aux réserves consolidées l'année de l'entrée. PNC au 31/12/2026 : 20 % × 2 490 000 + 352 000 + 50 000 = **900 000 €** (juste valeur d'entrée 850 000 + résultat 50 000).

**Réponses tolérées** : partage présenté sous forme de tableaux sans écritures (0,5 pt perdu) ; PNC d'ÉCHOLÈNE présentées en trois composantes (498 000, 352 000, 50 000).

**Erreurs fréquentes** : AMPLÉRIS partagée 60 / 40 (option comptée dans l'intérêt) ; dérogatoires laissés en capitaux propres ; marge montante imputée au seul groupe ; part des PNC dans le goodwill oubliée (PNC 548 000) (`JUR-G03`, `JUR-G04`).

### 1.12 b Mise en équivalence d'ESTRADEL (1,5 pt)

| | ESTRADEL (30 %) |
|---|---:|
| Capitaux propres au 31/12/2026 (1 600 000 – 200 000 + 500 000) | 1 900 000 |
| Quote-part (30 %) | 570 000 |
| Marge interne éliminée (question 1.10, C7) | – 30 000 |
| **Titres mis en équivalence** | **540 000** |
| Titres (souscrits au pair, sans écart) | 120 000 |
| **Quote-part du résultat** (30 % × 500 000 – 22 500) | **127 500** |
| **Réserves** (30 % × 1 400 000 – 120 000) | **300 000** |

Valeur d'équivalence, quote-part et réserves : 1 pt. La participation est comptabilisée au coût, augmentée de la quote-part du résultat et diminuée des distributions reçues (dividende de 60 000 €, déjà sorti des capitaux propres d'ESTRADEL) [V IAS 28 § 3, 10 ; F05 § 4 ; F03 § 15]. Conformément au manuel (point 6), la marge éliminée (30 000 €) diminue les titres et l'impôt différé actif (7 500 €, C7) figure à l'actif ; la quote-part du résultat est présentée nette d'impôt : l'impôt différé actif de 7 500 € est la contrepartie, au bilan, de la part d'impôt comprise dans l'élimination de 22 500 €.

**Réponse tolérée, sans perte de points** : titres diminués de la marge nette (570 000 – 22 500 = 547 500 €), sans impôt différé actif distinct ; capitaux propres et résultat identiques.

**C15 – Bilan et C15R** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | C15 – Titres mis en équivalence ESTRADEL (30 % × 1 900 000) | 570 000 | |
| 261.SONEVRAL | Titres de participation ESTRADEL | | 120 000 |
| RSV_G | Réserves consolidées – part du groupe | | 300 000 |
| RST_G | Résultat consolidé – part du groupe (30 % × 500 000) | | 150 000 |
| RES_CR | C15R – Résultat | 150 000 | |
| QP_MEE | Quote-part du résultat net des entreprises associées | | 150 000 |

**Erreurs fréquentes** : ESTRADEL intégrée ligne à ligne ; dividende de 60 000 € ajouté à la valeur d'équivalence ; marge oubliée (quote-part 150 000) (`JUR-G03`).

### 1.12 c Capitaux propres consolidés au 31/12/2026 (1,5 pt)

**Barème** : capitaux propres attribuables aux propriétaires (capital, primes, réserves, résultat) 0,75 pt ; PNC, dont leur résultat, et résultat de l'ensemble 0,75 pt.

**SONÉVRAL retraitée** : réserves 24 200 000 + 105 000 (C8) = **24 305 000 €** ; résultat 5 200 000 – 105 000 (C8) – 20 100 (C2) + 73 273 (C3) = **5 148 173 €**.

| Société | Réserves consolidées | Résultat part du groupe | PNC | dont résultat des PNC |
|---|---:|---:|---:|---:|
| SONÉVRAL (retraitée) | 24 305 000 | 5 148 173 | – | – |
| AMPLÉRIS | 1 107 000 | 253 800 | 2 213 200 | 310 200 |
| SONÉVRAL Thailand | 208 618 | 61 382 | – | – |
| ÉCHOLÈNE (goodwill du groupe compris) | 0 | 200 000 | 900 000 | 50 000 |
| ESTRADEL (marge comprise) | 300 000 | 127 500 | – | – |
| **Total** | **25 920 618** | **5 790 855** | **3 113 200** | **360 200** |

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital (celui de SONÉVRAL) | 4 900 000 |
| Primes d'émission | 1 100 000 |
| Réserves consolidées | 25 920 618 |
| Résultat attribuable aux propriétaires de SONÉVRAL | 5 790 855 |
| **Capitaux propres attribuables aux propriétaires de SONÉVRAL** | **37 711 473** |
| Participations ne donnant pas le contrôle (dont résultat 360 200) | 3 113 200 |
| **Total des capitaux propres** | **40 824 673** |

**Résultat net de l'ensemble consolidé** : 5 790 855 + 360 200 = **6 151 055 €** (5 148 173 + 564 000 + 61 382 + 250 000 + 127 500).

**Contrôle (non noté).** Capitaux propres individuels de SONÉVRAL, d'AMPLÉRIS et d'ÉCHOLÈNE (35 400 000 + 4 072 000 + 2 200 000 = 41 672 000) + actif net converti de SONÉVRAL Thailand (770 000) – impôt différé des dérogatoires (18 000) – location nette (20 100) + emprunt net (73 273) – marge d'AMPLÉRIS nette (30 000) – marge sur ESTRADEL nette (22 500) + actifs identifiés d'ÉCHOLÈNE nets après amortissement (540 000) + goodwill (1 960 000) – titres éliminés (500 000 + 450 000 + 3 600 000 + 120 000 = 4 670 000) + valeur d'équivalence d'ESTRADEL avant la marge (570 000) = **40 824 673 €**.

**Réponses tolérées** : réserves et résultat présentés sur une seule ligne (31 711 473 €) ; primes regroupées avec le capital (6 000 000 €).

**Erreurs fréquentes** : PNC présentées hors des capitaux propres (présentation du règlement ANC) ; capital des filiales ajouté à celui de SONÉVRAL ; prime d'émission oubliée ; part des PNC dans le goodwill oubliée (`JUR-G04`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86, B94 | Élimination des titres ; PNC dans les capitaux propres ; attribution du résultat | [V] | F05 § 3 ; F03 § 21.2 |
| IAS 28 § 3, 10, 28 | Mise en équivalence ; distributions ; résultats internes | [V] | F05 § 4 ; F03 § 15, § 36.1 |

---

### 1.13 Résultat par action (3 pts)

**Obligation (0,5 pt).** La norme sur le résultat par action s'applique aux états consolidés d'un groupe dont la mère a des actions ordinaires négociées sur un marché public : c'est le cas de SONÉVRAL (Euronext Paris) ; l'information est donnée sur la base consolidée [V IAS 33 § 2, 4 ; F14 § 5].

**Résultat de base (1 pt).** Numérateur : résultat attribuable aux porteurs d'actions ordinaires de la société mère, **5 790 855 €** (et non le résultat de l'ensemble, 6 151 055 €) [V IAS 33 § 9, 10, 12]. Dénominateur : nombre moyen pondéré d'actions en circulation ; les 50 000 actions remises aux vendeurs d'ÉCHOLÈNE comptent à partir de leur émission [V § 19 à 21] : 2 400 000 + 50 000 × 6/12 = **2 425 000** actions. **Résultat de base par action : 5 790 855 / 2 425 000 = 2,39 €**.

**Résultat dilué (1 pt).** Les options de souscription sont des actions ordinaires potentielles ; le produit de leur exercice est supposé encaissé au **cours moyen** de la période (méthode du rachat d'actions) : seules les actions « émises sans contrepartie » s'ajoutent [V § 45, 46 ; F14 § 5]. Prix d'exercice (18 €) inférieur au cours moyen (24 €) : options **dilutives**. Actions ajoutées : 60 000 × (1 – 18 / 24) = **15 000** (60 000 actions émises pour 1 080 000 €, qui permettraient d'en racheter 45 000 au cours moyen). Numérateur inchangé. **Résultat dilué par action : 5 790 855 / (2 425 000 + 15 000) = 5 790 855 / 2 440 000 = 2,37 €**.

**Présentation (0,5 pt).** Le résultat de base et le résultat dilué par action sont présentés **dans l'état du résultat net et des autres éléments du résultat global**, pour le résultat attribuable aux porteurs d'actions ordinaires de la mère (et pour celui des activités poursuivies), pour chaque période présentée ; les notes donnent les numérateurs, les dénominateurs et leur rapprochement [V § 66, 67, 70 ; F14 § 5].

**Réponses tolérées** : nombre moyen calculé en jours (même arrondi : 2,39 € et 2,37 €) ; résultat dilué présenté avec les 60 000 options et la mention du rachat (même résultat).

**Erreurs fréquentes** : résultat de l'ensemble au numérateur (2,54 €) ; 2 450 000 actions au dénominateur (2,36 €) ; 60 000 actions ajoutées au lieu de 15 000 (2,33 €) (`JUR-F02`, `JUR-F07`).

**Références normatives (1.13)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 33 § 2, 4, 9, 10, 12, 19 à 21 | Champ ; résultat de base ; nombre moyen pondéré | [V] | F14 § 5 |
| IAS 33 § 45, 46, 66, 67, 70 | Options ; méthode du rachat d'actions ; présentation | [V] | F14 § 5 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption, effets, comparaison avec un achat d'actions, absorbante et contrôle, texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Valeurs d'échange, parité exacte, actions à émettre selon les deux propositions | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.3 Soulte des deux propositions, plafond légal, conséquences, équivalence, réponse à Mme MORVELLE | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 3,5 |
| 2.4 Répartition du capital après l'opération, comparaison, équité pour la famille MORVELLE | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2 |
| 2.5 Contrôle distinct, fusion à l'envers, valeur comptable, détention directe | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2,5 |
| 2.6 Régime de faveur : conditions, KAFÉLIO, engagements de MORVELLE | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.7 Apports aux valeurs comptables, dérogatoires, prime de fusion | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2,5 |
| 2.8 a) MORVELLE : capital, prime, soulte, prise en charge du patrimoine | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 2 |
| 2.8 b) KAFÉLIO : transmission, droits des associés, règlement | `1.3.a` | 1,5 |
| 2.9 Dérogatoires, frais, dette réciproque ; prime finale | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.10 Note aux deux dirigeants | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1,5 |
| **Total** | | **25** |

---

### 2.1 Fusion-absorption, effets et contrôle (2 pts)

- *Fusion-absorption et ses effets (0,75 pt).* MORVELLE, société existante, reçoit tout le patrimoine de KAFÉLIO [V C. com. L. 236-1, al. 1, F01 § 1]. KAFÉLIO est **dissoute sans liquidation** : son patrimoine passe à MORVELLE **à titre universel**, dans l'état où il se trouve le 30 avril 2027 [V C. com. L. 236-3, I, F01 § 1]. Les machines à café installées chez les clients, les véhicules, les stocks, les créances et la trésorerie deviennent ceux de MORVELLE ; l'emprunt de 900 000 €, les fournisseurs et les dettes sociales et fiscales deviennent ses dettes, sans qu'il faille les céder un par un. MORVELLE **augmente son capital** : BASGAL Participations et le fonds régional reçoivent des actions MORVELLE et une soulte en espèces, et **deviennent associés de MORVELLE** [V L. 236-1, al. 3, et L. 236-3, I]. KAFÉLIO disparaît ; M. BASTERGUE et Mme GALVORET restent associés, par BASGAL Participations, de la société réunie.
- *Différence avec un achat des actions (0,5 pt).* Si MORVELLE achetait les 50 000 actions KAFÉLIO, elle devrait payer leur valeur en trésorerie, soit environ **9 250 000 €**, plus de trois fois sa propre valeur (3 000 000 €) ; KAFÉLIO subsisterait comme **filiale**, avec son propre patrimoine ; ses associés vendraient et sortiraient de l'entreprise, sans recevoir d'actions MORVELLE, et le capital de MORVELLE ne changerait pas. La fusion, au contraire, réunit les deux patrimoines dans une seule société et rémunère les associés de KAFÉLIO par des actions MORVELLE, la trésorerie ne servant qu'à la soulte (250 000 €, 2.3).
- *Absorbante et contrôle (0,5 pt).* Non : le rôle juridique d'absorbante ne dit pas qui prend le contrôle. Le PCG désigne l'**initiatrice** par la prise de contrôle, non par le rôle juridique ni par la taille des sociétés [V PCG art. 730-1 et 742-2, F01 § 1 et § 2.2]. Ici, MORVELLE est choisie pour des raisons pratiques (marque, certifications et bail restent dans la même personne morale), mais les associés de KAFÉLIO détiendront 75 % de son capital et BASGAL Participations 60 % (2.4) : c'est l'actionnaire de KAFÉLIO qui prend le contrôle de MORVELLE, et non l'inverse (2.5).
- *Texte comptable (0,25 pt).* L'opération est enregistrée dans les comptes individuels des deux sociétés selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui régit les fusions [V PCG art. 710-1 et 710-2, F01 § 1]. Les aspects juridiques du traité n'entrent pas dans la mission.

---

### 2.2 Valeurs d'échange, parité et actions à émettre (3 pts)

- *Valeurs unitaires (0,5 pt).* MORVELLE : 3 000 000 / 100 000 = **30 €** ; KAFÉLIO : 9 250 000 / 50 000 = **185 €** [V méthode du corrigé du sujet zéro, F01 § 4].
- *Parité exacte (0,5 pt).* 185 / 30 = **37 / 6**, soit 6,1667 actions MORVELLE pour une action KAFÉLIO (37 actions MORVELLE pour 6 actions KAFÉLIO).
- *Pourquoi elle ne peut pas être appliquée telle quelle (0,5 pt).* 50 000 × 37 / 6 = **308 333,33 actions** : on ne peut émettre une fraction d'action. Chaque associé devrait apporter un multiple de 6 actions KAFÉLIO : BASGAL Participations (40 000 actions, soit 6 666 lots et 4 actions) et le fonds régional (10 000 actions, soit 1 666 lots et 4 actions) garderaient des rompus. Les dirigeants retiennent donc une **parité simple**, complétée par une soulte en espèces.
- *Proposition de Mme MORVELLE (0,5 pt).* 50 000 × 5 = **250 000 actions** MORVELLE ; augmentation de capital : 250 000 × 10 = **2 500 000 €**.
- *Proposition de M. BASTERGUE (1 pt).* 50 000 × 6 = **300 000 actions** MORVELLE (0,5) ; augmentation de capital : 300 000 × 10 = **3 000 000 €**, le capital de MORVELLE passant de 1 000 000 € à **4 000 000 €** (400 000 actions) (0,5) [V F01 § 4].

---

### 2.3 Soulte, plafond légal et réponse à Mme MORVELLE (3,5 pts)

- *Soulte de la proposition de Mme MORVELLE (0,5 pt).* Par action KAFÉLIO : 185 – 5 × 30 = **35 €** ; au total : 50 000 × 35 = **1 750 000 €**.
- *Contrainte légale (0,75 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 250 000 × 10 = **250 000 €**. 1 750 000 € > 250 000 € : la soulte représente 70 % du nominal des actions attribuées, sept fois le plafond. Cette proposition est **illégale** et ne peut être retenue ; avec 5 actions, la soulte ne pourrait dépasser 250 000 / 50 000 = **5 €** par action KAFÉLIO. Le plafond se calcule sur le nominal des actions MORVELLE remises, non sur les actions KAFÉLIO.
- *Conséquences d'une soulte au-delà du plafond (0,5 pt).* Outre son illégalité, l'opération ne serait plus une **fusion au sens fiscal**, qui suppose une soulte ne dépassant pas 10 % de la valeur nominale des titres attribués [V CGI art. 210-0 A, I, 1° a, F02 § 1] : le régime de faveur ne s'appliquerait pas. KAFÉLIO relèverait du droit commun, assimilé à une cessation d'entreprise : imposition immédiate de son dernier résultat, de ses plus-values latentes (la valeur de 9 250 000 € dépasse de **4 650 000 €** son actif net comptable de 4 600 000 €, du fait de sa clientèle et de ses contrats) et de ses amortissements dérogatoires (120 000 €) [V BOI-IS-FUS-10-10-20 § 10 et 20, F02 § 2].
- *Soulte de la proposition de M. BASTERGUE (0,5 pt).* Par action KAFÉLIO : 185 – 6 × 30 = **5 €** ; au total : 50 000 × 5 = **250 000 €**. Plafond : 10 % × 300 000 × 10 = **300 000 €** ; 250 000 € ≤ 300 000 € : la soulte est **légale**.
- *Même rémunération (0,5 pt).* Par action KAFÉLIO, les associés reçoivent 5 × 30 + 35 = **185 €** dans la première proposition et 6 × 30 + 5 = **185 €** dans la seconde, soit la valeur de leur action ; au total, 9 250 000 € dans les deux cas (7 500 000 + 1 750 000, ou 9 000 000 + 250 000). Les deux propositions sont équitables ; elles ne diffèrent que par la part payée en actions et en espèces [V F01 § 4, équité].
- *Réponse à Mme MORVELLE (0,75 pt).* Sa proposition n'est **pas possible** : la soulte excède le plafond légal. La ramener à 5 € par action sans émettre d'actions de plus ne paierait aux associés de KAFÉLIO que 5 × 30 + 5 = 155 € par action, au lieu de 185 € : l'échange deviendrait inéquitable, au profit de la famille MORVELLE, et exposerait l'opération à la remise en cause du régime de faveur pour transfert de valeur [V BOI-IS-FUS-30-20 § 20 et 30, F02 § 1]. La seule voie légale et équitable est d'**ajuster la parité** en remettant une action de plus par action KAFÉLIO, ce qui relève aussi le plafond (il dépend du nombre d'actions attribuées) et réduit la soulte à 5 € : c'est la proposition de M. BASTERGUE. Sept actions sans soulte donneraient 210 € par action KAFÉLIO, au détriment cette fois de la famille MORVELLE. Enfin, la proposition de Mme MORVELLE ne lui donnerait qu'une part un peu plus forte (28,57 % au lieu de 25 %, 2.4), sans lui rendre le contrôle, et obligerait MORVELLE à verser 1 750 000 € au lieu de 250 000 €.

---

### 2.4 Répartition du capital après l'opération et équité (2 pts)

- *Répartition après l'opération (1 pt).*

| Associé | Actions MORVELLE avant | Actions reçues | Actions après | Part du capital et des voix |
|---|---:|---:|---:|---:|
| Famille MORVELLE | 100 000 | – | 100 000 | **25,00 %** |
| BASGAL Participations (40 000 × 6) | – | 240 000 | 240 000 | **60,00 %** |
| Fonds régional (10 000 × 6) | – | 60 000 | 60 000 | **15,00 %** |
| **Total** | **100 000** | **300 000** | **400 000** | **100 %** |

  Les associés de KAFÉLIO détiennent ensemble 300 000 actions sur 400 000, soit **75 %** ; la famille MORVELLE passe de 100 % à **25 %**. BASGAL Participations reçoit en outre 40 000 × 5 = 200 000 € de soulte et le fonds régional 50 000 €.
- *Comparaison avec la proposition de Mme MORVELLE (0,5 pt).* 250 000 actions émises, 350 000 au total : famille MORVELLE 100 000 / 350 000 = **28,57 %** ; BASGAL Participations 200 000 / 350 000 = **57,14 %** ; fonds régional 50 000 / 350 000 = **14,29 %** ; associés de KAFÉLIO **71,43 %**. Dans les deux cas, BASGAL Participations détient seule la majorité des voix et la famille MORVELLE devient minoritaire.
- *Équité pour la famille MORVELLE (0,5 pt).* Après l'opération, MORVELLE vaut 3 000 000 + 9 250 000 – 250 000 (soulte versée) = **12 000 000 €** pour 400 000 actions, soit **30 €** par action : les 100 000 actions de la famille valent toujours **3 000 000 €**. La parité ne transfère aucune valeur d'un groupe d'associés à l'autre (dans la proposition de Mme MORVELLE : 10 500 000 / 350 000 = 30 € également). La famille perd le contrôle, mais pas de valeur.

---

### 2.5 Contrôle, sens de la fusion et base d'évaluation (2,5 pts)

- *Situation de contrôle (0,75 pt).* Aucune des deux sociétés ne détient d'actions de l'autre et elles ne sont pas sous le contrôle d'une même entité (annexe 2.1). MORVELLE est détenue par des personnes physiques, KAFÉLIO par BASGAL Participations (80 %) et par le fonds régional : le contrôle des personnes physiques n'est pas pris en compte et aucun lien de contrôle n'existe entre les deux sociétés. L'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1 et IR 3, F01 § 2.1 et § 2.2 ; annexe 2.6].
- *Sens (0,75 pt).* L'actionnaire principal de KAFÉLIO est une **personne morale**, BASGAL Participations, qui reçoit 60 % des actions et des voix de MORVELLE (2.4) : elle **prend le contrôle exclusif de l'absorbante**. La fusion est **à l'envers** : MORVELLE, l'absorbante, est la cible ; KAFÉLIO, avec son actionnaire, est l'initiatrice [V art. 742-2, F01 § 2.2 ; annexe du recueil, 3e cas, p. 412-413]. La famille MORVELLE, personne physique, n'a pas de contrôle à conserver au sens du PCG.
- *Base d'évaluation et rôle des valeurs (0,5 pt).* Sous contrôle distinct, une fusion à l'envers est évaluée à la **valeur comptable** [V art. 743-1, cas (3), F01 § 2.3] : MORVELLE reprend chaque actif et chaque passif pour sa valeur dans les comptes de KAFÉLIO [V art. 744-2, F01 § 3.2]. Les actifs de la cible (MORVELLE) ne figurent pas au traité et ceux de l'initiatrice n'ont pas à être réévalués. L'actif net comptable apporté (4 600 000 €, 2.7) suffit à libérer l'augmentation de capital (3 000 000 €) et la soulte : l'exception de l'actif net insuffisant ne joue pas [V art. 743-3, F01 § 2.4]. Les valeurs de 3 000 000 € et de 9 250 000 € servent seulement à la **parité** et à la soulte ; elles ne sont pas comptabilisées [V art. 740-1, F01 § 1].
- *Sens avec la proposition de Mme MORVELLE (0,5 pt).* Avec 5 actions par action KAFÉLIO, BASGAL Participations aurait reçu 200 000 actions sur 350 000, soit **57,14 %** des voix (2.4) : plus de la moitié, elle aurait pris de même le contrôle exclusif de MORVELLE. La fusion aurait été **à l'envers** et évaluée à la **valeur comptable** [V art. 742-2 et 743-1, F01 § 2.2 et § 2.3] : le choix entre les deux propositions, qui change la parité et la soulte, ne change ni le sens ni la base d'évaluation. Pour mémoire, la holding est déterminante : si les deux fondateurs détenaient directement leurs actions, la fusion entre deux sociétés contrôlées directement par des personnes physiques serait réputée réalisée à l'endroit, et chaque élément apporté serait inscrit à sa valeur réelle [V IR 3 sous l'art. 741-1 ; annexe du recueil, 1er cas, p. 411-412 ; F01 § 2.2] (non noté).

---

### 2.6 Régime fiscal de faveur (2,5 pts)

- *Conditions (0,5 pt).* Les deux sociétés relèvent de l'IS [V CGI art. 210 C-1, F02 § 1]. KAFÉLIO transmet l'ensemble de son patrimoine, au moment de sa dissolution sans liquidation, à une société préexistante, contre des actions de celle-ci et une **soulte de 250 000 € qui ne dépasse pas 10 % de la valeur nominale des actions attribuées** (300 000 €) : c'est une fusion au sens fiscal [V CGI art. 210-0 A, I, 1° a, F02 § 1]. Le motif économique (réunion de la torréfaction, de la distribution et de la maintenance) écarte la présomption de fraude ou d'évasion fiscales [V même art., III]. Le régime s'applique sans agrément, l'acte comportant les engagements de MORVELLE [V BOI-IS-FUS-10-10-10 § 10 et 20, F02 § 1].
- *Conséquences pour KAFÉLIO (1 pt).* Les plus-values latentes sur les éléments apportés (pour l'essentiel la clientèle et les contrats non inscrits au bilan ; écart global de 4 650 000 € entre la valeur de KAFÉLIO et son actif net comptable) **ne sont pas imposées** [V CGI art. 210 A-1, F02 § 2] (0,25). Son **résultat du 1er janvier au 30 avril 2027** (400 000 €) est imposé immédiatement : l'IS correspondant figure dans ses dettes fiscales, reprises par MORVELLE [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] (0,25). Les dépréciations des stocks et des créances ne sont imposables que si elles deviennent sans objet [V 210 A-2] (0,25). Les **amortissements dérogatoires** (120 000 €) ne sont pas imposés : leur reprise peut être déduite, à condition qu'ils soient reconstitués chez MORVELLE et réintégrés dans les mêmes conditions [V BOI-IS-FUS-30-20 § 10, F02 § 2] (0,25).
- *Engagements de MORVELLE (1 pt).* Reprendre à son passif les provisions dont l'imposition est différée : les dépréciations, reprises avec les apports, et les **amortissements dérogatoires**, reconstitués (2.9) et réintégrés comme KAFÉLIO l'aurait fait, au rythme de l'amortissement des machines [V CGI art. 210 A-3 a, F02 § 4] (0,5) ; calculer les plus-values de cession future des éléments non amortissables, comme la clientèle reçue, d'après leur valeur fiscale chez KAFÉLIO [V 210 A-3 c] ; inscrire les stocks à leur valeur fiscale chez KAFÉLIO, ici égale à leur valeur comptable [V 210 A-3 e] (0,25). À la valeur comptable, aucune plus-value n'est constatée sur les biens amortissables : **rien à réintégrer** au titre du 210 A-3 d ; MORVELLE poursuit l'amortissement des machines et des véhicules sur les valeurs d'origine de KAFÉLIO [V F02 § 4, F01 § 3.2] (0,25).

---

### 2.7 Apports et prime de fusion (2,5 pts)

- *Composition et actif net apporté (1,5 pt).* À la valeur comptable, MORVELLE reprend les valeurs brutes, les amortissements et les dépréciations de KAFÉLIO [V art. 744-2, F01 § 3.2] :

| Éléments apportés | Valeur brute | Amortissements et dépréciations | Valeur d'apport |
|---|---:|---:|---:|
| Machines à café louées ou prêtées aux clients | 5 200 000 | 2 000 000 | 3 200 000 |
| Véhicules des techniciens de maintenance | 600 000 | 240 000 | 360 000 |
| Stocks de café | 540 000 | 20 000 | 520 000 |
| Stocks de pièces détachées | 320 000 | 20 000 | 300 000 |
| Clients | 1 250 000 | 30 000 | 1 220 000 |
| Disponibilités | 800 000 | | 800 000 |
| Total de l'actif apporté | 8 710 000 | 2 310 000 | 6 400 000 |
| Dettes prises en charge (emprunt 900 000, fournisseurs 520 000, dettes sociales 140 000, dettes fiscales 240 000) | | | – 1 800 000 |
| **Actif net apporté** | | | **4 600 000** |

  L'actif net apporté égale les capitaux propres de KAFÉLIO : 1 000 000 + 100 000 + 2 980 000 + 400 000 + 120 000 = 4 600 000 €. La clientèle et les contrats ne sont pas apportés pour une valeur. Barème : tableau (0,75), reprise des valeurs brutes, amortissements et dépréciations (0,5), égalité avec les capitaux propres (0,25).
- *Amortissements dérogatoires (0,5 pt).* Ce sont des **provisions réglementées**, classées dans les **capitaux propres** de KAFÉLIO, non des dettes [V PCG art. 214-8 et 313-1, F01 § 8] : ils **ne sont pas déduits** de l'actif net apporté et n'apparaissent pas dans l'écriture de prise en charge des apports. MORVELLE les **reconstitue** ensuite par prélèvement sur la prime de fusion (2.9). La dette de 45 000 € envers MORVELLE reste comprise dans les fournisseurs apportés : elle s'éteint après la réalisation (2.9).
- *Prime de fusion (0,5 pt).* 4 600 000 – 3 000 000 (augmentation de capital) – 250 000 (soulte) = **1 350 000 €** [V F01 § 4]. Aucune action n'étant détenue entre les deux sociétés, tout l'actif net est rémunéré : il n'y a ni boni ni mali.

---

### 2.8 Écritures de base au 30 avril 2027 (3,5 pts)

**a) Chez MORVELLE (2 pts)**

**F1 — Augmentation de capital, prime et soulte (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (actif net apporté) | 4 600 000 | |
| 101 Capital (300 000 actions × 10 €) | | 3 000 000 |
| 1042 Primes de fusion | | 1 350 000 |
| 512 Banques (soulte : 50 000 × 5 €) | | 250 000 |

**F2 — Prise en charge du patrimoine de KAFÉLIO aux valeurs comptables (1,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 2154 Matériels industriels (machines à café louées ou prêtées aux clients) | 5 200 000 | |
| 2182 Matériel de transport (véhicules des techniciens) | 600 000 | |
| 37 Stocks de marchandises (café) | 540 000 | |
| 32 Autres approvisionnements (pièces détachées) | 320 000 | |
| 411 Clients | 1 250 000 | |
| 512 Banques | 800 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | | 2 000 000 |
| 2818 Amortissements des autres immobilisations corporelles (véhicules) | | 240 000 |
| 397 Dépréciations des stocks de marchandises | | 20 000 |
| 392 Dépréciations des autres approvisionnements | | 20 000 |
| 491 Dépréciations des comptes de clients | | 30 000 |
| 164 Emprunts auprès des établissements de crédit | | 900 000 |
| 401 Fournisseurs | | 520 000 |
| 43 Sécurité sociale et autres organismes sociaux (dettes sociales) | | 140 000 |
| 44 État et autres collectivités publiques (dettes fiscales) | | 240 000 |
| 4561 Associés – Comptes d'apport en société | | 4 600 000 |
| **Totaux** | **8 710 000** | **8 710 000** |

Barème F2 : actifs aux valeurs brutes (0,25), amortissements et dépréciations repris (0,5), dettes (0,25), crédit de 4561 pour l'actif net et équilibre (0,25). Pas d'amortissements dérogatoires dans cette écriture (2.7).

**b) Chez KAFÉLIO (1,5 pt)**

**F3 — Transmission de l'actif et du passif à MORVELLE (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs – MORVELLE, créance née de l'apport | 4 600 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 2 000 000 | |
| 2818 Amortissements des autres immobilisations corporelles | 240 000 | |
| 397 Dépréciations des stocks de marchandises | 20 000 | |
| 392 Dépréciations des autres approvisionnements | 20 000 | |
| 491 Dépréciations des comptes de clients | 30 000 | |
| 164 Emprunts auprès des établissements de crédit | 900 000 | |
| 401 Fournisseurs | 520 000 | |
| 43 Sécurité sociale et autres organismes sociaux | 140 000 | |
| 44 État et autres collectivités publiques | 240 000 | |
| 2154 Matériels industriels | | 5 200 000 |
| 2182 Matériel de transport | | 600 000 |
| 37 Stocks de marchandises | | 540 000 |
| 32 Autres approvisionnements | | 320 000 |
| 411 Clients | | 1 250 000 |
| 512 Banques | | 800 000 |
| **Totaux** | **8 710 000** | **8 710 000** |

KAFÉLIO transmet ses éléments pour leur valeur comptable : aucun résultat de fusion n'apparaît dans ses comptes.

**F4 — Droits des associés sur l'actif net transmis (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 1 000 000 | |
| 1061 Réserve légale | 100 000 | |
| 1068 Autres réserves | 2 980 000 | |
| 120 Résultat de l'exercice – bénéfice (01/01 au 30/04/2027) | 400 000 | |
| 145 Amortissements dérogatoires | 120 000 | |
| 456 Associés – Opérations sur le capital (BASGAL Participations, 80 %) | | 3 680 000 |
| 456 Associés – Opérations sur le capital (fonds régional, 20 %) | | 920 000 |
| **Totaux** | **4 600 000** | **4 600 000** |

**F5 — Règlement des droits des associés (0,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (BASGAL Participations : 240 000 actions MORVELLE et 200 000 € de soulte) | 3 680 000 | |
| 456 Associés – Opérations sur le capital (fonds régional : 60 000 actions MORVELLE et 50 000 € de soulte) | 920 000 | |
| 467 Divers comptes débiteurs – MORVELLE, créance née de l'apport | | 4 600 000 |

MORVELLE remet directement aux associés de KAFÉLIO les actions nouvelles et la soulte : tous les comptes de KAFÉLIO sont soldés.

---

### 2.9 Écritures complémentaires et prime finale (2 pts)

**F6 — Reconstitution des amortissements dérogatoires (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion | 120 000 | |
| 145 Amortissements dérogatoires | | 120 000 |

Engagement du régime de faveur : MORVELLE reprend les dérogatoires de KAFÉLIO pour les réintégrer dans les mêmes conditions ; compris dans l'actif net apporté, donc dans la prime, ils sont reconstitués par prélèvement sur celle-ci [V corrigé du sujet zéro, Q 2.6 ; BOI-IS-FUS-30-20 § 10, F01 § 8 ; convention de l'annexe 2.7].

**F7 — Frais de fusion imputés sur la prime (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (80 000 × 75 %) | 60 000 | |
| 444 État – Impôts sur les bénéfices (80 000 × 25 %) | 20 000 | |
| 44566 TVA sur autres biens et services (80 000 × 20 %) | 16 000 | |
| 512 Banques | | 96 000 |

Les frais de fusion peuvent être imputés sur la prime de fusion [V PCG art. 212-9, F01 § 7] ; ils le sont pour leur montant net d'impôt, l'économie d'impôt de 20 000 € venant en déduction de l'IS de MORVELLE (annexe 2.7) [V avis CU CNC n° 2000-D, recueil p. 103, F01 § 7].

**F8 — Créance et dette réciproques (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 401 Fournisseurs (dette de KAFÉLIO envers MORVELLE, reçue avec les apports) | 45 000 | |
| 411 Clients (créance de MORVELLE sur KAFÉLIO) | | 45 000 |

MORVELLE est devenue à la fois créancière et débitrice de la même somme : la créance et la dette s'éteignent par **confusion** [V C. civ. art. 1349, F01 § 8]. L'écriture ne change ni l'actif net apporté ni la prime.

- *Prime de fusion finale (0,25 pt).*

| Mouvement | Montant |
|---|---:|
| Prime de fusion (F1) | 1 350 000 |
| Reconstitution des amortissements dérogatoires (F6) | – 120 000 |
| Frais nets d'impôt (F7) | – 60 000 |
| **Prime de fusion finale** | **1 170 000** |

---

### 2.10 Note à Mme MORVELLE et à M. BASTERGUE (1,5 pt)

**Capitaux propres de MORVELLE (0,75 pt)**

| Poste | 30/04/2027, avant | Effet de l'opération | 30/04/2027, après |
|---|---:|---:|---:|
| Capital (actions de 10 €) | 1 000 000 | + 3 000 000 | 4 000 000 |
| Primes de fusion | 0 | + 1 170 000 | 1 170 000 |
| Réserve légale | 100 000 | | 100 000 |
| Autres réserves | 650 000 | | 650 000 |
| Résultat du 1er janvier au 30 avril 2027 | 150 000 | | 150 000 |
| Amortissements dérogatoires | 0 | + 120 000 | 120 000 |
| **Capitaux propres** | **1 900 000** | **+ 4 290 000** | **6 190 000** |

Rapprochement : 4 600 000 (actif net reçu) – 250 000 (soulte) – 60 000 (frais nets d'impôt) = **+ 4 290 000 €**. Le résultat de KAFÉLIO du 1er janvier au 30 avril 2027 (400 000 €) entre dans la prime, non dans le résultat de MORVELLE.

**Répartition du capital et conséquences (0,75 pt)**
- *Associés.* Le capital compte 400 000 actions : BASGAL Participations **60 %**, fonds régional **15 %**, famille MORVELLE **25 %**. La famille MORVELLE devient minoritaire : les décisions qui se prennent à la majorité des voix dépendront de BASGAL Participations. La valeur de ses actions est inchangée (30 € par action, 2.4). Les associés de KAFÉLIO reçoivent 250 000 € de soulte et des actions d'une société qui réunit les deux activités.
- *Créanciers de KAFÉLIO.* Leur débiteur est désormais MORVELLE, qui a repris l'emprunt de 900 000 €, les fournisseurs (475 000 € après l'extinction de la dette envers MORVELLE) et les dettes sociales et fiscales ; ils ont pour gage un patrimoine plus large et des capitaux propres de 6 190 000 €.
- *Banque de MORVELLE.* Le bilan de MORVELLE change de taille : elle supporte l'emprunt de KAFÉLIO et encaisse sa trésorerie (800 000 €), diminuée de la soulte (250 000 €) et des frais (96 000 €, dont 16 000 € de TVA récupérable et 20 000 € d'économie d'impôt à venir). Ses capitaux propres passent de 1 900 000 € à 6 190 000 €, ce qui améliore son autonomie financière ; la banque suivra aussi le changement d'actionnaire majoritaire.

---

### Réponses tolérées
- **2.1** : effets présentés sans l'inventaire des éléments transmis, si la transmission universelle, la dissolution sans liquidation et l'entrée des associés de KAFÉLIO au capital de MORVELLE sont citées : item accordé.
- **2.2** : parité exacte donnée en décimal (6,1667) ; rompus calculés globalement (308 333 actions et un tiers d'action payé en espèces) : accordé si la conclusion est juste.
- **2.3** : conséquence fiscale d'une soulte excessive présentée sans le chiffrage des plus-values latentes : 0,25 sur 0,5 ; réponse à Mme MORVELLE qui propose d'émettre 6 actions et de ramener la soulte à 5 €, sans l'argument de l'équité : 0,5 sur 0,75 ; relèvement du nominal des actions MORVELLE par incorporation de réserves évoqué pour relever le plafond : accepté, sans point supplémentaire, si le candidat voit que la voie est fermée (il faudrait un nominal de 70 €, supérieur à la valeur de l'action, 30 €, et 6 000 000 € de réserves, que MORVELLE n'a pas).
- **2.4** : pourcentages arrondis à une décimale (28,6 % / 57,1 % / 14,3 %).
- **2.5** : sens établi par la prise de contrôle des « associés de KAFÉLIO » (75 %) sans mention de la personne morale : 0,25 sur 0,75 pour le sens ; dernière partie traitée par le seul pourcentage de l'ensemble des associés de KAFÉLIO (71,43 %) : 0,25 sur 0,5.
- **2.6** : engagements présentés sous forme de liste complète (a à e) sans application au cas : 0,5 sur 1.
- **2.7** : dettes fiscales et sociales regroupées ; actif net calculé par les capitaux propres de KAFÉLIO, avec la composition présentée en valeurs nettes : item « tableau » accordé pour moitié.
- **2.8** : F1 présentée sans la soulte, puis 4561 / 512 pour 250 000 € ; machines en 2183 ou 218 (libellé cohérent) ; pièces détachées en 321 ou 322 ; dettes sociales en 431 ; F4 et F5 réunies ; soulte inscrite chez MORVELLE en dette envers les associés de KAFÉLIO puis payée, si le compte est cohérent.
- **2.9** : TVA des frais non traitée (1042 60 000, 444 20 000 / 512 80 000) : accordée.
- **2.10** : toute présentation exacte et cohérente des capitaux propres.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : calculée sans déduire la soulte (1 600 000 €), sur la valeur réelle de KAFÉLIO (9 250 000 €) ou avec les 9 250 000 € inscrits en apports.
- `JUR-R03` Reconstitution des amortissements dérogatoires oubliée ; ou dérogatoires déduits de l'actif net apporté **et** reconstitués ensuite (double prélèvement sur la prime).
- `JUR-R05` Adaptation insuffisante : valeur réelle retenue parce que les sociétés n'ont aucun lien ou parce que les valeurs réelles sont connues ; fusion jugée à l'endroit parce que MORVELLE est l'absorbante ; plafond de la soulte calculé sur le nominal des actions KAFÉLIO (10 % × 1 000 000 = 100 000 €).
- `JUR-F04` F2 et F3 non vérifiées (égalité des débits et des crédits).
- `JUR-F07` Annexes mal exploitées : holding des fondateurs ignorée, dette de 45 000 € envers MORVELLE laissée dans les dettes après l'opération, frais imputés pour leur montant brut.
- Propres au cas : immobilisations reprises pour leur valeur nette sans leurs amortissements ; proposition de Mme MORVELLE jugée légale parce qu'elle est équitable ; parité exacte appliquée avec émission de fractions d'actions ; répartition du capital calculée sur les 100 000 actions d'avant l'opération.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I) ; PCG art. 710-1, 710-2, 730-1, 740-1 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, initiatrice désignée par la prise de contrôle, parité calculée sur les valeurs fournies | [V] L. 236-1 et L. 236-3 relus le 02/01/2027 ; PCG p. 81-82 | F01 § 1 et § 4 |
| PCG art. 741-1 et son IR 3, 742-2, 743-1, 743-3, 744-2 ; annexe du recueil ANC, opérations sous le contrôle de personnes physiques, 1er et 3e cas | Contrôle distinct apprécié entre personnes morales, fusion à l'envers quand la personne morale actionnaire de l'absorbée prend le contrôle de l'absorbante, fusion réputée à l'endroit entre sociétés contrôlées directement par des personnes physiques, valeur comptable, actif net suffisant | [V] p. 82-85 ; recueil p. 390 et 411-413 | F01 § 2 et § 3 |
| Reprise des valeurs brutes, amortissements et dépréciations | Composition des apports à la valeur comptable | [V] BOI-IS-FUS-10-20-40-20 § 170-180 | F01 § 3.2 |
| PCG art. 214-8, 313-1 ; corrigé du sujet zéro | Provisions réglementées comprises dans l'actif net apporté, reconstituées par prélèvement sur la prime | [V] | F01 § 8 |
| CGI art. 210 C-1, 210-0 A (I 1° a et III), 210 A-1, 210 A-2 et 210 A-3 ; BOI-IS-FUS-10-10-10 § 10 et 20 ; BOI-IS-FUS-10-10-20 § 10 et 20 ; BOI-IS-FUS-10-20-30 § 210 et 330 ; BOI-IS-FUS-30-20 § 10, 20 et 30 | Définition fiscale de la fusion et limite de la soulte, droit commun, plus-values non imposées, résultat de la période imposé, dérogatoires reconstitués, engagements, transferts de valeur | [V] | F02 § 1, § 2 et § 4 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D (recueil p. 103) | Frais de fusion imputés sur la prime, nets d'impôt | [V] | F01 § 7 |
| C. civ. art. 1349 | Extinction par confusion de la créance et de la dette réciproques | [V] | F01 § 8 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Instances, contrôle de l'activité, formation continue et assurance des deux professions | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Seuils ; décision collective ; six exercices ; second commissaire aux comptes | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Choix et paramétrage du logiciel : autorévision ; réponse ; apport possible | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative aux procédures analytiques ; marges ; attentes ; suite | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile au titre de la vérification ; mission légale | `3.1.e` Mise en cause de la responsabilité | 1 |
| 3.6 Audit légal et contractuel, externe et interne ; certification | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Droit de communication ; informations des tiers ; confirmation refusée ; autres procédures | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Cycle achats-fournisseurs : risques et assertions ; risque inhérent et lié au contrôle ; seuil | `3.2.c` Approche par les risques | 2,5 |
| 3.9 Procédures ; factures non parvenues ; écriture ; incidences ; montant non vérifié | `3.2.d` Démarche d'audit | 4 |
| 3.10 Certification avec réserve pour limitation ; impossibilité de certifier | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Norme volontaire ; ISSB, EFRAG, ESRS, GRI ; interopérabilité ; réponse au client | `3.3.a` Contexte et normes de durabilité | 3 |
| 3.12 Double matérialité ; transport, producteurs, pertes ; connectivité avec les comptes | `3.3.b` Principes de construction du reporting | 3,5 |
| 3.13 Objectifs ; assurance limitée ; axes de la mission légale ; indépendance | `3.4.a` Objectifs de la mission et nature de l'assurance | 1,5 |
| 3.14 Procédures ; part locale et distance moyenne recalculées ; importance des écarts | `3.4.b` Démarche | 2,5 |
| 3.15 Avis de non-conformité ; réserve insuffisante ; correction ; comparaison avec l'opinion | `3.4.c` Portée des avis | 1,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 « Qui vérifie la qualité de votre travail ? » (1,5 pt)

| | Expert-comptable (département d'expertise comptable) | Commissaire aux comptes (département d'audit) |
|---|---|---|
| **Instances** (0,25 pt) | **Ordre des experts-comptables** : conseils régionaux, qui tiennent le tableau et **ont seuls qualité pour surveiller l'exercice de la profession** dans leur circonscription ; conseil national [V ord. 45-2138 art. 1, 28, 31, 33] | **H2A**, autorité publique indépendante : inscription, normes, orientations de la formation continue, cadre des contrôles, enquêtes, sanctions ; **CNCC** et **compagnies régionales**, qui représentent la profession et concourent à sa surveillance [V L. 820-1 I, L. 821-12] |
| **Contrôle de l'activité** (0,5 pt) | Surveillance de l'exercice par le conseil régional de l'ordre [V ord. art. 31] ; l'ordre n'a aucune compétence sur la mission de commissaire aux comptes [S, F09 § 28] | Contrôles réalisés par la H2A ou, hors entités d'intérêt public, par délégation à la **CNCC** [V L. 820-14] ; **au moins tous les six ans**, selon une analyse des risques : missions sélectionnées (indépendance, conformité aux normes, ressources, honoraires), contrôle de qualité interne du cabinet, prestations fournies aux entités certifiées [V R. 820-45 I, R. 820-49 I] ; dossiers conservés six ans à la disposition des contrôleurs [V R. 820-42] |
| **Formation continue** (0,25 pt) | Obligation de formation continue suivie par l'ordre [S, F09 § 30] | **Obligatoire** pour tout inscrit ; formation particulière après trois ans sans mission ni formation ; suivi par la H2A ou par délégation à la CNCC [V L. 821-24 ; L. 820-1 II] |
| **Assurance** (0,5 pt) | **Assurance obligatoire** de la responsabilité civile professionnelle [V ord. art. 17 al. 1] ; garantie minimale de 500 000 € par sinistre et de 1 000 000 € par année d'assurance et par assuré ; attestation annuelle [V décret 2012-432 art. 135, 138] | **Assurance obligatoire** de la responsabilité civile professionnelle de tout inscrit, dans les limites fixées par arrêté ; elle s'applique à la **société** de commissaires aux comptes, sans préjudice de celle des associés [V R. 821-85, R. 821-109] |

**« Qui paierait ? »** : ARVÉLANGE, société d'exercice, répond des fautes commises dans chacune de ses activités, la responsabilité personnelle du professionnel qui a exécuté les travaux subsistant [V ord. art. 12 al. 3 ; L. 821-37 al. 1] ; les dommages-intérêts sont pris en charge par l'assurance propre à chaque profession, dans la limite des garanties. Chaque département relève de ses instances, de ses contrôles et de son assurance : l'exercice des deux métiers dans un même cabinet ne les confond pas.

**Réponses tolérées**
- Une réponse qui ne donne pas les montants de garantie de l'assurance de l'expert-comptable : points complets si l'obligation est indiquée.

**Erreurs fréquentes**
- Attribuer à l'ordre des experts-comptables le contrôle de la mission de commissaire aux comptes, ou à la CNCC un pouvoir de sanction (`JUR-A01`).
- Confondre le contrôle de l'activité du cabinet avec l'audit de FRUVALDE (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Ord. 45-2138 art. 1, 12, 17, 28, 31, 33 ; décret 2012-432 art. 135, 138 | Instances, surveillance, assurance de l'expert-comptable | [V] (relus le 22/10/2026) ; formation continue de l'expert-comptable : [S] | F09 § 2.2, § 7.1, § 30 |
| C. com. L. 820-1, L. 820-14, L. 821-12, L. 821-24, L. 821-37, R. 820-42, R. 820-45, R. 820-49, R. 821-85, R. 821-109 | Instances, contrôles, formation continue, assurance du commissaire aux comptes | [V] | F09 § 3.2, § 28, § 30, § 31, § 38 |

### 3.2 La désignation d'ARVÉLANGE et le second commissaire aux comptes (1,5 pt)

**L'obligation (0,5 pt)**
- Une SNC est **tenue** de désigner au moins un commissaire aux comptes si elle dépasse, **à la clôture de l'exercice**, deux des trois seuils : total du bilan **5 000 000 €**, chiffre d'affaires hors taxes **10 000 000 €**, **cinquante** salariés en moyenne [V L. 221-9 al. 2 ; D. 221-5 al. 1].

| Clôture | Total du bilan | Chiffre d'affaires HT | Salariés | Critères dépassés |
|---|---:|---:|---:|---:|
| 31/12/2024 | 8 600 000 | 33 900 000 | 98 | 3 |
| 31/12/2025 | 8 900 000 | 35 600 000 | 104 | 3 |

- À la clôture de 2025, les trois critères sont dépassés : la désignation est **obligatoire**. À l'expiration du mandat précédent, l'obligation n'aurait cessé que si deux critères n'avaient pas été dépassés en 2024 et en 2025 [V D. 221-5 al. 2] : ce n'est pas le cas.

**La décision collective du 22/06/2026 (0,5 pt)**
- **Organe** : les associés nomment les commissaires aux comptes par décision collective, dans les formes de L. 221-6 [V L. 221-9 al. 1 ; L. 821-40 I] ; les statuts fixent la majorité à plus de la moitié du capital (hypothèse) : la holding (70 %) pouvait décider seule, malgré le vote contraire de la coopérative.
- **Durée** : désignation imposée par la loi, donc **six exercices** (2026 à 2031), les fonctions expirant après la décision collective qui statuera sur les comptes de 2031 [V L. 821-44 al. 1] ; la limitation à trois exercices n'est ouverte qu'aux désignations volontaires [V L. 821-46]. Aucun suppléant n'est requis, ARVÉLANGE étant une société à plusieurs associés [V L. 821-40 I al. 3].

**La demande de la coopérative (0,5 pt)**
- **Aucune obligation** d'un second commissaire aux comptes : deux commissaires aux comptes ne sont imposés qu'aux entités astreintes à publier des comptes consolidés [V L. 821-41 al. 1] ; FRUVALDE n'en établit pas.
- Les associés **peuvent** en désigner un second, par une décision collective prise à la majorité statutaire [V L. 221-9 al. 1 ; S, F09 § 30] : la coopérative, minoritaire, ne peut l'imposer ni choisir seule la personne.
- La demande motivée d'associés qui **oblige** la société à désigner un commissaire aux comptes suppose qu'ils représentent **au moins le tiers du capital** [V L. 221-9 al. 4] : en tout état de cause, avec 30 %, la coopérative n'atteint pas ce seuil, « près d'un tiers » ne suffit pas. Sa seule voie est de convaincre la holding.

**Réponses tolérées**
- Une réponse qui ajoute qu'un second commissaire aux comptes désigné volontairement pourrait l'être pour trois exercices : sans points supplémentaires.

**Erreurs fréquentes**
- Retenir d'anciens seuils ou exiger trois critères (`JUR-A01`).
- Admettre la demande de la coopérative au motif qu'elle est associée, ou lui appliquer le seuil d'un dixième du capital (`JUR-A01`).
- Comparer les seuils sans chiffres (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 221-6, L. 221-9, D. 221-5, L. 821-40 I, L. 821-41, L. 821-44, L. 821-46 | Seuils ; fin de l'obligation ; décision collective ; durée ; second commissaire aux comptes ; tiers du capital | [V] (L. 221-6, L. 221-9, D. 221-5 et L. 821-41 relus le 02/01/2027) ; majorité : hypothèse | F09 § 3.4, § 3.5, § 11, § 30, § 57 |

### 3.3 Choisir et paramétrer le logiciel des achats (1,5 pt)

**Analyse (0,75 pt)**
- FRUVALDE n'est pas une entité d'intérêt public : aucune liste fermée de services interdits, mais le commissaire aux comptes ne peut accepter ou **poursuivre** sa mission de certification s'il existe un **risque d'autorévision** sans mesure de sauvegarde appropriée [V L. 821-28 IV ; code de déontologie art. 5 II, 19 I 2°].
- Le logiciel enregistrera les réceptions et l'origine des lots, rapprochera les factures, produira les **factures non parvenues** et **valorisera les stocks** : ce sont les données des achats, des dettes fournisseurs et des stocks que le cabinet auditera à partir de 2027, et celles de la part locale qu'il vérifie. Les règles de paramétrage proposées (rapprochement, factures non parvenues, origine) touchent précisément les risques relevés en 2026 (questions 3.8 et 3.14) : le cabinet se prononcerait sur des éléments résultant de **prestations fournies par la société à laquelle il appartient** [V code de déontologie art. 5 II ; S, F10 § 22].
- Aucune sauvegarde n'est suffisante : confier la prestation au département d'expertise comptable, c'est toujours ARVÉLANGE qui la fournit ; aux yeux d'un tiers objectif, raisonnable et informé, l'impartialité du cabinet serait compromise [V A. 821-55 § 11, § 23-30].

**Réponse (0,5 pt)** : ARVÉLANGE **refuse** la prestation par écrit et documente son analyse [V A. 821-55 § 41-43] ; FRUVALDE choisit et paramètre son logiciel avec l'éditeur ou un autre conseil. Si le cabinet acceptait, il devrait renoncer à poursuivre sa mission de certification [V code de déontologie art. 5 III ; L. 821-28 IV].

**Ce que le cabinet peut apporter (0,25 pt)** : communiquer au gérant, dans le cadre de sa mission, ses **constats sur les procédures** (absence de liste des réceptions non facturées depuis le 15/09/2026, origine renseignée par défaut), sans concevoir lui-même les solutions [V L. 821-63 I] ; puis examiner, lors de l'audit de 2027, la migration et les contrôles du nouveau logiciel, qui relèveront de FRUVALDE.

**Réponses tolérées**
- Une analyse qui ajoute le risque d'immixtion dans la gestion (choix d'un outil de l'entité) : points complets.

**Erreurs fréquentes**
- Accepter en confiant la prestation à une autre équipe ou en la limitant à la formation des utilisateurs (`JUR-A03`).
- Appliquer une liste de services interdits propre aux entités d'intérêt public (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-28 IV, L. 821-63 I ; code de déontologie art. 5 II-III, 19 I 2° ; A. 821-55 § 11, § 23-30, § 41-43 | Autorévision hors EIP ; sauvegardes ; refus ; communication des constats | [V] ; application au choix et au paramétrage d'un logiciel : [S] | F10 § 5, § 12, § 17, § 22, § 49 ; F11 § 5 |

### 3.4 La norme relative aux procédures analytiques (1,5 pt)

**La norme et ses principes (0,5 pt)**
- Norme pertinente : la NEP relative aux **procédures analytiques**. Elles consistent à apprécier des informations financières à partir de leurs **corrélations** avec d'autres informations, ou avec des données antérieures, et à analyser les **variations significatives** ou les **tendances inattendues** [V NEP procédures analytiques § 04].
- Obligatoires lors de la prise de connaissance et de l'évaluation du risque, et lors de la revue de cohérence d'ensemble en fin d'audit ; facultatives comme **procédures de substance**, qui déterminent des **montants ou ratios attendus** et des **écarts jugés acceptables** [V § 05-08].
- Une variation significative ou une tendance inattendue conduit le commissaire aux comptes à **déterminer les procédures** pour l'élucider ; une explication de la direction se **corrobore** [V § 09 ; NEP éléments probants § 7].

**Calculs (0,75 pt)**

| Famille | Marge 2025 | Marge 2026 (provisoire) | Variation | Attente du coût 2026 | Coût comptabilisé | Écart | Rapport à l'écart acceptable |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fruits | 18,2 % | 18,0 % | − 0,2 pt | 15 000 000 × 81,8 % = 12 270 000 | 12 300 000 | + 30 000 | 0,60 |
| Légumes | 19,8 % | 20,0 % | + 0,2 pt | 20 500 000 × 80,2 % = 16 441 000 | 16 400 000 | − 41 000 | 0,82 |
| Quatrième gamme | 28,0 % | **31,4 %** | **+ 3,4 pts** | 2 500 000 × 72,0 % = **1 800 000** | 1 715 000 | **− 85 000** | **1,70** |

Exemple : marge 2025 de la quatrième gamme = (2 400 000 − 1 728 000) / 2 400 000 = 28,0 %. Les écarts des fruits et des légumes sont acceptables ; celui de la **quatrième gamme** dépasse l'écart acceptable de 50 000 € : le coût comptabilisé est **inférieur de 85 000 €** à l'attente.

**Suite donnée à l'explication du gérant (0,25 pt)** : l'explication (« meilleure négociation ») est **contredite** par les faits relevés : tarifs des ateliers inchangés, prix de vente qui suivent les prix d'achat. Le cabinet ne s'arrête pas à la demande du gérant : il oriente ses tests vers l'**exhaustivité** et la **séparation des exercices** des achats de quatrième gamme (réceptions de décembre, factures reçues en janvier, facturation au mois suivant, nouveau module sans liste des réceptions non facturées) ; ces tests révèlent les 85 000 € de la question 3.9.

**Réponses tolérées**
- Des taux de marge exprimés sur le coût, si la méthode est cohérente et la conclusion identique : 0,5 pt sur 0,75 pour les calculs.

**Erreurs fréquentes**
- Accepter l'explication de la direction sans la corroborer (`JUR-A05`).
- Conclure sur la marge globale (19,7 % puis 20,0 %), qui masque l'écart d'une famille (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 04-09 ; NEP éléments probants § 7 ; NEP procédures § 05 | Définition ; utilisations ; attente et écart acceptable ; élucidation ; corroboration | [V] ; application aux marges par famille : [S] | F11 § 6.1, § 6.2, § 18.1, § 59 |

### 3.5 « Pourrions-nous mettre votre cabinet en cause ? » (1 pt)

**Les conditions (0,5 pt)**
- Les commissaires aux comptes sont responsables, envers l'entité **et envers les tiers**, des conséquences dommageables des **fautes et négligences** commises **dans l'exercice de leur profession**, qui comprend les missions et les **prestations** : la vérification contractuelle est couverte [V L. 821-37 al. 1 ; L. 821-3 ; S, F09 § 32].
- La communauté de communes, tiers au contrat, devrait établir une **faute** du cabinet (par exemple une conclusion favorable sans vérifications suffisantes), un **préjudice** et un **lien de causalité** [S, F09 § 7.1]. Envers FRUVALDE, la responsabilité s'apprécie au regard des engagements de la lettre de mission.
- Ici : en novembre 2026, le cabinet n'avait rien vérifié ni émis ; la mention « vérifié par notre commissaire aux comptes » est le fait de FRUVALDE, responsable de ses informations ; le cabinet conclura défavorablement (question 3.15). Aucune faute ne lui est imputable. Il demande à FRUVALDE de retirer la mention, la lettre de mission ne lui permettant de faire état de la vérification qu'en publiant le rapport en entier.

**La distinction avec la mission légale (0,5 pt)**
- La certification des comptes est une **mission** confiée par la loi ; la vérification est une **prestation** définie par une lettre de mission [V L. 821-2 III-IV ; R. 821-195]. Le même régime de responsabilité civile s'applique aux deux, mais la faute s'apprécie au regard de l'**objet** et du **niveau d'assurance** de chacune : certification des comptes pris dans leur ensemble avec une assurance raisonnable ; conformité de deux informations à la note de méthode avec une assurance limitée [S].
- L'exonération prévue pour les informations ou divulgations de faits auxquelles le commissaire aux comptes procède en exécution de sa mission ou de sa prestation [V L. 821-37 al. 2] ne couvre pas une conclusion erronée ; le caractère volontaire de la vérification ne supprime pas sa responsabilité [S, F09 § 32].

**Réponses tolérées**
- Une réponse fondée sur la responsabilité délictuelle de droit commun envers la collectivité : points complets si les trois conditions sont appliquées.

**Erreurs fréquentes**
- Soutenir qu'une prestation volontaire n'engage pas la responsabilité du cabinet (`JUR-A01`).
- Conclure à la responsabilité du cabinet sans établir de faute (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 III-IV, L. 821-3, L. 821-37, R. 821-195 | Mission et prestation ; responsabilité envers l'entité et les tiers | [V] ; conditions de mise en cause : [S] | F09 § 7.1, § 32 ; F10 § 5 ; F13 § 11 |

### 3.6 Coopérative, auditeur interne et commissaire aux comptes (1,5 pt)

**Les notions (0,75 pt)**
- **Audit légal** : mission confiée au commissaire aux comptes par la loi, ici parce que FRUVALDE dépasse les seuils : **certification** que les comptes annuels sont réguliers et sincères et donnent une image fidèle, avec une **assurance raisonnable** qu'ils ne comportent pas d'anomalies significatives [V L. 821-2 III, L. 821-53 ; NEP principes § 04, § 08].
- **Audit contractuel** : audit demandé hors de toute obligation légale, défini par une lettre de mission ; fourni par un commissaire aux comptes, c'est une **prestation** (la norme de déontologie cite l'audit financier contractuel) [V A. 821-55 § 08 ; R. 821-195].
- **Audit externe** : réalisé par un professionnel **indépendant** de l'entité ; **audit interne** : fonction de l'entité, placée sous l'autorité de sa direction [S, F11 § 1.2].

**La proposition de la coopérative (0,25 pt)** : c'est un audit **contractuel** des achats auprès de ses adhérents, demandé par un associé et non par l'entité. Le cabinet devrait vérifier, avant de l'accepter, qu'il peut le réaliser en toute indépendance et **poursuivre** sa mission légale [V A. 821-55 § 15] ; il ne pourrait communiquer à la coopérative aucune information obtenue comme commissaire aux comptes de FRUVALDE, le secret professionnel s'y opposant [V L. 821-35 al. 1 ; application : S]. L'audit légal, lui, ne peut être orienté par un associé.

**Le projet du gérant (0,5 pt)**
- L'auditeur interne ne **remplace** pas le commissaire aux comptes : la désignation est imposée par la loi (question 3.2) ; un salarié, subordonné au gérant, n'est pas indépendant et ne certifie pas les comptes.
- Le commissaire aux comptes prend connaissance de l'audit interne et **peut utiliser ses travaux**, après les avoir appréciés ; il reste seul responsable de son opinion [V NEP audit interne § 1 ; S]. Un audit interne efficace peut réduire le **risque lié au contrôle** sur les achats (question 3.8), non supprimer l'audit légal.

**Réponses tolérées**
- Une réponse qui ajoute que l'audit interne porte aussi sur l'efficacité des opérations, au-delà des comptes : sans points supplémentaires.

**Erreurs fréquentes**
- Présenter l'audit interne comme une alternative à la certification (`JUR-A01`).
- Accepter l'audit de la coopérative sans examiner l'indépendance ni le secret (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 III-IV, L. 821-35, L. 821-53, R. 821-195 ; NEP principes § 04, § 08 ; A. 821-55 § 08, § 15 ; NEP audit interne § 1 | Audit légal et certification ; audit contractuel ; indépendance ; audit interne | [V] ; définitions de l'audit externe et interne : [S] | F11 § 1.2, § 13.2 ; F10 § 7, § 12 |

### 3.7 Le refus de M. ORBÉCOURT (1,5 pt)

**Les droits du commissaire aux comptes (0,5 pt)**
- À **toute époque**, il procède aux vérifications qu'il juge opportunes et se fait communiquer **sur place toutes les pièces utiles**, notamment les contrats, les livres et les documents comptables [V L. 821-60] : les courriels et réclamations échangés avec l'importateur, qui justifient le solde et les avoirs, en font partie. Le refus de les communiquer n'est pas opposable ; il peut constituer le délit d'obstacle, qui vise le dirigeant qui refuse la communication des pièces utiles [V L. 821-6 3°].
- Auprès des **tiers qui ont accompli des opérations pour le compte** de l'entité, il peut recueillir toutes informations utiles [V L. 821-61 al. 2]. L'importateur vend à FRUVALDE pour son propre compte : il n'est pas tenu de répondre, et la confirmation repose sur sa réponse volontaire [S, F11 § 29].
- La **demande de confirmation** est une déclaration adressée **directement** au commissaire aux comptes, qui en maîtrise la sélection, la rédaction, l'envoi et la réception ; pour un fournisseur, une confirmation **ouverte** (le tiers indique le solde, les factures et les avoirs) est adaptée à l'exhaustivité des dettes [V NEP confirmations § 4, § 9 ; S pour le choix de la forme].

**Le refus (0,5 pt)** : face à un refus de la direction, le commissaire aux comptes en **examine les motifs** ; s'ils sont valables, il met en œuvre des procédures alternatives ; sinon, il en tire les conséquences dans son rapport [V NEP confirmations § 10-12]. La crainte de troubler une négociation n'est pas un motif valable : la demande porte sur des soldes et des avoirs, et le cabinet peut la rédiger sans prendre parti sur le litige. Le cabinet explique par écrit les conséquences au gérant.

**Les autres procédures (0,5 pt)**
- Envisageables : examen des **relevés de compte** de l'importateur, des **règlements postérieurs** à la clôture, des **factures et avoirs reçus** en 2027, des **échanges** sur les lots refusés.
- Ici, aucune n'est possible : les relevés ne sont pas conservés, aucun règlement n'a eu lieu depuis le 01/12/2026, aucun accord sur les avoirs, et l'accès aux échanges est refusé. Le solde de **1 100 000 €** (5,79 fois le seuil) ne peut être vérifié : **limitation** de l'étendue des travaux (question 3.10).

**Réponses tolérées**
- Une réponse qui ne mentionne pas le délit d'obstacle : points complets si le droit de communication est présenté.

**Erreurs fréquentes**
- Accepter le refus sans examiner son motif, ou laisser l'entité envoyer la demande (`JUR-A05`).
- Présenter la confirmation comme un droit opposable à l'importateur (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-6 3°, L. 821-60, L. 821-61 al. 2 ; NEP confirmations § 4, § 9-12 | Communication des pièces ; obstacle ; informations des tiers ; confirmation ; refus | [V] ; qualification de l'importateur : [S] | F09 § 5 ; F11 § 2, § 6.3, § 13.3, § 29, § 32 |

### 3.8 Le cycle achats-fournisseurs : risques, assertions et seuil (2,5 pts)

**Risques et assertions (1,25 pt : 0,25 pt par risque relié à ses assertions et justifié par les annexes, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Livraisons de fin d'année non comptabilisées | Nouveau module depuis le 15/09/2026, sans liste des réceptions non facturées ; ateliers qui facturent au mois suivant ; marge de la quatrième gamme en hausse de 3,4 points | Exhaustivité et séparation des exercices (achats) ; exhaustivité des dettes |
| Avoirs pour litiges de qualité mal évalués ou non comptabilisés | Lots refusés, avoirs réclamés et contestés par l'importateur, enregistrés à leur réception | Mesure ; existence (avoirs à recevoir) ; séparation des exercices |
| Solde de l'importateur inexact | 1 100 000 €, règlements suspendus, relevés non conservés, confirmation refusée | Existence, exhaustivité et évaluation du solde ; droits et obligations |
| Achats enregistrés sans réception réelle ou à un prix erroné | Réceptions de nuit par une seule personne, prix de la commande saisi à la réception | Réalité ; mesure |
| Pertes de produits périssables | Environ 2 % des quantités reçues détruites ou données | Réalité des stocks ; mesure du coût d'achat des marchandises vendues |
| Origine des lots mal saisie | Origine renseignée par défaut depuis le 15/09/2026 | Sans incidence sur les comptes ; risque pour les informations publiées (partie B) |

**Risque inhérent et risque lié au contrôle (0,75 pt)**
- **Risque inhérent élevé** : volume de lots quotidiens, produits périssables, litiges de qualité fréquents, prix variables, **changement de logiciel** en cours d'exercice ; incitation à présenter une marge élevée auprès des associés [V NEP risques § 02].
- **Risque lié au contrôle élevé** depuis septembre : le module ne produit plus la liste qui permettait de rattacher les réceptions non facturées ; les avoirs ne sont suivis qu'à leur réception ; réception de nuit sans double contrôle [V NEP principes § 11].
- **Conséquence** : procédures de substance étendues sur la fin d'exercice, tests de détail sur les réceptions et confirmations, plutôt que confiance dans les procédures de l'entité [V NEP procédures § 03-13].

**Le seuil de signification (0,5 pt)**
- Montant au-delà duquel le jugement des utilisateurs est susceptible d'être influencé ; il relève du **jugement professionnel**, à partir de critères adaptés aux comptes et aux attentes des utilisateurs [V NEP caractère significatif § 6, § 10, § 17-18].
- **Justification** : négoce à marge faible, dont l'activité se lit dans le **chiffre d'affaires**, critère stable et peu manipulable ; les associés d'une SNC, imposés sur leur part de bénéfice et indéfiniment responsables, suivent aussi le résultat. 190 000 € = **0,5 %** du chiffre d'affaires (38 000 000 €), **9,0 %** du résultat provisoire (2 100 000 €), **2,0 %** du total du bilan (9 500 000 €) : le seuil reste cohérent avec le résultat [S, ordres de grandeur].

**Réponses tolérées**
- Une justification fondée sur le résultat, si elle est argumentée et compare le seuil aux autres critères : points complets.

**Erreurs fréquentes**
- Lister des risques génériques sans les rattacher aux annexes (`JUR-A05`).
- Citer une assertion sans la relier à un risque (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP risques § 02 ; NEP principes § 11 ; NEP procédures § 03-13 | Risque inhérent et lié au contrôle ; réponses | [V] ; application : [S] | F11 § 4.1, § 5 |
| NEP caractère significatif § 6, § 10, § 17-18 | Seuil ; critères | [V] ; ordres de grandeur : [S] | F11 § 4.2 |

### 3.9 Procédures, factures non parvenues et montant non vérifié (4 pts)

**Les procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Rapprochement des commandes, des bons de réception et des factures** sur un échantillon — *réalité et mesure des achats*.
- **Rapprochement des réceptions de fin décembre avec les factures reçues en janvier 2027** — *exhaustivité et séparation des exercices* ; il révèle les 85 000 €.
- **Procédures analytiques de substance** par famille (question 3.4) — *exhaustivité ; cohérence du coût d'achat des marchandises vendues*.
- **Revue des demandes d'avoirs et des lots refusés**, rapprochée des avoirs reçus après la clôture — *mesure ; avoirs à recevoir*.
- **Demandes de confirmation ouvertes** aux principaux fournisseurs — *existence et exhaustivité des dettes* ; refusée pour l'importateur.
- **Recherche de passifs non comptabilisés** : règlements de janvier et février 2027 — *exhaustivité des dettes*.
- **Observation de l'inventaire** et examen des pertes — *cohérence des quantités reçues, vendues, perdues et stockées*.

**L'anomalie des factures non parvenues (1,25 pt)**
- Les livraisons reçues en décembre 2026 sont des **charges de 2026** : à la clôture, le compte 408 est crédité, **taxes comprises**, des factures imputables à l'exercice et non parvenues, dont le montant est connu, par le débit des comptes de charges et de TVA concernés [V PCG art. 1214-40 ; comptes 607, 44586, 408]. Que les lots aient été vendus ou soient encore en stock, le coût d'achat des marchandises vendues est sous-évalué du même montant, le stock ayant été inventorié physiquement.

| Élément | Calcul | Résultat |
|---|---|---:|
| Achats non comptabilisés (HT) | constat | 85 000 |
| TVA déductible | 85 000 × 5,5 % | 4 675 |
| Dette fournisseurs TTC | 85 000 + 4 675 | **89 675** |
| Rapport au seuil | 85 000 / 190 000 | **0,45** |

- L'anomalie (résultat surévalué de 85 000 €, **4,0 %** du résultat provisoire) est **inférieure au seuil** ; elle n'est pas significative seule, mais le cabinet demande la correction de toutes les anomalies relevées, et elle explique l'écart de la quatrième gamme : la marge corrigée revient à 28,0 % [V NEP anomalies § 3, § 14].

**Écriture de correction (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 607 | Achats de marchandises | 85 000 | |
| | 44586 | Taxes sur le chiffre d'affaires sur factures non parvenues | 4 675 | |
| | 408 | Fournisseurs - Factures non parvenues | | 89 675 |

  Libellé : livraisons de quatrième gamme de décembre 2026, facturées le 31/01/2027 (écriture X1, équilibrée à 89 675 €).

**Incidences (0,5 pt)**

| Élément | Comptes provisoires | Comptes corrigés | Variation |
|---|---:|---:|---:|
| Achats de marchandises | 30 315 000 | **30 400 000** | + 85 000 |
| Résultat de l'exercice | 2 100 000 | **2 015 000** | − 85 000 |
| Dettes fournisseurs | 2 760 000 | **2 849 675** | + 89 675 |
| Total du bilan | 9 500 000 | **9 504 675** | + 4 675 |

  Aucun impôt à la charge de FRUVALDE (hypothèse) ; la part de bénéfice de chaque associé est réduite.

**Le montant non vérifié (0,5 pt)** : solde de l'importateur **1 100 000 €**, soit **5,79 fois** le seuil, **38,6 %** des dettes fournisseurs corrigées ; les avoirs éventuels, non chiffrés, s'y rattachent. L'incertitude porte sur un compte identifié et sur les achats et avoirs qui lui correspondent (6 840 000 € d'achats, 22,5 % du total).

**Réponses tolérées**
- Une écriture hors taxes sur le compte 408 (sans TVA) : 0,25 pt sur 0,5 pour l'écriture ; les incidences sur le résultat restent justes.

**Erreurs fréquentes**
- Corriger le stock au lieu des achats, alors que le stock a été inventorié (`JUR-F07`).
- Ignorer une anomalie inférieure au seuil qui explique un écart analytique (`JUR-A06`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 1214-40 ; liste des comptes du PCG 2026 (607, 44586, 408) | Factures non parvenues ; comptes | [V] | F11 § 36 |
| NEP anomalies § 3, § 14 ; NEP confirmations ; NEP procédures analytiques | Anomalie ; caractère significatif ; confirmations ; procédures analytiques | [V] ; application : [S] | F11 § 6.3, § 14.1, § 18.1, § 59 |

### 3.10 L'opinion (1,5 pt)

**Opinion (0,75 pt)**
- L'anomalie relevée a été **corrigée** dans les comptes arrêtés le 10/03/2027 ; aucune autre anomalie.
- Le cabinet n'a pu mettre en œuvre les procédures nécessaires sur le solde de l'importateur (1 100 000 €, 5,79 fois le seuil) : **limitation** significative. Ses incidences sont **clairement circonscrites** à un compte identifié, chiffré, et aux achats et avoirs qui s'y rattachent ; une réserve qui expose ce solde et son montant suffit à l'utilisateur pour fonder son jugement. Opinion : **certification avec réserve pour limitation** [V NEP rapport § 11 ; R. 821-180].
- Autres opinions écartées : pas de certification sans réserve (limitation significative) ; pas de réserve pour désaccord ni de refus de certifier, qui supposent une anomalie significative **non corrigée** [V NEP rapport § 09-13].

**Le rapport (0,25 pt)** : la partie « Fondement de l'opinion » expose le motif de la réserve : refus de la direction de laisser adresser une demande de confirmation à l'importateur et de communiquer les échanges avec lui, absence d'autre procédure possible, montant du solde ; ce motif est communiqué au préalable au gérant [V NEP rapport § 06, § 18].

**Impossibilité de certifier (0,5 pt)** : si les incidences des limitations **ne pouvaient être circonscrites** ou si une réserve ne suffisait pas : par exemple, un refus étendu à tous les fournisseurs, ou l'impossibilité de vérifier les réceptions de toute la période du nouveau module, qui commandent les achats, le coût d'achat des marchandises vendues, les stocks et le résultat [V NEP rapport § 14].

**Réponses tolérées**
- La mention que le cabinet informe le gérant de l'obstacle à ses vérifications : sans points supplémentaires.

**Erreurs fréquentes**
- Émettre une réserve pour désaccord au titre des 85 000 €, pourtant corrigés (`JUR-A02`).
- Conclure à une impossibilité de certifier dès qu'une limitation est significative (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 09-14, § 18 ; R. 821-180 | Réserve pour limitation ; fondement de l'opinion ; impossibilité de certifier | [V] | F11 § 8.1, § 8.2, § 46, § 59 |

---

### Partie B – Durabilité (12 points)

### 3.11 « Selon les normes de l'ISSB » (3 pts)

**Le rapport de FRUVALDE (0,75 pt)**
- FRUVALDE n'est pas soumise (hypothèse) : son rapport est **volontaire**. La norme volontaire, destinée aux entreprises de 1 000 salariés au plus, répond d'abord aux demandes de ses **partenaires commerciaux**, comme les collectivités et les groupes de restauration ; elle n'impose ni publication ni avis d'assurance [V norme volontaire § 1-4, § 20 ; règl. 2026/1560 consid. 5].
- Le rapport déclare l'option (**module de base**, appliqué en entier) et la base (**individuelle**) ; la part locale et la distance moyenne sont des **informations supplémentaires** propres à FRUVALDE, que la norme permet d'ajouter [V § 12-13, § 27].

**Le panorama des normes (1,5 pt)**

| Normalisateur | Normes | Perspective |
|---|---|---|
| **ISSB**, au sein de la Fondation IFRS | IFRS S1 (exigences générales) et IFRS S2 (climat), publiées en juin 2023 ; elles s'appliquent là où une juridiction les adopte ou les utilise, pour une **base commune mondiale** destinée aux marchés de capitaux | **Financière** : risques et opportunités qui affectent les flux de trésorerie, l'accès au financement ou le coût du capital ; utilisateurs : les investisseurs |
| **EFRAG** | Conseiller technique de la Commission européenne : il prépare les projets d'**ESRS**, adoptées par la Commission par actes délégués ; la **norme volontaire** pour les PME est issue de ses travaux, et il publie des orientations pour l'appliquer | **Double matérialité** (impact et financière) pour les ESRS ; la norme volontaire demande des informations dans ces deux perspectives |
| **GRI** | Normes universelles, sectorielles et thématiques | **Impact** sur l'économie, l'environnement et la population |

**L'interopérabilité (0,25 pt)** : déclaration commune EFRAG-GRI (fin août - début septembre 2023) : définitions et informations d'impact alignées ; guide d'interopérabilité de la Fondation IFRS et de l'EFRAG du 02/05/2024 : la matérialité financière des ESRS est alignée sur celle d'IFRS S1, forte convergence sur le climat. **GRI = impact, ISSB = financier, ESRS = double matérialité**.

**La réponse au client (0,5 pt)**
- Les normes de l'ISSB ne s'imposent pas à FRUVALDE : dans l'Union européenne, le référentiel des entreprises soumises est celui des ESRS, et FRUVALDE applique volontairement la norme volontaire [S, F12 § 41].
- FRUVALDE ne peut se dire conforme aux normes de l'ISSB que si elle en respecte **toutes** les exigences, conçues pour les investisseurs [S, F12 § 33]. Elle transmet son rapport et peut y ajouter, en les identifiant comme telles, les informations supplémentaires dont le client a besoin (par exemple sur les risques climatiques de ses approvisionnements), sans établir un second rapport [V norme volontaire § 12-13 ; S].

**Réponses tolérées**
- La mention de la TCFD, dont les recommandations sont reprises par les normes de l'ISSB : sans points supplémentaires.
- La mention de la limite des informations qu'une entreprise soumise peut exiger d'une PME de sa chaîne de valeur, applicable à compter des exercices ouverts en 2027 : sans points supplémentaires.

**Erreurs fréquentes**
- Présenter les normes de l'ISSB comme obligatoires en Europe, ou la norme volontaire comme imposant une vérification (`JUR-A01`).
- Confondre l'EFRAG, qui prépare les normes, et la Commission, qui les adopte (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. 2026/1560 consid. 5, annexe I § 1-5, § 12-13, § 20, § 27 | Norme volontaire ; destinataires ; informations supplémentaires ; base | [V] | F12 § 4, § 29, § 42, § 44 |
| Règl. 2026/1563 consid. 3 ; pages ifrs.org (02/05/2024, 12/06/2025), EFRAG et GRI (2023) | EFRAG ; ISSB ; GRI ; interopérabilité | [V] pour l'EFRAG et le guide de 2024 ; ISSB et GRI : [S] | F12 § 1, § 27, § 33, § 41, § 56 |

### 3.12 Double matérialité et connectivité (3,5 pts)

**La double matérialité (0,75 pt)**
- **Matérialité d'impact** : impacts positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement, à court, moyen ou long terme, liés à ses activités et à sa **chaîne de valeur** ; un impact négatif s'apprécie par sa **gravité** (ampleur, étendue, caractère irrémédiable) et, s'il est potentiel, par sa probabilité [V ESRS 1 (2026) § 39-40].
- **Matérialité financière** : effets financiers, actuels ou raisonnablement attendus, selon leur probabilité et leur ampleur ; les risques et opportunités naissent des impacts, des **dépendances** et d'autres facteurs [V § 47-48, § 50]. Une question est matérielle au titre de l'une, de l'autre ou des deux [V § 35]. La norme volontaire ne prévoit pas d'analyse de matérialité, mais vise ces deux perspectives [V norme volontaire § 10].

**Impacts, risques et opportunités de FRUVALDE (1,5 pt)** (analyse qualitative, sans notation)

| Question | Impacts (population, environnement) | Risques et opportunités (effets financiers) |
|---|---|---|
| Transport des produits | **Impact négatif** réel : émissions et pollution liées aux produits acheminés de loin (560 km en moyenne après correction) et aux livraisons quotidiennes en camions frigorifiques | **Risque** de coûts (carburant, règles de circulation) ; **opportunité** : les consultations des collectivités valorisent les approvisionnements proches |
| Producteurs de la région | **Impact positif** réel : débouchés et revenus de 140 producteurs, paiement à quinze jours ; **impact négatif potentiel** : dépendance de producteurs dont FRUVALDE est le principal acheteur | **Dépendance** aux récoltes locales exposées aux aléas climatiques (grêle de 2026, remplacement par des importations) ; **opportunité** commerciale de l'offre locale |
| Pertes de produits | **Impact négatif** réel : gaspillage de denrées (2,1 % des quantités reçues) ; **impact positif** partiel des dons | **Risque** de coûts (achats perdus, destruction) ; effet sur la marge |
| Information publiée sur l'origine | — | **Risque de réputation** et de perte de marchés si la part locale annoncée est inexacte (question 3.15) |

**Connectivité avec les comptes (1,25 pt)**
- Les informations de durabilité sont reliées aux états financiers : un montant présent dans les comptes fait l'objet d'un **renvoi** ; une somme ou une partie de montants des comptes appelle une **explication du lien** ; les données et hypothèses sont **cohérentes** dans la mesure du possible, les différences significatives étant expliquées [V ESRS 1 (2026) § 112-116]. La norme volontaire exige des informations cohérentes avec les états financiers de la même période et la compréhension de leurs liens [V norme volontaire § 23].
- **Dénominateur** : les achats de fruits et légumes de 2026 (30 400 000 €) sont les **achats de marchandises des comptes** : connexion directe, par renvoi. Avant correction, les comptes provisoires portaient **30 315 000 €** : l'écart de **85 000 €** correspondait aux factures non parvenues ; la correction des comptes (question 3.9) rétablit la cohérence.
- **Numérateur** : les achats locaux (12 464 000 € publiés) sont une **partie** des achats comptabilisés : le lien s'explique par la méthode de classement des lots. Les 3 040 000 € mal classés sont des achats comptabilisés à des importateurs : l'erreur ne touche pas les comptes, mais l'information de durabilité.
- Autres liens : les pertes de produits pèsent sur le coût d'achat des marchandises vendues et la marge ; le litige avec l'importateur porte sur des lots refusés.

**Réponses tolérées**
- Le rattachement des revenus des producteurs à une catégorie de parties prenantes de la chaîne de valeur amont : points complets.

**Erreurs fréquentes**
- Évaluer la matérialité par une note chiffrée (`JUR-A05`).
- Ne retenir que la matérialité financière, ou que les impacts (`JUR-A01`).
- Citer une norme thématique par son numéro au lieu de raisonner sur la situation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 35, § 39-40, § 47-48, § 50, § 112-116 ; norme volontaire § 10, § 23 | Double matérialité ; dépendances ; connectivité | [V] ; qualification : [S] | F12 § 6, § 9, § 42, § 44, § 56 |

### 3.13 La vérification confiée au cabinet (1,5 pt)

**Objectifs et assurance (0,5 pt)**
- C'est une **prestation** définie par la lettre de mission [V L. 821-2 IV, R. 821-195] : vérifier, avec une **assurance limitée**, la conformité de deux informations à la **note de méthode**.
- L'assurance limitée repose sur des vérifications moindres en **nature**, en **étendue** et en **durée** que l'assurance raisonnable de l'audit des comptes ; la conclusion s'exprime en principe sous une **forme négative** [V LD 2026, « Niveau d'assurance »].

**Comparaison avec la mission légale (0,5 pt)** : la mission légale comporte **quatre axes** (processus de double matérialité, conformité des informations, taxonomie, balisage à terme) [V LD 2026 § 2]. Ici, seul l'axe des **informations** a un objet, réduit à deux informations appréciées au regard de la note de méthode : la norme volontaire ne prévoit pas de processus de double matérialité, FRUVALDE ne publie rien au titre de la taxonomie et aucune règle de balisage ne s'applique [S, F13 § 11].

**Indépendance (0,5 pt)**
- Avant d'accepter, le cabinet vérifie qu'il peut réaliser la prestation en toute indépendance **et poursuivre** la certification des comptes [V A. 821-55 § 15].
- Il ne participe ni à la collecte des données ni aux calculs (autorévision) [V code de déontologie art. 5 II ; L. 821-28 IV] ; le paramétrage de l'origine des lots dans le futur logiciel (question 3.3) aurait créé le même risque pour cette prestation.
- Honoraires fixés d'après le temps passé, sans lien avec la conclusion [V code de déontologie art. 12-13] ; le code s'applique quelle que soit la nature de la mission ou de la prestation [V art. 1er II 1°].

**Réponses tolérées**
- Une comparaison présentée en tableau avec la certification des comptes : points complets.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou une assurance raisonnable (`JUR-A01`).
- Retenir l'axe du processus de double matérialité pour un rapport selon la norme volontaire (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, « Niveau d'assurance » ; C. com. L. 821-2 IV, R. 821-195 | Axes ; assurance limitée ; prestation | [V] ; application par analogie : [S] | F13 § 2, § 11, § 16 |
| A. 821-55 § 15 ; code de déontologie art. 1er II 1°, 5 II, 12-13 ; L. 821-28 IV | Indépendance ; autorévision ; honoraires | [V] | F10 § 12, § 17 ; F13 § 16 |

### 3.14 Les informations vérifiées (2,5 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Lecture de la note de méthode** et prise de connaissance de la saisie de l'origine dans le module de réception, **y compris son changement du 15/09/2026** — *identifier les critères et les risques d'erreur* [V LD 2026 § 5-6].
- **Rapprochement des réceptions extraites (30 400 000 €) avec les achats des comptes et les factures** — *exhaustivité du dénominateur ; cohérence avec les états financiers* [V LD 2026 § 3.2, § 11] ; l'écart de 85 000 € est expliqué par les factures non parvenues.
- **Tests sur un échantillon de lots « locaux »** rapprochés des certificats d'origine et des étiquettes des producteurs — *exactitude du classement local*.
- **Extraction et examen des lots reçus à l'atelier de conditionnement** — *détecter les lots dont l'origine a été renseignée par défaut* ; elle révèle les 3 040 000 €.
- **Recalcul** de la part locale et de la distance moyenne, et **déclaration écrite** du gérant — *conformité du calcul ; éléments sur le périmètre* [V LD 2026 § 8, § 12].

**Recalculs (0,75 pt)**

| Information | Publiée | Correction | Conforme à la note de méthode |
|---|---:|---|---:|
| Achats locaux | 12 464 000 | − 3 040 000 | **9 424 000** |
| Part locale | 12 464 000 / 30 400 000 = **41,0 %** | | 9 424 000 / 30 400 000 = **31,0 %** |
| Distance moyenne | **420 km** | + 3 040 000 × 1 400 / 30 400 000 = + 140 km | **560 km** |

**Importance des écarts (0,75 pt)**
- Part locale : 41,0 − 31,0 = **10,0 points**, soit **10,00 fois** le seuil de 1,0 point ; distance moyenne : **140 km**, soit **7,00 fois** le seuil de 20 km : les deux erreurs sont **importantes**.
- Les lots reconditionnés représentent **24,4 %** des achats présentés comme locaux : le message « plus de quatre fruits et légumes sur dix » devient « moins d'un sur trois ».
- Cause : un critère contraire à la note de méthode (lieu de conditionnement au lieu du lieu de production), appliqué par défaut par le module de réception à **tous** les lots de l'atelier depuis septembre ; les certificats sont disponibles : ce n'est pas une limitation.

**Réponses tolérées**
- Une distance moyenne recalculée par la somme pondérée de toutes les distances : points complets si le résultat est de 560 km.

**Erreurs fréquentes**
- Retirer les 3 040 000 € du dénominateur, alors qu'ils restent des achats de fruits et légumes (`JUR-F07`).
- Conclure que l'information est exacte parce que le calcul publié est arithmétiquement juste (`JUR-A06`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 5-6, § 8, § 11-12 | Démarche ; cohérence avec les comptes ; éléments suffisants ; déclaration | [V] ; application par analogie : [S] | F13 § 3, § 36 |

### 3.15 La conclusion sur les informations vérifiées (1,5 pt)

**Conclusion (0,5 pt)**
- Erreurs importantes (10,0 points et 140 km), **non corrigées** : le gérant refuse et le rapport de durabilité n'a pas été modifié.
- Par analogie avec les lignes directrices appliquées par la lettre de mission : **avis de non-conformité, motivé** : le cabinet estime que les informations sur l'origine des approvisionnements ne sont pas conformes à la note de méthode, et expose les motifs (critère du lieu de conditionnement, montants et écarts) [V LD 2026 § 17 ; F13 § 4.2 ; S, F13 § 11].

**Pourquoi une réserve ne suffit pas (0,5 pt)** : la réserve suppose des incidences **clairement circonscrites** et une formulation **suffisante** pour que l'utilisateur fonde son jugement [V LD 2026 § 17]. Ici, l'erreur porte sur **les deux** informations vérifiées, c'est-à-dire tout l'objet de la vérification, et sur le **message central** du rapport (« plus de quatre sur dix »), joint aux réponses aux consultations : aucune partie de l'objet ne reste conforme, et une réserve laisserait croire les informations utilisables. Une réserve aurait convenu à une erreur isolée sur une partie des informations, par exemple un lot mal classé parmi d'autres [S, F13 § 4.3, § 9, § 11].

**Si M. ORBÉCOURT avait corrigé (0,25 pt)** : part locale de 31,0 % et distance de 560 km publiées, avec une phrase décrivant la correction : **avis de conformité**, exprimé sous une forme négative, assorti le cas échéant d'une observation renvoyant à la correction [V LD 2026 § 17].

**Comparaison avec l'opinion sur les comptes (0,25 pt)** : comptes : mission légale, assurance raisonnable, **certification avec réserve pour limitation** (solde de l'importateur), l'anomalie des factures non parvenues étant corrigée ; informations vérifiées : prestation, assurance limitée, **avis de non-conformité** pour des erreurs non corrigées. Deux objets, deux motifs (limitation d'un côté, erreurs de l'autre) ; les lots reconditionnés, correctement comptabilisés, ne créent aucune anomalie dans les comptes [S].

**Réponses tolérées**
- Une conclusion appelée « défavorable » si le vocabulaire de l'avis de non-conformité et ses motifs sont exposés : points complets.
- Un avis de conformité assorti d'une réserve motivée, si la réponse démontre que l'erreur reste circonscrite et explique en quoi la réserve suffirait aux collectivités : 0,25 pt sur 0,5 pour la conclusion.

**Erreurs fréquentes**
- Conclure à une impossibilité d'émettre un avis, alors que les éléments ont été obtenus (`JUR-A02`).
- Formuler la conclusion sous une forme positive, comme une certification (`JUR-A01`).
- Étendre aux comptes la conclusion sur les informations, ou l'inverse (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, « Niveau d'assurance » | Avis de non-conformité ; réserve motivée ; avis de conformité ; observation | [V] ; application à une vérification contractuelle : [S] | F13 § 2.3, § 4.2-4.4, § 9, § 11, § 36 |
| NEP rapport § 11 | Certification avec réserve pour limitation | [V] | F11 § 8.1 |
