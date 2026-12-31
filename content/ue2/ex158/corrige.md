# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 158 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital, F06 marchés financiers, finance comportementale et innovations, F07 risques de taux et de change, trésorerie, climat et matières premières, F08 gouvernance, ESG et financements durables, F09 éthique, conformité et réglementation bancaire, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels avant et après impôt de l'obligation convertible sans et avec conversion, de l'obligation verte européenne, de l'obligation classique de comparaison et du crédit ; coût des capitaux propres ; valeurs de l'obligation selon le taux ; intérêts sans et avec centralisation, soldes nets et gain ; swap payeur et cap dans les deux scénarios, valeur intrinsèque et valeur temps ; position en livres turques, vente à terme et option de vente ; achat à terme de quotas ; barème, liste noire, hors-programme ; interpolations, structure financière et capital, économie de coupon, plateforme, titrisation, placements, comparaison des couvertures de taux et de change, quotas vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un décaissement annuel erroné repris dans l'interpolation, un solde net erroné repris dans le gain de la centralisation, un cours à terme erroné repris dans la comparaison avec l'option, ou un nombre de quotas erroné repris dans les trois scénarios).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Obligation convertible, obligation verte européenne ou crédit : coûts, structure financière et dilution, nouvel outil, théories du financement, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 2.2 Contraintes prudentielles et notation interne des banques ; financement direct ou intermédié | `2.2.b` Mettre en œuvre la déontologie, la conformité et l'organisation déontologique (réglementation bancaire : principes du comité de Bâle) ; `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle | 1,5 |
| 2.3 Coût des capitaux propres par le MEDAF, prime exigée par l'actionnaire, coût de la convertible convertie | `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché ; `5.2.c` Maîtriser les principaux modèles d'évaluation du risque financier utilisés en finance | 2 |
| 2.4 Plateforme d'affacturage inversé : numérique et algorithmes, coût et gains, nouveaux acteurs | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1,5 |
| 2.5 Centralisation des soldes ; titrisation ou ligne de crédit ; placement de l'excédent | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement | 2 |
| 2.6 Exposition, valeur de l'obligation et taux ; swap payeur et cap | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 2,5 |
| 2.7 Livre turque : position, cours à terme et déport, techniques internes, vente à terme et option | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| 2.8 Quotas d'émission : achat à terme et risque de transition | `6.4.a` Sensibiliser aux instruments de couverture des risques physiques et financiers liés au changement climatique et à la raréfaction des ressources naturelles | 1 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 2.1-01 à 2.1-03 ; 7.2.b = 0,5 avec 2.1-04 ; 7.2.c = 1 avec 2.1-05 et 2.1-06 ; 7.2.d = 0,5 avec 2.1-07) ; 2.2 = 1 point (2.2.b avec 2.2-01 et 2.2-02) ; 5.1 = 0,5 point (5.1.a avec 2.2-03) ; 5.2 = 2 points (5.2.a = 0,5 avec 2.3-02 ; 5.2.c = 1,5 avec 2.3-01, 2.3-03 et 2.3-04) ; 5.4 = 1,5 point (5.4.a = 0,5 avec 2.4-01 ; 5.4.b = 1 avec 2.4-02 et 2.4-03) ; 6.1 = 2 points (6.1.a = 1 avec 2.5-01 et 2.5-02 ; 6.1.b = 1 avec 2.5-03 et 2.5-04) ; 6.2 = 2,5 points (6.2.a = 0,5 avec 2.6-01 ; 6.2.b = 1 avec 2.6-02 et 2.6-05 ; 6.2.c = 1 avec 2.6-03 et 2.6-04) ; 6.3 = 3 points (6.3.a = 0,5 avec 2.7-01 ; 6.3.b = 0,5 avec 2.7-02 ; 6.3.c = 0,5 avec 2.7-03 ; 6.3.d = 1,5 avec 2.7-04 à 2.7-06) ; 6.4 = 1 point (6.4.a avec 2.8-01 et 2.8-02). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les huit questions se traitent indépendamment les unes des autres ; les questions 2.7 et 2.8 arrivent en fin de dossier et ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les conditions de l'obligation convertible, de l'obligation verte européenne, du crédit, de la plateforme, de la convention de trésorerie, de la titrisation, des placements, du swap, du cap, de l'option de change et du marché des quotas sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable de la convertible ou de la titrisation ne sont attendus (exclusions de 6.1 et 7.2). Les contraintes prudentielles des banques s'analysent en principe, sans aucun ratio calculé (exclusion de 2.2.b). Le bêta est fourni ; la valeur de l'option de conversion n'est pas demandée : seuls le coût sans conversion, le coût en cas de conversion au cours attendu et la dilution sont calculés. Les primes du cap et de l'option de change sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). Le dossier finance le programme de 80,00 M€ au niveau de LEVANDRE, périmètre et actionnariat inchangés : ni la valeur du groupe ou de LEVANDRE Saveurs, ni les décisions du début de 2027 ne sont attendues.

---

### 2.1 Obligation convertible, obligation verte européenne ou crédit ; structure financière ; théories du financement (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | A sans conversion : flux 0 avant impôt 60,00 − 0,90 = 59,10, après impôt 59,10 + 25 % × 0,90 = **59,325** ; coupon 1,05, soit **0,7875** après impôt, **60,7875** la 5e année ; valeur actuelle à 1,50 % **59,4620** ; VAN **− 0,1370** à 1,50 % et **+ 1,2693** à 2,00 % (58,0557 fournie) ; coût après impôt **1,55 %** (2,07 % avant impôt, fourni) | 0,5 |
| 2.1-02 | B : flux 0 avant impôt 60,00 − 0,30 − 0,06 = 59,64, après impôt **59,73** ; décaissement annuel 2,52 + 0,04 = 2,56, soit **1,92** après impôt, **61,92** la 7e année ; valeur actuelle à 3,00 % **60,7476** ; VAN **− 1,0176** et **+ 0,8306** ; coût après impôt **3,28 %** (4,37 % avant impôt) ; C : flux 0 après impôt 39,60 + 0,10 = **39,70** ; décaissement de l'année k = 5,00 + 3,00 % × capital dû (6,20 ; 6,05 ; … ; 5,15) ; VAN **− 0,30** à 3,00 % et **+ 0,5043** à 3,50 % ; coût après impôt **3,19 %** (4,25 % avant impôt) | 0,5 |
| 2.1-03 | Commentaire : A paraît de loin la moins chère (1,55 % après impôt), mais ce coût ignore la conversion : le coupon faible rémunère les porteurs avec l'option de devenir actionnaires (question 2.3) ; l'affirmation de M. SERVIGNAT est donc trompeuse ; C est la dette la moins chère (3,19 %), mais limitée à 40,00 M€, à taux variable, amortissable, avec sûretés et engagement de ratio ; B coûte 0,09 point de plus que C, sans sûreté ni ratio, in fine sur 7 ans ; les écarts de durée et de profil (in fine, amortissable) limitent la comparaison | 0,5 |
| 2.1-04 | Avant : DFN **150,00**, **2,08** fois l'EBITDA, **0,48** fois les capitaux propres ; 60,00 M€ empruntés (A non convertie, B, ou C complété par A ou B, et 20,00 de trésorerie) : DFN **230,00**, **3,19** et **0,74** ; marge sous l'engagement de 3,50 : 22,00 M€ de DFN, ou une baisse de l'EBITDA jusqu'à 65,71 M€ ; après conversion de A : DFN **170,00**, capitaux propres **370,00**, **2,36** et **0,46** ; capital après conversion (13 500 000 actions) : porteurs **11,11 %**, TALBÉROT **13,33 %**, BAUDRESSE **8,00 %**, salariés **2,67 %**, public **64,89 %** ; commentaire : la dette porte le levier près du plafond du crédit ; la convertible est une dette tant qu'elle n'est pas convertie, puis désendette sans décaissement, au prix d'une dilution qui fait passer TALBÉROT sous 15 % | 0,5 |
| 2.1-05 | Obligation verte européenne : appellation réservée aux émissions qui respectent la norme européenne volontaire ; produit affecté en totalité à des dépenses conformes à la taxonomie (74,00 M€ conformes ≥ 60,00 M€, soit 81,08 % de la partie conforme ; les chaudières de la Marne en sont exclues), fiche d'information, rapports d'affectation, examinateur externe enregistré auprès de l'AEMF ; coûts propres : 0,06 M€ à l'origine et 0,04 M€ par an ; économie de coupon **0,09 M€** par an (0,15 point sur 60,00 M€), **0,05 M€** net des frais annuels ; coût après impôt **3,28 %** par interpolation (3,27 % exact) contre **3,32 %**, soit **0,04 point** d'avantage (0,05 point au calcul exact) | 0,5 |
| 2.1-06 | Avantages : petite économie de coupon (« greenium »), accès à des investisseurs à objectif durable, diversification au-delà des banques réticentes, taux fixe, in fine sur 7 ans (le remboursement en 2034 suit les gains du programme), aucune sûreté ni engagement de ratio, crédibilité de la stratégie de transition ; limites : avantage presque absorbé par les frais, programme de 60 M€ au moins à affecter en totalité et à documenter (biomasse), rapports et examens annuels, risque de réputation en cas d'écart (écoblanchiment), coût fixe élevé pour une taille modeste et un titre peu liquide, échéance unique de 60 M€ à refinancer | 0,5 |
| 2.1-07 | Financement hiérarchique (Myers et Majluf, 1984) : trésorerie, puis dette, puis hybride, l'émission d'actions en dernier, d'autant que le conseil juge le cours trop bas ; la convertible limite le coût de l'asymétrie d'information (actions émises à 40 €, 25 % au-dessus du cours, seulement si le cours monte) ; théorie du compromis (Myers, 1977) : économie d'impôt sur les intérêts contre coûts de difficultés financières, avec un levier pro forma de 3,19 près du plafond de 3,50 et des risques propres (sucre, carbone, Turquie) ; coûts d'agence (Jensen et Meckling, 1976) : sûretés, engagement de ratio, conversion qui associe les porteurs à la hausse ; signal (Ross, 1977) ; recommandation argumentée, par exemple **C de 40,00 M€ couvert + A de 20,00 M€** (ou B de 60,00 M€) | 0,5 |

**Coût de l'obligation convertible sans conversion (item 2.1-01, M€).** Le coût est le taux qui égalise le montant obtenu à la date 0 et la valeur actuelle des décaissements après impôt (annexe 2.10). Montant obtenu : 60,00 − 1,50 % × 60,00 = 59,10 ; les frais, déductibles à la date 0, rapportent 0,225 d'impôt : **59,325**. Coupon annuel : 60,00 × 1,75 % = 1,05, soit 1,05 × 0,75 = **0,7875** après impôt ; la 5e année, avec le remboursement au pair : **60,7875**.

| Taux | Valeur actuelle des décaissements après impôt | VAN (59,325 − valeur actuelle) |
|---|---:|---:|
| 1,50 % | 0,7875 × [1 − 1,015^−5] / 0,015 + 60,00 × 1,015^−5 = 0,7875 × 4,7826 + 55,6956 = **59,4620** | **− 0,1370** |
| 2,00 % | 58,0557 (fournie) | **+ 1,2693** |

Coût après impôt = 1,50 % + 0,50 % × 0,1370 / (0,1370 + 1,2693) = **1,55 %** (2,07 % avant impôt).

**Coût de l'obligation verte européenne (item 2.1-02, M€).** Montant obtenu : 60,00 − 0,30 − 0,06 = 59,64 ; après impôt, 59,64 + 25 % × 0,36 = **59,73**. Décaissement annuel : coupon 2,52 + frais 0,04 = 2,56, soit **1,92** après impôt ; la 7e année, **61,92**.

À 3,00 % : 1,92 × [1 − 1,03^−7] / 0,03 + 60,00 × 1,03^−7 = 1,92 × 6,2303 + 48,7855 = **60,7476**, VAN = 59,73 − 60,7476 = **− 1,0176** ; à 3,50 % (58,8994 fournie), VAN = **+ 0,8306**. Coût après impôt = 3,00 % + 0,50 % × 1,0176 / (1,0176 + 0,8306) = **3,28 %** (3,27 % à la calculatrice financière ; 4,37 % avant impôt).

**Coût du crédit bancaire (item 2.1-02, M€).** Taux retenu : 2,60 % + 1,40 point, soit 4,00 %, 3,00 % après impôt. Montant obtenu : 40,00 − 0,40 = 39,60, soit **39,70** après l'économie d'impôt sur les frais. Décaissement après impôt de l'année k = amortissement 5,00 + intérêts × 0,75.

| Année | Capital dû en début d'année | Intérêts (4,00 %) | Décaissement avant impôt | Décaissement après impôt |
|---|---:|---:|---:|---:|
| 1 | 40,00 | 1,60 | 6,60 | 6,20 |
| 2 | 35,00 | 1,40 | 6,40 | 6,05 |
| 3 | 30,00 | 1,20 | 6,20 | 5,90 |
| … | … | … | … | … |
| 8 | 5,00 | 0,20 | 5,20 | 5,15 |

À 3,00 %, taux qui rémunère exactement le capital dû après impôt, la valeur actuelle des décaissements est égale au capital emprunté, 40,0000 (fournie) : VAN = 39,70 − 40,00 = **− 0,30** ; à 3,50 % (39,1957 fournie), VAN = **+ 0,5043**. Coût après impôt = 3,00 % + 0,50 % × 0,30 / (0,30 + 0,5043) = **3,19 %** (3,18 % à la calculatrice financière ; 4,25 % avant impôt). Les frais ajoutent environ 0,19 point au coût après impôt de 3,00 %.

| Coût | A sans conversion | B – Obligation verte européenne | C – Crédit |
|---|---:|---:|---:|
| Avant impôt (fourni) | 2,07 % | 4,37 % | 4,25 % |
| Après impôt | **1,55 %** | **3,28 %** | **3,19 %** |

**Commentaire (item 2.1-03).** Le classement apparent place la convertible loin devant, ce que M. SERVIGNAT retient. Mais ce coût suppose que les porteurs ne convertissent jamais, c'est-à-dire que le cours reste sous 40,00 € pendant cinq ans : c'est précisément le scénario dans lequel le programme aurait échoué. Si le cours monte, les porteurs reçoivent des actions dont la valeur dépasse le remboursement : le vrai coût est supporté par les actionnaires actuels, par la dilution (question 2.3). Entre les deux dettes classiques, C est un peu moins chère (0,09 point après impôt) mais ne couvre que 40,00 M€, est à taux variable (risque de taux traité à la question 2.6), amortissable dès la première année, assortie d'un nantissement, d'un engagement de ratio et d'une obligation de couverture. B est in fine sur 7 ans, à taux fixe et sans sûreté. Les durées et les profils de remboursement différant, l'écart de coût n'épuise pas la comparaison.

**Structure financière et dilution (item 2.1-04, M€).**

| Pro forma au 31/12/2026 | Avant le programme | 60,00 M€ empruntés (A non convertie, B, ou C complété par A ou B) | Après conversion de A |
|---|---:|---:|---:|
| Dettes financières | 190,00 | 250,00 | 190,00 |
| Trésorerie | 40,00 | 20,00 | 20,00 |
| Dette financière nette | **150,00** | **230,00** | **170,00** |
| Capitaux propres | 310,00 | 310,00 | **370,00** |
| DFN / EBITDA (72,00) | **2,08** | **3,19** | **2,36** |
| DFN / capitaux propres | **0,48** | **0,74** | **0,46** |

| Actionnaire (13 500 000 actions après conversion) | Actions | Part avant | Part après |
|---|---:|---:|---:|
| TALBÉROT Sucres | 1 800 000 | 15,00 % | **13,33 %** |
| BAUDRESSE Participations | 1 080 000 | 9,00 % | **8,00 %** |
| Salariés | 360 000 | 3,00 % | **2,67 %** |
| Public | 8 760 000 | 73,00 % | **64,89 %** |
| Anciens porteurs de l'obligation convertible | 1 500 000 | — | **11,11 %** |

Financé par la dette, le programme porte le rapport de la DFN à l'EBITDA de 2,08 à 3,19, près du plafond de 3,50 du crédit C : la marge n'est que de 22,00 M€ de dette, ou d'une baisse de l'EBITDA de 72,00 à 65,71 M€ (− 8,7 %), alors que l'EBITDA dépend du prix du sucre, du carbone et de la filiale turque. Le rapport aux capitaux propres reste modéré (0,74). La lecture pro forma est prudente : les décaissements s'étalent jusqu'en 2030 et le programme doit ajouter environ 8,00 M€ d'EBITDA à partir de 2031. Tant qu'elle n'est pas convertie, la convertible pèse comme une dette ; convertie, elle ramène le levier à 2,36 sans décaissement, mais dilue les actionnaires de 11,11 % : TALBÉROT passerait de 15,00 % à 13,33 %, ce qu'il refuse. Une augmentation de capital immédiate au cours de 32,00 € aurait demandé 1 875 000 actions au lieu de 1 500 000 : la convertible dilue moins, parce que l'action est émise 25 % plus cher, et seulement si le cours monte. LEVANDRE peut aussi remettre des actions existantes rachetées, ce qui évite la dilution mais consomme de la trésorerie. Les déterminants de la structure sont ici le niveau de levier accepté par les banques, la volatilité de l'EBITDA, la position des actionnaires de référence et le cours jugé bas.

**L'obligation verte européenne comme outil de financement (items 2.1-05 et 2.1-06).** L'obligation verte européenne est une obligation ordinaire qui porte une appellation protégée par une norme européenne volontaire : son produit doit être affecté en totalité, avant l'échéance, à des dépenses conformes à la taxonomie ; l'émetteur publie une fiche d'information avant l'émission, puis des rapports d'affectation chaque année jusqu'à l'affectation complète, le rapport établi après l'affectation complète faisant l'objet d'un examen, vérifiés par un examinateur externe enregistré auprès de l'AEMF (F08 § 5.2). Elle se distingue d'un financement indexé sur des objectifs de durabilité, dont le coût varie selon les résultats.
- **Conditions** : l'émission de 60,00 M€ tient dans les 74,00 M€ conformes (81,08 %) ; les chaudières de la Marne (6,00 M€) devront être financées autrement tant que l'origine du bois n'est pas documentée ; LEVANDRE doit tenir l'affectation et la documentation de 2027 à 2030.
- **Coûts** : 0,06 M€ à l'origine et 0,04 M€ par an pour la fiche, les rapports et les examens ; face à une obligation classique au coupon de 4,35 %, l'économie de coupon est de 60,00 × 0,15 % = **0,09 M€** par an, **0,05 M€** après les frais annuels ; après impôt, le coût passe de 3,32 % à **3,28 %** par interpolation : **0,04 point** (3,27 % et 0,05 point au calcul exact).
- **Avantages** : accès à des investisseurs qui cherchent des actifs verts, au moment où les banques limitent leur crédit ; taux fixe sur 7 ans ; remboursement in fine en 2034, après la montée des gains du programme ; aucune sûreté, aucun engagement de ratio ; signal de crédibilité de la stratégie de transition, cohérent avec l'état de durabilité que le groupe publie volontairement selon les ESRS.
- **Limites** : l'avantage financier est faible et instable ; les obligations d'affectation et de publication pèsent sur une équipe financière réduite ; un écart entre l'affichage et la réalité exposerait le groupe à un reproche d'écoblanchiment ; une émission de 60 M€ d'une société du compartiment B est peu liquide ; l'échéance unique de 60 M€ devra être refinancée en 2034.

**Théories du financement et recommandation (item 2.1-07).** Le financement hiérarchique de Myers et Majluf (1984) explique l'ordre : la trésorerie apporte d'abord 20,00 M€ ; vient ensuite la dette ; l'émission d'actions vient en dernier, d'autant que le conseil juge le cours trop bas : émettre des actions sous-évaluées transférerait de la valeur aux nouveaux actionnaires, et le marché lirait l'émission comme un signal de surévaluation. La convertible se place entre la dette et les actions : elle ne devient du capital que si le cours dépasse 40,00 €, ce qui réduit le coût de l'asymétrie d'information. La théorie du compromis (Myers, 1977) met en balance l'économie d'impôt sur les intérêts et les coûts de difficultés financières : à 3,19 fois l'EBITDA pro forma, près du plafond de 3,50, et avec un EBITDA exposé au sucre, au carbone et à la Turquie, la dette supplémentaire n'est plus gratuite. Les sûretés, l'engagement de ratio et l'obligation de couverture du crédit répondent aux coûts d'agence entre actionnaires et prêteurs (Jensen et Meckling, 1976) ; la conversion associe les porteurs à la hausse et réduit leur crainte d'une prise de risque excessive. Enfin, s'endetter pour un programme rentable est un signal de confiance des dirigeants (Ross, 1977).

Recommandation possible : **le crédit C de 40,00 M€**, la dette la moins chère, que les banques acceptent, couverte contre la hausse des taux (question 2.6), **et une obligation convertible réduite à 20,00 M€** (500 000 obligations) : la dilution potentielle est limitée à 4,00 % (TALBÉROT à 14,40 %), et la conversion ramènerait le rapport pro forma à 2,92 si le programme réussit, ce qui répond à BAUDRESSE. L'obligation verte européenne de 60,00 M€ est une solution défendable si le groupe veut se passer d'engagement de ratio et diversifier ses prêteurs, au prix d'un coût fixe et d'une échéance unique. Toute combinaison argumentée au regard des coûts, du levier, de la dilution et de la position des actionnaires est acceptée.

**Réponses tolérées** : coûts de 1,5 %, 3,3 % et 3,2 % ; coûts obtenus à la calculatrice financière sans interpolation (1,55 %, 3,27 % et 3,18 %) ; frais non déduits fiscalement, s'il le signale ; DFN rapportée aux capitaux propres en % (48,39 %, 74,19 %, 45,95 %) ; parts du capital après conversion calculées en droits de vote (identiques, une voix par action) ; convertible présentée pour partie en capitaux propres, s'il le signale sans développement comptable ; écart de coût entre l'obligation verte européenne et l'obligation classique de 0,04 ou de 0,05 point selon le coût retenu pour B ; recommandation de l'obligation verte européenne seule ou d'une autre combinaison argumentée.

**Erreurs fréquentes**
- Retenir le coupon de 1,75 % comme coût de la convertible et conclure qu'elle est la moins chère, sans parler de la conversion ni de la dilution.
- Oublier les frais annuels de l'obligation verte européenne, ou présenter son coupon comme dépendant d'objectifs de durabilité.
- Calculer le coût du crédit sur une annuité constante au lieu de l'amortissement constant (`JUR-T04`).
- Citer les théories sans les appliquer au cours jugé bas, au plafond de 3,50 et à la position de TALBÉROT (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel, tableau d'emprunt) [S] ; F07 § 4.2 (financements : emprunt bancaire, emprunt obligataire, coût, garanties, maturité) [S] ; F08 § 5.1 à § 5.3 (obligations vertes, norme européenne, examinateur externe, coût et intérêt d'un financement durable) [V règlement 2023/2631 pour la norme ; S pour le reste] ; F10, lignes « Myers et Majluf (1984) », « Myers (1977) », « Jensen et Meckling (1976) » et « Ross (1977) » [V programme] ; programme 7.2.a à 7.2.d, guide p. 81-82 [V].

---

### 2.2 Contraintes prudentielles et notation interne des banques ; financement direct ou intermédié (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Principes du comité de Bâle (Bâle III et sa finalisation, applicable dans l'UE depuis le 1er janvier 2025) : la banque doit détenir des fonds propres proportionnés aux risques de ses crédits ; un emprunteur moins bien noté (5 sur 10 au lieu de 4 depuis la séparation : perte du soutien de TALBÉROT, filiale turque, sucre, carbone) consomme plus de fonds propres par euro prêté, renchérit le crédit et réduit les limites internes par client (encours déjà de 70 M€) ; d'où le plafond de 40,00 M€ ; aucun ratio n'est à calculer | 0,5 |
| 2.2-02 | Exigences de liquidité : les crédits longs doivent être financés par des ressources stables, coûteuses au-delà de sept ou huit ans, d'où une durée limitée à 8 ans et un amortissement dès la première année ; la banque se protège par des sûretés, un engagement de ratio, une couverture du taux, et cherche des revenus annexes (centralisation, change) ; conséquences pour LEVANDRE : recours aux marchés (obligations, titrisation qui mobilise peu les fonds propres de la Banque VALBROSSE), amélioration de sa note par la maîtrise du levier et de l'exposition turque, relation suivie avec plusieurs banques | 0,5 |
| 2.2-03 | Financement **direct** : A et B (titres souscrits par des investisseurs, information publique, coût de marché, banques arrangeuses et placeuses sans prêter) ; financement **intermédié** : C (la banque prête sur son bilan, analyse le risque, prend des sûretés, relation de long terme) ; titrisation : financement par le marché de créances commerciales, le fonds dédié émettant des titres auprès d'investisseurs, la banque structurant l'opération sans porter le crédit ; choix selon la taille, la notoriété et la notation : LEVANDRE, cotée et de taille moyenne, peut accéder au marché, mais à un coût fixe élevé | 0,5 |

**Pourquoi les banques limitent leur crédit (items 2.2-01 et 2.2-02).** Les principes du comité de Bâle, mis en œuvre dans l'Union européenne par la finalisation de Bâle III applicable depuis le 1er janvier 2025, imposent aux banques de détenir des fonds propres d'autant plus importants que leurs crédits sont risqués, et de respecter des exigences de liquidité (F09 § 2). Pour la Banque CASTELMOIRE, LEVANDRE est devenue plus risquée depuis la séparation : elle a perdu l'appui d'un groupe sucrier, sa filiale turque évolue dans une économie à très forte inflation, ses coûts dépendent du sucre et du carbone. Sa notation interne, abaissée de 4 à 5, augmente les fonds propres que la banque doit mobiliser pour chaque euro prêté : le crédit devient plus coûteux pour la banque, qui le facture plus cher ou le rationne. Les limites internes par client, fixées selon la note, sont presque atteintes (70 M€ d'encours sur le groupe). Les exigences de liquidité obligent la banque à adosser ses crédits longs à des ressources stables : au-delà de sept ou huit ans, elles lui coûtent cher, d'où une durée de 8 ans et un amortissement constant. La banque protège enfin son risque par des sûretés (nantissement des équipements), un engagement de ratio qui lui permet d'exiger le remboursement si le levier dérive, et l'obligation de couvrir le taux, qui réduit le risque de défaut lié à une hausse des intérêts ; elle cherche à rentabiliser la relation par des services (centralisation, change, couvertures). La Banque VALBROSSE illustre l'autre réponse : plutôt que de prêter, elle arrange des émissions et une titrisation, qui mobilisent peu ses fonds propres. Pour LEVANDRE, la conséquence est une **désintermédiation partielle** de son financement et l'intérêt de maîtriser son levier et ses risques pour améliorer sa note.

**Financement direct ou intermédié (item 2.2-03).** L'obligation convertible et l'obligation verte européenne sont des **financements directs** : LEVANDRE émet des titres souscrits par des investisseurs, s'engage à les informer (fiche d'information, rapports d'affectation, information d'une société cotée) et paie un taux fixé par le marché ; les banques ne sont qu'arrangeuses et placeuses (F06 § 1). Le crédit C est un **financement intermédié** : la banque prête sur son bilan, produit une information privée sur LEVANDRE, supporte le risque et le maîtrise par des sûretés et un engagement de ratio. La titrisation est un financement de marché adossé aux créances : le fonds dédié achète les créances et se refinance par des titres placés auprès d'investisseurs ; la banque structure sans porter le crédit, et le coût dépend de la qualité des créances plus que de la note de LEVANDRE. Le choix dépend de la taille, de la maturité et de la notation (guide p. 72) : une société cotée de 420 M€ de chiffre d'affaires peut accéder au marché, mais les coûts fixes (frais, examens, information) pèsent sur des montants de 40 à 60 M€.

**Réponses tolérées** : présentation de la titrisation comme « intermédiée » si le rôle de la banque arrangeuse est discuté ; mention de la plateforme QUANTOREL comme nouvel intermédiaire ; évocation des coussins de fonds propres sans chiffre.

**Erreurs fréquentes**
- Calculer ou citer avec leur pourcentage des ratios prudentiels : seul le principe est attendu.
- Expliquer la réticence des banques par le seul niveau des taux, sans lien avec la notation et les fonds propres.
- Classer l'obligation verte européenne en financement intermédié parce qu'une banque la place.

**Références** : F09 § 2.1 et § 2.2 (Bâle III, finalisation, effets sur le crédit, notation) [V pour la date d'application ; S pour les mécanismes] ; F06 § 1 (financement direct et indirect) [V guide p. 72] ; programme 2.2.b et 5.1.a, guide p. 61 et p. 72 [V].

---

### 2.3 Coût des capitaux propres et coût de la convertible convertie (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Coût des capitaux propres = 4,0 % + 1,20 × 5,0 % = **10,00 %** ; prime de risque de l'action 6,00 points ; bêta supérieur à 1 : l'action amplifie les variations du marché (levier opérationnel et financier, prix du sucre et du carbone, Turquie) | 0,5 |
| 2.3-02 | L'actionnaire exige plus que le prêteur : il est payé en dernier (créancier résiduel), sans rémunération ni remboursement promis, et supporte la variabilité du résultat et du cours ; le prêteur a un taux contractuel, une priorité de remboursement, des sûretés et un engagement de ratio ; les intérêts sont en outre déductibles (coût de C de 3,19 % après impôt contre 10,00 %) ; seule la part systématique du risque est rémunérée | 0,5 |
| 2.3-03 | A convertie : remise de 1 500 000 actions × 48,00 € = **72,00 M€** la 5e année ; flux après impôt 59,325 ; 0,7875 ; … ; 72,7875 ; valeur actuelle à 5,50 % **58,4525** ; VAN **− 0,4983** à 5,00 % (59,8233 fournie) et **+ 0,8725** à 5,50 % ; coût après impôt **5,18 %** (5,67 % avant impôt) | 0,5 |
| 2.3-04 | Comparaison : 5,18 % au lieu de 1,55 % sans conversion (3,63 points de plus) mais moins que les 10,00 % des capitaux propres (4,82 points de moins), parce que les actions sont émises à 40,00 €, 25 % au-dessus du cours, et que les coupons sont déductibles ; plus le cours de 2032 est élevé, plus le coût de la conversion l'est ; limites du MEDAF : un seul facteur, bêta estimé sur une courte période de cotation (depuis juin 2024), taille et liquidité d'une société du compartiment B non prises en compte (modèle à trois facteurs de Fama et French), taux sans risque et prime de marché posés en hypothèse, cours de 2032 incertain | 0,5 |

**Coût des capitaux propres (items 2.3-01 et 2.3-02).** Par le MEDAF, la rentabilité exigée par l'actionnaire de LEVANDRE est de 4,0 % + 1,20 × 5,0 % = **10,00 %**. Le bêta de 1,20 signifie que la rentabilité de l'action varie en moyenne 1,2 fois plus que celle du marché : l'activité est sensible au prix du sucre et du carbone, la filiale turque ajoute un risque de change et d'inflation, et l'endettement amplifie la variabilité du résultat. La prime exigée (6,00 points) rémunère ce risque systématique, le seul que la diversification n'élimine pas.

L'actionnaire exige plus que le prêteur parce qu'il supporte davantage d'incertitude : créancier résiduel, il n'est payé qu'après les prêteurs, sans dividende ni remboursement garantis, et la valeur de son action fluctue avec les perspectives du groupe ; le prêteur dispose d'un taux contractuel, d'un remboursement prévu, d'une priorité en cas de difficulté, de sûretés et d'un engagement de ratio. Pour LEVANDRE, l'écart est encore accru par l'économie d'impôt sur les intérêts : le crédit coûte 3,19 % après impôt, les capitaux propres 10,00 %. Ce lien entre incertitude et rentabilité exigée explique que la convertible, qui fait passer les porteurs de la position de prêteur à celle d'actionnaire, coûte plus cher si elle est convertie.

**Coût de la convertible convertie (item 2.3-03, M€).** Si le cours atteint 48,00 € à l'échéance des obligations, en 2032, les porteurs convertissent : LEVANDRE ne rembourse pas les 60,00 M€, mais remet 1 500 000 actions qui valent 72,00 M€. Pour les actionnaires actuels, ce transfert de valeur est le coût de la conversion (annexe 2.10). Flux après impôt : **59,325** à la date 0 ; **− 0,7875** les années 1 à 4 ; **− 72,7875** la 5e année.

| Taux | Valeur actuelle des décaissements après impôt | VAN |
|---|---:|---:|
| 5,00 % | 59,8233 (fournie) | **− 0,4983** |
| 5,50 % | 0,7875 × [1 − 1,055^−5] / 0,055 + 72,00 × 1,055^−5 = 0,7875 × 4,2703 + 55,0897 = **58,4525** | **+ 0,8725** |

Coût après impôt = 5,00 % + 0,50 % × 0,4983 / (0,4983 + 0,8725) = **5,18 %** (5,67 % avant impôt).

**Comparaison et limites (item 2.3-04).**

| Coût après impôt | Valeur |
|---|---:|
| Convertible non convertie | 1,55 % |
| Crédit C | 3,19 % |
| Convertible convertie au cours de 48,00 € | **5,18 %** |
| Capitaux propres (MEDAF) | **10,00 %** |

Le coût réel de la convertible se situe entre celui d'une dette et celui des capitaux propres : 3,63 points de plus que le coût apparent, 4,82 points de moins que le coût des capitaux propres. Il reste inférieur à 10,00 % parce que les actions sont émises à 40,00 €, avec une prime de 25 % sur le cours du jour, et parce que les coupons sont déductibles ; il augmente avec le cours de 2032 : la convertible est d'autant plus chère pour les actionnaires actuels que le programme réussit. Le MEDAF a ici des limites : un seul facteur de risque ; un bêta estimé sur moins de trois ans de cotation, depuis la séparation, alors que le profil de risque a changé ; une société moyenne du compartiment B, dont la taille et la liquidité justifieraient une prime que le modèle à trois facteurs de Fama et French (1993) prendrait en compte ; un taux sans risque et une prime de marché posés en hypothèse ; enfin, le cours de 2032 n'est qu'une prévision d'analystes.

**Réponses tolérées** : coût de 5,2 % ; coût de la conversion calculé avant impôt (5,67 %), s'il le signale ; coût en cas de conversion mesuré avec la valeur des actions au prix de conversion (60,00 M€, soit le coût sans conversion), si le candidat montre que le coût dépend du cours ; rentabilité exigée exprimée en prime de risque seule (6,00 points), si le taux sans risque est ajouté ensuite.

**Erreurs fréquentes**
- Calculer rf + bêta × (rf + prime), ou bêta × prime sans le taux sans risque.
- Expliquer la prime de l'actionnaire par le risque total, sans distinguer risque systématique et risque spécifique.
- Déduire de l'impôt la valeur des actions remises.

**Références** : F02 § 2 (MEDAF et ses limites) et § 7 (modèle à trois facteurs de Fama et French, principe) [S] ; F10, lignes « Sharpe (1964) » et « Fama et French (1993) » [V programme] ; F01 § 3 (taux actuariel) [S] ; programme 5.2.a et 5.2.c, guide p. 74-75 [V].

---

### 2.4 Plateforme d'affacturage inversé : numérique, algorithmes et nouveaux acteurs (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Rôle du numérique : intégration au progiciel (factures approuvées transmises sans saisie), paiement anticipé à la demande, en un clic, traitement automatisé d'un grand nombre de petites factures que les banques servent mal ; algorithmes : notation des fournisseurs à partir des données de paiement, des comptes et de signaux extérieurs, détection des fraudes aux coordonnées bancaires, alertes sur les fournisseurs fragiles ; risques : opacité et biais de l'algorithme, qualité et protection des données, cybersécurité, dépendance à un outil dont LEVANDRE ne maîtrise pas les règles | 0,5 |
| 2.4-02 | Facture de 100 000 € payée 50 jours plus tôt : plateforme 100 000 × 3,70 % × 50 / 360 + 100 = **613,89 €**, taux effectif **4,42 %** ; affacturage actuel 100 000 × 6,20 % × 50 / 360 + 600 = **1 461,11 €**, taux effectif **10,52 %** ; économie 847,22 € par facture, soit **274 500 €** par an pour les fournisseurs (32 400 000 € financés) ; LEVANDRE SA : remise 64 800 € − abonnement 40 000 € = **24 800 €** par an, **− 5 200 €** la première année (intégration de 30 000 €) | 0,5 |
| 2.4-03 | Intérêt : sécuriser les petits fournisseurs de mélasse et les transporteurs, dont dépend l'approvisionnement, à un coût fondé sur la note de LEVANDRE, sans décaissement anticipé pour elle (paiement toujours à 60 jours) ; risques : fragilité d'une société de cinq ans et de ses financeurs (retrait en période de tension, 4,5 M€ de financement des fournisseurs à reporter), dépendance, lecture des sommes comme une dette par les analystes (limitée ici, l'échéance restant à 60 jours, mais à publier), gain modeste ; place des nouveaux acteurs : intermédiaire numérique entre l'acheteur, les fournisseurs et des financeurs (banques, fonds), sans prêter sur son propre bilan ; la banque répond par sa propre plateforme, moins chère pour le fournisseur (3,90 % sans commission : 541,67 €) ; choix argumenté (mise en concurrence, réversibilité, solidité des financeurs) | 0,5 |

**Le numérique et les algorithmes (item 2.4-01).** QUANTOREL ne prête pas : elle organise, par une plateforme, la rencontre entre les factures approuvées par LEVANDRE SA, des fournisseurs qui veulent être payés plus tôt et des financeurs. Le numérique abaisse le coût de traitement de chaque facture : le progiciel transmet automatiquement les factures approuvées, le fournisseur déclenche le paiement d'un clic, la plateforme peut financer des centaines de petites factures qu'une banque traiterait mal une à une. L'algorithme d'apprentissage note chaque fournisseur à partir des données de paiement, des comptes publiés et de signaux extérieurs ; il détecte les fraudes aux faux changements de coordonnées bancaires et signale les fournisseurs fragiles. Ces apports ont des limites : un algorithme opaque peut exclure un fournisseur sans explication ou reproduire des biais de ses données ; les données de LEVANDRE et de ses fournisseurs circulent hors du groupe (protection, confidentialité) ; l'intégration au progiciel ouvre une porte aux attaques informatiques ; l'outil peut se tromper face à une situation absente de son historique (F06 § 6).

**Coût pour le fournisseur et gain de LEVANDRE (item 2.4-02, euros).**

| Facture de 100 000 € payée 50 jours plus tôt | Plateforme QUANTOREL | Affacturage actuel |
|---|---:|---:|
| Intérêts | 100 000 × 3,70 % × 50 / 360 = 513,89 | 100 000 × 6,20 % × 50 / 360 = 861,11 |
| Commission | 100 | 600 |
| **Coût** | **613,89** | **1 461,11** |
| **Taux effectif** (coût / 100 000 × 360 / 50) | **4,42 %** | **10,52 %** |

Le fournisseur paie un taux fondé sur le risque de LEVANDRE, bien meilleur que le sien : il économise 847,22 € par facture de 100 000 €. Si 60 % des 54 000 000 € de factures sont payées par anticipation (32 400 000 €), l'économie des fournisseurs atteint **274 500 €** par an. Pour LEVANDRE SA, la remise de 0,20 % versée par QUANTOREL rapporte 64 800 € ; nette de l'abonnement, **24 800 €** par an ; la première année, l'intégration au progiciel rend le gain négatif (**− 5 200 €**).

**Intérêt, risques et place des nouveaux acteurs (item 2.4-03).** Le gain financier de LEVANDRE est faible ; l'intérêt est d'abord de sécuriser son approvisionnement : les fournisseurs de mélasse du marché et les transporteurs sont de petites entreprises fragiles, et la disparition de l'un d'eux en pleine campagne sucrière coûterait bien plus. LEVANDRE SA continue de payer à 60 jours : la plateforme ne lui coûte aucune trésorerie et ne modifie pas son endettement, ce qui répond en partie à la crainte de Mme KERDRAVEL ; le risque d'une lecture comme une dette cachée apparaîtrait surtout si LEVANDRE allongeait ses délais de paiement grâce à la plateforme, et une information claire des analystes reste nécessaire. Les risques tiennent à la fragilité de QUANTOREL, jeune et dépendante de ses financeurs : si ceux-ci se retirent en période de tension, les fournisseurs reviendraient à 60 jours et perdraient environ 4,5 M€ de financement (32 400 000 × 50 / 360), au moment même où ils en auraient besoin ; s'y ajoutent la dépendance à un outil intégré au progiciel et la réversibilité.

QUANTOREL illustre la place des nouveaux acteurs de la finance : des intermédiaires numériques qui captent l'interface avec le client et les données, puis orientent les flux vers des financeurs (banques partenaires, fonds de dette) sans porter le risque sur leur bilan. Ils concurrencent les banques, qui répondent par leurs propres outils : la Banque CASTELMOIRE propose 3,90 % sans commission, soit 541,67 € pour la même facture, moins que QUANTOREL (613,89 €). L'avantage de la fintech tient alors à l'intégration, à la notation des fournisseurs et à la diversité de ses financeurs, plus qu'au prix. Une recommandation argumentée est attendue : par exemple, mettre les deux offres en concurrence, exiger des garanties sur la continuité des financements et la réversibilité, et commencer par les fournisseurs les plus fragiles.

**Réponses tolérées** : taux effectifs de 4,4 % et 10,5 % ; gain de LEVANDRE présenté seulement en régime courant (24 800 €) si l'intégration est mentionnée ; affacturage inversé présenté comme une forme d'« affacturage collaboratif » ; comparaison avec l'escompte ou le découvert du fournisseur.

**Erreurs fréquentes**
- Croire que LEVANDRE SA finance elle-même ses fournisseurs ou paie plus tôt.
- Calculer le coût du fournisseur sur 60 jours au lieu des 50 jours d'anticipation, ou oublier la commission.
- Décrire la fintech en termes généraux sans l'appliquer aux fournisseurs de mélasse et à la réponse de la banque (`JUR-T13`, `JUR-M02`).

**Références** : F06 § 6 (fintechs, plateformes, IA en finance) [S] ; F07 § 4.2 (financements court terme, dont l'affacturage inversé) [S] ; programme 5.4.a et 5.4.b (l. 599-604) [V].

---

### 2.5 Centralisation des soldes ; titrisation ou ligne de crédit ; placement de l'excédent (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | LEVANDRE Saveurs : 6 000 000 × 1,00 % × 92 / 360 + 4 000 000 × 1,00 % × 92 / 360 + 5 000 000 × 1,00 % × 91 / 360 + 7 000 000 × 1,00 % × 91 / 360 = **+ 55 889 €** ; groupe sans centralisation **− 156 806 €** ; soldes nets **+ 2 000 000**, **− 5 000 000**, **− 1 000 000**, **+ 9 000 000** ; intérêts du compte centralisateur **− 1 183 €**, frais 10 000 €, total **− 11 183 €** ; gain **145 622 €** | 0,5 |
| 2.5-02 | Conditions : convention de trésorerie qui fixe la rémunération des avances de LEVANDRE Saveurs à un taux de marché (réponse à son directeur), les plafonds et la restitution des sommes ; accord de la banque, un seul compte pivot, outils de suivi quotidien ; limites : le gain vient surtout de ce que LEVANDRE Saveurs finance les achats de mélasse de LEVANDRE SA, au détriment de sa rémunération propre ; perte d'autonomie des dirigeants de la filiale ; dépendance à une seule banque ; la filiale turque, en livres et à forte inflation, reste hors du dispositif ; aspects juridiques et fiscaux non développés | 0,5 |
| 2.5-03 | Titrisation : 35 000 000 × 3,45 % = 1 207 500 + 0,25 % × 40 000 000 = 100 000 + 180 000 / 3 = 60 000, soit **1 367 500 €**, taux effectif **3,91 %** ; ligne : 35 000 000 × 4,10 % = 1 435 000 + 0,30 % × 35 000 000 = 105 000, soit **1 540 000 €**, **4,40 %** ; écart **172 500 €** en faveur de la titrisation si la ligne est tirée en totalité toute l'année ; mais réserve de 5 000 000 € non financée, montant financé qui suit l'encours de créances (baisse si l'activité baisse), état mensuel et qualité des données, engagement de 3 ans ; la ligne est plus souple (tirage selon le besoin saisonnier de la campagne) ; choix argumenté | 0,5 |
| 2.5-04 | Intérêts sur 20 000 000 € pendant 182 jours : compte à terme **242 667 €**, fonds monétaire **232 556 €**, titres d'ARVENOL **288 167 €** (non autorisés au-delà de 5 000 000 €) ; répartition proposée : 5 000 000 € en titres d'ARVENOL (**72 042 €**, conservés jusqu'au 31 mars), 5 000 000 € en fonds monétaire disponible à tout moment (**58 139 €**), 10 000 000 € en compte à terme (**121 333 €**) ; total **251 514 €** ; justification par l'horizon, la sécurité du capital, la liquidité et la limite par émetteur | 0,5 |

**Centralisation (item 2.5-01, euros).** Sans centralisation, chaque société paie ou reçoit des intérêts sur ses propres soldes :

| Trimestre (jours) | LEVANDRE SA (donné en total) | LEVANDRE Saveurs | Solde net du groupe | Intérêts du compte centralisateur |
|---|---:|---:|---:|---:|
| 3e trim. 2027 (92) | − 4 000 000 | + 6 000 000 → 15 333 | + 2 000 000 | 2 000 000 × 2,10 % × 92 / 360 = + 10 733 |
| 4e trim. 2027 (92) | − 9 000 000 | + 4 000 000 → 10 222 | − 5 000 000 | − 5 000 000 × 3,90 % × 92 / 360 = − 49 833 |
| 1er trim. 2028 (91) | − 6 000 000 | + 5 000 000 → 12 639 | − 1 000 000 | − 1 000 000 × 3,90 % × 91 / 360 = − 9 858 |
| 2e trim. 2028 (91) | + 2 000 000 | + 7 000 000 → 17 694 | + 9 000 000 | 9 000 000 × 2,10 % × 91 / 360 = + 47 775 |
| **Total** | **− 212 694** | **+ 55 889** | | **− 1 183** |

Sans centralisation, le groupe supporte **− 156 806 €** (− 212 694 + 55 889). Avec la centralisation, les intérêts du compte centralisateur sont de **− 1 183 €** ; avec les frais de 4 × 2 500 = 10 000 €, **− 11 183 €**. Gain du groupe : − 11 183 − (− 156 806) = **145 622 €**. Le gain vient de la compensation : l'excédent de LEVANDRE Saveurs, rémunéré à 1,00 %, ne finance plus un découvert de LEVANDRE SA facturé 4,50 %, et le solde net bénéficie de meilleures conditions.

**Conditions et limites (item 2.5-02).** La centralisation physique suppose une convention de trésorerie entre les deux sociétés : elle fixe la rémunération des avances internes (à un taux proche du marché, sinon LEVANDRE Saveurs s'appauvrit au profit de sa mère, ce que craint son directeur), les plafonds, la durée et les conditions de restitution des excédents ; il faut aussi l'accord de la banque, un compte pivot et un suivi quotidien des positions. Ses limites : le gain profite surtout à LEVANDRE SA, dont les achats de mélasse sont financés par sa filiale ; les dirigeants de LEVANDRE Saveurs perdent la maîtrise de leur trésorerie ; le groupe dépend davantage de la Banque CASTELMOIRE ; la filiale turque, en livres turques et exposée à une forte inflation, ne peut pas entrer dans le dispositif, ce qui laisse une partie de la trésorerie du groupe hors de la vue du trésorier. Les aspects juridiques et fiscaux de la convention ne sont pas attendus (F07 § 4.1).

**Titrisation ou ligne de crédit (item 2.5-03, euros).**

| Coût annuel (Euribor de 2,60 %, 360 / 360) | Titrisation | Ligne de crédit de trésorerie |
|---|---:|---:|
| Intérêts sur 35 000 000 € | 3,45 % : 1 207 500 | 4,10 % : 1 435 000 |
| Commission | gestion 0,25 % × 40 000 000 : 100 000 | engagement 0,30 % × 35 000 000 : 105 000 |
| Frais de mise en place (180 000 / 3) | 60 000 | — |
| **Coût annuel** | **1 367 500** | **1 540 000** |
| **Taux effectif** | **3,91 %** | **4,40 %** |

La titrisation coûte **172 500 €** de moins par an : son coût dépend de la qualité d'un portefeuille de créances diversifié plutôt que de la note de LEVANDRE, et elle mobilise peu les fonds propres de la banque. Elle a des contreparties : 12,5 % des créances cédées (5 000 000 €) forment une réserve non financée ; le financement suit l'encours de créances et baisserait avec l'activité, au moment où le besoin pourrait croître ; LEVANDRE SA doit produire chaque mois un état fiable des créances et s'engage pour 3 ans ; la mise en place est lourde. La ligne de crédit est plus souple : le besoin de LEVANDRE SA est saisonnier (campagne de mélasse de septembre à janvier), et une ligne tirée seulement une partie de l'année coûte nettement moins que le calcul ci-dessus, qui suppose un tirage intégral. Un choix argumenté est attendu, par exemple la titrisation pour le besoin permanent lié aux créances et une ligne plus petite pour la pointe saisonnière.

**Placement de l'excédent (item 2.5-04, euros).** Intérêts de 20 000 000 € pendant 182 jours : compte à terme 20 000 000 × 2,40 % × 182 / 360 = **242 667 €** ; fonds monétaire **232 556 €** (non garantis) ; titres d'ARVENOL **288 167 €**, mais la politique limite les titres d'un même émetteur non bancaire à 5 000 000 €.

| Répartition proposée | Montant | Intérêts sur 182 jours |
|---|---:|---:|
| Titres d'ARVENOL, conservés jusqu'au 31 mars 2028 | 5 000 000 | 72 042 |
| Fonds monétaire, disponible chaque jour | 5 000 000 | 58 139 |
| Compte à terme de 182 jours | 10 000 000 | 121 333 |
| **Total** | **20 000 000** | **251 514** |

L'horizon de six mois est connu, ce qui permet de détenir les titres d'ARVENOL jusqu'à leur échéance, sans risque de prix ; leur rendement rémunère le risque de l'émetteur, accepté dans la limite de 5 000 000 €. Le fonds monétaire garde 5 000 000 € disponibles pour des chantiers plus rapides que prévu ; le compte à terme, au capital garanti et mieux rémunéré que le fonds, reçoit le solde, sa pénalité de sortie anticipée justifiant de ne pas y placer la réserve de liquidité. Si l'obligation verte européenne était retenue, ce placement temporaire du produit non encore affecté devrait rester prudent et liquide, en cohérence avec l'engagement d'affectation.

**Réponses tolérées** : intérêts au centime ou arrondis à la dizaine d'euros ; gain présenté comme une baisse de charge de 145 622 € ; titrisation écartée au profit de la ligne si la saisonnalité est argumentée ; autre répartition conforme aux trois règles de la politique (par exemple 5 000 000 € en titres, 15 000 000 € en fonds monétaire), intérêts calculés en cohérence.

**Erreurs fréquentes**
- Calculer les intérêts avec centralisation en additionnant les intérêts de chaque société, au lieu du solde net de chaque trimestre.
- Oublier les frais de la centralisation ou les déduire deux fois.
- Placer les 20 000 000 € en titres d'ARVENOL parce que leur taux est le plus élevé, sans respecter la limite par émetteur ni la réserve de liquidité (`JUR-T13`).
- Comparer la titrisation et la ligne sur les seuls taux d'intérêt, sans les commissions ni la réserve.

**Références** : F07 § 4.1 et § 4.2 (centralisation, supports de placement et de financement) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 2.6 Exposition, valeur de l'obligation et taux ; swap payeur et cap (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Exposition : dettes existantes et obligations à taux fixe (risque de valeur et coût d'opportunité si les taux baissent), trésorerie placée à court terme (produits qui baissent avec les taux), crédit C indexé sur l'Euribor (risque sur les intérêts si les taux montent) ; obligation verte pour 100 € : **100,00** à 4,20 %, **94,26** à 5,20 % (− 5,74 %), **106,18** à 3,20 % (+ 6,18 %) ; émission : **− 3,44 M€** ou **+ 3,71 M€** ; relation inverse et asymétrique ; pour l'émetteur : une hausse des taux réduit la valeur de sa dette (gain latent) ; une baisse la renchérit sans pouvoir rembourser par anticipation, et le taux fixe le prive de la baisse | 0,5 |
| 2.6-02 | Sans couverture : **2 080 000 €** (5,20 %) en hausse, **1 320 000 €** (3,30 %) en baisse ; swap payeur : différentiel **+ 420 000 €** reçu en hausse, **− 340 000 €** versé en baisse ; coût net **1 660 000 €** dans les deux scénarios, soit **4,15 %** (2,75 % + 1,40 point) | 0,5 |
| 2.6-03 | Cap : prime 0,30 % × 40 000 000 = **120 000 €** ; en hausse, versement (3,80 % − 3,00 %) × 40 000 000 = **320 000 €**, coût **1 880 000 €**, **4,70 %** ; en baisse, aucun versement, coût **1 440 000 €**, **3,60 %** | 0,5 |
| 2.6-04 | Valeur intrinsèque nulle (Euribor du jour 2,60 % < 3,00 %), valeur temps **120 000 €** ; taux effectif plafonné à **4,70 %** ; cap préférable au swap si le taux de l'Euribor reste sous le seuil de **2,45 %**, soit le taux fixe du swap diminué de la prime du cap (cap non exercé) ; au-delà, le swap est moins cher | 0,5 |
| 2.6-05 | Recommandation argumentée : le swap donne un coût certain de 4,15 % (budget du programme connu), mais prive de la baisse ; le cap plafonne à 4,70 % et laisse profiter d'une baisse, pour une prime de 0,30 point ; l'Euribor du jour (2,60 %) est proche du seuil de 2,45 % ; respect de l'obligation de couvrir au moins la moitié de l'encours pendant 3 ans ; par exemple swap sur la moitié, cap sur l'autre, ou swap sur la totalité si la priorité est la certitude | 0,5 |

**Exposition et valeur de l'obligation (item 2.6-01).** LEVANDRE est exposée de trois façons. Ses emprunts existants (176,00 M€) et les obligations envisagées sont à taux fixe : leurs intérêts ne bougent pas, mais leur valeur varie avec les taux, et une baisse des taux laisserait le groupe payer un taux devenu supérieur au marché (coût d'opportunité). Sa trésorerie, placée à court terme, rapporte moins si les taux baissent. Le crédit C, indexé sur l'Euribor, expose ses intérêts à une hausse des taux : c'est le risque que la banque demande de couvrir.

Valeur de l'obligation verte européenne pour 100 € (7 coupons de 4,20 et remboursement de 100) :

| Taux du marché | Valeur pour 100 € | Variation | Variation pour l'émission de 60,00 M€ |
|---|---:|---:|---:|
| 4,20 % | **100,00** | — | — |
| 5,20 % | 4,20 × [1 − 1,052^−7] / 0,052 + 100 × 1,052^−7 = **94,26** | **− 5,74 %** | **− 3,44 M€** |
| 3,20 % | **106,18** | **+ 6,18 %** | **+ 3,71 M€** |

La valeur d'une obligation à taux fixe varie en sens inverse des taux, et plus fortement à la baisse qu'à la hausse (convexité). Pour LEVANDRE, émettrice, une hausse des taux après l'émission réduit la valeur de marché de sa dette, sans effet sur ses décaissements ; une baisse l'augmente : le groupe paierait 4,20 % alors que le marché demanderait 3,20 %, sans pouvoir rembourser par anticipation. Une hausse des taux avant l'émission renchérirait au contraire le coupon : le choix de la date d'émission compte.

**Swap payeur (item 2.6-02, euros, première année, 40 000 000 €).**

| Scénario | Euribor | Intérêts du crédit (Euribor + 1,40 point) | Différentiel du swap (Euribor − 2,75 %) | Coût net | Taux effectif |
|---|---:|---:|---:|---:|---:|
| Hausse | 3,80 % | 2 080 000 | + 420 000 reçu | **1 660 000** | **4,15 %** |
| Baisse | 1,90 % | 1 320 000 | − 340 000 versé | **1 660 000** | **4,15 %** |

Le swap transforme le crédit variable en crédit à taux fixe de 2,75 % + 1,40 point = 4,15 %, quel que soit l'Euribor.

**Cap (items 2.6-03 et 2.6-04, euros).**

| Scénario | Intérêts du crédit | Versement du cap | Prime | Coût net | Taux effectif |
|---|---:|---:|---:|---:|---:|
| Hausse (3,80 %) | 2 080 000 | (3,80 % − 3,00 %) × 40 000 000 = 320 000 | 120 000 | **1 880 000** | **4,70 %** |
| Baisse (1,90 %) | 1 320 000 | 0 | 120 000 | **1 440 000** | **3,60 %** |

Le cap garantit un taux effectif maximal de 3,00 % + 1,40 point + 0,30 point = **4,70 %**, tout en laissant profiter de la baisse. Au 1er juillet 2027, l'Euribor (2,60 %) est inférieur au taux plafond : la valeur intrinsèque est **nulle**, la prime de 120 000 € est entièrement de la **valeur temps**, qui rémunère la probabilité que l'Euribor dépasse 3,00 % pendant la durée du crédit. Le cap est moins cher que le swap tant que Euribor + 1,40 + 0,30 < 4,15, soit pour un Euribor inférieur à **2,45 %** ; au-dessus, le swap l'emporte, et l'écart plafonne à 0,55 point (4,70 % − 4,15 %).

**Recommandation (item 2.6-05).** Le swap apporte la certitude d'un coût de 4,15 %, utile pour un programme dont les gains n'arriveront qu'en 2030-2031 et pour respecter le plafond de ratio ; il fait perdre le bénéfice d'une baisse (1 660 000 € au lieu de 1 320 000 € dans le scénario de baisse). Le cap protège au-delà de 4,70 % et laisse profiter de la baisse, mais coûte 0,30 point par an, même si le plafond n'est jamais atteint. Avec un Euribor de 2,60 %, très proche du seuil de 2,45 %, aucune des deux couvertures ne domine. Une solution équilibrée consiste à couvrir par le swap la moitié de l'encours, ce qui satisfait l'exigence de la banque, et l'autre moitié par le cap ; un groupe qui privilégie la stabilité de ses charges peut swaper la totalité. Le nominal des couvertures doit suivre l'amortissement du crédit.

**Réponses tolérées** : coût calculé par trimestre (91 ou 92 jours), s'il est annualisé de façon cohérente ; variation de l'émission calculée avec les valeurs non arrondies (− 3,45 M€ et + 3,71 M€) ; variation estimée par la sensibilité (− 5,96 %), si elle est présentée comme une approximation ; recommandation du swap ou du cap seul, si l'exigence de couverture et le seuil de 2,45 % sont discutés.

**Erreurs fréquentes**
- Inverser le sens du différentiel du swap payeur (`JUR-T04`).
- Oublier la marge du crédit ou la prime du cap dans le taux effectif.
- Calculer une valeur intrinsèque positive alors que l'Euribor du jour est sous le taux plafond.
- Présenter la hausse des taux comme une perte pour l'émetteur d'une obligation à taux fixe.

**Références** : F07 § 2.1 à § 2.4 (exposition, relation valeur-taux, swap, cap, valeur intrinsèque et valeur temps, choix d'une couverture) [S] ; F01 (actualisation) [S] ; programme 6.2.a à 6.2.c, guide p. 78 [V].

---

### 2.7 Livre turque : position, cours à terme et déport, techniques internes, vente à terme et option (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.7-01 | Position = 392 000 000 + 28 000 000 − 84 000 000 = **336 000 000 TRY**, **longue** et ouverte ; contre-valeur 336 000 000 / 56,0000 = **6 000 000 €** ; dépréciation de 10 % : cours 56,0000 / 0,90 = **62,2222**, contre-valeur 5 400 000 €, perte **− 600 000 €** ; risque de transaction : LEVANDRE SA craint la dépréciation de la livre | 0,5 |
| 2.7-02 | Cours à terme = 56,0000 × (1 + 36 % × 180 / 360) / (1 + 2,40 % × 180 / 360) = 56,0000 × 1,18 / 1,012 = **65,2964** ; la livre cote en **déport** (elle vaut moins d'euros à terme, 16,60 % de livres en plus pour 1 euro) ; montant à terme **5 145 766 €**, soit **854 234 €** (14,24 %) de moins qu'au comptant ; le déport reflète l'écart des taux d'intérêt (36 % contre 2,40 %), non une prévision certaine | 0,5 |
| 2.7-03 | Techniques internes et limites : facturation en euros (transfère le risque à la filiale, qui reste dans le groupe) ; termaillage (avancer le dividende en juillet : conversion au comptant, mais la filiale perd un placement à 36 % ; neutre si la parité des taux se vérifie : environ 7,08 M€ dans les deux cas) ; compensation des deux factures (moins de conversions, position nette inchangée) ; paiement des fermenteurs en euros par LEVANDRE SA contre un dividende réduit de 168 000 000 TRY (3 000 000 € au comptant du 1er juillet) : la position tombe à **168 000 000 TRY** et la filiale n'achète plus d'euros ; limites : besoins de trésorerie de la filiale (mélasse locale), autonomie de ses dirigeants, dividende fixé par son assemblée | 0,5 |
| 2.7-04 | Sans couverture : **5 600 000 €** au cours de 60,0000, **4 666 667 €** au cours de 72,0000 ; vente à terme : **5 145 766 €** dans les deux cas ; la vente à terme perd 454 234 € à 60,0000 et gagne 479 099 € à 72,0000 par rapport à l'absence de couverture | 0,5 |
| 2.7-05 | Option (prix d'exercice 64,0000, prime 120 000 €) : à 60,0000, non exercée, 5 600 000 − 120 000 = **5 480 000 €** ; à 72,0000, exercée, 336 000 000 / 64,0000 = 5 250 000 − 120 000 = **5 130 000 €** ; valeur intrinsèque **nulle** au comptant (64,0000 > 56,0000), valeur temps **120 000 €** ; l'option est pourtant « dans la monnaie » par rapport au cours à terme (64,0000 < 65,2964), ce qui explique sa prime | 0,5 |
| 2.7-06 | Cours d'indifférence = 336 000 000 / (5 145 766 + 120 000) = **63,8084** : l'option l'emporte si la livre se déprécie moins (cours < 63,8084), la vente à terme sinon ; minimum garanti par l'option **5 130 000 €**, 15 766 € de moins que le terme ; recommandation argumentée : d'abord réduire la position par le paiement des fermenteurs, puis vendre à terme le solde (inflation turque élevée, dépréciation probable proche du déport) ou acheter l'option si l'on anticipe une dépréciation inférieure au déport | 0,5 |

**Position (item 2.7-01).** Au 28 décembre 2027, LEVANDRE SA encaissera 420 000 000 TRY (dividende et souches) et paiera 84 000 000 TRY : sa position est **longue** de **336 000 000 TRY**, ouverte tant qu'elle n'est pas couverte. Contre-valeur au comptant du jour : **6 000 000 €**. Elle craint la dépréciation de la livre : une baisse de 10 % de sa valeur porte le cours à 62,2222 et la contre-valeur à 5 400 000 €, soit une perte de **600 000 €**. C'est un risque de transaction, qui s'ajoute au risque de conversion des comptes de la filiale (hors question).

**Cours à terme (item 2.7-02).** Par la parité des taux d'intérêt : 56,0000 × (1 + 0,36 × 180 / 360) / (1 + 0,024 × 180 / 360) = **65,2964 TRY** pour 1 euro. En cotation au certain, un cours à terme supérieur au comptant signifie que la livre vaut moins d'euros à terme : elle cote en **déport** (16,60 %). La vente à terme rapporterait 336 000 000 / 65,2964 = **5 145 766 €**, soit 854 234 € de moins que la contre-valeur au comptant (− 14,24 %). Ce « coût » apparent n'est pas une commission : c'est l'écart entre les taux d'intérêt des deux monnaies (36 % contre 2,40 % sur six mois), que la banque répercute parce qu'elle emprunte des livres pour les vendre au comptant et place les euros. Le cours à terme n'est pas une prévision : si la livre se déprécie moins que ne l'annonce le déport, la vente à terme fait perdre une partie du gain.

**Techniques internes (item 2.7-03).**
- **Facturer en euros** les souches et l'assistance technique à partir de 2028 : LEVANDRE SA n'est plus exposée sur ces factures, mais le risque passe à la filiale turque, qui fait partie du groupe ; la mesure réduit le risque de LEVANDRE SA, pas toujours celui du groupe.
- **Avancer le versement du dividende** (termaillage) : LEVANDRE SA convertirait 392 000 000 TRY au comptant en juillet (7 000 000 €) au lieu de les recevoir en décembre. La filiale perdrait cependant le placement de cette somme à 36 % pendant six mois. Si la parité des taux se vérifie, les deux voies se valent : 392 000 000 × 1,18 / 65,2964 = 7 084 005 € en décembre (7 084 000 € avec le cours non arrondi), contre 7 000 000 × 1,012 = 7 084 000 € pour l'euro placé ; l'avance n'est gagnante que si l'on anticipe une dépréciation plus forte que le déport, et elle prive la filiale de trésorerie.
- **Compenser** les deux factures intragroupe et ne régler que le solde : moins de virements et de conversions, mais la position nette de 336 000 000 TRY reste la même.
- **Faire payer par LEVANDRE SA les fermenteurs** (3 000 000 €) et réduire le dividende de leur contre-valeur au comptant du 1er juillet, 3 000 000 × 56,0000 = 168 000 000 TRY : la position de LEVANDRE SA tombe à **168 000 000 TRY**, et la filiale n'a plus à acheter des euros : c'est la mesure qui réduit le plus le risque du groupe.
Limites communes : la filiale a ses propres besoins en livres (fournisseurs locaux de mélasse) ; ses dirigeants perdent en autonomie ; le dividende est décidé par son assemblée ; les règles locales des paiements internationaux ne sont pas développées.

**Vente à terme et option (items 2.7-04 à 2.7-06, euros).**

| Cours au 28/12/2027 | Sans couverture | Vente à terme (65,2964) | Option : exercice | Option : montant net de la prime |
|---|---:|---:|---|---:|
| 60,0000 | **5 600 000** | **5 145 766** | non (60,0000 < 64,0000) | 5 600 000 − 120 000 = **5 480 000** |
| 72,0000 | **4 666 667** | **5 145 766** | oui | 5 250 000 − 120 000 = **5 130 000** |

La vente à terme garantit 5 145 766 € : elle perd 454 234 € si la livre se déprécie peu (60,0000), mais en sauve 479 099 € si elle chute (72,0000). L'option de vente garantit au moins **5 130 000 €**, à peine moins que le terme (15 766 €), et laisse profiter d'une dépréciation plus faible que prévu (+ 334 234 € par rapport au terme à 60,0000). Sa valeur intrinsèque est **nulle** au comptant du jour (le droit de vendre à 64,0000 vaut moins que la vente au comptant à 56,0000) : la prime de 120 000 € est entièrement de la **valeur temps**. Mais le prix d'exercice est meilleur que le cours à terme (64,0000 < 65,2964) : l'option est dans la monnaie par rapport au terme, ce qui explique une prime de 2 % du montant.

Cours d'indifférence : 336 000 000 / (5 145 766 + 120 000) = **63,8084**. L'option est préférable si le cours du 28 décembre est inférieur à 63,8084 (livre moins dépréciée que le déport ne l'annonce), la vente à terme dans le cas contraire.

Recommandation possible : réduire d'abord la position à 168 000 000 TRY en faisant payer les fermenteurs par LEVANDRE SA ; vendre ensuite à terme le solde, la forte inflation turque rendant probable une dépréciation au moins égale au déport, et l'option ne garantissant que 15 766 € de moins pour une prime élevée. L'option se justifie si la direction anticipe une stabilisation de la livre. Toute recommandation cohérente avec la comparaison est acceptée.

**Réponses tolérées** : cours au certain exprimés en « livres pour un euro » ; déport exprimé en points (9,2964 livres) ou en % ; montants au centime ; recommandation de l'option si l'anticipation est argumentée ; termaillage jugé favorable si l'anticipation d'une dépréciation supérieure au déport est explicitée.

**Erreurs fréquentes**
- Qualifier la position de courte, ou croire qu'une hausse du cours au certain est une appréciation de la livre.
- Appliquer la parité des taux à l'envers (taux de l'euro au numérateur) et trouver un report.
- Exercer l'option à 60,0000 ou ne pas déduire la prime.
- Présenter le déport comme une perte certaine due à la banque.

**Références** : F07 § 3.1 à § 3.3 (cotation, position, parité des taux, techniques internes, terme, option, valeur intrinsèque et valeur temps) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].

---

### 2.8 Quotas d'émission : achat à terme et risque de transition (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.8-01 | Quotas à acheter = 132 000 − 100 000 = **32 000 t** ; sans couverture : **2 080 000 €** (65,00 €), **2 720 000 €** (85,00 €), **3 840 000 €** (120,00 €) ; achat à terme : **2 624 000 €** dans les trois cas (82,00 €) ; résultat du terme par rapport au comptant : **− 544 000 €**, **+ 96 000 €**, **+ 1 216 000 €** | 0,5 |
| 2.8-02 | Le prix du carbone est un risque de transition (réglementation, marché) ; l'achat à terme est une couverture de prix ferme : il fixe le coût, supprime la perte en cas de hausse mais aussi le gain en cas de baisse ; risques résiduels : quantité (émissions différentes des prévisions), contrepartie ; autres instruments : achat comptant immédiat (2 432 000 €, trésorerie immobilisée 18 mois), option d'achat (prime, garde la baisse) ; assurance et dérivés climatiques couvrent d'autres risques (physiques, volume) ; le programme de décarbonation est la couverture structurelle (environ 55 000 t de moins par an à partir de 2030 : plus d'achats aux niveaux de 2028, soit 32 000 t, et un coût du carbone réduit d'environ 4,68 M€ par an au prix de 85,00 €) : couvrir les besoins de 2028-2029, pas au-delà ; lien avec la performance durable | 0,5 |

**Coût des quotas (item 2.8-01, euros).** LEVANDRE SA doit acheter 132 000 − 100 000 = **32 000** quotas.

| Prix en décembre 2028 | Sans couverture | Achat à terme à 82,00 € | Résultat du terme |
|---|---:|---:|---:|
| 65,00 € | 2 080 000 | 2 624 000 | **− 544 000** |
| 85,00 € | 2 720 000 | 2 624 000 | **+ 96 000** |
| 120,00 € | 3 840 000 | 2 624 000 | **+ 1 216 000** |

**L'achat à terme parmi les couvertures (item 2.8-02).** Le prix des quotas traduit un risque de transition : il dépend de la réglementation européenne et de l'offre de quotas, qui se réduit, et pèse directement sur la trésorerie et l'EBITDA. L'achat à terme est une couverture ferme : il fixe le coût à 2 624 000 €, supprime la perte en cas de forte hausse (1 216 000 € économisés à 120,00 €), mais fait perdre le bénéfice d'une baisse (544 000 € de plus à 65,00 €). Il laisse deux risques : la quantité (si les émissions de 2028 diffèrent de 132 000 t, une partie des quotas achetés serait inutile ou il faudrait en acheter d'autres au comptant) et la solidité de la banque contrepartie. D'autres voies existent : acheter les quotas dès aujourd'hui au comptant (2 432 000 €, mais 18 mois de trésorerie immobilisée), ou acheter une option d'achat, qui plafonne le prix contre une prime et garde l'avantage d'une baisse. L'assurance et les dérivés climatiques répondent à d'autres risques (risques physiques, risque de volume lié à la météo) : ils ne couvrent pas le prix du carbone (F07 § 5).

Le programme de décarbonation est la couverture la plus durable : en réduisant les émissions d'environ 55 000 t par an à partir de 2030, il supprime les achats de quotas aux niveaux de 2028 (32 000 t, soit 2,72 M€ au prix de 85,00 €) et réduit le coût du carbone d'environ 4,68 M€ par an au même prix (achats évités, quotas gratuits excédentaires à revendre ou baisse future de l'allocation gratuite compensée) ; il réduit ainsi l'exposition au prix du carbone. Il faut donc couvrir les besoins de 2028 et 2029, mais ne pas acheter à terme des quotas pour les années où le programme aura réduit les émissions. Cette articulation entre couverture financière et réduction des émissions relie la gestion des risques à la performance durable du groupe.

**Réponses tolérées** : résultat du terme exprimé comme « gain ou perte d'opportunité » ; mention des contrats à terme négociés sur un marché organisé, avec appels de marge ; couverture partielle des 32 000 t argumentée par le risque de quantité.

**Erreurs fréquentes**
- Calculer le coût sur les 132 000 t émises au lieu des 32 000 t à acheter.
- Présenter l'achat à terme comme gratuit ou toujours gagnant.
- Confondre le risque de transition (prix du carbone) avec un risque physique couvert par une assurance (`JUR-T05`).

**Références** : F07 § 5 (risques climatiques physiques et de transition, assurance, dérivés climatiques et sur matières premières) [V guide p. 80 pour les attendus ; S pour le reste] ; programme 6.4.a, guide p. 79-80 [V].
