# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 117 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F06 pilotage des processus support (§ 0, processus de production et processus support selon l'organisation ; § 1, conventions ; § 2, modèle de Wilson ; § 4, tarifs dégressifs ; § 5, stock de sécurité ; § 6, plannings d'approvisionnement ; § 8, pièges), F03 organisation, frontières et prix de transfert (§ 4.1, prix de cession interne et prix de transfert ; § 4.2, méthodes de l'OCDE ; § 4.3, exemple chiffré ; § 4.5, effets sur la performance et éthique), F13 registre des auteurs (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (quantité économique de chaque tranche, quantité ramenée au seuil, coûts annuels des trois tranches et quantité retenue recalculés ; programme des commandes et des livraisons selon la règle, puis programme ajusté à la fermeture du fournisseur, stocks de début et de fin de mois recalculés ; prix de transfert des trois méthodes et du prix comparable ajusté, résultats avant et après impôt de chaque société et du groupe et variations par rapport à la méthode actuelle recalculés ; marges et taux recalculés ; stocks sans livraison, coûts des deux programmes et écarts entre tranches en calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des auteurs, des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Processus d'approvisionnement des micros : place parmi les processus, déroulement, enjeux révélés par les incidents de 2026 ; choix de l'outil | `2.3.a` Analyser la situation de gestion ; `2.3.b` Sélectionner des outils de gestion adaptés à l'organisation | 1 |
| 2.2 Quantité à commander avec le barème à trois tranches et coût annuel ; programme des commandes et des livraisons de juin 2027 à mai 2028 ; mois déclencheurs ; limites de l'hypothèse d'une consommation régulière et ajustements | `2.3.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte ; `2.3.d` Mettre en œuvre ces outils ; `2.3.e` Évaluer les résultats obtenus | 2,5 |
| 2.3 Méthodes de facturation des guitares à la filiale au regard des fonctions et des risques ; prix de transfert et résultats avant et après impôt des deux sociétés et du groupe en 2028 ; conséquences ; méthode proposée | `1.4.f` Analyser la méthode de fixation du prix de transfert adaptée au contexte ; `1.4.g` Mettre en œuvre cette méthode ; `1.4.h` Apprécier les conséquences de la méthode choisie | 2,5 |
| 2.4 Note à M. KERJOLY (20 lignes au maximum) | `2.3.f` Élaborer des préconisations afin de mieux piloter la performance des activités hors production ; `2.3.g` Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support ; `1.4.e` Argumenter des décisions relatives à la gestion du périmètre | 1 |
| **Dossier 2 – Sécuriser les approvisionnements et revoir les ventes à la filiale américaine : quantité économique avec tarifs dégressifs, livraisons d'une production saisonnière et prix de transfert** | | **7** |

---

## DOSSIER 2 – SÉCURISER LES APPROVISIONNEMENTS ET REVOIR LES VENTES À LA FILIALE AMÉRICAINE : QUANTITÉ ÉCONOMIQUE AVEC TARIFS DÉGRESSIFS, LIVRAISONS D'UNE PRODUCTION SAISONNIÈRE ET PRIX DE TRANSFERT (7 points)

### 2.1 Analyser l'approvisionnement des micros et choisir l'outil (1 pt)

**Compétences visées :**
- `2.3.a` — Analyser la situation de gestion
- `2.3.b` — Sélectionner des outils de gestion adaptés à l'organisation

**Barème (1 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Place du processus : chez un fabricant, l'approvisionnement est un **processus support** du montage (activité de soutien de la chaîne de valeur), mais il conditionne la **continuité de la production** : sans micros, aucune guitare électrique ne sort ; analyse du déroulement : **aucune prévision**, commandes **dispersées** entre trois chefs d'équipe sans coordination, aucun stock de sécurité alors que le délai est de quatre à six semaines, réception sans contrôle, stock compté une fois par an ; enjeux chiffrés : **continuité** (ligne arrêtée quatre jours en pleine saison, 260 guitares en retard, 30 commandes annulées), **coût** (34 petites commandes au plein tarif de 51 €), **trésorerie** (900 micros dormants, 45 900 €), **qualité** (2,1 % de micros défectueux découverts sur des guitares terminées) | 0,5 |
| 2.1-02 | Outil choisi et justifié : **modèle de Wilson enrichi des tarifs dégressifs** (barème par tranche de quantité commandée : comparer les coûts annuels **achats compris**), complété par un **programme des commandes et des livraisons** (planning) parce que la consommation est saisonnière, avec un délai d'un mois et un stock de sécurité ; le modèle avec pénurie et report est écarté (une rupture arrête la ligne en pleine saison, les magasins n'attendent pas, aucun coût de rupture n'est donné) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **modèle de Wilson enrichi des tarifs dégressifs**, pour fixer la quantité de chaque commande au nouveau fournisseur, puis un **planning d'approvisionnement** à quantités constantes, pour caler les dates des commandes sur une consommation saisonnière. Le premier arbitre entre le prix, le coût de passation et le coût de possession ; le second applique la quantité retenue mois par mois, avec le délai et le stock de sécurité.
- Alternative acceptée pour le programme : un planning à **périodes constantes** (commande mensuelle d'une quantité qui ramène le stock à un niveau voulu), si le candidat montre qu'il fait varier les quantités, donc le prix de la tranche, d'une commande à l'autre.
- Alternative acceptée en complément : un **classement des composants** selon leur valeur et leur criticité, qui montre que les micros, de faible valeur unitaire, sont critiques pour la production ; le stock de sécurité et le point de commande, s'ils sont reliés au délai de livraison.
- Non accepté : le modèle avec pénurie et report des ventes présenté comme l'outil adapté ; un outil de diagnostic stratégique à la place d'un outil de gestion des approvisionnements ; le choix d'un outil informatique (hors du programme de l'UE 3).

**Réponse attendue**

*Concepts.* Un **processus** est un enchaînement d'activités qui produit un résultat pour un client interne ou externe. Les processus de production créent directement le produit vendu ; les processus support leur fournissent les moyens dont ils ont besoin ; la frontière dépend de l'organisation. Dans la chaîne de valeur de Porter (1985), les approvisionnements figurent parmi les activités de soutien. Le **modèle de Wilson** détermine la quantité par commande qui minimise la somme des coûts de passation et de possession ; quand le prix dépend de la quantité commandée, il est enrichi des **tarifs dégressifs** et la comparaison porte sur le coût annuel, achats compris. Un **planning d'approvisionnement** programme, période par période, les commandes et les livraisons à partir des consommations prévues, du délai et du stock de sécurité.

*Place du processus.* Pour Guitares VALTHERIE, l'approvisionnement des micros est un processus support : il ne crée pas la guitare, il fournit l'atelier. Mais c'est un support critique : un micro coûte une cinquantaine d'euros, et son absence arrête une ligne de montage entière. Le processus touche donc directement la promesse faite aux magasins (être livrés avant la rentrée et les fêtes), au cœur du deuxième axe du plan « VALTHERIE 2030 ».

*Déroulement.* Le processus n'est piloté par personne : aucun besoin n'est prévu, trois chefs d'équipe commandent chacun de leur côté quand leur bac baisse, sans savoir ce que les autres ont commandé ; aucun stock de sécurité ne couvre un délai de quatre à six semaines ; les micros sont rangés sans contrôle et le stock n'est compté qu'une fois par an.

*Enjeux révélés par les incidents.* **Continuité** : la rupture d'octobre a arrêté la ligne quatre jours au plus fort de la saison (260 guitares livrées en retard, 30 commandes annulées), ce qui touche la relation avec les magasins. **Coût** : 34 commandes de 150 à 900 micros, payées au plein tarif de 51 €. **Trésorerie** : 900 micros d'un modèle abandonné (45 900 €) dorment au magasin, alors qu'un autre modèle manquait. **Qualité** : 2,1 % des micros, défectueux, ne sont découverts qu'au réglage final, sur une guitare terminée qu'il faut reprendre.

*Choix de l'outil.* Le nouveau fournisseur propose un barème par tranche dont le prix s'applique à toute la commande : commander plus réduit le prix et le nombre de commandes, mais accroît le stock moyen, donc la trésorerie immobilisée et le risque de voir un modèle abandonné. Le modèle de Wilson avec tarifs dégressifs arbitre entre ces coûts. Il suppose une consommation régulière, alors que le montage est saisonnier (forte consommation de juin à octobre) : un planning des commandes et des livraisons, avec le délai d'un mois et le stock de sécurité de 600 micros, est nécessaire pour décider quand commander. Le modèle avec pénurie et report des ventes ne convient pas : une rupture arrête la ligne en pleine saison, les magasins qui attendent leurs guitares pour la rentrée ne reportent pas indéfiniment leurs achats, et aucun coût de rupture n'est donné.

**Conclusion** : l'approvisionnement des micros est un processus support critique pour la continuité de la production ; il appelle une quantité de commande fixée par le modèle de Wilson enrichi des tarifs dégressifs et un programme des livraisons adapté à la saison, confiés à l'acheteuse.

**Réponses tolérées**
- Approvisionnement présenté comme une étape du processus de production (logistique d'entrée), si le candidat montre qu'il est aujourd'hui géré à part, sans pilote, et qu'il doit être piloté.
- Schéma du processus (étapes, acteurs, délais) à la place d'une analyse rédigée, s'il fait apparaître les points de défaillance.
- Choix des seuls tarifs dégressifs à la question 2.1, le planning étant introduit à la question 2.2 par la règle de l'annexe 2.3.

**Erreurs fréquentes**
- `JUR-T07` — Appliquer directement une formule sans justifier le choix de l'outil, ou retenir le modèle avec pénurie sans voir qu'une rupture arrête la production.
- `JUR-T03` — Recopier les étapes de l'annexe 2.1 sans en tirer les causes des incidents (aucune prévision, commandes dispersées, aucun stock de sécurité).
- `JUR-T05` — Traiter l'approvisionnement comme une question technique, sans le relier à la saison, aux magasins et au plan « VALTHERIE 2030 ».

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3 (arrêté du 4/08/2025), annexe 2, partie 2.3 : outils classiques de gestion des approvisionnements, plannings d'approvisionnement | choix de l'outil | [V] | F06 § 0 |
| Guide pédagogique CRCF (juillet 2026), p. 121-122 : distinction production / support selon l'organisation ; enrichir le modèle de Wilson par les tarifs dégressifs ; plannings | concepts, choix | [V] | F06 § 0, § 4, § 6 |
| Porter, *Competitive Advantage* (1985) : chaîne de valeur, activités principales et de soutien | concept | [S] | F13 |
| Modèle de Wilson (attribution usuelle, sans date en copie) | concept | [S] | F13 ; F06 § 2 |

### 2.2 Déterminer la politique d'approvisionnement et programmer les livraisons (2,5 pts)

**Compétences visées :**
- `2.3.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte
- `2.3.d` — Mettre en œuvre ces outils
- `2.3.e` — Évaluer les résultats obtenus

**Barème (2,5 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Quantité économique de chaque tranche avec le coût de possession de la tranche : 50 € → p = 10 €, **Q\* = 1 200** (dans la tranche) ; 48,50 € → p = 9,70 €, Q\* = 1 218,42, **ramenée au seuil de 1 500** ; 48,20 € → p = 9,64 €, Q\* = 1 222,20, **ramenée au seuil de 3 000** | 0,5 |
| 2.2-02 | Coûts annuels (achats + passation + possession) : **732 000 €** (1 200) ; **710 475 €** (1 500 : 698 400 + 4 800 + 7 275) ; **710 940 €** (3 000 : 694 080 + 2 400 + 14 460) ; quantité retenue **1 500 micros**, 9,60 commandes par an, une tous les 37,5 jours ; la tranche de 3 000 coûte 465 € de plus et double le stock moyen immobilisé (72 300 € contre 36 375 €) | 0,5 |
| 2.2-03 | Programme selon la règle, lots de 1 500 : commandes **juin 3 000** (deux lots), juillet, août, septembre, octobre, décembre, février, avril 1 500 (**9 lots en 8 commandes**, 13 500 micros) ; livraisons juillet 3 000, puis août, septembre, octobre, novembre, janvier, mars, mai 1 500 ; stocks de fin **700, 1 900, 2 000, 1 500, 1 200, 1 700, 1 100, 1 900, 1 100, 1 700, 800, 1 400** ; aucun mois sous 600 | 0,5 |
| 2.2-04 | Mois où le stock de fin passerait sous 600 sans la livraison du début du mois : **juillet, août, septembre, octobre, novembre, janvier, mars et mai** (stock négatif en juillet, octobre et mai) ; **fermeture du fournisseur** : la commande d'août, nécessaire à la livraison de septembre, est impossible (stock de fin de septembre à 0 sans elle) ; ajustement : **deux lots commandés début juillet**, livrés début août (3 000 au prix de 48,20 €), stocks de fin d'août 3 500 et de septembre 1 500, le reste du programme inchangé | 0,5 |
| 2.2-05 | Limites de l'hypothèse d'une consommation régulière et évaluation : la quantité est calculée sur 1 200 micros par mois, alors que la consommation est de **1 720 par mois de juin à octobre** et de **828,57 de novembre à mai** : un lot couvre moins d'un mois en saison (deux lots en juillet) et près de deux mois ensuite ; une commande de deux lots (3 000) est facturée au prix de la troisième tranche (900 € d'économie pour celle de juin) ; ajustements : lots plus gros en saison, 1 500 hors saison, stock de sécurité plus élevé en saison ; évaluation : 36 000 € d'achats en moins qu'au prix de 2026, 8 commandes selon la règle, 7 après l'ajustement, au lieu de 34 (les deux nombres acceptés s'ils sont justifiés), stock dormant à éviter | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **modèle de Wilson avec tarifs dégressifs** (quantité économique recalculée avec le coût de possession de chaque tranche, ramenée au seuil, coût annuel achats compris), puis le **planning à quantités constantes** selon la règle de l'annexe 2.3.
- Alternative acceptée : comparer les seules quantités aux seuils (1 200, 1 500, 3 000) sans calculer les quantités économiques des deux dernières tranches, si le candidat justifie que ces quantités sont inférieures au seuil (même coûts annuels).
- Alternative acceptée pour l'ajustement : livrer en août deux lots commandés séparément en juillet, ou une seule commande de 3 000 ; le candidat qui voit que la commande de 3 000 est facturée au prix de la troisième tranche est crédité.

**Conventions rappelées** (annexes 2.2, 2.3 et 2.5)

D = 14 400 micros sur douze mois ; L = 500 € par commande ; p = 20 % du prix de la tranche ; possession sur Q/2, stock de sécurité non compté ; coût annuel = achats + passation + possession ; année de 360 jours ; livraison au début du mois, commande au début du mois précédent ; règle de commande et lots de 1 500 ; aucune commande au début d'août.

**Calculs détaillés**

*Quantité économique et coût annuel par tranche*

| Tranche | Prix | p = 20 % × prix | Q\* = √(2 × 14 400 × 500 / p) | Quantité retenue | Commandes | Achats | Passation | Possession (Q/2 × p) | **Coût annuel** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 à 1 499 | 50,00 | 10,00 | 1 200,00 | 1 200 | 12,00 | 720 000 | 6 000 | 6 000 | **732 000,00** |
| 1 500 à 2 999 | 48,50 | 9,70 | 1 218,42 | 1 500 (seuil) | 9,60 | 698 400 | 4 800 | 7 275 | **710 475,00** |
| 3 000 et plus | 48,20 | 9,64 | 1 222,20 | 3 000 (seuil) | 4,80 | 694 080 | 2 400 | 14 460 | **710 940,00** |

Quantité retenue : **1 500 micros** par commande, au prix de 48,50 €, soit 9,60 commandes par an, une tous les 37,5 jours (1,25 mois de consommation moyenne). La troisième tranche coûte 465 € de plus : la remise supplémentaire de 0,30 € par micro (4 320 € d'achats en moins) ne compense pas le doublement du coût de possession (+ 7 185 €), malgré 2 400 € de passation en moins. Elle ne deviendrait avantageuse qu'à un prix inférieur à 48,17 €. La première tranche coûte 21 525 € de plus que la deuxième.

*Programme selon la règle (lots de 1 500)*

| Mois | Stock de début | Livraison | Consommation | Stock de fin | Stock de fin sans la livraison | Commande passée au début du mois |
|---|---:|---:|---:|---:|---:|---:|
| juin | 2 300 | — | 1 600 | 700 | 700 | 3 000 (2 lots) |
| juillet | 700 | 3 000 | 1 800 | 1 900 | − 1 100 | 1 500 |
| août | 1 900 | 1 500 | 1 400 | 2 000 | 500 | 1 500 (impossible : fermeture) |
| septembre | 2 000 | 1 500 | 2 000 | 1 500 | 0 | 1 500 |
| octobre | 1 500 | 1 500 | 1 800 | 1 200 | − 300 | 1 500 |
| novembre | 1 200 | 1 500 | 1 000 | 1 700 | 200 | — |
| décembre | 1 700 | — | 600 | 1 100 | 1 100 | 1 500 |
| janvier | 1 100 | 1 500 | 700 | 1 900 | 400 | — |
| février | 1 900 | — | 800 | 1 100 | 1 100 | 1 500 |
| mars | 1 100 | 1 500 | 900 | 1 700 | 200 | — |
| avril | 1 700 | — | 900 | 800 | 800 | 1 500 |
| mai | 800 | 1 500 | 900 | 1 400 | − 100 | — |

En juillet, un lot ne suffit pas (700 + 1 500 − 1 800 = 400 < 600) : deux lots sont commandés en juin. Le programme livre 9 lots (13 500 micros) en 8 commandes ; le stock de 2 300 micros au 1er juin couvre la différence avec le besoin de 14 400 (stock de fin de mai 1 400). Aucun stock de fin n'est sous 600.

*Mois déclencheurs* : le stock de fin passerait sous 600 sans la livraison du début du mois en **juillet, août, septembre, octobre, novembre, janvier, mars et mai** ; il serait même négatif en juillet, octobre et mai, et nul en septembre.

*Ajustement à la fermeture du fournisseur.* La livraison de septembre suppose une commande au début d'août, que le fournisseur ne traite pas. Sans elle, le stock de fin de septembre tomberait à 2 000 − 2 000 = 0, au plus fort de la saison, puis la ligne manquerait de micros en octobre. Il faut donc commander **deux lots au début de juillet**, livrés au début d'août :

| Mois | Stock de début | Livraison | Consommation | Stock de fin | Commande passée au début du mois |
|---|---:|---:|---:|---:|---:|
| juin | 2 300 | — | 1 600 | 700 | 3 000 |
| juillet | 700 | 3 000 | 1 800 | 1 900 | 3 000 |
| août | 1 900 | 3 000 | 1 400 | 3 500 | — (fermeture) |
| septembre | 3 500 | — | 2 000 | 1 500 | 1 500 |
| octobre à mai | inchangés | | | | |

*Coût des deux programmes* (achats et passation ; une commande de deux lots est facturée au prix de la troisième tranche)

| | Programme selon la règle | Programme ajusté |
|---|---:|---:|
| Commandes | 8 | 7 |
| Achats | 3 000 × 48,20 + 10 500 × 48,50 = 653 850 | 6 000 × 48,20 + 7 500 × 48,50 = 652 950 |
| Passation | 4 000 | 3 500 |

L'ajustement économise 900 € d'achats et 500 € de passation, mais un lot de 1 500 micros reste un mois de plus en stock (1 500 × 9,64 / 12 = 1 205 €) : l'effet net est faible (environ 195 €). Il est imposé par la fermeture, non par le coût.

*Évaluation.* Au prix de 2026 (51 €), le besoin aurait coûté 734 400 € d'achats : la politique retenue fait gagner 36 000 € sur les achats, avec 8 commandes selon la règle, 7 après l'ajustement, au lieu de 34. Le stock immobilisé reste mesuré : 36 375 € en moyenne hors stock de sécurité, plus 29 100 € de stock de sécurité, contre 45 900 € de micros dormants en 2026.

**Réponse attendue**

*Concepts.* Avec des tarifs dégressifs, commander davantage fait baisser le prix et le nombre de commandes, mais augmente le stock moyen. Pour chaque tranche, la quantité économique est recalculée avec le coût de possession de cette tranche et ramenée au seuil si elle lui est inférieure ; on compare les coûts annuels achats compris et on retient le plus faible. Le programme des livraisons applique ensuite la quantité retenue mois par mois.

*Application.* Le lot de 1 500 micros est retenu : il coûte 710 475 € par an, 21 525 € de moins que des commandes de 1 200 au plein tarif du barème, et 465 € de moins que des commandes de 3 000. L'écart avec la troisième tranche est faible, mais la conclusion est robuste : les commandes de 3 000 doubleraient le stock moyen (72 300 € au lieu de 36 375 €) pour un modèle de micro qui peut être abandonné, comme en 2025.

*Limites de l'hypothèse d'une consommation régulière.* La quantité économique est calculée comme si l'atelier consommait 1 200 micros chaque mois, soit un lot tous les 37,5 jours. La consommation réelle est saisonnière : 8 600 micros de juin à octobre (1 720 par mois), 5 800 de novembre à mai (828,57 par mois). En saison, un lot couvre moins d'un mois : il faut une livraison chaque mois, et même deux lots en juillet ; hors saison, un lot dure près de deux mois et le stock reste plus longtemps au magasin. Le programme montre aussi un effet que le modèle ignore : une commande de deux lots est facturée au prix de la troisième tranche (900 € d'économie pour celle de juin). Enfin, le stock de sécurité de 600 micros, fixé sur la consommation moyenne, ne couvre qu'environ dix jours de consommation en saison, alors que la ligne y est la plus exposée.

*Ajustements proposés.* Commander deux lots au début de juillet pour franchir la fermeture du fournisseur en août ; plus largement, passer des commandes de deux lots (3 000 micros, au prix de 48,20 €) en saison, quand deux livraisons se suivent, et d'un lot de 1 500 hors saison ; relever le stock de sécurité pendant la saison (par exemple deux semaines de la consommation de saison, soit environ 860 micros) et l'abaisser ensuite ; réduire les lots du dernier mois de vie d'un modèle de micro, pour ne pas reproduire le stock dormant de 2026.

**Conclusion** : commander par lots de 1 500 micros, au prix de 48,50 €, est la politique la moins coûteuse (710 475 € par an) ; le programme des livraisons, ajusté à la fermeture du fournisseur et à la saison, protège la ligne de montage sans immobiliser de stock inutile.

**Réponses tolérées**
- Coûts arrondis à l'euro, ou différant d'un euro selon l'ordre des calculs.
- Nombre de commandes arrondi à 10 pour la tranche de 1 500, si le candidat le dit : la méthode est créditée, le coût exact (710 475 €) est attendu pour l'item 2.2-02.
- Possession calculée en comptant le stock de sécurité, si le candidat le signale et le compte dans toutes les tranches : le classement des tranches est le même.
- Programme présenté avec les commandes sur la ligne du mois de livraison, si le décalage d'un mois est dit.
- Programme établi directement en tenant compte de la fermeture (deux lots commandés en juillet) : les items 2.2-03 et 2.2-04 sont accordés si les stocks sont justes et si les mois où le stock passerait sous 600 sans livraison sont repérés.
- Ajustement par une seule commande de 3 000 en juillet, ou par deux commandes d'un lot passées en juillet, livrées en août ; autre ajustement de la saison (stock de sécurité, lots) s'il est justifié par les consommations.

**Erreurs fréquentes**
- `JUR-T10` — Garder la quantité économique d'une tranche sans la ramener au seuil, ou calculer le coût de possession avec un prix unique pour toutes les tranches.
- `JUR-P02` — Comparer les seuls coûts de passation et de possession, sans les achats, alors que le prix dépend de la quantité ; appliquer le taux de 20 % au coût de passation.
- `JUR-T03` — Calculer le programme mois par mois sans voir la fermeture du fournisseur, ni ce que la saison fait à l'hypothèse d'une consommation régulière.
- `JUR-V04` — Retenir la tranche de 3 000 parce que son prix est le plus bas, sans le coût de possession, la trésorerie et le risque d'obsolescence.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| `00_LISEZMOI.md`, convention « approvisionnements » : tarifs dégressifs, quantité recalculée par tranche et ramenée au seuil, coût total achats compris | calculs | [V] | F06 § 1, § 4 |
| `00_LISEZMOI.md`, convention « planning d'approvisionnement » : livraison en début de période, stock de fin, règle de lancement | programme | [V] | F06 § 6 |
| Guide pédagogique CRCF (juillet 2026), p. 122 : tarifs dégressifs ; programmation des approvisionnements par des plannings | outils | [V] | F06 § 0 |
| Pièges : coût de possession de la tranche, achats inclus, conclusion non limitée au coût minimal | contrôle | [V] | F06 § 8 |

### 2.3 Analyser et revoir le prix de transfert des guitares vendues à la filiale (2,5 pts)

**Compétences visées :**
- `1.4.f` — Analyser la méthode de fixation du prix de transfert adaptée au contexte
- `1.4.g` — Mettre en œuvre cette méthode
- `1.4.h` — Apprécier les conséquences de la méthode choisie

**Barème (2,5 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Concepts (prix de transfert entre sociétés d'un même groupe établies dans des pays différents, principe de pleine concurrence, méthodes de l'OCDE) et analyse au regard des fonctions et des risques : la filiale est un **distributeur qui revend sans transformer** et supporte le risque de marché et la promotion de la marque ; la société mère conçoit, fabrique et possède la marque ; le **coût majoré** convient à un fabricant ou à un prestataire à risques limités, pas à une société mère qui possède la marque, et il laisse à la filiale tout le risque de marché ; le **prix de revente minoré** convient à un distributeur, mais le taux de 38 % est fixé par le directeur, sans comparaison ; le **prix comparable** repose sur une transaction entre sociétés indépendantes (même niveau, quantités voisines, même saison, prix de revente voisin), sous réserve de la promotion de la marque | 0,5 |
| 2.3-02 | Prix de transfert : charges fixes par guitare 4 000 000 / 12 800 = 312,50 € ; coût de production 1 482,50 € ; **méthode actuelle 1 779,00 €** ; **prix de revente minoré 2 600 × 0,62 = 1 612,00 €** ; **prix comparable 1 690,00 €** | 0,5 |
| 2.3-03 | Résultats : Guitares VALTHERIE avant impôt **3 467 400 / 2 866 200 / 3 147 000**, après impôt **2 600 550 / 2 149 650 / 2 360 250** ; filiale **− 136 400 / 464 800 / 184 000** avant impôt, **− 136 400 / 362 544 / 143 520** après impôt ; groupe **3 331 000** avant impôt dans les trois cas, impôt **866 850 / 818 806 / 827 230**, après impôt **2 464 150 / 2 512 194 / 2 503 770** | 0,5 |
| 2.3-04 | Conséquences : **évaluation et motivation** (la méthode actuelle juge le directeur sur un prix qu'il ne maîtrise pas ; le prix de revente minoré lui garantit une marge qu'il a lui-même fixée) ; **localisation du profit** (601 200 € déplacés vers la filiale avec le prix de revente minoré, 320 400 € avec le prix comparable ; résultat du groupe avant impôt inchangé) ; **impôt du groupe** (la perte de la filiale fait payer 34 100 € d'impôt sur un résultat que le groupe n'a pas ; le prix de revente minoré ne fait économiser que 8 424 € de plus que le prix comparable) ; **éthique et acceptabilité** (prix trop bas contestable par l'administration française, pertes durables d'un distributeur contestables par l'administration américaine) | 0,5 |
| 2.3-05 | Méthode proposée et argumentée : **prix comparable de 1 690 €**, avec la promotion de la marque prise en charge par la société qui la possède (ou prix comparable ajusté de 50 € par guitare, 1 640 €), filiale à 364 000 € avant impôt (3,89 % de ses ventes) ; révision annuelle du comparable ; évaluation du directeur sur des indicateurs qu'il maîtrise | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : la grille des **méthodes de l'OCDE** (prix comparable sur le marché libre, prix de revente, coût de revient majoré ; les méthodes fondées sur les bénéfices sont citées sans être nécessaires), appliquée à l'analyse des fonctions et des risques de chaque société ; puis le calcul des résultats par société selon les formules de l'annexe 2.5, le résultat du groupe avant impôt servant de contrôle.
- Alternative acceptée : le **prix de revente minoré au taux implicite du comparable** (35 %, soit 1 690 €), si le candidat le justifie par la fonction de distributeur et montre que le taux de 38 % n'est pas tiré d'une comparaison.
- Alternative acceptée : le **prix comparable de 1 690 € sans ajustement**, si le candidat signale la différence de comparabilité liée à la promotion de la marque et propose de la traiter (prise en charge, budget décidé par la société mère, indicateur de gestion).
- Non accepté : le prix de revente minoré à 38 % retenu parce qu'il donne l'impôt du groupe le plus faible, sans examen de la comparabilité ni de l'acceptabilité par l'administration française.

**Conventions rappelées** (annexes 2.4 et 2.5)

3 600 guitares ; Guitares VALTHERIE = 3 600 × (PT − 1 170) − 1 125 000 + 2 400 000 ; filiale = 3 600 × (2 600 − 220 − PT) − 2 300 000 ; groupe = somme ; impôt = 25 % (Guitares VALTHERIE) ou 22 % (filiale) du résultat s'il est positif, nul sinon, sans report ni compensation entre les deux sociétés ; prix arrondi au centime.

**Calculs détaillés**

*Prix de transfert d'une guitare*

| Méthode | Calcul | Prix (€) |
|---|---|---:|
| Coût de revient complet de production majoré de 20 % (actuelle) | (1 170 + 4 000 000 / 12 800) × 1,20 = 1 482,50 × 1,20 | 1 779,00 |
| Prix de revente minoré de 38 % | 2 600 × (1 − 0,38) | 1 612,00 |
| Prix comparable | donné | 1 690,00 |

Charges fixes de production imputées aux guitares vendues à la filiale : 312,50 × 3 600 = 1 125 000 €.

*Résultats en 2028 (€)*

| | Méthode actuelle (1 779 €) | Prix de revente minoré (1 612 €) | Prix comparable (1 690 €) |
|---|---:|---:|---:|
| Marge de Guitares VALTHERIE sur les ventes à la filiale : 3 600 × (PT − 1 170) | 2 192 400 | 1 591 200 | 1 872 000 |
| Résultat sur les ventes à la filiale : − 1 125 000 | 1 067 400 | 466 200 | 747 000 |
| **Résultat avant impôt de Guitares VALTHERIE** : + 2 400 000 | **3 467 400** | **2 866 200** | **3 147 000** |
| Impôt de Guitares VALTHERIE (25 %) | 866 850 | 716 550 | 786 750 |
| **Résultat après impôt de Guitares VALTHERIE** | **2 600 550** | **2 149 650** | **2 360 250** |
| Marge de la filiale : 3 600 × (2 380 − PT) | 2 163 600 | 2 764 800 | 2 484 000 |
| **Résultat avant impôt de la filiale** : − 2 300 000 | **− 136 400** | **464 800** | **184 000** |
| Impôt de la filiale (22 %, nul sur une perte) | 0 | 102 256 | 40 480 |
| **Résultat après impôt de la filiale** | **− 136 400** | **362 544** | **143 520** |
| Résultat avant impôt du groupe | 3 331 000 | 3 331 000 | 3 331 000 |
| **Impôt du groupe** | **866 850** | **818 806** | **827 230** |
| **Résultat après impôt du groupe** | **2 464 150** | **2 512 194** | **2 503 770** |
| Taux d'impôt du groupe | 26,02 % | 24,58 % | 24,83 % |

| Variation par rapport à la méthode actuelle (€) | Prix de revente minoré | Prix comparable |
|---|---:|---:|
| Prix de transfert | − 167 | − 89 |
| Résultat déplacé de Guitares VALTHERIE vers la filiale | 601 200 | 320 400 |
| Impôt de Guitares VALTHERIE | − 150 300 | − 80 100 |
| Impôt de la filiale | + 102 256 | + 40 480 |
| Impôt du groupe | − 48 044 | − 39 620 |
| Résultat après impôt du groupe | + 48 044 | + 39 620 |

*Repères.* Marge brute de la filiale : 31,58 % avec la méthode actuelle ; marge brute implicite du prix comparable : (2 600 − 1 690) / 2 600 = 35 % ; marge implicite du prix comparable sur le coût de production de Guitares VALTHERIE : 1 690 / 1 482,50 − 1 = 14 %. Prix qui annule le résultat de la filiale : 2 380 − 2 300 000 / 3 600 = 1 741,11 €. Résultat de la filiale rapporté à ses ventes (9 360 000 €) : 4,97 % avec le prix de revente minoré, 1,97 % avec le prix comparable.

*Proposition chiffrée (prix comparable et promotion de la marque).* Le distributeur indépendant ne paie pas la promotion de la marque du fabricant ; la filiale paie celle de la marque VALTHERIE (180 000 €, 50 € par guitare). Si Guitares VALTHERIE prend cette promotion à sa charge, ou si le prix comparable est ajusté de 50 € (1 640 €) :

| | Guitares VALTHERIE | Filiale | Groupe |
|---|---:|---:|---:|
| Résultat avant impôt | 2 967 000 | 364 000 | 3 331 000 |
| Impôt | 741 750 | 80 080 | 821 830 |
| Résultat après impôt | 2 225 250 | 283 920 | 2 509 170 |

La filiale dégage alors 3,89 % de ses ventes, soit une marge brute implicite de 36,92 %, inférieure aux 38 % demandés.

**Réponse attendue**

*Concepts.* Le **prix de transfert** est le prix auquel une société facture des biens ou des services à une autre société du même groupe ; quand les deux sociétés sont dans des pays différents, il répartit le résultat, donc l'impôt, entre ces pays. Le programme du DSCG le distingue des échanges internes à une même entreprise, étudiés au DCG : ici, deux sociétés distinctes, chacune avec son résultat et son impôt, sont établies dans deux pays. Le **principe de pleine concurrence** veut que ce prix soit celui que pratiqueraient des entreprises indépendantes dans des conditions comparables. Les Principes de l'OCDE (2022) présentent des méthodes traditionnelles (prix comparable sur le marché libre, prix de revente, coût de revient majoré) et des méthodes fondées sur les bénéfices (marge nette transactionnelle, partage des bénéfices) ; on retient la plus appropriée aux fonctions exercées, aux actifs utilisés et aux risques supportés par chaque société.

*Fonctions et risques.* Guitares VALTHERIE conçoit et fabrique les guitares, possède la marque et les savoir-faire, et supporte les risques de production. VALTHERIE Guitars Inc. revend les guitares sans les transformer ; elle assure la vente, l'entrepôt et le service après-vente, supporte le risque de marché aux États-Unis (prix, volumes, stocks) et mène, à ses frais, la promotion d'une marque qui ne lui appartient pas.

*Méthode actuelle.* Le coût de revient majoré convient à un fabricant de produits semi-finis ou à un prestataire de services qui supporte peu de risques ; il lui assure une marge fixe sur ses coûts. Ici, il donne à la société mère, qui possède la marque, une marge garantie de 20 % sur son coût de production, et laisse à la filiale, simple distributeur, tout le risque de marché et le coût de la promotion de la marque : la filiale est en perte depuis sa création (0,58 M€, 0,39 M€, 0,21 M€) et le serait encore en 2028 (− 136 400 €). Le taux de 20 % n'est comparé à aucune référence ; le prix comparable n'implique d'ailleurs qu'une marge de 14 % sur le coût de production.

*Prix de revente minoré.* La méthode convient en principe à un distributeur qui revend sans transformer, ce qu'est la filiale. Mais le taux de 38 % est fixé par son directeur pour obtenir un résultat de 5 % de ses ventes, et non tiré de la marge de distributeurs indépendants comparables ; il est supérieur à la marge brute implicite du comparable (35 %).

*Prix comparable.* La méthode est la plus directe quand une transaction comparable entre sociétés indépendantes existe : ici, des guitares de même niveau, en quantités voisines, pour la même saison, revendues aux magasins américains à un prix voisin. Une différence doit être traitée : le fabricant comparable paie lui-même la promotion de sa marque, alors que la filiale paie celle de la marque VALTHERIE.

*Conséquences.* **Évaluation et motivation** : avec la méthode actuelle, le résultat de la filiale dépend d'un prix que son directeur ne maîtrise pas, et ses efforts de vente sont absorbés par la marge garantie de la société mère ; le prix de revente minoré lui assure une marge qu'il a lui-même fixée, ce qui ne mesure pas davantage sa performance ; le prix comparable le juge sur des conditions de marché. **Localisation du profit** : le résultat du groupe avant impôt reste de 3 331 000 € ; la méthode ne fait que le répartir : la méthode actuelle place en France plus que tout le résultat du groupe ; le prix de revente minoré déplace 601 200 € vers les États-Unis, le prix comparable 320 400 €. **Impôt** : la perte de la filiale n'est pas déduite du résultat de la société mère, qui paie 34 100 € d'impôt sur un résultat que le groupe n'a pas (taux de 26,02 %) ; comme la filiale est moins imposée, chaque euro de baisse du prix réduit ensuite l'impôt du groupe de 108 € quand les deux sociétés sont bénéficiaires ; l'écart entre le prix de revente minoré et le prix comparable n'est que de 8 424 € d'impôt. **Éthique et acceptabilité** : un prix de 1 612 €, inférieur au prix payé par un distributeur indépendant, déplace vers le pays le moins imposé un profit créé en France par la conception, la fabrication et la marque ; l'administration fiscale française pourrait le contester, et il contredit la volonté de Mme VALTHERIE de payer l'impôt là où la valeur est créée. À l'inverse, un distributeur durablement en perte alors que le groupe est bénéficiaire peut être contesté par l'administration fiscale américaine, qui y verrait un profit placé en France. Le prix comparable est la méthode la plus facile à justifier devant les deux administrations.

**Conclusion** : la méthode à retenir est le prix comparable de 1 690 €, la promotion de la marque étant prise en charge par Guitares VALTHERIE, qui en possède la marque (ou le prix ajusté de 1 640 €) : la filiale dégage 364 000 € avant impôt (3,89 % de ses ventes), le groupe paie 821 830 € d'impôt et le profit est réparti selon les fonctions de chaque société. Le directeur de la filiale serait jugé sur ce qu'il maîtrise (ventes, nombre de magasins, charges fixes, service après-vente), et le comparable revu chaque année.

**Réponses tolérées**
- Prix de transfert qualifié de « prix de cession interne » entre deux sociétés du groupe, si le candidat rappelle qu'il s'agit de deux sociétés distinctes, établies dans deux pays, et mobilise les méthodes de l'OCDE.
- Calcul par différence à partir de la méthode actuelle (chaque euro de baisse du prix déplace 3 600 € de résultat), s'il aboutit aux mêmes résultats.
- Résultats arrondis au millier d'euros dans l'analyse, les montants exacts étant donnés dans les tableaux.
- Proposition du prix comparable sans chiffrage de l'ajustement, si la différence liée à la promotion de la marque est signalée et traitée.
- Méthode de la marge nette transactionnelle citée comme alternative pour tester le résultat de la filiale (distributeur à risques limités), sans calcul, faute de marges de référence.

**Erreurs fréquentes**
- `JUR-T04` — Ne pas définir le prix de transfert ni le principe de pleine concurrence, ou présenter les méthodes sans les relier aux fonctions et aux risques des deux sociétés.
- `JUR-P02` — Oublier le résultat des autres activités de Guitares VALTHERIE (2 400 000 €), répartir les charges fixes de production sur les seules guitares vendues à la filiale, ou calculer un impôt sur la perte de la filiale.
- `JUR-V04` — Calculer mécaniquement sans voir que le résultat du groupe avant impôt est constant et que seul l'impôt varie.
- `JUR-V03` — Retenir la méthode qui minimise l'impôt du groupe sans considération éthique ni acceptabilité par les administrations des deux pays.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide pédagogique CRCF (juillet 2026), p. 118-119 : prix de cession interne (DCG) et prix de transfert (DSCG) ; méthodes traditionnelles et transactionnelles | concepts et méthodes | [V] | F03 § 4.1, § 4.2 |
| Principes de l'OCDE applicables en matière de prix de transfert (2022), chapitre II : coût de revient majoré adapté aux produits semi-finis et aux services ; prix de revente adapté aux distributeurs ; prix comparable, méthode la plus directe quand un comparable existe | choix de la méthode | [V] pour le coût majoré, [S] pour le reste | F03 § 4.2 ; F13 |
| `00_LISEZMOI.md`, convention « prix de transfert » : base du coût majoré, impôt nul sur un résultat négatif, résultat du groupe indépendant du prix | calculs | [V] | F03 § 4.3 |
| Rapport du jury 2025, p. 28 : prix de transfert, fiscalité dans ses principes, éthique, entreprise citoyenne | attente du jury | [V] | F03 ; synthèse JUR-V03 |

### 2.4 Note à M. Pierre-Alain KERJOLY (20 lignes au maximum) (1 pt)

**Compétences visées :**
- `2.3.f` — Élaborer des préconisations afin de mieux piloter la performance des activités hors production
- `2.3.g` — Produire une synthèse rédigée et structurée concernant les décisions liées aux processus support
- `1.4.e` — Argumenter des décisions relatives à la gestion du périmètre

**Barème (1 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui ne traite que l'approvisionnement ou que la filiale, ou qui répète les calculs sans relier la politique à la stratégie ni proposer de mesures de pilotage, ou qui dépasse nettement les 20 lignes |
| 1 | Six critères satisfaits : politique des micros reliée au plan (continuité en saison, coûts, trésorerie) ; préconisations de pilotage (rôle de l'acheteuse, suivi mensuel du stock et des indicateurs, relation avec le fournisseur) ; méthode proposée pour la filiale argumentée (fonctions, profit, éthique, évaluation du directeur) et reliée au choix d'une filiale intégrée, qui doit capter une marge ; 20 lignes au maximum |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **synthèse et de préconisation** en deux parties (approvisionnement des micros, ventes à la filiale) et une conclusion, qui reprend les résultats des questions 2.1 à 2.3 sans refaire les calculs. Les préconisations portent sur le pilotage d'une activité hors production (achats et stocks de l'atelier) ; la décision sur la filiale relève de la gestion du périmètre du groupe : une filiale de distribution intégrée plutôt qu'un distributeur indépendant, ce qui suppose de lui donner les moyens d'être rentable.
- Alternatives acceptées : recommander le prix comparable sans ajustement, avec un budget de promotion de la marque décidé et suivi par la société mère ; un suivi des indicateurs autres que ceux proposés, s'ils sont reliés aux incidents de 2026.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

> **À M. Pierre-Alain KERJOLY — Objet : approvisionnement des micros et ventes à VALTHERIE Guitars Inc.**
>
> **1. Approvisionnement des micros.** Le deuxième axe du plan suppose de livrer les magasins avant la rentrée et les fêtes : un micro manquant arrête la ligne, comme en octobre 2026. Je propose des commandes de 1 500 micros au nouveau fournisseur (710 475 € par an, 36 000 € d'achats de moins qu'au prix de 2026, 7 commandes au lieu de 34), selon un programme mensuel qui tient compte de la saison : deux lots en juin, deux lots en juillet pour franchir la fermeture d'août, des commandes de deux lots (3 000 micros, au prix de 48,20 €) en saison, quand deux livraisons se suivent, et un stock de sécurité relevé de juin à octobre. Le stock moyen reste d'environ 65 000 €, sécurité comprise. Mme FORNESSAC serait seule à commander, à partir de la prévision de la direction industrielle mise à jour chaque mois ; le stock serait compté chaque mois et suivi par quelques indicateurs (couverture du stock en jours, arrêts de ligne, micros défectueux, micros sans emploi) ; avec le fournisseur, un calendrier annuel de commandes, l'information sur les modèles abandonnés et le contrôle des micros avant expédition.
>
> **2. Ventes à la filiale.** Je recommande le prix comparable de 1 690 € par guitare, la promotion de la marque (180 000 €) étant prise en charge par Guitares VALTHERIE, qui la possède : la filiale dégagerait 364 000 € avant impôt, le groupe paierait 821 830 € d'impôt. La méthode actuelle laisse un distributeur en perte et fait payer 34 100 € d'impôt sur une perte non déduite ; le prix de revente minoré à 38 % déplacerait vers les États-Unis un profit créé en France, pour 8 424 € d'impôt de moins seulement. Garder une filiale de distribution intégrée, plutôt que de passer par un distributeur indépendant, n'a de sens que si elle capte une marge : le prix comparable le lui permet. M. CORDWELL serait jugé sur ce qu'il maîtrise : ventes, magasins clients, charges fixes, service après-vente.
>
> **Conclusion.** Ces deux décisions sécurisent la production et répartissent le profit selon les fonctions de chaque société, d'une manière que la direction pourra justifier.

**Réponses tolérées**
- Autre ordre (filiale d'abord), si les deux parties sont présentes.
- Autres indicateurs de pilotage des achats (respect des délais du fournisseur, taux de service de l'atelier, rotation du stock), s'ils sont reliés aux incidents de 2026.
- Recommandation du prix de revente minoré au taux implicite du comparable (35 %), si elle est justifiée par la fonction de distributeur et par la comparaison.

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans structure ni recommandation.
- `JUR-T05` — Recommander une quantité sans la relier à la saison, à la trésorerie et aux magasins, ou une méthode de prix de transfert sans ses effets sur l'évaluation du directeur de la filiale.
- `JUR-V03` — Présenter la baisse du prix de transfert comme une économie d'impôt à rechercher, sans considération éthique ni acceptabilité.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3, partie 2.3 : préconisations pour piloter la performance des activités hors production ; synthèse sur les processus support | préconisations | [V] | F06 § 0, § 7 |
| Programme UE 3, partie 1.4 : gestion du périmètre, prix de transfert, conséquences | argumentation | [V] | F03 § 0, § 4 |
| Effets du prix de transfert sur la performance mesurée des entités, la motivation des dirigeants et l'éthique | analyse | [S] | F03 § 4.5 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |

---

## Contrôles avant publication

- [x] `python3 -I outils/dscgcheck ue3/exercices/ex117_micros_tarifs_degressifs_livraisons_prix_transfert_filiale_americaine/corrige.yaml` : 0 erreur, 0 avertissement ; quantités économiques, seuils, coûts annuels des trois tranches et quantité retenue recalculés ; programme selon la règle et programme ajusté recalculés (commandes, livraisons, stocks, aucun mois sous le stock de sécurité) ; prix de transfert des trois méthodes et du prix comparable ajusté, résultats avant et après impôt de chaque société et du groupe et variations recalculés ; marges et taux recalculés ; stocks sans livraison, coûts des deux programmes, écarts entre tranches et prix qui annule le résultat de la filiale en calculs divers recalculés par script (`/paperclip/shared/dscglab-travail/DSC-1892/calculs.py`) ; barème partiel sur 7 ; liste noire ; hors-programme.
- [x] Données partagées du sujet n° 40 respectées : présentation commune reprise mot pour mot ; 12 600 guitares de la gamme Série en 2026, dont 3 100 vendues à la filiale américaine ; coût variable de production d'une guitare de la gamme Série (bois et composants 700 €, main-d'œuvre variable 470 €) et charges fixes de production de la gamme (encadrement, machines et postes : 4 000 000 €) cohérents avec le dossier 1 ; production saisonnière ; deuxième axe du plan.
- [x] Compétences visées présentes dans `programme/perimetre_ue3.yaml` ; outil non prescrit dans l'énoncé ; formules du modèle non données, conventions écrites (coût annuel achats compris, possession sur la moitié de la quantité commandée hors stock de sécurité, 360 jours, livraison au début du mois, règle de commande, répartition des charges fixes, impôt nul sur une perte, arrondis) ; chaque question présente le concept, l'applique au cas et conclut ; synthèse bornée (2.4, 20 lignes au maximum) ; montants hors taxes retenus pour le cas, sans TVA ni droits de douane ; impôt limité à l'application de taux retenus pour le cas ; aucune règle fiscale réelle des prix de transfert ; aucun outil informatique à choisir.
- [x] Entités fictives (Guitares VALTHERIE, Mérinvaux, VALTHERIE Guitars Inc., plan « VALTHERIE 2030 », Mme Margaux VALTHERIE, M. Pierre-Alain KERJOLY, M. Hugo LESTRIVAL, Mme Clémence FORNESSAC, M. Bastien TERRADOUX, M. Nathan CORDWELL) ; fournisseur de micros, distributeur indépendant et fabricant comparable anonymes ; note, prévisions et propos des annexes fictifs et signalés comme tels ; aucun chiffre réel du secteur.
