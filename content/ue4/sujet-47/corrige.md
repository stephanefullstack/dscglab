# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 47

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 26/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.13 | `exercices/ex136_consolidation_ifrs_sca_cotee_conversion_nok_goodwill_complet_subvention_droits_potentiels` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.11 | `exercices/ex137_fusion_renonciation_controle_distinct_valeur_reelle_detention_20_mali_soulte_plafond` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex138_audit_provisions_litiges_snc_bricolage_reserve_desaccord_durabilite_double_materialite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Référentiel des comptes consolidés d'une commandite cotée ; comptes individuels et liasses | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Comparabilité, vérifiabilité ; écarts de conversion hors du résultat net | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre ; option d'achat non exerçable avant 2028 | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Monnaie fonctionnelle ; effets de la conversion et du goodwill complet | `2.1.d` Conséquences des méthodes sur l'information financière | 2 |
| 1.5 Processus : première consolidation d'une filiale étrangère | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.6 Provision pour hausse des prix | `2.2.b` Retraitements préalables (écritures fiscales) | 2,5 |
| 1.7 Coûts de développement | `2.2.c` Retraitements communs (coûts de développement) | 3,5 |
| 1.8 Subvention présentée en déduction de l'actif | `2.2.d` Retraitements propres aux IFRS (subventions) | 3,5 |
| 1.9 a Actif net à la juste valeur et goodwill complet en couronnes | `2.2.g` Écarts d'évaluation et goodwill | 3 |
| 1.9 b Écart d'évaluation et élimination des titres : écritures | `2.2.g` Écarts d'évaluation et goodwill | 2 |
| 1.10 a Bilan converti, écart de conversion et sa répartition | `2.2.e` Conversion des comptes | 4 |
| 1.10 b Goodwill au cours de clôture et son écart | `2.2.e` Conversion des comptes | 2 |
| 1.11 a Marge interne montante | `2.2.f` Comptes réciproques et résultats internes | 2 |
| 1.11 b Ventes internes et dividende | `2.2.f` Comptes réciproques et résultats internes | 1,5 |
| 1.12 a Partage de GLISSANDE et de SKARVELIN | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.12 b Mise en équivalence de VELTRAMONT | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.12 c Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2 |
| 1.13 État des variations des capitaux propres | `2.3.a` Documents de synthèse consolidés | 4 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entreprises associées ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `ECV` = écart de conversion du bilan converti, avant partage ; `ECV_G` / `ECV_M` = écarts de conversion, part du groupe / des PNC ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.GLISSANDE` ; `261.NEVALDE` : titres détenus par NÉVALDE).

---

### 1.1 Référentiel des comptes consolidés et comptes individuels (2 pts)

**Obligation de consolider (0,5 pt).** Une société commerciale qui contrôle de manière exclusive une ou plusieurs entreprises établit et publie des comptes consolidés [V C. com. L. 233-16 ; F03 § 1.1]. NÉVALDE, société en commandite par actions, donc société commerciale, détient la majorité des droits de vote de GLISSANDE (90 %) et de SKARVELIN (80 %). Aucune exemption ne lui est ouverte : celle du 1° de L. 233-17 est fermée aux sociétés qui émettent des valeurs mobilières admises sur un marché réglementé, et celle du 2° l'est dès qu'une société de l'ensemble a des titres admis sur un tel marché [V L. 233-17, L. 123-16-2 3° ; F03 § 1.1, § 21.3].

**Référentiel (0,75 pt).**
- Les sociétés régies par le droit d'un État membre dont les titres sont admis, à la date de clôture, à la négociation sur un marché réglementé d'un État membre établissent leurs comptes consolidés selon les **normes IFRS adoptées par l'Union européenne** [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 32.1]. Les actions de NÉVALDE sont admises sur Euronext Paris, marché réglementé : les IFRS s'imposent, sans option ; L. 233-24 dispense alors la société des règles comptables françaises correspondantes [V L. 233-24 ; F03 § 19.1].
- **La forme sociale est indifférente** : le texte vise les sociétés cotées, quelle que soit leur forme. La commandite organise le pouvoir dans la société (la gérance ne peut être changée sans l'accord des commandités [V L. 226-2 ; F03 § 23.1]) ; elle ne change ni la cotation des actions ni, par conséquent, le référentiel.
- Le retour au règlement ANC n° 2020-01 ne serait possible que si plus aucun titre de NÉVALDE n'était admis sur un marché réglementé à la clôture ; le groupe pourrait alors choisir entre ce règlement et les IFRS adoptées [S F03 § 25.5].

**Comptes individuels et liasses (0,75 pt).**
- Le PCG s'applique à toute personne morale tenue d'établir des comptes annuels ; le Code de commerce ne permet les normes internationales que pour les **comptes consolidés** [V PCG art. 111-1 ; L. 233-24 ; F03 § 27.1]. NÉVALDE et GLISSANDE établissent donc leurs comptes individuels selon le PCG, même si le groupe est coté. SKARVELIN, société de droit norvégien, établit les siens selon les règles norvégiennes [S].
- Les comptes consolidés sont établis selon des **méthodes comptables uniformes** : les comptes d'une entité du groupe qui applique d'autres méthodes sont retraités [V IFRS 10 § 19, B87 ; F04 § 1, § 21.2]. C'est le rôle du manuel de consolidation et de la liasse (annexe 1.5) : chaque société transmet ses comptes dans le plan de comptes et selon les méthodes du groupe, et la direction financière passe les retraitements de consolidation (questions 1.6 à 1.8). Deux référentiels coexistent donc chaque année.

**Réponses tolérées** : mention que la SAS NÉVALDE Gestion, qui contrôle NÉVALDE par une influence dominante statutaire, doit elle-même établir des comptes consolidés incluant le groupe, selon le règlement ANC ou les IFRS sur option (F03 § 23.1) ; analyse limitée au règlement IAS, sans L. 233-16 ni L. 233-17 (0,25 pt perdu).

**Erreurs fréquentes** : IFRS présentées comme un choix du groupe ; forme de commandite présentée comme une exemption ; comptes individuels de NÉVALDE en IFRS ; comptes de SKARVELIN consolidés sans retraitement selon les méthodes du groupe (`JUR-F07`, `JUR-G01`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 123-16-2 | Obligation ; exemptions fermées à un émetteur coté | [V] | F03 § 1.1, § 21.3 |
| Règlement (CE) n° 1606/2002, art. 4 ; C. com. L. 233-24 | IFRS adoptées obligatoires pour les comptes consolidés d'une société cotée | [V] | F03 § 1.2, § 19.1, § 32.1 |
| C. com. L. 226-2 | Désignation des gérants d'une commandite | [V] (application : S) | F03 § 23.1 |
| PCG art. 111-1 ; IFRS 10 § 19, B87 | Comptes annuels selon le PCG ; méthodes uniformes | [V] | F03 § 27.1 ; F04 § 1, § 21.2 |
| Retrait de la cote | Option entre le règlement ANC et les IFRS | [S] | F03 § 25.5 |

---

### 1.2 Comparabilité, vérifiabilité et résultat « hors effet de change » (2 pts)

**Caractéristiques auxiliaires (0,5 pt).** Pour être utile, l'information doit être **pertinente** et donner une **image fidèle** de ce qu'elle prétend représenter (caractéristiques fondamentales). Les caractéristiques **auxiliaires** sont la comparabilité, la vérifiabilité, la rapidité et la compréhensibilité : elles **améliorent l'utilité** d'une information, mais ne peuvent pas rendre utile une information qui ne l'est pas [V cadre conceptuel, Project Summary, p. 6 ; F03 § 17].

**Comparabilité (0,5 pt).** Elle permet aux utilisateurs d'identifier et de comprendre les similitudes et les différences entre des éléments, d'une période à l'autre pour une même entité ou entre entités ; la permanence des méthodes y contribue, mais comparabilité n'est pas uniformité [S F03 § 17]. Les normes l'organisent : mêmes méthodes d'une période à l'autre, informations comparatives de la période précédente [V IAS 8 § 14, 15 ; IAS 1 § 38]. **Application** : montrer ce que serait le résultat à cours constants peut aider les analystes à séparer l'effet de la couronne de la performance de SKARVELIN ; mais l'indicateur **complète** les états financiers, il ne remplace pas le résultat net publié, établi selon les mêmes normes que celui des autres groupes cotés. En 2026, la comparaison avec 2025 dépend d'ailleurs d'abord de l'entrée de SKARVELIN dans le groupe, absente des comptes de 2025 : un indicateur qui ne neutralise que la couronne ne rend pas les deux exercices comparables ; l'information sur l'acquisition (contribution de SKARVELIN au chiffre d'affaires et au résultat) y concourt davantage.

**Vérifiabilité (0,5 pt).** Des observateurs différents, compétents et indépendants doivent pouvoir parvenir à un consensus, pas nécessairement complet, sur le fait qu'une description donne une image fidèle ; la vérification peut être indirecte, par le contrôle des données et le recalcul [S F03 § 17]. **Application** : un résultat « hors effet de change » n'est vérifiable que si sa méthode est décrite (cours retenu, éléments retraités) et rapprochée du résultat net publié ; sinon, l'analyste ne peut pas le recalculer.

**Écarts de conversion et résultat net (0,5 pt).**
- Les écarts nés de la conversion de l'actif net et du goodwill de SKARVELIN ne passent pas en résultat net : ils sont comptabilisés dans les **autres éléments du résultat global** et cumulés dans une composante distincte des capitaux propres jusqu'à la sortie de l'établissement [V IAS 21 § 39, 41, 47 ; F04 § 14.2]. Pour 2026 : – 100 405 €, dont – 81 044 € pour le groupe (questions 1.10 et 1.13).
- Le cadre conceptuel fait de l'état du résultat net la source principale d'information sur la performance ; c'est l'IASB, par une norme, qui exclut certains produits et charges du résultat net, dans des circonstances exceptionnelles, lorsque cela le rend plus pertinent [V Project Summary, p. 14 ; F03 § 21.1]. L'écart de conversion, qui ne résulte pas de l'activité de la période et n'a pas d'effet sur la trésorerie, en est l'exemple [S F03 § 21.1].
- **Réponse au directeur financier** : la baisse de la couronne pèse sur le résultat net consolidé surtout par la conversion du résultat de SKARVELIN au cours moyen : 3 805 000 × 0,0860 = 327 230 €, contre 334 840 € au cours du 01/01/2026, soit – 7 610 €. Le « hors effet de change » qu'il envisage est donc déjà largement réalisé par la norme ; il peut le donner en commentaire, avec sa méthode et son rapprochement.

**Réponses tolérées** : autre comparaison chiffrée (au cours de clôture, effet – 3 805 €), si elle est expliquée.

**Erreurs fréquentes** : écart de conversion présenté comme une perte du résultat net ; caractéristiques auxiliaires présentées comme fondamentales ; citation inventée du cadre (`JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel (2018), Project Summary, p. 6 et 14 | Caractéristiques auxiliaires ; résultat net et OCI | [V] (résumé officiel) ; définitions détaillées : [S] | F03 § 7.2, § 17, § 21.1 |
| IAS 8 § 14, 15 ; IAS 1 § 38 | Permanence des méthodes ; comparatifs | [V] | F03 § 17 |
| IAS 21 § 39, 41, 47 | Écarts de conversion en OCI | [V] | F04 § 14.2 |

---

### 1.3 Périmètre au 31/12/2026 (3 pts)

**Tableau du périmètre (1 pt : 0,25 pt par ligne, 0,25 pt pour la date d'entrée de SKARVELIN).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe |
|---|---:|---|---|---:|
| GLISSANDE | 90 % | Exclusif | Intégration globale | 90 % (PNC 10 %) |
| SKARVELIN (depuis le 01/01/2026) | 80 % | Exclusif | Intégration globale | 80 % (PNC 20 %) |
| VELTRAMONT | 40 % | Influence notable | Mise en équivalence | 40 % |

**GLISSANDE et SKARVELIN (0,25 pt).** La majorité des droits de vote, sans droit particulier des autres associés, donne le pouvoir sur les activités pertinentes, l'exposition aux rendements et la capacité d'utiliser ce pouvoir : contrôle [V IFRS 10 § 7 ; F03 § 2]. SKARVELIN entre dans le périmètre à la date d'acquisition, le 01/01/2026 [V IFRS 10 B88 ; F05 § 13].

**VELTRAMONT sans l'option : influence notable (0,5 pt).** 40 % des droits de vote, au-dessus du seuil de 20 %, et deux membres sur cinq du comité qui arrête budget, investissements et collections : NÉVALDE participe aux décisions de politique financière et opérationnelle [V IAS 28 § 5, 6 ; F03 § 31.2]. Elle ne les dirige pas : les fondateurs, liés par un pacte, votent ensemble avec 60 % des voix et désignent la majorité du comité.

**L'option d'achat (0,75 pt, dont 0,25 pt pour le pourcentage d'intérêt).**
- L'investisseur tient compte de ses droits de vote potentiels **s'ils sont substantiels** [V IFRS 10 B47 ; F03 § 7.1]. Pour l'être, ils doivent pouvoir être exercés **lorsque les décisions concernant les activités pertinentes doivent être prises**, en règle générale actuellement ; des conditions qui limitent étroitement le moment de l'exercice sont un obstacle [V B22, B23 a) iii), B24 ; F03 § 27.2].
- L'option n'est exerçable qu'à compter du 01/07/2028 : les budgets de 2027 et de 2028 (arrêtés en décembre 2026 et en décembre 2027) seront décidés sans que NÉVALDE puisse l'exercer. Elle n'est **pas substantielle** au 31/12/2026, bien qu'elle soit dans le cours (valeur estimée 1 050 000 € pour un prix de 900 000 €) : le seul fait que l'exercice serait avantageux ne suffit pas [V B23 c), B24]. VELTRAMONT reste **mise en équivalence** ; le contrôle sera réexaminé à chaque clôture [V B80].
- **Pourcentage d'intérêt** : 40 %, calculé sur les actions existantes ; l'option n'est pas prise en compte [V B89 ; F03 § 7.1] (0,25 pt).

**Si l'option était exerçable dès aujourd'hui (0,5 pt).** Exerçable et dans le cours, sans obstacle, elle serait vraisemblablement substantielle ; NÉVALDE disposerait de 40 % des droits de vote actuels et de 15 % de droits potentiels, soit 55 % ; majoritaire à l'assemblée, elle pourrait nommer et révoquer la majorité du comité de direction : la norme donne l'exemple d'un investisseur détenant 40 % des droits de vote et une option substantielle sur 20 % supplémentaires, qui a vraisemblablement le pouvoir [V B50 ; F03 § 7.1]. VELTRAMONT serait alors contrôlée et intégrée globalement ; son résultat et ses capitaux propres seraient pourtant partagés sur la base des **actions existantes** : 40 % pour le groupe, 60 % pour les PNC [V B89].

**Réponses tolérées** : « contrôle » sans l'adjectif « exclusif » ; conclusion « contrôle probable » dans l'hypothèse finale, si elle s'appuie sur le caractère substantiel.

**Erreurs fréquentes** : VELTRAMONT intégrée globalement à 55 % ; pourcentage d'intérêt de 55 % ; option écartée seulement parce qu'elle « n'est pas exercée », sans examen de son caractère substantiel (`JUR-F07`, `JUR-G04`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7, B88 | Contrôle ; date d'entrée | [V] | F03 § 2 ; F05 § 13 |
| IAS 28 § 5, 6 | Influence notable | [V] | F03 § 2, § 31.2 |
| IFRS 10 B22 à B24, B47, B50, B80, B89 | Droits de vote potentiels substantiels ; pourcentage d'intérêt | [V] (application : S) | F03 § 7.1, § 27.2 |

---

### 1.4 Monnaie fonctionnelle et effets sur l'information (2 pts)

**Monnaie fonctionnelle de SKARVELIN : la couronne (1 pt).**
- Facteurs principaux : la couronne influence le plus ses **prix de vente** (85 % des ventes, fixées et facturées en couronnes, au vu de la concurrence scandinave) et ses **coûts** (salaires, fournisseurs, impôts) [V IAS 21 § 9 ; F04 § 14.1] (0,5 pt).
- Facteurs complémentaires : financement en couronnes, trésorerie conservée en couronnes [V § 10] ; **autonomie** : direction qui décide seule, ventes à NÉVALDE limitées à 15 %, aucun prêt ni avance de la mère, flux qui assurent le service de sa dette [V § 11] (0,25 pt).
- La monnaie de présentation du groupe est l'euro [V § 38]. Les ventes à NÉVALDE, facturées en euros, sont pour SKARVELIN des opérations en monnaie étrangère (0,25 pt).

**Effets de la conversion (0,5 pt).** Le chiffre d'affaires et le résultat de SKARVELIN entrent dans les comptes consolidés au cours moyen (46 500 000 × 0,0860 = 3 999 000 € de chiffre d'affaires ; 327 230 € de résultat) ; ses actifs et passifs, l'écart d'évaluation du terrain et le goodwill, au cours de clôture. La baisse de la couronne réduit leur contre-valeur sans toucher le résultat net : l'écart va dans les autres éléments du résultat global, il est réparti entre le groupe et les PNC et cumulé en capitaux propres, puis reclassé en résultat à la sortie de l'établissement [V IAS 21 § 39, 41, 47, 48 ; F04 § 14.2].

**Goodwill complet et goodwill partiel (0,5 pt).** En goodwill complet, les PNC sont évaluées à leur juste valeur (6 200 000 NOK, soit 545 600 €) au lieu de leur quote-part de l'actif net (20 % × 27 340 000 = 5 468 000 NOK, soit 481 184 €) [V IFRS 3 § 19 ; F05 § 2.1]. Le goodwill comprend leur part (732 000 NOK, soit 64 416 € à l'entrée, 62 220 € au 31/12/2026) : le goodwill, les PNC et le total des capitaux propres sont plus élevés d'autant ; les capitaux propres attribuables aux propriétaires de NÉVALDE sont **identiques** dans les deux méthodes. L'écart de conversion de la part du goodwill qui revient aux PNC (– 2 196 €) leur est imputé ; en goodwill partiel, il n'existerait pas, et l'écart du goodwill comptabilisé (– 12 384 €) reviendrait au seul groupe [S F04 § 14.3].

**Réponses tolérées** : analyse des facteurs sans les distinguer en principaux et complémentaires, si la conclusion s'appuie sur les prix et les coûts.

**Erreurs fréquentes** : euro retenu comme monnaie fonctionnelle parce que la mère est française ; écart de conversion présenté en résultat ; goodwill complet présenté comme augmentant la part du groupe (`JUR-F07`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 9 à 11, 38 | Monnaie fonctionnelle, monnaie de présentation | [V] | F04 § 14.1, § 14.2 |
| IAS 21 § 39, 41, 47, 48 | Conversion, écarts en OCI, recyclage | [V] | F04 R13, § 14.2 |
| IFRS 3 § 19 | PNC à la juste valeur ou à la quote-part de l'actif net | [V] | F05 § 2, § 2.1 |

---

### 1.5 Processus : première consolidation de SKARVELIN (2 pts)

**Ordre des travaux (1,25 pt).**
1. **Liasse en couronnes**, reçue selon le calendrier du manuel (20 janvier), établie dans le plan de comptes et selon les méthodes du groupe : les retraitements d'homogénéisation sont faits **en couronnes**, par la filiale, et vérifiés par la direction financière (annexe 1.5, point 1) ; ici, aucun.
2. **Situation à la date d'acquisition, en couronnes** : actifs et passifs identifiables à leur juste valeur au 01/01/2026 (terrain + 3 000 000 NOK), avec l'impôt différé calculé selon la fiscalité norvégienne (22 %), d'où l'actif net de 27 340 000 NOK et le goodwill complet de 4 860 000 NOK (question 1.9) [V IFRS 3 § 19, 32 ; IAS 12 § 66 ; F05 § 2].
3. **Bilan retraité au 31/12/2026, en couronnes** : l'écart d'évaluation y est inscrit (le terrain n'est pas amorti) ; seuls les produits et charges postérieurs à la date d'acquisition entrent dans le résultat consolidé, ici ceux de toute l'année 2026 [V IFRS 10 B88 ; F05 § 13].
4. **Conversion** en euros : actifs et passifs (terrain réévalué et impôt différé compris) et goodwill au cours de clôture, résultat au cours moyen, capitaux propres d'entrée au cours du 01/01/2026 ; calcul et répartition de l'écart (question 1.10).
5. **Éliminations en euros** (ventes internes, marge sur les pulkas en stock chez NÉVALDE : question 1.11), puis **élimination des titres** au cours d'acquisition et **partage** du résultat et de l'écart de conversion (question 1.12).

**Justification et réponse à la contrôleuse de gestion (0,75 pt).** Le goodwill et les ajustements de juste valeur provenant de l'acquisition d'un établissement à l'étranger sont des actifs et passifs de cet établissement, libellés dans sa monnaie fonctionnelle et **convertis au cours de clôture** [V IAS 21 § 47 ; F04 § 14.2]. Les calculer en euros après la conversion les figerait au cours du 01/01/2026 : l'écart de conversion serait incomplet (– 14 580 € sur le goodwill et 2 340 000 × (0,0850 – 0,0880) = – 7 020 € sur l'écart d'évaluation net seraient omis). L'impôt différé du terrain se calcule sur la base fiscale norvégienne, en couronnes. En revanche, les opérations internes s'éliminent après la conversion, parce que les montants réciproques doivent être exprimés dans la même monnaie [S].

**Réponses tolérées** : présentation en étapes regroupées, si les évaluations à la juste valeur et le goodwill précèdent la conversion.

**Erreurs fréquentes** : goodwill calculé en euros au cours du jour et maintenu à ce montant ; écart d'évaluation converti au cours historique ; produits et charges de SKARVELIN antérieurs à l'acquisition inclus (`JUR-G01`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 47 | Goodwill et ajustements de juste valeur au cours de clôture | [V] | F04 § 14.2 ; F05 § 2 |
| IFRS 3 § 19, 32 ; IAS 12 § 66 ; IFRS 10 B88 | Évaluation à la date d'acquisition, goodwill, impôt différé ; date d'entrée | [V] | F05 § 2, § 13 |
| Ordre des travaux | Retraitements avant conversion, éliminations après | [S] | F04 § 1, R13 |

---

### 1.6 Provision pour hausse des prix de GLISSANDE (2,5 pts)

**Justification (0,75 pt).** La provision pour hausse des prix est pratiquée en franchise d'impôt lorsque le prix d'une matière augmente de plus de 10 % sur deux exercices au plus ; elle est réintégrée au plus tard au bout de six ans [V CGI art. 39, 1-5° ; F04 § 16, point 1]. Constituée pour la seule application de la législation fiscale, elle ne déprécie pas les stocks et ne traduit aucune obligation actuelle : aucune norme IFRS ne prévoit de provision réglementée, elle est **éliminée** (retraitement préparatoire) [V F04 R1 ; IAS 37 § 14]. Les dotations ont été déduites et seront imposées à la reprise : **impôt différé passif** sur le solde éliminé [V IAS 12 § 15 ; F04 § 16, point 2].

**Incidence (0,75 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Provision éliminée | + 150 000 | + 60 000 | Compte 143 : – 210 000 |
| Impôt différé passif (25 %) | – 37 500 | – 15 000 | IDP 52 500 |
| **Net** | **+ 112 500** | **+ 45 000** | |

L'effet net est partagé 90 / 10 avec les capitaux propres de GLISSANDE (question 1.12 a).

**C1 – Bilan, 31/12/2026 – Élimination de la provision pour hausse des prix de GLISSANDE** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 143 | Provisions réglementées pour hausse de prix | 210 000 | |
| IDP | Impôt différé passif (210 000 × 25 %) | | 52 500 |
| RSV.GLISSANDE | Réserves GLISSANDE (150 000 × 75 %) | | 112 500 |
| RST.GLISSANDE | Résultat GLISSANDE (60 000 × 75 %) | | 45 000 |

**C1R – Compte de résultat – Annulation de la dotation de 2026** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CH_ID | Charge d'impôt différé (60 000 × 25 %) | 15 000 | |
| RES_CR | Résultat | 45 000 | |
| 6873 | Dotations aux provisions réglementées (stocks) | | 60 000 |

**Réponses tolérées** : écriture unique de bilan avec le détail du compte de résultat en libellé ; impôt différé présenté en deux lignes (ouverture et exercice).

**Erreurs fréquentes** : solde de clôture entier porté en résultat ; impôt différé oublié ou présenté à l'actif ; provision maintenue parce qu'elle « couvre un risque » (`JUR-G04`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| CGI art. 39, 1-5° | Provision pour hausse des prix, réintégration au bout de six ans | [V] | F04 § 16 |
| IAS 37 § 14 ; IAS 12 § 15 | Pas d'obligation ; impôt différé passif | [V] (application : S) | F04 R1, § 16 |

---

### 1.7 Coûts de développement de la nouvelle luge (3,5 pts)

**Justification (1,25 pt).**
- Une immobilisation incorporelle résultant du développement **doit** être comptabilisée si, et seulement si, l'entité démontre six conditions [V IAS 38 § 57 ; F04 R7, § 24.1] ; l'annexe 1.8 les établit toutes dès février 2025 : faisabilité technique (prototype validé), intention d'achever et de vendre (décision de la présidente), capacité à vendre et avantages économiques futurs probables (étude de marché, précommandes), ressources disponibles (trésorerie), évaluation fiable des dépenses (suivi analytique par projet) (0,5 pt).
- Le PCG laisse le choix entre l'actif et les charges ; en IFRS, il n'y a pas d'option : l'inscription à l'actif est obligatoire quand les conditions sont réunies. Le groupe applique des méthodes uniformes : la dépense passée en charges par GLISSANDE est inscrite à l'actif dans les comptes consolidés (manuel, point 5) [V IFRS 10 B87 ; PCG art. 121-5 ; F04 § 1] (0,25 pt).
- L'interdiction d'inscrire à l'actif des dépenses déjà comptabilisées en charges [V IAS 38 § 71] ne s'applique pas : dans les comptes consolidés du groupe, ces dépenses ont été inscrites à l'actif dès 2025 (annexe 1.8) ; seuls les comptes individuels, établis selon le PCG, les ont portées en charges [S F04 § 24.1] (0,25 pt).
- Amortissement à compter du lancement de la production, le 01/01/2026, date à laquelle l'actif est prêt à être utilisé, linéaire sur trois ans [V IAS 38 § 97 ; manuel, point 5] ; dépenses déduites en 2025 : base fiscale nulle, impôt différé passif [V IAS 12 § 17 c) ; F04 R7] (0,25 pt).

**Incidence (1 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Frais de développement | + 300 000 | – 100 000 (dotation 300 000 / 3) | Valeur brute 300 000, amortissements 100 000, net 200 000 |
| Impôt différé passif (25 %) | – 75 000 | + 25 000 | IDP 50 000 (200 000 × 25 %) |
| **Net** | **+ 225 000** | **– 75 000** | |

**C2 – Bilan, 31/12/2026 – Coûts de développement inscrits à l'actif et amortis (GLISSANDE)** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 203 | Frais de développement | 300 000 | |
| RST.GLISSANDE | Résultat GLISSANDE (100 000 × 75 %) | 75 000 | |
| 2803 | Amortissements des frais de développement (300 000 / 3) | | 100 000 |
| IDP | Impôt différé passif (200 000 × 25 %) | | 50 000 |
| RSV.GLISSANDE | Réserves GLISSANDE (300 000 × 75 %) | | 225 000 |

**C2R – Compte de résultat – Amortissement de 2026** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68111 | Dotations aux amortissements des immobilisations incorporelles | 100 000 | |
| CH_ID | Produit d'impôt différé (100 000 × 25 %) | | 25 000 |
| RES_CR | Résultat | | 75 000 |

**Réponses tolérées** : impôt différé décomposé (75 000 à l'ouverture, reprise de 25 000 en 2026) ; amortissement présenté sans prorata particulier, la production ayant commencé le 1er janvier.

**Erreurs fréquentes** : 300 000 € portés en résultat de 2026 ; amortissement commencé en 2025 ; IAS 38 § 71 invoqué pour refuser le retraitement ; impôt différé oublié (`JUR-G04`, `JUR-G06`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 38 § 57, 71, 97 | Conditions d'inscription ; charges antérieures ; amortissement | [V] (lus le 26/12/2026 ; application : S) | F04 R7, § 24 |
| IFRS 10 B87 ; PCG art. 121-5 | Méthodes uniformes ; option du PCG | [V] | F04 § 1, § 21.2 |
| IAS 12 § 17 c) | Coûts déduits lors de leur engagement : impôt différé passif | [V] | F04 R7 |

---

### 1.8 Subvention présentée en déduction de la machine (3,5 pts)

**Justification (1 pt).**
- Les subventions publiques sont comptabilisées en résultat, de façon systématique, sur les périodes où l'entité comptabilise en charges les coûts qu'elles compensent [V IAS 20 § 12 ; F04 R10] : l'inscription en capitaux propres du PCG (comptes 131 et 139) n'a pas d'équivalent en IFRS [S F04 R10] (0,5 pt).
- Une subvention liée à un actif est présentée soit en **produits différés**, soit en **déduction de la valeur comptable de l'actif** ; les deux méthodes sont acceptables [V IAS 20 § 24, 25] ; le manuel retient la seconde : la subvention est alors comptabilisée en résultat par une **réduction de la dotation aux amortissements** [V § 27 ; F04 § 12, point 1] (0,5 pt).

**Calculs (0,5 pt).**

| Au 31/12/2026 | Comptes individuels (PCG) | Comptes consolidés (IFRS) |
|---|---:|---:|
| Machine : valeur brute | 1 000 000 | 600 000 (1 000 000 – 400 000) |
| Amortissements cumulés | 200 000 | 120 000 (2 × 60 000) |
| Valeur nette | 800 000 | 480 000 |
| Subvention en capitaux propres (131 – 139) | 320 000 | – |
| Résultat de 2026 : dotation – quote-part de subvention | – 100 000 + 40 000 = – 60 000 | – 60 000 (dotation réduite) |

**C3 – Bilan, 31/12/2026 – Subvention présentée en déduction de la machine (GLISSANDE)** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 131 | Subventions d'investissement octroyées | 400 000 | |
| 2815 | Amortissements du matériel industriel (reprises cumulées 2 × 40 000) | 80 000 | |
| 139 | Subventions d'investissement inscrites au compte de résultat | | 80 000 |
| 2154 | Matériels industriels – machine de thermoformage (subvention déduite) | | 400 000 |

**C3R – Compte de résultat – Quote-part de subvention remplacée par une dotation réduite** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 747 | Quote-part des subventions d'investissement virée au résultat | 40 000 | |
| 68112 | Dotations aux amortissements des immobilisations corporelles | | 40 000 |

**Aucun effet sur le résultat ni sur les réserves (0,5 pt).** La subvention est reprise au rythme exact de l'amortissement : la quote-part de 40 000 € (compte 747) est remplacée par une dotation inférieure de 40 000 €, et les reprises de 2025 sont déjà dans les réserves dans les deux référentiels. Le retraitement retire seulement des capitaux propres la subvention non encore reprise (– 320 000 €) et réduit d'autant la valeur nette de la machine [S F04 § 12, point 1].

**Aucun impôt différé (0,25 pt).** La base fiscale de la machine (800 000 €) dépasse sa valeur consolidée (480 000 €) : différence déductible de 320 000 € ; mais la subvention restant à reprendre (320 000 €) sera imposée au même rythme : différence imposable du même montant. Les deux différences, nées de la même opération chez la même société, se résorbent ensemble : aucun impôt différé net [S F04 § 12, point 2 ; IAS 12 § 5, 7].

**Comparaison avec les produits différés (0,25 pt).** En produits différés, la machine resterait à 800 000 € et un produit différé de 320 000 € figurerait au passif ; la quote-part de 40 000 € serait un produit, la dotation resterait de 100 000 € [V IAS 20 § 26 ; F04 § 7]. Le résultat et les capitaux propres sont identiques ; seuls changent le total du bilan (plus élevé de 320 000 €) et la présentation du compte de résultat (dotation et produit séparés).

**Réponses tolérées** : subvention déduite de la valeur nette de la machine (crédit de 320 000 € au compte 2154) sans correction des amortissements, si la valeur nette de 480 000 € est obtenue ; impôt différé présenté brut (IDA et IDP de 80 000 € chacun, soit 320 000 × 25 %) avec la conclusion d'un effet net nul.

**Erreurs fréquentes** : subvention laissée en capitaux propres ; impôt différé passif de 80 000 € constaté sur la seule subvention ; quote-part maintenue en produit en plus de la dotation réduite (`JUR-G04`, `JUR-G06`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 20 § 12, 24 à 27 | Comptabilisation en résultat ; produits différés ou déduction de l'actif | [V] | F04 R10, § 7, § 12 |
| IAS 12 § 5, 7 | Différences de sens opposé : aucun impôt différé net | [V] (application : S) | F04 § 12 |

---

### 1.9 a Actif net à la juste valeur et goodwill complet (3 pts)

**Actif net identifiable à la juste valeur au 01/01/2026 (1 pt).**

| Éléments (NOK) | Montant |
|---|---:|
| Capitaux propres (capital 5 000 000 + réserves 20 000 000) | 25 000 000 |
| Écart d'évaluation du terrain (5 000 000 – 2 000 000) | + 3 000 000 |
| Impôt différé passif (3 000 000 × 22 %) | – 660 000 |
| **Actif net identifiable à la juste valeur** | **27 340 000** |

L'impôt différé des actifs acquis est déterminé selon IAS 12, ici selon la fiscalité norvégienne (base fiscale du terrain inchangée) [V IFRS 3 § 24 ; IAS 12 § 66 ; F05 § 2].

**Goodwill complet (1 pt).**

| NOK | Total | Groupe (80 %) | PNC (20 %) |
|---|---:|---:|---:|
| Prix payé / juste valeur des PNC | 26 000 000 + 6 200 000 = 32 200 000 | 26 000 000 | 6 200 000 |
| Quote-part de l'actif net à la juste valeur | – 27 340 000 | – 21 872 000 | – 5 468 000 |
| **Goodwill** | **4 860 000** | **4 128 000** | **732 000** |

Goodwill = contrepartie transférée + PNC à la juste valeur – actif net identifiable [V IFRS 3 § 19, 32 ; F05 § 2.1].

**Conversion au cours du 01/01/2026 (0,5 pt).** Goodwill : 4 860 000 × 0,0880 = **427 680 €** (groupe 363 264 €, PNC 64 416 €) ; PNC à la date d'acquisition : 6 200 000 × 0,0880 = **545 600 €** ; titres : 26 000 000 × 0,0880 = 2 288 000 €.

**Dans les exercices suivants (0,5 pt).** Le goodwill n'est pas amorti ; il fait l'objet chaque année d'une recherche de perte de valeur (calcul hors programme ; aucune perte en 2026 selon la direction) et une perte éventuelle ne serait jamais reprise [V F05 § 2]. Actif de SKARVELIN libellé en couronnes, il est converti à chaque clôture au cours de clôture (question 1.10 b) [V IAS 21 § 47]. Aucun impôt différé n'est constaté sur le goodwill [V IAS 12 § 15 a)].

**Réponses tolérées** : goodwill calculé en euros au cours du 01/01/2026 (427 680 €) si le calcul en couronnes est donné ensuite pour la conversion.

**Erreurs fréquentes** : impôt différé à 25 % sur le terrain norvégien ; PNC évaluées à 20 % de l'actif net alors que le manuel impose le goodwill complet ; amortissement du goodwill (`JUR-F07`, `JUR-G04`).

### 1.9 b Écart d'évaluation et élimination des titres (2 pts)

**C4 – Bilan de SKARVELIN retraité, en couronnes – Écart d'évaluation du terrain** (0,75 pt)

| Compte | Intitulé | Débit (NOK) | Crédit (NOK) |
|---|---|---:|---:|
| 2111 | Terrains nus (5 000 000 – 2 000 000) | 3 000 000 | |
| IDP | Impôt différé passif (3 000 000 × 22 %) | | 660 000 |
| RSV.SKARVELIN | Réserves SKARVELIN – écart d'évaluation net | | 2 340 000 |

Le terrain n'étant pas amorti, l'écart d'évaluation reste inchangé au 31/12/2026 ; le bilan retraité est ensuite converti (question 1.10 a).

**C5 – Bilan – Élimination des titres SKARVELIN et goodwill complet, au cours du 01/01/2026 (0,0880)** (1,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.SKARVELIN | Capital SKARVELIN (5 000 000 × 0,0880) | 440 000 | |
| RSV.SKARVELIN | Réserves SKARVELIN, écart d'évaluation compris ((20 000 000 + 2 340 000) × 0,0880) | 1 965 920 | |
| EA | Goodwill complet (4 860 000 × 0,0880) | 427 680 | |
| 261.NEVALDE | Titres de participation SKARVELIN | | 2 288 000 |
| RSV_M | PNC – juste valeur à la date d'acquisition (6 200 000 × 0,0880) | | 545 600 |

Contrôle : la part du groupe dans les capitaux propres d'entrée (80 % × 2 405 920 = 1 924 736) et le goodwill du groupe (363 264) égalent le prix des titres (2 288 000) : les réserves consolidées issues de SKARVELIN sont nulles à la date d'acquisition.

**Réponses tolérées** : écriture d'élimination passée avec le partage du résultat et de l'écart (C5 et C11 réunies), si les montants sont exacts.

**Erreurs fréquentes** : titres éliminés au cours de clôture ; goodwill inscrit pour sa seule part du groupe ; écart d'évaluation porté directement en euros (`JUR-G01`, `JUR-F04`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 19, 24, 32 ; IAS 12 § 15 a), 66 | PNC à la juste valeur, goodwill complet, impôt différé | [V] | F05 § 2, § 2.1 |
| IAS 21 § 47 | Goodwill d'un établissement étranger dans sa monnaie fonctionnelle | [V] | F04 § 14.2 ; F05 § 2 |

---

### 1.10 a Conversion du bilan retraité de SKARVELIN (4 pts)

**Méthode (0,5 pt).** La monnaie fonctionnelle de SKARVELIN (la couronne) diffère de la monnaie de présentation du groupe (l'euro) : actifs et passifs au cours de clôture, produits et charges au cours des transactions (cours moyen, approximation admise), écarts en autres éléments du résultat global [V IAS 21 § 39, 40, 41 ; F04 § 14.2 ; manuel, point 4]. Les capitaux propres d'entrée sont convertis au cours de la date d'acquisition (usage, S).

**Bilan retraité converti au 31/12/2026 (1,5 pt).**

| Poste | NOK | Cours | Euros |
|---|---:|---:|---:|
| Terrain (écart d'évaluation compris) | 5 000 000 | 0,0850 | 425 000 |
| Constructions et matériels | 15 500 000 | 0,0850 | 1 317 500 |
| Stocks | 8 200 000 | 0,0850 | 697 000 |
| Clients | 9 100 000 | 0,0850 | 773 500 |
| Trésorerie | 5 705 000 | 0,0850 | 484 925 |
| **Total de l'actif** | **43 505 000** | | **3 697 925** |
| Impôt différé passif | 660 000 | 0,0850 | 56 100 |
| Emprunt bancaire | 6 000 000 | 0,0850 | 510 000 |
| Fournisseurs et autres dettes | 5 700 000 | 0,0850 | 484 500 |
| **Total des dettes** | **12 360 000** | | **1 050 600** |
| Capital | 5 000 000 | 0,0880 | 440 000 |
| Réserves | 20 000 000 | 0,0880 | 1 760 000 |
| Écart d'évaluation net | 2 340 000 | 0,0880 | 205 920 |
| Résultat de 2026 | 3 805 000 | 0,0860 | 327 230 |
| Écart de conversion (solde) | | | – 85 825 |
| **Total des capitaux propres** | **31 145 000** | | **2 647 325** |

Contrôle : 3 697 925 – 1 050 600 = 2 647 325 = 31 145 000 × 0,0850.

**Décomposition de l'écart (1,25 pt).**

| Origine | Calcul | Écart |
|---|---|---:|
| Capitaux propres à la date d'acquisition (actif net à la juste valeur) | 27 340 000 × (0,0850 – 0,0880) | – 82 020 |
| Résultat de 2026 | 3 805 000 × (0,0850 – 0,0860) | – 3 805 |
| **Écart de conversion de 2026** | | **– 85 825** |

**Répartition (0,75 pt).** Groupe 80 % : **– 68 660 €** ; PNC 20 % : **– 17 165 €** [V IAS 21 § 41 : la part de l'écart attribuable aux PNC leur est affectée].

**Réponses tolérées** : capitaux propres d'entrée présentés sur une seule ligne (27 340 000 NOK, 2 405 920 €) ; écart obtenu par différence seulement (0,5 pt perdu sur la décomposition).

**Erreurs fréquentes** : résultat converti au cours de clôture ; capitaux propres convertis au cours de clôture (écart nul) ; écart d'évaluation laissé hors du bilan converti ; écart attribué en totalité au groupe (`JUR-G01`, `JUR-G04`).

### 1.10 b Goodwill au cours de clôture (2 pts)

- Goodwill au 31/12/2026 : 4 860 000 × 0,0850 = **413 100 €** (0,5 pt).
- Écart de conversion : 413 100 – 427 680 = **– 14 580 €** (0,5 pt).
- Répartition : goodwill complet, l'écart est partagé selon les parts du goodwill : groupe 4 128 000 × (0,0850 – 0,0880) = **– 12 384 €** ; PNC 732 000 × (– 0,0030) = **– 2 196 €** (0,5 pt). En goodwill partiel, l'écart reviendrait au seul groupe [S F04 § 14.3].
- Total des autres éléments du résultat global de 2026 : groupe – 68 660 – 12 384 = **– 81 044 €** ; PNC – 17 165 – 2 196 = **– 19 361 €**.

**C6 – Bilan – Goodwill de SKARVELIN converti au cours de clôture** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| ECV_G | Écarts de conversion – part du groupe (4 128 000 × – 0,0030) | 12 384 | |
| ECV_M | Écarts de conversion – PNC (732 000 × – 0,0030) | 2 196 | |
| EA | Goodwill de SKARVELIN | | 14 580 |

**Réponses tolérées** : écart du goodwill partagé 80 / 20 (– 11 664 / – 2 916), si le choix est justifié par le pourcentage d'intérêt (les deux bases coïncideraient si la juste valeur des PNC était proportionnelle au prix ; 0,25 pt perdu).

**Erreurs fréquentes** : goodwill maintenu à 427 680 € ; écart du goodwill porté en résultat ; écart oublié dans les PNC (`JUR-G04`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 39 à 41, 47 | Méthode du cours de clôture ; écarts en OCI ; part des PNC ; goodwill au cours de clôture | [V] | F04 R13, § 14.2 |
| Capitaux propres au cours de la date d'acquisition ; partage de l'écart du goodwill complet | Usage des sujets | [S] | F04 § 14.2, § 14.3 |

---

### 1.11 a Marge de SKARVELIN sur les pulkas en stock chez NÉVALDE (2 pts)

**Calculs (1,25 pt).**
- Marge en stock : 172 000 × 25 % = **43 000 €**, éliminée à 100 % [V IFRS 10 B86 c) ; F04 R14, § 21.3] (0,5 pt).
- Impôt différé actif : 43 000 × 25 % = **10 750 €** ; la base fiscale du stock chez NÉVALDE (172 000 €) dépasse sa valeur consolidée (129 000 €) ; pourcentage de la société qui détient le stock (manuel, point 7) (0,25 pt).
- Marge nette : **32 250 €**. Marge **montante** (de la filiale vers la mère) : elle est imputée à SKARVELIN, qui l'a réalisée, et partagée selon ses pourcentages d'intérêt : groupe 80 % **25 800 €**, PNC 20 % **6 450 €** [S F04 § 21.3 ; manuel, point 7] (0,5 pt).

**C7 – Bilan – Élimination de la marge de SKARVELIN sur les pulkas en stock chez NÉVALDE** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDA | Impôt différé actif (43 000 × 25 %) | 10 750 | |
| RST.SKARVELIN | Résultat SKARVELIN converti (43 000 × 75 %) | 32 250 | |
| 37 | Stocks de marchandises – NÉVALDE | | 43 000 |

**C7R – Compte de résultat – Marge en stock éliminée** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6037 | Variation des stocks de marchandises (NÉVALDE) | 43 000 | |
| CH_ID | Produit d'impôt différé (43 000 × 25 %) | | 10 750 |
| RES_CR | Résultat | | 32 250 |

**Réponses tolérées** : impôt différé calculé à 22 %, si le candidat justifie le choix du pourcentage du vendeur (0,25 pt perdu, le manuel retenant celui de la société qui détient le stock) ; partage présenté seulement dans le tableau de la question 1.12 a.

**Erreurs fréquentes** : marge imputée à NÉVALDE et laissée en totalité au groupe ; taux de marge appliqué au coût ; élimination limitée à 80 % (`JUR-G04`).

### 1.11 b Ventes internes et dividende (1,5 pt)

**C8R – Compte de résultat – Ventes de SKARVELIN à NÉVALDE** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 701 | Ventes de produits finis (SKARVELIN : 12 000 000 × 0,0860) | 1 032 000 | |
| 607 | Achats de marchandises (NÉVALDE) | | 1 032 000 |

Aucune dette ni créance réciproque ne subsiste au 31/12/2026 : aucune écriture de bilan.

**C9 – Bilan et C9R – Compte de résultat – Dividende reçu de GLISSANDE** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.NEVALDE | Résultat NÉVALDE | 450 000 | |
| RSV.NEVALDE | Réserves NÉVALDE | | 450 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7611 | Revenus des titres de participation (NÉVALDE) | 450 000 | |
| RES_CR | Résultat | | 450 000 |

**Sort du dividende versé à l'associé minoritaire (0,25 pt).** Les 50 000 € versés à l'associé minoritaire de GLISSANDE ne sont pas internes : ils sortent du groupe. Les réserves de GLISSANDE étant présentées après distribution, ils diminuent déjà les PNC ; ils apparaissent comme une distribution dans l'état des variations des capitaux propres (question 1.13).

**Réponses tolérées** : élimination des ventes présentée avec la variation de stock (C7R) dans une seule écriture de compte de résultat.

**Erreurs fréquentes** : dividende éliminé pour 500 000 € ; dividende interne porté en diminution des réserves de GLISSANDE ; ventes éliminées pour 12 000 000 (montant en couronnes) (`JUR-F07`, `JUR-G01`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c), B94 | Élimination des opérations et profits internes ; attribution aux PNC | [V] | F04 R14, § 21.3 |
| Imputation à la société vendeuse, partage 80 / 20 | Manuel du groupe | [S] | F04 § 21.3 |

---

### 1.12 a Partage des capitaux propres de GLISSANDE et de SKARVELIN (2,5 pts)

**GLISSANDE (1 pt).** Capitaux propres retraités : capital 2 000 000 ; réserves 5 000 000 + 112 500 (C1) + 225 000 (C2) = 5 337 500 ; résultat 1 200 000 + 45 000 (C1) – 75 000 (C2) = 1 170 000 ; la subvention (320 000) est sortie des capitaux propres (C3) et la provision pour hausse des prix (210 000) répartie entre réserves, résultat et impôt différé (C1).

| | Total | Groupe (90 %) | PNC (10 %) |
|---|---:|---:|---:|
| Capital et réserves retraités | 7 337 500 | 6 603 750 | 733 750 |
| Élimination des titres | | – 1 800 000 | |
| **Réserves** | | **4 803 750** | **733 750** |
| **Résultat retraité** | 1 170 000 | **1 053 000** | **117 000** |
| **Total** | 8 507 500 | 5 856 750 | **850 750** |

**C10 – Bilan – Élimination des titres GLISSANDE et partage (90 / 10)** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.GLISSANDE | Capital GLISSANDE | 2 000 000 | |
| RSV.GLISSANDE | Réserves GLISSANDE retraitées | 5 337 500 | |
| RST.GLISSANDE | Résultat GLISSANDE retraité | 1 170 000 | |
| 261.NEVALDE | Titres de participation GLISSANDE | | 1 800 000 |
| RSV_G | Réserves consolidées – part du groupe | | 4 803 750 |
| RST_G | Résultat consolidé – part du groupe | | 1 053 000 |
| RSV_M | PNC – réserves | | 733 750 |
| RST_M | PNC – résultat | | 117 000 |

**SKARVELIN (0,5 pt).** Capitaux propres convertis : capitaux propres d'entrée 2 405 920 (C5), résultat 327 230 – marge nette 32 250 (C7) = 294 980, écart de conversion – 85 825.

| | Groupe (80 %) | PNC (20 %) |
|---|---:|---:|
| Capitaux propres d'entrée (2 405 920) | 1 924 736 | 481 184 |
| Titres éliminés / part du goodwill complet | – 2 288 000 + 363 264 | + 64 416 |
| **Réserves** | **0** | **545 600** |
| Écart de conversion de l'actif net (– 85 825) | – 68 660 | – 17 165 |
| Écart de conversion du goodwill (– 14 580) | – 12 384 | – 2 196 |
| **Écarts de conversion** | **– 81 044** | **– 19 361** |
| **Résultat** (294 980) | **235 984** | **58 996** |
| **PNC au 31/12/2026** | | **585 235** |

**C11 – Bilan – Partage du résultat et de l'écart de conversion de l'actif net de SKARVELIN (80 / 20)** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.SKARVELIN | Résultat SKARVELIN converti, marge déduite (327 230 – 32 250) | 294 980 | |
| ECV_G | Écarts de conversion – part du groupe (80 % × 85 825) | 68 660 | |
| ECV_M | Écarts de conversion – PNC (20 % × 85 825) | 17 165 | |
| RST_G | Résultat consolidé – part du groupe (80 % × 294 980) | | 235 984 |
| RST_M | PNC – résultat (20 % × 294 980) | | 58 996 |
| ECV.SKARVELIN | Écart de conversion du bilan converti (solde débiteur) | | 85 825 |

**Réponses tolérées** : présentation des PNC de SKARVELIN par la juste valeur d'entrée (545 600 + 58 996 – 19 361 = 585 235).

**Erreurs fréquentes** : marge interne oubliée dans le résultat partagé ; part des PNC dans le goodwill omise ; capital de GLISSANDE réparti entre groupe et PNC sans élimination des titres (`JUR-G04`).

### 1.12 b Mise en équivalence de VELTRAMONT (1,5 pt)

**Calculs (1 pt).**
- Goodwill compris dans les titres : 1 600 000 – 40 % × 3 500 000 = **200 000 €**, inclus dans la valeur de la participation et non amorti [V IAS 28 § 32 a) ; F05 § 4] (0,25 pt).
- Valeur d'équivalence : 40 % × 4 500 000 + 200 000 = **2 000 000 €** (0,25 pt).
- Quote-part du résultat : 40 % × 400 000 = **160 000 €** ; réserves consolidées : 40 % × (4 100 000 – 3 500 000) = **240 000 €** (contrôle : 2 000 000 – 1 600 000 – 160 000 = 240 000) [V IAS 28 § 10] (0,5 pt).

**C12 – Bilan et C12R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | Titres mis en équivalence VELTRAMONT | 2 000 000 | |
| 261.NEVALDE | Titres de participation VELTRAMONT | | 1 600 000 |
| RSV_G | Réserves consolidées – part du groupe | | 240 000 |
| RST_G | Résultat consolidé – part du groupe | | 160 000 |

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 160 000 | |
| QP_MEE | Quote-part du résultat net des entreprises associées | | 160 000 |

**Erreurs fréquentes** : goodwill oublié dans la valeur d'équivalence (1 800 000) ; mise en équivalence à 55 % (`JUR-G03`).

### 1.12 c Capitaux propres consolidés au 31/12/2026 (2 pts)

**NÉVALDE retraitée (0,25 pt)** : réserves 9 400 000 + 450 000 (C9) = **9 850 000 €** ; résultat 2 100 000 – 450 000 = **1 650 000 €**.

**Tableau (1,25 pt).**

| Société | Réserves consolidées | Résultat part du groupe | Écarts de conversion (groupe) | PNC | dont résultat des PNC |
|---|---:|---:|---:|---:|---:|
| NÉVALDE (retraitée) | 9 850 000 | 1 650 000 | – | – | – |
| GLISSANDE | 4 803 750 | 1 053 000 | – | 850 750 | 117 000 |
| SKARVELIN (goodwill compris) | 0 | 235 984 | – 81 044 | 585 235 | 58 996 |
| VELTRAMONT | 240 000 | 160 000 | – | – | – |
| **Total** | **14 893 750** | **3 098 984** | **– 81 044** | **1 435 985** | **175 996** |

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital (celui de NÉVALDE) | 6 000 000 |
| Réserves consolidées | 14 893 750 |
| Résultat attribuable aux propriétaires de NÉVALDE | 3 098 984 |
| Écarts de conversion | – 81 044 |
| **Capitaux propres attribuables aux propriétaires de NÉVALDE** | **23 911 690** |
| Participations ne donnant pas le contrôle (dont résultat 175 996) | 1 435 985 |
| **Total des capitaux propres** | **25 347 675** |

Résultat net de l'ensemble consolidé : 3 098 984 + 175 996 = **3 274 980 €**.

**Résultat net de l'ensemble consolidé et contrôle (0,5 pt).** Capitaux propres individuels de NÉVALDE et de GLISSANDE (17 500 000 + 8 730 000 = 26 230 000) – subvention (320 000) – impôt différé de la provision pour hausse des prix (52 500) + coûts de développement nets (150 000) + actif net converti de SKARVELIN (2 647 325) – marge nette (32 250) – titres GLISSANDE et SKARVELIN (4 088 000) + goodwill (413 100) + titres VELTRAMONT réévalués (2 000 000 – 1 600 000 = 400 000) = **25 347 675 €**. Résultat : 2 100 000 + 1 200 000 + 327 230 – 450 000 + 45 000 – 75 000 – 32 250 + 160 000 = **3 274 980 €**.

**Réponses tolérées** : écarts de conversion inclus dans les réserves consolidées s'ils sont identifiés.

**Erreurs fréquentes** : capital des filiales ajouté à celui de la mère ; PNC comprises dans les capitaux propres attribuables aux propriétaires ; écart de conversion des PNC laissé dans la part du groupe (`JUR-G01`, `JUR-G04`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 b), B94 | Élimination des titres, partage, PNC dans les capitaux propres | [V] | F05 § 3 ; F03 § 21.2 |
| IAS 28 § 10, 32 a) | Mise en équivalence ; goodwill inclus et non amorti | [V] | F05 § 4 |
| IAS 21 § 41, 47 | Part des PNC dans les écarts ; goodwill au cours de clôture | [V] | F04 § 14.2 |

---

### 1.13 État des variations des capitaux propres de 2026 (4 pts)

**Extrait (2,5 pts).**

| | Capital | Réserves et résultats | Écarts de conversion | Propriétaires de NÉVALDE | PNC | Total |
|---|---:|---:|---:|---:|---:|---:|
| **Au 31/12/2025** | 6 000 000 | 16 093 750 | – | 22 093 750 | 783 750 | 22 877 500 |
| Résultat net de 2026 | | 3 098 984 | | 3 098 984 | 175 996 | 3 274 980 |
| Autres éléments du résultat global (écarts de conversion) | | | – 81 044 | – 81 044 | – 19 361 | – 100 405 |
| **Résultat global de 2026** | | 3 098 984 | – 81 044 | 3 017 940 | 156 635 | 3 174 575 |
| Dividendes | | – 1 200 000 | | – 1 200 000 | – 50 000 | – 1 250 000 |
| Entrée de SKARVELIN : PNC à la juste valeur | | | | – | 545 600 | 545 600 |
| **Au 31/12/2026** | 6 000 000 | 17 992 734 | – 81 044 | 23 911 690 | 1 435 985 | 25 347 675 |

Contrôles : réserves et résultats 16 093 750 + 3 098 984 – 1 200 000 = 17 992 734 = 14 893 750 + 3 098 984 ; PNC 783 750 + 156 635 – 50 000 + 545 600 = 1 435 985 (question 1.12 c). Le dividende de 450 000 € reçu de GLISSANDE, interne, n'apparaît pas.

**L'entrée de SKARVELIN (0,75 pt).** L'état rapproche, pour chaque composante des capitaux propres, l'ouverture et la clôture, en distinguant le résultat net, les autres éléments du résultat global et les transactions avec les propriétaires [V IAS 1 § 106 ; F14 § 2.4]. À la date d'acquisition, les PNC de SKARVELIN sont évaluées à leur juste valeur (545 600 €) [V IFRS 3 § 19] et présentées dans les capitaux propres [V IFRS 10 § 22] : elles entrent dans la colonne des PNC sans modifier les capitaux propres des propriétaires de NÉVALDE (le prix payé a été compensé par l'actif net acquis et le goodwill). Ce n'est ni un élément du résultat global ni un apport en trésorerie au groupe : une ligne distincte la présente [S]. Les 50 000 € versés à l'associé minoritaire de GLISSANDE sont, eux, une distribution [V IAS 1 § 106 d)].

**Lien avec l'état du résultat net et des autres éléments du résultat global (0,75 pt).** La ligne « résultat global » reprend le total de cet état : résultat net 3 274 980, autres éléments – 100 405, résultat global 3 174 575, attribué aux propriétaires de NÉVALDE (3 017 940) et aux PNC (156 635) [V IAS 1 § 81A, 81B, 106 a) ; F14 § 2.3]. Les écarts de conversion sont des éléments **qui seront reclassés** en résultat à la sortie de SKARVELIN [V IAS 21 § 48 ; IAS 1 § 82A] ; leur cumul forme une composante distincte des capitaux propres [V IAS 1 § 108 ; IAS 21 § 41] ; lors de la sortie, la part attribuée aux PNC est décomptabilisée sans être reclassée en résultat [V IAS 21 § 48B ; F04 § 14.2].

**Réponses tolérées** : extrait sans la ligne de sous-total « résultat global », si le lien est expliqué ; écarts de conversion présentés dans la colonne des réserves avec une ligne de détail.

**Erreurs fréquentes** : entrée de SKARVELIN portée dans les capitaux propres des propriétaires ; dividende de GLISSANDE à NÉVALDE présenté comme une distribution ; écarts de conversion portés dans le résultat net ; capitaux propres d'ouverture comprenant SKARVELIN (`JUR-F07`, `JUR-G04`).

**Références normatives (1.13)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 81A, 81B, 82A, 106, 108 | Résultat global et son attribution ; contenu de l'état des variations ; composantes | [V] | F14 § 2.3, § 2.4 |
| IFRS 3 § 19 ; IFRS 10 § 22 | PNC à la juste valeur, dans les capitaux propres | [V] (ligne distincte : S) | F05 § 2 ; F03 § 21.2 |
| IAS 21 § 41, 48, 48B | Écarts cumulés ; reclassement à la sortie ; part des PNC | [V] | F04 § 14.2 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption, effets, texte comptable ; comparaison avec la cession des actions | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : conditions, MIÉLANDRE, engagements d'ORANDINE, Mme ROUBIALE, mali | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Valeurs d'échange, parité, actions à rémunérer et à émettre, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 2,5 |
| 2.4 Soulte, plafond légal, équité, parité minimale | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.5 Contrôle, sens, base d'évaluation | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.6 Provision pour impôts, fonds commercial, composition et quotes-parts de l'apport | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 2,5 |
| 2.7 a) Mali | `1.2.e` Calculer et analyser le boni ou mali de fusion | 1 |
| 2.7 b) Absence de part inscrite à l'actif, nature et traitement | `1.2.e` | 1,5 |
| 2.7 c) Prix de 2021 ; comparaison avec la valeur comptable | `1.2.e` | 1,5 |
| 2.8 a) ORANDINE : prime, capital, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante et l'absorbée | 2 |
| 2.8 b) MIÉLANDRE : transmission, droits et règlement | `1.3.a` | 1,5 |
| 2.9 Mali et annulation des actions MIÉLANDRE | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 1,5 |
| 2.10 Frais ; provision pour impôts au 31/12/2027 | `1.3.c` Passer les écritures complémentaires | 1 |
| 2.11 Note à Mme FERAUDIN | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1,5 |
| **Total** | | **25** |

---

### 2.1 L'opération et la cession envisagée (2 pts)

- *Fusion-absorption (0,5 pt).* ORANDINE, société existante, reçoit l'ensemble du patrimoine de MIÉLANDRE [V C. com. L. 236-1, al. 1, F01 § 1]. MIÉLANDRE est dissoute sans liquidation ; son actif et son passif sont transmis à ORANDINE à titre universel, dans l'état où ils se trouvent à la réalisation, le 1er juin 2027 [V C. com. L. 236-3, I, F01 § 1] : l'atelier de Forcalquier, le matériel, les stocks, les créances, la trésorerie, l'emprunt et les autres dettes passent à ORANDINE sans être cédés un à un.
- *Effets pour les associés (0,5 pt).* Mme ROUBIALE devient associée d'ORANDINE : elle reçoit 9 600 actions nouvelles et une soulte de 48 000 € (voir 2.3 et 2.4) [V L. 236-3, I]. ORANDINE ne peut pas recevoir ses propres actions en échange des 2 000 actions MIÉLANDRE qu'elle détient : ces actions ne sont pas échangées [V L. 236-3, II, 1°, F01 § 5.1] ; elles sont annulées, et seule la quote-part de 80 % de l'apport est rémunérée (fusion-renonciation). La famille FERAUDIN garde ses 40 000 actions.
- *Texte comptable (0,25 pt).* L'opération est enregistrée dans les comptes individuels des deux sociétés selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié) [V art. 710-1 et 710-2, F01 § 1].
- *Cession des actions (0,75 pt).* Mme ROUBIALE vendrait ses 8 000 actions pour un prix en numéraire (2 160 000 € à la valeur retenue, 270 € par action), qu'ORANDINE devrait financer alors qu'elle n'a que 700 000 € de disponibilités (annexe 2.5). Elle sortirait entièrement du capital, et la plus-value de cession serait réalisée et imposable l'année de la vente ; avec la fusion, elle reçoit des actions ORANDINE et une soulte, sans imposition l'année de l'échange sauf à hauteur de la soulte (voir 2.2), et reste associée minoritaire de la société qui exploite son ancienne entreprise. Pour MIÉLANDRE, la cession ne changerait rien au patrimoine : la société subsisterait, filiale à 100 % d'ORANDINE, avec ses propres comptes ; la fusion la fait disparaître et réunit les deux patrimoines dans une seule société. Les clauses que Mme ROUBIALE pourrait négocier (fonctions, conditions d'une cession future de ses actions ORANDINE) relèvent des aspects juridiques, hors de la mission : aucun avis n'est attendu sur ce point.

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions (0,5 pt).* Les deux sociétés sont passibles de l'IS [V CGI art. 210 C-1, F02 § 1]. L'opération entre dans la définition fiscale de la fusion : MIÉLANDRE transmet tout son patrimoine, lors de sa dissolution sans liquidation, à une société préexistante, contre des actions de celle-ci et une **soulte qui ne dépasse pas 10 % de la valeur nominale des actions attribuées** (48 000 € pour un plafond de 48 000 €, voir 2.4) [V CGI art. 210-0 A, I, 1° a, F02 § 1] ; la renonciation d'ORANDINE à recevoir ses propres actions ne la fait pas sortir de cette définition [V même art., I, 3°]. Le motif économique est réel (rapprochement de deux fabricants qui ont les mêmes clients, transmission de l'entreprise, annexe 2.2), ce qui écarte la présomption de fraude ou d'évasion fiscales [V même art., III].
- *Conséquences pour MIÉLANDRE (0,5 pt).* Les plus-values dégagées sur les éléments apportés ne sont pas soumises à l'IS [V CGI art. 210 A-1, F02 § 2] : terrain 120 000 €, bâtiment 300 000 €, fonds commercial 755 000 €, soit **1 175 000 €** ; le produit de 1 100 000 € que MIÉLANDRE constate en comptabilité (2.8 b) n'est donc pas imposé. Le régime ne couvre pas son résultat courant : le bénéfice du 1er janvier au 31 mai 2027 (150 000 € en comptabilité) est imposé immédiatement, sur une déclaration spéciale [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] ; l'impôt est déjà compris dans les dettes fiscales (annexe 2.3). MIÉLANDRE n'a aucun déficit reportable : la question de leur transfert ne se pose pas.
- *Engagements d'ORANDINE appliqués aux éléments reçus (0,75 pt).* Le traité les mentionne [V CGI art. 210 A-3, F02 § 4] :
  - reprise des provisions dont l'imposition est différée et substitution pour les résultats différés : sans objet, MIÉLANDRE n'en a pas (annexe 2.3) ;
  - **terrain et fonds commercial** (immobilisations non amortissables ; le fonds n'est pas amorti) : plus-value d'une cession future calculée d'après leur valeur fiscale chez MIÉLANDRE, 80 000 € pour le terrain et zéro pour le fonds commercial, créé par MIÉLANDRE [V 210 A-3 c et d, al. 2, F02 § 4] ;
  - **bâtiment** (bien amortissable) : plus-value de 300 000 € réintégrée dans le résultat imposable d'ORANDINE par parts égales ; elle représente 100 % de la plus-value nette sur biens amortissables (plus de 90 %), d'où une réintégration sur la durée moyenne pondérée d'amortissement de la construction, 15 ans ici, soit **20 000 € par an**, une part entière dès 2027 (annexe 2.4) [V 210 A-3 d, BOI-IS-FUS-10-20-40-20 § 100 et 110, F02 § 2 et § 4 d] ; en contrepartie, les amortissements sont calculés sur la valeur d'apport de 820 000 € ; une cession du bâtiment rendrait immédiatement imposable la fraction non encore réintégrée [V 210 A-3 d] ;
  - **stocks** : inscrits pour 260 000 €, leur valeur fiscale chez MIÉLANDRE : aucun profit à comprendre dans le résultat de 2027 [V 210 A-3 e].
- *Mme ROUBIALE (0,5 pt).* L'échange de ses actions MIÉLANDRE contre des actions ORANDINE n'est pas imposé au titre de l'année de l'échange [V CGI art. 150-0 B, al. 1, F02 § 2 quater]. La soulte n'excède pas 10 % du nominal des titres reçus (48 000 € = 10 % × 9 600 × 50 €), condition remplie de justesse ; la plus-value est toutefois **imposée à concurrence de la soulte** en 2027 [V même art., al. 3]. Sa plus-value, 8 000 × (270 – 40) = 1 840 000 €, dépassant la soulte, **48 000 €** sont imposables en 2027.
- *Mali (0,25 pt).* Les titres annulés sont des titres de participation détenus depuis plus de deux ans (2021) : le mali, qui n'a pas de part technique (2.7), est en principe une **moins-value à long terme** [V BOI-IS-FUS-10-50-20 § 50, F02 § 2 ter]. Les moins-values nettes à long terme de cette catégorie ne sont ni imputables ni reportables [V CGI art. 219, I-a quinquies, F02 § 2 ter] ; ORANDINE n'ayant aucune plus-value de cette catégorie en 2027 (annexe 2.5), la charge de 60 000 € est réintégrée extra-comptablement, sans économie d'impôt.

---

### 2.3 Parité, actions émises et répartition du capital (2,5 pts)

- *Valeurs unitaires et parité exacte (0,75 pt).* ORANDINE : 8 800 000 / 40 000 = **220 €** ; MIÉLANDRE : 2 700 000 / 10 000 = **270 €**. Parité exacte : 270 / 220 = **27 / 22** (270 = 2 × 3³ × 5 ; 220 = 2² × 5 × 11), soit 1,2273 action ORANDINE par action MIÉLANDRE [V méthode du corrigé du sujet zéro, F01 § 4]. La parité se calcule sur les valeurs réelles fournies, quelle que soit la base d'évaluation des apports [V PCG art. 740-1, F01 § 1]. Le traité retient 6 pour 5 (1,2), un peu moins, compensé par une soulte.
- *Actions à rémunérer et à émettre (1 pt).* ORANDINE renonce pour ses 2 000 actions : **8 000** actions MIÉLANDRE à rémunérer, soit 1 600 lots de 5 actions. Actions ORANDINE à émettre : 8 000 × 6 / 5 = **9 600 actions** ; augmentation de capital : 9 600 × 50 = **480 000 €** [F01 § 4 et § 5.1].
- *Répartition du capital (0,75 pt).*

| Associé | Actions | Part du capital et des voix |
|---|---:|---:|
| Famille FERAUDIN | 40 000 | **80,65 %** |
| Mme ROUBIALE | 9 600 | **19,35 %** |
| **Total** | **49 600** | **100 %** |

Les 2 000 actions MIÉLANDRE d'ORANDINE disparaissent sans contrepartie en actions : le capital ne compte que les 40 000 actions anciennes et les 9 600 actions nouvelles. La famille FERAUDIN garde la majorité des voix.

---

### 2.4 Soulte, plafond légal et équité (2 pts)

- *Montant (0,5 pt).* Par lot de 5 actions MIÉLANDRE : 5 × 270 – 6 × 220 = 1 350 – 1 320 = **30 €**, soit **6 € par action** MIÉLANDRE ; au total : 8 000 × 6 = **48 000 €**.
- *Contrainte légale (0,5 pt).* La soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 9 600 × 50 = **48 000 €**. La soulte est **égale au plafond** : elle est **légale**. Le plafond se calcule sur les actions ORANDINE remises à Mme ROUBIALE, non sur le nominal des actions MIÉLANDRE ni sur l'ensemble des 10 000 actions de l'absorbée.
- *Équité (0,5 pt).*
  - Mme ROUBIALE : par action, 6/5 × 220 + 6 = 264 + 6 = **270 €** ; au total, 9 600 × 220 + 48 000 = 2 112 000 + 48 000 = **2 160 000 €** = 8 000 × 270 [V F01 § 4, équité].
  - Famille FERAUDIN : après l'opération, ORANDINE vaut 8 800 000 – 540 000 (participation annulée, déjà comprise dans sa valeur) + 2 700 000 (patrimoine reçu) – 48 000 (soulte) = **10 912 000 €** pour 49 600 actions, soit **220 €** par action : la valeur de ses 40 000 actions est inchangée.
- *Parité plus faible (0,5 pt).* Pour une parité de *p* actions ORANDINE par action MIÉLANDRE, la soulte par action vaut 270 – 220 *p* et le plafond 10 % × 50 × *p* = 5 *p* ; la soulte n'est légale que si 270 – 220 *p* ≤ 5 *p*, soit *p* ≥ 1,2. La parité de 6 pour 5 est donc la **plus faible parité possible** : une parité inférieure (1 pour 1, par exemple, avec 50 € de soulte par action, soit 400 000 € pour un plafond de 40 000 €) émettrait moins d'actions et augmenterait la soulte au-delà du plafond ; l'opération sortirait en outre de la définition fiscale de la fusion (régime de faveur perdu) et du sursis de Mme ROUBIALE (2.2). Une parité plus proche de 27/22 réduirait au contraire la soulte.

---

### 2.5 Contrôle, sens et base d'évaluation (2 pts)

- *Contrôle distinct (0,75 pt).* ORANDINE ne détient que 20 % du capital et des voix de MIÉLANDRE, sans pacte ni droit particulier, face à Mme ROUBIALE qui en détient 80 % : elle ne la contrôle pas de manière exclusive [V PCG art. 741-2, renvoi à l'art. 211-3 du règlement ANC n° 2020-01, F01 § 2.1]. MIÉLANDRE ne détient aucune action ORANDINE, et aucune société mère ne contrôle les deux : ORANDINE est contrôlée par des personnes physiques (famille FERAUDIN), MIÉLANDRE par une personne physique (Mme ROUBIALE), et le contrôle s'apprécie au niveau des seules personnes morales [V art. 741-1 et IR 3, recueil p. 390, annexe 2.6]. Les deux sociétés sont **sous contrôle distinct** à la date de réalisation.
- *Sens (0,75 pt).* Aucune personne morale n'est actionnaire principal de l'une ou de l'autre société : pour une fusion entre deux sociétés contrôlées par des personnes physiques, sans lien de contrôle entre elles, l'opération est **réputée réalisée à l'endroit** [V IR 3 sous l'art. 741-1, recueil p. 390, F01 § 2.2, annexe 2.6]. L'analyse économique concorde : la famille FERAUDIN garde le contrôle d'ORANDINE (80,65 % après l'opération, voir 2.3) et Mme ROUBIALE, avec 19,35 %, ne prend pas le contrôle de l'absorbante ; la cible est MIÉLANDRE, l'initiatrice ORANDINE [V art. 742-1, F01 § 2.2].
- *Base d'évaluation (0,5 pt).* Sous contrôle distinct, une fusion à l'endroit est traitée comme une prise de contrôle : les apports sont évalués à la **valeur réelle** [V art. 743-1, cas (4), F01 § 2.3]. ORANDINE inscrit chaque élément pour sa valeur réelle, y compris les éléments que MIÉLANDRE n'avait pas comptabilisés (fonds commercial, impôt différé passif) [V art. 744-1, F01 § 3.1].

---

### 2.6 Actif net apporté à la valeur réelle (2,5 pts)

- *Provision pour impôts (0,75 pt).* Sous le régime de faveur, la plus-value du bâtiment, bien amortissable, sera réintégrée dans le résultat imposable d'ORANDINE (2.2) : l'impôt qui s'y rapporte est un passif identifié de l'apport, 25 % × 300 000 = **75 000 €**, inscrit en provision pour impôts [V art. 744-1, F01 § 3.3]. Aucun impôt différé sur la plus-value du terrain, conservé par ORANDINE (convention de l'annexe 2.4), ni sur le fonds commercial, écart non identifié [F01 § 3.3 et § 11, point 3].
- *Fonds commercial (0,75 pt).* Valeur des éléments identifiés : actif net comptable 1 600 000 + 120 000 + 300 000 – 75 000 = **1 945 000 €** ; fonds commercial = 2 700 000 – 1 945 000 = **755 000 €**, écart positif entre la valeur globale de MIÉLANDRE et les éléments identifiés, inscrit sur la ligne « fonds commercial » du traité [V art. 744-1, F01 § 3.1].
- *Composition (0,5 pt).*

| Élément apporté | Valeur réelle |
|---|---:|
| Fonds commercial | 755 000 |
| Terrain | 200 000 |
| Bâtiment | 820 000 |
| Matériel de fabrication et de conditionnement | 330 000 |
| Matières premières | 110 000 |
| Produits finis | 150 000 |
| Clients | 560 000 |
| Disponibilités | 450 000 |
| **Total des actifs** | **3 375 000** |
| Provision pour impôts | – 75 000 |
| Emprunt bancaire | – 280 000 |
| Fournisseurs | – 190 000 |
| Dettes sociales | – 50 000 |
| Dettes fiscales | – 80 000 |
| **Actif net apporté** | **2 700 000** |

  L'actif net apporté est égal à la valeur globale de MIÉLANDRE retenue pour la parité : à la valeur réelle, le fonds commercial est l'écart qui réalise cette égalité.
- *Quotes-parts (0,5 pt).* Quote-part rémunérée (actions de Mme ROUBIALE) : 80 % × 2 700 000 = **2 160 000 €** ; quote-part non rémunérée (actions détenues par ORANDINE) : 20 % × 2 700 000 = **540 000 €** [F01 § 5.1].

---

### 2.7 Mali de fusion (4 pts)

**a) Calcul (1 pt).** Quote-part de l'actif net reçu correspondant aux 2 000 actions détenues : **540 000 €** ; valeur nette comptable des titres : 600 000 € (jamais dépréciés). Mali = 600 000 – 540 000 = **60 000 €** [V art. 745-3, F01 § 5.3].

**b) Nature et traitement (1,5 pt)**
- *Aucune part inscrite à l'actif (0,75 pt).* La part du mali qui s'inscrit à l'actif correspond, à hauteur de la participation, aux plus-values latentes sur les éléments de l'absorbée, inscrits ou non à son bilan, diminuées des passifs non comptabilisés (annexe 2.6) [V art. 745-4, F01 § 5.3]. Ici, les apports sont repris à la valeur réelle : les 540 000 € reçus comprennent déjà 20 % de toutes les plus-values latentes (terrain, bâtiment, fonds commercial), impôt différé déduit. Aucune plus-value ne reste à laquelle rattacher une partie du mali ; l'inscrire à l'actif (au fonds commercial, par exemple) compterait deux fois la même valeur. Le PCG traite d'ailleurs le mali dans une sous-section consacrée aux opérations évaluées à la valeur comptable (annexe 2.6).
- *Nature et comptabilisation (0,75 pt).* Le mali est donc en totalité la **dépréciation des titres MIÉLANDRE** que leur valeur imposait au moment de la fusion : comptabilisé dans le **résultat financier** de 2027, au compte 6866 Dotations pour dépréciation des éléments financiers, puis annulé avec les titres (2.9) [V art. 745-4, second tiret ; F01 § 5.3, ajout du 25/11/2026, et § 9].

**c) Analyse (1,5 pt)**
- *Prix de 2021 (0,5 pt).* ORANDINE a payé 300 € une action qui vaut 270 € en 2027 : 2 000 × (300 – 270) = **60 000 €**, montant du mali. Le mali ne vient donc pas de plus-values latentes non comptabilisées, mais d'une perte de valeur de MIÉLANDRE depuis l'achat : perte du principal client en 2025, puis échec, en mars 2027, de la négociation qui justifiait de ne pas déprécier les titres au 31 décembre 2026 (annexe 2.5). La fusion ne crée pas cette perte : elle la rend visible en remplaçant les titres par le patrimoine qu'ils représentent.
- *Comparaison avec une fusion à la valeur comptable (1 pt).* Quote-part de l'actif net comptable : 20 % × 1 600 000 = 320 000 € ; mali : 600 000 – 320 000 = **280 000 €**. Il se décomposerait en une part inscrite à l'actif de 20 % × (120 000 + 300 000 + 755 000 – 75 000) = **220 000 €**, correspondant aux plus-values latentes non reprises (mali technique, affecté au terrain, au bâtiment et au fonds commercial), et une dépréciation de **60 000 €** en résultat financier. La part qui représente une perte, 60 000 €, est la même dans les deux cas : la base d'évaluation change la présentation des plus-values (dans les actifs eux-mêmes à la valeur réelle, dans un mali à l'actif à la valeur comptable), pas la perte de valeur de la participation.

---

### 2.8 Écritures du 1er juin 2027 (3,5 pts)

**a) ORANDINE (2 pts)**

*Prime de fusion (0,5 pt).* Quote-part rémunérée de l'apport – augmentation de capital – soulte : 2 160 000 – 480 000 – 48 000 = **1 632 000 €** [F01 § 4 et § 9].

**F1 — Augmentation de capital et soulte (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (80 % × 2 700 000) | 2 160 000 | |
| 101 Capital (9 600 actions × 50 €) | | 480 000 |
| 1042 Primes de fusion | | 1 632 000 |
| 512 Banques (soulte versée à Mme ROUBIALE) | | 48 000 |

**F2 — Apports de MIÉLANDRE à la valeur réelle (1 pt).** Actifs à la valeur réelle avec le fonds commercial (0,5 pt) ; provision pour impôts et dettes, 4561 crédité de l'actif net apporté (0,5 pt).

| Compte | Débit | Crédit |
|---|---:|---:|
| 207 Fonds commercial | 755 000 | |
| 211 Terrains | 200 000 | |
| 2131 Bâtiments | 820 000 | |
| 2154 Matériels industriels | 330 000 | |
| 31 Matières premières et fournitures | 110 000 | |
| 355 Produits finis | 150 000 | |
| 411 Clients | 560 000 | |
| 512 Banques | 450 000 | |
| 1523 Provisions pour impôts (25 % × 300 000) | | 75 000 |
| 164 Emprunts auprès des établissements de crédit | | 280 000 |
| 401 Fournisseurs | | 190 000 |
| 431 Sécurité sociale (dettes sociales) | | 50 000 |
| 44 État et autres collectivités publiques (dettes fiscales) | | 80 000 |
| 4561 Associés – Comptes d'apport en société | | 2 700 000 |
| **Total** | **3 375 000** | **3 375 000** |

À la valeur réelle, le bâtiment et le matériel sont inscrits pour leur valeur d'apport, sans reprise des amortissements de MIÉLANDRE. Après F1, F2 et l'annulation des titres (F7, en 2.9), le compte 4561 est soldé.

**b) MIÉLANDRE (1,5 pt)**

À la valeur réelle, l'apport fait naître sur ORANDINE une créance de 2 700 000 € ; l'écart avec l'actif net comptable transmis (1 600 000 €) est un produit de 1 100 000 €, au compte 778 selon la convention de l'annexe 2.7, non imposable (2.2).

**F3 — Transmission de l'actif et du passif (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 467 Divers comptes débiteurs et produits à recevoir – ORANDINE (apport) | 2 700 000 | |
| 2813 Amortissements des constructions | 440 000 | |
| 2815 Amortissements des installations, matériel et outillage industriels | 490 000 | |
| 164 Emprunts auprès des établissements de crédit | 280 000 | |
| 401 Fournisseurs | 190 000 | |
| 431 Sécurité sociale | 50 000 | |
| 44 État et autres collectivités publiques | 80 000 | |
| 211 Terrains | | 80 000 |
| 2131 Bâtiments | | 960 000 |
| 2154 Matériels industriels | | 820 000 |
| 31 Matières premières et fournitures | | 110 000 |
| 355 Produits finis | | 150 000 |
| 411 Clients | | 560 000 |
| 512 Banques | | 450 000 |
| 778 Autres produits exceptionnels (2 700 000 – 1 600 000) | | 1 100 000 |
| **Total** | **4 230 000** | **4 230 000** |

**F4 — Droits des associés (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 101 Capital | 400 000 | |
| 1061 Réserve légale | 40 000 | |
| 1068 Autres réserves | 1 010 000 | |
| 120 Résultat de l'exercice – bénéfice (150 000 + 1 100 000) | 1 250 000 | |
| 456 Associés – Opérations sur le capital (ORANDINE, 20 %) | | 540 000 |
| 456 Associés – Opérations sur le capital (Mme ROUBIALE, 80 %) | | 2 160 000 |

**F5 — Règlement des droits par ORANDINE (0,25 pt).** Mme ROUBIALE reçoit directement 9 600 actions et 48 000 € ; ORANDINE renonce à recevoir des actions pour sa part.

| Compte | Débit | Crédit |
|---|---:|---:|
| 456 Associés – Opérations sur le capital (Mme ROUBIALE) | 2 160 000 | |
| 456 Associés – Opérations sur le capital (ORANDINE) | 540 000 | |
| 467 Divers comptes débiteurs et produits à recevoir – ORANDINE (apport) | | 2 700 000 |

Après F3 à F5, aucun compte de MIÉLANDRE ne présente de solde.

---

### 2.9 Mali et annulation des actions MIÉLANDRE chez ORANDINE (1,5 pt)

*Justification (0,25 pt).* Le mali étant une dépréciation, il est d'abord constaté comme telle, puis les titres sont annulés pour leur valeur nette contre la quote-part non rémunérée de l'apport [V F01 § 9 : le schéma 6866 / 261 est une présentation abrégée de 6866 / 2961 suivi de l'annulation des titres nets].

**F6 — Dépréciation des titres à la date de la fusion (0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 6866 Dotations pour dépréciation des éléments financiers | 60 000 | |
| 2961 Dépréciations des titres de participation (MIÉLANDRE) | | 60 000 |

**F7 — Annulation des 2 000 actions MIÉLANDRE (0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 4561 Associés – Comptes d'apport en société (20 % × 2 700 000) | 540 000 | |
| 2961 Dépréciations des titres de participation (MIÉLANDRE) | 60 000 | |
| 261 Titres de participation (2 000 actions MIÉLANDRE) | | 600 000 |
| **Total** | **600 000** | **600 000** |

Le compte 4561 est soldé (débit 2 160 000 + 540 000 ; crédit 2 700 000).

---

### 2.10 Écritures complémentaires chez ORANDINE (1 pt)

- *Frais (0,5 pt).* Les frais de fusion peuvent être inscrits en frais d'établissement ou imputés sur les primes de fusion ; ORANDINE les impute sur la prime, pour leur montant net d'impôt (annexe 2.7) [V PCG art. 212-9, F01 § 7] : 24 000 × 75 % = **18 000 €** imputés ; l'économie d'impôt de 6 000 € diminue l'IS dû. La prime (1 632 000 €) suffit largement.

**F8 — Honoraires de l'opération (1er juin 2027)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1042 Primes de fusion (24 000 × 75 %) | 18 000 | |
| 444 État – Impôts sur les bénéfices (24 000 × 25 %) | 6 000 | |
| 512 Banques | | 24 000 |

- *Provision pour impôts au 31 décembre 2027 (0,5 pt).* La provision intégrée à l'apport est reprise en résultat à mesure de son utilisation, c'est-à-dire à mesure que l'impôt qu'elle représente devient dû [V art. 744-1, F01 § 3.3] : en 2027, ORANDINE réintègre 300 000 / 15 = 20 000 € de plus-value et supporte 5 000 € d'impôt à ce titre (2.2) ; elle reprend **5 000 €** de provision. La provision (70 000 € au 31 décembre 2027) sera reprise de 5 000 € chaque année jusqu'en 2041, sauf cession du bâtiment, qui rendrait le solde immédiatement exigible. ORANDINE n'avait pas d'autre écriture complémentaire à passer : MIÉLANDRE n'a ni provision réglementée, ni amortissement dérogatoire, ni subvention à reconstituer, et aucune créance ni dette entre les deux sociétés.

**F9 — Reprise de la provision pour impôts (31 décembre 2027)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 1523 Provisions pour impôts | 5 000 | |
| 7875 Reprises sur provisions exceptionnelles | | 5 000 |

---

### 2.11 Note à Mme FERAUDIN, présidente d'ORANDINE (1,5 pt)

**Capitaux propres au 1er juin 2027 (0,75 pt)**

| Poste | 31/05/2027 | Effet de l'opération | 01/06/2027 |
|---|---:|---:|---:|
| Capital (49 600 actions de 50 €) | 2 000 000 | + 480 000 | 2 480 000 |
| Primes de fusion | 0 | + 1 632 000 – 18 000 | 1 614 000 |
| Réserve légale | 200 000 | | 200 000 |
| Autres réserves | 3 900 000 | | 3 900 000 |
| Résultat de l'exercice en cours | 260 000 | – 60 000 | 200 000 |
| **Capitaux propres** | **6 360 000** | **+ 2 034 000** | **8 394 000** |

Rapprochement : 2 160 000 (apport rémunéré) – 48 000 (soulte) – 18 000 (frais nets) – 60 000 (mali) = **+ 2 034 000 €**. Barème : tableau (0,5), rapprochement (0,25).

**Résultat, trésorerie et capital (0,75 pt)**
- *Résultat de 2027 (0,25 pt).* Le mali de 60 000 € est une charge financière qui réduit le résultat de 2027 sans sortie de trésorerie, et sans économie d'impôt (2.2) ; il constate la perte de valeur de la participation achetée en 2021. Le fonds commercial de 755 000 € entre à l'actif sans amortissement. La reprise annuelle de 5 000 € de provision compense l'impôt sur la plus-value réintégrée : l'effet net sur le résultat est nul.
- *Trésorerie (0,25 pt).* ORANDINE reçoit les 450 000 € de disponibilités de MIÉLANDRE et paie 48 000 € de soulte et 24 000 € d'honoraires : 700 000 + 450 000 – 48 000 – 24 000 = **1 078 000 €** au 1er juin 2027 ; l'emprunt de MIÉLANDRE (280 000 €) s'ajoute à ses propres emprunts. La cession en numéraire aurait exigé 2 160 000 €.
- *Mme ROUBIALE (0,25 pt).* Elle détient **19,35 %** du capital et des voix (9 600 actions valant 2 112 000 €) et a reçu 48 000 € en espèces ; la famille FERAUDIN garde **80,65 %** et le contrôle d'ORANDINE, et la valeur de son action reste de 220 € (2.4). Le sort des actions de Mme ROUBIALE à son départ en retraite (rachat par la famille, cession à un tiers) reste à organiser hors de la présente mission.

---

### Réponses tolérées
- **2.1** : comparaison avec la cession limitée à Mme ROUBIALE (prix en numéraire, sortie du capital, imposition l'année de la vente), sans le sort de MIÉLANDRE : item accordé pour moitié.
- **2.2** : engagements cités sans les appliquer à chaque élément : item accordé pour moitié ; réintégration du bâtiment sur 15 ans justifiée par la seule règle des constructions, sans la règle des 90 % : accordée (la durée est la même ici) ; fonds commercial rattaché au c sans l'hypothèse de non-amortissement : accordé ; mali présenté comme une moins-value à long terme non déductible sans le détail de la règle d'imputation : accordé.
- **2.3** : parité exacte donnée en décimal (1,2273) si la parité retenue et les 9 600 actions sont exactes ; pourcentages arrondis à une décimale (80,6 % / 19,4 %).
- **2.4** : équité vérifiée par lot (1 350 € = 1 320 + 30) sans le calcul de la valeur d'ORANDINE après l'opération : item accordé pour moitié ; parité minimale montrée par un contre-exemple chiffré sans l'inégalité générale : item accordé.
- **2.5** : sens établi par l'analyse économique (la famille FERAUDIN garde le contrôle, Mme ROUBIALE ne le prend pas) sans le commentaire de l'ANC : item accordé pour moitié.
- **2.8** : F1 présentée sans la soulte, puis 4561 / 512 pour 48 000 € ; stocks en 37 ou en 32 si l'intitulé est clair ; dettes sociales et fiscales sur une seule ligne de compte 44 ou 43 ; F4 et F5 réunies ; autres comptes de tiers cohérents chez MIÉLANDRE ; résultat de transmission enregistré dans un autre compte de produits exceptionnels avec la même justification.
- **2.9** : mali passé directement en 6866 dans l'écriture d'annulation (4561 540 000 et 6866 60 000 au débit, 261 600 000 au crédit), présentation abrégée admise par la fiche : F6 et F7 accordées si le candidat indique que la charge est une dépréciation financière.
- **2.10** : frais inscrits en frais d'établissement (2013) avec justification : item accordé pour moitié, l'annexe 2.7 fixant l'imputation sur la prime.
- **2.11** : capitaux propres présentés avant l'imputation des frais (8 412 000 €) si la variation est expliquée ; toute autre présentation exacte et cohérente.

### Erreurs fréquentes (rapports du jury)
- `JUR-R02` Mali mal analysé : 60 000 € inscrits en 207 ou en 2081 Mali de fusion sur actifs incorporels, alors que le fonds commercial est déjà repris à sa valeur réelle ; mali calculé sur la quote-part de l'actif net comptable (280 000 €) alors que les apports sont à la valeur réelle.
- `JUR-R01` Prime fausse : calculée sur 2 700 000 € (2 172 000 €), sans déduire la soulte (1 680 000 €), ou en oubliant que la quote-part de 540 000 € n'est pas rémunérée.
- `JUR-R05` Adaptation insuffisante à la renonciation : 12 000 actions émises pour les 10 000 actions MIÉLANDRE, répartition calculée sur 52 000 actions, plafond de la soulte calculé sur le nominal des actions MIÉLANDRE (10 % × 320 000 = 32 000 €, soulte jugée illégale).
- `JUR-F04` F2, F3 et F7 non vérifiées (égalité des débits et des crédits).
- Propres au cas : contrôle commun retenu parce qu'ORANDINE est associée de MIÉLANDRE ; opération qualifiée à l'envers faute de personne morale actionnaire principal ; impôt différé calculé sur le terrain (105 000 €, fonds commercial 785 000 €) malgré la convention de l'annexe 2.4 ; amortissements de MIÉLANDRE repris chez ORANDINE à la valeur réelle ; soulte présentée comme imposable chez ORANDINE ; frais imputés pour leur montant brut.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1 (al. 1 et 3), L. 236-3 (I et II 1°) ; PCG art. 710-1, 710-2, 740-1 | Définition et effets de la fusion, soulte limitée à 10 % du nominal des actions attribuées, pas d'échange des actions détenues par l'absorbante, champ du titre VII, parité calculée sur les valeurs réelles | [V] relus le 26/12/2026 ; PCG p. 81-82 | F01 § 1, § 4 et § 5.1 |
| PCG art. 741-1, 741-2, 742-1, 743-1 ; recueil ANC, IR 3 sous l'art. 741-1 | Contrôle distinct ; sociétés contrôlées par des personnes physiques : fusion réputée à l'endroit ; valeur réelle | [V] p. 82-84 ; recueil p. 390, relu le 26/12/2026 | F01 § 2.1 à § 2.3 |
| PCG art. 744-1 | Valeurs réelles des éléments, inscrits ou non, fonds commercial résiduel, impôt différé passif, reprise de la provision selon son utilisation | [V] p. 85 | F01 § 3.1 et § 3.3 |
| Corrigé du sujet zéro | Parité en fraction irréductible, équité ; aucun impôt différé sur un terrain conservé (convention) | [V] p. imprimées 213-216 | F01 § 3.3, § 4 et § 11 |
| PCG art. 745-1, 745-3, 745-4 ; recueil ANC p. 397-399 | Mali, sous-section des opérations à la valeur comptable, mali technique, dépréciation en résultat financier | [V] p. 86-87 | F01 § 5.1, § 5.3 et § 9 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais de fusion imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| CGI art. 210 C-1, 210-0 A (I 1° a, I 3° et III), 210 A-1 et 210 A-3 ; BOI-IS-FUS-10-20-30 § 210 et 330 ; BOI-IS-FUS-10-20-40-20 § 100 à 120 | Conditions du régime de faveur, soulte, fusion-renonciation, plus-values non imposées, résultat de la période imposé, engagements, réintégration de la plus-value des constructions | [V] relus le 26/12/2026 | F02 § 1, § 2 et § 4 |
| BOI-IS-FUS-10-50-20 § 50 ; CGI art. 219, I-a quinquies | Mali : moins-value à long terme sur titres de participation, ni imputable ni reportable | [V] | F02 § 2 ter |
| CGI art. 150-0 B | Échange de titres d'un associé personne physique lors d'une fusion, condition de soulte et imposition à concurrence de la soulte | [V] relu le 26/12/2026 | F02 § 2 quater |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Désignation obligatoire dans une SNC ; mandat de six exercices ; mission volontaire de durabilité | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 H2A, CNCC et compagnies régionales ; contrôle du cabinet ; ordre des experts-comptables | `3.1.a` Cadres d'exercice professionnel | 2 |
| 3.3 Dépendance financière ; autorévision sur les politiques de durabilité | `3.1.c` Principes déontologiques | 2 |
| 3.4 Procès et litiges : demande par l'intermédiaire de la direction ; secret de l'avocat | `3.1.d` Référentiel normatif (NEP) | 2 |
| 3.5 Responsabilité civile au titre de la vérification de l'état de durabilité | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif, assurance raisonnable et limites de l'audit ; estimation d'une provision | `3.2.a` Notion d'audit | 2 |
| 3.7 Vérifications à toute époque et communication sur place au magasin de Gap | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Provisions et litiges : risques, assertions, risque inhérent et risque lié au contrôle | `3.2.c` Approche par les risques | 1,5 |
| 3.9 Procédures ; procédure analytique sur les honoraires d'avocats ; provision omise | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Certification avec réserve pour désaccord ; autres opinions | `3.2.e` Portée des opinions | 1,5 |
| 3.11 Définition du reporting de durabilité ; emplacement de l'état ; ESRS et norme volontaire | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 IRO et double matérialité ; règle n° 4 et plateforme de Sisteron | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Objectifs, axes et assurance limitée de la mission | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur le processus de double matérialité ; constats | `3.4.b` Démarche | 2,5 |
| 3.15 Avis de non-conformité sur le processus et sur les informations ; comparaison avec l'opinion | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 La désignation du commissaire aux comptes et du vérificateur de l'état (1,5 pt)

**Pourquoi un commissaire aux comptes (0,75 pt)**
- **Règle** : les associés d'une SNC peuvent toujours nommer un commissaire aux comptes ; la société est **tenue** d'en désigner au moins un lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils fixés par décret : total du bilan **5 000 000 €**, chiffre d'affaires hors taxes **10 000 000 €**, nombre moyen de salariés **50** [V L. 221-9 al. 1-2 ; D. 221-5 al. 1].
- **Application** : à la clôture de 2025, BRAVENTIS dépasse les trois seuils (43 000 000 € ; 121 000 000 € ; 405 salariés), comme en 2026 (46 000 000 € ; 128 000 000 € ; 420). Elle ne cessera d'y être tenue que si elle ne dépasse pas deux des trois seuils pendant les deux exercices précédant l'expiration du mandat [V D. 221-5 al. 2].
- **Responsabilité des associés** : les associés d'une SNC répondent indéfiniment et solidairement des dettes sociales [S, droit des sociétés] ; cette garantie donne un recours aux créanciers, elle ne rend pas les comptes fiables. La loi attache l'obligation à la **taille** de la société, pas à la responsabilité de ses associés : 420 salariés, des banques, des fournisseurs et les associés eux-mêmes utilisent ces comptes [S].

**Qui et pour combien de temps (0,25 pt)** : décision collective des associés, organe analogue à l'assemblée [V L. 221-9 al. 1 ; L. 821-40 I] ; mandat de **six exercices** (2024 à 2029), qui expire après la décision des associés qui statue sur les comptes de 2029 [V L. 821-44 al. 1]. La faculté de limiter le mandat à trois exercices n'est pas ouverte : la désignation est imposée par la loi [V L. 821-46 ; F09 § 3.3].

**L'état de durabilité (0,5 pt)**
- Mission **volontaire**, décidée par les associés, qui ont désigné le vérificateur par la même voie [V L. 821-40 I ; F12 § 11, point 3 b] ; une désignation qui n'est pas imposée par la loi peut être limitée à **trois exercices** : 2026 à 2028 [V L. 821-46 ; FAQ H2A, F12 § 11 ; F13 § 1].
- Les associés n'étaient pas obligés de choisir le même cabinet : ils pouvaient désigner un autre commissaire aux comptes inscrit sur la liste de la durabilité ou un organisme tiers indépendant [V L. 822-1 I ; F13 § 1]. Le même cabinet peut assurer les deux missions si le rapport sur l'état est signé par un commissaire aux comptes personne physique inscrit sur cette liste, ce qu'est Mme SOUBEYRANE [V L. 821-26 ; F09 § 4.3] ; avec deux professionnels différents, ils auraient été libérés du secret l'un envers l'autre [V L. 821-35 al. 2].

**Réponses tolérées**
- La mention que, même sous les seuils, un associé pourrait demander la désignation en justice, ou que des associés représentant le tiers du capital pourraient l'exiger pour trois exercices [V L. 221-9 al. 3-4] : bonifiée dans la limite des points.

**Erreurs fréquentes**
- Dispenser la SNC de commissaire aux comptes à cause de la responsabilité de ses associés, ou retenir d'anciens seuils (`JUR-A01`).
- Admettre un mandat de trois exercices pour la certification des comptes (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 221-9, D. 221-5, L. 821-40, L. 821-44, L. 821-46 | Seuils ; organe ; six exercices ; trois exercices pour une désignation volontaire | [V] (L. 221-9, D. 221-5 et L. 821-46 relus le 26/12/2026) | F09 § 3.3, § 3.5, § 11, § 47 |
| C. com. L. 822-1, L. 821-26, L. 821-35 ; FAQ H2A (11/2024) | Choix du vérificateur ; signature ; secret | [V] ; application à une mission volontaire : [S] | F09 § 4 ; F12 § 11 ; F13 § 1 |

### 3.2 Les instances de la profession (2 pts)

**La Haute autorité de l'audit (0,75 pt)** : autorité publique indépendante [V L. 820-1 I]. Elle inscrit les commissaires aux comptes et tient leurs listes, y compris celle de la durabilité ; elle **adopte les normes** de déontologie, de contrôle qualité et d'exercice professionnel que le cabinet applique chez BRAVENTIS ; elle définit le cadre et les orientations des **contrôles**, conduit les **enquêtes** et prononce les **sanctions** par sa commission des sanctions [V L. 820-1 I, L. 820-2 ; L. 821-79]. Pour les commissaires aux comptes qui n'ont pas de mandat d'entité d'intérêt public, comme SEYNOVA, les contrôles peuvent être délégués à la CNCC par une convention homologuée [V L. 820-1 II ; L. 820-14 al. 2].

**La CNCC et les compagnies régionales (0,5 pt)** : la Compagnie nationale, établissement d'utilité publique, représente la profession auprès des pouvoirs publics et concourt à son bon exercice, à sa surveillance et à la défense de l'honneur et de l'indépendance de ses membres ; elle rend un avis sur les projets de normes [V L. 821-12 ; L. 820-23 IV]. Une compagnie régionale par ressort de cour d'appel ; le cabinet y est rattaché ; son président concilie les litiges d'honoraires [V L. 821-12 ; R. 821-44 ; R. 821-196].

**Le contrôle annoncé (0,25 pt)** : il porte sur le **cabinet**, pas sur BRAVENTIS : missions sélectionnées (indépendance, respect des normes, ressources, honoraires), système de contrôle qualité, autres missions ou prestations fournies aux entités dont le cabinet certifie les comptes ; il a lieu au moins tous les six ans [V R. 820-45 I ; R. 820-49 I]. Le contrôleur examine le **dossier de travail** de la mission BRAVENTIS, tenu à sa disposition [V R. 820-42] ; il ne vient pas vérifier les comptes de la SNC.

**L'ordre des experts-comptables (0,5 pt)** : le cabinet est inscrit au tableau de l'ordre comme **société d'expertise comptable** et sur la liste de la H2A comme **société de commissaires aux comptes** : il remplit les deux séries de conditions [V ord. 45-2138 art. 7 ; L. 821-16 ; F09 § 17]. Le conseil national et les conseils régionaux de l'ordre surveillent l'exercice de l'**expertise comptable** (tableau, déontologie de l'expert-comptable, cotisations, conciliation) [V ord. art. 1, 31, 33]. Ils n'ont aucune compétence sur la mission de **commissaire aux comptes** de BRAVENTIS, qui relève de la H2A et de la CNCC [S, F09 § 28] ; la discipline des experts-comptables relève des juridictions de l'ordre, celle des commissaires aux comptes de la commission des sanctions de la H2A [V F09 § 1].

**Réponses tolérées**
- Une présentation en tableau des deux professions : points complets si les rôles sont exacts.

**Erreurs fréquentes**
- Attribuer à l'ordre des experts-comptables le contrôle de la mission de commissaire aux comptes, ou à la CNCC l'adoption des normes (`JUR-A01`).
- Développer l'organisation interne et les élections des instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 820-1, L. 820-2, L. 820-14, L. 820-23, L. 821-12, L. 821-79 ; R. 820-42, R. 820-45, R. 820-49, R. 821-44, R. 821-196 | H2A ; CNCC ; compagnies régionales ; contrôles | [V] (L. 820-14 et L. 821-12 relus le 26/12/2026) | F09 § 3.2, § 28, § 31 |
| Ord. 45-2138 art. 1, 7, 31, 33 ; C. com. L. 821-16 | Ordre ; société d'expertise comptable ; société de commissaires aux comptes | [V] ; absence de compétence de l'ordre sur la mission légale : [S] | F09 § 2.2, § 17, § 28 |

### 3.3 Les honoraires et la proposition du gérant (2 pts)

**Part des honoraires (0,75 pt)**
- Le total des honoraires reçus d'une entité dont les comptes **ou les informations en matière de durabilité** sont certifiés ne doit pas créer de **dépendance financière** ; il existe un risque lorsque ce total représente une **part significative** du chiffre d'affaires d'une société de commissaires aux comptes ; le commissaire aux comptes met alors en place des mesures de sauvegarde et, en cas de difficulté sérieuse, saisit la H2A pour avis [V code de déontologie art. 36 I]. Le texte ne fixe aucun pourcentage.
- **Application** : 168 000 + 72 000 = **240 000 €**, soit **16,0 %** du chiffre d'affaires du cabinet (1 500 000 €), au moins quatre fois plus que tout autre client : risque de dépendance financière, que l'on peut qualifier de menace d'intérêt personnel [S]. Le risque est concret : le cabinet doit précisément contredire le gérant sur une provision de 600 000 € (question 3.10) et sur l'état de durabilité (question 3.15) ; un tiers objectif, raisonnable et informé pourrait douter qu'il le fasse au risque de perdre ce client [V code de déontologie art. 5 I-II ; A. 821-55 § 03, § 11].

**Proposition de M. GIRAUDEL (0,75 pt)**
- Les politiques de durabilité font partie de l'état que le cabinet vérifie. En les rédigeant, il se prononcerait sur des éléments résultant de ses propres prestations : **risque d'autorévision** [V code de déontologie art. 5 II]. Hors entité d'intérêt public, le commissaire aux comptes ne peut accepter ou poursuivre sa mission en cas de risque d'autorévision sans mesure de sauvegarde possible ; une autre équipe du même cabinet ne suffit pas, la prestation étant fournie par la société elle-même [V L. 821-28 IV ; F10 § 35].
- La politique de prévention des pollutions porte sur le sujet même du désaccord sur l'état (questions 3.12 et 3.15) ; la prestation porterait en outre la part à (240 000 + 36 000) / (1 500 000 + 36 000) = **18,0 %**, aggravant la dépendance.
- L'argument de Mme SOUBEYRANE (« nous connaissons bien la société ») est inopérant : c'est l'indépendance de la mission qui est en cause, appréciée en réalité et en apparence [V code de déontologie art. 5 I].

**Mesures (0,5 pt)**
- **Refuser** par écrit la rédaction des politiques, BRAVENTIS restant libre de la confier à un autre professionnel ; documenter le refus [V A. 821-55 § 23-30, § 41-43].
- Pour la dépendance : revue des travaux et des conclusions par un associé qui ne participe pas à la mission avant la signature des deux rapports ; suivi de la part de BRAVENTIS et recherche d'autres clients pour la réduire ; information des associés de BRAVENTIS s'il l'estime utile ; saisine de la H2A pour avis en cas de difficulté sérieuse [V code de déontologie art. 36 I ; A. 821-55 § 38-39]. Si aucune sauvegarde ne suffisait, mettre fin à la mission [V code de déontologie art. 5 III, art. 28].

**Réponses tolérées**
- Une analyse de la dépendance qui retient d'autres sauvegardes pertinentes (rotation de l'équipe, revue renforcée) : points complets.
- Une part de 18,4 % (276 000 / 1 500 000, sans ajouter la prestation au chiffre d'affaires du cabinet) : points complets.

**Erreurs fréquentes**
- Affirmer qu'un pourcentage maximal est fixé par le code pour une entité qui n'est pas d'intérêt public (`JUR-A01`).
- Accepter la rédaction des politiques en la confiant à une autre équipe du cabinet (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 5, 28, 36 ; A. 821-55 § 03, § 11, § 23-30, § 38-43 ; C. com. L. 821-28 IV | Dépendance financière ; autorévision ; sauvegardes ; fin de la mission | [V] (art. 36 relu le 26/12/2026) ; qualification de menace d'intérêt personnel : [S] | F10 § 12, § 29, § 35, § 39 |

### 3.4 Les procès et litiges et le secret de l'avocat (2 pts)

**Ce que prévoient les normes (0,75 pt)** : la NEP applications spécifiques impose au commissaire aux comptes de mettre en œuvre des procédures pour **identifier** les procès, contentieux et litiges susceptibles d'engendrer des risques d'anomalies significatives ; s'il en identifie, il **demande à la direction d'obtenir de ses avocats** des informations sur ces litiges et **de les lui communiquer** [V NEP applications spécifiques § 7]. La demande passe donc par M. GIRAUDEL : le cabinet n'a pas à « écrire lui-même » aux avocats.

**Le secret (0,75 pt)**
- Le secret professionnel ne peut être opposé au commissaire aux comptes dans sa mission, **sauf par les auxiliaires de justice** [V L. 821-61 al. 3]. L'avocat, auxiliaire de justice [S], peut l'opposer à une demande directe du cabinet : c'est la raison du circuit par la direction. BRAVENTIS, qui n'est pas auxiliaire de justice, ne peut lui opposer le secret de ses échanges avec ses avocats : ce secret protège le client, qui peut demander à son avocat de l'informer et de transmettre sa réponse [S, F11 § 22].
- La liste des litiges et les provisions sont des **déclarations de la direction**, que le cabinet cherche à corroborer [V NEP déclarations § 1, § 4] : elles ne suffisent pas, comme le montre le litige de Marseille, absent de la liste (question 3.9).

**Refus maintenu (0,5 pt)** : le cabinet en aurait tiré les conséquences dans son rapport [V NEP applications spécifiques § 8] : sans appréciation des avocats sur l'issue et le montant des litiges, et alors que la réclamation de 1 500 000 € représente 3,75 fois le seuil de signification, il ne pouvait conclure sur les provisions : **limitation**. Réserve pour limitation si ses incidences pouvaient être circonscrites ; **impossibilité de certifier** si l'on ne pouvait plus s'appuyer sur la liste des litiges ni savoir quels autres litiges manquaient [V NEP rapport § 11, § 14 ; S], après communication des motifs au gérant et aux associés [V NEP rapport § 06]. Le refus de communiquer les pièces détenues par la SNC (assignation, factures d'avocats) aurait pu, en outre, constituer un obstacle aux vérifications [V L. 821-6 3°].

**Réponses tolérées**
- Une conclusion limitée à la réserve pour limitation, si le caractère circonscrit est discuté : points complets.

**Erreurs fréquentes**
- Admettre que la SNC peut opposer son secret au commissaire aux comptes, ou à l'inverse que le cabinet peut exiger une réponse directe de l'avocat (`JUR-A01`).
- Conclure à un refus de certifier, qui sanctionne un désaccord (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP applications spécifiques (A. 821-75) § 7-8 ; C. com. L. 821-61 al. 3 | Identification ; demande par la direction ; refus ; auxiliaires de justice | [V] (L. 821-61 relu le 26/12/2026) ; avocat auxiliaire de justice : [S] | F11 § 6.4, § 12.4, § 22 |
| NEP déclarations § 1, § 4 ; NEP rapport § 06, § 11, § 14 ; L. 821-6 3° | Corroboration ; limitation ; obstacle | [V] ; qualification : [S] | F11 § 8.1, § 12.3, § 27 ; F09 § 5 |

### 3.5 La responsabilité civile du cabinet envers les riverains (1,5 pt)

**Conditions (0,75 pt)** : les commissaires aux comptes sont responsables, **envers l'entité et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de leur profession [V L. 821-37 al. 1] ; la vérification de l'état de durabilité en fait partie [V F09 § 32 ; code de déontologie art. 1er II]. Les riverains, tiers, devraient établir :
- une **faute** : un manquement aux diligences qu'impose la mission (obligation de moyens), par exemple un avis de conformité émis sans relever une exclusion injustifiée [S, F13 § 9] ;
- un **préjudice** personnel et certain ;
- un **lien de causalité** entre cette faute et leur préjudice [S, F09 § 7.1].

**Application et portée de l'avis (0,5 pt)**
- Une pollution éventuelle trouverait sa cause dans l'exploitation de la plateforme par BRAVENTIS, pas dans le rapport du cabinet : le lien de causalité serait difficile à établir [S].
- Le cabinet n'« approuve » pas l'état : BRAVENTIS l'établit sous sa responsabilité ; le cabinet émet un **avis**, axe par axe, avec une **assurance limitée**, qui ne garantit ni l'exhaustivité ni l'exactitude de chaque information [V LD 2026, « Niveau d'assurance » ; L. 821-55 ; F13 § 2.3].
- En l'espèce, il relève l'exclusion et en tire les conséquences dans son avis (question 3.15) : sa démarche est conforme, aucune faute ne lui est imputable [S].

**Responsabilité pénale (0,25 pt)** : aucune infraction n'est en cause : le cabinet ne donne ni ne confirme aucune information mensongère sur la situation de BRAVENTIS, seule incrimination envisageable à propos d'un rapport [V L. 821-9, première infraction ; S].

**Réponses tolérées**
- La mention de la prescription de trois ans de l'action en responsabilité [V L. 821-38] : bonifiée dans la limite des points.

**Erreurs fréquentes**
- Présenter le cabinet comme garant de l'absence de pollution ou de l'exactitude de l'état (`JUR-A01`).
- Confondre responsabilité civile et sanctions professionnelles prononcées par la H2A (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-55 ; code de déontologie art. 1er II | Faute, préjudice, lien de causalité ; profession entière ; absence de garantie | [V] (L. 821-37 relu le 26/12/2026) ; application : [S] | F09 § 7.1, § 32, § 47 |
| C. com. L. 821-9 (première infraction) ; LD 2026, « Niveau d'assurance » | Informations mensongères ; assurance limitée | [V] ; absence d'infraction : [S] | F09 § 7.3, § 32 ; F13 § 2.3 |

### 3.6 L'audit ne garantit pas le montant du litige (2 pts)

**Objectif, assurance et limites (0,75 pt)**
- Le commissaire aux comptes certifie, en justifiant de ses appréciations, que les comptes sont réguliers et sincères et donnent une image fidèle ; il exprime une **opinion** au terme d'un audit [V L. 821-53 al. 1 ; NEP principes § 01].
- **Assurance raisonnable** : élevée, mais non absolue, que les comptes pris dans leur ensemble ne comportent pas d'anomalies significatives [V NEP principes § 08]. Limites : sondages, limites des procédures de l'entité, éléments qui conduisent davantage à des présomptions qu'à des certitudes [V NEP principes § 09]. La certification ne garantit ni la viabilité ni la qualité de la gestion [V L. 821-55].

**Les estimations comptables (0,5 pt)** : la provision est une **estimation** : son montant comporte une incertitude, et son **dénouement** dépend du tribunal, au second semestre 2027 [V NEP estimations § 05, § 08]. Le cabinet apprécie si l'estimation retenue est **raisonnable** au regard du référentiel : méthode, hypothèses importantes (ancienneté de la relation, durée du préavis), données (lettre de l'avocat), indices de biais [V NEP estimations § 02, § 16-19] ; il peut retenir sa propre fourchette [V § 23-24]. Un jugement différent de l'estimation ne signifie pas que l'audit a été mal conduit.

**Rôles de la direction et du cabinet (0,75 pt)**
- **La direction** établit les comptes et l'estimation : M. GIRAUDEL arrête les comptes et retient la **meilleure estimation**, en général l'hypothèse la plus probable (600 000 €), les incertitudes des autres hypothèses étant indiquées dans l'annexe [V PCG art. 323-2 ; F11 § 12.5].
- **Le cabinet** ne fixe ni ne garantit le montant : le fixer reviendrait à s'immiscer dans la gestion et à se prononcer ensuite sur son propre chiffre [V L. 821-54 I ; code de déontologie art. 5 II]. La phrase « ce sera votre affaire » est sans fondement : le cabinet n'a qu'une obligation de moyens [S, F09 § 7.1]. Si le tribunal fixe un autre montant, l'écart sera un changement d'estimation de 2027, la provision étant ajustée à chaque date d'établissement des comptes [V PCG art. 323-10].
- Le cabinet demande au gérant de **déclarer par écrit** que les hypothèses importantes sont raisonnables [V NEP estimations § 28].

**Réponses tolérées**
- Une présentation qui relie les limites de l'audit à la non-immixtion sans citer la norme sur les estimations, si l'incertitude du dénouement est expliquée : 1,75 pt.

**Erreurs fréquentes**
- Admettre que le commissaire aux comptes peut garantir ou fixer le montant d'une provision (`JUR-A01`).
- Réciter l'objectif de l'audit sans répondre à la demande de M. PELISSOU (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55 ; NEP principes § 01, § 08-09 | Objectif ; assurance raisonnable ; limites ; non-immixtion | [V] (L. 821-55 relu le 26/12/2026) | F11 § 1.1 ; F09 § 6 |
| NEP estimations (A. 821-82) § 02, § 05, § 08, § 16-19, § 23-24, § 28 ; PCG art. 323-2, 323-10 | Estimation ; dénouement ; caractère raisonnable ; meilleure estimation | [V] ; application : [S] | F11 § 12.5, § 17.1, § 50 |

### 3.7 Le comptage de la caisse du magasin de Gap (1,5 pt)

**Moyens d'action (0,5 pt)** : à **toute époque de l'année**, le commissaire aux comptes opère toutes vérifications et tous contrôles qu'il juge opportuns et se fait communiquer **sur place** toutes les pièces qu'il estime utiles à sa mission, notamment les contrats, livres, documents comptables et registres ; il peut se faire assister, sous sa responsabilité, de collaborateurs qu'il fait connaître nommément à l'entité, qui ont les mêmes droits d'investigation que lui [V L. 821-60 al. 2] : c'est le cas de M. TALOUSSE et de sa collaboratrice, dont les noms figurent dans la lettre de mission. Aucun texte n'impose de prévenir l'entité ; un comptage de caisse n'a d'intérêt que s'il est inopiné [S]. Le comptage relève de l'inspection et de l'observation physique [V NEP éléments probants § 10].

**Position du directeur du magasin (0,5 pt)** : elle est **sans fondement**. Le magasin de Gap est un établissement de BRAVENTIS, entité certifiée : le droit de vérification s'y exerce sans autorisation du gérant. Le registre des réclamations est une **pièce utile** : il permet de vérifier que tous les accidents survenus dans les magasins, comme la chute de la cliente de Carpentras, figurent dans la liste des litiges (exhaustivité des provisions, question 3.8). Faire obstacle aux vérifications, ou refuser la communication sur place des pièces utiles, est un délit qui vise aussi toute personne au service de l'entité, et non ses seuls dirigeants [V L. 821-6 3°] ; sa qualification n'est pas à développer.

**Ce que fait le cabinet (0,5 pt)** : rappeler au directeur, par écrit, les droits du commissaire aux comptes ; joindre aussitôt M. GIRAUDEL, qui doit donner l'instruction d'accès ; procéder au comptage le jour même si possible. Si le comptage est différé, il perd son effet de surprise : procédures complémentaires (rapprochement des encaissements avec les relevés de caisse et de banque, analyse des écarts de caisse de la période). Documenter l'incident et en informer le gérant ; un refus persistant constituerait une **limitation** à apprécier pour l'opinion [V NEP rapport § 11 ; S].

**Réponses tolérées**
- Un comptage reporté à une date ultérieure, si la perte de l'effet de surprise est relevée : points complets.

**Erreurs fréquentes**
- Admettre qu'un accord écrit du gérant est nécessaire, ou que seuls les dirigeants peuvent commettre le délit (`JUR-A01`).
- Réserver le droit de vérification au seul commissaire aux comptes signataire (`JUR-A01`).
- Développer la procédure pénale (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-6 3° ; NEP éléments probants § 10 ; NEP rapport § 11 | Vérifications à toute époque ; communication sur place ; collaborateurs ; obstacle | [V] (L. 821-6 et L. 821-60 relus le 26/12/2026) ; application : [S] | F09 § 5, § 47 ; F11 § 2, § 6.2 |

### 3.8 Provisions et litiges : risques et assertions (1,5 pt)

**Risques d'anomalies significatives et assertions (1 pt ; 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Litige omis de la liste, provision non constituée | Liste établie par la direction financière ; litige suivi personnellement par le gérant ; honoraires d'avocats en hausse de 170 000 € (+ 188,9 %) | Exhaustivité des passifs |
| Provision sous-évaluée ou remplacée par une simple mention dans l'annexe | Estimation incertaine ; réticence du gérant à « reconnaître » une dette | Mesure (évaluation) |
| Information de l'annexe insuffisante sur les litiges | Projet d'annexe qui ne donne ni la réclamation ni l'estimation | Présentation et information |
| Provisions prud'homales mal évaluées | Sept dossiers, dont deux nouveaux | Mesure ; existence (provisions devenues sans objet) |
| Franchise ou couverture d'assurance mal appréciée | Chute de la cliente : assureur au-delà de 20 000 € | Mesure ; exhaustivité |

**Risque inhérent et risque lié au contrôle (0,5 pt)**
- **Risque inhérent élevé** : estimations soumises au jugement et au dénouement de procédures ; réclamation de 1 500 000 € (3,75 fois le seuil de signification) ; indice de biais de la direction, qui refuse de provisionner [V NEP principes § 10-13 ; NEP estimations § 15 ; S].
- **Risque lié au contrôle élevé** : aucune procédure ne rapproche les assignations, les factures d'avocats et la liste des litiges ; le gérant suit seul un litige que la direction financière ignore. Le cabinet ne s'appuie pas sur ces procédures : risque de non-détection à maintenir faible par des procédures de substance étendues (question 3.9).

**Réponses tolérées**
- D'autres risques tirés des annexes, correctement reliés à des assertions.

**Erreurs fréquentes**
- Relier l'omission d'un litige à la réalité plutôt qu'à l'exhaustivité (`JUR-A01`).
- Énumérer des assertions sans lien avec le cas (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP éléments probants § 9 ; NEP estimations § 15 | Composantes du risque ; assertions ; biais | [V] ; application : [S] | F11 § 4.1, § 4.3, § 17.1 |

### 3.9 Procédures, honoraires d'avocats et provision omise (2,5 pts)

**Procédures (0,75 pt : 0,25 pt par procédure reliée à son assertion, dans la limite de 0,75 pt)**
- **Revue** du sous-compte des honoraires d'avocats et des factures, pour repérer les avocats absents de la liste — *exhaustivité*.
- **Lecture** des décisions des associés, des correspondances et des assignations reçues — *exhaustivité*.
- **Demande à la direction d'obtenir de ses avocats** une appréciation de chaque litige, et rapprochement de leurs réponses avec la liste et les provisions — *exhaustivité, mesure*.
- **Examen** des contrats d'assurance (franchise, couverture) — *mesure*.
- **Revue des événements postérieurs** jusqu'à la date du rapport (jugements, transactions, nouvelles assignations) — *mesure, exhaustivité*.
- **Déclarations écrites** du gérant sur l'exhaustivité des litiges et les hypothèses des estimations — *exhaustivité, mesure*.
- **Lecture de l'annexe** — *présentation*.

**Procédure analytique sur les honoraires d'avocats (1 pt)**

| Étape | Calcul | Résultat |
|---|---|---:|
| Contrôle de cohérence de 2025 | 5 000 × 12 + 5 × 500 × 12 = 60 000 + 30 000 | 90 000 (= comptabilisé) |
| Forfait de conseil 2026 | 5 000 × 12 | 60 000 |
| Contentieux prud'homaux 2026 | 7 × 500 × 12 | 42 000 |
| Chute de la cliente | 1 000 × 8 (mai à décembre) | 8 000 |
| Attente initiale | 60 000 + 42 000 + 8 000 | 110 000 |
| Écart | 260 000 – 110 000 | + 150 000 (+ 136,4 %) |
| Rapport à l'écart acceptable | 150 000 / 10 000 | 15,00 |
| Attente révisée : cabinet de Marseille | 15 000 × 10 (mars à décembre) | 150 000 |
| Attente révisée | 110 000 + 150 000 | 260 000 |
| Écart révisé | 260 000 – 260 000 | 0 |

La hausse de 170 000 € n'est expliquée par la liste qu'à hauteur de 20 000 € (deux dossiers prud'homaux de plus : 12 000 € ; chute de la cliente : 8 000 €). L'écart initial, quinze fois l'écart acceptable, ne corrobore pas les honoraires : le cabinet doit l'élucider [V NEP procédures analytiques § 05, § 09]. Les investigations l'expliquent par un cabinet d'avocats **absent de la liste** : les honoraires sont corroborés, mais la procédure révèle un **litige non recensé**, dont il faut tirer les conséquences sur les provisions.

**Provision omise et écriture (0,75 pt)**
- **Analyse** : la rupture des commandes, survenue en 2025 avec un préavis d'un mois après quatorze ans de relations, crée à la clôture une obligation envers le fournisseur ; la sortie de ressources, sans contrepartie, est **probable** selon l'avocat ; son montant peut être estimé. Les conditions d'un passif sont réunies : provision pour litige, et non simple mention d'un passif éventuel [V PCG art. 321-1, 321-5, 321-6, 322-2, 322-8]. Montant : l'hypothèse la plus probable, **600 000 €**, la fourchette de 500 000 € à 700 000 € étant indiquée dans l'annexe [V PCG art. 323-2].

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6815 | Dotations aux provisions d'exploitation | 600 000 | |
| | 1511 | Provisions pour litiges | | 600 000 |

Libellé : provision pour le litige avec l'ancien fournisseur de menuiseries, meilleure estimation de l'avocat (écriture X1, équilibrée à 600 000 €).

- **Appréciation** : 600 000 / 400 000 = **1,50 fois** le seuil de signification : anomalie **significative**. Le résultat passe de 2 400 000 € à **1 800 000 €** (– 25,0 %) et les capitaux propres de 12 000 000 € à **11 400 000 €** (– 5,0 %) ; les provisions pour litiges passent de 100 000 € à 700 000 €. Aucune incidence fiscale dans les comptes de la SNC. L'anomalie porte sur un poste identifié et chiffré.

**Réponses tolérées**
- Une attente calculée par la variation (90 000 + 12 000 + 8 000 = 110 000) : points complets.
- Une provision de 700 000 € justifiée par la prudence : 0,25 pt de moins au plus, l'hypothèse la plus probable étant la règle.

**Erreurs fréquentes**
- Conclure à l'absence d'anomalie parce que les honoraires sont expliqués, sans tirer la conséquence du litige non recensé (`JUR-A06`).
- Provisionner la réclamation (1 500 000 €) ou la porter en charges exceptionnelles sur un compte supprimé (`JUR-F03`).
- Écriture sans libellé ou non équilibrée (`JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP éléments probants § 10 ; NEP procédures analytiques (A. 821-77) § 03-05, § 09 ; NEP applications spécifiques § 7 | Techniques ; attente ; écart acceptable ; élucidation ; litiges | [V] ; application : [S] | F11 § 6.2, § 18.1, § 22, § 50 |
| PCG art. 321-1, 321-5, 321-6, 322-2, 322-8, 323-2 ; liste des comptes du PCG 2026 | Passif ; provision ; passif éventuel ; hypothèse la plus probable ; comptes 6815 et 1511 | [V] | F11 § 12.5 |

### 3.10 L'opinion sur les comptes (1,5 pt)

**Opinion si le gérant maintient sa position (1 pt)**
- L'anomalie (600 000 €, 1,50 fois le seuil) est **significative et non corrigée** ; ses incidences sont **clairement circonscrites** (provision pour litiges, dotation, résultat et capitaux propres, information de l'annexe) et chiffrées ; une réserve suffit à éclairer l'utilisateur. Aucune limitation ne subsiste : l'avocat a répondu (question 3.4). **Certification avec réserve pour désaccord** [V NEP rapport § 09-10 ; R. 821-180].
- **Rapport** : la partie « Fondement de l'opinion avec réserve » expose le motif et ses incidences : provision non constituée de 600 000 €, résultat et capitaux propres surévalués de 600 000 € ; les motifs sont communiqués au préalable au gérant et aux associés [V NEP rapport § 06, § 10 ; F11 § 8.3].
- L'argument du gérant est inopérant : les règles comptables imposent la provision dès que la sortie de ressources est probable ; la comptabiliser ne vaut pas reconnaissance de la dette devant le tribunal, et l'annexe peut rester mesurée dans sa rédaction [S].

**Autres situations (0,5 pt)**
- Provision comptabilisée et annexe complétée : **certification sans réserve** [V NEP rapport § 08].
- Anomalie aux incidences **non circonscrites** (par exemple d'autres litiges omis, dont on ignorerait le montant, affectant plusieurs postes) ou réserve insuffisante : **refus de certifier** [V NEP rapport § 12-13].

**Réponses tolérées**
- Une réserve dont la formulation est présentée en substance, sans titre de partie : points complets si le motif et le montant sont donnés.

**Erreurs fréquentes**
- Formuler une observation, qui ne modifie pas l'opinion, à la place d'une réserve (`JUR-A02`).
- Retenir une réserve pour limitation alors que le désaccord porte sur une anomalie identifiée (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 08-10, § 12-13 ; C. com. R. 821-180 | Opinions ; réserve pour désaccord ; refus ; communication des motifs | [V] ; qualification : [S] | F11 § 8.1-8.3 |

---

### Partie B – Durabilité (12 points)

### 3.11 Le reporting de durabilité, l'emplacement de l'état et le choix des ESRS (2,5 pts)

**Définition (0,75 pt)**
- Le reporting de durabilité donne les informations qui permettent de comprendre les **incidences de l'activité** de l'entreprise sur les enjeux de durabilité (environnementaux, sociaux et de gouvernement d'entreprise), et la manière dont ces enjeux **influent sur l'évolution de ses affaires**, de ses résultats et de sa situation [V L. 232-6-3 I] : c'est une perspective double, qui va au-delà des comptes.
- Selon les ESRS, l'état de durabilité donne une **image fidèle** de tous les impacts, risques et opportunités matériels et de la manière dont l'entreprise les gère ; il s'adresse aux investisseurs, prêteurs et autres créanciers, comme les banques de BRAVENTIS, et aux autres utilisateurs : partenaires commerciaux, partenaires sociaux, société civile, dont les riverains [V ESRS 1 (2026) § 3-4].

**Place de l'état (0,75 pt)**
- Par rapport aux **comptes** : même entreprise déclarante (BRAVENTIS seule) ; la matérialité financière prolonge celle des états financiers mais couvre aussi la chaîne de valeur et des horizons plus longs ; les informations sont connectées, un renvoi aux états financiers étant possible [V ESRS 1 (2026) § 46, § 60, § 112-117].
- **Emplacement** : une section spécifique du **rapport de gestion**, identifiée comme l'état de durabilité, présentée de façon à distinguer clairement ces informations des autres [V ESRS 1 (2026) § 103-104] ; BRAVENTIS, SNC, établit un rapport de gestion soumis aux associés [V L. 221-7]. Une brochure distribuée en magasin, mêlée aux offres de printemps, n'est pas un document vers lequel l'incorporation par renvoi est admise et ne distingue pas les informations : l'état publié selon les ESRS reste dans le rapport de gestion ; la brochure peut en reprendre des extraits, sans en tenir lieu [V ESRS 1 (2026) § 117 ; S].

**Le choix des ESRS (0,5 pt)** : une entité qui les applique volontairement en applique toutes les exigences : informations générales toujours publiées, analyse de double matérialité, informations sur chaque thème matériel ; elle ne peut se dire conforme aux ESRS en n'en retenant qu'une partie [V ESRS 1 (2026) § 25, § 29 ; S, F12 § 35]. Pour 2026, les deux versions des ESRS sont admises, l'état indiquant celle qu'il applique [V règl. 2026/1563 art. 2 ; F12 § 3.2, § 11].

**La norme volontaire pour les PME (0,5 pt)** : adoptée par la Commission (règlement délégué (UE) 2026/1560), elle s'adresse aux entreprises **non soumises** à la publication obligatoire d'au plus 1 000 salariés, en deux modules (base, complet) ; plus simple, elle ne repose pas sur une analyse de double matérialité comparable à celle des ESRS [V règl. 2026/1560 art. 2 ; F12 § 4 ; F13 § 11]. BRAVENTIS (420 salariés, non soumise) pouvait l'utiliser ; ses associés ont retenu les ESRS à la demande de ses banques, pour une information comparable à celle des grandes entreprises, ce qui les engage à appliquer toutes les exigences.

**Réponses tolérées**
- Les termes de la version de 2023 des ESRS (« déclaration relative à la durabilité », « incidences ») : points complets.

**Erreurs fréquentes**
- Présenter l'état comme une plaquette de communication libre de forme et d'emplacement (`JUR-A01`).
- Calculer l'assujettissement de BRAVENTIS à la publication obligatoire, que l'énoncé écarte (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 232-6-3 I, L. 221-7 ; ESRS 1 (2026) § 3-4, § 25, § 29, § 46, § 60, § 103-104, § 112-117 | Définition ; utilisateurs ; entreprise déclarante ; connectivité ; emplacement ; renvois | [V] (L. 221-7 et L. 232-6-3 relus le 26/12/2026) ; application à une brochure : [S] | F12 § 2, § 9, § 22, § 46 |
| Règl. délégués 2026/1563 art. 2 et 2026/1560 art. 2 | Versions admises pour 2026 ; norme volontaire | [V] | F12 § 3.2, § 4, § 11 |

### 3.12 Double matérialité ; la règle n° 4 et la plateforme (2,5 pts)

**Notions (1 pt)**
- **IRO** : les **impacts** de l'entreprise sur la population ou l'environnement, positifs ou négatifs, réels ou potentiels, liés à ses activités propres et à sa chaîne de valeur ; les **risques et opportunités**, effets financiers qui naissent des impacts, des dépendances envers des ressources naturelles, humaines et sociales, ou d'autres facteurs [V ESRS 1 (2026) § 2, § 39, § 48].
- **Matérialité d'impact** : un impact négatif réel s'apprécie par sa **gravité** ; un impact négatif potentiel, par sa gravité **et** sa **probabilité** ; la gravité tient à l'**ampleur**, à l'**étendue** et au **caractère irrémédiable** [V ESRS 1 (2026) § 40, AR 22].
- **Matérialité financière** : effets financiers matériels, actuels ou raisonnablement attendus, appréciés par leur probabilité et leur ampleur potentielle [V ESRS 1 (2026) § 47, § 50].
- Un thème est matériel s'il l'est selon **l'une ou l'autre** dimension, ou les deux ; l'entreprise s'appuie sur des seuils quantitatifs et des considérations qualitatives appropriés ; le dialogue avec les parties prenantes affectées est une contribution essentielle [V ESRS 1 (2026) § 35, § 37, § 42 ; ESRS 1 (2023) § 28].

**La règle n° 4 (0,75 pt)**
- Elle confond probabilité et **historique** : un événement qui ne s'est pas produit en dix ans n'a pas une probabilité nulle ; les événements rares et graves (pollution, incendie) sont ceux qu'elle écarte systématiquement.
- Elle supprime la notation de la **gravité**, alors que les ESRS exigent d'apprécier conjointement gravité et probabilité pour un impact potentiel, et probabilité et ampleur pour un risque [V ESRS 1 (2026) § 40, § 50].
- Elle s'applique à **tous** les impacts potentiels et risques de la liste : c'est une erreur de méthode, non une erreur de notation.

**La plateforme de Sisteron (0,75 pt)**
- **Impact négatif potentiel** (voire réel après l'orage du 19/10/2026) sur les sols et sur l'eau : **ampleur** (engrais, solvants et produits de traitement du bois), **étendue** (ruisseau, affluent de la Durance, donc l'aval), **caractère irrémédiable** (sols et milieux aquatiques difficiles à remettre en état) : gravité élevée. **Probabilité** non négligeable : aire non entièrement imperméabilisée, plaintes de riverains, fûts fendus, arrêté préfectoral qui impose une rétention ; les travaux, non commencés, ne réduisent pas encore la probabilité [V ESRS 1 (2026) § 43 b)].
- **Risques** : coûts de dépollution et de remise en état, travaux imposés (180 000 € budgétés), réputation auprès des riverains et des clients.
- **Conclusion** : l'impact est vraisemblablement matériel au regard de la seule matérialité d'impact, ce qui suffit ; l'exclusion « faute d'incident depuis dix ans » n'est pas justifiée, d'autant qu'un incident a eu lieu sans être enregistré. BRAVENTIS doit évaluer ce thème, non concevoir un indicateur.

**Réponses tolérées**
- Une conclusion qui n'affirme pas la matérialité mais exige une évaluation documentée de la gravité et de la probabilité : points complets.

**Erreurs fréquentes**
- Exiger les deux dimensions à la fois pour qu'un thème soit matériel (`JUR-A01`).
- Proposer de mesurer la pollution ou de construire un indicateur au lieu d'apprécier l'analyse (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 2, § 35, § 37, § 39-40, § 42-43, § 47-50, AR 22 ; ESRS 1 (2023) § 28 | IRO ; double matérialité ; gravité et probabilité ; seuils ; actions non mises en œuvre | [V] (AR 22 relu le 26/12/2026) ; application : [S] | F12 § 6, § 15, § 46 |

### 3.13 Objectifs, axes et assurance de la mission (2,5 pts)

**Objectifs (1 pt)**
- La mission est conduite dans les conditions de la certification légale, appliquées à une publication volontaire : le cabinet émet un **avis** sur la conformité de l'état aux ESRS, dans un rapport de certification destiné aux associés, organe appelé à statuer sur les comptes [V L. 821-54 II ; LD 2026 § 17 ; F12 § 11, point 3 b ; S pour l'application à une entité volontaire].
- Les lignes directrices de la H2A organisent la mission en **quatre axes** : (1) conformité du **processus** de détermination des informations (analyse de double matérialité), y compris la consultation du comité social et économique pour les entités qui y sont soumises ; (2) conformité des **informations** publiées ; (3) respect des exigences de publication au titre de la **taxonomie** ; (4) **balisage** des informations [V LD 2026 § 2 ; F13 § 2.2]. Le vérificateur ne refait pas l'analyse de l'entité : il apprécie si la démarche suit les ESRS [V LD 2026 § 7].

**Axes sans objet ici (0,5 pt)**
- **Taxonomie** : BRAVENTIS ne publie rien à ce titre ; le cabinet ne vérifiera pas de part « verte » du chiffre d'affaires.
- **Balisage** : aucune règle n'est adoptée ; le format électronique n'est pas vérifié [V LD 2026 § 2, § 10 ; F12 § 8].
- **Comité social et économique** : sa consultation n'est pas obligatoire pour une publication volontaire et BRAVENTIS ne s'y est pas engagée : elle n'entre pas dans l'avis [V F12 § 11, point 3 b ; F13 § 4.5].
- Restent les axes du **processus** et des **informations**.

**Assurance (1 pt)**

| | Audit des comptes | Mission sur l'état de durabilité |
|---|---|---|
| Assurance | **Raisonnable** : élevée, non absolue | **Limitée** : moins élevée |
| Travaux | Procédures étendues en réponse aux risques | Vérifications moindres en nature, en étendue et en durée |
| Conclusion | Forme **positive** (comptes réguliers et sincères, image fidèle) | Forme **négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… »), axe par axe |

[V NEP principes § 08 ; LD 2026, « Niveau d'assurance », annexe 2 ; F13 § 2.3, § 4.2]. La banque ne peut donc pas s'y fier « autant » : l'avis lui apporte une assurance limitée sur la conformité aux ESRS, ni une garantie de l'exactitude de chaque donnée, ni une appréciation de la performance de BRAVENTIS [V L. 821-55 ; S].

**Réponses tolérées**
- Une présentation sans tableau couvrant la nature de l'assurance, l'étendue des travaux et la forme de la conclusion : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une assurance raisonnable ou comme une garantie (`JUR-A01`).
- Inclure la taxonomie, le balisage ou la consultation du comité dans l'avis (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-54 II, L. 821-55 ; LD 2026 § 2, § 7, § 10, § 17, « Niveau d'assurance », annexe 2 ; NEP principes § 08 | Avis ; quatre axes ; assurance limitée ; forme négative | [V] ; application à une publication volontaire : [S] | F12 § 8, § 11 ; F13 § 2, § 4.2, § 4.5 |

### 3.14 Procédures sur le processus et constats (2,5 pts)

**Procédures (1,5 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,5 pt)**
- **Prise de connaissance** du modèle d'affaires, des sites (dont la plateforme) et de la chaîne de valeur (fournisseurs de produits chimiques, transport, clients) — *apprécier si la liste couvre les activités et les relations d'affaires* [V LD 2026 § 5, § 7.1.2].
- **Lecture de la note de méthode** et entretiens avec la direction — *vérifier que le processus est défini, mis en œuvre et décrit, et que les deux dimensions de la matérialité sont définies* [V LD 2026 § 7.1].
- **Revue de la liste des 46 éléments**, des notes et du seuil de 8 ; recherche des éléments écartés par la règle n° 4 — *apprécier la pertinence des critères de gravité et de probabilité et des seuils* [V LD 2026 § 7.1.2-7.1.3].
- **Rapprochement** avec le registre des incidents, l'arrêté préfectoral, les courriers des riverains et le budget d'investissement — *exhaustivité de l'identification des impacts et risques*.
- **Entretien avec le responsable de la plateforme et visite** de l'aire extérieure — *corroborer, par l'observation physique et la demande d'information, les éléments du dossier*.
- **Échange avec l'équipe chargée de l'audit des comptes** (provisions, litiges, investissements) — *cohérence avec les états financiers* [V LD 2026 § 3.2, § 11].
- **Revue de l'identification des parties prenantes** et du dialogue mené — *vérifier que les parties prenantes affectées ont été prises en compte* [V LD 2026 § 7.1.1].
- **Lecture de la description du processus dans l'état** et déclarations écrites de la direction — *présentation fidèle de la démarche*.

**Constats (1 pt)**
- La règle n° 4 attribue une probabilité nulle à tout impact potentiel ou risque non réalisé en dix ans, sans noter sa gravité ou son ampleur : elle méconnaît les critères des ESRS (question 3.12).
- Elle a écarté sans évaluation **11 des 46 éléments**, dans plusieurs thèmes (pollution des sols et de l'eau, incendie, exposition des salariés aux produits de traitement du bois, coûts de dépollution) : l'erreur touche la méthode.
- Sa prémisse est fausse : l'écoulement du 19/10/2026 et les fûts fendus n'ont pas été enregistrés, les plaintes ont été classées ; l'arrêté préfectoral et les 180 000 € budgétés montrent que l'administration et BRAVENTIS elle-même tiennent ce risque pour réel. L'affirmation « aucun incident depuis 2016 » est **incohérente** avec ces faits.
- Aucune partie prenante extérieure, ni les riverains, n'a été consultée [V ESRS 1 (2026) § 42].
- Côté comptes, l'écoulement n'appelle ni provision ni information : pas d'incohérence chiffrée avec les états financiers, mais l'état ne peut s'appuyer sur l'absence de provision pour conclure à l'absence d'impact.
- BRAVENTIS refuse de reprendre l'évaluation : l'erreur n'est pas corrigée.

**Réponses tolérées**
- D'autres procédures pertinentes (examen des procès-verbaux des associés, comparaison avec des analyses sectorielles) reliées à leur objectif.

**Erreurs fréquentes**
- Refaire l'analyse de double matérialité à la place de l'entité (`JUR-A05`).
- Limiter le constat à la plateforme sans voir que la règle touche toute la liste (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 5, § 7 à 7.1.3, § 11 ; ESRS 1 (2026) § 42 | Prise de connaissance ; vérification du processus ; parties prenantes ; cohérence avec les comptes | [V] ; application : [S] | F13 § 3, § 8, § 13, § 19, § 26 |

### 3.15 L'avis sur l'état de durabilité (2 pts)

**Processus (0,75 pt)** : l'erreur de méthode, non corrigée, est d'une importance telle qu'elle remet en cause la conformité du processus aux ESRS ; elle touche onze éléments de plusieurs thèmes et l'on ignore lesquels seraient matériels : ses incidences **ne sont pas circonscrites**. **Avis de non-conformité, motivé**, sur le processus : « nous estimons que le processus mis en œuvre par BRAVENTIS n'est pas conforme aux ESRS » [V LD 2026 § 17, annexe 2 ; F13 § 4.2, § 4.3, § 13, § 19]. Ni avis de conformité (erreur importante non corrigée), ni réserve (elle conviendrait à l'évaluation manquante d'un seul enjeu dans une méthode par ailleurs conforme), ni impossibilité d'émettre un avis (le cabinet a eu accès à tout : aucune limitation).

**Informations (0,5 pt)** : les informations publiées sur les quatorze éléments retenus sont exactes, mais l'état omet des thèmes potentiellement matériels et affirme qu'aucun incident n'a eu lieu : il ne donne pas une image fidèle de tous les IRO matériels, et l'on ne peut circonscrire les omissions. **Avis de non-conformité, motivé**, sur les informations [V LD 2026 § 17 ; F13 § 4.3, § 19].

**Comparaison avec l'opinion sur les comptes (0,75 pt)** : sur les comptes, l'anomalie est **circonscrite** et chiffrée (600 000 €) : **réserve pour désaccord** (question 3.10) ; sur l'état, l'erreur ne l'est pas : **non-conformité**. Les deux conclusions suivent la même grille (désaccord ou limitation, importance, caractère circonscrit), avec des assurances différentes (raisonnable, limitée), des référentiels différents et deux rapports distincts adressés aux associés. Le litige commercial n'est pas en cause dans l'état, et l'écoulement de la plateforme n'appelle aucune correction des comptes : chaque conclusion reste propre à sa mission. Dans les deux cas, le cabinet contredit le gérant : c'est là que les sauvegardes de la question 3.3 prennent leur sens.

**Réponses tolérées**
- Un avis de conformité assorti d'une réserve motivée sur les informations, si le candidat circonscrit l'omission au thème de la pollution et le justifie : 0,25 pt sur 0,5.
- Un avis de conformité assorti d'une réserve motivée sur le processus, si le candidat soutient que seule la plateforme est en cause : 0,25 pt sur 0,75.

**Erreurs fréquentes**
- Retenir une impossibilité d'émettre un avis, qui suppose une limitation (`JUR-A02`).
- Formuler une observation à la place d'un avis modifié (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Quatre avis ; formulation de la non-conformité | [V] ; qualification : [S] | F13 § 4.2-4.4, § 13, § 19, § 26 |
| NEP rapport § 09-10 | Réserve pour désaccord | [V] | F11 § 8.1 |
