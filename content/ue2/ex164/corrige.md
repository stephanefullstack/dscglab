# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 164 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital, F06 marchés financiers, finance comportementale et innovations, F07 risques de taux et de change, trésorerie, climat et matières premières, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels avant et après impôt de l'emprunt, de la cession-bail, du prêt d'innovation seul et de sa combinaison avec l'emprunt ; coût des capitaux propres, CMPC et taux de l'atelier d'aluminium ; intérêts sans et avec centralisation, soldes nets et gain ; valeurs du prêt à taux fixe ; FRA et contrats à terme sur l'Euribor dans les deux scénarios ; position en dollars néo-zélandais, vente à terme, option de vente et assurance change ; swap sur l'aluminium dans les trois scénarios ; barème, liste noire, hors-programme ; interpolations, structure financière, paiement fractionné, placements de l'excédent, différentiel du FRA et comparaisons de change vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un décaissement annuel erroné de la cession-bail repris dans l'interpolation, un coût des capitaux propres erroné repris dans le CMPC, un solde net erroné repris dans le gain de la centralisation, ou un cours à terme erroné repris dans la comparaison avec l'option).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Emprunt, cession-bail ou prêt d'innovation, structure financière et engagement, financement public, théories du financement, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 2.2 Financement intermédié d'une valeur moyenne cotée ; émission obligataire | `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle | 0,5 |
| 2.3 Coût des capitaux propres, CMPC, risque et rentabilité exigée, taux de l'atelier d'aluminium, usage du CMPC et limites du MEDAF | `5.2.a` Identifier la relation entre incertitude et rentabilité exigée par le marché ; `5.2.c` Maîtriser les principaux modèles d'évaluation du risque financier utilisés en finance | 2,5 |
| 2.4 Paiement fractionné des acomptes ; outil de prévision par intelligence artificielle | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1,5 |
| 2.5 Centralisation des soldes ; placement de l'excédent saisonnier | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie ; `6.1.b` Discerner les différents types de financement et de placement | 2,5 |
| 2.6 Exposition et valeur du prêt à taux fixe ; FRA et contrats à terme sur l'Euribor 3 mois | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 2,5 |
| 2.7 Dollar néo-zélandais : position, cours à terme, techniques internes, assurance change, vente à terme et option | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| 2.8 Swap sur l'aluminium | `6.4.a` Sensibiliser aux instruments de couverture des risques physiques et financiers liés au changement climatique et à la raréfaction des ressources naturelles | 1 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 2.1-01 à 2.1-03 ; 7.2.b = 0,5 avec 2.1-04 ; 7.2.c = 1 avec 2.1-05 et 2.1-06 ; 7.2.d = 0,5 avec 2.1-07) ; 5.1 = 0,5 point (5.1.a avec 2.2-01) ; 5.2 = 2,5 points (5.2.c = 1,5 avec 2.3-01, 2.3-02 et 2.3-05 ; 5.2.a = 1 avec 2.3-03 et 2.3-04) ; 5.4 = 1,5 point (5.4.b = 1 avec 2.4-01 et 2.4-02 ; 5.4.a = 0,5 avec 2.4-03) ; 6.1 = 2,5 points (6.1.a = 1,5 avec 2.5-01 à 2.5-03 ; 6.1.b = 1 avec 2.5-04 et 2.5-05) ; 6.2 = 2,5 points (6.2.a = 0,5 avec 2.6-01 ; 6.2.b = 1 avec 2.6-02 et 2.6-03 ; 6.2.c = 1 avec 2.6-04 et 2.6-05) ; 6.3 = 3 points (6.3.a = 0,5 avec 2.7-01 ; 6.3.b = 0,5 avec 2.7-02 ; 6.3.c = 1 avec 2.7-03 et 2.7-04 ; 6.3.d = 1 avec 2.7-05 et 2.7-06) ; 6.4 = 1 point (6.4.a avec 2.8-01 et 2.8-02). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les huit questions se traitent indépendamment les unes des autres ; la question 2.8 arrive en fin de dossier et ne doit pas être sacrifiée faute de temps (`JUR-T15`).

Frontière du programme. Les conditions de l'emprunt, de la cession-bail, du prêt d'innovation, de l'émission obligataire, de l'offre d'ÉCHÉVO, de la convention de trésorerie, des placements, du FRA, des contrats à terme, de l'option, de l'assurance change et du swap sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendus (exclusions de 6.1 et 7.2) ; la présentation du prix de la cession-bail en dettes financières dans les comptes consolidés est donnée et n'a pas à être justifiée. Le bêta d'ALVÉSANE et celui des fabricants de pièces en aluminium sont fournis et déjà ajustés à la structure cible : aucun bêta n'est à désendetter ni à estimer (exclusion de 5.2.c). Les primes de l'option de change et de l'assurance change sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). Le dossier finance le programme de 24,00 M€ au niveau d'ALVÉSANE, périmètre et actionnariat inchangés : ni la valeur du groupe, ni la transmission de son capital, ni les décisions prises lors de l'arrêté des comptes de 2026 ne sont attendues.

---

### 2.1 Emprunt, cession-bail ou prêt d'innovation, structure financière, financement public, théories du financement (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | A : flux 0 = 18,00 − 0,18 = **17,82** avant impôt, 17,82 + 25 % × 0,18 = **17,865** après impôt ; décaissements après impôt (amortissement 3,00 + intérêts × 0,75) : **3,594 ; 3,495 ; 3,396 ; 3,297 ; 3,198 ; 3,099** ; VAN **− 0,0199** à 3,50 % et **+ 0,2629** à 4,00 % (valeurs actuelles fournies) ; coût après impôt **3,54 %** (4,72 % avant impôt, fourni ; 3,30 % sans les frais) | 0,5 |
| 2.1-02 | B : plus-value 6,00 − 3,60 = **2,40**, impôt **0,60**, flux 0 après impôt **5,40** ; décaissement annuel après impôt 0,74 × 0,75 + 0,26 × 25 % = 0,555 + 0,065 = **0,62**, l'année 10 : 0,62 + 0,60 = **1,22** ; valeurs actuelles fournies 5,4341 à 4,00 % et 5,2922 à 4,50 % ; VAN **− 0,0341** à 4,00 % et **+ 0,1078** à 4,50 % ; coût après impôt **4,12 %** (5,27 % avant impôt, fourni) | 0,5 |
| 2.1-03 | C : flux 0 après impôt 6,00 + 12,00 − 0,12 + 0,03 = **17,91** ; décaissements après impôt **2,522 ; 2,456 ; 3,590 ; 3,4988 ; 3,4076 ; 3,3164 ; 1,2252** ; VAN **− 0,2938** à 2,50 % et **+ 0,0394** à 3,00 % ; coût après impôt **2,94 %** (3,93 % avant impôt, fourni) ; commentaire : C est la moins chère (le prêt d'innovation seul coûte 2,80 % × 0,75 = 2,10 %), B la plus chère (plus-value imposée dès l'origine, économie d'impôt perdue sur le bâtiment, taux implicite élevé du bailleur), malgré la déduction des loyers | 0,5 |
| 2.1-04 | Avant le programme : DFN **12,00**, **0,71** fois l'EBITDA, **0,17** fois les capitaux propres ; solution 1 : DFN **36,18**, **2,13** et **0,50** ; solution 2 : trésorerie 15,28 (impôt sur la plus-value), DFN **36,72**, **2,16** et **0,51** ; solution 3 : DFN **36,12**, **2,12** et **0,50** ; engagement (≤ 2,50) **respecté** dans les trois cas, avec une marge voisine (l'EBITDA pourrait baisser de 13,6 à 15,0 %) ; service de la nouvelle dette la première année : **3,792**, **3,268** et **2,696** ; la cession-bail n'allège pas la dette en IFRS ; le différé de C allège les deux premières années puis alourdit la troisième (**3,72**) | 0,5 |
| 2.1-05 | Prêt d'innovation, financement public (programme 7.2.c) : taux fixe de 2,80 % (aucun risque de taux sur 6,00 M€), **différé** de deux ans qui laisse le temps à l'atelier et aux moules de produire leurs premiers flux, ni frais, ni sûreté, ni garantie personnelle (la caution de TALMADEC Participations et le nantissement restent limités à A) ; effet de levier sur le financement bancaire et signal de sélection d'un projet innovant ; cohérence avec les modèles hybrides | 0,5 |
| 2.1-06 | Conditions et limites : seuls l'atelier et l'outillage sont éligibles (10,00 M€), plafond de 6,00 M€ (60 %), cofinancement bancaire obligatoire, instruction de trois mois, réalisation en 24 mois, maintien de l'activité en France, rapport annuel, exigibilité en cas d'abandon ; ce reste une dette à rembourser, plus lourde la 3e année ; comparaison : la cession-bail mobilise un actif existant sans ratio ni caution, mais elle coûte plus cher, fait payer tout de suite l'impôt sur la plus-value, prive le groupe de la propriété d'un bâtiment clé pendant 10 ans (crainte de M. TALMADEC) et ne réduit pas la dette consolidée | 0,5 |
| 2.1-07 | Financement hiérarchique (Myers et Majluf, 1984) : trésorerie (6,00 M€), puis dette, aucune émission d'actions ; refus de M. TALMADEC : dilution de TALMADEC Participations avant la transmission, holding qui devrait s'endetter pour suivre, émission perçue comme le signe d'un cours surévalué alors que le fondateur juge le cours bas (asymétrie d'information) ; théorie du compromis (Myers, 1977) : économie d'impôt sur les intérêts contre coûts de difficultés financières ; la dette nette passe de 0,71 à environ 2,1 fois l'EBITDA, encore sous le seuil de 2,50, dans une activité cyclique ; signal par l'endettement (Ross, 1977) ; recommandation argumentée, par exemple la **solution 3** (déposer le dossier dès juin), avec la solution 1 en repli | 0,5 |

**Coût actuariel de l'emprunt (item 2.1-01, M€).** Le coût est le taux qui égalise le montant obtenu à la date 0 et la valeur actuelle des décaissements après impôt (annexe 2.9). Taux de 4,40 % (Euribor supposé constant à 2,60 % et marge de 1,80 point), amortissement constant de 18,00 / 6 = 3,00 par an. Flux 0 : 18,00 − 0,18 = 17,82 avant impôt ; les frais, déductibles à la date 0, rapportent 0,045 d'économie d'impôt : **17,865** après impôt.

| Année | Capital dû en début d'année | Intérêts (4,40 %) | Annuité avant impôt | Décaissement après impôt : 3,00 + intérêts × 0,75 |
|---|---:|---:|---:|---:|
| 1 | 18,00 | 0,792 | 3,792 | **3,594** |
| 2 | 15,00 | 0,660 | 3,660 | **3,495** |
| 3 | 12,00 | 0,528 | 3,528 | **3,396** |
| 4 | 9,00 | 0,396 | 3,396 | **3,297** |
| 5 | 6,00 | 0,264 | 3,264 | **3,198** |
| 6 | 3,00 | 0,132 | 3,132 | **3,099** |

À 3,50 % : valeur actuelle fournie 17,8849, VAN = 17,865 − 17,8849 = **− 0,0199** ; à 4,00 % : 17,6021, VAN = **+ 0,2629**. Coût après impôt = 3,50 % + 0,50 % × 0,0199 / (0,0199 + 0,2629) = **3,54 %**. Sans frais, le coût après impôt d'un emprunt dont les intérêts sont déductibles serait 4,40 % × 0,75 = 3,30 % ; les frais de 1 % ajoutent environ 0,24 point par an sur 6 ans. Le coût est le même pour 12,00 M€.

**Coût actuariel de la cession-bail (item 2.1-02, M€).** ALVÉSANE reçoit 6,00 pour un hall qui vaut 3,60 dans ses comptes : la plus-value de 2,40 est imposée à 25 %, soit 0,60 payé à la date 0 (convention) : flux 0 = **5,40**. Chaque année, elle paie un loyer de 0,74, déductible : 0,74 × 0,75 = 0,555 ; elle perd l'économie d'impôt sur l'amortissement du bâtiment qu'elle aurait pratiqué en le gardant : 2,60 / 10 × 25 % = 0,065. Décaissement annuel après impôt : **0,62**. L'année 10, elle rachète le hall 0,60 : **1,22**.

| Taux | Valeur actuelle des décaissements après impôt | VAN (5,40 − valeur actuelle) |
|---|---:|---:|
| 4,00 % | 5,4341 (fournie) | **− 0,0341** |
| 4,50 % | 5,2922 (fournie ; 0,62 × [1 − 1,045^−10] / 0,045 + 0,60 × 1,045^−10 = 0,62 × 7,9127 + 0,60 × 0,6439) | **+ 0,1078** |

Coût après impôt = 4,00 % + 0,50 % × 0,0341 / (0,0341 + 0,1078) = **4,12 %** (5,27 % avant impôt).

**Coût de la combinaison du prêt d'innovation et de l'emprunt (item 2.1-03, M€).** Flux 0 : 6,00 + 12,00 − 0,12 = 17,88 avant impôt ; l'économie d'impôt sur les frais (0,03) donne **17,91** après impôt. L'emprunt de 12,00 est amorti de 2,00 par an pendant 6 ans au taux de 4,40 % ; le prêt d'innovation ne porte que des intérêts (6,00 × 2,80 % = 0,168) les années 1 et 2, puis il est amorti de 1,20 par an de l'année 3 à l'année 7.

| Année | Emprunt : 2,00 + intérêts × 0,75 | Prêt d'innovation : amortissement | Prêt d'innovation : intérêts × 0,75 | Décaissement après impôt |
|---|---:|---:|---:|---:|
| 1 | 2,00 + 0,396 | — | 0,126 | **2,522** |
| 2 | 2,00 + 0,330 | — | 0,126 | **2,456** |
| 3 | 2,00 + 0,264 | 1,20 | 0,126 | **3,590** |
| 4 | 2,00 + 0,198 | 1,20 | 0,1008 | **3,4988** |
| 5 | 2,00 + 0,132 | 1,20 | 0,0756 | **3,4076** |
| 6 | 2,00 + 0,066 | 1,20 | 0,0504 | **3,3164** |
| 7 | — | 1,20 | 0,0252 | **1,2252** |

À 2,50 % : VAN = 17,91 − 18,2038 = **− 0,2938** ; à 3,00 % : VAN = 17,91 − 17,8706 = **+ 0,0394**. Coût après impôt = 2,50 % + 0,50 % × 0,2938 / (0,2938 + 0,0394) = **2,94 %** (3,93 % avant impôt).

| Coût | A – Emprunt | B – Cession-bail | C – Prêt d'innovation et emprunt |
|---|---:|---:|---:|
| Avant impôt (fourni) | 4,72 % | 5,27 % | 3,93 % |
| Après impôt | **3,54 %** | **4,12 %** | **2,94 %** |

**Commentaire des écarts.** La cession-bail est la plus chère, avant comme après impôt : le bailleur se rémunère à un taux implicite de 5,27 %, supérieur à celui de la banque ; après impôt, ALVÉSANE déduit tout le loyer, terrain compris, mais elle paie dès l'origine 0,60 d'impôt sur la plus-value et perd l'économie d'impôt sur l'amortissement du bâtiment. La combinaison C est la moins chère parce que la moitié des fonds vient d'un prêt public à 2,80 %, sans frais, dont le coût après impôt n'est que de 2,10 %, et dont le différé repousse les remboursements. Le coût de C dépend aussi de l'emprunt de 12,00, qui coûte 3,54 % : sur la même base de 12,00 d'emprunt, il faut comparer le prêt d'innovation (2,10 %) à la cession-bail (4,12 %) pour les 6,00 M€ restants. Le coût ne dit rien des contraintes de chaque solution (items 2.1-05 et 2.1-06).

**Structure financière (item 2.1-04, M€).** Pro forma au 31 décembre 2026, avec l'EBITDA de 2026 (17,00) et des capitaux propres de 72,00.

| Pro forma au 31/12/2026 | Avant | Solution 1 (A 18,00) | Solution 2 (B + A 12,00) | Solution 3 (C + A 12,00) |
|---|---:|---:|---:|---:|
| Dettes financières | 34,00 | 34,00 + 18,00 = **52,00** | 34,00 + 6,00 + 12,00 = **52,00** | 34,00 + 6,00 + 12,00 = **52,00** |
| Trésorerie | 22,00 | 22,00 − 6,00 − 0,18 = **15,82** | 22,00 − 6,00 − 0,12 − 0,60 = **15,28** | 22,00 − 6,00 − 0,12 = **15,88** |
| Dette financière nette | **12,00** | **36,18** | **36,72** | **36,12** |
| DFN / EBITDA (seuil 2,50) | **0,71** | **2,13** | **2,16** | **2,12** |
| DFN / capitaux propres | **0,17** | **0,50** | **0,51** | **0,50** |
| Service de la nouvelle dette en année 1 (capital + intérêts + loyer) | — | 3,00 + 0,792 = **3,792** | 2,00 + 0,528 + 0,74 = **3,268** | 2,00 + 0,528 + 0,168 = **2,696** |
| Pour le commentaire (non exigé) : service en année 3 | — | 3,528 | 3,092 | 3,72 |
| Pour le commentaire (non exigé) : EBITDA minimal pour respecter 2,50 | — | 14,47 (− 14,9 %) | 14,69 (− 13,6 %) | 14,45 (− 15,0 %) |

Les trois solutions font tripler la dette nette, qui passe de 0,71 à environ 2,1 fois l'EBITDA : l'engagement de la banque est respecté, mais la marge se réduit à une baisse de l'EBITDA de 13,6 à 15,0 %, ce qu'une mauvaise saison de salons peut provoquer dans une activité cyclique. Les solutions se distinguent peu par la dette : la cession-bail n'allège pas la dette consolidée, puisque son prix est présenté en dettes financières, et l'impôt sur la plus-value consomme 0,60 de trésorerie. Elles se distinguent davantage par le service de la dette : le différé du prêt d'innovation allège les deux premières années, pendant la montée en charge du hall et de l'atelier, puis la troisième année devient la plus lourde (3,72). Les déterminants de la structure sont ici le refus d'émettre des actions, la nature des actifs (hall nantissable, hall déjà payé qui peut être vendu), le caractère cyclique et saisonnier des recettes et les exigences des prêteurs.

**Le prêt d'innovation comme financement public (items 2.1-05 et 2.1-06).** Le programme range les financements publics (prêts en faveur des PME, financement de la recherche et de l'innovation) parmi les nouveaux outils de financement (programme 7.2.c).
- **Avantages** : taux fixe de 2,80 %, inférieur au taux bancaire, qui supprime le risque de taux sur 6,00 M€ ; différé de deux ans, adapté à un investissement qui ne produit ses flux qu'après la mise en service de l'atelier et la sortie des modèles hybrides ; ni frais, ni sûreté, ni garantie personnelle : la caution de TALMADEC Participations et le nantissement ne portent que sur l'emprunt A, ce qui ménage la holding avant la transmission ; la banque publique partage le risque d'un projet innovant et son accord est un signal favorable pour la Banque SALDÉRINE, qui prête à côté (effet d'entraînement).
- **Conditions et limites** : seuls l'atelier et l'outillage sont éligibles ; le prêt est plafonné à 60 % des dépenses éligibles et doit être accompagné d'un financement bancaire au moins égal ; le hall d'assemblage, plus de la moitié du programme, reste à financer par la banque (remarque de Mme QUÉVANNIER) ; l'instruction prend trois mois, ce qui impose de déposer le dossier immédiatement ; le programme doit être réalisé en 24 mois et l'activité maintenue en France pendant 7 ans ; un abandon rendrait le prêt immédiatement exigible. C'est une dette, pas une subvention : elle entre dans la dette nette et pèse sur la 3e année.
- **Comparaison avec la cession-bail** : la cession-bail transforme en trésorerie un actif déjà payé, sans ratio, sans caution et sans condition d'éligibilité (argument du bailleur) ; mais elle coûte plus cher (4,12 % contre 2,10 % après impôt pour les 6,00 M€), fait payer tout de suite l'impôt sur la plus-value, engage ALVÉSANE pendant 10 ans sur un bâtiment au cœur du chantier, dont elle perd la propriété jusqu'au rachat (crainte de M. TALMADEC), et ne réduit pas la dette consolidée.

**Théories du financement et recommandation (item 2.1-07).** Le **financement hiérarchique** de Myers et Majluf (1984) explique l'ordre retenu : la trésorerie (6,00 M€) d'abord, puis la dette, et aucune émission d'actions. Le refus de M. TALMADEC s'y rattache : le fondateur connaît mieux que le marché la valeur du groupe et juge le cours trop bas ; une émission d'actions serait lue par les investisseurs comme le signe que les dirigeants jugent le titre surévalué, et ferait baisser le cours (asymétrie d'information). Elle diluerait aussi TALMADEC Participations à 58 % au moment où se prépare la transmission, à moins que la holding ne s'endette pour suivre. La **théorie du compromis** (Myers, 1977) met en balance l'économie d'impôt sur les intérêts et les coûts de difficultés financières (exigibilité de l'emprunt, perte de confiance des concessionnaires et des clients qui versent des acomptes). Peu endettée avant le programme (0,71 fois l'EBITDA), ALVÉSANE peut s'endetter davantage ; mais à environ 2,1 fois l'EBITDA, sous le seuil de 2,50, une mauvaise saison suffirait à la rapprocher du niveau où ces coûts l'emportent, ce qui plaide pour une dette au remboursement souple, comme le prêt à différé, et pour ne pas aller au-delà. Selon la théorie du **signal** (Ross, 1977), s'endetter montre la confiance des dirigeants dans les flux futurs du programme.

Recommandation possible : **la solution 3**, prêt d'innovation et emprunt de 12,00 M€, à condition de déposer le dossier en juin : elle est la moins chère, ménage la caution de la holding et adapte le remboursement au calendrier du programme ; il faut prévoir la 3e année, la plus lourde. **La solution 1** reste le repli si le prêt est refusé ou retardé ; la cession-bail ne se justifie que si ALVÉSANE veut conserver ses lignes bancaires pour les crédits de campagne.

**Réponses tolérées** : coûts de 3,5 %, 4,1 % et 2,9 % ; coûts obtenus à la calculatrice financière sans interpolation (3,53 %, 4,12 %, 2,94 %) ; frais non déduits fiscalement, s'il le signale ; comparaison des coûts limitée aux 6,00 M€ de B et de C, si elle est justifiée ; DFN / capitaux propres présentée en pourcentage ; recommandation de la solution 1 si le calendrier et les engagements du prêt sont jugés incompatibles avec le programme.

**Erreurs fréquentes**
- Oublier l'impôt sur la plus-value de cession ou l'économie d'impôt perdue sur l'amortissement du bâtiment ; compter le terrain dans l'amortissement perdu (`JUR-T04`).
- Oublier le différé dans le tableau du prêt d'innovation, ou amortir le prêt sur 7 ans.
- Croire que la cession-bail allège la dette au regard de la banque : son prix est une dette financière.
- Citer les théories sans les appliquer au refus de M. TALMADEC et à la transmission à venir (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel, tableau d'emprunt à amortissement constant) [S] ; F07 § 4.2 (financements à moyen et long terme : emprunt bancaire, crédit-bail, coût, garanties, engagements) [S] ; F10, lignes « Myers et Majluf (1984) », « Myers (1977) » et « Ross (1977) » [V programme] ; programme 7.2.a à 7.2.d, dont les financements publics (prêts en faveur des PME, financement de l'innovation) en 7.2.c, guide p. 81-82 [V].

---

### 2.2 Financement intermédié d'une valeur moyenne cotée ; émission obligataire (0,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | ALVÉSANE est cotée mais se finance auprès des banques : flottant étroit et peu liquide, aucun suivi par les analystes, taille modeste, refus d'émettre des actions ; la banque produit une information privée, prend des garanties et des engagements, et s'adapte à la saisonnalité (crédits de campagne) : **financement intermédié** adapté à une ETI non notée ; l'émission obligataire serait un **financement direct** : diversification des prêteurs, montant in fine sans caution ni sûreté, mais coût plus élevé (5,25 % plus 2 % de frais, contre 4,40 % pour A ; une partie de l'écart rémunère le taux fixe sur 6 ans), taille minimale, information régulière des porteurs, engagement de ratio maintenu et remboursement en une fois à préparer | 0,5 |

**Pourquoi les banques ? (item 2.2-01).** La cotation sur Euronext Growth n'a pas servi à lever des fonds depuis 2011 : le flottant de 38 % est détenu par des particuliers et quelques fonds, l'action est peu échangée et aucun analyste ne la suit. Une émission d'actions ou d'obligations destinée au public serait difficile à placer et coûteuse. La banque, au contraire, connaît le groupe dans la durée, produit sur lui une information privée, supporte le risque de crédit et le maîtrise par des garanties (nantissement, caution) et des engagements (ratio) ; elle accompagne aussi la saisonnalité par des crédits de campagne. C'est le **financement intermédié**, adapté aux PME et ETI non notées (F06 § 1).

**L'émission obligataire proposée.** Placée auprès d'une vingtaine d'investisseurs professionnels, elle ferait d'ALVÉSANE un émetteur sur le marché, sans passer par le bilan de la banque : c'est un **financement direct**. Elle diversifierait les prêteurs, fournirait 15 M€ remboursables en une fois au bout de 6 ans, sans caution de la holding ni sûreté. En contrepartie, elle coûterait plus cher que l'emprunt bancaire (coupon de 5,25 % et 2 % de frais, contre 4,40 % et 1 % ; une partie de l'écart rémunère toutefois le taux fixe sur 6 ans, alors que le taux de A est variable et calculé au niveau actuel de l'Euribor), demanderait une information semestrielle des porteurs et un engagement de ratio comparable, et imposerait de préparer le remboursement in fine. Sans notation et pour un montant modeste, elle reste un placement auprès d'un petit nombre d'investisseurs : la Banque SALDÉRINE y gagne des commissions sans porter le risque. Elle prépare ALVÉSANE à un accès plus régulier au marché, mais ne s'impose pas pour un besoin de 18,00 M€.

**Réponses tolérées** : mention de l'asymétrie d'information (Akerlof, 1970) pour expliquer le recours aux banques ; mention du coût de la transparence d'une société cotée.

**Erreurs fréquentes**
- Confondre la cotation des actions et l'accès au marché obligataire ; présenter l'émission comme une augmentation de capital.
- Répondre en termes généraux sans utiliser le flottant, la liquidité et la taille d'ALVÉSANE (`JUR-T13`).

**Références** : F06 § 1 (financement direct et indirect, choix selon la taille et la notation, Euronext Growth) [S, V guide p. 72] ; F10, ligne « Akerlof (1970) » [V programme] ; programme 5.1.a [V].

---

### 2.3 Coût des capitaux propres, CMPC, risque et rentabilité exigée, taux de l'atelier d'aluminium (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Coût des capitaux propres par le MEDAF : 4,0 % + 1,30 × 5,0 % = **10,50 %** ; le bêta fourni est celui des capitaux propres d'ALVÉSANE à sa structure cible : il s'utilise tel quel | 0,5 |
| 2.3-02 | CMPC = 75 % × 10,50 % + 25 % × 4,40 % × (1 − 25 %) = 7,875 % + 0,825 % = **8,70 %** (coût de la dette après impôt **3,30 %**), avec les pondérations de la structure cible en valeurs de marché | 0,5 |
| 2.3-03 | L'actionnaire exige plus que le prêteur (10,50 % contre 4,40 %) : créancier résiduel, rémunération ni fixée ni garantie, aucune garantie ni engagement, risque d'une activité cyclique et saisonnière amplifié par la dette ; seul le **risque systématique** (bêta de 1,30, supérieur à celui du marché) est rémunéré, par une prime de 6,50 points, le risque spécifique pouvant être éliminé par la diversification | 0,5 |
| 2.3-04 | Atelier d'aluminium : coût des capitaux propres 4,0 % + 1,50 × 5,0 % = **11,50 %**, taux d'actualisation 75 % × 11,50 % + 25 % × 3,30 % = **9,45 %** ; la proposition de Mme Maëlle TALMADEC est à rejeter : le taux dépend du risque du projet, pas de son financement ; le prêt à 2,80 % est un avantage de financement, qui ne rend pas le projet moins risqué ; actualiser à 2,80 % ferait accepter des projets qui détruisent de la valeur | 0,5 |
| 2.3-05 | Usage du CMPC : taux d'actualisation des projets de même risque que l'activité (nouveau hall d'assemblage), seuil de création de valeur, séparation des décisions d'investissement et de financement ; limites du MEDAF : bêta de comparables cotés et ajusté à une structure cible, un seul facteur (taille et faible liquidité de l'action non rémunérées ; modèle de Fama et French), taux sans risque et prime estimés, structure cible et non réelle | 0,5 |

**Coût des capitaux propres et CMPC (items 2.3-01 et 2.3-02).** Le bêta de 1,30 est celui des capitaux propres d'ALVÉSANE, déjà ajusté à sa structure cible par le cabinet d'évaluation : il n'est ni à désendetter ni à réendetter. Par le MEDAF (Sharpe, 1964) : k_e = 4,0 % + 1,30 × 5,0 % = **10,50 %**. Le coût de la dette avant impôt est le taux auquel ALVÉSANE peut emprunter aujourd'hui, 4,40 %, soit **3,30 %** après impôt. Avec la structure cible en valeurs de marché (75 % de capitaux propres, 25 % de dettes) :

CMPC = 0,75 × 10,50 % + 0,25 × 3,30 % = 7,875 % + 0,825 % = **8,70 %**.

Les pondérations sont celles de la structure cible en valeurs de marché, et non les montants du bilan (72,00 M€ de capitaux propres et 34,00 M€ de dettes) ni le rapport des dettes aux capitaux propres (25 / 75) (F02 § 5).

**Risque et rentabilité exigée (item 2.3-03).** Le prêteur reçoit des intérêts fixés par contrat, il est remboursé avant l'actionnaire et se protège par des garanties et un engagement de ratio (annexe 2.2). L'actionnaire reçoit ce qui reste après les prêteurs, sans montant garanti, et supporte la variabilité du résultat d'une activité cyclique (la plaisance dépend du revenu et de la confiance des ménages aisés) et saisonnière, accrue par l'endettement. Plus l'incertitude est grande, plus la rentabilité exigée est élevée (programme 5.2.a). Mais le marché ne rémunère que le risque **systématique**, lié à la conjoncture, que mesure le bêta : avec 1,30, la rentabilité de l'action ALVÉSANE varierait 1,3 fois plus que celle du marché, d'où une prime de 1,30 × 5,0 = 6,50 points. Le risque **spécifique** (perte d'un concessionnaire, défaut d'un moule) peut être éliminé par la diversification du portefeuille de l'investisseur : il n'est pas rémunéré. L'économie d'impôt sur les intérêts creuse encore l'écart (3,30 % après impôt).

**Le taux de l'atelier d'aluminium (item 2.3-04).** Selon le cabinet d'évaluation (annexe 2.1), le risque de l'atelier est celui des fabricants cotés de pièces en aluminium (bêta de 1,50) : ses coûts dépendent des prix de l'aluminium et de l'énergie, et sa production devra être rentabilisée même si les commandes de catamarans baissent, ce qui accroît son levier opérationnel. Coût des capitaux propres : 4,0 % + 1,50 × 5,0 % = **11,50 %** ; taux d'actualisation, avec la même structure cible : 0,75 × 11,50 % + 0,25 × 3,30 % = 8,625 % + 0,825 % = **9,45 %**. La proposition de Mme Maëlle TALMADEC confond la décision d'investir et celle de financer. Le prêt d'innovation à 2,80 % est une ressource avantageuse, mais il ne change pas le risque des flux de l'atelier ; il consomme la capacité d'endettement du groupe et doit être remboursé même si l'atelier échoue. Un atelier dont la rentabilité se situerait entre 2,80 % et 9,45 % serait accepté à tort. L'avantage du prêt peut être chiffré à part (valeur actuelle de l'économie d'intérêts), mais il ne se mêle pas au taux du projet.

**À quoi sert le CMPC ? (item 2.3-05).** Le CMPC de 8,70 % est la rentabilité minimale que doivent dégager les investissements d'ALVÉSANE pour satisfaire à la fois les prêteurs et les actionnaires : c'est le taux d'actualisation des projets dont le risque est celui de l'activité habituelle du groupe, comme le nouveau hall d'assemblage ; un projet dont la VAN au CMPC est positive crée de la valeur. Il ne convient pas aux projets d'un autre risque, comme l'atelier d'aluminium. Les limites du MEDAF tiennent à l'estimation : bêta tiré de constructeurs cotés et ajusté à une structure cible, modèle à un seul facteur qui ne rémunère ni la taille ni la faible liquidité de l'action ALVÉSANE (le modèle à trois facteurs de Fama et French ajoute la taille et la valeur), prime de risque et taux sans risque estimés, structure cible qui diffère de la structure réelle (dette nette de 12,00 M€ au 31 décembre 2026).

**Réponses tolérées** : coût des capitaux propres de 10,5 % ; CMPC de 8,7 % ; taux de l'atelier de 9,5 % ; taux de l'atelier limité au coût des capitaux propres (11,50 %), s'il est justifié par un financement sans dette du projet ; taux de l'atelier égal au CMPC du groupe (8,70 %), s'il est justifié par le caractère intégré de l'atelier, avec le même rejet du taux de 2,80 % : 0,25 sur le calcul, 0,25 sur la réponse à Mme Maëlle TALMADEC ; mention d'une prime d'illiquidité, sans calcul ; référence à la proposition de Modigliani et Miller sur l'indépendance de la valeur et du financement, si elle est reliée à la séparation des décisions.

**Erreurs fréquentes**
- Désendetter puis réendetter le bêta alors qu'il est fourni à la structure cible ; utiliser le coût de la dette avant impôt dans le CMPC.
- Pondérer par les montants du bilan ou par le rapport 25 / 75 (`JUR-T12`).
- Accepter d'actualiser au taux du prêt d'innovation « parce que l'atelier est financé par ce prêt » (`JUR-T14`).

**Références** : F02 § 2 (MEDAF, risque systématique, limites), § 4 (coût de la dette), § 5 (CMPC, valeurs de marché, usage) et § 7 (Fama et French, principe) [S, V programme] ; F10, ligne « Sharpe (1964) » [V programme] ; programme 5.2.a et 5.2.c, guide p. 74-75 [V].

---

### 2.4 Paiement fractionné des acomptes ; outil de prévision par intelligence artificielle (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Acomptes financés : 120 × 120 000 = **14 400 000 €** ; commission 2,0 % = **288 000 €** par an ; marge des commandes supplémentaires 5 × 100 000 = **500 000 €** ; gain net **212 000 €** ; la commission est couverte dès **2,88** commandes supplémentaires, soit 3 bateaux ; ALVÉSANE encaisse l'acompte en deux jours, sans risque d'impayé | 0,5 |
| 2.4-02 | Risques : estimation des commandes supplémentaires fournie par ÉCHÉVO elle-même ; exclusivité de trois ans et dépendance à une société créée en 2022 ; ÉCHÉVO choisit seule les clients par son score (clients refusés au salon, relation avec les concessionnaires) et détient leurs données de paiement ; réputation si les clients ont du mal à payer ; continuité en cas de défaillance ; nouvel acteur agréé qui finance le client sans risque pour le vendeur, en concurrence avec le crédit bancaire aux particuliers (son adossement aux banques pour son propre financement est un élément possible, non attendu) ; recommandation argumentée (essai d'un an, sans exclusivité ou avec clause de sortie) | 0,5 |
| 2.4-03 | Outil d'IA : apports (prévisions hebdomadaires, saisonnalité des salons, détection précoce d'un retournement, meilleur dimensionnement des crédits de campagne et des placements) ; limites : données passées d'une activité cyclique, ruptures (crise sanitaire, cygne noir), variables explicatives fragiles (cours de bourse), erreur moyenne de 5 % qui masque des erreurs fortes en pointe, opacité (« boîte noire »), hébergement externe et confidentialité, cybersécurité ; réponse à M. LAVÉZIC : ne pas réduire les lignes de crédit sur la foi de l'outil, garder un contrôle humain et une marge de sécurité | 0,5 |

**Gain de l'offre d'ÉCHÉVO (item 2.4-01, euros par an).**

| Élément | Montant |
|---|---:|
| Acomptes des particuliers financés : 120 × 120 000 | 14 400 000 |
| Commission payée par ALVÉSANE SA : 2,0 % × 14 400 000 | − 288 000 |
| Marge sur coûts variables des 5 commandes supplémentaires : 5 × 100 000 | + 500 000 |
| **Gain net** | **212 000** |
| Commandes supplémentaires qui couvrent la commission : 288 000 / 100 000 | **2,88** |

Pour le client, l'acompte de 120 000 € devient quatre mensualités de 30 000 € ; pour ALVÉSANE, l'acompte arrive en deux jours et le risque d'impayé reste chez ÉCHÉVO. La commission est un coût certain, la marge supplémentaire une estimation : l'offre est rentable dès trois commandes supplémentaires par an : le gain dépend presque entièrement de l'estimation d'ÉCHÉVO (avec trois commandes au lieu de cinq, il tombe à 12 000 €).

**Intérêt, risques et place du nouvel acteur (item 2.4-02).** ÉCHÉVO est une fintech agréée qui accorde un crédit court au client et paie le vendeur tout de suite : elle se place entre le client, le concessionnaire et le constructeur, sur un terrain occupé jusque-là par le crédit bancaire aux particuliers (F06 § 6). L'intérêt pour ALVÉSANE est commercial (lever un frein à la commande pendant le salon) et financier (acompte encaissé vite, sans risque). Les risques sont de plusieurs ordres : l'estimation de cinq commandes supplémentaires vient d'ÉCHÉVO, qui a intérêt à la gonfler ; l'exclusivité de trois ans et la détention des données de paiement créent une dépendance envers une société jeune, dont la défaillance couperait un canal d'encaissement ; le score algorithmique peut refuser des clients que le concessionnaire jugeait solides et dégrader la relation au salon ; un client en difficulté avec ses mensualités nuit à l'image de la marque. Les banques réagissent à ces acteurs par des offres concurrentes ou des partenariats, et les financent souvent. Une réponse possible : accepter l'offre pour la saison des salons d'automne, sans exclusivité ou avec une clause de sortie, en mesurant le nombre réel de commandes supplémentaires.

**L'outil de prévision par IA (item 2.4-03).** L'algorithme apprend sur les données passées : il peut repérer plus tôt qu'un tableur l'effet d'un salon faible ou d'une hausse des prix du gazole sur les commandes, et mettre à jour chaque semaine la prévision de trésorerie, utile pour dimensionner les crédits de campagne et les placements de l'excédent. Ses limites tiennent à l'activité : un marché cyclique, des ruptures que les données passées ne contiennent pas (un cygne noir au sens de Taleb, 2007), des variables explicatives fragiles (les cours de bourse), une erreur moyenne de 5 % qui peut cacher des écarts bien plus forts au moment de la pointe de besoin. L'outil ne justifie pas ses prévisions (« boîte noire ») : la direction financière reste responsable de ses décisions et doit pouvoir les expliquer à la banque. L'hébergement par l'éditeur pose des questions de confidentialité des données des clients et de cybersécurité. La réponse à M. LAVÉZIC est donc prudente : les lignes de crédit de campagne ne se réduisent pas sur la foi d'un outil non éprouvé ; il faut le tester en parallèle des prévisions actuelles et garder une marge de sécurité.

**Réponses tolérées** : seuil exprimé en commandes entières (3) ; commission calculée aussi sur les 5 commandes supplémentaires (300 000 €, gain 200 000 €) ou seuil calculé sur la marge nette de la commission d'une commande (2,95), s'ils sont justifiés ; gain présenté en tenant compte d'un éventuel gain de trésorerie sur le délai d'encaissement, s'il est justifié ; mention de la vigilance contre le blanchiment à laquelle ÉCHÉVO est soumise, sans développement juridique.

**Erreurs fréquentes**
- Croire qu'ALVÉSANE supporte le risque d'impayé, ou que le client paie la commission.
- Décrire l'intelligence artificielle sans dire ce qu'elle change pour la trésorerie d'ALVÉSANE (`JUR-T13`, `JUR-M02`).

**Références** : F06 § 6 (fintechs, intelligence artificielle en finance, risques) [S] ; F06 § 4.3 (cygnes noirs, Taleb 2007) [S] ; F10, ligne « Taleb (2007) » [V programme] ; programme 5.4.a et 5.4.b [V] ; guide p. 51 [V].

---

### 2.5 Centralisation des soldes ; placement de l'excédent saisonnier (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Sans centralisation : ALVÉSANE Services **+ 2 556 − 13 289 − 19 717 + 1 011 = − 29 439 €** ; groupe avec ALVÉSANE SA (− 37 889 €, fourni) : **− 67 328 €** | 0,5 |
| 2.5-02 | Soldes nets : **− 1 500 000 ; + 2 000 000 ; + 3 500 000 ; + 2 000 000** ; intérêts **− 15 333 + 9 200 + 15 925 + 9 100 = + 18 892 €** ; frais 4 800 € ; total **+ 14 092 €** ; gain **81 419 €** par an | 0,5 |
| 2.5-03 | Gain dû à la compensation des saisons opposées (excédents d'été de Services contre découvert du chantier, acomptes des salons contre entretien hivernal de la flotte) et à la meilleure rémunération des excédents (1,80 % contre 0,40 %) ; conditions : convention de trésorerie, rémunération des avances internes à des conditions de marché, outil de suivi, accord et information de la direction de Services ; limites : perte d'autonomie de Services (crainte de son directeur), filiale néo-zélandaise exclue, une seule banque, gain fondé sur des soldes prévus | 0,5 |
| 2.5-04 | Sur 8 000 000 € et 91 jours : compte à terme **46 511 €**, fonds monétaire **44 489 €**, titres de DORSÉLAN **52 578 €** mais limités à 2 000 000 € (**13 144 €**), fonds obligataire **60 667 €** mais exclu (capital exposé à une baisse) ; 2 000 000 € peuvent devoir être payés le 1er avril : un compte à terme rompu au bout de 31 jours ne rapporterait que **689 €** sur 2 000 000 € | 0,5 |
| 2.5-05 | Proposition cohérente, par exemple 2 000 000 € en titres de DORSÉLAN (**13 144 €**), 4 000 000 € en compte à terme de 3 mois (**23 256 €**), 2 000 000 € en fonds monétaire (**3 789 €** jusqu'au 1er avril, puis **7 333 €** s'ils ne sont pas payés), soit **47 522 €**, ou **40 189 €** si le motoriste exige le paiement d'avance ; la part exigible doit rester disponible ; l'excédent est fait d'acomptes de clients, à placer prudemment | 0,5 |

**Intérêts sans centralisation (item 2.5-01, euros).** Intérêts = solde × taux × jours / 360 (taux du découvert pour un solde débiteur, 0,40 % pour un solde créditeur).

| Société | 3e trim. 2027 | 4e trim. 2027 | 1er trim. 2028 | 2e trim. 2028 | Total |
|---|---:|---:|---:|---:|---:|
| ALVÉSANE SA (fourni) | | | | | − 37 889 |
| ALVÉSANE Services | + 2 556 | − 13 289 | − 19 717 | + 1 011 | **− 29 439** |
| **Groupe** | | | | | **− 67 328** |

**Avec la centralisation (item 2.5-02, euros).**

| | 3e trim. 2027 | 4e trim. 2027 | 1er trim. 2028 | 2e trim. 2028 | Total |
|---|---:|---:|---:|---:|---:|
| Solde net des deux sociétés | − 1 500 000 | + 2 000 000 | + 3 500 000 | + 2 000 000 | |
| Intérêts (4,00 % ou 1,80 %) | − 15 333 | + 9 200 | + 15 925 | + 9 100 | **+ 18 892** |
| Frais | − 1 200 | − 1 200 | − 1 200 | − 1 200 | − 4 800 |
| **Total avec centralisation** | | | | | **+ 14 092** |

Gain = + 14 092 − (− 67 328) = **81 419 €** par an : le groupe passe d'une charge nette à un produit net.

**Conditions et limites (item 2.5-03).** Le gain vient d'abord de la compensation : au 3e trimestre 2027, les locations d'été de Services (+ 2 500 000 €) réduisent le découvert du chantier, qui finance alors la production des coques ; aux 4e trimestre 2027 et 1er trimestre 2028, les acomptes des salons encaissés par ALVÉSANE SA couvrent l'entretien hivernal de la flotte, que Services finançait à 5,20 %. Il vient ensuite des conditions du compte centralisateur : 4,00 % au lieu de 4,60 % sur le découvert net, et surtout 1,80 % au lieu de 0,40 % sur les excédents, nombreux après les salons ; au 2e trimestre 2028, les deux sociétés sont créditrices et seule cette meilleure rémunération joue. La centralisation physique suppose une convention de trésorerie entre les deux sociétés, qui fixe la rémunération des avances internes à des conditions de marché, un outil de suivi de la position de chaque société et l'accord de la direction de Services, qui craint de « perdre la main » : elle garde la gestion de son activité, mais sa trésorerie est remontée chaque soir et ses besoins d'hiver sont couverts par le compte centralisateur. Limites : la filiale néo-zélandaise reste hors du dispositif ; la centralisation repose sur une seule banque ; le gain repose sur des soldes prévus. Les aspects juridiques et fiscaux ne sont pas attendus.

**Placement de l'excédent saisonnier (items 2.5-04 et 2.5-05, euros).** Intérêts = montant × taux × jours / 360.

| Support, 8 000 000 € pendant 91 jours | Intérêts | Observation |
|---|---:|---|
| Compte à terme de 3 mois (2,30 %) | **46 511** | capital garanti ; si 2 000 000 € doivent être retirés le 1er avril, ils ne rapportent que 689 € (0,40 % sur 31 jours) |
| Fonds monétaire (2,20 %) | **44 489** | liquide chaque jour, faibles variations, non garanti |
| Titres de DORSÉLAN (2,60 %) | **52 578** | limités à 2 000 000 € par la politique (**13 144**) ; risque de l'émetteur ; revente avant l'échéance au prix du marché |
| Fonds obligataire à court terme (3,00 %) | **60 667** | exclu : la valeur liquidative peut baisser (hausse des taux, défauts), rachat en trois jours |

L'excédent provient des acomptes des clients et servira à payer les moteurs et les équipements des bateaux livrés en juin : le capital doit être préservé, et 2 000 000 € doivent rester disponibles au 1er avril.

| Proposition | Montant | Durée | Intérêts |
|---|---:|---:|---:|
| Titres de DORSÉLAN, conservés jusqu'au 31 mai | 2 000 000 | 91 jours | 13 144 |
| Compte à terme de 3 mois | 4 000 000 | 91 jours | 23 256 |
| Fonds monétaire (part exigible) jusqu'au 1er avril | 2 000 000 | 31 jours | 3 789 |
| Fonds monétaire du 1er avril au 31 mai, si le motoriste n'exige pas le paiement d'avance | 2 000 000 | 60 jours | 7 333 |
| **Total** (si le paiement d'avance est exigé : **40 189**) | | | **47 522** |

La proposition rapporte plus que le compte à terme sur la totalité (46 511 €), sans risque de rupture, et respecte la limite par émetteur non bancaire. Le rendement supérieur du fonds obligataire rémunère un risque que la politique du conseil exclut.

**Réponses tolérées** : total sans centralisation de − 67 328 € (somme des arrondis : − 29 439 € pour Services) ; autre répartition respectant la limite de 2 000 000 € par émetteur non bancaire et la disponibilité de la part exigible ; fonds monétaire placé 91 jours (11 122 €) au lieu de deux périodes ; mention que le compte à terme de la banque est aussi un risque de contrepartie, faible.

**Erreurs fréquentes**
- Appliquer le taux du compte centralisateur au solde de chaque société au lieu du solde net ; oublier les frais.
- Placer les 8 000 000 € dans le fonds obligataire ou en titres de DORSÉLAN au mépris de la politique, ou bloquer la part exigible trois mois (`JUR-T03`).

**Références** : F07 § 4.1 (centralisation physique, avantages, prérequis, limites) et § 4.2 (supports de placement à court terme) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.1.a et 6.1.b, guide p. 77 [V].

---

### 2.6 Exposition et valeur du prêt à taux fixe ; FRA et contrats à terme sur l'Euribor 3 mois (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Prêt in fine à taux fixe : intérêts certains, mais risque d'opportunité en cas de **baisse** des taux ; crédit de campagne et emprunt A à taux variable : ALVÉSANE craint la **hausse** ; valeur du prêt pour 100 € : **93,42** à 4,50 % et **104,71** à 2,00 % ; pour 10,00 M€ : **9,34 M€** et **10,47 M€** ; relation inverse entre la valeur et le taux : la hausse des taux allège la valeur de la dette (− 0,66 M€), la baisse l'alourdit (+ 0,47 M€) | 0,5 |
| 2.6-02 | FRA acheté : différentiel réglé le 1er septembre = 10 000 000 × (Euribor − 2,90 %) × 90 / 360 / (1 + Euribor × 90 / 360) : **− 17 404 €** (versé) à 2,20 % et **+ 17 344 €** (reçu) à 3,60 %, soit ∓ 17 500 € au 30 novembre ; intérêts **85 000 €** et **120 000 €** ; coût net **102 500 €** dans les deux scénarios, taux effectif **4,10 %** (2,90 % + 1,20 point) | 0,5 |
| 2.6-03 | Principe du FRA : instrument ferme de gré à gré qui garantit le taux d'une période future sans prêter le capital ; ALVÉSANE, emprunteur futur, **achète** le FRA ; seul le différentiel est réglé ; elle renonce au bénéfice d'une baisse (coût d'opportunité de 17 500 € à 2,20 %) ; sur mesure (montant, dates), sans dépôt, mais risque de contrepartie sur la banque et dénouement anticipé coûteux | 0,5 |
| 2.6-04 | Contrats à terme : **vente** de 10 000 000 / 1 000 000 × 3 / 3 = **10 contrats** à 97,05 (taux implicite **2,95 %**) ; à 2,20 % (cours 97,80) : perte **− 18 750 €**, coût **103 750 €** ; à 3,60 % (cours 96,40) : gain **+ 16 250 €**, coût **103 750 €** ; taux effectif **4,15 %** dans les deux scénarios ; dépôt de garantie **6 000 €** | 0,5 |
| 2.6-05 | Comparaison : FRA moins cher de 1 250 € (0,05 point, écart entre 2,90 % et 2,95 %) ; marché organisé : contrats standardisés (1 000 000 €, échéances fixes), chambre de compensation sans risque de contrepartie, liquidité, mais dépôt de garantie et **appels de marge quotidiens** (trésorerie à mobiliser si l'Euribor baisse), **risque de base** (échéance du contrat et taux du crédit qui ne coïncident pas), montant arrondi au contrat ; recommandation : le **FRA** (moins cher, sur mesure, sans appel de marge), ou les contrats si la direction veut éviter le risque de contrepartie | 0,5 |

**Exposition (item 2.6-01).** La dette à taux fixe (prêt in fine de 10,00 M€ à 3,00 %) protège ALVÉSANE contre une hausse, mais lui fait perdre le bénéfice d'une baisse (risque d'opportunité). L'emprunt A du programme et le crédit de campagne de l'automne, à taux variable, l'exposent au contraire à la **hausse** : un point de hausse coûterait 25 000 € sur le crédit de campagne de 90 jours et 180 000 € par an sur 18,00 M€ d'emprunt. Les placements de l'excédent saisonnier exposent à la baisse, pour quelques mois seulement.

**Valeur du prêt à taux fixe (item 2.6-01).** Valeur pour 100 € = 3,00 × [1 − (1 + r)^−5] / r + 100 × (1 + r)^−5.

| Taux de marché | Valeur pour 100 € | Valeur des 10,00 M€ |
|---|---:|---:|
| 3,00 % (taux du prêt) | 100,00 | 10,00 |
| 4,50 % | 3,00 × 4,3900 + 80,2451 = **93,42** | **9,34** |
| 2,00 % | 3,00 × 4,7135 + 90,5731 = **104,71** | **10,47** |

La valeur d'une dette à taux fixe varie en sens inverse des taux : à 4,50 %, la dette d'ALVÉSANE vaut 0,66 M€ de moins que son nominal, ce qui lui est favorable (elle paie 3,00 % quand le marché exige 4,50 %) ; à 2,00 %, elle vaut 0,47 M€ de plus, ce qui mesure le coût d'opportunité du taux fixe.

**Le FRA (items 2.6-02 et 2.6-03, euros).** Intérêts du crédit = 10 000 000 × (Euribor + 1,20 %) × 90 / 360.

| Euribor 3 mois le 1er septembre 2027 | 2,20 % | 3,60 % |
|---|---:|---:|
| Intérêts du crédit de campagne (Euribor + 1,20 point) | 85 000 | 120 000 |
| Différentiel du FRA réglé le 1er septembre (actualisé) | **− 17 404** (versé) | **+ 17 344** (reçu) |
| Même différentiel capitalisé au 30 novembre | − 17 500 | + 17 500 |
| **Coût net** | **102 500** | **102 500** |
| **Taux effectif** | **4,10 %** | **4,10 %** |

Le FRA garantit pour la période un taux de référence de 2,90 % : avec la marge de 1,20 point, le coût effectif est de 4,10 % quel que soit le scénario. Il ne prête rien : le crédit de campagne reste tiré auprès de la banque au taux du marché, et seul le différentiel est réglé, au début de la période, d'où son actualisation à l'Euribor constaté. Instrument ferme, il fait renoncer à la baisse : à 2,20 %, sans couverture, le crédit n'aurait coûté que 85 000 €.

**Les contrats à terme (item 2.6-04, euros).** ALVÉSANE craint la hausse des taux, donc la baisse du cours des contrats (100 − taux) : elle **vend** des contrats. Nombre : 10 000 000 / 1 000 000 × 3 mois / 3 mois = **10** contrats à 97,05, taux implicite 2,95 %.

| Euribor 3 mois le 1er septembre 2027 | 2,20 % | 3,60 % |
|---|---:|---:|
| Cours du contrat (100 − Euribor) | 97,80 | 96,40 |
| Résultat sur les contrats : 10 × (97,05 − cours) × 100 × 25 | **− 18 750** | **+ 16 250** |
| Intérêts du crédit de campagne | 85 000 | 120 000 |
| **Coût net** | **103 750** | **103 750** |
| **Taux effectif** | **4,15 %** | **4,15 %** |

**Comparaison et recommandation (item 2.6-05).** Les deux couvertures figent le coût, mais le FRA coûte 1 250 € de moins (taux garanti de 2,90 % contre 2,95 % implicite dans le cours de vente). Les contrats sont standardisés (nominal de 1 000 000 €, échéances fixes), compensés par une chambre de compensation qui supprime le risque de contrepartie, et faciles à racheter avant l'échéance. En contrepartie, ALVÉSANE verse un dépôt de garantie de 6 000 € et doit régler chaque jour les appels de marge : si l'Euribor baisse vers 2,20 %, elle décaisse progressivement 18 750 € avant même d'avoir tiré le crédit, pendant l'été, au moment où sa trésorerie descend vers son point bas. La couverture est aussi imparfaite : l'échéance réelle du contrat ne coïncide pas exactement avec le 1er septembre, et le cours peut s'écarter du taux du marché (risque de base), que l'énoncé a supposé nul. Le FRA, sur mesure et sans appel de marge, expose au risque de contrepartie de la Banque SALDÉRINE, faible pour une banque de cette taille. Recommandation possible : **acheter le FRA** ; les contrats à terme se justifieraient si ALVÉSANE voulait pouvoir sortir facilement de sa couverture, par exemple si le montant du crédit de campagne restait incertain.

**Réponses tolérées** : valeur du prêt de 93,41 pour 100 € à 4,50 % (valeur exacte 93,415, intermédiaires arrondis) ; différentiel du FRA présenté sans actualisation (∓ 17 500 €), si le candidat le signale ; coût présenté en points de taux seulement, si le calcul est juste ; mention d'une option (cap ou option sur contrat) comme alternative qui conserve le bénéfice d'une baisse, sans calcul.

**Erreurs fréquentes**
- Acheter les contrats au lieu de les vendre, ou vendre le FRA.
- Présenter la dette à taux fixe comme exposée à la hausse des taux pour l'emprunteur : c'est la baisse qui lui fait perdre une opportunité (`JUR-T02`).
- Oublier les appels de marge et le risque de base dans la comparaison, ou croire que le FRA prête le capital.

**Références** : F07 § 2.1 (exposition, relation valeur-taux), § 2.2 (FRA, contrats à terme sur l'Euribor 3 mois, dépôt et appels de marge, risque de base) et § 2.4 (choix d'une couverture, gré à gré ou marché organisé) [S] ; F01 § 2 (actualisation) et § 7 (base Exact/360) [S] ; programme 6.2.a à 6.2.c, guide p. 77-78 [V].

---

### 2.7 Dollar néo-zélandais : position, cours à terme, techniques internes, assurance change, vente à terme et option (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.7-01 | Encaissement 7 200 000 NZD, décaissement 1 800 000 NZD : position **longue** de **5 400 000 NZD**, **ouverte** ; ALVÉSANE SA craint la dépréciation du dollar néo-zélandais (hausse du cours EUR/NZD) ; contre-valeur au comptant **3 000 000 €** ; dépréciation de 5 % : cours **1,8947**, contre-valeur 2 850 000 €, perte **− 150 000 €** | 0,5 |
| 2.7-02 | Cours à terme = 1,8000 × (1 + 3,80 % × 122 / 360) / (1 + 2,60 % × 122 / 360) = **1,8073** NZD pour 1 EUR ; supérieur au comptant (+ 73 points) : le dollar néo-zélandais cote en **déport** (l'euro en report), car son taux d'intérêt est plus élevé ; vente à terme : 5 400 000 / 1,8073 = **2 987 882 €**, soit 12 118 € de moins qu'au comptant du jour | 0,5 |
| 2.7-03 | Techniques internes : facturer la filiale en euros déplace le risque dans la filiale sans le supprimer au niveau du groupe (ses clients paient en dollars néo-zélandais) ; payer la voilerie avec les dollars encaissés évite deux conversions, la position nette restant de 5 400 000 NZD ; avancer le paiement de la filiale (termaillage) réduit l'exposition d'ALVÉSANE SA, mais pèse sur la trésorerie d'une filiale payée à la livraison ; acheter plus en dollars néo-zélandais crée une couverture naturelle durable, à arbitrer avec le prix et la qualité des voiles | 0,5 |
| 2.7-04 | Assurance change : contre-valeur garantie 5 400 000 / 1,8100 = **2 983 425 €** ; à 1,7400 : 3 103 448 − 50 % × (3 103 448 − 2 983 425) = 3 103 448 − **60 011** − 15 000 = **3 028 437 €** ; à 1,9000 : indemnité **141 320 €**, montant net 2 983 425 − 15 000 = **2 968 425 €** ; garantie externe : plancher garanti, moitié du gain conservée, prime certaine et risque sur l'assureur ; elle garantit 19 457 € de moins que le terme | 0,5 |
| 2.7-05 | Option de vente : à 1,7400, non exercée, 3 103 448 − 30 000 = **3 073 448 €** ; à 1,9000, exercée, 5 400 000 / 1,82 = 2 967 033 − 30 000 = **2 937 033 €** ; sans couverture **3 103 448 €** et **2 842 105 €** ; terme **2 987 882 €** dans les deux cas ; prime : valeur intrinsèque **0** (option hors de la monnaie au comptant du jour : 1,8200 > 1,8000), valeur temps **30 000 €** | 0,5 |
| 2.7-06 | Cours d'indifférence 5 400 000 / (2 987 882 + 30 000) = **1,7893** : l'option ne l'emporte que si le dollar néo-zélandais s'apprécie au-delà ; minimum garanti : terme 2 987 882 €, assurance 2 968 425 €, option 2 937 033 € ; recommandation argumentée : flux certains (contrat et facture) : **vente à terme** du montant net, sans prime ; assurance change si la direction veut garder une partie du gain à un coût plus faible que l'option | 0,5 |

**Position (item 2.7-01).** Au 1er octobre 2027, ALVÉSANE SA encaissera 7 200 000 NZD et paiera 1 800 000 NZD : sa position est **longue de 5 400 000 NZD** et **ouverte**, puisqu'aucune couverture n'est en place. Elle perd si le dollar néo-zélandais se déprécie, c'est-à-dire si le cours EUR/NZD monte. Contre-valeur au comptant : 5 400 000 / 1,8000 = **3 000 000 €**. Une dépréciation de 5 % porte le cours à 1,8000 / 0,95 = 1,8947 : contre-valeur 2 850 000 €, perte de **150 000 €**.

**Cours à terme (item 2.7-02).** Cours à terme = 1,8000 × 1,012878 / 1,008811 = **1,8073** NZD pour 1 EUR, soit 73 points de plus que le comptant. Un euro vaut plus de dollars néo-zélandais à terme qu'au comptant : le dollar néo-zélandais cote en **déport** et l'euro en **report**, parce que le taux d'intérêt du dollar néo-zélandais (3,80 %) est supérieur à celui de l'euro (2,60 %). Vente à terme : 5 400 000 / 1,8073 = **2 987 882 €**, soit 12 118 € de moins que la contre-valeur au comptant du jour ; cet écart traduit le différentiel de taux, ce n'est pas une prévision du cours.

**Techniques internes (item 2.7-03).**
- **Facturer en euros** la filiale néo-zélandaise : ALVÉSANE SA n'a plus de risque, mais la filiale, qui vend en dollars néo-zélandais à ses clients d'Océanie, le supporte ; le groupe reste exposé et la marge de la filiale devient instable.
- **Payer la voilerie** avec les dollars néo-zélandais encaissés : ALVÉSANE évite de vendre 7 200 000 NZD puis d'en racheter 1 800 000 ; elle économise les marges de change ; la position nette de 5 400 000 NZD ne change pas, c'est déjà elle qui est mesurée.
- **Avancer le paiement de la filiale** de deux mois (termaillage) : pour une position longue, encaisser plus tôt réduit la durée d'exposition ; mais la filiale n'est payée par ses clients qu'à la livraison : elle devrait s'endetter localement, ce qui déplace le problème.
- **Acheter davantage en dollars néo-zélandais** : les dettes en dollars néo-zélandais compensent les créances, une couverture naturelle durable, à condition que le prix et la qualité des voiles et des gréements restent compétitifs.

**Assurance change de KESTRÉLIA (item 2.7-04, euros).** Contre-valeur garantie : 5 400 000 / 1,8100 = **2 983 425 €**.

| Cours au 1er octobre 2027 | Sans couverture | Indemnité reçue | Reversement de 50 % du gain | Prime | **Montant net** |
|---|---:|---:|---:|---:|---:|
| 1,7400 (appréciation) | 3 103 448 | — | − 60 011 | − 15 000 | **3 028 437** |
| 1,9000 (dépréciation) | 2 842 105 | + 141 320 | — | − 15 000 | **2 968 425** |

L'assurance change est une **garantie externe** : elle assure un plancher (2 968 425 € net de prime) et laisse à ALVÉSANE la moitié du gain si le dollar néo-zélandais s'apprécie. Son coût est une prime certaine, payée même si l'opération est annulée, et un risque de contrepartie sur un assureur privé ; le cours garanti (1,8100) est moins favorable que le cours à terme (1,8073).

**Vente à terme et option (item 2.7-05, euros).** Prime de l'option : 30 000 €, payée aujourd'hui.

| Cours au 1er octobre 2027 | Sans couverture | Vente à terme (1,8073) | Option (prix d'exercice 1,8200) | Assurance change |
|---|---:|---:|---:|---:|
| 1,7400 (appréciation du dollar néo-zélandais) | **3 103 448** | **2 987 882** | non exercée : 3 103 448 − 30 000 = **3 073 448** | 3 028 437 |
| 1,9000 (dépréciation du dollar néo-zélandais) | **2 842 105** | **2 987 882** | exercée : 2 967 033 − 30 000 = **2 937 033** | 2 968 425 |

Valeur intrinsèque de l'option au comptant du jour : 5 400 000 / 1,8200 = 2 967 033 €, moins que 5 400 000 / 1,8000 = 3 000 000 € : l'exercice immédiat ne rapporterait rien, l'option est **hors de la monnaie**, valeur intrinsèque **nulle** ; la prime n'est que de la **valeur temps** (**30 000 €**), qui rémunère la possibilité d'un exercice d'ici le 1er octobre.

**Seuil et recommandation (item 2.7-06).** L'option et le terme rapportent autant si l'option n'est pas exercée et que 5 400 000 / cours − 30 000 = 2 987 882, soit un cours de **1,7893** : l'option ne l'emporte que si le dollar néo-zélandais s'apprécie de plus de 0,6 % par rapport au comptant du jour. Elle garantit au minimum 2 937 033 €, soit 50 849 € de moins que le terme, et rapporterait 85 566 € de plus que le terme au cours de 1,7400 ; l'assurance change se place entre les deux (minimum de 2 968 425 €, 40 555 € de plus que le terme à 1,7400). Les flux sont certains (facture à la filiale, achat à la voilerie) : la **vente à terme** du montant net, après le paiement de la voilerie en dollars néo-zélandais, est la couverture la plus adaptée ; elle fixe le montant sans prime. L'assurance change convient si la direction anticipe une appréciation du dollar néo-zélandais et veut en garder une partie pour un coût moindre que l'option ; l'option, la plus chère, convient à un flux incertain.

**Réponses tolérées** : cours à terme non arrondi (1,807256 ; 2 987 955 €) ; position présentée en contre-valeur seulement, si le sens est juste ; mention que retarder un encaissement serait la technique d'une position courte ; recommandation de l'assurance change ou de l'option si elle est reliée aux anticipations.

**Erreurs fréquentes**
- Inverser le sens de la cotation : au certain, une hausse du cours EUR/NZD est une dépréciation du dollar néo-zélandais.
- Appeler « report » du dollar néo-zélandais un cours à terme supérieur au comptant.
- Exercer l'option au cours de 1,7400, oublier la prime, ou reverser à l'assureur la moitié de la perte au lieu de la moitié du gain.
- Croire que facturer la filiale en euros supprime le risque du groupe.

**Références** : F07 § 3.1 (cotation, position), § 3.2 (termaillage, compensation, choix de la monnaie de facturation, garanties externes et assurance change avec intéressement) et § 3.3 (parité des taux, vente à terme, option de change, valeur intrinsèque et valeur temps, grille de choix) [S] ; programme 6.3.a à 6.3.d, guide p. 78-79 [V].

---

### 2.8 Swap sur l'aluminium (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.8-01 | Sans le swap : **2 640 000 €**, **3 240 000 €** et **3 960 000 €** ; règlement du swap : **− 480 000** (versé), **+ 120 000** et **+ 840 000 €** (reçus) ; rémunération 12 000 € ; coût avec le swap **3 132 000 €** dans les trois cas, prix effectif **2 610 €/t** ; coût d'opportunité **492 000 €** à 2 200 €/t, gain **108 000 €** à 2 700 €/t et **828 000 €** à 3 300 €/t | 0,5 |
| 2.8-02 | Dérivé sur matière première de gré à gré (prix fixe contre prix moyen), sans livraison ni appel de marge : il couvre le **risque de prix**, notamment la hausse liée à la raréfaction et à la transition (électricité, prix du carbone) ; il ne couvre ni le **volume** (besoin variable selon les commandes : sur-couverture spéculative si la production baisse), ni la disponibilité physique (sécheresse et fonderies hydroélectriques, concentration de la bauxite), ni l'empreinte carbone, ni le risque de contrepartie ; réponses complémentaires : aluminium recyclé, diversification des fournisseurs, stocks, conception plus sobre, articulation avec la performance durable | 0,5 |

**Coût de l'aluminium de 2028 (item 2.8-01, euros, 1 200 t).**

| Prix moyen de marché en 2028 | 2 200 €/t | 2 700 €/t | 3 300 €/t |
|---|---:|---:|---:|
| Sans le swap : 1 200 × prix | **2 640 000** | **3 240 000** | **3 960 000** |
| Règlement du swap : 1 200 × (prix − 2 600), reçu (+) ou versé (−) | **− 480 000** | **+ 120 000** | **+ 840 000** |
| Rémunération de la banque : 1 200 × 10 | 12 000 | 12 000 | 12 000 |
| **Coût avec le swap** | **3 132 000** | **3 132 000** | **3 132 000** |
| Prix effectif | 2 610 €/t | 2 610 €/t | 2 610 €/t |
| Écart (sans − avec) | **− 492 000** (coût d'opportunité) | **+ 108 000** | **+ 828 000** |

Le swap fixe le prix de l'aluminium à 2 610 €/t, rémunération comprise, quel que soit le marché : il protège contre une hausse (828 000 € d'économie à 3 300 €/t), mais fait perdre le bénéfice d'une baisse (492 000 € de surcoût à 2 200 €/t).

**Place parmi les couvertures des risques liés au climat et aux ressources (item 2.8-02).** Le swap sur l'aluminium est un dérivé sur matière première de gré à gré : il échange un prix fixe contre le prix moyen du marché, sans livraison (ALVÉSANE continue d'acheter à ses fournisseurs) et sans appel de marge (F07 § 5). Il couvre le **risque de prix**, que la raréfaction des ressources et la transition énergétique rendent plus fort : l'aluminium primaire consomme beaucoup d'électricité et émet beaucoup de gaz à effet de serre, et son prix intègre de plus en plus celui de l'énergie et du carbone ; la bauxite est concentrée dans un petit nombre de pays. Il ne couvre pas le **volume** : si les commandes baissent, ALVÉSANE reste engagée sur 1 200 t et la part non consommée devient une position spéculative ; si elles augmentent, le supplément est acheté au marché. Il ne couvre pas la **disponibilité physique** (une sécheresse qui réduit la production des fonderies hydroélectriques peut provoquer une pénurie, pas seulement une hausse de prix), ni l'empreinte carbone des bateaux demandée par les clients, ni le risque de défaillance de la banque. Il s'articule avec d'autres réponses : part d'aluminium recyclé, diversification des fournisseurs, stock de sécurité, conception plus sobre des pièces, et avec les objectifs de performance durable du groupe (guide p. 80).

**Réponses tolérées** : montants exprimés en M€ (2,64, 3,24, 3,96 et 3,13 M€) ; coût avec le swap présenté sans la rémunération (3 120 000 €), s'il la mentionne ; mention des contrats à terme sur l'aluminium d'un marché organisé ou d'un achat à terme ferme auprès d'un fournisseur comme alternatives.

**Erreurs fréquentes**
- Inverser le sens du règlement : quand le prix du marché dépasse le prix fixe, la banque verse la différence à ALVÉSANE.
- Présenter le swap comme une couverture de la pénurie ou de l'empreinte carbone : il fixe un prix, pas un volume ni une origine (`JUR-T05`).

**Références** : F07 § 5 (risques physiques et de transition, dérivés sur matières premières, swap prix fixe contre prix moyen, articulation avec la performance durable) [S, V guide p. 80] ; programme 6.4.a, guide p. 79-80 [V].
