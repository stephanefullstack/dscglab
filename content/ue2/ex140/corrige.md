# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 140 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F06 marchés financiers, finance comportementale et innovations, F07 risques de taux et de change et trésorerie, F09 éthique, conformité et cybersécurité, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026) ; fiche commune Sapin II, LCB-FT et MiCA, § 3.5 sur le financement participatif (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coûts actuariels avant et après impôt du crédit bancaire et du financement participatif ; prix, duration et sensibilité de l'obligation détenue dans les deux scénarios ; budget de trésorerie trimestriel, coûts du crédit de trésorerie confirmé et du découvert ; tunnel de taux et swap dans les trois scénarios ; position en livres, cours à terme, achat à terme et option d'achat de livres ; pertes de l'incident avec et sans récupération et assurance ; barème, liste noire, hors-programme ; interpolations, structure financière, rentabilité espérée du prêteur, rentabilité de l'obligation sur la période, valeur de la ligne, tranches de l'excédent, écarts entre tunnel et swap, possibilités internes, cours d'indifférence et parts de l'EBITDA vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un solde de trésorerie erroné repris dans le coût du découvert, une valeur de l'obligation erronée reprise dans les variations de la question 2.5, ou un cours à terme erroné repris dans la comparaison avec l'option).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Crédit bancaire ou financement participatif en prêt : coûts, structure financière, intérêt et limites, théories du financement, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement ; `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 3,5 |
| 2.2 Asymétrie d'information, plateforme LIANTERRE et notation algorithmique | `5.1.b` Maîtriser les enseignements des asymétries d'information (Akerlof, 1970) ; `5.4.b` Comprendre le rôle des nouveaux acteurs ; `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance | 2,5 |
| 2.3 Rentabilité espérée d'un prêteur particulier ; valeur théorique et rentabilité sur une période de l'obligation détenue | `5.2.b` Calculer la rentabilité espérée ou la valeur théorique sur une période d'un titre financier | 2,5 |
| 2.4 Trésorerie de l'été 2027 à la fin de 2028 : besoin, excédent, supports de financement et de placement | `6.1.b` Discerner les différents types de financement et de placement | 1,5 |
| 2.5 Obligation détenue face aux taux ; couverture du crédit A par un tunnel ou un swap | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3 |
| 2.6 Fours payés en livres sterling : position, cours à terme, possibilités internes, achat à terme et option d'achat | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| 2.7 Messagerie compromise et virement détourné : mécanisme, perte, rappel des fonds, prévention | `2.2.e` Sensibiliser au risque d'attaque cyber et de récupération des flux financiers internationaux | 1 |
| **Total** | | **17** |

Répartition par sous-partie du programme : 7.2 = 3,5 points (7.2.a = 1,5 avec 2.1-01 à 2.1-03 ; 7.2.b = 0,5 avec 2.1-04 ; 7.2.c = 1 avec 2.1-05 et 2.1-06 ; 7.2.d = 0,5 avec 2.1-07) ; 5.1 = 1 point (5.1.b avec 2.2-01 et 2.2-02) ; 5.4 = 1,5 point (5.4.b = 1 avec 2.2-03 et 2.2-04 ; 5.4.a = 0,5 avec 2.2-05) ; 5.2 = 2,5 points (5.2.b avec 2.3-01 à 2.3-05) ; 6.1 = 1,5 point (6.1.b avec 2.4-01 à 2.4-03) ; 6.2 = 3 points (6.2.a = 1 avec 2.5-01 et 2.5-02 ; 6.2.b = 1 avec 2.5-03 et 2.5-04 ; 6.2.c = 1 avec 2.5-05 et 2.5-06) ; 6.3 = 3 points (6.3.a = 0,5 avec 2.6-01 ; 6.3.b = 0,5 avec 2.6-02 ; 6.3.c = 1 avec 2.6-03 et 2.6-04 ; 6.3.d = 1 avec 2.6-05 et 2.6-06) ; 2.2 = 1 point (2.2.e avec 2.7-01 et 2.7-02). Part du calcul : environ 10 points. Part de l'analyse : environ 7 points. Les sept questions se traitent indépendamment les unes des autres ; les questions 2.2 et 2.7, surtout rédigées, ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

Frontière du programme. Les conditions des financements, l'agrément de la plateforme, le plafond de collecte, les démarches de rappel des fonds, le dépôt de plainte et les conditions du contrat d'assurance sont des faits d'énoncé : ni analyse de droit, ni autre impôt que l'impôt sur les sociétés de 25 %, ni traduction comptable ne sont attendus (exclusions de 2.2, 6.1 et 7.2). Les primes du tunnel et de l'option de change sont fournies : aucun modèle d'évaluation d'option n'est demandé (exclusions de 6.2 et 6.3). L'asymétrie d'information est analysée qualitativement (5.1.b). Le dossier finance le programme de 48,00 M€ au niveau d'ALBÉRIANE, actionnariat inchangé : ni la valeur du groupe ni une cession des actions de TRÉVALON ne sont attendues.

---

### 2.1 Crédit bancaire ou financement participatif en prêt (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | A : frais 0,14 ; flux 0 après impôt 28,00 − 0,14 + 0,035 = **27,895** ; intérêts 1,12 ; 0,96 ; … ; 0,16 ; décaissements après impôt **4,84 ; 4,72 ; 4,60 ; 4,48 ; 4,36 ; 4,24 ; 4,12** ; VAN **− 0,105** à 3,00 % (valeur actuelle fournie) et **+ 0,401** à 3,50 % (valeur actuelle 27,494) : coût après impôt **3,10 %** (pour information : 4,14 % avant impôt) | 0,5 |
| 2.1-02 | B : flux 0 après impôt 4,00 − 0,12 + 0,03 = **3,91** ; décaissement annuel après impôt (0,20 + 0,02) × 0,75 = **0,165**, **4,165** l'année 5 ; VAN **− 0,024** à 4,50 % (valeur actuelle fournie) et **+ 0,062** à 5,00 % (valeur actuelle 3,848) : coût après impôt **4,64 %** (pour information : 6,22 % avant impôt) ; écart **1,54 point**, soit environ **0,062 M€** par an sur 4,00 M€ | 0,5 |
| 2.1-03 | Ce que la comparaison ne mesure pas : coût de A fondé sur un taux variable supposé constant (risque de taux, couverture de la question 2.5), coût de B fixe ; durées et profils différents (7 ans amorti, durée de vie moyenne de 4 ans, contre 5 ans in fine : remboursement de 4,00 M€ en 2032) ; garanties et engagement de A, aucune sûreté pour B ; avantages et contraintes non chiffrés de B (relation avec les habitants et les communes, information de milliers de prêteurs, risque d'échec de la collecte) | 0,5 |
| 2.1-04 | DFN **90,00 → 122,00 M€** dans les deux solutions ; DFN / capitaux propres **0,60 → 0,81** ; DFN / EBITDA **2,05 → 2,77** ; engagement de A (DFN hors dettes locatives / EBITDA) **1,36 → 2,09** pour 2,50 (marge **18,00 M€**) ; part des banques **100 %**, puis **100 %** (solution 1) ou **96,43 %** (solution 2) ; commentaire : endettement plus élevé mais soutenable, marge réduite sous l'engagement, B ne change ni la dette ni le ratio mais diversifie un peu les prêteurs | 0,5 |
| 2.1-05 | Intérêt du financement participatif en prêt pour ALBÉRIANE : relation avec les habitants des territoires et les communes concédantes avant la remise en concurrence des concessions, visibilité locale, diversification des prêteurs, aucune sûreté ni engagement financier, taux fixe sur 5 ans, remboursement in fine qui laisse les flux libres pendant les travaux, mise en place par une plateforme agréée (fait d'énoncé) | 0,5 |
| 2.1-06 | Limites : coût après impôt supérieur de 1,54 point (2,08 points avant impôt), montant plafonné (5,00 M€ sur douze mois, fait d'énoncé) et marginal (12,5 % de la dette nouvelle), collecte « tout ou rien » qui exige un crédit de secours, information de 2 000 à plusieurs milliers de prêteurs pendant 5 ans, risque de réputation au moindre retard ou difficulté, dépendance à la plateforme ; nature du secteur (prêter à un opérateur funéraire) à expliquer avec sobriété | 0,5 |
| 2.1-07 | Théories : financement hiérarchique (Myers et Majluf, 1984 : autofinancement 16,00 M€, puis dette 32,00 M€, sans émission d'actions, actionnariat inchangé) ; théorie du compromis (Myers, 1977 : économie d'impôt sur les intérêts contre coûts de difficultés financières, à 2,77 fois l'EBITDA et sous l'engagement de 2,50 hors dettes locatives) ; B se justifie par des avantages non financiers (relation avec les parties prenantes) plus que par le coût ; discussion des deux avis et recommandation argumentée (par exemple solution 2 si le président assume le surcoût d'environ 0,06 M€ par an comme une dépense de relation avec les territoires, crédit de secours prévu ; solution 1 défendable) | 0,5 |

**Coût actuariel de A (item 2.1-01, M€).** Le coût est le taux qui égalise le montant reçu, diminué des frais et augmenté de l'économie d'impôt sur ces frais à la date 0, et la valeur actuelle des décaissements après impôt (annexe 2.9). Taux du crédit retenu : 2,40 % + 1,60 point = 4,00 %.

| Année | Capital dû en début d'année | Intérêts (4,00 %) | Amortissement | Décaissement avant impôt | Décaissement après impôt |
|---|---:|---:|---:|---:|---:|
| 0 | | frais 0,14, après impôt 0,105 | | flux reçu 27,86 | flux reçu **27,895** |
| 1 | 28,00 | 1,12 | 4,00 | 5,12 | **4,84** |
| 2 | 24,00 | 0,96 | 4,00 | 4,96 | **4,72** |
| 3 | 20,00 | 0,80 | 4,00 | 4,80 | **4,60** |
| 4 | 16,00 | 0,64 | 4,00 | 4,64 | **4,48** |
| 5 | 12,00 | 0,48 | 4,00 | 4,48 | **4,36** |
| 6 | 8,00 | 0,32 | 4,00 | 4,32 | **4,24** |
| 7 | 4,00 | 0,16 | 4,00 | 4,16 | **4,12** |

Décaissement après impôt = amortissement + intérêts × (1 − 25 %). À 3,00 % : valeur actuelle fournie 28,000 (le coût après impôt des intérêts est exactement 3,00 %), VAN = 27,895 − 28,000 = **− 0,105**. À 3,50 % : 4,676 + 4,406 + 4,149 + 3,904 + 3,671 + 3,449 + 3,238 = **27,494**, VAN = **+ 0,401**. Coût après impôt = 3,00 % + 0,50 % × 0,105 / 0,506 = **3,10 %**. Les frais de 0,50 % ajoutent environ 0,10 point au coût après impôt des intérêts.

**Coût actuariel de B (item 2.1-02, M€).**

| M€ | Date 0 | Années 1 à 4 | Année 5 |
|---|---:|---:|---:|
| Montant collecté − commission de succès (3,00 % × 4,00) | 4,00 − 0,12 = 3,88 | | |
| Économie d'impôt sur la commission | + 0,03 | | |
| Intérêts (5,00 % × 4,00) + frais de gestion | | − (0,20 + 0,02) = − 0,22 | − 0,22 |
| Économie d'impôt | | + 0,055 | + 0,055 |
| Remboursement | | | − 4,00 |
| **Flux après impôt** | **3,91** | **− 0,165** | **− 4,165** |

À 4,50 % : valeur actuelle fournie 3,934, VAN = 3,91 − 3,934 = **− 0,024**. À 5,00 % : 0,165 × (1 − 1,05⁻⁵) / 0,05 + 4,00 × 1,05⁻⁵ = 0,165 × 4,3295 + 4,00 × 0,7835 = **3,848**, VAN = **+ 0,062**. Coût après impôt = 4,50 % + 0,50 % × 0,024 / 0,086 = **4,64 %**. B coûte **1,54 point** de plus que A après impôt, soit environ 4,00 × 1,54 % = **0,062 M€** par an pendant cinq ans ; avant impôt, l'écart est de 6,22 % − 4,14 % = 2,08 points. Le président (« un point et demi ») raisonne après impôt sans le dire.

**Ce que la comparaison ne mesure pas (item 2.1-03).**
- Le coût de A suppose un taux de 2,40 % pendant sept ans ; si l'Euribor monte, A coûte plus cher, et sa couverture (question 2.5) a un prix : couvert par le swap évoqué, A paierait 2,70 % + 1,60 point = 4,30 % avant impôt. Le coût de B est fixe.
- Les profils diffèrent : A est amorti dès la première année (durée de vie moyenne (1 + 2 + … + 7) × 4,00 / 28,00 = **4 ans**) alors que les fours électriques servent quinze à vingt ans ; B laisse les 4,00 M€ pendant cinq ans, puis demande leur remboursement en une fois en 2032, à financer ou à refinancer.
- A exige un nantissement et un engagement financier qui limite l'endettement futur ; B n'en exige aucun.
- B apporte des avantages non chiffrés (lien avec les habitants et les communes) et impose des contraintes (information, réputation, échec possible de la collecte) : le coût actuariel n'en tient pas compte.

**Structure financière (item 2.1-04, M€).**

| M€ | 31/12/2026 | Après le programme, solution 1 (A seul) | Après le programme, solution 2 (A + B) |
|---|---:|---:|---:|
| Dettes financières hors dettes locatives | 80,00 | 112,00 | 112,00 |
| dont dues aux banques | 80,00 | 112,00 | 108,00 |
| Dettes locatives | 30,00 | 30,00 | 30,00 |
| Trésorerie | 20,00 | 20,00 | 20,00 |
| **Dette financière nette** | **90,00** | **122,00** | **122,00** |
| **DFN / capitaux propres (150,00)** | **0,60** | **0,81** | **0,81** |
| **DFN / EBITDA (44,00)** | **2,05** | **2,77** | **2,77** |
| DFN hors dettes locatives | 60,00 | 92,00 | 92,00 |
| **Engagement de A (≤ 2,50)** | **1,36** | **2,09** | **2,09** |
| **Part des banques** | **100 %** | **100 %** | **96,43 %** |

Les 32,00 M€ de dettes nouvelles portent la dette financière nette à 122,00 M€ quelle que soit la solution : l'endettement passe de 0,60 à 0,81 fois les capitaux propres et de 2,05 à 2,77 fois l'EBITDA. Le rapport retenu par l'engagement de A reste sous 2,50, mais la marge n'est plus que de 2,50 × 44,00 − 92,00 = **18,00 M€** : les rachats d'agences, qui ont fait la croissance du groupe, devront être financés davantage par les flux. Le calcul est prudent, puisque l'EBITDA de 2026 est maintenu alors que le groupe croît et que les fours électriques réduiront la consommation de gaz. La solution 2 ne change ni la dette ni les rapports ; elle ramène la part des banques de 100 % à 96,43 % : la diversification des prêteurs voulue par le président reste modeste.

**Intérêt du financement participatif en prêt (item 2.1-05).** Le financement participatif en prêt met en relation, par une plateforme, une entreprise et des particuliers qui lui prêtent directement : c'est une forme de financement désintermédié pour des montants modestes. Pour ALBÉRIANE, l'intérêt est d'abord relationnel. Les crématoriums sont exploités en concession pour des communes et des intercommunalités : associer leurs habitants au financement de fours moins émetteurs montre l'ancrage local du groupe au moment où plusieurs concessions vont être remises en concurrence. Le prêt n'exige ni sûreté ni engagement financier, son taux est fixe pendant cinq ans et son remboursement in fine laisse les flux disponibles pendant les travaux. Il diversifie, un peu, les prêteurs d'un groupe qui dépend entièrement de sa banque.

**Limites (item 2.1-06).**
- **Coût** : 4,64 % après impôt contre 3,10 % pour A, alors que le groupe n'a pas besoin de ces 4,00 M€ (la banque prêterait 32,00 M€) ; environ 0,31 M€ de surcoût après impôt sur cinq ans.
- **Montant** : plafonné à 5,00 M€ sur douze mois (fait d'énoncé) et marginal, 12,5 % de la dette nouvelle ; collecte « tout ou rien » : si les 4,00 M€ ne sont pas réunis en octobre, il faut que la Banque VALCRESSE prête 32,00 M€ ; le crédit de secours doit être prévu avant la collecte.
- **Information et réputation** : informer 2 000 prêteurs au moins (au plafond de 2 000 € par prêteur) pendant cinq ans ; tout retard des travaux, toute difficulté financière ou un nouvel incident comme celui de l'acompte deviendraient publics auprès des habitants des territoires concédants ; l'effet recherché pourrait se retourner.
- **Dépendance à la plateforme** : continuité de LIANTERRE, qualité de son information ; et une prudence de communication propre au secteur : solliciter l'épargne des familles pour un opérateur funéraire suppose un message sobre, centré sur la qualité du service public et la baisse des rejets.

**Théories du financement, avis et recommandation (item 2.1-07).** Selon le financement hiérarchique de Myers et Majluf (1984), l'asymétrie d'information conduit l'entreprise à préférer l'autofinancement, puis la dette, et en dernier l'émission d'actions. Le plan le respecte : 16,00 M€ d'autofinancement, 32,00 M€ de dette, aucune ouverture du capital (actionnariat inchangé). La théorie du compromis (Myers, 1977) justifie de s'endetter tant que l'économie d'impôt sur les intérêts (25 % × 1,12 = 0,28 M€ la première année pour A) l'emporte sur les coûts de difficultés financières : à 2,77 fois l'EBITDA et sous l'engagement bancaire, ces coûts restent faibles pour un métier peu cyclique, mais la marge se réduit. Aucune des deux théories ne justifie B par son coût : le choix de B relève d'une logique partenariale (Freeman, 1984) envers les habitants et les communes, et d'un signal de confiance adressé aux territoires.

Mme CORDELAT a raison sur le coût, sur l'absence de besoin et sur la charge d'information ; le président a raison sur la dépendance bancaire et sur l'enjeu des concessions, mais il sous-estime le surcoût avant impôt (2,08 points) et le risque de réputation. Recommandation possible : **solution 2**, si le président assume le surcoût d'environ 0,06 M€ par an comme une dépense de relation avec les territoires, que la Banque VALCRESSE s'engage à prêter 32,00 M€ en cas d'échec de la collecte, et que le crédit A soit couvert (question 2.5) ; la **solution 1** reste défendable si l'on privilégie le coût et la simplicité.

**Réponses tolérées** : coûts de 3,1 % et 4,6 % ; coûts calculés à la calculatrice financière, sans interpolation ; intérêts de A calculés par trimestre si la convention est signalée ; coût de B sans les frais annuels (environ 4,26 %) sanctionné sur l'item 2.1-02 seulement ; rapports calculés après remboursement de la première échéance, si l'hypothèse est écrite ; remarque que la DFN portée à 2,77 fois l'EBITDA pourrait soumettre les dividendes futurs à l'accord de la banque si le prêt existant contient une clause sur l'endettement (valorisée, non exigée) ; recommandation de la solution 1 ou d'un montant de B plus faible, si le coût, la relation avec les territoires et la dépendance bancaire sont discutés.

**Erreurs fréquentes**
- Oublier les frais, les frais annuels ou l'économie d'impôt dans le coût actuariel (`JUR-T04`).
- Conclure sur le seul coût sans voir que celui de A repose sur un taux variable supposé constant.
- Présenter le financement participatif en prêt comme une levée de fonds propres (confusion avec l'equity crowdfunding, `JUR-I06`).
- Citer les théories sans les appliquer au plan de financement d'ALBÉRIANE (`JUR-T02`, `JUR-T14`).

**Références** : F01 § 2 et § 3 (actualisation, taux actuariel) [S] ; F07 § 4.2 (financements : coût, souplesse, garanties, engagements, maturité) [S] ; F06 § 6 (plateformes de financement participatif) [V sujet 2025 et synthèse du jury pour l'attendu] ; fiche commune Sapin II, LCB-FT et MiCA, § 3.5 (règlement (UE) 2020/1503 : prestataires agréés, offres jusqu'à 5 000 000 EUR sur douze mois) [V] ; programme 7.2.a à 7.2.d, guide p. 81-82 [V] ; F10, lignes « Myers et Majluf (1984) », « Myers (1977) » et « Freeman (1984) » [V programme].

---

### 2.2 Asymétrie d'information, plateforme et notation algorithmique (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Asymétrie d'information (Akerlof, 1970) : le groupe connaît ses flux, ses risques et ses projets mieux que des particuliers non spécialistes ; sélection adverse avant le prêt (les prêteurs ne distinguent pas les bons emprunteurs des mauvais, exigent un taux moyen qui éloigne les meilleurs, qui empruntent à 4 % auprès de leur banque, et la qualité moyenne des projets se dégrade jusqu'à faire disparaître le marché) ; aléa moral après le prêt (usage des fonds, prise de risque, retard d'information) ; application : prêt à 5,00 % non garanti, non cessible, sans engagement financier | 0,5 |
| 2.2-02 | Réduction de l'asymétrie : par la plateforme (sélection et note, comité de crédit, fiche du projet, comptes, rapport annuel, alerte en cas de retard, réputation de la plateforme et proximité des prêteurs avec les crématoriums) ; par les banques (information privée et relation de long terme, accès aux comptes et à l'information trimestrielle, garanties, engagement financier, suivi) ; limites (information plus pauvre pour les prêteurs, aucune garantie ni engagement, incitations de la plateforme) | 0,5 |
| 2.2-03 | Rôle de LIANTERRE, nouvel acteur : intermédiaire qui met en relation sans prêter sur ses fonds propres ni porter le risque, rémunéré par l'emprunteur à la collecte ; accès des entreprises à l'épargne des particuliers, désintermédiation partielle, rapidité, coût d'intermédiation porté par l'emprunteur (commission et frais) ; complément plutôt que substitut des banques pour une ETI (montant plafonné, 4,00 M€ sur 32,00 M€) | 0,5 |
| 2.2-04 | Risques et incitations : rémunération au volume collecté (intérêt à placer les projets, pas à supporter leurs défauts), risque de crédit et de liquidité entièrement supporté par les prêteurs (prêt non cessible), continuité de la plateforme (gestion extinctive prévue), agrément et plafond comme réponses réglementaires (faits d'énoncé) ; une banque, elle, porte le risque, garde le prêt à son bilan et doit détenir des fonds propres à ce titre | 0,5 |
| 2.2-05 | Notation algorithmique : intérêt (rapidité, coût faible, données nombreuses dont les relevés bancaires, règle homogène) ; limites (algorithme établi sur 2 100 prêts à des entreprises de moins de 20 M€ pour 92 %, aucun opérateur funéraire, aucune récession dans la période : note d'ALBÉRIANE et probabilité estimée de 0,50 % peu fiables ; opacité pour les prêteurs ; données passées et risque de biais ; dépendance du prêteur à une note produite par celui qui est payé à la collecte) ; nécessité d'un regard humain (comité de crédit) | 0,5 |

**Asymétrie d'information (items 2.2-01 et 2.2-02).** Selon Akerlof (1970), quand le vendeur d'un bien en connaît mieux la qualité que l'acheteur, l'acheteur paie un prix moyen ; les vendeurs de bons produits se retirent, la qualité moyenne baisse et le marché peut disparaître (sélection adverse). Transposé au prêt participatif, l'emprunteur connaît mieux que les prêteurs ses flux, ses risques et l'avancement de ses projets ; des particuliers non spécialistes ne peuvent pas évaluer seuls un groupe funéraire de 186 M€ de chiffre d'affaires. S'ils ne distinguent pas les emprunteurs, ils exigent un taux qui rémunère un risque moyen : les entreprises les plus solides, comme ALBÉRIANE qui emprunte à 4,00 % à sa banque, ont peu d'intérêt à payer 5,00 % sur une plateforme, et celles qui restent sont en moyenne plus risquées ; les défauts augmentent, les prêteurs exigent plus, et le marché peut se réduire aux emprunteurs qui n'ont pas accès aux banques. Après le prêt, l'aléa moral s'ajoute : sans sûreté ni engagement financier, les prêteurs ne contrôlent ni l'usage des fonds ni la prise de risque, et l'emprunteur pourrait tarder à signaler une difficulté. Le prêt d'ALBÉRIANE paraît en partie échapper à la sélection adverse : son motif est relationnel et non le manque d'accès au crédit, ce que la communication de la collecte doit expliquer.

La **plateforme** réduit l'asymétrie en sélectionnant les projets, en les notant, en publiant une fiche, les comptes et un rapport annuel, en alertant en cas de retard ; sa réputation dépend de la qualité de sa sélection, et des prêteurs voisins des crématoriums connaissent en partie le groupe. Les **banques** la réduisent mieux : elles produisent une information privée dans une relation de long terme (comptes, flux bancaires, information trimestrielle), contractualisent (nantissement, engagement sur l'endettement) et suivent l'emprunteur ; elles peuvent renégocier en cas de difficulté. Les prêteurs de LIANTERRE n'ont ni garantie, ni engagement financier, ni possibilité de céder leur prêt : leur protection repose sur l'information publiée et sur la diversification de leurs prêts.

**Rôle de LIANTERRE (items 2.2-03 et 2.2-04).** LIANTERRE est un nouvel acteur du financement des entreprises : comme une fintech, elle utilise le numérique pour mettre en relation des épargnants et des entreprises, à moindre coût et rapidement. Elle n'est pas une banque : elle ne collecte pas de dépôts, ne prête pas sur ses fonds propres et ne porte pas le risque de crédit, entièrement supporté par les prêteurs ; elle est payée par l'emprunteur, à la collecte (3,00 %) et chaque année (0,02 M€). Elle permet une désintermédiation partielle : l'épargne des particuliers finance directement l'entreprise. Pour une ETI comme ALBÉRIANE, elle reste un complément des banques : le montant est plafonné, la collecte peut échouer, et elle ne fournit ni crédit de trésorerie, ni couverture, ni relation de long terme. Son modèle crée une incitation : rémunérée sur les montants collectés, elle gagne à placer beaucoup de projets, alors que les défauts ne lui coûtent qu'en réputation ; l'agrément et le plafond de collecte (faits d'énoncé), la publication des taux de défaut et le contrat de gestion extinctive répondent en partie à ces risques. Une banque, au contraire, garde le prêt à son bilan, supporte le défaut et doit détenir des fonds propres en proportion du risque : elle est incitée à sélectionner et à surveiller.

**Notation algorithmique (item 2.2-05).** L'algorithme apporte rapidité, faible coût, règles homogènes et exploitation de données nombreuses, dont les relevés bancaires qui montrent les flux réels. Ses limites tiennent ici aux données qui l'ont construit : 2 100 prêts, à 92 % à des entreprises de moins de 20 M€, aucun opérateur funéraire, aucune récession dans la période. La note A d'ALBÉRIANE et la probabilité estimée de 0,50 % sont donc extrapolées hors du domaine où l'algorithme a été établi ; les défauts observés en période favorable sous-estiment probablement le risque d'une crise. L'algorithme est opaque pour les prêteurs (ils ne savent pas pourquoi la note est A), il peut reproduire des biais des données passées, et il est produit par l'acteur rémunéré à la collecte. Le comité de crédit, obligatoire au-delà de 1,00 M€, est une garantie utile : la note doit rester un outil d'aide à la décision, contrôlé par des analystes.

**Réponses tolérées** : asymétrie présentée par la théorie de l'agence (Jensen et Meckling, 1976) entre prêteurs et dirigeants, si la sélection adverse est aussi traitée ; rôle des banques illustré par la réglementation prudentielle (fonds propres exigés), sans calcul ; plateforme comparée à un marché obligataire.

**Erreurs fréquentes**
- Confondre sélection adverse (avant le contrat) et aléa moral (après le contrat).
- Décrire la plateforme comme une banque qui porte le risque de défaut.
- Réciter des généralités sur l'intelligence artificielle sans les relier aux données de LIANTERRE et au cas d'ALBÉRIANE (`JUR-T13`, `JUR-M02`).

**Références** : F10, ligne « Akerlof (1970) » [V programme 5.1] ; F06 § 1 (financement direct et indirect), § 2 (asymétries d'information) et § 6 (fintechs, plateformes, IA en finance) [V guide p. 72-73 pour 5.1 ; S pour 5.4] ; F09 § 2.2 (exigences de fonds propres des banques, sans calcul) [S] ; fiche commune § 3.5 [V] ; programme 5.1.b, 5.4.a et 5.4.b [V].

---

### 2.3 Rentabilité espérée d'un prêteur ; obligation détenue (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Deux états : sans défaut **+ 5,00 %** (probabilité 99,50 %) ; défaut **40 % − 100 % = − 60 %** (0,50 %) ; rentabilité espérée 0,995 × 5,00 % + 0,005 × (− 60 %) = **4,68 %**, soit **93,50 €** sur 2 000 € ; variance **21,02 %²**, écart-type **4,58 %** | 0,5 |
| 2.3-02 | Avec le taux constaté de 1,50 % : rentabilité espérée **4,03 %** (**80,50 €** ; écart-type 7,90 %, non exigé) ; probabilité de défaut qui ramène l'espérance à 3,60 % : (5,00 − 3,60) / 65 = **2,15 %** | 0,5 |
| 2.3-03 | Comparaison : livret 2,00 % sans risque et disponible ; obligation 3,60 %, cotée et cessible ; prime de **2,68 points** sur le livret et **1,08 point** sur l'obligation avec la note A, **0,43 point** seulement avec le taux constaté ; risque concentré (perte de 1 200 € en cas de défaut), prêt non cessible, note incertaine ; conseil : ne prêter qu'une part limitée de son épargne, et diversifier sur plusieurs prêts | 0,5 |
| 2.3-04 | Valeur théorique au 15/01/2028 au taux de 3,60 % : 30 × (1 − 1,036⁻⁴) / 0,036 + 1 000 × 1,036⁻⁴ = **978,01 €** par titre (97,80 % du nominal ; ligne de 2 934 041 €, notée à l'item 2.5-01) ; rentabilité sur la période (30 + 978,01 − 1 000) / 1 000 = **0,80 %** | 0,5 |
| 2.3-05 | Interprétation : coupon de 3,00 % mais rentabilité de 0,80 %, car le taux du marché est passé de 3,00 % à 3,60 % depuis l'achat (moins-value de 21,99 € par titre, soit 65 959 € sur la ligne, qui ne se réalise qu'en cas de vente) ; détenue jusqu'en 2032, l'obligation rapporterait 3,00 % par an ; valeur théorique = flux futurs actualisés au taux exigé par le marché | 0,5 |

**Rentabilité espérée du prêt participatif (items 2.3-01 et 2.3-02).** Sur un an, le prêteur de 2 000 € connaît deux états :

| État | Probabilité (note A) | Probabilité (taux constaté) | Rentabilité sur un an |
|---|---:|---:|---:|
| Pas de défaut | 99,50 % | 98,50 % | + 5,00 % |
| Défaut (aucun intérêt, 40 % du capital récupéré) | 0,50 % | 1,50 % | 40 % − 100 % = **− 60,00 %** |
| **Rentabilité espérée** | **4,68 %** (93,50 €) | **4,03 %** (80,50 €) | |
| **Écart-type** | **4,58 %** | 7,90 % (non exigé) | |

Note A : E(R) = 0,995 × 5,00 + 0,005 × (− 60,00) = 4,975 − 0,30 = **4,68 %** ; variance = 0,995 × (5,00 − 4,675)² + 0,005 × (− 60,00 − 4,675)² = 0,1051 + 20,9142 = **21,02 %²** ; écart-type **4,58 %**, soit aussi √(0,005 × 0,995) × 65 %. Avec le taux de défaut constaté par la plateforme : E(R) = 0,985 × 5,00 − 0,015 × 60,00 = **4,03 %**, écart-type √(0,015 × 0,985) × 65 % = 7,90 % (non exigé). La rentabilité espérée retombe au niveau de l'obligation (3,60 %) pour une probabilité de défaut p telle que 5,00 − 65 p = 3,60, soit **p = 2,15 %**.

**Comparaison et conseil (item 2.3-03).** Le taux de 5,00 % n'est pas la rentabilité à attendre : le risque de défaut en retire 5,00 − 4,675 = 0,33 point avec la note A, 5,00 − 4,025 = 0,98 point avec le taux constaté. La prime sur le livret (2,68 points) rémunère un risque de perte et l'indisponibilité de l'épargne pendant cinq ans ; la prime sur l'obligation d'entreprise n'est que de **1,08 point** avec la note A et **0,43 point** avec le taux constaté, alors que l'obligation est cotée, cessible et émise par une grande entreprise bien notée. La distribution est très dissymétrique : le prêteur gagne 100 € par an dans 99,5 % des cas mais perd 1 200 € en cas de défaut, et l'écart-type ne décrit qu'imparfaitement ce risque. Il suffirait que la probabilité de défaut réelle dépasse 2,15 % pour que le prêt rapporte moins, en espérance, que l'obligation. Conseil possible : prêter si le particulier tient à soutenir le crématorium de son territoire, mais pour une part limitée de son épargne qu'il n'utilisera pas avant cinq ans, et répartir ses prêts sur plusieurs projets pour réduire le risque propre à chaque emprunteur ; l'épargne de précaution reste sur le livret.

**Obligation détenue (items 2.3-04 et 2.3-05).** La valeur théorique d'un titre est la valeur actuelle, au taux exigé par le marché pour ce risque et cette durée, des flux qu'il versera : au 15 janvier 2028, après le coupon de 2028, il reste quatre coupons de 30 € et le remboursement de 1 000 €.

Valeur au 15 janvier 2028 au taux de 3,60 % : 30 × 3,6644 + 1 000 × 0,8681 = 109,93 + 868,08 = **978,01 €** par titre, soit 97,80 % du nominal, et 3 000 × 978,01 = **2 934 041 €** pour la ligne. Rentabilité sur la période du 15 janvier 2027 au 15 janvier 2028 = (coupon 30 + valeur 978,01 − prix payé 1 000) / 1 000 = **0,80 %**.

Le coupon de 3,00 % correspondait au taux du marché lors de l'émission ; le marché exige aujourd'hui 3,60 % pour ce risque et cette durée. Un acheteur ne paiera donc le titre que 978,01 €, prix auquel ses coupons de 30 € lui procurent 3,60 % : la baisse de 21,99 € par titre (65 959 € sur la ligne) absorbe l'essentiel du coupon. Cette moins-value latente ne se réalise que si ALBÉRIANE vend : détenue jusqu'au 15 janvier 2032, l'obligation rapporterait 3,00 % par an. La rentabilité sur une période mesure donc ce qu'obtiendrait un placement revendu au terme de la période.

**Réponses tolérées** : rentabilité espérée calculée comme 5,00 % − p × 65 % (même résultat) ; écart-type non arrondi ou présenté en décimales (0,0458) ; rentabilité de l'obligation calculée sur la ligne (24 041 € de gain sur 3 000 000 €) ; valeur de 978 € ; conseil de ne pas prêter, s'il est justifié par la faible prime sur l'obligation et l'incertitude de la note.

**Erreurs fréquentes**
- Retenir 5,00 % comme rentabilité espérée, en oubliant le défaut.
- Compter une perte de 100 % du capital en cas de défaut, ou ajouter les intérêts de l'année du défaut.
- Calculer la variance sans les probabilités (moyenne simple des deux états).
- Actualiser l'obligation au taux du coupon (valeur de 1 000 €) au lieu du taux du marché.

**Références** : F02 § 2 et F10 (rentabilité et risque d'un titre, espérance et écart-type sur scénarios probabilisés) [S] ; F07 § 2.1 (valeur d'un titre à taux fixe, relation inverse) [S] ; F01 § 2 (actualisation) [S] ; programme 5.2.b, guide p. 75 [V].

---

### 2.4 Trésorerie de l'été 2027 à la fin de 2028 (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Flux nets − 5,00 ; + 35,00 ; 0,00 ; − 12,00 ; − 1,50 ; + 0,50 ; soldes de fin de trimestre **− 2,00 ; 33,00 ; 33,00 ; 21,00 ; 19,50 ; 20,00** M€ ; besoin de **2,00 M€ fin septembre 2027**, avant l'arrivée des fonds ; excédent de 33,00 M€ à la fin de 2027, encore 19,50 M€ au moins en 2028, destiné au programme de 2029 | 0,5 |
| 2.4-02 | Crédit de trésorerie confirmé : intérêts **16 356 €** + commission d'engagement **18 333 €** = **34 689 €**, taux effectif **6,79 %** ; découvert : intérêts **22 489 €** + commission du plus fort découvert **3 000 €** = **25 489 €**, taux effectif **4,99 %** ; choix : le découvert est moins cher pour ce besoin court, mais révocable ; le crédit confirmé assure le financement si la collecte de B échoue ou si les fonds arrivent en retard ; choix argumenté | 0,5 |
| 2.4-03 | Placement selon l'horizon : **19,50 M€** pour 12 mois (compte à terme 2,60 % ou titres de créances 2,70 %, risque de l'émetteur) ; **12,00 M€** pour 6 mois, jusqu'au dividende et aux décaissements de juin 2028 (compte à terme 2,40 % ou titres 2,50 %) ; le reste et les variations en OPCVM monétaire ; obligations d'entreprises exclues pour ces fonds ; l'obligation détenue (échéance 2032) ne correspond pas à l'horizon : vente probable au début de 2029, exposée au risque de taux | 0,5 |

**Prévisions de trésorerie (item 2.4-01, M€).**

| M€ | T3 2027 | T4 2027 | T1 2028 | T2 2028 | T3 2028 | T4 2028 |
|---|---:|---:|---:|---:|---:|---:|
| Encaissements (exploitation et dettes nouvelles) | 43,00 | 80,00 | 54,00 | 49,00 | 45,00 | 50,00 |
| Décaissements (courants et programme) | 48,00 | 45,00 | 54,00 | 61,00 | 46,50 | 49,50 |
| Flux net | − 5,00 | + 35,00 | 0,00 | − 12,00 | − 1,50 | + 0,50 |
| **Solde de fin de trimestre** (départ 3,00) | **− 2,00** | **33,00** | **33,00** | **21,00** | **19,50** | **20,00** |

L'été est la période creuse de l'activité, et le troisième trimestre de 2027 supporte l'impôt et des rachats d'agences : le groupe a besoin de **2,00 M€ fin septembre 2027**, avant l'arrivée des 32,00 M€ de dettes nouvelles au quatrième trimestre. Les fonds sont ensuite encaissés avant les décaissements du programme (8,00 M€ seulement en mars 2028 pour les fours, 16,00 M€ sur toute l'année 2028) : l'excédent atteint 33,00 M€ à la fin de 2027 et reste d'au moins 19,50 M€ jusqu'à la fin de 2028. Cet excédent n'est pas durable : il paiera le programme de 2029 et 2030 (30,00 M€).

**Coût du besoin du T3 2027 (item 2.4-02, euros ; 92 jours).**

| Euros | Intérêts | Commissions | **Coût** | **Taux effectif** |
|---|---:|---:|---:|---:|
| Crédit de trésorerie confirmé (2,40 % + 0,80 point = 3,20 %) | 2 000 000 × 3,20 % × 92 / 360 = 16 356 | engagement : 0,40 % × 3 000 000 × 550 / 360 = 18 333 | **34 689** | **6,79 %** |
| Découvert (2,40 % + 2,00 points = 4,40 %) | 2 000 000 × 4,40 % × 92 / 360 = 22 489 | plus fort découvert : 0,05 % × 2 000 000 × 3 = 3 000 | **25 489** | **4,99 %** |

Le taux effectif rapporte le coût à 2 000 000 × 92 / 360 = 511 111 €. La commission d'engagement est due sur les 3,00 M€ confirmés pendant 550 jours (six trimestres), alors que le besoin ne dure qu'un trimestre : pour un besoin court et prévu, le **découvert** est moins cher de 9 200 €. Mais il est révocable à tout moment, et la sécurité compte ici : si la collecte de B échoue ou si la mise en place de A prend du retard, le besoin du quatrième trimestre de 2027 serait bien supérieur à 2,00 M€. Choix possible : le découvert pour le besoin de l'été, si la Banque VALCRESSE confirme son engagement de prêter 32,00 M€ à la fin de 2027 ; sinon le crédit confirmé, dont la commission est le prix d'une assurance de liquidité. Toute réponse argumentée est acceptée.

**Supports de placement (item 2.4-03).** Le placement suit l'horizon pendant lequel chaque tranche reste disponible, d'après les soldes prévus :

| Tranche (à partir de janvier 2028) | Horizon | Support adapté |
|---|---|---|
| 19,50 M€ (solde minimal de 2028) | 12 mois | compte à terme de 12 mois (2,60 %, capital garanti, environ 0,51 M€ d'intérêts) ou titres de créances à 12 mois d'émetteurs bien notés (2,70 %, risque de l'émetteur, revente possible) |
| 12,00 M€ (consommés au deuxième trimestre de 2028) | 6 mois | compte à terme de 6 mois (2,40 %) ou titres de créances à 6 mois (2,50 %, environ 0,15 M€ d'intérêts) |
| 1,50 M€ et variations au sein des trimestres (dont 8,00 M€ payés en mars) | quelques semaines | OPCVM monétaire (environ 2,10 %, rachat quotidien) |

Ces fonds sont empruntés pour payer le programme : la sécurité du capital et la disponibilité aux dates des décaissements priment sur la rentabilité ; les obligations d'entreprises (environ 3,60 %) sont exclues, car une hausse des taux obligerait à vendre avec une moins-value. L'**obligation détenue** illustre ce risque : échéance en 2032, mais vente prévue au début de 2029 pour payer le programme ; sa valeur dépendra alors du taux du marché (question 2.5). Elle aurait mieux convenu à une réserve sans emploi avant 2032 ; la conserver jusqu'à la fin de 2028 reste possible puisque l'excédent couvre les besoins de 2028.

**Réponses tolérées** : soldes présentés par mois si le candidat le justifie ; commission d'engagement calculée sur le seul trimestre du besoin (3 067 €, coût 19 423 €, taux effectif 3,80 %), si le candidat signale qu'elle est due pendant 18 mois ; tranches définies autrement mais cohérentes avec les soldes ; vente de tout ou partie des obligations détenues (environ 2,9 M€) pour couvrir le besoin de l'été 2027, si la moins-value latente et le risque de taux sont mentionnés ; titres de créances préférés au compte à terme, si le risque de l'émetteur est mentionné.

**Erreurs fréquentes**
- Confondre le flux net du trimestre et le solde cumulé.
- Placer l'excédent en obligations pour leur rendement, sans tenir compte de l'horizon du programme.
- Choisir le financement sur le seul coût, sans parler de la révocabilité du découvert.

**Références** : F07 § 4.2 (supports de placement et de financement) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.1.b, guide p. 77 [V].

---

### 2.5 Obligation détenue et couverture du taux du crédit A (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Valeur d'un titre au 15/01/2028 : **978,01 €** (3,60 %), **1 015,01 €** (2,60 %), **942,73 €** (4,60 %) ; ligne **2 934 041 €**, **3 045 035 €** (**+ 110 994 €**, + 3,78 %) et **2 828 201 €** (**− 105 840 €**, − 3,61 %) | 0,5 |
| 2.5-02 | Duration **3,83 ans**, sensibilité **− 3,69** (variation estimée ± 3,69 % pour ∓ 1 point) ; relation inverse valeur-taux et asymétrie (gain supérieur à la perte) ; exposition d'ALBÉRIANE : la vente prévue au début de 2029 rend la perte réelle si les taux montent ; une hausse des taux pèse aussi sur le crédit A à taux variable : les deux expositions s'additionnent | 0,5 |
| 2.5-03 | Tunnel : achat d'un cap (taux maximal) et vente d'un floor (taux minimal) ; prime nette de 0,10 % l'an, **7 077,78 €** par trimestre (contre 21 233,33 € pour le cap seul) ; taux effectif compris entre **3,70 %** et **4,70 %** ; ALBÉRIANE garde la baisse jusqu'à 2,00 %, mais pas au-dessous | 0,5 |
| 2.5-04 | Comparaison : sans couverture, exposition totale à la hausse et bénéfice entier de la baisse ; swap payeur, taux fixé à **4,30 %** dans tous les cas, sans prime, renonciation à la baisse ; tunnel, intermédiaire ; instruments de gré à gré (contrepartie bancaire, ajustés au nominal amorti), à distinguer des contrats standardisés d'un marché organisé ; nominal à ajuster à l'amortissement | 0,5 |
| 2.5-05 | T1 2028 (91 jours), 1,50 % / 2,40 % / 3,80 % : sans couverture **219 411,11 €** (3,10 %), **283 111,11 €** (4,00 %), **382 200,00 €** (5,40 %) ; tunnel : versement au floor **35 388,89 €**, rien, versement reçu du cap **56 622,22 €** ; coût net **261 877,78 €** (**3,70 %**), **290 188,89 €** (**4,10 %**), **332 655,56 €** (**4,70 %**) ; swap : **304 344,44 €** (**4,30 %**) dans les trois cas (différentiel − 84 933,33 €, − 21 233,33 €, + 77 855,56 €) | 0,5 |
| 2.5-06 | Comparaison et recommandation : tunnel moins cher que le swap tant que l'Euribor reste sous **2,60 %** (écarts − 42 466,67 € et − 14 155,56 €), plus cher au-dessus (+ 28 311,11 € à 3,80 %) ; choix argumenté selon l'anticipation et l'appétence au risque (par exemple tunnel, qui coûte 4,10 % au taux du jour, garantit un maximum de 4,70 % et garde une part de la baisse ; swap si la direction veut un coût certain) | 0,5 |

**Obligation détenue (items 2.5-01 et 2.5-02).**

| Taux actuariel au 15/01/2028 | Valeur d'un titre | Ligne de 3 000 titres | Variation par rapport à 3,60 % |
|---|---:|---:|---:|
| 3,60 % (inchangé) | 978,01 € | 2 934 041 € | — |
| 2,60 % (baisse) | 30 × 3,7529 + 1 000 × 0,9024 = **1 015,01 €** | **3 045 035 €** | **+ 110 994 €** (+ 3,78 %) |
| 4,60 % (hausse) | 30 × 3,5791 + 1 000 × 0,8354 = **942,73 €** | **2 828 201 €** | **− 105 840 €** (− 3,61 %) |

Duration au taux de 3,60 % : (1 × 28,96 + 2 × 27,95 + 3 × 26,98 + 4 × 894,12) / 978,01 = 3 742,30 / 978,01 = **3,83 ans** ; sensibilité = − 3,83 / 1,036 = **− 3,69** : une variation d'un point du taux fait varier la valeur d'environ 3,69 % en sens inverse (variations exactes + 3,78 % et − 3,61 % : la relation n'est pas linéaire, le gain d'une baisse dépasse la perte d'une hausse de même ampleur). La valeur d'une obligation à taux fixe est la somme de flux fixes actualisés au taux du marché : si le taux monte, il faut un prix plus bas pour que les coupons de 3,00 % procurent la rentabilité exigée. ALBÉRIANE est exposée parce qu'elle prévoit de **vendre au début de 2029**, avant l'échéance de 2032 : une hausse des taux rendrait la perte réelle. Cette exposition s'ajoute à celle du crédit A, à taux variable, qui coûte plus cher quand les taux montent : le groupe n'a pas de couverture naturelle entre ses placements et ses dettes.

**Instruments de couverture du crédit A (items 2.5-03 et 2.5-04).** Sans couverture, ALBÉRIANE supporte toute hausse de l'Euribor et profite de toute baisse : son coût du premier trimestre de 2028 irait de 3,10 % à 5,40 % selon les scénarios.

Le **tunnel** combine deux options de gré à gré sur l'Euribor 3 mois, négociées avec la Banque VALCRESSE :
- l'**achat d'un cap** à 3,00 % donne le droit de recevoir, chaque trimestre, la différence entre l'Euribor et 3,00 % quand l'Euribor dépasse 3,00 % : le taux du crédit est plafonné ;
- la **vente d'un floor** à 2,00 % oblige à verser la différence entre 2,00 % et l'Euribor quand il descend sous 2,00 % : ALBÉRIANE renonce à la baisse au-dessous de ce seuil ;
- la prime reçue sur le floor (0,20 % l'an) finance les deux tiers de la prime du cap (0,30 % l'an) : la prime nette n'est que de 0,10 % l'an, soit 28 000 000 × 0,10 % × 91 / 360 = **7 077,78 €** par trimestre, contre 21 233,33 € pour le cap seul.

Le taux effectif est ainsi compris entre 2,00 % + 1,60 + 0,10 = **3,70 %** et 3,00 % + 1,60 + 0,10 = **4,70 %**. Le **swap payeur** évoqué par la banque transforme le crédit en crédit à taux fixe : ALBÉRIANE paie toujours 2,70 % + 1,60 point = **4,30 %**, sans prime, mais renonce à toute baisse. Le cap, le floor et le swap sont des instruments de gré à gré : ils s'ajustent au nominal du crédit (qui baissera de 4,00 M€ par an) et aux dates de ses échéances, mais exposent au risque de la banque et sont difficiles à dénouer avant terme. Sur un marché organisé, des contrats à terme ou des options sur contrats Euribor offriraient une couverture standardisée et garantie par une chambre de compensation, mais moins bien ajustée au nominal amorti.

**Coût du crédit A au premier trimestre de 2028 (item 2.5-05, euros ; 28 000 000 €, 91 jours).**

| Euribor 3 mois | 1,50 % | 2,40 % | 3,80 % |
|---|---:|---:|---:|
| Intérêts : 28 000 000 × (Euribor + 1,60 point) × 91 / 360 | 219 411,11 | 283 111,11 | 382 200,00 |
| **Sans couverture** (taux effectif) | **219 411,11** (3,10 %) | **283 111,11** (4,00 %) | **382 200,00** (5,40 %) |
| Versement reçu du cap : 28 000 000 × max (0 ; Euribor − 3,00 %) × 91 / 360 | 0 | 0 | − 56 622,22 |
| Versement dû au floor : 28 000 000 × max (0 ; 2,00 % − Euribor) × 91 / 360 | + 35 388,89 | 0 | 0 |
| Prime nette du tunnel | + 7 077,78 | + 7 077,78 | + 7 077,78 |
| **Avec le tunnel** (taux effectif) | **261 877,78** (3,70 %) | **290 188,89** (4,10 %) | **332 655,56** (4,70 %) |
| Différentiel du swap : 28 000 000 × (Euribor − 2,70 %) × 91 / 360 | − 84 933,33 (versé) | − 21 233,33 (versé) | + 77 855,56 (reçu) |
| **Avec le swap** (taux effectif) | **304 344,44** (4,30 %) | **304 344,44** (4,30 %) | **304 344,44** (4,30 %) |
| Écart tunnel − swap | − 42 466,67 | − 14 155,56 | + 28 311,11 |

**Comparaison et recommandation (item 2.5-06).** Le tunnel coûte moins que le swap tant que son taux effectif, égal au taux de référence augmenté de 1,70 point entre les deux bornes, reste sous 4,30 %, soit pour un Euribor inférieur à **2,60 %** ; au-dessus, il coûte plus, l'écart étant plafonné à 0,40 point (28 311,11 € par trimestre au-delà de 3,00 %). Au niveau du jour (2,40 %), le tunnel coûte 4,10 % contre 4,30 % pour le swap. Le choix dépend de l'anticipation et de l'appétence au risque de la direction : le **swap** donne un coût certain, cohérent avec un plan de financement sur sept ans et avec l'engagement bancaire ; le **tunnel** garantit un maximum de 4,70 %, garde la baisse jusqu'à 3,70 %, mais coûte une prime et plafonne le gain. Recommandation possible : le tunnel, si la direction anticipe des taux stables autour de 2,40 % et accepte un coût variable dans une fourchette d'un point ; le swap si elle veut un coût certain. Dans les deux cas, le nominal suit l'amortissement du crédit (28,00 M€ en 2028, 24,00 M€ en 2029…).

**Réponses tolérées** : valeurs de 1 015 € et 943 € ; duration de 3,8 ans ; taux effectifs exprimés en coût annuel ; recommandation du swap, ou d'un cap seul (taux maximal de 4,90 %) si la direction veut garder toute la baisse, si le choix est argumenté ; mention de la décomposition de la prime du cap en valeur intrinsèque (nulle au taux du jour, le cap étant en dehors de la monnaie) et valeur temps (non exigée).

**Erreurs fréquentes**
- Oublier que l'emprunteur qui vend le floor doit verser la différence quand l'Euribor baisse sous 2,00 %.
- Appliquer les prix d'exercice au taux du crédit marge comprise, ou oublier la marge dans le coût net.
- Inverser le sens du différentiel du swap pour un payeur de taux fixe.
- Conclure qu'une obligation à taux fixe ne présente aucun risque parce que son coupon est fixe.

**Références** : F07 § 2.1 (relation valeur-taux, duration et sensibilité), § 2.2 (swap), § 2.3 (cap, floor, collar ; primes données) et § 2.4 (choix d'une couverture) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.2.a à 6.2.c, guide p. 77-78 [V].

---

### 2.6 Fours payés en livres sterling (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Position **courte** et ouverte : **− 1 720 000 GBP** au 30/06/2027, **− 6 880 000 GBP** au 15/03/2028, **− 8 600 000 GBP** au total ; contre-valeur **− 2 000 000 €**, **− 8 000 000 €**, **− 10 000 000 €** ; risque de hausse de la livre ; hausse de 5 % : cours 0,8190, effet **− 500 000 €** ; aucune compensation possible (aucune recette en livres) | 0,5 |
| 2.6-02 | Cours à terme 0,8600 × (1 + 3,80 % × 275 / 360) / (1 + 2,40 % × 275 / 360) = **0,8690** ; points de swap **+ 90** ; l'euro cote en report, la livre en déport ; achat à terme : 6 880 000 / 0,8690 = **7 917 146 €**, soit 82 854 € de moins qu'au comptant du jour | 0,5 |
| 2.6-03 | Présentation : paiement anticipé (termaillage, avance du règlement), choix de la monnaie de facturation (euro), clause de partage du risque (indexation partielle) ; effet sur la position : supprimée pour le solde (paiement anticipé, facturation en euros), réduite de moitié (clause) ; limites : trésorerie indisponible aujourd'hui, prix demandé par le fournisseur, accord de BRAXFORD | 0,5 |
| 2.6-04 | Effets : paiement anticipé 6 811 200 GBP = **7 920 000 €** aujourd'hui, soit **8 065 200 €** au 15/03/2028 au taux de placement (8 186 200 € s'il faut l'emprunter à 4,40 %) ; facturation en euros **8 100 000 €** (cours implicite 0,8494, **182 854 €** de plus que le terme) ; clause de partage **8 195 122 €** (0,8200) et **7 822 222 €** (0,9000) ; comparaison avec l'achat à terme | 0,5 |
| 2.6-05 | Option d'achat de livres : prime **120 000 €** ; à 0,8200, exercice : 8 000 000 + 120 000 = **8 120 000 €** (sans couverture 8 390 244 €) ; à 0,9000, abandon : 7 644 444 + 120 000 = **7 764 444 €** (sans couverture 7 644 444 €) ; prime = valeur temps (option à la monnaie, valeur intrinsèque nulle) | 0,5 |
| 2.6-06 | Comparaison : terme 7 917 146 € dans les deux cas ; option plus chère de 202 854 € à 0,8200, moins chère de 152 702 € à 0,9000 ; cours d'indifférence **0,8824** ; recommandation argumentée (par exemple achat à terme, sûr et favorisé par le report de l'euro, le budget des fours étant arrêté ; option si la direction anticipe une baisse nette de la livre) | 0,5 |

**Position en livres (item 2.6-01).** ALBÉRIANE doit payer des livres sans en recevoir : sa position est **courte** et ouverte, et elle craint la **hausse** de la livre.

| | 30/06/2027 | 15/03/2028 | Total |
|---|---:|---:|---:|
| Encaissements en livres | — | — | — |
| Décaissements en livres | 1 720 000 | 6 880 000 | 8 600 000 |
| **Position (GBP)** | **− 1 720 000** | **− 6 880 000** | **− 8 600 000** |
| **Contre-valeur au comptant (0,8600)** | **− 2 000 000 €** | **− 8 000 000 €** | **− 10 000 000 €** |

Une hausse de 5 % de la livre porte le cours à 0,8600 / 1,05 = **0,8190** GBP pour 1 EUR : la contre-valeur de la position devient 8 600 000 / 0,8190 = 10 500 000 €, soit **500 000 €** de plus à payer. L'acompte du 30 juin, payable dans seize jours, sera réglé au comptant ; l'enjeu porte sur le solde de 6 880 000 GBP du 15 mars 2028. Le groupe n'a aucune recette en livres : la compensation des flux est impossible.

**Cours à terme (item 2.6-02).** Par la parité des taux d'intérêt, le cours à terme est celui qui rend équivalents un placement en euros et un placement en livres sur 275 jours :
F = 0,8600 × (1 + 3,80 % × 275 / 360) / (1 + 2,40 % × 275 / 360) = 0,8600 × 1,029028 / 1,018333 = **0,8690**.
Les points de swap sont de (0,8690 − 0,8600) × 10 000 = **+ 90** : un euro achète plus de livres à terme qu'au comptant, l'euro cote en **report** et la livre en **déport**, car le taux de la livre est supérieur à celui de l'euro. L'achat à terme de 6 880 000 GBP coûte 6 880 000 / 0,8690 = **7 917 146 €**, soit 82 854 € de moins que la contre-valeur au comptant du jour : le différentiel de taux joue en faveur de l'importateur.

**Possibilités internes (items 2.6-03 et 2.6-04).**

| Possibilité | Nature | Effet sur la position | Montant en euros |
|---|---|---|---:|
| Paiement anticipé du solde, escompte de 1,00 % | termaillage (avance du règlement) | supprimée (achat de 6 811 200 GBP au comptant aujourd'hui) | **7 920 000** payés aujourd'hui ; **8 065 200** en valeur au 15/03/2028 (placement à 2,40 %) ; 8 186 200 s'il faut emprunter à 4,40 % |
| Facturation du solde en euros | choix de la monnaie de facturation | supprimée, risque transféré au fabricant | **8 100 000** (cours implicite 0,8494) |
| Clause de partage | indexation partielle, partage du risque | réduite de moitié | **8 195 122** à 0,8200 ; **7 822 222** à 0,9000 |
| Achat à terme (pour comparaison) | couverture externe | fermée | **7 917 146** |

Le paiement anticipé supprime le risque et procure un escompte de 68 800 GBP, mais il consomme aujourd'hui 7,92 M€ que le groupe n'a pas (solde de 3,00 M€, besoin de l'été) ; même placée à 2,40 %, cette somme vaudrait 8 065 200 € au 15 mars 2028, soit plus que l'achat à terme : l'escompte de 1,00 % ne compense pas le report de l'euro et le coût de l'argent. La facturation en euros transfère le risque à BRAXFORD, qui le fait payer : 8 100 000 € correspondent à un cours de 0,8494, moins favorable que le cours à terme (182 854 € de plus). La clause de partage ne coûte rien et divise le risque par deux, mais laisse la moitié de la position ouverte : ALBÉRIANE paierait entre 7 822 222 € et 8 195 122 € selon le cours. Les techniques internes, gratuites en apparence, ont donc ici un coût ou un risque résiduel supérieur à l'achat à terme.

**Option d'achat de livres et comparaison (items 2.6-05 et 2.6-06).** Prime : 1,50 % × 6 880 000 / 0,8600 = **120 000 €**, payée aujourd'hui. Le prix d'exercice étant égal au cours du jour (option à la monnaie), la valeur intrinsèque est nulle et la prime n'est que valeur temps.

| Cours au 15/03/2028 | 0,8200 (hausse de la livre) | 0,9000 (baisse de la livre) |
|---|---:|---:|
| Sans couverture : 6 880 000 / cours | 8 390 244 | 7 644 444 |
| Option : exercice ? | oui (0,8200 < 0,8600) | non |
| Option : montant payé + prime | 6 880 000 / 0,86 + 120 000 = **8 120 000** | 7 644 444 + 120 000 = **7 764 444** |
| Achat à terme (0,8690) | **7 917 146** | **7 917 146** |
| Écart option − terme | + 202 854 | − 152 702 |

L'option plafonne le coût du solde à **8 120 000 €** et laisse profiter d'une baisse de la livre ; l'achat à terme fixe le coût à **7 917 146 €**, sans prime, mais renonce à la baisse. L'option devient préférable si la livre baisse au-delà d'un cours de 6 880 000 / (7 917 146 − 120 000) = **0,8824**, soit une baisse de la livre d'environ 2,5 % par rapport au cours du jour. Le budget des fours étant arrêté et la trésorerie tendue jusqu'à l'automne, l'**achat à terme** paraît le plus adapté : il est gratuit, certain et favorisé par le report de l'euro (le coût est même inférieur à la contre-valeur du jour). L'option se justifie seulement si la direction anticipe une baisse nette de la livre et accepte de payer 120 000 € dès aujourd'hui. Une combinaison est possible (clause de partage négociée avec BRAXFORD, puis achat à terme de la moitié restante).

**Réponses tolérées** : position présentée à la seule échéance du solde, si l'acompte est mentionné ; cours à terme non arrondi (montant de 7 916 858 €) ; valeur au 15/03/2028 du paiement anticipé omise si l'indisponibilité de la trésorerie est discutée ; prime capitalisée au taux de l'euro, si l'hypothèse est écrite ; recommandation de l'option ou d'une combinaison, si le coût, l'anticipation et la trésorerie sont discutés.

**Erreurs fréquentes**
- Qualifier de longue la position d'un importateur, ou confondre hausse du cours et hausse de la livre en cotation au certain.
- Inverser les taux dans la parité (diviser par le taux de la livre).
- Oublier la prime dans le coût avec l'option, ou exercer l'option quand le cours du marché est plus favorable que le prix d'exercice.
- Présenter les techniques internes comme gratuites sans en chiffrer l'effet.

**Références** : F07 § 3.1 (cotation, position), § 3.2 (techniques internes), § 3.3 (parité des taux, options de change, grille de choix) [S] ; F01 § 7 [S] ; programme 6.3.a à 6.3.d, guide p. 79 [V].

---

### 2.7 Messagerie compromise et virement détourné (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 2.7-01 | Mécanisme : messagerie du fournisseur piratée, échanges suivis, faux courriel crédible (adresse réelle, en-tête, contexte du contrat, prétexte d'audit), changement des coordonnées bancaires vers un pays tiers ; défaillances : aucun contre-appel, validation par une seule personne jusqu'à 2,50 M€, procédure limitée aux nouveaux fournisseurs, compte dans un autre pays non questionné ; perte avant impôt : **0,56 M€** (fonds bloqués récupérés et assurance), **1,56 M€** (récupération sans assurance), **1,06 M€** (assurance sans récupération), **2,06 M€** au pire (4,68 % de l'EBITDA de 2026, non exigé) ; 4,00 M€ décaissés pour un acompte de 2,00 M€ | 0,5 |
| 2.7-02 | Rappel des fonds et limites : demande immédiate par la banque à la banque du bénéficiaire, plainte, fonds blocables seulement s'ils sont encore sur le compte (430 000 GBP sur 1 720 000), délais de deux à six mois, accord du titulaire ou décision d'une juridiction étrangère, chances très faibles pour le reste ; acteurs publics à saisir (plainte auprès des services de police ou de gendarmerie spécialisés, assistance de Cybermalveillance.gouv.fr) ; assurance incertaine faute de contre-appel ; prévention : contre-appel systématique à un numéro connu, double validation, fichier des coordonnées sécurisé, alerte sur tout changement de pays, sensibilisation, clauses avec les fournisseurs | 0,5 |

**Mécanisme et défaillances (item 2.7-01).** La fraude n'a pas visé le système d'information d'ALBÉRIANE mais celui de son fournisseur : les fraudeurs, maîtres de la messagerie de BRAXFORD, ont suivi les échanges sur le contrat et envoyé, au bon moment, un courriel crédible (adresse réelle du commercial, lettre à en-tête, prétexte d'un « audit de ses banques ») demandant de payer l'acompte sur un nouveau compte ouvert dans un pays tiers. C'est une fraude au faux fournisseur appuyée sur une messagerie compromise : la technique est simple, l'efficacité vient de l'usurpation d'un canal de confiance. Le contrôle interne a échoué à plusieurs niveaux : aucun contre-appel à un numéro déjà connu, la procédure ne le prévoyant que pour un nouveau fournisseur ; validation d'un virement de 2,00 M€ par une seule personne ; aucun signal d'alerte sur un compte situé hors du pays du fournisseur et sur une demande de changement juste avant une échéance importante.

**Chiffrage de la perte (M€, avant impôt).**

| | Fonds bloqués récupérés (0,50) | Aucune récupération |
|---|---:|---:|
| Assureur qui indemnise (franchise 0,10, plafond 1,00 : indemnité 1,00) | 2,00 − 0,50 + 0,06 − 1,00 = **0,56** (1,27 % de l'EBITDA) | 2,00 + 0,06 − 1,00 = **1,06** (2,41 %) |
| Assureur qui refuse | 2,00 − 0,50 + 0,06 = **1,56** (3,55 %) | 2,00 + 0,06 = **2,06** (4,68 %) |

La perte, de 0,56 M€ à 2,06 M€, pèse sur l'EBITDA de l'exercice 2027 ; elle ne menace pas la solvabilité, mais elle arrive au pire moment pour la trésorerie : l'acompte est payé deux fois (4,00 M€ décaissés pour 2,00 M€ d'acompte), ce qui contribue au besoin de l'été 2027 (question 2.4). L'assurance est incertaine : le contrat exige la vérification par appel des changements de coordonnées, qui n'a pas eu lieu.

**Rappel des fonds, limites et prévention (item 2.7-02).** La seule chance de récupérer les fonds est d'agir dans les heures qui suivent : la Banque VALCRESSE a demandé le rappel des fonds dès la découverte, le 3 juin, mais le virement datait du 1er juin et les fraudeurs avaient déjà transféré l'essentiel des sommes le 2 juin vers d'autres pays. Seules 430 000 GBP (500 000 €) restent bloquées ; leur restitution demande de deux à six mois et dépend de l'accord du titulaire du compte ou d'une juridiction étrangère ; le reste est probablement perdu. Le dépôt de plainte permet l'enquête par les services spécialisés de lutte contre la cybercriminalité et la coopération entre banques ; ALBÉRIANE peut aussi s'appuyer sur l'assistance de Cybermalveillance.gouv.fr. Ces démarches sont des faits d'énoncé : leur procédure n'est pas attendue.

La prévention relève de la direction financière et de la gouvernance :
- **procédure de paiement** : contre-appel systématique, à un numéro déjà connu et non à celui du courriel, pour tout changement de coordonnées bancaires, quel que soit le fournisseur ; double validation des virements importants ; délai de carence avant le premier paiement sur de nouvelles coordonnées ; alerte sur les comptes situés hors du pays du fournisseur ;
- **outils** : fichier des coordonnées des fournisseurs protégé et modifiable par une personne distincte de celle qui paie ; services bancaires de vérification du bénéficiaire ;
- **personnes** : sensibilisation des équipes comptables à l'ingénierie sociale, culture du doute face à l'urgence et au changement ;
- **relations avec les fournisseurs** : clause contractuelle fixant les coordonnées et leur procédure de modification, information de BRAXFORD sur le piratage de sa messagerie ;
- **assurance** : respecter les conditions du contrat, sans lesquelles l'indemnisation est refusée ; intégrer le risque de fraude externe à la cartographie des risques présentée au président.

**Réponses tolérées** : perte présentée en euros ou en livres ; analyse limitée à deux cas (meilleur et pire), si les hypothèses sont écrites ; acteurs institutionnels cités autrement (ANSSI pour la sécurité des systèmes d'information, services de police ou de gendarmerie spécialisés), sans exigence de détail ; mention de l'impôt (la perte est déductible), non exigée.

**Erreurs fréquentes**
- Développer une analyse juridique de la responsabilité de BRAXFORD ou de la banque, hors sujet en UE 2.
- Proposer des solutions informatiques détaillées au lieu de mesures de contrôle et de gouvernance (approche non technique attendue).
- Oublier que l'acompte reste dû au fournisseur et doit être payé une seconde fois.

**Références** : F09 § 4.1 (fraude externe, faux fournisseur), § 5.1 (menaces, chiffrage), § 5.2 (acteurs institutionnels, rappel des fonds) et § 5.3 (contre-appel, double validation, assurance) [S, décret ANSSI [V]] ; programme 2.2.e, guide p. 63 [V].
