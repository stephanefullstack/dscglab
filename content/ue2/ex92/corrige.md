# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 92 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F02 coût du capital, F03 évaluation, F05 ingénierie financière, F06 marchés financiers, F10 auteurs et théories, F11 données de marché, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (bêtas désendettés et réendetté, coût des capitaux propres avec et sans prime, CMPC, modèle à trois facteurs ; résultat d'exploitation, impôt, BFR, variation du BFR et flux de trésorerie disponibles ; flux actualisés, valeur terminale, VGE, valeur des capitaux propres et par action, valeur sans prime ; actions nouvelles, valeur après l'opération, répartition et dilution ; rentabilité espérée, écart-type, bêta, ratios de Sharpe et de Treynor des placements de SANTÉRIA, écart-type avec une corrélation égale à 1 ; barème, liste noire, hors-programme ; adhérents et chiffre d'affaires du plan, flux normatif, décote et perte par action, répartitions après la cession et avec la souscription de SANTÉRIA, seuils de contrôle, rentabilité du fonds et poids de la participation vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple des flux erronés à la question 2.1 ou un CMPC erroné à la question 2.2, repris dans la valeur de la question 2.3, ou une valeur par action erronée reprise dans la décote de la question 2.5).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Business plan 2027-2031 et flux de trésorerie disponibles ; effet d'un BFR négatif qui grandit avec le réseau | `3.1.b` Construire un business plan | 2 |
| 2.2 Bêtas désendettés, bêta réendetté, MEDAF avec prime de taille et d'illiquidité, CMPC ; raison et limites de la prime | `3.1.a` Maîtriser les méthodes d'évaluation par les flux financiers ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché | 3 |
| 2.3 Flux actualisés, valeur terminale, VGE, valeur des capitaux propres part du groupe et par action ; flux normatif, dette hors location et intérêts des directeurs associés | `3.1.c` Déterminer une valeur terminale à l'infini avec ou sans taux de croissance ; `3.1.d` Distinguer la valeur globale de l'entreprise (VGE) de la valeur des capitaux propres (VCP) | 2,5 |
| 2.4 Coût des capitaux propres par le modèle à trois facteurs, comparaison avec le MEDAF, limites du MEDAF | `5.2.c` Maîtriser les principaux modèles d'évaluation du risque financier utilisés en finance | 1,5 |
| 2.5 Actions nouvelles, décote et dilution en valeur ; répartition sans et avec souscription de SANTÉRIA ; seuils de contrôle du fondateur, aménagements ; comparaison avec une introduction en bourse | `4.2.a` Repérer les stratégies des groupes dans la gestion de leur capital ; `4.2.e` Analyser les introductions en bourse, les retraits de la cotation et les offres publiques | 3,5 |
| 2.6 Rentabilité annuelle du fonds par scénario, espérance et écart-type ; exigence du fonds | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier | 1 |
| 2.7 Placements de SANTÉRIA sans et avec souscription : rentabilité, écart-type, bêta, Sharpe, Treynor, effet de la corrélation, risque diversifiable, conclusion | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 3,5 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 3.1 = 6 points (3.1.b = 2 ; 3.1.a = 1,5 avec 2.2-01 à 2.2-03 ; 3.1.c = 1 avec 2.3-02 et 2.3-03 ; 3.1.d = 1,5 avec 2.3-01, 2.3-04 et 2.3-05), 5.2 = 4 points (5.2.a = 1,5 avec 2.2-04 à 2.2-06 ; 5.2.c = 1,5 ; 5.2.b = 1), 4.2 = 3,5 points (4.2.a = 2,5 avec 2.5-01 à 2.5-05 ; 4.2.e = 1 avec 2.5-06 et 2.5-07), 5.3 = 3,5 points (5.3.c = 2 avec 2.7-01 à 2.7-04 ; 5.3.b = 1 avec 2.7-05 et 2.7-06 ; 5.3.a = 0,5 avec 2.7-07). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les questions 2.4 (avec le seul MEDAF de la question 2.2), 2.6 et 2.7 se traitent sans les résultats des questions 2.1 à 2.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les bêtas, les structures financières des réseaux cotés, la prime de taille et d'illiquidité, les sensibilités et les primes du modèle à trois facteurs, la corrélation et les paramètres des placements de SANTÉRIA sont fournis (3.1.a, 5.2.c, 5.3.c) : le candidat n'estime rien. Le portefeuille ne compte que deux actifs et aucune composition optimale n'est recherchée (exclusions de 5.3.b et 5.3.c). Les modalités de l'entrée du fonds, ses droits au comité stratégique et les règles de vote des statuts sont des faits d'énoncé : aucun accord entre les associés ni aucune règle du droit des sociétés n'est développé, et l'imposition des associés n'est pas abordée (exclusions de 4.2.d et 4.2.e). L'introduction en bourse n'est qu'une comparaison, sans calcul ni procédure. Aucune règle propre aux organismes d'assurance n'est attendue pour SANTÉRIA. Les retraitements des locations relèvent du dossier 1 et ne sont pas refaits : le business plan traite les loyers comme des charges d'exploitation.

---

### 2.1 Business plan et flux de trésorerie disponibles (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Nombre moyen d'adhérents (124 400 à 166 800), chiffre d'affaires des clubs et chiffre d'affaires consolidé (**93,79** ; 101,33 ; 109,99 ; 119,27 ; **128,67 M€**), EBITDA après loyers (**13,13** à **20,59 M€**) | 0,5 |
| 2.1-02 | Résultat d'exploitation (7,48 à 12,96), impôt de 25 % sur le résultat d'exploitation (1,87 à 3,24), investissements (11,20 à 12,00) | 0,5 |
| 2.1-03 | BFR de fin d'année (− 15,94 à − 21,87), variation du BFR négative (− 1,14 à − 1,59) **ajoutée** aux flux ; flux de trésorerie disponibles **1,20 ; 2,44 ; 3,90 ; 5,43 ; 6,94 M€** | 0,5 |
| 2.1-04 | Effet du BFR négatif : la croissance dégage de la trésorerie (7,07 M€ sur cinq ans) au lieu d'en consommer ; elle suppose des abonnements annuels toujours payés d'avance et une croissance continue ; l'effet s'inverse si l'activité recule (résiliations, passage aux abonnements mensuels, fermetures) | 0,5 |

**Calcul (1,5 pt)** (M€, montants arrondis ligne par ligne)

| | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---:|---:|---:|---:|---:|
| Adhérents moyens (46 clubs + nouveaux clubs) | 124 400 | 133 600 | 144 200 | 155 500 | 166 800 |
| Chiffre d'affaires des clubs (adhérents × revenu moyen) | 90,19 | 97,53 | 105,99 | 115,07 | 124,27 |
| Redevances des franchisés | 3,60 | 3,80 | 4,00 | 4,20 | 4,40 |
| **Chiffre d'affaires consolidé** | **93,79** | **101,33** | **109,99** | **119,27** | **128,67** |
| EBITDA après loyers (14,00 % à 16,00 %) | 13,13 | 14,69 | 16,50 | 18,49 | 20,59 |
| Dotations aux amortissements | − 5,65 | − 6,13 | − 6,62 | − 7,13 | − 7,63 |
| Résultat d'exploitation | 7,48 | 8,56 | 9,88 | 11,36 | 12,96 |
| Impôt (25 %) | − 1,87 | − 2,14 | − 2,47 | − 2,84 | − 3,24 |
| Investissements (4 × 2,00 + renouvellement) | − 11,20 | − 11,40 | − 11,60 | − 11,80 | − 12,00 |
| BFR de fin d'année (− 17 % du chiffre d'affaires ; − 14,80 fin 2026) | − 15,94 | − 17,23 | − 18,70 | − 20,28 | − 21,87 |
| Variation du BFR | − 1,14 | − 1,29 | − 1,47 | − 1,58 | − 1,59 |
| **Flux de trésorerie disponible** = EBITDA après loyers − impôt − variation du BFR − investissements | **1,20** | **2,44** | **3,90** | **5,43** | **6,94** |

Par exemple en 2027 : 124 400 × 725 € = 90,19 M€ ; 90,19 + 3,60 = 93,79 ; 93,79 × 14 % = 13,13 ; (13,13 − 5,65) × 25 % = 1,87 ; − 93,79 × 17 % = − 15,94 ; − 15,94 − (− 14,80) = − 1,14 ; 13,13 − 1,87 − (− 1,14) − 11,20 = **1,20 M€**. Somme des flux de 2027 à 2031 : 19,91 M€.

Le chiffre d'affaires croît de 7,80 % en 2027 et de 8,14 % par an en moyenne de 2026 à 2031 ; les flux sont faibles au début, car les 8,00 M€ d'ouvertures annuelles pèsent sur des clubs encore peu remplis, puis augmentent avec la maturité des clubs ouverts et la hausse de la marge.

**Le BFR négatif qui grandit (0,5 pt).** Les adhérents paient leurs abonnements annuels avant d'utiliser les clubs : VIGORANE encaisse avant de servir, et ses dettes envers les adhérents (abonnements encaissés d'avance) dépassent ses stocks et créances. Chaque club ouvert et chaque hausse du chiffre d'affaires accroissent ce financement gratuit : la variation du BFR est négative et **s'ajoute** aux flux (7,07 M€ de 2027 à 2031, soit l'équivalent de plus de trois ouvertures). Cette ressource n'est pas un profit : elle correspond à des séances dues aux adhérents. Elle suppose que la croissance continue et que les adhérents gardent le paiement d'avance ; si les résiliations augmentent, si les adhérents préfèrent les abonnements mensuels ou si le réseau cesse de croître, le BFR se réduit en valeur absolue et la variation devient un emploi, au moment même où l'activité faiblit. La saisonnalité des encaissements (septembre et janvier) fait en outre varier fortement le BFR dans l'année : au 31 décembre, juste avant les encaissements de janvier, il est moins négatif qu'au début de février. Le BFR de fin d'année n'en donne qu'une photographie. Le flux normatif de l'annexe 2.4 n'en retient donc que la part liée à une croissance de 2 %.

**Réponses tolérées** : flux calculés à partir du résultat d'exploitation après impôt augmenté des dotations (même résultat) ; BFR calculé par 61,2 jours (même résultat à l'arrondi près) ; écart d'un centime dû aux arrondis.

**Erreurs fréquentes**
- `JUR-E01` — retrancher le BFR au lieu de sa variation, ou retrancher une variation négative comme un emploi ; déduire les intérêts des emprunts des flux de trésorerie disponibles.
- Calculer l'impôt sur l'EBITDA après loyers au lieu du résultat d'exploitation, ou ajouter aux dotations celles des droits d'utilisation alors que les loyers sont déjà déduits (double déduction).
- Appliquer le revenu moyen aux seuls adhérents des 46 clubs existants ou oublier les redevances des franchisés.

**Références** : F03 § 2.1 (flux de trésorerie disponibles : EBITDA ou résultat d'exploitation, impôt sur le résultat d'exploitation, variation du BFR, investissements) [V guide p. 64] ; programme 3.1.b « construction des flux prévisionnels à partir d'hypothèses d'exploitation » [V guide p. 64].

---

### 2.2 Coût des capitaux propres et CMPC (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Bêtas désendettés : MOVENSIA 0,92 / (1 + 0,75 × 0,20) = **0,80** ; ATHLORIS 1,12 / 1,60 = **0,70** ; QUINTALYS 1,17 / 1,30 = **0,90** ; moyenne **0,80** | 0,5 |
| 2.2-02 | D / CP cible = 20 / 80 = 0,25 ; bêta réendetté 0,80 × (1 + 0,75 × 0,25) = **0,95** ; coût des capitaux propres 4,0 % + 0,95 × 5,0 % = 8,75 %, + 3,00 points = **11,75 %** | 0,5 |
| 2.2-03 | Coût de la dette après impôt 5,00 % × 0,75 = 3,75 % ; CMPC = 11,75 % × 80 % + 3,75 % × 20 % = **10,15 %** | 0,5 |
| 2.2-04 | Relation entre incertitude et rentabilité exigée : un investisseur qui craint le risque n'accepte un placement plus incertain que contre une rentabilité espérée plus forte ; le MEDAF ne rémunère que le risque systématique d'un titre liquide détenu par un investisseur diversifié | 0,5 |
| 2.2-05 | Application à VIGORANE : absence de marché des actions (sortie longue et incertaine), taille et concentration régionale, dépendance au fondateur et aux directeurs, information moins abondante qu'une société cotée, risque d'exécution d'un plan de quatre ouvertures par an, associés peu diversifiés | 0,5 |
| 2.2-06 | Limites de la prime : posée par le cabinet sans mesure de marché, partiellement subjective, risque de double compte avec un plan prudent ; effet considérable sur la valeur (sans la prime, le CMPC tombe à 7,75 %) : elle devient un enjeu de la négociation | 0,5 |

**Bêtas (1 pt).** La formule de Hamada avec IS (annexe 2.3) donne le bêta désendetté de chaque réseau, qui ne mesure que le risque de l'activité :

| Réseau | Bêta des capitaux propres | D / CP | 1 + 0,75 × D / CP | Bêta désendetté |
|---|---:|---:|---:|---:|
| MOVENSIA Clubs | 0,92 | 0,20 | 1,15 | 0,80 |
| ATHLORIS Fitness | 1,12 | 0,80 | 1,60 | 0,70 |
| QUINTALYS Sport | 1,17 | 0,40 | 1,30 | 0,90 |
| **Moyenne** | | | | **0,80** |

ATHLORIS, le plus endetté (D / CP = 0,80), a un bêta des capitaux propres proche de celui de QUINTALYS (1,12 contre 1,17), mais l'activité la moins risquée (0,70) : son bêta tient surtout à son endettement. La structure cible de VIGORANE (D / (D + CP) = 20 %) donne D / CP = 0,25 et un bêta réendetté de 0,80 × 1,1875 = **0,95**.

**Coûts (0,5 pt).**
- MEDAF : 4,0 % + 0,95 × 5,0 % = 8,75 % ; avec la prime de taille et d'illiquidité : **11,75 %**.
- Dette : 5,00 % × (1 − 25 %) = 3,75 %.
- **CMPC** = 11,75 % × 0,80 + 3,75 % × 0,20 = 9,40 % + 0,75 % = **10,15 %**.

Pour information, la structure retenue est proche de celle qui résulte de l'évaluation (18,00 / (18,00 + 71,91 + 2,40) = 19,50 %, question 2.3).

**Pourquoi une prime (1,5 pt).** La rentabilité exigée rémunère l'incertitude : à rentabilité espérée égale, un investisseur qui craint le risque préfère l'actif le plus sûr ; pour détenir un actif plus incertain, il exige une prime (programme 5.2.a). Le MEDAF (Sharpe, 1964) ne rémunère que le risque systématique, mesuré par le bêta, parce qu'il suppose des investisseurs diversifiés et des titres que l'on peut vendre à tout moment. Ces hypothèses ne valent pas pour VIGORANE :
- **illiquidité** : il n'existe pas de marché des actions ; un associé ne peut sortir qu'en trouvant un acheteur, à un prix négocié, après plusieurs années (CALVENOR ne sortira qu'en 2032) ;
- **taille et concentration** : 46 clubs dans deux régions, exposés à l'arrivée de réseaux à bas prix et aux résultats de quelques clubs ; dépendance au fondateur et aux directeurs de clubs ;
- **information** : les comptes ne sont suivis par aucun analyste ; l'asymétrie d'information entre la direction et les apporteurs de capitaux (Akerlof, 1970) conduit ceux-ci à exiger davantage ;
- **plan** : quatre ouvertures par an, c'est un rythme jamais tenu par le groupe ;
- **associés peu diversifiés** : la holding du fondateur et les directeurs supportent aussi le risque spécifique, que le MEDAF suppose éliminé.

**Ce que l'on peut reprocher à la prime.** Les 3,00 points ne sortent d'aucun modèle : le cabinet les pose selon l'usage, sans mesure de marché (les primes sont fournies au candidat, qui n'a pas à les justifier : programme 3.1.a). Ils peuvent compter deux fois le même risque si le plan est déjà prudent. Leur poids est considérable : sans la prime, le CMPC serait de 7,75 % et l'action vaudrait 197,79 € au lieu de 119,85 € (calcul non exigé). La prime est donc la variable que CALVENOR et le fondateur discutent : le fonds a intérêt à la gonfler, le fondateur à la réduire.

**Réponses tolérées** : bêta réendetté écrit 0,9500 ; CMPC de 10,15 % calculé avec le seul bêta médian (0,80, même résultat) ; prime décomposée en prime de taille et prime d'illiquidité ; mention du rôle de la prime dans le prix de 105 € (question 2.5).

**Erreurs fréquentes**
- `JUR-E02` — réendetter chaque bêta avant d'en faire la moyenne, ou prendre la moyenne des bêtas des capitaux propres sans les désendetter ; utiliser D / (D + CP) = 0,20 au lieu de D / CP = 0,25 dans la formule.
- Ajouter la prime au CMPC au lieu du coût des capitaux propres, ou appliquer l'IS au coût des capitaux propres.
- Retenir des comparables endettés « dettes de location comprises » alors que les flux de VIGORANE sont après loyers.

**Références** : F02 § 2 (MEDAF avec primes additives), § 3 (Hamada avec IS), § 4 et § 5 (coût de la dette et CMPC) [V programme l. 509-511 ; V guide p. 64] ; F10 § 1 et § 2 (Akerlof, 1970 ; Sharpe, 1964) [S] ; F11 § 3 (fourchettes des bêtas et prime de taille de 1 à 3 points pour une PME non cotée) [V].

---

### 2.3 Valeur terminale, VGE et valeur par action (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Flux actualisés à 10,15 % : 1,09 ; 2,01 ; 2,92 ; 3,69 ; 4,28 ; somme **13,99 M€** | 0,5 |
| 2.3-02 | Valeur terminale fin 2031 = 10,35 / (10,15 % − 2,00 %) = **126,99 M€**, actualisée sur cinq ans : **78,32 M€** | 0,5 |
| 2.3-03 | Flux normatif : sans ouverture après 2031, le flux de 2031 (8,00 M€ d'ouvertures, BFR libéré par une croissance de 7,9 %) ne peut pas croître de 2 % à l'infini ; renouvellement égal aux dotations ; g < CMPC et plausible ; la valeur terminale fait 84,84 % de la VGE | 0,5 |
| 2.3-04 | VGE = **92,31 M€** ; valeur des capitaux propres part du groupe = 92,31 − 18,00 − 2,40 = **71,91 M€** ; **119,85 €** par action | 0,5 |
| 2.3-05 | Cohérence : loyers déduits des flux, donc dettes de location non déduites (sinon double compte : 7,91 M€, valeur absurde) ; les flux consolidés comprennent 100 % des douze clubs détenus à 80 %, d'où la déduction des 20 % des directeurs associés (20 % × 10 × 1,20 = 2,40 M€) | 0,5 |

**Calcul (1,5 pt).**

| M€ | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---:|---:|---:|---:|---:|
| Flux de trésorerie disponible | 1,20 | 2,44 | 3,90 | 5,43 | 6,94 |
| Facteur d'actualisation à 10,15 % | 0,907853 | 0,824197 | 0,748250 | 0,679301 | 0,616705 |
| Flux actualisé | 1,09 | 2,01 | 2,92 | 3,69 | 4,28 |

- Somme des flux actualisés : **13,99 M€**.
- Valeur terminale à la fin de 2031 : 10,35 / (0,1015 − 0,02) = 10,35 / 0,0815 = **126,99 M€** ; actualisée : 126,99 × 0,616705 = **78,32 M€**.
- **VGE** = 13,99 + 78,32 = **92,31 M€**.
- Intérêts des directeurs associés : 20 % × (10 × 1,20) = 2,40 M€.
- **Valeur des capitaux propres part du groupe** = 92,31 − 18,00 − 2,40 = **71,91 M€**, soit 71 910 000 / 600 000 = **119,85 €** par action.

**Le flux retenu pour la valeur terminale (0,5 pt).** Le modèle de Gordon et Shapiro suppose un flux qui croît à un taux constant inférieur au taux d'actualisation, pour toujours. Le flux de 2031 ne s'y prête pas : il supporte 8,00 M€ d'ouvertures et bénéficie d'un BFR libéré par une croissance de 7,9 % du chiffre d'affaires, deux effets qui cessent quand le réseau n'ouvre plus de clubs. Le capitaliser à 2 % (6,94 × 1,02 = 7,08 M€) mêlerait une croissance de 2 % à des dépenses de croissance rapide et sous-évaluerait la valeur terminale (86,87 M€). Le flux normatif retient l'EBITDA après loyers de 2031 augmenté de 2 %, des investissements de renouvellement égaux aux dotations de 2031 augmentées de 2 % (7,78 M€ ; un réseau stable doit remplacer ce qu'il use), soit 21,00 − 0,25 × (21,00 − 7,78) − 7,78 + 0,44 = 10,35 M€, et le seul BFR dégagé par une croissance de 2 %. Ce taux, inférieur au CMPC et à la croissance nominale de long terme de l'économie, est prudent : les clubs ouverts de 2029 à 2031 ne sont pas encore pleins en 2031. La valeur terminale représente 84,84 % de la VGE : l'évaluation dépend surtout des hypothèses de long terme (marge de 16 %, croissance de 2 %, CMPC).

**La dette et les intérêts des directeurs associés (0,5 pt).** La valeur des capitaux propres s'obtient en déduisant de la VGE les droits des autres apporteurs de capitaux, comptés de la même façon que dans les flux. Les flux sont calculés après loyers : les bailleurs sont déjà payés dans les flux, comme des fournisseurs. Les dettes de location (64,00 M€) ne doivent donc pas être déduites une seconde fois : la valeur tomberait à 7,91 M€. À l'inverse, une évaluation qui partirait de l'EBITDA publié (avant loyers) devrait déduire les dettes de location et intégrer ces dettes dans la structure et dans le coût du capital ; les deux méthodes doivent rester cohérentes, et les bêtas des réseaux cotés sont désendettés avec une dette hors location pour la même raison. Les flux consolidés comprennent enfin la totalité des flux des douze clubs détenus à 80 % : 20 % de leur valeur appartient aux directeurs associés et ne revient pas aux associés de VIGORANE SAS.

**Réponses tolérées** : valeur par action de 119,84 € à 119,85 € selon les arrondis ; valeur terminale calculée en 2031 puis actualisée en une étape (10,35 / 0,0815 × 0,616705).

**Erreurs fréquentes**
- `JUR-E01` — actualiser la valeur terminale sur six ans, ou appliquer encore 1 + g au flux normatif de 2032.
- Déduire la dette brute (26,00 M€) au lieu de la dette nette, ou les dettes de location en plus de la dette financière.
- Oublier les intérêts des directeurs associés, ou déduire leur valeur comptable (1,20 M€) au lieu de la valeur donnée.

**Références** : F03 § 2.2 (valeur terminale, VGE, passage à la VCP en déduisant la dette financière nette et les minoritaires quand l'énoncé le dit) [V guide p. 64] ; F10 § 2 (Gordon et Shapiro : g inférieur au taux et plausible à long terme) [S] ; programme 3.1.c et 3.1.d [V guide p. 64].

---

### 2.4 Modèle à trois facteurs et limites du MEDAF (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Coût des capitaux propres = 4,0 % + 0,90 × 5,0 % + 0,80 × 2,50 % + 0,40 × 2,00 % = 4,00 + 4,50 + 2,00 + 0,80 = **11,30 %** | 0,5 |
| 2.4-02 | Comparaison : + 2,55 points sur le MEDAF sans prime (8,75 %) ; − 0,45 point sur le MEDAF avec la prime (11,75 %) ; les facteurs taille et valeur expliquent 2,80 points, l'essentiel de la prime posée par le cabinet ; l'illiquidité n'y est pas | 0,5 |
| 2.4-03 | Limites du MEDAF pour un réseau de taille moyenne : facteur unique, bêta emprunté à des sociétés cotées et instable, investisseurs supposés diversifiés et titres liquides ; les petites sociétés obtiennent en moyenne plus que ce que leur bêta prévoit ; limites du modèle à trois facteurs lui-même | 0,5 |

**Calcul et comparaison (1 pt).**

| Modèle | Coût des capitaux propres |
|---|---:|
| MEDAF sans prime (question 2.2) | 8,75 % |
| Modèle à trois facteurs : 4,00 + 4,50 (marché) + 2,00 (taille) + 0,80 (valeur) | **11,30 %** |
| MEDAF avec la prime de taille et d'illiquidité (question 2.2) | 11,75 % |

Le modèle à trois facteurs (Fama et French, 1993) ajoute au facteur de marché deux primes : la taille (les petites capitalisations rapportent en moyenne plus que les grandes) et la valeur (les titres dont la valeur comptable est élevée par rapport à la valeur de marché rapportent plus que les titres de croissance). VIGORANE, petite et assez sensible au facteur taille (0,80), y reçoit 2,80 points de plus que le seul risque de marché. Le modèle confirme donc l'essentiel de la prime posée par le cabinet : la taille, ignorée par le MEDAF, est un risque rémunéré. Il ne couvre pas tout : construit sur des titres cotés, il ne mesure pas l'illiquidité d'une société non cotée, qui expliquerait une partie des 0,45 point restants. Les deux approches donnent une fourchette de 11,30 % à 11,75 % pour le coût des capitaux propres.

**Limites du MEDAF (0,5 pt).**
- Un seul facteur, le marché : le bêta n'explique pas toutes les rentabilités observées, notamment celles des petites sociétés, plus fortes que ce que prévoit leur bêta (Fama et French, 1993).
- VIGORANE n'a pas de bêta propre : il est emprunté à trois réseaux cotés, plus grands, implantés ailleurs, et dépend de leur endettement et de la formule de réendettement ; un bêta calculé sur le passé est instable.
- Le MEDAF suppose des investisseurs diversifiés qui peuvent acheter et vendre sans frais ; or les associés de VIGORANE sont concentrés et ne peuvent pas sortir facilement.
- La prime de marché et le taux sans risque sont eux-mêmes des estimations.

Le modèle à trois facteurs a aussi ses limites : sensibilités estimées sur des comparables, primes des facteurs variables selon les périodes et les marchés, pas de prime d'illiquidité.

**Réponses tolérées** : comparaison au seul MEDAF avec la prime ; mention des modèles à quatre ou cinq facteurs comme prolongements, sans calcul.

**Erreurs fréquentes**
- Reprendre le bêta de 0,95 de la question 2.2 au lieu de la sensibilité au marché donnée (0,90), ou ajouter la prime de taille et d'illiquidité au modèle à trois facteurs (double compte de la taille).
- `JUR-T14` — citer le modèle sans en dire les facteurs ni le relier au cas.
- Proposer d'estimer les sensibilités : elles sont fournies (exclusion de 5.2.c).

**Références** : F02 § 7 (modèle à trois facteurs, principe et calcul sur données fournies) [V guide p. 74-75 ; programme l. 580-582] ; F10 § 1 (Fama et French, 1993) [S].

---

### 2.5 Augmentation de capital réservée, contrôle du fondateur et introduction en bourse (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | 15 540 000 / 105 = **148 000** actions nouvelles ; valeur avant l'opération qu'implique le prix 105 × 600 000 = **63,00 M€**, décote 1 − 105 / 119,85 = **12,39 %** ; valeur après l'opération (71,91 + 15,54) / 748 000 = **116,91 €**, perte de **2,94 €** par action actuelle (1,76 M€ au total, gagnés par CALVENOR) | 0,5 |
| 2.5-02 | Sans souscription de SANTÉRIA, après la cession : 748 000 actions ; VASSERONDE Participations **43,32 %**, SANTÉRIA 20,86 %, directeurs et cadres 10,70 %, CALVENOR **25,13 %** ; dilution **19,79 %** | 0,5 |
| 2.5-03 | SANTÉRIA souscrit (0,26 × 748 000 − 156 000) / 0,74 = **52 000** actions (5,46 M€) ; 800 000 actions ; VASSERONDE **40,50 %**, SANTÉRIA 26,00 %, directeurs 10,00 %, CALVENOR 23,50 % ; dilution **25,00 %** | 0,5 |
| 2.5-04 | Seuil de la moitié : au plus 2 × 324 000 − 600 000 = **48 000** actions nouvelles (5,04 M€), loin des 148 000 proposées ; seuil du tiers : capital de moins de 3 × 324 000 = 972 000 actions, soit **372 000** actions nouvelles (371 999 pour garder strictement plus du tiers) : la holding garde plus d'un tiers des voix dans les deux cas (minorité de blocage des décisions importantes) | 0,5 |
| 2.5-05 | Analyse du contrôle (majorité perdue pour les décisions ordinaires, veto conservé, rôle de CALVENOR et de SANTÉRIA, des directeurs) et aménagements : levée plus faible en actions ordinaires et complément en dette ou en obligations convertibles, actions sans droit de vote ou à vote limité, tranches liées aux ouvertures, prix plus proche de la valeur | 0,5 |
| 2.5-06 | Introduction sur Euronext Growth : avantages (prix fixé par le marché, liquidité pour tous les associés, notoriété, actionnaires dispersés qui laissent le contrôle au fondateur, financements futurs) | 0,5 |
| 2.5-07 | Limites et comparaison : décote de 10 à 20 %, frais de 7 % et 0,30 M€ par an, obligations d'information, faible liquidité d'une petite valeur, marché défavorable ; le fonds apporte vite les fonds, un accompagnement et une sortie organisée, mais exige 18 % et pèse sur la gouvernance ; recommandation argumentée | 0,5 |

**Le prix et la dilution en valeur (0,5 pt).** CALVENOR souscrit 15 540 000 / 105 = **148 000** actions nouvelles. Le prix de 105 € valorise VIGORANE à 105 × 600 000 = **63,00 M€** avant l'opération, contre 71,91 M€ selon les flux : une **décote de 12,39 %**. Après l'opération, les capitaux propres valent 71,91 + 15,54 = 87,45 M€ pour 748 000 actions, soit **116,91 €** par action : chaque action actuelle perd 119,85 − 116,91 = **2,94 €**, soit 1,76 M€ pour les 600 000 actions, que gagne CALVENOR (148 000 × (116,91 − 105) = 1,76 M€). Une augmentation de capital émise sous la valeur transfère de la valeur des anciens associés vers le nouveau ; elle ne serait neutre qu'au prix de 119,85 €. Les dix directeurs qui cèdent à 105 € des actions qui en valent 119,85 subissent la même décote, en échange de la liquidité qu'ils recherchent.

**La répartition du capital et des voix (1 pt).**

| Associé | Avant | Sans souscription de SANTÉRIA (après la cession) | Avec souscription de SANTÉRIA (après la cession) |
|---|---:|---:|---:|
| VASSERONDE Participations | 324 000 (54,00 %) | 324 000 (**43,32 %**) | 324 000 (**40,50 %**) |
| SANTÉRIA | 156 000 (26,00 %) | 156 000 (20,86 %) | 208 000 (26,00 %) |
| Directeurs et cadres | 120 000 (20,00 %) | 80 000 (10,70 %) | 80 000 (10,00 %) |
| CALVENOR Capital | — | 188 000 (25,13 %) | 188 000 (23,50 %) |
| **Total** | **600 000** | **748 000** | **800 000** |
| Dilution (actions nouvelles / actions après) | | 148 000 / 748 000 = **19,79 %** | 200 000 / 800 000 = **25,00 %** |

- La cession des directeurs ne crée pas d'actions : elle transfère 40 000 actions (4,20 M€, payés aux directeurs et non à VIGORANE) et porte la part de CALVENOR de 19,79 % à 25,13 %. L'investissement total du fonds atteint 19,74 M€.
- Pour garder 26 %, SANTÉRIA doit souscrire x actions telles que (156 000 + x) / (748 000 + x) = 26 %, soit x = (194 480 − 156 000) / 0,74 = **52 000** actions, ou 5,46 M€ (26 / 74 des actions de CALVENOR).
- Pertes de points sans souscription : VASSERONDE Participations 10,68 points, SANTÉRIA 5,14 points, directeurs et cadres 9,30 points (dont 5,35 points par la cession).

**Les seuils de contrôle (0,5 pt).**
- VASSERONDE Participations garde la moitié des voix tant que 324 000 ≥ 50 % × (600 000 + n), soit **n ≤ 48 000** actions nouvelles (5,04 M€ à 105 €). À 48 000 actions exactement, elle n'a que la moitié des voix : elle empêche toute décision contre elle, mais ne peut plus en imposer seule ; la majorité absolue suppose 47 999 actions nouvelles au plus.
- Pour information (non exigé) : pour garder la moitié des voix face aux 148 000 actions de CALVENOR, la holding devrait souscrire y actions telles que 324 000 + y = 50 % × (748 000 + y), soit 100 000 actions (10,50 M€), cinq fois sa trésorerie disponible (2,00 M€) : elle devrait s'endetter, ce que le fondateur refuse.
- Elle garde plus d'un tiers des voix tant que le capital compte moins de 3 × 324 000 = 972 000 actions, soit au plus 371 999 actions nouvelles (à 372 000, elle aurait exactement le tiers des voix) : avec 43,32 % ou 40,50 %, elle peut bloquer seule les décisions importantes (deux tiers des voix).

**Analyse et aménagements (0,5 pt).** Avec l'opération proposée, M. VASSERONDE perd la majorité des décisions ordinaires : l'approbation des comptes ou la nomination du président dépendront d'une alliance. CALVENOR et SANTÉRIA réunissent 45,99 % (49,50 % si SANTÉRIA souscrit), et les directeurs et cadres (10,70 % ou 10,00 %) deviennent arbitres. Le fondateur conserve une minorité de blocage sur les décisions importantes, ce qui protège la société d'une modification du capital contre son gré mais peut aussi conduire à des blocages. La relation d'agence change de nature : un fonds organisé, présent au comité stratégique et qui veut sortir en 2032, surveille la direction de près (Jensen et Meckling, 1976), ce qui peut améliorer la gestion mais oriente les décisions vers la valeur de sortie. Aménagements possibles, à combiner :
- limiter l'augmentation de capital en actions ordinaires à 48 000 actions au plus, et faire acheter davantage d'actions existantes par le fonds (directeurs, éventuellement SANTÉRIA) : le fondateur garde la majorité, mais VIGORANE ne reçoit alors que 5,04 M€ ;
- compléter le financement par de la dette bancaire (la dette financière nette de 18,00 M€ représente 1,37 fois l'EBITDA après loyers prévu pour 2027, 13,13 M€) ou par des obligations convertibles en actions, qui ne donnent des voix qu'à la conversion ;
- émettre au profit du fonds des actions sans droit de vote ou à vote limité, en contrepartie d'un avantage financier ; leurs conditions seraient des faits de la négociation ;
- verser les fonds par tranches au rythme des ouvertures : les tranches suivantes, émises à une valeur plus élevée si le plan réussit, diluent moins ;
- négocier un prix plus proche de 119,85 € : à montant égal, moins d'actions sont créées.

**Comparaison avec une introduction sur Euronext Growth (1 pt).** Une introduction en bourse ouvre le capital au marché par l'émission d'actions nouvelles et, le cas échéant, la cession d'actions existantes (programme 4.2.e).
- **Avantages** : le prix est fixé par la confrontation des ordres et non par un seul acheteur ; tous les associés gagnent une liquidité durable (directeurs, SANTÉRIA, à terme le fondateur) ; les nouveaux actionnaires, dispersés, ne forment pas un bloc : avec 20 à 25 % de flottant, le fondateur garde plus facilement le contrôle qu'avec un fonds qui détient 25 % ; la cotation donne une notoriété auprès des adhérents, des bailleurs et des banques, et permet de lever ensuite des fonds plus facilement.
- **Inconvénients** : la décote d'introduction (10 à 20 %) rejoint celle du fonds (12,39 %), car l'asymétrie d'information entre la société et le marché est forte (Akerlof, 1970) ; les frais (7 % du montant, soit environ 1,05 M€) et les coûts annuels (0,30 M€) sont lourds pour 15 M€ ; les obligations d'information et la surveillance du cours pèsent sur la direction ; une petite valeur peu échangée reste peu liquide ; le calendrier dépend d'un marché défavorable aux petites introductions, alors que le plan commence en 2027.
- **Le fonds** apporte les fonds vite et sans incertitude de marché, ainsi que son expérience des réseaux en croissance et son carnet d'adresses ; en contrepartie, il exige au moins 18 % par an, pèse sur la gouvernance et imposera une sortie en 2032, qui pourrait d'ailleurs prendre la forme d'une introduction en bourse.

Conclusion attendue : pour financer rapidement le plan de 2027, l'entrée du fonds est plus sûre ; elle doit être aménagée pour préserver le contrôle du fondateur, l'introduction en bourse restant une voie de sortie et de liquidité à moyen terme, quand la taille du groupe et l'état du marché le permettront. Toute conclusion argumentée est acceptée.

**Réponses tolérées** : répartition calculée avant la cession des directeurs (43,32 % ; 20,86 % ; 16,04 % ; 19,79 %) si la cession est ensuite traitée ; valeur après l'opération calculée avec la souscription de SANTÉRIA ((71,91 + 21,00) / 800 000 = 116,14 €) si l'hypothèse est écrite ; 47 999 actions nouvelles si le candidat retient la majorité stricte ; le candidat qui discute le montant de la levée au regard des flux du plan et des échéances des emprunts.

**Erreurs fréquentes**
- Calculer les actions nouvelles avec la valeur de 119,85 € au lieu du prix proposé, ou compter les actions cédées par les directeurs comme des actions nouvelles.
- Rapporter la souscription de SANTÉRIA à 600 000 actions (26 % de 148 000) au lieu de garder 26 % du capital final.
- `JUR-I03` — calculer la répartition sans en tirer les conséquences de gouvernance ; développer les conditions juridiques de l'entrée du fonds ou un accord entre les associés : hors sujet.

**Références** : F05 § 4 (augmentation de capital, dilution du contrôle et de la valeur) et § 6 (introduction en bourse : émission ou cession, fixation du prix, décote, coûts) [V guide p. 68-71 ; S] ; F06 § 5 (lecture « marchés » d'une introduction) [V guide p. 71 ; S] ; F10 § 1 et § 3 (Akerlof, 1970 ; Jensen et Meckling, 1976) [S].

---

### 2.6 Rentabilité espérée du fonds (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Rentabilités annuelles : (169,10 / 105)^(1/5) − 1 = **10,00 %** ; (261,27 / 105)^(1/5) − 1 = **20,00 %** ; (389,86 / 105)^(1/5) − 1 = **30,00 %** ; espérance 0,30 × 10 + 0,50 × 20 + 0,20 × 30 = **19,00 %** ; variance 0,30 × 9² + 0,50 × 1² + 0,20 × 11² = 49 (%²), écart-type **7,00 %** | 0,5 |
| 2.6-02 | Commentaire : 19 % dépasse de peu l'exigence de 18 %, avec trois chances sur dix de n'obtenir que 10 % ; exigence très supérieure au coût des capitaux propres de 11,75 % (illiquidité de sa propre participation, position minoritaire, pertes à compenser sur d'autres investissements, rémunération de ses investisseurs et de sa gestion) ; d'où le prix de 105 € inférieur à 119,85 € | 0,5 |

**Calcul (0,5 pt).**

| Scénario | Probabilité | Valeur de sortie | Multiple | Rentabilité annuelle |
|---|---:|---:|---:|---:|
| Défavorable | 0,30 | 169,10 € | 1,61 | 10,00 % |
| Central | 0,50 | 261,27 € | 2,49 | 20,00 % |
| Favorable | 0,20 | 389,86 € | 3,71 | 30,00 % |
| **Espérance** | | | | **19,00 %** |
| **Écart-type** | | | | **7,00 %** |

Variance = 0,30 × (10 − 19)² + 0,50 × (20 − 19)² + 0,20 × (30 − 19)² = 24,3 + 0,5 + 24,2 = 49 (en %²) ; écart-type = 7,00 %. Aucun dividende n'est versé avant la sortie : la rentabilité ne vient que de la plus-value.

**Commentaire (0,5 pt).** La rentabilité espérée (19,00 %) dépasse à peine l'objectif de 18 % du fonds, et le scénario défavorable, probable à 30 %, ne rapporte que 10 %. Le fonds exige beaucoup plus que le coût des capitaux propres de VIGORANE (11,75 %, prime comprise) : il détient une participation minoritaire qu'il ne pourra vendre qu'en 2032, il doit compenser les échecs d'autres investissements de son portefeuille et rémunérer ses propres investisseurs et sa gestion. Sa rentabilité exigée n'est pas celle d'un marché à l'équilibre, mais un seuil de rentabilité propre au capital-investissement. Pour l'atteindre, il ne peut agir que sur le prix d'entrée : payer 105 € au lieu de 119,85 € lui assure une partie de sa rentabilité dès l'entrée (la décote de 12,39 %), au détriment des associés actuels (question 2.5). Au prix de 119,85 €, sa rentabilité espérée tomberait sous 18 % ; le fondateur peut donc négocier dans un intervalle compris entre 105 € et la valeur par les flux, en arguant de la qualité de son plan. À l'inverse, le scénario central suppose une valeur de sortie de 261,27 €, plus du double de la valeur actuelle : l'exigence du fonds repose aussi sur un plan ambitieux.

**Réponses tolérées** : rentabilité calculée à partir de la valeur de sortie espérée ((259,34 / 105)^(1/5) − 1 = 19,82 %) si l'écart avec la convention de l'énoncé est signalé ; écart-type exprimé en points.

**Erreurs fréquentes**
- Diviser le multiple par cinq (rentabilité simple au lieu de la rentabilité annuelle composée).
- Calculer une variance sur n − 1 ou sans les probabilités.

**Références** : F10 § 2 (rentabilité espérée et risque) [S] ; programme 5.2.b « rentabilité espérée à partir de scénarios probabilisés » [V guide p. 75] ; F03 § 7 (logique de la rentabilité exigée par un fonds) [S].

---

### 2.7 Les placements de SANTÉRIA (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.7-01 | Participation 156 000 × 105 € = 16,38 M€ ; poids **9,00 %** sans souscription, (16,38 + 5,46) / 182,00 = **12,00 %** avec ; rentabilité espérée **5,36 %** et **5,61 %** | 0,5 |
| 2.7-02 | Écart-type : 0,91² × 5² + 0,09² × 28² + 2 × 0,91 × 0,09 × 0,25 × 5 × 28 = 32,79 (%²), soit **5,73 %** ; avec souscription 38,04 (%²), soit **6,17 %** | 0,5 |
| 2.7-03 | Bêta 0,32 et 0,35 ; Sharpe **0,2368** et **0,2607** ; Treynor **4,21 %** et **4,65 %** (portefeuille diversifié seul : 0,1200 et 2,40 % ; participation seule : 0,3214 et 8,57 %) | 0,5 |
| 2.7-04 | Le ratio de Sharpe convient à SANTÉRIA, qui n'a pas d'autres actifs : son risque est le risque total ; le ratio de Treynor suppose un portefeuille inclus dans un ensemble déjà diversifié ; les deux s'améliorent avec la souscription | 0,5 |
| 2.7-05 | Corrélation égale à 1 : 7,07 % et 7,76 % ; réduction due à la diversification **1,34 point** et **1,59 point** (environ un cinquième du risque) | 0,5 |
| 2.7-06 | Diversification au sens de Markowitz (1952) : le risque d'un portefeuille dépend des corrélations ; avec ρ = 0,25, ajouter un actif très risqué n'accroît le risque que modérément et améliore le couple rentabilité-risque ; limites des paramètres (actif non coté, estimations du comité) | 0,5 |
| 2.7-07 | Risque spécifique de la participation (plan, fondateur, concurrence) éliminé en partie par la diversification ; risque systématique (bêta) non diversifiable, qui fait passer le bêta de 0,32 à 0,35 ; conclusion argumentée sur la souscription (rentabilité estimée optimiste, illiquidité, concentration, rôle de partenaire) | 0,5 |

**Calculs (2 pts).** Poids de la participation : 16,38 / 182,00 = 9,00 % sans souscription ; 21,84 / 182,00 = 12,00 % avec souscription (5,46 M€ prélevés sur le portefeuille diversifié).

| | Sans souscription | Avec souscription |
|---|---:|---:|
| Poids : portefeuille diversifié / VIGORANE | 91 % / 9 % | 88 % / 12 % |
| Rentabilité espérée | 0,91 × 4,60 + 0,09 × 13,00 = **5,36 %** | 0,88 × 4,60 + 0,12 × 13,00 = **5,61 %** |
| Variance (%²) | 20,70 + 6,35 + 5,73 = 32,79 | 19,36 + 11,29 + 7,39 = 38,04 |
| Écart-type | **5,73 %** | **6,17 %** |
| Bêta | 0,91 × 0,25 + 0,09 × 1,05 = **0,32** (0,322) | 0,88 × 0,25 + 0,12 × 1,05 = **0,35** (0,346) |
| Ratio de Sharpe | 1,356 / 5,7259 = **0,2368** | 1,608 / 6,1678 = **0,2607** |
| Ratio de Treynor | 1,356 / 0,322 = **4,21 %** | 1,608 / 0,346 = **4,65 %** |
| Écart-type avec une corrélation égale à 1 | 0,91 × 5 + 0,09 × 28 = 7,07 % | 0,88 × 5 + 0,12 × 28 = 7,76 % |
| Réduction due à la diversification | **1,34 point** (19,0 %) | **1,59 point** (20,5 %) |

Pour mémoire : portefeuille diversifié seul, Sharpe 0,1200 et Treynor 2,40 % ; participation seule, Sharpe 0,3214 et Treynor 8,57 %.

**Quel ratio pour SANTÉRIA (0,5 pt).** Le ratio de Sharpe rapporte la prime de rentabilité au risque total ; le ratio de Treynor la rapporte au seul risque systématique (bêta). Le second ne convient qu'à un portefeuille qui n'est qu'une partie d'un ensemble déjà diversifié, dont le risque spécifique disparaît dans l'ensemble. Ici, ces placements constituent tout le patrimoine financier de SANTÉRIA : c'est le risque total qui compte, et le **ratio de Sharpe** est le bon critère. Les deux ratios s'améliorent néanmoins avec la souscription : 0,2368 → 0,2607 et 4,21 % → 4,65 %.

**Corrélation et diversification (1 pt).** Si la participation et le portefeuille évoluaient exactement ensemble (corrélation égale à 1), l'écart-type serait la moyenne pondérée des écarts-types : 7,07 % et 7,76 %. Avec une corrélation de 0,25, il n'est que de 5,73 % et 6,17 % : la diversification retire 1,34 et 1,59 point, environ un cinquième du risque. C'est l'enseignement de Markowitz (1952) : le risque d'un portefeuille dépend des corrélations entre ses actifs, pas seulement de leurs risques propres. Les résultats des clubs de remise en forme dépendent peu des taux et des marchés obligataires qui font le portefeuille de SANTÉRIA : la participation, très risquée seule (28 %), n'ajoute que 0,44 point de risque au portefeuille quand son poids passe de 9 % à 12 %, pour 0,25 point de rentabilité espérée en plus. Ces paramètres sont toutefois fragiles : la participation n'a pas de prix de marché, son écart-type et sa corrélation sont des estimations du comité, et une valeur qui n'est observée qu'à l'occasion d'opérations paraît moins volatile qu'elle ne l'est.

**Risque spécifique et risque systématique ; conclusion (0,5 pt).** Le risque de la participation dans VIGORANE est surtout spécifique : exécution du plan d'ouvertures, concurrence des réseaux à bas prix, dépendance au fondateur. Cette part se dilue dans un portefeuille diversifié. La part systématique, mesurée par le bêta (1,05), tient à la sensibilité des abonnements à la conjoncture et ne s'élimine pas : le bêta des placements passe de 0,32 à 0,35. Sur les paramètres du comité, souscrire améliore le couple rentabilité-risque et garde à SANTÉRIA 26 % du capital, un poids comparable à celui de CALVENOR, utile à son partenariat de prévention avec le groupe ; elle souscrit en outre à un prix inférieur à la valeur par les flux (105 € contre 119,85 €). Trois réserves tempèrent la conclusion : la rentabilité espérée de 13 % est optimiste par rapport à celle qu'exigerait le MEDAF pour un bêta de 1,05 (9,25 %), même si, avec 9,25 %, le ratio de Sharpe progresserait encore (0,1779 → 0,1877, non exigé) ; la participation est illiquide, alors qu'une mutuelle doit pouvoir payer les prestations de ses adhérents ; 12 % des placements seraient concentrés sur une seule société non cotée. Une souscription, totale ou partielle, se défend si le comité accepte cette illiquidité. Toute conclusion argumentée est acceptée.

**Réponses tolérées** : variance exprimée en décimales (0,003279 et 0,003804) ; ratios de Sharpe de 0,2374 et 0,2609, calculés sur la rentabilité et l'écart-type arrondis ; Treynor calculé avec les bêtas arrondis (1,36 / 0,32 = 4,25 % et 1,61 / 0,35 = 4,60 %) si l'arrondi est signalé ; réduction du risque exprimée en pourcentage de la moyenne pondérée seulement.

**Erreurs fréquentes**
- Omettre le terme de covariance ou le multiplier par 1 au lieu de 2 ; utiliser la corrélation comme une covariance.
- Calculer le poids de la participation sur 182,00 + 5,46 M€ alors que la souscription est financée par une cession.
- Confondre les dénominateurs (écart-type pour Sharpe, bêta pour Treynor) ou classer avec Treynor un portefeuille qui est tout le patrimoine de l'investisseur.

**Références** : F10 § 2 (Markowitz, 1952 ; Sharpe, 1964 et ratio de Sharpe ; Treynor, 1965) [S ; V programme 5.3] ; programme 5.3.a à 5.3.c (corrélation fournie, deux titres) [V guide p. 76-77].
