# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 135 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital (MEDAF), F06 marchés financiers, finance comportementale et fintech, F07 risques de taux et de change et trésorerie de groupe, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels des obligations convertibles, de l'emprunt obligataire et du financement par redevances ; budget de trésorerie, coûts du crédit de campagne et de la plateforme ; centralisation ; rentabilités, écarts-types, covariances, bêtas, décomposition du risque et deux répartitions ; prix des obligations dans les deux scénarios ; floor ; position en dollars de Singapour, cours à terme, achat à terme et option d'achat ; barème, liste noire, hors-programme ; prix de conversion, interpolations, structure financière, dilution, pertes d'une année comme 2022, valeur de la ligne d'obligations, comparaisons du floor et du dépôt fixe, techniques internes et cours d'indifférence vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un prix de conversion erroné repris dans la dilution, ou un cours à terme erroné repris dans la comparaison avec l'option).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Obligations convertibles, emprunt obligataire et financement par redevances : coûts, structure financière, dilution, théories du financement et recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 4 |
| 3.2 Réaction des investisseurs à l'annonce : asymétrie d'information et signal | `5.1.b` Maîtriser les enseignements des asymétries d'information (Akerlof, 1970) | 1 |
| 3.3 Besoin de l'automne et financements à court terme ; centralisation avec SAMBRELLE Deutschland et SAMBRELLE Asia | `6.1.b` Discerner les différents types de financement et de placement ; `6.1.a` Appliquer les mécanismes de centralisation de trésorerie | 2 |
| 3.4 Plateforme PRAVELINE : notation des créances par un algorithme et nouvel acteur | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1 |
| 3.5 Fonds d'ESTÉRANE Gestion : rentabilité, risque, bêta, deux répartitions, diversification ; placement de l'excédent | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres ; `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `6.1.b` Discerner les différents types de financement et de placement | 3,5 |
| 3.6 Obligations détenues ; dépôt à taux variable couvert par un floor, comparaison avec le dépôt à taux fixe | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 2,5 |
| 3.7 Position en dollars de Singapour ; cours à terme ; techniques internes ; achat à terme et option d'achat | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 4 points (7.2.a = 1,5 avec 3.1-01 à 3.1-03 ; 7.2.b = 1 avec 3.1-04 et 3.1-05 ; 7.2.c = 0,5 avec 3.1-06 ; 7.2.d = 1 avec 3.1-07 et 3.1-08) ; 5.1 = 1 point (5.1.b avec 3.2-01 et 3.2-02) ; 6.1 = 2,5 points (6.1.b = 1,5 avec 3.3-01, 3.3-02 et 3.5-07 ; 6.1.a = 1 avec 3.3-03 et 3.3-04) ; 5.4 = 1 point (5.4.a = 0,5 avec 3.4-01 ; 5.4.b = 0,5 avec 3.4-02) ; 5.2 = 1,5 point (5.2.b avec 3.5-01 à 3.5-03) ; 5.3 = 1,5 point (5.3.c = 0,5 avec 3.5-04 ; 5.3.a = 0,5 avec 3.5-05 ; 5.3.b = 0,5 avec 3.5-06) ; 6.2 = 2,5 points (6.2.a = 1 avec 3.6-01 et 3.6-02 ; 6.2.b = 0,5 avec 3.6-03 ; 6.2.c = 1 avec 3.6-04 et 3.6-05) ; 6.3 = 3 points (6.3.a = 0,5 avec 3.7-01 ; 6.3.b = 1 avec 3.7-02 et 3.7-03 ; 6.3.c = 0,5 avec 3.7-04 ; 6.3.d = 1 avec 3.7-05 et 3.7-06). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les sept questions se traitent indépendamment les unes des autres ; les questions 3.2 et 3.4, surtout rédigées, rapportent 2 points et ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les conditions des obligations convertibles, de l'emprunt obligataire, du financement par redevances, des financements à court terme, de la centralisation, de la plateforme, des placements et des couvertures sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendues (exclusions de 6.1 et de 7.2). L'option de conversion n'est pas évaluée et les primes du floor et de l'option de change sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). Le portefeuille est limité à deux fonds et leur corrélation est fournie (5.3.c). Le dossier finance le programme de 48,00 M€ comme une décision prise : il ne donne ni la valeur de PIRONDEL, ni la parité, ni l'issue de la fusion, et retient le périmètre et l'actionnariat du groupe au 31 décembre 2026.

---

### 3.1 Obligations convertibles, emprunt obligataire et financement par redevances (4 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Prix de conversion 27,00 × 1,20 = **32,40 €**, nominal 32,40 €, montant **32,40 M€** ; frais **0,486 M€** ; flux 0 après impôt 32,40 − 0,486 + 0,1215 = **32,0355** ; intérêts après impôt **0,3645** (années 1 à 4) ; année 5 : 0,3645 + remboursement **34,02** − économie d'impôt sur la prime 1,62 × 25 % = **33,9795** ; valeurs actuelles nettes **− 0,129** à 2,00 % (valeur actuelle fournie) et **+ 0,631** à 2,50 % : coût après impôt **2,08 %** (pour information : 2,77 % avant impôt) | 0,5 |
| 3.1-02 | Emprunt obligataire (32,40 M€) : frais **0,324** ; flux 0 après impôt **32,157** ; intérêts 1,4256, soit **1,0692** après impôt ; année 5 : **33,4692** ; valeurs actuelles nettes **− 0,688** à 3,00 % et **+ 0,050** à 3,50 % : coût après impôt **3,47 %** (pour information : 4,63 % avant impôt) | 0,5 |
| 3.1-03 | Le coût de A (2,08 %) n'est que le coût si toutes les obligations sont remboursées : le coupon faible rémunère aussi l'option de conversion cédée aux porteurs ; si le cours dépasse 34,02 € à l'échéance (par exemple, non exigé : hausse de 4,73 % par an depuis 27,00 €), les porteurs convertissent et SAMBRELLE émet des actions à 32,40 € qui en valent davantage : transfert de valeur des actionnaires actuels, coût réel situé entre celui d'une dette et celui de fonds propres, non mesuré ici ; l'affirmation de Mme VERSANCOURT est donc incomplète | 0,5 |
| 3.1-04 | Dette financière nette / capitaux propres **0,45** au 31/12/2026, **0,68** après le programme avec B ou avec A non convertie, **0,46** après conversion ; dette financière nette / EBITDA **1,51**, **2,28** et **1,76** ; engagement des crédits existants **0,91**, **1,67** et **1,16** pour une limite de **2,50** ; B ajoute 1,43 M€ d'intérêts par an contre 0,49 pour A (**0,70 M€** d'écart après impôt) ; A désendette si elle est convertie, mais reste une dette à rembourser (34,02 M€) si le cours ne monte pas | 0,5 |
| 3.1-05 | Conversion de toutes les obligations : **1 000 000** actions nouvelles, dilution **7,69 %** ; SAMBRELLE Participations SAS passe de 51 % à **47,08 %** (GALBERTIN Famille SAS de 35,70 % à **32,95 %** en part indirecte), elle perd la majorité absolue ; résultat par action **2,25 €**, dilué **2,10 €** ; pour garder plus de la moitié du capital : au plus **239 999** obligations, soit environ **7,78 M€** : la condition de M. PERCHAUDIN exclut A pour 32,40 M€ | 0,5 |
| 3.1-06 | Source C : redevances 1,452 ; 1,584 ; 1,716 ; 1,848 ; 1,980 (total **8,58 M€** pour 6,00 M€ reçus) ; valeurs actuelles nettes **− 0,079** à 12 % et **+ 0,077** à 13 % : coût avant impôt **12,51 %**, après impôt approché **9,38 %** ; partage du risque : le coût baisse si les ventes en ligne sont inférieures aux prévisions et augmente si elles les dépassent (pour information, non exigé : 4,42 % et 19,91 % à ± 20 %) ; ni garantie, ni engagement, ni dilution ; financement cher, lié au succès des outils numériques, communication mensuelle des ventes | 0,5 |
| 3.1-07 | Théories appliquées : financement hiérarchique de Myers et Majluf (1984) (autofinancement 9,60 M€, puis dette, actions en dernier ; l'obligation convertible, action différée, vient après la dette classique) ; théorie du compromis (économie d'impôt sur les intérêts de B contre coûts de difficultés financières : à 2,28 fois l'EBITDA et 1,67 pour une limite de 2,50, la capacité d'endettement est suffisante) ; contrôle familial | 0,5 |
| 3.1-08 | Discussion des avis (Mme VERSANCOURT : coût apparent seulement ; M. PERCHAUDIN : fondé, la conversion fait perdre la majorité ; Mme DROUVENAT : renvoi à la question 3.2 ; M. MARQUESTAN : C partage le risque mais coûte 12,51 % avant impôt) et recommandation argumentée, par exemple **B (32,40 M€) + autofinancement**, C limitée aux outils numériques si le conseil accepte son coût en échange du partage du risque | 0,5 |

**Prix de conversion et coût actuariel (items 3.1-01 et 3.1-02, M€).** Le prix de conversion est le cours de référence majoré de la prime de conversion : 27,00 × (1 + 20 %) = **32,40 €**. La valeur nominale étant égale au prix de conversion, l'émission atteint 1 000 000 × 32,40 € = **32,40 M€** ; l'emprunt obligataire B porte sur le même montant (324 000 obligations de 100 €). Le coût est le taux qui égalise le montant reçu, diminué des frais et augmenté de l'économie d'impôt sur ces frais à la date 0, et la valeur actuelle des décaissements après impôt (annexe 3.8).

| M€ | A – Obligations convertibles toutes remboursées | B – Emprunt obligataire |
|---|---:|---:|
| Montant | 32,40 | 32,40 |
| Frais (date 0) | 1,50 % × 32,40 = 0,486 | 1,00 % × 32,40 = 0,324 |
| Flux 0 après impôt | 32,40 − 0,486 + 0,1215 = **32,0355** | 32,40 − 0,324 + 0,081 = **32,157** |
| Intérêts annuels (après impôt) | 0,486 (**0,3645**) | 1,4256 (**1,0692**) |
| Année 5 : remboursement | 1 000 000 × 34,02 € = 34,02, dont prime 1,62 (économie d'impôt 0,405) | 32,40 |
| Décaissement de l'année 5 après impôt | 0,3645 + 34,02 − 0,405 = **33,9795** | 1,0692 + 32,40 = **33,4692** |
| Premier taux | 2,00 % : VA 32,164, VAN **− 0,129** | 3,00 % : VA 32,845, VAN **− 0,688** |
| Second taux | 2,50 % : VA 31,404, VAN **+ 0,631** | 3,50 % : VA 32,107, VAN **+ 0,050** |
| Coût avant impôt (pour information) | 2,77 % | 4,63 % |
| **Coût après impôt** | 2,00 % + 0,50 % × 0,129 / 0,760 = **2,08 %** | 3,00 % + 0,50 % × 0,688 / 0,738 = **3,47 %** |

À 2,00 % : 0,3645 × (1 − 1,02⁻⁵) / 0,02 + 33,615 × 1,02⁻⁵ = 0,3645 × 4,7135 + 33,615 × 0,9057 = **32,164** (le décaissement de l'année 5 est décomposé en 0,3645 d'intérêts et 33,615 de remboursement net). À 3,00 % pour B : 1,0692 × 4,5797 + 32,40 × 0,8626 = **32,845**.

**Ce que le coût de A ne mesure pas (item 3.1-03).** Les obligations convertibles coûtent 1,39 point de moins que l'emprunt obligataire parce que les porteurs acceptent un coupon de 1,50 % en échange d'une option : celle de devenir actionnaires à 32,40 €. Cette option a une valeur pour eux et un coût pour les actionnaires actuels. À l'échéance, un porteur reçoit 34,02 € en numéraire ou une action : il ne convertit que si l'action vaut plus de **34,02 €**, soit une hausse de (34,02 / 27,00)^(1/5) − 1 = **4,73 %** par an. Dans ce cas, SAMBRELLE émet des actions à 32,40 € alors qu'elles valent davantage : les actionnaires actuels cèdent une partie de la hausse du cours. Le coût de 2,08 % est donc le coût de la branche « dette » seule ; le coût complet, qui inclut l'option, se situe entre le coût de la dette et le coût des fonds propres. L'énoncé ne fournit aucun élément pour l'évaluer, et aucun modèle d'évaluation d'option n'est attendu. Mme VERSANCOURT compare un coût partiel (A) à un coût complet (B).

**Structure financière (item 3.1-04, M€).**

| M€ | 31/12/2026 | Après le programme, avec B | Avec A, avant conversion | Avec A, après conversion |
|---|---:|---:|---:|---:|
| Dette financière nette | 150,00 − 55,00 = **95,00** | 95,00 + 48,00 = **143,00** | **143,00** | 143,00 − 32,40 = **110,60** |
| Capitaux propres | 210,00 | 210,00 | 210,00 | 210,00 + 32,40 = **242,40** |
| **Dette financière nette / capitaux propres** | **0,45** | **0,68** | **0,68** | **0,46** |
| **Dette financière nette / EBITDA (62,80)** | **1,51** | **2,28** | **2,28** | **1,76** |
| Dette financière nette hors dettes locatives | 57,00 | 105,00 | 105,00 | 72,60 |
| **Engagement des crédits existants (≤ 2,50)** | **0,91** | **1,67** | **1,67** | **1,16** |
| Intérêts annuels de A ou B | — | 1,43 | 0,49 | — |

Le programme est payé par 32,40 M€ de A ou B, 6,00 M€ de C et 9,60 M€ prélevés sur la trésorerie : la dette financière nette augmente de 48,00 M€ quelle que soit la source, puisque C est comptée en dette et que l'autofinancement réduit la trésorerie. Avant conversion, A et B ont donc le même effet sur la structure : l'endettement passe de 0,45 à 0,68 fois les capitaux propres et de 1,51 à 2,28 fois l'EBITDA, et l'engagement bancaire reste respecté avec une marge large (1,67 pour 2,50). Les différences tiennent à l'avenir :
- **B** est une dette permanente jusqu'en 2032 : 1,43 M€ d'intérêts par an au lieu de 0,49 (0,70 M€ de plus après impôt), et 32,40 M€ à rembourser ou à refinancer à l'échéance ;
- **A** se transforme en fonds propres si le cours monte : la structure revient alors à 0,46 fois les capitaux propres, au moment où l'entreprise réussit ; si le cours stagne, A reste une dette de 34,02 M€ à rembourser, justement quand l'entreprise va moins bien, d'où un risque de refinancement.
L'EBITDA de 2026 est maintenu inchangé : les rapports sont prudents, puisque le programme doit accroître l'EBITDA à partir de 2028.

**Dilution et contrôle (item 3.1-05).** Si toutes les obligations sont converties, le capital compte 13 000 000 actions.

| Actionnaire | Avant | Après conversion |
|---|---:|---:|
| SAMBRELLE Participations SAS (6 120 000 actions) | 51,00 % | **47,08 %** |
| dont part indirecte de GALBERTIN Famille SAS (70 %) | 35,70 % | **32,95 %** |
| Fonds d'épargne salariale (360 000) | 3,00 % | 2,77 % |
| Public (5 520 000) | 46,00 % | 42,46 % |
| Anciens porteurs d'obligations (1 000 000) | — | 7,69 % |

La dilution atteint 1 000 000 / 13 000 000 = **7,69 %** et la holding intermédiaire perd la majorité absolue : la famille resterait le premier actionnaire, mais une coalition des autres actionnaires pourrait la mettre en minorité. Le résultat par action passe de 27,00 / 12 = **2,25 €** à (27,00 + 0,3645) / 13 = **2,10 €** (les intérêts économisés après impôt ne compensent pas la hausse du nombre d'actions). Pour que SAMBRELLE Participations SAS garde plus de la moitié du capital, le nombre total d'actions doit rester inférieur à 2 × 6 120 000 = 12 240 000 : au plus 240 000 − 1 = **239 999** obligations, soit environ **7,78 M€**. La condition de M. PERCHAUDIN exclut donc A pour 32,40 M€ ; elle n'autoriserait qu'une petite tranche convertible, complétée par de la dette.

**Financement par redevances (item 3.1-06).** NORVIANCE apporte 6,00 M€ et reçoit 2,20 % des ventes en ligne pendant cinq ans : 1,452 ; 1,584 ; 1,716 ; 1,848 ; 1,980 M€, soit **8,58 M€** (1,43 fois le montant reçu). Avec les valeurs actuelles fournies : VAN = 6,00 − 6,079 = **− 0,079** à 12 % et 6,00 − 5,923 = **+ 0,077** à 13 %, d'où un coût avant impôt de 12 % + 1 % × 0,079 / 0,156 = **12,51 %**, et un coût après impôt approché de 12,51 % × 0,75 = **9,38 %**. C'est l'outil le plus cher, mais son coût dépend du succès des outils numériques : avec des ventes en ligne inférieures de 20 % aux prévisions, il tomberait à 4,42 % ; avec des ventes supérieures de 20 %, il monterait à 19,91 %. NORVIANCE partage le risque du projet comme un associé, sans entrer au capital : pas de dilution, pas de garantie, pas d'engagement financier, des versements qui suivent les encaissements. En contrepartie, SAMBRELLE cède une part de la croissance de ses ventes en ligne, transmet chaque mois des données commerciales sensibles et paie cher le financement si le numérique réussit, alors que les banques le jugeraient finançable par une dette moins chère. Les banques comptant ce financement en dette, il n'améliore pas les rapports d'endettement.

**Théories et recommandation (items 3.1-07 et 3.1-08).** Selon le financement hiérarchique de Myers et Majluf (1984), l'asymétrie d'information conduit l'entreprise à préférer l'autofinancement, puis la dette, puis en dernier l'émission d'actions, que le marché interprète comme le signe d'une action surévaluée. Le plan suit cet ordre : 9,60 M€ d'autofinancement, puis de la dette ; l'obligation convertible, souvent qualifiée d'action différée, se place après la dette classique. La théorie du compromis (Myers, 1977) justifie un endettement jusqu'au point où les coûts de difficultés financières l'emportent sur l'économie d'impôt sur les intérêts : SAMBRELLE, à 1,51 fois l'EBITDA, dispose d'une capacité d'endettement (1,67 pour une limite de 2,50 après le programme), et l'économie d'impôt sur les intérêts de B (0,36 M€ par an) réduit son coût à 3,47 %. Le contrôle familial ajoute une contrainte : la dette ne dilue pas.

Les avis se discutent ainsi : Mme VERSANCOURT compare un coût apparent ; M. PERCHAUDIN a raison, la conversion fait perdre la majorité ; Mme DROUVENAT soulève l'effet de signal (question 3.2) ; M. MARQUESTAN décrit bien l'intérêt de NORVIANCE, mais à 12,51 % avant impôt contre 4,63 % pour B, le partage du risque se paie cher. Recommandation possible : **l'emprunt obligataire B pour 32,40 M€ et l'autofinancement**, la source C n'étant retenue que si le conseil juge le succès des outils numériques assez incertain pour payer ce partage du risque ; à défaut, B peut être porté à 38,40 M€. Une petite tranche convertible (au plus 7,78 M€) reste compatible avec la majorité familiale si le conseil veut réduire les intérêts.

**Réponses tolérées** : coûts de 2,1 % et 3,5 % ; coûts calculés à la calculatrice financière, sans interpolation (2,08 %, 3,47 %, 12,50 %) ; prime de remboursement traitée comme déductible sur cinq ans (coût d'environ 2,07 %) si la convention est justifiée ; coût après impôt de C calculé en traitant toutes les redevances comme déductibles, si le candidat signale que le montant reçu n'est pas imposable et commente le résultat ; dilution exprimée en points de la part de la holding (3,92 points) ; 240 000 obligations retenues pour une majorité de 50 % exactement, si le seuil est explicité ; recommandation d'une tranche convertible limitée ou d'un recours accru à C, si le coût, le contrôle et le signal sont discutés.

**Erreurs fréquentes**
- Oublier les frais, l'économie d'impôt ou la prime de remboursement dans le coût actuariel (`JUR-T04`).
- Présenter 2,08 % comme le coût complet des obligations convertibles, sans l'option de conversion.
- Calculer la dilution sur 12 000 000 actions au lieu de 13 000 000, ou oublier que la holding perd la majorité.
- Citer les théories sans les appliquer à l'ordre du plan, à la capacité d'endettement et au contrôle familial (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel) [S] ; F07 § 4.2 (financements : coût, souplesse, garanties, engagements, maturité) [S] ; programme 7.2.a à 7.2.d, guide p. 81-82 (comparaison chiffrée, effets sur la structure, nouveaux outils, théories) [V] ; F10, lignes « Myers et Majluf (1984) » et « Myers (1977) » [V programme 7.2].

---

### 3.2 Réaction des investisseurs à l'annonce : asymétrie d'information et signal (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Asymétrie d'information : les dirigeants connaissent mieux que les investisseurs les perspectives de SAMBRELLE ; au sens d'Akerlof (1970), l'investisseur qui ne distingue pas les émetteurs applique une décote moyenne (sélection adverse) ; selon Myers et Majluf (1984), une émission de titres qui peuvent devenir des actions laisse penser que les dirigeants jugent l'action surévaluée : baisse du cours attendue à l'annonce des convertibles | 0,5 |
| 3.2-02 | Signal par la dette (Ross, 1977) : s'engager à verser 1,43 M€ d'intérêts par an et à rembourser 32,40 M€ est coûteux pour une entreprise fragile, donc crédible : l'emprunt obligataire est un signal de confiance, mieux reçu ; la convertible envoie un signal intermédiaire ; moyens de limiter l'effet : information précise sur le programme et sa rentabilité, calendrier après la publication de résultats, prime de conversion élevée, souscription d'une partie par la holding familiale, choix de B | 0,5 |

Les dirigeants de SAMBRELLE connaissent mieux que les investisseurs ses prévisions, la rentabilité attendue du programme et la valeur réelle de l'action. Akerlof (1970) montre que, lorsque l'acheteur ne peut pas distinguer la qualité de ce qu'on lui vend, il en offre un prix moyen : les bons émetteurs sont pénalisés, les moins bons avantagés (sélection adverse). Sur le marché des titres, l'investisseur cherche donc à lire, dans le choix du financement, ce que les dirigeants savent.

Myers et Majluf (1984) en tirent la conséquence : une entreprise dont l'action est sous-évaluée n'a pas intérêt à émettre des actions, puisqu'elle les vendrait trop bon marché ; l'émission d'actions laisse donc penser que les dirigeants jugent le cours élevé, et le cours baisse à l'annonce. Une obligation convertible est une action différée : si le cours monte, elle devient du capital émis à 32,40 €. Le marché peut y lire la même information (« les dirigeants préfèrent vendre une option sur leurs actions plutôt que s'endetter ») et anticiper la dilution : la baisse annoncée par Mme DROUVENAT est cohérente avec ces enseignements, même si elle est en général moins forte que pour une émission d'actions.

À l'inverse, selon Ross (1977), la dette est un signal : s'engager à payer des intérêts fixes et à rembourser 32,40 M€ dans cinq ans est risqué pour des dirigeants qui douteraient des flux futurs ; un tel engagement est difficile à imiter par une entreprise fragile, donc crédible. L'emprunt obligataire montre la confiance des dirigeants dans les flux du programme et devrait être mieux reçu. Pour limiter l'effet de l'annonce, SAMBRELLE peut réduire l'asymétrie (présentation détaillée du programme, des gains de productivité attendus et du calendrier, annonce avec les résultats semestriels), choisir une prime de conversion élevée, faire souscrire une partie de l'émission par la holding familiale (les mieux informés investissent eux-mêmes) ou retenir B.

**Réponses tolérées** : référence à Spence (1973) pour la théorie du signal en général, si l'application à la dette est faite ; explication par la dilution anticipée et la baisse du résultat par action ; mention que la convertible peut aussi signaler un risque difficile à évaluer par les prêteurs.

**Erreurs fréquentes**
- Réciter Akerlof sans le relier à l'émission de SAMBRELLE (`JUR-M01`, `JUR-T13`).
- Attribuer le signal par la dette à Myers et Majluf ou le financement hiérarchique à Ross.
- Affirmer que toute émission de dette fait monter le cours : le signal dépend de la capacité d'endettement, ici suffisante.

**Références** : F06 § 2 (asymétries d'information) [S] ; F10, lignes « Akerlof (1970) » [V programme 5.1], « Myers et Majluf (1984) » [V programme 7.2], « Ross (1977) » et « Spence (1973) » [V programme 4.1] ; programme 5.1.b, guide p. 73 [V].

---

### 3.3 Besoin de l'automne, financements à court terme et centralisation (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Flux nets − 2,00 ; − 4,00 ; − 3,00 ; − 9,00 ; − 8,00 ; + 36,00 ; + 3,00 ; + 5,00 ; + 2,00 ; soldes de fin de mois **5,00 ; 1,00 ; − 2,00 ; − 11,00 ; − 19,00 ; 17,00 ; 20,00 ; 25,00 ; 27,00** M€ ; besoin maximal **19,00 M€ fin novembre** ; trois mois négatifs (septembre à novembre) ; excédent de 17,00 à 27,00 M€ de décembre à mars | 0,5 |
| 3.3-02 | Crédit de campagne : intérêts **94 403 €** + commission d'engagement **12 639 €** = **107 042 €**, taux effectif **3,97 %** ; PRAVELINE : taux annuel 0,35 % × 12 = 4,20 %, coût **113 283 €**, taux effectif **4,20 %** ; choix argumenté : crédit de campagne confirmé (20,00 M€ > 19,00), moins cher et adapté à un besoin saisonnier connu ; PRAVELINE en appoint ; affacturage trop cher (98 449 € d'intérêts + 180 000 € de commission) ; titres négociables à court terme impossibles avant janvier 2028, à préparer pour 2028 ; cession des obligations et centralisation réduisent le besoin | 0,5 |
| 3.3-03 | Sans centralisation : SAMBRELLE SA **− 88 472 €**, SAMBRELLE Deutschland **+ 10 111 €**, total **− 78 361 €** ; avec : solde net − 6 000 000 €, intérêts **− 53 083 €**, frais **6 000 €**, total **− 59 083 €** ; gain **19 278 €** = 4 000 000 × (3,50 % − 1,00 %) × 91 / 360 − 6 000 | 0,5 |
| 3.3-04 | Autres avantages (visibilité sur la trésorerie du groupe, excédents utilisés avant le crédit, négociation unique) ; limites (convention entre sociétés, rémunération des avances, autonomie de SAMBRELLE Deutschland, dépendance à une banque) ; pour SAMBRELLE Asia : soldes en dollars de Singapour non compensables avec l'euro sans conversion (risque et coût de change), gain faible (pour information, non exigé : environ 1 517 SGD), règles locales, décalage horaire, besoins propres de juillet à septembre et lignes du banquier local ; intérêt du compte en dollars de Singapour pour payer les fabricants (question 3.7) | 0,5 |

**Budget de trésorerie de SAMBRELLE SA (item 3.3-01, M€).**

| M€ | Juil. | Août | Sept. | Oct. | Nov. | Déc. | Janv. | Févr. | Mars |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Encaissements | 22,40 | 18,60 | 24,20 | 30,80 | 34,60 | 63,40 | 31,20 | 26,40 | 22,60 |
| Décaissements | 24,40 | 22,60 | 27,20 | 39,80 | 42,60 | 27,40 | 28,20 | 21,40 | 20,60 |
| Flux net | − 2,00 | − 4,00 | − 3,00 | − 9,00 | − 8,00 | + 36,00 | + 3,00 | + 5,00 | + 2,00 |
| **Solde de fin de mois** (départ 7,00) | **5,00** | **1,00** | **− 2,00** | **− 11,00** | **− 19,00** | **17,00** | **20,00** | **25,00** | **27,00** |

La constitution des stocks de juillet à novembre et les règlements de la grande distribution concentrés sur décembre et janvier créent un besoin saisonnier qui culmine à **19,00 M€ fin novembre** et dure trois mois, puis un excédent de décembre à mars (17,00 à 27,00 M€). La trésorerie de 55,00 M€ du 31 décembre 2026 n'est plus disponible : elle a servi au premier semestre aux règlements de fin de saison, aux remboursements d'emprunts et au dividende, et la réserve de 9,60 M€ est affectée au programme (fait d'énoncé). C'est un besoin de financement à court terme, récurrent et prévisible, qui appelle des ressources à court terme ; l'excédent, disponible jusqu'à l'automne suivant, appelle un placement à court terme sans risque de perte en capital (question 3.5).

**Coût des financements du besoin (item 3.3-02, euros).**

| Euros | Septembre (2,00 M€, 30 j) | Octobre (11,00 M€, 31 j) | Novembre (19,00 M€, 30 j) | Commissions | **Coût** | **Taux effectif** |
|---|---:|---:|---:|---:|---:|---:|
| Crédit de campagne (3,50 %) | 5 833 | 33 153 | 55 417 | 0,25 % × 20 000 000 × 91 / 360 = 12 639 | **107 042** | **3,97 %** |
| PRAVELINE (0,35 % × 360 / 30 = 4,20 %) | 7 000 | 39 783 | 66 500 | — | **113 283** | **4,20 %** |

Le taux effectif rapporte le coût à la somme des encours × jours / 360 (971 M€ × jours / 360, soit 2 697 222 €). Le crédit de campagne est le moins cher malgré la commission d'engagement payée sur 20,00 M€, et surtout il est **confirmé** : la banque s'engage pour toute la saison, ce qui sécurise le point haut de novembre (19,00 M€ pour 20,00 M€ confirmés). PRAVELINE coûte 6 241 € de plus, ne s'engage sur rien (commission révisable chaque mois, créances refusées) et sert plutôt d'appoint ou de solution de secours. L'affacturage coûterait au moins 98 449 € d'intérêts (3,65 %) et 180 000 € de commission : ses services (recouvrement, garantie contre l'insolvabilité) ne justifient pas ce prix pour des distributeurs connus, et les clients en seraient informés. Les titres négociables à court terme seraient les moins chers (environ 2,95 %), mais SAMBRELLE n'a pas de programme : à préparer pour la saison 2028, sa taille de groupe coté le permettant. Deux mesures réduisent le besoin : la centralisation des excédents de SAMBRELLE Deutschland (4,00 M€ en moyenne) et la cession des obligations détenues (environ 4 M€ le 1er octobre, question 3.6).

**Centralisation (items 3.3-03 et 3.3-04, euros, 91 jours).**

| Euros | Solde moyen | Sans centralisation | Avec centralisation |
|---|---:|---:|---:|
| SAMBRELLE SA (3,50 %) | − 10 000 000 | − 88 472 | |
| SAMBRELLE Deutschland (1,00 %) | + 4 000 000 | + 10 111 | |
| Compte centralisateur (3,50 %) | − 6 000 000 | | − 53 083 |
| Frais (3 × 2 000) | | | − 6 000 |
| **Total** | | **− 78 361** | **− 59 083** |
| **Gain** | | | **+ 19 278** |

Sans centralisation, le groupe emprunte à 3,50 % pour SAMBRELLE SA pendant que SAMBRELLE Deutschland place 4,00 M€ à 1,00 % : le gain vient de cet écart de 2,50 points sur 4,00 M€, diminué des frais. Le dispositif apporte aussi une vision quotidienne de la trésorerie du groupe, permet de réduire le montant du crédit de campagne et de négocier les conditions bancaires pour tout le groupe. Ses limites : une convention entre les sociétés doit organiser et rémunérer les avances de SAMBRELLE Deutschland ; la filiale perd la maîtrise de sa trésorerie ; le groupe dépend davantage de la Banque VERDALINE.

Pour **SAMBRELLE Asia**, les soldes sont en dollars de Singapour : la banque ne les compense pas avec le compte en euros, car il faudrait les convertir, avec un coût et un risque de change. Le gain de taux serait faible (3 000 000 × 0,20 % × 91 / 360 ≈ **1 517 SGD**), alors que la filiale a ses propres besoins (achats de juillet à septembre), dépend de son banquier local pour ses lignes de crédit, travaille dans un autre fuseau horaire et relève de règles locales (faits d'énoncé). L'intérêt du compte en dollars de Singapour est ailleurs : regrouper les dollars de Singapour du groupe pour régler les fabricants sans acheter de devises (question 3.7).

**Réponses tolérées** : coûts calculés sur des soldes moyens raisonnés, si la méthode est cohérente ; proposition de mobiliser la trésorerie disponible du groupe (soldes des filiales, réserve de 9,60 M€ placée en dépôt à terme jusqu'à l'emploi dans le programme) si le fait d'énoncé de l'annexe 3.3 est discuté (la réserve devra être reconstituée avant les paiements du programme) ; choix de PRAVELINE en complément d'un crédit de campagne réduit ; centralisation présentée comme un cash pooling physique « à solde nul » ; mention d'une fusion des échelles d'intérêts (centralisation notionnelle) comme variante.

**Erreurs fréquentes**
- Retenir comme besoin la somme des soldes négatifs (32,00 M€) au lieu du plus fort solde négatif.
- Confondre le flux net du mois et le solde cumulé.
- Calculer la centralisation en additionnant les soldes en euros et en dollars de Singapour.

**Références** : F07 § 4.1 (centralisation, cash pooling physique et notionnel, limites) et § 4.2 (financements à court terme) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 3.4 La plateforme PRAVELINE (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Notation par algorithme : lecture automatique des factures, des litiges et des historiques, comparaison avec les retards observés chez d'autres clients ; apports (rapidité, financement en 24 heures, sans dossier ni garantie, coût proche du marché) ; limites : règles non communiquées (« boîte noire »), données passées, biais possibles, refus de 8 % des créances dont celles d'une centrale en litige, partage de données commerciales ; le commentaire de M. MARQUESTAN est excessif : l'algorithme n'est ni infaillible ni neutre | 0,5 |
| 3.4-02 | Nouvel acteur : intermédiaire en ligne qui met en relation entreprises et investisseurs institutionnels, désintermède en partie les banques et les sociétés d'affacturage, crée de la concurrence ; risques pour SAMBRELLE : aucun engagement (commission révisable chaque mois, investisseurs qui peuvent se retirer en période de crise), recours en cas d'impayé, solidité financière d'une jeune société, cybersécurité ; complément et non substitut du crédit de campagne confirmé | 0,5 |

PRAVELINE remplace l'analyse du chargé d'affaires par un **algorithme** : chaque créance reçoit en quelques minutes une note fondée sur les données de facturation de SAMBRELLE, sur les retards de paiement observés chez les autres clients de la plateforme et sur des informations publiques. Cette automatisation permet un financement en 24 heures, sans dossier ni garantie, ajusté au jour le jour aux créances présentées, à un coût (4,20 %) proche de celui du crédit de campagne. Elle a des limites : les règles de calcul ne sont pas communiquées et SAMBRELLE ne peut pas contester une note ; l'algorithme apprend sur des données passées et peut reproduire des biais ou réagir brutalement à un événement nouveau ; il a refusé 8 % des créances, dont celles d'une centrale d'achat en litige, ce qui peut priver SAMBRELLE de financement au pire moment de la saison ; enfin, le raccordement donne à un tiers l'accès à des données commerciales sensibles (prix, remises, litiges avec les distributeurs). L'algorithme n'est pas « objectif » au sens où l'entend M. MARQUESTAN : il traduit les choix de ses concepteurs et la qualité de ses données.

PRAVELINE illustre le rôle des **nouveaux acteurs** de la finance numérique : une jeune société (créée en 2023) qui met en relation des entreprises et des investisseurs institutionnels, sans porter elle-même le risque. Elle désintermède en partie les banques et les sociétés d'affacturage, les oblige à baisser leurs prix et à accélérer leurs décisions. Pour SAMBRELLE, le risque tient à l'absence d'engagement : la commission peut changer chaque mois, les investisseurs peuvent se retirer en période de tension, la société elle-même peut disparaître, et SAMBRELLE garde le risque d'impayé (recours). PRAVELINE est donc un complément utile, pas un substitut à la relation bancaire et au crédit confirmé.

**Réponses tolérées** : rapprochement avec le financement participatif ou le prêt entre entreprises et investisseurs ; mention de la responsabilité en cas d'erreur de l'algorithme et de l'encadrement européen de l'IA, sans détail juridique ; mention du risque de cyberattaque sur le raccordement.

**Erreurs fréquentes**
- Décrire la plateforme sans l'appliquer à la saisonnalité de SAMBRELLE et au litige avec la centrale (`JUR-T13`).
- Développer la technique informatique de l'algorithme (hors programme UE 2) au lieu de ses effets financiers.
- Voir dans la plateforme un financement sans risque parce qu'il est rapide (`JUR-M02`).

**Références** : F06 § 6 (fintechs, plateformes, IA en finance : principes, avantages, risques) [S] ; programme 5.4.a et 5.4.b (l. 599-604), guide p. 51 [V].

---

### 3.5 Fonds d'ESTÉRANE Gestion et placement de l'excédent (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Rentabilités espérées : A **8,00 %**, O **3,00 %**, M **7,00 %** ; variances (n − 1) **288,00**, **50,00** et **144,00** %², écarts-types **16,97 %**, **7,07 %** et **12,00 %** | 0,5 |
| 3.5-02 | Covariances avec l'indice : A **180,00** %², O **36,00** %² ; bêtas **1,25** (A) et **0,25** (O) | 0,5 |
| 3.5-03 | Rentabilités exigées selon le MEDAF : A 4,0 % + 1,25 × 5,0 % = **10,25 %**, O **5,25 %** : les moyennes historiques sont inférieures, car la période de cinq ans est courte et marquée par 2022 (rentabilité moyenne de l'indice 7,00 % contre 9,00 % attendus) ; A amplifie les variations du marché (bêta 1,25), O est défensif (bêta 0,25) ; une moyenne passée n'est qu'une estimation fragile de la rentabilité espérée | 0,5 |
| 3.5-04 | Répartition prudente (20 / 80) : rentabilité **4,00 %**, variance 56,96 %², écart-type **7,55 %** ; équilibrée (50 / 50) : **5,50 %**, variance 105,50 %², écart-type **10,27 %** (covariance A-O = 0,35 × 16,97 × 7,07 = 42,00 %²) ; bêtas 0,45 et 0,75 | 0,5 |
| 3.5-05 | Fonds A : risque systématique 1,25² × 144 = **225,00** %² (**78,13 %** de la variance), risque spécifique **63,00** %² (écart-type 7,94 %) ; fonds O : 9,00 %² (18 %) ; seul le risque systématique est rémunéré, le risque spécifique s'élimine par la diversification | 0,5 |
| 3.5-06 | Diversification au sens de Markowitz (1952) : le risque d'un portefeuille dépend des covariances ; avec une corrélation de 0,35, l'écart-type de la répartition équilibrée (10,27 %) est inférieur à la moyenne pondérée des écarts-types (**12,02 %**, corrélation de 1) ; le gain croît quand la corrélation baisse ; il ne supprime pas le risque de marché commun aux deux fonds (2022) | 0,5 |
| 3.5-07 | Placement de l'excédent : horizon de trois mois, fonds nécessaires à l'automne 2028, priorité à la sécurité et à la liquidité ; risque de perte en capital (par exemple, non exigé : une baisse annuelle comme celle de 2022, − 8,60 % ou − 12,50 %, soit 1 290 000 € ou 1 875 000 € sur un an) ; les fonds ne conviennent pas ; support retenu : dépôt à terme (taux fixe ou variable avec floor, question 3.6), à défaut fonds monétaire ou titres négociables à court terme d'émetteurs de qualité | 0,5 |

**Rentabilité, risque et bêta (items 3.5-01 et 3.5-02, en %).** Écarts à la moyenne :

| Année | A − 8 | O − 3 | M − 7 | (A − 8)² | (O − 3)² | (M − 7)² | (A − 8)(M − 7) | (O − 3)(M − 7) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2022 | − 27 | − 9 | − 19 | 729 | 81 | 361 | 513 | 171 |
| 2023 | − 6 | 10 | 2 | 36 | 100 | 4 | − 12 | 20 |
| 2024 | 15 | − 1 | 11 | 225 | 1 | 121 | 165 | − 11 |
| 2025 | 9 | − 3 | 9 | 81 | 9 | 81 | 81 | − 27 |
| 2026 | 9 | 3 | − 3 | 81 | 9 | 9 | − 27 | − 9 |
| **Somme** | | | | **1 152** | **200** | **576** | **720** | **144** |
| **/ (n − 1) = 4** | | | | **288,00** | **50,00** | **144,00** | **180,00** | **36,00** |

| | A – Fonds actions | O – Fonds obligataire | M – Indice |
|---|---:|---:|---:|
| Rentabilité espérée | **8,00 %** | **3,00 %** | **7,00 %** |
| Écart-type | √288 = **16,97 %** | √50 = **7,07 %** | √144 = **12,00 %** |
| Bêta = covariance / 144 | 180 / 144 = **1,25** | 36 / 144 = **0,25** | 1 |
| Rentabilité exigée (MEDAF) | **10,25 %** | **5,25 %** | 9,00 % |

**Interprétation (item 3.5-03).** Le fonds actions amplifie les mouvements du marché : quand l'indice varie de 1 %, il varie en moyenne de 1,25 % ; le fonds obligataire n'en suit qu'un quart. Plus risqué, le fonds A a la rentabilité moyenne la plus élevée, conformément au lien entre risque et rentabilité. Les moyennes historiques restent toutefois inférieures aux rentabilités exigées selon le MEDAF (10,25 % et 5,25 %) : sur cinq ans, l'année 2022 pèse lourd et l'indice lui-même n'a rapporté que 7,00 % en moyenne, contre 9,00 % attendus. Rapportés à la rentabilité moyenne réalisée par le marché, les deux fonds se situent près de la droite du MEDAF pour A (8,00 % contre 4,0 % + 1,25 × 3,0 % = 7,75 %) et en dessous pour O (3,00 % contre 4,75 %). Une moyenne de cinq rentabilités annuelles est une estimation fragile : elle ne dit rien de ce que les fonds rapporteront sur trois mois.

**Deux répartitions (item 3.5-04).** Covariance des deux fonds : 0,35 × 16,97 × 7,07 = **42,00** %².

| | Prudente (20 % A, 80 % O) | Équilibrée (50 % A, 50 % O) |
|---|---:|---:|
| Rentabilité espérée | 0,2 × 8 + 0,8 × 3 = **4,00 %** | **5,50 %** |
| Variance | 0,04 × 288 + 0,64 × 50 + 2 × 0,2 × 0,8 × 42 = **56,96** %² | 0,25 × 288 + 0,25 × 50 + 2 × 0,25 × 42 = **105,50** %² |
| **Écart-type** | **7,55 %** | **10,27 %** |
| Écart-type sans diversification (corrélation de 1) | 9,05 % | **12,02 %** |
| Bêta | 0,45 | 0,75 |
| Rentabilité d'une année comme 2022 | − 8,60 % | − 12,50 % |

**Risque systématique et risque spécifique (item 3.5-05).** Le risque total d'un fonds se décompose en un risque **systématique**, lié au marché et mesuré par le bêta (bêta² × variance de l'indice), et un risque **spécifique**, propre aux titres du fonds. Pour A : 1,25² × 144 = **225,00** %², soit **78,13 %** de la variance de 288,00 ; risque spécifique 63,00 %² (écart-type 7,94 %). Pour O : 0,25² × 144 = 9,00 %², soit 18 % seulement : son risque vient surtout des taux d'intérêt, qui ne sont pas le facteur mesuré par l'indice actions. Le risque spécifique peut être éliminé en diversifiant ; le risque systématique ne le peut pas : c'est le seul que le marché rémunère (MEDAF).

**Diversification (item 3.5-06).** Selon Markowitz (1952), le risque d'un portefeuille dépend des covariances entre les titres, pas seulement de leurs risques propres. Les deux fonds n'étant pas parfaitement corrélés (0,35), l'écart-type de la répartition équilibrée (10,27 %) est inférieur à la moyenne pondérée des écarts-types (12,02 %) : la diversification réduit le risque de 1,75 point sans réduire la rentabilité espérée. Plus la corrélation est faible, plus le gain est grand ; avec une corrélation de 1, il disparaît. La diversification ne protège pas contre une baisse commune : en 2022, les deux fonds ont perdu en même temps (− 19 % et − 6 %).

**Placement de l'excédent (item 3.5-07).** L'excédent de 15 000 000 € est placé pour trois mois et doit être disponible pour l'automne 2028 : le critère premier est la sécurité du capital et la liquidité, avant la rentabilité. Les deux répartitions ont des écarts-types annuels de 7,55 % et 10,27 % ; une baisse annuelle comme celle de 2022 (− 8,60 % ou − 12,50 %) ferait perdre 1 290 000 € ou 1 875 000 € sur un an. Les horizons diffèrent (un an pour ces pertes, trois mois pour le placement), mais l'ordre de grandeur suffit : une perte de quelques pour cent sur trois mois effacerait les intérêts d'un dépôt (environ 100 000 € sur la période, question 3.6). Les fonds d'ESTÉRANE Gestion conviennent à un excédent durable placé sur plusieurs années, pas à une trésorerie saisonnière. Support retenu : un **dépôt à terme**, à taux fixe ou à taux variable couvert par un floor (question 3.6), ou à défaut un fonds monétaire ou des titres négociables à court terme d'émetteurs de qualité, dont l'échéance ne dépasse pas le besoin de l'automne.

**Réponses tolérées** : variances calculées sur n (230,40 ; 40,00 ; 115,20 %², bêtas inchangés) si la convention est signalée ; écarts-types et variances exprimés en décimales (0,1697 ; 0,0288) ; ratios de Sharpe calculés en complément ; comparaison au MEDAF fondée sur la rentabilité moyenne de l'indice, si elle est expliquée.

**Erreurs fréquentes**
- Calculer la variance sur n au lieu de n − 1 sans le dire, ou diviser la covariance par la variance du fonds au lieu de celle de l'indice.
- Calculer l'écart-type d'une répartition comme la moyenne pondérée des écarts-types.
- Conclure sur la seule rentabilité espérée en oubliant l'horizon de trois mois et le risque de perte.

**Références** : F02 § 2 (MEDAF, bêta) [S] ; F10, lignes « Markowitz (1952) » et « Sharpe (1964) » [V programme 5.3 ; MEDAF au programme 5.2] ; F07 § 4.2 (placements à court terme) [S] ; programme 5.2.b, 5.3.a à 5.3.c et 6.1.b, guide p. 74-77 [V].

---

### 3.6 Obligations détenues et dépôt couvert par un floor (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Prix pour 100 € : **100,00** à 3,20 % ; **97,78** à 4,00 % ; **102,29** à 2,40 % ; ligne de 40 000 titres : **4 000 000 €**, **3 911 197 €** (**− 88 803 €**, − 2,22 %) et **4 091 570 €** (**+ 91 570 €**, + 2,29 %) | 0,5 |
| 3.6-02 | Relation inverse entre la valeur et le taux (flux fixes actualisés à un taux plus élevé) ; pour information, non exigé : sensibilité d'environ − 2,82 (duration 2,91 ans) ; la cession prévue le 1er octobre rend la perte réelle : SAMBRELLE est exposée à une hausse des taux d'ici là ; conservées jusqu'en 2030, les obligations seraient remboursées au pair ; arbitrage avec le crédit de campagne | 0,5 |
| 3.6-03 | Floor : Euribor **1,90 %** : intérêts **75 833 €**, versement **32 229 €**, prime **8 342 €**, produit net **99 721 €**, taux effectif **2,63 %** ; Euribor **3,30 %** : intérêts **128 917 €**, versement nul, produit net **120 575 €**, taux effectif **3,18 %** | 0,5 |
| 3.6-04 | Option de taux de gré à gré : le floor garantit un taux plancher de 2,75 % + 0,10 − 0,22 = **2,63 %** en laissant le bénéfice d'une hausse ; prime **8 342 €** = valeur intrinsèque **3 792 €** (le floor est dans la monnaie, l'Euribor étant à 2,65 %) + valeur temps **4 550 €** | 0,5 |
| 3.6-05 | Dépôt à taux fixe : **102 375 €** (2,70 %) dans les deux scénarios ; floor moins bon de **2 654 €** si l'Euribor baisse à 1,90 %, meilleur de **18 200 €** s'il monte à 3,30 % ; équivalence pour un Euribor de 2,70 + 0,22 − 0,10 = **2,82 %** ; choix argumenté selon l'anticipation des taux et l'aversion au risque | 0,5 |

**Obligations détenues (items 3.6-01 et 3.6-02).**

| Prix pour 100 € | Taux actuariel | Prix | Ligne de 40 000 titres | Variation |
|---|---:|---:|---:|---:|
| Taux actuel | 3,20 % | 100,00 | 4 000 000 € | — |
| Hausse | 4,00 % | 3,20 × (1 − 1,04⁻³) / 0,04 + 100 × 1,04⁻³ = **97,78** | **3 911 197 €** | **− 88 803 €** (− 2,22 %) |
| Baisse | 2,40 % | **102,29** | **4 091 570 €** | **+ 91 570 €** (+ 2,29 %) |

La valeur d'une obligation à taux fixe est la somme de flux fixes actualisés au taux du marché : si ce taux monte, la valeur baisse, car un acheteur exige que le coupon de 3,20 % lui procure 4,00 %. La duration de 2,91 ans donne une sensibilité de − 2,82 : une variation de 0,80 point fait varier le prix d'environ 2,25 % ; la variation exacte est un peu plus faible à la hausse (− 2,22 %) et un peu plus forte à la baisse (+ 2,29 %). La perte n'existe que si les titres sont vendus : la cession prévue le 1er octobre expose SAMBRELLE à une hausse des taux d'ici là ; conservées jusqu'en 2030, les obligations seraient remboursées au pair. M. MARQUESTAN doit comparer la cession (environ 4 M€ disponibles, avec un risque de 88 803 € de perte) au tirage du crédit de campagne à 3,50 %, qui conserverait un placement à 3,20 %.

**Dépôt couvert par le floor (items 3.6-03 et 3.6-04, euros).**

| Euribor 3 mois au 3 janvier 2028 | 1,90 % | 3,30 % |
|---|---:|---:|
| Intérêts du dépôt : 15 000 000 × (Euribor + 0,10 point) × 91 / 360 | 75 833 | 128 917 |
| Versement du floor : 15 000 000 × max (0 ; 2,75 % − Euribor) × 91 / 360 | 32 229 | 0 |
| Prime : 15 000 000 × 0,22 % × 91 / 360 | − 8 342 | − 8 342 |
| **Produit net** | **99 721** | **120 575** |
| **Taux effectif** | **2,63 %** | **3,18 %** |
| Dépôt à taux fixe (2,70 %) | 102 375 | 102 375 |
| Écart floor − taux fixe | − 2 654 | + 18 200 |

Le floor est une option de taux de gré à gré : contre une prime, la banque verse la différence entre 2,75 % et l'Euribor si celui-ci est inférieur. Le placement à taux variable couvert procure au minimum 2,75 % + 0,10 − 0,22 = **2,63 %**, et davantage si les taux montent (3,18 % à 3,30 %). La prime de **8 342 €** se décompose en une **valeur intrinsèque** de 15 000 000 × (2,75 % − 2,65 %) × 91 / 360 = **3 792 €** (le floor serait exercé si l'Euribor restait à son niveau du jour) et une **valeur temps** de **4 550 €**, qui rémunère la possibilité d'une baisse d'ici au 3 janvier.

**Comparaison et recommandation (item 3.6-05).** Le dépôt à taux fixe rapporte 102 375 € quel que soit l'Euribor : il fait renoncer à la hausse. Le floor rapporte 2 654 € de moins si les taux baissent et 18 200 € de plus s'ils montent ; les deux placements sont équivalents pour un Euribor de **2,82 %** au 3 janvier. Si M. MARQUESTAN anticipe une stabilité ou une baisse des taux, le dépôt fixe est préférable ; s'il veut un plancher tout en gardant la hausse, le floor convient. Dans les deux cas, le capital est garanti et le placement est adapté à l'horizon de trois mois.

**Réponses tolérées** : prix de 97,8 et 102,3 ; floor présenté comme une assurance contre la baisse des taux ; recommandation du dépôt fixe pour sa simplicité ou du floor pour l'option de hausse, si l'écart et le point mort sont commentés.

**Erreurs fréquentes**
- Appliquer le prix d'exercice du floor à l'Euribor majoré de la marge.
- Oublier la prime dans le produit net, ou la calculer sur un an au lieu de 91 jours.
- Croire qu'une obligation à taux fixe ne présente aucun risque parce que son coupon est fixe.

**Références** : F07 § 2.1 (exposition et relation valeur-taux), § 2.3 (instruments optionnels, prime donnée, valeur intrinsèque et valeur temps) et § 2.4 (choix d'une couverture) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.2.a à 6.2.c, guide p. 78 [V].

---

### 3.7 Le dollar de Singapour (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.7-01 | Position au 6 septembre 2027 : 1 300 000 − 7 300 000 = **− 6 000 000 SGD**, position **courte** et ouverte ; contre-valeur au comptant **− 4 054 054 €** ; risque : une hausse du dollar de Singapour (baisse du cours au certain) renchérit le paiement | 0,5 |
| 3.7-02 | Cours à terme = 1,4800 × (1 + 1,80 % × 91 / 360) / (1 + 2,60 % × 91 / 360) = **1,4770** ; points de swap **− 30** ; l'euro cote en **déport** (le dollar de Singapour en report), le taux du dollar de Singapour étant inférieur à celui de l'euro | 0,5 |
| 3.7-03 | Coût de l'achat à terme : 6 000 000 / 1,4770 = **4 062 288 €**, contre 4 054 054 € au comptant du jour (**8 234 €** de plus, effet du déport) ; coût certain, renonciation à une baisse du dollar de Singapour ; sans couverture : 4 285 714 € à 1,4000 | 0,5 |
| 3.7-04 | Techniques internes : facture en euros (risque transféré aux fabricants, mais surcoût de 2 % ≈ **98 649 €** sur 7 300 000 SGD ; position résiduelle longue de 1 300 000 SGD) ; compensation avec SAMBRELLE Asia (position réduite à **− 3 000 000 SGD**, couverture naturelle par les ventes en Asie, mais trésorerie de la filiale à préserver pour ses propres achats et créance en euros qui lui fait porter un risque) ; avance ou retard de paiement (selon l'anticipation, limité par les délais des fabricants et le coût de financement) | 0,5 |
| 3.7-05 | Prime : 1,10 % × 6 000 000 / 1,4800 = **44 595 €** ; valeur intrinsèque 6 000 000 / 1,4800 − 6 000 000 / 1,4900 = **27 208 €**, valeur temps **17 386 €** ; à **1,4000** : exercice, 4 026 846 € + prime = **4 071 440 €** ; à **1,5600** : abandon, 3 846 154 € + prime = **3 890 748 €** (résultats intermédiaires non arrondis) | 0,5 |
| 3.7-06 | Comparaison : à 1,4000, le terme coûte **9 152 €** de moins que l'option ; à 1,5600, l'option coûte **171 540 €** de moins ; cours d'indifférence 6 000 000 / (4 062 288 − 44 595) = **1,4934** ; coût maximal de l'option 4 071 440 € ; recommandation argumentée (option si le dollar de Singapour peut baisser, terme si la priorité est le coût certain, éventuellement après compensation avec SAMBRELLE Asia) | 0,5 |

**Position (item 3.7-01).** SAMBRELLE SA doit payer 7 300 000 SGD et recevoir 1 300 000 SGD le même jour : sa position est **courte** de **6 000 000 SGD**, ouverte tant qu'elle n'est pas couverte. Au comptant, elle représente 6 000 000 / 1,4800 = **4 054 054 €**. En cotation au certain, une baisse du cours (le dollar de Singapour s'apprécie) renchérit le paiement : à 1,4000, il coûterait 4 285 714 €, soit 231 660 € de plus.

**Cours à terme et achat à terme (items 3.7-02 et 3.7-03).** Cours à terme = 1,4800 × (1 + 0,018 × 91 / 360) / (1 + 0,026 × 91 / 360) = 1,4800 × 1,004550 / 1,006572 = **1,4770** ; points de swap **− 30**. Le taux du dollar de Singapour étant inférieur à celui de l'euro, un euro vaut moins de dollars de Singapour à terme qu'au comptant : l'euro cote en **déport** et le dollar de Singapour en report. L'achat à terme fixe le coût à 6 000 000 / 1,4770 = **4 062 288 €**, soit 8 234 € de plus qu'au comptant du jour : c'est l'écart de taux entre les deux devises, pas une commission. Le coût est certain, sans prime, mais SAMBRELLE renonce au gain si le dollar de Singapour baisse.

**Techniques internes (item 3.7-04).**
- **Facturation en euros** : le risque passe aux fabricants, qui demandent 2 % de plus, soit 7 300 000 / 1,4800 × 2 % ≈ **98 649 €** : plus que la prime de l'option (44 595 €) et que le coût du déport (8 234 €). La technique est simple mais chère, et la position de SAMBRELLE SA ne devient pas nulle : il lui resterait l'encaissement de 1 300 000 SGD de SAMBRELLE Asia, soit une position **longue** de 1 300 000 SGD (sauf à facturer aussi la filiale en euros).
- **Compensation avec SAMBRELLE Asia** : la filiale règle 3 000 000 SGD de la facture sur son excédent et SAMBRELLE SA la rembourse en euros en décembre. La position de SAMBRELLE SA tombe à **− 3 000 000 SGD**, sans frais de change : le groupe utilise les dollars de Singapour qu'il gagne en Asie (couverture naturelle) ; le compte en dollars de Singapour de la question 3.3 faciliterait ces règlements. Limites : SAMBRELLE Asia doit garder de quoi payer ses propres achats de juillet à septembre, et sa créance en euros lui fait porter un risque de change jusqu'en décembre ; les conditions de l'avance entre sociétés sont des faits d'énoncé.
- **Avance ou retard de paiement** : payer plus tôt si le dollar de Singapour doit monter, plus tard s'il doit baisser ; la technique repose sur une anticipation, coûte de la trésorerie (payer en juin mobilise 4 054 054 € trois mois plus tôt) et dépend de l'accord des fabricants.

**Option d'achat de dollars de Singapour (items 3.7-05 et 3.7-06, euros).** Prime : 1,10 % × 6 000 000 / 1,4800 = **44 595 €**. Le prix d'exercice de 1,4900 permet d'acheter les dollars de Singapour plus avantageusement qu'au comptant du jour (plus de dollars par euro) : l'option est dans la monnaie, avec une valeur intrinsèque de 6 000 000 / 1,4800 − 6 000 000 / 1,4900 = **27 208 €** et une valeur temps de 44 594,59 − 27 208,42 = **17 386 €**.

| Cours le 6 septembre 2027 | 1,4000 (hausse du SGD) | 1,5600 (baisse du SGD) |
|---|---:|---:|
| Exercice de l'option | oui (1,4000 < 1,4900) | non |
| Coût des 6 000 000 SGD | 6 000 000 / 1,4900 = 4 026 846 | 6 000 000 / 1,5600 = 3 846 154 |
| **Coût net avec l'option** (prime comprise, non arrondie) | **4 071 440** | **3 890 748** |
| Achat à terme | 4 062 288 | 4 062 288 |
| Sans couverture | 4 285 714 | 3 846 154 |
| Écart terme − option | − 9 152 | + 171 540 |

L'option plafonne le coût à **4 071 440 €**, soit 9 152 € de plus que le terme dans le pire des cas, et laisse le bénéfice d'une baisse du dollar de Singapour (171 540 € d'économie à 1,5600). Elle devient préférable au terme dès que le cours dépasse 6 000 000 / (4 062 288 − 44 595) = **1,4934**. Recommandation possible : commencer par la compensation avec SAMBRELLE Asia (3 000 000 SGD sans coût de change), puis couvrir le solde par l'option si le groupe accepte de payer la prime pour garder la possibilité de gain, ou par l'achat à terme si le conseil privilégie un coût certain et nul en prime.

**Réponses tolérées** : cours à terme de 1,4770 obtenu par une formule approchée (comptant × [1 + (taux SGD − taux euro) × 91 / 360]) ; montants arrondis à la dizaine d'euros ; recommandation du terme ou de l'option, si le coût maximal, le cours d'indifférence et l'anticipation sont discutés ; mention des garanties externes (assureur-crédit) comme sans objet pour un importateur.

**Erreurs fréquentes**
- Qualifier de longue la position d'un importateur, ou oublier l'encaissement de 1 300 000 SGD.
- Inverser le report et le déport en cotation au certain.
- Exercer l'option quand le cours est supérieur au prix d'exercice, ou oublier la prime dans le coût net.
- Présenter la facturation en euros comme gratuite alors que les fabricants demandent 2 % de plus.

**Références** : F07 § 3.1 (cotation, position), § 3.2 (techniques internes : termaillage, netting, facturation) et § 3.3 (terme, options : prime donnée, valeur intrinsèque et valeur temps) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].
