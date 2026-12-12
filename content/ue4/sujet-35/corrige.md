# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 35

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 12/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.11 | `exercices/ex100_consolidation_ifrs_obligations_cotees_sous_filiale_developpement_goodwill_complet_variation_cp` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.8 | `exercices/ex101_fusion_endroit_valeur_reelle_sans_lien_elements_non_inscrits_regime_faveur` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex102_audit_paie_association_documentation_familiarite_durabilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Obligation de consolider ; IFRS imposées par les obligations admises ; retour à l'ANC | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.2 Neutralité et prudence ; réponse aux deux critiques | `2.1.a` Cadre conceptuel | 1,5 |
| 1.3 Périmètre : CRUVELLE, TORRENZA, GLACIOVA | `2.1.c` Périmètre de consolidation | 2 |
| 1.4 Intégration globale de TORRENZA, approche directe, lecture des comptes | `2.1.d` Méthodes et information financière | 1,5 |
| 1.5 Phases du processus de consolidation | `2.2.a` Processus d'élaboration d'une consolidation | 2 |
| 1.6 a Développement : règles, coût, amortissement, tableau d'incidence | `2.2.c` Homogénéisation (coûts de développement) | 2,5 |
| 1.6 b Développement : écritures | `2.2.c` Homogénéisation (coûts de développement) | 2 |
| 1.6 c Développement : part des PNC | `2.2.c` Homogénéisation (coûts de développement) | 0,5 |
| 1.7 a Subvention en produit différé | `2.2.d` Retraitements propres aux IFRS (subventions) | 2 |
| 1.7 b Créance en francs suisses : vérification, traitement, impôt différé | `2.2.d` Retraitements propres aux IFRS (change latent) | 1,5 |
| 1.7 c Créance en francs suisses : écritures et partage | `2.2.d` Retraitements propres aux IFRS (change latent) | 1,5 |
| 1.8 a Marge interne de TORRENZA | `2.2.f` Comptes réciproques et résultats internes | 2,5 |
| 1.8 b Soldes, ventes, prêt, intérêts, dividende | `2.2.f` Comptes réciproques et résultats internes | 1,5 |
| 1.9 a Actif net identifiable, goodwill complet, répartition | `2.2.g` Écarts d'évaluation et goodwill | 3 |
| 1.9 b Suivi des écarts d'évaluation et écritures | `2.2.g` Écarts d'évaluation et goodwill | 3,5 |
| 1.10 a Partage de CRUVELLE | `2.2.h` Partage des capitaux propres | 4 |
| 1.10 b Partage de TORRENZA | `2.2.h` Partage des capitaux propres | 4 |
| 1.10 c Capitaux propres consolidés au 31/12/2026 | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 État des variations des capitaux propres consolidés | `2.3.a` Documents de synthèse consolidés | 5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.CRUVELLE` ; `261.NIVORENE` : titres détenus par la SA NIVORÈNE ; `261.CRUVELLE` : titres détenus par CRUVELLE).

---

### 1.1 Référentiel imposé (2,5 pts)

**Obligation de consolider (1 pt).**
- Les sociétés commerciales établissent et publient des comptes consolidés dès lors qu'elles contrôlent de manière exclusive ou conjointe une ou plusieurs autres entreprises [V C. com. L. 233-16 ; F03 § 1.1]. La SA NIVORÈNE détient 80 % des droits de vote de CRUVELLE, qui en détient 75 % chez TORRENZA : elle contrôle les deux sociétés (question 1.3) (0,25 pt).
- Exemption du 1° de L. 233-17 : elle suppose que la société soit elle-même contrôlée par une **entreprise** qui la consolide et qu'elle n'émette ni valeurs mobilières admises sur un marché réglementé ni titres de créances négociables [V L. 233-17, 1° ; F03 § 1.1]. Aucune entreprise ne contrôle la SA NIVORÈNE (famille par des personnes physiques, fonds à 20 %, salariés), et ses obligations sont admises sur Euronext Paris : l'exemption est fermée deux fois (0,25 pt).
- Exemption du 2° : l'ensemble ne doit pas être un grand groupe, et aucune de ses entités ne doit relever de L. 123-16-2 [V L. 233-17, 2° ; L. 230-2 ; D. 230-2 ; F03 § 1.1]. L'ensemble dépasse au 31/12/2025 et au 31/12/2026 les trois seuils (total du bilan 61,4 puis 66,8 M€ > 30 M€ ; chiffre d'affaires 63,2 puis 68 M€ > 60 M€ ; 385 puis 410 salariés > 250) : c'est un grand groupe, les seuils étant franchis à la clôture de deux exercices consécutifs (0,25 pt). Au surplus, la SA NIVORÈNE, dont des titres financiers sont admis sur un marché réglementé, relève de L. 123-16-2 : l'exemption serait refusée même pour un petit ensemble (0,25 pt).

**IFRS imposées par les obligations admises (1 pt).** Les sociétés dont **les titres** sont admis à la négociation sur un marché réglementé d'un État membre **à la date de clôture** établissent leurs comptes consolidés selon les normes comptables internationales adoptées [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2]. Le texte ne distingue pas les actions des titres de créance ; le règlement prévoyait même un délai transitoire pour les sociétés **dont seules les obligations** étaient admises, ce qui montre qu'elles sont visées [V art. 9 a), considérant 17 ; F03 § 19.1] (0,5 pt, acquis dès que le candidat indique que les titres admis comprennent les titres de créance ; l'argument tiré du régime transitoire est un complément non exigé). Les 100 000 obligations de la SA NIVORÈNE sont admises sur Euronext Paris, marché réglementé, au 31/12/2026 : les comptes consolidés de 2026 sont établis selon les IFRS adoptées, même si les actions ne sont pas cotées. Le coût des IFRS est la contrepartie du financement obligataire coté (10 000 000 €) : les porteurs d'obligations disposent ainsi de comptes établis selon le même référentiel que ceux des autres émetteurs de l'Union (0,5 pt).

**Retour au règlement ANC (0,5 pt).** Le groupe ne pourrait choisir entre le règlement ANC n° 2020-01 et les IFRS adoptées que pour un exercice à la clôture duquel **plus aucun de ses titres** ne serait admis sur un marché réglementé [V L. 233-24 ; F03 § 1.2, § 25.5] : en principe après le remboursement des obligations, le 15/10/2031 (comptes de 2031), ou après leur retrait de la cote ou un rachat de toutes les obligations. Tant que les obligations sont admises, le retour à l'ANC est impossible ; il resterait ensuite une option, et non une obligation, et l'obligation de consolider demeurerait tant que l'ensemble reste un grand groupe.

**Réponses tolérées** : référence au « règlement IAS » ou au « règlement européen de 2002 » sans numéro ; mention qu'un retour aux règles françaises romprait la comparabilité des comptes (non exigée).

**Erreurs fréquentes** : IFRS présentées comme réservées aux sociétés dont les actions sont cotées ; IFRS présentées comme une simple option du groupe ; exemption du 1° appliquée parce que la famille contrôle la société (elle n'est pas une entreprise) ; seuils comparés sur un seul exercice ; IFRS présentées comme applicables aux comptes individuels (`JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 230-2, D. 230-2, L. 123-16-2 | Obligation de consolider, exemptions, seuils du grand groupe | [V] | F03 § 1.1 |
| Règlement (CE) n° 1606/2002, art. 4, art. 9 a), considérant 17 | IFRS adoptées obligatoires si des titres, y compris de créance, sont admis à la clôture | [V] | F03 § 1.2, § 19.1 |
| C. com. L. 233-24 | Option des sociétés qui ne relèvent pas de l'obligation | [V] | F03 § 19.1, § 25.5 |

---

### 1.2 Neutralité et prudence (1,5 pt)

**Présentation (0,5 pt).** Selon le cadre conceptuel de 2018, une image fidèle suppose une information, dans toute la mesure du possible, **complète, neutre et exempte d'erreurs** [V Project Summary, p. 6 ; F03 § 20.2]. La **neutralité** est l'absence de parti pris dans le choix ou la présentation de l'information [V IAS 8 § 10 b) iii) ; F03 § 12] ; elle est **soutenue par la prudence**, définie comme l'exercice de la précaution lorsque des jugements sont portés dans des conditions d'incertitude ; cette prudence **ne permet ni la surévaluation ni la sous-évaluation** des actifs, des passifs, des produits ou des charges [V p. 6 ; F03 § 20.2]. Elle n'autorise donc pas à constater systématiquement les pertes probables en ignorant les gains, ce qui reviendrait à sous-évaluer délibérément les actifs et le résultat.

**Gain de change latent (0,5 pt).** Au 31/12/2026, CRUVELLE détient une créance de 1 140 000 CHF, droit actuel qui vaut 1 250 000 € au cours de clôture ; la maintenir à 1 200 000 € sous-évaluerait l'actif et le résultat de 50 000 €. Le gain n'est pas encaissé, mais il est mesuré de façon fiable par un cours observable ; le comptabiliser, comme le serait une perte, est une représentation neutre (IAS 21 § 23, 28). La précaution porte sur l'incertitude : l'écart peut s'inverser d'ici au règlement, ce que traduit sa constatation à chaque clôture, et l'impôt différé constate la charge fiscale qu'il entraînera (question 1.7 b).

**Coûts de développement (0,5 pt).** Un actif est une ressource économique actuelle contrôlée du fait d'événements passés, c'est-à-dire un droit qui a le potentiel de produire des avantages économiques [V Project Summary, p. 8 ; F03 § 29.1]. Le radar n'est inscrit à l'actif qu'à partir du 01/07/2025, quand l'essai concluant, la décision d'achever, les ressources, le marché (lettres d'intention) et le suivi des dépenses sont démontrés (IAS 38 § 57) : la précaution est dans ces critères, et les dépenses antérieures (180 000 €) restent en charges. Passer en charges des dépenses qui ont produit une technologie exploitée cinq ans minorerait délibérément l'actif et le résultat de 2025 et de 2026, puis majorerait ceux des exercices suivants : ce serait un parti pris contraire à la neutralité.

**Réponses tolérées** : rappel que le cadre de 2018 a précisé le rôle de la prudence [V Project Summary, p. 6 ; F03 § 17] (non exigé) ; mention de la représentation fidèle des pertes de valeur, qui restent constatées dès qu'elles existent.

**Erreurs fréquentes** : prudence présentée comme un principe d'asymétrie entre gains et pertes ; neutralité confondue avec la permanence des méthodes ; réponse générale sans application aux deux cas (`JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS Foundation, *Conceptual Framework — Project Summary*, mars 2018, p. 6 et p. 8 | Image fidèle, neutralité soutenue par la prudence ; définition d'un actif | [V] | F03 § 20.2, § 29.1 |
| IAS 8 § 10 b) iii) | Neutralité : absence de parti pris | [V] | F03 § 12 |

---

### 1.3 Périmètre (2 pts)

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe | % des PNC |
|---|---:|---|---|---:|---:|
| CRUVELLE | 80 % | Exclusif | Intégration globale | 80 % | 20 % |
| TORRENZA | 75 % | Exclusif | Intégration globale | 80 % × 75 % = 60 % | 40 % |
| GLACIOVA | 22 % | Aucun (influence notable non établie) | Hors périmètre | – | – |

(1 pt pour le tableau : 0,25 pt par ligne de CRUVELLE et de GLACIOVA, 0,5 pt pour TORRENZA.)

**TORRENZA (0,5 pt).** Le pourcentage de contrôle additionne les droits de vote détenus par la mère et par les entités qu'elle contrôle de manière exclusive, sans multiplication [V F03 § 2, § 4.1] : CRUVELLE étant contrôlée, ses 75 % sont retenus en totalité ; elle désigne l'administrateur unique de TORRENZA. Le pourcentage d'intérêt est le produit des pourcentages de capital le long de la chaîne : 80 % × 75 % = **60 %** ; les PNC (40 %) regroupent l'installateur italien (25 %) et la part du fondateur de CRUVELLE dans TORRENZA (20 % × 75 % = 15 %).

**GLACIOVA (0,5 pt).** Avec 22 % des droits de vote, la SA NIVORÈNE est présumée exercer une influence notable, **sauf s'il peut être démontré clairement que ce n'est pas le cas** [V IAS 28 § 5 ; F03 § 2]. Aucune des situations qui attestent habituellement l'influence notable n'existe : ni représentation au conseil, refusée par l'actionnaire à 78 % ; ni participation aux politiques et aux décisions de distribution ; ni transactions significatives (moins de 1 % du chiffre d'affaires de GLACIOVA) ; ni échange de dirigeants ; ni informations techniques essentielles [V IAS 28 § 6 ; F03 § 23.3]. La présomption est renversée par ces faits, et non par la seule présence d'un actionnaire majoritaire, qui ne suffit pas à l'exclure (§ 5). GLACIOVA est hors du périmètre ; ses titres relèvent d'IFRS 9 (traitement fourni, aucun retraitement).

**Erreurs fréquentes** : contrôle de TORRENZA fixé à 60 % (produit des pourcentages) ; TORRENZA mise en équivalence ; GLACIOVA mise en équivalence au seul vu du seuil de 20 % (`JUR-F07`) ; pourcentage des PNC de TORRENZA limité à 25 %.

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7 ; ANC 2020-01 art. 211-6 (méthode commune) | Contrôle ; droits de vote détenus par les entités contrôlées | [V] | F03 § 2, § 4.1 |
| IAS 28 § 5, 6 | Présomption d'influence notable et sa réfutation ; indices | [V] | F03 § 2, § 23.3, § 31 |

---

### 1.4 Approche directe et lecture des comptes (1,5 pt)

**Méthode (0,5 pt).** TORRENZA est contrôlée par le groupe, par l'intermédiaire de CRUVELLE (question 1.3) : elle est **intégrée globalement**, comme toute filiale, directe ou non [V IFRS 10 § 7, B86 ; F03 § 3].

**Approche directe (0,5 pt).** Les capitaux propres retraités de TORRENZA sont partagés en une seule fois entre le groupe et les PNC en appliquant le pourcentage d'intérêt **de 60 %** [V F03 § 3, § 4.1 ; F05 § 3 ; manuel, annexe 1.3, point 2] ; les titres TORRENZA, détenus par CRUVELLE, sont éliminés pour la part que le groupe en supporte au travers de CRUVELLE (80 %), le reste (20 %) diminuant les PNC (question 1.10 b). Aucune consolidation intermédiaire de CRUVELLE et de TORRENZA n'est établie.

**Lecture (0,5 pt).** Les états consolidés combinent ligne à ligne les actifs, les passifs, les produits et les charges de TORRENZA [V IFRS 10 B86 a) ; F03 § 21.2] : le lecteur y trouve **100 %** de ses actifs et de ses dettes (bilan de 2 450 000 €) et de ses produits et charges : son chiffre d'affaires de 3 600 000 € entre dans le chiffre d'affaires consolidé pour 1 800 000 €, après élimination des ventes à la SA NIVORÈNE (question 1.8), alors que le groupe n'a droit qu'à 60 % de son résultat et de son actif net. Les **40 %** restants figurent dans les capitaux propres, sur la ligne des participations ne donnant pas le contrôle [V IFRS 10 § 22], et le résultat net est réparti entre les propriétaires de la mère et ces participations.

**Erreurs fréquentes** : TORRENZA consolidée à 60 % de ses postes ; partage de TORRENZA à 75 / 25 ; titres TORRENZA éliminés en totalité contre la part du groupe.

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 a) et b) | Combinaison des postes à 100 %, élimination des titres, PNC en capitaux propres | [V] | F03 § 21.2 |
| Programme UE 4, partie 2.1 | Seule l'approche directe est au programme | [V] | F03 § 3 |

---

### 1.5 Processus de consolidation (2 pts)

**Phases et rattachement (1,25 pt ; 0,25 pt par phase correctement placée et illustrée).**
1. **Périmètre et méthodes** : sociétés consolidées, pourcentages (questions 1.3 et 1.4).
2. **Mise des liasses aux principes du groupe** (retraitements d'homogénéisation, impôts différés compris) : coûts de développement de CRUVELLE (1.6), subvention de la SA NIVORÈNE et gain de change latent de CRUVELLE (1.7) ; les liasses de CRUVELLE (PCG) et de TORRENZA (règles italiennes) sont rendues conformes au manuel, qui fixe pour toutes les sociétés les mêmes méthodes [V IFRS 10 § 19 ; F04 § 1].
3. **Cumul et élimination des opérations internes** : marge de TORRENZA dans les stocks de la SA NIVORÈNE, soldes et ventes réciproques, prêt et intérêts, dividende de CRUVELLE (1.8).
4. **Écarts d'évaluation et goodwill** à la date d'acquisition, puis leur suivi (1.9).
5. **Élimination des titres et partage** : titres CRUVELLE, puis titres TORRENZA détenus par CRUVELLE ; capitaux propres consolidés (1.10) ; puis **états de synthèse**, dont l'état des variations des capitaux propres (1.11).

**Réponses tolérées** : écarts d'évaluation et goodwill placés avant l'élimination des opérations internes, ou traités avec les retraitements, dès lors que les deux phases précèdent l'élimination des titres et le partage.

**Pourquoi les retraitements précèdent le partage (0,75 pt).** Le partage applique les pourcentages d'intérêt aux capitaux propres **retraités** de chaque filiale : le développement, le gain de change et les écarts d'évaluation modifient les réserves et le résultat de CRUVELLE, la marge interne ceux de TORRENZA, société vendeuse. Si l'on partageait d'abord les comptes individuels, ces corrections resteraient entièrement au groupe : les PNC de CRUVELLE ne recevraient pas leur part (20 %) du développement (408 000 € nets) et du gain de change (37 500 € nets), ni des écarts d'évaluation, et celles de TORRENZA ne supporteraient pas leur part (40 %) de la marge interne (45 000 € nets), soit 18 000 €. Le manuel uniformise ces retraitements pour que chaque société entre dans le cumul avec les mêmes méthodes (annexe 1.3, point 2).

**Erreurs fréquentes** : élimination des titres avant les retraitements ; écarts d'évaluation traités comme un retraitement de la mère ; processus présenté sans rattacher les questions (`JUR-G01`).

---

### 1.6 Coûts de développement du radar (5 pts)

#### a. Règles, coût, amortissement et tableau d'incidence (2,5 pts)

**Règles (0,75 pt).**
- **IAS 38** : les dépenses de recherche sont des charges [V § 54] ; une immobilisation résultant du développement est comptabilisée **si, et seulement si**, l'entité démontre six critères : faisabilité technique, intention d'achever, capacité à utiliser ou à vendre, avantages économiques futurs probables, ressources disponibles, évaluation fiable des dépenses [V § 57 ; F04 R7, § 11]. Le coût est la somme des dépenses engagées **à compter de la date à laquelle les critères sont réunis pour la première fois**, sans reprise des dépenses passées en charges [V § 65, 71]. L'amortissement commence dès que l'actif est prêt à être mis en service [V § 97].
- **PCG** : l'inscription à l'actif des coûts de développement qui remplissent les conditions de l'art. 212-3 est la méthode de référence, mais l'entité peut les laisser en charges [V PCG art. 121-5 ; F04 § 1, R7]. CRUVELLE a usé de cette faculté ; le manuel, conforme à IAS 38 (annexe 1.3, point 3), impose leur inscription dans les comptes consolidés.

**Date et coût (0,75 pt).** Les six critères sont réunis le **01/07/2025** : faisabilité démontrée par l'essai du 24/06/2025, intention et ressources par la décision du 30/06/2025 et son financement, marché par les lettres d'intention, évaluation fiable par le code analytique ouvert le 01/07/2025. Les 180 000 € du premier semestre de 2025 (comparaison de principes de mesure, maquettes) restent en charges. Coût : 360 000 + 280 000 = **640 000 €**.

**Amortissement de 2026 (0,25 pt)** : du 01/04 au 31/12/2026, 640 000 / 5 × 9 / 12 = **96 000 €** ; valeur nette au 31/12/2026 : **544 000 €**.

**Tableau d'incidence au 31/12/2026 (0,75 pt)**

| | Réserves (dépenses de 2025) | Résultat de 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Dépenses inscrites à l'actif | + 360 000 | + 280 000 | 640 000 (brut) |
| Amortissement | – | – 96 000 | – 96 000 |
| **Avant impôt** | **+ 360 000** | **+ 184 000** | **544 000** (net) |
| Impôt différé passif (25 %) | – 90 000 | – 46 000 | IDP 136 000 |
| **Net** | **+ 270 000** | **+ 138 000** | **+ 408 000** |

Les dépenses ont été déduites lors de leur engagement : base fiscale de l'immobilisation nulle, valeur consolidée de 544 000 €, différence temporelle imposable et **passif** d'impôt différé de 136 000 € [V IAS 12 § 15, 17 c) ; F04 R7].

**Réponses tolérées** : tableau présenté en colonnes « comptes individuels / comptes consolidés / écart » (`JUR-F05`).

**Erreurs fréquentes** : activation des 820 000 € depuis janvier 2025 ; amortissement sur 12 mois ou dès 2025 ; dépenses de 2025 portées en résultat de 2026 ; impôt différé actif ; oubli de l'impôt différé (`JUR-G06`).

#### b. Écritures (2 pts)

**C1 (bilan, 1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 203 Frais de développement | 640 000 | |
| 2803 Amortissements des frais de développement | | 96 000 |
| IDP Impôt différé passif | | 136 000 |
| RSV.CRUVELLE Réserves CRUVELLE | | 270 000 |
| RST.CRUVELLE Résultat CRUVELLE | | 138 000 |
| **Total** | **640 000** | **640 000** |
| | *Libellé : coûts de développement du radar inscrits à l'actif à compter du 01/07/2025* | | |

**C1R (compte de résultat, 1 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 6811 Dotations aux amortissements sur immobilisations incorporelles et corporelles | 96 000 | |
| CH_ID Charge d'impôt différé | 46 000 | |
| RES_CR Résultat | 138 000 | |
| 721 Production immobilisée – immobilisations incorporelles | | 280 000 |
| **Total** | **280 000** | **280 000** |

Au compte de résultat présenté par nature, les charges de personnel, de matériaux et de sous-traitance restent sur leurs lignes ; leur inscription à l'actif passe par la production immobilisée.

**Réponses tolérées** : annulation des charges par nature à la place de la production immobilisée, si le résultat est juste.

**Erreurs fréquentes** : écriture de compte de résultat déséquilibrée ou absente (`JUR-F04`) ; amortissement porté au crédit du compte 203.

#### c. Part des PNC (0,5 pt)

Le retraitement corrige les capitaux propres de CRUVELLE, partagés 80 / 20 : les PNC en supportent **20 %**, soit 20 % × 270 000 = **54 000 €** de réserves et 20 % × 138 000 = **27 600 €** de résultat (81 600 € au total) ; le groupe 216 000 € et 110 400 €.

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 38 § 54, 57, 65, 71, 97 | Recherche, critères, coût, amortissement | [V] | F04 R7, § 11 |
| PCG art. 121-5, 212-3 | Méthode de référence et faculté de laisser en charges | [V] | F04 § 1, R7 |
| IAS 12 § 15, 17 c) | Impôt différé passif sur des dépenses déduites lors de leur engagement | [V] | F04 R7 |

---

### 1.7 Subvention et gain de change latent (5 pts)

#### a. Subvention de la station d'essais (2 pts)

**Traitement (0,5 pt).** Selon IAS 20, une subvention liée à un actif est rapportée au résultat de façon systématique sur les périodes des coûts qu'elle compense ; elle est présentée soit en **produits différés**, soit en déduction de la valeur de l'actif, **jamais en capitaux propres** [V IAS 20 § 12, 24, 26 ; F04 R10]. Le manuel retient les produits différés (annexe 1.3, point 4). Les comptes 131 et 139 de la SA NIVORÈNE sont donc reclassés en un passif.

**Montants** (donnés en annexe, rappel non noté). Reprises : 640 000 / 10 × 6 / 12 = 32 000 € en 2025 et 64 000 € en 2026, soit 96 000 € ; produit différé au 31/12/2026 : 640 000 – 96 000 = **544 000 €**.

**C2 (bilan, 1 pt : 0,5 pt pour l'annulation des comptes 131 et 139, 0,5 pt pour le produit différé de 544 000 €)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 131 Subventions d'investissement octroyées | 640 000 | |
| 139 Subventions d'investissement inscrites au compte de résultat | | 96 000 |
| 487 Produits constatés d'avance – produit différé de subvention | | 544 000 |
| **Total** | **640 000** | **640 000** |
| | *Libellé : subvention de la station d'essais reclassée en produit différé* | | |

**Incidences (0,5 pt).** Le rythme de reprise est le même dans les deux référentiels (amortissement de la station) : **aucune incidence sur le résultat** (64 000 € en autres produits, aucune écriture au compte de résultat) ni sur les réserves ; les capitaux propres consolidés sont diminués de 544 000 € et les dettes augmentées d'autant. **Aucun impôt différé** : la subvention étant imposée au rythme de sa reprise, la base fiscale du produit différé est égale à sa valeur comptable (montant moins les produits qui ne seront pas imposables plus tard, ici nul) [V IAS 12 § 8 ; F04 § 7, cas a].

**Erreurs fréquentes** : subvention maintenue en capitaux propres ; produit différé de 640 000 € ; impôt différé actif constaté alors que la subvention est imposée au rythme de sa reprise ; reprise de 2025 calculée sur 12 mois.

#### b. Créance en francs suisses : vérification, traitement, impôt différé (1,5 pt)

**Vérification (0,5 pt).** Valeur au cours du jour : 1 140 000 / 0,9500 = 1 200 000 € ; au cours de clôture : 1 140 000 / 0,9120 = 1 250 000 € ; gain latent **50 000 €** : le montant porté au compte 477 est exact. Le franc suisse s'est apprécié : il faut moins de francs pour un euro, la créance vaut plus d'euros.

**Traitement (0,5 pt).** Dans les comptes individuels, l'écart est inscrit dans un compte transitoire (477) et le gain latent n'affecte pas le résultat [V PCG art. 420-5 ; F04 R12]. Selon IAS 21, les éléments monétaires sont convertis au cours de clôture et les écarts de change, gains comme pertes, sont comptabilisés **en résultat** [V IAS 21 § 23 a), 28 ; F04 R12 ; manuel, annexe 1.3, point 5] : le compte 477 est soldé et le gain de 50 000 € va en résultat financier.

**Impôt différé (0,5 pt).** Selon l'hypothèse de l'annexe 1.5, le gain ne sera imposé qu'au règlement, en 2027 : la base fiscale de la créance reste 1 200 000 €, sa valeur consolidée est 1 250 000 € ; différence temporelle imposable de 50 000 €, **passif d'impôt différé de 12 500 €** [V IAS 12 § 5, 15 ; F04 R12]. Incidence nette : + 37 500 €.

**Erreurs fréquentes** : conversion en multipliant par le cours ; aucun impôt différé, sans examen de l'hypothèse fiscale de l'annexe 1.5 (`JUR-F07`) ; gain porté en autres éléments du résultat global.

#### c. Écritures et répartition (1,5 pt)

**C3 (bilan, 0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 477 Différences de conversion – Passif | 50 000 | |
| IDP Impôt différé passif | | 12 500 |
| RST.CRUVELLE Résultat CRUVELLE | | 37 500 |
| **Total** | **50 000** | **50 000** |
| | *Libellé : gain de change latent sur la créance en francs suisses porté en résultat* | | |

**C3R (compte de résultat, 0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CH_ID Charge d'impôt différé | 12 500 | |
| RES_CR Résultat | 37 500 | |
| 766 Gains de change financiers | | 50 000 |
| **Total** | **50 000** | **50 000** |

**Répartition (0,5 pt).** Le gain est rattaché au résultat de CRUVELLE, partagé 80 / 20 : groupe 80 % × 37 500 = **30 000 €** ; PNC 20 % × 37 500 = **7 500 €**.

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 20 § 12, 24, 26 ; PCG art. 312-1 ; comptes 131, 139, 747 | Subvention en produits différés ; reprise au rythme de l'amortissement | [V] | F04 R10, § 12 ; F11 § 14.2 |
| IAS 12 § 8 | Base fiscale d'un produit perçu d'avance | [V] | F04 § 7 |
| PCG art. 420-5 ; IAS 21 § 23 a), 28 ; IAS 12 § 5, 15 | Écart de conversion des comptes individuels ; écart en résultat ; impôt différé | [V] | F04 R12 |

---

### 1.8 Opérations internes (4 pts)

#### a. Marge de TORRENZA dans les stocks de la SA NIVORÈNE (2,5 pts)

**Calcul (0,75 pt).** La marge est exprimée sur le **prix de vente** : elle vaut 25 % du stock compté au coût d'achat par la SA NIVORÈNE.
- Marge au 31/12/2025 : 160 000 × 25 % = **40 000 €** (impôt différé actif 10 000 €, incidence nette 30 000 € sur les réserves) ;
- Marge au 31/12/2026 : 240 000 × 25 % = **60 000 €** (impôt différé actif 15 000 €) ;
- Incidence de 2026 : 60 000 – 40 000 = **20 000 €** avant impôt, **15 000 €** nets.

**C4 (bilan, 0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.TORRENZA Réserves TORRENZA (40 000 × 75 %) | 30 000 | |
| RST.TORRENZA Résultat TORRENZA (20 000 × 75 %) | 15 000 | |
| IDA Impôt différé actif (60 000 × 25 %) | 15 000 | |
| 31 Matières premières et fournitures (SA NIVORÈNE) | | 60 000 |
| **Total** | **60 000** | **60 000** |
| | *Libellé : marge de TORRENZA comprise dans les stocks de la SA NIVORÈNE* | | |

**C4R (compte de résultat, 0,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 6031 Variation des stocks de matières premières et fournitures | 20 000 | |
| CH_ID Produit d'impôt différé | | 5 000 |
| RES_CR Résultat | | 15 000 |
| **Total** | **20 000** | **20 000** |

**Répartition (0,75 pt).** Les résultats internes sont éliminés en totalité et imputés à la société qui les a **réalisés**, puis répartis selon le pourcentage d'intérêt du groupe dans cette société [V manuel, annexe 1.3, point 7 ; IFRS 10 B86 c), B94 ; F04 R14, § 21.3]. La vente est **montante** : la marge a été dégagée par TORRENZA, détenue à 60 % par le groupe. Réserves : groupe 60 % × 30 000 = **18 000 €**, PNC 40 % × 30 000 = **12 000 €** ; résultat : groupe 60 % × 15 000 = **9 000 €**, PNC **6 000 €**.

**Erreurs fréquentes** : marge calculée sur le coût (25 / 125 du stock) ; marge de clôture éliminée entièrement en résultat ; élimination imputée à la SA NIVORÈNE ou partagée 75 / 25 ou 80 / 20.

#### b. Soldes, ventes, prêt, intérêts et dividende (1,5 pt)

**C5 (bilan)** : débit 401 Fournisseurs (SA NIVORÈNE) 300 000 ; crédit 411 Clients (TORRENZA) 300 000. **C5R (compte de résultat)** : débit 701 Ventes de produits finis (TORRENZA) 1 800 000 ; crédit 601 Achats stockés – Matières premières et fournitures (SA NIVORÈNE) 1 800 000 (0,25 pt). *Libellés : élimination des soldes réciproques ; élimination des ventes internes.*

**C6 (bilan)** : débit 1681 Autres emprunts (CRUVELLE) 1 000 000 ; crédit 2671 Créances rattachées à des participations – groupe (SA NIVORÈNE) 1 000 000. **C6R (compte de résultat)** : débit 7617 Revenus des créances rattachées à des participations 30 000 ; crédit 6611 Intérêts des emprunts et dettes 30 000 (1 000 000 × 3 %) (0,5 pt). Écritures sans incidence sur le résultat ni sur l'impôt [V IFRS 10 B86 c) ; F04 R14].

**Dividende (0,75 pt).** La SA NIVORÈNE a reçu 80 % × 300 000 = **240 000 €**, provenant de résultats de CRUVELLE déjà consolidés : il est éliminé de son résultat et reclassé en réserves [V manuel, annexe 1.3, point 7 ; F04 R14].

**C7 (bilan)** : débit RST.NIVORENE Résultat SA NIVORÈNE 240 000 ; crédit RSV.NIVORENE Réserves SA NIVORÈNE 240 000. **C7R (compte de résultat)** : débit 7611 Revenus des titres de participation 240 000 ; crédit RES_CR Résultat 240 000.

Les **60 000 €** versés à M. CRUVELLE ne sont pas éliminés : ils sont sortis du groupe au profit d'un tiers et diminuent les participations ne donnant pas le contrôle de CRUVELLE (réserves après distribution) ; ils figurent dans l'état des variations des capitaux propres (question 1.11).

**Erreurs fréquentes** : élimination de 300 000 € ; dividende éliminé dans les réserves de CRUVELLE ; prêt laissé à l'actif ; ventes éliminées pour la seule marge.

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c), B94 ; ANC 2020-01 art. 251-1, 251-2 (méthode commune) | Élimination totale, imputation au vendeur, dividendes internes | [V] | F04 R14, § 21.3 |

---

### 1.9 Goodwill complet de CRUVELLE (6,5 pts)

#### a. Actif net identifiable, goodwill et répartition (3 pts)

**Actif net identifiable à la juste valeur au 01/01/2025 (1,25 pt)**

| | Montant |
|---|---:|
| Capitaux propres de CRUVELLE | 4 800 000 |
| Marque « CRUVELLE Hydro » (1 600 000 – 0) | + 1 600 000 |
| Brevet du capteur de niveau radar (1 320 000 – 120 000) | + 1 200 000 |
| Stock de produits finis (1 060 000 – 900 000) | + 160 000 |
| Impôt différé passif sur les écarts (2 960 000 × 25 %) | – 740 000 |
| **Actif net identifiable** | **7 020 000** |

La marque, développée par CRUVELLE et non inscrite à son bilan, est un actif identifiable que l'acquéreur comptabilise séparément du goodwill [V IFRS 3 § 13 ; F03 § 29.2].

**Goodwill complet (1 pt).** Les PNC sont évaluées à leur juste valeur [V IFRS 3 § 19 ; manuel, annexe 1.3, point 6] : goodwill = contrepartie transférée + PNC à la juste valeur – actif net identifiable [V IFRS 3 § 32 ; F05 § 2.1] = 8 000 000 + 1 900 000 – 7 020 000 = **2 880 000 €**. La contrepartie transférée est le prix payé, hors honoraires, comptabilisés en charges de 2025 (IFRS 3 § 53 ; aucun retraitement, annexe 1.6). Aucun impôt différé sur le goodwill [V IAS 12 § 15 a) ; F05 § 2].

**Répartition (0,75 pt).** Groupe : 8 000 000 – 80 % × 7 020 000 = 8 000 000 – 5 616 000 = **2 384 000 €** ; PNC : 1 900 000 – 20 % × 7 020 000 = 1 900 000 – 1 404 000 = **496 000 €** ; total 2 880 000 € [V F05 § 2.1]. Aucune perte de valeur n'est constatée (annexe 1.3, point 6) : le goodwill est inchangé au 31/12/2026.

**Erreurs fréquentes** : honoraires de 150 000 € ajoutés au prix, éventuellement nets d'impôt comme en ANC (`JUR-G02`, transposé à tort) ; écarts retenus bruts d'impôt différé ; goodwill partiel (2 384 000 €) alors que le manuel retient la juste valeur des PNC ; écart sur le brevet calculé sur sa juste valeur totale.

#### b. Suivi des écarts d'évaluation et écritures (3,5 pts)

**Suivi (1,25 pt)**

| Élément | Écart au 01/01/2025 | Incidence de 2025 (réserves) | Incidence de 2026 (résultat) | Écart au 31/12/2026 |
|---|---:|---:|---:|---:|
| Marque (durée indéterminée, non amortie) | 1 600 000 | – | – | 1 600 000 |
| Brevet (1 200 000 / 6 = 200 000 par an) | 1 200 000 | – 200 000 | – 200 000 | 800 000 |
| Stock (vendu en 2025) | 160 000 | – 160 000 | – | 0 |
| **Total avant impôt** | **2 960 000** | **– 360 000** | **– 200 000** | **2 400 000** |
| Impôt différé passif (25 %) | – 740 000 | + 90 000 | + 50 000 | – 600 000 |
| **Net** | **2 220 000** | **– 270 000** | **– 150 000** | **1 800 000** |

La marque n'est pas amortie [V IAS 38 § 88, 107 ; F05 § 11] ; le brevet est amorti sur sa durée d'utilité restante ; le stock, vendu en 2025, est entré dans le coût des ventes consolidé à sa juste valeur à la date d'acquisition [V IFRS 10 B88 ; F05 § 13].

**C8 (bilan, 0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| 205 Concessions et droits similaires, brevets, licences, marques – marque CRUVELLE Hydro | 1 600 000 | |
| 205 Concessions et droits similaires, brevets, licences, marques – brevet | 1 200 000 | |
| 355 Produits finis | 160 000 | |
| IDP Impôt différé passif | | 740 000 |
| RSV.CRUVELLE Réserves CRUVELLE – écarts d'évaluation nets | | 2 220 000 |
| **Total** | **2 960 000** | **2 960 000** |
| | *Libellé : écarts d'évaluation de CRUVELLE au 01/01/2025* | | |

**C9 (bilan, 0,75 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| RSV.CRUVELLE Réserves CRUVELLE | 270 000 | |
| IDP Impôt différé passif | 90 000 | |
| 355 Produits finis (stock vendu en 2025) | | 160 000 |
| 2805 Amortissements des brevets | | 200 000 |
| **Total** | **360 000** | **360 000** |
| | *Libellé : incidence de 2025 des écarts d'évaluation* | | |

**C10 (bilan) et C10R (compte de résultat), 0,75 pt**

| Compte | Débit | Crédit |
|---|---:|---:|
| RST.CRUVELLE Résultat CRUVELLE | 150 000 | |
| IDP Impôt différé passif | 50 000 | |
| 2805 Amortissements des brevets | | 200 000 |
| **Total** | **200 000** | **200 000** |

| Compte | Débit | Crédit |
|---|---:|---:|
| 6811 Dotations aux amortissements sur immobilisations incorporelles et corporelles | 200 000 | |
| CH_ID Produit d'impôt différé | | 50 000 |
| RES_CR Résultat | | 150 000 |
| **Total** | **200 000** | **200 000** |

**Réponses tolérées** : C8 et C9 regroupées en une écriture des valeurs au 01/01/2026 (marque 1 600 000, brevet 1 200 000 et amortissement 200 000, IDP 650 000, réserves 1 950 000).

**Erreurs fréquentes** : marque amortie ; amortissement de 2025 du brevet porté en résultat de 2026 ; écart du stock maintenu au 31/12/2026 ; impôt différé omis sur le suivi.

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 19, 32, 53 ; IAS 12 § 15 a) | Actifs identifiables, PNC à la juste valeur, goodwill, frais connexes | [V] | F05 § 2, § 2.1 ; F03 § 29.2 |
| IAS 38 § 88, 107 ; IFRS 10 B88 | Marque non amortie ; produits et charges sur la base des justes valeurs | [V] | F05 § 11, § 13 |

---

### 1.10 Partage des capitaux propres (10 pts)

#### a. CRUVELLE (4 pts)

**Capitaux propres retraités au 31/12/2026 (1 pt)**

| Poste | Réserves | Résultat |
|---|---:|---:|
| Comptes individuels (capital 1 500 000 en plus) | 3 900 000 | 1 100 000 |
| Développement (1.6) | + 270 000 | + 138 000 |
| Gain de change latent (1.7) | – | + 37 500 |
| Écarts d'évaluation (1.9) : 2 220 000 – 270 000 | + 1 950 000 | – 150 000 |
| **Retraités** | **6 120 000** | **1 125 500** |

Capitaux propres retraités hors résultat : 1 500 000 + 6 120 000 = **7 620 000 €** ; avec le résultat : 8 745 500 €.

**Partage (1,5 pt)**

| | Total | Groupe (80 %) | PNC (20 %) |
|---|---:|---:|---:|
| Capitaux propres hors résultat | 7 620 000 | 6 096 000 | 1 524 000 |
| Titres CRUVELLE éliminés | | – 8 000 000 | |
| Goodwill complet | 2 880 000 | + 2 384 000 | + 496 000 |
| **Réserves** | | **480 000** | **2 020 000** |
| **Résultat** | 1 125 500 | **900 400** | **225 100** |
| **PNC de CRUVELLE au 31/12/2026** | | | **2 245 100** |

Contrôle : réserves du groupe = 80 % × (7 620 000 – 7 020 000) = 480 000 €, part du groupe dans les capitaux propres créés depuis l'acquisition.

**C11 (bilan, 1,5 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.CRUVELLE Capital CRUVELLE | 1 500 000 | |
| RSV.CRUVELLE Réserves CRUVELLE retraitées | 6 120 000 | |
| RST.CRUVELLE Résultat CRUVELLE retraité | 1 125 500 | |
| EA Goodwill complet | 2 880 000 | |
| 261.NIVORENE Titres CRUVELLE | | 8 000 000 |
| RSV_G Réserves consolidées – part du groupe | | 480 000 |
| RST_G Résultat consolidé – part du groupe | | 900 400 |
| RSV_M Participations ne donnant pas le contrôle – réserves | | 2 020 000 |
| RST_M Participations ne donnant pas le contrôle – résultat | | 225 100 |
| **Total** | **11 625 500** | **11 625 500** |
| | *Libellé : élimination des titres CRUVELLE, goodwill complet et partage (80 / 20)* | | |

**Erreurs fréquentes** : partage des capitaux propres individuels ; part des PNC dans le goodwill oubliée (PNC de 1 749 100 €) ; titres TORRENZA éliminés avec les capitaux propres de CRUVELLE (`JUR-G04`).

#### b. TORRENZA (4 pts)

**Capitaux propres retraités au 31/12/2026 (0,75 pt)** : capital 800 000 (dont l'augmentation de 2026) ; réserves 120 000 – 30 000 = **90 000 €** ; résultat 260 000 – 15 000 = **245 000 €** (marge interne, 1.8 a) ; hors résultat : **890 000 €**.

**Répartition du coût des titres (0,75 pt).** Les titres TORRENZA (600 000 €) sont un actif de CRUVELLE, dont le groupe détient 80 % : leur élimination diminue la part du groupe de 80 % × 600 000 = **480 000 €** et celle des PNC de CRUVELLE de 20 % × 600 000 = **120 000 €** [V F05 § 3 ; F03 § 4.1]. Le fondateur de CRUVELLE a financé, au travers de CRUVELLE, 15 % du capital de TORRENZA : sa part des capitaux propres de TORRENZA, comprise dans les 40 % des PNC, est la contrepartie de cette part du coût.

**Partage (1,25 pt)**

| | Total | Groupe (60 %) | PNC (40 %) |
|---|---:|---:|---:|
| Capitaux propres hors résultat | 890 000 | 534 000 | 356 000 |
| Titres TORRENZA éliminés (80 / 20) | – 600 000 | – 480 000 | – 120 000 |
| **Réserves** | | **54 000** | **236 000** |
| **Résultat** | 245 000 | **147 000** | **98 000** |
| **PNC de TORRENZA au 31/12/2026** | | | **334 000** |

Contrôle : les réserves du groupe valent 60 % × 90 000 = 54 000 €, part du groupe dans les résultats accumulés depuis la création (aucun goodwill, création au pair).

**C12 (bilan, 1,25 pt)**

| Compte | Débit | Crédit |
|---|---:|---:|
| CAP_ELIM.TORRENZA Capital TORRENZA | 800 000 | |
| RSV.TORRENZA Réserves TORRENZA retraitées | 90 000 | |
| RST.TORRENZA Résultat TORRENZA retraité | 245 000 | |
| 261.CRUVELLE Titres TORRENZA | | 600 000 |
| RSV_G Réserves consolidées – part du groupe | | 54 000 |
| RST_G Résultat consolidé – part du groupe | | 147 000 |
| RSV_M Participations ne donnant pas le contrôle – réserves | | 236 000 |
| RST_M Participations ne donnant pas le contrôle – résultat | | 98 000 |
| **Total** | **1 135 000** | **1 135 000** |
| | *Libellé : élimination des titres TORRENZA détenus par CRUVELLE et partage (60 / 40)* | | |

**Erreurs fréquentes** : partage à 75 / 25 ; titres éliminés en totalité contre la part du groupe (réserves du groupe de – 66 000 €, PNC de 356 000 €) ; marge interne imputée à la SA NIVORÈNE (`JUR-G04`).

#### c. Capitaux propres consolidés au 31/12/2026 (2 pts)

**Mère (0,5 pt).** Réserves de la SA NIVORÈNE 14 200 000 + dividende éliminé 240 000 = **14 440 000 €** ; résultat 3 400 000 – 240 000 = **3 160 000 €**. La subvention (544 000 €) n'est plus dans les capitaux propres (produit différé, question 1.7 a).

| Poste | Montant |
|---|---:|
| Capital (SA NIVORÈNE) | 6 000 000 |
| Réserves consolidées : 14 440 000 + 480 000 (CRUVELLE) + 54 000 (TORRENZA) | 14 974 000 |
| Résultat consolidé part du groupe : 3 160 000 + 900 400 + 147 000 | 4 207 400 |
| **Capitaux propres part du groupe** | **25 181 400** |
| Participations ne donnant pas le contrôle : 2 245 100 + 334 000 | 2 579 100 |
| dont résultat : 225 100 + 98 000 | 323 100 |
| **Total des capitaux propres** | **27 760 500** |

(1 pt pour les lignes du groupe, 0,5 pt pour les PNC et le total.)

**Contrôle global** : capitaux propres individuels hors subvention 31 280 000 (23 600 000 + 6 500 000 + 1 180 000) + développement 408 000 + change 37 500 – marge 45 000 + écarts d'évaluation nets 1 800 000 + goodwill 2 880 000 – titres 8 600 000 = **27 760 500 €**. En IFRS, les PNC font partie du total des capitaux propres [V IFRS 10 § 22 ; F14 § 2.2].

**Erreurs fréquentes** : capital des filiales ajouté à celui de la mère ; subvention laissée dans les capitaux propres ; PNC présentées hors des capitaux propres, comme les intérêts minoritaires en ANC.

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 b), B94 | Élimination des titres, PNC en capitaux propres, attribution du résultat | [V] | F03 § 21.2 ; F05 § 3 |
| IFRS 3 § 19, 32 | Goodwill complet, part des PNC | [V] | F05 § 2.1 |

---

### 1.11 État des variations des capitaux propres consolidés (5 pts)

**Mouvements de 2026 (1,5 pt).**
- Résultat net : part du groupe **4 207 400 €**, PNC **323 100 €** (question 1.10 c) ; le groupe n'a aucun autre élément du résultat global : le résultat global égale le résultat net.
- Distributions aux propriétaires : dividende de la SA NIVORÈNE, **1 200 000 €** (part du groupe) ; dividende de CRUVELLE versé au fondateur, **60 000 €** (PNC) ; les 240 000 € reçus par la SA NIVORÈNE sont internes et n'apparaissent pas.
- Apport des propriétaires : augmentation de capital de TORRENZA. Les 300 000 € de CRUVELLE sont internes ; l'apport de l'installateur, **100 000 €**, augmente les PNC. Par l'approche directe : PNC + 40 % × 400 000 – 20 % × 300 000 = **+ 100 000 €** ; groupe + 60 % × 400 000 – 80 % × 300 000 = **0**. Les pourcentages étant inchangés, il n'y a pas de changement de participation à présenter.

**État des variations des capitaux propres consolidés de 2026 (2,5 pts)**

| | Capital | Réserves et résultat consolidés | Total part du groupe | Participations ne donnant pas le contrôle | Total |
|---|---:|---:|---:|---:|---:|
| **Capitaux propres au 01/01/2026** | 6 000 000 | 16 174 000 | 22 174 000 | 2 216 000 | 24 390 000 |
| Résultat net de 2026 (résultat global) | | 4 207 400 | 4 207 400 | 323 100 | 4 530 500 |
| Dividende de la SA NIVORÈNE | | – 1 200 000 | – 1 200 000 | | – 1 200 000 |
| Dividende de CRUVELLE versé au fondateur | | | | – 60 000 | – 60 000 |
| Augmentation de capital de TORRENZA (apport de l'installateur) | | | | + 100 000 | + 100 000 |
| **Capitaux propres au 31/12/2026** | **6 000 000** | **19 181 400** | **25 181 400** | **2 579 100** | **27 760 500** |

(0,5 pt par ligne de mouvement correctement placée, 0,5 pt pour la ligne de clôture.)

**Concordance (0,5 pt).** Réserves et résultat consolidés : 14 974 000 + 4 207 400 = 19 181 400 € ; part du groupe 25 181 400 € ; PNC 2 579 100 € ; total 27 760 500 € : les soldes concordent avec la question 1.10 c. Par société : PNC de CRUVELLE 2 080 000 + 225 100 – 60 000 = 2 245 100 € ; de TORRENZA 136 000 + 98 000 + 100 000 = 334 000 €.

**Apport au lecteur (0,5 pt).** L'état rapproche, pour chaque composante, les capitaux propres d'ouverture et de clôture en distinguant le résultat global de l'exercice et les transactions avec les propriétaires, apports et distributions, séparément pour les propriétaires de la mère et pour les participations ne donnant pas le contrôle [V IAS 1 § 106 ; F14 § 2.4] : le lecteur voit ainsi que la hausse de 3 370 500 € vient du résultat, diminué des dividendes, et d'un apport des associés minoritaires.

**Réponses tolérées** : colonne des réserves et du résultat présentée en deux colonnes (réserves, résultat de l'exercice), avec affectation du résultat de 2025 en ligne distincte (mouvement interne aux capitaux propres) ; dividende par action (2 €) indiqué dans l'état ou en note (IAS 1 § 107).

**Erreurs fréquentes** : dividende de 300 000 € de CRUVELLE porté en totalité ; dividende interne de 240 000 € présenté ; apport de 400 000 € ou de 300 000 € ; résultat de l'ensemble porté en part du groupe ; état présenté comme une annexe facultative, comme l'analyse du règlement ANC (`JUR-F07`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 10, 106, 107 | État des variations des capitaux propres : contenu minimal | [V] | F14 § 2.1, § 2.4 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Fusion-absorption ou apport partiel d'actif, conséquences pour SAVINELLE et ses associés, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 1,5 |
| 2.2 a) Droit commun et régime de faveur chez SAVINELLE, impôt de droit commun | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 1,75 |
| 2.2 b) Engagements de la distillerie, réintégration annuelle et impôt correspondant | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 1,75 |
| 2.3 a) Parité, actions émises, augmentation de capital, prime, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.3 b) Soulte, équité pour chaque associé, contrainte légale | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.4 Contrôle, sens de l'opération, mode d'évaluation, réponse à Mme SAVINELLE | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.5 Actif net identifié à la valeur réelle, éléments non inscrits, fonds commercial, composition des apports | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 5 |
| 2.6 a) Distillerie ARNAVELLE : augmentation de capital, soulte, réalisation des apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2,5 |
| 2.6 b) SAVINELLE : transmission du patrimoine, droits des associés et règlement | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 1,5 |
| 2.7 Frais de fusion et créance réciproque | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 2 |
| 2.8 Note à Mme ARNAVELLE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Fusion-absorption ou apport partiel d'actif (1,5 pt)

- *Fusion-absorption (0,5 pt).* Une société transmet **tout son patrimoine** à une société qui existe déjà [V C. com. L. 236-1, al. 1, PCG art. 710-2, F01 § 1]. Elle est **dissoute sans liquidation** ; son patrimoine passe **à titre universel** à l'absorbante, dans l'état où il se trouve à la réalisation ; l'absorbante augmente son capital et ses associés deviennent associés de l'absorbante, qui leur remet des actions nouvelles et, éventuellement, une soulte en espèces limitée à 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-1, al. 3, et L. 236-3, I, F01 § 1 et § 4].
- *Apport partiel d'actif (0,25 pt).* Une société apporte **un ensemble d'actifs et de passifs qui constitue une branche autonome** d'activité et reçoit **elle-même** en échange des titres de la société bénéficiaire [V PCG art. 710-2, F01 § 1]. L'apporteuse **subsiste** avec le reste de son patrimoine ; elle n'est pas dissoute, et ses associés ne reçoivent rien directement.
- *Conséquences pour SAVINELLE et ses associés (0,5 pt) et référentiel (0,25 pt).*
  - **Fusion (formule retenue)** : SAVINELLE disparaît le 1er avril 2027 ; les vergers, l'atelier, les stocks, les créances et les dettes passent à la distillerie ; M. et Mme SAVINELLE deviennent **directement** associés de la distillerie, avec 4 800 et 3 200 actions nouvelles, et reçoivent la soulte (2.3) (0,25).
  - **Apport partiel d'actif (proposition initiale)** : SAVINELLE aurait gardé ses vergers et serait devenue elle-même associée de la distillerie, propriétaire des actions reçues ; M. et Mme SAVINELLE n'auraient détenu la distillerie qu'**indirectement**, par SAVINELLE, transformée en société qui loue des vergers et détient une participation. La distillerie n'aurait pas été propriétaire des vergers, ce que la famille ARNAVELLE refuse (0,25).
  - Dans les deux cas, l'opération est enregistrée dans les **comptes individuels** selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié), qui fixe le mode d'évaluation des apports et leur inscription chez la société qui les reçoit [V PCG art. 710-1, 710-2, 720-1, F01 § 1] (0,25).

---

### 2.2 Régime fiscal (3,5 pts)

**a) Conséquences pour SAVINELLE (1,75 pt)**

- *Régime de droit commun (0,5 pt).* La fusion est assimilée, pour SAVINELLE, à une **cessation d'entreprise** : elle est imposée immédiatement sur le bénéfice de la période écoulée depuis la dernière clôture, sur les **plus-values** dégagées sur tous les éléments apportés, **fonds commercial compris**, et sur les **provisions** dont l'imposition était différée [V BOI-IS-FUS-10-10-10 § 1, BOI-IS-FUS-10-10-20 § 10 et 20, F02 § 2]. SAVINELLE n'a aucune provision : ce dernier point est sans objet. La distillerie inscrirait les biens reçus à leur valeur d'apport, qui servirait de base aux amortissements et aux plus-values futurs [V BOI-IS-FUS-10-10-20 § 30, F02 § 2] ; aucun impôt différé ne serait intégré aux apports [V F02 § 6].
- *Impôt de droit commun (0,5 pt).*

| Élément | Valeur d'apport | Valeur fiscale | Plus-value |
|---|---:|---:|---:|
| Terrain des vergers | 160 000 | 70 000 | 90 000 |
| Atelier de fabrication | 600 000 | 480 000 | 120 000 |
| Matériel de cuisson et de conditionnement | 330 000 | 290 000 | 40 000 |
| Produits finis | 240 000 | 210 000 | 30 000 |
| Fonds commercial (hypothèse de droit commun, annexe 2.4) | 537 000 | 0 | 537 000 |
| **Total** | | | **817 000** |

  Impôt sur les sociétés : 817 000 × 25 % = **204 250 €**, à la charge de SAVINELLE. Le fonds commercial est plus faible qu'en régime de faveur (563 000 €, 2.5) de 26 000 €, montant de la provision pour impôts qui n'existerait pas : la valeur globale (1 650 000 €) est la même dans les deux hypothèses.
- *Régime de faveur (0,75 pt).*
  - Les **plus-values nettes et profits** dégagés sur les éléments apportés **ne sont pas soumis à l'IS** chez SAVINELLE [V CGI art. 210 A-1, F02 § 2] : les 204 250 € ne sont pas payés en 2027. Les provisions ne seraient imposables que si elles devenaient sans objet [V CGI art. 210 A-2] (sans objet ici) (0,25).
  - Le **résultat du premier trimestre 2027** reste imposé, quel que soit le régime [V BOI-IS-FUS-10-20-30 § 210 et 330, F02 § 2] : l'impôt figure dans les dettes fiscales reprises par la distillerie (0,25).
  - Conditions : l'opération répond à la définition fiscale de la fusion, la soulte ne dépassant pas 10 % de la valeur nominale des actions attribuées (10 000 € pour un plafond de 32 000 €, 2.3 b) ; elle a un motif économique (regroupement des marques et du réseau commercial) ; les deux sociétés sont soumises à l'IS ; la distillerie prend les engagements de l'art. 210 A-3 dans le traité [V CGI art. 210-0 A, I, 1° a, et III, art. 210 C-1, F02 § 1] (0,25). L'impôt n'est pas supprimé : il est **reporté** sur la distillerie (b).

**b) Engagements de la Distillerie ARNAVELLE (1,75 pt)**

- *Engagements appliqués au cas (1 pt).* L'exonération est subordonnée à l'engagement de la distillerie, dans le traité [V CGI art. 210 A-3, F02 § 4] :
  - a) **reprendre à son passif les provisions dont l'imposition est différée** : SAVINELLE n'en a pas (ni provision réglementée, ni autre provision) ; la provision pour engagements de retraite et la provision pour impôts inscrites à la valeur réelle (2.5) ne sont pas des provisions de SAVINELLE ;
  - b) se substituer à SAVINELLE pour la réintégration des **résultats dont l'imposition avait été différée** : aucun ici ;
  - c) calculer la plus-value d'une cession future des **immobilisations non amortissables** d'après leur **valeur fiscale chez SAVINELLE** : 70 000 € pour le terrain des vergers (et non 160 000 €), 45 000 € pour le terrain de l'atelier ; le **fonds commercial**, que la distillerie n'amortira pas, relève aussi de cette règle, avec une valeur fiscale nulle [V CGI art. 210 A-3 d, al. 2, et art. 39, 1-2°, F02 § 4] (0,25) ;
  - d) **réintégrer** dans son résultat imposable les plus-values sur **biens amortissables** (atelier et matériel ; aucune sur les plantations) ; en contrepartie, elle calcule ses amortissements et les plus-values futures sur les **valeurs d'apport** (600 000 € et 330 000 €) ; la cession d'un de ces biens rendrait immédiatement imposable la fraction non encore réintégrée (0,5) ;
  - e) inscrire les éléments autres que les immobilisations à leur valeur fiscale chez SAVINELLE, ou, à défaut, comprendre le profit dans son résultat de l'exercice de l'opération : la distillerie inscrit les produits finis à 240 000 € et réintègre en 2027 le profit de **30 000 €** (annexe 2.4) (0,25).
- *Réintégration annuelle (0,75 pt).*
  - Part des constructions dans la plus-value nette sur biens amortissables : 120 000 / (120 000 + 40 000) = **75 %**, inférieure à 90 % : la durée de quinze ans s'applique à l'atelier, sans calcul de durée moyenne [V CGI art. 210 A-3 d, F02 § 2] (0,25).
  - Atelier : 120 000 / 15 = **8 000 €** par an ; matériel : 40 000 / 5 = **8 000 €** par an [V BOI-IS-FUS-10-20-40-20 § 110 et 120, F02 § 4 d].
  - Réintégration : **16 000 €** par an de 2027 à 2031 (une fraction entière en 2027, annexe 2.4), puis 8 000 € par an de 2032 à 2041 ; impôt correspondant : 16 000 × 25 % = **4 000 €** par an jusqu'en 2031, puis 2 000 € (0,5).
  - Ces 4 000 € annuels viennent en déduction de la provision pour impôts intégrée à l'apport (2.5), reprise en résultat au fur et à mesure de son utilisation [V PCG art. 744-1, F01 § 3.1, F02 § 4 d].

---

### 2.3 Parité, rémunération et soulte (5 pts)

**a) Parité, actions émises et répartition du capital (3 pts)**

- *Parité exacte (0,75 pt).* 165 / 205 = **33 / 41** (fraction irréductible) : 33 actions ARNAVELLE pour 41 actions SAVINELLE [V méthode F01 § 4]. Elle conduirait à émettre 10 000 × 33 / 41 = **8 048,78** actions : le nombre n'est pas entier, et aucun des deux associés ne détient un multiple de 41 actions (M. SAVINELLE recevrait 4 829,27 actions, Mme SAVINELLE 3 219,51). Il faudrait régler des rompus. Le projet retient une parité simple, **4 pour 5**, légèrement inférieure (0,80 contre 0,8049), et complète l'échange par une soulte.
- *Actions et augmentation de capital (0,75 pt).* Actions à émettre : 10 000 × 4 / 5 = **8 000 actions** ; augmentation de capital : 8 000 × 40 = **320 000 €** (toutes les actions SAVINELLE sont rémunérées : la distillerie n'en détient aucune).
- *Prime de fusion (0,75 pt).* Valeur des apports (valeur réelle, 2.4 et 2.5) 1 650 000 – augmentation de capital 320 000 – soulte 10 000 = **1 320 000 €** [V méthode F01 § 4 ; prime calculée avant imputation des frais, ramenée à 1 284 000 € après les frais nets d'impôt, 2.7]. La soulte rémunère une partie des actions SAVINELLE : elle n'est pas une prime.
- *Répartition du capital après l'opération (0,75 pt).*

| Associé | Actions avant | Actions reçues | Actions après | % après |
|---|---:|---:|---:|---:|
| ARNAVELLE Participations | 21 000 | – | 21 000 | **55,26 %** |
| M. Rémi BERTHALON | 9 000 | – | 9 000 | 23,68 % |
| M. Mathieu SAVINELLE | – | 6 000 × 4/5 = 4 800 | 4 800 | 12,63 % |
| Mme Agnès SAVINELLE | – | 4 000 × 4/5 = 3 200 | 3 200 | 8,42 % |
| **Total** | **30 000** | **8 000** | **38 000** | **100 %** (99,99 % après arrondi des lignes) |

  ARNAVELLE Participations passe de 70 % à 55,26 % : elle garde la majorité des droits de vote. M. et Mme SAVINELLE détiennent ensemble 21,05 %.

**b) Soulte, équité et contrainte légale (2 pts)**

- *Soulte (0,5 pt).* Par action SAVINELLE : 165 – 4/5 × 205 = 165 – 164 = **1 €** ; au total : 10 000 × 1 = **10 000 €**, versés le 1er avril 2027 (6 000 € à M. SAVINELLE, 4 000 € à Mme SAVINELLE).
- *Équité pour chaque associé (0,75 pt).*

| Associé | Droits (actions × 165 €) | Actions reçues × 205 € | Soulte | Total reçu |
|---|---:|---:|---:|---:|
| M. Mathieu SAVINELLE | 6 000 × 165 = 990 000 | 4 800 × 205 = 984 000 | 6 000 | **990 000** |
| Mme Agnès SAVINELLE | 4 000 × 165 = 660 000 | 3 200 × 205 = 656 000 | 4 000 | **660 000** |

  Chacun reçoit exactement la valeur de ses actions ; la valeur de l'action ARNAVELLE ne change pas : (6 150 000 + 1 650 000 – 10 000) / 38 000 = **205 €**. Les associés de la distillerie ne perdent rien non plus : l'échange est équitable.
- *Contrainte légale (0,75 pt).* La soulte ne peut dépasser **10 % de la valeur nominale des actions attribuées** [V C. com. L. 236-1, al. 3, F01 § 4] : 10 % × 8 000 × 40 = **32 000 €**. La soulte de 10 000 € respecte la limite (soit 1,25 € par action reçue, pour 4 € autorisés). La même limite figure dans la définition fiscale de la fusion [V CGI art. 210-0 A, I, 1° a, F02 § 1] : le régime de faveur n'est pas compromis.

---

### 2.4 Contrôle, sens de l'opération et mode d'évaluation des apports (2 pts)

- *Situation de contrôle (0,75 pt).*
  - La **distillerie** est contrôlée de manière exclusive par **ARNAVELLE Participations** (70 % des droits de vote, désignation de la présidente).
  - **SAVINELLE** appartient à deux personnes physiques, M. SAVINELLE (60 %) et sa sœur (40 %) ; aucune personne morale ne la contrôle.
  - Aucune des deux sociétés ne détient d'actions de l'autre, et aucune entité ne contrôle les deux : l'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1 et 741-2, F01 § 2.1].
- *Sens (0,75 pt).* Après l'opération, ARNAVELLE Participations, actionnaire principal de l'absorbante, détient **55,26 %** des droits de vote (2.3 a) : elle **conserve le contrôle** de la distillerie, même diluée. Les associés de SAVINELLE (21,05 % à eux deux) ne prennent pas le contrôle de l'absorbante ; même réunis avec M. BERTHALON, ils n'atteindraient que 44,74 %, et aucun pacte ne les lie. La fusion est réalisée **à l'endroit** [V PCG art. 742-1, F01 § 2.2] : la distillerie est l'initiatrice, SAVINELLE la cible.
- *Mode d'évaluation et réponse à Mme SAVINELLE (0,5 pt).*
  - Une fusion à l'endroit sous contrôle distinct est une **prise de contrôle** : les apports sont évalués à la **valeur réelle** [V PCG art. 743-1, tableau, cas (4), F01 § 2.3]. La valeur comptable n'est pas un choix des parties : la demande ne peut pas être suivie (0,25).
  - Le mode d'évaluation comptable et le régime fiscal sont deux questions distinctes : c'est le **régime de faveur**, pas la valeur comptable, qui évite à SAVINELLE l'impôt sur ses plus-values (2.2) ; il s'applique à des apports évalués à la valeur réelle, l'impôt étant reporté sur la distillerie (réintégration des plus-values sur biens amortissables, valeur fiscale des terrains). Pour M. et Mme SAVINELLE eux-mêmes, l'échange de leurs actions n'est pas imposé l'année de l'échange, sauf à concurrence de la soulte [V CGI art. 150-0 B, al. 1 et 3, F02 § 2 quater] (0,25).

---

### 2.5 Apports de SAVINELLE à la valeur réelle (5 pts)

- *Frais d'augmentation de capital (0,5 pt).* Ils figurent à l'actif pour 18 000 € mais ne représentent aucune valeur pour la société regroupée : c'est un **actif fictif**, qui n'est pas repris dans les apports [V corrigé du sujet zéro, F01 § 3.3]. Étant encore déductibles (annexe 2.4), ils donnent lieu à un impôt différé actif.
- *Éléments identifiés inscrits au bilan, à leur valeur réelle (0,75 pt)* [V PCG art. 744-1, F01 § 3.1] :

| Élément | Valeur nette comptable | Valeur réelle | Plus-value |
|---|---:|---:|---:|
| Terrain de l'atelier | 45 000 | 45 000 | – |
| Terrain des vergers | 70 000 | 160 000 | 90 000 |
| Plantations des vergers | 36 000 | 36 000 | – |
| Atelier de fabrication | 480 000 | 600 000 | 120 000 |
| Matériel de cuisson et de conditionnement | 290 000 | 330 000 | 40 000 |
| Matières premières et emballages | 110 000 | 110 000 | – |
| Produits finis | 210 000 | 240 000 | 30 000 |
| Clients | 380 000 | 380 000 | – |
| Banques | 150 000 | 150 000 | – |
| **Actifs identifiés** | **1 771 000** | **2 051 000** | **280 000** |
| Dettes (emprunts, fournisseurs, dettes sociales et fiscales) | 870 000 | 870 000 | – |

- *Engagements de retraite (0,5 pt).* Non provisionnés par SAVINELLE, ils constituent un **passif identifié** qui ne figure pas à son bilan : ils sont inscrits au traité pour **68 000 €** [V PCG art. 744-1, qui cite les provisions pour retraites, F01 § 3.1]. La distillerie les inscrit en provision, même si elle ne provisionnait pas ses propres engagements [V art. 744-1].
- *Impôt différé intégré à l'apport (1,25 pt).* Sous le régime de faveur, la distillerie supportera l'impôt sur les plus-values qui seront imposées chez elle, et profitera des déductions futures : c'est un passif (ou un actif) identifié non inscrit au bilan de SAVINELLE [V PCG art. 744-1, F01 § 3.3, F02 § 6].

| Élément | Base | Justification | Impôt différé (25 %) |
|---|---:|---|---:|
| Atelier | + 120 000 | plus-value réintégrée sur quinze ans | + 30 000 |
| Matériel | + 40 000 | plus-value réintégrée sur cinq ans | + 10 000 |
| Produits finis | + 30 000 | profit imposé chez la distillerie en 2027 | + 7 500 |
| Engagements de retraite | – 68 000 | déductibles lors du versement | – 17 000 |
| Frais d'augmentation de capital | – 18 000 | encore déductibles (hypothèse) | – 4 500 |
| Terrain des vergers | 0 | pas de cession envisagée (convention de l'énoncé) | – |
| Fonds commercial | 0 | élément résiduel, aucun impôt différé (énoncé) | – |
| **Total** | **+ 104 000** | | **+ 26 000** |

  Solde net passif : **provision pour impôts de 26 000 €** dans l'apport (0,5 pour les trois plus-values, 0,5 pour la retraite et les frais d'établissement, 0,25 pour le montant net et l'exclusion justifiée du terrain et du fonds commercial).
- *Actif net identifié à la valeur réelle (0,75 pt).* 2 051 000 – 870 000 – 68 000 – 26 000 = **1 087 000 €**. Rapprochement : actif net comptable 919 000 + plus-values 280 000 – frais d'augmentation de capital 18 000 – engagements de retraite 68 000 – provision pour impôts 26 000 = 1 087 000 €.
- *Fonds commercial (0,75 pt).* Valeur globale 1 650 000 – actif net identifié 1 087 000 = **563 000 €**, écart positif inscrit sur une ligne « fonds commercial » au traité et repris au bilan de la distillerie [V PCG art. 744-1, F01 § 3.1]. Il représente la marque SAVINELLE, la clientèle des épiceries fines et de la distribution régionale et le savoir-faire, non identifiés séparément par l'évaluateur.
- *Composition des apports (0,5 pt).*

| Apports | Montant |
|---|---:|
| Fonds commercial | 563 000 |
| Actifs identifiés à la valeur réelle | 2 051 000 |
| – Provision pour engagements de retraite | – 68 000 |
| – Provision pour impôts | – 26 000 |
| – Dettes | – 870 000 |
| **Valeur des apports (= valeur globale de SAVINELLE)** | **1 650 000** |

---

### 2.6 Écritures du 1er avril 2027 (4 pts)

**a) Distillerie ARNAVELLE (2,5 pts)**

**S1 — Augmentation de capital et soulte (0,75 pt).**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société (associés de SAVINELLE) | 1 650 000 | |
| 101 | Capital (8 000 actions × 40 €) | | 320 000 |
| 1042 | Primes de fusion (1 650 000 – 320 000 – 10 000) | | 1 320 000 |
| 512 | Banques (soulte : 10 000 × 1 €) | | 10 000 |

**S2 — Réalisation des apports à la valeur réelle (1,75 pt : 0,25 pour le fonds commercial, 0,5 pour les actifs inscrits à leur valeur réelle sans amortissements repris, 0,5 pour les deux provisions, 0,5 pour les dettes et le solde du compte d'apport).** Les éléments sont inscrits pour leur valeur réelle, qui devient leur valeur brute chez la distillerie ; les frais d'augmentation de capital ne sont pas repris [V PCG art. 744-1, F01 § 3.1 et § 9].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 207 | Fonds commercial | 563 000 | |
| 211 | Terrains (terrain de l'atelier) | 45 000 | |
| 211 | Terrains (terrain des vergers) | 160 000 | |
| 212 | Agencements et aménagements de terrains (plantations des vergers) | 36 000 | |
| 2131 | Bâtiments (atelier de fabrication) | 600 000 | |
| 2154 | Matériels industriels (matériel de cuisson et de conditionnement) | 330 000 | |
| 31 | Matières premières et fournitures | 110 000 | |
| 355 | Produits finis | 240 000 | |
| 411 | Clients (dont créance sur la distillerie 26 400) | 380 000 | |
| 512 | Banques | 150 000 | |
| 1521 | Provisions pour pensions et obligations similaires | | 68 000 |
| 1523 | Provisions pour impôts | | 26 000 |
| 164 | Emprunts auprès des établissements de crédit | | 520 000 |
| 401 | Fournisseurs | | 190 000 |
| 43 | Sécurité sociale et autres organismes sociaux (dettes sociales) | | 70 000 |
| 44 | État et autres collectivités publiques (dettes fiscales) | | 90 000 |
| 4561 | Associés – Comptes d'apport en société | | 1 650 000 |
| | **Totaux** | **2 614 000** | **2 614 000** |

**b) SAVINELLE (1,5 pt)**

**S3 — Transmission du patrimoine (0,75 pt).** SAVINELLE constate sa créance sur la distillerie pour la valeur d'apport, sort ses actifs (frais d'augmentation de capital compris) et leurs amortissements, ses dettes, et dégage un résultat de fusion égal à la différence entre la valeur d'apport et son actif net comptable : 1 650 000 – 919 000 = **731 000 €**, classé en résultat exceptionnel (annexe 2.6) et non imposé (régime de faveur).

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 467 | Divers comptes débiteurs – Distillerie ARNAVELLE, compte d'apport | 1 650 000 | |
| 2801 | Amortissements des frais d'établissement | 12 000 | |
| 2812 | Amortissements des agencements et aménagements de terrains (plantations) | 60 000 | |
| 2813 | Amortissements des constructions (atelier) | 420 000 | |
| 2815 | Amortissements des installations, matériel et outillage industriels | 470 000 | |
| 164 | Emprunts auprès des établissements de crédit | 520 000 | |
| 401 | Fournisseurs | 190 000 | |
| 43 | Sécurité sociale et autres organismes sociaux | 70 000 | |
| 44 | État et autres collectivités publiques | 90 000 | |
| 2013 | Frais d'augmentation de capital et d'opérations diverses | | 30 000 |
| 211 | Terrains (atelier et vergers) | | 115 000 |
| 212 | Agencements et aménagements de terrains (plantations) | | 96 000 |
| 2131 | Bâtiments | | 900 000 |
| 2154 | Matériels industriels | | 760 000 |
| 31 | Matières premières et fournitures | | 110 000 |
| 355 | Produits finis | | 210 000 |
| 411 | Clients | | 380 000 |
| 512 | Banques | | 150 000 |
| 778 | Autres produits exceptionnels (résultat de fusion) | | 731 000 |
| | **Totaux** | **3 482 000** | **3 482 000** |

**S4 et S5 — Droits des associés et règlement (0,75 pt).** Après virement au compte 120 des charges et produits de la période et du résultat de fusion (écriture de clôture non détaillée), les capitaux propres, résultat de fusion compris (919 000 + 731 000 = 1 650 000 €), reviennent aux deux associés à proportion de leurs actions ; la distillerie leur remet directement les actions nouvelles et la soulte, ce qui solde la créance de SAVINELLE. Tous les comptes de SAVINELLE sont soldés.

| Écriture | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| S4 | 101 | Capital | 500 000 | |
| | 1061 | Réserve légale | 50 000 | |
| | 1068 | Autres réserves | 309 000 | |
| | 120 | Résultat de l'exercice (60 000 + 731 000) | 791 000 | |
| | 456 | Associés – Opérations sur le capital (M. SAVINELLE, 60 %) | | 990 000 |
| | 456 | Associés – Opérations sur le capital (Mme SAVINELLE, 40 %) | | 660 000 |
| S5 | 456 | M. SAVINELLE : 4 800 actions × 205 € + 6 000 € | 990 000 | |
| | 456 | Mme SAVINELLE : 3 200 actions × 205 € + 4 000 € | 660 000 | |
| | 467 | Divers comptes débiteurs – Distillerie ARNAVELLE, compte d'apport | | 1 650 000 |

---

### 2.7 Écritures complémentaires chez la Distillerie ARNAVELLE (2 pts)

**S6 — Frais de fusion (1 pt).** Les frais de fusion peuvent être inscrits en frais d'établissement ou imputés sur la prime de fusion [V PCG art. 212-9, F01 § 7]. La distillerie les impute sur la prime pour leur montant **net d'impôt**, l'économie d'impôt étant constatée en diminution de l'IS [V avis CU CNC n° 2000-D, F01 § 7] : 48 000 × 75 % = 36 000 € ; prime de fusion après imputation : 1 320 000 – 36 000 = **1 284 000 €**.

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1042 | Primes de fusion (48 000 × 75 %) | 36 000 | |
| 444 | État – Impôts sur les bénéfices (48 000 × 25 %) | 12 000 | |
| 512 | Banques | | 48 000 |

**S7 — Créance réciproque (1 pt : 0,5 pour l'écriture, 0,5 pour la justification par la confusion).** La créance de 26 400 € que SAVINELLE détenait sur la distillerie est entrée dans le patrimoine de la distillerie, qui en est aussi la débitrice : la réunion des qualités de créancier et de débiteur dans la même personne **éteint la créance par confusion** [V C. civ. art. 1349, F01 § 8].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 401 | Fournisseurs (dette de la distillerie envers SAVINELLE) | 26 400 | |
| 411 | Clients (créance de SAVINELLE sur la distillerie, reçue avec l'apport) | | 26 400 |

*Remarque.* SAVINELLE n'a ni provision réglementée, ni amortissement dérogatoire, ni subvention d'investissement (annexe 2.2) : aucune reconstitution n'est à imputer sur la prime de fusion.

---

### 2.8 Note à Mme ARNAVELLE, présidente de la Distillerie ARNAVELLE (2 pts)

*Objet : effets de l'absorption de SAVINELLE sur la distillerie au 1er avril 2027.*

- *Capitaux propres juste après l'opération (0,75 pt).*

| Poste | Avant | Variation | Après |
|---|---:|---:|---:|
| Capital (38 000 actions de 40 €) | 1 200 000 | + 320 000 | 1 520 000 |
| Prime de fusion | – | + 1 320 000 – 36 000 | 1 284 000 |
| Réserve légale | 120 000 | | 120 000 |
| Autres réserves | 2 030 000 | | 2 030 000 |
| Résultat de la période du 01/01 au 31/03/2027 | 150 000 | | 150 000 |
| **Total** | **3 500 000** | **+ 1 604 000** | **5 104 000** |

  Contrôle : 3 500 000 + valeur des apports 1 650 000 – soulte 10 000 – frais nets 36 000 = 5 104 000 €.
- *Ce que la fusion fait entrer au bilan et répartition du pouvoir (0,5 pt).*
  - À l'actif : un **fonds commercial** de 563 000 €, non amorti, les vergers, l'atelier et le matériel à leur valeur réelle (1 171 000 €, plantations et terrain de l'atelier compris), les stocks et les créances ; la trésorerie passe de 480 000 € à 572 000 € (+ 150 000 reçus de SAVINELLE, – 10 000 de soulte, – 48 000 de frais).
  - Au passif : 520 000 € d'emprunts supplémentaires, une **provision pour engagements de retraite** de 68 000 €, qui s'ajoute à celle de la distillerie (158 000 € au total), et une **provision pour impôts** de 26 000 €, impôt latent repris de SAVINELLE.
  - **Pouvoir** : ARNAVELLE Participations garde le contrôle avec 55,26 % des droits de vote ; deux nouveaux associés, M. et Mme SAVINELLE, détiennent ensemble 21,05 % ; M. BERTHALON passe de 30 % à 23,68 %.
- *Enjeux pour les parties prenantes (0,75 pt).*
  - **Associés** : l'échange étant équitable, aucun associé ne perd de valeur (205 € par action après l'opération) ; la famille ARNAVELLE et M. BERTHALON sont dilués en droits de vote ; M. et Mme SAVINELLE deviennent associés minoritaires d'une société plus grande ; leur échange d'actions n'est imposé qu'à concurrence de la soulte.
  - **Créanciers de SAVINELLE** (fournisseurs, salariés, organismes sociaux) : leur débiteur devient la distillerie, qui reprend toutes les dettes de SAVINELLE par la transmission universelle du patrimoine et dont les capitaux propres atteignent 5,1 M€.
  - **Banque** : la distillerie doit l'informer (clause de son emprunt) ; ses emprunts passent à 1 720 000 € pour des capitaux propres de 5 104 000 € ; les actifs reçus, dont un fonds commercial de 563 000 €, et la nouvelle activité modifient son risque.
  - **Administration fiscale** : la distillerie doit respecter les engagements du régime de faveur : réintégrer 16 000 € par an jusqu'en 2031 puis 8 000 € jusqu'en 2041 (4 000 € puis 2 000 € d'impôt), le profit de 30 000 € sur les produits finis en 2027, calculer une plus-value future sur les vergers à partir de 70 000 € et sur le fonds commercial à partir d'une valeur nulle ; la cession de l'atelier ou du matériel rendrait imposable la fraction non réintégrée. Le non-respect de ces engagements ferait perdre le bénéfice du régime (204 250 € d'impôt de droit commun).

---

### Réponses tolérées
- **2.1** : formule d'apport partiel présentée avec une SAVINELLE qui distribuerait ensuite les actions à ses associés, si le candidat indique que les actions sont d'abord reçues par la société apporteuse.
- **2.2 a** : calcul de droit commun qui présente aussi l'imposition du résultat du premier trimestre (déjà comptabilisée), si l'impôt sur les plus-values de 204 250 € est isolé.
- **2.2 b** : réintégration présentée sur une seule ligne (120 000 / 15 + 40 000 / 5) sans le contrôle des 90 %, mais 0,25 en moins.
- **2.3 a** : parité exacte exprimée en nombre décimal (0,8049) ; prime présentée avant soulte (1 330 000 €), puis diminuée de la soulte dans une écriture distincte.
- **2.3 b** : plafond vérifié par action (1,25 € pour 4 € par action reçue, ou 1 € pour 3,20 € par action SAVINELLE).
- **2.5** : impôt différé présenté en deux montants (passif de 47 500 € et actif de 21 500 €), si le solde net de 26 000 € est retenu dans l'apport ; fonds commercial obtenu par la différence entre la valeur globale et l'actif net comptable corrigé, si le calcul aboutit à 563 000 €.
- **2.6 a** : soulte enregistrée en deux temps (compte 468 au crédit dans S1, puis 468 / 512) ; dettes sociales et fiscales regroupées sur un compte de la classe 4.
- **2.6 b** : résultat de fusion porté au compte 120 par une écriture de clôture distincte ; S4 et S5 réunies.
- **2.7** : frais passés d'abord en 6226 puis portés sur la prime.
- **2.8** : capitaux propres présentés hors résultat de la période (4 954 000 €), si le choix est indiqué.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime de fusion mal calculée : sans déduire la soulte (1 330 000 €), sur l'actif net comptable (919 000 – 320 000 = 599 000 €), sur l'actif net identifié sans le fonds commercial (1 087 000 – 320 000 – 10 000 = 757 000 €), ou frais imputés pour leur montant brut (1 272 000 €).
- `JUR-R05` Difficulté à s'adapter au cas : valeur comptable retenue à la demande de Mme SAVINELLE, ou parce que les deux familles « s'entendent » ; frais d'augmentation de capital repris dans les apports (fonds commercial de 545 000 €) ; impôt différé calculé sur le terrain (+ 22 500 €) ou sur le fonds commercial ; engagements de retraite oubliés (fonds commercial de 512 000 € avec une provision pour impôts de 43 000 €) ; amortissements de SAVINELLE repris chez la distillerie.
- `JUR-F07` Annexes mal exploitées : plafond de la soulte calculé sur le nominal des actions SAVINELLE (10 % × 10 000 × 50 = 50 000 €) ; créance réciproque oubliée ; résultat du premier trimestre exclu de l'actif net ; fonds commercial de droit commun confondu avec celui du traité.
- `JUR-F06` Hypothèses non explicitées : compensation des impôts différés, fraction entière réintégrée en 2027, exclusion du terrain.
- `JUR-F04` Absence de contrôle d'équilibre des écritures S2 et S3.
- Erreurs propres à ce cas : fusion jugée à l'envers parce que SAVINELLE est plus ancienne ou parce que ses associés et M. BERTHALON seraient majoritaires ensemble ; réintégration des plus-values calculée sur la plus-value du terrain ou du fonds commercial ; régime de faveur présenté comme une exonération définitive ; provision pour impôts présentée comme une provision réglementée reconstituée sur la prime.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 236-1, L. 236-3 I | Fusion, soulte limitée à 10 % de la valeur nominale des actions attribuées, dissolution sans liquidation, transmission universelle, associés de l'absorbée devenus associés de l'absorbante (relus le 12/12/2026) | [V] | F01 § 1 et § 4 |
| C. civ. art. 1349 | Extinction de la créance réciproque par confusion | [V] | F01 § 8 |
| PCG art. 710-1, 710-2, 720-1, 740-1 | Champ du titre VII, définitions de la fusion et de l'apport partiel d'actif, inscription des apports, parité sur les valeurs d'échange | [V] p. 81-82 | F01 § 1 |
| PCG art. 741-1, 741-2, 742-1, 743-1 | Contrôle distinct, fusion à l'endroit, valeur réelle (relus le 12/12/2026 dans le recueil ANC 2026) | [V] p. 82-84 | F01 § 2 |
| PCG art. 744-1 | Valeurs réelles des éléments inscrits ou non au bilan (retraites, impôts différés), fonds commercial, reprise en résultat selon l'utilisation (relu le 12/12/2026) | [V] p. 85 | F01 § 3.1 et § 3.3 |
| Neutralisation des frais d'établissement, impôt différé net en provision pour impôts, aucun impôt différé sur un terrain conservé ni sur le fonds commercial | Méthode du corrigé du sujet zéro ; conventions écrites dans l'énoncé | [V] corrigé du sujet zéro ; convention | F01 § 3.3 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D | Frais de fusion imputés sur la prime, nets d'impôt | [V] p. 15-16 ; recueil p. 103 | F01 § 7 |
| CGI art. 210-0 A (I, 1° a, et III), 210 A-1, A-2 et A-3, 210 C-1 | Définition fiscale de la fusion et soulte, motif économique, exonération des plus-values, provisions, engagements de l'absorbante, réintégration sur quinze et cinq ans et règle des 90 % (210 A relu le 12/12/2026) | [V] | F02 § 1, § 2 et § 4 |
| CGI art. 210 A-3 d, al. 2, et art. 39, 1-2° | Fonds commercial non amorti fiscalement : valeur fiscale de l'absorbée pour la plus-value future (relus le 12/12/2026) | [V] | F02 § 4 |
| BOI-IS-FUS-10-10-10 § 1, BOI-IS-FUS-10-10-20 § 10 à 30, BOI-IS-FUS-10-20-30 § 210 et 330, BOI-IS-FUS-10-20-40-20 § 110 et 120 | Droit commun (cessation d'entreprise), dernier résultat de l'absorbée, rythme de la réintégration | [V] | F02 § 2 et § 4 |
| CGI art. 150-0 B | Échange des actions par un associé personne physique, imposition à concurrence de la soulte | [V] | F02 § 2 quater |
| Compte 778 chez SAVINELLE ; comptes 456 et 467 | Résultat de fusion en résultat exceptionnel, droits des associés, compte d'apport | Convention de rédaction écrite dans l'énoncé (le PCG ne donne pas d'écriture pour l'absorbée) | F01 § 9 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Désignation obligatoire du commissaire aux comptes de CIMALBE ; baisse des subventions | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Instances du commissaire aux comptes et de l'expert-comptable | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.3 Familiarité de l'associée signataire ; rotation ; sauvegardes | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative à la documentation ; feuille de travail de 2025 ; modification après le rapport | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile face à une fraude d'un salarié ; responsabilité professionnelle | `3.1.e` Mise en cause de la responsabilité | 2 |
| 3.6 Certification des comptes et attestation demandée par un financeur | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Informations auprès du prestataire de paie | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Paie : risque inhérent, risque lié au contrôle, assertions, risque de non-détection | `3.2.c` Approche par les risques | 2 |
| 3.9 Paie : procédures, procédure analytique par centre, congés payés, feuille de travail | `3.2.d` Démarche d'audit | 3 |
| 3.10 Anomalies, écritures, impossibilité de certifier, structure du rapport | `3.2.e` Portée des opinions | 2 |
| 3.11 Objectifs de la CSRD et rôle des ESRS ; publication volontaire | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Politiques, actions et cibles ; horizons temporels | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Acceptation d'une vérification volontaire ; objectifs ; forme de la conclusion | `3.4.a` Objectifs de la mission et nature de l'assurance | 2 |
| 3.14 Procédures sur le taux d'absentéisme et l'écart de rémunération ; recalculs | `3.4.b` Démarche | 3 |
| 3.15 Avis de conformité ; observation ; réserve ou non-conformité | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 La désignation du commissaire aux comptes de CIMALBE (1,5 pt)

**Deux situations imposent un commissaire aux comptes à CIMALBE (0,5 pt)**
- **Association subventionnée** : toute association qui a reçu **annuellement** des autorités administratives (ou des établissements publics à caractère industriel et commercial) des **subventions en numéraire** dont le montant global dépasse **153 000 €** établit des comptes annuels, assure leur publicité et celle du rapport du commissaire aux comptes, et nomme au moins un commissaire aux comptes [V L. 612-4 al. 1-2 ; D. 612-5].
- **Personne morale de droit privé non commerçante ayant une activité économique** : elle établit des comptes annuels et nomme au moins un commissaire aux comptes si elle dépasse **deux des trois critères** suivants : **50 salariés** liés par un **contrat de travail à durée indéterminée** (moyenne des effectifs à la fin de chaque trimestre), **3 100 000 €** de chiffre d'affaires hors taxes ou de **ressources** (cotisations, subventions et produits liés à l'activité courante), **1 550 000 €** de total du bilan [V L. 612-1 al. 1-2 ; R. 612-1 al. 1].
- Dans les deux cas, un **suppléant** n'est requis que si le titulaire est une personne physique ou une société unipersonnelle [V L. 821-40 I al. 3] : le cabinet SERRALPE, qui compte cinq associés, n'en a pas besoin.

**Application à l'historique (0,25 pt)**

| Exercice | Subventions publiques en numéraire | Permanents en CDI | Ressources | Total du bilan | L. 612-4 | L. 612-1 |
|---|---:|---:|---:|---:|---|---|
| 2021 | 96 000 | 27 | 2 450 000 | 1 380 000 | non | non (aucun critère) |
| 2022 | 247 000 | 60 | 5 900 000 | 4 200 000 | oui | oui (trois critères) |
| 2026 | 420 000 | 64 | 6 900 000 | 4 800 000 | oui | oui (trois critères) |
| 2027 (prévisions) | 140 000 | 64 | 6 800 000 | 4 700 000 | **non** | **oui** (trois critères) |

Depuis 2022, CIMALBE relève des **deux** textes. Les saisonniers, en contrats à durée déterminée, ne comptent pas dans le critère des salariés.

**Organe et durée (0,25 pt)** : l'**assemblée générale**, organe compétent selon les statuts, désigne le commissaire aux comptes [V L. 821-40 I al. 2], pour **six exercices** ; les fonctions expirent après l'assemblée qui statue sur les comptes du sixième exercice, ici ceux de **2027** (assemblée de 2028) [V L. 821-44 al. 1]. La limitation à trois exercices ne vise que les désignations faites par une société volontairement ou au titre du petit groupe [V L. 821-46] : elle n'est pas ouverte à CIMALBE.

**Réponse à Mme CHABRAND (0,5 pt)**
- **Le mandat en cours se poursuit** : aucun texte ne prévoit sa fin automatique ni une faculté de révocation par l'assemblée ; un relèvement avant terme suppose une **faute** ou un **empêchement** constaté par décision de justice [V L. 821-50 al. 1-2]. La baisse des subventions n'est ni l'une ni l'autre : le cabinet certifiera les comptes de **2027** [S, déduction des textes ; F09 § 22].
- **L'obligation ne disparaît pas** : en 2027, la condition des subventions ne sera plus remplie (140 000 € < 153 000 €), mais CIMALBE dépassera toujours les **trois** critères de la personne morale non commerçante (64 permanents, 6 800 000 € de ressources, 4 700 000 € de bilan). Elle ne serait libérée qu'après **deux exercices successifs** sans dépasser deux des trois critères ; il serait alors mis fin au mandat par l'organe qui statue sur les comptes [V R. 612-1 al. 2]. À l'expiration du mandat, l'assemblée de 2028 devra donc désigner un commissaire aux comptes (renouvellement ou autre cabinet).
- L'économie envisagée est illusoire : des délibérations prises sans commissaire aux comptes régulièrement désigné seraient **nulles** [V L. 821-5].

**Réponses tolérées**
- Une réponse fondée sur la seule association subventionnée, qui conclut à la poursuite du mandat jusqu'à son terme : 0,75 pt sur 1,5 (l'obligation tirée des critères de la personne morale non commerçante manque).

**Erreurs fréquentes**
- Appliquer à l'association les seuils des sociétés commerciales (5 000 000 €, 10 000 000 €, 50 salariés), ou compter les saisonniers dans l'effectif (`JUR-F07`).
- Admettre la fin du mandat dès que les subventions baissent, ou une révocation par l'assemblée (`JUR-A01`).
- Décrire la convocation ou les formalités de la désignation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 612-1, L. 612-4, R. 612-1, D. 612-5 | Deux obligations ; critères ; fin de l'obligation de L. 612-1 | [V] (relus le 12/12/2026) | F09 § 14, § 22, § 35 |
| C. com. L. 821-40, L. 821-44, L. 821-46, L. 821-50, L. 821-5 | Organe ; durée ; relèvement ; nullité | [V] ; sort du mandat : [S] | F09 § 3.4, § 3.5, § 22 |

### 3.2 Les instances (1,5 pt)

**Pour le commissaire aux comptes (0,75 pt)**
- **H2A** (Haute autorité de l'audit), autorité publique indépendante : elle **inscrit** les commissaires aux comptes et tient les listes, **adopte les normes** de déontologie et d'exercice professionnel, définit le cadre et les orientations des **contrôles** des cabinets (réalisés directement ou, hors entités d'intérêt public, par délégation à la CNCC), mène les **enquêtes** et prononce les **sanctions** [V L. 820-1 I et II ; L. 820-14]. C'est vers elle que les administrateurs se tourneraient pour signaler un manquement du cabinet : elle seule peut prononcer des sanctions professionnelles (avertissement, blâme, interdiction d'exercer, radiation, sanction pécuniaire) [V L. 821-70 I, L. 821-71].
- **CNCC**, établissement d'utilité publique auprès du garde des sceaux : elle **représente** la profession auprès des pouvoirs publics, concourt à son bon exercice, à sa surveillance et à la défense de l'honneur et de l'indépendance de ses membres ; **CRCC**, une par ressort de cour d'appel, à laquelle le cabinet est rattaché [V L. 821-12 ; R. 821-44]. Son président concilie les litiges relatifs aux honoraires [V R. 821-196].
- Aucune de ces instances ne peut mettre fin au mandat : seul le juge peut relever le commissaire aux comptes, pour faute ou empêchement [V L. 821-50].

**Pour l'expert-comptable qui établit la paie (0,5 pt)**
- L'**ordre des experts-comptables**, qui a à sa tête un **Conseil national**, assure la défense de l'honneur et de l'indépendance de la profession [V ord. n° 45-2138 art. 1, 33, 37]. Le **conseil régional de l'ordre** surveille l'exercice de la profession dans sa circonscription, tient le tableau et concilie les différends professionnels [V ord. art. 28, 31, 40] ; son président peut concilier ou arbitrer un différend sur les honoraires [V décret n° 2012-432 art. 159-160]. Les manquements de l'expert-comptable relèvent des sanctions disciplinaires de l'ordre [V ord. art. 49-50, synthèse].
- La relation avec le prestataire est **contractuelle** (lettre de mission) : sa responsabilité envers CIMALBE suit le droit commun [V ord. art. 12 ; décret art. 151].

**Deux circuits distincts (0,25 pt)** : la H2A n'a pas compétence sur la mission de paie d'un expert-comptable, ni l'ordre sur la mission de commissaire aux comptes [S, F09 § 28]. Le cabinet SERRALPE, inscrit aux deux titres, relève de la H2A et de sa CRCC pour sa mission auprès de CIMALBE.

**Réponses tolérées**
- La CRCC présentée comme interlocuteur de premier niveau pour une difficulté avec le cabinet, si la H2A est citée pour les sanctions : points complets.

**Erreurs fréquentes**
- Présenter la H2A comme compétente sur l'expert-comptable, ou l'ordre sur le commissaire aux comptes (`JUR-A01`).
- Décrire la composition ou le fonctionnement interne des instances (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 820-1, L. 820-14, L. 821-12, L. 821-50, L. 821-70, L. 821-71, R. 821-44, R. 821-196 | H2A ; CNCC ; CRCC ; sanctions ; conciliation | [V] | F09 § 3.2, § 7.2, § 28 |
| Ord. n° 45-2138 art. 1, 12, 28, 31, 33, 37, 40, 49-50 ; décret n° 2012-432 art. 151, 159-160 | Ordre, conseils régional et national ; discipline ; contrat | [V] (relus le 22/10/2026) ; discipline : synthèse | F09 § 2.2, § 2.3, § 7.2 |

### 3.3 La situation de Mme ROUSSIER (1,5 pt)

**Analyse (0,75 pt)**
- **Liens** : amitié ancienne avec le président (lycée, tutoiement, club de ski), attachement personnel au centre du Champsaur, canal direct avec le président qui contourne l'équipe, cinq exercices de signature. Ce n'est pas une **incompatibilité** : le lien personnel incompatible ne vise que les ascendants et descendants, les frères et sœurs et le conjoint ou partenaire [V code de déontologie art. 32 I-II], et Mme ROUSSIER ne détient aucun intérêt dans CIMALBE. C'est une **situation à risque** : l'indépendance garantit des conclusions exemptes de toute influence liée à des **liens personnels** et s'apprécie **en réalité et en apparence** [V code de déontologie art. 5 I-II].
- **Menace** : la doctrine la nomme **familiarité** (confiance excessive envers le dirigeant) [S]. Elle atteint l'**impartialité** et l'**esprit critique** [V code de déontologie art. 4, 6]. Ses effets sont déjà visibles : en 2026, les travaux sur la paie de 2025 ont été réduits sur la seule parole du président, et l'explication qu'il a donnée d'une hausse de 21 % des saisonniers du Dévoluy n'a pas été corroborée (question 3.4). Un tiers objectif, raisonnable et informé douterait de l'indépendance du cabinet [V A. 821-55 § 03, § 11].

**Rotation (0,25 pt)** : CIMALBE relève de L. 612-1 (question 3.1) ; le signataire ne peut donc certifier ses comptes **plus de six exercices consécutifs**, dans la limite de sept années, et ne peut revenir qu'après un délai de **trois ans** à compter de la clôture du sixième exercice certifié [V L. 821-34 I]. Mme ROUSSIER, signataire depuis 2022, atteindra cette limite avec les comptes de **2027** : la rotation est ici **imposée par la loi**, elle n'est pas une simple faculté.

**Mesures (0,5 pt)**
- Mesures de sauvegarde **immédiates** [V code de déontologie art. 5 III, art. 19 I 3°] : **revue** des travaux de 2026 sur la paie et de l'opinion par un autre associé, étranger à la mission ; échanges avec le président conduits par la cheffe de mission et **formalisés** au dossier [V NEP documentation § 05].
- **Changement de signataire anticipé** : la familiarité ayant déjà affecté le jugement, il est proportionné de confier dès les comptes de 2026, ou au plus tard de 2027, la signature à un autre associé inscrit sur la liste [S, sauvegarde] ; il ne s'agit pas d'une démission du cabinet.
- **Documentation** de l'analyse et des mesures [V code de déontologie art. 19 I 4° ; A. 821-55 § 41-43]. Si les sauvegardes étaient insuffisantes, le cabinet mettrait fin à la mission ; en cas de doute sérieux, il saisirait la H2A pour avis [V code de déontologie art. 5 III, art. 19 II].

**Réponses tolérées**
- La menace qualifiée de « lien personnel » ou de « confiance excessive » sans le mot « familiarité », si l'atteinte à l'esprit critique est démontrée : points complets.
- Une rotation présentée comme volontaire, si l'analyse de la menace et les sauvegardes sont exactes : 0,25 pt de moins (la règle légale est méconnue).

**Erreurs fréquentes**
- Conclure à une incompatibilité absolue et à la démission du cabinet, ou réciter une liste de principes sans l'appliquer (`JUR-A06`).
- Appliquer les règles d'indépendance de l'expert-comptable (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 4, 5, 6, 19, 32 ; A. 821-55 § 03, § 11, § 41-43 | Impartialité ; indépendance ; esprit critique ; sauvegardes ; liens personnels incompatibles | [V] (relus le 12/12/2026) ; « familiarité » : [S] | F10 § 2.1, § 12, § 28 |
| C. com. L. 821-34 I | Rotation du signataire des personnes de L. 612-1 | [V] (relu le 12/12/2026) | F10 § 6, § 28 ; F09 § 35 |

### 3.4 La norme relative à la documentation de l'audit (1,5 pt)

**Norme (0,25 pt)** : la NEP relative à la **documentation de l'audit des comptes** (annexe 3.2). Le commissaire aux comptes constitue un **dossier** qui étaye l'opinion et établit que l'audit a été conduit conformément aux textes et aux normes (§ 01-02) ; le dossier de travail est une obligation légale [V D. 821-186 III].

**Appréciation de la feuille « Paie 2025 » (0,75 pt)**
- Elle ne permet pas à un auditeur expérimenté de comprendre les travaux (§ 04) : aucun lien avec le **plan de mission** et le **programme**, aucune **nature**, aucun **calendrier**, aucune **étendue** des procédures (une seule variation globale, alors que la paie est le premier poste de charges), aucun **élément testé** identifié, aucun **résultat**, aucune pièce.
- La **problématique** relevée (saisonniers du Dévoluy : + 21 % pour + 1 % de journées-enfants) est une **incohérence** sur un élément significatif : la norme impose de documenter la manière dont elle a été traitée (§ 05 al. 2). « Vu avec le président » ne dit ni qui, ni quand, ni quelles pièces ont corroboré l'explication ; l'**échange** n'est pas formalisé (§ 05 al. 1) et la **conclusion** « RAS » n'est pas étayée (§ 04, dernier tiret). « Congés payés : vu » ne documente rien.
- Ni **auteur**, ni **date**, ni **revue** (§ 08).
- Conséquences : le dossier n'établit pas que l'audit de 2025 a été conforme aux normes ; le cabinet ne peut s'appuyer sur ces travaux pour 2026 et se trouve démuni s'il est mis en cause (question 3.5).

**Proposition de l'assistant (0,5 pt)**
- Le rapport a été signé le **14/04/2026** : au-delà de cette date, **aucune modification de fond** n'est possible ; seules des modifications de **forme** ou de classement étaient permises jusqu'au **13/06/2026** (soixante jours) (§ 09). Ajouter des contrôles est une modification de fond, interdite, et le dossier est conservé dans son intégralité [V NEP documentation § 11].
- **Antidater** les travaux à mars 2026 ferait du dossier un document **inexact** : manquement à l'**intégrité** [V code de déontologie art. 3], qui aggraverait la situation du cabinet au lieu de la protéger [S].
- Bonne démarche : les dix contrats examinés le 09/02/2027 sont des travaux de **2027**, documentés avec leur auteur et leur date réelle dans le dossier de l'exercice **2026** (§ 08), où ils servent à l'analyse de la fraude et des comparatifs ; le dossier de 2025 reste en l'état.

**Réponses tolérées**
- L'interdiction rattachée au délai de clôture du dossier de soixante jours, sans distinguer fond et forme, si la proposition est refusée : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Accepter de compléter le dossier de 2025 « puisque les travaux sont réels » (`JUR-A01`).
- Citer un numéro de norme au lieu d'appliquer l'extrait (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP documentation (A. 821-66) § 01-11 ; C. com. D. 821-186 III | Contenu, échanges, incohérences, identité et date, calendrier, conservation | [V] (texte relu le 12/12/2026) ; application : [S] | F11 § 7, § 24.3, § 40 |
| Code de déontologie art. 3 | Intégrité | [V] | F10 § 2.1 |

### 3.5 La mise en cause de la responsabilité du cabinet (2 pts)

**Conditions de la responsabilité civile (0,5 pt)** : les commissaires aux comptes sont responsables, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de leur profession [V L. 821-37 al. 1]. Il faut une **faute**, un **préjudice** et un **lien de causalité** [S]. L'obligation est **de moyens** : l'audit procède par **sondages** et donne une **assurance raisonnable**, élevée mais non absolue [V NEP principes § 08-09] ; une fraude, dissimulée par nature, est plus difficile à déceler qu'une erreur [V NEP fraudes § 04-06]. Ne pas l'avoir découverte n'est pas en soi une faute : la question est de savoir si les diligences requises par les normes ont été accomplies [S].

**Règle relative aux dirigeants (0,25 pt)** : les commissaires aux comptes ne sont **pas civilement responsables des infractions commises par les dirigeants et mandataires sociaux**, sauf si, en ayant eu connaissance, ils ne les ont pas signalées dans leur rapport à l'assemblée générale ou à l'organe compétent [V L. 821-37 al. 3]. Ici, l'auteur est le **responsable d'un centre, salarié** : la règle ne joue pas, et le cabinet répond de ses seules fautes ; elle ne protégerait le cabinet que si un dirigeant avait commis les faits à son insu.

**Application (1 pt)**
- **Faute** : probable. Les procédures de l'entité présentaient des faiblesses connues dès la prise de connaissance (contrats signés par le seul responsable, éléments variables par courriel, virements validés sur un total) ; une incohérence nette (+ 21 % de saisonniers pour + 1 % d'activité) a été écartée sur la parole du président, sans rapprochement avec les plannings, sans examen de dossiers et sans documentation [V NEP fraudes § 16, § 21 ; NEP documentation § 05]. Un rapprochement de la paie et des plannings, celui qu'a fait le trésorier, aurait vraisemblablement révélé la fraude [S].
- **Préjudice et lien de causalité** : les 43 290 € de 2025 ont été versés en juillet et août **2025**, avant l'audit et le rapport du 14/04/2026 : ils ne résultent pas d'une faute du cabinet. Les 54 340 € de 2026 ont été versés en juillet et août **2026**, **après** le rapport : une détection lors de l'audit de 2025 les aurait évités, le lien de causalité est plausible [S].
- **Partage** : la faute de CIMALBE (procédures défaillantes, trésorier validant un total, président dissuadant les contrôles) et celle de l'auteur, tenu à restitution, réduiraient la part du cabinet [S]. La demande de 97 630 € est **excessive** ; une condamnation partielle, assise sur les sommes de 2026, est possible. Le cabinet déclare le sinistre à son assureur, en tire les conséquences pour son opinion et informe les organes de l'association [V L. 821-63].

**Responsabilité professionnelle (0,25 pt)** : indépendamment de tout préjudice, l'insuffisance des diligences et de la documentation exposerait le cabinet et Mme ROUSSIER à des **sanctions professionnelles prononcées par la H2A** (avertissement, blâme, interdiction d'exercer, radiation, sanction pécuniaire) [V L. 821-70 I, L. 821-71].

**Réponses tolérées**
- Une conclusion à l'absence de faute, si le candidat démontre que l'assurance raisonnable ne couvre pas une fraude dissimulée et discute l'incohérence de 2025 : 0,5 pt sur 1 pour l'application.

**Erreurs fréquentes**
- Appliquer la règle relative aux dirigeants à un salarié, ou affirmer que le commissaire aux comptes garantit l'absence de fraude (`JUR-A01`).
- Retenir la totalité des sommes de 2025 et 2026 sans examiner le lien de causalité (`JUR-A05`).
- Qualifier pénalement les faits du responsable du centre ou développer la procédure de mise en cause (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37 al. 1 et 3, L. 821-63, L. 821-70, L. 821-71 | Responsabilité civile ; infractions des dirigeants ; communication ; sanctions | [V] (L. 821-37 relu le 12/12/2026) ; conditions et application : [S] | F09 § 7 ; F10 § 18 |
| NEP principes § 08-09 ; NEP fraudes § 04-06, § 16, § 21 ; NEP documentation § 05 | Assurance raisonnable ; dissimulation ; facteurs de risque ; incohérence | [V] | F11 § 1.1, § 20.1, § 40 |

### 3.6 Certification et attestation (1,5 pt)

**Certification des comptes (0,5 pt)** : **mission légale** du commissaire aux comptes [V L. 821-2 III] : il certifie que les comptes annuels **pris dans leur ensemble** sont réguliers et sincères et donnent une image fidèle [V L. 821-53 al. 1], avec une **assurance raisonnable** [V NEP principes § 08], au regard d'un **seuil de signification** global (60 000 €). Le rapport est destiné à l'assemblée générale et publié avec les comptes [V L. 612-4]. Il ne se prononce ni sur chaque dépense, ni sur l'emploi d'une subvention au regard d'une convention : il **ne peut pas tenir lieu** de l'attestation.

**Attestation demandée (0,5 pt)** : **prestation** (« fourniture de services et d'attestations qui ne relèvent pas d'une mission ») [V L. 821-2 IV, L. 821-3], fondée sur une **lettre de mission** préalable qui en fixe l'objet, les travaux, la forme de la conclusion et les honoraires [V R. 821-195]. **Objet** : une **information particulière**, l'état des dépenses d'animation des séjours de vacances de 2026 établi par CIMALBE, rapproché de la comptabilité et des critères de la convention ; **niveau d'assurance** et forme de la conclusion convenus (souvent limités) [S]. **Destinataire** : CIMALBE, qui la transmet à la caisse ; aucune levée du secret ne vise un financeur [V L. 821-35]. Avant d'accepter, le cabinet vérifie son indépendance [V A. 821-55 § 15] : CIMALBE établit elle-même l'état, il n'y a pas d'autorévision.

**Typologie et conséquence (0,5 pt)** : la certification est un **audit légal externe** des comptes ; l'attestation est une **prestation** contractuelle sur une information, distincte d'un audit contractuel des comptes [V L. 821-2 III-IV ; A. 821-55 § 08 ; S, typologie]. Ici, les dépenses d'animation des vacances comprennent les rémunérations des saisonniers fictifs du Dévoluy (été 2026) et ne peuvent être justifiées pour ce centre tant que les dossiers manquent : le cabinet ne pourra attester l'état qu'après exclusion des sommes fictives identifiées, avec une conclusion qui fait état de la limitation, voire refuser de conclure ; un reversement n'est à craindre que si les dépenses justifiées, une fois les sommes fictives exclues, restent inférieures à la subvention, ce qui paraît peu probable (les rémunérations attendues des saisonniers de l'été dépassent à elles seules 270 000 €) [S].

**Réponses tolérées**
- L'attestation qualifiée d'« audit contractuel » d'une information : 0,25 pt de moins si la distinction avec la certification (objet, assurance, destinataire) est exacte.

**Erreurs fréquentes**
- Considérer que la certification des comptes couvre l'emploi de la subvention (`JUR-A01`).
- Transmettre directement l'attestation à la caisse sans l'accord de CIMALBE (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 III-IV, L. 821-3, L. 821-53, L. 821-35, L. 612-4, R. 821-195 ; NEP principes § 08 ; A. 821-55 § 08, § 15 | Mission et prestation ; certification ; secret ; lettre de mission ; indépendance | [V] (relus le 12/12/2026) ; niveau d'assurance de l'attestation et conséquence : [S] | F11 § 1.2 ; F10 § 5, § 12 ; F09 § 14 |

### 3.7 Le prestataire de paie (1,5 pt)

**Droit et limites (0,75 pt)**
- À toute époque, le commissaire aux comptes se fait communiquer **sur place** toutes les pièces utiles **détenues par l'entité** [V L. 821-60 al. 1].
- Il peut **recueillir toutes informations utiles** auprès des **tiers qui ont accompli des opérations pour le compte** de l'entité ; ce droit ne s'étend pas à la communication des **pièces, contrats et documents** détenus par ces tiers, sauf **décision de justice** [V L. 821-61 al. 2].
- Le **secret professionnel** ne peut lui être opposé, sauf par les auxiliaires de justice [V L. 821-61 al. 3].

**Appréciation (0,25 pt)** : le prestataire, qui établit la paie et les déclarations et émet les virements sur le compte de CIMALBE, est un tiers qui a accompli des opérations **pour le compte** de l'association. Il a raison sur un point : le cabinet ne peut **exiger** de lui ses fichiers sans décision de justice. Il a tort sur les autres : il **doit répondre** aux demandes d'information du commissaire aux comptes, et son **secret professionnel** d'expert-comptable ne lui est pas opposable, un expert-comptable n'étant pas un auxiliaire de justice [V L. 821-61 ; S, qualification]. Le différend d'honoraires ne concerne que CIMALBE.

**Démarche et conséquence (0,5 pt)**
- **Passer par CIMALBE** : bulletins, fichier des virements et déclarations nominatives sont établis pour le compte de l'employeur ; CIMALBE doit en obtenir la remise de son prestataire, d'autant qu'elle a résilié la lettre de mission, et les mettre à disposition du cabinet [V L. 821-60 ; S].
- **Procédures alternatives** : demande du détail des virements à la banque (pas avant l'automne 2027), registres et dossiers des centres du Champsaur et du Queyras, plannings ; recours au juge possible, sans en développer la procédure.
- **Refus persistant** à la date du rapport : **limitation** de l'étendue des travaux, à apprécier dans l'opinion (question 3.10) [V NEP rapport § 11, § 14] ; communication au conseil d'administration [V L. 821-63].

**Réponses tolérées**
- Le prestataire qualifié de tiers sans discuter son secret professionnel, si la limite relative aux documents est exacte : 0,25 pt de moins.

**Erreurs fréquentes**
- Affirmer que le cabinet peut exiger les fichiers du prestataire, ou qu'il doit se contenter des totaux remis (`JUR-A01`).
- Confondre le droit d'information auprès des tiers avec la confirmation directe (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-61, L. 821-63 | Communication sur place ; tiers ; décision de justice ; secret ; communication aux organes | [V] (relus le 12/12/2026) | F09 § 5 ; F11 § 2, § 23.2, § 40 |
| NEP rapport § 11, § 14 | Limitation | [V] | F11 § 8.1 |

### 3.8 Les risques du cycle paie et personnel (2 pts)

**Risques et assertions (1,5 pt ; 0,25 pt par risque correctement relié à ses assertions et à sa composante, dans la limite de 1,5 pt)**

| Risque | Risque inhérent (facteurs) | Risque lié au contrôle (procédures de l'entité) | Assertions |
|---|---|---|---|
| Saisonniers fictifs ou heures non travaillées payés | Fraude avérée au Dévoluy en 2025 et 2026 ; 152 contrats courts ; recrutement décentralisé | Contrats signés par le seul responsable ; pièces au centre ; éléments variables par courriel ; virements validés sur un total ; plannings non rapprochés de la paie | Réalité ; mesure |
| Paiements vers des coordonnées bancaires détournées | Nouveaux salariés chaque saison | Coordonnées transmises par courriel, non visibles du trésorier | Réalité |
| Dette de congés payés incomplète | Reports de congés d'une période sur l'autre ; estimation | Calcul du prestataire non revu par le siège | Exhaustivité ; évaluation |
| Charges sociales incomplètes ou mal calculées | Taux différents selon les populations | Déclarations établies par le prestataire sans rapprochement | Exhaustivité ; mesure |
| Heures de fin d'année rattachées à 2027 | Séjours de fin d'année payés en janvier | Dépendance au prestataire | Séparation des exercices ; exhaustivité des dettes |
| Perte de la fraude mal présentée ; information omise | Événement inhabituel | — | Classification ; présentation et intelligibilité |
| Données du prestataire inaccessibles | Résiliation et différend | Externalisation sans droit d'accès organisé | Toutes (risque au niveau des comptes) |

Le risque inhérent est **élevé** (fraude avérée) et les procédures de l'entité sont faibles : le risque d'anomalies significatives est élevé, au niveau des assertions et au niveau des comptes pris dans leur ensemble [V NEP risques § 02, § 37-40]. Sans test des contrôles, son évaluation au niveau des assertions correspond à celle du risque inhérent [V NEP risques § 41].

**Risque de non-détection (0,5 pt)** : il doit être **réduit** [V NEP principes § 10-13] : procédures de substance étendues à **tous les centres**, tests de détail plutôt que procédures analytiques seules, échantillons plus larges, élément d'**imprévisibilité**, équipe expérimentée et supervision renforcée (question 3.3), extension aux comparatifs de 2025, déclarations écrites sur les fraudes [V NEP fraudes § 20-21, § 27].

**Réponses tolérées**
- D'autres risques tirés des annexes, correctement reliés à leurs assertions.

**Erreurs fréquentes**
- Confondre réalité (flux) et existence (soldes), ou citer des assertions sans les relier aux faits (`JUR-A01`).
- Décrire l'organisation des procédures de l'entité au lieu d'en tirer le risque lié au contrôle (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 37-41 ; NEP caractère probant § 9 ; NEP fraudes § 16, § 20-21, § 27 | Composantes du risque ; assertions ; réponses au risque de fraude | [V] ; application : [S] | F11 § 4.1, § 4.3, § 20.1 |

### 3.9 Procédures, procédure analytique et congés payés (3 pts)

**a. Procédures (1,25 pt ; 0,25 pt par procédure reliée à son assertion, dans la limite de 1,25 pt)**
- **Rapprochement** de la liste des salariés payés (journal de paie) avec le registre du personnel, les contrats et les **plannings** du siège, par centre et par mois — *réalité, exhaustivité*.
- **Inspection** des contrats, des pièces d'identité et des relevés d'heures d'un échantillon de saisonniers de **chaque centre**, et confirmation de leur présence auprès d'autres salariés du centre — *réalité, mesure*.
- **Contrôle des coordonnées bancaires** : recherche de comptes communs à plusieurs salariés ou au nom d'un salarié de l'association — *réalité*.
- **Recalcul** d'un échantillon de bulletins (salaire, heures, revalorisation de 2 % des permanents) — *mesure*.
- **Procédure analytique** des rémunérations des saisonniers par centre (b) — *réalité, exhaustivité*.
- **Recalcul** de la dette de congés payés (c) — *exhaustivité, évaluation*.
- **Rapprochement** des cotisations comptabilisées avec les déclarations et les règlements ; contrôle des taux — *exhaustivité, mesure*.
- **Examen** des paies et règlements de janvier 2027 (heures de fin d'année) — *séparation des exercices*.
- **Demandes d'information** au prestataire (question 3.7) ; **déclarations écrites** du conseil d'administration sur les fraudes ; **contrôle de l'annexe** (description de la fraude) — *corroboration, présentation*.

**b. Procédure analytique des rémunérations des saisonniers de 2026 (0,75 pt)** : attente = ETP des plannings × mois de la saison × 1 900 € [V NEP procédures analytiques § 05].

| Centre | ETP-mois des plannings | Attente | Comptabilisé | Écart | Écart / attente | Écart acceptable (3 %) | Conclusion |
|---|---:|---:|---:|---:|---:|---:|---|
| Champsaur | 114 | 216 600 | 219 400 | + 2 800 | + 1,3 % | 6 498 | acceptable (0,4 fois) |
| Queyras | 118 | 224 200 | 221 900 | – 2 300 | – 1,0 % | 6 726 | acceptable (0,3 fois) |
| Dévoluy | 90 | 171 000 | 243 200 | **+ 72 200** | **+ 42,2 %** | 5 130 | **à expliquer (14,1 fois)** |

Détail de l'attente du Dévoluy : hiver 14 × 1 900 = 26 600 ; classes du printemps 4 × 4 × 1 900 = 30 400 ; printemps 26 600 ; été 20 × 2 × 1 900 = 76 000 ; classes de l'automne 3 × 2 × 1 900 = 11 400 ; total 171 000.

Conclusions : l'écart du Dévoluy équivaut à **38 ETP-mois**, soit **19 saisonniers d'été** pendant deux mois (72 200 / 3 800). Les onze saisonniers fictifs identifiés n'en expliquent que **41 800 €** (22 ETP-mois) ; il reste **30 400 €** (16 ETP-mois, 5,9 fois l'écart acceptable) **non expliqués**, ce qui laisse craindre d'autres versements fictifs (autres mois non examinés). La procédure localise l'anomalie mais ne permet ni de corroborer les rémunérations du Dévoluy ni de mesurer la fraude : il faut des tests de détail, impossibles faute de dossiers et de fichiers [V NEP procédures analytiques § 09 ; NEP fraudes § 21]. Pour les deux autres centres, elle ne suffit pas seule, les mêmes procédures défaillantes s'y appliquant [S].

**c. Dette de congés payés au 31/12/2026 (0,75 pt)** [V PCG art. 1214-42]

| Élément | Calcul | Montant |
|---|---|---:|
| Jours acquis et non pris | 1 120 + 280 | 1 400 jours |
| Dette de congés payés (4282) | 1 400 × 115 | 161 000 |
| Charges sociales sur congés (4382) | 161 000 × 40 % | 64 400 |
| **Total attendu** | | **225 400** |
| Comptabilisé | 128 800 + 51 520 | 180 320 |
| **Insuffisance** | 32 200 + 12 880 | **45 080** |

Les 280 jours reportés de la période précédente ont été omis : anomalie d'**exhaustivité**.

**d. Feuille de travail de la procédure analytique (0,25 pt)** : objectif et assertions visées ; source et fiabilité des données (plannings du siège, journal de paie) ; calcul de l'attente par centre et par saison ; écart acceptable et sa justification ; écarts constatés ; investigations menées, échanges avec la direction et traitement de l'incohérence ; conclusion ; références des pièces ; auteur, date, réviseur [V NEP documentation § 04, § 05, § 08], tout ce qui manquait à la feuille de 2025 (question 3.4).

**Réponses tolérées**
- Une attente globale des trois centres (611 800 € pour 684 500 € comptabilisés, écart de 72 700 €), si le candidat localise ensuite l'écart au Dévoluy : 0,5 pt sur 0,75.
- Les charges sociales sur congés calculées à un autre taux justifié par l'annexe : sans objet, le taux de 40 % est donné.

**Erreurs fréquentes**
- Oublier les jours reportés, ou appliquer 30 % aux congés des permanents (`JUR-F07`).
- Conclure qu'un écart acceptable dans un centre prouve l'absence de fraude (`JUR-A06`).
- Proposer des procédures générales sans lien avec les annexes (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 05, § 09 ; NEP fraudes § 21 ; NEP documentation § 04, § 05, § 08 | Attente et écart acceptable ; écarts à élucider ; feuille de travail | [V] ; application : [S] | F11 § 7, § 18.1, § 20.1 |
| PCG art. 1214-42 (p. 167) ; liste des comptes | Congés à payer : 4282, 4382, 6412 | [V] | F11 § 18.2 |

### 3.10 Anomalies, écritures et opinion (2 pts)

**Anomalies (0,5 pt)**
- **Anomalie 1 — congés payés** : **45 080 €** de charges omises, **0,75 fois** le seuil de signification ; elle fait passer le résultat de + 38 000 € à **– 7 080 €** (déficit).
- **Anomalie 2 — saisonniers fictifs de 2026** : **54 340 €** (0,91 fois le seuil) présentés en charges de personnel ; erreur de **classification**, sans effet sur le résultat, mais significative par sa **nature** (fraude) [V NEP seuil § 9]. Ensemble, les anomalies dépassent le seuil [V NEP anomalies § 14]. Le conseil d'administration les corrige toutes deux.

**Écritures de correction au 31/12/2026 (0,25 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 678 | Autres charges exceptionnelles | 54 340 | |
| | 6411 | Salaires, appointements | | 41 800 |
| | 6451 | Cotisations à l'Urssaf | | 12 540 |

Libellé : sommes versées aux saisonniers fictifs de 2026 sorties des charges de personnel (écriture X1, équilibrée à 54 340 €).

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 6412 | Congés payés | 32 200 | |
| | 645 | Cotisations de sécurité sociale et de prévoyance | 12 880 | |
| | 4282 | Dettes provisionnées pour congés à payer | | 32 200 |
| | 4382 | Charges sociales sur congés à payer | | 12 880 |

Libellé : complément de dette de congés payés pour les 280 jours reportés (écriture X2, équilibrée à 45 080 €).

**Opinion (0,75 pt)**
- Les anomalies relevées étant corrigées, la question porte sur les **limitations** : le prestataire n'a remis ni le **fichier des virements avec les coordonnées bancaires** des bénéficiaires, ni les bulletins et les déclarations nominatives des saisonniers, **pour les trois centres**, et la banque ne restituera pas le détail des virements groupés avant l'automne 2027 ; les dossiers des saisonniers du Dévoluy ont disparu ; 30 400 € de rémunérations du Dévoluy restent inexpliqués et les autres mois et centres n'ont pas été examinés. Les bulletins des permanents, détenus au siège, et les contrats conservés aux centres du Champsaur et du Queyras établissent ce qui était dû, mais **pas à qui chaque salaire net a été versé** : le mode opératoire de la fraude (coordonnées bancaires transmises par courriel, invisibles du trésorier) a pu jouer dans tous les centres et pour tous les salariés.
- Effets possibles **significatifs** : le résiduel déjà constaté au Dévoluy (30 400 € bruts, 39 520 € avec les cotisations de 30 %, soit 0,66 fois le seuil) n'est qu'un **minimum**, auquel s'ajoutent des montants impossibles à mesurer sur les 3 620 000 € de charges de personnel (60 fois le seuil) ; la nature frauduleuse des faits compte aussi dans l'appréciation [V NEP seuil § 9].
- Effets possibles **diffus** : ils touchent plusieurs postes (charges de personnel et cotisations de tous les centres, perte présentée en charges exceptionnelles, dont le montant reste incertain, comparatifs de 2025), ne peuvent être cantonnés à un centre ni chiffrés, et peuvent aggraver un résultat déjà déficitaire. Une réserve ne suffirait pas à éclairer l'utilisateur.
- Conclusion : **impossibilité de certifier**, motivée par les limitations [V NEP rapport § 14]. Ni refus (aucune anomalie non corrigée), ni réserve pour désaccord. Les motifs sont communiqués au préalable au conseil d'administration [V NEP rapport § 06 ; L. 821-63].

**Autre opinion possible (0,25 pt)** : si le prestataire avait remis les fichiers des trois centres, seule la perte des dossiers du Dévoluy aurait limité les travaux ; bulletins, coordonnées bancaires et plannings auraient permis de mesurer la fraude de ce centre : limitation **circonscrite**, d'où une **certification avec réserve pour limitation**, voire sans réserve si les procédures alternatives suffisaient [V NEP rapport § 11 ; S].

**Structure du rapport (0,25 pt)** : titre et destinataire (assemblée générale) ; **impossibilité de certifier** (à la place de l'opinion) ; **fondement de l'impossibilité** : référentiel d'audit, indépendance, motifs détaillés des limitations ; justification des appréciations et vérifications du rapport de gestion, dans la mesure compatible avec l'impossibilité ; responsabilités du conseil d'administration et du commissaire aux comptes ; date ; signature de l'associé signataire [V NEP rapport § 18 ; R. 821-180 ; adaptation à l'impossibilité : S].

**Réponses tolérées**
- Une certification avec réserve pour limitation, circonscrite au Dévoluy (résiduel de 0,66 fois le seuil, écarts acceptables des deux autres centres, bulletins des permanents détenus au siège), si le candidat démontre que les effets ne sont pas diffus et adapte la structure du rapport : 0,5 pt sur 0,75.
- La perte présentée dans un autre compte de charges si le candidat le justifie : points complets (la convention de l'énoncé retient le compte 678).

**Erreurs fréquentes**
- Certifier sans réserve au motif que les anomalies sont corrigées, en oubliant les limitations (`JUR-A02`).
- Retenir un refus de certifier, qui suppose un désaccord, ou une observation (`JUR-A02`).
- Écriture sans libellé ou déséquilibrée (`JUR-F03`, `JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP seuil § 9 ; NEP anomalies § 14 ; NEP rapport § 06, § 11, § 14, § 18 ; R. 821-180 ; L. 821-63 | Nature ; cumul ; limitation ; impossibilité ; structure ; communication | [V] ; qualification : [S] | F11 § 4.2, § 8, § 14.1 |
| PCG art. 513-5 (p. 42-43), 1214-42 ; liste des comptes | Charges exceptionnelles ; congés à payer ; comptes 678, 6411, 6451, 6412, 645, 4282, 4382 | [V] ; classement de la perte : convention de l'énoncé | F11 § 18.2, § 20.2 |

---

### Partie B – Durabilité (12 points)

### 3.11 La CSRD et les ESRS (2,5 pts)

**Objectifs de la directive (1 pt)** : la directive (UE) 2022/2464 (CSRD) a modifié la directive comptable 2013/34 et la directive 2006/43 relative au contrôle légal [V F12, en-tête]. Elle vise à :
- donner aux utilisateurs des informations qui permettent de comprendre les **impacts** de l'entreprise sur les enjeux environnementaux, sociaux et de gouvernance et la manière dont ces enjeux influent sur ses affaires, ses résultats et sa situation [V L. 232-6-3 I] : c'est la **double matérialité** [V ESRS 1 (2026) § 2] ; ces utilisateurs sont les investisseurs et prêteurs, mais aussi les partenaires commerciaux et sociaux et la société civile [V ESRS 1 (2026) § 4] ;
- rendre ces informations **compréhensibles, pertinentes, vérifiables, comparables et fiables** [V dir. 2013/34 art. 29 ter § 2] ;
- les placer **au même rang que l'information financière** : publication dans une **section distincte du rapport de gestion**, sous la responsabilité des organes qui arrêtent les comptes, en lien avec les états financiers [V L. 232-6-3 ; ESRS 1 (2026) § 104, § 112-116 ; S pour la formule] ;
- les faire **vérifier** par un professionnel indépendant (commissaire aux comptes inscrit sur la liste de la durabilité ou organisme tiers indépendant), avec une **assurance limitée** [V L. 232-6-3 III ; dir. 2013/34 art. 34].

**Rôle des ESRS (0,75 pt)** : normes communes adoptées par la Commission par actes délégués, après avis technique de l'EFRAG [V F12 § 1] ; elles fixent les informations à publier : normes **transversales** (ESRS 1, exigences générales ; ESRS 2, informations générales) et normes **thématiques** (environnement, social, gouvernance), appliquées aux seuls thèmes matériels [V ESRS 1 (2026) § 7-10, § 29]. Elles assurent la comparabilité et servent de **référentiel** à la vérification : l'avis porte sur la conformité aux ESRS [V L. 821-54 II].

**Ce que CIMALBE peut en retenir (0,75 pt)**
- Elle n'est pas tenue de publier (hypothèse) : son état est **volontaire** ; il vaut ce que valent son référentiel et sa vérification [S].
- Elle peut reprendre la logique du dispositif : analyse de **double matérialité**, informations sur les thèmes matériels (politiques, actions, indicateurs, cibles), méthodes publiées, **section distincte** du rapport de gestion, cohérence avec les comptes (effectifs, charges de personnel) [V ESRS 1 (2026) § 25-29, § 112].
- Elle doit dire clairement quel référentiel elle applique et dans quelle mesure : un état ne peut se présenter comme conforme aux ESRS que s'il en respecte les exigences applicables ; la déclaration de conformité figure dans la base de préparation [V ESRS 2 (2026) BP-1 ; S].
- La vérification par le cabinet apporte une assurance **limitée** aux financeurs, non une garantie [V L. 821-55, par analogie].

**Réponses tolérées**
- Les objectifs présentés sans référence au Code de commerce, si les quatre idées (double matérialité, qualité, rang de l'information financière, vérification) sont exactes : points complets.

**Erreurs fréquentes**
- Discuter les seuils ou le calendrier de la directive (`JUR-A05`).
- Présenter l'état volontaire comme équivalent à une publication légale certifiée (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Dir. 2013/34 art. 29 ter § 2, art. 34 ; C. com. L. 232-6-3 I et III, L. 821-54 II, L. 821-55 | Qualités ; localisation ; certification ; assurance limitée | [V] ; objectifs de synthèse : [S] | F12 § 1, § 2, § 5 ; F13 § 1, § 2 |
| ESRS 1 (2026) § 2, § 4, § 7-10, § 25-29, § 104, § 112-116 ; ESRS 2 (2026) BP-1 | Double matérialité ; utilisateurs ; architecture ; connectivité ; déclaration | [V] | F12 § 2, § 3, § 8, § 9, § 14 |

### 3.12 Politiques, actions, cibles et horizons temporels (2,5 pts)

**Exigences des ESRS (1 pt)** : pour chaque thème matériel, l'entreprise applique les **exigences générales de publication** d'ESRS 2 (appelées « exigences minimales » dans la version de 2023) [V ESRS 1 (2026) § 29 ; F12 § 3.1] :
- **politiques** : éléments clés et objectifs généraux, impacts, risques ou opportunités couverts, **champ d'application** (activités, chaîne de valeur, zones, groupes de parties prenantes), références éventuelles à des normes de tiers et, pour les thèmes sociaux, prise en compte de l'intérêt des parties prenantes affectées [V ESRS 2 (2026) § 41-42] ;
- **actions** : actions clés de l'exercice et prévues, avec leur **calendrier**, leur champ et leurs **résultats attendus** ; ressources financières significatives allouées [V § 44-46] ;
- **cibles** : mesurables, **assorties d'échéances**, axées sur les résultats : lien avec la politique et les actions, valeur cible et unité, champ, **valeur et année de référence**, échéance et jalons, méthodes [V § 50-51] ; sans cible, l'entreprise indique comment elle s'assure de l'efficacité de ses politiques et actions [V § 52] ;
- les informations évitent les formules **stéréotypées** [V § 40] ; un indicateur est publié avec sa méthode [V § 49].

**Horizons temporels (0,5 pt)** : à compter de la fin de la période de reporting, **court terme** = période des états financiers (2027) ; **moyen terme** = jusqu'à **cinq ans** (jusqu'à fin 2031) ; **long terme** = au-delà [V ESRS 1 (2026) § 79] ; d'autres horizons sont admis s'ils sont plus pertinents et expliqués [V § 80-82]. Le calendrier des actions et l'échéance des cibles s'inscrivent dans ces horizons [V ESRS 2 (2026) AR 38 ; § 51 e)].

**Appréciation de la politique de CIMALBE et compléments (1 pt)**
- **Politique** : objectifs généraux, mais ni impacts décrits (conditions de travail et santé des saisonniers, équité de rémunération), ni **champ** (quels salariés, quels centres), ni prise en compte des salariés concernés.
- **Actions** : « accueil » et « entretiens » sans calendrier, sans champ, sans résultat attendu ni moyens.
- **Cibles** : « faire mieux chaque année » et « à terme, supprimer tout écart » ne sont ni mesurables, ni datées, ni rattachées à une valeur de référence : l'information est **stéréotypée** et ne répond pas aux exigences [V § 40, § 51].
- **Compléments proposés** [S, exemples] : taux d'absentéisme des saisonniers ramené de **9,4 %** (2025, année de référence, méthode publiée) à 7,5 % en **2029** (moyen terme), avec un jalon en **2027** (court terme) ; écart de rémunération des permanents ramené de **4,1 %** (2025) à moins de 2 % en 2028 (moyen terme) et supprimé en 2033 (long terme) ; actions datées et chiffrées (entretien de fin de saison, binômes d'accueil, grille de rémunération par emploi revue chaque année) ; suivi annuel par les indicateurs publiés.

**Réponses tolérées**
- D'autres cibles et actions, si elles sont mesurables, datées, rattachées à une valeur de référence et à un horizon.

**Erreurs fréquentes**
- Citer les codes des exigences au lieu d'en expliquer le contenu, ou retenir un horizon de long terme de trois ans (`JUR-A06`).
- Calculer à la place de l'association les données de 2026, ou détailler la norme thématique relative au personnel (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 2 (2026) § 39-46, § 49-52, AR 38 ; ESRS 1 (2026) § 29, § 79-82 | Politiques ; actions ; cibles ; horizons | [V] (§ 40-46 relus le 12/12/2026) ; exemples de cibles : [S] | F12 § 3.1, § 14, § 17, § 21, § 35 |

### 3.13 Acceptation et objectifs de la vérification (2 pts)

**Conditions d'acceptation et réponse aux trois points (1 pt)**
- **Indépendance et absence d'autorévision** : avant d'accepter une nouvelle prestation, le cabinet vérifie qu'il peut la réaliser en toute indépendance et **poursuivre** sa mission de certification [V A. 821-55 § 15 ; L. 821-28 IV]. **Point 2** : calculer les indicateurs reviendrait à vérifier ses propres travaux (**autorévision**) [V code de déontologie art. 5 II] : refus ; CIMALBE établit ses indicateurs, le cabinet les vérifie.
- **Critères appropriés et disponibles** : un avis de conformité suppose un référentiel identifié [S]. **Point 1** : « en s'inspirant des ESRS » n'offre aucun critère ; CIMALBE doit indiquer qu'elle applique les ESRS aux thèmes retenus et publier ses méthodes, ce que la base de préparation doit déclarer [V ESRS 2 (2026) BP-1].
- **Accès aux informations et aux personnes**, prévu par la lettre de mission [V LD 2026 § 4]. **Point 3** : le cabinet n'a aucun lien avec le prestataire et, pour une prestation volontaire, aucun droit propre auprès de lui : c'est à CIMALBE d'obtenir et de fournir les données, en organisant cet accès avec son prestataire [S].
- **Compétence et ressources** : signataire inscrite sur la liste de la durabilité, comme pour une mission légale [V L. 821-26, par analogie] ; **lettre de mission** préalable, la vérification étant une prestation [V L. 821-2 IV, R. 821-195].

**Objectifs et forme de la conclusion (1 pt)**
- Par analogie avec la mission légale, le cabinet exprime un **avis sur la conformité aux ESRS du processus** de détermination des informations publiées (double matérialité) et un **avis sur la conformité des informations** publiées [V L. 821-54 II ; LD 2026 § 2, appliqués selon la lettre de mission]. Taxonomie et balisage sont sans objet ; la consultation du comité social et économique est exclue (annexe 3.5).
- **Assurance limitée** : travaux moins étendus en nature, en étendue et en durée ; conclusion de **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… ») ; quatre avis possibles par axe [V LD 2026, « Niveau d'assurance », § 17 ; F13 § 2.3, § 4.2].
- La vérification ne garantit ni la performance sociale de CIMALBE ni la qualité de sa gestion [V L. 821-55, par analogie] ; le rapport est destiné au conseil d'administration et à l'assemblée générale et transmis aux financeurs.

**Réponses tolérées**
- Les conditions d'acceptation présentées comme celles d'une mission d'assurance (« conditions préalables ») sans référence au code de déontologie, si l'autorévision est relevée : points complets.

**Erreurs fréquentes**
- Accepter de calculer les indicateurs (`JUR-A01`).
- Présenter la vérification volontaire comme une certification légale imposée à CIMALBE (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| A. 821-55 § 15 ; C. com. L. 821-28 IV, L. 821-26, L. 821-2 IV, R. 821-195 ; code de déontologie art. 5 II ; ESRS 2 (2026) BP-1 | Indépendance ; autorévision ; référentiel ; signataire ; lettre de mission | [V] ; « critères » et accès aux données : [S] | F10 § 12 ; F13 § 10, § 11, § 16 |
| C. com. L. 821-54 II, L. 821-55 ; LD 2026 § 2, § 4, § 17, « Niveau d'assurance » | Axes ; lettre de mission ; assurance limitée ; avis | [V] ; application à une publication volontaire : [S] | F13 § 2, § 3, § 4 |

### 3.14 Procédures sur l'absentéisme et l'écart de rémunération (3 pts)

**Procédures (1,75 pt ; 0,25 pt par procédure reliée à son objectif)**
- **Prise de connaissance** du processus : plannings du siège, relevés d'absence des centres, extraction de la paie, arrivée d'une nouvelle assistante — *identification des risques*.
- **Comparaison de la méthode appliquée avec la méthode publiée** (définitions, populations, sources) — *conformité* : les jours théoriques des saisonniers viennent de la paie et non des plannings ; l'écart de rémunération porte sur tout le personnel et non sur les permanents.
- **Rapprochement des jours théoriques avec les plannings** et avec la procédure analytique de l'audit des comptes — *exactitude* : le Dévoluy compte 2 816 jours au lieu de 1 980, soit **836 jours** de trop (38 ETP-mois × 22), dont 484 jours pour les onze saisonniers fictifs identifiés et 352 jours inexpliqués, ceux de l'écart résiduel de la paie.
- **Rapprochement des jours d'absence** avec les relevés des centres et les **arrêts de travail** — *exhaustivité, réalité*.
- **Procédure analytique par centre** — *vraisemblance* : taux des saisonniers publié de 4,6 % au Dévoluy (130 / 2 816) contre 9,4 % ailleurs, incohérent.
- **Contrôle de la population** de l'écart de rémunération (64 permanents présents toute l'année) et **rapprochement des taux horaires** avec les bulletins détenus au siège — *exactitude*.
- **Comparabilité** avec 2025 (même méthode, établie à partir des plannings) ; **cohérence** avec les comptes (effectifs, charges de personnel) [V LD 2026 § 3.2, § 11] ; **lettre d'affirmation** et documentation [V LD 2026 § 4, § 16].

**Recalculs (1,25 pt)**
- **Taux d'absentéisme des saisonniers** (0,5 pt) : publié 610 / 7 920 = **7,7 %** ; méthode publiée 610 / 7 084 = **8,6 %** ; écart **0,9 point**, supérieur au seuil de 0,2 point (4,5 fois) : important. La baisse affichée (9,4 % → 7,7 %) n'est que de 9,4 % → 8,6 %.
- **Taux de l'ensemble du personnel** (0,25 pt) : publié (1 130 + 610) / (13 952 + 7 920) = 1 740 / 21 872 = **8,0 %** ; corrigé 1 740 / 21 036 = **8,3 %** ; écart **0,3 point** > 0,2 : important.
- **Écart de rémunération** (0,5 pt) : méthode publiée, permanents : (16,80 – 16,20) / 16,80 = **3,6 %** ; le chiffre publié, (15,23 – 14,50) / 15,23 = **4,8 %**, porte sur tout le personnel ; écart **1,2 point** > 1 point : important. Il affiche une dégradation (4,1 % → 4,8 %) là où la méthode montre une amélioration (4,1 % → 3,6 %).

**Réponses tolérées**
- Les écarts de taux calculés à partir de valeurs non arrondies (0,91 point ; 0,32 point) : points complets.

**Erreurs fréquentes**
- Recalculer les taux sans revenir à la source prévue par la méthode publiée (`JUR-A06`).
- Calculer l'écart de rémunération par rapport au taux horaire des femmes (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4, § 8, § 11, § 16 ; ESRS 2 (2026) § 49 | Informations vérifiées spécifiquement ; connectivité ; méthode d'un indicateur ; documentation | [V] ; procédures : [S] | F13 § 3, § 7, § 16 ; F12 § 35 |

### 3.15 La conclusion sur les informations publiées (2 pts)

**Conclusion (1 pt)** : les trois informations sont corrigées selon les méthodes publiées ; le processus et les autres informations n'appellent pas de remarque : **avis de conformité** sur le processus et **avis de conformité** sur les informations, de forme négative [V LD 2026 § 17 ; F13 § 4.2]. L'**impossibilité de certifier les comptes** ne s'y oppose pas : les informations corrigées reposent sur les **plannings** du siège, les **relevés d'absence** et les **arrêts de travail**, et sur les **bulletins des permanents** détenus au siège, et non sur les fichiers retenus par le prestataire ; tous les saisonniers fictifs, identifiés ou non, sont absents des plannings. Les deux missions ont des objets, des critères et des sources distincts ; le cabinet a vérifié leur cohérence [V LD 2026 § 3.2, § 11 ; S].

**Observation (0,5 pt)** : une observation renvoie à une information publiée par l'entité (méthodes, limites, jugements) et ne modifie pas l'avis [V LD 2026 § 17 ; F13 § 4.4]. Aucune n'est nécessaire : les erreurs ont été corrigées avant la publication, les méthodes sont inchangées et appliquées, le comparatif de 2025 est cohérent ; une observation ne sert pas à signaler des erreurs corrigées. Le cabinet peut décrire ses rapprochements avec les plannings parmi les **éléments ayant fait l'objet d'une attention particulière** [V LD 2026 § 17].

**Ce qui aurait changé la conclusion (0,5 pt)**
- **Réserve** : si CIMALBE avait maintenu les chiffres publiés, erreurs importantes mais isolées, sur deux informations, chiffrées : incidences **circonscrites**, d'où un avis de conformité **assorti de réserves motivées** sur les informations, le processus restant conforme [V LD 2026 § 17 ; F13 § 4.3].
- **Non-conformité** : si les erreurs avaient touché l'ensemble des informations (méthodes publiées non appliquées de façon générale, politiques ou indicateurs d'un thème matériel omis), incidences non circonscrites [V F13 § 4.3]. Une limitation généralisée (plannings et relevés indisponibles) aurait conduit à une impossibilité d'émettre un avis.

**Réponses tolérées**
- Une observation renvoyant à la note des méthodes, si le candidat justifie qu'elle éclaire l'utilisateur sans pallier une erreur : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Transposer l'impossibilité de certifier les comptes à l'état de durabilité sans examiner les sources des informations (`JUR-A05`).
- Formuler une observation au lieu d'une réserve dans le cas d'erreurs maintenues (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 11, § 17 | Connectivité ; avis par axe ; observations ; éléments d'attention particulière | [V] ; articulation avec l'impossibilité : [S] | F13 § 4.2-4.4, § 10, § 16 |
