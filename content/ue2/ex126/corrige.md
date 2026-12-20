# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 126 — Dossier 3 (16 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital, F06 marchés financiers, finance comportementale et fintech, F07 risques de taux et de change et trésorerie de groupe, F08 gouvernance, ESG et financements durables, F09 éthique, conformité et réglementation bancaire, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels des trois financements ; emprunt à terme fabriqué et options sur contrat Euribor dans les deux niveaux de taux ; duration, sensibilité et hausse d'un point de l'obligation B ; position en dollars canadiens et baisse de 5 % ; cours à terme et vente à terme ; option de vente de dollars canadiens dans les deux cours, valeur intrinsèque et valeur temps ; intérêts sans et avec la centralisation ; rentabilité, écart-type et décomposition du risque du portefeuille ; barème, liste noire, hors-programme ; interpolations, ajustement de la marge, structure financière, valeur intrinsèque des options de taux, soldes moyens, placements, écarts-types pondérés et gain de l'offre de NUBALYS vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un taux garanti erroné repris dans la comparaison avec l'option, ou un cours à terme erroné repris dans la comparaison des couvertures de change).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Coût actuariel après impôt des solutions A, B et C ; prêt indexé sur la durabilité ; dette financière nette avant et après, clause, liquidité et autonomie ; avis et recommandation par les théories du financement | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 3.2 Exigences de fonds propres et de liquidité des banques et conditions du crédit | `2.2.b` Mettre en œuvre la déontologie, la conformité et l'organisation déontologique (réglementation bancaire : principes du comité de Bâle) | 1 |
| 3.3 Emprunt à terme fabriqué ; options de vente sur le contrat Euribor 3 mois ; duration et sensibilité de l'obligation B | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3 |
| 3.4 Position en dollars canadiens ; cours à terme ; vente à terme ou option de vente ; techniques internes | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| 3.5 Centralisation proposée par la société mère : gain, prérequis, risques ; placement de l'excédent de l'été | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement | 2 |
| 3.6 Portefeuille participation SILVORANE et fonds indiciel, avant et après la cession ; risque systématique et spécifique ; corrélation | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 2 |
| 3.7 Offre de prévision de trésorerie par apprentissage automatique | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1,5 |
| **Total** | | **16** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 3.1-01 à 3.1-03 ; 7.2.c = 1 avec 3.1-04 et 3.1-05 ; 7.2.b = 0,5 avec 3.1-06 ; 7.2.d = 0,5 avec 3.1-07) ; 2.2 = 1 point (2.2.b, 3.2-01 et 3.2-02) ; 6.2 = 3 points (6.2.b = 1 avec 3.3-01 et 3.3-02 ; 6.2.c = 1 avec 3.3-03 et 3.3-04 ; 6.2.a = 1 avec 3.3-05 et 3.3-06) ; 6.3 = 3 points (6.3.a = 0,5 avec 3.4-01 ; 6.3.b = 1 avec 3.4-02 et 3.4-03 ; 6.3.d = 1 avec 3.4-04 et 3.4-05 ; 6.3.c = 0,5 avec 3.4-06) ; 6.1 = 2 points (6.1.a = 1 avec 3.5-01 et 3.5-02 ; 6.1.b = 1 avec 3.5-03 et 3.5-04) ; 5.3 = 2 points (5.3.c = 1 avec 3.6-01 et 3.6-02 ; 5.3.a = 0,5 avec 3.6-03 ; 5.3.b = 0,5 avec 3.6-04) ; 5.4 = 1,5 point (5.4.a = 1 avec 3.7-01 et 3.7-02 ; 5.4.b = 0,5 avec 3.7-03). Part du calcul : environ 9,5 points. Part de l'analyse : environ 6,5 points. Les sept questions se traitent indépendamment les unes des autres ; les questions 3.2 et 3.7, surtout rédigées, rapportent 2,5 points et ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les conditions des prêts, des sûretés, des clauses, de l'indexation de la marge, de la convention de centralisation, des supports de placement et de l'offre de NUBALYS sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendus (exclusions de 6.1 et de 7.2). Les exigences des banques se discutent en principes, sans calcul de ratio prudentiel (exclusion de 2.2.b). Les primes des options sont fournies : aucun modèle d'évaluation n'est demandé (exclusions de 6.2 et 6.3). Le portefeuille est limité à deux actifs, la corrélation et les bêtas sont fournis (5.3). Le dossier finance le programme comme une décision prise : il ne donne ni sa rentabilité, ni la valeur du groupe, ni le dividende de 2027, et retient le périmètre du 31 décembre 2026.

---

### 3.1 Prêt indexé, placement privé ou prêt de la société mère (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Prêt A : taux 2,65 % + 1,35 point = **4,00 %** ; frais **0,144 M€** ; flux 0 après impôt 36,00 − 0,144 + 0,036 = **35,892** ; décaissements après impôt 1,08 ; 7,08 ; 6,90 ; 6,72 ; 6,54 ; 6,36 ; 6,18 ; valeurs actuelles nettes, avec les valeurs actuelles fournies, de **− 0,108** à 3,00 % et **+ 0,622** à 3,50 % : coût après impôt **3,07 %** | 0,5 |
| 3.1-02 | Placement privé B : frais **0,36 M€**, flux 0 après impôt 36,00 − 0,36 + 0,09 = **35,73** ; coupon après impôt 36,00 × 4,60 % × 0,75 = **1,242** ; valeur actuelle des décaissements **36,000** à 3,45 % et **35,055** à 3,95 % ; valeurs actuelles nettes **− 0,27** et **+ 0,675** : coût après impôt **3,59 %** | 0,5 |
| 3.1-03 | Prêt C : sans frais, coût après impôt 4,20 % × 0,75 = **3,15 %** ; classement A **3,07 %** < C **3,15 %** < B **3,59 %** ; les taux nominaux (4,00 %, 4,60 %, 4,20 %) ne suffisent pas : frais, impôt, durée et nature du taux (variable pour A) changent la comparaison | 0,5 |
| 3.1-04 | Ajustement de la marge : **± 0,036 M€** d'intérêts la première année ; sur la durée, 0,10 % × 162 = **± 0,162 M€** avant impôt, **± 0,12 M€** après impôt ; frais de vérification **0,21 M€** sur sept ans (**0,16 M€** après impôt), supérieurs au bonus maximal : l'indexation ne rapporte rien une fois la vérification payée | 0,5 |
| 3.1-05 | Analyse du prêt indexé : objectifs atteints par le seul programme déjà décidé à partir de 2029 (1,30 litre par litre et − 40 %), manqués en 2028 (1,38 et − 20 % : malus probable une année) ; objectif d'eau de 2030 atteint sans marge (1,30) ; ambition faible, risque d'écoblanchiment, intérêt réel surtout de signal et de suivi vérifié ; vulnérabilité à une sécheresse ; distinction avec un financement vert (fonds affectés) | 0,5 |
| 3.1-06 | DFN hors dettes locatives **68,00** avant, **116,00** après (0,24 puis **0,41** fois les capitaux propres ; 1,17 puis **2,00** fois l'EBITDA ; **2,24** avec les dettes locatives) ; clause de 2,50 (dettes locatives comprises) : DFN de **130,00 M€**, EBITDA minimal **52,00 M€**, marge de **6,00 M€** seulement (baisse de **10,34 %** de l'EBITDA) ; clause de B (3,00) : EBITDA minimal 43,33 M€ ; effets identiques en montant pour A, B et C, mais différents en échéances et en autonomie : A s'amortit dès 2029, B reporte 36,00 M€ en un bloc, C est exigible à trois mois alors que la trésorerie tombe à **22,00 M€** ; dépendance envers la société mère | 0,5 |
| 3.1-07 | Discussion des trois avis et recommandation argumentée (par exemple A couvert contre la hausse des taux, C écarté ou réduit à une ligne de secours), avec la hiérarchie des financements (autofinancement de 12,00 M€ d'abord, dette ensuite, pas d'émission d'actions) et les coûts d'agence entre la société mère et les minoritaires (marge de 0,80 point captée par CORVELLINI, soit **0,29 M€** par an, dont environ 0,11 M€ avant impôt, soit **0,08 M€** après impôt, supporté par les minoritaires ; remboursement à première demande comme moyen de pression) | 0,5 |

**Coût actuariel (items 3.1-01 à 3.1-03, M€).** Le coût est le taux qui égalise le montant reçu, diminué des frais et augmenté de l'économie d'impôt sur ces frais à la date 0, et la valeur actuelle des décaissements après impôt (annexe 3.8).

| M€ | A – Prêt bancaire indexé | B – Placement privé | C – Prêt de CORVELLINI Finanza |
|---|---:|---:|---:|
| Taux | 2,65 % + 1,35 point = 4,00 % | 4,60 % | 4,20 % |
| Frais | 0,40 % × 36,00 = 0,144 | 1,00 % × 36,00 = 0,36 | 0 |
| Flux 0 après impôt | 36,00 − 0,144 + 0,036 = 35,892 | 36,00 − 0,36 + 0,09 = 35,73 | 36,00 |
| Décaissements après impôt | 1,08 (année 1, intérêts seuls) ; 7,08 ; 6,90 ; 6,72 ; 6,54 ; 6,36 ; 6,18 | 1,242 (années 1 à 5) ; 37,242 (année 6) | 1,134 (années 1 à 5) ; 37,134 (année 6) |
| Coût avant impôt (pour information) | 4,10 % | 4,80 % | 4,20 % |
| **Coût après impôt** | **3,07 %** | **3,59 %** | **3,15 %** |

Prêt A : les intérêts sont de 36,00 × 4,00 % = 1,44 les deux premières années, puis 1,20 ; 0,96 ; 0,72 ; 0,48 ; 0,24, et le capital est remboursé par six tranches de 6,00 à partir de l'année 2. À 3,00 % (4,00 % × 0,75), la valeur actuelle des décaissements vaut exactement 36,000 : sans frais, le coût après impôt d'un emprunt dont les intérêts sont déduits l'année de leur paiement est le taux × (1 − 25 %), quel que soit l'échéancier. D'où 35,892 − 36,000 = − 0,108 à 3,00 %, 35,892 − 35,270 = + 0,622 à 3,50 %, et 3,00 % + 0,50 % × 0,108 / 0,730 = **3,07 %** : les frais de dossier ajoutent 0,07 point. Prêt B : à 3,45 % (4,60 % × 0,75), la valeur actuelle vaut 36,000 ; à 3,95 %, 1,242 × [1 − 1,0395⁻⁶] / 0,0395 + 36,00 × 1,0395⁻⁶ = 35,055 ; d'où 3,45 % + 0,50 % × 0,27 / 0,945 = **3,59 %** : la commission de 1 % pèse 0,14 point sur six ans sans amortissement. Prêt C : sans frais, **3,15 %**.

Le classement A < C < B tient à des écarts faibles entre A et C (0,08 point) et ne compare pas des produits identiques : A est à taux variable (le coût de 3,07 % suppose l'Euribor constant à 2,65 %), avec un nantissement et une clause ; B et C sont à taux fixe ; C peut être rappelé à tout moment.

**Le prêt indexé sur la durabilité (items 3.1-04 et 3.1-05).** La marge varie de ± 0,10 point selon deux objectifs vérifiés chaque année. L'enjeu financier est modeste : ± 0,10 % × 36,00 = **± 0,036 M€** la première année ; sur toute la durée, 0,10 % × (36 + 36 + 30 + 24 + 18 + 12 + 6 = 162) = **± 0,162 M€** avant impôt, **± 0,12 M€** après impôt. La vérification coûte 0,03 M€ par an, soit **0,21 M€** sur sept ans (**0,16 M€** après impôt) : même avec le bonus chaque année, l'indexation coûte plus qu'elle ne rapporte. Pour information (non exigé du candidat, ces coûts demandant chacun un nouveau calcul actuariel) : en intégrant ces frais, le coût de A atteindrait 3,17 %, au-dessus de celui de C (3,15 %) ; avec le bonus chaque année, le coût hors vérification descendrait à 3,00 %, avec le malus il monterait à 3,15 %. Aucun objectif n'étant fixé pour 2027, la marge de la première année ne peut d'ailleurs pas être ajustée : le profil probable est un malus sur les indicateurs de 2028 (+ 0,036 M€), puis un bonus sur ceux de 2029 à 2033 (− 0,10 % × 90 = − 0,090 M€), soit **− 0,054 M€** avant impôt sur la durée, encore très inférieur aux frais de vérification.

Les objectifs reprennent presque exactement les effets attendus du programme : à partir de 2029, 1,30 litre par litre pour un plafond de 1,35 (puis 1,30 en 2030, atteint sans aucune marge) et − 40 % d'émissions pour − 25 % (puis − 35 %). La marge sera donc réduite dès la vérification des indicateurs de 2029, sans effort supplémentaire : c'est la question de Mme TARDIVON. En 2028, avec 1,38 litre par litre et − 20 % seulement, aucun objectif ne serait atteint : malus probable d'une année. L'indexation récompense un programme déjà décidé, pas un progrès additionnel ; présentée comme un financement durable, elle expose à un reproche d'écoblanchiment. Ses apports restent réels : des indicateurs vérifiés chaque année par un tiers, un engagement public sur l'eau, qui est la ressource critique du groupe (sécheresse de 2025), et un signal envers les investisseurs attentifs aux critères ESG. Une sécheresse peut aussi dégrader l'indicateur d'eau indépendamment des efforts du groupe (moins de volumes embouteillés, lavages constants). À la différence d'une obligation verte, dont les fonds sont affectés à des projets, le prêt indexé laisse l'usage des fonds libre et ne porte que sur la performance mesurée. Mme VERDALIER a donc raison de parler d'un bonus « presque gratuit », mais il est presque sans valeur une fois la vérification payée, et des objectifs plus exigeants (1,25 litre par litre, réduction des émissions liées aux emballages) donneraient du sens au mécanisme.

**Structure financière (item 3.1-06, M€).**

| M€ | 31 décembre 2026 | Après le financement (A, B ou C) |
|---|---:|---:|
| Emprunts et dettes financières hors dettes locatives | 102,00 | 102,00 + 36,00 = 138,00 |
| Trésorerie | 34,00 | 34,00 − 12,00 = 22,00 |
| **DFN hors dettes locatives** | **68,00** | **116,00** |
| DFN / capitaux propres (280,00) | 0,24 | **0,41** |
| DFN / EBITDA (58,00) | 1,17 | **2,00** |
| DFN avec dettes locatives (+ 14,00) / EBITDA | 1,41 | **2,24** |

L'endettement reste raisonnable (0,41 fois les capitaux propres), mais la DFN atteint deux années d'EBITDA. La clause de 2,50, dettes locatives comprises (emprunts existants et prêt A), laisse une marge de 58,00 − 130,00 / 2,50 = **6,00 M€** : il suffirait que l'EBITDA baisse de **10,34 %** pour qu'elle joue, ce qu'une nouvelle sécheresse provoquerait facilement ; la marge est étroite jusqu'à ce que les économies de 5,20 M€ par an, à partir de 2029, et l'amortissement des emprunts éloignent le seuil. La clause plus large de B (3,00 fois l'EBITDA, soit un EBITDA minimal de 130,00 / 3,00 = 43,33 M€) laisse plus de jeu, mais les emprunts existants restent soumis à 2,50 ; C n'a aucune clause, mais sa clause de rappel joue le même rôle, au gré de la mère. Les trois solutions ont le même effet sur les rapports, car toutes trois sont des dettes de 36,00 M€ ; elles diffèrent par l'échéancier, la liquidité et l'autonomie :
- A s'amortit de 6,00 M€ par an à partir de 2029, au rythme des économies du programme ; la dette baisse régulièrement ;
- B ne rembourse rien avant 2033, puis 36,00 M€ d'un coup : risque de refinancement, mais aucune pression sur la trésorerie pendant six ans ; sa clause (3,00) est plus large ;
- C est en droit une dette à six ans, en fait une dette exigible à trois mois : 36,00 M€ peuvent être réclamés alors que la trésorerie ne serait plus que de 22,00 M€ ; MORVALIÈRE dépendrait de la volonté de son actionnaire de contrôle pour sa liquidité, ce qui réduit son autonomie financière vis-à-vis de lui alors même que C ne comporte aucune clause.

L'autofinancement de 12,00 M€ est à la portée du groupe : les prévisions dégagent (22,00 − 14,00) + (26,00 − 16,00) = **18,00 M€** en 2027 et 2028 avant dividendes, avant les intérêts du nouveau financement (36,00 × 4,00 % × 0,75 = 1,08 M€ après impôt en 2028 pour A).

**Avis et recommandation (item 3.1-07).** Mme VERDALIER défend A pour son coût et son amortissement, avec raison, mais son coût est variable : la hausse de l'Euribor qu'elle craint se couvre (question 3.3). Mme TARDIVON pointe un conflit d'intérêts : CORVELLINI emprunte à 3,40 % et prête à 4,20 %, soit une marge de 0,80 point × 36,00 = **0,29 M€** par an, captée en totalité par la société mère alors que la charge d'intérêts réduit le résultat de tous les actionnaires : les minoritaires (38 % du capital) en supportent environ 0,11 M€ par an avant impôt, soit 0,29 × 0,75 × 38 % = **0,08 M€** après impôt. Le remboursement à première demande donne à la mère un moyen de pression sur les décisions de la filiale (dividende, rachat, choix des fournisseurs) : c'est un coût d'agence entre l'actionnaire de contrôle et les minoritaires, au sens de Jensen et Meckling (1976), qui ajoute un conflit entre actionnaires au conflit classique entre dirigeants et actionnaires. M. CORVELLINI met en avant la simplicité et le soutien du groupe : le soutien est réel et le prêt pourrait rassurer les banques, mais l'absence de frais ne compense ni le taux, ni la clause de rappel.

Selon la hiérarchie des financements de Myers et Majluf (1984), le groupe recourt d'abord à l'autofinancement (12,00 M€), puis à la dette ; une émission d'actions, mal perçue par le marché quand les dirigeants sont mieux informés, diluerait les minoritaires ou obligerait CORVELLINI à souscrire pour garder 62 % : elle n'est pas envisagée. La théorie du compromis (Myers, 1977) justifie la dette tant que l'économie d'impôt l'emporte sur le risque de difficultés financières : à 2,00 fois l'EBITDA, ce risque reste limité, mais la dépendance à la ressource en eau invite à ne pas aller au-delà.

Recommandation possible : **A**, couvert pour la première période et, au-delà, par un instrument de taux à long terme ; demander à la Banque MONTSERVAN des objectifs plus exigeants ; refuser C sous sa forme actuelle ou ne l'accepter qu'au taux de 3,40 % augmenté d'une marge justifiée, sans clause de remboursement à première demande et après avis des administrateurs indépendants. B est une solution de diversification des prêteurs, sans sûreté, pour une partie du besoin si la banque limite son engagement.

**Réponses tolérées** : coûts de 3,1 %, 3,6 % et 3,2 % ; coûts calculés sans interpolation par la formule taux × 0,75 augmentée d'un ajustement pour les frais, si la démarche est expliquée (0,25 point au plus sur chacun des items 3.1-01 et 3.1-02) ; effet de l'indexation exprimé seulement en points de coût ; remarque qu'aucun objectif n'est fixé pour 2027 et profil probable de l'ajustement (− 0,054 M€), accueillis favorablement ; recommandation de B ou d'un partage A + B, si la liquidité, la clause et la diversification des prêteurs sont discutées ; recommandation de C conditionnée à une modification de ses clauses.

**Erreurs fréquentes**
- Comparer les taux nominaux sans les frais ni l'impôt, ou oublier l'économie d'impôt sur les frais (`JUR-T04`).
- Voir dans C le financement le moins risqué parce qu'il n'a ni frais ni clause, sans lire la clause de remboursement à première demande (`JUR-T13`).
- Confondre prêt indexé sur la durabilité et financement vert, ou valoriser l'indexation sans la comparer aux frais de vérification et aux effets déjà attendus du programme.
- Citer les théories sans les appliquer à la relation entre CORVELLINI et les minoritaires (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 3 (tableau d'amortissement, taux actuariel) [S] ; F07 § 4.2 (financements : coût, souplesse, garanties, clauses, maturité) [S] ; F08 § 5.1 et § 5.3 (prêt indexé sur la durabilité : marge ajustée selon des objectifs vérifiés ; affectation des fonds contre indexation ; coût d'un financement indexé) [S] ; F08 § 1.1 (théorie de l'agence) [S] ; programme 7.2.a à 7.2.d, guide p. 81-82 [V] ; F10, lignes « Jensen et Meckling (1976) », « Myers et Majluf (1984) » et « Myers (1977) » [V programme 2.1 et 7.2].

---

### 3.2 Les exigences des banques (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Principes : les accords de Bâle (Bâle III, finalisé en 2017, applicable dans l'Union depuis le 1er janvier 2025) imposent aux banques des fonds propres proportionnels à leurs risques pondérés ; un crédit long, non garanti, à un emprunteur moins bien noté consomme davantage de fonds propres, qui sont la ressource la plus chère de la banque : d'où la demande de sûretés (nantissement, hypothèque), qui réduisent ce que la banque perdrait si MORVALIÈRE ne remboursait pas, et une marge plus élevée (CHALMERANDE) ; les exigences de liquidité imposent de financer les crédits longs par des ressources stables : d'où la limite de durée (sept ans, cinq ans) | 0,5 |
| 3.2-02 | Conséquences pour MORVALIÈRE : crédit plus sélectif, plus court et garanti ; importance de la notation interne et des clauses (DFN / EBITDA) ; intérêt de la désintermédiation (placement privé auprès d'assureurs, qui ne sont pas soumis aux règles bancaires de Bâle et cherchent des placements longs) ; diversifier les prêteurs, soigner l'information des banques, maîtriser l'endettement pour garder l'accès au crédit ; aucun ratio calculé | 0,5 |

Depuis la crise de 2007-2009, les accords du comité de Bâle exigent des banques davantage de fonds propres de bonne qualité, proportionnés aux risques de leurs crédits, une limite à leur endettement et deux exigences de liquidité, l'une à court terme et l'autre à un an. La finalisation de Bâle III (2017) s'applique dans l'Union depuis le 1er janvier 2025 et encadre les modèles internes des banques. Trois conséquences éclairent les réponses des banques :
- **Sûretés** : le besoin de fonds propres d'un crédit dépend de ce que la banque risque de perdre si l'emprunteur ne rembourse pas ; le nantissement des équipements (MONTSERVAN) ou l'hypothèque sur l'usine (CHALMERANDE) la réduisent, donc réduisent les fonds propres mobilisés et la marge demandée. Sans sûreté, le même crédit coûterait plus cher à la banque, qui le refuse « à ce prix ».
- **Durée** : un crédit de sept ans immobilise des fonds propres longtemps et doit être financé par des ressources stables (dépôts durables, émissions longues), rares et coûteuses : la banque limite la durée (sept ans pour MONTSERVAN, cinq ans pour CHALMERANDE sans hypothèque).
- **Prix** : la marge rémunère le coût des fonds propres et de la liquidité consommés ; elle dépend de la notation interne de l'emprunteur, donc de son endettement (2,00 fois l'EBITDA après le programme) et de la stabilité de ses résultats.

Pour MORVALIÈRE, ces contraintes expliquent le recours à des prêteurs non bancaires : les assureurs du placement privé B, qui ne sont pas soumis aux règles bancaires de Bâle et cherchent des placements longs, acceptent six ans sans sûreté. Elles invitent aussi le groupe à diversifier ses prêteurs, à transmettre une information financière et extra-financière de qualité aux banques, à garder un endettement qui protège sa notation interne, et à ne pas épuiser ses sûretés sur un seul crédit. La relation bancaire devient un enjeu de conformité et de transparence, au-delà du seul prix.

**Réponses tolérées** : citation des deux exigences de liquidité (à court terme et à un an) par leurs sigles usuels, sans calcul ; mention du rôle de la cotation de la Banque de France ou des agences dans la notation de l'emprunteur.

**Erreurs fréquentes**
- Calculer ou chiffrer un ratio prudentiel (hors programme).
- Répondre « les banques ont des règles » sans relier fonds propres et sûretés, liquidité et durée (`JUR-T12`, `JUR-T13`).

**Références** : F09 § 2.1 et § 2.2 (Bâle III : principes, chronologie, plancher ; effets sur le coût, la sélectivité, les maturités, les garanties et la désintermédiation ; ne jamais calculer un ratio prudentiel) [V page BIS et règlement (UE) 2024/1623 pour les dates ; S pour les mécanismes] ; programme 2.2.b, guide p. 61 [V].

---

### 3.3 Le risque de taux : emprunt à terme fabriqué, option, obligation (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Montage : emprunter le 14 juin 2027 36 000 000 / (1 + 2,70 % × 6/12) = **35 520 473,61 €** jusqu'au 14 mars 2028 et placer cette somme jusqu'au 14 décembre 2027, qui rend 36 000 000 € ; remboursement le 14 mars 2028 : 35 520 473,61 × (1 + 3,20 % × 9/12) = **36 372 964,97 €** ; intérêts de la période **372 964,97 €** ; taux garanti, marge comprise : **4,14 %** | 0,5 |
| 3.3-02 | Niveau 2,20 % : taux du prêt 3,55 %, intérêts **319 500,00 €**, **perte** de **53 464,97 €** ; niveau 3,60 % : taux du prêt 4,95 %, intérêts **445 500,00 €**, **gain** de **72 535,03 €** ; le taux garanti est proche du taux implicite du contrat de décembre (2,80 % + 1,35 point = **4,15 %**) : il fixe le coût, sans profiter d'une baisse | 0,5 |
| 3.3-03 | Options : **36** contrats (achat de puts, l'emprunteur craint la hausse des taux, donc la baisse du cours) ; valeur du point de base **25 €** ; prime **10 800 €** ; valeur intrinsèque 5 points × 25 × 36 = **4 500 €** (option dans la monnaie : 97,25 > 97,20), valeur temps **6 300 €** | 0,5 |
| 3.3-04 | Niveau 2,20 % (cours 97,80) : option abandonnée, coût net 319 500 + 10 800 = **330 300 €**, taux **3,67 %** ; niveau 3,60 % (cours 96,40) : exercée, gain **76 500 €**, résultat net **65 700 €**, coût net **379 800 €**, taux **4,22 %**, égal au taux effectif maximal (2,75 % + 1,35 point + 0,12 point) ; comparaison et recommandation (terme fabriqué ferme et moins cher si les taux montent ; option plafonnée, avantageuse si l'Euribor finit sous **2,67 %**) | 0,5 |
| 3.3-05 | Obligation B émise au pair (prix 100) : duration **5,378** ans ; sensibilité 5,378 / 1,046 = **5,141** | 0,5 |
| 3.3-06 | Hausse d'un point : variation estimée **− 5,14 %** (environ − 1,85 M€), variation exacte **− 4,98 %** (prix 95,02, valeur **34,21 M€**, − 1,79 M€) ; écart dû à l'approximation linéaire de la sensibilité (la convexité, hors programme, n'est pas exigée) ; pour MORVALIÈRE, coût inchangé de 4,60 % et valeur de marché de sa dette en baisse (gain d'opportunité, sans effet sur la trésorerie) ; pour les assureurs, perte de valeur s'ils vendent avant l'échéance, aucune s'ils conservent les titres | 0,5 |

**Emprunt à terme fabriqué (items 3.3-01 et 3.3-02, euros).** MORVALIÈRE craint une hausse de l'Euribor d'ici le 14 décembre 2027. Le montage fabrique dès aujourd'hui un emprunt de trois mois qui commencera dans six mois : MORVALIÈRE emprunte à neuf mois et place à six mois la somme empruntée. Le placement rend 36 000 000 € le 14 décembre 2027, que MORVALIÈRE utilise jusqu'au 14 mars 2028, date à laquelle elle rembourse l'emprunt de neuf mois.

| Étape | Calcul | Montant |
|---|---|---:|
| Montant emprunté le 14 juin 2027 | 36 000 000 / (1 + 2,70 % × 6/12) | 35 520 473,61 |
| Placement rendu le 14 décembre 2027 | 35 520 473,61 × 1,0135 | 36 000 000,00 |
| Remboursement le 14 mars 2028 | 35 520 473,61 × (1 + 3,20 % × 9/12) | 36 372 964,97 |
| Intérêts de la période garantie | 36 372 964,97 − 36 000 000 | 372 964,97 |
| **Taux garanti** | 372 964,97 / (36 000 000 × 3/12) | **4,14 %** |

| Niveau du 14 décembre 2027 | Taux du prêt A (+ 1,35 point) | Intérêts sans couverture | Intérêts garantis | Résultat du montage |
|---|---:|---:|---:|---:|
| 2,20 % | 3,55 % | 319 500,00 | 372 964,97 | **perte de 53 464,97** |
| 3,60 % | 4,95 % | 445 500,00 | 372 964,97 | **gain de 72 535,03** |

Le taux garanti de 4,14 % est très proche du coût que le marché anticipe : le contrat de décembre cote 97,20, soit un taux implicite de 2,80 %, et 2,80 % + 1,35 point = 4,15 %. Le montage est ferme : il protège contre la hausse et prive de la baisse. Il gonfle le bilan pendant six mois (35,52 M€ empruntés et placés) et suppose une ligne de crédit à neuf mois ; c'est un instrument de gré à gré, adapté aux dates et au montant exacts.

**Options sur contrat Euribor (items 3.3-03 et 3.3-04, euros).** L'emprunteur craint la hausse des taux, donc la baisse du cours du contrat (100 − taux) : il achète des options de vente (puts). Nombre de contrats : 36 000 000 / 1 000 000 = **36** ; valeur du point de base : 1 000 000 × 0,01 % × 3/12 = **25 €** ; prime : 36 × 12 × 25 = **10 800 €**. Au 14 juin 2027, le cours (97,20) est sous le prix d'exercice (97,25) : le put est dans la monnaie de 5 points de base, d'où une valeur intrinsèque de 36 × 5 × 25 = **4 500 €** et une valeur temps de **6 300 €**, qui rémunère la possibilité d'une baisse du cours d'ici décembre.

| Niveau du 14 décembre 2027 | Cours du contrat | Exercice | Gain brut | Résultat net de la prime | Intérêts | Coût net | Taux effectif |
|---|---:|---|---:|---:|---:|---:|---:|
| 2,20 % | 97,80 | non | 0 | − 10 800,00 | 319 500,00 | **330 300,00** | **3,67 %** |
| 3,60 % | 96,40 | oui | 36 × 85 × 25 = 76 500,00 | 65 700,00 | 445 500,00 | **379 800,00** | **4,22 %** |

Le taux effectif maximal est atteint dès que l'option est exercée : prix d'exercice 2,75 % + 1,35 point + prime annualisée 0,12 point = **4,22 %**. Comparaison : le terme fabriqué fixe 4,14 % sans prime ; l'option plafonne le coût à 4,22 % et laisse profiter d'une baisse. Elle est meilleure si le coût du prêt, prime comprise, reste sous 4,14 %, soit un niveau d'Euribor inférieur à (372 964,97 − 10 800) / (36 000 000 × 3/12) − 1,35 % = **2,67 %**, proche du niveau du jour. Les options sont négociées sur un marché organisé : standardisées, liquides, sans risque de contrepartie grâce à la chambre de compensation, mais avec un risque de base si l'échéance du contrat ne coïncide pas avec la date de fixation du prêt ; la prime est payée dès juin. Recommandation possible : Mme VERDALIER craint une hausse ; si cette crainte est forte, le terme fabriqué ; si le groupe veut garder la baisse pour un coût de 10 800 €, les options. Dans les deux cas, seule la première période est couverte : pour les sept ans du prêt, un instrument de taux à long terme serait nécessaire.

**Obligation B (items 3.3-05 et 3.3-06, nominal 100).** Émise au pair, l'obligation vaut 100 au taux de 4,60 %. Duration : Σ t × flux actualisé / prix = **5,378** ans (le remboursement de l'année 6 pèse l'essentiel) ; sensibilité : 5,378 / 1,046 = **5,141**. Si les taux passent à 5,60 % juste après l'émission, la variation estimée est − 5,141 × 1 % = **− 5,14 %** (36,00 × 5,141 % = 1,85 M€) ; la valeur exacte est 95,02, soit **− 4,98 %** : les obligations ne vaudraient plus que **34,21 M€** (− 1,79 M€). L'écart (0,16 point) vient de la convexité : la sensibilité donne une approximation linéaire d'une relation courbe.

La valeur d'un titre à taux fixe varie en sens inverse des taux : ses flux étant fixes, ils valent moins quand ils sont actualisés à un taux plus élevé. Pour MORVALIÈRE, émetteur, le coût reste de 4,60 % : la baisse de valeur de sa dette est un gain d'opportunité (elle emprunte moins cher que le marché), sans effet sur sa trésorerie ; si les taux baissaient, sa dette vaudrait plus et un remboursement anticipé coûterait une indemnité qui compense les investisseurs. Pour les assureurs, la hausse fait perdre 1,79 M€ de valeur s'ils vendent avant l'échéance ; s'ils conservent les obligations six ans, ils reçoivent les flux prévus. La sensibilité de 5,14 mesure ce risque de taux, d'autant plus grand que la durée est longue et le coupon faible.

**Réponses tolérées** : taux garanti de 4,14 % calculé par la formule directe [(1 + 3,20 % × 9/12) / (1 + 2,70 % × 6/12) − 1] × 12/3 ; durées en jours (183, 274 et 91 jours) si l'hypothèse est écrite ; sensibilité présentée en valeur absolue ou négative ; duration calculée sur un nominal de 36,00 M€.

**Erreurs fréquentes**
- Placer à neuf mois et emprunter à six mois (montage inversé) ou oublier que le placement doit rendre exactement le nominal.
- Acheter des calls sur le contrat Euribor pour couvrir un emprunt (`JUR-T12`).
- Oublier la prime dans le coût net ou la décomposer sans voir que l'option est dans la monnaie.
- Conclure qu'une hausse des taux fait perdre de l'argent à l'émetteur d'une dette à taux fixe.

**Références** : F07 § 2.1 (relation inverse, duration, sensibilité, convexité hors programme), § 2.2 (forward/forward : emprunter long, placer court ; taux implicite ; futures Euribor cotés 100 − taux, valeur du point), § 2.3 (options sur futures : l'emprunteur achète un put ; valeur intrinsèque et valeur temps ; prime donnée), § 2.4 (grille de choix) [V programme et guide p. 77-78 ; S pour les formules] ; F01 § 7 (bases de calcul) [S] ; programme 6.2.a à 6.2.c [V].

---

### 3.4 Le dollar canadien (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Créance de 6 900 000 CAD et dette de 900 000 CAD à la même date : position **longue** de **6 000 000 CAD**, **ouverte** ; risque de **baisse du dollar canadien** (hausse du cours au certain) ; contre-valeur au comptant **4 000 000 €** ; baisse de 5 % : cours 1,5000 / 0,95 = **1,5789**, perte **200 000 €** | 0,5 |
| 3.4-02 | Cours à terme : 1,5000 × (1 + 3,20 % × 92 / 360) / (1 + 2,40 % × 92 / 360) = **1,5030** (+ 30 points) ; le dollar canadien, mieux rémunéré, cote en **déport** (l'euro en report) | 0,5 |
| 3.4-03 | Vente à terme : 6 000 000 / 1,5030 = **3 992 016 €** quel que soit le cours (7 984 € de moins qu'au comptant du jour : différentiel de taux) ; sans couverture : **4 166 667 €** à 1,4400, **3 797 468 €** à 1,5800 ; le terme est un contrat de gré à gré, ferme, qui ferme la position | 0,5 |
| 3.4-04 | Prime 0,80 % × 6 000 000 / 1,5000 = **32 000 €** ; à 1,4400 : option abandonnée, 4 166 667 − 32 000 = **4 134 667 €** ; à 1,5800 : option exercée à 1,5100, 3 973 510 − 32 000 = **3 941 510 €** | 0,5 |
| 3.4-05 | Valeur intrinsèque **0** (au comptant de 1,5000, le dollar canadien vaut plus qu'au prix d'exercice : 4 000 000 € > 3 973 510 €), valeur temps **32 000 €** ; l'option garantit au moins **3 941 510 €** et laisse la hausse du dollar canadien ; elle l'emporte sur le terme si le cours finit sous **1,4910** ; recommandation argumentée | 0,5 |
| 3.4-06 | Techniques internes : compensation de la dépense de 900 000 CAD (déjà dans la position nette, ne couvrir que 6 000 000 CAD) ; termaillage (MORVALIÈRE Canada peut avancer le règlement de 3 000 000 CAD si une baisse est attendue, au prix de sa trésorerie) ; facturation en euros à partir de 2028 ; limites : le risque passe à MORVALIÈRE Canada, dont les ventes sont en dollars canadiens, et reste dans le groupe | 0,5 |

**Position de change (item 3.4-01).** Le 14 septembre 2027, MORVALIÈRE SA recevra 6 900 000 CAD et paiera 900 000 CAD : sa position est **longue** de **6 000 000 CAD** et **ouverte**. En cotation au certain (1 EUR = x CAD), une hausse du cours signifie qu'un euro vaut plus de dollars canadiens, donc que le dollar canadien baisse : c'est le risque de MORVALIÈRE SA. Au comptant du jour, la position vaut 6 000 000 / 1,5000 = **4 000 000 €** ; une baisse du dollar canadien de 5 % (cours de 1,5789) la ramènerait à 3 800 000 €, soit une perte de **200 000 €**. La dépense de 900 000 CAD réduit déjà l'exposition : c'est une compensation naturelle (sans elle, la créance seule vaudrait 4 600 000 €).

**Cours à terme et vente à terme (items 3.4-02 et 3.4-03).** Par la parité des taux, F = 1,5000 × (1 + 0,032 × 92 / 360) / (1 + 0,024 × 92 / 360) = **1,5030** CAD pour 1 EUR. Le dollar canadien rapporte plus que l'euro (3,20 % contre 2,40 %) : pour qu'aucun arbitrage ne soit possible, un euro vaut plus de dollars canadiens à terme qu'au comptant ; le dollar canadien cote en **déport** (+ 30 points). La vente à terme garantit 6 000 000 / 1,5030 = **3 992 016 €**, soit 7 984 € de moins qu'au comptant du jour : c'est le prix du différentiel de taux, pas une perte de change. Le contrat, négocié de gré à gré avec la Banque MONTSERVAN, ferme la position.

**Option de vente de dollars canadiens (items 3.4-04 et 3.4-05, euros).** Prime : 0,80 % × 6 000 000 / 1,5000 = **32 000 €**. L'option est exercée si le cours dépasse le prix d'exercice de 1,5100 (le dollar canadien vaut alors moins qu'au prix garanti).

| Cours au 14 septembre 2027 | Sans couverture | Vente à terme | Option : exercice | Option : montant net de la prime |
|---|---:|---:|---|---:|
| 1,4400 (dollar canadien en hausse) | 4 166 667 | **3 992 016** | non, au comptant : 4 166 667 | **4 134 667** |
| 1,5800 (dollar canadien en baisse) | 3 797 468 | **3 992 016** | oui, à 1,5100 : 3 973 510 | **3 941 510** |

Au comptant du jour, l'option est hors de la monnaie (6 000 000 / 1,5100 = 3 973 510 € < 4 000 000 €) : sa valeur intrinsèque est nulle et toute la prime est de la valeur temps. La vente à terme est ferme et gratuite : elle fixe 3 992 016 €. L'option garantit au moins **3 941 510 €** (50 506 € de moins que le terme) et laisse profiter d'une hausse du dollar canadien ; elle devient plus avantageuse que le terme si le cours finit sous 6 000 000 / (3 992 016 + 32 000) = **1,4910**, c'est-à-dire si le dollar canadien s'apprécie d'environ 0,6 % par rapport au comptant. Recommandation possible : la vente à terme, simple et sans prime, pour une échéance courte et un montant certain ; l'option si le groupe anticipe une hausse du dollar canadien.

**Techniques internes (item 3.4-06).** M. BASSERAND propose trois techniques :
- **Compensation** : payer l'agence de publicité avec les dollars canadiens reçus évite deux conversions ; seule la position nette de 6 000 000 CAD est à couvrir, sinon le groupe se surcouvrirait de 900 000 CAD.
- **Termaillage** : MORVALIÈRE Canada pourrait régler 3 000 000 CAD dès la fin de juin si une baisse du dollar canadien est attendue, ce qui réduit de moitié l'exposition de MORVALIÈRE SA ; mais la filiale se prive de sa trésorerie, rémunérée à 3,20 % au lieu de 2,40 % pour l'euro, et pourrait devoir emprunter ; retarder le règlement si une hausse est attendue revient à spéculer.
- **Facturation en euros** à partir de 2028 : MORVALIÈRE SA ne supporterait plus le risque, mais MORVALIÈRE Canada, qui vend en dollars canadiens, le supporterait à sa place ; le risque est déplacé dans le groupe, pas supprimé. À l'échelle du groupe, il subsiste un risque sur la valeur en euros des marges réalisées au Canada.

Ces techniques internes coûtent peu et doivent précéder les couvertures de marché, mais elles ne traitent pas l'exposition du groupe à l'activité canadienne elle-même.

**Réponses tolérées** : baisse de 5 % calculée par un cours × 1,05 (1,5750, perte d'environ 190 476 €), si la méthode est écrite (0,25 point au plus pour ce calcul sur l'item 3.4-01) ; cours à terme non arrondi (1,503048 ; 3 991 889 €) ; couverture de 6 900 000 CAD si le candidat signale la surcouverture créée par la dépense (0,25 point au plus sur l'item 3.4-03) ; netting multilatéral cité comme technique complémentaire.

**Erreurs fréquentes**
- Qualifier la position de courte ou craindre la hausse du dollar canadien (`JUR-T14`).
- Couvrir la créance brute de 6 900 000 CAD sans tenir compte de la dépense.
- Inverser la formule de parité des taux et conclure à un report du dollar canadien.
- Convertir la prime au prix d'exercice ou comparer l'option au terme sans la prime (`JUR-T12`).

**Références** : F07 § 3.1 (cotation au certain, position longue ou courte, ouverte ou fermée), § 3.2 (termaillage, compensation, choix de la monnaie de facturation), § 3.3 (cours à terme par la parité des taux, report et déport ; option de change, valeur intrinsèque et valeur temps ; grille de choix) [V guide p. 78-79 ; S] ; programme 6.3.a à 6.3.d [V].

---

### 3.5 La centralisation proposée par la société mère et le placement de l'excédent (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Soldes moyens de MORVALIÈRE SA : **24,00** et **− 6,00 M€** ; intérêts sans centralisation (k€) : MORVALIÈRE SA 122,67 et − 67,47 (**55,20**) ; Sources de Cazérac 30,67 et − 22,49 (**8,18**) ; total **63,38** ; avec la convention : 30,00 M€ à 2,20 % (168,67) et − 8,00 M€ à 3,60 % (− 73,60), soit **95,07** ; gain d'intérêts **31,69 k€**, gain avec les frais évités **61,69 k€** sur le semestre | 0,5 |
| 3.5-02 | Prérequis (convention, conditions de marché, systèmes d'information, plafonds, information et accord des minoritaires de Sources de Cazérac) et risques pour une filiale cotée : risque de crédit sur une société non notée, sans garantie, jusqu'à environ **36 M€** en août ; accès à la trésorerie au moment des paiements du programme ; dépendance pour les besoins de fin d'année ; conflit d'intérêts et information des minoritaires ; avis argumenté (gain faible au regard du risque : refus ou acceptation sous conditions) | 0,5 |
| 3.5-03 | Montant plaçable sans risque : plus petit solde de juin à septembre = **16,00 M€** ; produits sur 92 jours : compte à terme **94 044 €**, OPC monétaire **83 822 €**, NEU CP de CORVELLINI Finanza **110 400 €** | 0,5 |
| 3.5-04 | Choix selon l'horizon (trois mois, identique pour les trois supports), la liquidité (OPC chaque jour ; compte à terme avec pénalité ; NEU CP revendables seulement à l'émetteur) et le risque de contrepartie (banque, OPC diversifié, société mère non notée) : écart de **16 356 €** en faveur des NEU CP, qui rémunère surtout le risque et la concentration sur la mère ; recommandation (par exemple compte à terme pour 16,00 M€, OPC pour l'excédent variable) | 0,5 |

**Gain de la centralisation (item 3.5-01, k€).** Soldes moyens de MORVALIÈRE SA : (26,00 + 30,00 + 16,00) / 3 = **24,00 M€** au troisième trimestre, (2,00 − 8,00 − 12,00) / 3 = **− 6,00 M€** au quatrième.

| k€ | T3 (92 jours) | T4 (92 jours) | Semestre |
|---|---:|---:|---:|
| MORVALIÈRE SA sans centralisation | 24 000 × 2,00 % × 92 / 360 = 122,67 | − 6 000 × 4,40 % × 92 / 360 = − 67,47 | 55,20 |
| Sources de Cazérac sans centralisation | 30,67 | − 22,49 | 8,18 |
| **Total sans centralisation** | 153,33 | − 89,96 | **63,38** |
| Avec la convention (positions de même sens) | 30 000 × 2,20 % × 92 / 360 = 168,67 | − 8 000 × 3,60 % × 92 / 360 = − 73,60 | **95,07** |

Gain d'intérêts : 95,07 − 63,38 = **31,69 k€** ; avec les frais évités, **61,69 k€** sur le semestre, soit environ 0,12 M€ par an. Le gain vient de conditions meilleures que celles des banques (2,20 % contre 2,00 % pour les excédents ; 3,60 % contre 4,40 % pour les besoins) ; les deux sociétés ayant le même sens de solde chaque trimestre, la compensation entre elles n'apporte rien ici.

**Prérequis et risques (item 3.5-02).** Une centralisation physique à solde nul suppose une convention de trésorerie, des taux conformes aux conditions de marché, un système d'information qui suit chaque jour les positions, des plafonds d'avances et un accord des sociétés participantes, dans l'intérêt propre de chacune : Sources de Cazérac a 20 % d'associés minoritaires (famille FONTAREYRE). Pour une filiale cotée, la convention proposée pose trois difficultés :
- **risque de crédit** : MORVALIÈRE prêterait chaque soir tous ses excédents à une société non notée, sans garantie, jusqu'à environ **36 M€** en août (30,00 M€ de MORVALIÈRE SA et 6,00 M€ en moyenne pour Sources de Cazérac), soit plus que la trésorerie du groupe à la fin de 2026 ;
- **accès à la trésorerie** : les fonds remontés en été doivent payer le programme et couvrir le besoin de décembre ; si CORVELLINI rencontrait des difficultés, ils pourraient ne pas revenir à temps ; en hiver, MORVALIÈRE dépendrait de la mère pour se financer ;
- **gouvernance** : les conditions sont fixées par l'actionnaire de contrôle ; les minoritaires (38 % du capital de MORVALIÈRE, 20 % de Sources de Cazérac) supportent le risque pour un gain de 0,12 M€ par an : conflit d'intérêts, information du conseil et du marché, avis des administrateurs indépendants.

Avis possible : refuser la convention sous cette forme ; l'accepter seulement avec un plafond des sommes remontées, une garantie de Gruppo CORVELLINI, une résiliation sans préavis en cas de dégradation, une information des minoritaires ; une centralisation des seules sociétés françaises auprès d'une banque, sans la mère, apporterait l'essentiel de la visibilité sans le risque.

**Placement de l'excédent de l'été (items 3.5-03 et 3.5-04).** Le montant plaçable du 1er juillet au 1er octobre sans risque d'en avoir besoin est le plus petit solde de fin de mois de juin à septembre : **16,00 M€** (septembre).

| Support | Produit sur 92 jours | Liquidité | Risque |
|---|---:|---|---|
| Compte à terme de la Banque MONTSERVAN (2,30 %) | 16 000 000 × 2,30 % × 92 / 360 = **94 044 €** | retrait possible, rémunération ramenée à 0,50 % | capital garanti par une banque |
| OPC monétaire (2,05 %) | **83 822 €** (espéré) | rachat chaque jour | faibles variations de valeur, risque diversifié |
| NEU CP de CORVELLINI Finanza (2,70 %) | **110 400 €** | revente seulement à l'émetteur | défaillance d'une société non notée, concentration sur la mère |

Les trois supports couvrent l'horizon de trois mois. Les NEU CP rapportent **16 356 €** de plus que le compte à terme (0,40 point) : cette prime rémunère surtout un risque de contrepartie sur une société non notée et une liquidité presque nulle, et elle s'ajouterait au risque de la centralisation proposée. Recommandation possible : compte à terme pour 16,00 M€ (capital garanti, durée exacte ; un retrait anticipé ne ferait perdre que le surplus de rémunération), OPC monétaire pour l'excédent qui varie d'un mois à l'autre (jusqu'à 14,00 M€ supplémentaires en août), NEU CP de CORVELLINI écartés ou limités à un faible montant.

**Réponses tolérées** : gain présenté hors frais évités (31,69 k€) avec les frais commentés à part ; montant plaçable de 16,00 M€ réparti entre le compte à terme et l'OPC ; mention d'une centralisation notionnelle bancaire comme autre solution.

**Erreurs fréquentes**
- Calculer les intérêts avec la centralisation sur le seul solde de MORVALIÈRE SA, ou oublier les frais évités.
- Conclure au seul gain, sans voir que la société cotée prête toute sa trésorerie à son actionnaire de contrôle (`JUR-T13`).
- Placer à trois mois le solde moyen du trimestre (24,00 M€) au lieu du plus petit solde.
- Choisir les NEU CP pour leur seul taux.

**Références** : F07 § 4.1 (centralisation physique, avantages, limites, prérequis), § 4.2 (supports de placement : dépôts à terme, OPC monétaires, NEU CP) [V guide p. 77 pour l'exclusion du juridique ; S] ; programme 6.1.a et 6.1.b [V].

---

### 3.6 La participation dans Verreries SILVORANE et le fonds indiciel (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Avant (75 % / 25 %) : rentabilité 0,75 × 8,50 % + 0,25 × 9,00 % = **8,63 %** ; variance 0,5625 × 0,1024 + 0,0625 × 0,0256 + 2 × 0,75 × 0,25 × 0,45 × 0,32 × 0,16 = **0,06784**, écart-type **26,05 %** ; bêta **0,93** | 0,5 |
| 3.6-02 | Après (30 % / 70 %) : rentabilité **8,85 %** ; variance **0,031437**, écart-type **17,73 %** ; bêta **0,97** : rentabilité plus élevée et risque réduit d'un tiers environ | 0,5 |
| 3.6-03 | Action SILVORANE : variance 0,1024 ; risque systématique 0,90² × 0,0256 = **0,020736** (**20,25 %**, écart-type 14,40 %) ; risque spécifique **0,081664** (**79,75 %**, écart-type 28,58 %) ; le MEDAF ne rémunère que le risque systématique (4,00 % + 0,90 × 5,00 % = 8,50 %) : le risque spécifique, diversifiable, n'est pas rémunéré | 0,5 |
| 3.6-04 | Corrélation de 0,45 < 1 : écart-type du portefeuille inférieur à la moyenne pondérée des écarts-types (26,05 % contre 28,00 % avant, 17,73 % contre 20,80 % après) ; gain d'autant plus fort que la corrélation est faible (Markowitz, 1952) ; avis : projet favorable en rentabilité et en risque (Sharpe 0,18 puis 0,27), mais participation stratégique (approvisionnement en verre, bouteilles consignées, information) ; garder une part ou obtenir un contrat d'approvisionnement long, céder progressivement | 0,5 |

**Rentabilité et risque du portefeuille (items 3.6-01 et 3.6-02).** Valeurs : 15,00 + 5,00 = 20,00 M€ avant (75 % / 25 %), 6,00 + 14,00 = 20,00 M€ après (30 % / 70 %).

| | Avant la cession | Après la cession |
|---|---:|---:|
| Rentabilité espérée | **8,63 %** | **8,85 %** |
| Variance | 0,06784 | 0,031437 |
| **Écart-type** | **26,05 %** | **17,73 %** |
| Moyenne pondérée des écarts-types | 28,00 % | 20,80 % |
| Bêta | 0,93 | 0,97 |
| Ratio de Sharpe ((rentabilité − 4,00 %) / écart-type) | 0,18 | 0,27 |

La cession augmente la rentabilité espérée (le fonds rapporte plus que SILVORANE) et réduit fortement le risque total, pour un bêta presque inchangé : le portefeuille devient plus efficient.

**Risque systématique et risque spécifique (item 3.6-03).** La variance de l'action SILVORANE (0,32² = 0,1024) se décompose en risque systématique, lié au marché, 0,90² × 0,16² = **0,020736** (20,25 % de la variance ; écart-type de 14,40 %), et en risque spécifique, propre au verrier (prix de l'énergie des fours, clients, accidents industriels), 0,1024 − 0,020736 = **0,081664** (79,75 % ; écart-type de 28,58 %). Selon le MEDAF, seul le risque systématique est rémunéré : la rentabilité espérée de SILVORANE, 8,50 %, est exactement 4,00 % + 0,90 × 5,00 %. Les quatre cinquièmes du risque de la participation ne sont donc pas rémunérés : un investisseur financier les élimine en diversifiant, et les actionnaires de MORVALIÈRE peuvent diversifier eux-mêmes.

**Corrélation et avis (item 3.6-04).** Si la corrélation était de 1, l'écart-type du portefeuille serait la moyenne pondérée des écarts-types (28,00 % puis 20,80 %). Avec une corrélation de 0,45, il est plus faible (26,05 % puis 17,73 %) : c'est l'effet de diversification de Markowitz (1952), d'autant plus fort que la corrélation est faible et que les poids sont équilibrés. Le projet améliore le couple rentabilité-risque (ratio de Sharpe de 0,18 à 0,27). Mais la participation n'est pas un placement comme les autres : achetée pendant une pénurie, elle donne un accès privilégié à un fournisseur de 40 % des bouteilles en verre, notamment des bouteilles consignées ; ramenée à 2 %, elle perdrait l'essentiel de son poids. Céder 9,00 M€ de titres d'une société du compartiment C peut aussi peser sur le cours. Avis possible : réduire la participation, mais progressivement, et après avoir obtenu un contrat d'approvisionnement de longue durée qui protège le groupe mieux qu'une participation minoritaire sans siège au conseil ; sinon, garder une part suffisante pour rester un actionnaire écouté.

**Réponses tolérées** : écarts-types de 26,0 % et 17,7 % ; décomposition faite sur les écarts-types en complément de la variance ; ratio de Treynor (0,050 puis 0,050) en complément ; avis défavorable à la cession s'il est fondé sur la sécurité des approvisionnements.

**Erreurs fréquentes**
- Calculer l'écart-type du portefeuille comme la moyenne pondérée des écarts-types (`JUR-T12`).
- Additionner les écarts-types systématique et spécifique (les variances s'additionnent, pas les écarts-types).
- Juger la participation sur les seuls chiffres, sans sa dimension stratégique (`JUR-T13`).

**Références** : F10, lignes « Markowitz (1952) » et « Sharpe (1964) » (diversification, rôle des covariances ; MEDAF, ratio de Sharpe) [V programme 5.3 ; S] ; F02 § 2 (MEDAF) [S] ; programme 5.3.a à 5.3.c, guide p. 75-77 (corrélations, espérances, écarts-types et bêtas fournis ; deux titres) [V].

---

### 3.7 L'offre de NUBALYS (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.7-01 | Réserve de précaution 2 × 6,00 = 12,00 M€ ramenée à 2 × 3,50 = 7,00 M€ : **5,00 M€** libérés ; gain brut 5,00 × (4,05 % − 2,05 %) = **100 k€** par an ; coût annuel 48 + 20 / 3 = **54,67 k€** ; gain net **45,33 k€** avant impôt, **34,00 k€** après impôt ; seuil : il faut libérer au moins **2,73 M€** de réserve, donc ramener l'erreur sous 4,63 M€ | 0,5 |
| 3.7-02 | Apports (variables explicatives pertinentes pour un groupe d'eaux : météo, promotions, saisonnalité ; prévision quotidienne à treize semaines ; temps gagné, détection d'écarts) et limites (gain mesuré par le vendeur chez deux clients ; événements sans précédent, comme une limitation préfectorale des prélèvements, absents de l'historique ; modèle opaque, difficile à justifier au conseil et aux banques ; dérive du modèle) | 0,5 |
| 3.7-03 | Rôle du nouvel acteur et données : jeune entreprise spécialisée qui apporte une technique que les banques ne proposent pas ; données sensibles (ventes par client, promotions des enseignes, comptes bancaires), hébergées hors de l'Union, utilisées pour entraîner un modèle qui sert aussi d'autres clients du secteur ; dépendance, réversibilité incomplète, fragilité financière, cyber ; recommandation (essai en parallèle, clauses sur les données, réduction progressive de la réserve) | 0,5 |

**Gain attendu (item 3.7-01, k€).** La réserve de précaution, égale à deux fois l'erreur moyenne de la prévision à quatre semaines, passerait de 12,00 M€ à 7,00 M€ : **5,00 M€** cesseraient de rapporter 2,05 % en OPC et réduiraient des tirages qui coûtent 4,05 %, soit un gain de 5,00 × 2,00 % = **100 k€** par an. L'offre coûte 48 + 20 / 3 = **54,67 k€** par an sur trois ans : gain net **45,33 k€** avant impôt, **34,00 k€** après impôt. Le gain est modeste et repose entièrement sur la précision annoncée : il faut libérer au moins 54,67 / 2,00 % = **2,73 M€** de réserve, donc ramener l'erreur moyenne de 6,00 à moins de 4,63 M€, pour que l'offre soit rentable.

**Apports et limites de l'apprentissage automatique (item 3.7-02).** Pour un groupe d'eaux minérales, les ventes dépendent de la chaleur, des promotions des enseignes et de la saison : un modèle qui croise ces données chaque nuit peut prévoir mieux qu'un tableur, repérer plus tôt un écart et libérer du temps pour le trésorier. Les limites sont fortes :
- le gain est annoncé par le vendeur, mesuré chez deux clients, sans vérification indépendante ;
- un modèle appris sur le passé prévoit mal un événement sans précédent : une limitation préfectorale des prélèvements, comme en 2025, une canicule exceptionnelle ou la perte d'un client de la grande distribution ;
- le modèle ne donne pas les raisons de ses prévisions : le trésorier ne peut ni les expliquer au conseil et aux banques, ni corriger une erreur de raisonnement ; la responsabilité de la prévision reste au groupe ;
- un modèle se dégrade quand le comportement des clients change, et il faut le surveiller.

**Rôle du nouvel acteur et données (item 3.7-03).** NUBALYS illustre les nouveaux acteurs de la finance : une jeune entreprise de technologie financière qui vend en abonnement un service spécialisé que les banques ne proposent pas, en s'appuyant sur les données et les algorithmes. Elle n'est ni un prêteur ni une banque, mais elle accéderait à des informations stratégiques : ventes par client, promotions prévues par les enseignes (que celles-ci confient sous réserve de confidentialité), mouvements des comptes bancaires. Ces données seraient hébergées hors de l'Union et, rendues anonymes, serviraient à améliorer un modèle utilisé aussi par d'autres clients du secteur des boissons, peut-être des concurrents. En fin de contrat, le modèle n'est pas rendu : la dépendance s'installe. La société est jeune (18 salariés, 3 M€ levés) : sa disparition priverait le groupe de son outil. Enfin, un accès aux comptes bancaires est une porte d'entrée pour une attaque informatique. Recommandation possible : un essai de six mois en parallèle de la prévision actuelle, avec une mesure de l'erreur par le groupe lui-même ; des clauses sur la confidentialité, l'interdiction de réutiliser les données, l'hébergement dans l'Union, la sécurité et la réversibilité ; une réduction progressive de la réserve, à mesure que la précision est démontrée.

**Réponses tolérées** : frais de mise en place comptés en totalité la première année (gain net de 32,00 k€ avant impôt cette année-là) ; mention du cadre européen sur l'intelligence artificielle, sans détail ; rapprochement avec l'efficience ou les biais (confiance excessive dans un modèle) si l'argument est relié au cas.

**Erreurs fréquentes**
- Considérer le gain annoncé comme acquis, sans essai ni vérification (`JUR-T13`).
- Développer la technique informatique au lieu des enjeux financiers et des données (`JUR-T12`).
- Oublier que la responsabilité de la prévision et de la liquidité reste au groupe.

**Références** : F06 § 6 (fintechs ; intelligence artificielle en finance : prévision de trésorerie, biais des données, opacité, responsabilité, cybersécurité ; principes, avantages et risques, sans technique informatique) [S] ; F09 § 5.3 (prévention du risque cyber, prestataires) [S] ; programme 5.4.a et 5.4.b [V].
