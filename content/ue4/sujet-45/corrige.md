# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 45

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 21/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex130_consolidation_ifrs_filiale_groupe_etranger_rupture_chaine_instruments_financiers_complement_prix_secteurs` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.8 | `exercices/ex131_scission_totale_valeur_reelle_deux_beneficiaires_deficits_soulte_frais` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex132_audit_emprunts_sas_ennoblissement_continuite_durabilite_energie` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Comptes consolidés d'une filiale cotée d'un groupe étranger ; comptes individuels | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Bases d'évaluation du cadre conceptuel | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Périmètre, rupture de chaîne, participation hors périmètre | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Intégration globale et mise en équivalence : effets sur le chiffre d'affaires et l'endettement | `2.1.d` Conséquences des méthodes sur l'information financière | 2 |
| 1.5 Processus : comptes d'une entreprise associée | `2.2.a` Processus d'élaboration d'une consolidation | 1,5 |
| 1.6 Amortissements dérogatoires | `2.2.b` Retraitements préalables (écritures fiscales) | 2 |
| 1.7 a Location : justification et calculs | `2.2.c` Retraitements communs (contrats de location) | 2 |
| 1.7 b Location : écritures | `2.2.c` Retraitements communs (contrats de location) | 2 |
| 1.8 a Instruments financiers : catégories, critères, classement | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 2,5 |
| 1.8 b Titres VISIABRI et parts d'OPCVM : calculs et écritures | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 2,5 |
| 1.9 a Marge réalisée avec une entreprise associée | `2.2.f` Comptes réciproques et résultats internes | 2 |
| 1.9 b Ventes, soldes réciproques, dividendes | `2.2.f` Comptes réciproques et résultats internes | 1,5 |
| 1.10 a Contrepartie transférée, actif net, goodwill partiel, complément de prix | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.10 b Complément de prix et écarts d'évaluation : écritures | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.11 a Partage de BOISERAND | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.11 b Partage de LAMBREVAL et goodwill partiel | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.11 c Mise en équivalence de TERRAVEINE et de PALISSANDE | `2.2.h` Partage des capitaux propres | 2 |
| 1.11 d Capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.12 a Information sectorielle | `2.3.a` Documents de synthèse consolidés | 3 |
| 1.12 b État du résultat net et des autres éléments du résultat global | `2.3.a` Documents de synthèse consolidés | 2,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entreprises associées ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `DU` / `AMO_DU` = droit d'utilisation et ses amortissements ; `DL` = passif locatif ; `AERG` = autres éléments du résultat global cumulés ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.BOISERAND` ; `261.CARVALDIN` : titres détenus par CARVALDIN).

---

### 1.1 Comptes consolidés et comptes individuels de CARVALDIN (2 pts)

**CARVALDIN doit établir et publier des comptes consolidés (1,25 pt).**
- Une société commerciale qui contrôle de manière exclusive une ou plusieurs entreprises établit et publie des comptes consolidés [V C. com. L. 233-16 ; F03 § 1.1]. CARVALDIN, société anonyme, détient la majorité des droits de vote de BOISERAND (85 %) et de LAMBREVAL (70 %) (0,25 pt).
- **Exemption du 1° de L. 233-17** : elle vise la société contrôlée par une entreprise qui l'inclut dans ses comptes consolidés publiés ; c'est la situation de CARVALDIN, contrôlée par VÄSTERLUND Trä AB, qui la consolide. Mais l'exemption ne vaut que pour une société qui **n'émet pas de valeurs mobilières admises aux négociations sur un marché réglementé** : les actions de CARVALDIN sont admises sur Euronext Paris, l'exemption lui est fermée, quelles que soient les conditions de forme remplies par les comptes suédois [V L. 233-17 1° ; F03 § 1.1, § 22.1, § 32.1] (0,5 pt).
- **Exemption du 2°** (ensemble qui n'est pas un grand groupe) : refusée dès qu'une société de l'ensemble a des titres admis sur un marché réglementé, ce qui est le cas de CARVALDIN elle-même [V L. 233-17 2°, L. 123-16-2 ; F03 § 1.1] ; au surplus, le chiffre d'affaires (86 M€) et l'effectif (520 salariés) dépassent les seuils du grand groupe (0,25 pt).
- **En IFRS**, l'exemption d'IFRS 10 § 4 a) ne joue pas non plus : elle suppose notamment que les titres de la société mère intermédiaire ne soient pas négociés sur un marché public [V IFRS 10 § 4 ; F03 § 1.2] (0,25 pt).

Ses titres étant admis sur un marché réglementé d'un État membre à la date de clôture, CARVALDIN établit ses comptes consolidés selon les **IFRS adoptées dans l'Union européenne**, sans option [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2]. La « seconde clôture » ne fait donc pas double emploi : les actionnaires du public (46 %) et le marché ont besoin des comptes de l'ensemble CARVALDIN, que les comptes de VÄSTERLUND fondent dans un ensemble plus grand.

**Comptes individuels (0,75 pt).** Le plan comptable général s'applique à toute personne morale tenue d'établir des comptes annuels [V PCG art. 111-1 ; F03 § 27.1]. Dans le Code de commerce, la seule disposition qui permet d'utiliser les normes internationales est l'art. L. 233-24, limité aux **comptes consolidés** ; le droit français n'a pas usé de la faculté du règlement européen d'autoriser ces normes pour les comptes annuels [V L. 233-24 ; règlement (CE) n° 1606/2002, art. 5 ; F03 § 27.1, § 32.1]. CARVALDIN **ne peut pas** établir ses comptes individuels en IFRS : deux référentiels coexistent, et les retraitements de consolidation (questions 1.6 à 1.10) font passer chaque année des comptes individuels aux comptes consolidés.

**Réponses tolérées** : mention de l'opposition possible des actionnaires détenant au moins le dixième du capital, si la fermeture de l'exemption par la cotation est donnée ; analyse limitée au droit français sans IFRS 10 § 4 (0,25 pt perdu).

**Erreurs fréquentes** : CARVALDIN dispensée parce que VÄSTERLUND publie des comptes IFRS qui l'incluent ; IFRS présentées comme une option pour CARVALDIN ; comptes individuels en IFRS admis parce que le groupe applique les IFRS (`JUR-F07`, `JUR-F06`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17 1° et 2°, L. 123-16-2 | Obligation ; exemptions et leur fermeture pour un émetteur coté | [V] (lus le 21/12/2026) | F03 § 1.1, § 22.1, § 32.1 |
| IFRS 10 § 4 ; règlement (CE) n° 1606/2002, art. 4 et 5 | Exemption IFRS ; IFRS obligatoires pour les comptes consolidés | [V] | F03 § 1.2, § 32.1 |
| PCG art. 111-1 ; C. com. L. 233-24 | Comptes annuels selon le PCG ; IFRS limitées aux comptes consolidés | [V] (application : S) | F03 § 27.1 |

---

### 1.2 Bases d'évaluation (2 pts)

**Les bases du cadre conceptuel de 2018 (1 pt).**
- **Coût historique** : information tirée, au moins en partie, du prix de la transaction ou de l'événement à l'origine de l'élément ; il est réduit si l'actif se déprécie et augmenté si le passif devient déficitaire ; le **coût amorti** est une façon de l'appliquer aux actifs et passifs financiers [V cadre conceptuel, Project Summary, p. 12 ; F03 § 25.4] (0,5 pt).
- **Valeur actuelle** : information mise à jour pour refléter les conditions à la date d'évaluation ; elle comprend la **juste valeur** (prix de vente d'un actif ou de transfert d'un passif entre participants de marché), la **valeur d'utilité** (actifs) ou **d'exécution** (passifs), propres à l'entité, et le **coût actuel** [V p. 12] (0,5 pt).

**Le choix d'une base (0,5 pt).** Le choix tient compte de la **pertinence** et de la **représentation fidèle**, dans l'état de la situation financière comme dans les états de la performance, sous la contrainte du **coût** ; la pertinence dépend des caractéristiques de l'élément (variabilité de ses flux, sensibilité aux facteurs de marché) et de la manière dont il **contribuera aux flux de trésorerie futurs**. Ces facteurs conduisent vraisemblablement à retenir **des bases différentes pour des éléments différents** [V p. 13 ; F03 § 25.4].

**Application au groupe (0,5 pt).**
- Les bâtiments et le droit d'utilisation de l'entrepôt sont utilisés **ensemble**, avec d'autres actifs, pour produire et livrer des abris : le coût historique, amorti, rattache leur consommation aux produits de chaque période (marges) ; les obligations d'État sont conservées pour encaisser coupons et remboursement : le coût amorti décrit les flux qu'elles procureront.
- La participation dans VISIABRI et les parts d'OPCVM procureront des flux de **vente ou de rachat** dont le montant dépend du marché ; la dette du complément de prix dépend d'un résultat futur de LAMBREVAL : la valeur actuelle (juste valeur) est alors l'information pertinente [S F03 § 25.4, application].
- Un même état peut donc additionner ces montants : l'emploi de bases différentes pour des catégories d'actifs différentes traduit des natures ou des fonctions différentes, et ces éléments sont **présentés dans des postes distincts** [V IAS 1 § 59 ; F03 § 13] ; les bases retenues pour les instruments financiers sont décrites dans les notes [V IFRS 7 § 21].

**Réponses tolérées** : exemples différents du cas s'ils sont exacts ; classement de la valeur d'utilité parmi les valeurs « propres à l'entité » sans autre précision.

**Erreurs fréquentes** : affirmation que les IFRS imposent la juste valeur partout ; confusion entre juste valeur et valeur nette comptable ; citation inventée du cadre (`JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel (2018), Project Summary, p. 12 et 13 | Bases d'évaluation et facteurs de choix | [V] (résumé officiel ; application : S) | F03 § 13, § 25.4 |
| IAS 1 § 59 ; IFRS 7 § 21 | Bases différentes, postes distincts ; information sur les bases | [V] | F03 § 13 |

---

### 1.3 Périmètre au 31/12/2026 (3 pts)

**Tableau du périmètre (1,25 pt, 0,25 pt par ligne).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe |
|---|---:|---|---|---:|
| BOISERAND | 85 % | Exclusif | Intégration globale | 85 % (PNC 15 %) |
| LAMBREVAL | 70 % | Exclusif | Intégration globale | 70 % (PNC 30 %) |
| TERRAVEINE | 40 % | Influence notable | Mise en équivalence | 40 % |
| PALISSANDE | 30 % | Influence notable | Mise en équivalence | 30 % |
| VISIABRI | 8 % | Aucune | Hors périmètre (actif financier) | – |

- TERRAVEINE : 40 % des droits de vote, au-dessus du seuil de 20 %, et trois administrateurs sur huit, au conseil qui fixe la politique commerciale et les distributions ; aucun associé ne la contrôle : **influence notable** présumée et confirmée [V IAS 28 § 5, 6 ; F03 § 2, § 31.2] ; ni contrôle ni contrôle conjoint (aucun accord).

**Pourcentage de contrôle de PALISSANDE (0,5 pt).** On additionne les droits de vote détenus par la mère et par les entités qu'elle **contrôle**. TERRAVEINE n'est pas contrôlée : ses 20 % ne s'ajoutent pas. Contrôle = **30 %** ; avec deux sièges sur six au comité stratégique, CARVALDIN exerce une **influence notable** (au-dessus de 20 %, aucun associé de contrôle) [V IAS 28 § 5, 6 ; F03 § 2, § 4.1].

**Pourcentage d'intérêt de PALISSANDE (0,75 pt).** En IFRS, la part du groupe dans une entreprise associée est l'agrégation des participations détenues par la société mère **et ses filiales** ; les participations détenues par les **autres entreprises associées** du groupe ne sont pas prises en compte [V IAS 28 § 27 ; F03 § 4.2]. La ligne qui passe par TERRAVEINE, entreprise associée, est exclue : intérêt = **30 %**, et non 30 % + 40 % × 20 % = **38 %**, résultat qu'on obtiendrait en suivant la pratique du règlement ANC (pour mémoire). La part de PALISSANDE qui revient au groupe par TERRAVEINE n'est pas perdue : elle passe par les comptes de TERRAVEINE, ici à hauteur des dividendes reçus de PALISSANDE, puisque le groupe retient ses comptes individuels avec des titres au coût (annexe 1.3, point 2 ; [S F03 § 12]).

Remarque : le corrigé officiel du sujet zéro décrit la rupture de chaîne comme l'exclusion des participations détenues « via les filiales » ; IAS 28 § 27 dit l'inverse : les participations des filiales sont agrégées, seules celles des entreprises associées ou coentreprises sont exclues (F03 § 4.2).

**VISIABRI (0,5 pt).** 8 % des droits de vote : en dessous de 20 %, l'investisseur est présumé ne pas exercer d'influence notable, et aucun indice ne la démontre (ni siège, ni relation d'affaires significative) [V IAS 28 § 5, 6]. VISIABRI n'est pas consolidée : les titres sont un **actif financier** relevant d'IFRS 9 (question 1.8).

**Réponses tolérées** : « contrôle » sans l'adjectif « exclusif » (vocabulaire IFRS) ; colonne des PNC présentée à part ; pourcentage de 38 % signalé comme celui de l'ANC sans être retenu.

**Erreurs fréquentes** : PALISSANDE à 50 % de contrôle (droits de TERRAVEINE additionnés) ou à 38 % d'intérêt en IFRS ; PALISSANDE ou TERRAVEINE intégrées proportionnellement ; VISIABRI mise en équivalence (`JUR-F07`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 28 § 5, 6 | Influence notable présumée à 20 %, indices | [V] | F03 § 2, § 31.2 |
| IAS 28 § 27 | Rupture de chaîne : participations des entreprises associées exclues | [V] | F03 § 4.2, § 12 |
| Pourcentage de contrôle et d'intérêt (méthode directe) | Droits des entités contrôlées seulement ; produit des détentions | [V] / [S] | F03 § 4.1 |

---

### 1.4 Intégration globale, mise en équivalence et lecture des comptes (2 pts)

- **Intégration globale de BOISERAND et LAMBREVAL (0,75 pt)** : 100 % de leurs actifs, passifs, produits et charges sont repris ligne à ligne, après élimination des opérations internes, même si 15 % et 30 % de leur actif net reviennent à d'autres associés [V IFRS 10 B86 ; F03 § 21.2] ; la part de ces associés figure dans les **participations ne donnant pas le contrôle, au sein des capitaux propres** [V IFRS 10 § 22]. Le chiffre d'affaires et l'endettement consolidés comprennent donc la totalité de ceux de LAMBREVAL et de BOISERAND.
- **Mise en équivalence de TERRAVEINE et PALISSANDE (0,75 pt)** : la participation est substituée par la quote-part des capitaux propres de l'entreprise associée, sur **une seule ligne** de l'actif (titres mis en équivalence) ; la quote-part de son résultat figure sur **une seule ligne** de l'état du résultat net [V IAS 28 § 3, 10 ; IAS 1 § 82 ; F03 § 3]. Ni leur chiffre d'affaires ni leurs dettes n'entrent dans les comptes du groupe : CARVALDIN n'en a pas le contrôle, elle n'en dispose pas. Leurs dettes n'affectent le groupe qu'indirectement, par la valeur de la participation.
- **Conséquences pour le lecteur (0,5 pt)** : l'intégration proportionnelle n'existe pas en IFRS (même une coentreprise est mise en équivalence) [V IFRS 11 § 24 ; F03 § 3] ; l'endettement financier net du groupe CARVALDIN ne comprend que les dettes des sociétés intégrées (et le passif locatif de l'entrepôt) ; à l'inverse, les ventes de BOISERAND à TERRAVEINE restent dans le chiffre d'affaires consolidé, car TERRAVEINE est un tiers du point de vue de l'ensemble consolidé ; seule la part du résultat interne qui revient au groupe est éliminée (1.9 a). Le groupe consolidant chaque société directement (approche directe), ces règles valent quel que soit le détenteur.

**Réponses tolérées** : présentation en tableau (actif, dettes, chiffre d'affaires, résultat) ; mention que VÄSTERLUND, dans ses propres comptes, traite TERRAVEINE et PALISSANDE de la même façon.

**Erreurs fréquentes** : intégration à 40 % et 30 % du chiffre d'affaires ; PNC présentées comme des dettes en IFRS ; ventes de BOISERAND à TERRAVEINE éliminées en totalité (`JUR-F07`, `JUR-G01`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 | Intégration à 100 %, PNC dans les capitaux propres | [V] | F03 § 3, § 21.2 |
| IAS 28 § 3, 10 ; IAS 1 § 82 ; IFRS 11 § 24 | Mise en équivalence ; une ligne au bilan et au résultat ; pas d'intégration proportionnelle | [V] | F03 § 3 ; F14 § 2.3 |

---

### 1.5 Processus : la mise en équivalence de TERRAVEINE (1,5 pt)

**Place dans le processus (0,5 pt).** La mise en équivalence intervient après la collecte des comptes, les retraitements d'homogénéisation et l'élimination des résultats internes, au stade où l'on élimine les titres et partage les capitaux propres : la valeur des titres de TERRAVEINE et de PALISSANDE est remplacée par la quote-part de leurs capitaux propres retraités (1.11 c).

**Informations à obtenir de TERRAVEINE (0,5 pt)** [V IAS 28 § 33 à 36 ; F03 § 36] :
- des comptes **à la même date** que ceux du groupe (31 décembre), ou des ajustements pour les opérations importantes si la date diffère (au plus trois mois) ;
- les informations permettant d'**uniformiser les méthodes comptables** avec celles du groupe (ici : aucun retraitement, sous réserve des titres PALISSANDE laissés au coût) ;
- les **opérations avec le groupe** : stocks achetés à BOISERAND, dividendes versés, pour éliminer les résultats internes ; ses capitaux propres et son résultat.

Les comptes annuels approuvés, complétés de ces informations (annexe 1.10), suffisent : la liasse complète n'est pas nécessaire.

**Différences avec une filiale intégrée (0,5 pt).** Une filiale remet une liasse complète dans le format du groupe : ses comptes sont **cumulés ligne à ligne**, tous ses comptes réciproques (créances et dettes, ventes et achats, dividendes) sont éliminés en totalité et ses capitaux propres sont partagés avec les PNC [V IFRS 10 B86]. Pour une entreprise associée, il n'y a ni cumul ni élimination des soldes réciproques (les ventes de BOISERAND à TERRAVEINE et leur règlement restent) : seule la **quote-part du groupe dans les résultats internes** est éliminée, à hauteur de 40 % [V IAS 28 § 28 ; F04 R14].

**Réponses tolérées** : processus décrit en phases numérotées, si la mise en équivalence est placée après les retraitements et éliminations.

**Erreurs fréquentes** : exiger de TERRAVEINE l'élimination de toutes ses opérations avec BOISERAND ; mise en équivalence calculée sur des comptes non homogènes sans le signaler (`JUR-G01`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 28 § 28, 33 à 36 | Résultats internes ; date des comptes ; méthodes uniformes | [V] (lus le 21/12/2026) | F03 § 36 ; F04 R14 |
| IFRS 10 B86 | Procédures de consolidation d'une filiale | [V] (ordre des phases : S) | F03 § 21.2 |

---

### 1.6 Amortissements dérogatoires de BOISERAND (2 pts)

**Justification (0,5 pt).** Les amortissements dérogatoires sont passés pour la seule application de la législation fiscale : ils ne traduisent ni une consommation de l'actif ni une obligation. Aucune norme IFRS ne prévoit de provision réglementée : ils sont éliminés, retraitement préalable propre aux comptes individuels de la filiale intégrée [V F04 R1 ; IAS 16 § 50, IAS 37 § 14]. La déduction fiscale déjà obtenue sera reprise : un **impôt différé passif** est constaté sur le solde éliminé [V IAS 12 § 15].

**Incidence (0,5 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Amortissements dérogatoires éliminés | + 150 000 | + 50 000 | Compte 145 : – 200 000 |
| Impôt différé passif (25 %) | – 37 500 | – 12 500 | IDP 50 000 |
| **Net** | **+ 112 500** | **+ 37 500** | |

L'effet net est partagé 85 / 15 avec les capitaux propres de BOISERAND (1.11 a).

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires de BOISERAND** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires | 200 000 | |
| IDP | Impôt différé passif (200 000 × 25 %) | | 50 000 |
| RSV.BOISERAND | Réserves BOISERAND (150 000 × 75 %) | | 112 500 |
| RST.BOISERAND | Résultat BOISERAND (50 000 × 75 %) | | 37 500 |

**C1R – Compte de résultat – Annulation de la dotation de 2026** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CH_ID | Charge d'impôt différé (50 000 × 25 %) | 12 500 | |
| RES_CR | Résultat | 37 500 | |
| 68725 | Dotations aux provisions réglementées - amortissements dérogatoires | | 50 000 |

**Erreurs fréquentes** : solde de clôture entier porté en résultat ; impôt différé actif ; impôt différé omis ; élimination totalement attribuée au groupe (`JUR-F05`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 37 § 14 ; IAS 16 § 50 ; IAS 12 § 15 | Absence de provision réglementée en IFRS ; impôt différé passif | [V] | F04 R1 |

---

### 1.7 a Location de l'entrepôt : justification et calculs (2 pts)

**Justification (0,5 pt).** Le contrat confère à CARVALDIN le droit de contrôler l'utilisation d'un entrepôt identifié pendant huit ans moyennant des loyers : c'est un contrat de location. Le preneur comptabilise, pour tout contrat (hors exemptions de courte durée ou de faible valeur, qui ne jouent pas ici), un **droit d'utilisation** à l'actif et un **passif locatif** égal à la valeur actuelle des loyers non versés, actualisés au taux implicite ou, à défaut, au **taux d'emprunt marginal** (4 %) ; le droit d'utilisation est amorti ; le passif est augmenté des intérêts et diminué des loyers payés [V IFRS 16 § 9, 22, 26, 31, 36 ; F04 R2]. Le loyer comptabilisé en charges dans les comptes individuels est annulé.

**Calculs (1,25 pt).**

| Élément | Calcul | Montant |
|---|---|---:|
| Droit d'utilisation et passif locatif au 01/01/2026 | valeur actuelle des 8 loyers (donnée) | 2 019 823 |
| Amortissement de 2026 | 2 019 823 / 8 | 252 478 |
| Intérêts de 2026 | 2 019 823 × 4 % | 80 793 |
| Passif locatif au 31/12/2026 | 2 019 823 + 80 793 – 300 000 | 1 800 616 |
| Valeur nette du droit d'utilisation au 31/12/2026 | 2 019 823 – 252 478 | 1 767 345 |
| Effet sur le résultat avant impôt | + 300 000 – 252 478 – 80 793 | **– 33 271** |

**Impôt différé (0,25 pt).** Les loyers sont déduits lors de leur paiement : la base fiscale du droit d'utilisation et du passif est nulle. Le manuel calcule l'impôt différé sur l'écart net : (1 800 616 – 1 767 345) × 25 % = **8 318 €**, impôt différé **actif** (la charge consolidée cumulée dépasse les loyers déduits) [V IAS 12 § 15 b) iii), 22A, 24 ; F04 R2]. Effet net sur le résultat de CARVALDIN : – 33 271 + 8 318 = **– 24 953 €** ; aucun effet sur les réserves (contrat de 2026).

**Réponses tolérées** : impôts différés présentés bruts (actif de 450 154 € sur le passif, passif de 441 836 € sur le droit d'utilisation), dont le solde net est identique ; valeur actuelle recalculée (2 019 823 €) ; mention de la part à moins d'un an du passif (227 975 €).

**Erreurs fréquentes** : intérêts calculés sur le passif après paiement du loyer ; amortissement sur une autre durée que celle du contrat ; impôt différé passif ; loyer laissé en charges en plus de l'amortissement et des intérêts (`JUR-F05`, `JUR-G06`).

### 1.7 b Location : écritures (2 pts)

**C2 – Bilan, 31/12/2026 – Droit d'utilisation et passif locatif de l'entrepôt (CARVALDIN)** (1,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| DU | Droit d'utilisation - entrepôt logistique | 2 019 823 | |
| IDA | Impôt différé actif ((1 800 616 – 1 767 345) × 25 %) | 8 318 | |
| RST.CARVALDIN | Résultat CARVALDIN (33 271 – 8 318) | 24 953 | |
| AMO_DU | Amortissements du droit d'utilisation | | 252 478 |
| DL | Passif locatif au 31/12/2026 | | 1 800 616 |

**C2R – Compte de résultat – Loyer annulé, amortissement et intérêts de 2026** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements - droit d'utilisation | 252 478 | |
| 6618 | Intérêts des autres dettes - passif locatif | 80 793 | |
| 6132 | Locations immobilières (loyer de 2026) | | 300 000 |
| CH_ID | Produit d'impôt différé | | 8 318 |
| RES_CR | Résultat | | 24 953 |

**Réponses tolérées** : écriture d'origine (débit droit d'utilisation, crédit passif) puis écritures de l'exercice ; comptes d'immobilisation et d'emprunt du PCG à la place des comptes conventionnels si les intitulés sont clairs.

**Erreurs fréquentes** : écriture déséquilibrée par l'oubli de l'impôt différé ; loyer porté au débit du passif sans annulation de la charge (`JUR-F03`, `JUR-F04`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 16 § 9, 22, 26, 31, 36 | Définition, modèle unique du preneur, évaluation | [V] | F04 R2, § 9 |
| IAS 12 § 15, 22A, 24 | Impôts différés d'un contrat de location | [V] (calcul net : manuel) | F04 R2 |

---

### 1.8 a Instruments financiers : catégories, critères, classement (2,5 pts)

**Catégories (0,5 pt).** Actifs financiers au coût amorti ; actifs financiers à la juste valeur par les autres éléments du résultat global (OCI) ; actifs financiers à la juste valeur par résultat ; passifs financiers au coût amorti ; passifs financiers à la juste valeur par résultat [V IFRS 9 § 4.1.1, 4.2.1 ; F04 R11].

**Critères de classement des actifs (0,5 pt)** [V IFRS 9 § 4.1.1 à 4.1.4, 5.7.5 ; F04 R11] :
- **modèle économique** de gestion (encaisser les flux contractuels ; encaisser et vendre ; autre) ;
- **caractéristiques des flux contractuels** : flux correspondant uniquement à des remboursements de principal et à des versements d'intérêts sur le principal restant dû ;
- coût amorti si les deux conditions « encaisser » et « principal et intérêts » sont réunies ; juste valeur par OCI (avec recyclage) pour un instrument de dette géré pour encaisser et vendre ; **juste valeur par résultat par défaut** ; option irrévocable, titre par titre, à la comptabilisation initiale, pour présenter en OCI les variations de juste valeur d'un instrument de capitaux propres non détenu à des fins de transaction.

**Classement (1,5 pt).**

| Instrument | Catégorie | Justification | Retraitement |
|---|---|---|---|
| Titres VISIABRI | Actif à la juste valeur par OCI, **sans recyclage** | Instrument de capitaux propres, participation stratégique non détenue à des fins de transaction ; option exercée à l'acquisition (manuel) [V § 4.1.4, 5.7.5, B5.7.1] (0,5 pt) | Oui (1.8 b) |
| Parts d'OPCVM monétaire | Actif à la juste valeur par résultat | Flux de parts rachetables à la valeur liquidative : pas uniquement du principal et des intérêts ; pour le porteur, pas des instruments de capitaux propres, donc pas d'option OCI [V § 4.1.2 b), 4.1.4 ; S F04 § 16] (0,25 pt) | Oui (1.8 b) |
| Obligations d'État | Actif au coût amorti | Conservées pour encaisser les flux ; coupon et remboursement au pair : principal et intérêts [V § 4.1.2] (0,25 pt) | Non : achetées au pair sans frais, coût amorti = valeur des comptes individuels |
| Emprunt bancaire | Passif au coût amorti | Règle générale des passifs [V § 4.2.1] (0,25 pt) | Non : obtenu au pair sans frais |
| Complément de prix de LAMBREVAL | Passif à la juste valeur par résultat | Contrepartie éventuelle d'un regroupement, payable en trésorerie [V IFRS 9 § 4.2.1 e) ; IFRS 3 § 40, 58 ; F05 § 10] (0,25 pt) | Oui (1.10) |

Dans les comptes individuels, les titres restent au **coût d'acquisition** et ne sont dépréciés qu'en cas de baisse de leur valeur d'inventaire ; une plus-value latente n'est pas comptabilisée [V PCG art. 214-20 ; F04 R11] : c'est ce qui rend nécessaires les retraitements de VISIABRI et de l'OPCVM.

**Réponses tolérées** : parts d'OPCVM classées par défaut à la juste valeur par résultat sans examen des flux, si la conclusion est juste ; complément de prix renvoyé à la question 1.10.

**Erreurs fréquentes** : titres VISIABRI classés au coût amorti ou mis en équivalence ; option OCI appliquée à l'OPCVM ; recyclage annoncé à la cession des titres VISIABRI ; obligations réévaluées à la juste valeur (`JUR-G07`, `JUR-G08`).

### 1.8 b Titres VISIABRI et parts d'OPCVM (2,5 pts)

**Titres VISIABRI (1,25 pt).**
- Écart de juste valeur : 520 000 – 400 000 = **120 000 €**, en OCI non recyclables ; impôt différé passif : 120 000 × 25 % = **30 000 €**, comptabilisé **en OCI** comme l'élément auquel il se rapporte ; réserve de juste valeur nette : **90 000 €** [V IFRS 9 § 5.7.5 ; IAS 12 § 61A ; F04 R11] (0,5 pt). Aucun effet sur le résultat ; à la cession, le cumul ne sera pas reclassé en résultat (transfert possible en réserves) [V B5.7.1].

**C3 – Bilan, 31/12/2026 – Titres VISIABRI à la juste valeur par OCI** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 271 | Titres immobilisés VISIABRI (520 000 – 400 000) | 120 000 | |
| IDP | Impôt différé passif (120 000 × 25 %) | | 30 000 |
| AERG | Autres éléments du résultat global - réserve de juste valeur | | 90 000 |

**Parts d'OPCVM (1 pt).**
- Écart de juste valeur : 2 036 000 – 2 000 000 = **+ 36 000 €**, en résultat (0,25 pt).
- **Aucun impôt différé** : l'écart de valeur liquidative est compris dans le résultat imposable de 2026 (règle donnée) ; la base fiscale des parts est donc 2 036 000 €, égale à leur valeur consolidée ; l'impôt correspondant figure déjà dans l'impôt exigible de CARVALDIN [S F04 § 16 point 3, § 21.4] (0,25 pt).

**C4 – Bilan** et **C4R – Compte de résultat, 31/12/2026 – Parts d'OPCVM à la juste valeur par résultat** (0,5 pt)

| Écriture | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| C4 (bilan) | 5081 | Autres valeurs mobilières - parts d'OPCVM | 36 000 | |
| | RST.CARVALDIN | Résultat CARVALDIN | | 36 000 |
| C4R (compte de résultat) | RES_CR | Résultat | 36 000 | |
| | 768 | Autres produits financiers - variation de juste valeur | | 36 000 |

**Comparaison avec les comptes individuels (0,25 pt).** Dans les comptes individuels, ni l'une ni l'autre plus-value latente n'est comptabilisée ; en consolidation, celle de VISIABRI passe par les capitaux propres (OCI) sans toucher le résultat, celle de l'OPCVM par le résultat.

**Réponses tolérées** : impôt différé de 9 000 € sur l'OPCVM, s'il est justifié par une hypothèse d'imposition à la cession contraire à la règle donnée (0,25 pt perdu) ; écart de VISIABRI enregistré sur un compte de réserves de juste valeur.

**Erreurs fréquentes** : écart de VISIABRI porté en résultat ; impôt différé de VISIABRI passé en charge d'impôt du résultat ; OPCVM réévalué en OCI (`JUR-G07`, `JUR-G08`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 9 § 4.1.1 à 4.1.4, 4.2.1, 5.7.5, B5.7.1 | Catégories, critères, option OCI sans recyclage | [V] | F04 R11 |
| IFRS 9 § 4.2.1 e) ; IFRS 3 § 40, 58 | Complément de prix : passif à la juste valeur par résultat | [V] | F05 § 10 |
| IAS 12 § 61A ; PCG art. 214-20 | Impôt en OCI ; titres au coût dans les comptes individuels | [V] | F04 R11 |
| Parts d'OPCVM : flux et fiscalité | Juste valeur par résultat ; écart imposé chaque année | [V] (règle fiscale donnée ; application : S) | F04 § 16, § 21.4 |

---

### 1.9 a Marge réalisée par BOISERAND avec TERRAVEINE (2 pts)

**Calculs (0,75 pt).**
- Marge comprise dans les stocks de TERRAVEINE : 400 000 × 25 % = **100 000 €** (aucun stock au 31/12/2025).
- TERRAVEINE est une entreprise associée : le profit d'une transaction « d'aval » n'est comptabilisé qu'à concurrence des intérêts des investisseurs non liés ; la **quote-part du groupe** est éliminée [V IAS 28 § 28 ; F04 R14 ; F03 § 36] : 100 000 × 40 % = **40 000 €**.
- Impôt différé actif : 40 000 × 25 % = **10 000 €** ; marge éliminée nette : **30 000 €**, entièrement en résultat de 2026.

**Répartition (0,5 pt).** La marge a été réalisée par BOISERAND : l'élimination est imputée à BOISERAND et partagée selon ses pourcentages d'intérêt (manuel, point 6) : groupe 85 % × 30 000 = **25 500 €** ; PNC 15 % × 30 000 = **4 500 €**. Au bilan, la marge éliminée diminue les titres mis en équivalence de TERRAVEINE (le stock n'est pas dans les comptes consolidés).

**C5 – Bilan, 31/12/2026 – Élimination de 40 % de la marge sur les lames en stock chez TERRAVEINE** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.BOISERAND | Résultat BOISERAND (40 000 × 75 %) | 30 000 | |
| IDA | Impôt différé actif (40 000 × 25 %) | 10 000 | |
| TME | Titres mis en équivalence TERRAVEINE | | 40 000 |

**C5R – Compte de résultat – Marge éliminée** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| QP_MEE | Quote-part du résultat net des entreprises associées | 40 000 | |
| CH_ID | Produit d'impôt différé | | 10 000 |
| RES_CR | Résultat | | 30 000 |

**Réponses tolérées** : élimination présentée nette d'impôt sur la ligne de la quote-part (30 000 €), sans ligne d'impôt différé au compte de résultat ; élimination portée en diminution du chiffre d'affaires de BOISERAND ; marge exprimée en fraction du coût (un tiers du coût) si elle donne les mêmes montants.

**Erreurs fréquentes** : marge éliminée en totalité (100 000 €), comme entre sociétés intégrées ; élimination à 34 % (40 % × 85 %) ; stocks consolidés crédités alors qu'ils appartiennent à TERRAVEINE ; élimination attribuée en totalité au groupe (`JUR-G04`, `JUR-F05`).

### 1.9 b Ventes, soldes réciproques et dividendes (1,5 pt)

**C6R – Ventes de douglas de BOISERAND à CARVALDIN** et **C7 / C7R – Ventes de LAMBREVAL à CARVALDIN** (0,75 pt)

| Écriture | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| C6R (compte de résultat) | 701 | Ventes de produits finis (BOISERAND) | 6 000 000 | |
| | 601 | Achats stockés - matières premières (CARVALDIN) | | 6 000 000 |
| C7 (bilan) | 401 | Fournisseurs (CARVALDIN) | 150 000 | |
| | 411 | Clients (LAMBREVAL) | | 150 000 |
| C7R (compte de résultat) | 701 | Ventes de produits finis (LAMBREVAL) | 1 200 000 | |
| | 607 | Achats de marchandises (CARVALDIN) | | 1 200 000 |

Ces éliminations sont sans effet sur le résultat : le bois a été consommé et les kits revendus dans l'exercice, aucune marge ne reste en stock [V IFRS 10 B86 c)].

**C8 / C8R – Dividendes reçus par CARVALDIN (255 000 + 40 000 + 15 000)** (0,5 pt)

| Écriture | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| C8 (bilan) | RST.CARVALDIN | Résultat CARVALDIN | 310 000 | |
| | RSV.CARVALDIN | Réserves CARVALDIN | | 310 000 |
| C8R (compte de résultat) | 7611 | Revenus des titres de participation | 310 000 | |
| | RES_CR | Résultat | | 310 000 |

**Dividendes des entreprises associées (0,25 pt).** Les dividendes de TERRAVEINE (40 000 €) et de PALISSANDE (15 000 €) ne sont pas des produits consolidés : le résultat de ces sociétés est pris par la quote-part (1.11 c) et les distributions réduisent la valeur des titres mis en équivalence, calculée sur des capitaux propres après distribution [V IAS 28 § 10 ; F05 § 4]. Les ventes de BOISERAND à TERRAVEINE et le dividende reçu par TERRAVEINE de PALISSANDE ne sont pas éliminés (comptes de TERRAVEINE retenus sans retraitement, manuel point 2). Le dividende versé à FORVALLE (45 000 €) sort du groupe : il a réduit les PNC.

**Erreurs fréquentes** : dividende de BOISERAND éliminé pour 300 000 € ; dividendes de TERRAVEINE et PALISSANDE laissés en produits en plus de la quote-part ; ventes de BOISERAND à TERRAVEINE éliminées (`JUR-G04`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 28 § 28 ; IAS 12 § 24 | Profits d'aval éliminés à hauteur de la quote-part du groupe ; impôt différé actif | [V] (imputation au vendeur et contrepartie : S, manuel) | F04 R14, § 18 ; F03 § 36 |
| IFRS 10 B86 c) ; IAS 28 § 10 | Élimination des opérations internes ; distributions d'une entreprise associée | [V] | F04 R14 ; F05 § 4 |

---

### 1.10 a Goodwill partiel de LAMBREVAL et complément de prix (2,5 pts)

**Contrepartie transférée (0,5 pt).** Elle comprend la juste valeur, à la date d'acquisition, de la contrepartie éventuelle : 5 600 000 + 400 000 = **6 000 000 €** [V IFRS 3 § 37, 39 ; F05 § 10]. L'obligation de payer en trésorerie est un **passif financier** [V IFRS 3 § 40]. Les frais d'acquisition, en charges, n'entrent pas dans le calcul [V IFRS 3 § 53].

**Actif net identifiable à la juste valeur au 01/01/2026 (0,75 pt).**

| Élément | Montant |
|---|---:|
| Capitaux propres de LAMBREVAL (1 500 000 + 3 500 000) | 5 000 000 |
| Écart d'évaluation du bâtiment | + 800 000 |
| Carnet de commandes, non comptabilisé par LAMBREVAL | + 240 000 |
| Impôt différé passif ((800 000 + 240 000) × 25 %) | – 260 000 |
| **Actif net identifiable à la juste valeur** | **5 780 000** |

Le carnet de commandes est un actif identifiable que l'acquéreur comptabilise séparément du goodwill [V IFRS 3 § 13, 18 ; F03 § 29.2] ; les écarts sont assortis d'un impôt différé, la base fiscale restant celle des comptes de LAMBREVAL [V IFRS 3 § 24 ; IAS 12 § 66 ; F05 § 2].

**Goodwill partiel (0,5 pt).** Les PNC sont évaluées à leur quote-part de l'actif net identifiable [V IFRS 3 § 19 ; F05 § 2.1] : goodwill = 6 000 000 – 70 % × 5 780 000 = 6 000 000 – 4 046 000 = **1 954 000 €**, entièrement attribuable au groupe ; PNC à l'acquisition : 30 % × 5 780 000 = 1 734 000 €.

**Hausse du complément de prix (0,5 pt).** Elle résulte des commandes de 2026, **événements postérieurs** à l'acquisition : elle ne modifie ni la contrepartie transférée ni le goodwill ; le passif, qui n'est pas classé en capitaux propres, est évalué à la juste valeur à chaque clôture, la variation de **120 000 €** (520 000 – 400 000) étant comptabilisée **en résultat** [V IFRS 3 § 58 b) ; IFRS 9 § 4.2.1 e) ; F05 § 10]. Elle est imputée au groupe (dette de CARVALDIN), sans impôt différé (hypothèse de l'énoncé).

**Le goodwill dans les exercices suivants (0,25 pt).** Il n'est pas amorti ; il reste à son montant tant qu'aucune perte de valeur n'est constatée ; avec un goodwill partiel, une perte de valeur éventuelle ne serait supportée que par le groupe [V F05 § 2, § 13].

**Réponses tolérées** : goodwill calculé sur le seul prix fixe, puis corrigé (0,25 pt perdu) ; carnet de commandes présenté comme une immobilisation incorporelle sous un autre intitulé.

**Erreurs fréquentes** : complément de prix ignoré, ou inscrit à 520 000 € dans le coût d'acquisition ; variation portée en goodwill ; écarts d'évaluation sans impôt différé ; goodwill complet calculé alors que le manuel retient le goodwill partiel (`JUR-G03`, `JUR-G06`).

### 1.10 b Complément de prix et écarts d'évaluation : écritures (2,5 pts)

**C9 – Bilan, 31/12/2026 – Complément de prix : juste valeur à l'acquisition, réévaluation à la clôture** et **C9R** (1 pt)

| Écriture | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| C9 (bilan) | 261.CARVALDIN | Titres de participation LAMBREVAL (juste valeur du complément au 01/01/2026) | 400 000 | |
| | RST.CARVALDIN | Résultat CARVALDIN (520 000 – 400 000) | 120 000 | |
| | 1687 | Autres dettes - complément de prix (juste valeur au 31/12/2026) | | 520 000 |
| C9R (compte de résultat) | 668 | Autres charges financières | 120 000 | |
| | RES_CR | Résultat | | 120 000 |

La dette, payable en mars 2028, est un passif non courant au 31/12/2026 [S F14 § 18].

**Calculs du suivi des écarts (0,5 pt).** Amortissement de 2026 : bâtiment 800 000 / 20 = **40 000 €** ; carnet de commandes, livré en 2026 : **240 000 €** ; total 280 000 €, impôt différé repris 70 000 €, effet net sur le résultat de LAMBREVAL : **– 210 000 €**. Au 31/12/2026 : bâtiment net 760 000 €, impôt différé passif **190 000 €**.

**C10 – Bilan de LAMBREVAL retraité, 31/12/2026 – Écarts d'évaluation et amortissements** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2131 | Bâtiments - écart d'évaluation | 800 000 | |
| 208 | Autres immobilisations incorporelles - carnet de commandes | 240 000 | |
| RST.LAMBREVAL | Résultat LAMBREVAL (280 000 × 75 %) | 210 000 | |
| 2813 | Amortissements des constructions | | 40 000 |
| 2808 | Amortissements du carnet de commandes | | 240 000 |
| IDP | Impôt différé passif (760 000 × 25 %) | | 190 000 |
| RSV.LAMBREVAL | Réserves LAMBREVAL - écarts nets à l'acquisition (1 040 000 × 75 %) | | 780 000 |

**C10R – Compte de résultat de LAMBREVAL retraité** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles | 40 000 | |
| 68111 | Dotations aux amortissements des immobilisations incorporelles | 240 000 | |
| CH_ID | Produit d'impôt différé (280 000 × 25 %) | | 70 000 |
| RES_CR | Résultat | | 210 000 |

**Réponses tolérées** : complément de prix inscrit directement dans l'écriture d'élimination des titres (crédit du passif de 400 000 €), puis réévalué ; écart d'évaluation net présenté sur un compte `EE` avant d'être repris en réserves ; carnet de commandes entièrement amorti omis du bilan si la dotation figure au compte de résultat.

**Erreurs fréquentes** : carnet amorti sur la durée du bâtiment ; impôt différé calculé sur 1 040 000 € au 31/12/2026 ; amortissement du goodwill (`JUR-G03`, `JUR-G06`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 18, 19, 24, 37, 39, 40, 53 ; IAS 12 § 66 | Actifs identifiables, PNC à la quote-part, contrepartie éventuelle, impôts différés, frais | [V] | F05 § 2, § 2.1, § 10 ; F03 § 29.2 |
| IFRS 3 § 58 b) ; IFRS 9 § 4.2.1 e) | Réévaluation du complément en résultat, goodwill inchangé | [V] (conséquence : S) | F05 § 10 |
| IAS 1 § 69 | Passif non courant | [V] (application : S) | F14 § 18 |

---

### 1.11 a Partage des capitaux propres de BOISERAND (2,5 pts)

**Capitaux propres retraités (0,75 pt)** :
- réserves 3 100 000 + 112 500 (dérogatoires d'ouverture, nets) = **3 212 500 €** ;
- résultat 700 000 + 37 500 (dérogatoires) – 30 000 (marge sur TERRAVEINE, imputée à BOISERAND) = **707 500 €** ;
- le compte 145 (200 000 €) a été reclassé (C1) : il ne figure plus parmi les capitaux propres à partager.

**Tableau de partage (1 pt).**

| | Total | Groupe (85 %) | PNC (15 %) |
|---|---:|---:|---:|
| Capital | 2 000 000 | 1 700 000 | 300 000 |
| Réserves retraitées | 3 212 500 | 2 730 625 | 481 875 |
| Résultat retraité | 707 500 | 601 375 | 106 125 |
| **Capitaux propres retraités** | **5 920 000** | **5 032 000** | **888 000** |
| Élimination des titres | | – 1 700 000 | |
| **Réserves consolidées du groupe / PNC** | | **2 730 625** (réserves) + **601 375** (résultat) | **781 875** (réserves) + **106 125** (résultat) = **888 000** |

BOISERAND a été créée par CARVALDIN, qui a souscrit ses actions au pair : les titres (1 700 000 €) égalent sa quote-part du capital, **aucun goodwill**.

**C11 – Bilan, 31/12/2026 – Élimination des titres BOISERAND et partage (85 / 15)** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.BOISERAND | Capital BOISERAND | 2 000 000 | |
| RSV.BOISERAND | Réserves BOISERAND retraitées | 3 212 500 | |
| RST.BOISERAND | Résultat BOISERAND retraité | 707 500 | |
| 261.CARVALDIN | Titres BOISERAND | | 1 700 000 |
| RSV_G | Réserves consolidées - part du groupe (85 % × 5 212 500 – 1 700 000) | | 2 730 625 |
| RST_G | Résultat consolidé - part du groupe (85 % × 707 500) | | 601 375 |
| RSV_M | PNC - réserves (15 % × 5 212 500) | | 781 875 |
| RST_M | PNC - résultat (15 % × 707 500) | | 106 125 |

**Erreurs fréquentes** : dérogatoires laissés dans les capitaux propres partagés ; marge sur TERRAVEINE oubliée ou imputée à CARVALDIN ; dividende versé à CARVALDIN ajouté aux réserves de BOISERAND (`JUR-G04`).

### 1.11 b Partage des capitaux propres de LAMBREVAL (2,5 pts)

**Capitaux propres retraités (0,5 pt)** : réserves 3 500 000 + 780 000 (écarts nets à l'acquisition) = **4 280 000 €** ; résultat 900 000 – 210 000 = **690 000 €** ; total avec le capital : **6 470 000 €**. Les ventes à CARVALDIN, éliminées sans marge, ne modifient pas le résultat.

**Tableau de partage (1 pt).**

| | Total | Groupe (70 %) | PNC (30 %) |
|---|---:|---:|---:|
| Capital | 1 500 000 | 1 050 000 | 450 000 |
| Réserves retraitées (écarts d'évaluation nets compris) | 4 280 000 | 2 996 000 | 1 284 000 |
| Résultat retraité | 690 000 | 483 000 | 207 000 |
| **Capitaux propres retraités** | **6 470 000** | **4 529 000** | **1 941 000** |
| Élimination des titres (5 600 000 + 400 000) | | – 6 000 000 | |
| Goodwill partiel | | + 1 954 000 | – |
| **Réserves consolidées du groupe / PNC** | | **0** (réserves) + **483 000** (résultat) | **1 734 000** (réserves) + **207 000** (résultat) = **1 941 000** |

Contrôles : acquise le 01/01/2026, LAMBREVAL n'a encore accumulé aucune réserve depuis l'entrée dans le groupe : les réserves du groupe sont nulles ; les PNC égalent leur quote-part de l'actif net à l'acquisition (1 734 000 €) plus leur part du résultat retraité de 2026 (207 000 €), sans goodwill (option du goodwill partiel).

**C12 – Bilan, 31/12/2026 – Élimination des titres LAMBREVAL, goodwill partiel et partage (70 / 30)** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.LAMBREVAL | Capital LAMBREVAL | 1 500 000 | |
| RSV.LAMBREVAL | Réserves LAMBREVAL retraitées | 4 280 000 | |
| RST.LAMBREVAL | Résultat LAMBREVAL retraité | 690 000 | |
| EA | Goodwill partiel | 1 954 000 | |
| 261.CARVALDIN | Titres LAMBREVAL (5 600 000 + 400 000) | | 6 000 000 |
| RST_G | Résultat consolidé - part du groupe (70 % × 690 000) | | 483 000 |
| RSV_M | PNC - réserves (30 % × 5 780 000) | | 1 734 000 |
| RST_M | PNC - résultat (30 % × 690 000) | | 207 000 |

**Erreurs fréquentes** : titres éliminés pour 5 600 000 € seulement ; part des PNC dans un goodwill complet ajoutée ; résultat de LAMBREVAL partagé avant amortissement des écarts (`JUR-G03`, `JUR-G04`).

### 1.11 c Mise en équivalence de TERRAVEINE et de PALISSANDE (2 pts)

**TERRAVEINE (0,75 pt).** Capitaux propres au 31/12/2026, après la distribution de 2026 : 2 400 000 € ; comptes retenus sans retraitement (manuel, point 2) ; création et souscription au pair : aucun écart.
- Titres mis en équivalence : 40 % × 2 400 000 = **960 000 €** avant l'élimination de la marge (1.9 a), soit **920 000 €** après ;
- quote-part du résultat de 2026 : 40 % × 300 000 = **120 000 €** ;
- réserves consolidées : 40 % × 2 100 000 – 400 000 = **440 000 €**.

**PALISSANDE (0,75 pt).** Goodwill compris dans la valeur des titres, non amorti [V IAS 28 § 32 a) ; F03 § 36 ; F05 § 4] : 360 000 – 30 % × 1 000 000 = **60 000 €** ; aucun indice de perte de valeur.
- Titres mis en équivalence : 30 % × 1 800 000 + 60 000 = **600 000 €** (à 38 %, on aurait obtenu 744 000 €, calcul écarté par la rupture de chaîne) ;
- quote-part du résultat de 2026 : 30 % × 250 000 = **75 000 €** ;
- réserves consolidées : 30 % × (1 550 000 – 1 000 000) = **165 000 €**, soit 30 % × 1 550 000 – 360 000 + 60 000.

**C13, C14 – Bilan** et **C13R, C14R – Compte de résultat** (0,5 pt)

| Écriture | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| C13 (bilan) | TME | Titres mis en équivalence TERRAVEINE (40 % × 2 400 000) | 960 000 | |
| | 261.CARVALDIN | Titres de participation TERRAVEINE | | 400 000 |
| | RSV_G | Réserves consolidées - part du groupe | | 440 000 |
| | RST_G | Résultat consolidé - part du groupe | | 120 000 |
| C13R (compte de résultat) | RES_CR | Résultat | 120 000 | |
| | QP_MEE | Quote-part du résultat net des entreprises associées | | 120 000 |
| C14 (bilan) | TME | Titres mis en équivalence PALISSANDE (goodwill compris) | 600 000 | |
| | 261.CARVALDIN | Titres de participation PALISSANDE | | 360 000 |
| | RSV_G | Réserves consolidées - part du groupe | | 165 000 |
| | RST_G | Résultat consolidé - part du groupe | | 75 000 |
| C14R (compte de résultat) | RES_CR | Résultat | 75 000 | |
| | QP_MEE | Quote-part du résultat net des entreprises associées | | 75 000 |

**Erreurs fréquentes** : goodwill de PALISSANDE oublié dans la valeur des titres ou amorti ; quote-part calculée à 38 % ; PNC constatées sur une entreprise associée (`JUR-G03`).

### 1.11 d Capitaux propres consolidés au 31/12/2026 (2,5 pts)

**CARVALDIN retraitée (0,5 pt)** : réserves 20 600 000 + 310 000 (dividendes reçus, C8) = **20 910 000 €** ; résultat 3 450 000 – 310 000 (C8) – 24 953 (location, C2) + 36 000 (OPCVM, C4) – 120 000 (complément de prix, C9) = **3 031 047 €**. La réserve de juste valeur de VISIABRI (90 000 €) est présentée à part (autres éléments du résultat global cumulés).

**Tableau (1,5 pt).**

| Société | Réserves consolidées | Résultat part du groupe | PNC | dont résultat des PNC |
|---|---:|---:|---:|---:|
| CARVALDIN (retraitée) | 20 910 000 | 3 031 047 | – | – |
| BOISERAND | 2 730 625 | 601 375 | 888 000 | 106 125 |
| LAMBREVAL (goodwill compris) | 0 | 483 000 | 1 941 000 | 207 000 |
| TERRAVEINE | 440 000 | 120 000 | – | – |
| PALISSANDE | 165 000 | 75 000 | – | – |
| **Total** | **24 245 625** | **4 310 422** | **2 829 000** | **313 125** |

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital (celui de CARVALDIN) | 12 000 000 |
| Réserves consolidées | 24 245 625 |
| Résultat attribuable aux propriétaires de CARVALDIN | 4 310 422 |
| Autres éléments du résultat global cumulés (réserve de juste valeur de VISIABRI) | 90 000 |
| **Capitaux propres attribuables aux propriétaires de CARVALDIN** | **40 646 047** |
| Participations ne donnant pas le contrôle (dont résultat 313 125) | 2 829 000 |
| **Total des capitaux propres** | **43 475 047** |

Résultat net de l'ensemble consolidé : 4 310 422 + 313 125 = **4 623 547 €**.

**Contrôle (0,5 pt).** Capitaux propres individuels (36 050 000 + 6 000 000 + 5 900 000 = 47 950 000) – impôt différé des dérogatoires (50 000) – location nette (24 953) + VISIABRI nette (90 000) + OPCVM (36 000) – complément de prix (520 000) – titres (1 700 000 + 5 600 000 + 400 000 + 360 000 = 8 060 000) + titres mis en équivalence (960 000 + 600 000) – marge nette (30 000) + bâtiment net d'impôt (760 000 × 75 % = 570 000) + goodwill (1 954 000) = **43 475 047 €**. Résultat : résultats individuels 5 050 000 – 310 000 + 37 500 – 30 000 – 24 953 + 36 000 – 120 000 – 210 000 + 195 000 (quotes-parts) = **4 623 547 €**.

**Réponses tolérées** : réserve de juste valeur incluse dans les réserves consolidées si elle est identifiée ; présentation des titres mis en équivalence pour 920 000 € avec la marge imputée sur la ligne de TERRAVEINE, si les totaux sont identiques.

**Erreurs fréquentes** : capital des filiales ajouté à celui de la mère ; PNC comprises dans les capitaux propres attribuables aux propriétaires ; goodwill oublié dans les réserves ; réserve de VISIABRI partagée avec des PNC (`JUR-G01`, `JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 b), B94 | Élimination des titres, partage, PNC dans les capitaux propres | [V] | F05 § 3 ; F03 § 21.2 |
| IAS 28 § 10, 32 a) ; IAS 1 § 82 | Mise en équivalence, goodwill inclus et non amorti, quote-part de résultat | [V] | F05 § 4 ; F03 § 36 ; F14 § 2.3 |

---

### 1.12 a Information sectorielle (3 pts)

**Champ et définition (1 pt).**
- IFRS 8 s'applique aux états financiers consolidés d'un groupe dont les instruments de capitaux propres ou de dette sont **négociés sur un marché public** : c'est le cas de CARVALDIN (Euronext Paris) [V IFRS 8 § 2 b) ; F14 § 6] (0,5 pt).
- Un **secteur opérationnel** est une composante qui exerce des activités dont elle peut tirer des produits et supporter des charges, dont les résultats sont **régulièrement examinés par le principal décideur opérationnel** pour décider de l'affectation des ressources et évaluer la performance, et pour laquelle une information financière distincte est disponible ; le principal décideur est une fonction, ici le comité de direction (« approche de la direction ») [V IFRS 8 § 5, 7] (0,5 pt). Les quatre activités de l'annexe 1.11 sont des secteurs opérationnels.

**Secteurs à présenter (1,5 pt).** Seuils de 10 % [V IFRS 8 § 13 ; F14 § 16] :

| Secteur | Produits internes et externes (seuil 9,2 M€ = 10 % × 92,0) | Résultat (seuil 0,81 M€ = 10 % × 8,1) | Actifs (seuil 8,4 M€ = 10 % × 84,0) | À présenter ? |
|---|---:|---:|---:|---|
| Abris de jardin | 48,0 (52,2 %) | 4,1 | 38,0 | Oui |
| Carports et garages | 26,0 (28,3 %) | 2,9 | 30,0 | Oui |
| Bois de terrasse et sciage | 15,0 (16,3 %) | 0,9 | 14,0 | Oui |
| Pièces et accessoires en ligne | 3,0 (3,3 %) | 0,2 | 2,0 | Non : « autres secteurs » |

- Les produits du secteur « Bois de terrasse et sciage » comprennent ses ventes aux autres secteurs (6,0 M€) : c'est en les comptant qu'il dépasse le seuil des produits ; il dépasse aussi ceux du résultat et des actifs (1 pt).
- **Test des 75 %** : produits externes des trois secteurs présentés = 48,0 + 26,0 + 9,0 = 83,0 M€, soit 83,0 / 86,0 = **96,5 %** du chiffre d'affaires consolidé, au moins 75 % : aucun secteur supplémentaire n'est à présenter ; la vente en ligne figure dans « autres secteurs », distincte des éléments de rapprochement [V IFRS 8 § 15, 16] (0,5 pt).

**Informations à fournir (0,5 pt)** [V IFRS 8 § 22, 23, 25, 27, 28 ; F14 § 6, § 16] : facteurs d'identification des secteurs et types de produits ; pour chaque secteur, le résultat examiné par le comité, les produits des clients externes et des autres secteurs, les actifs (fournis au comité), et les autres éléments compris dans l'indicateur (amortissements, par exemple) ; montants tels que présentés au décideur, avec la convention des ventes entre secteurs ; **rapprochements** avec le chiffre d'affaires consolidé (92,0 – 6,0 de ventes entre secteurs = 86,0 M€), le résultat consolidé avant impôt et les actifs consolidés ; informations par produits, zones géographiques et clients importants.

**Réponses tolérées** : présentation volontaire du secteur de vente en ligne, si le candidat indique qu'elle n'est pas obligatoire ; seuil des produits calculé sur 86,0 M€ si la conclusion est la même (0,25 pt perdu).

**Erreurs fréquentes** : seuil des produits appliqué aux seuls produits externes (le secteur du bois, à 9,0 M€, ne franchirait plus ce seuil, même s'il reste à présenter par son résultat et ses actifs) ; secteurs définis par sociétés et non selon l'organisation suivie par le comité ; information sectorielle présentée comme facultative pour une société cotée (`JUR-F07`).

### 1.12 b État du résultat net et des autres éléments du résultat global de 2026 (2,5 pts)

**Extrait (2 pts : résultat net et sa répartition 0,5 ; OCI non recyclables et impôt 0,75 ; résultat global et sa répartition 0,75)** [V IAS 1 § 81A, 81B, 82A, 90, 91 ; F14 § 2.3]

| Groupe CARVALDIN – exercice 2026 (en euros) | Montant |
|---|---:|
| **Résultat net de l'ensemble consolidé** | **4 623 547** |
| *dont attribuable aux propriétaires de CARVALDIN* | *4 310 422* |
| *dont attribuable aux participations ne donnant pas le contrôle* | *313 125* |
| Éléments qui ne seront pas reclassés en résultat net : variation de juste valeur des titres de capitaux propres à la juste valeur par OCI (VISIABRI) | 120 000 |
| Impôt sur ces éléments | – 30 000 |
| Éléments qui seront reclassés ultérieurement en résultat net | – |
| **Total des autres éléments du résultat global, nets d'impôt** | **90 000** |
| **Résultat global de l'exercice** | **4 713 547** |
| *dont attribuable aux propriétaires de CARVALDIN* | *4 400 422* |
| *dont attribuable aux participations ne donnant pas le contrôle* | *313 125* |

**Commentaire (0,5 pt).** Les OCI de VISIABRI sont classés parmi les éléments **non recyclables** : la plus-value ne passera jamais en résultat, même à la cession [V IFRS 9 B5.7.1 ; F14 § 2.3] ; ils reviennent en totalité aux propriétaires de CARVALDIN, qui détient seule les titres. La variation de juste valeur de l'OPCVM et celle du complément de prix figurent dans le résultat net, non dans les OCI. Aucune entreprise associée n'a d'OCI.

**Réponses tolérées** : OCI présentés nets d'impôt sur une seule ligne avec l'impôt indiqué à part ; présentation en deux états (état du résultat net, puis état du résultat global commençant par le résultat net).

**Erreurs fréquentes** : OCI de VISIABRI classés parmi les éléments recyclables ; plus-value de l'OPCVM présentée en OCI ; résultat global attribué en partie aux PNC au titre de VISIABRI (`JUR-F07`, `JUR-G08`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 8 § 2 b), 5, 7, 13, 15, 16, 22, 23, 25, 27, 28 | Champ, définition, seuils, 75 %, informations, rapprochements | [V] | F14 § 6, § 16 |
| IAS 1 § 81A, 81B, 82A, 90, 91 ; IFRS 9 B5.7.1 | Totaux, attribution, OCI non recyclables, impôt | [V] | F14 § 2.3 ; F04 R11 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification et modalités, différences avec la cession des fonds suivie de la liquidation, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2,5 |
| 2.2 Régime de faveur : conditions, effets pour MAVÉRINE et ses associés, engagements des bénéficiaires, déficits | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 4 |
| 2.3 a) Valeurs unitaires, actions émises, parités, attribution, équité, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3,5 |
| 2.3 b) Soulte, contrainte légale, adaptation | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 1,5 |
| 2.4 Contrôle, sens et mode d'évaluation de chaque apport | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.5 Composition des apports, frais de premier établissement, provision pour impôts, fonds commerciaux, augmentations de capital et primes | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 4,5 |
| 2.6 Écritures de base chez MAVÉRINE, GERVOLLE et LORANCIN | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 4 |
| 2.7 Frais de scission, créance réciproque, autres écritures complémentaires | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 1,5 |
| 2.8 Note à M. ROUSSAND | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 1,5 |
| **Total** | | **25** |

---

### 2.1 Qualification, différences avec la solution de Mme ROUSSAND, référentiel (2,5 pts)

**Qualification et modalités (1,25 pt).** MAVÉRINE transmet **la totalité de son patrimoine**, réparti en deux branches, à **deux sociétés existantes**, et disparaît : c'est une **scission** (totale) [V C. com. L. 236-18, al. 1, relu le 21/12/2026 ; PCG art. 710-2, F01 § 1]. Les règles de la fusion lui sont applicables [V L. 236-19, F01 § 6] :
- **transmission universelle du patrimoine** : GERVOLLE reçoit, dans l'état où ils se trouvent le 1er avril 2027, tous les actifs et passifs de l'atelier des quenelles et des sauces, y compris l'emprunt, les dettes et la créance de 70 000 € sur elle-même ; LORANCIN reçoit tous ceux de l'atelier des pâtes fraîches et des ravioles [V L. 236-3, I, F01 § 1] ;
- **dissolution sans liquidation** de MAVÉRINE : aucun bien n'est vendu, aucune dette n'est payée par elle, aucun partage n'a lieu ;
- **rémunération des associés de MAVÉRINE** : GERVOLLE et LORANCIN **augmentent leur capital** et remettent les actions nouvelles directement à M. et Mme ROUSSAND, qui deviennent associés des deux bénéficiaires ; une soulte en espèces, limitée à 10 % de la valeur nominale des actions attribuées, peut compléter la rémunération [V L. 236-18, al. 3, F01 § 4]. L'opération donne donc lieu à un **échange de titres**.

**Différences avec la cession des deux fonds suivie de la liquidation (1 pt)**

| | Scission (projet de traité) | Cession des fonds puis liquidation (Mme ROUSSAND) |
|---|---|---|
| MAVÉRINE | Dissoute sans liquidation ; ne reçoit rien | Encaisse le prix (5 070 000 € au total), paie ses dettes, puis est dissoute et liquidée |
| Imposition de MAVÉRINE | Plus-values non imposées sous le régime de faveur (2.2) | Plus-values de cession imposées à l'IS (25 %), le régime de faveur étant réservé aux restructurations |
| Associés | Reçoivent des actions GERVOLLE et LORANCIN et une soulte ; échange non imposé l'année de l'échange, sauf à concurrence de la soulte (2.2) | Reçoivent en numéraire le boni de liquidation, après l'impôt payé par MAVÉRINE ; plus aucun lien avec les deux activités |
| GERVOLLE et LORANCIN | Ne décaissent rien (hors la soulte de 30 000 € de LORANCIN) ; émettent des actions et accueillent deux associés minoritaires | Paient le prix en numéraire, à financer par emprunt ; leur actionnariat est inchangé ; elles n'achètent que les éléments désignés dans l'acte |
| Déficits de 360 000 € | Transférables à LORANCIN sur agrément (2.2 c) | Imputables par MAVÉRINE sur ses plus-values de cession, dans les limites du droit commun ; aucun transfert aux acquéreurs |

**Référentiel (0,25 pt).** L'enregistrement de l'opération dans les comptes individuels des trois sociétés relève du **PCG** (règlement ANC n° 2014-03 modifié), dont le **titre VII** fixe les valeurs d'inscription des apports [V art. 710-1 et 720-1, F01 § 1] ; ces règles ne visent pas la détermination de la parité, calculée sur les valeurs d'échange [V art. 740-1, F01 § 1].

Réponse tolérée : un tableau limité aux deux premières lignes et à la situation des associés, si les modalités de la scission sont exactes. Erreurs fréquentes : qualifier l'opération de fusion ou de double apport partiel d'actif (MAVÉRINE ne reçoit aucune action) ; écrire que MAVÉRINE est liquidée [JUR-F06].

---

### 2.2 Régime fiscal (4 pts)

**a) Conditions du régime de faveur et appréciation (1,25 pt)**
- Les trois sociétés sont passibles de l'impôt sur les sociétés [V CGI art. 210 C-1, F02 § 1].
- Le régime de l'art. 210 A s'applique **de plein droit** à la scission d'une société qui comporte **au moins deux branches complètes d'activité**, chaque bénéficiaire recevant une ou plusieurs de ces branches [V CGI art. 210 B-1, al. 2, relu le 21/12/2026, F02 § 1]. Une branche complète est un ensemble capable de fonctionner par ses propres moyens : chaque atelier a ses installations, son responsable, son personnel (31 et 14 personnes), ses fournisseurs et ses clients ; la comptabilité et la paie sont facturées séparément à chacun [V BOI-IS-FUS-20-20 § 10, 60 et 80, F02 § 1]. Tout le patrimoine de MAVÉRINE est réparti entre les deux branches, sans patrimoine étranger à l'exploitation [V BOI-IS-FUS-20-30-10 § 100 et 120, F02 § 1]. Le régime s'applique **globalement** à l'ensemble des apports : les deux bénéficiaires doivent en respecter les prescriptions [V même BOI § 10].
- La définition fiscale de la scission exige une attribution des titres aux associés **proportionnellement à leurs droits dans le capital** et une soulte au plus égale à 10 % de la valeur nominale des titres attribués [V CGI art. 210-0 A, I, 2°, F02 § 1] : M. et Mme ROUSSAND reçoivent les mêmes actions par action MAVÉRINE, et la soulte (30 000 €) est inférieure au plafond (45 000 €, 2.3 b). Le motif économique (transmission de deux activités à des entreprises de leur métier, sans successeur familial) écarte la présomption de fraude [V 210-0 A, III, F02 § 1].
- Conclusion : les conditions sont remplies. Les associés n'ont **aucun engagement de conservation** à prendre, cet engagement n'existant que pour une scission sur agrément [V 210 B-3, F02 § 1].

**b) Effets pour MAVÉRINE et ses associés, engagements des bénéficiaires (1,5 pt)**

*MAVÉRINE (0,5 pt).* Les plus-values sur les éléments transmis ne sont **pas soumises à l'IS** [V CGI art. 210 A-1, F02 § 2] : 1 440 000 € sur l'atelier des quenelles et 730 000 € sur celui des pâtes, soit **2 170 000 €** (2.6), déduits extra-comptablement. Le résultat du premier trimestre (80 000 €) entre dans le dernier résultat imposable de MAVÉRINE quel que soit le régime ; il est absorbé par les déficits antérieurs, si bien qu'aucun IS n'est dû [V BOI-IS-FUS-10-20-30 § 210, F02 § 2 ; 209 I, F02 § 3]. MAVÉRINE n'a ni provision ni subvention dont l'imposition serait différée.

*Associés (0,25 pt).* L'échange des actions MAVÉRINE contre des actions des bénéficiaires n'est pas imposé au titre de l'année de l'échange ; la soulte, au plus égale à 10 % du nominal des titres reçus, rend la plus-value imposable à concurrence de son montant, soit au plus **16 500 €** pour M. ROUSSAND et **13 500 €** pour Mme ROUSSAND (la plus-value, non chiffrable faute du prix de revient des actions, est très probablement supérieure) [V CGI art. 150-0 B, al. 1 et 3, relu le 21/12/2026, F02 § 2 quater].

*Engagements des bénéficiaires (0,75 pt).* Le traité précise ceux que prend chacune [V BOI-IS-FUS-20-30-10 § 20 ; CGI 210 A-3, F02 § 4] :
- **GERVOLLE** réintègre dans ses résultats imposables la plus-value sur le bâtiment, bien amortissable [V 210 A-3 d] : la plus-value sur les constructions représente 100 % de la plus-value nette sur les biens amortissables (le matériel est repris à sa valeur nette), au-delà du seuil de 90 % ; la réintégration se fait donc sur la durée moyenne pondérée d'amortissement des constructions, 25 ans : 400 000 / 25 = **16 000 € par an** [V 210 A-3 d ; BOI-IS-FUS-10-20-40-20 § 100 et 110, F02 § 2 et § 4 d]. Elle amortit le bâtiment sur sa valeur d'apport (1 300 000 €). Pour le terrain, la plus-value future sera calculée d'après sa valeur fiscale chez MAVÉRINE, 250 000 € [V 210 A-3 c] ;
- **les deux bénéficiaires** calculeront la plus-value future sur leur fonds commercial, non amorti, d'après sa valeur fiscale chez MAVÉRINE, nulle pour un fonds créé par elle [V 210 A-3 c et d, al. 2, F02 § 4 d] ; elles reprennent les stocks pour une valeur égale à leur valeur fiscale [V 210 A-3 e]. LORANCIN ne reçoit aucune plus-value sur des biens amortissables (matériel et agencements repris à leur valeur nette).

**c) Déficits de MAVÉRINE (1,25 pt)**
- En cas de scission placée sous le régime de l'art. 210 A, les déficits antérieurs de la société scindée sont transférés **sous réserve d'un agrément**, et **les déficits transférés sont ceux afférents à la branche d'activité apportée** [V CGI art. 209 II-1, al. 1 et 2, relu le 21/12/2026, F02 § 3]. Les 360 000 € proviennent en totalité de l'atelier des pâtes fraîches, selon la comptabilité analytique, qui sert précisément à établir l'origine des déficits [V BOI-SJ-AGR-20-30-10-10 § 150, F02 § 3] : seule **LORANCIN** peut les recevoir ; **GERVOLLE n'en reçoit aucun**.
- La dispense d'agrément prévue pour les transferts inférieurs à 200 000 € **ne s'applique pas** à une scission [V 209 II-2, dernier alinéa, F02 § 3] : l'agrément est nécessaire quel que soit le montant.
- Conditions de l'agrément [V 209 II-1, a à d, F02 § 3], remplies d'après l'annexe 2.5 : opération justifiée économiquement et motivée principalement par d'autres raisons que fiscales (a) ; aucun changement significatif de l'activité depuis 2023 (locaux, produits, clientèle, effectif et équipements stables) (b) ; poursuite de l'activité par LORANCIN pendant au moins trois ans à compter de la réalisation, sans changement significatif, engagement souscrit dans la demande (LORANCIN prévoit cinq ans) (c) ; déficits issus d'une activité industrielle, non de la gestion d'un patrimoine (d).
- **Démarche** : la demande d'agrément doit être déposée **avant la réalisation** de l'opération, soit avant le 1er avril 2027, sous peine de forclusion [V CGI 1649 nonies, I ; BOI-SJ-AGR-20-30-10-10 § 250, F02 § 3] ; elle est établie par la société bénéficiaire, LORANCIN, et contresignée par le représentant légal de MAVÉRINE [V même BOI § 280, F02 § 3]. Aucune demande n'étant encore déposée, il faut la préparer sans délai.
- Une fois agréés, les déficits s'imputent sur les bénéfices de LORANCIN dans la limite de 1 000 000 € majorée de 50 % du bénéfice qui excède ce montant [V 209 I et II-1, F02 § 3] ; l'économie d'impôt potentielle est de 360 000 × 25 % = 90 000 €. Sans agrément, ils sont **définitivement perdus** à la dissolution de MAVÉRINE ; le régime de faveur de la scission n'en dépend pas [V F02 § 3]. Le non-respect de l'engagement de poursuite entraînerait le retrait de l'agrément et l'exigibilité des impôts économisés [V CGI 1649 nonies A, F02 § 3].

Réponse tolérée : en b), une réintégration présentée sur 15 ans (26 667 € par an) si le candidat écarte expressément la règle des 90 %, les autres éléments étant exacts (0,25 pt retiré). Erreurs fréquentes : exiger un engagement de conservation des titres de la part des associés ; transférer les déficits sans agrément parce qu'ils seraient « inférieurs au seuil », ou les répartir entre les deux bénéficiaires ; oublier que la demande doit précéder la réalisation [JUR-R05].

---

### 2.3 Parités, actions émises, soulte et répartition du capital (5 pts)

Dans une scission, le nombre d'actions émises par chaque bénéficiaire se déduit **directement de la valeur d'échange de la branche qu'elle reçoit** [S guide p. imprimée 163, d'après `programme/perimetre_ue4.yaml`, compétence 1.2.a] ; la parité exprime ensuite ce nombre par action MAVÉRINE [V méthode, F01 § 4].

**a) Valeurs, actions émises, parités, équité et répartition (3,5 pts)**

*Valeurs unitaires (0,75 pt)*

| | GERVOLLE | LORANCIN |
|---|---:|---:|
| Valeur unitaire de la bénéficiaire | 9 000 000 / 20 000 = **450,00 €** | 6 000 000 / 15 000 = **400,00 €** |
| Valeur de la branche reçue par action MAVÉRINE | 3 240 000 / 8 000 = **405,00 €** | 1 830 000 / 8 000 = **228,75 €** |

*Actions émises et parités (1 pt)*
- **GERVOLLE** : 3 240 000 / 450 = **7 200 actions**, soit 7 200 / 8 000 = **9 actions GERVOLLE pour 10 actions MAVÉRINE** (405 / 450 = 9/10) : la parité du projet est exacte, sans soulte.
- **LORANCIN** : la valeur de la branche correspondrait à 1 830 000 / 400 = 4 575 actions (parité exacte 228,75 / 400 = 183/320). Le projet retient une parité arrondie de **9 actions LORANCIN pour 16 actions MAVÉRINE** : 8 000 × 9 / 16 = **4 500 actions** (1 800 000 €), la différence étant payée en numéraire : 1 830 000 – 1 800 000 = **30 000 €**, soit 3,75 € par action MAVÉRINE (2.3 b).

*Actions remises à chaque associé (0,5 pt)*

| Associé (actions MAVÉRINE) | Actions GERVOLLE (× 9/10) | Actions LORANCIN (× 9/16) | Soulte (× 3,75 €) |
|---|---:|---:|---:|
| M. Jacques ROUSSAND (4 400) | 3 960 | 2 475 | 16 500 |
| Mme Claire ROUSSAND (3 600) | 3 240 | 2 025 | 13 500 |
| **Total** | **7 200** | **4 500** | **30 000** |

Les nombres d'actions sont entiers : aucun rompu.

*Équité (0,5 pt).* Une action MAVÉRINE vaut (3 240 000 + 1 830 000) / 8 000 = **633,75 €**. Son détenteur reçoit 0,9 × 450 + 0,5625 × 400 + 3,75 = 405 + 225 + 3,75 = **633,75 €** : l'échange est équitable. Les valeurs unitaires des bénéficiaires sont inchangées après l'opération : GERVOLLE (9 000 000 + 3 240 000) / 27 200 = 450 € ; LORANCIN (6 000 000 + 1 830 000 – 30 000) / 19 500 = 400 € ; leurs associés actuels ne perdent rien.

*Répartition du capital après l'opération et conséquences (0,75 pt)*

| GERVOLLE (27 200 actions) | Actions | % | | LORANCIN (19 500 actions) | Actions | % |
|---|---:|---:|---|---|---:|---:|
| Famille GERVOLLE | 20 000 | 73,53 % | | SORNAVEL Capital | 12 000 | 61,54 % |
| M. Jacques ROUSSAND | 3 960 | 14,56 % | | Mme Sophie LORANCIN | 3 000 | 15,38 % |
| Mme Claire ROUSSAND | 3 240 | 11,91 % | | M. Jacques ROUSSAND | 2 475 | 12,69 % |
| | | | | Mme Claire ROUSSAND | 2 025 | 10,38 % |

Avant l'opération, M. ROUSSAND contrôlait MAVÉRINE (55 %). Après, la famille ROUSSAND détient 26,47 % de GERVOLLE et 23,08 % de LORANCIN : **minoritaire dans chacune**, sans accord entre associés, elle ne peut ni nommer le président ni s'opposer aux décisions prises à la majorité. M. ROUSSAND perd le contrôle de l'outil familial ; Mme ROUSSAND détient des actions de deux sociétés non cotées, dont la revente dépendra d'un acquéreur.

**b) Soulte et contrainte légale (1,5 pt)**
- **Montant (0,5 pt)** : 30 000 € au total, soit 16 500 € pour M. ROUSSAND et 13 500 € pour Mme ROUSSAND (tableau ci-dessus).
- **Contrainte légale (0,5 pt)** : la soulte ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-18, al. 3, F01 § 4] : 10 % × 4 500 × 100 = **45 000 €** ; 30 000 € ≤ 45 000 € : la soulte est **légale**. Elle respecte aussi la limite de la définition fiscale de la scission [V CGI art. 210-0 A, I, 2°, F02 § 1] et celle de l'échange en sursis des associés [V CGI art. 150-0 B, al. 3, F02 § 2 quater].
- **Adaptation si le plafond était dépassé (0,5 pt)** : augmenter le nombre d'actions émises pour réduire la soulte, jusqu'à la parité exacte (4 575 actions, 183 pour 320, sans soulte) ; ne pas réduire la soulte sans émettre d'actions supplémentaires, ce qui rendrait l'échange inéquitable pour M. et Mme ROUSSAND et exposerait l'opération à la perte du régime de faveur [V BOI-IS-FUS-30-20 § 20 et 30, F02 § 1].

Réponse tolérée : la parité de LORANCIN présentée comme 4 500 / 8 000 sans calcul préalable des 4 575 actions, si la soulte est justifiée par l'égalité des valeurs. Erreurs fréquentes : calculer le plafond sur la valeur réelle des actions (4 500 × 400) ou sur le nominal de toutes les actions de LORANCIN après l'opération ; calculer une parité unique pour les deux bénéficiaires [JUR-R05].

---

### 2.4 Contrôle, sens et mode d'évaluation (2 pts)

**Situation de contrôle (0,75 pt).** Avant l'opération, aucune des trois sociétés ne détient d'actions d'une autre et aucune entité ne les contrôle ensemble : MAVÉRINE est contrôlée par M. ROUSSAND (55 %), GERVOLLE par la famille GERVOLLE (100 %), LORANCIN par SORNAVEL Capital (80 %). Les sociétés sont **sous contrôle distinct** [V PCG art. 741-1, F01 § 2.1].

**Sens de chaque apport (1 pt).** On compare la position de l'actionnaire principal de chaque bénéficiaire avant et après l'opération [V art. 742-1 et 742-2 ; méthode du corrigé du sujet zéro, F01 § 2.2] :
- **apport à GERVOLLE** : la famille GERVOLLE passe de 100 % à 73,53 % et garde le contrôle ; les associés de MAVÉRINE perdent le contrôle de l'atelier des quenelles et ne prennent pas celui de GERVOLLE (26,47 %) : opération **à l'endroit** ;
- **apport à LORANCIN** : SORNAVEL Capital passe de 80 % à 61,54 % et garde le contrôle ; la famille ROUSSAND n'obtient que 23,08 % : opération **à l'endroit**.

**Mode d'évaluation (0,25 pt).** Contrôle distinct et opération à l'endroit : les deux apports sont évalués à la **valeur réelle** [V art. 743-1, tableau, cas (4), F01 § 2.3]. L'exception de l'actif net comptable insuffisant ne se pose pas, puisqu'elle ne concerne que les apports qui seraient évalués à la valeur comptable [V art. 743-3, F01 § 2.4].

Erreurs fréquentes : apprécier le sens sur la seule taille des sociétés ; conclure à un contrôle commun parce que les associés de MAVÉRINE deviennent associés des bénéficiaires [JUR-R05].

---

### 2.5 Composition des apports, provision pour impôts, fonds commerciaux, augmentations de capital et primes (4,5 pts)

En valeur réelle, le traité retient la valeur réelle de chaque élément identifié, y compris les impôts différés passifs qui ne figurent pas au bilan de MAVÉRINE ; l'écart positif avec la valeur globale de l'apport est un **fonds commercial** [V art. 744-1, F01 § 3.1 et 3.3].

**Frais de premier établissement (0,5 pt).** Ce sont des **actifs fictifs** : sans valeur réelle, ils ne sont pas repris dans l'apport et l'actif net identifié de l'atelier des pâtes est diminué de leur valeur nette, 40 000 € [V méthode du corrigé du sujet zéro, F01 § 3.3]. Déjà déduits fiscalement en 2023 (valeur fiscale nulle), ils ne donnent lieu à aucun impôt différé (annexe 2.3).

**Provision pour impôts (0,75 pt).** Impôt différé de 25 % sur la plus-value du seul bien amortissable dont la valeur réelle diffère de la valeur nette, que GERVOLLE réintégrera (2.2 b) : bâtiment 1 300 000 – 900 000 = 400 000 € ; **provision pour impôts : 400 000 × 25 % = 100 000 €** [V F01 § 3.3, F02 § 6]. Aucun impôt différé sur le terrain (+ 100 000 €, aucune cession envisagée), sur les fonds commerciaux ni sur les frais neutralisés (hypothèses de l'annexe 2.3). L'atelier des pâtes ne porte aucune provision pour impôts.

**Composition des apports (2,25 pts : 1,25 pt pour l'atelier des quenelles, 1 pt pour l'atelier des pâtes)**

| Élément (€) | Atelier des quenelles → GERVOLLE | Atelier des pâtes → LORANCIN |
|---|---:|---:|
| Terrain | 350 000 | – |
| Bâtiment | 1 300 000 | – |
| Agencements de l'atelier loué | – | 180 000 |
| Matériel | 480 000 | 700 000 |
| Matières premières et produits finis | 210 000 | 130 000 |
| Clients | 610 000 | 380 000 |
| Disponibilités | 250 000 | 120 000 |
| Frais de premier établissement | – | 0 (neutralisés) |
| Emprunt | – 500 000 | – 250 000 |
| Fournisseurs | – 240 000 | – 120 000 |
| Dettes fiscales et sociales | – 160 000 | – 80 000 |
| Provision pour impôts | – 100 000 | – |
| **Actif net identifié** | **2 200 000** | **1 060 000** |
| **Fonds commercial** | 3 240 000 – 2 200 000 = **1 040 000** | 1 830 000 – 1 060 000 = **770 000** |
| **Valeur d'apport** | **3 240 000** | **1 830 000** |

Les biens sont inscrits pour leur valeur réelle, sans reprise des valeurs brutes et des amortissements de MAVÉRINE (règle propre à la valeur comptable, F01 § 3.2). La créance de 70 000 € sur GERVOLLE fait partie de l'apport (2.7).

**Augmentations de capital et primes (1 pt)**
- GERVOLLE : augmentation de capital 7 200 × 100 = **720 000 €** ; prime de scission 3 240 000 – 720 000 = **2 520 000 €**, avant l'imputation des frais (2.7).
- LORANCIN : augmentation de capital 4 500 × 100 = **450 000 €** ; prime de scission 1 830 000 – 450 000 – 30 000 (soulte) = **1 350 000 €**.

Réponse tolérée : prime de LORANCIN de 1 380 000 € suivie d'un prélèvement de la soulte sur la prime lors de son versement, si le montant final de 1 350 000 € est atteint. Erreurs fréquentes : garder les frais de premier établissement dans l'apport (fonds commercial de 730 000 €) ; calculer l'impôt différé sur toutes les plus-values, terrain compris (base 500 000 €) ou sur le fonds commercial ; oublier de déduire la soulte de la prime de LORANCIN [JUR-R01].

---

### 2.6 Écritures du 1er avril 2027 (4 pts)

Montants en euros. Le compte 778, les sous-comptes du compte 467 (créance de MAVÉRINE sur chaque bénéficiaire) et du compte 456 (droits de chaque associé) sont des conventions posées par l'annexe 2.4 [V PCG, liste des comptes ; F01 § 9]. Schéma : `gabarits/ecritures_types/02_fusion_valeur_reelle.yaml` pour les bénéficiaires.

**Chez MAVÉRINE (1,5 pt)** : transmission de chaque branche à sa valeur d'apport réelle (S1, S2 : 1 pt), droits des associés (S3 : 0,25 pt), remise des actions et de la soulte (S4 : 0,25 pt).

S1 — Transmission de l'atelier des quenelles et des sauces à GERVOLLE

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 467 | Divers comptes débiteurs – GERVOLLE, apport de l'atelier des quenelles | 3 240 000 | |
| 2813 | Amortissements des constructions | 600 000 | |
| 2815 | Amortissements des installations, matériel et outillage industriels | 620 000 | |
| 164 | Emprunts auprès des établissements de crédit | 500 000 | |
| 401 | Fournisseurs | 240 000 | |
| 43 | Sécurité sociale et autres organismes sociaux | 90 000 | |
| 44 | État et autres collectivités publiques | 70 000 | |
| 211 | Terrains | | 250 000 |
| 2131 | Bâtiments | | 1 500 000 |
| 2154 | Matériels industriels | | 1 100 000 |
| 31 | Matières premières et fournitures | | 90 000 |
| 355 | Produits finis | | 120 000 |
| 411 | Clients (dont GERVOLLE 70 000) | | 610 000 |
| 512 | Banques | | 250 000 |
| 778 | Autres produits exceptionnels – résultat de scission (3 240 000 – 1 800 000) | | 1 440 000 |

S2 — Transmission de l'atelier des pâtes fraîches et des ravioles à LORANCIN

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 467 | Divers comptes débiteurs – LORANCIN, apport de l'atelier des pâtes fraîches | 1 830 000 | |
| 2801 | Amortissements des frais d'établissement | 160 000 | |
| 2818 | Amortissements des autres immobilisations corporelles (agencements) | 120 000 | |
| 2815 | Amortissements des installations, matériel et outillage industriels | 500 000 | |
| 164 | Emprunts auprès des établissements de crédit | 250 000 | |
| 401 | Fournisseurs | 120 000 | |
| 43 | Sécurité sociale et autres organismes sociaux | 50 000 | |
| 44 | État et autres collectivités publiques | 30 000 | |
| 2012 | Frais de premier établissement | | 200 000 |
| 2181 | Installations générales, agencements, aménagements divers | | 300 000 |
| 2154 | Matériels industriels | | 1 200 000 |
| 31 | Matières premières et fournitures | | 50 000 |
| 355 | Produits finis | | 80 000 |
| 411 | Clients | | 380 000 |
| 512 | Banques | | 120 000 |
| 778 | Autres produits exceptionnels – résultat de scission (1 830 000 – 1 100 000) | | 730 000 |

Résultat de scission : 1 440 000 + 730 000 = **2 170 000 €**, non imposable sous le régime de faveur (2.2 b). Les frais de premier établissement sortent pour leur valeur nette de 40 000 €, comprise dans la valeur comptable transmise.

S3 — Droits des associés sur l'actif net transmis

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 101 | Capital | 800 000 | |
| 1061 | Réserve légale | 80 000 | |
| 1068 | Autres réserves | 1 940 000 | |
| 120 | Résultat de l'exercice (80 000 + 2 170 000) | 2 250 000 | |
| 456 | Associés – M. Jacques ROUSSAND (5 070 000 × 55 %) | | 2 788 500 |
| 456 | Associés – Mme Claire ROUSSAND (5 070 000 × 45 %) | | 2 281 500 |

S4 — Remise directe des actions et de la soulte par les bénéficiaires

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 456 | M. Jacques ROUSSAND (3 960 × 450 + 2 475 × 400 + 16 500) | 2 788 500 | |
| 456 | Mme Claire ROUSSAND (3 240 × 450 + 2 025 × 400 + 13 500) | 2 281 500 | |
| 467 | GERVOLLE, apport de l'atelier des quenelles | | 3 240 000 |
| 467 | LORANCIN, apport de l'atelier des pâtes fraîches | | 1 830 000 |

Tous les comptes de MAVÉRINE sont soldés.

**Chez GERVOLLE (1,25 pt)**

S5 — Augmentation de capital (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société | 3 240 000 | |
| 101 | Capital (7 200 × 100) | | 720 000 |
| 1042 | Primes de fusion – prime de scission | | 2 520 000 |

S6 — Réalisation de l'apport à la valeur réelle (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 207 | Fonds commercial | 1 040 000 | |
| 211 | Terrains | 350 000 | |
| 2131 | Bâtiments | 1 300 000 | |
| 2154 | Matériels industriels | 480 000 | |
| 31 | Matières premières et fournitures | 90 000 | |
| 355 | Produits finis | 120 000 | |
| 411 | Clients (dont créance sur GERVOLLE 70 000) | 610 000 | |
| 512 | Banques | 250 000 | |
| 1523 | Provisions pour impôts | | 100 000 |
| 164 | Emprunts auprès des établissements de crédit | | 500 000 |
| 401 | Fournisseurs | | 240 000 |
| 43 | Sécurité sociale et autres organismes sociaux | | 90 000 |
| 44 | État et autres collectivités publiques | | 70 000 |
| 4561 | Associés – Comptes d'apport en société | | 3 240 000 |

**Chez LORANCIN (1,25 pt)**

S7 — Augmentation de capital et soulte versée (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société | 1 830 000 | |
| 101 | Capital (4 500 × 100) | | 450 000 |
| 1042 | Primes de fusion – prime de scission | | 1 350 000 |
| 512 | Banques – soulte versée à M. et Mme ROUSSAND (8 000 × 3,75) | | 30 000 |

S8 — Réalisation de l'apport à la valeur réelle (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 207 | Fonds commercial | 770 000 | |
| 2181 | Installations générales, agencements, aménagements divers | 180 000 | |
| 2154 | Matériels industriels | 700 000 | |
| 31 | Matières premières et fournitures | 50 000 | |
| 355 | Produits finis | 80 000 | |
| 411 | Clients | 380 000 | |
| 512 | Banques | 120 000 | |
| 164 | Emprunts auprès des établissements de crédit | | 250 000 |
| 401 | Fournisseurs | | 120 000 |
| 43 | Sécurité sociale et autres organismes sociaux | | 50 000 |
| 44 | État et autres collectivités publiques | | 30 000 |
| 4561 | Associés – Comptes d'apport en société | | 1 830 000 |

Réponses tolérées : chez MAVÉRINE, une transmission globale des deux branches en une seule écriture, si le résultat de scission est exact ; une présentation qui sort chaque élément pour sa valeur nette ; chez LORANCIN, la soulte inscrite d'abord au compte 468 puis réglée. Erreurs fréquentes : remettre les actions des bénéficiaires à MAVÉRINE (261), comme dans un apport partiel d'actif ; reprendre chez les bénéficiaires les valeurs brutes et les amortissements ; omettre la provision pour impôts ; écritures déséquilibrées [JUR-F03, JUR-F04].

---

### 2.7 Écritures complémentaires (1,5 pt)

**Frais de scission chez GERVOLLE (0,75 pt).** Les frais de fusion et de scission peuvent être inscrits en frais d'établissement ou imputés sur les primes d'émission et de fusion [V PCG art. 212-9, F01 § 7]. GERVOLLE ayant choisi l'imputation, elle s'effectue **nette d'impôt**, l'économie d'impôt étant constatée en diminution de l'IS dû [V avis CU CNC 2000-D, recueil p. 103, F01 § 7] : 60 000 × 75 % = **45 000 €** sur la prime ; 15 000 € d'économie d'impôt. La prime suffit.

S9

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1042 | Primes de fusion – prime de scission (60 000 × 75 %) | 45 000 | |
| 444 | État – Impôts sur les bénéfices (60 000 × 25 %) | 15 000 | |
| 512 | Banques | | 60 000 |

Prime de scission ramenée à 2 520 000 – 45 000 = **2 475 000 €** ; aucune charge au compte de résultat, mais les frais restent déductibles du résultat imposable de 2027 (déduction extra-comptable).

**Créance de MAVÉRINE sur GERVOLLE (0,5 pt).** Avec l'atelier des quenelles, GERVOLLE reçoit la créance de 70 000 € que MAVÉRINE détenait sur elle : elle devient créancière et débitrice de la même obligation, qui s'éteint par **confusion** [V C. civ. art. 1349, F01 § 8]. L'opération prenant effet à sa date de réalisation, il n'y a pas d'autre opération réciproque à neutraliser.

S10

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 401 | Fournisseurs (dette envers MAVÉRINE) | 70 000 | |
| 411 | Clients (créance sur GERVOLLE reçue avec l'apport) | | 70 000 |

**Autres écritures complémentaires (0,25 pt).** Aucune, chez GERVOLLE comme chez LORANCIN : MAVÉRINE n'a ni provision réglementée, ni amortissements dérogatoires, ni subvention d'investissement à reconstituer (annexe 2.2) ; la provision pour impôts fait partie de l'apport (S6) et sera reprise à mesure des réintégrations (16 000 × 25 % = 4 000 € par an).

Erreurs fréquentes : imputer le montant brut des frais (60 000 €) ; laisser la créance et la dette de 70 000 € au bilan de GERVOLLE [JUR-R01].

---

### 2.8 Note à M. ROUSSAND (1,5 pt)

**Objet : capitaux propres des bénéficiaires et enjeux de la scission de MAVÉRINE**

**Capitaux propres juste après l'opération (0,75 pt)**

| Poste (€) | GERVOLLE avant | GERVOLLE après | LORANCIN avant | LORANCIN après |
|---|---:|---:|---:|---:|
| Capital | 2 000 000 | 2 720 000 | 1 500 000 | 1 950 000 |
| Prime de scission | – | 2 475 000 | – | 1 350 000 |
| Réserve légale | 200 000 | 200 000 | 150 000 | 150 000 |
| Autres réserves | 2 650 000 | 2 650 000 | 880 000 | 880 000 |
| Résultat du 1er trimestre 2027 | 150 000 | 150 000 | 70 000 | 70 000 |
| **Total** | **5 000 000** | **8 195 000** | **2 600 000** | **4 400 000** |

Contrôles : GERVOLLE, 5 000 000 + 3 240 000 – 45 000 (frais nets) = 8 195 000 € ; LORANCIN, 2 600 000 + 1 830 000 – 30 000 (soulte) = 4 400 000 €. Les bilans des bénéficiaires accueillent en outre des fonds commerciaux (1 040 000 € et 770 000 €) et, chez GERVOLLE, une provision pour impôts de 100 000 €.

**Enjeux (0,75 pt)**
- *M. et Mme ROUSSAND* : ils échangent le contrôle de MAVÉRINE contre des participations minoritaires dans deux sociétés non cotées (actions d'une valeur de 3 960 × 450 + 2 475 × 400 = 2 772 000 € et soulte de 16 500 € pour M. ROUSSAND ; 2 268 000 € et 13 500 € pour Mme ROUSSAND). Ils ne sont imposés, l'année de l'échange, qu'à concurrence de la soulte ; ils ne décident plus de la conduite des deux activités et leur sortie dépendra d'un acquéreur, ce qui répond mal au souhait de liquidités de Mme ROUSSAND.
- *Créanciers de MAVÉRINE* : leurs créances sont transmises avec la branche à laquelle elles se rattachent ; GERVOLLE (8,2 M€ de capitaux propres) devient débitrice de l'emprunt de 500 000 € et des dettes de l'atelier des quenelles, LORANCIN (4,4 M€) de celles de l'atelier des pâtes ; MAVÉRINE disparaît.
- *Administration fiscale* : le régime de faveur reporte l'imposition des plus-values (2 170 000 €) ; GERVOLLE réintégrera 16 000 € par an pendant 25 ans et calculera les plus-values futures sur le terrain et le fonds commercial d'après leur valeur fiscale chez MAVÉRINE ; LORANCIN ne pourra utiliser les 360 000 € de déficits qu'avec un agrément demandé avant le 1er avril 2027, en s'engageant à poursuivre l'activité pendant trois ans.

Grille de niveaux pour les enjeux : 0 (absence) ; 0,25 (enjeux généraux, non chiffrés) ; 0,5 (deux destinataires traités avec les chiffres du cas) ; 0,75 (trois destinataires, avec les chiffres du cas).

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Première désignation obligatoire dans une SAS ; durée ; mandat de trois exercices écarté | `3.1.b` Nomination et cessation | 2 |
| 3.2 Contrôles périodiques ; formation continue ; assurance | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.3 Honoraires subordonnés à la réduction de marge | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative aux demandes de confirmation des tiers | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile envers une banque ; prescription ; réponse | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif de la certification ; attestation du ratio | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Communication d'une correspondance avec les banques ; refus maintenu | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Emprunts et dettes financières : risques et assertions | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédure analytique des intérêts, procédures, écritures, ratio corrigé | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Incertitude significative sur la continuité ; certification sans réserve | `3.2.e` Portée des opinions | 2,5 |
| 3.11 Norme volontaire : objectifs, structure, EFRAG, ce qu'elle n'impose pas | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Connectivité avec les comptes ; effet de la marge | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Assurance limitée et assurance raisonnable ; conditions d'acceptation | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur la consommation d'énergie et la consommation par tonne | `3.4.b` Démarche | 2,5 |
| 3.15 Impossibilité d'émettre un avis ; comparaison avec l'opinion ; marge | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Pourquoi un commissaire aux comptes, et pour combien d'exercices ? (2 pts)

**Règle (0,5 pt)** : les associés d'une SAS **peuvent** nommer un commissaire aux comptes ; la société est **tenue** d'en désigner au moins un lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils suivants : total du bilan **5 000 000 €**, chiffre d'affaires hors taxes **10 000 000 €**, nombre moyen de salariés **50** [V L. 227-9-1 al. 1-2 ; D. 227-1 ; D. 221-5 al. 1]. Ces seuils valent pour les exercices ouverts à compter du 01/01/2024 [V décret n° 2024-152, art. 4].

**Application (0,5 pt)**

| Clôture | Total du bilan | Chiffre d'affaires HT | Salariés | Critères dépassés |
|---|---:|---:|---:|---:|
| 2024 | 9 300 000 | 9 400 000 | 47 | 1 |
| 2025 | 10 400 000 | 13 100 000 | 89 | 3 |
| 2026 (projet) | 11 200 000 | 14 500 000 | 96 | 3 |

À la clôture de 2024, seul le total du bilan dépasse son seuil : aucune obligation. À la **clôture de 2025**, les trois critères sont dépassés (l'atelier d'Amplepuis a fait passer l'effectif au-delà de 50 et le chiffre d'affaires au-delà de 10 000 000 €) : la désignation devient **obligatoire**. Elle relève des **associés**, qui exercent collectivement, dans les conditions des statuts, les attributions de l'assemblée en matière de nomination des commissaires aux comptes [V L. 227-9 al. 1-2 ; L. 821-40 I] ; ils l'ont décidée en juin 2026 en statuant sur les comptes de 2025. Le cabinet étant une société à plusieurs associés, aucun suppléant n'est requis [V L. 821-40 I al. 3].

**Durée (0,5 pt)** : **six exercices**, de 2026 à 2031 ; les fonctions expirent après la décision des associés qui statue sur les comptes de 2031, donc en 2032 [V L. 821-44 al. 1]. Le mandat va à son terme même si TISSALDE repasse sous les seuils ; elle ne sera plus tenue d'en désigner un que si deux critères ne sont pas dépassés en **2030 et en 2031** [V D. 221-5 al. 2 ; D. 227-1].

**Mandat de trois exercices (0,5 pt)** : la société ne peut limiter le mandat à trois exercices que si la désignation est **volontaire** ou fondée sur les règles du **petit groupe** (tête de groupe qui contrôle des sociétés, ou société contrôlée par une telle tête de groupe) [V L. 821-46 ; L. 821-43 al. 1 et 3]. Ici, la désignation est imposée par le dépassement des seuils, et TISSALDE ne contrôle aucune société ni n'est contrôlée par une holding : la faculté est fermée. Le mandat de trois exercices existe aussi quand des associés représentant **au moins le tiers du capital** demandent la désignation [V L. 227-9-1 dernier al.] ; ce n'est pas la situation de TISSALDE, et le fonds, avec 30 %, n'atteint pas seul ce tiers. La société de son portefeuille relevait sans doute de l'un de ces cas.

**Réponses tolérées**
- La durée exprimée comme « jusqu'à l'assemblée qui statue sur les comptes de 2031 », sans l'année 2032 : points complets.
- L'omission de la demande d'associés représentant le tiers du capital, si L. 821-46 est correctement appliqué : 0,5 pt sur 0,5.

**Erreurs fréquentes**
- Faire naître l'obligation de la clôture de 2026, ou du seul total du bilan de 2024 (`JUR-F07`).
- Admettre un mandat de trois exercices au motif que la désignation est la première ou que la société est une PME (`JUR-A05`).
- Appliquer les anciens seuils en millions d'euros, périmés depuis les exercices ouverts en 2024 (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 227-9, L. 227-9-1, D. 227-1, D. 221-5 ; décret n° 2024-152 art. 4 | Désignation dans une SAS ; seuils ; fin de l'obligation ; application dans le temps | [V] (relus le 21/12/2026) | F09 § 3.3, § 21, § 31, § 45 |
| C. com. L. 821-40, L. 821-43, L. 821-44, L. 821-46 | Organe ; suppléant ; petit groupe ; six exercices ; trois exercices | [V] (relus le 21/12/2026) | F09 § 3.4, § 3.5, § 13 |

### 3.2 Le contrôle annoncé, la formation et l'assurance (1,5 pt)

**Qui contrôle, et quoi (0,75 pt)**
- Les commissaires aux comptes qui n'exercent pas auprès d'entités d'intérêt public sont contrôlés par la **H2A** ou, par délégation, par la **CNCC** [V L. 820-14 ; L. 820-1 II]. Le contrôle a lieu **au moins tous les six ans**, selon les orientations, le cadre et les modalités définis par la H2A [V R. 820-49 I] : un cabinet contrôlé en 2021 doit l'être au plus tard en 2027.
- Il porte sur le **cabinet**, non sur TISSALDE : contrôle fondé sur une **analyse des risques**, portant sur des **missions de certification sélectionnées** (indépendance, conformité aux normes, adéquation des ressources, honoraires), sur le **système de contrôle de qualité** du cabinet et sur les **autres missions et prestations** fournies aux entités certifiées — ici, la vérification des informations sur l'énergie [V R. 820-45 I]. Les dossiers sont conservés six ans et tenus à la disposition des contrôleurs, qui peuvent exiger toutes explications [V R. 820-42, R. 820-46]. TISSALDE peut seulement être interrogée sur la mission [S, F09 § 39].

**Formation (0,5 pt)** : la **formation professionnelle continue** est obligatoire pour les commissaires aux comptes inscrits ; celui qui n'a exercé aucune mission pendant trois ans sans respecter cette obligation suit une **formation particulière** avant d'accepter une mission de certification [V L. 821-24]. La H2A fixe les orientations de la formation continue et veille au respect des obligations ; le suivi peut être délégué à la CNCC [V L. 820-1 I et II].

**Assurance (0,25 pt)** : tout commissaire aux comptes inscrit est couvert par une **assurance** de la responsabilité civile professionnelle ; l'obligation s'applique aussi aux sociétés de commissaires aux comptes, comme ORSANVILLE, sans préjudice de celle de leurs associés [V R. 821-85 ; R. 821-109]. Les montants, fixés par arrêté, ne sont pas attendus.

**Réponses tolérées**
- La mention de la seule H2A, sans la délégation à la CNCC : 0,5 pt sur 0,75.

**Erreurs fréquentes**
- Présenter le contrôle comme une inspection de TISSALDE ou de ses comptes (`JUR-A01`).
- Confondre le contrôle d'activité avec une procédure de sanction ; une sanction n'est envisageable qu'après une procédure distincte devant la commission des sanctions (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 820-1, L. 820-14, R. 820-42, R. 820-45, R. 820-46, R. 820-49 | Autorité ; délégation ; objet ; périodicité ; moyens | [V] (relus le 21/12/2026) | F09 § 3.2, § 20, § 31, § 39 |
| C. com. L. 821-24, R. 821-85, R. 821-109 | Formation continue ; assurance | [V] (relus le 21/12/2026) | F09 § 30, § 38 |

### 3.3 La clause d'honoraires proposée par les banques (1,5 pt)

**Règle (0,5 pt)** : la rémunération du commissaire aux comptes est en rapport avec l'importance des **diligences** à mettre en œuvre ; il ne peut accepter **aucune forme de rémunération proportionnelle ou conditionnelle** [V code de déontologie art. 12 al. 1, art. 13]. Le code s'applique au commissaire aux comptes **quelle que soit la nature des missions ou des prestations** qu'il fournit [V code de déontologie art. 1er II 1°] : l'interdiction vaut pour la vérification des informations sur l'énergie, **prestation** fournie sous lettre de mission [V L. 821-2 IV ; R. 821-195], autant que pour la certification des comptes.

**Analyse (0,5 pt)** : une majoration de 30 % versée seulement si la consommation par tonne publiée permet la réduction de marge est une rémunération **conditionnelle** au résultat de la vérification. Elle donnerait au cabinet un **intérêt personnel** à une conclusion favorable sur la donnée même qu'il vérifie, ce qui compromet son **impartialité** (conclusions fondées sur une analyse objective, sans parti pris) et son **indépendance perçue** par un tiers informé — d'abord par les banques, utilisatrices du rapport [V code de déontologie art. 4, art. 5 I ; A. 821-55 § 03]. Elle rejaillirait sur la certification des comptes, où l'énergie et les intérêts sont en jeu. Aucune mesure de sauvegarde ne rend acceptable une rémunération interdite [V A. 821-55 § 23-30 ; S].

**Ce que fait le cabinet (0,5 pt)** : il **refuse** la clause et en informe TISSALDE et les banques. Ses honoraires restent fixés par la lettre de mission, d'après le budget d'heures (9 000 € pour 60 heures), quelle que soit la conclusion ; si des diligences supplémentaires deviennent nécessaires (gaz d'Amplepuis), leur mode de calcul est convenu avec TISSALDE au moment où elles apparaissent, sans lien avec le résultat [V code de déontologie art. 12 al. 4]. Il vérifie aussi que le montant n'est pas disproportionné aux diligences [V art. 12 al. 3].

**Réponses tolérées**
- Une analyse qui conclut au refus en invoquant l'indépendance, sans citer l'impartialité : 0,25 pt sur 0,5 pour l'analyse.

**Erreurs fréquentes**
- Admettre la clause parce qu'elle concerne une prestation et non la certification (`JUR-A01`).
- Raisonner selon les règles de l'expert-comptable, dont l'exigence d'indépendance n'est pas celle du commissaire aux comptes (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 1er, 4, 5, 12, 13 ; A. 821-55 § 03, § 23-30 | Champ du code ; impartialité ; indépendance ; honoraires ; rémunération conditionnelle | [V] (art. 1er et 13 relus le 21/12/2026) ; application : [S] | F10 § 12, § 19, § 37 |
| C. com. L. 821-2 IV, R. 821-195 | Prestation ; lettre de mission | [V] | F10 § 5 ; F13 § 11 |

### 3.4 Les tableaux d'amortissement et la confirmation des banques (1,5 pt)

**Appréciation de la proposition (0,5 pt)** : les tableaux d'amortissement sont des documents **remis par l'entité**, fondés sur le contrat ; ils ne prouvent ni que TISSALDE n'a pas d'autre dette envers les banques, ni l'état réel de l'échéance reportée, ni les intérêts dus, ni les garanties et engagements. Un élément obtenu d'une **source externe** et adressé directement au commissaire aux comptes est en principe plus fiable qu'un élément interne [V NEP probants § 6]. Avec un risque élevé sur les dettes financières (question 3.8), le cabinet ne peut s'en contenter. La préférence de la présidente n'est pas un motif valable d'écarter la demande : si la direction s'oppose à une demande de confirmation, le cabinet examine ses motifs ; un refus non fondé a des conséquences sur le rapport [V NEP confirmations § 10-12].

**La demande (0,75 pt)**
- **Forme** : la confirmation est une déclaration d'un tiers adressée **directement** au commissaire aux comptes ; elle est **ouverte** (le tiers fournit l'information) ou **fermée** (il approuve l'information qu'on lui soumet) [V NEP confirmations § 3-4]. Pour des dettes, dont le risque porte sur l'**exhaustivité**, une demande **ouverte** est préférable [S].
- **Informations** : capital restant dû au 31/12/2026 (4 800 000 €), échéance du 31/12/2026 reportée au 31/01/2027 et intérêts dus (48 000 €), taux appliqué en 2026, échéancier, concours bancaires courants (450 000 €) et soldes des comptes, **garanties** (nantissement du matériel de Thizy-les-Bourgs), autres engagements, accords particuliers (report, clause de ratio, renonciation éventuelle) [V NEP confirmations § 5 : soldes, termes d'un contrat, accords particuliers, engagements].
- **Maîtrise** : le cabinet **sélectionne** les banques, **rédige** la demande, que signe la présidente, l'**envoie** lui-même et **reçoit** directement les réponses [V NEP confirmations § 9].

**En l'absence de réponse (0,25 pt)** : relance, puis **procédures alternatives** [V NEP confirmations § 13] : contrat et avenant de report, relevés bancaires de 2026 et de janvier 2027 (paiement du 31/01/2027 de 348 000 €), correspondance avec les banques, registre des sûretés le cas échéant [S].

**Réponses tolérées**
- Une demande fermée qui soumet aux banques les montants de TISSALDE, si l'exhaustivité est traitée par une question sur les autres concours et engagements : points complets.

**Erreurs fréquentes**
- Laisser la directrice financière envoyer les demandes ou recevoir les réponses (`JUR-A01`).
- Limiter la confirmation au capital restant dû, sans les intérêts, le report, les garanties et les accords particuliers (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP confirmations § 3-5, § 9-13 ; NEP probants § 6 | Définition ; formes ; usages ; maîtrise ; refus ; absence de réponse ; fiabilité | [V] ; choix de la forme ouverte et procédures alternatives : [S] | F11 § 6.1, § 6.3, § 29, § 32, § 48 |

### 3.5 La lettre de la banque B (1,5 pt)

**Conditions (0,5 pt)** : le commissaire aux comptes est responsable, envers l'entité **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de ses fonctions [V L. 821-37 al. 1]. La banque, tiers, devrait établir une **faute** du cabinet (un audit non conforme aux normes, qui laisse passer une anomalie significative), un **préjudice** (une perte sur son concours) et un **lien de causalité** entre les deux [S, droit commun]. L'audit procurant une assurance raisonnable, non absolue, le cabinet est tenu d'une **obligation de moyens** : l'existence d'une erreur dans des comptes certifiés ne suffit pas à établir sa faute [V NEP principes § 08-09 ; S].

**Délai (0,25 pt)** : l'action se prescrit par **trois ans** à compter du fait dommageable — en pratique la date du rapport — ou, s'il a été dissimulé, de sa **révélation** [V L. 821-38 ; L. 225-254 ; point de départ : S].

**Réponse du cabinet (0,75 pt)**
- **Secret professionnel** : le cabinet est tenu au secret envers la banque pour les faits dont il a connaissance dans sa mission [V L. 821-35 al. 1] ; il ne lui « confirme » pas l'absence d'erreur et ne lui communique pas l'excédent brut d'exploitation avant que TISSALDE ne publie ou remette ses comptes : c'est à TISSALDE de les remettre, avec le calcul du ratio (contrat).
- **Pas de garantie** : sa certification exprimera une opinion sur les comptes pris dans leur ensemble, non une garantie d'exactitude ni de solvabilité [V L. 821-55 ; NEP principes § 08].
- **Ce qui protège le cabinet** : un audit conforme aux normes et **documenté**, la correction des anomalies relevées (intérêts et gaz, question 3.9) et la description de l'incertitude dans l'annexe et dans le rapport (question 3.10). La banque disposera ainsi d'une information exacte sur le ratio (3,22) et sur la situation : si elle maintient son concours, c'est en connaissance de cause, ce qui écarterait le lien de causalité [S].
- La menace ne modifie ni les travaux ni l'opinion, qui restent fondés sur une analyse objective [V code de déontologie art. 4] ; le cabinet informe son **assureur** si une réclamation se précise [V R. 821-85 ; S].

**Réponses tolérées**
- Une prescription exprimée comme « trois ans à compter du rapport », sans la révélation en cas de dissimulation : 0,25 pt sur 0,25.

**Erreurs fréquentes**
- Admettre que la seule certification fait du cabinet le garant des comptes envers la banque (`JUR-A05`).
- Communiquer à la banque des informations sur TISSALDE en méconnaissance du secret professionnel (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-38, L. 225-254, L. 821-35, L. 821-55, R. 821-85 ; NEP principes § 08-09 ; code de déontologie art. 4 | Responsabilité civile ; prescription ; secret ; pas de garantie ; assurance ; impartialité | [V] (L. 821-35, L. 821-37, L. 821-38 relus le 21/12/2026) ; conditions et application : [S] | F09 § 7.1, § 20, § 44, § 45 ; F11 § 1.1 |

### 3.6 « Attester dans le rapport » le respect du ratio (1,5 pt)

**Objectif de la certification (0,75 pt)**
- Le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat de l'exercice, de la situation financière et du patrimoine [V L. 821-53 al. 1 ; NEP principes § 01].
- Son opinion résulte d'un audit qui procure une **assurance raisonnable**, élevée mais non absolue, que les comptes **pris dans leur ensemble** ne comportent pas d'anomalies significatives ; les sondages et les limites propres à l'entité et aux éléments collectés l'empêchent d'être absolue [V NEP principes § 08-09].
- Le rapport a un contenu fixé par les textes (opinion, fondement, incertitude significative le cas échéant, observations, justification des appréciations, vérifications, responsabilités) [V R. 821-180 ; NEP rapport § 18] : il ne comporte pas de partie consacrée au respect d'un ratio prévu par un contrat de prêt, dont le calcul relève du contrat et de TISSALDE.

**Ce que les banques peuvent obtenir par ailleurs (0,25 pt)** : une **attestation** du cabinet sur le calcul du ratio à partir des comptes certifiés, **prestation** distincte, réalisée à la demande de TISSALDE sous une lettre de mission propre [V L. 821-2 IV ; R. 821-195]. Pour une entité qui n'est pas d'intérêt public, aucune liste ne l'interdit, sous réserve qu'elle ne crée pas de risque d'autorévision et ne compromette pas l'indépendance [V L. 821-28 IV]. Elle constaterait d'ailleurs un ratio de 3,22, **non respecté** (question 3.9).

**Ce que l'audit examine néanmoins (0,5 pt)** : le non-respect du ratio a des **incidences sur les comptes**, que le cabinet doit apprécier : présentation du prêt et état des échéances (règle de l'annexe 3.5), information de l'annexe sur la clause, son non-respect et l'absence de renonciation, et surtout **continuité d'exploitation**, l'exigibilité anticipée étant un événement susceptible de la mettre en cause (non-reconduction d'un financement nécessaire) [V NEP continuité § 9 ; PCG art. 831-1 ; S]. C'est pourquoi le cabinet a recalculé le ratio selon la définition contractuelle.

**Réponses tolérées**
- Une réponse qui mentionne un audit contractuel plutôt qu'une attestation, si elle le présente comme une prestation distincte : points complets pour le deuxième point.

**Erreurs fréquentes**
- Accepter d'ajouter l'attestation dans le rapport sur les comptes, ou présenter la certification comme une garantie du respect des engagements de TISSALDE (`JUR-A01`).
- Conclure que le ratio est sans intérêt pour l'audit (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, R. 821-180, L. 821-2 IV, R. 821-195, L. 821-28 IV ; NEP principes § 01, 08-09 ; NEP rapport § 18 | Certification ; assurance raisonnable ; contenu du rapport ; prestation ; indépendance | [V] ; application : [S] | F09 § 6 ; F10 § 5 ; F11 § 1.1, § 1.2, § 8.3 |
| NEP continuité § 9 ; PCG art. 831-1 | Événements financiers ; information significative de l'annexe | [V] | F11 § 13.1, § 28 |

### 3.7 Le refus de la présidente (1,5 pt)

**Moyens d'action (0,5 pt)** : à toute époque, le commissaire aux comptes opère les vérifications et contrôles qu'il juge opportuns et peut se faire communiquer **sur place toutes les pièces qu'il estime utiles** à sa mission, notamment contrats, livres, documents comptables et registres des procès-verbaux [V L. 821-60]. C'est lui, non la direction, qui juge de l'utilité d'une pièce.

**Appréciation (0,5 pt)** : la demande de renonciation et les réponses des banques sont des pièces **utiles** : elles conditionnent l'appréciation de la **continuité d'exploitation**, l'information de l'annexe sur le ratio et la réponse aux procédures de confirmation ; elles concernent donc bien les comptes de 2026, même si elles sont postérieures à la clôture. Leur caractère **confidentiel** ne peut justifier le refus : le cabinet, ses collaborateurs et ses experts sont eux-mêmes tenus au **secret professionnel** [V L. 821-35 al. 1]. Le refus n'est pas fondé.

**Conséquences d'un refus maintenu (0,5 pt)**
- Il exposerait la présidente au **délit d'obstacle** (refus de la communication sur place des pièces utiles : cinq ans d'emprisonnement et 75 000 € d'amende) [V L. 821-6 3°].
- Le cabinet chercherait d'autres éléments (confirmation directe des banques, déclarations écrites) ; à défaut, il subirait une **limitation** : faute de pouvoir apprécier la position des banques et donc la continuité d'exploitation, il en tirerait les conséquences dans son rapport — réserve pour limitation, voire impossibilité de certifier, l'incidence touchant les comptes dans leur ensemble [V NEP rapport § 11, § 14 ; S]. Il en informerait la présidente et les associés [V L. 821-63 I].
- Le cabinet a obtenu le courriel le 02/03/2027 après l'entretien de Mme GARANDEL : la limitation est levée.

**Réponses tolérées**
- La seule réserve pour limitation, si le candidat explique que l'incidence serait à apprécier : points complets.

**Erreurs fréquentes**
- Admettre que la direction choisit les pièces « qui concernent les comptes » (`JUR-A01`).
- Citer le délit d'obstacle sans indiquer la conséquence sur l'opinion (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-60, L. 821-35, L. 821-6 3°, L. 821-63 I ; NEP rapport § 11, § 14 | Communication des pièces ; secret ; obstacle ; communication aux organes ; limitation | [V] (L. 821-60, L. 821-35, L. 821-6 relus le 21/12/2026) ; application : [S] | F09 § 5, § 20 ; F11 § 2, § 8.1, § 13.3 |

### 3.8 Les risques du cycle emprunts et dettes financières (2 pts)

**Facteurs de risque (0,75 pt)**
- **Clause de ratio** : au-delà de 3,0, les banques peuvent exiger le remboursement immédiat. La direction est donc **incitée** à minorer la dette financière nette (intérêts non comptabilisés, concours bancaires compensés avec les disponibilités) et à majorer l'excédent brut d'exploitation (charges d'exploitation non comptabilisées) : c'est un facteur de **pression** et d'**incitation** qui accroît le risque d'anomalies, y compris intentionnelles [V NEP fraudes § 07, § 16 ; NEP risques § 02].
- **Tension de trésorerie** : report d'échéance demandé aux banques en décembre 2026 ; découvert de 450 000 € ; ces faits sont aussi des indices touchant la continuité d'exploitation [V NEP continuité § 9].
- **Procédures de l'entité** : intérêts comptabilisés à leur paiement, ce qui rend probable l'omission des intérêts dus à la clôture, d'autant que l'échéance du 31/12/2026 a été reportée (risque lié au contrôle).
- **Premier exercice certifié** : comptes de 2025 non audités ; le bilan d'ouverture (capital restant dû, intérêts) doit être contrôlé [V NEP bilan d'ouverture § 09-11].

**Assertions (1 pt)**

| Risque | Assertion | Élément concerné |
|---|---|---|
| Intérêts du quatrième trimestre non enregistrés | Exhaustivité ; séparation des exercices | Intérêts (compte 6611) et intérêts dus (compte 1648) |
| Autres concours ou dettes envers les banques omis | Exhaustivité (soldes) | Dettes financières, concours bancaires |
| Capital restant dû ou concours mal évalués | Évaluation et imputation ; existence | Comptes 164 et 519 |
| Charges d'exploitation de fin d'année omises, qui gonflent l'excédent brut d'exploitation | Exhaustivité ; séparation des exercices | Charges externes (énergie) et factures non parvenues |
| Échéances, garantie, clause et situation du prêt mal décrites | Exhaustivité ; présentation et intelligibilité ; mesure et évaluation (annexe) | État des échéances, engagements donnés, note sur le ratio |

**Pourquoi la clause accroît les risques (0,25 pt)** : un faible écart change la conséquence (5 100 000 / 1 760 000 = 2,90, sous 3,0) : des anomalies inférieures au seuil de signification peuvent être **significatives par leur nature**, parce qu'elles modifient le respect d'une clause de financement [V NEP caractère significatif § 9 ; NEP anomalies § 14]. Le cabinet abaisse son seuil de travail sur ces postes ou les examine de façon détaillée [V NEP caractère significatif § 15-16].

**Réponses tolérées**
- La séparation des exercices rattachée à la facture de gaz plutôt qu'aux dettes financières : points complets, si le lien avec l'excédent brut d'exploitation et le ratio est fait.

**Erreurs fréquentes**
- Citer « réalité » pour un solde de dettes, ou confondre réalité et existence (`JUR-A01`).
- Présenter l'existence comme l'assertion principale des dettes, au lieu de l'exhaustivité (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP risques § 02 ; NEP fraudes § 07, § 16 ; NEP probants § 9 ; NEP caractère significatif § 9, § 15-16 ; NEP anomalies § 14 ; NEP bilan d'ouverture § 09-11 ; NEP continuité § 9 | Facteurs de risque ; incitations et pressions ; assertions ; caractère significatif par nature ; clauses de financement ; bilan d'ouverture | [V] ; application : [S] | F11 § 4.1-4.3, § 14.1, § 15.1, § 20.1 |

### 3.9 Procédure analytique, procédures, écritures et ratio corrigé (2,5 pts)

**Procédure analytique de substance (1 pt)** : elle consiste à déterminer un **montant attendu** à partir de données corrélées et un **écart jugé acceptable** [V NEP procédures analytiques § 05].

| Trimestre de 2026 | Capital au premier jour | Intérêts attendus (× 4 % / 4) |
|---|---:|---:|
| T1 | 5 700 000 | 57 000 |
| T2 | 5 400 000 | 54 000 |
| T3 | 5 100 000 | 51 000 |
| T4 | 4 800 000 | 48 000 |
| **Attente** | encours moyen 5 250 000 | **210 000** |

- Écart : 162 000 − 210 000 = **− 48 000 €**, soit **− 22,9 %** de l'attente ; l'écart représente **9,6 fois** l'écart acceptable de 5 000 € : il doit être **expliqué** [V NEP procédures analytiques § 09].
- **Explication** : l'écart correspond exactement aux intérêts du **quatrième trimestre** (4 800 000 × 4 % / 4 = 48 000 €), dus au 31/12/2026 mais payés le 31/01/2027 après le report, et non comptabilisés parce que TISSALDE enregistre les intérêts à leur paiement. Ce sont des charges de 2026 [V PCG art. 511-3, 512-4]. L'explication est corroborée par l'avenant de report, le relevé bancaire du 31/01/2027 et la réponse des banques.

**Autres procédures sur le prêt (0,5 pt)** [S, sauf mention]
- Lecture du **contrat** et de l'avenant de report : taux, marge, clause de ratio, exigibilité, garantie ; rapprochement du tableau d'amortissement et du capital restant dû (4 800 000 €) avec la comptabilité ;
- **Confirmation** des banques (question 3.4) et rapprochement des réponses ;
- Inspection des paiements de 2026 et du 31/01/2027 sur les relevés bancaires (séparation des exercices) ;
- Contrôle du bilan d'ouverture : capital au 31/12/2025 et absence d'intérêts dus [V NEP bilan d'ouverture § 10-11] ;
- **Recalcul du ratio** selon la définition contractuelle, après corrections ; contrôle de l'état des échéances, de la mention du nantissement et de la note sur la clause dans l'annexe ;
- Revue des **charges de fin d'année** qui entrent dans l'excédent brut d'exploitation (factures reçues après la clôture), qui a révélé la facture de gaz.

**Écritures de correction (0,5 pt)** — au 31/12/2026, sans incidence sur l'impôt

| N° | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| X1 | 6611 | Intérêts des emprunts et dettes | 48 000 | |
| | 1648 | Intérêts courus sur emprunts auprès des établissements de crédit | | 48 000 |
| | | *Intérêts du quatrième trimestre 2026, payés le 31/01/2027* | | |
| X2 | 6061 | Fournitures non stockables (eau, énergie, etc.) | 160 000 | |
| | 408 | Fournisseurs - Factures non parvenues | | 160 000 |
| | | *Facture de gaz du quatrième trimestre 2026 de Thizy-les-Bourgs, reçue le 12/01/2027* | | |

Les deux écritures sont équilibrées.

**Rapports au seuil et ratio corrigé (0,5 pt)**
- Intérêts : 48 000 / 120 000 = **0,40** fois le seuil ; gaz : 160 000 / 120 000 = **1,33** fois ; cumul : 208 000 / 120 000 = **1,73** fois. Résultat avant impôt corrigé : 380 000 − 208 000 = 172 000 €. La facture de gaz est significative par son montant ; les intérêts, inférieurs au seuil, le sont par leur **nature**, puisqu'ils entrent dans la dette financière nette du ratio [V NEP anomalies § 14 ; S].
- Dette financière nette corrigée : 5 100 000 + 48 000 = **5 148 000 €** ; excédent brut d'exploitation corrigé : 1 760 000 − 160 000 = **1 600 000 €** ; **ratio** : 5 148 000 / 1 600 000 = **3,22** (2,90 avant corrections), **supérieur à 3,0** : la clause n'est pas respectée et les banques peuvent exiger le remboursement immédiat. Les corrections ont été acceptées le 10/03/2027.

**Réponses tolérées**
- Une attente calculée directement : 5 250 000 × 4 % = 210 000 € : points complets.
- Le compte 1688 au lieu de 1648 pour les intérêts : 0,25 pt de moins sur les écritures. Une écriture X2 qui distingue la TVA, alors que l'énoncé l'écarte, n'est pas pénalisée si elle est équilibrée.
- Un ratio de 3,2 : points complets.

**Erreurs fréquentes**
- Expliquer l'écart par un taux erroné sans le rapprocher de l'échéance reportée (`JUR-F07`).
- Exclure les intérêts de la dette financière nette alors que le contrat les inclut (`JUR-F07`).
- Écritures sans libellé ou déséquilibrées (`JUR-F03`, `JUR-F04`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP procédures analytiques § 05, § 09 ; NEP bilan d'ouverture § 10-11 ; NEP anomalies § 14 | Attente et écart acceptable ; élucidation ; bilan d'ouverture ; caractère significatif | [V] ; procédures : [S] | F11 § 6.2, § 14.1, § 15.1, § 18.1, § 26.1, § 48 |
| PCG art. 511-3, 512-4 ; liste des comptes (1648, 6611, 6061, 408) | Rattachement des charges ; comptes utilisés | [V] | F11 § 35 |

### 3.10 Continuité d'exploitation et opinion (2,5 pts)

**Appréciation de la continuité (0,75 pt)**
- Les comptes sont établis dans une perspective de continuité d'exploitation ; le cabinet apprécie si elle est appropriée et s'il existe une **incertitude significative**, c'est-à-dire une incertitude dont l'incidence potentielle et la probabilité sont telles qu'une information appropriée dans l'annexe est nécessaire [V NEP continuité § 1-4]. Il examine le plan de trésorerie de la direction sur au moins **douze mois** à compter de la clôture et obtient une **déclaration écrite** sur les plans d'actions [V NEP continuité § 7, § 10].
- Ici : ratio de 3,22 non respecté, exigibilité anticipée possible jusqu'à trois mois après la remise des comptes, banques silencieuses, remboursement impossible de 4 500 000 € avec une trésorerie qui ne dépasse pas 900 000 €, report d'échéance en décembre 2026 : événements **financiers** qui peuvent mettre en cause la continuité [V NEP continuité § 9].
- La convention de continuité reste **appropriée** : l'activité se poursuit, le carnet de commandes est stable, les banques n'ont pas exigé le remboursement et, sans exigibilité, TISSALDE paie ses échéances. Mais l'issue dépend d'une décision des banques qui n'est pas acquise : il existe une **incertitude significative**.

**Opinion (1,25 pt)**
- Les anomalies ont été **corrigées** ; aucune limitation ne subsiste (courriel communiqué) ; l'annexe décrit la clause, le ratio, la demande restée sans réponse et l'incapacité de rembourser : l'information est appropriée [V NEP continuité § 12].
- Le cabinet exprime une **certification sans réserve** [V NEP rapport § 08] et insère dans son rapport une **partie distincte** intitulée « **Incertitude significative liée à la continuité d'exploitation** », placée **avant la justification des appréciations**, qui attire l'attention sur la note de l'annexe et précise que, sans remettre en cause l'opinion, ces événements indiquent l'existence d'une incertitude significative [V NEP continuité § 13 ; R. 821-180].
- Cette partie n'est **ni une réserve** (rien n'est contesté dans les comptes ni dans les travaux) **ni une observation** (elle est imposée par la norme pour cette situation, avec sa propre place dans le rapport) [V NEP rapport § 07 ; NEP continuité § 13 ; S].
- Le rapport mentionne aussi que les comptes de 2025 n'ont pas été certifiés [V NEP bilan d'ouverture § 15 ; place dans le rapport : S]. Il ne dit **rien du respect du ratio** (question 3.6) : la note de l'annexe, à laquelle il renvoie, en informe les banques.
- Le cabinet communique sa conclusion à la présidente et aux associés [V NEP continuité § 17 ; L. 821-63 I].

**Si l'annexe ne disait rien (0,5 pt)** : l'information nécessaire à l'image fidèle manquerait ; le cabinet exprimerait une **certification avec réserve** ou un **refus de certifier**, selon l'importance du défaut d'information, en mentionnant l'incertitude et ce défaut dans la partie relative au fondement de l'opinion [V NEP continuité § 14]. Si la continuité n'était plus appropriée (remboursement exigé sans solution), ce serait un **refus de certifier** [V NEP continuité § 15].

**Réponses tolérées**
- Un intitulé voisin de la partie distincte, si sa place et son objet sont exacts : 0,25 pt de moins.
- Une réserve plutôt qu'un refus dans l'hypothèse d'une annexe muette, si les deux possibilités sont évoquées : points complets.

**Erreurs fréquentes**
- Émettre une réserve, ou une simple observation, pour une incertitude correctement décrite dans l'annexe (`JUR-A02`).
- Conclure à un refus de certifier au seul motif que le ratio n'est pas respecté (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP continuité § 1-4, § 7, § 9-15, § 17 ; R. 821-180 ; NEP rapport § 07-08 ; NEP bilan d'ouverture § 15 | Incertitude significative ; partie distincte ; réserve ou refus ; observation ; comptes précédents non certifiés | [V] ; qualification : [S] | F11 § 8, § 13.1, § 15.1, § 30.3, § 48 |

---

### Partie B – Durabilité (12 points)

### 3.11 La norme volontaire (2,5 pts)

**Objectifs et destinataires (0,75 pt)** : la norme volontaire aide les entreprises **non soumises** à la publication d'informations en matière de durabilité à répondre aux demandes de données des **entreprises soumises** qui interrogent leur chaîne de valeur (ici, les clients confectionneurs), à celles des **banques et des investisseurs**, ce qui facilite l'accès au financement, et à mieux gérer leurs questions de durabilité [V norme volontaire § 1]. Elle est destinée aux entreprises qui ne dépassent pas 1 000 salariés en moyenne, couvre les mêmes questions que les ESRS de façon **proportionnée** et n'impose **aucune obligation légale de publication** [V § 2-4].

**Structure (0,75 pt)** : un **module de base** (B1 base de préparation, B2 pratiques et politiques, indicateurs B3 à B11 : énergie et émissions, pollution, biodiversité, eau, ressources et déchets, personnel, santé et sécurité, rémunération et formation, corruption), exigence minimale ; un **module complet** (C1 à C9), qui ajoute les informations susceptibles d'être demandées par les banques, les investisseurs et les entreprises clientes ; le module de base est un préalable ; l'entreprise déclare l'option retenue [V § 6-7, § 27 a)]. TISSALDE applique le module de base : la rubrique B3 lui demande sa **consommation totale d'énergie en MWh**, ventilée entre électricité et combustibles si elle peut obtenir l'information, et l'estimation de ses émissions de gaz à effet de serre [V § 32-33]. La consommation par tonne est une information supplémentaire, demandée par les banques [V § 13 ; F12 § 42].

**Élaboration et place par rapport aux ESRS (0,5 pt)** : la norme a été préparée par l'**EFRAG**, conseiller technique de la Commission européenne, qui publie aussi des ressources d'application ; la Commission l'a reprise dans une recommandation de 2025 puis l'a adoptée par le règlement délégué de 2026 [V considérant 3 ; norme volontaire § 5 ; S pour le rôle de l'EFRAG]. Les **ESRS**, également préparés par l'EFRAG et adoptés par la Commission, s'imposent aux entreprises soumises et reposent sur la double matérialité ; la norme volontaire est leur version proportionnée pour les autres entreprises [V § 3-4 ; F12 § 1].

**Ce qu'elle n'impose pas (0,5 pt)** : **pas d'analyse de double matérialité** (la norme ne prévoit pas cette démarche) ; **pas de publication de tout le contenu des ESRS** : seul le module choisi s'applique, en entier, avec le principe du « si applicable » ; **pas d'avis d'assurance** obligatoire [V norme volontaire § 15, § 27 ; considérant 5 ; F12 § 29]. La vérification de TISSALDE ne découle que de sa demande et de celle de ses banques (lettre de mission).

**Réponses tolérées**
- Une structure présentée sans les numéros des rubriques, si les deux modules et le caractère préalable du module de base sont exacts : points complets.

**Erreurs fréquentes**
- Présenter la norme volontaire comme une obligation de TISSALDE ou comme une norme de l'ISSB (`JUR-A01`).
- Détailler le contenu de toutes les rubriques au lieu de répondre à la présidente (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règlement délégué (UE) 2026/1560, considérants 3 et 5 ; annexe I § 1-7, § 13, § 15, § 27, § 32-33 | Objectifs ; destinataires ; modules ; EFRAG ; énergie et émissions ; avis d'assurance non exigé | [V] (relus le 21/12/2026) ; rôle de l'EFRAG dans la préparation : [S] | F12 § 1, § 4, § 29, § 34, § 42, § 44 |

### 3.12 Connectivité avec les comptes (2,5 pts)

**Notion (0,75 pt)** : les informations en matière de durabilité doivent être **connectées** aux autres informations de l'entreprise, notamment aux états financiers. Un montant présent dans les deux documents fait l'objet d'un **renvoi** (connexion directe) ; une information tirée de montants des états financiers, ou qui s'en rapproche, appelle l'**explication du lien** (connexion indirecte) ; les données et hypothèses doivent être **cohérentes** dans la mesure du possible, et les différences significatives expliquées [V ESRS 1 (2026) § 112-116]. La norme volontaire demande de même des informations **cohérentes** avec celles des états financiers de la même période et présentées de façon à faire comprendre les liens, sur une **période** cohérente avec celle des comptes [V norme volontaire § 18, § 23].

**Application (1,25 pt)**
- **Facture de gaz du quatrième trimestre** : les 1 100 MWh figurent dans la consommation publiée (relevés du compteur), à bon droit, mais les 160 000 € n'étaient pas dans les charges de 2026. Le projet de comptes et le rapport n'étaient donc pas cohérents : 480 000 € pour 3 300 MWh dans les comptes, 4 400 MWh publiés. Après la correction X2, la charge de gaz de Thizy-les-Bourgs (640 000 €) correspond aux 4 400 MWh publiés : la connexion est rétablie [S, application].
- **Gaz d'Amplepuis** : dans les comptes, il est compris dans un **forfait de charges locatives** (compte 614, 720 000 €), fixé par le bail quelle que soit la consommation ; dans le rapport, il figure pour 5 400 MWh **estimés**. Aucun montant des comptes ne permet de corroborer ces MWh : TISSALDE doit expliquer cette différence de nature et signaler l'estimation [S, application de § 115-116 ; F12 § 42].
- **Marge du prêt** : la consommation par tonne publiée commande le taux de l'année suivante, donc les **charges financières** des comptes de 2027, et la note de l'annexe sur le prêt décrit la clause ; le rapport de durabilité et l'annexe doivent présenter la clause de façon cohérente [S].

**Effet de la marge sur les intérêts de 2027 (0,5 pt)** : capitaux au premier jour des trimestres de 2027 (l'échéance du 31/12/2026 étant réputée payée à sa date, annexe 3.3) : 4 500 000, 4 200 000, 3 900 000 et 3 600 000 € ; encours moyen : **4 050 000 €** ; intérêts à 4,00 % : 162 000 € ; à 4,25 % : 172 125 € ; la réduction de 0,25 point vaut 4 050 000 × 0,25 % = **10 125 €** d'intérêts en moins en 2027.

**Réponses tolérées**
- Un effet de la marge calculé sur le capital au 01/01/2027 (4 500 000 × 0,25 % = 11 250 €), si l'approximation est signalée : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Retirer les 1 100 MWh de la consommation publiée pour l'aligner sur des comptes erronés (`JUR-A05`).
- Confondre connectivité et taxonomie (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 112-116 ; norme volontaire § 18, § 23 | Informations connectées ; connexions directe et indirecte ; cohérence ; période | [V] ; application : [S] | F12 § 9, § 42, § 44 |

### 3.13 L'assurance « raisonnable » demandée par les banques (2,5 pts)

**Objectif et nature de la mission prévue (1 pt)**
- La vérification est une **prestation** contractuelle (L. 821-2 IV), définie par la lettre de mission (R. 821-195) ; la norme volontaire n'impose aucun avis d'assurance [V ; F13 § 11]. Le cabinet l'exécute selon la démarche de la certification légale et les LD 2026 appliquées par analogie : son objectif est d'exprimer une conclusion sur la **conformité des informations** sur l'énergie et le climat à la norme volontaire et à la méthode décrite par TISSALDE ; l'axe du processus est sans objet [V LD 2026 § 2 ; F13 § 11].
- **Assurance limitée** : les vérifications sont moindres que pour une assurance raisonnable en **nature**, en **étendue** et en **durée** ; la conclusion est exprimée sous une **forme négative** (« nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes… ») [V LD 2026, « Niveau d'assurance »].

**Différence avec une assurance raisonnable (0,75 pt)** : une assurance raisonnable, comme celle de la certification des comptes, est élevée mais non absolue ; elle suppose des procédures plus étendues (tests de détail, confirmations, contrôles des procédures de l'entité) et une conclusion de **forme positive** (les informations sont, dans tous leurs aspects significatifs, conformes au référentiel) [V LD 2026, « Niveau d'assurance » ; NEP principes § 08 ; formulation : S]. La certification légale des informations en matière de durabilité est émise sur la base d'une assurance limitée, et les LD 2026 ne traitent que de celle-ci [V LD 2026, propos liminaires ; F13 § 2.3] : une assurance raisonnable relèverait d'un référentiel à identifier dans la lettre de mission [S].

**Conditions pour modifier la mission (0,75 pt)** [S, application]
- **Nouvelle lettre de mission**, signée par TISSALDE, qui précise le niveau d'assurance, le référentiel, les informations couvertes et le calendrier ; **honoraires** revus en fonction des diligences supplémentaires, jamais du résultat (question 3.3) [V R. 821-195 ; code de déontologie art. 12-13].
- **Accès aux données** : une assurance raisonnable exige des éléments suffisants et appropriés sur toute la consommation, y compris le gaz d'Amplepuis, que le bailleur refuse de documenter ; faute de droit propre auprès des tiers pour une prestation, le cabinet dépend de l'accès que TISSALDE obtient [V LD 2026 § 12 ; F13 § 16]. Cette condition n'est **pas remplie** : le cabinet ne peut accepter.
- **Indépendance et compatibilité** avec la certification des comptes : vérifier avant d'accepter que la prestation ne crée pas de risque d'autorévision (le cabinet n'établit pas les données) et ne compromet pas l'indépendance, puis tenir deux lettres de mission, deux dossiers et deux rapports distincts [V A. 821-55 § 15 ; L. 821-28 IV ; F13 § 10].

**Réponses tolérées**
- Une réponse qui admet qu'une assurance raisonnable est contractuellement possible en principe, à condition de conclure qu'elle est ici impossible faute de données : points complets.

**Erreurs fréquentes**
- Présenter l'assurance limitée comme une conclusion positive (`JUR-A01`).
- Accepter de passer à une assurance raisonnable sans examiner l'accès aux données d'Amplepuis (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, § 12, « Niveau d'assurance » ; C. com. L. 821-2 IV, R. 821-195, L. 821-28 IV ; A. 821-55 § 15 ; code de déontologie art. 12-13 | Objectif ; assurance limitée et raisonnable ; prestation ; acceptation ; honoraires | [V] ; application : [S] | F13 § 2.3, § 2.4, § 10, § 11, § 16, § 24 |

### 3.14 Procédures sur la consommation d'énergie (2,5 pts)

**Procédures et objectifs (1,25 pt)** [S, sauf mention]

| Procédure | Objectif |
|---|---|
| Prise de connaissance de la méthode publiée (sources, sites, estimation d'Amplepuis) et entretiens avec Mme FERRIÈRE | Identifier les informations à risque important (estimation, information qui commande la marge) et planifier les travaux [V LD 2026 § 5-6, § 8] |
| Rapprochement des MWh d'électricité avec les douze factures de chaque atelier, et des MWh de gaz de Thizy-les-Bourgs avec les relevés du distributeur et les quatre factures, y compris celle reçue en janvier ; contrôle de la conversion des kilowattheures en MWh | Exactitude et exhaustivité des consommations, rattachement à la période (sources externes) |
| Rapprochement des factures d'énergie avec les charges comptabilisées et échange avec l'équipe d'audit des comptes | Cohérence avec les états financiers ; détection de la facture non comptabilisée [V LD 2026 § 3.2, § 11] |
| Rapprochement du tonnage de la comptabilité matières avec les kilogrammes facturés et les en-cours | Exactitude du dénominateur de la consommation par tonne |
| Recalcul de la consommation totale, de la consommation par tonne et des émissions avec les facteurs de la méthode | Exactitude arithmétique ; application de la méthode |
| Demande, par l'intermédiaire de TISSALDE, des factures et relevés du bailleur ; recherche de toute autre source (sous-compteur, relevés de chaudières, corrélation avec le forfait de charges ou avec le tonnage d'Amplepuis) | Corroborer l'estimation du gaz d'Amplepuis |
| Déclarations écrites de la présidente ; lecture d'ensemble du rapport | Éléments complémentaires ; cohérence finale [V LD 2026 § 4, § 11] |

**Recalculs (0,5 pt)** : consommation totale : 4 200 + 9 800 = **14 000 MWh** ; consommation par tonne : 14 000 / 3 500 = **4,00 MWh/t**, sous le seuil contractuel de 4,1. Part vérifiée : électricité 4 200 + gaz de Thizy-les-Bourgs 4 400 = **8 600 MWh**, soit **61,4 %** de la consommation publiée ; le gaz d'Amplepuis (5 400 MWh) représente **38,6 %** de la consommation totale et **55,1 %** du gaz.

**Constat sur Amplepuis (0,75 pt)** : l'estimation repose sur un total de 9 000 MWh **annoncé oralement** par le bailleur, qui refuse toute pièce ; le forfait de charges est fixé par le bail, sans lien avec la consommation ; aucune autre source n'existe. Le cabinet ne peut obtenir d'éléments suffisants et appropriés sur 5 400 MWh, soit **19,29 fois** son seuil de 280 MWh [V LD 2026 § 12]. L'enjeu est décisif : le seuil de 4,1 MWh/t correspond à 4,1 × 3 500 = 14 350 MWh ; il suffirait que le gaz d'Amplepuis dépasse l'estimation de **plus de 350 MWh** (6,5 %) pour que la réduction de marge ne soit plus justifiée — par exemple si l'atelier, gros consommateur de chaleur, consommait plus de 63,9 % du gaz du bâtiment, alors que le prorata des surfaces ignore l'usage de l'entrepôt voisin. Le cabinet n'a pas de droit propre d'obtenir les pièces du bailleur : c'est une **limitation** [S, application ; F13 § 16].

**Réponses tolérées**
- Une consommation par tonne écrite 4,0 MWh/t : points complets.
- Une part non vérifiée exprimée par les émissions (environ 50 % des émissions publiées) au lieu des MWh : points complets si le raisonnement est exact.

**Erreurs fréquentes**
- Valider l'estimation au motif que les surfaces sont conformes au bail, sans élément sur la consommation du bâtiment (`JUR-A05`).
- Calculer la consommation par tonne sans l'électricité, ou sur le seul site de Thizy-les-Bourgs (`JUR-F07`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 4-6, § 8, § 11, § 12 | Prise de connaissance ; planification ; informations vérifiées spécifiquement ; cohérence avec les comptes ; éléments suffisants et appropriés | [V] ; procédures : [S] | F13 § 3, § 14, § 16, § 20, § 24 |

### 3.15 La conclusion du cabinet (2 pts)

**Conclusion (1 pt)** : la limitation porte sur une donnée qui entre dans **les trois informations** couvertes par la mission : la consommation totale (38,6 %), la consommation par tonne (dont elle commande la position par rapport à 4,1) et les émissions (1 226 t éq. CO2, environ 50 % du total publié). Ses incidences **ne peuvent être circonscrites** dans le champ de la mission : une réserve limitée au gaz d'Amplepuis laisserait croire que la consommation par tonne et les émissions sont vérifiées, ce qui ne permettrait pas aux banques de fonder leur jugement. Le cabinet formule une **impossibilité d'émettre un avis, motivée**, sur les informations sur l'énergie et le climat, en exposant le motif (gaz d'Amplepuis non documenté, refus du bailleur, absence d'autre source, poids de la donnée) [V LD 2026 § 17 ; F13 § 4.2-4.3]. Formule du modèle de rapport, adaptée aux informations et à la norme volontaire [S] : nous ne sommes pas en mesure de nous prononcer sur la conformité des informations sur l'énergie et le climat à la norme volontaire et à la méthode décrite par TISSALDE. Ce n'est pas un avis de non-conformité : aucune erreur n'est établie ; le cabinet ignore si l'estimation est juste.

**Comparaison avec l'opinion sur les comptes (0,5 pt)** : sur les comptes, l'opinion est une **certification sans réserve** avec une partie sur l'incertitude significative liée à la continuité d'exploitation (question 3.10). Les deux conclusions suivent la même logique (anomalie ou limitation, importance, caractère circonscrit), mais sur des objets distincts : le gaz d'Amplepuis figure dans les comptes sous la forme d'un forfait de charges justifié par le bail et par les appels de charges adressés à TISSALDE, vérifiable ; c'est la mesure physique, non le montant comptabilisé, qui manque. Les deux missions restent distinctes (lettres de mission, dossiers, rapports) [V F13 § 10, § 18 ; S].

**Conséquence pour la marge (0,5 pt)** : le contrat réserve la marge réduite à une consommation par tonne « vérifiée par un professionnel indépendant ». Le rapport du cabinet ne permet pas d'affirmer que le critère est rempli ; il appartient aux **banques** d'en tirer les conséquences : maintien du taux de 4,00 % ou application de 4,25 % en 2027 (10 125 € d'intérêts en plus, question 3.12). Le cabinet ne se prononce pas sur cette décision et ne conseille pas les banques ; pour l'avenir, TISSALDE peut faire installer un sous-compteur ou obtenir contractuellement les relevés du bailleur [S].

**Réponses tolérées**
- Un avis de conformité assorti d'une réserve motivée, si le candidat démontre que la limitation se circonscrit au gaz d'Amplepuis et chiffre sa part : 0,5 pt sur 1 pour la conclusion.

**Erreurs fréquentes**
- Émettre un avis de non-conformité pour une limitation (`JUR-A02`).
- Formuler une conclusion positive ou déclarer le critère de marge rempli (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 17, annexe 2 | Impossibilité d'émettre un avis, motivée ; formulation ; motifs | [V] ; qualification : [S] | F13 § 4.2-4.3, § 10, § 18, § 24 |
| Contrat de prêt (énoncé) | Critère de marge et vérification | Donnée du cas | — |
