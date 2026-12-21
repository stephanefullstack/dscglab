# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 132 — Dossier 3 (16 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F06 marchés financiers, finance comportementale et fintech, F07 risques de taux et de change et trésorerie de groupe, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels du prêt, du crédit-bail et de l'avance remboursable ; prix des obligations dans les deux scénarios ; contrats à terme sur l'Euribor, appels de marge et taux effectif ; FRA ; position en dollars australiens ; cours à terme et vente à terme ; option de vente, valeur intrinsèque et valeur temps ; convention de trésorerie ; coûts des financements du besoin de printemps ; rentabilité, écart-type, ratio de Sharpe et décomposition du risque du contrat ; barème, liste noire, hors-programme ; interpolations, rapports de l'engagement du prêt, valeur de la ligne d'obligations, comparaisons des couvertures et frais du robot-conseiller vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un cours à terme erroné repris dans la comparaison avec l'option, ou un nombre de contrats erroné repris dans les appels de marge).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Coût actuariel après impôt du prêt, du crédit-bail et de l'avance remboursable ; avance et subvention ; dette financière nette et engagement du prêt ; avis et recommandation par les théories du financement | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 3.2 Financement intermédié ou direct ; refus de la Banque FRÉMONDE, asymétrie d'information et rationnement du crédit | `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle ; `5.1.b` Maîtriser les enseignements des asymétries d'information (Akerlof, 1970) | 2 |
| 3.3 Obligations détenues et taux ; contrats à terme sur l'Euribor ; FRA | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3,5 |
| 3.4 Position en dollars australiens ; cours à terme ; vente à terme et option de vente | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 2,5 |
| 3.5 Convention de trésorerie ; financement du besoin du printemps 2028 | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement | 2 |
| 3.6 Contrat d'indemnités de fin de carrière : rentabilité et risque de deux répartitions, risque systématique et spécifique, diversification | `5.3.a` Maîtriser la différence et le lien entre le risque spécifique et le risque systématique ; `5.3.b` Maîtriser les principes de diversification du portefeuille au sens de Markowitz (1952) ; `5.3.c` Mesurer la rentabilité et le risque du portefeuille de titres | 1,5 |
| 3.7 Allocation par le robot-conseiller de QUIRVANE | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1 |
| **Total** | | **16** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 3.1-01 à 3.1-03 ; 7.2.c = 1 avec 3.1-04 et 3.1-05 ; 7.2.b = 0,5 avec 3.1-06 ; 7.2.d = 0,5 avec 3.1-07) ; 5.1 = 2 points (5.1.a = 1 avec 3.2-01 et 3.2-02 ; 5.1.b = 1 avec 3.2-03 et 3.2-04) ; 6.2 = 3,5 points (6.2.a = 1 avec 3.3-01 et 3.3-02 ; 6.2.c = 1,5 avec 3.3-03 à 3.3-05 ; 6.2.b = 1 avec 3.3-06 et 3.3-07) ; 6.3 = 2,5 points (6.3.a = 0,5 avec 3.4-01 ; 6.3.b = 1 avec 3.4-02 et 3.4-03 ; 6.3.d = 1 avec 3.4-04 et 3.4-05) ; 6.1 = 2 points (6.1.a = 1 avec 3.5-01 et 3.5-02 ; 6.1.b = 1 avec 3.5-03 et 3.5-04) ; 5.3 = 1,5 point (5.3.c = 0,5 avec 3.6-01 ; 5.3.a = 0,5 avec 3.6-02 ; 5.3.b = 0,5 avec 3.6-03) ; 5.4 = 1 point (5.4.a = 0,5 avec 3.7-01 ; 5.4.b = 0,5 avec 3.7-02). Part du calcul : environ 9 points. Part de l'analyse : environ 7 points. Les sept questions se traitent indépendamment les unes des autres ; les questions 3.2 et 3.7, surtout rédigées, rapportent 3 points et ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les conditions du prêt, du crédit-bail, de l'avance remboursable, de la subvention, des couvertures, de la convention de trésorerie, des financements à court terme, du contrat d'assurance et de l'offre de QUIRVANE sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendues (exclusions de 6.1 et de 7.2). L'engagement d'indemnités de fin de carrière est fourni : aucun calcul actuariel n'est demandé. Les primes des options sont fournies : aucun modèle d'évaluation n'est demandé (exclusions de 6.2 et 6.3). Le portefeuille est limité à deux fonds, la corrélation et le bêta sont fournis (5.3). Le dossier finance le programme de 30,00 M€ comme une décision prise : il ne donne ni la valeur de TALMIRANE, ni le prix de rachat des actions de la branche CASSAUREL, ni le choix de la voie de sortie, et retient le périmètre et l'actionnariat du groupe au 31 décembre 2026.

---

### 3.1 Prêt bancaire, crédit-bail immobilier, avance remboursable et subvention (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Source A (12,00 M€) : taux 2,65 % + 1,75 point = **4,40 %** ; frais **0,072 M€** ; flux 0 après impôt 12,00 − 0,072 + 0,018 = **11,946** ; décaissements après impôt 2,110 ; 2,054 ; 1,997 ; 1,941 ; 1,884 ; 1,827 ; 1,771 ; avec les valeurs actuelles fournies, valeurs actuelles nettes **− 0,054** à 3,30 % et **+ 0,161** à 3,80 % : coût après impôt **3,43 %** | 0,5 |
| 3.1-02 | Source B (10,00 M€) : décaissement annuel après impôt = loyer 1,06 × 0,75 + économie d'impôt perdue sur l'amortissement 10,00 / 12 × 25 % = 0,795 + 0,208 = **1,003** (années 1 à 12), plus l'option de **1,00** en année 12 ; valeurs actuelles **10,041** à 4,00 % et **9,739** à 4,50 % ; valeurs actuelles nettes **− 0,041** et **+ 0,261** : coût après impôt **4,07 %** | 0,5 |
| 3.1-03 | Source C en cas de succès : flux 0 de **3,00** ; décaissements après impôt 0,90 − 0,15 × 25 % = **0,8625** en années 3 à 6 ; valeurs actuelles nettes **− 0,022** à 3,00 % et **+ 0,043** à 3,50 % : coût après impôt **3,17 %** ; classement C **3,17 %** < A **3,43 %** < B **4,07 %** ; A est à taux variable (coût calculé avec un Euribor constant), B à loyers fixes, C conditionnel | 0,5 |
| 3.1-04 | Avance remboursable : 50 % des dépenses de développement, soit 4,00 M€, plafonnée à **3,00 M€** ; sans intérêt, remboursement après le lancement (années 3 à 6) ; en cas d'échec, remboursement de **0,60 M€** seulement : **2,40 M€**, soit **80 %**, restent acquis ; partage du risque d'un projet de développement avec l'agence, qui supporte l'échec et prend un complément en cas de succès ; financement adapté à des dépenses comptées en charges qu'aucune banque ne finance sans garantie | 0,5 |
| 3.1-05 | Subvention : 20 % × 6,00 = 1,20 M€, plafonnée à **1,00 M€** ; ressource non remboursable qui réduit le besoin de financement ; condition de créer 20 emplois et de les maintenir cinq ans, sinon reversement au prorata (par exemple **0,25 M€** si 15 emplois seulement sont créés) ; dans le plan, avance et subvention couvrent **4,00 M€** (13 % du programme), complément et non substitut des financements bancaires, avec un effet de signal envers les prêteurs | 0,5 |
| 3.1-06 | Rapport (DFN + engagement de crédit-bail) / EBITDA : **0,97** fin 2026 ; **2,19** fin 2027, **2,13** fin 2028, **1,66** fin 2029 pour une limite de **2,25** ; EBITDA minimal **14,04**, **14,77** et **13,00 M€** ; marge de sécurité **0,36 M€ (2,47 %)**, **0,83 M€ (5,33 %)** et **4,60 M€ (26,16 %)** ; (pour information, hors crédit-bail : 1,50 ; 1,53 ; 1,16) le crédit-bail ne desserre pas l'engagement, puisque la banque le compte ; l'endettement est multiplié par plus de deux en 2027 et l'engagement est tenu de très peu en 2027 et 2028 | 0,5 |
| 3.1-07 | Discussion des avis (M. AUBRÉGAL : 22,00 M€ de prêt refusés par les banques et même rapport ; Mme VARCHAMBE : crédit-bail long et hors des lignes bancaires, avance peu coûteuse) et recommandation argumentée, avec la hiérarchie des financements (autofinancement, puis dette et aides, pas d'actions) et la théorie du compromis (économie d'impôt contre risque de difficultés financières près de la limite de 2,25) | 0,5 |

**Coût actuariel (items 3.1-01 à 3.1-03, M€).** Le coût est le taux qui égalise le montant reçu, diminué des frais et augmenté de l'économie d'impôt sur ces frais à la date 0, et la valeur actuelle des décaissements après impôt (annexe 3.7).

| M€ | A – Prêt bancaire | B – Crédit-bail immobilier | C – Avance remboursable (succès) |
|---|---:|---:|---:|
| Montant | 12,00 | 10,00 (valeur du bâtiment) | 3,00 |
| Taux | 2,65 % + 1,75 point = 4,40 % | implicite | aucun |
| Flux 0 après impôt | 12,00 − 0,072 + 0,018 = 11,946 | 10,00 | 3,00 |
| Décaissements après impôt | 2,110 ; 2,054 ; 1,997 ; 1,941 ; 1,884 ; 1,827 ; 1,771 | 1,003 (années 1 à 12) + 1,00 (année 12) | 0 ; 0 ; 0,8625 (années 3 à 6) |
| Premier taux d'interpolation | 3,30 % : VA 12,000, VAN − 0,054 | 4,00 % : VA 10,041, VAN − 0,041 | 3,00 % : VA 3,022, VAN − 0,022 |
| Second taux | 3,80 % : VA 11,785, VAN + 0,161 | 4,50 % : VA 9,739, VAN + 0,261 | 3,50 % : VA 2,957, VAN + 0,043 |
| Coût avant impôt (pour information) | 4,57 % | 4,92 % | 4,16 % |
| **Coût après impôt** | **3,43 %** | **4,07 %** | **3,17 %** |

Source A : amortissement de 12,00 / 7 = 1,714 par an ; intérêts de 12,00 × 4,40 % = 0,528 la première année, puis 0,453 ; 0,377 ; 0,302 ; 0,226 ; 0,151 ; 0,075. Au taux de 3,30 % (4,40 % × 0,75), la valeur actuelle vaut exactement 12,000 : sans frais, le coût après impôt serait le taux × (1 − 25 %). D'où 3,30 % + 0,50 % × 0,054 / 0,215 = **3,43 %** : les frais de 0,60 % ajoutent 0,13 point.

Source B : le crédit-bail évite de décaisser 10,00 M€ à la date 0 ; en contrepartie, TALMIRANE paie des loyers déductibles et perd l'économie d'impôt qu'elle aurait obtenue en amortissant le bâtiment acheté. À 4,00 % : 1,003 × (1 − 1,04⁻¹²) / 0,04 + 1,00 × 1,04⁻¹² = 1,003 × 9,3851 + 0,6246 = **10,041** ; à 4,50 % : 1,003 × 9,1186 + 0,5897 = **9,739** ; d'où 4,00 % + 0,50 % × 0,041 / 0,302 = **4,07 %**.

Source C : 3,00 % + 0,50 % × 0,022 / 0,065 = **3,17 %**. En cas de succès, TALMIRANE rend 3,60 M€ pour 3,00 M€ reçus, mais seulement à partir de la troisième année : le coût, 4,16 % avant impôt, reste le plus bas.

Le classement C < A < B ne compare pas des produits identiques. Le coût de A suppose l'Euribor constant à 2,65 % : une hausse d'un point le porterait à environ 4,18 % après impôt. B coûte 0,64 point de plus que A, soit environ 0,06 M€ par an sur 10,00 M€, mais il finance 100 % du bâtiment sur douze ans, à loyers fixes, sans mobiliser les lignes des banques. C est le moins cher et son coût devient négatif en cas d'échec.

**L'avance remboursable et la subvention (items 3.1-04 et 3.1-05).** Le fauteuil verticalisateur est un projet de développement risqué, dont les dépenses sont comptées en charges : elles ne constituent pas un actif que l'on peut donner en garantie, et une banque ne les finance qu'à titre accessoire. L'avance remboursable de l'agence publique comble ce manque :
- elle est **plafonnée** (3,00 M€ au lieu des 4,00 M€ que donnerait le taux de 50 %) et **sans intérêt** ;
- elle **partage le risque** : en cas de succès, TALMIRANE rend 3,60 M€, dont un complément de 0,60 M€ qui rémunère l'agence ; en cas d'échec, elle ne rend que 0,60 M€ et garde **2,40 M€ (80 %)**, qui deviennent une subvention de fait ; le financement est remboursé quand le projet produit des recettes ;
- elle est traitée par la Banque CORBELANNE comme des **quasi-fonds propres** : si la banque la comptait comme une dette, le rapport de 2027 passerait de 2,19 à (21,60 + 10,00 + 3,00) / 14,40 = **2,40**, au-delà de la limite de 2,25 ;
- ses contreparties : compte rendu annuel, obligation de fabriquer le fauteuil à Haudrevaux, dépendance au calendrier de l'agence.

La **subvention régionale** (20 % × 6,00 = 1,20 M€, plafonnée à **1,00 M€**) ne se rembourse pas si les 20 emplois sont créés et maintenus cinq ans ; dans le cas contraire, elle est reversée au prorata (5 / 20 × 1,00 = **0,25 M€** si seulement 15 emplois sont créés). C'est une ressource conditionnelle, pas un apport certain. Avance et subvention couvrent **4,00 M€**, soit environ 13 % du programme : elles complètent les financements bancaires sans les remplacer, et leur obtention rassure les prêteurs, qui y voient un projet examiné par un tiers.

**Structure financière et engagement du prêt A (item 3.1-06, M€).**

| M€ | 31/12/2026 | 31/12/2027 | 31/12/2028 | 31/12/2029 |
|---|---:|---:|---:|---:|
| DFN hors crédit-bail et hors avance | 13,00 | 21,60 | 23,80 | 20,40 |
| Engagement de crédit-bail | — | 10,00 | 9,43 | 8,84 |
| DFN + crédit-bail | 13,00 | 31,60 | 33,23 | 29,24 |
| EBITDA | 13,40 | 14,40 | 15,60 | 17,60 |
| **Rapport** | **0,97** | **2,19** | **2,13** | **1,66** |
| Rapport hors crédit-bail (pour information) | 0,97 | 1,50 | 1,53 | 1,16 |
| EBITDA minimal = (DFN + crédit-bail) / 2,25 | 5,78 | **14,04** | **14,77** | **13,00** |
| **Marge de sécurité** | 7,62 | **0,36 (2,47 %)** | **0,83 (5,33 %)** | **4,60 (26,16 %)** |

Le programme fait passer l'endettement, crédit-bail compris, de 13,00 à 31,60 M€ et le rapport de 0,97 à 2,19 fois l'EBITDA. Ces rapports reposent sur le scénario prudent de la banque : c'est lui qui mesure la résistance de l'engagement, l'EBITDA du directoire étant plus élevé. L'engagement de 2,25 est tenu, mais avec une marge de 0,36 M€ seulement en 2027 : une baisse de l'EBITDA de 2,5 %, un retard de chantier ou une hausse des stocks de batteries suffirait à le dépasser. La marge ne redevient confortable qu'en 2029, quand l'agrandissement et le fauteuil verticalisateur produisent leurs effets. Le crédit-bail sort la dette du bilan en règles françaises (rapport de 1,50 hors crédit-bail), mais la banque le réintègre : il ne crée aucune capacité d'endettement supplémentaire au regard de l'engagement.

**Avis et recommandation (item 3.1-07).** M. AUBRÉGAL a raison de rappeler que le crédit-bail coûte plus cher que le prêt (4,07 % contre 3,43 % après impôt). Mais sa solution n'existe pas : la Banque CORBELANNE limite le prêt bancaire à 12,00 M€ et la Banque FRÉMONDE plafonne sa part ; 22,00 M€ de prêt donneraient d'ailleurs le même rapport de 2,19, puisque l'engagement compte le crédit-bail. Mme VARCHAMBE voit juste sur la durée (douze ans pour un bâtiment, contre sept ans pour le prêt), sur l'apport d'un nouveau prêteur et sur l'intérêt de l'avance, dont le coût est faible en cas de succès et négatif en cas d'échec.

Selon la hiérarchie des financements de Myers et Majluf (1984), l'entreprise préfère l'autofinancement, puis la dette, puis l'émission d'actions, mal perçue quand les dirigeants sont mieux informés que les investisseurs. Le plan suit cet ordre : 4,00 M€ d'autofinancement, puis la dette (A et B), complétée par les aides publiques, sans ouverture du capital ; le refus du président est cohérent avec cette hiérarchie, autant qu'avec la volonté de ne pas modifier l'équilibre entre les actionnaires au moment où la branche CASSAUREL demande à sortir. La théorie du compromis (Myers, 1977) en fixe la limite : l'économie d'impôt sur les intérêts a pour contrepartie un risque de difficultés financières qui croît quand l'endettement s'approche de la limite des prêteurs. À 2,19 pour 2,25, TALMIRANE est à sa capacité d'endettement : les aides (avance comptée en quasi-fonds propres, subvention) sont précieuses parce qu'elles financent sans alourdir le rapport. Recommandation possible : **le plan de Mme VARCHAMBE**, en négociant une limite de 2,50 pour 2027 et 2028, en gardant une réserve de trésorerie et en couvrant le taux du prêt A (question 3.3).

**Réponses tolérées** : coûts de 3,4 %, 4,1 % et 3,2 % ; coûts calculés à la calculatrice financière, sans interpolation (3,42 %, 4,07 %, 3,17 %) ; coût de C présenté avant impôt (4,16 %) si l'absence d'effet de l'impôt est justifiée ; coût de C en cas d'échec présenté comme un taux fortement négatif (environ − 42 %) plutôt que comme une part acquise ; recommandation d'un autre partage, ou d'un recours plus large à l'autofinancement, si l'engagement, la durée et la position des banques sont discutés.

**Erreurs fréquentes**
- Comparer les taux nominaux sans les frais ni l'impôt, ou oublier, pour le crédit-bail, l'économie d'impôt perdue sur l'amortissement du bâtiment (`JUR-T04`).
- Classer A avant B sans dire que le coût de A dépend de l'Euribor.
- Conclure que le crédit-bail améliore le rapport de l'engagement alors que la banque le compte (`JUR-T03`).
- Citer les théories sans les appliquer au refus d'ouvrir le capital et à la proximité de la limite (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 3 (tableau d'amortissement, taux actuariel) [S] ; F07 § 4.2 (financements : coût, souplesse, garanties, engagements, maturité) [S] ; programme 7.2.a à 7.2.d, guide p. 81-82 (financements publics, subventions, aides et prêts en faveur des PME, financement de la R&D, comparaison chiffrée, effets sur la liquidité et l'autonomie) [V] ; F10, lignes « Myers et Majluf (1984) » et « Myers (1977) » [V programme 7.2].

---

### 3.2 Financement intermédié ou direct, et refus de la Banque FRÉMONDE (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Opposition : le financement intermédié passe par un établissement qui collecte des ressources, analyse le risque, produit une information privée dans une relation durable, porte le risque et se protège par des garanties et des engagements ; le financement direct met l'entreprise en relation avec les investisseurs par l'émission de titres (actions, obligations, titres à court terme), ce qui suppose une information publique et régulière, souvent une notation, une taille minimale et des coûts fixes d'émission | 0,5 |
| 3.2-02 | Application : TALMIRANE (94 M€ de chiffre d'affaires, non cotée, non notée, besoin de 30,00 M€ fractionné en projets) n'a ni la taille ni l'information publique qu'exigent les marchés ; tous ses financements sont intermédiés (banques, crédit-bailleur, agence publique, Région) ; le marché des actions est écarté par les actionnaires ; la banque connaît le groupe et adapte le crédit à chaque projet | 0,5 |
| 3.2-03 | Asymétrie d'information au sens d'Akerlof (1970) : la banque connaît mal le marché du fauteuil verticalisateur et l'avenir de l'actionnariat ; sélection adverse (un taux plus élevé attire ou signale les emprunteurs les plus risqués) et aléa moral (un taux plus élevé pousse vers des projets plus risqués) ; d'où le **rationnement du crédit** : la banque plafonne la quantité (4,00 M€) au lieu de relever le prix, et la marge de 2,25 points proposée ne la rassure pas | 0,5 |
| 3.2-04 | Réponses de TALMIRANE : réduire l'asymétrie (prévisions détaillées, plan du fauteuil et premières commandes, comptes et situations régulières, tableau de bord de l'engagement), garanties et engagements, signal de l'avance de l'agence et de la subvention, relation durable et diversification des prêteurs, clarification de l'accord entre les associés ; limites prudentielles et exigences de fonds propres des banques, sans calcul | 0,5 |

Le **financement intermédié** repose sur un établissement financier (banque, société de crédit-bail, agence publique) qui transforme des ressources en crédits et supporte le risque de l'emprunteur. Sa force tient à l'information : une banque qui suit TALMIRANE connaît ses comptes, ses prévisions et ses dirigeants, ce qui lui permet de prêter à une société sans information publique. Elle se protège par des garanties (nantissement des équipements, propriété du bâtiment pour le crédit-bailleur) et par des engagements (rapport de 2,25). Le **financement direct** consiste à émettre des titres souscrits par des investisseurs (actions, obligations, titres négociables à court terme) : il exige une information publique et régulière, souvent une notation, et une taille minimale qui amortit les coûts fixes (arrangement, documentation, audit, communication).

Une entreprise non cotée de 94 M€ de chiffre d'affaires, dont le besoin de 30,00 M€ se répartit entre un bâtiment, des équipements, un entrepôt et un projet de développement, n'a ni la taille ni l'information publique qui permettraient d'émettre des titres dans de bonnes conditions. Le marché des actions est en outre écarté par le directoire. Tous les financements du plan sont donc intermédiés, et chacun est adapté à son objet : prêt amortissable pour les équipements, crédit-bail pour le bâtiment, avance remboursable pour le développement, subvention pour l'emploi.

Le refus de la **Banque FRÉMONDE** illustre les enseignements d'Akerlof (1970). La banque, entrée en 2024, connaît moins bien le groupe que la Banque CORBELANNE ; elle dit ne pas comprendre le marché du fauteuil verticalisateur et s'inquiète de l'avenir de l'actionnariat familial. Face à cette asymétrie, relever le taux ne la protège pas :
- par **sélection adverse**, les emprunteurs prêts à payer un taux élevé sont souvent les plus risqués : l'offre de TALMIRANE de payer 2,25 points au lieu de 1,75 peut être lue comme un signal défavorable ;
- par **aléa moral**, un crédit plus cher pèse sur les flux de l'emprunteur et peut l'inciter à prendre plus de risques pour le rembourser.

La banque préfère donc **rationner le crédit** : elle fixe une limite en quantité (4,00 M€ pour le groupe) quel que soit le prix. Ce rationnement s'ajoute aux limites de concentration et aux exigences de fonds propres et de liquidité des banques (sans calcul). Pour le desserrer, TALMIRANE doit produire de l'information (prévisions, plan du fauteuil, premières commandes de prestataires, situations trimestrielles, suivi de l'engagement), offrir des garanties, s'appuyer sur le signal que constituent l'avance de l'agence et la subvention, clarifier l'accord entre les associés familiaux et entretenir une relation durable avec plusieurs banques.

**Réponses tolérées** : présentation de la notation interne et de la mesure du risque par la banque sans calcul ; distinction entre risque d'information avant le contrat et après le contrat présentée sans les termes de sélection adverse et d'aléa moral, si le mécanisme est expliqué ; mention de la hiérarchie des financements pour justifier la préférence pour la dette.

**Erreurs fréquentes**
- Réciter les caractéristiques du financement direct sans les rapporter à la taille et au statut de TALMIRANE (`JUR-T13`).
- Expliquer le refus par une « mauvaise santé » du groupe alors que le rapport de 2026 est de 0,97 : le refus tient à l'information, pas à la solvabilité constatée.
- Citer Akerlof (1970) sans relier la sélection adverse au refus d'un taux plus élevé : seuls ses enseignements, appliqués au cas, sont attendus (`JUR-M01`).

**Références** : F06 § 1 (financement direct et indirect) et § 2 (asymétries d'information, rationnement du crédit, réponses) [V guide p. 72-73] ; F10, ligne « Akerlof (1970) » [V programme 5.1] ; programme 5.1.a et 5.1.b, guide p. 72-73 [V].

---

### 3.3 Obligations détenues, contrats à terme sur l'Euribor et FRA (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Prix d'une obligation de 100 € (coupon 3,20, quatre ans) : **100,00** au taux actuel de 3,20 % ; **96,39** à 4,20 % ; **103,02** à 2,40 % ; ligne de 30 000 titres : **3 000 000 €**, **2 891 614 €** (**− 108 386 €**, − 3,61 %) et **3 090 505 €** (**+ 90 505 €**, + 3,02 %) | 0,5 |
| 3.3-02 | Relation inverse : la valeur d'un titre à taux fixe est la somme des flux actualisés au taux du marché ; elle baisse quand le taux monte ; perte réelle parce que la cession est prévue (les titres conservés jusqu'à l'échéance seraient remboursés au pair) ; commentaire de M. BERTEVAL inexact : une hausse des taux fait perdre sur les obligations **et** renchérit le prêt à taux variable (22 500 € de plus sur la première période à 3,40 % qu'à 2,65 %) ; les deux expositions vont dans le même sens et s'additionnent | 0,5 |
| 3.3-03 | Couverture : TALMIRANE emprunte à taux variable et craint la hausse : elle **vend** des contrats ; nombre = 12 000 000 / 1 000 000 = **12** ; valeur du point de base **25 €** ; dépôt **6 000 €** ; taux garanti 100 − 97,20 = 2,80 %, soit **4,55 %** avec la marge ; appels de marge du scénario de hausse **+ 3 000 €**, **+ 4 500 €**, **+ 4 500 €**, **+ 6 000 €** (cumul **+ 18 000 €**) | 0,5 |
| 3.3-04 | Hausse (Euribor 3,40 %, cours 96,60) : résultat **+ 18 000 €**, intérêts **154 500 €**, coût net **136 500 €**, taux effectif **4,55 %** ; baisse (Euribor 2,10 %, cours 97,90) : résultat **− 21 000 €** (appels de marge versés), intérêts **115 500 €**, coût net **136 500 €**, taux effectif **4,55 %** | 0,5 |
| 3.3-05 | Mécanisme du marché organisé : contrats standardisés, chambre de compensation qui supprime le risque de contrepartie, dépôt de garantie et appels de marge quotidiens à financer (21 000 € dans le scénario de baisse), revente possible à tout moment ; risque de base nul ici (échéance du contrat le 15 septembre, jour de fixation du taux, et nominal égal à 12 contrats) ; couverture d'une seule période de trois mois sur un prêt de sept ans | 0,5 |
| 3.3-06 | FRA : différentiel **+ 16 500 €** reçu (hausse) ou **− 22 500 €** versé (baisse) ; intérêts 154 500 € ou 115 500 € ; coût net **138 000 €** dans les deux cas ; taux effectif **4,60 %** (2,85 % + 1,75 point) | 0,5 |
| 3.3-07 | Comparaison et recommandation : les contrats garantissent 0,05 point de moins, soit **1 500 €** sur la période, mais imposent dépôt, appels de marge et suivi quotidien ; le FRA est sur mesure (montant et dates), sans mouvement de trésorerie avant le 14 décembre, avec un risque de contrepartie sur la banque ; deux instruments fermes qui font renoncer à la baisse ; choix argumenté (par exemple le FRA pour sa simplicité) | 0,5 |

**Obligations détenues (items 3.3-01 et 3.3-02).** Le prix d'une obligation est la valeur actuelle de ses flux restants au taux actuariel du marché. Au taux actuel de 3,20 %, égal au coupon, le titre vaut le pair.

| Prix pour 100 € | Taux actuariel | Prix | Ligne de 30 000 titres | Variation |
|---|---:|---:|---:|---:|
| Taux actuel | 3,20 % | 100,00 | 3 000 000 € | — |
| Hausse des taux | 4,20 % | 3,20 × (1 − 1,042⁻⁴) / 0,042 + 100 × 1,042⁻⁴ = **96,39** | **2 891 614 €** | **− 108 386 €** (− 3,61 %) |
| Baisse des taux | 2,40 % | **103,02** | **3 090 505 €** | **+ 90 505 €** (+ 3,02 %) |

La valeur varie en sens inverse du taux : un investisseur qui achète le titre après une hausse exige le nouveau taux, ce qui oblige à baisser le prix pour que le coupon de 3,20 % lui procure 4,20 %. La sensibilité de ce titre est d'environ − 3,70 (duration de 3,82 ans) : une hausse d'un point fait perdre environ 3,7 % ; la variation exacte (− 3,61 % pour + 1 point, + 3,02 % pour − 0,80 point) est un peu plus favorable que cette approximation. La perte n'est réelle que parce que la cession est prévue le 15 septembre : conservées jusqu'en 2031, les obligations seraient remboursées au pair.

Le commentaire de M. BERTEVAL est inexact. Les obligations à taux fixe perdent de la valeur quand les taux montent ; le prêt A à taux variable coûte alors plus cher (12 000 000 × (3,40 % − 2,65 %) × 90 / 360 = **22 500 €** de plus sur la première période). Les deux expositions jouent dans le même sens : en cas de hausse, TALMIRANE perd sur les deux tableaux (− 108 386 € à la cession et des intérêts plus élevés) ; en cas de baisse, elle gagne sur les deux. Seuls des placements à taux variable compenseraient une dette à taux variable. Le risque est concentré sur le 15 septembre, jour de la cession et du tirage.

**Contrats à terme sur l'Euribor 3 mois (items 3.3-03 à 3.3-05).** Le cours du contrat vaut 100 − taux : il baisse quand le taux monte. L'emprunteur qui craint la hausse **vend** des contrats aujourd'hui à 97,20 et les rachète (ou les laisse dénouer) le 15 septembre : si le taux monte, le cours baisse et la vente rapporte.
- Nombre de contrats : 12 000 000 / 1 000 000 × 3 / 3 = **12** ; valeur du point de base : 1 000 000 × 0,01 % × 90 / 360 = **25 €** ; dépôt de garantie : 12 × 500 = **6 000 €**.
- Taux garanti : 100 − 97,20 = 2,80 %, soit **4,55 %** avec la marge de 1,75 point.

| Scénario de hausse | 30/06 | 30/07 | 31/08 | 15/09 | Cumul |
|---|---:|---:|---:|---:|---:|
| Cours du contrat | 97,10 | 96,95 | 96,80 | 96,60 | |
| Variation (points de base) | − 10 | − 15 | − 15 | − 20 | − 60 |
| **Appel de marge reçu** (12 × points × 25 €) | **+ 3 000** | **+ 4 500** | **+ 4 500** | **+ 6 000** | **+ 18 000** |

| Euros | Hausse : Euribor 3,40 % | Baisse : Euribor 2,10 % |
|---|---:|---:|
| Cours de dénouement | 96,60 | 97,90 |
| Résultat sur les contrats = 12 × (97,20 − cours) × 100 × 25 | **+ 18 000** | **− 21 000** |
| Intérêts = 12 000 000 × (Euribor + 1,75 %) × 90 / 360 | 154 500 | 115 500 |
| **Coût net** | **136 500** | **136 500** |
| **Taux effectif** = coût net / (12 000 000 × 90 / 360) | **4,55 %** | **4,55 %** |

Le taux est figé à 4,55 % dans les deux scénarios : le gain sur les contrats compense la hausse des intérêts, la perte sur les contrats absorbe leur baisse. Le résultat n'est pas encaissé le 15 septembre en une fois, mais au jour le jour par les appels de marge : dans le scénario de baisse, TALMIRANE doit verser 21 000 € avant même de tirer le prêt, en plus du dépôt de 6 000 €. La chambre de compensation, contrepartie de toutes les positions, supprime le risque de défaillance d'une contrepartie. Ici, le contrat arrive à échéance le jour même où le taux du prêt est fixé et son nominal (12 contrats) correspond exactement au montant : il n'y a ni risque de base, ni couverture imparfaite. La couverture ne vaut que pour la première période : les 27 périodes suivantes du prêt restent exposées.

**FRA (items 3.3-06 et 3.3-07).**

| Euros | Hausse : Euribor 3,40 % | Baisse : Euribor 2,10 % |
|---|---:|---:|
| Intérêts du prêt | 154 500 | 115 500 |
| Différentiel = 12 000 000 × (Euribor − 2,85 %) × 90 / 360 | **+ 16 500** (reçu) | **− 22 500** (versé) |
| **Coût net** | **138 000** | **138 000** |
| **Taux effectif** | **4,60 %** | **4,60 %** |

| Critère | Contrats à terme | FRA |
|---|---|---|
| Taux garanti, marge comprise | **4,55 %** | 4,60 % (+ 1 500 € sur la période) |
| Adaptation | contrats standardisés de 1 000 000 €, échéances fixes | sur mesure : montant et dates du prêt |
| Trésorerie | dépôt de 6 000 € et appels de marge quotidiens | aucun flux avant le 14 décembre |
| Contrepartie | chambre de compensation | Banque CORBELANNE |
| Sortie | revente à tout moment sur le marché | négociation avec la banque |
| Baisse des taux | non conservée | non conservée |

M. BERTEVAL a raison sur le chiffre : les contrats garantissent un taux plus bas de 0,05 point. Mais l'écart (1 500 € sur trois mois) est faible au regard du suivi quotidien des appels de marge, d'un possible décaissement de 21 000 € en cas de baisse et de la gestion d'un compte sur un marché organisé pour une entreprise qui n'y intervient pas. Le FRA, conclu avec la banque prêteuse, est plus simple. Recommandation possible : le FRA, ou les contrats si la direction accepte leur gestion ; dans les deux cas, réfléchir à une couverture de toute la durée du prêt, puisque ces instruments ne protègent que la première période.

**Réponses tolérées** : prix arrondis (96,4 et 103,0) ; variation calculée par la sensibilité (− 3,70 % et + 2,96 %) si la méthode est annoncée ; appels de marge présentés en points de base ; recommandation des contrats à terme si leur gestion et leur trésorerie sont discutées ; différentiel du FRA présenté actualisé si la convention est écrite.

**Erreurs fréquentes**
- Acheter des contrats pour se protéger d'une hausse des taux, ou calculer le résultat sur le nominal plutôt qu'en points de base (`JUR-T04`).
- Oublier que le résultat des contrats est encaissé ou versé au jour le jour par les appels de marge.
- Croire que des obligations à taux fixe compensent une dette à taux variable (`JUR-T13`).
- Comparer les deux couvertures sur le seul taux, sans la souplesse, la trésorerie et la contrepartie.

**Références** : F07 § 2.1 (exposition, relation valeur-taux, duration et sensibilité), § 2.2 (FRA, futures de taux : vente par l'emprunteur, valeur du point, dépôt et appels de marge, base) et § 2.4 (grille de choix d'une couverture) [S] ; programme 6.2.a à 6.2.c, guide p. 77-78 [V].

---

### 3.4 Le dollar australien : position, vente à terme et option de vente (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Position de TALMIRANE Mobilité au 13 septembre 2027 : 4 300 000 − 700 000 = **+ 3 600 000 AUD**, position **longue** et **ouverte** ; risque de **baisse** du dollar australien (hausse du cours au certain) ; contre-valeur **2 093 023 €** ; les achats locaux de TALMIRANE Australia sont réglés en AUD sur ses recettes en AUD : ils ne créent pas de risque de transaction pour la filiale et ne sont pas des flux de la société mère | 0,5 |
| 3.4-02 | Cours à terme : 1,7200 × (1 + 3,80 % × 91 / 360) / (1 + 2,60 % × 91 / 360) = **1,7252** ; points de swap **+ 52** | 0,5 |
| 3.4-03 | Cours à terme supérieur au comptant : l'euro cote en **report** et le dollar australien en **déport**, parce que le taux du dollar australien est plus élevé ; vente à terme : 3 600 000 / 1,7252 = **2 086 715 €**, soit **6 308 €** de moins qu'au comptant du jour : différentiel de taux, pas une perte | 0,5 |
| 3.4-04 | Option : prime 1,30 % × 3 600 000 / 1,7200 = **27 209 €** ; valeur intrinsèque **0** (vendre au prix d'exercice donnerait 2 068 966 € contre 2 093 023 € au comptant) ; valeur temps **27 209 €** ; cours de 1,6500 : option abandonnée, **2 181 818 €**, net **2 154 609 €** ; cours de 1,8000 : option exercée à 1,7400, **2 068 966 €**, net **2 041 756 €** (sans couverture : 2 000 000 €) | 0,5 |
| 3.4-05 | Comparaison : le terme garantit 2 086 715 € ; l'option garantit au moins **2 041 756 €** et rapporte **67 894 €** de plus que le terme à 1,6500, **44 959 €** de moins à 1,8000 ; elle ne bat le terme que si le cours descend sous 1,7030 (non exigé) ; recommandation argumentée (par exemple le terme pour un flux intragroupe certain et sans appétence au risque, l'option si la direction anticipe une hausse du dollar australien), avec les techniques internes possibles (règlement anticipé par la filiale, qui dispose d'un excédent en AUD) | 0,5 |

**Position (item 3.4-01).** TALMIRANE Mobilité recevra 4 300 000 AUD et paiera 700 000 AUD le même jour : sa position nette est **longue de 3 600 000 AUD**, et **ouverte** puisqu'elle n'est pas couverte. Elle craint la baisse du dollar australien, c'est-à-dire, en cotation au certain, une hausse du cours EUR/AUD : chaque dollar australien rapporterait moins d'euros. Contre-valeur au comptant : 3 600 000 / 1,7200 = **2 093 023 €**. Les achats locaux de TALMIRANE Australia (2 500 000 AUD par trimestre) sont libellés dans sa propre monnaie et réglés avec ses recettes en AUD : ils ne créent pas de risque de transaction pour la filiale et n'apparaissent pas dans la position de la société mère, qui ne les paie pas. Ils n'exposent le groupe qu'à un risque de conversion, quand les comptes de la filiale sont convertis en euros. La facturation interne en AUD fait porter le risque par TALMIRANE Mobilité ; une facturation en euros le transférerait à la filiale, sans le faire disparaître du groupe.

**Marché à terme (items 3.4-02 et 3.4-03).** Cours à terme = 1,7200 × (1 + 0,038 × 91 / 360) / (1 + 0,026 × 91 / 360) = 1,7200 × 1,009606 / 1,006572 = **1,7252** ; points de swap : (1,7252 − 1,7200) × 10 000 = **+ 52**. Le cours à terme est supérieur au comptant : l'euro cote en **report**, le dollar australien en **déport**. La parité des taux l'explique : placer des dollars australiens rapporte 3,80 % contre 2,60 % pour l'euro ; pour qu'aucun arbitrage sans risque ne soit possible, le dollar australien doit valoir moins à terme qu'au comptant. La vente à terme procure **2 086 715 €** le 13 septembre, soit 6 308 € de moins que la contre-valeur au comptant du jour : c'est le prix du différentiel de taux, connu dès aujourd'hui.

**Option de vente (items 3.4-04 et 3.4-05).** Prime : 1,30 % × 3 600 000 = 46 800 AUD, soit 46 800 / 1,7200 = **27 209 €**. Au comptant du jour (1,7200), vendre au prix d'exercice de 1,7400 donnerait 2 068 966 €, moins que les 2 093 023 € du comptant : l'option est en dehors de la monnaie, sa valeur intrinsèque est **nulle** et la prime n'est que de la **valeur temps** (27 209 €).

| Euros, au 13 septembre 2027 | Cours de 1,6500 (hausse de l'AUD) | Cours de 1,8000 (baisse de l'AUD) |
|---|---:|---:|
| Sans couverture | 2 181 818 | 2 000 000 |
| Vente à terme (1,7252) | 2 086 715 | 2 086 715 |
| Option : exercice | non (le marché est plus favorable) | oui, à 1,7400 |
| Option : montant | 2 181 818 | 2 068 966 |
| **Option : montant net de la prime** | **2 154 609** | **2 041 756** |
| Écart option − terme | **+ 67 894** | **− 44 959** |

La vente à terme fixe le résultat, mais fait renoncer au gain si le dollar australien monte. L'option garantit un minimum de **2 041 756 €** et conserve le gain d'une hausse, pour une prime de 27 209 € payée d'avance : elle ne fait mieux que le terme que si le cours descend sous 3 600 000 / (2 086 715 + 27 209) = **1,7030**. Pour un flux certain entre deux sociétés du groupe, sans anticipation affirmée de la direction, la vente à terme est la solution la plus simple et la moins chère ; l'option se justifie si la direction anticipe une hausse du dollar australien et accepte de payer la prime. Une technique interne est aussi possible : TALMIRANE Australia, dont le compte est créditeur de 2 600 000 AUD au troisième trimestre, pourrait régler une partie de la facture par avance (termaillage), ce qui réduit la position de la société mère et son découvert, au prix des intérêts que la filiale perd sur son placement.

**Réponses tolérées** : cours à terme de 1,7252 calculé avec des arrondis intermédiaires (1,7251 ou 1,7253) et montants cohérents ; prime présentée en dollars australiens (46 800 AUD) puis convertie ; recommandation de l'option si l'anticipation et le coût sont discutés ; termaillage non mentionné.

**Erreurs fréquentes**
- Qualifier de courte la position d'une société qui reçoit des dollars australiens, ou confondre hausse du cours et hausse de la devise en cotation au certain.
- Intégrer les achats locaux de la filiale dans la position de la société mère (`JUR-T03`).
- Appeler « perte » l'écart entre le terme et le comptant du jour ; oublier la prime dans le montant net de l'option.

**Références** : F07 § 3.1 (cotation, position longue ou courte, sens du risque), § 3.2 (termaillage) et § 3.3 (parité des taux, report et déport, options de change, valeur intrinsèque et valeur temps) [S] ; programme 6.3.a, 6.3.b et 6.3.d, guide p. 78-79 [V].

---

### 3.5 Convention de trésorerie et besoin du printemps 2028 (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Sans la convention : TALMIRANE Mobilité **− 42 524 €** et **− 18 604 €** (− 61 129 €), TALMIRANE Services **+ 3 884 €** et **+ 4 702 €** (+ 8 587 €), total **− 52 542 €** ; avec la convention : soldes cumulés **− 1 300 000 €** et **+ 900 000 €**, intérêts **− 15 282 €** et **+ 3 220 €** (− 12 062 €), frais 5 000 €, total **− 17 062 €** ; **gain de 35 480 €** sur le semestre | 0,5 |
| 3.5-02 | Autres avantages (visibilité, compensation de l'excédent d'une société et du découvert de l'autre, pouvoir de négociation, moindre recours au découvert) et limites (autonomie de la filiale, rémunération des avances fixée par la convention, dépendance à une banque, outils de suivi) ; TALMIRANE Australia hors du dispositif : compte en AUD, banque australienne, fuseau horaire, conversion quotidienne qui créerait un risque de change et des frais ; son excédent (2 600 000 AUD) rapporte 2,50 % pendant que la société mère paie 5,20 % : remontées périodiques, prêt intragroupe ou règlement anticipé de la facture interne | 0,5 |
| 3.5-03 | Besoin de 4 000 000 € sur 92 jours : découvert intérêts **49 578 €** + commission **6 000 €** = **55 578 €** (**5,44 %**) ; mobilisation de créances **41 400 €** + frais **6 000 €** = **47 400 €** (**4,64 %**) ; affacturage **39 356 €** + commission **40 500 €** = **79 856 €** (**7,81 %**) | 0,5 |
| 3.5-04 | Choix argumenté : la mobilisation de créances est la moins chère (créances suffisantes : 5 000 000 € à céder pour une avance de 4 000 000 €), le découvert couvre la pointe d'avril avec souplesse mais coûte plus cher et reste révocable, l'affacturage coûte 32 456 € de plus que la mobilisation mais apporte relances, recouvrement et garantie contre l'insolvabilité, et informe les prestataires ; par exemple mobilisation pour le besoin de fond et découvert pour la pointe | 0,5 |

**Convention de trésorerie (items 3.5-01 et 3.5-02, euros, base Exact/360, 92 jours par trimestre).**

| Euros | Juillet à septembre | Octobre à décembre | Semestre |
|---|---:|---:|---:|
| TALMIRANE Mobilité | − 3 200 000 × 5,20 % × 92 / 360 = **− 42 524** | − 1 400 000 × 5,20 % × 92 / 360 = **− 18 604** | − 61 129 |
| TALMIRANE Services | 1 900 000 × 0,80 % × 92 / 360 = **+ 3 884** | 2 300 000 × 0,80 % × 92 / 360 = **+ 4 702** | + 8 587 |
| **Total sans la convention** | | | **− 52 542** |
| Solde cumulé du compte centralisateur | − 1 300 000 | + 900 000 | |
| Intérêts du compte centralisateur | − 1 300 000 × 4,60 % × 92 / 360 = **− 15 282** | 900 000 × 1,40 % × 92 / 360 = **+ 3 220** | − 12 062 |
| Frais | − 2 500 | − 2 500 | − 5 000 |
| **Total avec la convention** | | | **− 17 062** |
| **Gain** | | | **+ 35 480** |

Sans la convention, le groupe paie 5,20 % sur le découvert de TALMIRANE Mobilité pendant que l'excédent de TALMIRANE Services ne rapporte que 0,80 %. La remontée quotidienne des soldes compense l'un par l'autre : seul le solde cumulé porte intérêt, à de meilleures conditions. Le gain, de 35 480 € sur le semestre, dépasse largement les frais. La convention donne aussi une vue quotidienne de la trésorerie du groupe, réduit le recours au découvert et renforce la position de négociation avec la banque. Ses limites : TALMIRANE Services perd la libre disposition de son excédent (les avances sont rémunérées selon la convention, faits d'énoncé), le groupe dépend davantage de la Banque CORBELANNE, et le dispositif suppose un suivi des positions entre les sociétés.

TALMIRANE Australia reste hors du dispositif, et c'est sa principale limite : son compte est tenu en dollars australiens dans une banque australienne, sur un autre fuseau horaire. Une remontée quotidienne supposerait de convertir chaque jour les soldes en euros, avec des frais et un risque de change sur des sommes qui repartiraient ensuite en AUD pour payer les dépenses locales. Pourtant, son excédent (2 600 000 AUD, environ 1 500 000 €, au troisième trimestre) rapporte 2,50 % pendant que la société mère paie 5,20 % sur son découvert. Le groupe peut organiser des remontées périodiques par un prêt de la filiale à la société mère, demander le règlement anticipé de la facture interne de septembre (ce qui réduit aussi la position en AUD de la question 3.4) ou, plus tard, négocier un dispositif multidevise.

**Besoin du printemps 2028 (items 3.5-03 et 3.5-04, euros, 4 000 000 € sur 92 jours, Euribor 3 mois à 2,65 %).**

| Euros | Taux | Intérêts | Commissions et frais | **Coût** | **Taux effectif** |
|---|---:|---:|---:|---:|---:|
| Découvert | 4,85 % | 49 578 | 0,15 % × 4 000 000 = 6 000 | **55 578** | **5,44 %** |
| Mobilisation de créances | 4,05 % | 41 400 | 150 × 40 = 6 000 | **47 400** | **4,64 %** |
| Affacturage | 3,85 % | 39 356 | 0,45 % × 9 000 000 = 40 500 | **79 856** | **7,81 %** |

La **mobilisation de créances** est la moins chère : elle suppose de céder 5 000 000 € de créances pour obtenir une avance de 80 % égale au besoin, ce que permettent les 9 000 000 € de créances disponibles ; TALMIRANE garde le recouvrement et le risque d'impayé. Le **découvert** est le plus souple, il suit le besoin au jour le jour et couvre la pointe d'avril (5 200 000 € sous le plafond de 6 000 000 €), mais il coûte 8 178 € de plus et la banque peut le réduire. L'**affacturage** a le taux le plus bas sur le montant financé, mais sa commission, calculée sur toutes les créances remises, en fait la solution la plus chère (32 456 € de plus que la mobilisation) ; il apporte des services (relances, recouvrement, garantie contre l'insolvabilité des prestataires) et informe les clients de la cession, ce qui peut gêner une relation commerciale suivie. Recommandation possible : la mobilisation de créances pour le besoin moyen et le découvert pour la pointe.

**Réponses tolérées** : intérêts calculés en k€ (52,54 k€ et 17,06 k€) ; gain annualisé (environ 71 000 €) si l'hypothèse est écrite ; choix du découvert seul pour sa souplesse ou de l'affacturage pour ses services si le coût est discuté.

**Erreurs fréquentes**
- Calculer les intérêts avec la convention au taux de chaque société, ou oublier les frais.
- Intégrer le solde en AUD de TALMIRANE Australia dans le solde cumulé en euros (`JUR-T03`).
- Comparer les taux nominaux sans les commissions, ou calculer la commission d'affacturage sur le montant financé (`JUR-T04`).

**Références** : F07 § 4.1 (centralisation, remontée des soldes, avantages, prérequis et limites) et § 4.2 (financements à court terme : découvert, cession de créances, affacturage) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 3.6 Le contrat d'indemnités de fin de carrière : rentabilité, risque et diversification (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Répartition actuelle (30 % A, 70 % O) : rentabilité espérée **5,90 %**, variance **0,004897**, écart-type **7,00 %**, ratio de Sharpe **0,27** ; répartition du robot-conseiller (70 % A, 30 % O) : **7,90 %**, **0,016857**, **12,98 %**, ratio de Sharpe **0,30** | 0,5 |
| 3.6-02 | Fonds actions : variance 0,0324 ; risque systématique 1,08² × 0,15² = **0,026244** (**81,00 %**) ; risque spécifique **0,006156** (**19,00 %**) ; le risque spécifique est diversifiable, le risque systématique ne l'est pas et seul il est rémunéré (rentabilité espérée de 9,40 % = 4,00 % + 1,08 × 5,00 %) | 0,5 |
| 3.6-03 | Diversification au sens de Markowitz (1952) : avec une corrélation de 0,20, l'écart-type du contrat (7,00 % et 12,98 %) est inférieur à la moyenne pondérée des écarts-types (8,90 % et 14,10 %) ; la diversification réduit le risque spécifique mais pas le risque systématique, dominant dans le fonds actions ; la répartition du robot améliore un peu le ratio de Sharpe (0,30 contre 0,27) pour un risque presque double | 0,5 |

**Rentabilité et risque des deux répartitions (item 3.6-01).**

| | Actuelle : 30 % A / 70 % O | Robot-conseiller : 70 % A / 30 % O |
|---|---:|---:|
| Rentabilité espérée | 0,30 × 9,40 + 0,70 × 4,40 = **5,90 %** | 0,70 × 9,40 + 0,30 × 4,40 = **7,90 %** |
| Variance | 0,09 × 0,0324 + 0,49 × 0,0025 + 2 × 0,30 × 0,70 × 0,20 × 0,18 × 0,05 = **0,004897** | 0,49 × 0,0324 + 0,09 × 0,0025 + 2 × 0,70 × 0,30 × 0,20 × 0,18 × 0,05 = **0,016857** |
| **Écart-type** | **7,00 %** | **12,98 %** |
| **Ratio de Sharpe** | (5,90 − 4,00) / 7,00 = **0,27** | (7,90 − 4,00) / 12,98 = **0,30** |
| Moyenne pondérée des écarts-types (pour comparaison) | 8,90 % | 14,10 % |

**Risque systématique et risque spécifique (item 3.6-02).** Le risque total du fonds actions (variance 0,18² = 0,0324) se décompose en un risque **systématique**, lié aux variations du marché, égal à 1,08² × 0,15² = **0,026244** (81,00 % de la variance), et un risque **spécifique**, propre aux titres du fonds, de 0,0324 − 0,026244 = **0,006156** (19,00 %, soit un écart-type de 7,85 %). Le fonds, déjà diversifié, porte surtout du risque de marché. Seul le risque systématique est rémunéré : le MEDAF donne une rentabilité exigée de 4,00 % + 1,08 × 5,00 % = 9,40 %, égale à la rentabilité espérée du fonds ; le risque spécifique peut être éliminé par la diversification et n'est pas payé.

**Diversification (item 3.6-03).** Selon Markowitz (1952), le risque d'un portefeuille dépend des corrélations entre ses actifs, pas seulement de leur risque propre. Avec une corrélation de 0,20 entre les deux fonds, l'écart-type du contrat est inférieur à la moyenne pondérée des écarts-types (7,00 % contre 8,90 % ; 12,98 % contre 14,10 %) : les mouvements des actions et des obligations se compensent en partie. La diversification réduit le risque spécifique mais laisse le risque systématique, qui reste dominant dans le fonds actions.

La répartition du robot-conseiller offre une rentabilité espérée plus élevée et un ratio de Sharpe un peu meilleur (0,30 contre 0,27), pour un risque presque double : la diversification ne dit pas, à elle seule, quelle part d'actions convient au contrat ; c'est l'horizon des versements, discuté à la question 3.7, qui la limite.

**Réponses tolérées** : écarts-types de 7,0 % et 13,0 % ; décomposition présentée en écarts-types (16,20 % systématique) si la lecture sur la variance est aussi donnée ; ratio de Treynor du fonds actions en complément ; avis sur l'horizon des versements dès la question 3.6, noté alors en 3.7-01.

**Erreurs fréquentes**
- Calculer l'écart-type du contrat comme une moyenne pondérée des écarts-types, sans la corrélation (`JUR-T04`).
- Additionner les écarts-types systématique et spécifique au lieu des variances.
- Choisir la répartition au seul ratio de Sharpe sans l'horizon des versements (`JUR-T13`).

**Références** : F10, lignes « Markowitz (1952) » et « Sharpe (1964) » [V programme 5.3] ; programme 5.3.a à 5.3.c, guide p. 75-77 (corrélation fournie, deux titres, ratios de Sharpe et de Treynor) [V].

---

### 3.7 Le robot-conseiller de QUIRVANE (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.7-01 | Économie de frais (0,95 % − 0,55 %) × 4,00 M€ = **16 000 € par an** ; frais de transfert **40 000 €**, récupérés en **2,50 ans** ; apports de l'algorithme (coût, rapidité, rééquilibrage discipliné qui évite les décisions dictées par l'émotion, suivi en ligne) et limites (questionnaire conçu pour un épargnant individuel, horizon de « plus de dix ans » contraire aux versements prévus dès 2028 (1,80 M€ de 2028 à 2030, perte d'environ 0,20 M€ en une année défavorable d'un écart-type contre 0,04 M€ avec la répartition actuelle, contrat inférieur à l'engagement), absence d'entretien, règles d'allocation non communiquées, rééquilibrage mécanique) ; réponse au commentaire de M. BERTEVAL : le robot n'a pas d'émotions, mais il reproduit les erreurs de ses données d'entrée | 0,5 |
| 3.7-02 | Rôle de ce nouvel acteur : jeune entreprise d'assurance en ligne qui distribue le contrat d'un assureur partenaire, pression sur les frais des acteurs établis, distribution numérique et automatisation du conseil ; risques propres (solidité et pérennité d'une société créée en 2024 financée par le capital-risque, dépendance à l'assureur partenaire, cybersécurité et données, responsabilité du conseil) ; à retenir seulement avec une allocation fondée sur le calendrier des versements, après comparaison et vérification de son statut | 0,5 |

**Frais et algorithme (item 3.7-01).** L'offre réduit les frais de gestion de (0,95 % − 0,55 %) × 4,00 M€ = **16 000 € par an** ; les frais de transfert du contrat actuel (1 % × 4,00 M€ = **40 000 €**) sont récupérés en 40 000 / 16 000 = **2,50 ans**. Le robot-conseiller apporte aussi la rapidité (vingt minutes), un suivi en ligne et un rééquilibrage automatique qui ramène chaque trimestre l'allocation à sa cible : cette discipline évite les décisions dictées par l'émotion, comme vendre après une baisse ou garder trop longtemps des titres en perte, biais décrits par la finance comportementale (Kahneman et Tversky, 1973).

M. BERTEVAL n'a qu'en partie raison. Le robot n'a pas d'émotions, mais il ne vaut que par ses données d'entrée et ses règles : le questionnaire, conçu pour un épargnant individuel, a reçu un horizon de « plus de dix ans », alors que le contrat doit verser 1,80 M€ de 2028 à 2030. L'allocation de 70 % d'actions découle de cette réponse inexacte, et personne ne la discute puisque le conseil est donné sans entretien. Or ce contrat a un objet précis : payer 0,50 M€ en 2028, 0,70 M€ en 2029 et 0,60 M€ en 2030, soit 1,80 M€ (45 % de l'épargne) dans les trois prochaines années. Une année défavorable d'un écart-type ferait perdre environ 0,20 M€ avec 70 % d'actions (7,90 % − 12,98 % = − 5,08 % de 4,00 M€), contre 0,04 M€ avec la répartition actuelle, et obligerait peut-être à vendre des actions en baisse pour payer les indemnités. Le contrat ne couvre déjà que 4,00 M€ d'un engagement de 5,20 M€ : un écart supplémentaire devrait être financé par la trésorerie de TALMIRANE au moment où elle finance son programme. Une répartition prudente pour la part des versements proches, et plus exposée aux actions pour l'épargne destinée aux départs lointains, répond mieux à l'objectif. Les règles qui relient les réponses à l'allocation ne sont pas communiquées : TALMIRANE ne peut ni vérifier ni expliquer à ses salariés pourquoi l'épargne est placée ainsi. Le rééquilibrage mécanique peut aussi faire acheter des actions pendant une baisse prolongée, au moment où le contrat doit payer des indemnités. Enfin, les frais ne sont « presque deux fois plus faibles » que si l'on compare 0,55 % à 0,95 % (un rapport de 1,7) ; l'économie de 16 000 € par an reste faible au regard de l'écart de risque de la question 3.6.

**Rôle de ce nouvel acteur (item 3.7-02).** QUIRVANE est une jeune entreprise du numérique appliqué à l'assurance : elle distribue en ligne un contrat collectif porté par un assureur partenaire et automatise le conseil. Ces nouveaux acteurs abaissent les coûts de distribution, exercent une pression sur les frais des assureurs établis et rendent la gestion plus accessible et plus transparente sur les frais. Leurs risques propres doivent être pesés : une société créée en 2024, financée par le capital-risque, dont la pérennité n'est pas assurée (l'épargne reste chez l'assureur partenaire, mais le service et le conseil disparaîtraient avec elle) ; une dépendance à cet assureur ; la cybersécurité et la protection des données ; la question de la responsabilité en cas d'allocation inadaptée. TALMIRANE pourrait retenir l'offre pour ses frais, à condition de fixer elle-même une allocation fondée sur le calendrier des versements, de vérifier le statut de QUIRVANE et de l'assureur partenaire, et de comparer avec une renégociation des frais de l'assureur actuel.

**Réponses tolérées** : délai de récupération calculé en mois (30 mois) ; mention des risques de mimétisme des algorithmes ou d'opacité du modèle (« boîte noire ») ; mention de l'encadrement européen des systèmes d'intelligence artificielle sans développement.

**Erreurs fréquentes**
- Présenter le robot-conseiller comme neutre et infaillible, sans le relier aux données saisies et à l'horizon du contrat (`JUR-T13`).
- Rester sur une description générale des fintechs sans le cas de QUIRVANE (`JUR-M02`).
- Oublier les frais de transfert dans l'économie annoncée.

**Références** : F06 § 6 (fintechs, IA en finance, conseil automatisé, risques des algorithmes) [S] ; F10, ligne « Kahneman et Tversky (1973) » [V programme 5.1] ; programme 5.4.a et 5.4.b (l. 599-604), guide p. 51 [V].
