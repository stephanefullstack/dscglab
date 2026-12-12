# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 108 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F06 marchés financiers, efficience et innovations, F07 risques de taux et de change et trésorerie de groupe, F09 éthique, conformité et cybersécurité, F10 auteurs et théories, fiche commune Sapin II, LCB-FT et MiCA, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (positions nettes, flux et virements de la compensation multilatérale ; position en dollars, contre-valeur et baisse de 5 % ; cours à terme et vente à terme ; avance en devises ; perte brute, marge perdue, indemnité, perte nette et trésorerie de la fraude ; coût actuariel du prêt public, du prêt couvert et de l'avance remboursable ; swap dans trois scénarios ; barème, liste noire, hors-programme ; coûts des règlements, règlement anticipé de la facture interne, rapports de la fraude, variations du cours, avantage de l'avance et coût moyen, sensibilité au taux vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple un cours à terme erroné repris dans la comparaison des couvertures de la question 3.2, ou un coût après impôt erroné repris dans le coût moyen de la question 3.6).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Compensation multilatérale : positions nettes, règlements, flux, virements et coûts avant et après, économie nette ; conditions et limites | `6.1.a` Appliquer les mécanismes de centralisation de trésorerie | 2,5 |
| 3.2 Position en dollars, contre-valeur et baisse de 5 % ; cours à terme, report et déport ; avance en devises et règlement anticipé de la facture interne comparés à la vente à terme ; recommandation | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.c` Maîtriser les techniques internes et les garanties externes | 3 |
| 3.3 Chiffrage de la fraude et assurance cyber ; démarches, acteurs de la récupération, prévention ; apport et limites de l'outil d'IA de la banque | `2.2.e` Sensibiliser au risque d'attaque cyber et de récupération des flux financiers internationaux ; `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance | 2,5 |
| 3.4 Demande de KALDERIS Trading : signaux d'alerte, vigilance et connaissance du client, Tracfin, risques | `2.2.c` Appliquer la réglementation pour la lutte contre le blanchiment et le financement du terrorisme (LCB-FT) | 1 |
| 3.5 Variation du cours corrigée de celle du marché et efficience informationnelle | `5.1.c` Maîtriser les grands enseignements de l'efficience informationnelle des marchés (Fama, 1970) | 1,5 |
| 3.6 Montant à financer, coût du prêt public et du prêt couvert, avantage de l'avance remboursable, coût moyen ; conditions, avantages et limites des aides publiques | `7.2.c` Analyser les nouveaux outils de financement | 1,5 |
| 3.7 Exposition au risque de taux, sensibilité, relation inverse valeur-taux ; swap dans trois scénarios, intérêt et limites | `6.2.a` Maîtriser la relation inverse entre la valeur et les taux d'intérêt ; `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux | 3,5 |
| 3.8 Émission d'actions ou dette : financement hiérarchique et théorie du compromis, recommandation | `7.2.d` Étudier les arbitrages dans les choix de financement à l'aide des théories explicatives | 1,5 |
| **Total** | | **17** |

Répartition par sous-partie : 6.1 : 2,5 points (6.1.a) ; 6.3 : 3 points (6.3.a 0,5, 6.3.b 1, 6.3.c 1,5) ; 2.2 : 2,5 points (2.2.e 1,5, 2.2.c 1) ; 5.4 : 1 point (5.4.a) ; 5.1 : 1,5 point (5.1.c) ; 7.2 : 3 points (7.2.c 1,5, 7.2.d 1,5) ; 6.2 : 3,5 points (6.2.a 1,5, 6.2.b 2). Part du calcul : environ 8 points (3.1-01 à 3.1-03, 3.2-01 à 3.2-04, 3.3-01, 3.5-01, 3.6-01, 3.6-02, 3.7-02, 3.7-05, 3.7-06). Part de l'analyse : environ 9 points. Les questions sont indépendantes : les questions 3.4, 3.5 et 3.8 se traitent sans calcul préalable et ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 3.1 La compensation multilatérale des flux intragroupe (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Tableau croisé des factures échues (payeur en ligne, receveur en colonne) ; positions nettes (k€) : DESSARNE SA **+ 2 920**, DESSARNE Façonnage **+ 840**, DESSARNE USA **− 1 780**, DESSARNE Japon **− 1 440**, DESSARNE Hong Kong **− 540** ; somme nulle | 0,5 |
| 3.1-02 | Règlements : les trois filiales de distribution versent 1 780, 1 440 et 540 k€ au centre, qui verse 2 920 k€ à DESSARNE SA et 840 k€ à DESSARNE Façonnage ; flux réglés **9 040 → 3 760 k€** (− 5 280 k€, − 58,41 %) ; virements **9 → 5** | 0,5 |
| 3.1-03 | Coût mensuel : avant 9 × 40 = 360 € + 0,20 % × 7 580 k€ = 15 160 €, soit **15 520 €** ; après 5 × 40 = 200 € + 0,20 % × 3 760 k€ = 7 520 €, soit **7 720 €** ; économie mensuelle **7 800 €**, annuelle **93 600 €**, nette de l'abonnement (18 000 €) **75 600 €** | 0,5 |
| 3.1-04 | Conditions : adhésion de toutes les sociétés et calendrier commun (déclaration le 20, règlement le 25) ; factures intragroupe rapprochées et acceptées par les deux parties avant la compensation ; règle de conversion connue (cours du jour de compensation) ; système d'information partagé et pilotage par la trésorerie du groupe ; conditions de la facturation interne et réglementation locale des filiales vérifiées (faits d'énoncé, sans développement) | 0,5 |
| 3.1-05 | Limites : la compensation réduit les volumes et les frais, pas le risque de change net (3 760 k€ restent convertis chaque mois) ; économie modeste au regard du groupe ; dates de règlement imposées (factures payées plus tôt ou plus tard que leur échéance) ; dépendance à la banque ; la Tannerie et les soldes de trésorerie restent hors du dispositif (ce n'est pas une centralisation des soldes) ; économie annuelle extrapolée d'un seul mois | 0,5 |

**Tableau croisé et positions nettes (items 3.1-01 et 3.1-02, k€).**

| Payeur \ Receveur | SA | Façonnage | USA | Japon | Hong Kong | Total payé |
|---|---:|---:|---:|---:|---:|---:|
| DESSARNE SA | — | 1 150 | 860 | 540 | 380 | 2 930 |
| DESSARNE Façonnage | 310 | — | | | | 310 |
| DESSARNE USA | 2 640 | | — | | | 2 640 |
| DESSARNE Japon | 1 720 | | | — | 260 | 1 980 |
| DESSARNE Hong Kong | 1 180 | | | | — | 1 180 |
| **Total reçu** | **5 850** | **1 150** | **860** | **540** | **640** | **9 040** |
| **Position nette (reçu − payé)** | **+ 2 920** | **+ 840** | **− 1 780** | **− 1 440** | **− 540** | **0** |

Le 25 septembre (règlement de la compensation du mois), DESSARNE USA verse 1 780 k€ (en dollars), DESSARNE Japon 1 440 k€ (en yens) et DESSARNE Hong Kong 540 k€ (en dollars de Hong Kong) au centre de la Banque ROCHAVEL, qui verse 2 920 k€ à DESSARNE SA et 840 k€ à DESSARNE Façonnage. Les flux réglés passent de 9 040 à 3 760 k€ (somme des positions créditrices), soit 58,41 % de moins, et les virements de 9 à 5, un par société. Le flux Japon → Hong Kong disparaît : la position de Hong Kong l'absorbe.

**Coûts (item 3.1-03, euros).**

| € par mois | Sans compensation | Avec compensation |
|---|---:|---:|
| Virements à 40 € | 9 × 40 = 360 | 5 × 40 = 200 |
| Montants convertis | 7 580 k€ (tous les flux sauf SA ↔ Façonnage) | 3 760 k€ (positions des trois filiales) |
| Commission de change de 0,20 % | 15 160 | 7 520 |
| **Coût mensuel** | **15 520** | **7 720** |

Économie : 7 800 € par mois, 93 600 € par an ; après l'abonnement de 1 500 € par mois (18 000 € par an), **75 600 €** par an. L'essentiel vient de la commission de change : la compensation évite de convertir des montants qui circulent dans les deux sens (DESSARNE SA paie 1 780 k€ aux filiales qui lui versent 5 540 k€).

**Conditions et limites (items 3.1-04 et 3.1-05).** La compensation multilatérale suppose une discipline commune : toutes les sociétés adhèrent, déclarent leurs factures à date fixe, et les factures sont rapprochées et acceptées par le payeur et le receveur avant le 20, faute de quoi la compensation porterait sur des montants contestés. Les conditions de la facturation interne (prix, délais, devise) sont des faits d'énoncé ; la possibilité de compenser dans chaque pays des filiales doit être vérifiée, sans que le dossier demande de développer ces règles. Le dispositif apporte de la visibilité à la trésorerie du groupe, un calendrier unique et moins d'opérations de change. Ses limites : il ne supprime pas le risque de change, car les positions nettes des filiales restent converties au cours du jour de compensation ; il décale certains règlements par rapport à leur échéance contractuelle ; il crée une dépendance envers la banque ; il ne traite ni les flux de la Tannerie ni les soldes de trésorerie des sociétés, qu'une centralisation des soldes (cash pooling) optimiserait ; l'économie de 75 600 € par an, extrapolée de septembre, reste modeste pour un groupe de 212 M€ de chiffre d'affaires. Elle justifie néanmoins le dispositif, peu coûteux à mettre en place.

**Réponses tolérées** : tableau présenté avec les receveurs en ligne, si les positions sont justes ; règlements directs des payeurs nets vers les receveurs nets (4 virements au minimum, par exemple USA → SA 1 780, Japon → SA 1 140, Japon → Façonnage 300, Hong Kong → Façonnage 540) si le candidat écrit l'hypothèse, le coût après étant alors de 7 680 € ; économie annuelle présentée avant abonnement si l'abonnement est retranché ensuite.

**Erreurs fréquentes**
- Calculer le flux après compensation comme la somme des valeurs absolues des positions (7 520 k€), ou compter la commission de change sur les flux en euros entre DESSARNE SA et DESSARNE Façonnage.
- Oublier l'abonnement dans l'économie nette, ou présenter la compensation comme une couverture du risque de change.
- Développer les règles juridiques et fiscales des opérations intragroupe, exclues du programme (`JUR-T13`).

**Références** : F07 § 3.2 (compensation multilatérale par un centre, exemple vérifié) et § 4.1 (centralisation : avantages, prérequis, limites ; aspects juridiques et fiscaux exclus) [S] ; programme 6.1.a, guide p. 77 (netting bilatéral et multilatéral, prérequis et impacts ; taux et conditions bancaires fournis) [V].

---

### 3.2 Les dollars de DESSARNE SA (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Position (M USD) : **+ 6,00** au 10 janvier 2028, **+ 4,00** au 10 avril 2028, **+ 10,00** au total : position **longue**, ouverte ; risque : baisse du dollar (hausse du cours au certain) ; contre-valeur **5 217 391 € + 3 478 261 € = 8 695 652 €** ; baisse du dollar de 5 % : cours 1,2105, perte **434 783 €** | 0,5 |
| 3.2-02 | Cours à terme **1,1543** (1,15 × 1,0098583 / 1,0060667), **+ 43 points** ; vente à terme de 4 000 000 USD : **3 465 304 €** (contre 3 478 261 € au comptant du jour) ; l'euro cote en report et le dollar en déport parce que le taux du dollar (3,90 %) dépasse celui de l'euro (2,40 %) : le coût du terme reflète l'écart de taux, ce n'est pas une perte de change | 0,5 |
| 3.2-03 | Avance : emprunt de **3 956 000 USD** (intérêts 44 000 USD), **3 440 000 €** obtenus, valant **3 459 131 €** au 10 janvier 2028 ; cours implicite **1,1564** ; **6 173 €** de moins que la vente à terme | 0,5 |
| 3.2-04 | Règlement anticipé : euros reçus 1 739 130 €, valant **1 748 802 €** au 10 janvier 2028 ; intérêts perdus par DESSARNE USA **17 694 USD** ; cours implicite **1,1538**, meilleur que le terme (1,1543 : environ 821 € de plus, intérêts perdus convertis au cours à terme) et que l'avance (1,1564) | 0,5 |
| 3.2-05 | Comparaison : l'avance couvre et finance, mais le groupe n'a pas besoin d'euros (trésorerie excédentaire) : il paie la marge de 0,50 % et place à 2,20 %, d'où un cours moins bon que le terme ; la vente à terme est simple, sans décaissement, mais ferme ; le règlement anticipé est une technique interne sans marge bancaire (la filiale renonce à 3,50 %, moins que le taux de marché du dollar), mais il est limité à l'intragroupe et à la trésorerie de la filiale (2 500 000 USD), et il sort la facture de la compensation | 0,5 |
| 3.2-06 | Recommandation : règlement anticipé pour les 2 000 000 USD de la facture interne ; vente à terme (plutôt que l'avance) pour les 4 000 000 USD des grands magasins ; couverture à décider aussi pour l'échéance d'avril (4,00 M USD), à terme ; réponse à Mme BARSAVIN : si le dollar tombe à 1,2000, la créance ne vaudrait plus que 3 333 333 € sans couverture (131 970 € de moins que le terme) ; « le moins cher » n'est pas le seul critère : une couverture ferme fait renoncer à une hausse du dollar | 0,5 |

**Position de change (item 3.2-01).**

| | 10 janvier 2028 | 10 avril 2028 | Total |
|---|---:|---:|---:|
| Encaissements (M USD) | 6,60 | 4,60 | 11,20 |
| Décaissements (M USD) | 0,60 | 0,60 | 1,20 |
| **Position (M USD)** | **+ 6,00** | **+ 4,00** | **+ 10,00** |
| Contre-valeur à 1,1500 (€) | 5 217 391 | 3 478 261 | **8 695 652** |
| Contre-valeur à 1,2105 (dollar − 5 %) (€) | 4 956 522 | 3 304 348 | 8 260 870 |

DESSARNE SA est **longue** en dollars à chaque échéance : elle recevra plus de dollars qu'elle n'en paiera. Sa position est ouverte (non couverte) : une baisse du dollar, c'est-à-dire une hausse du cours au certain, réduit les euros reçus. Une baisse de 5 % (cours 1,1500 / 0,95 = 1,2105) ferait perdre **434 783 €** sur l'ensemble de la position. Les 3,40 M USD de factures à DESSARNE USA exposent DESSARNE SA ; au niveau du groupe, ils traduisent la conversion en euros des ventes en dollars de la filiale.

**Cours à terme (item 3.2-02).** F = 1,1500 × (1 + 3,90 % × 91 / 360) / (1 + 2,40 % × 91 / 360) = 1,1500 × 1,0098583 / 1,0060667 = **1,1543**, soit **+ 43 points** de terme. Une vente à terme des 4 000 000 USD au 10 janvier 2028 garantit 4 000 000 / 1,1543 = **3 465 304 €**. L'euro cote en report (le cours à terme dépasse le cours au comptant) et le dollar en déport, parce que le taux du dollar est supérieur à celui de l'euro : la banque qui achète les dollars à terme emprunte des dollars et place des euros ; l'écart de taux se retrouve dans le cours. Les 12 957 € de moins qu'au comptant du jour ne sont pas une perte de change, mais le prix de la certitude.

**Avance en devises (item 3.2-03).**

| Étape | Calcul | Résultat |
|---|---|---:|
| Dollars empruntés | 4 000 000 / (1 + 4,40 % × 91 / 360) | **3 956 000 USD** |
| Intérêts payés le 10 janvier 2028 | 4 000 000 − 3 956 000 | 44 000 USD |
| Euros obtenus au comptant | 3 956 000 / 1,1500 | **3 440 000 €** |
| Valeur au 10 janvier 2028 (placement à 2,20 %) | 3 440 000 × (1 + 2,20 % × 91 / 360) | **3 459 131 €** |
| Cours implicite | 4 000 000 / 3 459 131 | **1,1564** |
| Écart avec la vente à terme | 3 459 131 − 3 465 304 | **− 6 173 €** |

Le remboursement de l'emprunt est assuré par la créance : le risque de change disparaît. Mais le cours implicite (1,1564) est moins bon que le cours à terme (1,1543) : DESSARNE SA emprunte le dollar à 4,40 %, au-dessus du taux de marché de 3,90 % qui fonde le terme, et place les euros à 2,20 %, sous le taux de 2,40 %.

**Règlement anticipé de la facture interne (item 3.2-04).** DESSARNE USA paie 2 000 000 USD le 11 octobre au lieu du 10 janvier : DESSARNE SA reçoit 2 000 000 / 1,1500 = 1 739 130 €, qui valent 1 739 130 × (1 + 2,20 % × 91 / 360) = **1 748 802 €** au 10 janvier 2028. La filiale perd les intérêts de son placement : 2 000 000 × 3,50 % × 91 / 360 = **17 694 USD**. Cours implicite pour le groupe : (2 000 000 + 17 694) / 1 748 802 = **1,1538**. En convertissant les intérêts perdus au cours à terme, le groupe obtient 1 748 802 − 17 694 / 1,1543 = 1 733 473 €, contre 1 732 652 € avec une vente à terme des 2 000 000 USD : environ **821 €** de plus.

**Comparaison et recommandation (items 3.2-05 et 3.2-06).**

| Critère | Vente à terme | Avance en devises | Règlement anticipé (termaillage) |
|---|---|---|---|
| Cours obtenu (1 EUR = x USD) | 1,1543 | 1,1564 | 1,1538 |
| Couverture | totale, ferme | totale | totale sur 2 000 000 USD |
| Financement | aucun | euros disponibles dès aujourd'hui | euros disponibles dès aujourd'hui |
| Coût | écart de taux intégré au cours | marge de 0,50 % et placement à 2,20 % | intérêts perdus par la filiale (3,50 %) |
| Limites | renonciation à une hausse du dollar ; risque de contrepartie | idem ; utile seulement si le groupe a besoin d'euros | réservé à l'intragroupe ; limité à la trésorerie de DESSARNE USA ; sort la facture de la compensation ; prive la filiale de sa réserve |

Pour la facture interne, le règlement anticipé est la solution la moins coûteuse : le groupe utilise ses propres dollars, sans marge bancaire. Pour les 4 000 000 USD des grands magasins, la vente à terme l'emporte sur l'avance, qui n'a d'intérêt que si le groupe a besoin de financer un découvert en euros, ce qui n'est pas le cas après l'introduction. L'échéance d'avril (4,00 M USD) doit être traitée aussi, par une vente à terme à 182 jours ou plus tard, selon la politique de couverture du groupe. Si l'anticipation de Mme BARSAVIN se réalise (1 EUR = 1,2000 USD), les 4 000 000 USD ne vaudraient plus que 3 333 333 € sans couverture : la vente à terme en garantit 131 970 € de plus. Mais une couverture ferme fait aussi renoncer au gain si le dollar remonte : « tout couvrir » est une décision de politique de risque, et le critère du coût ne suffit pas (souplesse, simplicité, risque résiduel).

**Réponses tolérées** : cours à terme non arrondi (1,15433) et montants voisins ; perte de 434 603 € (contre-valeur 8 261 049 €) si le cours de 1,2105 est arrondi avant le calcul ; écart de 131 971 € obtenu par différence des montants arrondis ; cours implicite du règlement anticipé calculé sans les intérêts perdus (1,1436) si le candidat compare ensuite en ajoutant ces intérêts ; recommandation de l'avance si le candidat justifie un besoin d'euros ; recommandation de couvrir partiellement l'échéance d'avril, argumentée.

**Erreurs fréquentes**
- Qualifier la position de courte, ou craindre une hausse du dollar.
- Inverser la parité des taux (cours à terme inférieur au comptant) ou parler de déport de l'euro.
- Convertir les dollars empruntés au cours à terme, ou rembourser l'avance avec un montant différent de la créance.
- Comparer les techniques sans dire laquelle convient à quel montant, ni répondre à la trésorière (`JUR-T13`).

**Références** : F07 § 3.1 (position longue ou courte, cotation au certain), § 3.2 (termaillage, avance en devises) et § 3.3 (parité des taux, report et déport, grille de choix) [S] ; programme 6.3.a à 6.3.c, guide p. 78-79 (flux, cours et taux fournis ; comparaison selon le coût, la souplesse, la simplicité et le risque résiduel) [V].

---

### 3.3 La fraude au changement de coordonnées bancaires et l'IA de la banque (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Perte brute **1 280 k€** (1 480 − 370 + 95 + 45 + 30) ; marge perdue 120 × 6 × 50 % × 45 % = **162 k€** ; postes couverts 1 250 k€ ; indemnité min (750 ; 1 250 − 100) = **750 k€** (plafond atteint) ; perte nette **692 k€**, **1,56 %** de l'EBITDA de 2026 ; trésorerie de 2027 **− 1 442 k€**, l'indemnité n'arrivant qu'en janvier 2028 | 0,5 |
| 3.3-02 | Coûts indirects non chiffrés : hausse de la prime (40 k€ par an), temps de la direction, confiance de la tannerie, réputation auprès des investisseurs (question 3.5) ; démarches et acteurs : demande immédiate de retour des fonds par la banque et gel par la banque du bénéficiaire (les chances baissent en quelques heures : 25 % récupérés) ; plainte et enquête par les services du ministère de l'Intérieur (COMCYBER-MI) ; coopération bancaire et rôle de Tracfin, cellule de renseignement financier ; assistance de Cybermalveillance.gouv.fr et recommandations de l'ANSSI ; déclaration à l'assureur ; information du marché | 0,5 |
| 3.3-03 | Prévention : contre-appel au numéro connu pour tout changement de coordonnées bancaires ; séparation des tâches entre la modification du fichier des fournisseurs et le paiement, double validation au-delà d'un seuil ; procédure écrite et sensibilisation des équipes ; contrôle des adresses de messagerie ; revue de l'assurance (plafond de 750 k€ inférieur aux 1 250 k€ de postes couverts, pertes d'exploitation exclues) | 0,5 |
| 3.3-04 | Apport de l'IA : score de risque fondé sur les habitudes du client et sur les signalements partagés entre banques ; traitement de volumes impossibles à contrôler à la main ; le second virement (520 k€) a été suspendu et la fraude découverte grâce à l'alerte | 0,5 |
| 3.3-05 | Limites : le premier virement n'a pas été détecté (compte neuf, montant et pays habituels) ; 23 fraudes sur 410 suspensions, soit **5,61 %** : environ 94 % de paiements légitimes retardés ; l'outil a besoin de signalements d'autres victimes ; décisions difficiles à expliquer ; il ne remplace ni le contre-appel ni la responsabilité de DESSARNE sur ses propres procédures | 0,5 |

**Chiffrage (item 3.3-01, k€, avant impôt).**

| Poste | Montant | Couvert par l'assurance |
|---|---:|---|
| Fonds détournés | 1 480 | oui |
| Fonds récupérés | − 370 | oui |
| Investigation numérique et sécurisation de la messagerie | 95 | oui |
| Avocats | 45 | oui |
| Communication de crise | 30 | non |
| **Perte brute** | **1 280** | postes couverts : 1 250 |
| Marge perdue : 120 × 6 × (1 − 50 %) × 45 % | **162** | non (exclue) |
| Indemnité : min (750 ; 1 250 − 100) | **− 750** | plafond atteint |
| **Perte nette** | **692** | |

La perte nette représente **1,56 %** de l'EBITDA de 2026 (692 / 44 500) ; elle reste supportable pour le groupe. La trésorerie de 2027 supporte 1 442 k€ (perte brute et marge perdue), car l'indemnité de 750 k€ ne sera versée qu'en janvier 2028. Le plafond est trop bas : 500 k€ de postes couverts restent à la charge du groupe. Les fonds détournés sont une perte parce que la dette envers la tannerie demeure : DESSARNE SA l'a payée une seconde fois le 17 septembre.

**Coûts indirects, démarches et acteurs (item 3.3-02).** Les coûts indirects ne sont pas chiffrés : hausse de la prime d'assurance (40 k€ par an), temps passé par la direction et la trésorerie, relation avec un fournisseur de quinze ans, image d'une société nouvellement cotée auprès des investisseurs et des banques, baisse du cours (question 3.5). La récupération repose sur la vitesse : dès la découverte, la banque de DESSARNE demande le retour des fonds à la banque du bénéficiaire, qui ne peut geler que ce qui reste sur le compte (370 k€, soit 25 %) ; le reste est déjà parti hors de l'Union européenne en quarante-huit heures. La plainte permet l'enquête des services de police et de gendarmerie, coordonnés par le commandement du ministère de l'Intérieur dans le cyberespace (COMCYBER-MI). Les banques, assujetties à la LCB-FT, signalent les comptes qui reçoivent des fonds frauduleux, et Tracfin, cellule de renseignement financier, reçoit et analyse ces déclarations. L'ANSSI (autorité nationale de la sécurité des systèmes d'information) et le dispositif Cybermalveillance.gouv.fr guident les entreprises victimes ; la DGSI et le SISSE interviennent surtout en cas d'espionnage économique ou d'ingérence, ce qui n'est pas le cas ici. Aucune donnée de client n'ayant été atteinte, aucune notification à la CNIL n'est en cause.

**Prévention (item 3.3-03).** La faille est une procédure : les coordonnées ont été changées sur la foi d'un courriel, sans appel à la tannerie. Mesures : contre-appel systématique, au numéro déjà connu, avant toute modification de coordonnées bancaires ; séparation entre la personne qui modifie le fichier des fournisseurs et celle qui valide les paiements, double signature au-delà d'un seuil ; premier paiement vers un nouveau compte limité ou vérifié ; sensibilisation des services comptables aux courriels qui imitent un fournisseur ; contrôle des adresses d'expéditeur ; revue du contrat d'assurance (plafond, exclusion des pertes d'exploitation). Ces mesures relèvent du contrôle interne et de la gouvernance d'une société cotée, que le comité d'audit doit suivre ; aucune solution informatique détaillée n'est attendue.

**Apport et limites de l'IA (items 3.3-04 et 3.3-05).** L'outil de la Banque ROCHAVEL apprend les habitudes de chaque client et croise les signalements des autres banques : il examine tous les virements, en continu, ce qu'aucune équipe ne pourrait faire. Le 15 septembre, il a reconnu un compte qui recevait les fonds de plusieurs entreprises et les vidait aussitôt : 520 k€ ont été sauvés et la fraude a été découverte. Mais il n'a rien vu le 3 septembre : le compte était neuf et le virement ressemblait aux habitudes de DESSARNE ; l'outil a profité de signalements venus après coup d'autres victimes. Sur douze mois, 23 suspensions sur 410 étaient des fraudes (5,61 %) : 387 paiements légitimes ont été retardés d'un à deux jours, coût réel pour les clients et les fournisseurs. Le score est difficile à expliquer, et la responsabilité du paiement reste à l'entreprise : l'IA de la banque complète les contrôles internes de DESSARNE, elle ne les remplace pas.

**Réponses tolérées** : communication de crise comptée parmi les postes couverts si le candidat écrit l'hypothèse (indemnité toujours plafonnée à 750 k€) ; perte nette rapportée au chiffre d'affaires ou au résultat net de 2026 en plus de l'EBITDA ; liste des acteurs limitée à la banque, à la plainte, à Tracfin et à l'ANSSI, si leur rôle est exact.

**Erreurs fréquentes**
- Oublier que la tannerie doit être payée une seconde fois, ou ne pas déduire les fonds récupérés.
- Appliquer la franchise après le plafond, ou indemniser la marge perdue malgré l'exclusion.
- Confondre la perte (résultat) et l'effet sur la trésorerie, décalé par l'indemnité de 2028.
- Présenter l'IA comme infaillible, ou réciter une liste d'acteurs sans lien avec le cas (`JUR-T13`).

**Références** : F09 § 5.1 (fraude au faux fournisseur, gabarit de chiffrage, assurance) [S], § 5.2 (ANSSI [V décret n° 2009-834], COMCYBER-MI, DGSI, SISSE, Cybermalveillance, Tracfin et banques [S]) et § 5.3 (prévention : contre-appel, double validation, séparation des tâches) [S] ; F06 § 6 (IA en finance : détection de fraude, biais, opacité) [S] ; programme 2.2.e, guide p. 63 (chiffrage des coûts directs et indirects, assurance cyber, acteurs ; solutions informatiques détaillées exclues) [V] ; programme 5.4.a, l. 602-604 [V].

---

### 3.4 La demande de KALDERIS Trading (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Signaux d'alerte : 400 k€ en espèces apportés en plusieurs fois par un intermédiaire ; paiement par une société tierce sans lien apparent ; client récent, sans historique, établi hors de l'Union européenne ; refus d'identifier ses actionnaires (bénéficiaire effectif) ; montant hors norme (quatre fois la plus grosse commande d'un détaillant), prix acceptés sans négociation et prime pour aller vite ; livraison dans une zone franche d'un troisième pays : un schéma typique de placement puis d'empilage de fonds d'origine douteuse | 0,5 |
| 3.4-02 | Vigilance : identifier le client et son bénéficiaire effectif, comprendre l'objet de l'opération et l'origine des fonds avant d'accepter (connaissance du client) ; refuser les espèces et le paiement par un tiers, exiger un virement du compte de KALDERIS à son nom ; à défaut, refuser la commande ; Tracfin reçoit les déclarations de soupçon des assujettis (banque, cabinet d'expertise comptable, qui ne doit pas en informer son client) et peut s'opposer à une opération ; risques : servir au blanchiment, réputation d'une société cotée, rupture des relations bancaires, sanctions, marchandise livrée contre des fonds gelés | 0,5 |

**Analyse.** La LCB-FT vise à empêcher que des fonds d'origine criminelle entrent dans l'économie légale (placement des espèces, empilage d'opérations pour brouiller leur origine, intégration). La demande cumule les signaux : des espèces fractionnées apportées par un tiers, un paiement depuis le compte d'une société sans lien avec le client, un client sans historique qui cache ses actionnaires, un montant hors de proportion, des prix acceptés sans discussion et une prime pour aller vite, une livraison dans une zone franche. Acheter des sacs avec des fonds douteux puis les revendre permet de transformer ces fonds en recettes d'apparence légale.

Avant toute acceptation, DESSARNE doit appliquer une vigilance renforcée : identifier KALDERIS Trading et son bénéficiaire effectif, obtenir son immatriculation, comprendre l'objet économique de la commande et l'origine des fonds. Le paiement doit venir, par virement, du compte de KALDERIS à son nom ; les espèces et le paiement par un tiers sont à refuser. Si le client refuse, la commande doit être refusée, malgré l'argument commercial. Les banques et le cabinet d'expertise comptable sont assujettis aux obligations de vigilance et de déclaration : ils déclarent leurs soupçons à Tracfin, cellule de renseignement financier qui reçoit les déclarations de soupçon, les analyse, peut s'opposer à l'exécution d'une opération et transmet au procureur de la République. Le cabinet ne doit pas révéler à DESSARNE une déclaration qu'il ferait. La liste des assujettis vise aussi certains commerçants qui acceptent des paiements en espèces au-delà d'un seuil : accepter les 400 k€ pourrait placer DESSARNE elle-même dans le dispositif (le détail relève de l'UE 1 et n'est pas attendu).

Les risques sont financiers et de réputation : être utilisé pour blanchir des fonds, voir les fonds gelés après la livraison, perdre la confiance de ses banques (clôture de comptes), subir des sanctions et une atteinte à son image, quelques semaines après l'introduction en bourse et la fraude de septembre. La plus grosse commande de l'année ne vaut pas ce risque.

**Réponses tolérées** : tout signal pertinent tiré de l'annexe ; mention de la vigilance constante et de la conservation des documents ; recommandation d'accepter la commande seulement après des vérifications complètes et un paiement par le client lui-même.

**Erreurs fréquentes**
- Réduire la question à un risque d'impayé ou à une fraude au paiement.
- Développer les peines encourues ou la procédure, exclues du programme.
- Confondre Tracfin avec une autorité de sanction, ou penser que le cabinet doit prévenir son client d'une déclaration.

**Références** : fiche commune Sapin II, LCB-FT et MiCA, § 2.2 (liste des assujettis, version en vigueur depuis le 05/08/2026) [V], § 2.3 (KYC, vigilance renforcée [S] ; déclaration de soupçon et rôle de Tracfin [V] ; droit d'opposition [S]) ; F09 § 3 (objectifs, posture du cabinet) [S] ; programme 2.2.c, guide p. 62 (vigilance, déclaration de soupçon, KYC, rôle de Tracfin, conséquences d'un manquement ; détail procédural et pénal exclu) [V].

---

### 3.5 La réaction du cours et l'efficience (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Variations (DESSARNE ; indice ; corrigée) : du 13 au 17 septembre **+ 1,00 %** ; **+ 0,50 %** ; **+ 0,50 %** ; le 20 septembre **− 6,53 %** ; **− 0,80 %** ; **− 5,74 %** ; le 22 septembre **+ 2,03 %** ; **+ 0,50 %** ; **+ 1,53 %** ; du 17 septembre au 4 octobre **− 4,46 %** ; **+ 0,50 %** ; **− 4,95 %** | 0,5 |
| 3.5-02 | Lecture au regard de l'efficience (Fama, 1970) : aucune dérive avant l'annonce (pas de fuite visible) ; baisse concentrée le jour de la publication, puis hausse le 22 septembre avec la nouvelle information (récupération, assurance), puis stabilité : intégration rapide de l'information publique, compatible avec la forme semi-forte ; le rebond partiel peut aussi se lire comme une sur-réaction corrigée (lecture comportementale) | 0,5 |
| 3.5-03 | Réponse à M. TESSAREL : même sur la valeur comptable de 168,00 M€, la baisse corrigée de 4,95 % représente au moins **8,32 M€**, douze fois la perte nette : le marché valorise l'information révélée (faiblesse du contrôle des paiements, risque de récurrence, crédibilité d'une société nouvellement cotée), pas seulement la perte ; dans un marché efficient, le cours est la meilleure estimation disponible, et la réponse est l'information et l'action (mesures de contrôle), pas le pari sur une erreur du marché | 0,5 |

**Calculs (item 3.5-01).** Variation = indice de fin / indice de début − 1 ; variation corrigée = variation de DESSARNE − variation de l'indice.

| Période | DESSARNE | Indice | Variation corrigée |
|---|---:|---:|---:|
| Avant l'annonce : 13/09 → 17/09 | 101,0 / 100,0 − 1 = **+ 1,00 %** | **+ 0,50 %** | **+ 0,50 %** |
| Jour de l'annonce : 17/09 → 20/09 | 94,4 / 101,0 − 1 = **− 6,53 %** | **− 0,80 %** | **− 5,74 %** |
| Lendemain : 20/09 → 21/09 (pour information) | − 1,06 % | − 0,30 % | − 0,76 % |
| Second communiqué : 21/09 → 22/09 | 95,3 / 93,4 − 1 = **+ 2,03 %** | **+ 0,50 %** | **+ 1,53 %** |
| Ensemble : 17/09 → 04/10 | 96,5 / 101,0 − 1 = **− 4,46 %** | **+ 0,50 %** | **− 4,95 %** |

**Lecture (item 3.5-02).** Selon Fama (1970), un marché est efficient si les prix reflètent à tout instant l'information disponible ; sous la forme semi-forte, toute information publique est intégrée dès sa publication. Le profil observé s'en approche : le cours suit le marché avant l'annonce (+ 0,50 % corrigé, aucune fuite visible) ; en particulier, du 15 au 17 septembre, la fraude n'était connue que de la direction et le cours n'a pas réagi (− 0,20 %, + 0,50 % et − 0,10 % corrigés) : une information privée n'est pas dans les prix, ce qui illustre que la forme forte n'est pas vérifiée ; la baisse se concentre sur la séance qui suit le communiqué publié avant l'ouverture (− 5,74 % corrigé) ; le second communiqué, qui réduit l'incertitude (370 k€ gelés, garantie de 750 k€, aucune donnée atteinte), fait remonter le cours dès sa publication (+ 1,53 %) ; ensuite, le cours suit à nouveau l'indice. Aucun calcul statistique n'est attendu. Une lecture comportementale reste possible : la baisse du 21 septembre puis le rebond suggèrent une légère sur-réaction à une mauvaise nouvelle encore floue, corrigée quand l'information s'est précisée ; elle nuance l'efficience sans la contredire sur deux semaines.

**Réponse à M. TESSAREL (item 3.5-03).** Le prix de marché n'est pas donné, mais une borne basse suffit : même évalués à leur seule valeur comptable de fin 2026 (168,00 M€), les capitaux propres perdraient 4,95 % × 168,00 = **8,32 M€**, environ douze fois la perte nette de 0,69 M€ ; la perte de valeur boursière réelle est plus forte encore, la capitalisation dépassant sans doute les capitaux propres comptables. Le marché ne valorise pas seulement la perte directe : il révise ses anticipations sur la qualité du contrôle interne (des coordonnées changées sur la foi d'un courriel), le risque que l'incident se répète, la crédibilité d'une direction tout juste cotée et les coûts indirects. Dans un marché efficient, il n'y a pas de sous-évaluation durable que la direction pourrait exploiter : la réponse est de produire de l'information crédible (mesures de contrôle, résultats) plutôt que de se fier à une « erreur » du marché. L'argument contre une émission d'actions immédiate tient à l'asymétrie d'information et au signal négatif d'une émission (question 3.8), pas à une erreur du marché.

**Réponses tolérées** : variation corrigée obtenue par différence des variations arrondies (− 5,73 % le jour de l'annonce, − 4,96 % sur la période, borne de 8,33 M€) ; variations calculées séance par séance et cumulées, si les résultats sont cohérents ; borne de la perte de valeur absente si le candidat explique qualitativement l'écart entre la perte boursière et la perte de la fraude.

**Erreurs fréquentes**
- Commenter la baisse brute de DESSARNE sans la corriger de celle de l'indice.
- Affirmer qu'Euronext est efficient au sens fort, ou qu'efficience signifie absence d'erreur ex post.
- Calculer un bêta ou une rentabilité anormale par une méthode statistique, hors programme.
- Citer Fama sans relier l'analyse aux dates et aux variations de l'annexe (`JUR-M01`, `JUR-T13`).

**Références** : F06 § 3.1 (définition et formes, Fama 1970), § 3.2 (implications pour le directeur financier), § 3.3 (lecture d'une réaction de cours sans calcul statistique) et § 3.4 [S] ; F10 § 1 (Fama, 1970 [V programme] ; Kahneman et Tversky, 1973 [V programme]) ; programme 5.1.c, guide p. 73-74 (formes de l'efficience, rôle de l'information, chronologie de cours fournie ; procédures de mesure exclues) [V].

---

### 3.6 Les aides publiques et le prêt (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Montant à financer 24,00 − 10,00 = **14,00 M€** (2,00 + 4,00 + 8,00) ; prêt de la banque publique : **3,40 %** avant impôt, **2,55 %** après (sans frais, le coût actuariel égale le taux nominal, quel que soit le profil de remboursement) ; prêt couvert : **4,00 %** (2,90 % + 1,10 %) avant impôt, **3,00 %** après ; avance : valeur actuelle des remboursements à 3,00 % **1,75 M€**, avantage **0,25 M€** (12,41 % de l'avance) | 0,5 |
| 3.6-02 | Coût moyen après impôt du financement de 14,00 M€ : (2,00 × 0 % + 4,00 × 2,55 % + 8,00 × 3,00 %) / 14,00 = **2,44 %**, contre 3,00 % si tout était emprunté à la Banque ROCHAVEL (environ 0,08 M€ d'intérêts après impôt économisés en 2028) ; la subvention de **0,30 M€** (30 × 5 000 € × 2) finance la formation sans être remboursée, sous condition | 0,5 |
| 3.6-03 | Conditions d'accès, avantages et limites : avance (création et maintien de 60 emplois fin 2030, sinon remboursement immédiat ; localisation sept ans ; rapport annuel) ; prêt public (investissement productif en France ; taux fixe, sans garantie, différé adapté à la montée en charge ; montant limité) ; subvention (apprentis gardés jusqu'au diplôme, sinon reversement au prorata) ; en commun : montants limités (6,00 M€ sur 14,00), engagements d'emploi et de localisation, suivi administratif, dépendance aux politiques publiques ; cohérence avec le savoir-faire artisanal et l'ancrage local du groupe | 0,5 |

**Coûts (items 3.6-01 et 3.6-02, M€).** Le prêt de la banque publique ne comporte aucun frais : quel que soit son profil (deux ans d'intérêts seuls, puis amortissement constant de 0,80 M€), le taux qui égalise les 4,00 M€ reçus et la valeur actuelle des décaissements est son taux nominal, 3,40 %, soit 3,40 % × (1 − 25 %) = **2,55 %** après impôt. Tableau de remboursement (pour information) :

| Année | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Intérêts à 3,40 % | 0,14 | 0,14 | 0,14 | 0,11 | 0,08 | 0,05 | 0,03 |
| Amortissement | 0 | 0 | 0,80 | 0,80 | 0,80 | 0,80 | 0,80 |

Le prêt de la Banque ROCHAVEL, couvert par le swap, coûte le taux fixe du swap augmenté de la marge, 2,90 % + 1,10 % = **4,00 %**, soit **3,00 %** après impôt (question 3.7). L'avance remboursable ne coûte rien ; son avantage est l'économie par rapport à un financement bancaire : valeur actuelle des remboursements = 0,50 × (1,03^−3 + 1,03^−4 + 1,03^−5 + 1,03^−6) = 0,50 × 3,5037 = **1,75 M€**, d'où un avantage de 2,00 − 1,75 = **0,25 M€**. Coût moyen après impôt des trois financements : (2,00 × 0 + 4,00 × 2,55 % + 8,00 × 3,00 %) / 14,00 = **2,44 %**. En 2028, les intérêts s'élèvent à 4,00 × 3,40 % + 8,00 × 4,00 % = 0,456 M€ (0,342 M€ après impôt), contre 0,56 M€ (0,42 M€ après impôt) pour 14,00 M€ empruntés à 4,00 %. La subvention de 0,30 M€ n'est pas un financement de l'investissement : elle réduit le coût de la formation des 30 apprentis.

**Conditions, avantages et limites (item 3.6-03).**

| Aide | Conditions d'accès | Avantages | Limites |
|---|---|---|---|
| Avance remboursable de la Région | 60 emplois créés et maintenus à la fin de 2030 ; atelier maintenu sept ans dans la région ; rapport annuel | aucun intérêt ; remboursements différés de trois ans ; avantage de 0,25 M€ | remboursable immédiatement si l'emploi n'est pas au rendez-vous (risque si les ventes ralentissent) ; montant faible ; contrainte de localisation |
| Prêt de développement de la banque publique | investissement productif réalisé en France | taux fixe de 3,40 %, deux ans de différé, aucune garantie sur les actifs, aucun frais | montant limité à 4,00 M€ ; délais d'instruction ; dette qui pèse dans le rapport surveillé par la Banque ROCHAVEL |
| Subvention pour les apprentis | 30 apprentis recrutés en 2028 et formés par l'atelier | non remboursable ; finance la transmission des savoir-faire | reversement au prorata si un apprenti part avant son diplôme ; montant faible (0,30 M€) |

Les aides publiques réduisent le coût du financement et rassurent la banque, mais elles ne couvrent que 6,00 M€ sur 14,00 M€ et engagent le groupe sur l'emploi et la localisation. Ces engagements sont cohérents avec la stratégie d'une marque fondée sur le savoir-faire de ses artisans en Corrèze et avec sa politique de durabilité ; ils deviendraient une contrainte en cas de retournement des ventes.

**Réponses tolérées** : coût du prêt public calculé par le taux actuariel des flux (même résultat) ; avantage de l'avance exprimé en valeur actuelle des intérêts économisés, s'il est cohérent ; coût moyen calculé sans l'avance (2,85 %) si le candidat l'indique.

**Erreurs fréquentes**
- Croire que le différé ou l'amortissement constant modifie le coût actuariel d'un prêt sans frais.
- Additionner la subvention aux financements de l'investissement, ou la traiter comme une dette.
- Ignorer les conditions de remboursement anticipé de l'avance (`JUR-T13`).

**Références** : programme 7.2.c, l. 663-665, guide p. 82 (financements publics : conditions d'accès, avantages, limites, coûts ; caractéristiques fournies) [V] ; F01 (actualisation, taux actuariel) [S] ; F07 § 2.2 (swap de taux) [S].

---

### 3.7 Le risque de taux et le swap (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.7-01 | Diagnostic : le prêt de 8,00 M€ à Euribor 3 mois + 1,10 % expose les charges d'intérêts à une hausse des taux ; les autres dettes (emprunts bancaires, dettes locatives, prêt public, avance) sont à taux fixe ou nul : pas de risque sur les intérêts, mais un manque à gagner si les taux baissent ; refinancement des 20,00 M€ en juin 2029 au taux de ce moment ; la trésorerie placée à taux variable compense en partie, mais seulement jusqu'à sa consommation en 2028 | 0,5 |
| 3.7-02 | Hausse d'un point de l'Euribor : **+ 80 000 €** d'intérêts par an avant impôt, **+ 60 000 €** après impôt sans couverture ; **0 €** avec le swap (le différentiel reçu compense) | 0,5 |
| 3.7-03 | Relation inverse : la valeur d'une dette à taux fixe (flux fixes actualisés au taux du marché) baisse quand les taux montent et monte quand ils baissent ; pour DESSARNE, une baisse des taux rend ses dettes fixes relativement chères ; le swap payeur du taux fixe prend de la valeur si les taux montent et en perd s'ils baissent : son dénouement anticipé (par exemple si le prêt était remboursé par une émission d'actions) coûterait sa valeur de marché négative après une baisse des taux | 0,5 |
| 3.7-04 | Fonctionnement : contrat de gré à gré, sans échange de capital ; DESSARNE SA paie 2,90 % et reçoit l'Euribor 3 mois sur 8 000 000 € ; seul le différentiel est réglé à chaque date ; coût total = taux fixe + marge = 2,90 % + 1,10 % = **4,00 %**, la part variable payée au prêteur étant reçue du swap | 0,5 |
| 3.7-05 | Par scénario : intérêts **60 666,67 €**, **75 833,33 €**, **95 044,44 €** ; différentiel **− 20 222,22 €** (versé), **− 5 055,56 €** (versé), **+ 14 155,56 €** (reçu) | 0,5 |
| 3.7-06 | Coût net **80 888,89 €** et taux effectif **4,00 %** dans les trois scénarios | 0,5 |
| 3.7-07 | Conclusion : coût certain, budget et clause financière protégés pendant cinq ans ; prix de la protection : 2,90 % contre 2,65 % aujourd'hui, environ 20 000 € par an ; renonciation à une baisse (20 222,22 € versés par trimestre à 1,90 %) ; engagement ferme, difficile à défaire ; risque de contrepartie sur la Banque ROCHAVEL ; recommandation argumentée (swap justifié pour un prêt de cinq ans, la trésorerie variable disparaissant en 2028) | 0,5 |

**Diagnostic de l'exposition (items 3.7-01 à 3.7-03).** Une fois l'atelier financé, seul le prêt de la Banque ROCHAVEL est à taux variable : une hausse de l'Euribor 3 mois augmenterait ses intérêts. Une hausse d'un point coûterait 8 000 000 × 1 % = **80 000 €** par an avant impôt, **60 000 €** après impôt. Les autres dettes sont à taux fixe (emprunts bancaires, dettes locatives, prêt de la banque publique) ou sans intérêt (avance) : leurs intérêts ne bougent pas, mais le groupe perdrait le bénéfice d'une baisse des taux. L'emprunt de 20,00 M€ à refinancer en juin 2029 l'expose au taux de cette date. La trésorerie placée à taux variable rapporte davantage si les taux montent et couvre en partie le prêt, mais seulement jusqu'à sa consommation en 2028 ; le prêt court cinq ans.

La valeur d'une dette à taux fixe est la valeur actuelle de flux fixés d'avance : elle varie en sens inverse des taux. Si les taux montent, la dette fixe vaut moins (pour le prêteur) et elle devient avantageuse pour DESSARNE ; s'ils baissent, elle vaut plus et le groupe paie un taux supérieur au marché. Le swap suit la même logique : DESSARNE y reçoit un taux variable et paie un taux fixe ; si les taux montent, le swap prend de la valeur pour elle ; s'ils baissent, sa valeur devient négative. Rembourser le prêt par anticipation, par exemple après une émission d'actions, obligerait à dénouer le swap à cette valeur.

**Fonctionnement et calcul du swap (items 3.7-04 à 3.7-06).** Le swap est un contrat de gré à gré qui échange des intérêts sur un nominal de 8 000 000 €, sans échange de capital. DESSARNE SA paie 2,90 % et reçoit l'Euribor 3 mois ; seul le différentiel est réglé. Elle paie à la banque prêteuse Euribor + 1,10 % ; elle reçoit du swap Euribor − 2,90 % (ou paie la différence si l'Euribor est inférieur) : son coût est 2,90 % + 1,10 % = 4,00 %, quel que soit l'Euribor.

| € (période de 91 jours) | Euribor 1,90 % | Euribor 2,65 % | Euribor 3,60 % |
|---|---:|---:|---:|
| Intérêts du prêt : 8 000 000 × (Euribor + 1,10 %) × 91 / 360 | 60 666,67 | 75 833,33 | 95 044,44 |
| Différentiel du swap : 8 000 000 × (Euribor − 2,90 %) × 91 / 360 | − 20 222,22 (versé) | − 5 055,56 (versé) | + 14 155,56 (reçu) |
| **Coût net** (intérêts − différentiel) | **80 888,89** | **80 888,89** | **80 888,89** |
| **Taux effectif** : coût net / (8 000 000 × 91 / 360) | **4,00 %** | **4,00 %** | **4,00 %** |

**Conclusion (item 3.7-07).** Le swap transforme le prêt variable en un prêt à 4,00 % pour cinq ans : le coût devient certain, ce qui protège le budget de l'atelier et la clause financière du prêt. Cette certitude a un prix : le taux fixe de 2,90 % dépasse l'Euribor du jour (2,65 %), ce qui coûte environ 20 000 € par an si les taux ne bougent pas, et le groupe renonce à toute baisse (à 1,90 %, il verse 20 222,22 € par trimestre). C'est un engagement ferme, sans prime, difficile à défaire, avec un risque de contrepartie sur la banque. Une option de taux plafond garderait la baisse contre une prime ; un prêt directement à taux fixe éviterait deux contrats. Pour un prêt de cinq ans, alors que la trésorerie variable aura disparu en 2028 et que la clause impose de surveiller l'endettement, le swap est une couverture adaptée ; la direction peut aussi n'en couvrir qu'une partie si elle anticipe une baisse des taux.

**Réponses tolérées** : sensibilité calculée sur 365 / 360 (81 111 €) ou sur quatre périodes de 91 jours (80 888,89 €) ; différentiels présentés en valeur absolue avec le sens (versé, reçu) ; toute recommandation argumentée par le coût, la souplesse et le risque résiduel.

**Erreurs fréquentes**
- Inverser le sens du différentiel : le payeur du taux fixe reçoit quand l'Euribor dépasse le taux fixe.
- Oublier la marge de 1,10 %, qui n'est pas couverte, ou conclure que le swap « fait gagner » 14 155,56 € dans le scénario haut sans voir la perte du scénario bas.
- Confondre le risque sur les flux (dette variable) et le risque de valeur (dette fixe) (`JUR-T14`).
- Présenter les résultats sans tableau (`JUR-T07`).

**Références** : F07 § 2.1 (exposition, relation inverse valeur-taux), § 2.2 (swap de taux, exemple du corrigé 2023, tableau par scénario) et § 2.4 (grille de choix) [S] ; programme 6.2.a et 6.2.b, guide p. 78 (diagnostic d'exposition ; flux d'un swap ; choix selon coût, simplicité, flexibilité, risque résiduel ; paramètres fournis) [V].

---

### 3.8 Émettre des actions ou s'endetter (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.8-01 | Financement hiérarchique (Myers et Majluf, 1984) : à cause de l'asymétrie d'information, l'entreprise préfère l'autofinancement, puis la dette, puis l'émission d'actions, que le marché lit comme le signal d'une action surévaluée ; une émission quelques mois après l'introduction et juste après la baisse de septembre ferait baisser le cours et serait faite à prix réduit, au détriment des actionnaires actuels ; la préférence de Mme DESSARNE inverse cet ordre | 0,5 |
| 3.8-02 | Théorie du compromis (Myers, 1977) : la dette apporte une économie d'impôt (25 % des intérêts, environ 0,11 M€ en 2028 sur 0,456 M€ d'intérêts) tant que les coûts de détresse financière restent faibles ; endettement modéré, flux d'une marque rentable, coût après impôt de 2,44 % très inférieur au coût des fonds propres : le groupe est en dessous de son endettement cible, la dette crée de la valeur ; la clause (≤ 3,00) fixe la limite | 0,5 |
| 3.8-03 | Arguments de la PDG à nuancer : la crainte du contrôle par la banque est réelle, mais la surveillance du prêteur discipline aussi la gestion ; une émission diluerait la famille, sauf à ce qu'elle souscrive ; recommandation : financer les 14,00 M€ par les aides publiques et le prêt couvert, garder l'émission d'actions pour un projet plus important, plus tard, et expliquer ce choix au marché | 0,5 |

**Analyse.** Selon la théorie du financement hiérarchique de Myers et Majluf (1984), les dirigeants connaissent mieux que les investisseurs la valeur de leur entreprise. Une émission d'actions est donc lue comme le signe que la direction juge l'action surévaluée : le cours baisse à l'annonce et les nouvelles actions se vendent à prix réduit. L'entreprise préfère alors l'autofinancement, puis la dette, et n'émet des actions qu'en dernier recours. Mme DESSARNE inverse cet ordre. Le moment serait mal choisi : le groupe vient de lever des fonds lors de l'introduction, et le cours a perdu 4,95 % de plus que le marché après la fraude (question 3.5). Une émission de 14 M€ diluerait les actionnaires qui ne souscrivent pas, et la famille devrait souscrire pour garder son poids, comme le relève M. TESSAREL.

La théorie du compromis (Myers, 1977) conduit à la même conclusion par un autre chemin. La dette apporte une économie d'impôt, 25 % des intérêts, soit environ 0,11 M€ en 2028 (25 % de 0,456 M€), et un coût après impôt de 2,44 % pour le financement proposé, bien inférieur à la rentabilité qu'exigent les actionnaires d'une valeur moyenne. Ses coûts, les coûts de détresse financière, restent faibles pour un groupe peu endetté, rentable et dont la dette nouvelle est à coût fixe grâce au swap. DESSARNE se situe donc en dessous de son endettement cible : emprunter 14 M€ crée de la valeur pour les actionnaires. La clause du prêt (dette financière nette / EBITDA ≤ 3,00) fixe la limite à ne pas dépasser.

Les craintes de Mme DESSARNE ne sont pas sans fondement : la dette impose des échéances et une clause, et une maison familiale peut préférer la prudence. Mais la surveillance du banquier discipline aussi la gestion, l'ordre de grandeur est faible au regard du groupe, et les aides publiques allègent les échéances des premières années. Recommandation : financer les 14,00 M€ par l'avance de la Région, le prêt de la banque publique et le prêt de la Banque ROCHAVEL couvert par le swap ; réserver une émission d'actions à un projet plus important (ouverture d'un nouveau marché, acquisition), lorsque le cours aura retrouvé la confiance du marché, et expliquer ce choix aux investisseurs.

**Réponses tolérées** : mobilisation complémentaire de la théorie du signal par l'endettement (Ross, 1977) ou de la discipline par la dette (Jensen, 1986), si elle est reliée au cas ; recommandation d'une émission d'actions si le candidat la justifie par un projet de grande taille ou par une contrainte de clause, en traitant la dilution et le signal.

**Erreurs fréquentes**
- Attribuer le financement hiérarchique à Modigliani et Miller, ou placer l'émission d'actions avant la dette dans l'ordre de préférence.
- Confondre la théorie du compromis (endettement cible) et le financement hiérarchique (aucune cible).
- Réciter les théories sans les relier à la baisse du cours, au coût de 2,44 % ni à la dilution de la famille (`JUR-T14`, `JUR-T13`).

**Références** : F10 § 3 (Myers et Majluf, 1984 ; théorie du compromis, Myers, 1977, attribution du programme ; Ross, 1977) [V programme pour les attributions, S pour le contenu] ; programme 7.2.d, guide p. 82 (théories du choix de financement pour justifier une recommandation, sans formalisation) [V].
