# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 152 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F06 marchés financiers, finance comportementale et innovations, F07 risques de taux et de change et trésorerie, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels avant et après impôt de l'obligation numérique et du crédit syndiqué ; prix, duration, sensibilité et variations de prix de l'obligation ; intérêts sans et avec centralisation, soldes nets et gain ; position en reals, vente à terme et option de vente de reals ; moyennes, écarts-types, bêtas, décomposition du risque, portefeuille de deux titres, ratios de Sharpe et de Treynor ; barème, liste noire, hors-programme ; interpolations, structure financière, placements, contrats à terme sur emprunt d'État, comparaisons de change et primes de risque vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un coût de A erroné repris dans le coût de la combinaison, une sensibilité erronée reprise dans le nombre de contrats, un cours à terme erroné repris dans la comparaison avec l'option, ou un bêta erroné repris dans le ratio de Treynor).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Obligation numérique ou crédit syndiqué : coûts, structure financière, outil, théories du financement, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 2.2 Financement direct ou intermédié ; registre partagé ; plateforme et nouveaux acteurs | `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle ; `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 2 |
| 2.3 Centralisation des soldes saisonniers ; placement de l'excédent du printemps | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement | 2,5 |
| 2.4 Exposition, duration et sensibilité ; contrats à terme sur emprunt d'État | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 2,5 |
| 2.5 Real brésilien : position, cours à terme, techniques internes, vente à terme et option | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 2,5 |
| 2.6 Actifs dédiés : titres, risque systématique et spécifique, portefeuille | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché ; `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 4 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 2.1-01 à 2.1-03 ; 7.2.b = 0,5 avec 2.1-04 ; 7.2.c = 1 avec 2.1-05 et 2.1-06 ; 7.2.d = 0,5 avec 2.1-07) ; 5.1 = 0,5 point (5.1.a avec 2.2-01) ; 5.4 = 1,5 point (5.4.a = 1 avec 2.2-02 et 2.2-03 ; 5.4.b = 0,5 avec 2.2-04) ; 6.1 = 2,5 points (6.1.a = 1,5 avec 2.3-01 à 2.3-03 ; 6.1.b = 1 avec 2.3-04 et 2.3-05) ; 6.2 = 2,5 points (6.2.a = 1 avec 2.4-01 et 2.4-02 ; 6.2.c = 1,5 avec 2.4-03 à 2.4-05) ; 6.3 = 2,5 points (6.3.a = 0,5 avec 2.5-01 ; 6.3.b = 0,5 avec 2.5-02 ; 6.3.c = 0,5 avec 2.5-03 ; 6.3.d = 1 avec 2.5-04 et 2.5-05) ; 5.2 = 1,5 point (5.2.b = 1 avec 2.6-01 et 2.6-02 ; 5.2.a = 0,5 avec 2.6-03) ; 5.3 = 2,5 points (5.3.a = 1 avec 2.6-04 et 2.6-05 ; 5.3.c = 1,5 avec 2.6-06 à 2.6-08). Part du calcul : environ 10,5 points. Part de l'analyse : environ 6,5 points. Les six questions se traitent indépendamment les unes des autres ; la question 2.6, la plus longue, arrive en fin de dossier et ne doit pas être sacrifiée faute de temps (`JUR-T15`).

Frontière du programme. Les conditions de l'obligation numérique, du registre partagé, de la plateforme, du crédit syndiqué, de la convention de trésorerie, des placements et des contrats sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendus (exclusions de 6.1 et 7.2). L'obligation numérique est un titre de dette ordinaire inscrit sur un registre partagé : aucune analyse des crypto-actifs n'est demandée. Les primes des options sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). Le coefficient de corrélation des deux titres est fourni et le portefeuille ne compte que deux titres ; aucune frontière n'est tracée (exclusions de 5.3). Le dossier finance le programme de 48,00 M€ au niveau d'ESPALVÈRE, actionnariat inchangé : ni la valeur du groupe, ni la cession des concessions, ni la station de CASTAVÈNE ne sont attendues.

---

### 2.1 Obligation numérique ou crédit syndiqué (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | A : flux 0 avant impôt 36,00 × (1 − 0,50 %) = **35,82**, après impôt 35,82 + 25 % × 0,18 = **35,865** ; décaissement annuel 36,00 × (4,20 % + 0,05 %) = 1,53, soit **1,1475** après impôt, et **37,1475** l'année 7 ; valeur actuelle à 3,00 % **36,4205**, VAN **− 0,5555** ; à 3,50 % (35,3121 fournie) VAN **+ 0,5529** ; coût après impôt **3,25 %** (4,33 % avant impôt, fourni) | 0,5 |
| 2.1-02 | B : taux 2,60 % + 1,20 point = 3,80 % ; flux 0 avant impôt 36,00 − 0,216 = **35,784**, après impôt **35,838** ; décaissements après impôt (amortissement 6,00 + intérêts × 0,75) **7,026 ; 6,855 ; 6,684 ; 6,513 ; 6,342 ; 6,171** ; à 2,50 % (36,4132 fournie) VAN **− 0,5752** ; à 3,00 % (35,8252 fournie) VAN **+ 0,0128** ; coût après impôt **2,99 %** (3,99 % avant impôt, fourni) | 0,5 |
| 2.1-03 | Écart de **0,26 point** après impôt (0,34 point avant impôt) en faveur de B ; explication : B est calculé à Euribor constant (risque de hausse non chiffré), il s'amortit dès la première année (durée moyenne plus courte), il est intermédié par des banques qui connaissent le groupe ; A achète un taux fixe sur 7 ans, l'absence d'amortissement et d'engagement de ratio et l'ouverture à de nouveaux prêteurs ; coût approché de la combinaison (24,00 × 3,25 % + 12,00 × 2,99 %) / 36,00 = **3,16 %** | 0,5 |
| 2.1-04 | Avant : DFN **160,00** (3,64 fois l'EBITDA, 0,76 fois les capitaux propres) ; pro forma au 31/12/2026, identique pour les trois solutions : dettes financières **226,00**, trésorerie **18,00**, DFN **208,00**, **4,73** fois l'EBITDA et **0,99** fois les capitaux propres ; marge sous le plafond de 4,00 : **− 32,00** ; sous l'engagement de 4,50 : **− 10,00** ; avec le calendrier réel : DFN **162,00 / 172,00 / 176,00**, rapports **3,38 / 3,44 / 3,26** ; commentaire : seule la composition de la dette change ; le programme n'est soutenable que parce que les décaissements s'étalent et que l'EBITDA d'une année moyenne dépasse celui de 2026 ; une année sèche comme 2026 rapprocherait le rapport du plafond ; l'engagement de B ajoute un risque d'exigibilité ; B pèse sur la trésorerie pendant le programme (amortissement de 6,00 M€ par an), A crée une échéance de 36,00 M€ en 2034 | 0,5 |
| 2.1-05 | Obligation numérique : titre de dette émis auprès d'investisseurs et inscrit sur un registre partagé ; intérêt pour ESPALVÈRE : accès direct à des investisseurs institutionnels pour une première émission d'un montant modeste (36,00 M€), commission de placement réduite (0,40 % contre environ 0,80 %), règlement le jour même, paiement automatisé des coupons, taux fixe sur 7 ans, remboursement in fine qui laisse la trésorerie au groupe pendant le programme, aucun engagement de ratio, diversification des prêteurs, visibilité auprès des investisseurs | 0,5 |
| 2.1-06 | Limites : coût plus élevé que B aux conditions du jour (3,25 % contre 2,99 %), coupon inconnu jusqu'au 1er octobre (risque de taux, question 2.4), montant minimal de 20,00 M€, échéance unique de 36,00 M€ en 2034 (risque de refinancement), liquidité faible des titres (pas de marché secondaire organisé), dépendance à une jeune plateforme et à l'agent de registre, risques opérationnels et cyber du registre, information publique annuelle, outil encore peu éprouvé (prime de nouveauté exigée par les investisseurs) | 0,5 |
| 2.1-07 | Financement hiérarchique (Myers et Majluf, 1984) : trésorerie puis dette, aucune émission d'actions, ordre renforcé par le refus de dilution des droits de vote de la holding du fondateur ; théorie du compromis (Myers, 1977) : économie d'impôt sur les intérêts (0,38 / 0,34 / 0,37 M€ la première année) contre coûts de difficultés financières d'une activité à coûts fixes dont les recettes dépendent de l'hydraulicité ; coûts d'agence de la dette (Jensen et Meckling, 1976) : engagement de ratio de B ; recommandation argumentée, par exemple la **solution 3** (coût de 3,16 %, part à taux fixe de deux tiers, échéances réparties, relation bancaire conservée, première émission de taille minimale pour se faire connaître) | 0,5 |

**Coût actuariel de A (item 2.1-01, M€).** Le coût est le taux qui égalise le montant reçu, net des frais d'origine et de l'économie d'impôt sur ces frais, et la valeur actuelle des décaissements après impôt (annexe 2.8). Frais d'origine : 0,50 % × 36,00 = 0,18 ; flux 0 avant impôt **35,82**, après impôt 35,82 + 0,045 = **35,865**. Chaque année, ESPALVÈRE paie le coupon (4,20 % × 36,00 = 1,512) et la tenue du registre (0,05 % × 36,00 = 0,018), soit 1,53, déductibles : **1,1475** après impôt ; l'année 7, avec le remboursement, **37,1475**.

À 3,00 % : 1,1475 × [1 − 1,03^−7] / 0,03 + 36,00 × 1,03^−7 = 1,1475 × 6,2303 + 29,2713 = 7,1492 + 29,2713 = **36,4205** ; VAN = 35,865 − 36,4205 = **− 0,5555**. À 3,50 % : valeur actuelle fournie 35,3121, VAN = **+ 0,5529**. Coût après impôt = 3,00 % + 0,50 % × 0,5555 / (0,5555 + 0,5529) = **3,25 %**. Sans aucun frais, il serait de 4,20 % × 0,75 = 3,15 % : la tenue du registre et les frais d'origine ajoutent environ 0,10 point par an.

**Coût actuariel de B (item 2.1-02, M€).** Taux : 2,60 % + 1,20 point = 3,80 % ; commission d'arrangement 0,60 % × 36,00 = 0,216 ; flux 0 avant impôt **35,784**, après impôt 35,784 + 0,054 = **35,838**.

| Année | Capital dû en début d'année | Intérêts (3,80 %) | Amortissement | Décaissement avant impôt | Décaissement après impôt | Valeur actuelle à 3,00 % |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 36,00 | 1,368 | 6,00 | 7,368 | **7,026** | 6,8214 |
| 2 | 30,00 | 1,140 | 6,00 | 7,140 | **6,855** | 6,4615 |
| 3 | 24,00 | 0,912 | 6,00 | 6,912 | **6,684** | 6,1168 |
| 4 | 18,00 | 0,684 | 6,00 | 6,684 | **6,513** | 5,7867 |
| 5 | 12,00 | 0,456 | 6,00 | 6,456 | **6,342** | 5,4707 |
| 6 | 6,00 | 0,228 | 6,00 | 6,228 | **6,171** | 5,1681 |
| Total | | | | | | **35,8252** |

À 2,50 % : valeur actuelle fournie 36,4132, VAN = 35,838 − 36,4132 = **− 0,5752** ; à 3,00 % : valeur actuelle fournie 35,8252 (calcul détaillé dans le tableau), VAN = 35,838 − 35,8252 = **+ 0,0128**. Coût après impôt = 2,50 % + 0,50 % × 0,5752 / (0,5752 + 0,0128) = **2,99 %**. Sans commission, il serait de 3,80 % × 0,75 = 2,85 %.

| Coût | A – Obligation numérique | B – Crédit syndiqué | Écart A − B |
|---|---:|---:|---:|
| Avant impôt (fourni) | 4,33 % | 3,99 % | 0,34 point |
| Après impôt | **3,25 %** | **2,99 %** | **0,26 point** |

**Écart et combinaison (item 2.1-03).** Aux conditions du jour, le crédit syndiqué coûte environ un quart de point de moins après impôt. Cet avantage doit être nuancé : le coût de B est calculé avec un Euribor constant de 2,60 %, alors que son taux est révisé chaque trimestre (une hausse d'un point de l'Euribor ajouterait 0,75 point après impôt) ; B s'amortit dès la première année, sa durée moyenne est donc bien plus courte que celle de A, remboursée en une fois au bout de 7 ans ; les banques, qui connaissent le groupe, demandent une marge faible en contrepartie d'un engagement de ratio. A achète un taux fixe sur 7 ans, l'absence d'amortissement pendant le programme et d'engagement de ratio, et de nouveaux prêteurs. Coût approché de la combinaison de la solution 3 : (24,00 × 3,25 % + 12,00 × 2,99 %) / 36,00 = **3,16 %** après impôt (approximation, les deux dettes n'ayant ni la même durée ni le même profil).

**Structure financière (item 2.1-04, M€).** Avant l'opération : DFN = 182,00 + 8,00 − 30,00 = **160,00**, soit 3,64 fois l'EBITDA de 2026 et 0,76 fois les capitaux propres.

| Pro forma au 31/12/2026 (trois solutions) | M€ |
|---|---:|
| Dettes financières : 182,00 + 8,00 + 36,00 | **226,00** |
| Trésorerie : 30,00 − 12,00 | **18,00** |
| Dette financière nette | **208,00** |
| DFN / EBITDA de 2026 (44,00) | **4,73** |
| DFN / capitaux propres (210,00) | **0,99** |
| Marge sous le plafond du conseil : 4,00 × 44,00 − 208,00 | **− 32,00** |
| Marge sous l'engagement de B : 4,50 × 44,00 − 208,00 | **− 10,00** |

| Au 31 décembre | 2027 | 2028 | 2029 |
|---|---:|---:|---:|
| DFN hors programme + décaissements cumulés | 150,00 + 12,00 = **162,00** | 140,00 + 32,00 = **172,00** | 128,00 + 48,00 = **176,00** |
| DFN / EBITDA prévisionnel | 162,00 / 48,00 = **3,38** | 172,00 / 50,00 = **3,44** | 176,00 / 54,00 = **3,26** |
| Pour le commentaire (non exigé) : EBITDA en deçà duquel le plafond de 4,00 est franchi | 40,50 | 43,00 | 44,00 |

| Pour le commentaire (non exigé) : service de la dette nouvelle en année 1 | 1 – A seul | 2 – B seul | 3 – A + B |
|---|---:|---:|---:|
| Intérêts, frais annuels et remboursement | 4,25 % × 36,00 = 1,53 | 6,00 + 1,368 = 7,37 | 4,25 % × 24,00 + 2,00 + 3,80 % × 12,00 = 3,48 |

La dette nette augmente du montant du programme, 48,00 M€, quelle que soit la solution : seules la composition de la dette et la trésorerie changent. Si tout était payé et emprunté d'un coup sur la base de l'EBITDA d'une année sèche, le groupe serait à 4,73 fois l'EBITDA, au-delà du plafond du conseil et de l'engagement de B. Le programme reste soutenable grâce à deux déterminants : l'étalement des décaissements jusqu'en 2029, pendant lequel le groupe se désendette de 10 à 12 M€ par an hors programme, et un EBITDA d'année moyenne (48,00 à 54,00 M€, le programme améliorant la production) ; le rapport culmine à 3,44 en 2028. La marge est cependant mince face à l'hydraulicité : une année aussi sèche que 2026 (EBITDA de 44,00) porterait, à dette nette inchangée, le rapport à 3,91 en 2028 et à 4,00 en 2029 ; comme une année sèche réduit aussi le flux d'exploitation et augmente donc la dette nette, le plafond serait en pratique dépassé en 2029. Avec B, ce franchissement d'un indicateur interne deviendrait aussi un risque contractuel si le rapport dépassait 4,50 (EBITDA inférieur à 38,22 en 2028). Le service de la dette de la première année est lourd avec B (7,37 M€, amortissement de 6,00 M€ en plein programme), léger avec A (1,53 M€, mais 36,00 M€ à refinancer en 2034).

**L'obligation numérique comme outil de financement (items 2.1-05 et 2.1-06).** Une obligation numérique est une obligation ordinaire (dette, coupon fixe, remboursement in fine) dont l'émission, la conservation et les paiements passent par un registre partagé plutôt que par la chaîne habituelle des intermédiaires (F06 § 6).
- **Intérêt** : un accès direct à des investisseurs institutionnels pour un émetteur de taille moyenne, dont le montant (36,00 M€) serait faible pour une émission classique ; une commission de placement réduite (0,40 % du nominal, contre environ 0,80 % pour un syndicat bancaire de placement selon la plateforme) ; un règlement le jour même et des coupons payés automatiquement ; un taux fixe sur 7 ans, adapté à des actifs très longs ; aucun remboursement avant 2034, donc une trésorerie préservée pendant le programme ; aucun engagement de ratio ; une diversification des prêteurs et une première présence sur le marché obligataire, qui préparerait d'autres émissions.
- **Limites** : un coût supérieur à celui du crédit syndiqué aux conditions du jour ; un coupon fixé seulement le 1er octobre (question 2.4) ; un montant minimal de 20,00 M€ ; une échéance unique de 36,00 M€ en 2034 ; une liquidité faible, faute de marché secondaire organisé, que les investisseurs peuvent faire payer ; la dépendance à une plateforme récente et à l'agent de registre ; des risques opérationnels et cyber propres au registre ; un outil encore peu éprouvé, dont la nouveauté peut renchérir le coupon ; l'information annuelle publiée.

**Théories du financement et recommandation (item 2.1-07).** Selon le financement hiérarchique de Myers et Majluf (1984), l'asymétrie d'information conduit à préférer l'autofinancement, puis la dette, et en dernier l'émission d'actions, que le marché interprète comme le signe d'actions surévaluées. ESPALVÈRE suit cet ordre : 12,00 M€ de trésorerie puis 36,00 M€ de dette. L'ordre est renforcé par la structure du contrôle : la holding du fondateur ne détient que 38 % du capital et doit ses 54,29 % des droits de vote aux droits de vote double ; une augmentation de capital qu'elle ne suivrait pas la ferait passer sous la majorité. La théorie du compromis (Myers, 1977) compare l'économie d'impôt sur les intérêts (25 % des intérêts de la première année : 0,38 M€ pour A, 0,34 M€ pour B, 0,37 M€ pour la combinaison) et les coûts de difficultés financières, qui seraient élevés pour un producteur dont les coûts sont presque tous fixes et les recettes soumises à l'hydraulicité et aux prix de gros : à 3,4 fois l'EBITDA prévisionnel, le groupe approche de l'endettement au-delà duquel le risque l'emporterait. Les engagements des prêteurs répondent aux coûts d'agence entre actionnaires et créanciers (Jensen et Meckling, 1976) : l'engagement de ratio de B limite la prise de risque ; l'obligation, sans engagement, laisse plus de liberté mais repose sur l'information publiée.

Recommandation possible : **la solution 3**, obligation numérique de 24,00 M€ (montant minimal dépassé) et crédit syndiqué de 12,00 M€. Elle coûte environ 3,16 % après impôt, fixe le taux des deux tiers de la dette nouvelle pour des actifs très longs, répartit les échéances (2,00 M€ par an, puis 24,00 M€ en 2034), garde les banques comme partenaires et fait connaître le groupe des investisseurs ; elle suppose de couvrir le taux de l'émission jusqu'au 1er octobre (question 2.4) et de suivre l'engagement de 4,50. La solution 2 est défendable pour son coût si le risque de taux variable et le service de la dette pendant le programme sont discutés ; la solution 1 si la direction privilégie le taux fixe et l'absence d'engagement.

**Réponses tolérées** : coûts de 3,2 % et 3,0 % ; coûts obtenus à la calculatrice financière sans interpolation (3,2483 % et 2,9889 %) ; frais d'origine non déduits fiscalement, s'il le signale ; rapports de la DFN aux capitaux propres exprimés en % (76,19 % et 99,05 %)  ; recommandation des solutions 1 ou 2 si le coût, le risque de taux, le service de la dette et le refinancement sont discutés.

**Erreurs fréquentes**
- Oublier les frais annuels du registre ou l'économie d'impôt sur les frais dans le coût actuariel, ou retrancher l'amortissement après impôt (`JUR-T04`).
- Croire que la dette nette diffère entre les solutions : seules la dette brute et la trésorerie changent.
- Conclure que le programme est impossible à 4,73 sans voir l'effet du calendrier et de l'EBITDA d'une année moyenne, ou l'inverse sans voir le risque d'une année sèche (`JUR-T03`).
- Citer les théories sans les appliquer au contrôle par droits de vote double (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel, tableau d'emprunt) [S] ; F07 § 4.2 (financements : crédit syndiqué, emprunt obligataire, coût, souplesse, engagements, maturité) [S] ; F06 § 6 (blockchain, tokenisation) [S] ; F10, lignes « Myers et Majluf (1984) », « Myers (1977) » et « Jensen et Meckling (1976) » [V programme] ; programme 7.2.a à 7.2.d, guide p. 81-82 [V].

---

### 2.2 Financement direct ou intermédié ; registre partagé et nouveaux acteurs (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | B : financement **intermédié** (des banques prêtent sur leur bilan, analysent le risque, information privée, relation de long terme, engagement de ratio ; syndication qui partage le risque entre quatre banques sous un arrangeur) ; A : financement **direct** sur le marché obligataire (titres achetés par des investisseurs, rémunération fixée par le marché, information publique, investisseurs nombreux et anonymes pour l'émetteur) ; ESPALVÈRE, cotée et connue, peut y accéder malgré sa taille ; coûts comparés : frais de placement et d'information pour A, marge et commission pour B | 0,5 |
| 2.2-02 | Apport du registre partagé : registre tenu en commun par plusieurs nœuds, chaque inscription validée et infalsifiable, sans dépositaire central ; à l'émission : inscription directe au nom des porteurs, moins d'intermédiaires, coûts réduits ; règlement-livraison le jour même (moins de risque de contrepartie et de trésorerie immobilisée) ; programme inscrit sur le registre qui calcule et paie les coupons ; traçabilité des porteurs et des cessions | 0,5 |
| 2.2-03 | Limites : registre à accès réservé tenu par trois établissements (la confiance reste concentrée), risques opérationnels et cyber, erreur d'un programme automatisé, sécurité des clés d'accès, liquidité faible sans marché secondaire organisé, compatibilité avec les systèmes des investisseurs, dépendance au règlement en euros sur un compte de banque, outil récent et encore peu utilisé | 0,5 |
| 2.2-04 | Rôle de LEDGÉRANE, fintech et prestataire de services d'investissement : rapproche l'émetteur et les investisseurs institutionnels, structure et place l'émission à moindre coût, rôle jusque-là tenu par un syndicat de banques ; agent de registre (Banque SOLMIRAC) : tient le registre, vérifie les inscriptions, paie les coupons ; les banques gardent un rôle (nœuds du registre, règlement) ; questions pour l'émetteur : solidité et pérennité de la plateforme, encadrement de son activité, capacité réelle à placer 24 à 36 M€, conflits d'intérêts, continuité du registre si un acteur disparaît, réversibilité | 0,5 |

**Financement direct ou intermédié (item 2.2-01).** Le crédit syndiqué est un **financement intermédié** : les banques collectent des ressources et prêtent sur leur bilan ; elles produisent une information privée sur l'emprunteur, supportent le risque de crédit et le maîtrisent par un engagement de ratio (F06 § 1). La syndication permet à quatre banques de partager un crédit de 36,00 M€ que l'arrangeur, la Banque SOLMIRAC, ne porte qu'à 40 %. L'obligation numérique est un **financement direct** : ESPALVÈRE émet des titres de dette achetés par des investisseurs institutionnels, la rémunération est fixée par le marché (rendement de l'emprunt d'État + écart de crédit), et l'émetteur doit publier une information destinée à tous les porteurs. Le choix entre les deux dépend de la taille, de la notoriété et de la notation de l'émetteur (guide p. 72) : une société cotée depuis 2008, qui publie déjà ses comptes, peut accéder au marché, mais une émission de 36,00 M€ serait petite pour la voie classique ; la technologie abaisse ce seuil. Les coûts diffèrent : frais de placement et d'information pour A, marge et commission d'arrangement pour B.

**Ce que change le registre partagé (items 2.2-02 et 2.2-03).** Une blockchain est un registre tenu en commun par plusieurs participants (les nœuds), dont chaque inscription est validée et ne peut plus être modifiée ; elle permet d'enregistrer la propriété de titres sans dépositaire central (F06 § 6).
- **À l'émission** : les obligations sont inscrites directement au nom des investisseurs, ce qui supprime une partie de la chaîne d'intermédiaires (dépositaire central, teneurs de comptes, agent payeur) et de ses coûts.
- **Au règlement-livraison** : la livraison des titres et le paiement ont lieu le jour même, contre un à deux jours ouvrés dans la chaîne habituelle (le cycle de règlement des négociations sur les plateformes de négociation de l'Union passe à un jour ouvré à partir du 11 octobre 2027 ; il concerne le marché secondaire plus que le placement) ; le risque qu'une partie livre sans être payée diminue et les fonds sont disponibles plus tôt.
- **Pendant la vie du titre** : un programme inscrit sur le registre calcule et paie les coupons ; les cessions entre porteurs sont tracées.

Ces apports ont des limites : le registre est à accès réservé et tenu par trois établissements, la confiance reste donc concentrée sur eux ; il expose à des risques opérationnels et cyber (perte des clés d'accès, erreur d'un programme automatisé qui paierait mal les coupons) ; la liquidité est faible, faute de marché secondaire organisé ; les systèmes des investisseurs doivent être compatibles ; le règlement en euros dépend encore d'un compte de banque. L'outil est récent : les investisseurs peuvent exiger une prime de nouveauté.

**La plateforme et les nouveaux acteurs (item 2.2-04).** LEDGÉRANE est une fintech, prestataire de services d'investissement, qui joue le rôle tenu d'habitude par un syndicat bancaire de placement : elle structure l'émission, démarche une quarantaine d'investisseurs et la place, à moindre coût grâce à la technologie. L'agent de registre (la Banque SOLMIRAC) tient le registre, vérifie les inscriptions et déclenche les paiements. Les banques ne disparaissent pas : elles tiennent les nœuds du registre et assurent le règlement en euros ; elles deviennent des prestataires de la plateforme autant que des prêteurs. Pour ESPALVÈRE, ces nouveaux acteurs posent des questions concrètes : la solidité financière et la pérennité de LEDGÉRANE ; l'encadrement de son activité ; sa capacité réelle à placer 24 à 36 M€ ; les conflits d'intérêts (la Banque SOLMIRAC est à la fois agent de registre, arrangeur du crédit concurrent et contrepartie de couverture) ; la continuité du registre si un acteur disparaissait ; la possibilité de revenir vers une émission classique.

**Réponses tolérées** : classement de A comme « désintermédiation » ou « financement de marché » ; mention des plateformes de financement participatif ou des néo-bourses comme autres nouveaux acteurs, si elle est reliée au cas ; mention d'un cadre européen expérimental des infrastructures de marché fondées sur les registres partagés, sans développement juridique.

**Erreurs fréquentes**
- Présenter l'obligation numérique comme un crypto-actif ou développer la réglementation des crypto-actifs : c'est un titre de dette ordinaire inscrit sur un registre.
- Décrire la technologie sans dire ce qu'elle change pour l'émetteur et les investisseurs (`JUR-T13`, `JUR-M02`).
- Oublier que la syndication reste un financement intermédié.

**Références** : F06 § 1 (financement direct et indirect, choix selon la taille et la notation) [S, V guide p. 72] ; F06 § 6 (fintechs, blockchain, néo-bourses, rôle des nouveaux acteurs) [S] ; programme 5.1.a, 5.4.a et 5.4.b [V] ; guide p. 51 [V].

---

### 2.3 Centralisation des soldes saisonniers ; placement de l'excédent du printemps (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Intérêts sans centralisation : ESPALVÈRE SA − 67 178 € (fourni), Pyrénées **+ 9 778 €**, Massif central − 9 018 € (fourni), Alpes **− 29 718 €**, Concessions **− 25 313 €** ; groupe **− 121 449 €** (charge nette), alors que le groupe est créditeur sur l'année | 0,5 |
| 2.3-02 | Soldes nets : **− 5 000 000 ; + 6 000 000 ; + 11 000 000 ; − 4 000 000** ; intérêts du compte centralisateur **+ 16 339 €** (− 43 444 ; + 33 367 ; + 61 172 ; − 34 756), frais **10 000 €**, résultat **+ 6 339 €** ; gain **127 788 €** | 0,5 |
| 2.3-03 | Conditions : convention de trésorerie entre les cinq sociétés, rémunération des avances internes à un taux de marché, accord de la banque, outil de suivi, prévisions fiables ; limites : ESPALVÈRE Brasil exclue (devise, règles locales), autonomie des directeurs régionaux réduite, excédents d'ESPALVÈRE Concessions prêtés aux autres (réponse à M. LONGAYROU : avances rémunérées à 2,60 % au lieu de 1,20 % et remboursables, actifs dédiés tenus à part), risque de concentration sur une banque, aspects juridiques et fiscaux hors du dossier | 0,5 |
| 2.3-04 | Intérêts sur 153 jours : compte à terme **119 850 €** ; fonds monétaire **117 300 €** (net de frais, non garanti) ; titres de CALBRANE **145 350 €** ; répartition proposée 48 450 + 79 900 = **128 350 €** ; retrait anticipé du compte à terme : 25 500 € seulement | 0,5 |
| 2.3-05 | Choix : dépense certaine du 1er décembre, échéance connue : placements à échéance fixe et capital garanti ; titres de CALBRANE limités à 4 000 000 € (politique de placement, risque de l'émetteur, échéance du 1er décembre adaptée), solde sur le compte à terme ; fonds monétaire écarté (non garanti, rendement plus faible) sauf pour une part de précaution liquide ; la proposition de Mme ROUVIERGUE respecte la politique et rapporte 8 500 € de plus que le compte à terme seul | 0,5 |

**Intérêts sans centralisation (item 2.3-01, euros).** Intérêts = solde × taux × jours / 360, au taux du découvert si le solde est débiteur, au taux de rémunération s'il est créditeur.

| Société | 4e trim. 2027 | 1er trim. 2028 | 2e trim. 2028 | 3e trim. 2028 | Année |
|---|---:|---:|---:|---:|---:|
| ESPALVÈRE SA | − 18 400 | − 14 156 | − 12 133 | − 22 489 | **− 67 178** |
| ESPALVÈRE Pyrénées | + 3 680 | + 8 493 | + 13 347 | − 15 742 | **+ 9 778** |
| ESPALVÈRE Massif central | + 1 840 | + 12 740 | + 7 887 | − 31 484 | **− 9 018** |
| ESPALVÈRE Alpes | − 28 213 | − 18 604 | + 6 673 | + 10 427 | **− 29 718** |
| ESPALVÈRE Concessions | − 29 236 | + 6 067 | + 9 100 | − 11 244 | **− 25 313** |
| **Groupe** | | | | | **− 121 449** |

Par exemple, ESPALVÈRE Alpes au 4e trimestre de 2027 : − 2 400 000 × 4,60 % × 92 / 360 = − 28 213 €. Les cinq sociétés réunies sont créditrices en moyenne sur l'année (solde moyen d'environ + 2 M€), mais le groupe paie 121 449 € d'intérêts nets : les découverts coûtent de 4,00 % à 4,60 % alors que les excédents, souvent simultanés, ne rapportent que 1,20 %.

**Avec la centralisation (item 2.3-02, euros).** Les avances internes se compensent au niveau du groupe ; seul le solde net du compte centralisateur est rémunéré ou débité par la banque.

| Trimestre | 4e trim. 2027 | 1er trim. 2028 | 2e trim. 2028 | 3e trim. 2028 | Année |
|---|---:|---:|---:|---:|---:|
| Solde net du groupe | − 5 000 000 | + 6 000 000 | + 11 000 000 | − 4 000 000 | |
| Intérêts (3,40 % ou 2,20 %) | − 43 444 | + 33 367 | + 61 172 | − 34 756 | **+ 16 339** |
| Frais | − 2 500 | − 2 500 | − 2 500 | − 2 500 | **− 10 000** |
| Résultat | | | | | **+ 6 339** |

Gain du groupe = 6 339 − (− 121 449) = **127 788 €** par an. Il vient de trois effets : les découverts d'une filiale sont financés par les excédents d'une autre au lieu de coexister (les saisons des Alpes, décalées par la fonte des neiges, compensent celles des autres massifs) ; le compte centralisateur obtient de meilleures conditions (3,40 % au lieu de 4,00 à 4,60 %, 2,20 % au lieu de 1,20 %) ; il ne reste qu'un solde à gérer.

**Conditions et limites (item 2.3-03).** La centralisation physique exige une convention de trésorerie entre les cinq sociétés, une rémunération des avances internes à un taux de marché (ici l'Euribor 3 mois), un outil de suivi des positions de chaque société et des prévisions fiables de la trésorière ; les conditions de la convention sont des faits d'énoncé. Ses limites : ESPALVÈRE Brasil en est exclue (reals, règles locales) ; les directeurs régionaux perdent la maîtrise de leur trésorerie ; le groupe dépend davantage d'une banque ; les gains restent modestes au regard des montants. M. LONGAYROU soulève une vraie question : les excédents d'ESPALVÈRE Concessions financeraient les découverts des autres sociétés ; ce sont des avances rémunérées et remboursables à tout moment, qui restent inscrites à son actif ; rémunérées à l'Euribor 3 mois (2,60 %), elles lui rapporteraient d'ailleurs plus que sa banque (1,20 %) ; mais elles l'exposent au risque des autres sociétés du groupe. Les sommes destinées à la remise en état des sites ne doivent donc pas entrer dans la centralisation : elles sont placées à part, dans les actifs dédiés (question 2.6).

**Placement de l'excédent du printemps (items 2.3-04 et 2.3-05, euros).** Intérêts = 12 000 000 × taux × 153 / 360.

| Support | Taux | Intérêts sur 153 jours | Risque et liquidité |
|---|---:|---:|---|
| Compte à terme | 2,35 % | **119 850** | capital garanti ; retrait anticipé : 25 500 € seulement |
| Fonds monétaire (net de frais) | 2,30 % | **117 300** | non garanti ; rachat quotidien |
| Titres de CALBRANE SA | 2,85 % | **145 350** | risque de l'émetteur ; revente au prix du marché |
| Proposition : 4 000 000 € de titres et 8 000 000 € sur le compte à terme | | 48 450 + 79 900 = **128 350** | conforme à la politique de placement |

L'excédent doit payer une dépense certaine à une date connue, le 1er décembre 2027 : le placement doit avoir la même échéance et ne pas exposer le capital. Les titres de CALBRANE rapportent le plus et échoient le 1er décembre, mais ils exposent au risque d'un émetteur non bancaire, d'où la limite de 4 000 000 € fixée par le conseil ; tout placer chez lui violerait cette politique. Le compte à terme garantit le capital et le taux, à condition de ne pas le rompre. Le fonds monétaire, liquide, rapporte moins et sa valeur n'est pas garantie : il convient à une réserve dont la date d'emploi est incertaine, pas à un paiement daté. La proposition de Mme ROUVIERGUE est cohérente : elle rapporte 128 350 €, soit 8 500 € de plus que le compte à terme seul, en respectant la politique du conseil ; une petite part en fonds monétaire peut se justifier si la date du décaissement risque d'avancer.

**Réponses tolérées** : intérêts au centime (− 67 177,78 ; 16 338,89 ; 127 787,78) ; gain calculé sans les frais, s'il est signalé ; choix du seul compte à terme, s'il est justifié par la prudence ; centralisation notionnelle évoquée comme variante si elle est distinguée de la centralisation physique proposée.

**Erreurs fréquentes**
- Additionner les intérêts des sociétés en appliquant le taux du découvert aux soldes créditeurs, ou calculer le solde net sans tenir compte des signes.
- Oublier les frais de la centralisation dans le gain.
- Choisir le placement le plus rémunérateur sans tenir compte de la date de la dépense et de la politique de placement (`JUR-T03`, `JUR-T13`).

**Références** : F07 § 4.1 (centralisation physique, notionnelle, avantages et prérequis) et § 4.2 (supports de placement : comptes à terme, fonds monétaires, NEU CP) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 2.4 Exposition, duration et contrats à terme sur emprunt d'État (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Exposition : ESPALVÈRE, futur émetteur à taux fixe, craint une **hausse** des taux d'ici le 1er octobre (coupon plus élevé pendant 7 ans) ; crédit B à taux variable : hausse également ; trésorerie placée : baisse ; obligation pour 100 € : prix **100,00**, duration **6,21** ans, sensibilité **− 5,96** | 0,5 |
| 2.4-02 | Hausse de 0,60 point : variation estimée − 5,9579 × 0,60 = **− 3,57** (− 3,58 avec la sensibilité arrondie) ; prix exact à 4,80 % **96,50**, variation exacte **− 3,50** (convexité) ; surcoût pour ESPALVÈRE : 36 000 000 × (100 − 96,5029) / 100 = **1 258 966 €** (1 260 000 € avec le prix arrondi) (valeur actuelle à 4,80 % de 0,60 % × 36 000 000 de coupons en plus pendant 7 ans), environ 1,29 M€ par la sensibilité | 0,5 |
| 2.4-03 | Vente de contrats (le cours baisse quand les taux montent) ; valeur d'un contrat 100 000 × 116,40 % = 116 400 € ; nombre = 36 000 000 × 5,96 / (116 400 × 6,40) = 288,02, soit **288** contrats ; dépôt de garantie 288 × 2 500 = **720 000 €** | 0,5 |
| 2.4-04 | Hausse : contrats + 288 × 100 000 × (116,40 − 111,93) % = **+ 1 287 360 €**, surcoût **1 258 966 €**, net **+ 28 394 €** ; baisse : contrats **− 858 240 €**, économie **870 720 €**, net **+ 12 480 €** ; le taux de l'émission est figé à environ 4,20 % | 0,5 |
| 2.4-05 | Appels de marge quotidiens : le résultat des contrats est versé ou reçu chaque jour, au fil des variations du cours ; besoin de trésorerie en cas de baisse des taux (858 240 € à verser avant l'émission, compensés seulement par un coupon plus bas) ; limites : risque de base (écart de crédit de 1,40 point non couvert, date du contrat différente de l'émission, emprunt d'État livrable différent de l'obligation), approximation par les sensibilités, nombre arrondi, instrument ferme (renonciation à la baisse), couverture inutile si la solution 2 est retenue ; comparaison avec un instrument de gré à gré | 0,5 |

**Exposition (item 2.4-01).** Un emprunteur qui empruntera plus tard à taux fixe craint la **hausse** des taux : si l'obligation numérique est émise le 1er octobre, son coupon sera fixé ce jour-là pour 7 ans (F07 § 2.1). Le crédit syndiqué, à taux variable, craint aussi la hausse, mais trimestre par trimestre ; la trésorerie placée craint la baisse. À l'inverse, après l'émission, une obligation à taux fixe ne fait plus courir de risque sur les coupons, mais sa valeur varie en sens inverse des taux.

Aux conditions du jour (coupon et taux de 4,20 %, 7 ans), l'obligation vaut **100,00** pour 100 € de nominal. Sa **duration** est la moyenne des dates de ses flux pondérée par leurs valeurs actuelles : (1 × 4,20 / 1,042 + 2 × 4,20 / 1,042² + … + 7 × 104,20 / 1,042⁷) / 100 = **6,21** ans. Sa **sensibilité** est − 6,21 / 1,042 = **− 5,96** : la valeur de l'obligation baisse d'environ 5,96 % quand les taux montent d'un point.

**Effet d'une hausse de 0,60 point (item 2.4-02).** Variation estimée : − 5,9579 × 0,60 = **− 3,57** (− 3,58 avec la sensibilité arrondie à − 5,96) ; au taux de 4,80 %, le prix exact de l'obligation à 4,20 % est 4,20 × [1 − 1,048^−7] / 0,048 + 100 × 1,048^−7 = **96,50**, soit une variation exacte de **− 3,50**. L'écart vient de la convexité : la sensibilité n'est qu'une approximation linéaire. Pour ESPALVÈRE, la hausse se traduit par un coupon de 4,80 % au lieu de 4,20 % : la valeur actuelle à 4,80 % de 0,60 % × 36 000 000 = 216 000 € de coupons en plus pendant 7 ans est 216 000 × 5,8285 = **1 258 966 €**, soit 36 000 000 × (100 − 96,5029) / 100 (1 260 000 € avec le prix arrondi à 96,50) ; la sensibilité en donne une estimation de 36 000 000 × 5,96 × 0,60 % = 1 287 360 €.

**Nombre de contrats (item 2.4-03).** ESPALVÈRE **vend** des contrats à terme sur emprunt d'État : si les taux montent, leur cours baisse et elle les rachète moins cher. Le nombre de contrats égalise la variation de valeur de l'obligation et celle des contrats pour une même variation des taux : valeur d'un contrat 100 000 × 116,40 / 100 = 116 400 € ; nombre = (36 000 000 × 5,96) / (116 400 × 6,40) = 214 560 000 / 744 960 = 288,02, soit **288** contrats. Dépôt de garantie : 288 × 2 500 = **720 000 €**, immobilisés jusqu'au dénouement.

**Résultat de la couverture (item 2.4-04, euros).**

| Scénario au 1er octobre 2027 | Hausse | Baisse |
|---|---:|---:|
| Coupon de l'obligation numérique | 4,80 % | 3,80 % |
| Cours du contrat | 111,93 | 119,38 |
| Résultat des contrats : 288 × 100 000 × (116,40 − cours) / 100 | **+ 1 287 360** | **− 858 240** |
| Surcoût (+) ou économie (−) de l'émission : 36 000 000 × (100 − prix) / 100 | **+ 1 258 966** (prix 96,50) | **− 870 720** (prix 102,42) |
| Résultat net de la couverture | **+ 28 394** | **+ 12 480** |

Dans les deux scénarios, le résultat des contrats compense presque exactement l'effet de la variation des taux sur l'émission : ESPALVÈRE a figé dès aujourd'hui un coût proche de 4,20 %. Le petit écart résiduel vient de l'approximation par les sensibilités (convexité) et de l'arrondi du nombre de contrats. En cas de baisse, ESPALVÈRE perd sur les contrats ce qu'elle gagne sur le coupon : c'est le prix d'un instrument ferme.

**Appels de marge et limites (item 2.4-05).** Sur un marché organisé, la chambre de compensation est la contrepartie de chaque position, ce qui supprime le risque de défaut de la banque ; en échange, elle exige un dépôt de garantie et calcule chaque jour le gain ou la perte de chaque position au cours de clôture : c'est l'**appel de marge** quotidien, versé ou reçu en trésorerie. Le résultat des contrats est donc encaissé ou décaissé au fil des jours, avant l'émission : dans le scénario de baisse, ESPALVÈRE devrait verser au total 858 240 € avant le 1er octobre, compensés seulement ensuite par un coupon plus faible pendant 7 ans. Limites de la couverture : le **risque de base** (le contrat suit le rendement de l'emprunt d'État, pas l'écart de crédit de 1,40 point d'ESPALVÈRE, qui peut s'élargir ; l'échéance du contrat diffère de la date d'émission ; l'emprunt d'État de référence n'a ni la durée ni le coupon de l'obligation) ; l'approximation par les sensibilités ; le nombre arrondi ; la renonciation à une baisse des taux ; enfin, la couverture n'a de sens que si l'émission est décidée (solution 1 ou 3, avec 24 000 000 € seulement dans la solution 3, soit 192 contrats). Un instrument de gré à gré (swap de taux à départ décalé, ou vente à terme de gré à gré d'un emprunt d'État) serait taillé sur mesure, sans appel de marge, mais avec un risque de contrepartie.

**Réponses tolérées** : duration de 6,2082 et sensibilité de − 5,9579 ; variation estimée de − 3,58 avec la sensibilité arrondie ; surcoût de 1 260 000 € avec le prix arrondi à 96,50, ou de 1 258 956 € avec le facteur d'annuité arrondi ; nombre de contrats de 288,02 non arrondi ; surcoût estimé par la sensibilité (1 287 360 €), s'il est présenté comme une approximation ; sensibilité exprimée en valeur absolue si le sens de la variation est correct.

**Erreurs fréquentes**
- Acheter des contrats au lieu d'en vendre : l'émetteur futur craint la hausse des taux, donc la baisse du cours.
- Confondre duration (en années) et sensibilité (variation relative du prix), ou oublier le signe de la variation.
- Calculer le nombre de contrats par le seul rapport des nominaux, sans les sensibilités ni le cours du contrat (`JUR-T04`).
- Ignorer l'effet des appels de marge sur la trésorerie.

**Références** : F07 § 2.1 (exposition, relation valeur-taux, duration et sensibilité, exemple vérifié), § 2.2 (contrats à terme de taux, dépôt de garantie, appels de marge, risque de base) et § 2.4 (grille de choix) [S] ; F01 (actualisation) [S] ; programme 6.2.a et 6.2.c, guide p. 78 [V].

---

### 2.5 Le real brésilien (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Position 17 400 000 + 1 800 000 − 600 000 = **+ 18 600 000 BRL** : position **longue** et **ouverte** ; contre-valeur **3 000 000 €** ; risque d'une **dépréciation** du real (hausse du cours) ; dépréciation de 10 % : cours **6,8889**, effet **− 300 000 €** | 0,5 |
| 2.5-02 | Cours à terme 6,2000 × (1 + 11,00 % × 180 / 360) / (1 + 2,60 % × 180 / 360) = **6,4571** ; le real cote en **déport** (l'euro en report) : 0,2571 BRL de plus par euro, du fait d'un taux du real plus élevé ; montant de la vente à terme **2 880 550 €** (119 450 € de moins qu'au comptant du jour) | 0,5 |
| 2.5-03 | Techniques internes : termaillage (avancer la remontée du dividende, possible car la filiale a la trésorerie) ; facturation en euros de la supervision (le risque passe à la filiale, il reste dans le groupe) ; compensation des factures (seul le solde est réglé et converti, mais la position nette n'en est pas réduite) ; paiement de pièces en reals par la filiale (couverture naturelle) ; limites : règles locales de distribution, risque transféré à la filiale, montants faibles par rapport au dividende | 0,5 |
| 2.5-04 | Cours de 5,9000 : sans couverture **3 152 542 €** ; terme **2 880 550 €** ; option abandonnée 3 152 542 − 48 000 = **3 104 542 €** ; cours de 7,0000 : sans couverture **2 657 143 €** ; terme **2 880 550 €** ; option exercée 2 906 250 − 48 000 = **2 858 250 €** | 0,5 |
| 2.5-05 | Prime 1,60 % × 3 000 000 = **48 000 €** : valeur intrinsèque **0** (option hors de la monnaie au comptant du jour), valeur temps **48 000 €** ; cours d'indifférence 18 600 000 / (2 880 550 + 48 000) = **6,3513** ; montant minimal garanti par l'option 2 858 250 € ; recommandation argumentée (par exemple remontée anticipée du dividende si possible, sinon vente à terme du solde : montant certain, sans prime, coût du déport accepté ; option si une appréciation du real est jugée probable) | 0,5 |

**Position (item 2.5-01).** Au 28 décembre 2027, ESPALVÈRE SA doit encaisser 17 400 000 + 1 800 000 = 19 200 000 BRL et payer 600 000 BRL : position nette de **+ 18 600 000 BRL**, **longue** (les créances en reals dépassent les dettes) et **ouverte** (non couverte). Sa contre-valeur au comptant est de 18 600 000 / 6,2000 = **3 000 000 €**. Le groupe craint une **dépréciation** du real, c'est-à-dire une hausse du cours au certain : si le real perd 10 % de sa valeur, le cours passe à 6,2000 / 0,90 = **6,8889** et le montant reçu à 2 700 000 €, soit une perte de **300 000 €**.

**Cours à terme (item 2.5-02).** Par la parité des taux d'intérêt : F = 6,2000 × (1 + 11,00 % × 180 / 360) / (1 + 2,60 % × 180 / 360) = 6,2000 × 1,0550 / 1,0130 = **6,4571** BRL pour 1 EUR. Le cours à terme est supérieur au comptant : le real cote en **déport** (et l'euro en report), car son taux d'intérêt est plus élevé que celui de l'euro. La vente à terme rapporte 18 600 000 / 6,4571 = **2 880 550 €**, soit 119 450 € de moins qu'au comptant du jour : ce n'est pas une perte, mais le prix du différentiel de taux que paie le vendeur à terme d'une devise à taux élevé.

**Techniques internes (item 2.5-03).**
- **Termaillage** : avancer la remontée du dividende, puisque la filiale dispose déjà de la trésorerie, permet de convertir dès aujourd'hui au comptant (17 400 000 / 6,2000 = 2 806 452 € pour le dividende) ; la limite tient aux règles locales de distribution et à la trésorerie laissée à la filiale.
- **Facturation en euros** de la supervision : le risque de change passe à ESPALVÈRE Brasil ; il reste donc dans le groupe et les montants sont faibles (1 800 000 BRL).
- **Compensation** des factures entre les deux sociétés : un seul règlement du solde, moins de conversions et de frais ; mais la position nette du groupe n'est pas réduite, puisqu'elle est déjà calculée sur le solde.
- **Paiement en reals par la filiale** de pièces achetées au Brésil pour les centrales françaises : il emploie des reals du groupe à des dépenses en reals (couverture naturelle), dans la limite de ces achats.
Ces techniques sont peu coûteuses mais partielles : le dividende, l'essentiel de la position, demande une couverture externe s'il n'est pas avancé.

**Vente à terme ou option (items 2.5-04 et 2.5-05).** Prime de l'option de vente de reals : 1,60 % × 18 600 000 / 6,2000 = **48 000 €**. L'option donne le droit de vendre les reals au cours de 6,4000 BRL pour 1 EUR ; elle est exercée si le cours du 28 décembre dépasse 6,4000 (real déprécié). Au comptant du jour (6,2000), vendre au prix d'exercice serait moins favorable que vendre au comptant : valeur intrinsèque **nulle**, valeur temps **48 000 €**.

| Montant reçu en euros pour 18 600 000 BRL | Cours de 5,9000 | Cours de 7,0000 |
|---|---:|---:|
| Sans couverture : montant / cours | **3 152 542** | **2 657 143** |
| Vente à terme à 6,4571 | **2 880 550** | **2 880 550** |
| Option : exercice ? | non, au cours de 5,9000 | oui, au prix de 6,4000 |
| Option : montant − prime | 3 152 542 − 48 000 = **3 104 542** | 2 906 250 − 48 000 = **2 858 250** |
| Écart option − terme | + 223 992 | − 22 300 |

Si le real se déprécie, la vente à terme est la meilleure couverture (2 880 550 €) ; l'option garantit au moins 2 858 250 €, contre 2 657 143 € sans couverture. Si le real s'apprécie, l'option, abandonnée, laisse profiter de la hausse : 3 104 542 €. Les deux couvertures se valent lorsque le cours du 28 décembre rend le montant de l'option non exercée égal à celui du terme : 18 600 000 / (2 880 550 + 48 000) = **6,3513**. Au-dessous de ce cours (real plus fort), l'option est préférable. Recommandation possible : avancer la remontée du dividende si les règles locales le permettent ; sinon **vendre à terme** le solde, sans prime et pour un montant certain, en acceptant le coût du déport ; l'option se justifierait si la direction anticipait une appréciation du real et acceptait la prime de 48 000 €.

**Réponses tolérées** : cours à terme de 6,457058 utilisé sans arrondi (2 880 569 €) ; « report de l'euro » ou « déport du real » si le sens est expliqué ; recommandation de l'option si l'anticipation d'appréciation du real est argumentée.

**Erreurs fréquentes**
- Inverser le sens de la cotation : au certain, une hausse du cours est une dépréciation du real (`JUR-T03`).
- Qualifier la position de courte parce qu'ESPALVÈRE SA paie aussi des reals, sans faire le solde.
- Ajouter la prime au montant reçu au lieu de la retrancher (`JUR-T04`).
- Présenter le déport comme une perte de change.

**Références** : F07 § 3.1 (position, cotation), § 3.2 (techniques internes) et § 3.3 (parité des taux, report et déport, options de change, valeur intrinsèque et valeur temps, grille de choix) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].

---

### 2.6 Les actifs dédiés à la remise en état des sites (4 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Rentabilités moyennes : S **8,00 %**, T **5,00 %**, M **9,00 %** ; variances sur n − 1 : S 576 / 4 = 144, T 64 / 4 = 16, M 400 / 4 = 100 (%²) ; écarts-types : S **12,00 %**, T **4,00 %**, M **10,00 %** | 0,5 |
| 2.6-02 | Covariances avec le marché : S 288 / 4 = 72, T 56 / 4 = 14 (%²) ; bêtas : S 72 / 100 = **0,72**, T 14 / 100 = **0,14** ; interprétation : deux titres moins sensibles que le marché, le fonds presque insensible | 0,5 |
| 2.6-03 | Primes historiques : S 8,00 − 4,00 = **4,00 points**, T **1,00 point** ; primes exigées par le MEDAF : S 0,72 × 5 = **3,60 points** (rentabilité exigée 7,60 %), T 0,14 × 5 = **0,70 point** (4,70 %) ; les deux titres ont rapporté un peu plus que le MEDAF (0,40 et 0,30 point) sur cinq ans, période courte ; la rentabilité exigée croît avec le risque systématique, seul rémunéré | 0,5 |
| 2.6-04 | Variance systématique = bêta² × 100 : S 0,72² × 100 = **51,84**, soit **36,00 %** de la variance ; spécifique **92,16** (**64,00 %**, écart-type 9,60 %) ; T 0,14² × 100 = **1,96**, soit **12,25 %** ; spécifique **14,04** (**87,75 %**, écart-type 3,75 %) | 0,5 |
| 2.6-05 | Risque systématique (de marché, non diversifiable, mesuré par le bêta, rémunéré) et risque spécifique (propre au titre, diversifiable, non rémunéré par le marché) ; l'essentiel du risque de l'action CLARVONNE est spécifique (contrats, collectivités, événements propres) : une seule action concentre ce risque ; le risque du fonds est surtout un risque de taux, risque de marché que le bêta calculé sur l'indice des actions ne mesure pas : sa part « spécifique » de 87,75 % ne signifie pas qu'il se diversifie ; conséquences : diversifier (fonds d'actions plutôt qu'une ligne), choisir des actifs dont l'échéance correspond aux dépenses de 2033-2040 | 0,5 |
| 2.6-06 | Portefeuille de 1,80 M€ d'actions et 4,20 M€ de parts : rentabilité 0,30 × 8,00 + 0,70 × 5,00 = **5,90 %** (0,354 M€ par an) ; variance 0,09 × 144 + 0,49 × 16 + 2 × 0,30 × 0,70 × 0,25 × 12 × 4 = 25,84 (%²), écart-type **5,08 %** ; bêta 0,30 × 0,72 + 0,70 × 0,14 = **0,31** | 0,5 |
| 2.6-07 | Ratios de Sharpe : S (8 − 4) / 12 = **0,33**, T (5 − 4) / 4 = **0,25**, portefeuille (5,90 − 4,00) / 5,08 = **0,37**, marché (9 − 4) / 10 = **0,50** ; ratios de Treynor : S 4 / 0,72 = **5,56**, T 1 / 0,14 = **7,14**, portefeuille 1,90 / 0,314 = **6,05**, marché **5,00** | 0,5 |
| 2.6-08 | Appréciation : la diversification améliore le ratio de Sharpe des deux titres (écart-type de 5,08 % contre 6,40 % avec une corrélation de 1), mais le portefeuille reste moins bien rémunéré par unité de risque total que le marché ; le ratio de Treynor, supérieur à celui du marché, n'est pertinent que pour un portefeuille diversifié, ce que n'est pas un portefeuille de deux titres ; au regard de l'objet des actifs dédiés (dépenses certaines de 2033 à 2040, provision à couvrir) : part d'actions limitée et diversifiée, obligations d'échéances adaptées, prudence et liquidité ; proposition acceptable sous ces réserves | 0,5 |

**Rentabilités, écarts-types et bêtas (items 2.6-01 et 2.6-02, %).**

| Année | S | T | M | Écart de S | Écart de T | Écart de M |
|---|---:|---:|---:|---:|---:|---:|
| 2022 | − 4 | − 1 | − 5 | − 12 | − 6 | − 14 |
| 2023 | 20 | 3 | 23 | + 12 | − 2 | + 14 |
| 2024 | 20 | 7 | 7 | + 12 | + 2 | − 2 |
| 2025 | − 4 | 7 | 11 | − 12 | + 2 | + 2 |
| 2026 | 8 | 9 | 9 | 0 | + 4 | 0 |
| Moyenne | **8,00** | **5,00** | **9,00** | | | |

Sommes des carrés des écarts : S 4 × 144 = 576, T 36 + 4 + 4 + 4 + 16 = 64, M 196 + 196 + 4 + 4 = 400 ; variances sur n − 1 = 4 : 144, 16 et 100 ; écarts-types **12,00 %**, **4,00 %** et **10,00 %**. Sommes des produits des écarts avec M : S 168 + 168 − 24 − 24 + 0 = 288, T 84 − 28 − 4 + 4 + 0 = 56 ; covariances 72 et 14 ; bêtas **0,72** et **0,14**. L'action CLARVONNE, dont les recettes reposent sur des contrats longs avec des collectivités, réagit moins que le marché ; le fonds obligataire y est presque insensible.

**Primes de risque (item 2.6-03).** La prime de risque historique est l'excès de rentabilité moyenne sur le taux sans risque : **4,00 points** pour S, **1,00 point** pour T. Selon le MEDAF (Sharpe, 1964), le marché ne rémunère que le risque systématique : prime exigée = bêta × 5,0 %, soit **3,60 points** pour S (rentabilité exigée 7,60 %) et **0,70 point** pour T (4,70 %). Les deux titres ont rapporté un peu plus que ce qu'exige le MEDAF (0,40 et 0,30 point), mais sur cinq années seulement : rien ne garantit que cet écart se maintienne. La rentabilité exigée croît avec l'incertitude : l'action, plus risquée, doit rapporter davantage que le fonds.

**Risque systématique et risque spécifique (items 2.6-04 et 2.6-05, %²).**

| Titre | Variance | Systématique : bêta² × 100 | Part | Spécifique | Part | Écart-type spécifique |
|---|---:|---:|---:|---:|---:|---:|
| S | 144 | 0,72² × 100 = **51,84** | **36,00 %** | **92,16** | **64,00 %** | 9,60 % |
| T | 16 | 0,14² × 100 = **1,96** | **12,25 %** | **14,04** | **87,75 %** | 3,75 % |

Le risque **systématique** vient des facteurs qui touchent toutes les entreprises (conjoncture, taux, inflation) ; mesuré par le bêta, il ne peut pas être éliminé par la diversification et c'est le seul que le marché rémunère. Le risque **spécifique** est propre au titre (pour CLARVONNE : perte ou renouvellement d'un contrat de collectivité, incident sur un réseau d'eau, gestion de l'entreprise) ; il disparaît en grande partie dans un portefeuille diversifié. Les deux tiers du risque de l'action CLARVONNE sont spécifiques : une seule ligne d'actions fait porter aux actifs dédiés un risque que rien ne rémunère. Le risque du fonds, faible, est surtout un risque de taux : c'est un risque de marché, que le bêta calculé sur l'indice des actions ne mesure pas ; la part « spécifique » de 87,75 % ne signifie donc pas qu'il se diversifie entre obligations. Conséquences pour ESPALVÈRE Concessions : préférer, pour la part en actions, un fonds diversifié à une ligne unique, et choisir des obligations dont l'échéance correspond aux dépenses de remise en état de 2033 à 2040.

**Portefeuille proposé (items 2.6-06 et 2.6-07).** Montants : 30 % × 6,00 = **1,80 M€** d'actions et **4,20 M€** de parts.
- Rentabilité : 0,30 × 8,00 % + 0,70 × 5,00 % = **5,90 %**, soit 0,354 M€ par an.
- Variance : 0,30² × 12² + 0,70² × 4² + 2 × 0,30 × 0,70 × 0,25 × 12 × 4 = 12,96 + 7,84 + 5,04 = 25,84 (%²) ; écart-type **5,08 %**.
- Bêta : 0,30 × 0,72 + 0,70 × 0,14 = 0,216 + 0,098 = **0,31** (0,314).

| | S | T | Portefeuille | Marché |
|---|---:|---:|---:|---:|
| Rentabilité | 8,00 % | 5,00 % | 5,90 % | 9,00 % |
| Écart-type | 12,00 % | 4,00 % | 5,08 % | 10,00 % |
| Bêta | 0,72 | 0,14 | 0,31 | 1,00 |
| Sharpe : (rentabilité − 4,0 %) / écart-type | **0,33** | **0,25** | **0,37** | **0,50** |
| Treynor : (rentabilité − 4,0 %) / bêta | **5,56** | **7,14** | **6,05** | **5,00** |

**Appréciation (item 2.6-08).** La corrélation de 0,25 réduit le risque : avec une corrélation de 1, l'écart-type serait la moyenne pondérée 0,30 × 12 + 0,70 × 4 = 6,40 % ; il n'est que de 5,08 % (Markowitz, 1952). Le portefeuille rémunère donc mieux chaque point de risque total que chacun des deux titres (Sharpe de 0,37 contre 0,33 et 0,25), mais moins bien que le marché (0,50). Le ratio de Treynor (6,05) dépasse celui du marché (5,00), mais il ne mesure que le risque systématique et n'est pertinent que pour un portefeuille déjà diversifié : avec deux titres, le risque spécifique reste important, et le ratio de Sharpe est plus adapté. La proposition doit surtout être jugée au regard de l'objet des actifs : ils doivent permettre de payer des dépenses certaines, à des dates connues (échéances des concessions de 2033 à 2040), sans dépendre de la situation du groupe ; une perte en capital au moment des travaux serait à combler par le groupe. Une part de 30 % d'actions sur une seule ligne est discutable ; une part d'actions limitée et diversifiée, et des obligations d'échéances proches des dépenses, conviendraient mieux. La proposition est acceptable dans son principe (prédominance obligataire, horizon long), sous ces réserves.

**Réponses tolérées** : variances exprimées en décimales (0,0144 ; 0,0016 ; 0,01 ; 0,002584) ; risque du fonds présenté comme spécifique au regard du marché des actions, si la nature de risque de taux est relevée ; bêta du portefeuille de 0,314 et ratio de Treynor de 6,05 ou 0,0605, ou de 6,13 avec le bêta arrondi à 0,31 ; alpha de Jensen (0,40 et 0,30 point) cité en complément ; appréciation défavorable à la proposition si l'objet des actifs dédiés est discuté.

**Erreurs fréquentes**
- Calculer les variances sur n au lieu de n − 1, ou ne pas reprendre le coefficient de corrélation fourni (0,25).
- Diviser la covariance par l'écart-type du marché au lieu de sa variance pour le bêta.
- Répartir l'écart-type, au lieu de la variance, entre risque systématique et risque spécifique.
- Utiliser le bêta dans le ratio de Sharpe ou l'écart-type dans celui de Treynor ; faire la moyenne pondérée des écarts-types pour le portefeuille.
- Apprécier le portefeuille sans tenir compte de l'objet des actifs dédiés (`JUR-T13`).

**Références** : F10, lignes « Markowitz (1952) », « Sharpe (1964) » et « Treynor (1965) » [V programme] ; F07 § 4.2 (supports de placement) [S] ; programme 5.2.a, 5.2.b, 5.3.a et 5.3.c, guide p. 74-76 [V].
