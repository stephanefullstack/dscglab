# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 89 — Dossier 2 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F02 coût du capital, F06 marchés, finance comportementale et fintech, F07 risques de taux et de change, F09 éthique, conformité et cybersécurité, F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (VAN et TRI du remplacement, VAN sans désinvestissement ; position de change par trimestre, contre-valeur et effet d'une baisse de l'euro de 5 % ; cours à terme à 92 et à 275 jours ; tunnel à prime nulle dans trois scénarios ; swap payeur de taux fixe dans trois scénarios ; valeur, duration et sensibilité du prêt de 2022 ; barème, liste noire, hors-programme ; construction des flux, adossement, écarts entre couvertures, exposition du prêt, remboursement anticipé et coûts des intermédiaires vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un flux courant erroné à la question 2.1, repris dans la VAN sans désinvestissement, ou un cours à terme erroné à la question 2.2, repris dans le coût de l'acompte).

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Flux du remplacement, VAN, VAN sans revente ni grande visite évitée, création de valeur, conditions de la confirmation | `7.1.a` Évaluer et classer des projets en milieu certain ; `7.1.c` Déterminer la création de valeur à travers la décision d'investissement ou de désinvestissement | 3,5 |
| 2.2 Position de change par trimestre, sens, contre-valeur, baisse de l'euro de 5 % ; cours à terme de l'acompte, report de l'euro | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) | 3 |
| 2.3 Tunnel à prime nulle comparé au terme et à l'absence de couverture, recommandation ; techniques internes et limites | `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) ; `6.3.c` Maîtriser les techniques internes et les garanties externes | 3 |
| 2.4 Exposition du prêt à taux variable, swap payeur de taux fixe dans trois scénarios, part à couvrir | `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux | 2,5 |
| 2.5 Valeur, duration et sensibilité du prêt à taux fixe de 2022, remboursement anticipé ; swap de gré à gré comparé aux instruments d'un marché organisé | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 3 |
| 2.6 Coûts des intermédiaires, algorithmes, nouveaux acteurs, gains et risques, recommandation | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 2 |
| **Total** | | **17** |

Répartition par sous-partie : 7.1 : 3,5 points (7.1.a 2, 7.1.c 1,5) ; 6.3 : 6 points (6.3.a 1,5, 6.3.b 1,5, 6.3.c 1, 6.3.d 2) ; 6.2 : 5,5 points (6.2.a 1,5, 6.2.b 2,5, 6.2.c 1,5) ; 5.4 : 2 points (5.4.a 1, 5.4.b 1). Part du calcul : environ 8 points (2.1-01 à 2.1-03, 2.2-01, 2.2-03 à 2.2-05, 2.3-01 à 2.3-03, 2.4-01, 2.4-03, 2.5-01, 2.5-02, 2.6-01). Part de l'analyse : environ 9 points. Les questions 2.4 à 2.6 se traitent sans les résultats des questions 2.1 à 2.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 2.1 VAN du remplacement des deux appareils et apport du désinvestissement (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Prix au cours de 1,1250 : 54,00 / 1,1250 = **48,00 M€** ; revente 9,00 / 1,1250 = **8,00 M€**, plus-value égale au prix (valeur nette comptable nulle), revente nette d'impôt **6,00 M€** ; flux de la date 0 : − 48,00 + 6,00 = **− 42,00 M€** | 0,5 |
| 2.1-02 | Amortissement 48,00 / 20 = **2,40 M€** ; résultat supplémentaire 4,80 − 2,40 = 2,40 M€, impôt 0,60 M€ ; flux courant 1,80 + 2,40 = **4,20 M€** ; année 1 : 4,20 + 3,20 × 0,75 = **6,60 M€** ; année 10 : 4,20 + valeur nette comptable 48,00 − 10 × 2,40 = 24,00 → **28,20 M€** | 0,5 |
| 2.1-03 | VAN à 7,00 % = 4,20 × 7,0236 + 2,40 / 1,07 + 24,00 × 1,07^−10 − 42,00 = 29,50 + 2,24 + 12,20 − 42,00 = **1,94 M€** | 0,5 |
| 2.1-04 | Lecture : le remplacement crée de la valeur au CMPC de la flotte, mais faiblement (VAN de 1,94 M€ pour 42,00 M€ engagés, indice de profitabilité 1,05, TRI 7,80 % contre 7,00 %) ; un taux de flux d'exploitation est un CMPC, le financement est étudié à part ; le résultat dépend du cours : le prix est en dollars, les gains en euros | 0,5 |
| 2.1-05 | VAN sans revente des anciens appareils ni grande visite évitée : − 48,00 + 29,50 + 12,20 = **− 6,30 M€** ; apport du désinvestissement **8,24 M€** (revente nette 6,00 + grande visite évitée 2,24) : sans lui, le remplacement détruirait de la valeur | 0,5 |
| 2.1-06 | Arbitrage conserver ou vendre : conserver les anciens appareils, c'est renoncer à 8,00 M€ de prix de vente aujourd'hui et payer une grande visite de 3,20 M€ pour des appareils retirés sans valeur dans dix ans ; la revente aujourd'hui est la meilleure utilisation d'actifs dont la valeur décroît ; l'offre ferme de BRANDOVIK expire le 30 juin | 0,5 |
| 2.1-07 | Conditions de la confirmation : couvrir le prix, payé en dollars alors que les gains sont en euros (par exemple, non exigé : la VAN s'annule vers 1,0456 et n'est plus que de 0,48 M€ à 1,0640) ; sécuriser la revente (offre ferme acceptée avant le 30 juin, paiement à la sortie de chaque appareil) ; vérifier les gains de places supplémentaires, l'hypothèse la plus fragile (2,60 M€ sur 4,80 M€) ; réponse argumentée à M. HALDERIJK | 0,5 |

**Flux nets du remplacement (items 2.1-01 et 2.1-02, M€).** Les flux sont différentiels : ce que le groupe gagne ou évite en remplaçant les deux appareils, par rapport à leur conservation.

| M€ | Date 0 | Année 1 | Années 2 à 9 (chacune) | Année 10 |
|---|---:|---:|---:|---:|
| Prix des appareils neufs (54,00 M USD / 1,1250) | − 48,00 | | | |
| Revente des anciens appareils (9,00 M USD / 1,1250), nette de l'impôt sur la plus-value (8,00 × 25 %) | + 6,00 | | | |
| EBITDA supplémentaire (1,30 + 0,90 + 2,60) | | 4,80 | 4,80 | 4,80 |
| − amortissements (48,00 / 20) | | − 2,40 | − 2,40 | − 2,40 |
| = résultat supplémentaire | | 2,40 | 2,40 | 2,40 |
| − impôt (25 %) | | − 0,60 | − 0,60 | − 0,60 |
| + amortissements | | + 2,40 | + 2,40 | + 2,40 |
| Grande visite évitée, nette d'impôt (3,20 × 0,75) | | + 2,40 | | |
| Valeur des appareils neufs (valeur nette comptable 48,00 − 24,00, sans impôt) | | | | + 24,00 |
| **Flux net** | **− 42,00** | **6,60** | **4,20** | **28,20** |

**VAN (item 2.1-03).** Facteur d'annuité sur dix ans à 7,00 % : (1 − 1,07^−10) / 0,07 = **7,0236** ; 1,07^−10 = 0,5083.
- Flux courants : 4,20 × 7,0236 = 29,50 M€ ;
- grande visite évitée : 2,40 / 1,07 = 2,24 M€ ;
- valeur des appareils neufs en année 10 : 24,00 × 0,5083 = 12,20 M€ ;
- VAN = 29,50 + 2,24 + 12,20 − 42,00 = **1,94 M€** (1,9424). TRI : **7,80 %**.

**VAN sans désinvestissement (item 2.1-05).** Sans la revente et sans la grande visite évitée, le flux de la date 0 serait de − 48,00 M€ et celui de l'année 1 de 4,20 M€ : VAN = 29,50 + 12,20 − 48,00 = **− 6,30 M€**. Le désinvestissement apporte 6,00 + 2,24 = **8,24 M€** de valeur actuelle, plus que la VAN finale.

**Création de valeur et conditions (items 2.1-04 à 2.1-07).** Au CMPC de 7,00 %, le remplacement crée 1,94 M€ de valeur : les économies, les places supplémentaires et la valeur des appareils neufs en année 10 rémunèrent les 42,00 M€ engagés au-delà de ce qu'exigent ensemble les actionnaires et les prêteurs. Le taux est un CMPC parce que les flux sont des flux d'exploitation avant financement ; le prêt de la Banque SERVIGNAC et sa couverture sont étudiés à part (séparation des décisions d'investissement et de financement, au sens de Modigliani et Miller). La marge de sécurité est mince : l'indice de profitabilité n'est que de 1,05 et le TRI dépasse le taux exigé de 0,80 point.

Le remplacement n'est créateur de valeur que parce qu'il s'accompagne d'un désinvestissement. Garder les deux anciens appareils, c'est conserver un actif qui vaut 8,00 M€ aujourd'hui, qui imposerait une grande visite de 3,20 M€ l'an prochain et qui ne vaudra plus rien dans dix ans : la vente maintenant transforme une valeur qui décroît en trésorerie. C'est la réponse à M. HALDERIJK : « nos vieux appareils volent encore », mais leur conservation a un coût d'opportunité. L'offre de BRANDOVIK expirant le 30 juin, le désinvestissement et l'investissement sont liés : on ne peut évaluer l'un sans l'autre.

La VAN dépend du cours : le prix est payé en dollars, les gains sont en euros. Au cours au comptant de 1,1200, la VAN serait de 1,83 M€ ; après une baisse de l'euro de 5 % (1,0640), de 0,48 M€ ; elle s'annule vers **1,0456**. Il faut donc couvrir le prix (questions 2.2 et 2.3). Recommandation : confirmer la commande le 28 juin, à condition d'accepter l'offre ferme de BRANDOVIK, de couvrir les acomptes et les soldes, et de faire vérifier l'hypothèse de recettes des places supplémentaires (2,60 M€ par an, soit plus de la moitié du gain), qui suppose que la demande remplisse les 48 places offertes en plus.

**Réponses tolérées** : VAN de 1,94 à 1,95 M€ selon les arrondis des facteurs ; flux actualisés année par année au lieu du facteur d'annuité ; TRI de 7,8 % par interpolation entre 7 % et 8 % ; VAN sans désinvestissement calculée en retranchant 8,24 M€ de la VAN ; valeur des appareils en année 10 nette d'un impôt nul, si le candidat l'écrit ; VAN au cours de 1,0640 ou cours de VAN nulle non exigés (bonification non prévue, mais l'argument qualitatif sur le cours est attendu à l'item 2.1-07).

**Erreurs fréquentes**
- Oublier l'impôt sur la plus-value de revente ou sur la grande visite évitée, ou compter la grande visite chaque année (`JUR-T04`).
- Actualiser au taux du prêt de la Banque SERVIGNAC ou retrancher ses intérêts des flux : le financement est évalué à part (`JUR-T14`).
- Convertir le prix au cours au comptant de 1,1200 au lieu du cours couvert donné de 1,1250 (accepté avec 0,25 point au plus sur l'item 2.1-01 si les calculs suivants sont cohérents).
- Ne pas présenter les flux en tableau (`JUR-T07`) ; ne pas relier la conclusion à l'offre de BRANDOVIK et au cours du dollar (`JUR-T13`).

**Références** : F01 § 4 (VAN, TRI, construction des flux) et § 8 (arrondis) [S] ; programme 7.1.a et 7.1.c, guide p. 80-81 (critères en milieu certain ; arbitrage conserver ou vendre, flux évités, valeur de cession ; lecture de la VAN comme création de valeur) [V] ; F02 § 5 (CMPC, taux d'actualisation de flux d'exploitation) [S] ; F10 (Modigliani et Miller) [V programme 4.1 ; S].

---

### 2.2 Position de change, terme de l'acompte et report de l'euro (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Positions trimestrielles (k USD) : **− 5 000 ; − 3 200 ; − 24 550 ; − 4 725 ; − 4 125 ; − 20 300** ; total **− 61 900 k USD** (encaissements 15 500, décaissements 77 400) | 0,5 |
| 2.2-02 | Position **courte** à chaque échéance et **ouverte** (aucune couverture) ; risque : une **hausse du dollar** (baisse de l'euro, baisse du cours au certain) renchérit les paiements ; risque de transaction concentré sur T1 et T4 2028 (soldes des appareils) | 0,5 |
| 2.2-03 | Contre-valeur au comptant : − 61 900 / 1,1200 = **− 55 268 k€** ; baisse de l'euro de 5 % : cours 1,1200 × 0,95 = **1,0640**, contre-valeur − 58 177 k€, effet **− 2 909 k€** | 0,5 |
| 2.2-04 | Cours à terme à 92 jours : 1,1200 × (1 + 4,00 % × 92 / 360) / (1 + 2,65 % × 92 / 360) = **1,1238** ; points de terme **+ 38** | 0,5 |
| 2.2-05 | Coût de l'acompte acheté à terme : 2 700 000 / 1,1238 = **2 402 563 €**, contre 2 700 000 / 1,1200 = 2 410 714 € au comptant du jour, soit 8 151 € de moins | 0,5 |
| 2.2-06 | F > S : l'**euro est en report** (le dollar en déport) parce que le taux du dollar (4,00 %) dépasse celui de l'euro (2,65 %) ; parité des taux : celui qui achète des dollars à terme renonce au placement en dollars mieux rémunéré, d'où un cours plus favorable à l'acheteur de dollars ; le cours à terme n'est pas une prévision du cours futur | 0,5 |

**Position de change (items 2.2-01 à 2.2-03).**

| k USD | T3 2027 | T4 2027 | T1 2028 | T2 2028 | T3 2028 | T4 2028 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Encaissements (vols affrétés, revente) | 1 600 | 700 | 5 000 | 1 200 | 1 800 | 5 200 | 15 500 |
| Décaissements (acomptes, soldes, loyers, moteurs) | 6 600 | 3 900 | 29 550 | 5 925 | 5 925 | 25 500 | 77 400 |
| **Position** | **− 5 000** | **− 3 200** | **− 24 550** | **− 4 725** | **− 4 125** | **− 20 300** | **− 61 900** |
| Contre-valeur au comptant de 1,1200 (k€) | − 4 464 | − 2 857 | − 21 920 | − 4 219 | − 3 683 | − 18 125 | − 55 268 |

LORNAVIA est **courte** en dollars à chaque échéance : ses paiements dépassent ses recettes. La position est **ouverte** : aucun paiement n'est couvert aujourd'hui (achats au comptant le jour du paiement). Elle craint une hausse du dollar, c'est-à-dire, en cotation au certain, une baisse du cours EUR/USD. Une baisse de l'euro de 5 % porte le cours à 1,0640 : la contre-valeur de la position atteint 61 900 / 1,0640 = 58 177 k€, soit **2 909 k€** de plus, l'équivalent de 75 % du résultat net consolidé de 2026 (3,90 M€). L'essentiel du risque tient aux deux soldes (44 550 k USD sur 77 400 k USD de paiements) : sans les appareils, la position ne serait que de − 16 900 k USD (loyers et moteurs moins vols affrétés).

**Cours à terme de l'acompte (items 2.2-04 à 2.2-06).** 4,00 % × 92 / 360 = 1,0222 % ; 2,65 % × 92 / 360 = 0,6772 % ; F = 1,1200 × 1,010222 / 1,006772 = **1,1238**, soit **38 points** de report. L'acompte de 2 700 000 USD coûtera **2 402 563 €**, quel que soit le cours du 30 septembre. Le terme est ici moins cher que le comptant du jour (8 151 € d'écart) : ce n'est pas un gain de change, c'est le différentiel de taux (la banque achète les dollars au comptant, les place à 4,00 % et se finance en euros à 2,65 % pendant 92 jours). Le cours à terme résulte d'un arbitrage entre les taux ; dans un marché efficient au sens de Fama (1970), il ne révèle aucune anticipation exploitable du cours futur.

**Réponses tolérées** : position présentée par semestre si les totaux sont justes (0,25 point au plus sur l'item 2.2-01) ; positions et contre-valeurs en M USD et M€ ; effet de la baisse de l'euro calculé à 1,12 / 1,05 = 1,0667 (effet − 2 763 k€) si l'hypothèse est écrite (0,25 point au plus sur l'item 2.2-03) ; vocabulaire « le dollar est en déport » ; coût de l'acompte calculé avec le cours non arrondi (2 402 481 €).

**Erreurs fréquentes**
- Qualifier la position de longue au motif que LORNAVIA « achète des dollars », ou inverser le sens du risque en cotation au certain.
- Additionner les encaissements et les décaissements au lieu de les compenser, ou oublier la revente des anciens appareils.
- Inverser les taux dans la formule de parité (F = 1,1162) ou lire le report comme une prévision d'appréciation de l'euro (`JUR-T14`).
- Ne pas citer les chiffres du cas dans le commentaire du risque (`JUR-T13`).

**Références** : F07 § 3.1 (position de change, cotation au certain, sens du risque) et § 3.3 (cours à terme par la parité des taux, report et déport) [S] ; programme 6.3.a et 6.3.b, guide p. 78-79 (mesurer l'exposition à partir de flux en devises, qualifier la position ; cours comptant, cours à terme, report et déport) [V] ; F10 (Fama, 1970) [V programme 5.1 ; S].

---

### 2.3 Tunnel à prime nulle, terme ou absence de couverture ; techniques internes (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Mécanisme : achat d'un call USD à **1,0900** (cours garanti en cas de hausse du dollar) et vente d'un put USD à **1,1700** (gain abandonné au-delà) ; primes égales de 1,30 % × 22 950 000 = 298 350 USD, soit **266 384 €** chacune, prime nette nulle ; coût maximal 22 950 000 / 1,0900 = **21 055 046 €**, coût minimal 22 950 000 / 1,1700 = **19 615 385 €** | 0,5 |
| 2.3-02 | Coûts par scénario avec le tunnel : A (1,0500) call exercé, **21 055 046 €** ; B (1,1400) aucune option exercée, **20 131 579 €** ; C (1,2000) put exercé par la banque, **19 615 385 €** | 0,5 |
| 2.3-03 | Comparaison : terme 22 950 000 / 1,1305 = **20 300 752 €** dans tous les cas ; sans couverture 21 857 143 € ; 20 131 579 € ; 19 125 000 € ; le tunnel coûte 754 294 € de plus que le terme en A et 685 367 € de moins en C ; il épargne 802 097 € par rapport à l'absence de couverture en A mais prive de 490 385 € de gain en C | 0,5 |
| 2.3-04 | Recommandation argumentée, par exemple le terme pour le solde : montant certain (commande ferme), coût en euros fixé (20,30 M€) et inférieur à la tranche 1 du prêt (20,40 M€), alors que le pire cas du tunnel (21,06 M€) dépasse le financement de 0,66 M€ ; réponse à M. ORLIAGUET : le tunnel n'est pas gratuit, il fait renoncer au gain au-delà de 1,1700 ; le tunnel est défendable pour une partie du solde si la direction accepte un coût incertain dans une fourchette | 0,5 |
| 2.3-05 | Techniques internes : **adossement** (garder sur un compte en dollars les recettes des vols affrétés et de la revente pour payer loyers, moteurs et soldes : 15 500 k USD, soit **20,03 %** des paiements) ; **calendrier des loyers** (déplacer les échéances vers l'été, quand NORVENDALE paie) ; **devise de facturation** : garder le dollar pour NORVENDALE (facturer en euros alourdirait la position courte de 6 500 k USD) | 0,5 |
| 2.3-06 | Limites : les recettes ne couvrent qu'un cinquième des paiements et ne sont pas certaines (vols confirmés trois mois avant) ; décalages de dates ; contrats de location et de maintenance déjà signés ; pouvoir de négociation du voyagiste ; paiement de la revente dépendant du courtier : les techniques internes réduisent le montant à couvrir, elles ne dispensent pas des couvertures de marché | 0,5 |

**Tunnel de l'importateur (items 2.3-01 et 2.3-02).** LORNAVIA achète une option d'achat de dollars au prix d'exercice de 1,0900 : si l'euro tombe sous 1,0900, elle exerce et paie ses dollars à ce cours, ce qui plafonne le coût du solde à **21 055 046 €**. En contrepartie, elle vend à la banque une option de vente de dollars au prix d'exercice de 1,1700 : si l'euro dépasse 1,1700, la banque exerce et LORNAVIA doit acheter ses dollars à 1,1700, ce qui limite son gain au coût de **19 615 385 €**. Entre les deux bornes, aucune option n'est exercée et LORNAVIA achète au comptant. Les deux primes de 266 384 € se compensent : le tunnel est « à prime nulle » parce que LORNAVIA paie la protection en abandonnant une partie du gain possible. Les primes sont données.

| Coût du solde (€) | A – 1,0500 | B – 1,1400 | C – 1,2000 |
|---|---:|---:|---:|
| Sans couverture | 21 857 143 | 20 131 579 | 19 125 000 |
| Achat à terme (1,1305) | 20 300 752 | 20 300 752 | 20 300 752 |
| Tunnel : cours appliqué | 1,0900 (call exercé) | 1,1400 (aucun exercice) | 1,1700 (put exercé par la banque) |
| Tunnel : coût | 21 055 046 | 20 131 579 | 19 615 385 |
| Tunnel − terme | + 754 294 | − 169 173 | − 685 367 |

**Choix de la couverture (items 2.3-03 et 2.3-04).** Le terme fixe le coût à 20 300 752 €, le tunnel le contient entre 19,62 et 21,06 M€, l'absence de couverture le laisse varier de 19,13 à 21,86 M€ dans les scénarios. Le tunnel n'est donc pas gratuit : il coûte 754 294 € de plus que le terme si le dollar s'apprécie, et rapporte au plus 685 367 € de mieux que le terme si le dollar baisse. Le solde est certain (commande ferme), son montant est important et il est financé par une tranche de prêt de 20,40 M€ fixée au cours de 1,1250 : le terme (20,30 M€) tient dans ce financement, alors que le pire cas du tunnel imposerait 0,66 M€ de trésorerie en plus. Le terme est recommandé pour l'essentiel du solde ; le tunnel peut convenir pour une fraction si le comité stratégique accepte un coût incertain dans la fourchette. La phrase de M. ORLIAGUET mélange deux idées : le terme ne « prive » que d'un gain hypothétique, et un tunnel sur « tous les paiements » serait inadapté aux petits paiements récurrents (loyers, moteurs), mieux traités par l'adossement et le terme. Le pire cas du tunnel (1,0900) reste au-dessus du cours qui annule la VAN du remplacement (1,0456).

**Techniques internes (items 2.3-05 et 2.3-06).** Elles ne coûtent rien et réduisent le montant à couvrir :
- **adossement** : ouvrir un compte en dollars et y garder les 6 500 k USD des vols affrétés et les 9 000 k USD de la revente pour payer les loyers, l'entretien et les soldes, au lieu de les vendre au comptant puis de racheter des dollars ; la revente de 4 500 k USD du premier trimestre de 2028 réduit directement le solde à couvrir ;
- **calendrier des loyers** : demander aux loueurs de regrouper les échéances en juillet-août, quand NORVENDALE paie le plus (1 600 et 1 800 k USD au troisième trimestre) ; à défaut, avancer ou retarder les achats de dollars selon les recettes attendues ;
- **devise de facturation** : refuser la demande de NORVENDALE d'être facturée en euros, ou l'accepter contre un prix qui compense le risque : pour un groupe court en dollars, une recette en dollars est une couverture naturelle ; la facturer en euros ferait passer la position hors appareils de − 16 900 à − 23 400 k USD.

Limites : les recettes ne couvrent que 20,03 % des paiements ; elles sont incertaines (programme du voyagiste confirmé trois mois avant) et décalées dans le temps ; les loueurs et le motoriste ont déjà fixé leurs dates ; le voyagiste peut imposer l'euro ; la revente dépend du paiement du courtier. Les techniques internes précèdent donc les couvertures de marché sans les remplacer.

**Réponses tolérées** : recommandation du tunnel si elle est argumentée par la VAN (pire cas au-dessus du cours de VAN nulle) et par l'acceptation d'un coût variable ; couverture mixte (moitié terme, moitié tunnel) ; écarts présentés en valeur absolue avec le sens écrit ; termaillage cité comme technique interne s'il est appliqué aux achats de dollars ; compte en devises présenté comme « netting interne » s'il porte sur les flux de LORNAVIA seule.

**Erreurs fréquentes**
- Inverser les rôles des options pour un importateur (achat d'un put USD), ou appliquer le plafond et le plancher à l'envers en cotation au certain.
- Retrancher ou ajouter une prime alors que la prime nette est nulle, ou présenter le tunnel comme « sans coût » sans parler du gain abandonné.
- Proposer de facturer NORVENDALE en euros pour « supprimer le risque » : cela supprime une recette en dollars et alourdit la position courte.
- Proposer un netting entre sociétés du groupe : seuls les flux de LORNAVIA SAS sont en dollars.

**Références** : F07 § 3.2 (techniques internes : termaillage, choix de la monnaie de facturation, compensation des flux dans la même devise) et § 3.3 (options de change, grille de choix : coût, souplesse, simplicité, risque résiduel) [S] ; programme 6.3.c et 6.3.d, guide p. 79 (stratégie de couverture mobilisant techniques internes et couvertures de marché ; résultat selon le cours à l'échéance, prime donnée) [V].

---

### 2.4 Exposition du prêt à taux variable et swap payeur de taux fixe (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.4-01 | Hausse d'un point de l'Euribor : **396 k€** d'intérêts en plus sur une année pleine (39,60 M€ × 1 %) (commentaire apprécié, non exigé : 297 k€ après impôt, soit 7,6 % du résultat net consolidé de 2026) ; sur toute la durée : capitaux dus au début de chaque année 39,60 + 35,64 + … + 3,96 = 217,80 M€, soit **2 178 k€** | 0,5 |
| 2.4-02 | Mécanisme : LORNAVIA paie 2,85 % et reçoit l'Euribor 3 mois sur un nominal qui suit le capital dû ; seul le différentiel est réglé ; le prêt reste à taux variable, le swap le transforme en taux fixe de 2,85 % + 1,40 % = **4,25 %** ; aucune prime, mais renonciation à une baisse des taux | 0,5 |
| 2.4-03 | Première période de la tranche 1 (20,40 M€, 91 jours) : intérêts **170 170,00 €**, **208 845,00 €**, **268 146,67 €** ; différentiel **− 48 988,33 €** (versé), **− 10 313,33 €** (versé), **+ 48 988,33 €** (reçu) ; coût net **219 158,33 €** dans les trois scénarios | 0,5 |
| 2.4-04 | Taux de revient annuel : **4,25 %** dans les trois scénarios, contre 3,30 %, 4,05 % et 5,20 % sans swap ; le taux fixe du swap (2,85 %) dépasse l'Euribor du jour (2,65 %) : le marché anticipe une légère hausse ; coût d'opportunité si l'Euribor baisse (48 988,33 € versés dans le scénario 1,90 %) | 0,5 |
| 2.4-05 | Conclusion argumentée : swap recommandé sur une large part du prêt (par exemple 70 % à 100 %) : actif long, recettes non indexées sur les taux, résultat net de 3,90 M€ sensible, groupe déjà endetté ; garder une part variable si la direction veut profiter d'une baisse ; un cap (prime à payer) serait l'alternative optionnelle ; le prêt de 2022 est déjà à taux fixe | 0,5 |

**Exposition (item 2.4-01).** Le prêt de 39,60 M€ est entièrement à taux variable. Chaque point d'Euribor coûte 396 k€ par an tant que les deux tranches sont dues en totalité, 297 k€ après impôt, soit 7,6 % du résultat net consolidé de 2026 (3,90 M€). Sur les dix ans, le capital dû au début de chaque année totalise 39,60 × (10 + 9 + … + 1) / 10 = 217,80 M€, et un point de hausse durable coûterait **2 178 k€** d'intérêts.

**Swap sur la première période (items 2.4-02 et 2.4-03).** Nominal 20 400 000 €, 91 jours ; intérêts = 20 400 000 × (Euribor + 1,40 %) × 91 / 360 ; différentiel = 20 400 000 × (Euribor − 2,85 %) × 91 / 360.

| € | Euribor 1,90 % | Euribor 2,65 % | Euribor 3,80 % |
|---|---:|---:|---:|
| Intérêts du prêt (Euribor + 1,40 %) | 170 170,00 | 208 845,00 | 268 146,67 |
| Différentiel du swap (+ reçu, − versé) | − 48 988,33 | − 10 313,33 | + 48 988,33 |
| **Coût net** | **219 158,33** | **219 158,33** | **219 158,33** |
| Taux de revient annuel (coût net / (20 400 000 × 91 / 360)) | 4,25 % | 4,25 % | 4,25 % |
| Taux sans swap | 3,30 % | 4,05 % | 5,20 % |

**Conclusion (items 2.4-04 et 2.4-05).** Le swap fixe le taux de revient à 4,25 % quel que soit l'Euribor : les intérêts annuels sur les 39,60 M€ seraient de 1 683 k€ la première année pleine. Il protège d'une hausse mais fait renoncer à une baisse : à 1,90 %, LORNAVIA verse 48 988,33 € sur le trimestre et paie 4,25 % au lieu de 3,30 %. Le taux fixe de 2,85 %, supérieur à l'Euribor du jour, traduit les anticipations de hausse incorporées dans la courbe des taux. Pour une compagnie dont les recettes ne suivent pas les taux, qui finance des actifs à vingt ans et dont le résultat net est de l'ordre de 4 M€, la priorité est la prévisibilité : couvrir l'essentiel du prêt est cohérent, éventuellement en gardant une part variable. Le cap, qui garderait le bénéfice d'une baisse, imposerait une prime.

**Réponses tolérées** : exposition calculée sur la seule tranche 1 (204 k€ par an) si le candidat l'écrit ; exposition sur la durée calculée tranche par tranche (112,20 + 105,60 = 217,80 M€) ; différentiel présenté du point de vue de la banque avec le sens écrit ; taux de revient obtenu directement (2,85 % + 1,40 %) s'il est vérifié sur un scénario ; toute part couverte argumentée.

**Erreurs fréquentes**
- Inverser le sens du différentiel : le payeur de taux fixe reçoit quand l'Euribor dépasse le taux fixe.
- Oublier la marge de 1,40 %, qui n'est pas couverte, ou calculer en base 365 ou en 3/12 alors que l'annexe impose Exact/360 et 91 jours.
- Croire que le swap modifie le prêt ou fait échanger du capital : seul le différentiel d'intérêts est réglé.
- Conclure que le swap « fait gagner » dans un scénario de hausse sans dire qu'il fait perdre dans un scénario de baisse (`JUR-T13`).

**Références** : F07 § 2.1 (qui craint quoi : emprunteur à taux variable) et § 2.2 (swap de taux : payeur fixe, différentiel, présentation en tableau par scénario) et § 2.4 (grille de choix) [S] ; programme 6.2.b, guide p. 78 (flux d'un swap ; choix selon coût, simplicité, flexibilité, risque résiduel ; paramètres fournis) [V].

---

### 2.5 Valeur de la dette à taux fixe, remboursement anticipé ; gré à gré ou marché organisé (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.5-01 | Valeur actuelle à 4,50 % : 0,216 × 4,3900 + 12,00 × 1,045^−5 = 0,95 + 9,63 = **10,58 M€** (88,15 % du nominal) ; écart avec le capital dû **− 1,42 M€** | 0,5 |
| 2.5-02 | Duration **4,81 ans** ; sensibilité **− 4,61** (une hausse d'un point fait baisser la valeur d'environ 4,61 %, soit 0,49 M€) ; relation inverse : flux fixes actualisés à un taux plus élevé, donc valeur plus faible ; à 1,80 %, la valeur serait égale aux 12,00 M€ | 0,5 |
| 2.5-03 | Remboursement anticipé : décaissement 12,00 × 1,02 = **12,24 M€** pour éteindre une dette qui vaut 10,58 M€, soit une perte de valeur de **1,66 M€** ; intérêts 550,80 k€ par an au lieu de 216 k€ (+ **334,80 k€** avant impôt pendant cinq ans) ; refuser ; le remboursement ne deviendrait intéressant que si les taux baissaient nettement (valeur 12,47 M€ à 1,00 %, au-dessus de 12,24 M€) | 0,5 |
| 2.5-04 | **Standardisation** : contrat à terme de 1 000 000 €, quatre échéances par an, échéances lointaines peu échangées ; nombre de contrats à ajuster à chaque amortissement (par exemple une vingtaine, puis une quarantaine ; calcul non exigé) : couverture approchée, dates différentes (31 mars, 15 décembre), risque de base ; le swap est fait sur mesure (nominal amortissable, mêmes dates, dix ans) | 0,5 |
| 2.5-05 | **Contrepartie et appels de marge** : la chambre de compensation supprime le risque de contrepartie, mais impose un dépôt de garantie (600 € par contrat) et des appels de marge quotidiens qui pèsent sur la trésorerie si les taux baissent ; le swap n'exige aucun dépôt mais expose LORNAVIA au risque de défaut de la Banque SERVIGNAC (et la banque au sien : ligne de crédit) | 0,5 |
| 2.5-06 | **Liquidité et sortie** : les contrats se revendent à tout moment au cours du marché ; le swap ne se dénoue qu'avec la banque, à sa valeur de marché, négative si les taux baissent (même relation inverse qu'en 2.5-01) ; les options sur le contrat protègent en gardant la baisse, contre une prime ; conclusion : le swap convient mieux à un prêt amortissable de dix ans | 0,5 |

**Valeur du prêt de 2022 (items 2.5-01 et 2.5-02, M€).** Intérêts annuels 12,00 × 1,80 % = 0,216 M€.

| Année | 1 | 2 | 3 | 4 | 5 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Flux (intérêts, remboursement) | 0,216 | 0,216 | 0,216 | 0,216 | 12,216 | |
| Flux actualisé à 4,50 % | 0,2067 | 0,1978 | 0,1893 | 0,1811 | 9,8027 | **10,5776** |
| t × flux actualisé | 0,2067 | 0,3956 | 0,5678 | 0,7245 | 49,0137 | 50,9084 |

Valeur **10,58 M€**, soit 88,15 % du capital dû ; duration 50,9084 / 10,5776 = **4,81 ans** ; sensibilité − 4,81 / 1,045 = **− 4,61**. Depuis 2022, les taux de marché sont passés de 1,80 % à 4,50 % : les flux fixes promis par LORNAVIA, actualisés à un taux plus élevé, valent moins. Pour l'emprunteur, cette dette est un actif caché : elle coûte 1,80 % quand le marché exige 4,50 %, et son poids économique est inférieur de 1,42 M€ au capital comptable. La duration, proche de la durée restante parce que le coupon est faible et le remboursement in fine, mesure cette sensibilité : un point de hausse supplémentaire réduirait encore la valeur d'environ 0,49 M€.

**Remboursement anticipé (item 2.5-03).** La Banque SERVIGNAC propose de payer 12,24 M€ (capital et indemnité de 2 %) pour éteindre une dette qui vaut 10,58 M€ au prix du marché : LORNAVIA perdrait **1,66 M€** de valeur. Le nouveau prêt de 12,24 M€ à 4,50 % coûterait 550,80 k€ d'intérêts par an au lieu de 216 k€, soit **334,80 k€** de plus chaque année (251,10 k€ après impôt) pendant cinq ans. « Simplifier la dette » ne justifie pas ce coût ; l'intérêt de la banque (prêter à 4,50 % et devenir le seul prêteur) n'est pas celui de LORNAVIA. Il faut refuser. Le remboursement anticipé ne deviendrait intéressant que si les taux baissaient fortement : à 1,00 %, la dette vaudrait 12,47 M€, plus que les 12,24 M€ à décaisser.

**Swap de gré à gré ou marché organisé (items 2.5-04 à 2.5-06).**

| Critère | Swap de la Banque SERVIGNAC (gré à gré) | Contrats à terme et options sur l'Euribor 3 mois (marché organisé) |
|---|---|---|
| Standardisation | sur mesure : nominal amortissable égal au capital dû, mêmes dates que le prêt, dix ans | nominal de 1 000 000 €, échéances de mars, juin, septembre et décembre ; au-delà de trois ans, peu d'échanges ; nombre de contrats à ajuster à chaque amortissement ; risque de base (dates et nominal différents) |
| Risque de contrepartie | sur la banque (et de la banque sur LORNAVIA, qui consomme une ligne de crédit) | supprimé par la chambre de compensation |
| Trésorerie | aucun versement avant les règlements trimestriels | dépôt de garantie (600 € par contrat) et appels de marge quotidiens, à payer si les taux baissent |
| Liquidité et sortie | dénouement négocié avec la banque à la valeur de marché du swap | position soldée à tout moment au cours du marché ; options : protection avec bénéfice d'une baisse, prime à payer |
| Simplicité | un contrat, adossé au prêt | gestion quotidienne, compétences de marché |

La valeur d'un swap obéit à la relation inverse étudiée plus haut : payeur de taux fixe, LORNAVIA perdrait sur le swap si les taux baissaient, et le dénouer avant terme coûterait cette perte. Pour un prêt amortissable de dix ans, adossé à des actifs, le swap est mieux adapté ; le marché organisé servirait à couvrir une période courte ou à ajuster ponctuellement la couverture.

**Réponses tolérées** : valeur présentée en pourcentage du nominal (88,15 %) ; duration de 4,8 ans et sensibilité de − 4,6 ; sensibilité présentée en valeur absolue si le sens de la variation est écrit ; perte de valeur exprimée par la valeur actuelle du surcoût d'intérêts (334,80 k€ par an pendant cinq ans) ; nombre de contrats calculé sur le seul nominal de la tranche 1 (20 contrats).

**Erreurs fréquentes**
- Actualiser au taux du contrat (1,80 %) et conclure que la dette vaut son capital, ou affirmer qu'une hausse des taux augmente la valeur de la dette (`JUR-T14`).
- Raisonner sur la seule indemnité de 0,24 M€ sans voir la perte du taux de 1,80 %.
- Présenter la sensibilité comme positive ou la confondre avec la duration.
- Affirmer qu'un contrat de marché organisé n'a aucun risque, en oubliant le risque de base et les appels de marge ; détailler des calculs de contrats que la question ne demande pas.

**Références** : F07 § 2.1 (relation inverse, duration, sensibilité) et § 2.4 (grille de choix entre gré à gré et marché organisé : standardisation, appels de marge, liquidité, base, contrepartie) [S] ; programme 6.2.a et 6.2.c, guide p. 78 (relation inverse valeur-taux, duration et sensibilité ; mécanismes des futures de taux et des options sur taux) [V].

---

### 2.6 Plateforme multibanque, prestataire de paiement et algorithmes (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 2.6-01 | Coût des achats de dollars de 2028 : banques 48 000 000 × 0,30 % = **144 000 €** ; DEVIXAL 48 000 000 × 0,08 % + 18 000 = **56 400 €**, gain **87 600 €** ; loyers et moteurs par KAMBRYO : 14 000 000 × 0,15 % + 48 × 2 = **21 096 €**, contre 42 000 € auprès des banques et 11 200 € d'écart sur DEVIXAL | 0,5 |
| 2.6-02 | Algorithmes : DEVIXAL met les banques en concurrence en temps réel, exécute la meilleure cotation, fractionne les gros ordres et garde une trace horodatée (contrôle interne, prévention de la fraude) ; KAMBRYO automatise la décision même de couverture (lecture des factures, achat à terme de 100 %, prévision des recettes par intelligence artificielle) | 0,5 |
| 2.6-03 | Nouveaux acteurs : DEVIXAL est un intermédiaire d'exécution, jamais contrepartie : les banques restent prêteuses et contreparties (lignes de crédit) ; KAMBRYO est un établissement de paiement qui devient contrepartie des achats à terme, en concurrence directe avec les banques ; désintermédiation partielle, baisse des écarts de cours ; risque de dégrader la relation avec la Banque SERVIGNAC, prêteuse et contrepartie du swap | 0,5 |
| 2.6-04 | Risques et recommandation : couverture de prévisions (vols affrétés incertains) et décision de couverture déléguée à une « boîte noire » ; dépôt de 5 % des achats à terme en cours, appels sous 48 heures et dénouement forcé (montant non exigé ; par exemple 390 000 USD pour six mois de loyers et d'entretien, davantage si les factures du constructeur sont couvertes) ; contrepartie jeune et en perte, fonds non déposés en banque ; accès au logiciel comptable (cybersécurité) ; recommandation : DEVIXAL pour l'exécution, décision de couverture gardée par la trésorière dans une politique écrite approuvée par le comité stratégique, pas de couverture automatique par KAMBRYO | 0,5 |

**Coûts (item 2.6-01).** Les écarts de cours sont le prix caché des opérations de change. Sur les 48,00 M€ d'achats de dollars de 2028, les deux banques facturent 144 000 € ; DEVIXAL ramène ce coût à 56 400 €, abonnement compris, soit **87 600 €** d'économie par an. KAMBRYO divise par deux le coût des loyers et de l'entretien des moteurs par rapport aux banques (21 096 € contre 42 000 €), mais reste plus cher que DEVIXAL pour les mêmes flux (11 200 € d'écart, l'abonnement étant déjà payé). Son argument n'est donc pas le prix : c'est l'automatisation.

**Le rôle des algorithmes (item 2.6-02).** Chez DEVIXAL, l'algorithme organise une enchère entre cinq banques : la concurrence en temps réel réduit les écarts de cours, comme l'efficience d'un marché réduit les profits d'arbitrage (Fama, 1970) ; l'horodatage de chaque opération renforce le contrôle interne (traçabilité, séparation entre la demande et la validation, lutte contre la fraude au virement). La décision reste à LORNAVIA. Chez KAMBRYO, l'algorithme décide à la place de la trésorière : il couvre 100 % des factures et ajuste la couverture d'après une prévision des recettes produite par intelligence artificielle, dont LORNAVIA ne connaît pas la méthode.

**Les nouveaux acteurs (item 2.6-03).** DEVIXAL et KAMBRYO sont des entreprises de technologie financière qui prennent une partie du métier des banques. DEVIXAL ne fait qu'exécuter : les banques restent contreparties et prêteuses, elles doivent accorder des lignes de crédit pour les opérations à terme et perdent une partie de leur marge de change, ce qui peut les rendre moins accommodantes sur le reste de la relation (prêt de 39,60 M€, swap). KAMBRYO va plus loin : établissement de paiement, il tient les comptes en devises et devient la contrepartie des achats à terme, un rôle jusqu'ici bancaire.

**Risques et recommandation (item 2.6-04).**
- **Risque de couverture** : couvrir automatiquement des prévisions conduit à surcouvrir si un vol affrété est annulé ; la politique de couverture (part couverte, instruments, choix du terme ou du tunnel) relève de la direction et du comité stratégique, pas d'un paramètre de logiciel. La phrase de Mme BELTRANNE (« je n'aurai plus à décider ») illustre l'excès de confiance dans l'automatisation et un problème d'agence (Jensen et Meckling, 1976) : la délégation à un prestataire dont les intérêts (volume d'opérations) ne sont pas ceux de LORNAVIA.
- **Risque de liquidité** : le dépôt de 5 % immobiliserait, par exemple, sur six mois de loyers et d'entretien (2 × 3 900 k USD), 390 000 USD (348 214 €) ; comme l'algorithme lit toutes les factures en dollars, il couvrirait aussi les soldes des appareils : pour le seul solde de 22 950 k USD du premier trimestre de 2028, le dépôt serait d'environ 1,15 M USD, un argument de plus contre la couverture automatique ; si le dollar baisse de plus de 3 %, un dépôt complémentaire est exigé sous 48 heures, faute de quoi les contrats sont dénoués : la couverture disparaît au pire moment.
- **Risque de contrepartie** : KAMBRYO, créée en 2022 et en perte, serait la contrepartie de contrats de plusieurs millions de dollars ; les fonds conservés chez elle ne sont pas des dépôts bancaires.
- **Risques opérationnels** : accès au logiciel comptable par une connexion externe (cybersécurité, fraude), dépendance à un prestataire.

Recommandation à Mme BELTRANNE : adopter DEVIXAL pour exécuter les achats au comptant et à terme auprès des banques du groupe (gain de 87 600 € par an, traçabilité), en gardant la décision de couverture dans une politique écrite, approuvée par le comité stratégique et appliquée par la trésorière ; ne pas confier la couverture automatique à KAMBRYO ; son compte en dollars n'apporte rien que la Banque SERVIGNAC ou la Banque VELORIAC ne puissent offrir pour l'adossement.

**Réponses tolérées** : choix de KAMBRYO pour les seuls paiements courants, sans couverture automatique, si le candidat compare son coût à celui de DEVIXAL ; coût de DEVIXAL sur les seuls 14,00 M€ (11 200 € + 18 000 € = 29 200 €) si l'abonnement est discuté ; tout argument fondé sur l'efficience, l'asymétrie d'information ou la finance comportementale relié au cas.

**Erreurs fréquentes**
- Présenter les fintechs comme sans risque ou, à l'inverse, les rejeter sans comparer les coûts (`JUR-M02`).
- Confondre la plateforme d'exécution, qui n'est pas contrepartie, et le prestataire qui conclut lui-même les achats à terme.
- Ignorer les appels de dépôt et le dénouement forcé de KAMBRYO, ou la question de la protection des fonds.
- Développer la technique informatique au lieu de l'analyse financière (`JUR-T13`).

**Références** : F06 § 6 (fintechs, IA en finance, plateformes : principes, rôle, avantages, risques) et § 4.2 (biais, excès de confiance) [S] ; F10 (Fama, 1970 ; Jensen et Meckling, 1976) [V programme 5.1 et 2.1 ; S] ; F09 § 5.3 (cybersécurité vue par le directeur financier) [S] ; programme 5.4.a et 5.4.b, guide p. 51 (innovations financières, numérique, IA, fintechs) [V] ; synthèse du jury `JUR-M02` [V].
