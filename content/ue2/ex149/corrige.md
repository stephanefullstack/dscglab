# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 149 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F06 marchés financiers, finance comportementale et innovations, F07 risques de taux et de change et trésorerie, F09 éthique, conformité (dont la réglementation bancaire) et cybersécurité, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels avant et après impôt du crédit bancaire et du prêt de dette privée ; valeur du prêt à taux fixe après une hausse des taux ; compensation multilatérale : flux, positions nettes, virements et frais de virement ; forward-forward et ses deux scénarios ; options de vente sur contrats à terme Euribor dans trois scénarios ; position en pesos, achat à terme et option d'achat de pesos ; portefeuille de deux titres et ratios de Sharpe ; barème, liste noire, hors-programme ; interpolations, structure financière, frais de change de la compensation, financement de la campagne, valeur intrinsèque et valeur temps, comparaisons de change, rentabilités par scénarios et effet de la corrélation vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un coût de A erroné repris dans le coût de la combinaison, une position nette erronée reprise dans les frais après compensation, un cours à terme erroné repris dans la comparaison avec l'option, ou une rentabilité espérée erronée reprise dans le portefeuille).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Crédit bancaire ou prêt de dette privée : coûts, structure financière, outil, théories du financement, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 2.2 Financement intermédié ou de marché ; position de la banque et réglementation bancaire | `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle ; `2.2.b` Mettre en œuvre la déontologie, la conformité et l'organisation déontologique (réglementation bancaire : principes du comité de Bâle) | 1,5 |
| 2.3 Compensation multilatérale ; financement de la campagne | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement | 2 |
| 2.4 Exposition au risque de taux, forward-forward, options sur contrats à terme Euribor | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3 |
| 2.5 Peso chilien : position, cours à terme, techniques internes, achat à terme et option | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 2,5 |
| 2.6 Placement de la réserve de la holding familiale : titres, portefeuille, corrélation, efficience | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.1.c` Maîtriser les grands enseignements de l'efficience informationnelle des marchés (Fama, 1970) | 4,5 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 2.1-01 à 2.1-03 ; 7.2.b = 0,5 avec 2.1-04 ; 7.2.c = 0,5 avec 2.1-05 ; 7.2.d = 1 avec 2.1-06 et 2.1-07) ; 5.1 = 1,5 point (5.1.a = 1 avec 2.2-01 et 2.2-02 ; 5.1.c = 0,5 avec 2.6-09) ; 2.2 = 0,5 point (2.2.b avec 2.2-03) ; 6.1 = 2 points (6.1.a = 1,5 avec 2.3-01 à 2.3-03 ; 6.1.b = 0,5 avec 2.3-04) ; 6.2 = 3 points (6.2.a = 0,5 avec 2.4-01 ; 6.2.b = 1 avec 2.4-02 et 2.4-03 ; 6.2.c = 1,5 avec 2.4-04 à 2.4-06) ; 6.3 = 2,5 points (6.3.a = 0,5 avec 2.5-01 ; 6.3.b = 0,5 avec 2.5-02 ; 6.3.c = 0,5 avec 2.5-03 ; 6.3.d = 1 avec 2.5-04 et 2.5-05) ; 5.2 = 2 points (5.2.b = 1,5 avec 2.6-01 à 2.6-03 ; 5.2.a = 0,5 avec 2.6-04) ; 5.3 = 2 points (5.3.c = 1 avec 2.6-05 et 2.6-06 ; 5.3.b = 1 avec 2.6-07 et 2.6-08). Part du calcul : environ 10,5 points. Part de l'analyse : environ 6,5 points. Les six questions se traitent indépendamment les unes des autres ; la question 2.6, la plus longue, arrive en fin de dossier et ne doit pas être sacrifiée faute de temps (`JUR-T15`).

Frontière du programme. Les conditions du crédit bancaire, du prêt de dette privée, du crédit de campagne, de la mobilisation des créances, des titres négociables à court terme, de la compensation et des contrats sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendus (exclusions de 6.1 et 7.2). La réglementation bancaire est traitée dans ses principes (exigences de fonds propres et de liquidité, notation, division des risques) : aucun ratio prudentiel n'est calculé ni nommé (exclusion de 2.2.b). Les primes des options sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). Le coefficient de corrélation est fourni et le portefeuille ne compte que deux titres ; aucune frontière n'est tracée (exclusions de 5.3). L'efficience est discutée sans test (exclusion de 5.1.c). Le dossier finance le programme de 24,00 M€ au niveau d'ESCOLVÈNE, actionnariat inchangé : ni la valeur du groupe ni l'acquisition de GERMALDE ne sont attendues.

---

### 2.1 Crédit bancaire ou prêt de dette privée (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | A : taux 2,60 % + 1,40 point = 4,00 % ; flux 0 avant impôt 12,00 − 0,06 = **11,94**, après impôt 11,94 + 25 % × 0,06 = **11,955** ; décaissements après impôt (amortissement + intérêts × 0,75) **2,36 ; 2,30 ; 2,24 ; 2,18 ; 2,12 ; 2,06** ; valeur actuelle à 3,00 % **12,0000** (le taux après impôt des intérêts est exactement 3,00 %), VAN **− 0,0450** ; à 3,50 % (11,8082 fournie) VAN **+ 0,1468** ; coût après impôt **3,12 %** (4,16 % avant impôt, fourni) | 0,5 |
| 2.1-02 | B : frais 2 % × 20,00 = 0,40 ; flux 0 avant impôt **19,60**, après impôt **19,70** ; intérêts après impôt 1,30 × 0,75 = **0,975** ; année 7 : **20,975** ; valeur actuelle à 5,00 % **19,8553**, VAN **− 0,1553** ; à 5,50 % (19,2896 fournie) VAN **+ 0,4104** ; coût après impôt **5,14 %** (6,87 % avant impôt, fourni) | 0,5 |
| 2.1-03 | Écart de **2,02 points** après impôt (2,71 points avant impôt) ; explication : prime de risque d'un prêteur sans sûreté, durée de 7 ans et remboursement en une fois (risque concentré à l'échéance), taux fixe (aucun risque de hausse pour le groupe), rémunération de l'épargne immobilisée des souscripteurs du fonds, rapidité et souplesse de la décision ; limites de la comparaison (A calculé avec un Euribor constant, profils et durées différents, montants différents) ; coût approché de la combinaison (12,00 × 3,12 % + 8,00 × 5,14 %) / 20,00 = **3,93 %** | 0,5 |
| 2.1-04 | DFN avant l'opération **36,00** (37,50 % des capitaux propres, 1,64 fois l'EBITDA) ; après : DFN **60,00** dans les trois solutions (**62,50 %** des capitaux propres, **2,73** fois l'EBITDA) ; dettes financières **60,00 / 68,00 / 68,00**, trésorerie **0,00 / 8,00 / 8,00** ; marge sous l'engagement bancaire de 3,00 : **6,00** (EBITDA critique **20,00**, soit une baisse de **9,09 %**) ; sous l'engagement de SOLBRÈDE (3,50) : **17,00** ; service de la dette nouvelle en année 1 : **2,48 / 1,30 / 3,00** ; commentaire : même endettement net, mais la solution 1 vide la trésorerie (minimum de 8,00 M€ non respecté) ; la solution 2 préserve la trésorerie mais crée une échéance de 20,00 M€ en 2034 ; la solution 3 répartit les échéances ; l'engagement bancaire de 3,00 est la vraie contrainte | 0,5 |
| 2.1-05 | Prêt d'un fonds de dette privée : financement non bancaire apporté par un fonds qui place l'épargne d'investisseurs institutionnels ; intérêt : complète une banque contrainte, montant élevé, sans sûreté, taux fixe, remboursement in fine qui laisse la trésorerie à l'entreprise pendant le programme, décision rapide, relation confidentielle ; limites : coût élevé (5,14 % après impôt), risque de refinancement en 2034, engagements de ratio et d'information trimestrielle, limitation des dividendes à 40 % du résultat (contrainte pour la holding familiale endettée), indemnité de remboursement anticipé, dépendance à un prêteur unique dont l'horizon est fixé | 0,5 |
| 2.1-06 | Financement hiérarchique (Myers et Majluf, 1984) : trésorerie puis dette, aucune émission d'actions, ordre renforcé par l'actionnariat (famille qui refuse la dilution, CAPELVIA qui n'apporte rien) ; théorie du compromis (Myers, 1977) : économie d'impôt sur les intérêts (A : 0,12 M€ ; B 20,00 : 0,325 M€ ; combinaison 0,25 M€ la première année) contre coûts de difficultés financières, élevés pour un semencier (stocks lourds et périssables, ventes concentrées de janvier à mai, sécheresse, recherche longue) : à 2,73 fois l'EBITDA, près de l'engagement de 3,00, la marge est mince | 0,5 |
| 2.1-07 | Recommandation argumentée : par exemple la **solution 3** (coût approché de 3,93 %, trésorerie de 8,00 M€ préservée, échéance in fine limitée à 8,00 M€, relation bancaire maintenue, diversification des prêteurs), en surveillant l'engagement de 3,00 et en couvrant le taux variable de A (question 2.4) ; coûts d'agence de la dette (Jensen et Meckling, 1976) : engagements et limite de dividendes de SOLBRÈDE ; double position de la banque, actionnaire par CAPELVIA et prêteur ; la solution 2 est défendable pour la souplesse et la rapidité si son surcoût, le refinancement de 2034 et la limite des dividendes sont discutés | 0,5 |

**Coût actuariel de A (item 2.1-01, M€).** Le taux est de 2,60 % + 1,40 point = 4,00 %. Le coût est le taux qui égalise le montant reçu, net des frais et de l'économie d'impôt sur ces frais, et la valeur actuelle des décaissements après impôt (annexe 2.8).

| Année | Capital dû en début d'année | Intérêts (4,00 %) | Amortissement | Décaissement avant impôt | Décaissement après impôt |
|---|---:|---:|---:|---:|---:|
| 0 (1er octobre 2027) | | | | flux reçu **11,94** | flux reçu 11,94 + 0,015 = **11,955** |
| 1 | 12,00 | 0,48 | 2,00 | 2,48 | **2,36** |
| 2 | 10,00 | 0,40 | 2,00 | 2,40 | **2,30** |
| 3 | 8,00 | 0,32 | 2,00 | 2,32 | **2,24** |
| 4 | 6,00 | 0,24 | 2,00 | 2,24 | **2,18** |
| 5 | 4,00 | 0,16 | 2,00 | 2,16 | **2,12** |
| 6 | 2,00 | 0,08 | 2,00 | 2,08 | **2,06** |

Décaissement après impôt = amortissement + intérêts × (1 − 25 %). Les intérêts après impôt représentent 4,00 % × 0,75 = 3,00 % du capital dû : actualisés à 3,00 %, les décaissements valent exactement le capital, **12,0000** (le calcul direct donne 2,2913 + 2,1680 + 2,0499 + 1,9369 + 1,8287 + 1,7252 = 12,0000). VAN = 11,955 − 12,0000 = **− 0,0450**. À 3,50 % : valeur actuelle fournie 11,8082, VAN = **+ 0,1468**. Coût après impôt = 3,00 % + 0,50 % × 0,0450 / (0,0450 + 0,1468) = **3,12 %**. Les frais de dossier ne pèsent que 0,12 point par an.

**Coût actuariel de B (item 2.1-02, M€).** Frais de 2 % × 20,00 = 0,40 ; flux 0 avant impôt 20,00 − 0,40 = **19,60**, après impôt 19,60 + 25 % × 0,40 = **19,70**. Intérêts annuels 6,50 % × 20,00 = 1,30, soit **0,975** après impôt ; l'année 7, remboursement de 20,00 en plus : **20,975**. À 5,00 % : 0,975 × [1 − 1,05^−7] / 0,05 + 20,00 × 1,05^−7 = 0,975 × 5,7864 + 14,2136 = 5,6417 + 14,2136 = **19,8553**, VAN = 19,70 − 19,8553 = **− 0,1553**. À 5,50 % : valeur actuelle fournie 19,2896, VAN = **+ 0,4104**. Coût après impôt = 5,00 % + 0,50 % × 0,1553 / (0,1553 + 0,4104) = **5,14 %**. Sans frais, il serait de 6,50 % × 0,75 = 4,875 % : les frais de 2 %, payés en une fois, ajoutent environ 0,26 point par an. Le coût ne dépend pas du montant : les frais sont proportionnels.

| Coût | A – Crédit bancaire | B – Prêt de SOLBRÈDE Dette Privée | Écart |
|---|---:|---:|---:|
| Avant impôt (fourni) | 4,16 % | 6,87 % | 2,71 points |
| Après impôt | **3,12 %** | **5,14 %** | **2,02 points** |

**Écart et combinaison (item 2.1-03).** Le prêt du fonds coûte environ deux points de plus après impôt. Cet écart rémunère un risque plus élevé pour le prêteur : aucune sûreté (la banque prend une hypothèque et un nantissement), une durée de sept ans au lieu de six et un remboursement en une fois, qui concentre le risque à l'échéance, alors que le crédit bancaire s'amortit dès la première année ; le fonds rémunère aussi l'épargne que ses souscripteurs immobilisent sept ans. Pour ESCOLVÈNE, l'écart achète un taux fixe (le coût de A est calculé avec un Euribor constant de 2,60 %, alors qu'il est révisé chaque trimestre), une décision en trois semaines et une trésorerie préservée jusqu'en 2034. La comparaison a des limites : durées et profils différents, montants différents (12,00 M€ seulement pour A). Coût approché de la combinaison de la solution 3 : (12,00 × 3,12 % + 8,00 × 5,14 %) / 20,00 = **3,93 %** après impôt (approximation, les deux dettes n'ayant ni la même durée ni le même profil).

**Structure financière pro forma (item 2.1-04, M€).** Avant l'opération : DFN = 48,00 − 12,00 = **36,00**, soit 37,50 % des capitaux propres et 1,64 fois l'EBITDA.

| Pro forma au 31/12/2026 | 1 – A seul | 2 – B seul | 3 – A + B |
|---|---:|---:|---:|
| Dettes financières : 48,00 + dette nouvelle | **60,00** | **68,00** | **68,00** |
| Trésorerie : 12,00 − trésorerie employée | **0,00** | **8,00** | **8,00** |
| Dette financière nette | **60,00** | **60,00** | **60,00** |
| DFN / capitaux propres (96,00) | **62,50 %** | **62,50 %** | **62,50 %** |
| DFN / EBITDA (22,00) | **2,73** | **2,73** | **2,73** |
| Marge sous l'engagement bancaire de 3,00 : 3,00 × 22,00 − 60,00 | **6,00** | **6,00** | **6,00** |
| Marge sous l'engagement de SOLBRÈDE de 3,50 : 3,50 × 22,00 − 60,00 | — | **17,00** | **17,00** |
| EBITDA critique de l'engagement bancaire : 60,00 / 3,00 | **20,00** | **20,00** | **20,00** |
| Service de la dette nouvelle en année 1 | 2,00 + 0,48 = **2,48** | 6,50 % × 20,00 = **1,30** | 2,48 + 6,50 % × 8,00 = **3,00** |

La dette nette augmente du montant du programme (24,00 M€) quelle que soit la solution : seule sa composition change. Elle passe de 1,64 à 2,73 fois l'EBITDA et de 37,50 % à 62,50 % des capitaux propres : l'endettement reste supportable, mais l'engagement des crédits bancaires existants (3,00) devient proche. Une baisse de l'EBITDA de 22,00 à 20,00 M€, soit **9,09 %**, suffirait à le franchir : une sécheresse comme celle de 2026 pourrait y conduire. La solution 1 vide la trésorerie, au-dessous du minimum de 8,00 M€ voulu par M. TRANCHELAIS, alors que le besoin de campagne arrive en septembre : elle n'est pas viable. La solution 2 garde 8,00 M€ de trésorerie et le service de la dette le plus faible (1,30 M€), mais crée une échéance de 20,00 M€ en 2034. La solution 3 garde la même trésorerie, partage les échéances (amortissement de A, 8,00 M€ seulement en 2034), au prix d'un service plus lourd la première année (3,00 M€). Déterminants de la structure : rentabilité et stabilité de l'EBITDA, saisonnalité et stocks, impossibilité d'apporter des fonds propres, exigences des prêteurs.

**Le prêt d'un fonds de dette privée (item 2.1-05).** Le fonds prête directement à l'entreprise l'épargne que lui confient des assureurs et des caisses de retraite : c'est une source non bancaire qui s'est développée depuis que la réglementation bancaire rend le crédit plus coûteux en fonds propres (F09 § 2.2). Pour ESCOLVÈNE, il complète une banque qui ne veut pas dépasser 12 M€, sans sûreté, à taux fixe et avec un remboursement in fine qui laisse la trésorerie au groupe pendant le programme et la campagne ; la décision est rapide et la relation reste confidentielle (aucune information publique). Ses limites : un coût élevé (5,14 % après impôt contre 3,12 %), un risque de refinancement de 8,00 ou 20,00 M€ en 2034, des engagements contraignants (ratio de 3,50, information trimestrielle), une indemnité de 2 % en cas de remboursement anticipé avant 2030 et une limite des dividendes à 40 % du résultat net, qui gêne la holding familiale dont l'emprunt est remboursé par les dividendes, comme le craint Mme ESCOLVÈNE.

**Théories du financement (item 2.1-06).** Selon le financement hiérarchique de Myers et Majluf (1984), l'asymétrie d'information conduit à préférer l'autofinancement, puis la dette, et en dernier l'émission d'actions. ESCOLVÈNE suit cet ordre : 4,00 M€ de trésorerie puis 20,00 M€ de dette. L'ordre est ici imposé par l'actionnariat : la famille refuse la dilution, CAPELVIA n'apportera pas de fonds propres, et une ouverture du capital à un tiers serait coûteuse pour une société non cotée. La théorie du compromis (Myers, 1977) compare l'économie d'impôt sur les intérêts (25 % des intérêts de la première année : 0,12 M€ pour A, 0,325 M€ pour B de 20,00 M€, 0,25 M€ pour la combinaison) et les coûts de difficultés financières. Ces coûts seraient élevés pour un semencier : stocks lourds et périssables, ventes concentrées de janvier à mai, exposition aux sécheresses, recherche longue dont les fruits sont lointains. À 2,73 fois l'EBITDA et à 6,00 M€ de l'engagement bancaire, le groupe approche de l'endettement au-delà duquel le risque de défaut coûte plus que l'économie d'impôt.

**Recommandation (item 2.1-07).** Recommandation possible : **la solution 3**, crédit bancaire de 12,00 M€ et prêt de SOLBRÈDE de 8,00 M€ (montant minimal), complétés par 4,00 M€ de trésorerie. Elle coûte environ 3,93 % après impôt contre 5,14 % pour B seul, préserve la trésorerie de 8,00 M€ nécessaire à la campagne, limite l'échéance in fine à 8,00 M€ et garde la banque, qui finance aussi la campagne, comme premier partenaire, tout en diversifiant les prêteurs. Le groupe doit surveiller l'engagement de 3,00 et peut couvrir le taux variable de A (question 2.4). Les engagements des prêteurs (ratio, information, limite des dividendes) répondent aux coûts d'agence entre actionnaires et créanciers (Jensen et Meckling, 1976) : ils empêchent les actionnaires de prélever la trésorerie aux dépens des prêteurs. La double position de la banque, actionnaire par CAPELVIA et prêteur, peut créer un conflit d'intérêts (elle connaît mieux le groupe, mais limite son exposition globale). La solution 2 est défendable si la direction privilégie la souplesse de la trésorerie et la rapidité, à condition d'accepter le surcoût, le refinancement de 20,00 M€ en 2034 et la limite des dividendes.

**Réponses tolérées** : coûts de 3,1 % et 5,1 % ; coûts obtenus à la calculatrice financière sans interpolation ; coût de la combinaison pondéré autrement s'il est expliqué ; marge sous l'engagement exprimée en EBITDA (baisse possible de 2,00 M€) ; recommandation de la solution 2 si la trésorerie, la rapidité et le risque de taux de A sont discutés.

**Erreurs fréquentes**
- Oublier les frais ou l'économie d'impôt sur les frais dans le coût actuariel, ou retrancher l'amortissement après impôt (`JUR-T04`).
- Croire que la dette nette diffère entre les solutions : seules la dette brute et la trésorerie changent.
- Retenir la solution 1 sans voir qu'elle vide la trésorerie avant la campagne (`JUR-T03`).
- Citer les théories sans les appliquer à l'actionnariat d'ESCOLVÈNE (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel, tableau d'emprunt) [S] ; F07 § 4.2 (financements : coût, souplesse, garanties, engagements, maturité) [S] ; F09 § 2.2 (réglementation bancaire et désintermédiation) [S] ; F10, lignes « Myers et Majluf (1984) », « Myers (1977) » et « Jensen et Meckling (1976) » [V programme] ; programme 7.2.a à 7.2.d, guide p. 81-82 [V].

---

### 2.2 Financement intermédié ou de marché ; la position de la banque (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | A : financement **intermédié** (la banque collecte des dépôts, analyse le risque, prête, prend des sûretés, relation de long terme, information privée) ; B : prêt d'un fonds qui place l'épargne d'investisseurs institutionnels : désintermédiation **bancaire**, mais sans marché ni titre négociable (contrat de gré à gré, information privée) ; le financement de marché proprement dit serait l'émission d'obligations ou de titres négociables auprès d'investisseurs nombreux | 0,5 |
| 2.2-02 | ESCOLVÈNE ne va pas sur les marchés : taille (programme de 24,00 M€, chiffre d'affaires de 138 M€), absence de notation et de titres cotés, coût de l'information publique et de la notation, montants minimaux (titres négociables : programme de 50 M€ conseillé), confidentialité d'une société familiale ; asymétrie d'information forte : la banque, qui connaît le groupe depuis trente ans, et un fonds qui obtient une information trimestrielle privée sont mieux placés ; choix des sources selon la taille, la maturité et la notation | 0,5 |
| 2.2-03 | Position de la banque : exigences de fonds propres proportionnées au risque (principes du comité de Bâle, finalisation de Bâle III) : la notation interne dégradée après la sécheresse rend chaque euro prêté plus coûteux en fonds propres ; exigences de liquidité : les crédits longs doivent être financés par des ressources stables, d'où la limitation des durées ; division des risques : plafond de 42 M€ des crédits à moyen et long terme par groupe, déjà 30 M€ prêtés, participation de CAPELVIA qui s'ajoute à l'exposition ; la banque garde le crédit de campagne, court et garanti par les stocks, suivi hors de ce plafond ; conséquences : crédit rationné et garanti, coût plus élevé, recours à d'autres prêteurs, importance de la notation et du rapport DFN / EBITDA, intérêt de renforcer les fonds propres et la transparence | 0,5 |

**Financement intermédié ou de marché (items 2.2-01 et 2.2-02).** Le crédit A est un **financement intermédié** : la banque collecte des dépôts et les prête, elle produit une information privée sur l'emprunteur grâce à une relation de trente ans, elle supporte le risque de crédit et se protège par des sûretés et un engagement de ratio (F06 § 1). Le prêt B est une **désintermédiation bancaire** : le fonds prête l'épargne d'assureurs et de caisses de retraite sans passer par le bilan d'une banque ; ce n'est pas pour autant un financement de marché, car le prêt n'est pas un titre négociable, n'est accordé qu'à un seul prêteur et repose sur une information privée (comptes et prévisions transmis chaque trimestre). Le financement de marché supposerait l'émission d'obligations ou de titres négociables à court terme auprès d'investisseurs nombreux.

ESCOLVÈNE n'y recourt pas : entreprise de taille intermédiaire non cotée et non notée, elle n'a ni la taille (24,00 M€ à financer, quand un programme de titres négociables devrait atteindre au moins 50 M€ selon la banque), ni la notation, ni l'information publique que demandent les investisseurs de marché ; produire cette information et une notation coûterait cher (0,09 M€ la première année pour les seuls titres de court terme) et lèverait la confidentialité d'une société familiale. L'asymétrie d'information entre le groupe et des investisseurs anonymes est forte ; la banque et le fonds, qui obtiennent une information privée et des engagements, la réduisent mieux. Le choix des sources dépend de la taille, de la maturité et de la notation de l'entreprise (guide p. 72) : pour ESCOLVÈNE, l'intermédiation, complétée par un fonds de dette privée, est la voie naturelle.

**La position de la banque (item 2.2-03).** La réglementation bancaire issue des principes du comité de Bâle (finalisation de Bâle III, appliquée dans l'Union européenne depuis le 1er janvier 2025) impose aux banques des **fonds propres proportionnés aux risques** de leurs crédits et des **exigences de liquidité** (F09 § 2). Mme VAURIOL en tire trois limites : la notation interne du groupe a reculé d'un cran après la sécheresse de 2026, ce qui augmente les fonds propres que la banque doit mobiliser pour chaque euro prêté et donc le coût du crédit ; les crédits longs doivent être adossés à des ressources stables, ce qui pousse la banque à limiter les durées ; enfin, la banque plafonne ses crédits à moyen et long terme à un même groupe (42 M€, déjà 30 M€ prêtés, d'où 12 M€ au plus ; le crédit de campagne, court, remboursé chaque printemps et garanti par les stocks, est suivi à part, ce qui permet à la banque de continuer à financer la campagne) et doit tenir compte de la participation de sa filiale CAPELVIA, qui accroît son exposition au même risque. Conséquences pour ESCOLVÈNE : un crédit rationné, assorti de sûretés et d'un engagement de ratio, le recours à un prêteur complémentaire plus cher, et l'intérêt de soigner sa notation (rapport DFN / EBITDA, résultats après la sécheresse) et son information financière pour garder l'accès au crédit.

**Réponses tolérées** : classement de B comme « financement direct hors marché » ou « financement alternatif », si la nature du prêteur et l'absence de titre négociable sont expliquées ; mention de la cotation de la Banque de France ou d'une notation d'agence comme instruments de mesure du risque ; présentation des trois piliers de Bâle, si elle est reliée au cas.

**Erreurs fréquentes**
- Calculer ou nommer un ratio prudentiel au lieu d'expliquer le mécanisme (exclusion de 2.2.b).
- Présenter le prêt d'un fonds comme un financement de marché coté.
- Exposer la réglementation bancaire sans l'appliquer à la position de Mme VAURIOL (`JUR-T13`, `JUR-M01`).

**Références** : F06 § 1 (financement direct et indirect, choix selon la taille et la notation) [S, V guide p. 72] ; F09 § 2.1 et § 2.2 (Bâle III, principes, conséquences pour l'entreprise) [S, V guide p. 61] ; programme 5.1.a et 2.2.b [V].

---

### 2.3 Compensation multilatérale ; financement de la campagne (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Sans compensation : **2 220 k€** de flux et **10** virements par mois ; positions nettes : ESCOLVÈNE SAS **+ 80**, ESCOLVÈNE Ibérica **− 800**, ESCOLVÈNE Chile **+ 720** (somme nulle) ; règlements : ESCOLVÈNE Ibérica verse **80** à ESCOLVÈNE SAS et **720** à ESCOLVÈNE Chile ; **800 k€** de flux et **2** virements (réduction de 1 420 k€, soit **63,96 %**) | 0,5 |
| 2.3-02 | Frais mensuels sans compensation : 10 × 25 = **250 €** + 0,25 % × 1 080 000 = **2 700 €**, total **2 950 €** ; avec : 2 × 25 = **50 €** + 0,25 % × 720 000 = **1 800 €**, total **1 850 €** ; économie de **1 100 €** par mois, **13 200 €** par an, **8 400 €** nets du module | 0,5 |
| 2.3-03 | Conditions : accord des trois sociétés, date et procédure communes, déclaration fiable et à temps des factures (retards d'ESCOLVÈNE Chile), logiciel, convention entre les sociétés, justificatifs demandés par la banque chilienne ; limites : flux internes seulement, gain modeste, position de change nette du groupe en pesos inchangée, dépendance à la qualité des données ; autres avantages : moins de conversions, visibilité du trésorier, première étape d'une centralisation | 0,5 |
| 2.3-04 | Choix : **crédit de campagne** (adossé aux stocks et remboursé par les ventes de printemps ; 3,60 % au taux du jour, **182 000 €** d'intérêts sur 182 jours), éventuellement à taux garanti par le forward-forward (question 2.4) ; mobilisation des créances insuffisante à l'automne (au plus 2,70 puis 4,05 M€ d'avances) et plus chère ; titres négociables à court terme inaccessibles (programme de 50 M€, notation) et non rentables : coût fixe de **90 000 €** la première année, supérieur par exemple à l'économie d'intérêts possible (32 861 €) | 0,5 |

**Compensation multilatérale (items 2.3-01 et 2.3-02, k€ par mois).**

| Société | Reçoit | Verse | Position nette |
|---|---:|---:|---:|
| ESCOLVÈNE SAS | 900 + 180 = 1 080 | 240 + 760 = 1 000 | **+ 80** |
| ESCOLVÈNE Ibérica | 240 | 900 + 140 = 1 040 | **− 800** |
| ESCOLVÈNE Chile | 760 + 140 = 900 | 180 | **+ 720** |
| Total | 2 220 | 2 220 | 0 |

Sans compensation, les cinq flux font 900 + 240 + 760 + 180 + 140 = **2 220 k€** par mois, en **10** virements (deux par flux). Avec la compensation, ESCOLVÈNE Ibérica, seule débitrice nette, verse 80 k€ à ESCOLVÈNE SAS et 720 k€ à ESCOLVÈNE Chile : **2** virements et **800 k€** de flux, soit 1 420 k€ de moins (**63,96 %**). Les montants convertis entre l'euro et le peso passent de 760 + 180 + 140 = 1 080 k€ à 720 k€.

| Frais d'un mois (€) | Sans compensation | Avec compensation |
|---|---:|---:|
| Virements : nombre × 25 € | 10 × 25 = **250** | 2 × 25 = **50** |
| Change : 0,25 % des montants convertis | 0,25 % × 1 080 000 = **2 700** | 0,25 % × 720 000 = **1 800** |
| Total | **2 950** | **1 850** |

Économie mensuelle **1 100 €**, annuelle 12 × 1 100 = **13 200 €**, nette du module de compensation 13 200 − 4 800 = **8 400 €**. L'essentiel vient des frais de change : la compensation évite de convertir deux fois des montants qui se neutralisent.

**Conditions et limites (item 2.3-03).** La compensation exige l'accord des trois sociétés et une convention entre elles, une date et une procédure communes, une déclaration fiable et à temps des factures (or celles d'ESCOLVÈNE Chile arrivent souvent avec retard), un outil de calcul et la production des justificatifs que demande la banque chilienne ; les conditions de la convention sont des faits d'énoncé. Ses avantages dépassent l'économie chiffrée : moins de conversions et de virements, une meilleure visibilité du trésorier sur les flux du groupe, une discipline des échéances. Ses limites : elle ne porte que sur les flux internes, son gain est modeste au regard des montants, elle réduit le volume converti mais ne supprime pas l'exposition au peso d'ESCOLVÈNE Chile ni la position du groupe avec les tiers (question 2.5), et elle dépend de la qualité des données. Elle prépare une centralisation plus large de la trésorerie du groupe.

**Financement de la campagne (item 2.3-04).** Le besoin de 10 000 000 € du 1er septembre au 1er mars est un besoin saisonnier, lié aux stocks de semences et remboursé par les ventes de printemps : le **crédit de campagne** est le financement adapté. Au taux du jour (2,70 % + 0,90 point = 3,60 %), il coûterait 10 000 000 × 3,60 % × 182 / 360 = **182 000 €**. Son taux n'est pas connu avant le 1er septembre, mais il peut être garanti par le forward-forward (question 2.4). La mobilisation des créances clients ne convient pas : les créances sont faibles à l'automne (au plus 90 % × 3,00 = 2,70 M€ puis 90 % × 4,50 = 4,05 M€ d'avances), puisque les ventes se font de janvier à mai, et le coût est plus élevé (Euribor + 1,20 point plus la commission). Les titres négociables à court terme ne sont pas accessibles à un groupe non noté dont le besoin est loin des 50 M€ d'un programme ; ils ne seraient de toute façon pas rentables : l'économie d'intérêts, 10 000 000 × (3,60 % − 2,95 %) × 182 / 360 = 32 861 € (calcul non exigé), ne couvre pas le coût fixe de la première année, 0,05 + 0,04 = **0,09 M€**.

**Réponses tolérées** : règlements organisés par ESCOLVÈNE SAS comme centre (Ibérica verse 800 à SAS, qui verse 720 à Chile : deux virements, 1 520 k€ transférés mais seulement 720 k€ convertis, mêmes frais) si l'organisation est expliquée ; économie calculée sans le coût du module, si elle est signalée ; crédit de campagne à taux variable sans forward-forward, s'il est justifié.

**Erreurs fréquentes**
- Additionner les montants nets positifs et négatifs au lieu de solder les positions, ou oublier qu'elles sont de somme nulle.
- Oublier les frais de change, principal gain de la compensation.
- Proposer des titres négociables à court terme sans voir les conditions d'accès (`JUR-T03`).

**Références** : F07 § 3.2 (netting multilatéral, exemple vérifié) et § 4.1-4.2 (centralisation, supports de financement à court terme) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 2.4 Risque de taux : exposition, forward-forward, options sur contrats à terme Euribor (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Exposition : crédit A à taux variable et besoin de campagne futur (craignent une **hausse** ; + 1 point = 0,12 M€ d'intérêts en plus par an sur A) ; prêt B à taux fixe (aucun risque sur les flux, mais coût d'opportunité si les taux baissent ; valeur de la dette) ; trésorerie placée (craint une baisse ; valorisé, non exigé) ; holding : fonds obligataire à taux fixe (craint une **hausse**) ; valeur du prêt B à 7,50 % : **94,70** pour 100, soit **18,94 M€** pour 20,00 M€ (− 1,06 M€) ; part du fonds LARSÈDE : − 5,0 × 1 % = **− 5,00 %**, soit **− 0,12 M€** sur 2,40 M€ ; relation inverse valeur-taux | 0,5 |
| 2.4-02 | Forward-forward : taux d'emprunt 2,85 % + 0,50 = **3,35 %** ; taux de placement 2,60 % − 0,10 = **2,50 %** ; taux garanti (1,025497 / 1,006389 − 1) × 360 / 182 = **3,76 %** ; montant emprunté le 1er juin **9 936 517 €** ; remboursement le 1er mars 2028 **10 189 870 €** ; intérêts de la période garantie **189 870 €** | 0,5 |
| 2.4-03 | Euribor 6 mois 2,30 % : crédit à 3,20 %, intérêts **161 778 €**, **perte** du forward-forward **28 092 €** ; dans le second scénario (3,40 %), les intérêts du crédit (taux de 4,30 %) atteignent **217 389 €**, **gain** **27 519 €** ; commentaire : instrument ferme, taux certain mais renonciation à la baisse ; taux garanti au-dessus du taux du jour (3,60 %) mais au-dessous du taux qu'anticipe la courbe (Euribor 6 mois implicite 2,96 %, crédit à 3,86 %) ; emprunt dès le 1er juin, risque de contrepartie sur le placement | 0,5 |
| 2.4-04 | 12 contrats ; valeur du point 25 € ; prime totale 12 × 0,14 × 100 × 25 = **4 200 €** ; option dans la monnaie (prix d'exercice 97,25 > cours 97,20) : valeur intrinsèque 0,05 point = **1 500 €**, valeur temps 0,09 point = **2 700 €** | 0,5 |
| 2.4-05 | Euribor 2,20 % (cours 97,80) : option abandonnée, résultat **− 4 200**, intérêts 108 000, coût net **112 200 €**, taux **3,74 %** ; 2,80 % (97,20) : exercée, gain 1 500, résultat **− 2 700**, intérêts 126 000, coût **128 700 €**, **4,29 %** ; 3,60 % (96,40) : exercée, gain **25 500**, résultat **+ 21 300**, intérêts 150 000, coût **128 700 €**, **4,29 %** | 0,5 |
| 2.4-06 | Taux effectif maximal : 2,75 % + 1,40 % + 0,14 % = **4,29 %** ; la baisse des taux est conservée, prime en contrepartie ; marché organisé : contrats standardisés (montant, échéance), chambre de compensation qui supprime le risque de contrepartie, dépôt de garantie et appels de marge quotidiens sur les contrats à terme (la prime des options est payée à l'achat), liquidité ; mais risque de base (date, montant, Euribor du contrat et du crédit) ; gré à gré (FRA, cap, swap) : sur mesure, sans appel de marge, mais risque de contrepartie et moindre liquidité ; recommandation argumentée | 0,5 |

**Exposition au risque de taux (item 2.4-01).** Un emprunteur à taux variable ou qui empruntera plus tard craint la hausse des taux ; un prêteur ou un détenteur de titres à taux fixe craint aussi la hausse, qui fait baisser la valeur de ses titres ; un placeur à taux variable craint la baisse (F07 § 2.1).
- Le **crédit A** (Euribor + 1,40 point, révisé chaque trimestre) et le **besoin de campagne**, dont le taux sera fixé le 1er septembre, exposent le groupe à une **hausse** : un point de plus coûterait 0,12 M€ d'intérêts par an sur les 12,00 M€ de A.
- Le **prêt B** à taux fixe ne fait courir aucun risque sur les intérêts payés, mais le groupe perdrait l'occasion d'une baisse des taux (remboursement anticipé pénalisé jusqu'en 2030). Sa valeur varie en sens inverse des taux : si le taux du marché pour ce risque passait à 7,50 % juste après la mise en place, sa valeur pour 100 € de nominal serait 6,50 × [1 − 1,075^−7] / 0,075 + 100 × 1,075^−7 = 6,50 × 5,2966 + 60,27 = **94,70**, soit 0,947 × 20,00 = **18,94 M€** pour 20,00 M€ : la dette du groupe « vaut » 1,06 M€ de moins, gain latent qui ne se réalise que si la dette peut être rachetée.
- La trésorerie placée à taux variable, si elle l'est, craint une baisse (élément valorisé mais non exigé, l'énoncé ne précisant pas ses conditions).
- La **holding familiale**, si elle achète des parts du fonds LARSÈDE (2,40 M€ dans la proposition de la conseillère), perdrait environ 5,0 × 1 % = **5,00 %**, soit **0,12 M€**, pour une hausse d'un point des taux : c'est le scénario « hausse » de l'annexe 2.7, où la rentabilité du fonds tombe à 0 %.

Ces calculs illustrent la relation inverse entre la valeur d'un instrument à taux fixe et les taux d'intérêt, d'autant plus forte que la durée est longue.

**Forward-forward (items 2.4-02 et 2.4-03).** ESCOLVÈNE emprunte dès le 1er juin pour 274 jours à 2,85 % + 0,50 point = **3,35 %** et place la somme 92 jours à 2,60 % − 0,10 point = **2,50 %**, de façon à disposer de 10 000 000 € le 1er septembre.
- Montant emprunté le 1er juin : 10 000 000 / (1 + 2,50 % × 92 / 360) = 10 000 000 / 1,006389 = **9 936 517 €**.
- Somme à rembourser le 1er mars 2028 : 9 936 517 × (1 + 3,35 % × 274 / 360) = 9 936 517 × 1,025497 = **10 189 870 €**, soit **189 870 €** d'intérêts pour la période du 1er septembre au 1er mars.
- Taux garanti : (1 + 3,35 % × 274 / 360) = (1 + 2,50 % × 92 / 360) × (1 + f × 182 / 360), d'où f = (1,025497 / 1,006389 − 1) × 360 / 182 = **3,76 %**.

| Euribor 6 mois le 1er septembre 2027 | 2,30 % | 3,40 % |
|---|---:|---:|
| Taux du crédit de campagne (+ 0,90 point) | 3,20 % | 4,30 % |
| Intérêts du crédit : 10 000 000 × taux × 182 / 360 | **161 778** | **217 389** |
| Intérêts au taux garanti | 189 870 | 189 870 |
| Gain (+) ou perte (−) du forward-forward | **− 28 092** | **+ 27 519** |

Le forward-forward est un instrument ferme : il fixe le coût de la campagne à 3,76 %, ce qui protège d'une hausse mais fait renoncer à une baisse. Le taux garanti dépasse le taux du crédit au taux du jour (3,60 %), car la courbe des taux monte et le groupe emprunte trois mois de plus qu'il n'en a besoin en plaçant à un taux plus bas ; il reste inférieur au taux qu'anticipe la courbe : l'Euribor 6 mois implicite dans trois mois est de (1 + 2,85 % × 274 / 360) / (1 + 2,60 % × 92 / 360), soit **2,96 %**, d'où un crédit de campagne attendu à **3,86 %**. Le montage alourdit le bilan dès le 1er juin et expose au risque de la banque sur le placement ; un FRA donnerait la même protection sans emprunter dès aujourd'hui.

**Options de vente sur contrats à terme Euribor 3 mois (items 2.4-04 à 2.4-06).** L'emprunteur qui craint une hausse des taux achète des options de vente : si les taux montent, le cours du contrat (100 − taux) baisse sous le prix d'exercice et l'option rapporte. Nombre de contrats : 12 000 000 / 1 000 000 = **12** ; valeur du point de base : 25 € ; prime totale : 12 × 0,14 × 100 × 25 = **4 200 €**. L'option de vente est **dans la monnaie** : son prix d'exercice (97,25) dépasse le cours du contrat (97,20). Valeur intrinsèque : 0,05 point, soit 12 × 5 × 25 = **1 500 €** ; valeur temps : 0,14 − 0,05 = 0,09 point, soit **2 700 €**, qui rémunère la possibilité d'une hausse des taux d'ici décembre.

| Euribor 3 mois (cours du contrat) | 2,20 % (97,80) | 2,80 % (97,20) | 3,60 % (96,40) |
|---|---:|---:|---:|
| Exercice | non | oui | oui |
| Gain d'exercice : 12 × écart × 100 × 25 | 0 | 12 × 5 × 25 = 1 500 | 12 × 85 × 25 = **25 500** |
| Résultat des options (gain − prime) | **− 4 200** | **− 2 700** | **+ 21 300** |
| Intérêts du trimestre : 12 000 000 × (Euribor + 1,40 %) × 3 / 12 | 108 000 | 126 000 | 150 000 |
| Coût net | **112 200** | **128 700** | **128 700** |
| Taux effectif : coût net / 3 000 000 | **3,74 %** | **4,29 %** | **4,29 %** |

Le taux effectif ne peut dépasser 100 − 97,25 = 2,75 % + 1,40 point + 0,14 point de prime = **4,29 %**, atteint dès que l'option est exercée ; si les taux baissent, le groupe en profite, la prime en moins (3,74 % au lieu de 3,60 %). Ces options se négocient sur un **marché organisé** : contrats standardisés (montant de 1 000 000 €, échéances trimestrielles), chambre de compensation qui se porte contrepartie et supprime le risque de défaut, dépôt de garantie et appels de marge quotidiens sur les contrats à terme (ici, la prime des options est payée à l'achat, annexe 2.5), liquidité qui permet de revendre avant l'échéance. En contrepartie, la couverture est imparfaite : **risque de base** si la date de fixation du crédit, son montant ou son taux ne coïncident pas avec ceux du contrat (négligé ici). Les instruments de **gré à gré** (FRA, cap, swap) sont taillés sur mesure et sans appel de marge, mais exposent au risque de la banque contrepartie et sont moins faciles à dénouer. Recommandation possible : acheter les options, dont la prime de 4 200 € est faible au regard du gain en cas de hausse et qui laissent profiter d'une baisse, en suivant le risque de base ; un cap de gré à gré sur toute la durée de A serait la solution durable.

**Réponses tolérées** : taux garanti de 3,7557 % ; montants à l'euro près ou au centime (9 936 516,70 ; 10 189 870,27 ; 28 092,50 ; 27 518,62) ; valeur du prêt calculée sur 20,00 M€ directement ; perte du fonds approchée par la sensibilité ou lue sur le scénario de hausse.

**Erreurs fréquentes**
- Vendre des options de vente ou acheter des options d'achat sur le contrat : l'emprunteur achète des options de vente, car le cours baisse quand le taux monte.
- Oublier la marge du crédit ou la prime dans le taux effectif (`JUR-T04`).
- Confondre la valeur intrinsèque d'une option de vente (prix d'exercice − cours) et celle d'une option d'achat.
- Calculer le taux garanti avec le nombre de jours de l'emprunt au lieu de celui de la période (182 jours).

**Références** : F07 § 2.1 (exposition, relation valeur-taux, sensibilité) [S], § 2.2 (forward-forward, formule et exemple vérifié ; contrats à terme sur l'Euribor) [S] et § 2.3-2.4 (options sur contrats, décomposition de la prime, grille de choix) [S] ; F01 (actualisation) [S] ; programme 6.2.a à 6.2.c, guide p. 78 [V].

---

### 2.5 Le peso chilien (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Position 630 000 000 − 2 730 000 000 = **− 2 100 000 000 CLP** : position **courte** et **ouverte** ; contre-valeur **− 2 000 000 €** ; risque d'une **appréciation** du peso (baisse du cours) ; appréciation de 5 % : cours **1 000,00**, contre-valeur − 2 100 000 €, effet **− 100 000 €** | 0,5 |
| 2.5-02 | Cours à terme 1 050,00 × (1 + 5,00 % × 183 / 360) / (1 + 2,60 % × 183 / 360) = **1 062,64** ; le peso cote en **déport** (l'euro en report) : 12,64 CLP de plus par euro, du fait d'un taux du peso plus élevé ; coût de l'achat à terme **1 976 210 €** (contre 2 000 000 € au comptant du jour, gain de 23 790 €) | 0,5 |
| 2.5-03 | Techniques internes : compensation des encaissements et décaissements (déjà retenue, seul le solde est couvert) ; termaillage (avancer l'achat des pesos ou les encaissements des distributeurs, coût d'opportunité et escompte) ; facturation en euros (transfert du risque au client, risque commercial) ; emprunt local d'ESCOLVÈNE Chile en pesos (couverture naturelle, coût du taux de 5 %) ; limites : partielles, coûteuses ou dépendantes des clients | 0,5 |
| 2.5-04 | Cours de 980,00 : sans couverture **2 142 857 €** ; terme **1 976 210 €** ; option exercée 2 000 000 + 24 000 = **2 024 000 €** ; cours de 1 120,00 : sans couverture **1 875 000 €** ; terme **1 976 210 €** ; option abandonnée 1 875 000 + 24 000 = **1 899 000 €** | 0,5 |
| 2.5-05 | Prime 1,20 % × 2 000 000 = **24 000 €** : valeur intrinsèque **0** (option à la monnaie), valeur temps **24 000 €** ; cours d'indifférence 2 100 000 000 / (1 976 210 − 24 000) = **1 075,70** ; recommandation : achat à terme (gratuit, avantage de déport, coût certain inférieur au comptant du jour), option si une baisse du peso au-delà de 1 075,70 est jugée probable ; d'abord les techniques internes | 0,5 |

**Position (item 2.5-01).** Au 1er décembre 2027, ESCOLVÈNE SAS doit verser 2 730 000 000 CLP et encaisser 630 000 000 CLP : position nette de **− 2 100 000 000 CLP**, **courte** (les dettes en pesos dépassent les créances) et **ouverte** (non couverte). Sa contre-valeur au comptant est de 2 100 000 000 / 1 050,00 = **2 000 000 €** à payer. Le groupe craint une **appréciation** du peso, c'est-à-dire une baisse du cours au certain : si le peso s'apprécie de 5 %, le cours passe à 1 050,00 / 1,05 = **1 000,00** et le coût à 2 100 000 €, soit une perte de **100 000 €**.

**Cours à terme (item 2.5-02).** Par la parité des taux d'intérêt : F = 1 050,00 × (1 + 5,00 % × 183 / 360) / (1 + 2,60 % × 183 / 360) = 1 050,00 × 1,025417 / 1,013217 = **1 062,64** CLP pour 1 EUR. Le cours à terme est supérieur au comptant : le peso cote en **déport** (et l'euro en report), car son taux d'intérêt est plus élevé que celui de l'euro. L'achat à terme coûte 2 100 000 000 / 1 062,64 = **1 976 210 €**, soit 23 790 € de moins qu'au comptant du jour : un acheteur à terme d'une devise à taux élevé bénéficie du différentiel de taux.

**Techniques internes (item 2.5-03).**
- **Compensation** des pesos encaissés et versés : elle ramène l'exposition de 2 730 à 2 100 millions de pesos, sans coût ; seul le solde est couvert.
- **Termaillage** : le groupe, court en pesos, a intérêt à acheter les pesos plus tôt (avancer le versement à ESCOLVÈNE Chile) ou à faire payer plus tôt les distributeurs ; mais avancer un achat de pesos immobilise la trésorerie (coût d'opportunité) et l'escompte consenti aux distributeurs a un coût.
- **Facturation en euros** des ventes aux distributeurs : le risque passe au client, mais le groupe peut perdre des ventes face à des concurrents qui facturent en pesos ; cette mesure augmenterait la position courte, puisqu'elle supprime des encaissements en pesos qui compensent les décaissements.
- **Emprunt local d'ESCOLVÈNE Chile en pesos**, remboursé par ses ventes : couverture naturelle de la filiale, mais à un taux de l'ordre de 5 %.
Ces techniques sont peu coûteuses mais partielles ; une couverture externe reste nécessaire pour le solde.

**Achat à terme ou option (items 2.5-04 et 2.5-05).** Prime de l'option d'achat de pesos : 1,20 % × 2 100 000 000 / 1 050,00 = **24 000 €**. Le prix d'exercice étant égal au cours au comptant, l'option est à la monnaie : valeur intrinsèque **nulle**, valeur temps **24 000 €**. L'option est exercée si le peso s'apprécie (cours inférieur à 1 050,00).

| Coût en euros des 2 100 000 000 CLP | Cours de 980,00 | Cours de 1 120,00 |
|---|---:|---:|
| Sans couverture : montant / cours | **2 142 857** | **1 875 000** |
| Achat à terme à 1 062,64 | **1 976 210** | **1 976 210** |
| Option : exercice ? | oui, au prix de 1 050,00 | non, au cours de 1 120,00 |
| Option : montant + prime | 2 000 000 + 24 000 = **2 024 000** | 1 875 000 + 24 000 = **1 899 000** |
| Écart option − terme | + 47 790 | − 77 210 |

Si le peso s'apprécie, l'achat à terme est la meilleure solution (1 976 210 €) ; l'option limite la perte (2 024 000 € au plus, contre 2 142 857 € sans couverture). Si le peso se déprécie, l'option, abandonnée, laisse profiter de la baisse : 1 899 000 €. Les deux couvertures se valent lorsque le cours du 1er décembre rend le coût de l'option non exercée égal à celui du terme : 2 100 000 000 / (1 976 210 − 24 000) = **1 075,70**. Au-delà de ce cours (peso déprécié d'environ 2,4 % par rapport au comptant du jour), l'option est préférable. Recommandation possible : appliquer d'abord la compensation, puis **acheter à terme** le solde, sans prime et à un coût certain inférieur au comptant du jour grâce au déport ; l'option se justifierait si la direction anticipait nettement une baisse du peso et acceptait la prime de 24 000 €.

**Réponses tolérées** : coûts au centime ; cours à terme de 1 062,6429 utilisé sans arrondi (coût de 1 976 209 €) ; « report de l'euro » ou « déport du peso » si le sens est expliqué ; recommandation de l'option si l'anticipation de baisse du peso est argumentée.

**Erreurs fréquentes**
- Inverser le sens de la cotation : au certain, une baisse du cours est une appréciation du peso (`JUR-T03`).
- Qualifier la position de longue parce que le groupe vend aussi en pesos, sans faire le solde.
- Oublier la prime, ou soustraire la prime d'un coût au lieu de l'ajouter (`JUR-T04`).

**Références** : F07 § 3.1 (position, cotation), § 3.2 (techniques internes) et § 3.3 (parité des taux, report et déport, options de change, grille de choix) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].

---

### 2.6 Le placement de la réserve de la holding familiale (4,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Rentabilités sur un an de l'action GRAMOLINE : (1,60 + 32,00 − 40,00) / 40,00 = **− 16,00 %** ; (1,60 + 44,00 − 40,00) / 40,00 = **14,00 %** ; (1,60 + 48,00 − 40,00) / 40,00 = **24,00 %** | 0,5 |
| 2.6-02 | Action : rentabilité espérée 0,25 × (− 16) + 0,50 × 14 + 0,25 × 24 = **9,00 %** ; variance 0,25 × 625 + 0,50 × 25 + 0,25 × 225 = **225** (%²) ; écart-type **15,00 %** | 0,5 |
| 2.6-03 | Fonds : rentabilité espérée 0,20 × 10 + 0,50 × 5 + 0,30 × 0 = **4,50 %** ; variance 0,20 × 30,25 + 0,50 × 0,25 + 0,30 × 20,25 = **12,25** (%²) ; écart-type **3,50 %** | 0,5 |
| 2.6-04 | Primes de risque : action 9,00 − 4,00 = **5,00 points**, fonds **0,50 point** ; la rentabilité exigée croît avec le risque ; l'action, dont le risque est élevé (perte de 16 % possible), offre une prime égale à la prime de risque du marché fournie (5,0 %) ; la prime du fonds est faible et la rentabilité du fonds peut tomber à 0 % : aucun des deux titres n'est sans risque | 0,5 |
| 2.6-05 | Portefeuille de 1,60 M€ d'actions et 2,40 M€ de parts : rentabilité espérée 0,40 × 9,00 + 0,60 × 4,50 = **6,30 %** (0,252 M€ par an) ; variance 0,16 × 225 + 0,36 × 12,25 + 2 × 0,40 × 0,60 × 0,20 × 15 × 3,5 = 45,45 (%²) ; écart-type **6,74 %** | 0,5 |
| 2.6-06 | Ratios de Sharpe : action (9,00 − 4,00) / 15,00 = **0,33** ; fonds (4,50 − 4,00) / 3,50 = **0,14** ; portefeuille (6,30 − 4,00) / 6,74 = **0,34** : le portefeuille rémunère mieux chaque point de risque que chacun des deux titres | 0,5 |
| 2.6-07 | Avec une corrélation de 1 : écart-type 0,40 × 15 + 0,60 × 3,5 = **8,10 %** (Sharpe **0,28**) ; la corrélation de 0,20 réduit l'écart-type de **1,36 point** pour la même rentabilité espérée | 0,5 |
| 2.6-08 | Markowitz (1952) : le risque d'un portefeuille dépend des corrélations ; plus elles sont faibles, plus la diversification réduit le risque (seul le risque spécifique se diversifie) ; appréciation : horizon de deux ans, réserve empruntée à rendre en 2029 et destinée à garantir les échéances de la holding, holding déjà exposée au secteur agricole par ESCOLVÈNE : préférer une part d'actions réduite ou un placement sans risque ; perte possible de la proposition (scénario défavorable) à mettre en regard | 0,5 |
| 2.6-09 | Réponse au cousin : l'analyse des cours passés (analyse graphique) est inutile si le marché est efficient au sens faible (Fama, 1970) : les cours intègrent déjà l'information des prix passés ; une figure publiée dans une lettre est connue de tous ; aucun gain anormal durable ; frais et concentration du risque ; « le risque est faible » est faux (écart-type de 15 %, perte de 16 % possible) ; ne pas placer toute la réserve sur un seul titre | 0,5 |

**Rentabilités et risque des deux titres (items 2.6-01 à 2.6-03).**

| Action GRAMOLINE | Recul | Central | Croissance |
|---|---:|---:|---:|
| Probabilité | 0,25 | 0,50 | 0,25 |
| Rentabilité : (1,60 + cours dans un an − 40,00) / 40,00 | **− 16,00 %** | **14,00 %** | **24,00 %** |
| Écart à la moyenne (9,00 %) au carré | 625 | 25 | 225 |

Rentabilité espérée = 0,25 × (− 16) + 0,50 × 14 + 0,25 × 24 = **9,00 %** ; variance = 0,25 × 625 + 0,50 × 25 + 0,25 × 225 = 225 (%²) ; écart-type = **15,00 %**.

| Fonds LARSÈDE Obligations Euro | Baisse des taux | Stabilité | Hausse des taux |
|---|---:|---:|---:|
| Probabilité | 0,20 | 0,50 | 0,30 |
| Rentabilité | 10,00 % | 5,00 % | 0,00 % |
| Écart à la moyenne (4,50 %) au carré | 30,25 | 0,25 | 20,25 |

Rentabilité espérée = 0,20 × 10 + 0,50 × 5 + 0,30 × 0 = **4,50 %** ; variance = 0,20 × 30,25 + 0,50 × 0,25 + 0,30 × 20,25 = 12,25 (%²) ; écart-type = **3,50 %**.

**Primes de risque (item 2.6-04).** La prime de risque est l'excès de rentabilité espérée sur le taux sans risque : **5,00 points** pour l'action, **0,50 point** pour le fonds. Les investisseurs exigent une rentabilité d'autant plus élevée que l'incertitude est forte : l'action, dont la rentabilité peut aller de − 16 % à + 24 %, offre une prime égale à la prime du marché (5,0 %), le fonds, beaucoup moins risqué, une prime faible. Aucun des deux placements n'est sans risque : le fonds lui-même ne rapporte rien si les taux montent d'un point (question 2.4). Pour une réserve de deux ans, un placement sans risque à 4,0 % serait une référence sérieuse.

**Portefeuille proposé (items 2.6-05 et 2.6-06).** Montants : 40 % × 4,00 = **1,60 M€** d'actions et **2,40 M€** de parts du fonds.
- Rentabilité espérée : 0,40 × 9,00 % + 0,60 × 4,50 % = **6,30 %**, soit 0,252 M€ par an.
- Variance : 0,40² × 15² + 0,60² × 3,5² + 2 × 0,40 × 0,60 × 0,20 × 15 × 3,5 = 36,00 + 4,41 + 5,04 = 45,45 (%²) ; écart-type **6,74 %**.
- Ratios de Sharpe : action (9,00 − 4,00) / 15,00 = **0,33** ; fonds (4,50 − 4,00) / 3,50 = **0,14** ; portefeuille (6,30 − 4,00) / 6,74 = **0,34**.

Le portefeuille offre une meilleure rémunération du risque total que chacun des deux titres pris seul : c'est l'effet de la diversification.

**Effet de la corrélation (items 2.6-07 et 2.6-08).** Si les deux titres étaient parfaitement corrélés (coefficient de 1), l'écart-type du portefeuille serait la moyenne pondérée des écarts-types : 0,40 × 15 + 0,60 × 3,5 = **8,10 %**, et son ratio de Sharpe (6,30 − 4,00) / 8,10 = **0,28**. Avec une corrélation de 0,20, l'écart-type n'est que de 6,74 % : **1,36 point** de risque en moins pour la même rentabilité espérée. Selon Markowitz (1952), le risque d'un portefeuille dépend des corrélations entre les titres, et pas seulement de leurs risques propres : plus la corrélation est faible, plus la diversification réduit le risque ; seule la part spécifique du risque se diversifie, le risque de marché demeure.

La proposition doit cependant être jugée au regard de la situation de la holding : la réserve est empruntée à des membres de la famille, doit être rendue en avril 2029 et sert à garantir les échéances de l'emprunt de la holding si le dividende baissait. L'horizon est court (deux ans) et l'objectif est de préserver le capital : une année de recul de GRAMOLINE (− 16 %) et de hausse des taux (0 %) ferait perdre 0,40 × 16 % = 6,40 %, soit environ 0,26 M€ la première année. De plus, la holding est déjà très exposée au secteur agricole par sa participation dans ESCOLVÈNE : une action agroalimentaire ajoute un risque proche (sécheresse, prix des légumes), qui diversifie mal. Une part d'actions plus faible, ou un placement sans risque à 4,0 % pour la part nécessaire aux échéances, serait plus prudente.

**Réponse à M. Grégoire ESCOLVÈNE (item 2.6-09).** Selon Fama (1970), un marché est efficient si les cours reflètent à tout instant l'information disponible. Dans sa forme **faible**, l'information contenue dans les cours passés est déjà intégrée aux cours : l'analyse des graphiques ne permet pas de prévoir durablement les cours et d'obtenir une rentabilité anormale. Une figure publiée par une lettre financière est en outre connue de tous ses abonnés et des autres investisseurs : si elle annonçait vraiment une hausse, celle-ci serait déjà dans le cours. Pour une action cotée sur un marché réglementé et suivie par des analystes, l'efficience au moins faible est généralement admise. L'affirmation « le risque est faible » est fausse : l'écart-type de l'action est de 15 % et une perte de 16 % est possible ; placer toute la réserve sur un seul titre supprimerait aussi le bénéfice de la diversification et exposerait la holding au moment même où elle pourrait avoir besoin de la réserve. Conseil : refuser la proposition du cousin et choisir le placement selon l'horizon et le risque acceptable.

**Réponses tolérées** : variances exprimées en décimales (0,0225 ; 0,001225 ; 0,004545) ; ratio de Sharpe du portefeuille de 0,34 ou 0,341 ; appréciation favorable à la proposition de la conseillère si l'horizon, l'origine de la réserve et l'exposition au secteur sont discutés ; mention de la finance comportementale (excès de confiance, biais de représentativité du cousin) en complément de l'efficience.

**Erreurs fréquentes**
- Oublier le dividende dans la rentabilité de l'action, ou diviser par le cours dans un an au lieu du cours actuel (`JUR-T04`).
- Calculer la variance avec des poids égaux au lieu des probabilités, ou sur n − 1.
- Faire la moyenne pondérée des écarts-types au lieu d'appliquer la formule avec la corrélation.
- Présenter l'efficience sans répondre au cousin ni l'appliquer à l'action GRAMOLINE (`JUR-T13`, `JUR-M01`).

**Références** : F10, lignes « Markowitz (1952) », « Sharpe (1964) » (ratio de Sharpe) et « Fama (1970) » [V programme] ; F06 § 3 (formes de l'efficience, implications) [S, V guide p. 73] ; F07 § 2.1 (sensibilité) [S] ; programme 5.2.a, 5.2.b, 5.3.b, 5.3.c et 5.1.c, guide p. 73-77 [V].
