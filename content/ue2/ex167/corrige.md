# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 167 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital (MEDAF et ratio de Sharpe), F06 marchés financiers, finance comportementale et innovations, F07 risques de taux et de change, trésorerie, climat et matières premières, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026) ; fiche commune `commun/fiches/sapin2_lcbft_mica.md` § 3.5 (financement participatif). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels avant et après impôt de l'emprunt et du financement participatif ; intérêts sans et avec centralisation, soldes nets et gain ; prix et valeurs de l'obligation ; rentabilités sur un an ; floor dans les deux scénarios, valeur intrinsèque et valeur temps ; position en rands, achat à terme et option d'achat ; risque systématique et spécifique, rentabilité, écart-type et ratio de Sharpe des deux répartitions ; barème, liste noire, hors-programme ; interpolations, coût des parts, structure financière, outil d'IA et paiements, placements de la réserve, swap receveur, comparaisons de change et café vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un décaissement après impôt erroné de l'emprunt repris dans l'interpolation, une dette financière nette erronée reprise dans l'EBITDA minimal, un solde net erroné repris dans le gain de la centralisation, un prix d'achat erroné de l'obligation repris dans la rentabilité sur un an, ou un cours à terme erroné repris dans la comparaison avec l'option).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Emprunt, parts des usagers ou financement participatif en prêt, structure financière et engagement, nouvel outil, théories du financement, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 2.2 Dépendance envers la banque coopérative ; différence avec une société cotée | `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle | 0,5 |
| 2.3 Outil de prévision par intelligence artificielle ; établissement de paiement et plateforme de financement participatif | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1,5 |
| 2.4 Centralisation ; placement de la réserve ; efficience | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement ; `5.1.c` Maîtriser les grands enseignements de l'efficience informationnelle des marchés (Fama, 1970) | 2,5 |
| 2.5 Obligation QUERMADIS : valeur et rentabilité sur un an ; floor ou swap receveur du taux fixe | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3,5 |
| 2.6 Rand sud-africain : position, cours à terme, techniques internes et paiement d'avance, achat à terme et option | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 2,5 |
| 2.7 Option d'achat sur le café vert | `6.4.a` Sensibiliser aux instruments de couverture des risques physiques et financiers liés au changement climatique et à la raréfaction des ressources naturelles | 1 |
| 2.8 Risque spécifique et systématique, corrélation, portefeuille de deux fonds | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 2 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 2.1-01 à 2.1-03 ; 7.2.b = 0,5 avec 2.1-04 ; 7.2.c = 1 avec 2.1-05 et 2.1-06 ; 7.2.d = 0,5 avec 2.1-07) ; 5.1 = 1 point (5.1.a = 0,5 avec 2.2-01 ; 5.1.c = 0,5 avec 2.4-05) ; 5.2 = 0,5 point (5.2.b avec 2.5-02) ; 5.3 = 2 points (5.3.a = 0,5 avec 2.8-01 ; 5.3.b = 0,5 avec 2.8-02 ; 5.3.c = 1 avec 2.8-03 et 2.8-04) ; 5.4 = 1,5 point (5.4.a = 0,5 avec 2.3-01 ; 5.4.b = 1 avec 2.3-02 et 2.3-03) ; 6.1 = 2 points (6.1.a = 1 avec 2.4-01 et 2.4-02 ; 6.1.b = 1 avec 2.4-03 et 2.4-04) ; 6.2 = 3 points (6.2.a = 0,5 avec 2.5-01 ; 6.2.b = 1,5 avec 2.5-03, 2.5-04 et 2.5-07 ; 6.2.c = 1 avec 2.5-05 et 2.5-06) ; 6.3 = 2,5 points (6.3.a = 0,5 avec 2.6-01 ; 6.3.b = 0,5 avec 2.6-02 ; 6.3.c = 0,5 avec 2.6-03 ; 6.3.d = 1 avec 2.6-04 et 2.6-05) ; 6.4 = 1 point (6.4.a avec 2.7-01 et 2.7-02). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les huit questions se traitent indépendamment les unes des autres ; les questions 2.7 et 2.8 arrivent en fin de dossier et ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les conditions de l'emprunt, de la campagne de parts, de la plateforme, des offres de l'éditeur et de TELVÉNIS, de la convention de trésorerie, des placements, de l'obligation, du floor, du swap, de l'option de change, de l'option sur le café et des fonds sont des faits d'énoncé : ni analyse de droit (règles des SCIC, agrément de la plateforme ou de l'établissement de paiement), ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendus (exclusions de 6.1 et 7.2). Les primes du floor et des options sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2, 6.3 et 6.4). Le coefficient de corrélation des deux fonds et les bêtas sont fournis (5.3.c) ; le portefeuille ne compte que deux fonds. Le coût des parts suit la convention de l'annexe 2.10 : aucun coût des capitaux propres par le MEDAF ni aucun CMPC n'est attendu. Le dossier finance le programme de 9,00 M€ au niveau de SAVOURNELLE SCIC SA, périmètre inchangé : ni la plateforme logistique, ni l'acquisition de la conserverie, ni les décisions de l'arrêté des comptes de 2026 ne sont attendues.

---

### 2.1 Emprunt, parts des usagers ou financement participatif, structure financière, nouvel outil, théories du financement (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | A : flux 0 = 7,50 − 0,0375 = **7,4625** avant impôt, 7,4625 + 25 % × 0,0375 = **7,4719** après impôt ; décaissements après impôt (amortissement 1,25 + intérêts × 0,75) : **1,4694 ; 1,4328 ; 1,3963 ; 1,3597 ; 1,3231 ; 1,2866** ; VAN **− 0,0099** à 3,00 % et **+ 0,1098** à 3,50 % (valeurs actuelles fournies) ; coût après impôt **3,04 %** (4,06 % avant impôt, fourni ; 2,93 % sans les frais) | 0,5 |
| 2.1-02 | B : 75 000 parts ; intérêt annuel 3,50 % × 1 500 000 = **52 500 €** ; montant net 1 500 000 − 60 000 + 15 000 = **1 455 000 €** ; coût des parts **3,61 %**, sans économie d'impôt sur l'intérêt (3,65 % si les frais ne sont pas déduits) | 0,5 |
| 2.1-03 | C : flux 0 = 1,50 − 0,06 = **1,44** avant impôt, **1,455** après impôt ; décaissements après impôt **0,0563** les années 1 à 4 et **1,5563** l'année 5 ; VAN **− 0,0283** à 4,00 % et **+ 0,0044** à 4,50 % ; coût après impôt **4,43 %** (5,95 % avant impôt, fourni ; 3,75 % sans la commission) ; commentaire : l'emprunt est le moins cher après impôt (intérêts déductibles, taux fixe de 3,90 %) ; les parts coûtent plus cher que l'emprunt après impôt parce que leur intérêt n'est pas déductible, mais moins cher avant impôt ; le financement participatif est le plus cher (taux de 5,00 % servi aux particuliers, commission de 4 % sur 5 ans) | 0,5 |
| 2.1-04 | Avant : DFN **1,00**, **0,31** fois l'EBITDA, **0,07** fois les capitaux propres ; solution 1 : DFN **10,04**, **3,14** et **0,72** ; solution 2 : DFN **8,59**, **2,68** et **0,55** (capitaux propres 15,50) ; solution 3 : DFN **10,09**, **3,15** et **0,72** ; engagement (≤ 3,00) **non respecté** en pro forma dans les solutions 1 et 3, **respecté** dans la solution 2 ; EBITDA minimal **3,35**, **2,86** et **3,36** M€ (pour le commentaire, non exigés : + 4,6 %, − 10,5 %, + 5,1 % par rapport à 3,20) ; seule la campagne de parts renforce les capitaux propres ; déterminants : marge faible, engagement bancaire, statut de SCIC | 0,5 |
| 2.1-05 | Financement participatif en prêt (programme 7.2.c) : prêt collecté auprès de clients et d'habitants par une plateforme agréée, sans sûreté ni garantie, in fine sur 5 ans (aucun remboursement avant l'année 5), hors du bilan de la banque ; avantages : diversifie les prêteurs, allège le besoin de crédit bancaire, fait connaître les nouveaux magasins et associe la communauté locale, rapide si la collecte réussit | 0,5 |
| 2.1-06 | Conditions et limites : collecte incertaine (seuil de 1,20 M€ en 60 jours), coût le plus élevé (4,43 % après impôt), commission prélevée d'avance, remboursement de 1,50 M€ en une fois l'année 5 (service de la dette 2,65 M€ cette année-là), dette qui compte dans l'engagement bancaire (3,15), données des prêteurs détenues par la plateforme, risque d'image en cas d'incident de paiement envers des clients ; comparaison : la campagne de parts associe les clients à la gouvernance et apporte des capitaux propres, la plateforme les fait seulement prêteurs | 0,5 |
| 2.1-07 | Financement hiérarchique (Myers et Majluf, 1984) : autofinancement (1,50 M€ de trésorerie, réserves impartageables), puis dette ; une SCIC ne peut pas émettre d'actions sur un marché, et ses parts ne sont pas soumises à l'asymétrie d'information d'une émission cotée (prix fixe de 20 €, pas de signal de surévaluation) ; théorie du compromis (Myers, 1977) : économie d'impôt sur les intérêts (argument de l'administrateur) contre coûts de difficultés financières (exigibilité de l'emprunt si l'engagement n'est pas tenu, marge d'EBITDA de 5 %) : l'endettement de la solution 1 dépasse ce que tolère la banque ; recommandation argumentée, par exemple la **solution 2**, campagne lancée tôt, avec un emprunt complémentaire si la collecte est inférieure à l'objectif | 0,5 |

**Coût actuariel de l'emprunt (item 2.1-01, M€).** Le coût est le taux qui égalise le montant obtenu à la date 0 et la valeur actuelle des décaissements après impôt (annexe 2.10). Taux fixe de 3,90 %, amortissement constant de 7,50 / 6 = 1,25 par an. Flux 0 : 7,50 − 0,0375 = 7,4625 avant impôt ; les frais, déductibles à la date 0, rapportent 0,0094 d'économie d'impôt : **7,4719** après impôt.

| Année | Capital dû en début d'année | Intérêts (3,90 %) | Annuité avant impôt | Décaissement après impôt : 1,25 + intérêts × 0,75 |
|---|---:|---:|---:|---:|
| 1 | 7,50 | 0,2925 | 1,5425 | **1,4694** |
| 2 | 6,25 | 0,2438 | 1,4938 | **1,4328** |
| 3 | 5,00 | 0,1950 | 1,4450 | **1,3963** |
| 4 | 3,75 | 0,1463 | 1,3963 | **1,3597** |
| 5 | 2,50 | 0,0975 | 1,3475 | **1,3231** |
| 6 | 1,25 | 0,0488 | 1,2988 | **1,2866** |

À 3,00 % : valeur actuelle fournie 7,4818, VAN = 7,4719 − 7,4818 = **− 0,0099** ; à 3,50 % : 7,3621, VAN = **+ 0,1098**. Coût après impôt = 3,00 % + 0,50 % × 0,0099 / (0,0099 + 0,1098) = **3,04 %**. Sans frais, le coût après impôt serait 3,90 % × 0,75 = 2,93 % ; les frais de 0,50 % ajoutent environ 0,11 point par an. Le coût est le même pour 6,00 M€.

**Coût des parts des usagers (item 2.1-02).** La campagne apporte 1 500 000 € (75 000 parts de 20 €). Les frais de 60 000 € sont déductibles : économie d'impôt de 15 000 €, montant net obtenu **1 455 000 €**. Les parts sont une ressource permanente (convention de l'annexe 2.10) : leur coût est l'intérêt annuel rapporté au montant net, comme pour une rente perpétuelle. Intérêt annuel : 3,50 % × 1 500 000 = **52 500 €**, non déductible. Coût = 52 500 / 1 455 000 = **3,61 %**, avant comme après impôt.

**Coût du financement participatif (item 2.1-03, M€).** Flux 0 : 1,50 − 0,06 = 1,44 avant impôt ; l'économie d'impôt sur la commission (0,015) donne **1,455** après impôt. Intérêts annuels : 1,50 × 5,00 % = 0,075, soit 0,0563 après impôt (0,05625) ; l'année 5, le remboursement de 1,50 s'y ajoute : **1,5563**.

| Taux | Valeur actuelle des décaissements après impôt | VAN (1,455 − valeur actuelle) |
|---|---:|---:|
| 4,00 % | 1,4833 (fournie) | **− 0,0283** |
| 4,50 % | 1,4506 (fournie ; 0,05625 × [1 − 1,045^−5] / 0,045 + 1,50 × 1,045^−5 ≈ 0,05625 × 4,3900 + 1,50 × 0,8025) | **+ 0,0044** |

Coût après impôt = 4,00 % + 0,50 % × 0,0283 / (0,0283 + 0,0044) = **4,43 %** (5,95 % avant impôt).

| Coût | A – Emprunt | B – Parts des usagers | C – Financement participatif |
|---|---:|---:|---:|
| Avant impôt | 4,06 % (fourni) | 3,65 % | 5,95 % (fourni) |
| Après impôt | **3,04 %** | **3,61 %** | **4,43 %** |

**Commentaire des écarts.** Après impôt, l'emprunt est le moins cher : son taux fixe de 3,90 % est déductible et ses frais sont faibles. Les parts coûtent plus cher que l'emprunt après impôt (3,61 % contre 3,04 %) parce que l'intérêt aux parts, prélevé sur les excédents, n'est pas déductible ; avant impôt, elles seraient moins chères (3,65 % contre 4,06 %). Ce coût reste faible pour une ressource propre : les associés n'ont aucun droit sur les réserves impartageables ni sur une plus-value, et l'intérêt est plafonné ; il n'est versé que si les excédents le permettent, ce qui fait des parts une ressource souple. Le financement participatif est le plus cher : le taux de 5,00 % doit attirer des particuliers qui prêtent sans garantie, et la commission de 4 % est amortie sur 5 ans seulement. Le coût ne dit rien des effets sur la structure financière (item 2.1-04).

**Structure financière (item 2.1-04, M€).** Pro forma au 31 décembre 2026, avec l'EBITDA de 2026 (3,20).

| Pro forma au 31/12/2026 | Avant | Solution 1 (A 7,50) | Solution 2 (B 1,50 + A 6,00) | Solution 3 (C 1,50 + A 6,00) |
|---|---:|---:|---:|---:|
| Dettes financières | 6,00 | 6,00 + 7,50 = **13,50** | 6,00 + 6,00 = **12,00** | 6,00 + 6,00 + 1,50 = **13,50** |
| Trésorerie | 5,00 | 5,00 − 1,50 − 0,0375 = **3,46** | 5,00 − 1,50 − 0,06 − 0,03 = **3,41** | 5,00 − 1,50 − 0,06 − 0,03 = **3,41** |
| Dette financière nette | **1,00** | **10,04** | **8,59** | **10,09** |
| Capitaux propres | 14,00 | 14,00 | 14,00 + 1,50 = **15,50** | 14,00 |
| DFN / EBITDA (seuil 3,00) | **0,31** | **3,14** (non respecté) | **2,68** (respecté) | **3,15** (non respecté) |
| DFN / capitaux propres | **0,07** | **0,72** | **0,55** | **0,72** |
| EBITDA minimal = DFN / 3,00 | — | **3,35** (+ 4,6 %) | **2,86** (− 10,5 %) | **3,36** (+ 5,1 %) |
| Pour le commentaire (non exigé) : service de la nouvelle ressource en année 1 | — | 1,25 + 0,2925 = 1,54 | 1,00 + 0,234 + 0,0525 = 1,29 | 1,00 + 0,234 + 0,075 = 1,31 ; année 5 : 2,65 |

Le programme fait passer la dette nette d'environ 0,3 à plus de 3 fois l'EBITDA dans les solutions 1 et 3 : l'engagement de la banque ne serait tenu que si l'EBITDA progressait d'environ 5 % dès 2027, avant que les nouveaux magasins aient atteint leur rythme. La campagne de parts est la seule solution qui renforce les capitaux propres : elle laisse une marge de 10,5 % de baisse de l'EBITDA. Le financement participatif ne change rien à la dette au regard de la banque : c'est un prêt. Les déterminants de la structure financière sont ici une marge d'EBITDA faible (5 % du chiffre d'affaires), l'exigence de la banque, l'absence d'accès au marché et des capitaux propres qui ne peuvent croître que par les excédents mis en réserve et les souscriptions de parts. Après la campagne, le capital passe à 6,30 M€ (315 000 parts) et les usagers en détiennent environ 51 % ; le collège des usagers garde 30 % des voix : la campagne ne modifie pas l'équilibre des pouvoirs.

**Le financement participatif en prêt comme nouvel outil (items 2.1-05 et 2.1-06).** Le programme range le financement participatif parmi les innovations du financement (programmes 5.4.a et 7.2.c) ; la plateforme est un prestataire agréé et la collecte reste sous le plafond de 5 M€ sur douze mois du règlement européen (fiche commune § 3.5), sans que ces règles soient à développer.
- **Avantages** : un financement direct par des particuliers, hors du bilan de la banque, qui allège le crédit demandé à la Banque coopérative CLARMOISE ; ni sûreté ni garantie ; remboursement in fine qui laisse cinq ans aux nouveaux magasins pour produire leurs flux ; campagne qui fait connaître les magasins et crée un lien avec les habitants ; collecte rapide (60 jours).
- **Conditions et limites** : collecte annulée sous 1,20 M€ ; coût le plus élevé (4,43 % après impôt), commission prélevée d'avance ; remboursement de 1,50 M€ en une seule fois l'année 5, à préparer ; dette qui compte dans l'engagement bancaire (3,15 fois l'EBITDA) ; relation avec 1 500 prêteurs gérée par la plateforme, qui conserve leurs données ; risque d'image si la SCIC avait du mal à payer des clients ; dépendance envers une plateforme qui peut disparaître.
- **Comparaison avec la campagne de parts** : les deux font appel aux clients ; mais les souscripteurs de parts deviennent associés, votent dans leur collège et apportent des capitaux propres, rémunérés seulement si les excédents le permettent, alors que les prêteurs restent des créanciers, sans voix, qui exigent un intérêt fixe et un remboursement. La campagne de parts est plus cohérente avec le projet coopératif, mais son résultat est incertain (60 % à 110 % de l'objectif) et chaque part peut être reprise au nominal, dans un délai de six mois, par l'associé qui se retire.

**Théories du financement et recommandation (item 2.1-07).** Le **financement hiérarchique** de Myers et Majluf (1984) décrit l'ordre suivi : l'autofinancement d'abord (1,50 M€ de trésorerie, accumulée grâce aux réserves impartageables), puis la dette. Dans une société cotée, l'émission d'actions vient en dernier, parce que les investisseurs y lisent le signe d'un cours surévalué. Une SCIC ne peut pas émettre d'actions ; ses parts sont souscrites au nominal de 20 €, sans prix de marché ni plus-value : la campagne n'a pas ce coût de signal, mais elle ne peut réunir que des montants limités auprès de clients engagés. La **théorie du compromis** (Myers, 1977) met en balance l'économie d'impôt sur les intérêts, qui rend la dette moins chère que les parts après impôt (argument de l'administrateur des soutiens), et les coûts de difficultés financières : avec une marge d'EBITDA de 5 %, une dette nette supérieure à 3 fois l'EBITDA exposerait la SCIC à l'exigibilité de l'emprunt. La théorie du signal par l'endettement (Ross, 1977) a peu de portée ici : la banque coopérative connaît le groupe de l'intérieur.

Recommandation possible : **la solution 2**, parce qu'elle est la seule qui respecte l'engagement de la banque, qu'elle renforce les capitaux propres et qu'elle répond au souhait des usagers ; son coût supplémentaire est modeste (1,50 M€ × (3,61 % − 3,04 %), soit environ 8 600 € par an). Il faut lancer la campagne dès septembre et prévoir avec la banque un complément d'emprunt si la collecte est inférieure à l'objectif. Le financement participatif peut être gardé en réserve pour une prochaine ouverture, quand l'endettement aura baissé.

**Réponses tolérées** : coûts de 3,0 %, 3,6 % et 4,4 % ; coûts obtenus à la calculatrice financière sans interpolation (3,04 %, 4,43 %) ; coût des parts de 3,50 % si le candidat ignore les frais en le signalant ; frais déduits de la trésorerie ignorés dans la situation pro forma (DFN 10,00, 8,50 et 10,00) ; recommandation de la solution 1 si le candidat démontre que l'EBITDA de 2027 dépassera 3,35 M€ et si la banque accepte de ne tester l'engagement qu'à partir de 2028 ; mix des trois ressources, s'il est argumenté.

**Erreurs fréquentes**
- Appliquer une économie d'impôt à l'intérêt aux parts, ou calculer le coût des parts par le MEDAF alors qu'elles ne sont pas cotées (`JUR-T13`).
- Oublier l'économie d'impôt sur les frais ou sur la commission à la date 0 ; oublier le remboursement in fine de l'année 5 dans les flux de C (`JUR-T04`).
- Classer le prêt de la plateforme en capitaux propres dans la structure financière.
- Citer les théories sans les adapter à une SCIC qui ne peut pas émettre d'actions (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel, tableau d'emprunt à amortissement constant) [S] ; F07 § 4.2 (financements à moyen et long terme : coût, garanties, engagements) [S] ; F06 § 6 (plateformes de financement participatif) [S] et fiche commune `commun/fiches/sapin2_lcbft_mica.md` § 3.5 (règlement (UE) 2020/1503 : prestataires agréés, offres jusqu'à 5 000 000 EUR sur 12 mois) [V] ; F10, lignes « Myers et Majluf (1984) », « Myers (1977) » et « Ross (1977) » [V programme] ; programme 7.2.a à 7.2.d, guide p. 81-82 [V].

---

### 2.2 Dépendance envers la banque coopérative ; différence avec une société cotée (0,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | SAVOURNELLE ne peut pas faire appel au marché pour ses fonds propres : parts non cotées, remboursées au nominal, sans droit sur les réserves ni plus-value, intérêt plafonné : elles n'attirent pas d'investisseurs financiers ; ses capitaux propres ne croissent que par les excédents mis en réserve et les souscriptions d'associés ; sa taille et l'absence de notation l'écartent aussi du marché obligataire ; la banque coopérative, qui tient ses comptes et encaisse ses ventes, produit une information privée et lui accorde des crédits avec des garanties et des engagements : **financement intermédié** ; une société cotée peut émettre des actions ou des obligations auprès d'investisseurs (**financement direct**), avec les exigences d'information et le coût de marché correspondants ; réponse à l'administrateur : la bourse est incompatible avec le statut de SCIC | 0,5 |

**Pourquoi la banque ? (item 2.2-01).** Une société cotée peut lever des capitaux propres et des dettes directement auprès des investisseurs, en publiant une information régulière et en acceptant le prix du marché : c'est le **financement direct** (F06 § 1). SAVOURNELLE n'a pas cette possibilité pour ses fonds propres : ses parts ne sont ni cotées ni négociables, elles sont remboursées à leur valeur nominale, ne donnent aucun droit sur les réserves impartageables ni aucune plus-value, et leur intérêt est plafonné. Elles n'intéressent donc que des associés engagés (usagers, salariés, producteurs, collectivités, soutiens), et les capitaux propres ne progressent que par les excédents mis en réserve et les souscriptions. Avec 64 M€ de chiffre d'affaires, sans notation, la SCIC est aussi trop petite pour une émission obligataire. La Banque coopérative CLARMOISE, qui tient les comptes des trois sociétés et encaisse les paiements par carte, connaît ses flux au jour le jour : elle produit sur le groupe une information privée, prend des garanties (nantissement des fonds de commerce) et des engagements (rapport dette nette / EBITDA), et fixe ses conditions en conséquence. C'est le **financement intermédié**, adapté aux entreprises non cotées. La question de l'administrateur trouve là sa réponse : une introduction en bourse supposerait de quitter le statut de SCIC, au prix du principe « une personne, une voix » et des réserves impartageables.

**Réponses tolérées** : mention de l'asymétrie d'information (Akerlof, 1970) pour expliquer le rôle de la banque ; mention de la dépendance envers une banque principale (pouvoir de négociation, concentration des crédits) ; mention du financement participatif comme voie de financement direct accessible à une SCIC.

**Erreurs fréquentes**
- Proposer une augmentation de capital en bourse ou une émission d'actions de préférence, incompatibles avec le cas.
- Répondre en termes généraux sans utiliser les caractéristiques des parts sociales (`JUR-T13`).

**Références** : F06 § 1 (financement direct et indirect, choix selon la taille et la notation) [S] ; programme 5.1.a, guide p. 72 [V].

---

### 2.3 Outil de prévision par intelligence artificielle ; TELVÉNIS Paiements et SEMAVOLE (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Gain annoncé 25 % × 1 280 000 = **320 000 €** ; gain net annuel **248 000 €** (**200 000 €** la première année) ; baisse qui couvre l'abonnement **5,63 %** des pertes et invendus ; apports : commandes ajustées par magasin, moins de pertes, meilleure fraîcheur, prévision de trésorerie ; limites : gain annoncé ailleurs (biais de l'éditeur), données passées qui ne contiennent pas les quatre nouveaux magasins, boîte noire, biais des données (météo, ruptures passées), dépendance et hébergement, et surtout report du risque sur les producteurs associés si l'outil réduit les commandes, contraire à la charte | 0,5 |
| 2.3-02 | TELVÉNIS : commissions **150 000 €** avec la banque contre **109 600 €** (100 000 + 9 600) ; économie **40 400 €** par an ; apports : coût plus bas, données de ventes en temps réel ; nouvel acteur non bancaire qui se spécialise sur un service rentable de la banque (le paiement) ; SEMAVOLE : intermédiaire de financement direct entre la SCIC et des particuliers | 0,5 |
| 2.3-03 | Risques et dépendance : exclusivité de trois ans, continuité du service dans 28 magasins, cybersécurité, fonds sur un compte de paiement qui ne rapporte rien, ne peut être débiteur et doit être viré chaque jour ; données des clients détenues par TELVÉNIS et SEMAVOLE ; place face à la banque : ces acteurs prennent des activités sans porter le crédit, et la Banque coopérative CLARMOISE perdrait la vue des flux qui fonde son appréciation du risque, au moment où la SCIC lui demande un emprunt ; conclusion argumentée (négocier la commission avec la banque, ou n'accepter qu'après l'accord de financement) | 0,5 |

**Outil de prévision par intelligence artificielle (item 2.3-01, euros).**

| Outil d'IA | Montant |
|---|---:|
| Gain annoncé : 25 % × 1 280 000 | **320 000** |
| Abonnement | − 72 000 |
| **Gain net annuel annoncé** | **248 000** |
| Mise en place (première année) | − 48 000 |
| Gain net de la première année | **200 000** |
| Baisse des pertes qui couvre l'abonnement : 72 000 / 1 280 000 | **5,63 %** |
| Pour le commentaire (non exigé) : gain net si la baisse n'est que de 10 % | 56 000 |

L'outil apprend sur les ventes passées de chaque magasin, la météo et le calendrier pour ajuster chaque jour les commandes : il peut réduire les pertes, améliorer la fraîcheur et donner une prévision de trésorerie plus fine. Le gain annoncé est toutefois celui de l'éditeur, mesuré chez d'autres distributeurs : il faut l'éprouver sur quelques magasins avant de le généraliser (l'abonnement est couvert dès une baisse de 5,63 %). Les données passées ne comprennent ni les quatre nouveaux magasins ni des années climatiques extrêmes ; elles reproduisent les ruptures passées comme si elles traduisaient une demande faible (biais des données). L'outil ne justifie pas ses prévisions, ce qui rend difficile le contrôle par les responsables de rayon, et il serait hébergé par l'éditeur (dépendance, sécurité des données). Surtout, réduire les commandes dès qu'une journée pluvieuse est prévue reporterait les pertes sur les producteurs associés, que la charte engage la SCIC à soutenir (remarque du responsable des achats) : l'outil doit servir la planification avec eux, pas transférer le risque (performance durable, `JUR-T05`).

**Les nouveaux acteurs (items 2.3-02 et 2.3-03, euros).**

| Commissions sur 50 000 000 € d'encaissements par carte | Montant |
|---|---:|
| Banque coopérative CLARMOISE : 0,30 % | **150 000** |
| TELVÉNIS : 0,20 % + 9 600 | **109 600** |
| **Économie annuelle** | **40 400** |

TELVÉNIS est un établissement de paiement : il ne reçoit pas de dépôts et son offre ne comporte aucun crédit ; il se spécialise sur un service que la banque vend aujourd'hui avec le reste de la relation. Il apporte un coût plus bas et un tableau de bord des ventes en temps réel. En contrepartie, la SCIC s'engagerait pour trois ans sur un service vital : une panne des terminaux bloquerait les 28 magasins ; les fonds encaissés transiteraient par un compte de paiement qui ne rapporte rien, ne peut être débiteur et devrait être vidé chaque jour vers la banque ; TELVÉNIS conserverait les données de paiement des clients. SEMAVOLE joue un autre rôle de nouvel acteur : elle met en relation la SCIC et des particuliers prêteurs, sans porter elle-même le risque (question 2.1). Ces acteurs concurrencent la banque sur des activités rentables, mais pas sur son métier de prêteur. Or la Banque coopérative CLARMOISE apprécie le risque de ses clients à partir des flux qui passent sur leurs comptes : lui retirer les encaissements des magasins, c'est réduire l'information qui fonde son crédit, au moment où la SCIC lui demande 6,00 à 7,50 M€. L'économie de 40 400 € par an peut servir à négocier la commission de la banque ; l'offre de TELVÉNIS ne devrait être acceptée qu'après l'accord sur le financement, et avec une clause de sortie en cas de panne.

**Réponses tolérées** : mention du cadre européen de l'intelligence artificielle, sans développement ; gain net présenté sur trois ans ; mention des crypto-actifs ou de la blockchain, si elle reste reliée au cas.

**Erreurs fréquentes**
- Reprendre le gain annoncé par l'éditeur sans le discuter (`JUR-T13`).
- Croire que l'établissement de paiement peut remplacer la banque pour le financement du programme.

**Références** : F06 § 6 (fintechs, plateformes de financement participatif, IA en finance : biais, opacité, dépendance) [S] ; programme 5.4.a et 5.4.b, l. 599-604 [V] ; `JUR-M02`.

---

### 2.4 Centralisation, placement de la réserve, efficience (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Sans centralisation : SAVOURNELLE Logistique **− 46 947 €**, SAVOURNELLE Cuisine **− 9 310 €**, SCIC − 158 € (fourni), total **− 56 415 €** ; soldes nets **+ 100 000**, **+ 1 500 000**, **− 1 800 000**, **0** ; intérêts du compte centralisateur **− 13 478 €**, frais **6 000 €**, soit **− 19 478 €** ; gain **36 937 €** par an | 0,5 |
| 2.4-02 | Centralisation physique : les excédents des magasins financent les besoins de Logistique et de Cuisine au lieu de rester rémunérés à 0,50 % pendant que les filiales paient 5,60 % et 6,20 % ; conditions : convention de trésorerie (rémunération des avances aux conditions de marché), accord et systèmes de la banque ; limites : autonomie des filiales (crainte du président de Logistique : les magasins « paient » pour les camions, d'où l'intérêt d'une rémunération des avances), dépendance envers une seule banque, frais fixes, gain surtout au second semestre 2027, quand les excédents des magasins couvrent les découverts des filiales (environ 24 000 €), et faible au 1er trimestre 2028, où le solde net reste débiteur (environ 4 000 €) | 0,5 |
| 2.4-03 | Intérêts sur deux ans : compte sur livret **45 000 €** (1 500 000 €) et **15 000 €** (500 000 €) ; compte à terme **81 000 €** ; fonds monétaire **66 000 €** (attendu) et **22 000 €** sur 500 000 € ; proposition : 500 000 € en fonds monétaire (ou sur le livret) et 1 500 000 € en compte à terme de deux ans, soit **103 000 €** (96 000 € avec le livret) | 0,5 |
| 2.4-04 | Justification : la part disponible à tout moment exige un support liquide et sans perte (livret, fonds monétaire à faible variation) ; les 1 500 000 € à deux ans vont sur un support garanti dont l'échéance correspond à l'horizon (compte à terme) ; un retrait anticipé ferait perdre l'essentiel des intérêts (15 000 € au lieu de 40 500 € la première année) ; l'obligation QUERMADIS, le placement à taux variable couvert et les fonds rapportent plus mais exposent à un risque de prix ou de contrepartie (questions 2.5 et 2.8) ; la charte de la coopérative oriente vers des supports responsables | 0,5 |
| 2.4-05 | Efficience (Fama, 1970) : sur un marché efficient au sens semi-fort, les cours reflètent déjà l'information publique (un cours qui a baissé intègre les mauvaises nouvelles) : choisir des actions à partir d'informations publiques ne permet pas de battre durablement le marché ; la performance d'une année peut tenir au hasard ou à un risque plus élevé ; coûts de transaction, temps du trésorier, risque spécifique non rémunéré de dix actions, réserve qui doit rester disponible ; lecture comportementale possible (excès de confiance) ; réponse : refuser, ou se limiter à un fonds diversifié | 0,5 |

**Intérêts sans centralisation (item 2.4-01, euros ; intérêts = solde × taux × jours / 360).**

| Trimestre (jours) | SAVOURNELLE Logistique | SAVOURNELLE Cuisine | Solde net du groupe | Compte centralisateur (4,40 % ou 1,60 %) |
|---|---:|---:|---:|---:|
| 3e trim. 2027 (92) | − 900 000 × 5,60 % → − 12 880,00 | − 200 000 × 6,20 % → − 3 168,89 | + 100 000 | + 408,89 |
| 4e trim. 2027 (92) | − 600 000 × 5,60 % → − 8 586,67 | + 100 000 × 0,50 % → + 127,78 | + 1 500 000 | + 6 133,33 |
| 1er trim. 2028 (91) | − 1 100 000 × 5,60 % → − 15 571,11 | − 300 000 × 6,20 % → − 4 701,67 | − 1 800 000 | − 20 020,00 |
| 2e trim. 2028 (91) | − 700 000 × 5,60 % → − 9 908,89 | − 100 000 × 6,20 % → − 1 567,22 | 0 | 0 |
| **Total** | **− 46 947** | **− 9 310** | | **− 13 478** |

Intérêts nets sans centralisation du groupe : − 158 − 46 947 − 9 310 = **− 56 415 €**. Avec la centralisation : − 13 478 − 4 × 1 500 = **− 19 478 €**. Gain = − 19 478 − (− 56 415) = **36 937 €** par an. Les soldes nets sont ceux de la somme des trois sociétés (par exemple au 3e trimestre 2027 : 1 200 000 − 900 000 − 200 000 = 100 000).

**Conditions et limites (item 2.4-02).** La centralisation physique fait remonter chaque soir les soldes des filiales sur le compte de la SCIC : les excédents des magasins, qui encaissent au comptant, financent les découverts de Logistique et de Cuisine, au lieu d'être rémunérés à 0,50 % pendant que les filiales paient 5,60 % et 6,20 %. Elle suppose une convention de trésorerie qui rémunère les avances internes aux conditions du marché, l'accord de la banque et des outils de suivi. Ses limites : les filiales perdent la maîtrise de leur trésorerie (crainte du président de Logistique, à laquelle répond la rémunération des avances : ce sont les camions qui paient un intérêt aux magasins, et non l'inverse) ; le gain vient surtout du second semestre 2027 (13 424 € et 10 537 €), quand les excédents des magasins couvrent les découverts des filiales ; au premier trimestre 2028, le solde net du groupe reste débiteur de 1 800 000 € et le gain tombe à 4 011 € (8 965 € au deuxième trimestre) : la centralisation réduit le coût des découverts, elle ne les supprime pas ; la centralisation accroît la dépendance envers la Banque coopérative CLARMOISE ; les frais fixes (6 000 €) seraient mal couverts si les soldes se compensaient moins. Une centralisation notionnelle, sans virement, serait une autre solution (F07 § 4.1).

**Placement de la réserve (items 2.4-03 et 2.4-04, euros ; intérêts sur deux ans = montant × taux × 2).**

| Support | 1 500 000 € | 500 000 € | Risque et liquidité |
|---|---:|---:|---|
| Compte sur livret (1,50 %) | 45 000 | **15 000** | capital garanti, disponible |
| Compte à terme de deux ans (2,70 %) | **81 000** | 27 000 | capital garanti, intérêts réduits à 1,00 % en cas de retrait anticipé |
| Fonds CLARMOISE Monétaire (2,20 % attendus) | 66 000 | **22 000** | non garanti, faibles variations, rachat quotidien |
| **Proposition** : 500 000 € en fonds monétaire + 1 500 000 € en compte à terme | | | **103 000** (96 000 avec le livret) |

La réserve répond à deux besoins. Les 500 000 € qui doivent pouvoir être retirés à tout moment, sans perte, vont sur un support liquide : le fonds monétaire, dont la valeur varie peu, rapporte davantage que le livret ; le livret, garanti, convient si le conseil refuse toute variation. Les 1 500 000 € qui ne serviront pas avant deux ans vont sur le compte à terme de deux ans, garanti et dont l'échéance correspond à l'horizon : en le rompant au bout d'un an, la SCIC ne toucherait que 15 000 € au lieu de 40 500 €, d'où la séparation des deux poches. L'obligation QUERMADIS (3,20 %), le compte à taux variable couvert (question 2.5) ou les fonds (question 2.8) rapporteraient davantage, mais au prix d'un risque de taux, d'émetteur ou de marché qui doit être comparé à la contrainte de « perte non significative » à deux ans. Tous les supports doivent aussi respecter la charte de la coopérative.

**Efficience et proposition du trésorier (item 2.4-05).** Selon Fama (1970), un marché est efficient quand les prix reflètent l'information disponible ; au sens semi-fort, toute l'information publique est déjà dans les cours. M. ESCAUBRAN veut acheter des actions « dont le cours a baissé » parce que « les bonnes nouvelles ne sont pas encore dans les prix » : si le marché des grandes sociétés européennes, très suivi, est efficient, ces cours ont déjà intégré les informations publiques, et rien ne permet d'anticiper un rebond ; il ne pourrait battre durablement le marché qu'avec une information privée, qu'il n'a pas. Une année de surperformance de six points ne prouve rien : elle peut venir du hasard ou d'un risque plus élevé. La stratégie coûterait des frais de transaction et du temps, concentrerait la réserve sur dix titres (risque spécifique, question 2.8) et exposerait à une perte une somme qui doit rester disponible. La finance comportementale y verrait un excès de confiance et un ancrage sur les cours passés (Kahneman et Tversky). Réponse : ne pas confier la réserve à une sélection de titres ; si le conseil veut des actions, un fonds diversifié et responsable, pour une part limitée.

**Réponses tolérées** : intérêts calculés à l'euro près sans arrondir les intérêts trimestriels ; total sans centralisation de − 56 414 € ; proposition qui place la poche liquide sur le livret ; proposition qui inclut l'obligation QUERMADIS pour une part, si le risque de revente est discuté ; mention des limites de l'efficience (anomalies, bulles).

**Erreurs fréquentes**
- Appliquer les conditions du compte centralisateur aux soldes de chaque société au lieu du solde net ; oublier les frais (`JUR-T04`).
- Placer toute la réserve sur un support bloqué deux ans, sans tenir compte des 500 000 € disponibles à tout moment.
- Confondre efficience et prévisibilité des cours ; attribuer la finance comportementale à Fama.

**Références** : F07 § 4.1 (centralisation physique et notionnelle, conditions et limites) et § 4.2 (supports de placement, horizon, rendement et risque) [S] ; F06 § 3 (efficience, formes, implications pour le directeur financier) [S, V guide p. 73] ; F10, lignes « Fama (1970) » [V programme] ; programme 6.1.a, 6.1.b et 5.1.c, guide p. 73 et p. 77 [V].

---

### 2.5 Obligation QUERMADIS ; floor ou swap receveur du taux fixe (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Prix au taux de 3,20 % : **100,85 €** pour 100 € (1 008 500 € pour 1 000 000 € de nominal) ; à 2,20 % : **103,73** (+ 2,86 %) ; à 4,20 % : **98,06** (− 2,77 %) ; relation inverse entre la valeur et le taux : l'obligation à taux fixe expose à un risque de prix (perte si la SCIC doit revendre après une hausse des taux), le placement à taux variable à un risque sur les intérêts | 0,5 |
| 2.5-02 | Prix au 30 septembre 2028 (deux coupons restants) : **100,96** à 3,00 % et **98,13** à 4,50 % ; rentabilité sur un an **3,58 %** (rendement du coupon 3,47 % + plus-value 0,11 %) ou **0,77 %** (3,47 % − moins-value 2,70 %) ; la rentabilité dépend du taux à la date de revente | 0,5 |
| 2.5-03 | Floor : intérêts du trimestre **7 583 €** (Euribor 1,80 %) ou **12 892 €** (3,20 %) ; versement du floor **3 602 €** ou **0** ; prime **1 327 €** ; produit net **9 858 €** ou **11 565 €** ; taux effectif **2,60 %** ou **3,05 %** (sans couverture 2,00 % ou 3,40 %) ; taux minimal garanti 2,60 % | 0,5 |
| 2.5-04 | Swap receveur : différentiel **+ 2 844 €** (reçu, Euribor 1,80 %) ou **− 2 465 €** (versé, 3,20 %) ; produit net **10 427 €** dans les deux cas ; taux effectif **2,75 %** (2,55 % + 0,20 point) | 0,5 |
| 2.5-05 | Prime du floor du trimestre **1 327 €** = valeur intrinsèque **569 €** (le floor à 2,75 % verserait 1 500 000 × 0,15 % × 91 / 360 avec l'Euribor actuel de 2,60 %) + valeur temps **758 €** (possibilité que l'Euribor baisse davantage d'ici la fin du trimestre) ; option dans la monnaie | 0,5 |
| 2.5-06 | Comparaison : floor = option de gré à gré, asymétrique (plancher de 2,60 % et profit d'une hausse), prime payée dans tous les cas ; swap = instrument ferme, sans prime, qui fixe 2,75 % et fait renoncer à la hausse ; Euribor d'indifférence **2,90 %** (2,90 + 0,20 − 0,35 = 2,75) : le swap rapporte plus sous 2,90 %, le floor au-dessus ; options sur contrats à terme Euribor d'un marché organisé : standardisées, liquides, avec dépôt de garantie et appels de marge, mais montants et dates imparfaitement adaptés à 1 500 000 € | 0,5 |
| 2.5-07 | Conclusion argumentée : si la SCIC veut un revenu certain pour la réserve, le swap (2,75 %, un peu plus que le compte à terme fixe de 2,70 %, au prix d'un risque de contrepartie et d'une documentation) ; si elle croit à une remontée des taux, le floor (2,60 % au minimum) ; les deux couvrent le revenu, pas le capital, déjà garanti ; le choix dépend aussi du scénario de taux de la banque | 0,5 |

**Valeur de l'obligation (item 2.5-01, pour 100 € de nominal).** Prix = valeur actuelle, au taux du marché, des trois coupons de 3,50 et du remboursement de 100.

| Taux du marché | Calcul | Prix | Variation |
|---|---|---:|---:|
| 3,20 % (achat) | 3,50 / 1,032 + 3,50 / 1,032² + 103,50 / 1,032³ | **100,85** | — |
| 2,20 % | mêmes flux actualisés à 2,20 % | **103,73** | + 2,86 % |
| 4,20 % | mêmes flux actualisés à 4,20 % | **98,06** | − 2,77 % |

Pour 1 000 000 € de nominal, la SCIC paierait 1 008 500 € ; la valeur passerait à 1 037 300 € ou à 980 600 €. Le prix d'une obligation à taux fixe varie en sens inverse des taux du marché : le coupon de 3,50 % vaut plus quand les taux baissent, moins quand ils montent. Pour la SCIC, c'est un risque de prix si elle doit revendre avant l'échéance de 2030, alors que son horizon est de deux ans ; à l'inverse, le compte à terme à taux variable garde sa valeur, mais ses intérêts suivent l'Euribor (risque sur le revenu).

**Rentabilité sur un an (item 2.5-02, pour 100 €).** Au 30 septembre 2028, après le coupon, il restera deux coupons.

| Taux du marché au 30/09/2028 | Prix au 30/09/2028 | Rentabilité : (3,50 + prix − 100,85) / 100,85 | Rendement du coupon : 3,50 / 100,85 | Plus ou moins-value |
|---|---:|---:|---:|---:|
| 3,00 % | **100,96** | **3,58 %** | 3,47 % | + 0,11 % |
| 4,50 % | **98,13** | **0,77 %** | 3,47 % | − 2,70 % |

Dans le scénario de la banque, l'obligation rapporterait 3,58 % sur un an, plus que le compte à terme (2,70 %) ; mais une hausse des taux à 4,50 % ramènerait la rentabilité à 0,77 % : la moins-value de 2,70 % absorbe presque tout le coupon. La rentabilité espérée d'une obligation revendue avant l'échéance dépend du taux du marché à la date de revente.

**Risque de taux du placement à taux variable (items 2.5-03 et 2.5-04, euros, trimestre de 91 jours).** La SCIC est ici **prêteuse à taux variable** : une baisse de l'Euribor réduit ses intérêts ; c'est la crainte de M. LEYMOREL.

| Euribor 3 mois du trimestre | 1,80 % | 3,20 % |
|---|---:|---:|
| Intérêts du placement : 1 500 000 × (Euribor + 0,20 point) × 91 / 360 | **7 583** | **12 892** |
| Taux effectif sans couverture | 2,00 % | 3,40 % |
| Floor : versement 1 500 000 × max (0 ; 2,75 % − Euribor) × 91 / 360 | **3 602** | **0** |
| Floor : prime 1 500 000 × 0,35 % × 91 / 360 | − 1 327 | − 1 327 |
| **Produit net avec le floor** | **9 858** | **11 565** |
| Taux effectif avec le floor | **2,60 %** | **3,05 %** |
| Swap : différentiel 1 500 000 × (2,55 % − Euribor) × 91 / 360 | **+ 2 844** | **− 2 465** |
| **Produit net avec le swap** | **10 427** | **10 427** |
| Taux effectif avec le swap | **2,75 %** | **2,75 %** |

**Décomposition de la prime du floor (item 2.5-05).** Prime du trimestre : 1 500 000 × 0,35 % × 91 / 360 = **1 327 €**. Avec l'Euribor d'aujourd'hui (2,60 %), le floor à 2,75 % verserait 1 500 000 × 0,15 % × 91 / 360 = **569 €** : c'est la **valeur intrinsèque** ; le floor est dans la monnaie. Le reste, **758 €**, est la **valeur temps** : elle rémunère la possibilité que l'Euribor baisse encore d'ici la fixation du taux.

**Comparaison et conclusion (items 2.5-06 et 2.5-07).** Le floor est une **option** de gré à gré : contre une prime payée dans tous les cas, il garantit un taux minimal de 2,75 + 0,20 − 0,35 = **2,60 %** et laisse profiter d'une hausse (3,05 % à 3,20 % d'Euribor). Le swap receveur du taux fixe est un instrument **ferme** : sans prime, il transforme le placement variable en placement à 2,55 + 0,20 = **2,75 %**, quel que soit l'Euribor, mais fait renoncer à une hausse. Les deux donnent le même revenu quand Euribor + 0,20 − 0,35 = 2,75 %, soit un Euribor de **2,90 %** : en dessous, le swap rapporte plus ; au-dessus, le floor. Les options sur les contrats à terme sur l'Euribor d'un marché organisé offriraient la même protection (achat de calls pour un placeur), standardisée et liquide, avec un dépôt de garantie, des appels de marge et des montants et des dates qui ne correspondent pas exactement aux 1 500 000 € ni aux trimestres du compte. Conclusion possible : si le conseil veut un revenu certain pour la réserve, le **swap**, qui fixe 2,75 %, légèrement plus que le compte à terme fixe de 2,70 %, au prix d'un contrat de gré à gré avec la banque (risque de contrepartie, documentation, sortie coûteuse) ; si la SCIC juge probable une remontée des taux au-delà de 2,90 %, le **floor**. Aucune des deux couvertures ne protège le capital, déjà garanti : elles ne portent que sur le revenu.

**Réponses tolérées** : prix calculés à la calculatrice financière (écart d'un centime) ; rentabilité calculée avec le prix non arrondi (3,58 % et 0,77 %) ; montants au centime ; taux d'indifférence présenté par l'égalité des produits nets ; mention de la duration de l'obligation, sans calcul ; conclusion en faveur du compte à terme fixe, si elle est argumentée.

**Erreurs fréquentes**
- Confondre la position de la SCIC avec celle d'un emprunteur (cap au lieu de floor, swap payeur au lieu de receveur).
- Oublier la marge de 0,20 point dans les intérêts du placement ou la prime dans le produit net du floor.
- Calculer la rentabilité sur un an sans le coupon, ou avec le prix de remboursement au lieu du prix de revente.
- Calculer une valeur de la prime par un modèle d'évaluation : la prime est donnée (exclusions de 6.2).

**Références** : F01 § 2 (actualisation) [S] ; F07 § 2.1 (exposition et relation valeur-taux), § 2.2 (swap de taux) et § 2.3 (floor, valeur intrinsèque et valeur temps, options sur contrats à terme), § 2.4 (grille de choix) [S] ; programme 6.2.a à 6.2.c et 5.2.b, guide p. 75 et p. 78 [V].

---

### 2.6 Rand sud-africain (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Position en rands au 1er octobre 2027 : **− 6 000 000 ZAR**, position **courte** et ouverte (décaissements sans encaissement) ; contre-valeur au comptant **300 000 €** à payer ; risque : **appréciation** du rand ; appréciation de 5 % : cours 20,0000 / 1,05 = **19,0476**, contre-valeur **315 000 €**, perte **15 000 €** | 0,5 |
| 2.6-02 | Cours à terme = 20,0000 × (1 + 7,40 % × 92 / 360) / (1 + 2,60 % × 92 / 360) = **20,2437** ; le rand cote en **déport** (il faut plus de rands pour un euro à terme : 2 437 points) ; achat à terme : 6 000 000 / 20,2437 = **296 389 €** | 0,5 |
| 2.6-03 | Techniques internes : facturation en euros (refusée par les coopératives), paiement d'avance ou escompte, termaillage, compensation (impossible : aucune recette en rands), diversification des fournisseurs ; garanties externes : peu adaptées à un importateur (assurance des organismes publics réservée aux exportateurs) : la couverture passe par la banque ; paiement d'avance du rooibos : 2 376 000 / 20 = **118 800 €**, soit **119 589 €** au 1er octobre avec les intérêts perdus, contre **118 555 €** par l'achat à terme : l'achat à terme est moins cher de **1 034 €** | 0,5 |
| 2.6-04 | Coût sans couverture **319 149 €** (18,80) ou **277 778 €** (21,60) ; achat à terme **296 389 €** dans les deux cas ; option : exercée à 18,80 → 297 030 + 6 000 = **303 030 €**, abandonnée à 21,60 → 277 778 + 6 000 = **283 778 €** | 0,5 |
| 2.6-05 | Prime **6 000 €** = valeur intrinsèque **2 970 €** (300 000 − 297 030) + valeur temps **3 030 €** ; cours d'indifférence 6 000 000 / (296 389 − 6 000) = **20,6619** ; l'option coûte 6 641 € de plus que le terme si le rand s'apprécie, 12 611 € de moins s'il se déprécie ; coût maximal 303 030 € ; recommandation argumentée (terme si la SCIC veut un coût certain, option si elle anticipe une baisse du rand au-delà de 20,66) | 0,5 |

**Position et cours à terme (items 2.6-01 et 2.6-02).** Les trois factures représentent 2 400 000 + 2 100 000 + 1 500 000 = 6 000 000 ZAR à payer le 1er octobre, sans aucune recette en rands : la position est **courte** (− 6 000 000 ZAR) et ouverte. Au comptant, elle vaut 6 000 000 / 20,0000 = **300 000 €**. La SCIC craint une **appréciation** du rand : avec une hausse de 5 % de sa valeur, le cours passe à 20,0000 / 1,05 = 19,0476 et les factures coûtent 315 000 €, soit **15 000 €** de plus.

Cours à terme à 92 jours (parité des taux d'intérêt, cotation au certain) : 20,0000 × (1 + 0,074 × 92 / 360) / (1 + 0,026 × 92 / 360) = 20,0000 × 1,018911 / 1,006644 = **20,2437**. Le taux du rand étant supérieur à celui de l'euro, il faut plus de rands pour un euro à terme qu'au comptant : le rand cote en **déport** (l'euro en report) de 2 437 points. Achat à terme : 6 000 000 / 20,2437 = **296 389 €**, soit 3 611 € de moins qu'au comptant : le déport joue en faveur de l'importateur.

**Techniques internes et garanties externes (item 2.6-03).** La facturation en euros supprimerait le risque, mais les coopératives la refusent : elles paient leurs producteurs en rands. La compensation est impossible : SAVOURNELLE ne vend rien en Afrique du Sud. Le termaillage (payer plus tôt ou plus tard) et la diversification des fournisseurs ou des monnaies de facturation restent possibles. Les garanties externes des organismes publics visent surtout les exportateurs : l'importateur se couvre auprès de sa banque (achat à terme, option). Le paiement d'avance proposé par la coopérative de rooibos : 2 400 000 × 0,99 / 20,0000 = **118 800 €** aujourd'hui, soit 118 800 × (1 + 0,026 × 92 / 360) = **119 589 €** au 1er octobre avec les intérêts perdus. L'achat à terme des mêmes 2 400 000 ZAR coûte 2 400 000 / 20,2437 = **118 555 €** : il est moins cher de **1 034 €**. L'escompte de 1 % ne compense pas le déport du rand (environ 1,2 % sur trois mois) augmenté des intérêts perdus ; le paiement d'avance aiderait toutefois la coopérative, ce qui peut compter pour une SCIC du commerce équitable.

**Comparaison de l'achat à terme et de l'option (items 2.6-04 et 2.6-05, euros).**

| Cours au comptant du 1er octobre 2027 | 18,8000 (appréciation du rand) | 21,6000 (dépréciation du rand) |
|---|---:|---:|
| Sans couverture : 6 000 000 / cours | **319 149** | **277 778** |
| Achat à terme à 20,2437 | **296 389** | **296 389** |
| Option : exercice ? | oui (18,80 < 20,20) | non |
| Option : 6 000 000 / cours retenu | 297 030 | 277 778 |
| **Option, prime comprise** | **303 030** | **283 778** |
| Écart option − achat à terme | + 6 641 | − 12 611 |

Prime de l'option : **6 000 €** ; valeur intrinsèque au cours du jour = 6 000 000 / 20,0000 − 6 000 000 / 20,2000 = 300 000 − 297 030 = **2 970 €** (l'option est dans la monnaie : acheter des rands à 20,20 est plus avantageux qu'au comptant de 20,00) ; valeur temps = **3 030 €**. Cours d'indifférence : l'option abandonnée coûte autant que le terme quand 6 000 000 / cours + 6 000 = 296 389, soit un cours de **20,6619** : au-delà (rand plus faible), l'option est préférable.

Recommandation possible : l'**achat à terme**, parce qu'il fixe le coût à 296 389 €, sans prime, et profite du déport du rand, pour des achats dont la SCIC connaît le montant et la date ; l'option plafonne le coût à 303 030 € tout en laissant profiter d'une dépréciation du rand, mais il faudrait que le rand dépasse 20,66 pour qu'elle fasse mieux que le terme. Une couverture partielle (terme pour l'essentiel, option pour le reste) est aussi défendable. La petite taille de l'opération justifie des instruments simples.

**Réponses tolérées** : cours à terme non arrondi (296 388 €) ; montants au centime ; valeur intrinsèque calculée en comparant au cours à terme, si la convention est rappelée ; recommandation de l'option si le candidat anticipe une dépréciation du rand ; paiement d'avance préféré pour soutenir la coopérative, si le surcoût est chiffré.

**Erreurs fréquentes**
- Inverser le sens de la cotation : au certain, une baisse du cours EUR/ZAR est une appréciation du rand.
- Qualifier la position de longue, ou présenter le risque comme une baisse du rand.
- Appeler « report » du rand un cours à terme supérieur au comptant.
- Exercer l'option au cours de 21,60, ou oublier la prime.

**Références** : F07 § 3.1 (cotation, position), § 3.2 (techniques internes, garanties externes) et § 3.3 (parité des taux, achat à terme, option de change, valeur intrinsèque et valeur temps) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].

---

### 2.7 Option d'achat sur le café vert (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.7-01 | Sans l'option : **234 000 €** (3 200 €/t : prix minimal 3 600 + 300 = 3 900 €/t), **342 000 €** (5 700 €/t) et **438 000 €** (7 300 €/t) ; versement de la banque **0**, **24 000 €** et **120 000 €** ; prime 15 000 € ; avec l'option **249 000 €** (4 150 €/t), **333 000 €** et **333 000 €** (5 550 €/t) ; coût maximal avec l'option **5 550 €/t** (5 000 + 300 + 250) | 0,5 |
| 2.7-02 | Dérivé sur matière première de gré à gré, asymétrique : il plafonne le **prix** (risque lié aux sécheresses, à la chaleur, à la raréfaction des terres propices et aux maladies des caféiers), prime perdue si le prix reste bas ; le prix minimal garanti protège les coopératives, pas SAVOURNELLE ; il ne couvre ni le **volume** ni la disponibilité physique (mauvaise récolte), ni la qualité, ni l'écart entre l'indice et le prix payé, ni le risque de contrepartie ; réponses complémentaires : engagement sur trois ans demandé par les coopératives, diversification des origines, stock de sécurité, soutien à l'adaptation des producteurs, prix de vente, articulation avec la performance durable | 0,5 |

**Coût du café vert de 2028 (item 2.7-01, euros, 60 t).**

| Prix moyen de marché en 2028 | 3 200 €/t | 5 400 €/t | 7 000 €/t |
|---|---:|---:|---:|
| Prix payé : max (prix ; 3 600) + 300 | 3 900 €/t | 5 700 €/t | 7 300 €/t |
| **Sans l'option** : 60 × prix payé | **234 000** | **342 000** | **438 000** |
| Versement de la banque : 60 × max (0 ; prix − 5 000) | **0** | **24 000** | **120 000** |
| Prime : 60 × 250 | 15 000 | 15 000 | 15 000 |
| **Avec l'option** | **249 000** | **333 000** | **333 000** |
| Coût par tonne avec l'option | 4 150 €/t | 5 550 €/t | 5 550 €/t |
| Écart (sans − avec) | − 15 000 | + 9 000 | + 105 000 |

L'option plafonne le coût à (5 000 + 300 + 250) × 60 = **333 000 €**, soit **5 550 €/t**, quelle que soit la hausse ; si le prix reste bas, la SCIC paie le prix minimal garanti et perd la prime (15 000 €). Son coût est donc compris entre 4 150 et 5 550 €/t.

**Place parmi les couvertures des risques liés au climat et aux ressources (item 2.7-02).** L'option d'achat est un dérivé sur matière première de gré à gré, réglé en espèces, sans livraison : elle transfère à la banque, contre une prime, le **risque de prix** (F07 § 5). Ce risque est alimenté par des risques climatiques physiques : sécheresses et épisodes de chaleur qui réduisent les récoltes, raréfaction des terres propices au café d'altitude, maladie des caféiers dans les zones plus chaudes ; il ne peut que croître. Contrairement à un achat à terme, l'option laisse profiter d'une baisse, ce qui convient à une SCIC qui ne peut guère répercuter une hausse à ses clients. Le prix minimal garanti et la prime de commerce équitable protègent les coopératives, pas SAVOURNELLE : ils fixent un plancher à son coût. L'option ne couvre pas le **volume** ni la disponibilité (si la récolte manque, il faut trouver le café), ni la qualité, ni l'écart entre l'indice de référence et le prix réellement payé (risque de base), ni la défaillance de la banque ; elle porte sur une année. Elle s'articule avec d'autres réponses : l'engagement d'achat sur trois ans demandé par les coopératives, qui sécurise l'approvisionnement, la diversification des origines, un stock de sécurité, le soutien à l'adaptation des producteurs (variétés, ombrage, irrigation), l'assurance récolte des coopératives ou des dérivés climatiques qu'elles pourraient souscrire, et la politique de prix de vente, dans la logique de performance durable de la SCIC (guide p. 80).

**Réponses tolérées** : montants exprimés en milliers d'euros ; coût avec l'option présenté hors prime de commerce équitable, si la prime est ajoutée à part ; mention d'un achat à terme de café ou de contrats à terme d'un marché organisé comme alternatives.

**Erreurs fréquentes**
- Oublier le prix minimal garanti à 3 200 €/t, ou la prime de commerce équitable.
- Présenter l'option comme une garantie d'approvisionnement : elle fixe un prix plafond, pas un volume (`JUR-T05`).

**Références** : F07 § 5 (risques physiques et de transition, dérivés sur matières premières, articulation avec la performance durable) [S, V guide p. 80] ; programme 6.4.a, guide p. 79-80 [V].

---

### 2.8 Risque spécifique et systématique, corrélation, portefeuille de deux fonds (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.8-01 | Risque systématique (de marché, non diversifiable, seul rémunéré) et risque spécifique (propre au titre, diversifiable) ; fonds A : variance 0,0256, systématique 0,95² × 0,0225 = **0,020306**, spécifique **0,005294**, part systématique **79,32 %** ; action de M. ESCAUBRAN : variance 0,1024, systématique 1,20² × 0,0225 = **0,0324**, spécifique **0,07**, part systématique **31,64 %** : l'essentiel du risque de l'action est spécifique et ne serait pas rémunéré | 0,5 |
| 2.8-02 | Markowitz (1952) : le risque d'un portefeuille dépend de la corrélation ; avec ρ = 0,10, l'écart-type de R2 (**8,44 %**) est inférieur à la moyenne pondérée des écarts-types (**10,00 %**), et celui de R1 (**4,75 %**) à 6,40 % : gain de diversification ; il serait nul avec ρ = 1 et maximal avec une corrélation négative ; la diversification réduit le risque spécifique, pas le risque systématique | 0,5 |
| 2.8-03 | R1, rentabilité espérée **5,12 %**, variance 0,002253, écart-type **4,75 %**, Sharpe **0,2360** ; R2, **6,20 %**, 0,007120, **8,44 %**, Sharpe **0,2607** ; pour comparaison : Sharpe du fonds A 0,25, du fonds O 0,10 | 0,5 |
| 2.8-04 | Conseil : R2 a le meilleur ratio de Sharpe (rentabilité par unité de risque total), mais son écart-type de 8,44 % est incompatible avec une réserve qui ne doit pas subir de perte significative à deux ans ; R1 (ou une part limitée de la réserve) est plus cohérente avec l'horizon ; le ratio de Sharpe suppose un investisseur qui juge sur le risque total et un taux sans risque de long terme (4,0 %) supérieur aux placements garantis à deux ans (2,70 %) ; fonds responsables cohérents avec la charte | 0,5 |

**Risque spécifique et systématique (item 2.8-01).** Le risque total d'un titre se décompose en un risque **systématique**, lié au marché, que la diversification ne supprime pas et qui est mesuré par le bêta, et un risque **spécifique**, propre à la société (ses produits, ses dirigeants, ses litiges), que la diversification élimine. Seul le risque systématique est rémunéré par le marché. Variance du marché : 0,15² = 0,0225.

| | Fonds A (actions responsables) | Action choisie par M. ESCAUBRAN |
|---|---:|---:|
| Variance totale | 0,16² = 0,0256 | 0,32² = 0,1024 |
| Variance systématique : bêta² × 0,0225 | 0,95² × 0,0225 = **0,020306** | 1,20² × 0,0225 = **0,0324** |
| Variance spécifique | **0,005294** | **0,07** |
| Part du risque systématique | **79,32 %** | **31,64 %** |

Le fonds, déjà diversifié, ne porte presque plus que du risque de marché ; l'action porte pour plus des deux tiers un risque spécifique, que le marché ne rémunère pas. Avec une dizaine d'actions, M. ESCAUBRAN réduirait ce risque sans l'éliminer.

**Effet de la corrélation (item 2.8-02).** Selon Markowitz (1952), le risque d'un portefeuille ne dépend pas seulement des risques des titres, mais de leurs covariances. Avec un coefficient de corrélation de 0,10, les rentabilités des deux fonds évoluent presque indépendamment : l'écart-type de R2 (8,44 %) est nettement inférieur à la moyenne pondérée des écarts-types (0,50 × 16 % + 0,50 × 4 % = 10,00 %), celui de R1 (4,75 %) à 6,40 %. Si la corrélation était de 1, il n'y aurait aucun gain de diversification ; plus elle est faible (ou négative), plus le gain est grand. La diversification réduit le risque spécifique ; le risque systématique, lui, demeure.

**Rentabilité, risque et ratio de Sharpe (item 2.8-03).**

| Répartition | Rentabilité espérée | Variance | Écart-type | Ratio de Sharpe : (E − 4,0 %) / écart-type |
|---|---:|---:|---:|---:|
| R1, 20 % A, 80 % O | 0,20 × 8 % + 0,80 × 4,40 % = **5,12 %** | 0,04 × 0,0256 + 0,64 × 0,0016 + 2 × 0,2 × 0,8 × 0,10 × 0,16 × 0,04 = **0,002253** | **4,75 %** | **0,2360** |
| R2, 50 % A, 50 % O | **6,20 %** | 0,25 × 0,0256 + 0,25 × 0,0016 + 2 × 0,25 × 0,10 × 0,0064 = **0,007120** | **8,44 %** | **0,2607** |
| Pour comparaison : fonds A seul | 8,00 % | 0,0256 | 16,00 % | 0,25 |
| Pour comparaison : fonds O seul | 4,40 % | 0,0016 | 4,00 % | 0,10 |

**Conseil (item 2.8-04).** R2 offre la meilleure rémunération par unité de risque total (Sharpe 0,2607 contre 0,2360) : pour un investisseur de long terme, elle serait préférable. Mais la réserve de la SCIC n'est pas un placement de long terme : elle doit être disponible dans deux à trois ans et ne pas subir de perte significative. Avec un écart-type de 8,44 %, R2 peut perdre plusieurs points sur une mauvaise année (une année défavorable de deux écarts-types ferait perdre environ 10 %), ce que la politique du conseil exclut ; R1, avec 4,75 %, reste plus proche de la contrainte, sans l'éliminer. Même le fonds O, dont l'échéance moyenne est de six ans, peut perdre de la valeur si les taux montent : il ne remplace pas le compte à terme de deux ans pour la poche à deux ans. Le ratio de Sharpe est calculé ici avec le taux sans risque de long terme de 4,0 % ; or un placement garanti à deux ans rapporte 2,70 % : la prime des fonds paraît plus forte au regard de la réserve, mais elle rémunère un risque que la SCIC supporte mal. Conseil possible : ne placer dans les fonds qu'une part limitée des 1 500 000 €, selon R1, le reste en compte à terme ; les fonds « responsables » sont cohérents avec la charte, à condition de vérifier leur politique d'investissement.

**Réponses tolérées** : écarts-types à une décimale ; variances en %² (22,53 et 71,20) ; parts du risque calculées sur l'écart-type (avec mention) ; ratio de Treynor du fonds A (0,0421) en complément ; conseil en faveur de R2 pour une part minoritaire de la réserve, si la contrainte de perte est discutée.

**Erreurs fréquentes**
- Calculer l'écart-type du portefeuille comme la moyenne pondérée des écarts-types (`JUR-T04`).
- Affirmer que la diversification supprime tout le risque.
- Choisir R2 sur le seul ratio de Sharpe sans tenir compte de l'horizon et de la contrainte de la réserve (`JUR-T13`).

**Références** : F02 § 2 (MEDAF, risque systématique, ratio de Sharpe) [S] ; F10, lignes « Markowitz (1952) » et « Sharpe (1964) » [V programme] ; programme 5.3.a à 5.3.c, guide p. 76-77 [V].
