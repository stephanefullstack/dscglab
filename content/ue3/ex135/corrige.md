# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 3 – Contrôle de gestion et stratégie — Exercice d'entraînement n° 135 — Dossier 2 (7 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F06 pilotage des processus support (§ 1, conventions ; § 2, modèle de Wilson ; § 3, modèle avec pénurie et report des ventes ; § 5, stock de sécurité et point de commande ; § 8, pièges), F09 contrôle de gestion et ressources humaines (§ 7, quelques métriques ciblées ; § 8, GEPP et compétences ; § 10, pièges) (toutes à jour au 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (quantité économique sans rupture et avec pénurie admise au coût retenu puis au coût réel, pénurie maximale, stock maximal, nombre de commandes, périodicité, taux de service et coûts annuels de gestion recalculés ; coût de gestion des commandes de 800 panneaux recalculé ; durée de la rupture, parts, rapports au chiffre d'affaires et indicateurs sociaux de 2025 à 2027 recalculés ; décomposition des coûts de gestion, coût des ruptures de 2027, coût réel d'un panneau manquant, proposition du fournisseur, coût des absences et des départs en calculs divers recalculés par script ; barème partiel sur 7 ; liste noire ; hors-programme).

Bien que le corrigé mentionne des textes et des données, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur le choix et la justification des outils, la justesse des calculs, la pertinence de l'analyse au regard du cas et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet) ; pour chaque question, la présentation des concepts et outils avant leur mobilisation puis la conclusion sont notées. Une erreur n'est sanctionnée qu'une fois : les calculs et les analyses qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat.

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Analyse de la politique actuelle des panneaux ; choix de l'outil ; quantité par commande, pénurie maximale, stock maximal, commandes, périodicité et coût annuel de gestion avec pénurie admise ; comparaison avec la quantité économique sans rupture et avec la politique de 2027 | `2.3.b` Sélectionner des outils de gestion adaptés à l'organisation ; `2.3.c` Élaborer et mettre en œuvre des outils de gestion adaptés au contexte | 1,5 |
| 2.2 Coût des ruptures de 2027 ; coût réel d'un panneau manquant ; outil repris avec ce coût et la capacité de l'abri, seuil de déclenchement des commandes ; proposition du fournisseur ; pertinence des ruptures admises sur un chantier ; politique des connecteurs | `2.3.d` Mettre en œuvre ces outils ; `2.3.e` Évaluer les résultats obtenus | 1,5 |
| 2.3 Indicateurs sociaux de 2027 des équipes de pose et des autres salariés ; coût des absences et des départs ; interprétation (évolution, pyramide des âges, propos) et lien avec les retards de chantier | `2.6.a` Analyser la situation sociale ; `2.6.b` Sélectionner et mettre en œuvre des outils de gestion sociale adaptés au contexte ; `2.6.c` Interpréter les résultats obtenus | 2,5 |
| 2.4 Note à Mme PEYRANDOU (20 lignes au maximum) | `2.6.d` Élaborer des préconisations pour améliorer la performance RH ; `2.6.e` Produire une synthèse écrite rédigée et structurée sur des décisions en matière RH ; `2.3.a` Analyser la situation de gestion | 1,5 |
| **Dossier 2 – Sécuriser les chantiers : approvisionnement avec ruptures admises et situation sociale des équipes de pose** | | **7** |

---

## DOSSIER 2 – SÉCURISER LES CHANTIERS : APPROVISIONNEMENT AVEC RUPTURES ADMISES ET SITUATION SOCIALE DES ÉQUIPES DE POSE (7 points)

### 2.1 Choisir et mettre en œuvre un modèle d'approvisionnement des panneaux (1,5 pt)

**Compétences visées :**
- `2.3.b` — Sélectionner des outils de gestion adaptés à l'organisation
- `2.3.c` — Élaborer et mettre en œuvre des outils de gestion adaptés au contexte

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.1-01 | Analyse de la politique actuelle : commandes déclenchées « quand le stock paraît bas », **sans quantité ni seuil fixés**, un seul fournisseur, délai de huit jours non piloté ; **30 commandes** de 432 panneaux en moyenne, stock moyen 380, **14 ruptures** (6 480 panneaux-jours) : la rupture est subie et non décidée. Outil choisi et justifié : **quantité économique avec pénurie admise et report des besoins** (consommation régulière, coûts de passation, de possession et de pénurie donnés, besoins non servis servis à la livraison suivante), qui répond à la proposition du responsable des achats ; alternative et limite citées | 0,5 |
| 2.1-02 | p = 18 % × 25 = **4,50 €** ; **Q\* = 1 200 panneaux** (deux camions complets) ; **pénurie maximale S\* = 432** ; **stock maximal 768** ; **10,80 commandes** par an, **une tous les 33,33 jours** ; coût annuel de gestion **3 456 €** (passation 1 728 €, possession 1 105,92 €, pénurie 622,08 €) | 0,5 |
| 2.1-03 | Comparaisons : sans rupture, **Q = 960**, 13,50 commandes, une tous les 26,67 jours, **4 320 €** (864 € de plus), et 960 panneaux **ne tiennent pas dans l'abri de 800** alors que le stock maximal de 768 y tient ; politique de 2027 : 4 800 + 1 710 + 144 = **6 654 €** (3 198 € de plus) ; mais la politique avec pénurie met les chantiers en attente **12 jours sur chaque cycle de 33,33 jours** (taux de service 64 %) : conclusion prudente, qui dépend du coût de pénurie retenu | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **modèle de Wilson avec pénurie et report des besoins**. Il enrichit le modèle de Wilson, étudié au DCG, lorsque l'organisation accepte une rupture en fin de cycle parce que les besoins non servis le sont à la livraison suivante : c'est la proposition du responsable des achats, et l'annexe 2.1 donne le coût de pénurie par panneau manquant et par an qu'il exige. La consommation est régulière et le prix ne dépend pas de la quantité : ni tarif dégressif ni planning à consommations variables ne sont nécessaires.
- Alternative acceptée : le **modèle de Wilson sans rupture, complété par un stock de sécurité et un point de commande**, si le candidat le justifie par la nature d'un chantier (une rupture immobilise une équipe) ; il doit alors calculer aussi la politique avec pénurie demandée par la question, pour la comparer.
- Non accepté : un outil de diagnostic stratégique ou un tableau d'indicateurs à la place d'un outil de gestion des approvisionnements.

**Conventions rappelées** (annexes 2.1 et 2.5)

Année de 360 jours ; D = 12 960 panneaux ; L = 160 € ; p = 18 % × 25 € = 4,50 € par panneau et par an ; r = 8 € par panneau manquant et par an ; coût annuel de gestion hors achats (prix constant de 25 €) ; abri de 800 panneaux au plus ; camion complet de 600 panneaux.

**Calculs détaillés**

*Politique avec pénurie admise*

| Grandeur | Formule | Résultat |
|---|---|---:|
| Quantité économique sans rupture (rappel) | √(2 × 12 960 × 160 / 4,50) = √921 600 | 960 |
| Quantité par commande Q\* | 960 × √((4,50 + 8) / 8) = 960 × √1,5625 = 960 × 1,25 | **1 200** |
| Pénurie maximale S\* | 1 200 × 4,50 / 12,50 | **432** |
| Stock maximal | 1 200 − 432 | **768** |
| Nombre de commandes | 12 960 / 1 200 | **10,80** |
| Périodicité | 360 / 10,80 | **33,33 jours** |
| Durée de la rupture à chaque cycle | 432 / (12 960 / 360) = 432 / 36 | 12 jours, soit 36 % du cycle |
| Taux de service (part des besoins servis sans attente) | 768 / 1 200 = r / (p + r) | 64 % |

| Coût annuel de gestion | Calcul | Montant (€) |
|---|---|---:|
| Passation | 10,80 × 160 | 1 728,00 |
| Possession | 4,50 × 768² / (2 × 1 200) | 1 105,92 |
| Pénurie | 8 × 432² / (2 × 1 200) | 622,08 |
| **Total** | contrôle : √(2 × 12 960 × 160 × 4,50) × √(8 / 12,50) = 4 320 × 0,8 | **3 456,00** |

*Comparaisons*

| | Pénurie admise | Sans rupture | Politique de 2027 |
|---|---:|---:|---:|
| Quantité par commande | 1 200 | 960 | 432 en moyenne |
| Commandes par an | 10,80 | 13,50 | 30 |
| Périodicité (jours) | 33,33 | 26,67 | 12 en moyenne |
| Stock maximal (abri de 800) | 768 | 960 (dépasse l'abri) | — |
| Passation (€) | 1 728,00 | 2 160,00 | 4 800,00 |
| Possession (€) | 1 105,92 | 2 160,00 | 380 × 4,50 = 1 710,00 |
| Pénurie au coût retenu (€) | 622,08 | 0 | 6 480 / 360 × 8 = 144,00 |
| **Coût annuel de gestion (€)** | **3 456,00** | **4 320,00** | **6 654,00** |
| Écart avec la pénurie admise (€) | — | + 864,00 | + 3 198,00 |

**Réponse attendue**

*Concepts.* Le **modèle de Wilson** détermine la quantité par commande qui minimise la somme des coûts de passation et de possession, pour une consommation régulière et un prix constant. Sa variante **avec pénurie et report des besoins** admet une rupture en fin de cycle : les besoins non servis le sont à la livraison suivante, et chaque unité manquante coûte r par an, proportionnellement à la durée de l'attente. Le modèle arbitre alors entre le coût de détenir du stock et le coût de faire attendre.

*Politique actuelle.* Le processus n'est pas piloté : la commande part « quand le stock paraît bas », sans quantité ni seuil fixés, alors que le fournisseur livre huit jours plus tard. Le résultat est double : des commandes trop fréquentes (30 par an, de 432 panneaux en moyenne, souvent en camion partiel) qui coûtent 4 800 € de passation, et 14 ruptures qui n'ont été décidées par personne. Le recours à un seul fournisseur, sans engagement de délai, aggrave le risque.

*Choix et application.* La proposition du responsable des achats revient à appliquer le modèle avec pénurie : la consommation est régulière, les coûts sont donnés, les besoins non servis sont servis à la livraison suivante. Avec un coût de pénurie de 8 € par panneau et par an, TALBASTRE Construction commanderait 1 200 panneaux, deux camions complets, tous les 33 jours environ ; à l'arrivée de chaque commande, 432 panneaux seraient attendus par des murs en cours de fabrication, et le stock maximal de 768 panneaux tiendrait dans l'abri. Le coût de gestion serait de 3 456 €, contre 4 320 € sans rupture et 6 654 € pour la politique de 2027.

*Limites.* La quantité économique sans rupture (960 panneaux) ne tient pas dans l'abri : elle devrait être ramenée à 800 au plus. Surtout, l'économie de 864 € suppose que l'atelier accepte d'attendre ses panneaux 12 jours sur chaque cycle de 33 jours : plus d'un tiers du temps, des murs seraient bloqués, alors qu'en 2027, 14 ruptures ont déjà fait perdre 54 journées d'équipe. Le résultat dépend entièrement du coût de pénurie de 8 €, simple estimation, qui n'a pas été confrontée aux ruptures réelles.

**Conclusion** : sur le papier, admettre des ruptures est la politique la moins coûteuse (3 456 € contre 4 320 € et 6 654 €) et la seule quantité économique compatible avec l'abri ; mais elle organise des attentes sur les chantiers plus d'un tiers du temps, et sa pertinence dépend du coût de pénurie retenu, à vérifier sur les ruptures réelles (question 2.2).

**Réponses tolérées**
- Politique de 2027 évaluée sans le coût de pénurie (6 510 €), si le candidat dit qu'il le néglige.
- Coût de possession présenté comme p × stock moyen, avec stock moyen = (Q − S)² / (2Q) = 245,76 panneaux.
- Stock maximal du modèle sans rupture comparé à l'abri plus loin (question 2.2), s'il est relevé.
- Toute autre mesure de l'attente que la durée de rupture et le taux de service (pénurie maximale rapportée à la quantité commandée, panneaux en attente en moyenne).
- Choix initial du modèle sans rupture avec stock de sécurité, s'il est argumenté comme indiqué plus haut et si la politique avec pénurie est calculée.

**Erreurs fréquentes**
- `JUR-T07` — Appliquer la formule sans justifier le choix du modèle avec pénurie, ni dire à quelles conditions il convient.
- `JUR-T10` — Écrire une quantité avec pénurie inférieure à la quantité sans rupture, ou appliquer le taux de possession au coût de passation.
- `JUR-T03` — Décrire la politique actuelle sans en tirer les causes des ruptures (aucun seuil, aucune quantité, délai non couvert).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Programme UE 3 (arrêté du 4/08/2025), annexe 2, partie 2.3 : outils classiques de gestion des approvisionnements avec prise en compte de la pénurie | choix de l'outil | [V] | F06 § 0 |
| Guide pédagogique CRCF (juillet 2026), p. 122 : enrichir le modèle de Wilson par la pénurie avec report des ventes | concept | [V] | F06 § 0, § 3 |
| `00_LISEZMOI.md`, convention « approvisionnements » : formules du modèle avec pénurie | calculs | [V] | F06 § 1, § 3 |
| Piège : la quantité avec pénurie est supérieure à celle de Wilson, et son coût inférieur | contrôle | [V] | F06 § 8 |
| Modèle de Wilson (attribution usuelle, sans date en copie) | concept | [S] | F13 ; F06 § 2 |

### 2.2 Évaluer la politique d'approvisionnement : coût réel des ruptures, proposition du fournisseur, connecteurs (1,5 pt)

**Compétences visées :**
- `2.3.d` — Mettre en œuvre ces outils
- `2.3.e` — Évaluer les résultats obtenus

**Barème (1,5 pt)**

| Item | Attendu | Points |
|---|---|---:|
| 2.2-01 | Ruptures de 2027 : panneaux 54 × 1 200 + 12 960 = **77 760 €** ; connecteurs 31 × 1 200 + 7 440 = **44 640 €** ; total **122 400 €** (85 journées d'équipe, 0,64 % du chiffre d'affaires) ; coût réel d'un panneau manquant **12 € par jour**, soit **4 320 € par an**, 540 fois le coût retenu | 0,5 |
| 2.2-02 | Outil repris avec r = 4 320 € : **Q\* = 960,50**, **S\* = 1,00 panneau**, stock maximal 959,50, coût **4 317,75 €** : la rupture admise disparaît, on retrouve la quantité économique sans rupture ; l'abri limite la commande à **800 panneaux** : 16,20 commandes, une tous les 22,22 jours, **4 392 €** (72 € ou 1,67 % de plus) ; commande passée quand le stock atteint 36 × 8 = **288 panneaux** | 0,5 |
| 2.2-03 | Proposition du fournisseur : la redevance de **3 600 €** est payée dès que le stock de sécurité évite **3 journées d'équipe perdues** (4,63 % du coût des ruptures de panneaux de 2027) : politique proposée **7 992 €** par an contre **84 270 €** de coût réel en 2027 ; appréciation : admettre des ruptures n'est pas pertinent sur un chantier (une rupture arrête une équipe de cinq, le temps perdu ne se reporte pas, pénalités, image auprès du client) ; connecteurs : faible valeur, 300 références, une seule manquante arrête le chantier → **stock de sécurité** (doubler le stock coûte 720 € par an contre 44 640 € de ruptures) | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : le **même modèle avec pénurie**, alimenté par un coût de pénurie mesuré sur les ruptures réelles de 2027, puis la **quantité économique sous contrainte de capacité** (commandes ramenées à 800 panneaux, coût recalculé à cette quantité) et un **point de commande** qui programme les commandes ; la proposition du fournisseur est évaluée en comparant sa redevance au coût des journées d'équipe qu'elle évite.
- Alternative acceptée : conclure directement, sans recalculer le modèle, que la pénurie maximale tend vers zéro quand r devient très grand devant p (S\* = Q\* × p / (p + r)), si le candidat le montre par un ordre de grandeur (4,50 / 4 324,50 ≈ 0,1 %).
- Alternative acceptée : commandes d'un camion complet (600 panneaux, coût 4 806 €) ou de 768 panneaux, si le choix est justifié par le transport ou par une marge de sécurité dans l'abri ; le coût est alors recalculé en cohérence.

**Conventions rappelées** (annexes 2.2 et 2.5)

Journée d'équipe perdue = 5 × 240 € = 1 200 € ; coût des ruptures d'une famille = journées perdues × 1 200 € + pénalités ; coût réel d'un panneau manquant pendant un jour = coût des ruptures de panneaux / panneaux-jours en attente ; × 360 pour un an ; coût de possession des connecteurs = 18 % de la valeur du stock.

**Calculs détaillés**

*Coût des ruptures de 2027*

| Famille | Journées perdues × 1 200 € | Pénalités | Coût des ruptures |
|---|---:|---:|---:|
| Panneaux | 54 × 1 200 = 64 800 | 12 960 | **77 760** |
| Connecteurs | 31 × 1 200 = 37 200 | 7 440 | **44 640** |
| **Total** | 85 journées : 102 000 | 20 400 | **122 400** (0,64 % de 19,2 M€) |

*Coût réel d'un panneau manquant*

| Grandeur | Calcul | Résultat |
|---|---|---:|
| Par panneau et par jour | 77 760 / 6 480 | 12,00 € |
| Par panneau et par an | 12 × 360 | **4 320,00 €** |
| Rapport au coût retenu | 4 320 / 8 | 540 |
| Ruptures de la politique de 2.1 au coût réel | 4 320 × 432² / (2 × 1 200) = 4 320 × 77,76 | **335 923,20 €** |

*Outil repris au coût réel, puis contrainte de l'abri*

| Grandeur | Calcul | Résultat |
|---|---|---:|
| Q\* | 960 × √(4 324,50 / 4 320) | **960,50** |
| S\* | 960,50 × 4,50 / 4 324,50 | **1,00** |
| Stock maximal | 960,50 − 1,00 | 959,50 (> 800 : impossible) |
| Coût annuel de gestion | 4 320 × √(4 320 / 4 324,50) | **4 317,75 €** |
| Taux de service | 4 320 / 4 324,50 | 99,90 % |
| Commandes de 800 panneaux sans rupture | 12 960 / 800 = 16,20 commandes ; 360 / 16,20 = 22,22 jours | |
| Coût annuel de gestion à 800 panneaux | 16,20 × 160 + 800 / 2 × 4,50 = 2 592 + 1 800 | **4 392,00 €** |
| Surcoût par rapport à la quantité économique | 4 392 − 4 320 | 72 € (1,67 %) |
| Point de commande (délai de huit jours) | 36 × 8 | 288 panneaux |

*Proposition du fournisseur et politique d'ensemble des panneaux*

| | Montant annuel (€) |
|---|---:|
| Commandes de 800 panneaux (passation et possession) | 4 392 |
| Redevance du stock de sécurité tenu par le fournisseur | 3 600 |
| **Politique proposée** | **7 992** |
| Coût réel de 2027 : 4 800 + 1 710 + 77 760 | 84 270 |
| Écart | − 76 278 |

La redevance est couverte dès que le stock de sécurité évite 3 600 / 1 200 = **3 journées d'équipe perdues** par an, sur les 54 perdues en 2027 faute de panneaux.

*Connecteurs* : couverture du stock = 4 000 / (72 000 / 360) = 20 jours ; doubler le stock moyen coûterait 4 000 × 18 % = **720 €** par an, contre 44 640 € de ruptures en 2027.

**Réponse attendue**

*Concepts.* Évaluer une politique d'approvisionnement, c'est comparer son coût annuel et son **taux de service** (part des besoins servis sans attente) aux conséquences des ruptures sur l'activité qu'elle alimente. Le coût de pénurie est une donnée de gestion, non une constante : il doit refléter ce que coûte réellement une unité manquante. Un **stock de sécurité** couvre les aléas de consommation et de délai ; le **point de commande** déclenche la commande quand le stock atteint la consommation prévue pendant le délai de livraison, augmentée du stock de sécurité.

*Coût réel des ruptures.* En 2027, les ruptures ont fait perdre 85 journées d'équipe et coûté 122 400 €, dont 77 760 € pour les panneaux. Rapporté aux 6 480 panneaux-jours en attente, un panneau manquant a coûté 12 € par jour, soit 4 320 € par an : 540 fois le coût de 8 € retenu par le responsable des achats. Ce coût, estimé sans relevé, ignorait le principal, le temps d'une équipe de cinq salariés immobilisée : les seules pénalités de 2027 représentent déjà 12 960 / 6 480 × 360 = 720 € par panneau et par an. Au coût réel, les ruptures de la politique de la question 2.1 coûteraient près de 336 000 € par an, plus de cent fois l'économie de 3 198 € qu'elle promettait par rapport à 2027.

*Outil repris.* Avec r = 4 320 €, la pénurie maximale tombe à un panneau : le modèle lui-même conclut qu'il ne faut pas admettre de rupture, et la quantité économique redevient celle du modèle sans rupture (960,50 panneaux, 4 317,75 €). Comme l'abri ne contient que 800 panneaux, TALBASTRE Construction commanderait 800 panneaux tous les 22 jours environ ; la courbe des coûts est plate autour de l'optimum, et cette contrainte ne coûte que 72 € par an. Pour que les commandes ne soient plus passées « au jugé », la commande partirait quand le stock atteint 288 panneaux, la consommation des huit jours de délai.

*Proposition du fournisseur.* Une commande calée sur le point de commande ne protège pas contre un retard du fournisseur ou une semaine de forte consommation ; il faut un stock de sécurité, que l'abri ne peut pas accueillir. Le fournisseur le tient pour 3 600 € par an : il suffit qu'il évite trois journées d'équipe perdues pour être payé, alors que 54 l'ont été en 2027. La politique d'ensemble (7 992 € par an) coûte dix fois moins que la situation de 2027 (84 270 €) ; ce montant suppose qu'il n'y a plus de rupture : l'essentiel du gain vient du seuil de commande, le stock de sécurité ne couvre que les aléas restants.

*Pertinence des ruptures admises sur un chantier.* Le modèle avec pénurie suppose que le besoin non servi est simplement reporté et que le coût de l'attente est proportionnel au nombre d'unités manquantes et à la durée. Sur un chantier, c'est faux : un seul mur sans panneaux arrête une équipe entière, le temps perdu ne se rattrape pas, le client applique des pénalités et voit son chantier immobile, et l'enchaînement des chantiers est décalé. Admettre des ruptures convient à des besoins qui peuvent attendre sans immobiliser des ressources rares ; ce n'est pas le cas des équipes de pose, qui sont précisément la ressource que TALBASTRE Construction peine à recruter.

*Connecteurs.* Les connecteurs représentent peu d'argent (72 000 € d'achats, 4 000 € de stock), mais près de 300 références dont une seule, manquante, arrête un chantier. Un modèle de quantité économique par référence n'a pas de sens ici : il faut un stock de sécurité généreux sur toutes les références utilisées, des kits préparés par chantier à partir des plans du bureau d'études, et un suivi du stock par référence. Doubler le stock coûterait 720 € par an, contre 44 640 € de ruptures.

**Conclusion** : admettre des ruptures n'est pas pertinent pour une activité de chantier ; le coût réel d'une rupture (4 320 € par panneau et par an) annule la pénurie calculée. TALBASTRE Construction a intérêt à commander 800 panneaux dès que le stock atteint 288, à accepter le stock de sécurité du fournisseur pour 3 600 € et à tenir un stock de sécurité de connecteurs.

**Réponses tolérées**
- Coût réel exprimé par panneau et par jour (12 €) sans conversion annuelle, si la conclusion est tirée par l'ordre de grandeur.
- Coût des ruptures de la politique de 2.1 au coût réel (335 923,20 €) : complément de la réponse attendue, non exigé.
- Point de commande augmenté d'une marge (300 ou 360 panneaux), si elle est justifiée.
- Coût réel limité aux pénalités (720 € par panneau et par an), s'il est reconnu comme minorant : la conclusion (pénurie maximale quasi nulle) est la même.
- Proposition du fournisseur refusée, si le candidat propose un autre moyen chiffré de tenir un stock de sécurité (abri agrandi, second fournisseur) et en discute le coût.

**Erreurs fréquentes**
- `JUR-P02` — Appliquer mal les formules de l'annexe 2.5 : oublier les pénalités dans le coût des ruptures, ou ne pas convertir le coût par jour en coût annuel.
- `JUR-T07` — Appliquer l'outil sans l'adapter au contexte : conclure sur le seul coût de gestion du modèle, sans juger l'hypothèse de report des besoins sur un chantier.
- `JUR-T02` — Appliquer aux connecteurs le même modèle qu'aux panneaux, sans tenir compte de leur faible valeur et du nombre de références.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide pédagogique CRCF (juillet 2026), p. 122 : programmation des approvisionnements | mise en œuvre | [V] | F06 § 0 |
| Stock de sécurité et point de commande | concepts | [S] | F06 § 5 |
| Comparer les politiques par leur coût, leur taux de service et leurs conséquences sur l'activité | évaluation | [V] | F06 § 0, § 8 |

### 2.3 Analyser la situation sociale des équipes de pose (2,5 pts)

**Compétences visées :**
- `2.6.a` — Analyser la situation sociale
- `2.6.b` — Sélectionner et mettre en œuvre des outils de gestion sociale adaptés au contexte
- `2.6.c` — Interpréter les résultats obtenus

**Barème (2,5 pts)**

| Item | Attendu | Points |
|---|---|---:|
| 2.3-01 | Choix justifié de quelques indicateurs (absentéisme, rotation, fréquence des accidents, fidélisation des entrants, pyramide des âges) au regard des difficultés (retards, recrutement) ; effectifs moyens **45** et **27,5** ; taux d'absentéisme **10 %** (pose) contre **4 %** (autres), dont 36,36 % d'absences pour accident du travail dans les équipes de pose | 0,5 |
| 2.3-02 | Taux de rotation **24,44 %** contre **9,09 %**, en hausse (12,24 % en 2025, 19,15 % en 2026) ; **un entrant sur deux** (5 sur 10) parti dans l'année ; taux de fréquence **100** contre **25**, en hausse (62,50 puis 80) | 0,5 |
| 2.3-03 | Pyramide des âges : **7 salariés de 58 ans et plus (15,91 %)** partiront d'ici 2032, dont **4 chefs d'équipe sur 8 (50 %)** ; 27,27 % ont 55 ans ou plus ; aucun apprenti depuis 2023 ; aucune femme dans les équipes de pose ; besoin de recrutement d'environ 11 salariés par an pour maintenir l'effectif | 0,5 |
| 2.3-04 | Coût d'un départ d'un salarié des équipes de pose 3 000 + 1 800 + 40 × 50 % × 240 = **9 600 €** ; absences **277 200 €** (pose) et **43 560 €** ; départs **115 200 €** et **12 000 €** ; total **447 960 €**, dont **392 400 €** pour les équipes de pose (2,04 % du chiffre d'affaires, 8 720 € par salarié), plus de trois fois le coût des ruptures d'approvisionnement | 0,5 |
| 2.3-05 | Interprétation et lien avec les retards : cercle vicieux départs → équipes incomplètes (38 journées perdues) → prise de risque en hauteur → accidents → absences → équipes incomplètes ; ruptures d'approvisionnement qui dégradent le travail ; causes déclarées (déplacements, rémunération, hauteur, reconnaissance) ; perte de savoir-faire au départ des chefs d'équipe ; compétences des équipes de pose = ressource clé de la stratégie de construction intégrée | 0,5 |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : **quelques indicateurs sociaux ciblés**, calculés selon les formules de l'annexe 2.5 et comparés entre les équipes de pose et les autres salariés et dans le temps (2025 à 2027), complétés par la **pyramide des âges** (départs prévisibles, transmission des savoir-faire) et par le **coût des absences et des départs**, qui traduit la situation sociale en euros et permet de la comparer au coût des ruptures d'approvisionnement.
- Alternatives acceptées : un taux de départ (sorties / effectif moyen = 26,67 % pour les équipes de pose) à la place du taux de rotation, s'il est défini ; un taux de gravité (360 jours pour 60 000 heures, soit 6 jours pour 1 000 heures), s'il est défini ; les indicateurs de l'ensemble de TALBASTRE Construction (absentéisme 7,72 %, rotation 18,62 %, taux de fréquence 70), s'ils sont présentés en plus de ceux des équipes de pose, qui seuls font apparaître le problème.
- Non accepté : une liste d'indicateurs sans calcul ni interprétation ; un calcul de masse salariale, que les données ne permettent pas et que la question ne demande pas.

**Conventions rappelées** (annexe 2.5)

Effectif moyen = (1er janvier + 31 décembre) / 2 ; absentéisme = jours d'absence / (effectif moyen × 220) × 100 ; rotation = [(entrées + sorties) / 2] / effectif moyen × 100 ; taux de fréquence = accidents avec arrêt × 1 000 000 / heures travaillées ; coût des absences = jours × coût d'un jour ; coût des départs = sorties × coût d'un départ ; taux à deux décimales, montants à l'euro.

**Calculs détaillés**

*Indicateurs de 2027*

| | Équipes de pose | Autres salariés | Ensemble (accepté) |
|---|---:|---:|---:|
| Effectif au 31 décembre | 46 + 10 − 12 = 44 | 27 + 3 − 2 = 28 | 72 |
| Effectif moyen | (46 + 44) / 2 = **45** | (27 + 28) / 2 = **27,5** | 72,5 |
| Jours d'absence | 540 + 360 + 90 = 990 | 200 + 20 + 22 = 242 | 1 232 |
| Taux d'absentéisme | 990 / (45 × 220) = 990 / 9 900 = **10,00 %** | 242 / 6 050 = **4,00 %** | 7,72 % |
| Part des accidents du travail dans les absences | 360 / 990 = 36,36 % | 20 / 242 = 8,26 % | |
| Taux de rotation | [(10 + 12) / 2] / 45 = **24,44 %** | [(3 + 2) / 2] / 27,5 = **9,09 %** | 18,62 % |
| Taux de fréquence des accidents | 6 × 1 000 000 / 60 000 = **100** | 1 × 1 000 000 / 40 000 = **25** | 70 |
| Entrants de 2027 encore présents au 31 décembre | (10 − 3 − 2) / 10 = **50 %** | | |

*Évolution dans les équipes de pose*

| | 2025 | 2026 | 2027 |
|---|---:|---:|---:|
| Effectif moyen | 49 | 47 | 45 |
| Taux de rotation | 12,24 % | 19,15 % | **24,44 %** |
| Taux d'absentéisme | 7,14 % | 8,51 % | **10,00 %** |
| Taux de fréquence | 62,50 | 80,00 | **100,00** |

*Pyramide des âges des équipes de pose*

| Indicateur | Calcul | Résultat |
|---|---|---:|
| Salariés de 58 ans et plus (départs d'ici 2032) | 7 / 44 | **15,91 %** |
| Chefs d'équipe de 58 ans et plus | 4 / 8 | **50 %** |
| Salariés de 55 ans et plus | 12 / 44 | 27,27 % |
| Salariés de moins de 35 ans | 13 / 44 | 29,55 % |
| Recrutements annuels nécessaires pour maintenir 44 salariés (ordre de grandeur) | 7 démissions + 3 fins de période d'essai + 7 retraites / 5 ans | ≈ 11 par an |

*Coût des absences et des départs de 2027*

| | Équipes de pose | Autres salariés | Total |
|---|---:|---:|---:|
| Coût d'un jour d'absence | 280 € | 180 € | |
| Coût des absences | 990 × 280 = **277 200 €** | 242 × 180 = **43 560 €** | **320 760 €** |
| Coût d'un départ | 3 000 + 1 800 + 40 × 0,5 × 240 = **9 600 €** | 6 000 € | |
| Coût des départs | 12 × 9 600 = **115 200 €** | 2 × 6 000 = **12 000 €** | **127 200 €** |
| **Coût total** | **392 400 €** | **55 560 €** | **447 960 €** |
| Rapport au chiffre d'affaires (19,2 M€) | 2,04 % | | 2,33 % |
| Par salarié (effectif moyen) | 8 720 € | | |

À titre de comparaison, les 38 journées d'équipe perdues faute d'équipe complète représentent 38 × 1 200 = 45 600 € de temps d'équipe (ce montant recoupe en partie le coût des absences et ne s'y ajoute pas).

**Réponse attendue**

*Concepts.* Analyser la situation sociale, c'est mesurer par quelques indicateurs ciblés l'engagement, la stabilité, la santé et la sécurité des salariés, puis relier ces mesures aux compétences dont la stratégie a besoin. Le **taux d'absentéisme** mesure la part du temps de travail prévu perdue en absences ; le **taux de rotation** la vitesse de renouvellement du personnel ; le **taux de fréquence** le nombre d'accidents avec arrêt rapporté au temps d'exposition. La **pyramide des âges** permet d'anticiper les départs et la transmission des savoir-faire, dans une démarche de gestion des emplois et des parcours professionnels (GEPP). Le **coût des absences et des départs** traduit ces dysfonctionnements en euros.

*Résultats.* Les difficultés sont concentrées dans les équipes de pose. Leur absentéisme (10 %) est deux fois et demie celui des autres salariés (4 %), et plus d'un tiers des jours d'absence vient des accidents du travail. Leur rotation (24,44 %) est près de trois fois celle des autres salariés et a doublé depuis 2025 ; un entrant sur deux de 2027 est déjà parti, dont trois pendant leur période d'essai. Le taux de fréquence des accidents est quatre fois plus élevé que dans le reste de l'entreprise et augmente chaque année (62,50, 80, puis 100), alors que les heures travaillées baissent. Ces dysfonctionnements ont coûté 392 400 € en 2027, 8 720 € par salarié des équipes de pose : plus de trois fois le coût des ruptures d'approvisionnement (122 400 €).

*Pyramide des âges et compétences.* Sept salariés partiront en retraite d'ici 2032, dont quatre des huit chefs d'équipe : la moitié de l'encadrement des chantiers, qui détient le savoir-faire du levage, de la lecture des plans et de la sécurité en hauteur. En face, les recrues sont des débutants qui partent vite, aucun apprenti n'a été formé depuis 2023 et le tutorat se fait « sur le tas, entre deux levages ». Pour maintenir l'effectif, il faudrait recruter environ onze poseurs par an, sur un marché où les candidats expérimentés manquent. Les équipes de pose sont entièrement masculines, et rien n'est fait pour élargir le recrutement (aucune candidature féminine, pas de vestiaire séparé sur les chantiers) : c'est un vivier ignoré, et un point d'égalité professionnelle à suivre.

*Causes et lien avec les retards.* Les motifs de démission (déplacements longs, rémunération inférieure à celle des artisans, travail en hauteur) et les propos recueillis (matériel de levage vieilli, attente des murs sur le chantier, absence de reconnaissance) montrent un cercle vicieux. Les départs et les absences laissent des équipes à quatre au lieu de cinq, ce qui retarde les chantiers (38 journées perdues) et pousse à prendre des risques en hauteur ; les accidents augmentent les absences et dégradent encore les équipes. Les ruptures d'approvisionnement ajoutent des journées d'attente vécues comme du mépris du travail des poseurs, et les retards valent aux équipes des reproches de la direction et des clients. Pour une entreprise dont la stratégie repose sur la maîtrise de toute la chaîne, du bois au chantier, la compétence des équipes de pose est une ressource clé : sa fragilité menace directement l'avantage du groupe.

**Conclusion** : la situation sociale des équipes de pose se dégrade depuis 2025 (rotation, absences, accidents) et coûte près de 400 000 € par an, trois fois le coût des ruptures d'approvisionnement ; avec le départ prévisible de la moitié des chefs d'équipe, elle est la première menace sur les délais des chantiers et sur la stratégie de construction intégrée.

**Réponses tolérées**
- Taux de départ, taux de gravité ou indicateurs de l'ensemble de TALBASTRE Construction, définis, en plus ou à la place d'un indicateur de l'annexe 2.5 (voir les alternatives).
- Besoin de recrutement estimé autrement (10 par an hors retraites, 12 avec les entrants qui partent), si l'hypothèse est dite.
- Coût des départs calculé sans les départs en retraite (10 × 9 600 = 96 000 € pour les équipes de pose), si le candidat dit que ces départs étaient prévisibles ; l'énoncé indique que chaque départ est remplacé, le calcul attendu les comprend.
- Valorisation des 38 journées d'équipe incomplètes, si le candidat signale qu'elle recoupe le coût des absences.

**Erreurs fréquentes**
- `JUR-T03` — Recopier les données de l'annexe 2.3 sans indicateur ni comparaison entre les équipes de pose et les autres salariés, ou dans le temps.
- `JUR-R04` — Analyser les indicateurs sans les relier aux compétences, à la pyramide des âges et à la transmission des savoir-faire.
- `JUR-T05` — Traiter la situation sociale à part, sans la relier aux retards de chantier et à la stratégie du groupe.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide pédagogique CRCF (juillet 2026), p. 124 : « quelques métriques ciblées bien choisies, avec leur mode de calcul et leur interprétation » ; outil non prescrit | choix des indicateurs | [V] | F09 § 7 |
| Taux d'absentéisme, de rotation et de fréquence des accidents (formules retenues pour le cas) | calculs | [S] | F09 § 7 |
| Programme UE 3, partie 2.6 : gestion des compétences, GEPP, égalité professionnelle | analyse | [V] | F09 § 0, § 8 |

### 2.4 Note à Mme PEYRANDOU (20 lignes au maximum) (1,5 pt)

**Compétences visées :**
- `2.6.d` — Élaborer des préconisations pour améliorer la performance RH
- `2.6.e` — Produire une synthèse écrite rédigée et structurée sur des décisions en matière RH
- `2.3.a` — Analyser la situation de gestion

**Barème (1,5 pt)** — grille de notation d'une réponse rédigée (six critères : concept défini et attribué ; mobilisation pertinente ; faits du cas ; analyse et non description ; préconisation faisable ; forme et longueur).

| Note | Descripteur |
|---:|---|
| 0 | Absence de réponse, hors sujet ou cours récité sans aucun fait du cas |
| 0,5 | Note qui ne traite que l'approvisionnement ou que la situation sociale, ou qui répète les calculs sans préconiser, ou qui dépasse nettement les 20 lignes |
| 1 | Approvisionnement et situation sociale présents, mais causes des retards non reliées, ou mesures sociales générales sans lien avec les causes relevées (déplacements, hauteur, transmission), ou indicateurs de suivi absents |
| 1,5 | Six critères satisfaits : deux causes des retards reliées et chiffrées ; politique des panneaux et des connecteurs ; mesures sociales ciblées (recrutement, apprentissage et tutorat, prévention des accidents, fidélisation), à la mesure d'une PME ; quelques indicateurs de suivi avec cible ; 20 lignes au maximum |

**Choix de l'outil et alternatives acceptées**

- Outil retenu : une note de **synthèse et de préconisation** qui part du diagnostic (deux causes, un même effet sur les chantiers), propose une politique d'approvisionnement et un plan d'action social, puis quelques indicateurs de suivi avec leur cible et leur sens. L'approvisionnement des chantiers est un processus support pour TALBASTRE Construction, mais il conditionne l'emploi de sa ressource la plus rare, les équipes de pose : les deux sujets se pilotent ensemble.
- Alternatives acceptées : d'autres mesures de fidélisation (prime d'assiduité ou de chantier tenu, chantiers plus proches regroupés par secteur, véhicules mieux équipés), d'autres indicateurs (taux de chantiers livrés à la date prévue, journées d'équipe perdues, heures de tutorat par entrant), s'ils sont reliés aux causes relevées et chiffrés de façon réaliste pour une PME.

**Réponse attendue** (modèle de note, 20 lignes au maximum)

> **À Mme Nadia PEYRANDOU — Objet : sécuriser les chantiers, approvisionnement et équipes de pose**
>
> **1. Deux causes, un même effet.** En 2027, 123 journées d'équipe ont été perdues : 85 faute de panneaux ou de connecteurs (122 400 € avec les pénalités), 38 faute d'équipe complète. Les absences et les départs des équipes de pose ont coûté 392 400 € : absentéisme de 10 %, rotation de 24,44 %, taux de fréquence des accidents de 100, un entrant sur deux parti dans l'année. Les deux causes s'entretiennent : l'attente des murs décourage les poseurs, les équipes incomplètes retardent les chantiers et prennent des risques en hauteur.
>
> **2. Approvisionnement.** Je déconseille d'admettre des ruptures : une rupture arrête une équipe de cinq et coûte 4 320 € par panneau et par an, non 8 €. Je propose des commandes de 800 panneaux, passées dès que le stock atteint 288, et le stock de sécurité du fournisseur (3 600 € par an, payé dès trois journées d'équipe sauvées) : 7 992 € par an contre 84 270 € en 2027. Pour les connecteurs, un stock de sécurité sur toutes les références (720 € par an pour doubler le stock) et des kits préparés par chantier.
>
> **3. Équipes de pose.** Recruter et former : deux apprentis par an, confiés aux chefs d'équipe proches de la retraite pour transmettre leur savoir-faire avant 2032 ; ouvrir la pose aux candidates (vestiaires). Prévenir : matériel de levage renouvelé, aucune pose en hauteur à moins de cinq. Fidéliser : chantiers regroupés par secteur, rémunération revue au regard des artisans, tutorat des entrants, poseurs associés à l'organisation des chantiers.
>
> **4. Suivi mensuel.** Journées d'équipe perdues (cible : moins de 20 par an, à la baisse) ; taux de rotation des équipes de pose (cible : 12 %, à la baisse) ; part des entrants encore présents après un an (cible : 80 %, à la hausse) ; taux de fréquence des accidents (cible : 50, à la baisse).

**Réponses tolérées**
- Autre ordre (situation sociale d'abord), si les deux causes sont reliées.
- Autres cibles, si elles sont réalistes et fixées en tenant compte du niveau de 2025 (rotation de 12,24 %, taux de fréquence de 62,50).
- Autres mesures de fidélisation ou de prévention, si elles répondent aux causes relevées et restent à la mesure d'une PME de 72 salariés.

**Erreurs fréquentes**
- `JUR-T06` — Dépasser les 20 lignes ; note sans structure ni recommandation.
- `JUR-R04` — Mesures sociales générales (« améliorer le climat social ») sans lien avec la pyramide des âges, la transmission des savoir-faire et les causes des départs.
- `JUR-T05` — Traiter l'approvisionnement et la situation sociale comme deux sujets séparés, sans relier leurs effets sur les chantiers.

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Guide pédagogique CRCF (juillet 2026), p. 124 : préconisations et synthèse en matière RH ; métriques ciblées | préconisations | [V] | F09 § 0, § 7 |
| Programme UE 3, partie 2.3 : analyser la situation de gestion d'un processus support | lien approvisionnement-chantiers | [V] | F06 § 0 |
| Grille à six critères des réponses rédigées | notation | [V] | gabarits/corrige_ue3_template.md ; bareme_grille.yaml |
