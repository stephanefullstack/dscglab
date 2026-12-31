# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 55

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 31/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.13 | `exercices/ex160_consolidation_ifrs_euronext_growth_vote_double_contrat_long_terme_subvention_change_latent_nzd_goodwill_partiel_variation_cp` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.10 | `exercices/ex161_apport_partiel_envers_branche_complete_valeur_comptable_detention_10_soulte_derogatoires` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex162_audit_titres_participation_sa_holding_parcs_petit_groupe_estimations_refus_durabilite_securite_impossibilite` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Objectif de l'information financière, utilisateurs ; continuité d'exploitation | `2.1.a` Cadre conceptuel de l'IASB | 2,5 |
| 1.2 Obligation de consolider ; IFRS sur option ; retour au règlement ANC ; transfert sur Euronext Paris | `2.1.b` Contexte réglementaire et légal de la consolidation | 2,5 |
| 1.3 Droits de vote double dans PIQUELANE ; périmètre | `2.1.c` Périmètre de consolidation | 3 |
| 1.4 Écarts entre le résultat IFRS et le résultat selon le règlement ANC | `2.1.d` Conséquences des choix sur l'information financière | 2,5 |
| 1.5 Reprise annuelle des retraitements antérieurs ; contrôle des capitaux propres d'ouverture | `2.2.a` Processus d'élaboration d'une consolidation | 2,5 |
| 1.6 Amortissements dérogatoires de PIQUELANE | `2.2.b` Retraitements préparatoires (écritures fiscales) | 2 |
| 1.7 Contrat de clôtures pastorales à l'avancement | `2.2.c` Retraitements communs (contrats à long terme) | 4 |
| 1.8 a Subvention d'investissement en produits différés | `2.2.d` Retraitements propres aux IFRS (subventions) | 2,5 |
| 1.8 b Gain de change latent sur la créance en dollars | `2.2.d` Retraitements propres aux IFRS (écarts de change latents) | 2,5 |
| 1.9 Monnaie fonctionnelle et conversion de PASTRÉLIS New Zealand | `2.2.e` Conversion des comptes | 4 |
| 1.10 Plus-value interne descendante sur la machine ; autres opérations internes | `2.2.f` Comptes réciproques et résultats internes | 3,5 |
| 1.11 a Actif net identifiable de TRACÉLIO ; goodwill partiel | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.11 b Marque, complément de prix, élimination des titres | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.12 a Partage de PIQUELANE, de PASTRÉLIS New Zealand et de TRACÉLIO | `2.2.h` Partage des capitaux propres | 2,5 |
| 1.12 b Mise en équivalence de CLAVERNE Pose | `2.2.h` Partage des capitaux propres | 1 |
| 1.12 c Capitaux propres consolidés et résultat net | `2.2.h` Partage des capitaux propres | 1,5 |
| 1.13 État des variations des capitaux propres | `2.3.a` Documents de synthèse consolidés | 3,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `ECV` = écart de conversion du bilan converti, avant partage ; `ECV_G` / `ECV_M` = écart de conversion, part du groupe / part des PNC ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.PIQUELANE` ; `261.PASTRELIS` : titres détenus par PASTRÉLIS).

---

### 1.1 Objectif de l'information financière et continuité d'exploitation (2,5 pts)

**Objectif et utilisateurs principaux (1 pt).**
- Selon le cadre conceptuel de l'IASB, l'information financière à usage général a pour objectif de fournir des informations **utiles aux utilisateurs pour prendre des décisions relatives à l'apport de ressources** à l'entité : acheter, vendre ou conserver des instruments de capitaux propres ou de dette, accorder ou régler des prêts et d'autres crédits, voter ou influer autrement sur les actes de la direction. Ils apprécient pour cela les perspectives de flux de trésorerie futurs et la manière dont la direction gère les ressources de l'entité [V résumé officiel du cadre de 2018, p. 5 ; F03 § 22.2] (0,5 pt).
- Les **utilisateurs principaux** sont les **investisseurs, prêteurs et autres créanciers, actuels et potentiels**, qui doivent s'appuyer sur les rapports financiers pour une grande partie de l'information dont ils ont besoin [V p. 5 ; F03 § 7.2, § 22.2] (0,5 pt).

**Réponse à l'administrateur (0,5 pt).** Les comptes consolidés de PASTRÉLIS ne sont pas faits pour la famille seule. Ses actions sont négociées sur Euronext Growth : 41 % du capital est détenu par le public et 7 % par les salariés, qui achètent, conservent ou vendent leurs actions au vu de ces comptes ; s'y ajoutent les investisseurs potentiels, la banque du groupe et les autres prêteurs et créanciers (fournisseurs). La famille, qui contrôle le conseil d'administration, peut obtenir de la direction toute l'information interne dont elle a besoin ; les états à usage général s'adressent d'abord à ceux qui ne peuvent pas l'exiger [S application du cadre]. Le groupe ne peut pas non plus « présenter les comptes comme il veut les lire » : il applique les normes adoptées, sans parti pris.

**Valeur de revente des machines (1 pt).**
- Les états financiers sont établis sur la base de la **continuité d'exploitation** : l'entité est présumée poursuivre ses activités dans un avenir prévisible ; une autre base (valeur de liquidation) ne se justifie que si la direction a **l'intention, ou n'a pas d'autre solution réaliste, que de liquider l'entité ou de cesser son activité**, ce qui est alors indiqué [V IAS 1 § 25 ; F03 § 23.2 ; cadre conceptuel : S] (0,5 pt).
- PIQUELANE, bénéficiaire (500 000 € en 2026), qui fournit les piquets des kits du groupe et vient d'acquérir une machine d'extrusion, n'a ni l'intention ni la nécessité de cesser son activité : ses machines servent à produire et sont évaluées au **coût, diminué des amortissements** (modèle du coût retenu par le manuel, point 2). Une évaluation à la valeur de revente minorerait les actifs sans raison : ce n'est pas de la prudence, qui ne permet ni la surévaluation ni la sous-évaluation des actifs [V F03 § 20.2] (0,5 pt).

**Réponses tolérées** : objectif présenté avec la seule mention des décisions d'investissement et de crédit (0,25 pt perdu) ; référence à la fonction de compte rendu de la gestion de la direction.

**Erreurs fréquentes** : actionnaires majoritaires ou dirigeants présentés comme utilisateurs principaux ; administration fiscale citée comme utilisateur principal ; valeur de revente admise « par prudence » (`JUR-F01`, `JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel (2018), résumé officiel, p. 5 | Objectif ; utilisateurs principaux | [V] (résumé officiel) ; application : [S] | F03 § 7.2, § 22.2 |
| IAS 1 § 25, 26 | Continuité d'exploitation ; autre base en cas de liquidation | [V] ; cadre conceptuel : [S] | F03 § 23.2 |
| Cadre conceptuel (2018), résumé officiel, p. 6 | Prudence sans sous-évaluation | [V] | F03 § 20.2 |

---

### 1.2 Obligation de consolider et référentiel (2,5 pts)

**Obligation (0,75 pt).** Une société commerciale qui contrôle de manière exclusive ou conjointe une ou plusieurs entreprises établit et publie des comptes consolidés [V C. com. L. 233-16 ; F03 § 1.1] : PASTRÉLIS, SA, contrôle PIQUELANE, PASTRÉLIS New Zealand et TRACÉLIO. Aucune exemption : le 1° de L. 233-17 suppose qu'elle soit contrôlée par une **entreprise** qui la consolide (la famille ESTIVAUX n'en est pas une) ; le 2° vise l'ensemble qui n'est pas un **grand groupe**, or l'ensemble dépasse les trois seuils (30 000 000 € de total du bilan, 60 000 000 € de chiffre d'affaires net, 250 salariés) aux clôtures de 2025 et de 2026 (71 400 000 € et 82 300 000 € ; 79 600 000 € et 86 040 000 € ; 398 et 420 salariés) [V L. 230-2, D. 230-2, L. 233-17 ; F03 § 1.1].

**Réponse à l'analyste (0,75 pt).** Les IFRS adoptées ne sont obligatoires, pour les comptes consolidés, que pour les sociétés dont des titres sont admis aux négociations sur un **marché réglementé** d'un État membre **à la date de clôture** [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 24.1]. **Euronext Growth est un système multilatéral de négociation, non un marché réglementé** : être « cotée » sur Euronext Growth n'impose pas les IFRS. PASTRÉLIS les applique **sur option**, ouverte aux sociétés dont aucun titre n'est admis sur un marché réglementé (L. 233-24) [V F03 § 1.2 ; S § 24.1]. L'analyste se trompe.

**Retour au règlement ANC (0,5 pt).** Tant qu'aucun titre du groupe n'est admis sur un marché réglementé à la clôture, PASTRÉLIS reste libre d'établir ses comptes consolidés selon le règlement ANC n° 2020-01 ou selon les IFRS adoptées [V F03 § 1.2 ; S § 25.5]. S'il revient au règlement, il l'applique comme toute personne morale tenue d'établir des comptes consolidés, sans pouvoir n'en retenir qu'une partie [V art. 111-1 ; S F03 § 28.2]. Le choix doit tenir compte de la **comparabilité** des comptes d'une année sur l'autre (un nouveau changement après celui de 2024) et des attentes des actionnaires, des analystes et des prêteurs [S F03 § 25.5].

**Transfert sur Euronext Paris (0,5 pt).** Euronext Paris est un marché réglementé : si les actions y sont admises au cours de l'exercice N, les IFRS adoptées deviennent **obligatoires** pour les comptes consolidés de N, puisque les titres sont admis à la clôture de N ; tout retour au règlement ANC serait fermé tant que l'admission dure. Les comptes de N présentant des informations comparatives de N – 1 selon les mêmes normes, le groupe, déjà en IFRS, n'aurait pas de transition à préparer [S F03 § 24.1].

**Réponses tolérées** : seuils appréciés sans la condition des deux clôtures, si la conclusion est juste (0,25 pt perdu) ; transfert analysé sans la date d'appréciation (clôture).

**Erreurs fréquentes** : Euronext Growth assimilé à un marché réglementé ; obligation de consolider confondue avec l'obligation d'appliquer les IFRS ; retour au règlement ANC présenté comme interdit après une option pour les IFRS (`JUR-F07`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 233-16, L. 233-17, L. 230-2, D. 230-2 | Obligation ; grand groupe ; exemptions fermées | [V] | F03 § 1.1 |
| Règlement (CE) n° 1606/2002, art. 4 ; C. com. L. 233-24 | IFRS obligatoires sur un marché réglementé à la clôture ; option ouverte aux autres | [V] ; Euronext Growth, transfert : [S] | F03 § 1.2, § 24.1 |
| Règlement ANC n° 2020-01, art. 111-1 | Champ du règlement ; application intégrale | [V] ; retour au règlement : [S] | F03 § 25.5, § 28.2 |

---

### 1.3 Droits de vote double et périmètre (3 pts)

**PIQUELANE : décompte des voix (1 pt).** Le contrôle s'apprécie sur les **droits de vote**, non sur le capital : un investisseur qui détient plus de la moitié des droits de vote, lorsque les activités pertinentes sont dirigées par un vote de la majorité, a le pouvoir sur l'entité [V IFRS 10 § 7, B35 ; F03 § 43]. Les actions à droit de vote double se comptent pour deux voix (le règlement ANC le prévoit expressément [V art. 211-7 ; F03 § 2]).

| Associé | Actions | Voix | % des voix |
|---|---:|---:|---:|
| PASTRÉLIS (fondatrice, inscrite depuis 2016) | 4 500 | 9 000 | 56,25 % |
| M. ROUVIÈRE (fondateur) | 1 500 | 3 000 | 18,75 % |
| Fonds régional (entré en 2025, exclu du vote double) | 4 000 | 4 000 | 25,00 % |
| **Total** | **10 000** | **16 000** | **100 %** |

**Nature du lien et pourcentages (0,75 pt).** Avec **56,25 %** des voix, PASTRÉLIS décide seule des décisions collectives ordinaires (comptes, budget, nomination du président, qui est un de ses directeurs) : **contrôle exclusif**, intégration globale [V IFRS 10 § 7, B35 ; F03 § 43]. L'accord exigé du fonds pour une augmentation de capital ou la cession du fonds de commerce protège ses intérêts sans lui donner la direction des activités : ce sont des droits protectifs, qui n'empêchent pas le contrôle [V F03 § 19.2]. Le **pourcentage d'intérêt** suit le capital, pas les voix : **45 %** ; PNC **55 %**. Sans le vote double, PASTRÉLIS n'aurait que 45 % des voix.

**Autres liens (0,5 pt).** PASTRÉLIS New Zealand : 75 % des voix, trois administrateurs sur quatre : contrôle exclusif, intégration globale, intérêt 75 %. TRACÉLIO : 70 % des voix depuis le 01/07/2026, nomination du président : contrôle exclusif à compter de cette date, intégration globale, intérêt 70 %. CLAVERNE Pose : 30 % des voix, un siège sur trois au comité de direction, activité de pose des clôtures du groupe, dirigeant majoritaire à 70 % : **influence notable**, mise en équivalence [V IAS 28 § 5, 6 ; F03 § 2].

**Périmètre au 31/12/2026 (0,75 pt).**

| Société | % de contrôle | Nature du contrôle | Méthode | % d'intérêt du groupe |
|---|---:|---|---|---:|
| PIQUELANE | 56,25 % | Exclusif (droits de vote double) | Intégration globale | 45 % (PNC 55 %) |
| PASTRÉLIS New Zealand | 75 % | Exclusif | Intégration globale | 75 % (PNC 25 %) |
| TRACÉLIO (depuis le 01/07/2026) | 70 % | Exclusif | Intégration globale | 70 % (PNC 30 %) |
| CLAVERNE Pose | 30 % | Influence notable | Mise en équivalence | 30 % |

**Réponses tolérées** : voix exprimées en pourcentages (45 × 2 / (45 × 2 + 15 × 2 + 40) = 90 / 160) ; droits protectifs non commentés (0,25 pt perdu).

**Erreurs fréquentes** : contrôle de PIQUELANE apprécié sur le capital (45 %, influence notable, mise en équivalence) ; pourcentage d'intérêt porté à 56,25 % ; vote double attribué aussi au fonds (PASTRÉLIS à 45 %) (`JUR-G01`, `JUR-G03`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7, B35 | Contrôle ; pouvoir par la majorité des droits de vote | [V] ; application au vote double : [S] | F03 § 2, § 43 |
| Règlement ANC n° 2020-01, art. 211-7 | Actions à droit de vote double prises en compte | [V] | F03 § 2 |
| Droits protectifs (IFRS 10) | Accord du fonds sur des décisions exceptionnelles | [V] | F03 § 19.2 |
| IAS 28 § 5, 6 | Influence notable | [V] | F03 § 2 |

---

### 1.4 Écarts entre le résultat IFRS et le résultat selon le règlement ANC (2,5 pts)

**Traitements qui font différer le résultat de 2026 (1,5 pt).**

| Traitement | IFRS (comptes du groupe) | Règlement ANC n° 2020-01 | Effet sur le résultat IFRS par rapport à l'ANC |
|---|---|---|---:|
| Gain de change latent sur la créance en dollars | Gain de change de 25 000 € en résultat (IAS 21) | Écart inscrit au passif (compte transitoire), aucun produit : le retraitement des écarts latents est propre aux IFRS [V F04 R12, § 0] | + 25 000 |
| Complément de prix de TRACÉLIO | Réévaluation de la dette à la juste valeur en résultat : charge de 30 000 € [V IFRS 3 § 58 b) ; F05 § 10] | Ajustement inclus dans le coût d'acquisition s'il est probable et mesurable ; sa révision ajuste le coût et l'écart d'acquisition, sans charge [V art. 231-4 ; F05 § 1.1, § 17] | – 30 000 |
| Frais d'acquisition de TRACÉLIO | Charges (50 000 €) [V IFRS 3 § 53] | Inclus dans le coût des titres, nets d'impôt : 50 000 – 12 500 = 37 500 € sortent du résultat [V art. 231-2 ; F05 § 1.1, § 5] | – 37 500 |
| Goodwill de TRACÉLIO | Non amorti ; perte de valeur seulement [V F05 § 2] | Amorti sur sa durée d'utilisation si elle est limitée (10 ans si elle ne peut être déterminée de manière fiable), non amorti si elle ne l'est pas [V art. 231-11 ; F05 § 1.3] | 0 ou + (non chiffrable sans la durée) |

Écart chiffrable : 25 000 – 30 000 – 37 500 = **– 42 500 €** (le résultat IFRS est plus faible), hors amortissement éventuel de l'écart d'acquisition en ANC, qui jouerait en sens inverse.

**Traitements sans incidence sur le résultat (0,5 pt).** Contrat de clôtures pastorales : le groupe appliquait déjà l'avancement en ANC (manuel, point 3 ; le PCG permet les deux méthodes et le règlement impose l'homogénéité [V PCG art. 622-2 ; art. 271-5 ; F04 R9]) : même marge de 135 000 €. Subvention : la quote-part reprise (60 000 €) est en résultat dans les deux référentiels ; seule change sa **présentation** (capitaux propres en ANC, produits différés en IFRS) [V F04 R10, § 14.4]. Dérogatoires, plus-value interne, dividende et écart de conversion de la filiale néo-zélandaise : mêmes effets sur le résultat dans les deux référentiels.

**Ce que la banque doit retenir (0,5 pt).** Le résultat IFRS est inférieur de 42 500 € pour les éléments chiffrables, mais il n'amortit pas le goodwill (680 000 €) : il peut au contraire être supérieur si l'écart d'acquisition était amorti en ANC. Il est plus sensible aux cours de change et aux réévaluations du complément de prix, qui varieront jusqu'en 2028. Les **capitaux propres** IFRS sont inférieurs notamment de 360 000 € (subvention au passif) et comprennent les PNC dans leur total. Une comparaison avec des emprunteurs en ANC suppose de retraiter ces éléments, ce que permettent les notes.

**Réponses tolérées** : écart des frais présenté pour 50 000 € avec la mention de l'impôt (0,25 pt perdu) ; complément de prix présenté sans référence au texte ANC si le sens de l'écart est juste.

**Erreurs fréquentes** : subvention présentée comme une différence de résultat ; contrat à long terme présenté comme une différence alors que le groupe appliquait déjà l'avancement ; goodwill « jamais amorti » en ANC (`JUR-F07`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 23, 28 ; PCG art. 420-5 | Écarts de change sur éléments monétaires | [V] | F04 R12 |
| IFRS 3 § 53, 58 b) ; règlement ANC n° 2020-01, art. 231-2, 231-4, 231-11 | Frais ; contrepartie éventuelle ; ajustement de prix ; écart d'acquisition | [V] ; lecture par la banque : [S] | F05 § 1.1, § 1.3, § 5, § 10, § 17 |
| PCG art. 622-2 ; règlement ANC n° 2020-01, art. 271-5 | Achèvement ou avancement ; homogénéité | [V] | F04 R9 |

---

### 1.5 Reprise annuelle des retraitements et contrôle des capitaux propres d'ouverture (2,5 pts)

**Pourquoi « repasser » les retraitements (1 pt).** Les comptes consolidés ne sont pas tenus dans une comptabilité propre qui se poursuivrait d'une année sur l'autre : ils sont **établis chaque année à partir des comptes individuels** (liasses) des sociétés, qui ne contiennent aucun retraitement de consolidation [S F04 § 1]. Les comptes individuels de PIQUELANE de 2026 contiennent toujours, au passif, le solde des amortissements dérogatoires (180 000 €), y compris les 160 000 € déjà éliminés en 2025 : si l'on ne passait que la dotation et la reprise de 2026, le solde d'ouverture resterait dans les capitaux propres consolidés et aucun impôt différé ne serait constaté sur lui. Le retraitement porte donc chaque année sur le **solde cumulé à la clôture**.

**Répartition (0,5 pt).** Effet cumulé des exercices antérieurs (solde d'ouverture) → **réserves** ; effet de l'exercice (dotation moins reprise) → **résultat** ; impôt différé sur le solde de clôture, réparti de même [V F04 § 1, gabarit d'impact ; R1] (chiffres : question 1.6).

**Place dans les étapes (0,5 pt).**
1. Réception et contrôle des liasses (sociétés françaises, liasse en NZD) ;
2. **retraitements d'homogénéisation** et élimination des écritures fiscales, avec leurs impôts différés (C1 à C4), évaluation à la juste valeur des actifs de TRACÉLIO (C9) ;
3. conversion de la liasse néo-zélandaise ;
4. cumul, élimination des opérations internes (C5 à C8) ;
5. élimination des titres et partage (C10 à C14), mise en équivalence (C15) ; établissement des états.

**Contrôle des capitaux propres d'ouverture (0,5 pt).** Les capitaux propres consolidés d'ouverture **recalculés** à partir des liasses et des retraitements doivent égaler ceux **publiés** au 31/12/2025 (manuel, point 1 ; annexe 1.11 : 16 729 000 € pour les propriétaires, 2 366 000 € pour les PNC). La comptable vérifie que chaque retraitement d'ouverture (dérogatoires de PIQUELANE : 120 000 € nets) se retrouve dans les réserves consolidées publiées, et que l'écart de conversion d'ouverture (+ 50 000 €) est repris tel quel ; le tableau de variation des capitaux propres (question 1.13) part de ces montants publiés. Un écart signale un retraitement oublié ou passé deux fois.

**Réponses tolérées** : présentation par un « journal des retraitements permanents » reproduit chaque année ; étapes présentées dans un ordre voisin si les retraitements précèdent les éliminations et le partage.

**Erreurs fréquentes** : solde d'ouverture laissé dans les capitaux propres ; effet des exercices antérieurs porté au résultat ; conviction que la consolidation repart des comptes consolidés de l'année précédente (`JUR-G04`, `JUR-G06`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règlement ANC n° 2020-01, art. 271-5 ; IFRS 10 § 19 | Homogénéisation, méthodes uniformes | [V] ; organisation des travaux : [S] | F04 § 1 |
| Gabarit réserves / résultat / impôt différé | Effet cumulé et effet de l'exercice | [S] | F04 § 1, R1 |

---

### 1.6 Amortissements dérogatoires de PIQUELANE (2 pts)

**Justification (0,5 pt).** Passés pour la seule application de la législation fiscale (mode dégressif), les amortissements dérogatoires ne répartissent pas le montant amortissable sur la durée d'utilité et ne traduisent aucune obligation : aucune norme IFRS ne les prévoit, ils sont **éliminés** ; déduits du résultat imposable, ils seront imposés lors de leur reprise : **impôt différé passif** [V F04 R1 ; IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15].

**Incidence (0,75 pt).**

| | Réserves (ouverture) | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Dérogatoires éliminés | + 160 000 | + 20 000 (30 000 – 10 000) | Compte 145 : – 180 000 |
| Impôt différé passif (25 %) | – 40 000 | – 5 000 | IDP 45 000 |
| **Net** | **+ 120 000** | **+ 15 000** | |

Ces montants sont partagés 45 / 55 avec les capitaux propres de PIQUELANE (question 1.12 a) : résultat + 6 750 € pour le groupe, + 8 250 € pour les PNC.

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires de PIQUELANE** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires | 180 000 | |
| IDP | Impôt différé passif (180 000 × 25 %) | | 45 000 |
| RSV.PIQUELANE | Réserves PIQUELANE (160 000 × 75 %) | | 120 000 |
| RST.PIQUELANE | Résultat PIQUELANE (20 000 × 75 %) | | 15 000 |

**C1R – Compte de résultat – Annulation de la dotation et de la reprise de 2026** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7872 | Reprises sur provisions réglementées (immobilisations) | 10 000 | |
| CH_ID | Charge d'impôt différé (20 000 × 25 %) | 5 000 | |
| RES_CR | Résultat | 15 000 | |
| 6872 | Dotations aux provisions réglementées (immobilisations) | | 30 000 |

**Réponses tolérées** : impôt différé présenté en deux temps (40 000 à l'ouverture, 5 000 en 2026).

**Erreurs fréquentes** : solde de clôture entier porté en résultat ; reprise oubliée (résultat + 22 500) ; impôt différé actif (`JUR-G04`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 50 ; IAS 37 § 14 ; IAS 12 § 15 | Élimination ; impôt différé passif | [V] (application : S) | F04 R1 |

---

### 1.7 Contrat de clôtures pastorales (4 pts)

**Justification (1 pt).**
- Le contrat remplit un critère de comptabilisation progressive (le groupement obtient le contrôle des clôtures au fur et à mesure de la pose) : le produit est comptabilisé **progressivement**, selon le degré d'avancement [V norme sur les produits des contrats conclus avec des clients, § 35, 39 ; F04 R9] ; le manuel retient l'avancement mesuré par les coûts (point 3) (0,5 pt).
- PASTRÉLIS applique dans ses comptes individuels la méthode à l'achèvement, que le PCG permet [V PCG art. 622-2 ; F04 R9] : retraitement d'homogénéisation ; le résultat fiscal suit les comptes individuels : la marge constatée en consolidation sera imposée à l'achèvement, **impôt différé passif** [V F04 R9 ; IAS 12 § 15] (0,5 pt).

**Calculs (1 pt).**

| | Montant |
|---|---:|
| Pourcentage d'avancement (540 000 / 1 080 000) | **50 %** |
| Marge à terminaison (1 440 000 – 1 080 000) | 360 000 |
| Chiffre d'affaires à l'avancement (1 440 000 × 50 %) | **720 000** |
| Coûts engagés en 2026 | 540 000 |
| Marge à l'avancement (720 000 – 540 000 = 360 000 × 50 %) | **180 000** |
| Comptes individuels : travaux en cours, aucun chiffre d'affaires, aucune marge | 0 |

| | Réserves | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|---:|
| Marge à l'avancement | – | + 180 000 | Créance 720 000 – travaux en cours 540 000 |
| Impôt différé passif (25 %) | – | – 45 000 | IDP 45 000 |
| **Net** | – | **+ 135 000** | |

Le contrat ayant commencé en 2026, aucun effet n'est porté en réserves. Aucune facture n'ayant été émise, le chiffre d'affaires à l'avancement est un actif sur contrat, présenté ici au compte 4181.

**C2 – Bilan, 31/12/2026 – Contrat de clôtures pastorales à l'avancement** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4181 | Clients – factures à établir (actif sur contrat : 1 440 000 × 50 %) | 720 000 | |
| 335 | Travaux en cours (annulation) | | 540 000 |
| IDP | Impôt différé passif (180 000 × 25 %) | | 45 000 |
| RST.PASTRELIS | Résultat PASTRÉLIS (180 000 × 75 %) | | 135 000 |

**C2R – Compte de résultat** (1 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7133 | Variation des en-cours de production de biens (annulation) | 540 000 | |
| CH_ID | Charge d'impôt différé (180 000 × 25 %) | 45 000 | |
| RES_CR | Résultat | 135 000 | |
| 704 | Travaux (chiffre d'affaires à l'avancement) | | 720 000 |

**Réponses tolérées** : créance présentée sur un compte d'actif sur contrat sans numéro PCG ; chiffre d'affaires porté au compte 706.

**Erreurs fréquentes** : marge calculée sur le prix (1 440 000 × 50 % sans déduire les coûts) ; travaux en cours maintenus à l'actif en plus de la créance ; impôt différé oublié ou actif ; écart porté en réserves (`JUR-G04`, `JUR-G06`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Norme sur les produits des contrats conclus avec des clients, § 35, 39 | Comptabilisation progressive ; degré d'avancement | [V] | F04 R9 |
| PCG art. 622-2 | Achèvement ou avancement dans les comptes individuels | [V] | F04 R9 |
| IAS 12 § 15 | Impôt différé passif | [V] | F04 R9 |

---

### 1.8 a Subvention d'investissement (2,5 pts)

**Justification (1 pt).** Selon IAS 20, une subvention liée à un actif est comptabilisée en résultat de façon systématique sur les périodes où l'entité comptabilise les coûts qu'elle compense, ici l'amortissement de la chaîne ; elle est présentée **soit en produits différés, soit en déduction de la valeur comptable de l'actif**, jamais en capitaux propres [V IAS 20 § 12, 24, 26 ; F04 R10]. Les comptes individuels la présentent en capitaux propres (comptes 131 et 139) [V F04 R10] : le groupe la reclasse en produits différés (manuel, point 4).

**Montants (0,5 pt).** Subvention : 2 400 000 × 20 % = 480 000 € ; reprise annuelle 480 000 / 8 = 60 000 € ; reprises cumulées au 31/12/2026 : 120 000 € ; **solde reclassé : 360 000 €**.

**Incidences (0,5 pt).** **Résultat : aucune** ; la quote-part de 60 000 € (compte 747) reste en résultat, en autres produits (reprise du produit différé). **Capitaux propres consolidés : – 360 000 €**, montant reclassé au passif ; aucun impôt différé (hypothèse de l'annexe 1.6). **Autre présentation** : en déduction de la chaîne, dont la valeur nette consolidée serait de 1 800 000 – 360 000 = 1 440 000 € ; la quote-part de 60 000 € disparaîtrait alors des produits et viendrait réduire la dotation aux amortissements ; même résultat, même effet sur les capitaux propres.

**C3 – Bilan, 31/12/2026 – Subvention reclassée en produits différés** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 131 | Subventions d'investissement octroyées | 480 000 | |
| 139 | Subventions d'investissement inscrites au compte de résultat (60 000 × 2) | | 120 000 |
| 487 | Produits constatés d'avance – produits différés de subvention | | 360 000 |

Aucune écriture au compte de résultat : la reprise de 2026 garde son montant.

**Réponses tolérées** : écriture en déduction de l'actif (débit 131 480 000 et 2815 120 000 ; crédit 139 120 000 et 2154 480 000, puis débit 747 et crédit 68112 pour 60 000) si la présentation retenue est annoncée (0,25 pt perdu, le manuel imposant les produits différés).

**Erreurs fréquentes** : subvention maintenue en capitaux propres ; reprise de 2026 annulée ; impôt différé calculé malgré l'hypothèse (`JUR-G06`, `JUR-F07`).

### 1.8 b Gain de change latent sur la créance en dollars (2,5 pts)

**Justification (1 pt).** Selon le PCG, la créance est convertie au cours de clôture et l'écart est inscrit dans un compte transitoire, sans produit pour un gain latent [V PCG art. 420-5 ; F04 R12]. Selon IAS 21, un élément monétaire en devise est converti au cours de clôture et l'écart de change est comptabilisé **en résultat** de la période [V IAS 21 § 23 a), 28 ; F04 R12].

**Calculs et incidences (0,75 pt).** Créance au cours de facturation : 690 000 / 1,20 = 575 000 € ; au cours de clôture : 690 000 / 1,15 = 600 000 € ; **gain latent 25 000 €**, inscrit au compte 4771. En consolidation : **gain de change de 25 000 € en résultat** (créance commerciale : compte 756), **résultat + 25 000 €**, capitaux propres + 25 000 € ; la créance reste à 600 000 €. **Impôt différé : aucun** : l'écart est compris dans le résultat imposable de 2026 (hypothèse de l'annexe 1.6) ; la base fiscale de la créance (600 000 €) égale sa valeur IFRS [V IAS 12 § 5, 24 ; S F04 § 26.1].

**C4 – Bilan, 31/12/2026 – Gain de change latent porté en résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4771 | Différences de conversion – augmentation des créances | 25 000 | |
| RST.PASTRELIS | Résultat PASTRÉLIS | | 25 000 |

**C4R – Compte de résultat** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 25 000 | |
| 756 | Gains de change sur créances et dettes commerciales | | 25 000 |

**Réponses tolérées** : gain porté au compte 766 (gains de change financiers), si le traitement en résultat est justifié.

**Erreurs fréquentes** : créance ramenée au cours de facturation ; impôt différé passif de 6 250 € malgré l'hypothèse ; gain porté en autres éléments du résultat global (confusion avec la conversion des filiales) (`JUR-G06`, `JUR-F07`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 20 § 12, 24, 26 ; PCG comptes 131, 139, 747 | Subventions liées à des actifs ; présentation | [V] ; impôt différé : hypothèse de l'énoncé | F04 R10 |
| IAS 21 § 23, 28 ; PCG art. 420-5 | Écarts de change sur éléments monétaires | [V] ; impôt différé : hypothèse de l'énoncé | F04 R12, § 26.1 |

---

### 1.9 Conversion de PASTRÉLIS New Zealand (4 pts)

**Monnaie fonctionnelle et méthode (1 pt).** Indicateurs principaux : les **prix de vente** sont fixés et réglés en NZD, au vu de la concurrence néo-zélandaise ; les **coûts** de main-d'œuvre (38 salariés) et 70 % des achats sont payés en NZD [V IAS 21 § 9 ; F04 § 14.1]. Indicateurs complémentaires : **financement** par un emprunt bancaire en NZD, **trésorerie** conservée en NZD, aucun dividende remonté, direction autonome pour ses prix et ses recrutements [V § 10, 11]. Seuls les modules achetés à PASTRÉLIS en euros (30 % des achats) pointent vers l'euro ; les facteurs du § 9 l'emportent [V § 12] : monnaie fonctionnelle = **NZD**. Elle diffère de la monnaie de présentation du groupe : **méthode du cours de clôture** ; écarts en autres éléments du résultat global [V § 39, 41 ; F04 R13, § 14.2 ; manuel, point 5].

**Bilan et résultat convertis (1,5 pt).**

| Poste | NZD | Cours | Euros |
|---|---:|---:|---:|
| Immobilisations corporelles | 4 940 000 | 1,90 | 2 600 000 |
| Stocks | 1 710 000 | 1,90 | 900 000 |
| Clients | 1 520 000 | 1,90 | 800 000 |
| Trésorerie | 855 000 | 1,90 | 450 000 |
| **Total de l'actif** | **9 025 000** | | **4 750 000** |
| Capital | 2 700 000 | 1,80 (historique) | 1 500 000 |
| Réserves | 1 980 000 | contre-valeur historique | 1 050 000 |
| Résultat de 2026 | 925 000 | 1,85 | 500 000 |
| Écart de conversion cumulé (solde) | | | – 100 000 |
| **Capitaux propres** | **5 605 000** | | **2 950 000** |
| Emprunt bancaire | 2 470 000 | 1,90 | 1 300 000 |
| Fournisseurs et autres dettes | 950 000 | 1,90 | 500 000 |
| **Total du passif** | **9 025 000** | | **4 750 000** |

Contrôle : 5 605 000 / 1,90 = 2 950 000 €.

| Résultat converti | NZD | Cours | Euros |
|---|---:|---:|---:|
| Chiffre d'affaires | 9 250 000 | 1,85 | 5 000 000 |
| Charges d'exploitation | – 7 862 500 | 1,85 | – 4 250 000 |
| Charges financières | – 92 500 | 1,85 | – 50 000 |
| Impôt sur les bénéfices | – 370 000 | 1,85 | – 200 000 |
| **Résultat net** | **925 000** | | **500 000** |

**Écart né en 2026 et répartition (1,5 pt).**

| Origine | Calcul | Écart |
|---|---|---:|
| Capitaux propres d'ouverture (4 680 000 NZD) | 4 680 000 / 1,90 – 4 680 000 / 1,80 = 2 463 158 – 2 600 000 | – 136 842 |
| Résultat de 2026 | 925 000 / 1,90 – 500 000 = 486 842 – 500 000 | – 13 158 |
| **Écart de conversion de 2026** | | **– 150 000** |
| dont propriétaires de PASTRÉLIS (75 %) | | – 112 500 |
| dont PNC (25 %) | | – 37 500 |

Écart cumulé au 31/12/2026 : + 50 000 – 150 000 = **– 100 000 €** (égal au solde du bilan converti : 2 950 000 – 1 500 000 – 1 050 000 – 500 000), dont **– 75 000 €** pour le groupe et – 25 000 € pour les PNC. L'écart de 2026 (– 150 000 €) est l'**autre élément du résultat global** de l'exercice, reclassable en résultat lors de la sortie de la filiale [V IAS 21 § 48 ; F14 § 2.3] ; le cumul est présenté dans une composante distincte des capitaux propres, la part des PNC dans leur poste [V § 41].

**Réponses tolérées** : écart de 2026 obtenu par différence (2 950 000 – 2 600 000 – 500 000), sans décomposition (0,25 pt perdu) ; bilan converti présenté sans le compte de résultat détaillé, si le résultat converti est justifié.

**Erreurs fréquentes** : euro retenu comme monnaie fonctionnelle à cause des achats à la mère ; méthode du cours historique ; réserves converties au cours de clôture ; écart cumulé présenté comme l'autre élément du résultat global de 2026 ; écart attribué en totalité au groupe (`JUR-G01`, `JUR-F07`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 21 § 9 à 12 | Monnaie fonctionnelle | [V] | F04 § 14.1 |
| IAS 21 § 39 à 41, 48 | Cours de clôture ; écarts en autres éléments du résultat global ; part des PNC ; reclassement à la sortie | [V] ; capitaux propres au cours historique : [S] | F04 R13, § 14.2 |

---

### 1.10 Plus-value interne descendante et autres opérations internes (3,5 pts)

**Plus-value sur la machine (1,5 pt).**
- Plus-value interne : 280 000 – 200 000 = **80 000 €**, éliminée à 100 % : la machine est ramenée à sa valeur pour le groupe [V IFRS 10 B86 c) ; F04 R14].
- Amortissement de 2026 chez PIQUELANE : 280 000 / 5 × 6/12 = 28 000 € ; pour le groupe, la machine continue de s'amortir sur sa valeur d'origine : 400 000 / 10 × 6/12 = 20 000 € (même durée restante de 5 ans) ; **amortissement excédentaire repris : 8 000 €**.
- Effet avant impôt : – 80 000 + 8 000 = – 72 000 € ; la valeur consolidée de la machine (400 000 – 220 000 = 180 000 €) est inférieure à sa base fiscale chez PIQUELANE (280 000 – 28 000 = 252 000 €) : **impôt différé actif 18 000 €** (72 000 × 25 %) ; **résultat – 54 000 €**.
- **Opération descendante** : la vendeuse est PASTRÉLIS, société mère ; le résultat éliminé est imputé à son résultat (manuel, point 7) et supporté **en totalité par le groupe**, même si la machine figure chez PIQUELANE, détenue à 45 % : les PNC de PIQUELANE n'en supportent rien [V F04 R14, § 28.3, § 31].

**C5 – Bilan – Élimination de la plus-value sur la machine d'extrusion** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2154 | Matériels industriels (400 000 – 280 000 : valeur d'origine rétablie) | 120 000 | |
| IDA | Impôt différé actif (72 000 × 25 %) | 18 000 | |
| RST.PASTRELIS | Résultat PASTRÉLIS, société vendeuse (72 000 × 75 %) | 54 000 | |
| 2815 | Amortissements du matériel industriel ((200 000 + 20 000) – 28 000) | | 192 000 |

**C5R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 757 | Produits des cessions d'immobilisations incorporelles et corporelles (PASTRÉLIS) | 280 000 | |
| 657 | Valeurs comptables des immobilisations cédées (PASTRÉLIS) | | 200 000 |
| 68112 | Dotations aux amortissements des immobilisations corporelles (28 000 – 20 000) | | 8 000 |
| CH_ID | Produit d'impôt différé | | 18 000 |
| RES_CR | Résultat | | 54 000 |

**Autres opérations internes (1 pt).**
- **C6 – Bilan** : débit 401 Fournisseurs (PASTRÉLIS) 310 000 ; crédit 411 Clients (PIQUELANE) 310 000. **C6R** : débit 701 Ventes de produits finis (PIQUELANE) 2 760 000 ; crédit 607 Achats de marchandises (PASTRÉLIS) 2 760 000. Aucun piquet en stock : pas de marge à éliminer.
- **C7 – Bilan** : débit 404 Fournisseurs d'immobilisations (PIQUELANE) 100 000 ; crédit 462 Créances sur cessions d'immobilisations (PASTRÉLIS) 100 000.
- **C8 – Dividende de PIQUELANE** : il provient de résultats déjà compris dans les réserves consolidées ; les 90 000 € reçus par PASTRÉLIS sont retirés de son résultat et reclassés dans ses réserves, où ils compensent la baisse des réserves de PIQUELANE attribuable au groupe ; les 110 000 € versés aux autres associés réduisent les PNC (question 1.12 a et 1.13) ; aucun effet d'impôt (hypothèse de l'annexe 1.8) [V F04 R14 ; IFRS 10 B86 c)].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.PASTRELIS | C8 – Bilan : résultat PASTRÉLIS | 90 000 | |
| RSV.PASTRELIS | Réserves PASTRÉLIS | | 90 000 |
| 7611 | C8R – Revenus des titres de participation (PASTRÉLIS) | 90 000 | |
| RES_CR | Résultat | | 90 000 |

**Réponses tolérées** : machine ramenée à sa valeur nette (débit 2154 crédit 2815 remplacés par un crédit net de 72 000 au compte 2154) si la valeur nette consolidée (180 000 €) est exacte ; dividende éliminé pour 200 000 € si les PNC sont réduites de 110 000 € par ailleurs.

**Erreurs fréquentes** : plus-value partagée 45 / 55 comme une opération montante ; amortissement excédentaire oublié (résultat – 60 000) ; impôt différé passif ; dividende éliminé pour 200 000 € dans le résultat de PASTRÉLIS (`JUR-G01`, `JUR-G04`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 B86 c) | Élimination des profits internes compris dans des actifs | [V] | F04 R14 |
| Imputation à la société vendeuse ; opération descendante | Manuel du groupe | [S] | F04 § 21.3, § 28.3, § 31 |
| IAS 12 § 24 | Impôt différé actif (base fiscale supérieure à la valeur consolidée) | [V] | F04 R14 |

---

### 1.11 a Actif net identifiable de TRACÉLIO et goodwill partiel (2,5 pts)

**Contrepartie transférée (0,5 pt).** Prix payé comptant 2 100 000 € + **juste valeur du complément de prix à la date d'acquisition 120 000 €** = **2 220 000 €** : la contrepartie éventuelle fait partie de la contrepartie transférée, pour sa juste valeur à la date d'acquisition [V IFRS 3 § 37, 39 ; F05 § 10].

**Actif net identifiable au 01/07/2026 (0,75 pt).**

| Éléments | Montant |
|---|---:|
| Capitaux propres de TRACÉLIO (500 000 + 1 300 000 + 100 000) | 1 900 000 |
| Marque, à la juste valeur | + 400 000 |
| Impôt différé passif (400 000 × 25 % ; base fiscale nulle) | – 100 000 |
| **Actif net identifiable à la juste valeur** | **2 200 000** |

La marque, créée en interne et jamais comptabilisée, est un actif identifiable de l'entreprise acquise, comptabilisé séparément du goodwill [V IFRS 3 § 13, 18 ; F03 § 29.2] ; non amortie, elle donne tout de même lieu à un impôt différé passif : en IFRS, seule la comptabilisation initiale du goodwill y échappe [V IFRS 3 § 24 ; IAS 12 § 15 a) ; F05 § 5]. Le résultat du premier semestre fait partie des capitaux propres acquis : seuls les produits et charges postérieurs au 01/07/2026 entrent dans les comptes consolidés [V IFRS 10 B88 ; F05 § 13].

**Goodwill partiel et PNC (0,75 pt).** PNC évaluées à leur quote-part de l'actif net identifiable (manuel, point 6) : 30 % × 2 200 000 = **660 000 €** [V IFRS 3 § 19 ; F05 § 2]. Goodwill = 2 220 000 + 660 000 – 2 200 000 = 2 220 000 – 70 % × 2 200 000 = **680 000 €**, entièrement attribuable aux propriétaires de PASTRÉLIS [V IFRS 3 § 32 ; F05 § 2.1].

**Frais et suivi (0,5 pt).** Les frais d'acquisition (50 000 €) sont des **charges** : déjà en charges chez PASTRÉLIS, ils n'appellent aucun retraitement et n'entrent pas dans le goodwill [V IFRS 3 § 53 ; F05 § 2]. Le goodwill **n'est pas amorti** ; il fait l'objet d'un examen annuel dont le calcul n'est pas au programme ; aucune perte de valeur n'est à constater en 2026 (manuel, point 6) [V F05 § 2].

**Réponses tolérées** : marque présentée nette d'impôt (300 000).

**Erreurs fréquentes** : complément de prix ignoré (goodwill 560 000) ou retenu pour 300 000 € (goodwill 860 000) ou pour sa juste valeur de clôture ; frais ajoutés au coût (règle du règlement ANC) ; impôt différé sur la marque oublié (goodwill 580 000) (`JUR-G02`, `JUR-G04`).

### 1.11 b Marque, complément de prix et élimination des titres (2,5 pts)

**Complément de prix au 31/12/2026 (0,75 pt).** L'obligation de payer un montant en trésorerie est un **passif financier** [V IFRS 3 § 40 ; F05 § 10]. Sa hausse de juste valeur (150 000 – 120 000 = 30 000 €) résulte d'**événements postérieurs à l'acquisition** (commandes d'octobre à décembre 2026) : elle ne modifie pas le goodwill ; le passif est évalué à la juste valeur à chaque clôture, **la variation étant comptabilisée en résultat** [V IFRS 3 § 58 b) ; IFRS 9 § 4.2.1 e) ; F05 § 10] : **charge de 30 000 €**, sans impôt différé (hypothèse de l'annexe 1.9), imputée au résultat de PASTRÉLIS, débitrice du complément.

**C9 – Bilan de TRACÉLIO retraité – Marque à la date d'acquisition** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 205 | Marques – marque TRACÉLIO (juste valeur) | 400 000 | |
| IDP | Impôt différé passif (400 000 × 25 %) | | 100 000 |
| RSV.TRACELIO | Réserves TRACÉLIO – écart d'évaluation net | | 300 000 |

**C10 – Bilan – Complément de prix de TRACÉLIO** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 261.PASTRELIS | Titres de participation TRACÉLIO (juste valeur du complément au 01/07/2026) | 120 000 | |
| RST.PASTRELIS | Résultat PASTRÉLIS (150 000 – 120 000, aucun impôt différé) | 30 000 | |
| 1687 | Autres dettes – complément de prix (juste valeur au 31/12/2026) | | 150 000 |

**C10R – Compte de résultat**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 668 | Autres charges financières – variation de juste valeur du complément de prix | 30 000 | |
| RES_CR | Résultat | | 30 000 |

**C11 – Bilan – Élimination des titres TRACÉLIO à la date d'acquisition** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.TRACELIO | Capital TRACÉLIO | 500 000 | |
| RSV.TRACELIO | Réserves au 01/07/2026, marque nette comprise (1 300 000 + 300 000) | 1 600 000 | |
| RST.TRACELIO | Résultat du premier semestre 2026, acquis | 100 000 | |
| EA | Goodwill | 680 000 | |
| 261.PASTRELIS | Titres de participation TRACÉLIO (2 100 000 + 120 000) | | 2 220 000 |
| RSV_M | PNC à la date d'acquisition (30 % × 2 200 000) | | 660 000 |

**Réponses tolérées** : C9 et C11 réunies en une écriture ; variation du complément présentée en résultat opérationnel (autres charges), si le traitement en résultat est justifié.

**Erreurs fréquentes** : variation du complément ajoutée au goodwill ; complément porté en capitaux propres ; résultat du premier semestre laissé dans le résultat consolidé ; élimination faite sur les capitaux propres de clôture (`JUR-F03`, `JUR-F04`, `JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 13, 18, 19, 24, 32, 37, 39, 40, 53 | Actifs identifiables ; PNC ; goodwill ; contrepartie éventuelle ; frais | [V] | F05 § 2, § 2.1, § 10 ; F03 § 29.2 |
| IFRS 3 § 58 b) ; IFRS 9 § 4.2.1 e) | Réévaluation de la contrepartie éventuelle en résultat | [V] ; goodwill inchangé : [S] | F05 § 10, § 17 |
| IAS 12 § 15 a) ; IFRS 10 B88 | Impôt différé sur la marque ; date d'entrée des produits et charges | [V] | F05 § 5, § 13 |

---

### 1.12 a Partage de PIQUELANE, de PASTRÉLIS New Zealand et de TRACÉLIO (2,5 pts)

**PIQUELANE (1 pt).** Capitaux propres retraités : capital 1 000 000 ; réserves 1 800 000 + 120 000 (C1) = **1 920 000** ; résultat 500 000 + 15 000 (C1) = **515 000** (la plus-value interne est imputée à PASTRÉLIS, question 1.10). Titres souscrits au pair à la création : aucun goodwill.

| | Total | Groupe (45 %) | PNC (55 %) |
|---|---:|---:|---:|
| Capital et réserves | 2 920 000 | 1 314 000 | 1 606 000 |
| Titres éliminés | | – 450 000 | – |
| **Réserves** | | **864 000** | **1 606 000** |
| **Résultat** | 515 000 | **231 750** | **283 250** |
| PNC au 31/12/2026 | | | **1 889 250** |

**C12 – Bilan**

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.PIQUELANE | Capital PIQUELANE | 1 000 000 | |
| RSV.PIQUELANE | Réserves PIQUELANE retraitées | 1 920 000 | |
| RST.PIQUELANE | Résultat PIQUELANE retraité | 515 000 | |
| 261.PASTRELIS | Titres de participation PIQUELANE | | 450 000 |
| RSV_G | Réserves consolidées – part du groupe | | 864 000 |
| RST_G | Résultat consolidé – part du groupe | | 231 750 |
| RSV_M | PNC – réserves | | 1 606 000 |
| RST_M | PNC – résultat | | 283 250 |

**PASTRÉLIS New Zealand (0,75 pt).** Capitaux propres convertis : capital 1 500 000 ; réserves 1 050 000 ; résultat 500 000 ; écart de conversion – 100 000 ; titres 1 125 000 (75 % × 1 500 000).

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.NZ | C13 – Capital PASTRÉLIS New Zealand (2 700 000 NZD / 1,80) | 1 500 000 | |
| RSV.NZ | Réserves à leur contre-valeur historique | 1 050 000 | |
| RST.NZ | Résultat converti | 500 000 | |
| ECV_G | Écart de conversion – part du groupe (75 % × 100 000) | 75 000 | |
| ECV_M | Écart de conversion – PNC (25 % × 100 000) | 25 000 | |
| 261.PASTRELIS | Titres de participation PASTRÉLIS New Zealand | | 1 125 000 |
| RSV_G | Réserves consolidées – part du groupe (75 % × 2 550 000 – 1 125 000) | | 787 500 |
| RST_G | Résultat consolidé – part du groupe (75 % × 500 000) | | 375 000 |
| RSV_M | PNC – réserves (25 % × 2 550 000) | | 637 500 |
| RST_M | PNC – résultat (25 % × 500 000) | | 125 000 |
| ECV.NZ | Écart de conversion du bilan converti (solde débiteur) | | 100 000 |

PNC au 31/12/2026 : 637 500 + 125 000 – 25 000 = **737 500 €** (25 % × 2 950 000).

**TRACÉLIO (0,75 pt).** Après C9 à C11, il reste le résultat du second semestre, partagé 70 / 30 : **C14 – Bilan** : débit RST.TRACELIO 250 000 ; crédit RST_G 175 000, RST_M 75 000. Réserves du groupe : 70 % × 2 200 000 – 2 220 000 = – 680 000 €, compensées par le goodwill (680 000 €) : contribution nulle aux réserves consolidées l'année de l'entrée. PNC au 31/12/2026 : 660 000 + 75 000 = **735 000 €** (30 % × 2 450 000).

**Réponses tolérées** : partage présenté sous forme de tableaux sans écritures (0,5 pt perdu) ; écart de conversion des PNC compris dans leurs réserves.

**Erreurs fréquentes** : PIQUELANE partagée 56,25 / 43,75 (pourcentage de contrôle) ; dérogatoires laissés en capitaux propres ; résultat annuel de TRACÉLIO (350 000) partagé ; écart de conversion attribué au seul groupe (`JUR-G03`, `JUR-G04`).

### 1.12 b Mise en équivalence de CLAVERNE Pose (1 pt)

| | CLAVERNE Pose (30 %) |
|---|---:|
| Capitaux propres au 31/12/2026 | 850 000 |
| **Valeur d'équivalence** (30 % × 850 000) (0,5 pt) | **255 000** |
| Titres (souscrits au pair, sans goodwill) | 60 000 |
| **Quote-part du résultat** (30 % × 150 000) | **45 000** |
| **Réserves** (30 % × 700 000 – 60 000) | **150 000** |

La participation est comptabilisée au coût, puis ajustée de la quote-part de l'actif net ; la quote-part du résultat entre dans le résultat [V IAS 28 § 3, 10 ; F05 § 4]. Quote-part du résultat, réserves et écriture : 0,5 pt.

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | C15 – Titres mis en équivalence CLAVERNE Pose | 255 000 | |
| 261.PASTRELIS | Titres de participation CLAVERNE Pose | | 60 000 |
| RSV_G | Réserves consolidées – part du groupe | | 150 000 |
| RST_G | Résultat consolidé – part du groupe | | 45 000 |
| RES_CR | C15R – Résultat | 45 000 | |
| QP_MEE | Quote-part du résultat net des entreprises associées | | 45 000 |

**Erreurs fréquentes** : CLAVERNE Pose intégrée ligne à ligne ; valeur d'équivalence diminuée des titres (`JUR-G03`).

### 1.12 c Capitaux propres consolidés au 31/12/2026 (1,5 pt)

**Barème** : capitaux propres attribuables aux propriétaires (capital, réserves, résultat, écart de conversion) 0,75 pt ; PNC, dont leur résultat, et résultat de l'ensemble 0,75 pt.

**PASTRÉLIS retraitée** : réserves 8 000 000 + 90 000 (C8) = **8 090 000 €** ; résultat 2 400 000 – 90 000 (C8) + 135 000 (C2) + 25 000 (C4) – 54 000 (C5) – 30 000 (C10) = **2 386 000 €** ; la subvention (360 000 €) est sortie des capitaux propres (C3).

| Société | Réserves consolidées | Résultat part du groupe | Écart de conversion | PNC | dont résultat des PNC |
|---|---:|---:|---:|---:|---:|
| PASTRÉLIS (retraitée) | 8 090 000 | 2 386 000 | – | – | – |
| PIQUELANE | 864 000 | 231 750 | – | 1 889 250 | 283 250 |
| PASTRÉLIS New Zealand | 787 500 | 375 000 | – 75 000 | 737 500 | 125 000 |
| TRACÉLIO (goodwill compris) | 0 | 175 000 | – | 735 000 | 75 000 |
| CLAVERNE Pose | 150 000 | 45 000 | – | – | – |
| **Total** | **9 891 500** | **3 212 750** | **– 75 000** | **3 361 750** | **483 250** |

| Capitaux propres consolidés au 31/12/2026 | Montant |
|---|---:|
| Capital (celui de PASTRÉLIS) | 6 000 000 |
| Réserves consolidées | 9 891 500 |
| Résultat attribuable aux propriétaires de PASTRÉLIS | 3 212 750 |
| Écart de conversion | – 75 000 |
| **Capitaux propres attribuables aux propriétaires de PASTRÉLIS** | **19 029 250** |
| Participations ne donnant pas le contrôle (dont résultat 483 250) | 3 361 750 |
| **Total des capitaux propres** | **22 391 000** |

**Résultat net de l'ensemble consolidé** : 3 212 750 + 483 250 = **3 696 000 €** (2 386 000 + 515 000 + 500 000 + 250 000 + 45 000).

**Contrôle (non noté).** Capitaux propres individuels de PASTRÉLIS, PIQUELANE et TRACÉLIO (16 760 000 + 3 480 000 + 2 150 000 = 22 390 000) – subvention reclassée (360 000) + actif net converti de PASTRÉLIS New Zealand (2 950 000) – impôt différé des dérogatoires (45 000) + marge nette du contrat (135 000) + gain de change (25 000) – plus-value interne nette (54 000) + marque nette (300 000) + goodwill (680 000) – dette de complément (150 000) – titres éliminés (450 000 + 1 125 000 + 2 100 000 = 3 675 000) + titres CLAVERNE Pose réévalués (255 000 – 60 000 = 195 000) = **22 391 000 €**.

**Réponses tolérées** : écart de conversion regroupé avec les réserves s'il est identifié ; réserves et résultat présentés sur une seule ligne (13 104 250 €).

**Erreurs fréquentes** : PNC présentées hors des capitaux propres (présentation du règlement ANC) ; subvention laissée dans les capitaux propres (19 389 250) ; dividende de PIQUELANE compté deux fois (`JUR-G04`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86, B94 | Élimination des titres ; PNC dans les capitaux propres ; attribution du résultat | [V] | F05 § 3 ; F14 § 2.4 |
| IAS 28 § 3, 10 | Mise en équivalence | [V] | F05 § 4 |

---

### 1.13 État des variations des capitaux propres consolidés de 2026 (3,5 pts)

**Tableau (2,5 pts).**

| | Capital | Réserves et résultats consolidés | Écart de conversion | Total attribuable aux propriétaires | PNC | Total des capitaux propres |
|---|---:|---:|---:|---:|---:|---:|
| **Au 31/12/2025** | 6 000 000 | 10 691 500 | 37 500 | 16 729 000 | 2 366 000 | 19 095 000 |
| Résultat net de 2026 | | 3 212 750 | | 3 212 750 | 483 250 | 3 696 000 |
| Autres éléments du résultat global : écarts de conversion | | | – 112 500 | – 112 500 | – 37 500 | – 150 000 |
| **Résultat global de 2026** | | 3 212 750 | – 112 500 | **3 100 250** | **445 750** | **3 546 000** |
| Dividendes versés | | – 800 000 | | – 800 000 | – 110 000 | – 910 000 |
| Acquisition de TRACÉLIO : PNC à la date d'acquisition | | | | | 660 000 | 660 000 |
| **Au 31/12/2026** | **6 000 000** | **13 104 250** | **– 75 000** | **19 029 250** | **3 361 750** | **22 391 000** |

Contrôles : 10 691 500 + 3 212 750 – 800 000 = 13 104 250 = 9 891 500 + 3 212 750 ; 37 500 – 112 500 = – 75 000 ; 2 366 000 + 483 250 – 37 500 – 110 000 + 660 000 = 3 361 750. Les PNC d'ouverture se retrouvent : 55 % × (1 000 000 + 2 000 000 + 120 000) + 25 % × 2 600 000 = 1 716 000 + 650 000 = 2 366 000 €.

L'état présente le **résultat global**, séparé entre propriétaires et PNC, et, pour chaque composante, le rapprochement entre l'ouverture et la clôture en distinguant le **résultat net**, les **autres éléments du résultat global** et les **transactions avec les propriétaires** (dividendes) [V IAS 1 § 106 ; F14 § 2.4] ; le solde cumulé de l'écart de conversion est une composante distincte [V § 108]. Les PNC nées de l'acquisition de TRACÉLIO augmentent la colonne des PNC sans toucher la part des propriétaires. Le montant du dividende par action peut figurer dans l'état ou dans les notes [V § 107].

**Règlement ANC n° 2020-01 (1 pt).** L'analyse de la variation des capitaux propres n'y est pas un état de synthèse : elle figure **dans l'annexe**, sous forme de tableau décomposant capital, primes, réserves, résultat, écarts de conversion et réévaluation [V art. 111-4, 282-26 ; F14 § 1.1, § 1.4] ; il n'existe ni résultat global ni autres éléments du résultat global, l'écart de conversion figurant directement en capitaux propres [V F14 § 1.1] ; les **intérêts minoritaires** forment une rubrique distincte des capitaux propres part du groupe et leur analyse dans le tableau est facultative [V art. 281-1, 282-26 ; F14 § 1.2, § 1.4].

**Réponses tolérées** : colonne du résultat de l'exercice séparée des réserves, avec l'affectation du résultat de 2025 sur une ligne propre, si les totaux sont exacts ; résultat global présenté sous le tableau.

**Erreurs fréquentes** : écart de conversion cumulé (– 100 000) porté en mouvement de l'exercice ; dividende de PIQUELANE versé à PASTRÉLIS (90 000) porté en mouvement ; acquisition de TRACÉLIO portée dans la part des propriétaires ; subvention présentée comme une composante des capitaux propres (`JUR-F07`).

**Références normatives (1.13)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 106 à 108 | Contenu de l'état des variations des capitaux propres | [V] | F14 § 2.4 |
| Règlement ANC n° 2020-01, art. 111-4, 281-1, 282-26 | Analyse de la variation dans l'annexe ; intérêts minoritaires | [V] | F14 § 1.1, § 1.2, § 1.4 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Apport partiel d'actif ou vente de l'atelier ; texte comptable | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : conditions, impôt comparé avec une vente, actions reçues, obligations de VOLÉTRINE | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Valeur unitaire, nombre exact et nombre retenu d'actions, augmentation de capital, répartition du capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 3 |
| 2.4 Soulte, limite légale, condition fiscale, équité | `1.2.b` Déterminer une soulte simple et vérifier sa légalité | 2 |
| 2.5 Contrôle distinct, apport à l'envers, valeur comptable, rôle des valeurs du traité | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 2 |
| 2.6 Apports aux valeurs comptables, dérogatoires, libération, prime, valeur des actions reçues | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3 |
| 2.7 a) VOLÉTRINE : capital, prime, soulte, apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2,25 |
| 2.7 b) LAMBRÉVAL : apport et rémunération | `1.3.a` | 1,75 |
| 2.8 Les 400 actions déjà détenues : sort, reclassement, participation | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 1,5 |
| 2.9 Dérogatoires chez les deux sociétés, frais, créance réciproque ; prime finale | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 3 |
| 2.10 Note aux deux dirigeants | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 2 |
| **Total** | | **25** |

---

### 2.1 Apport partiel d'actif ou vente de l'atelier (2 pts)

- *Qualification (0,5 pt).* Le projet de traité prévoit un **apport partiel d'actif d'une branche d'activité** : LAMBRÉVAL apporte à VOLÉTRINE l'ensemble des actifs et des passifs de son atelier de volets et de portails, qui forme une branche autonome (bâtiment séparé, machines, encadrement, stock, clients et fournisseurs propres, comptabilité distincte), et reçoit **en échange des actions VOLÉTRINE** [V PCG art. 710-2, F01 § 1 ; annexe 2.6]. LAMBRÉVAL **n'est pas dissoute** : elle continue de fabriquer lambris et bardages et devient associée de VOLÉTRINE pour une part plus importante. Les sociétés soumettent l'apport au **régime juridique des scissions**, ce qui rend applicable la limite légale de la soulte (2.4) [V C. com. L. 236-27, al. 1, F01 § 4].
- *Ce que reçoit LAMBRÉVAL (0,5 pt).* Par une **vente**, LAMBRÉVAL recevrait un **prix en trésorerie** (3 000 000 €), perdrait tout lien avec l'atelier, hormis ses 10 % de VOLÉTRINE, et serait imposée immédiatement sur la plus-value (2.2). Par l'**apport**, elle reçoit des **titres** de VOLÉTRINE (11 538 actions, 2.3) et une soulte minime (120 €, 2.4) : la valeur de l'atelier reste investie dans VOLÉTRINE, que LAMBRÉVAL contrôlera (76,83 %, 2.3).
- *Ce qu'exige chaque voie de VOLÉTRINE ; faisabilité (0,5 pt).* La vente obligerait VOLÉTRINE à payer 3 000 000 €, alors qu'elle ne peut réunir que 150 000 + 1 200 000 = **1 350 000 €** (annexe 2.2) : la vente n'est **pas réalisable** sans autre financement. L'apport n'exige aucun décaissement, sauf la soulte : VOLÉTRINE **augmente son capital** de 1 153 800 € et constate une prime d'apport (2.3 et 2.6).
- *Souhaits et texte comptable (0,5 pt).* L'apport répond au souhait de Mme CABRESPINE : LAMBRÉVAL se recentre sur les lambris, l'atelier reste sous son contrôle à travers VOLÉTRINE, et l'opération ne coûte pas d'impôt immédiat (2.2). Il ne répond qu'en partie à celui de M. MALAVIEILLE : VOLÉTRINE s'agrandit, mais il devient minoritaire (23,17 %) et ne pourra rester président qu'avec l'accord de LAMBRÉVAL. L'opération est enregistrée dans les comptes individuels des deux sociétés selon le **titre VII du livre II du PCG** (règlement ANC n° 2014-03 modifié), qui vise les apports partiels d'actif, soumis ou non au régime des scissions [V art. 710-1 et 710-2, F01 § 1].

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions (1 pt).* Les deux sociétés relèvent de l'impôt sur les sociétés [V CGI art. 210 C-1, F02 § 1]. L'atelier est une **branche complète d'activité** : un ensemble capable de fonctionner par ses propres moyens, apprécié dans l'organisation de LAMBRÉVAL (bâtiment séparé, machines, encadrement et personnel, clients, fournisseurs, comptabilité distincte), apporté avec tous les éléments liés à son exploitation et sans élément étranger (les 400 actions VOLÉTRINE, non rattachées à l'atelier, restent chez LAMBRÉVAL) [V BOI-IS-FUS-20-20 § 10, 110 et 120, F02 § 1]. Le régime de faveur s'applique alors **de plein droit** à l'apport partiel d'actif d'une branche complète : **aucun agrément** n'est nécessaire et, depuis 2018, **aucun engagement de conservation** des actions reçues n'est exigé de LAMBRÉVAL [V CGI art. 210 B-1 ; BOI-IS-FUS-20-40, F02 § 1]. La soulte, inférieure à la valeur d'une action VOLÉTRINE, ne fait pas obstacle au régime (2.4) [V BOI-IS-FUS-20-20 § 130]. L'opération répond à un motif économique (regroupement de deux fabrications concurrentes) [V CGI art. 210-0 A, III, F02 § 1].
- *Impôt de LAMBRÉVAL en 2027 du fait de l'opération (0,75 pt).*
  - **Vente pour 3 000 000 €** : plus-value imposable = prix – valeur fiscale de l'actif net cédé, soit 3 000 000 – (1 750 000 – 60 000) = 3 000 000 – 1 690 000 = **1 310 000 €** (les amortissements dérogatoires, déjà déduits, abaissent la valeur fiscale du matériel) ; impôt : 1 310 000 × 25 % = **327 500 €**, dû sur le résultat de 2027.
  - **Apport sous le régime de faveur** : les plus-values latentes sur les éléments apportés ne sont pas imposées chez LAMBRÉVAL [V CGI art. 210 A-1, F02 § 2] ; à la valeur comptable, aucune plus-value n'est d'ailleurs comptabilisée (2.6). La reprise des amortissements dérogatoires (60 000 €, 2.9) est **déduite extra-comptablement**, puisque VOLÉTRINE les reconstitue et les reprendra comme LAMBRÉVAL l'aurait fait [V BOI-IS-FUS-30-20 § 10, F02 § 1] : **aucun impôt** n'est dû sur les plus-values latentes de l'atelier ni sur la reprise des dérogatoires. L'impôt n'est pas supprimé mais reporté : il sera payé par VOLÉTRINE, qui garde les valeurs fiscales de LAMBRÉVAL, ou par LAMBRÉVAL si elle vend ses actions.
- *Plus-value future sur les actions reçues (0,5 pt).* Si LAMBRÉVAL vendait un jour les 11 538 actions reçues, la plus-value serait calculée par référence à la **valeur fiscale des biens apportés** dans ses écritures, soit **1 690 000 €** (1 750 000 – 60 000), et non à leur valeur comptable (1 749 880 €, 2.6) [V CGI art. 210 B-2, F02 § 1]. LAMBRÉVAL suit cet écart hors comptabilité.
- *Obligations de VOLÉTRINE pour le matériel (0,25 pt).* Les apports étant repris à la valeur comptable, VOLÉTRINE inscrit le bâtiment et le matériel pour leurs **valeurs d'origine et leurs amortissements** et poursuit les amortissements sur ces bases, condition de l'admission fiscale des valeurs comptables [V BOI-IS-FUS-30-20 § 10 ; BOI-IS-FUS-10-20-40-20 § 170-180, F01 § 3.2] ; elle **reconstitue** les amortissements dérogatoires (60 000 €) et les reprendra dans les mêmes conditions que LAMBRÉVAL [V BOI-IS-FUS-30-20 § 10, F02 § 1 ; engagement du traité, annexe 2.4].

---

### 2.3 Valeur unitaire, nombre d'actions et répartition du capital (3 pts)

- *Valeur unitaire d'échange (0,5 pt).* VOLÉTRINE : 1 040 000 / 4 000 = **260 €** par action [V méthode du corrigé du sujet zéro, F01 § 4].
- *Nombre exact (0,5 pt).* Dans un apport partiel d'actif, le nombre d'actions se calcule directement sur la valeur de la branche : 3 000 000 / 260 = **11 538,46 actions** [V F01 § 4].
- *Nombre d'actions émises et augmentation de capital (1 pt).* Le traité retient la partie entière : **11 538 actions** nouvelles ; augmentation de capital : 11 538 × 100 = **1 153 800 €** ; capital porté à 400 000 + 1 153 800 = **1 553 800 €** (15 538 actions). La fraction de 0,46 action est payée en espèces (2.4).
- *Répartition du capital (1 pt).*

| Associé | Avant : actions | Avant : part | Après : actions | Après : part du capital et des voix |
|---|---:|---:|---:|---:|
| M. Lucas MALAVIEILLE | 3 600 | 90 % | 3 600 | **23,17 %** |
| SA LAMBRÉVAL | 400 | 10 % | 400 + 11 538 = 11 938 | **76,83 %** |
| **Total** | **4 000** | **100 %** | **15 538** | **100 %** |

  La majorité change de mains : LAMBRÉVAL, minoritaire avant l'opération, détient plus des trois quarts du capital après (2.5).

---

### 2.4 Soulte, limite légale, condition fiscale et équité (2 pts)

- *Montant (0,5 pt).* 3 000 000 – 11 538 × 260 = 3 000 000 – 2 999 880 = **120 €**, versés par VOLÉTRINE à LAMBRÉVAL (0,46 action × 260 €).
- *Limite légale (0,5 pt).* L'apport étant soumis au régime juridique des scissions, la soulte en espèces ne peut dépasser 10 % de la valeur nominale des actions attribuées [V C. com. L. 236-27, al. 1, et L. 236-18, al. 3, F01 § 4] : 10 % × 1 153 800 = **115 380 €**. 120 € ≤ 115 380 € : la soulte est **légale**.
- *Condition fiscale (0,5 pt).* Pour l'apport d'une branche complète, le régime de faveur suppose que l'apport ne procure pas de liquidités à l'apporteuse ; l'administration l'admet toutefois lorsque la soulte est **inférieure à la valeur d'une action** de la bénéficiaire [V BOI-IS-FUS-20-20 § 130, F02 § 1] : 120 € < 260 € : le régime n'est **pas compromis**. Un arrondi à la centaine d'actions inférieure (11 500 actions) aurait donné une soulte de 10 000 €, légale mais supérieure à la valeur d'une action : c'est pourquoi le traité arrondit à l'unité.
- *Équité (0,5 pt).* LAMBRÉVAL reçoit 2 999 880 + 120 = **3 000 000 €**, la valeur de l'atelier [V F01 § 4, équité]. Après l'opération, VOLÉTRINE vaut 1 040 000 + 3 000 000 – 120 = **4 039 880 €** pour 15 538 actions, soit **260 €** par action : les 3 600 actions de M. MALAVIEILLE valent toujours 936 000 € et les 400 actions anciennes de LAMBRÉVAL 104 000 €. L'échange est équitable pour les deux associés.

---

### 2.5 Contrôle, sens et base d'évaluation (2 pts)

- *Contrôle avant l'opération (0,5 pt).* LAMBRÉVAL ne détient que 10 % de VOLÉTRINE, sans droit particulier ni représentation (annexe 2.1) : elle ne la contrôle pas, et VOLÉTRINE ne détient aucune action LAMBRÉVAL. VOLÉTRINE est contrôlée par M. MALAVIEILLE et LAMBRÉVAL par la famille CABRESPINE, des personnes physiques dont le contrôle n'est pas pris en compte ; aucune entité mère ne contrôle les deux sociétés. L'opération est réalisée **sous contrôle distinct** [V PCG art. 741-1 et IR 3, recueil p. 390, F01 § 2.1 et § 2.2].
- *Sens (0,5 pt).* Après l'opération, LAMBRÉVAL détient **76,83 %** des droits de vote de VOLÉTRINE (2.3) : l'**apporteuse prend le contrôle de la bénéficiaire**. L'apport est réalisé **à l'envers** : VOLÉTRINE est la cible et LAMBRÉVAL l'initiatrice [V art. 742-2, F01 § 2.2 ; annexe 2.6]. Le sens s'apprécie au niveau des personnes morales : c'est LAMBRÉVAL, personne morale, qui prend le contrôle, et non un actionnaire personne physique. Les seules actions nouvelles (11 538 / 15 538 = 74,26 %) lui donneraient déjà la majorité.
- *Base d'évaluation (0,5 pt).* Sous contrôle distinct, un apport à l'envers est évalué à la **valeur comptable** [V art. 743-1, cas (3), F01 § 2.3] : les éléments de la cible, VOLÉTRINE, ne figurent pas dans le traité, et ceux de l'initiatrice n'ont pas à être réévalués, puisque LAMBRÉVAL en garde le contrôle à travers VOLÉTRINE. L'actif net comptable apporté (1 750 000 €, 2.6) couvre l'augmentation de capital (1 153 800 €) : l'exception de l'actif net insuffisant ne joue pas [V art. 743-3, F01 § 2.4].
- *Rôle des valeurs du traité (0,5 pt).* Les valeurs de 3 000 000 € et de 1 040 000 € servent seulement à calculer le **nombre d'actions** et la **soulte** ; elles ne sont pas comptabilisées [V art. 740-1, F01 § 1]. L'écart de 3 000 000 – 1 750 000 = **1 250 000 €** entre la valeur de l'atelier et son actif net comptable (plus-values latentes, clientèle) n'apparaît ni dans les comptes de VOLÉTRINE ni dans ceux de LAMBRÉVAL.

---

### 2.6 Apports, prime d'apport et valeur des actions reçues (3 pts)

- *Composition des apports (1 pt).* À la valeur comptable, VOLÉTRINE reprend les **valeurs brutes et les amortissements** de LAMBRÉVAL [V art. 744-2, F01 § 3.2] :

| Élément apporté | Valeur brute | Amortissements | Valeur d'apport |
|---|---:|---:|---:|
| Bâtiment de l'atelier | 900 000 | 300 000 | 600 000 |
| Matériel industriel | 1 200 000 | 500 000 | 700 000 |
| Stock de bois et de quincaillerie | 160 000 | | 160 000 |
| Stock de volets et de portails finis | 240 000 | | 240 000 |
| Clients | 300 000 | | 300 000 |
| Fournisseurs | | | – 250 000 |
| **Actif net apporté** | | | **1 750 000** |

- *Actif net apporté (0,5 pt).* **1 750 000 €** (actifs 2 000 000 – dettes 250 000).
- *Amortissements dérogatoires (0,5 pt).* Ce sont des provisions réglementées, classées dans les **capitaux propres** de LAMBRÉVAL [V PCG art. 214-8 et 313-1, F01 § 8] : ni actif ni passif de l'atelier, ils ne sont pas déduits de l'actif net apporté. VOLÉTRINE les **reconstitue ensuite** par prélèvement sur la prime d'apport (2.9) ; les déduire en plus de l'actif net prélèverait deux fois la même somme sur la prime.
- *Libération et prime (0,75 pt).* L'actif net apporté (1 750 000 €) dépasse l'augmentation de capital (1 153 800 €) : les actions nouvelles sont libérées. Prime d'apport = actif net apporté – augmentation de capital – soulte = 1 750 000 – 1 153 800 – 120 = **596 080 €** [V F01 § 4, apport à l'envers évalué à la valeur comptable].
- *Actions reçues par LAMBRÉVAL (0,25 pt).* La valeur d'apport (1 750 000 €) rémunère à la fois les actions et la soulte : LAMBRÉVAL inscrit les 11 538 actions pour 1 750 000 – 120 = **1 749 880 €**, sans résultat d'apport [V PCG art. 1212-26 ; F01 § 4].

---

### 2.7 Écritures de base au 1er avril 2027 (4 pts)

**a) Chez VOLÉTRINE (2,25 pts)**

*F1 – Augmentation de capital et soulte (1 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société (LAMBRÉVAL) | 1 750 000 | |
| 101 | Capital (11 538 actions × 100 €) | | 1 153 800 |
| 1043 | Primes d'apport (1 750 000 – 1 153 800 – 120) | | 596 080 |
| 512 | Banques (soulte versée à LAMBRÉVAL) | | 120 |
| | **Total** | **1 750 000** | **1 750 000** |

*F2 – Réalisation de l'apport aux valeurs comptables de LAMBRÉVAL (1,25 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2131 | Bâtiments (atelier de La Canourgue) | 900 000 | |
| 2154 | Matériels industriels | 1 200 000 | |
| 31 | Matières premières et fournitures (bois, quincaillerie) | 160 000 | |
| 355 | Produits finis (volets et portails) | 240 000 | |
| 411 | Clients (dont 15 000 sur VOLÉTRINE) | 300 000 | |
| 2813 | Amortissements des constructions | | 300 000 |
| 2815 | Amortissements des installations, matériel et outillage industriels | | 500 000 |
| 401 | Fournisseurs | | 250 000 |
| 4561 | Associés – Comptes d'apport en société (LAMBRÉVAL) | | 1 750 000 |
| | **Total** | **2 800 000** | **2 800 000** |

**b) Chez LAMBRÉVAL (1,75 pt)**

*F3 – Sortie des éléments apportés (1 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 467 | Divers comptes débiteurs – VOLÉTRINE, compte d'apport | 1 750 000 | |
| 2813 | Amortissements des constructions (atelier) | 300 000 | |
| 2815 | Amortissements des installations, matériel et outillage industriels (atelier) | 500 000 | |
| 401 | Fournisseurs (atelier) | 250 000 | |
| 2131 | Bâtiments (atelier) | | 900 000 |
| 2154 | Matériels industriels (atelier) | | 1 200 000 |
| 31 | Matières premières et fournitures (atelier) | | 160 000 |
| 355 | Produits finis (volets et portails) | | 240 000 |
| 411 | Clients (atelier, dont VOLÉTRINE 15 000) | | 300 000 |
| | **Total** | **2 800 000** | **2 800 000** |

*F4 – Rémunération de l'apport (0,75 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 261 | Titres de participation VOLÉTRINE (11 538 actions) | 1 749 880 | |
| 512 | Banques (soulte reçue) | 120 | |
| 467 | Divers comptes débiteurs – VOLÉTRINE, compte d'apport | | 1 750 000 |
| | **Total** | **1 750 000** | **1 750 000** |

L'apport étant enregistré à la valeur comptable, la créance sur VOLÉTRINE est égale à la valeur nette des éléments sortis : **aucune plus-value ni moins-value d'apport** n'est constatée. Les actions reçues, qui donnent le contrôle de VOLÉTRINE, sont des titres de participation [V PCG art. 221-3 et 1212-26].

---

### 2.8 Les 400 actions VOLÉTRINE déjà détenues par LAMBRÉVAL (1,5 pt)

- *Sort des actions et incidence sur l'opération (0,5 pt).* Les 400 actions ne font pas partie de l'atelier apporté (annexes 2.3 et 2.4) : elles ne sont **ni apportées, ni échangées, ni annulées**, et LAMBRÉVAL les garde. Le nombre d'actions nouvelles se calcule sur la seule valeur de l'atelier (2.3) ; il n'y a ni renonciation, ni boni, ni mali, et les écritures F1 à F4 n'en dépendent pas. Si VOLÉTRINE absorbait toute la société LAMBRÉVAL, elle recevrait au contraire ces 400 actions avec le patrimoine de LAMBRÉVAL et devrait les annuler (réduction de capital) ou les céder.
- *Reclassement (0,5 pt).* Achetées en 2022 sans influence sur la gestion, ces actions étaient des titres immobilisés (2711). Avec les actions reçues, LAMBRÉVAL détient **76,83 %** du capital de VOLÉTRINE : la participation crée un lien durable, contribue à l'activité de LAMBRÉVAL et lui donne le contrôle ; toute la ligne relève désormais des **titres de participation** [V PCG art. 221-3, annexe 2.6]. Les 400 actions sont reclassées pour leur valeur comptable, sans résultat :

*F5 – Reclassement des 400 actions*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 261 | Titres de participation VOLÉTRINE (400 actions achetées en 2022) | 90 000 | |
| 2711 | Actions (titres immobilisés VOLÉTRINE) | | 90 000 |
| | **Total** | **90 000** | **90 000** |

- *Participation après l'opération (0,5 pt).*

| Titres de participation VOLÉTRINE chez LAMBRÉVAL | Nombre d'actions | Montant |
|---|---:|---:|
| Actions achetées en 2022 (F5) | 400 | 90 000 |
| Actions reçues en rémunération de l'apport (F4) | 11 538 | 1 749 880 |
| **Total** | **11 938** | **1 839 880** |

  Soit **76,83 %** du capital et des droits de vote (11 938 / 15 538). La valeur d'échange de cette participation, 11 938 × 260 = 3 103 880 €, dépasse son montant au bilan : aucune dépréciation n'est à envisager.

---

### 2.9 Écritures complémentaires et prime finale (3 pts)

*F6 – VOLÉTRINE : reconstitution des amortissements dérogatoires (0,75 pt).* Engagement du traité et condition fiscale de la reprise des valeurs comptables [V BOI-IS-FUS-30-20 § 10, F02 § 1 ; corrigé du sujet zéro, F01 § 8].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1043 | Primes d'apport | 60 000 | |
| 145 | Amortissements dérogatoires (matériel reçu de LAMBRÉVAL) | | 60 000 |

*F7 – LAMBRÉVAL : reprise des amortissements dérogatoires du matériel apporté (0,75 pt).* Le matériel étant sorti de son bilan, LAMBRÉVAL reprend la provision devenue sans objet chez elle ; ce produit est **déduit extra-comptablement** de son résultat imposable, VOLÉTRINE ayant reconstitué les dérogatoires (2.2) [V BOI-IS-FUS-30-20 § 10, F02 § 1].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires (matériel de l'atelier) | 60 000 | |
| 78725 | Reprises sur provisions réglementées – amortissements dérogatoires | | 60 000 |

*F8 – VOLÉTRINE : frais de l'opération (0,75 pt).* Imputés sur la prime d'apport pour leur montant net d'impôt : 25 000 × 75 % = **18 750 €** ; l'économie d'impôt de 6 250 € est constatée en déduction de l'impôt dû [V PCG art. 212-9 ; avis CU CNC n° 2000-D, recueil p. 103, F01 § 7].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1043 | Primes d'apport (25 000 × 75 %) | 18 750 | |
| 444 | État – Impôts sur les bénéfices (25 000 × 25 %) | 6 250 | |
| 44566 | TVA sur autres biens et services | 5 000 | |
| 512 | Banques | | 30 000 |
| | **Total** | **30 000** | **30 000** |

*F9 – VOLÉTRINE : créance et dette réciproques (0,5 pt).* VOLÉTRINE a reçu avec l'atelier la créance de 15 000 € sur elle-même ; elle est à la fois créancière et débitrice de la même somme : la créance et la dette s'éteignent par **confusion** [V C. civ. art. 1349, F01 § 8].

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 401 | Fournisseurs (dette envers LAMBRÉVAL pour les panneaux de volets) | 15 000 | |
| 411 | Clients (créance de l'atelier sur VOLÉTRINE) | | 15 000 |

*Prime d'apport finale (0,25 pt).* 596 080 – 60 000 – 18 750 = **517 330 €**.

---

### 2.10 Note à M. MALAVIEILLE et à Mme CABRESPINE (2 pts)

**Objet : effets de l'apport de l'atelier de volets et de portails du 1er avril 2027**

- *Capitaux propres de VOLÉTRINE (0,75 pt).*

| Capitaux propres de VOLÉTRINE (en €) | Avant (31/03/2027) | Après (01/04/2027) |
|---|---:|---:|
| Capital | 400 000 | 1 553 800 |
| Prime d'apport | – | 517 330 |
| Réserve légale | 40 000 | 40 000 |
| Autres réserves | 380 000 | 380 000 |
| Résultat du 1er janvier au 31 mars 2027 | 30 000 | 30 000 |
| Amortissements dérogatoires | – | 60 000 |
| **Total** | **850 000** | **2 581 130** |

  Contrôle : 850 000 + 1 750 000 (apport) – 120 (soulte) – 18 750 (frais nets d'impôt) = 2 581 130 €. Les capitaux propres triplent ; VOLÉTRINE reçoit un bâtiment, des machines, des stocks et des clients sans s'endetter, et ses fournisseurs voient sa structure financière renforcée. Les actifs reçus restent inscrits à leurs valeurs anciennes : la valeur de l'atelier (3 000 000 €) dépasse de 1 250 000 € son montant au bilan.
- *Place des deux associés (0,75 pt).* LAMBRÉVAL détient **76,83 %** du capital et des voix : elle dispose de la majorité des voix, contrôle VOLÉTRINE de manière exclusive et en devient la société mère. M. MALAVIEILLE ne détient plus que **23,17 %** ; la valeur de ses actions est inchangée (936 000 €), mais il n'a plus la majorité, et son maintien à la présidence et à la direction des deux ateliers dépend désormais de l'accord de LAMBRÉVAL.
- *Bilan et résultat de 2027 de LAMBRÉVAL (0,5 pt).* L'atelier (bâtiment, matériel, stocks, clients, nets des fournisseurs : 1 750 000 €) est remplacé par des titres de participation VOLÉTRINE portés, avec les 400 actions reclassées, à **1 839 880 €**, et par 120 € de trésorerie ; le total du bilan diminue des 250 000 € de dettes fournisseurs transmises. L'apport ne dégage aucune plus-value ; le résultat de 2027 comprend la reprise des amortissements dérogatoires (+ 60 000 €, non imposée) ; les capitaux propres totaux ne changent pas (les 60 000 € passent des provisions réglementées au résultat). À partir du 1er avril, le résultat de l'atelier n'est plus dans celui de LAMBRÉVAL, qui sera rémunérée par les dividendes de VOLÉTRINE.

---

### Réponses tolérées
- **2.1** : vente et apport comparés sans le chiffrage de la capacité de financement (1 350 000 €), si l'impossibilité pour VOLÉTRINE de payer 3 000 000 € est relevée ; scission écartée parce que LAMBRÉVAL n'est pas dissoute : acceptée, sans point supplémentaire.
- **2.2** : impôt de la vente calculé sur 3 000 000 – 1 750 000 = 1 250 000 € (312 500 €), sans tenir compte des dérogatoires : item accordé pour moitié ; mention de l'imposition future chez VOLÉTRINE des plus-values en sursis, en lieu et place de la valeur fiscale des actions reçues : 0,25 sur 0,5.
- **2.3** : pourcentages arrondis à une décimale (76,8 % / 23,2 %) ; répartition présentée seulement après l'opération : 0,75 sur 1.
- **2.4** : équité vérifiée pour LAMBRÉVAL seulement : 0,25 sur 0,5.
- **2.5** : sens établi avec les seules actions nouvelles (74,26 %) : accepté.
- **2.6** : composition présentée en valeurs nettes, si le candidat précise que VOLÉTRINE reprend les valeurs brutes et les amortissements : 0,75 sur 1 ; méthode qui déduit les dérogatoires de l'actif net apporté (1 690 000 €, prime 536 080 €) sans les reconstituer ensuite, appliquée de façon cohérente dans tout le dossier : accordée, la prime finale restant 517 330 €.
- **2.7** : F1 présentée sans la soulte, puis 4561 / 512 pour 120 € ; stocks regroupés ; titres reçus inscrits pour 1 750 000 € avec la soulte au crédit d'un compte de produit : 0,25 de moins.
- **2.8** : reclassement non passé, mais classement des actions en titres de participation justifié : 0,25 sur 0,5 ; comparaison avec une absorption omise : accordée si le reste de l'item est juste.
- **2.9** : TVA des frais non traitée (1043 18 750, 444 6 250 / 512 25 000) : accordée ; F9 passée chez LAMBRÉVAL au lieu de VOLÉTRINE : 0 sur 0,5.
- **2.10** : toute présentation exacte et cohérente des capitaux propres.

### Erreurs fréquentes (rapports du jury)
- `JUR-R01` Prime fausse : 1 750 000 – 1 153 800 = 596 200 € (soulte oubliée), ou prime calculée sur la valeur de 3 000 000 € (1 846 080 €) alors que l'apport est enregistré à la valeur comptable.
- `JUR-R03` Reconstitution des amortissements dérogatoires oubliée ; ou dérogatoires déduits de l'actif net apporté **et** reconstitués ensuite (double prélèvement sur la prime).
- `JUR-R05` Adaptation insuffisante à l'apport partiel d'actif : 400 actions déduites des actions à émettre, ou annulées comme dans une fusion ; valeur réelle retenue parce que les valeurs réelles sont connues ou parce que les sociétés sont sous contrôle distinct, sans analyse du sens.
- `JUR-F04` F1 à F4 non vérifiées (égalité des débits et des crédits).
- `JUR-F07` Annexes mal exploitées : capacité de financement de VOLÉTRINE ignorée en 2.1 ; créance de 15 000 € sur VOLÉTRINE laissée dans les clients après l'opération ; amortissements dérogatoires oubliés dans la valeur fiscale.
- Propres au cas : contrôle commun retenu parce que LAMBRÉVAL détient déjà 10 % de VOLÉTRINE ; contrôle de M. MALAVIEILLE, personne physique, pris en compte pour qualifier le sens ; immobilisations reprises pour leur valeur nette sans leurs amortissements ; plafond de la soulte calculé sur la valeur des actions (299 988 €) au lieu de leur nominal ; frais imputés pour leur montant brut.

### Références normatives

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 710-1, 710-2, 740-1 | Champ du titre VII, apport partiel d'actif d'une branche autonome, parité calculée sur les valeurs fournies | [V] p. 81-82 | F01 § 1 |
| PCG art. 741-1 et IR 3 (recueil ANC 2026, p. 390), 741-2, 742-2, 743-1, 743-3, 744-2 | Contrôle distinct apprécié entre personnes morales, apport à l'envers, valeur comptable, actif net suffisant, reprise des valeurs de l'apporteuse | [V] p. 82-85 ; IR relu le 31/12/2026 | F01 § 2 et § 3.2 |
| C. com. L. 236-27 (al. 1) et L. 236-18 (al. 3) | Régime juridique des scissions choisi par les sociétés ; soulte limitée à 10 % du nominal des actions attribuées | [V] relus le 31/12/2026 (ordonnance n° 2023-393) | F01 § 4 |
| Titres reçus pour la valeur d'apport diminuée de la soulte | Écriture de l'apporteuse à la valeur comptable | Conséquence directe des art. 744-2 et 1212-26 | F01 § 4 |
| PCG art. 221-3 et 1212-26 | Titres de participation (lien durable, présomption au-delà de 10 %) ; compte 261 débité de la valeur d'apport | [V] relus le 31/12/2026 | F01 § 4 (complément du 31/12/2026) et § 9 |
| Reclassement des 400 actions de 2711 en 261 pour leur valeur comptable | Écriture | Conséquence directe de l'art. 221-3 | F01 § 4 (complément du 31/12/2026) |
| PCG art. 214-8, 313-1 ; corrigé du sujet zéro | Dérogatoires compris dans l'actif net apporté, reconstitués par prélèvement sur la prime | [V] | F01 § 8 |
| CGI art. 210 A-1, 210 B-1 et 2, 210 C-1, 210-0 A III ; BOI-IS-FUS-20-20 § 10, 110, 120 et 130 ; BOI-IS-FUS-20-40 ; BOI-IS-FUS-30-20 § 10 ; BOI-IS-FUS-10-20-40-20 § 170-180 | Branche complète, régime de plein droit sans agrément ni engagement de conservation, soulte inférieure à la valeur d'une action, plus-value sur les titres reçus calculée sur la valeur fiscale des biens apportés, reprise des valeurs d'origine et des amortissements, dérogatoires reconstitués et reprise déduite chez l'apporteuse | [V] ; 210 B relu le 31/12/2026 ; application du § 10 du BOI-IS-FUS-30-20 à l'apport : transposition signalée par la fiche | F02 § 1 et § 2 ; F01 § 3.2 |
| PCG art. 212-9 ; avis CU CNC n° 2000-D (recueil p. 103) | Frais imputés sur la prime, nets d'impôt | [V] | F01 § 7 |
| C. civ. art. 1349 | Extinction par confusion de la créance et de la dette réciproques | [V] | F01 § 8 |
| Comptes 4561, 467, 1043, 78725 | Choix des comptes de transit, de la prime et de la reprise | Convention de rédaction, écrite dans l'énoncé | F01 § 9 |

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Professionnels habilités ; conditions ; H2A ; vérification que la loi n'impose pas | `3.1.a` Cadres d'exercice professionnel | 1,5 |
| 3.2 Tête d'un petit groupe ; mandat de trois exercices ; rapport sur les risques ; filiales | `3.1.b` Nomination et cessation | 1,5 |
| 3.3 Prime conditionnelle ; intérêt personnel ; refus | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Norme relative aux estimations comptables ; principes ; application | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile ; arrêté des comptes par le conseil | `3.1.e` Mise en cause de la responsabilité | 1 |
| 3.6 Certification et attestation ; acceptation ; ratio corrigé | `3.2.a` Notion d'audit | 1,5 |
| 3.7 Droit aux honoraires ; barème ; diligences | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Titres de participation : risques et assertions ; risque inhérent et risque lié au contrôle ; seuil | `3.2.c` Approche par les risques | 2,5 |
| 3.9 Procédures ; anomalie ; écriture ; incidences ; démarches après le refus | `3.2.d` Démarche d'audit | 4 |
| 3.10 Refus de certifier pour désaccord ; autres opinions écartées ; rapport sur les risques | `3.2.e` Portée des opinions | 1,5 |
| 3.11 EFRAG, GRI, ISSB ; interopérabilité ; norme volontaire ; étendue et limites | `3.3.a` Contexte et normes de durabilité | 3 |
| 3.12 Double matérialité ; impacts, risques et opportunités ; comparabilité et vérifiabilité | `3.3.b` Principes de construction du reporting | 3,5 |
| 3.13 Assurance raisonnable et limitée ; axes de la mission légale ; indépendance | `3.4.a` Objectifs de la mission et nature de l'assurance | 1,5 |
| 3.14 Procédures ; taux par parc ; portée de la limitation | `3.4.b` Démarche | 2,5 |
| 3.15 Impossibilité d'émettre un avis sur la sécurité ; conformité sur la forêt ; comparaison avec l'opinion | `3.4.c` Portée des avis | 1,5 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 « Je préfère que ce soit vous qui vérifiiez » (1,5 pt)

**Les professionnels habilités à certifier des informations en matière de durabilité (0,75 pt)**
- Lorsque la loi l'impose, les informations en matière de durabilité sont certifiées soit par un **commissaire aux comptes inscrit sur la liste spéciale** tenue au titre de la durabilité, soit par un **organisme tiers indépendant** inscrit sur la liste de la H2A [V L. 232-6-3 III, L. 821-13 II, L. 822-1 I].
- Conditions : le commissaire aux comptes doit être inscrit sur la liste des commissaires aux comptes, avoir accompli au moins **huit mois de stage** auprès d'un professionnel de la durabilité et réussi une **épreuve** sur la certification de ces informations [V L. 821-18 I]. L'organisme tiers indépendant est une personne morale **accréditée** par le comité français d'accréditation ; l'auditeur des informations en matière de durabilité qui y exerce, inscrit sur une liste de la H2A, remplit des conditions d'honorabilité, de diplôme (master), de stage et d'épreuve [V L. 822-3, L. 822-4]. Dans une société de commissaires aux comptes, le rapport est signé par une personne physique inscrite sur la liste spéciale [V L. 821-26].
- La **H2A** inscrit ces professionnels et tient les listes, adopte les normes, définit le cadre des contrôles, mène les enquêtes et prononce les sanctions [V L. 820-1 I] ; commissaires aux comptes et organismes tiers indépendants appliquent le code de déontologie pour cette mission [V L. 822-7].

**Une vérification que la loi n'impose pas (0,75 pt)**
- FRONDALIS n'est pas tenue de publier ni de faire certifier ses informations (hypothèse) : la règle qui réserve la certification aux professionnels inscrits ne vise que la certification légale ; la vérification demandée par la Banque est **contractuelle** [S, F09 § 32].
- Pour CORVIALE, commissaire aux comptes de FRONDALIS, c'est une **prestation**, définie par une **lettre de mission** préalable qui précise les engagements et les honoraires [V L. 821-2 IV, L. 821-3, R. 821-195 ; S, F13 § 11, § 24]. Le cabinet peut l'accepter : Mme TARDIEUX est inscrite sur la liste spéciale, et le cabinet reste soumis au code de déontologie quelle que soit la nature de la prestation [V code de déontologie art. 1er II 1°].
- La Banque peut fixer contractuellement le niveau de qualification qu'elle exige, mais un « organisme de contrôle » non accrédité ne peut se présenter comme organisme tiers indépendant ou auditeur des informations en matière de durabilité [V L. 822-41 1°] ; il ne serait soumis ni au code de déontologie ni aux contrôles de la H2A, et sa conclusion n'aurait pas la même portée [S, F09 § 32]. Le choix de CORVIALE, professionnel inscrit et soumis à la H2A, répond donc à l'attente de la Banque, sous réserve de son accord et de l'indépendance du cabinet (question 3.13).

**Réponses tolérées**
- Une réponse qui mentionne que le mandat est confié par FRONDALIS, la Banque n'en étant que l'utilisatrice : points complets.

**Erreurs fréquentes**
- Affirmer qu'une vérification volontaire est réservée par la loi aux professionnels inscrits, ou qu'un commissaire aux comptes ne peut pas fournir de prestation à l'entité qu'il certifie (`JUR-A01`).
- Confondre la H2A, autorité publique, avec la compagnie nationale, qui représente la profession (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 232-6-3 III, L. 820-1 I, L. 821-13 II, L. 821-18 I, L. 821-26, L. 822-1, L. 822-3, L. 822-4, L. 822-7, L. 822-41 | Professionnels habilités ; conditions ; H2A ; usage de la dénomination | [V] ; vérification volontaire : [S] | F09 § 3.2, § 4.1, § 32, § 49 |
| C. com. L. 821-2 IV, L. 821-3, R. 821-195 ; code de déontologie art. 1er II 1° | Prestation ; lettre de mission ; déontologie | [V] | F13 § 11, § 24 |

### 3.2 « Qu'est-ce que cela change pour votre travail ? » (1,5 pt)

**L'obligation de désigner un commissaire aux comptes (0,5 pt)**
- FRONDALIS seule ne dépasse aucun seuil de désignation d'une société anonyme (total du bilan **5 000 000 €**, chiffre d'affaires hors taxes **10 000 000 €**, **50** salariés) : 3 880 000 €, 470 000 € et 4 salariés en 2025 [V L. 225-218 al. 2, D. 225-164-1, D. 221-5].
- Mais elle **contrôle** trois sociétés et n'est ni astreinte à publier des comptes consolidés, ni entité d'intérêt public, ni contrôlée par une entité dotée d'un commissaire aux comptes (famille) : elle doit désigner un commissaire aux comptes si l'**ensemble** dépasse ces seuils pour deux des trois critères, en **cumul**, par simple addition, sans élimination des prestations internes [V L. 821-43 al. 1-2, D. 821-171 al. 1-2].

| Cumul de l'ensemble | 2024 | 2025 | Seuil |
|---|---:|---:|---:|
| Total du bilan | 9 940 000 | 10 010 000 | 5 000 000 |
| Chiffre d'affaires HT | 3 610 000 | 4 220 000 | 10 000 000 |
| Nombre moyen de salariés | 49 | 62 | 50 |
| Critères dépassés | 1 | **2** | |

- En 2025, l'ensemble dépasse deux critères : l'assemblée de juin 2026 devait désigner un commissaire aux comptes, ce qu'elle a fait [V L. 821-40 I al. 2].

**Le mandat de trois exercices (0,5 pt)**
- Par dérogation aux six exercices, la société désignée en application du premier alinéa de L. 821-43 peut limiter le mandat à **trois exercices** [V L. 821-46] : le motif retenu par l'assemblée est exact. Les fonctions de CORVIALE couvrent 2026 à 2028 et expirent après l'assemblée qui statuera sur les comptes de 2028 [V L. 821-44 ; S]. L'obligation cessera si l'ensemble ne dépasse pas deux des trois critères cumulés en 2027 et en 2028 [V D. 821-171 al. 3].
- Conséquences pour la mission : le cabinet **certifie les comptes avec une assurance raisonnable**, sans opinion allégée ; il établit en outre, à destination des **dirigeants**, un **rapport identifiant les risques financiers, comptables et de gestion**, qui porte ici sur **l'ensemble** formé avec les filiales ; il est dispensé de certaines diligences et de certains rapports [V L. 821-57]. Il applique la norme relative à la mission du commissaire aux comptes nommé pour trois exercices, qui proportionne les travaux à la taille et à la complexité de l'entité [V NEP trois exercices § 04, § 06, § 09, § 12].

**Les filiales (0,5 pt)**
- Une société contrôlée par la tête d'un petit groupe désigne un commissaire aux comptes si elle dépasse deux des trois seuils réduits : total du bilan **2 500 000 €**, chiffre d'affaires hors taxes **5 000 000 €**, **25** salariés [V L. 821-43 al. 3, D. 821-172 al. 1].
- **FRONDALIS Meyrueis** les dépasse en 2025 (2 560 000 € et 26 salariés) : elle doit désigner un commissaire aux comptes, ce qu'elle n'a pas fait ; FRONDALIS Randon (2 010 000 €, 1 290 000 €, 19 salariés) et FRONDALIS Ispagnac (1 560 000 €, 880 000 €, 13 salariés) n'y sont pas tenues.
- Le **même commissaire aux comptes** peut être désigné pour la tête de groupe et pour la filiale ; la filiale peut, elle aussi, limiter le mandat à trois exercices [V L. 821-43 al. 3, L. 821-46]. Les commissaires aux comptes de la tête de groupe et des filiales sont libérés du secret professionnel les uns envers les autres [V L. 821-35 al. 4].

**Réponses tolérées**
- Une réponse qui ne mentionne pas la fin de l'obligation : points complets.

**Erreurs fréquentes**
- Conclure que FRONDALIS n'est pas tenue de désigner un commissaire aux comptes parce qu'elle ne dépasse pas les seuils seule (`JUR-A01`).
- Appliquer aux filiales les seuils de la société anonyme, ou imposer six exercices à une désignation fondée sur le petit groupe (`JUR-A01`).
- Comparer les seuils sans chiffres (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 225-218 al. 2, D. 225-164-1, D. 221-5, L. 821-40 I, L. 821-43, D. 821-171, D. 821-172, L. 821-44, L. 821-46, L. 821-57, L. 821-35 al. 4 | Seuils ; petit groupe ; cumul ; seuils réduits ; trois exercices ; rapport sur les risques ; secret | [V] (textes relus le 31/12/2026) ; application : [S] | F09 § 3.3, § 3.5, § 13, § 46 |
| NEP trois exercices § 04, § 06, § 09, § 12 | Tête de petit groupe ; contenu de la mission ; proportionnalité ; assurance raisonnable | [V] | F11 § 33 |

### 3.3 La « prime » de 2 000 € (1,5 pt)

**Analyse (1 pt)**
- Le commissaire aux comptes **ne peut accepter aucune forme de rémunération proportionnelle ou conditionnelle** [V code de déontologie art. 13]. La règle vaut pour toutes ses missions et prestations [V code de déontologie art. 1er II 1°].
- La prime proposée est **conditionnelle** : elle n'est due que si la Banque accorde la bonification, qui dépend du taux d'accidents de 2026 (au plus 1,4 pour 10 000 entrées) que le cabinet est précisément chargé de vérifier. Elle lui donnerait un **intérêt personnel** à une conclusion favorable : la bonification de 0,30 point représente environ 3 750 € par an (1 250 000 × 0,30 %) pour FRONDALIS, et le cabinet en recevrait 2 000 €.
- Elle compromet l'**impartialité** (conclusions sans préjugé ni parti pris) et l'**indépendance**, appréciée aussi **en apparence**, aux yeux d'un tiers objectif, raisonnable et informé, comme la Banque [V code de déontologie art. 4, 5 ; A. 821-55 § 03, § 11]. Peu importe qu'elle soit présentée comme une prime « sur les honoraires de l'année » : elle toucherait aussi la certification des comptes.

**Réponse du cabinet (0,5 pt)**
- **Refuser** la clause, par écrit ; les honoraires restent **en rapport avec l'importance des diligences**, fixés d'après le temps nécessaire, sans lien avec la conclusion ni avec la décision de la Banque [V code de déontologie art. 12, 13 ; R. 821-195]. Les travaux non prévus mais nécessaires sont rémunérés selon un mode de calcul convenu à l'avance [V code de déontologie art. 12 al. 4].
- Documenter l'analyse [V A. 821-55 § 41-43]. Une acceptation, situation interdite, n'admettrait aucune mesure de sauvegarde [V A. 821-55 § 23-30].

**Réponses tolérées**
- Une analyse en termes de menace d'« intérêt personnel » ou de conflit d'intérêts : points complets si l'interdiction des honoraires conditionnels est citée.

**Erreurs fréquentes**
- Accepter la prime pour la seule prestation, au motif qu'elle ne relève pas de la certification (`JUR-A03`).
- Proposer une mesure de sauvegarde au lieu du refus (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 1er II 1°, 4, 5, 12, 13 ; A. 821-55 § 03, § 11, § 23-30, § 41-43 ; R. 821-195 | Honoraires subordonnés ; impartialité ; indépendance en apparence ; diligences ; documentation | [V] ; application : [S] | F10 § 2.1, § 12, § 19, § 37 |

### 3.4 La norme relative aux estimations comptables (1,5 pt)

**La norme (0,25 pt)** : la NEP relative à l'**audit des estimations comptables** et des informations y afférentes fournies dans l'annexe. La valeur d'utilité des titres de participation, ce que l'entité accepterait de décaisser pour obtenir la participation si elle avait à l'acquérir, estimée notamment d'après la rentabilité et les perspectives de rentabilité [V PCG art. 221-3], est une **estimation** : son évaluation comporte une incertitude [V NEP estimations § 01, § 05].

**Les principes qu'elle impose (0,75 pt)**
- **Prise de connaissance** de la manière dont la direction choisit la **méthode**, sélectionne les **hypothèses** et les **données**, considère les hypothèses alternatives et apprécie l'incertitude ; **examen du dénouement** des estimations antérieures [§ 13-14].
- **Évaluation séparée** du risque inhérent (incertitude, subjectivité, complexité) et du risque lié au contrôle [§ 15].
- Procédures, une ou plusieurs : événements postérieurs à la clôture ; appréciation du processus de la direction (méthode, **hypothèses importantes**, données pertinentes et fiables, calculs, **indices de biais**) ; **estimation ou fourchette** du commissaire aux comptes [§ 16-24].
- Conclusion avec **esprit critique**, au vu des éléments qui confirment et de ceux qui contredisent ; **déclarations écrites** ; communication aux organes [§ 25-29].

**Application à FRONDALIS (0,5 pt)**
- Hypothèses importantes : la fréquentation (70 000 entrées, + 75,0 % par rapport aux 40 000 de 2026) et le prix moyen (28 €, + 16,7 %) ; aucune étude ni aucun engagement ne les appuie.
- **Dénouement** : les prévisions du plan d'affaires ont été manquées de 24,4 % en 2024, de 30,9 % en 2025 et de 38,5 % en 2026 ; l'estimation de fin 2025 reposait sur 65 000 entrées en 2026, pour 40 000 réalisées. Ces écarts répétés, dans le même sens, sont un **indice de biais**, renforcé par l'intérêt de la direction à éviter une perte (« la Banque s'inquiéterait »).
- Le cabinet établit sa **propre estimation** à partir d'hypothèses étayées (progression observée, parc comparable : 42 000 entrées) : 600 000 € ; l'estimation de la direction (1 450 000 €) n'est pas raisonnable : anomalie (question 3.9). Il obtient une déclaration écrite sur les hypothèses et communique ses conclusions au conseil d'administration.

**Réponses tolérées**
- Le rattachement à la NEP relative aux déclarations de la direction ou aux événements postérieurs, en complément : sans points supplémentaires.

**Erreurs fréquentes**
- Citer la norme sans l'appliquer aux hypothèses de la présidente (`JUR-A06`).
- Demander au candidat ou proposer de recalculer la valeur d'utilité par une méthode d'évaluation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP estimations § 01, § 05, § 13-29 | Estimation ; méthode, hypothèses, données ; dénouement ; biais ; estimation propre ; déclarations | [V] ; application : [S] | F11 § 17.1, § 23.1, § 57 |
| PCG art. 221-3 (p. 28) | Valeur d'utilité des titres de participation ; éléments d'estimation | [V] | F11 § 57 |

### 3.5 « Que risqueriez-vous vraiment ? » (1 pt)

**Les conditions de la responsabilité civile (0,5 pt)**
- Le commissaire aux comptes est responsable, envers la société **et les tiers**, des conséquences dommageables des **fautes et négligences** commises dans l'exercice de sa profession [V L. 821-37 al. 1]. La victime doit établir une **faute**, un **préjudice** et un **lien de causalité** [S, F09 § 7.1].
- Certifier sans réserve des comptes dont le cabinet sait qu'ils surévaluent les titres de 900 000 € (quinze fois le seuil) serait une faute caractérisée : ce n'est pas une anomalie non détectée malgré des diligences normales, mais une opinion contraire aux éléments réunis [S]. La Banque, qui suit le ratio d'endettement et maintient son prêt au vu des comptes, ou les associés, qui décideraient sur un bénéfice apparent de 150 000 € au lieu d'une perte de 750 000 €, pourraient en subir un préjudice.

**Le conseil d'administration et le cabinet (0,5 pt)**
- Le **conseil d'administration** arrête les comptes annuels [V L. 232-1 I] : la responsabilité de leur établissement et de leurs estimations incombe aux dirigeants. Le cabinet ne les arrête ni ne les corrige ; il les **certifie**, sans immixtion dans la gestion [V L. 821-54 I].
- La faute des dirigeants n'efface pas celle du commissaire aux comptes : sa responsabilité est propre et porte sur sa certification. Il n'est pas civilement responsable des **infractions** des dirigeants, sauf s'il en a eu connaissance sans les signaler [V L. 821-37 al. 3]. M. CHASSEFIÈRE se trompe donc : chacun répond de sa propre faute.

**Réponses tolérées**
- La mention du risque de sanctions professionnelles prononcées par la H2A ou de l'incrimination de l'information mensongère confirmée sciemment : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Admettre que l'arrêté des comptes par le conseil exonère le commissaire aux comptes (`JUR-A01`).
- Confondre responsabilité civile, pénale et professionnelle (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37, L. 821-54 I, L. 232-1 I | Responsabilité envers la société et les tiers ; infractions des dirigeants ; non-immixtion ; arrêté des comptes | [V] (L. 821-37 et L. 232-1 relus le 31/12/2026) ; conditions et application : [S] | F09 § 6, § 7.1, § 55 ; F10 § 18 |

### 3.6 Certification des comptes et attestation sur le ratio (1,5 pt)

**Distinguer (0,75 pt)**

| | Certification des comptes | Attestation sur le ratio |
|---|---|---|
| Nature | **Mission légale** du commissaire aux comptes | **Prestation**, hors de la mission de certification |
| Fondement | Loi ; désignation par l'assemblée | **Lettre de mission** préalable : engagements, honoraires selon les diligences |
| Objet | Les comptes **pris dans leur ensemble** : régularité, sincérité, image fidèle | Une **information précise** : le ratio dettes financières / capitaux propres, calculé d'après les comptes |
| Assurance | **Raisonnable**, élevée mais non absolue | Celle que définit la lettre de mission, sur cette seule information |
| Destinataire | Assemblée (rapport sur les comptes) | FRONDALIS, qui la transmet à la Banque |

[V L. 821-53 al. 1, L. 821-2 III-IV, L. 821-3, R. 821-195 ; NEP principes § 08 ; A. 821-55 § 08 ; S pour le tableau]

**Le cabinet peut-il la fournir ? (0,25 pt)** : oui, si, avant de l'accepter, il vérifie qu'il peut la réaliser en toute indépendance et **poursuivre** la certification [V A. 821-55 § 15]. L'attestation porte sur des informations issues des comptes qu'il certifie ; il ne calcule pas le ratio pour FRONDALIS et ne prend pas parti pour elle auprès de la Banque. Il ne communique pas directement avec la Banque, envers laquelle il est tenu au secret ; FRONDALIS lui transmet l'attestation [V L. 821-35 ; S, F11 § 49].

**Ce que l'attestation doit refléter (0,5 pt)**
- Ratio selon les comptes arrêtés : 1 250 000 / 2 550 000 = **0,49** ; après la dépréciation que demande le cabinet : 1 250 000 / 1 650 000 = **0,76**. Le plafond de 1,00 est respecté dans les deux cas.
- Le cabinet ne peut pas attester le ratio sans indiquer que les capitaux propres sur lesquels il repose sont, selon lui, surévalués de 900 000 € et qu'il refuse de certifier les comptes (question 3.10) : son attestation doit être cohérente avec son opinion, et confirmer une information qu'il sait inexacte l'exposerait à l'incrimination de l'information mensongère [V L. 821-9 ; S, cohérence].

**Réponses tolérées**
- Une attestation refusée tant que les comptes ne sont pas corrigés, si le motif est expliqué : points complets.

**Erreurs fréquentes**
- Présenter l'attestation comme une seconde certification des comptes (`JUR-A01`).
- Attester le ratio de 0,49 sans réserve ni mention du désaccord (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53 al. 1, L. 821-2 III-IV, L. 821-3, R. 821-195, L. 821-35, L. 821-9 ; NEP principes § 08 ; A. 821-55 § 08, § 15 | Certification ; prestation et attestation ; lettre de mission ; indépendance ; secret ; information mensongère | [V] ; cohérence de l'attestation avec l'opinion : [S] | F09 § 32 ; F10 § 12 ; F11 § 1.1, § 1.2, § 49 |

### 3.7 « Un forfait identique à celui de notre expert-comptable » (1,5 pt)

**Le droit aux honoraires et ses règles (0,75 pt)**
- Les honoraires du commissaire aux comptes sont **supportés par l'entité** et fixés selon des modalités réglementaires [V L. 821-66 I]. Un **barème** fixe le nombre d'heures normal selon le total du bilan augmenté des produits d'exploitation et des produits financiers hors taxes [V D. 821-188] ; FRONDALIS n'entre dans aucune exclusion du barème [V R. 821-194]. Le taux horaire est fixé d'un commun accord avant la mission [V R. 821-192].
- La rémunération est **en rapport avec l'importance des diligences** ; le commissaire aux comptes ne peut accepter un niveau d'honoraires qui **risque de compromettre la qualité de ses travaux** ; une disproportion entre honoraires et diligences affecte son indépendance et son objectivité [V code de déontologie art. 12].

**Application (0,75 pt)**
- Base du barème : 3 900 000 + 480 000 + 270 000 = **4 650 000 €**, dans la tranche de 3 050 000 € à 7 622 000 € : **70 à 120 heures**.
- Le forfait proposé (4 800 €) correspond à **40 heures** au taux de 120 € : en deçà du minimum du barème et des diligences nécessaires. Le budget du cabinet (110 heures, soit 13 200 €) se situe dans le haut de la tranche, ce que justifie le risque sur la valeur des titres de FRONDALIS Ispagnac (question 3.8).
- L'expert-comptable exerce une autre mission (tenue de la comptabilité, présentation des comptes), sans assurance raisonnable : son travail ne réduit pas les diligences du commissaire aux comptes, qui ne « reprend » pas ses contrôles. Le cabinet maintient son budget ; un nombre d'heures différent du barème relève d'une demande de dérogation au président de la compagnie régionale, et un désaccord sur la rémunération, de sa conciliation [V D. 821-190, R. 821-196]. Les prestations (vérification, attestation) sont rémunérées à part, selon leur lettre de mission [V R. 821-195].

**Réponses tolérées**
- Une réponse qui n'évoque pas la dérogation ni la conciliation : points complets.

**Erreurs fréquentes**
- Calculer la base du barème sur le seul total du bilan (`JUR-F07`).
- Accepter une réduction des diligences en échange d'un forfait (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-66 I, D. 821-188, D. 821-190, R. 821-192, R. 821-194, R. 821-195, R. 821-196 ; code de déontologie art. 12 | Honoraires ; barème ; dérogation ; taux horaire ; exclusions ; prestations ; conciliation ; rapport avec les diligences | [V] (D. 821-188 relu le 31/12/2026) ; application : [S] | F11 § 2, § 28 ; F10 § 19 |

### 3.8 Le cycle des titres de participation : risques, assertions et seuil (2,5 pts)

**Risques et assertions (1,25 pt : 0,25 pt par risque relié à ses assertions et justifié par les annexes, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Titres de FRONDALIS Ispagnac surévalués, dépréciation omise | Filiale déficitaire depuis l'ouverture, capitaux propres de 950 000 € pour un coût de 1 500 000 € ; hypothèses sans appui | Évaluation et imputation (solde) ; mesure et évaluation (présentation) |
| Dépréciation présentée comme « non significative » | Écart de 50 000 € seulement, obtenu avec des hypothèses optimistes | Évaluation ; exhaustivité des dotations |
| Information insuffisante de l'annexe sur l'estimation | Note réduite à une phrase, hypothèses non décrites | Présentation et intelligibilité ; exhaustivité |
| Dividendes reçus mal rattachés à l'exercice | 270 000 € de dividendes, l'essentiel des produits | Réalité et séparation des exercices (produits financiers) |
| Titres non détenus ou grevés | Prêt bancaire lié à FRONDALIS Ispagnac | Existence ; droits et obligations |

**Risque inhérent et risque lié au contrôle (0,75 pt)**
- **Risque inhérent élevé** sur l'évaluation : estimation fondée sur des prévisions, subjective et incertaine ; trois saisons sous les prévisions ; titres égaux à **92,3 %** du total du bilan d'une holding ; incitations à ne pas déprécier (bénéfice, ratio d'endettement, bonification, relation avec la Banque) [V NEP risques § 02, § 39-40 ; NEP estimations § 15].
- **Risque lié au contrôle élevé** : prévisions établies par la présidente seule, sans revue indépendante ni étude ; quatre salariés ; aucun suivi formalisé des écarts entre prévisions et réalisations [V NEP principes § 11].
- **Conséquence** : procédures de substance étendues sur l'évaluation, sans appui sur les procédures de l'entité, et estimation propre du cabinet (question 3.9) [V NEP procédures § 03-13].

**Le seuil de signification (0,5 pt)**
- Montant au-delà duquel le jugement fondé sur les comptes est susceptible d'être influencé ; il relève du **jugement professionnel**, à partir de critères adaptés à la structure des comptes et aux attentes des utilisateurs, sans pourcentage fixé par les normes [V NEP caractère significatif § 6, § 10, § 17-18].
- **Justification** : 60 000 € représentent **2,4 %** des capitaux propres (2 550 000 €) et **1,5 %** du total du bilan (3 900 000 €). Pour une holding, dont le résultat dépend des dividendes qu'elle décide elle-même de percevoir, ces critères sont pertinents ; rapporté au résultat (150 000 €), le seuil en représenterait **40,0 %**, ce qui montre que le résultat n'est pas le critère retenu. La Banque suit le rapport entre dettes et capitaux propres, ce qui conforte le choix [S, ordres de grandeur].

**Réponses tolérées**
- Une justification fondée sur le seul total du bilan, si elle est argumentée : points complets.

**Erreurs fréquentes**
- Fonder le seuil sur le résultat d'une holding sans le discuter (`JUR-A01`).
- Lister des risques génériques sans les rattacher aux annexes (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP risques § 02, § 39-40 ; NEP principes § 11 ; NEP procédures § 03-13 ; NEP estimations § 15 | Risque inhérent et lié au contrôle ; réponses | [V] ; application : [S] | F11 § 4.1, § 5, § 17.1 |
| NEP caractère significatif § 6, § 10, § 17-18 | Seuil ; critères ; jugement | [V] ; ordres de grandeur : [S] | F11 § 4.2 |

### 3.9 Procédures, anomalie et écriture de correction (4 pts)

**Les procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Rapprochement des prévisions passées avec les réalisations** (entrées, prix, résultats de 2024 à 2026) — *apprécier la fiabilité des prévisions et repérer un biais (dénouement des estimations antérieures)*.
- **Rapprochement des données de 2026** (entrées, prix moyen, résultat) avec la billetterie et les comptes de la filiale — *données pertinentes et fiables*.
- **Comparaison de la valeur retenue avec les capitaux propres et les résultats des filiales** : 1 450 000 € retenus pour des capitaux propres de 950 000 €, soit **1,53 fois**, pour une société en perte — *évaluation : cohérence avec les éléments que le PCG cite pour l'estimation*.
- **Analyse de sensibilité** et **estimation propre** du cabinet à partir d'hypothèses étayées (progression observée, parc comparable) — *évaluation : caractère raisonnable de l'estimation*.
- **Demandes d'information** à la présidente sur le fondement des 70 000 entrées et des 28 € (études, contrats, campagne) — *corroborer ou contredire les hypothèses*.
- **Examen des événements postérieurs** (réservations et préventes de la saison 2027, comptes de la filiale arrêtés) — *confirmer ou infirmer les hypothèses*.
- **Inspection** des statuts, du registre des titres et du contrat de prêt — *existence, droits et obligations, sûretés éventuelles*.
- **Déclaration écrite** sur les hypothèses et les anomalies non corrigées — *éléments complémentaires, refus documenté* [V NEP estimations § 14-28 ; NEP déclarations].

**L'anomalie et ses incidences (1,5 pt)**

| Élément | Calcul | Résultat |
|---|---|---:|
| Dépréciation nécessaire | 1 500 000 − 600 000 | **900 000** |
| Rapport au seuil | 900 000 / 60 000 | **15,00** |
| Résultat de 2026 | 150 000 − 900 000 | **− 750 000** |
| Capitaux propres au 31/12/2026 | 2 550 000 − 900 000 | **1 650 000** (− 35,3 %) |
| Total du bilan | 3 900 000 − 900 000 | **3 000 000** (− 23,1 %) |
| Ratio d'endettement | 1 250 000 / 1 650 000 | **0,76** (au lieu de 0,49) |

- La valeur d'utilité étant inférieure à la valeur nette comptable, celle-ci doit être ramenée à la valeur actuelle par une dépréciation [V PCG art. 214-5, 214-15 à 214-17, 221-3]. L'écart de 50 000 € annoncé par la présidente n'existe que par ses hypothèses : l'anomalie est de 900 000 €, quinze fois le seuil, significative par son montant et par sa nature (bénéfice changé en perte).
- Les capitaux propres restent supérieurs à la moitié du capital (750 000 €) et le ratio sous le plafond de 1,00 : la correction ne met en cause ni le prêt ni la continuité. La dépréciation est sans incidence fiscale (hypothèse).

**Écriture de correction (0,5 pt)**

| Date | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| 31/12/2026 | 68662 | Dotations pour dépréciation des immobilisations financières | 900 000 | |
| | 2961 | Dépréciations des titres de participation | | 900 000 |

  Libellé : dépréciation des titres de FRONDALIS Ispagnac ramenés à leur valeur d'utilité estimée par le cabinet (écriture X1, équilibrée à 900 000 €, demandée par le cabinet et refusée par la présidente).

**Les démarches après le refus (0,75 pt)**
- Communiquer par écrit au **conseil d'administration** la modification qui lui paraît devoir être apportée aux comptes, avec ses observations sur la méthode d'évaluation [V L. 821-63 I 2°] ; demander la correction et récapituler l'anomalie non corrigée [V NEP anomalies § 14-17].
- Obtenir la **déclaration écrite** du refus et de ses motifs (lettre d'affirmation du 22/02/2027) [V NEP déclarations].
- Communiquer au préalable au conseil les **motifs de l'opinion** envisagée (question 3.10) [V NEP rapport § 06]. Le cabinet n'informe pas la Banque directement : il est tenu au secret ; son opinion figurera dans son rapport [V L. 821-35 ; S].

**Réponses tolérées**
- La dotation au compte 6866 « Dotations pour dépréciation des éléments financiers » : points complets.
- Une incidence sur le résultat présentée en valeur absolue (perte de 750 000 €) : points complets.

**Erreurs fréquentes**
- Retenir l'écart de 50 000 € de la présidente, ou déprécier jusqu'aux capitaux propres de la filiale (550 000 €) sans justifier ce choix (`JUR-F07`).
- Débiter un compte de charges exceptionnelles supprimé ou un compte de provision pour risques (`JUR-F04`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP estimations § 14-28 ; NEP déclarations ; NEP anomalies § 14-17 ; NEP rapport § 06 ; C. com. L. 821-63 I 2°, L. 821-35 | Procédures ; déclarations ; anomalies non corrigées ; communication ; secret | [V] ; application : [S] | F11 § 14.1, § 17.1, § 27, § 57 |
| PCG art. 214-5 (p. 23), 214-15 à 214-17 (p. 25), 221-3 (p. 28) ; liste des comptes du PCG 2026 (68662, 2961) | Dépréciation ; valeur d'utilité ; comptes | [V] | F11 § 57 |

### 3.10 L'opinion sur les comptes annuels de 2026 (1,5 pt)

**Opinion (0,75 pt)**
- Anomalie **significative non corrigée** (900 000 €, 15,00 fois le seuil) ; aucune limitation : le cabinet a obtenu les éléments nécessaires.
- Ses incidences **ne peuvent être clairement circonscrites** : elle porte sur l'**actif principal** d'une holding (92,3 % du total du bilan), change un **bénéfice** de 150 000 € en **perte** de 750 000 € et réduit les capitaux propres de 35,3 % ; une réserve laisserait au lecteur un bilan et un résultat dont presque aucun agrégat n'est exact, et ne lui permettrait pas de fonder son jugement en connaissance de cause.
- Le cabinet **refuse de certifier** les comptes, pour **désaccord** ; les motifs figurent dans la partie « Fondement de l'opinion » et ont été communiqués au préalable au conseil d'administration [V NEP rapport § 06, § 12-13 ; R. 821-180].

**Les autres opinions écartées (0,5 pt)**
- **Certification sans réserve** : impossible avec une anomalie significative non corrigée.
- **Réserve pour désaccord** : réservée aux incidences clairement circonscrites, dont la réserve suffit à l'utilisateur [V NEP rapport § 09-10] ; ce n'est pas le cas ici.
- **Impossibilité de certifier** : elle suppose une limitation des travaux ou des incertitudes multiples [V NEP rapport § 14] ; le cabinet a pu conclure, il est en désaccord.
- Si la présidente avait corrigé les comptes, la certification aurait été **sans réserve**.

**Le rapport sur les risques (0,25 pt)** : le rapport destiné aux dirigeants, qui porte sur l'ensemble, doit être **cohérent avec l'opinion** : il fait état des risques financiers (pertes de FRONDALIS Ispagnac, endettement, dépendance à la Banque), comptables (évaluation des titres) et de gestion (prévisions non étayées, absence de suivi des écarts), avec d'éventuelles recommandations, sans immixtion dans la gestion, après un entretien avec la présidente [V L. 821-57 ; NEP trois exercices § 34, § 47-49, § 51].

**Réponses tolérées**
- Une réserve pour désaccord argumentée par le caractère chiffré et isolé de l'anomalie, si le refus est discuté : 0,75 pt sur 1,5.

**Erreurs fréquentes**
- Émettre une impossibilité de certifier pour une anomalie identifiée et chiffrée (`JUR-A02`).
- Formuler une simple observation (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 09-14 ; R. 821-180 | Quatre opinions ; refus de certifier ; communication préalable | [V] ; caractère non circonscrit : [S] | F11 § 8.1, § 8.2, § 47, § 57 |
| C. com. L. 821-57 ; NEP trois exercices § 34, § 47-49, § 51 | Rapport sur les risques ; cohérence avec l'opinion | [V] | F09 § 13 ; F11 § 33 |

---

### Partie B – Durabilité (12 points)

### 3.11 « Pourquoi abandonner la GRI pour une norme européenne ? » (3 pts)

**Les normalisateurs et leur logique (1 pt)**
- **GRI** : normes universelles, sectorielles et thématiques, centrées sur les **impacts** de l'organisation sur l'économie, l'environnement et la population [S, F12 § 1].
- **ISSB** (au sein de la Fondation IFRS) : normes IFRS S1 et S2, centrées sur les **investisseurs** : risques et opportunités liés à la durabilité susceptibles d'affecter les flux de trésorerie, l'accès au financement ou le coût du capital (approche financière) ; elles s'appliquent quand une juridiction les adopte [S, F12 § 1, § 41].
- **EFRAG** : conseiller technique de la Commission, il prépare les **ESRS**, que la Commission adopte par actes délégués, fondées sur la **double matérialité** ; la **norme volontaire** pour les PME est issue de ses travaux et il en publie les guides d'application [V règl. 2026/1563 consid. 3 ; norme volontaire § 5 ; F12 § 1, § 44].
- **Interopérabilité** : la déclaration commune EFRAG-GRI de 2023 aligne définitions et informations sur les impacts ; une entité qui publie selon les ESRS est réputée publier « en se référant » aux normes GRI ; un guide IFRS Foundation-EFRAG de 2024 rapproche ESRS et normes de l'ISSB, notamment sur le climat [V pages EFRAG, GRI et ifrs.org ; F12 § 1, § 27, § 33].

**Le rapport de 2025 et la norme volontaire (1 pt)**
- Le rapport de 2025, « inspiré » des normes GRI, sans définition, sans nombre d'entrées et sans index de contenu, ne peut se dire établi selon ces normes, ni même en s'y référant [S, F12 § 27] : c'est un document de communication, que la Banque ne peut ni comparer ni suivre.
- La **norme volontaire** s'adresse aux entreprises non soumises de 1 000 salariés au plus et vise précisément les demandes des **banques** ; elle comprend un **module de base**, exigence minimale, et un **module complet** ; FRONDALIS déclare l'option retenue et établit son rapport sur une **base consolidée**, les parcs étant exploités par les filiales, dont elle donne la liste [V norme volontaire § 1-2, § 6-7, § 27 a), c), d)].
- La sécurité des clients et la forêt ne sont pas des points de données du module de base : ce sont des **informations supplémentaires**, sectorielles ou propres à l'entreprise, que la norme invite à ajouter, et que sa liste des questions possibles mentionne (sécurité des utilisateurs, protection des enfants ; écosystèmes) [V norme volontaire § 12-13, appendice B]. FRONDALIS n'abandonne pas l'esprit de la GRI : elle peut reprendre ses informations sur les impacts, avec des définitions.

**Étendue et limites de ce que la Banque peut exiger (1 pt)**
- **Aucune obligation légale** : FRONDALIS n'est pas soumise (hypothèse) et la norme n'impose ni publication ni avis d'assurance [V norme volontaire § 4 ; règl. 2026/1560 consid. 5]. La vérification n'est due qu'en vertu de l'**avenant** au prêt (question 3.1).
- Les exigences de la Banque sont **contractuelles** : elle peut les imposer comme condition de son prêt et de la bonification. Le plafond qui protège les entreprises de la chaîne de valeur des entreprises soumises ne s'applique pas : la Banque ne demande pas ces informations pour sa propre information en matière de durabilité (hypothèse) [V F12 § 4, § 31].
- Les établissements de crédit sont seulement **encouragés** à limiter leurs demandes aux informations de la norme volontaire [V règl. 2026/1560 consid. 5] : les **trente questions supplémentaires** vont au-delà ; FRONDALIS peut les discuter, sans disposer du droit de refus que le plafond réserve aux entreprises de la chaîne de valeur [S].
- Limites du rapport : il ne couvre que ce que la norme et les ajouts déclarés prévoient ; FRONDALIS ne peut se dire conforme à la norme qu'en respectant intégralement le module retenu [V norme volontaire § 27 a)].

**Réponses tolérées**
- La mention de la TCFD, intégrée aux normes de l'ISSB : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Appliquer le plafond de la chaîne de valeur aux demandes de la Banque (`JUR-A05`).
- Présenter la norme volontaire comme obligatoire ou comme imposant un avis d'assurance (`JUR-A01`).
- Proposer à FRONDALIS de concevoir de nouveaux indicateurs ou de se fixer des cibles (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. 2026/1560 consid. 5, annexe I § 1-7, § 10-13, § 27, appendice B | Norme volontaire ; modules ; base consolidée ; informations supplémentaires ; banques | [V] (appendice B relu le 31/12/2026) | F12 § 4, § 29, § 44, § 54 |
| Règl. 2026/1563 consid. 3 ; déclaration EFRAG-GRI ; guide IFRS Foundation-EFRAG | Normalisateurs ; interopérabilité | [V] ; logiques GRI et ISSB : [S] | F12 § 1, § 27, § 33, § 41 |

### 3.12 Double matérialité et caractéristiques des informations (3,5 pts)

**Les deux dimensions (0,75 pt)**
- **Matérialité d'impact** : impacts positifs ou négatifs, réels ou potentiels, de l'entreprise sur la population ou l'environnement, liés à ses activités propres et à sa chaîne de valeur ; un impact négatif s'apprécie par sa **gravité** (ampleur, étendue, caractère irrémédiable) et, s'il est potentiel, par sa **probabilité** [V ESRS 1 (2026) § 39-40].
- **Matérialité financière** : effets financiers, actuels ou raisonnablement attendus, sur la situation, les performances, les flux de trésorerie, l'**accès au financement** ou le **coût du capital**, selon leur probabilité et leur ampleur ; les risques naissent des impacts, des **dépendances** et d'autres facteurs [V § 47-48, § 50]. Un thème est matériel au titre de l'une, de l'autre ou des deux [V § 35]. La norme volontaire, sans analyse de matérialité, demande des informations dans ces deux perspectives [V norme volontaire § 10].

**Impacts, risques et opportunités du groupe (1,5 pt)** (analyse qualitative, sans notation)
- **Sécurité des clients** : **impact négatif réel** (dix-huit accidents au moins ayant nécessité les secours en 2026) ; **impact négatif potentiel** grave : chute d'un enfant, blessure irrémédiable ou décès, plus probable en été, quand la fréquentation est la plus forte ; impact lié aux activités propres des trois parcs et à leurs équipements.
- **Forêt** : **impacts négatifs réels** sur les arbres porteurs (fixations, charges), les sols piétinés et la faune dérangée ; **impact potentiel** : dépérissement d'arbres fragilisés. La retenue de sept arbres dangereux protège les clients mais montre l'exposition de la ressource.
- **Risques** : fermeture administrative ou suspension d'un parcours après un accident grave ; hausse des primes ou refus d'assurance ; réputation auprès des familles et des écoles ; **coût du financement** : perte de la bonification de 0,30 point (environ 3 750 € par an) si le taux dépasse 1,4 ; **dépendance** à la forêt : un arbre malade ou une tempête ferme un parcours.
- **Opportunités** : un taux d'accidents bas et vérifié, des arbres inspectés, argument commercial auprès des groupes et conditions de crédit plus favorables.

**Comparabilité et vérifiabilité (1,25 pt)**
- **Comparabilité** : le taux rapporté aux entrées permet de comparer les parcs entre eux et d'une année à l'autre, ce que le nombre brut de 2025 (14 accidents, sans définition ni entrées) ne permettait pas ; la définition (intervention des secours) doit rester **stable** et figurer dans la note de méthode ; un autre exploitant qui compte tous les incidents ne serait pas comparable [V ESRS 1 (2026) appendice B, QC10-QC12 ; norme volontaire § 11].
- **Vérifiabilité** : billetterie, registres, déclarations à l'assureur, comptes rendus des secours et rapports de l'arboriste permettent de vérifier les informations [V QC13-QC15]. À Châteauneuf-de-Randon, l'été n'est plus vérifiable : le taux de 1,2 publié n'est pas étayé pour 21,3 % des entrées du groupe (question 3.14). Les informations sur la forêt sont vérifiables et vérifiées.
- Le taux de ce parc (0,8, contre 1,3 et 1,5 ailleurs) et le refus de mentionner la difficulté posent aussi une question de **neutralité** : l'information favorable est présentée sans ses limites [V QC7-QC8].

**Réponses tolérées**
- La mention de la norme thématique des ESRS sur les consommateurs et utilisateurs finaux, désignée par son objet : sans points supplémentaires, sans pénalité.

**Erreurs fréquentes**
- Traiter la sécurité des clients comme la santé et la sécurité des salariés (`JUR-A01`).
- Ignorer le lien entre la donnée et le coût du financement (`JUR-A06`).
- Évaluer la matérialité par une note chiffrée (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| ESRS 1 (2026) § 35, § 39-40, § 47-48, § 50, appendice B (QC7-QC15) ; norme volontaire § 10-11 | Double matérialité ; gravité ; dépendances ; comparabilité ; vérifiabilité ; neutralité | [V] ; qualification : [S] | F12 § 6, § 27, § 29, § 54 |

### 3.13 L'assurance, la vérification confiée au cabinet et son indépendance (1,5 pt)

**Assurance raisonnable et assurance limitée (0,5 pt)**
- L'**assurance limitée** repose sur des vérifications moindres en **nature**, en **étendue** et en **durée** ; sa conclusion s'exprime sous une **forme négative** (pas d'erreur, d'omission ou d'incohérence importante relevée) ; l'**assurance raisonnable**, celle de la certification des comptes, s'exprime sous une **forme positive** [V LD 2026, « Niveau d'assurance »]. La mission légale de certification des informations en matière de durabilité ne prévoit que l'assurance limitée [V F13 § 2.3].
- Une assurance raisonnable supposerait une autre lettre de mission, des travaux et des honoraires plus élevés ; la Banque a accepté par écrit l'assurance limitée [S, F13 § 24].

**Ce que couvre la vérification (0,5 pt)**
- C'est une **prestation** définie par la lettre de mission [V L. 821-2 IV, R. 821-195]. La mission légale s'organise en **quatre axes** : processus de double matérialité, conformité des informations, taxonomie, balisage à terme [V LD 2026 § 2]. Ici, seul l'axe des **informations** a un objet, réduit à **deux parties** (sécurité, forêt) appréciées au regard de la **note de méthode** : la norme volontaire ne prévoit pas d'analyse de double matérialité ; aucune information de taxonomie ni aucun balisage [S, F13 § 11].

**Indépendance (0,5 pt)**
- Avant d'accepter, le cabinet vérifie qu'il peut réaliser la prestation en toute indépendance et **poursuivre** la certification des comptes [V A. 821-55 § 15].
- Il ne participe **ni à la collecte des données ni aux calculs** (risque d'autorévision) [V code de déontologie art. 5 II ; L. 821-28 IV].
- Honoraires fixés d'après le temps passé, **sans la prime** proposée (question 3.3) [V code de déontologie art. 13].
- Il ne défend pas FRONDALIS auprès de la Banque et documente son analyse [V A. 821-55 § 41-43 ; S, F10 § 12].

**Réponses tolérées**
- Une présentation en tableau comparatif avec la certification des comptes : points complets pour la comparaison.

**Erreurs fréquentes**
- Présenter la vérification comme une certification légale ou une assurance raisonnable (`JUR-A01`).
- Omettre l'incidence de la prime sur l'indépendance de la prestation (`JUR-A03`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 2, « Niveau d'assurance » ; C. com. L. 821-2 IV, R. 821-195 | Quatre axes ; assurance limitée ; prestation | [V] ; application par analogie : [S] | F13 § 2, § 11, § 24 |
| A. 821-55 § 15, § 41-43 ; code de déontologie art. 5 II, 13 ; L. 821-28 IV | Indépendance ; autorévision ; honoraires | [V] | F10 § 12 ; F13 § 16 |

### 3.14 Les informations transmises (2,5 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1 pt)**
- **Lecture de la note de méthode** et prise de connaissance de la tenue des registres dans chaque parc — *identifier les critères et les risques d'erreur* [V LD 2026 § 5-6].
- **Rapprochement des entrées** avec la billetterie et les encaissements — *exhaustivité et exactitude du dénominateur ; cohérence avec les comptes* [V LD 2026 § 3.2, § 11].
- **Rapprochement des registres** avec les déclarations à l'assureur et les comptes rendus des secours, et **analyse mois par mois** des accidents de chaque parc — *exhaustivité et exactitude du numérateur* ; elle révèle l'absence de tout enregistrement à Châteauneuf-de-Randon en juin, juillet et août.
- **Demande d'informations** aux services de secours, par l'intermédiaire de FRONDALIS, et entretiens avec le chef de parc et les moniteurs — *recherche d'une autre source*.
- **Rapprochement du registre des arbres** avec les rapports de l'arboriste et **visite** des parcs — *exhaustivité des inspections, réalité du retrait des sept arbres*.
- **Recalcul** des taux et **déclaration écrite** de la présidente — *conformité du calcul, éléments sur les limites* [V LD 2026 § 8, § 12].

**Recalculs (0,75 pt)**

| Parc | Entrées | Accidents selon le registre | Taux pour 10 000 entrées |
|---|---:|---:|---:|
| Meyrueis | 60 000 | 8 | 1,3 |
| Châteauneuf-de-Randon | 50 000 | 4 | **0,8** |
| Ispagnac | 40 000 | 6 | 1,5 |
| **Groupe** | **150 000** | **18** | **1,2** |

Le taux publié est arithmétiquement exact (18 / 150 000 × 10 000), mais repose sur un registre incomplet.

**Portée de la difficulté (0,75 pt)**
- Les entrées de juin à août à Châteauneuf-de-Randon (32 000) représentent **64,0 %** des entrées du parc et **21,3 %** de celles du groupe ; aucun accident n'y est enregistré, alors que l'assureur a reçu trois déclarations de sinistre corporel.
- Au taux des deux autres parcs (14 / 100 000 × 10 000 = **1,4**), on pourrait attendre environ **4,5** accidents pendant cet été (32 000 × 1,4 / 10 000). Ce n'est qu'un ordre de grandeur, qui ne remplace pas une source.
- **Deux** accidents non enregistrés suffiraient à dépasser le seuil de la lettre de mission (2 / 150 000 × 10 000 = 0,13 > 0,1 ; un seul accident : 1 / 150 000 × 10 000 = 0,07, sous le seuil) ; avec les trois sinistres déclarés, le taux atteindrait 21 / 150 000 × 10 000 = **1,4**, au plafond ; **quatre** le porteraient à **1,5**, au-delà du plafond de bonification.
- La difficulté peut donc changer la décision de la Banque ; aucune autre procédure ne permet de reconstituer les accidents de l'été.

**Réponses tolérées**
- Une estimation fondée sur le taux du groupe publié (1,2), si elle est présentée comme un ordre de grandeur : points complets.

**Erreurs fréquentes**
- Ajouter d'office les trois sinistres déclarés, alors qu'on ignore si les secours sont intervenus (`JUR-A01`).
- Conclure que le taux est exact parce que le calcul est juste (`JUR-A06`).
- Énumérer des procédures sans objectif (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 5-6, § 8, § 11-12 | Démarche ; sources externes ; cohérence avec les comptes ; éléments suffisants | [V] ; application par analogie : [S] | F13 § 3, § 25, § 34 |

### 3.15 La conclusion sur les informations transmises (1,5 pt)

**Conclusions (0,75 pt)**
- **Sécurité des clients** : ce n'est pas une erreur établie, mais une **limitation** : les vérifications nécessaires n'ont pu être mises en œuvre sur l'été de Châteauneuf-de-Randon, sans autre source. Ses incidences **ne peuvent être circonscrites** : elle touche le numérateur de l'information principale, sur laquelle repose la bonification, pour plus d'un cinquième des entrées et la saison la plus fréquentée, et un petit nombre d'accidents suffit à franchir le seuil et le plafond. Conclusion : **impossibilité d'émettre un avis, motivée** [V LD 2026 § 17 ; F13 § 4.2-4.3].
- **Forêt** : informations vérifiées sans anomalie : **avis de conformité** [V LD 2026 § 17].
- La bonne foi affirmée par la présidente (« l'été s'est très bien passé ») ne remplace pas des éléments suffisants et appropriés [V LD 2026 § 12].

**Ce qui aurait conduit à un avis assorti d'une réserve (0,25 pt)** : une limitation circonscrite, par exemple une semaine de registre manquante en avril, sans effet possible sur le seuil, aurait conduit à un avis de conformité assorti d'une réserve motivée. Une erreur établie et non corrigée, par exemple trois accidents connus et omis, relèverait d'une réserve ou d'une non-conformité, non d'une impossibilité [V LD 2026 § 17 ; S].

**Comparaison avec l'opinion sur les comptes (0,5 pt)**
- **Comptes** : mission légale, assurance raisonnable ; **refus de certifier pour désaccord** : le cabinet a réuni les éléments et identifié une anomalie que la présidente refuse de corriger (question 3.10).
- **Informations transmises** : prestation, assurance limitée ; **impossibilité d'émettre un avis** sur la sécurité, pour **limitation**, et conformité sur la forêt.
- Deux rapports, deux objets, deux motifs : désaccord d'un côté, limitation de l'autre. Les deux conclusions suivent la même grille (anomalie ou limitation, importance, caractère circonscrit), et aucune ne s'étend à l'autre objet [S].

**Réponses tolérées**
- Un avis de non-conformité argumenté par le refus de mentionner la difficulté, si la limitation est identifiée : 0,25 pt sur 0,75.

**Erreurs fréquentes**
- Émettre un avis de conformité au motif que le calcul est exact (`JUR-A02`).
- Qualifier la limitation de non-conformité, ou formuler une seule conclusion pour les deux parties (`JUR-A02`).
- Étendre le refus de certifier aux informations transmises (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 12, § 17, annexe 2 | Quatre avis ; impossibilité motivée ; éléments suffisants | [V] ; qualification : [S] | F13 § 4.2-4.3, § 18, § 24, § 34 |
| NEP rapport § 12-13 | Refus de certifier | [V] | F11 § 8.1 |
