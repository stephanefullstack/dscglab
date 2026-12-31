# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 163 — Dossier 1 (16 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières, F04 diagnostic financier consolidé, F05 ingénierie financière, F06 marchés et finance comportementale, F08 gouvernance et ESG, F09 éthique, conformité et cybersécurité, F10 auteurs et théories, F99 liste noire, fiche commune CSRD et ESRS, fiche commune Sapin II, LCB-FT et MiCA (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (équilibre des bilans, des bilans économiques, des comptes de résultat, du chiffre d'affaires par activité, des dotations, des capitaux propres, des flux de trésorerie, des immobilisations, de la provision pour garanties, des bateaux repris, des stocks, des dettes financières et locatives, de l'actionnariat, de l'acompte du 16 mètres ; rentabilités, coût net de l'endettement, effet de levier, rapports de la dette à l'EBITDA et aux capitaux propres, marges d'EBITDA, rotation, BFR en jours, couverture des frais financiers, déchets par coque, taux de fréquence, dette rapportée à l'EBITDA après dividende ; score de l'agence et notation de la banque dans les trois cas ; VAN, TRI, indice de profitabilité et délai de récupération actualisé du catamaran de 15 mètres ; VAN des deux scénarios, espérance, écart-type et coefficient de variation ; VAN de la conservation de la flotte ; barème, liste noire, hors-programme ; variations, chiffre d'affaires par bateau, saisonnalité, notes IFRS, décomposition de la rentabilité, indicateurs de durabilité, coût de la marge bancaire, commission de l'agent, dividende et cession de la flotte vérifiés par script).

Bien que le corrigé mentionne des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple une DFN erronée reprise dans les capitaux engagés de la question 1.3, dans la notation de la question 1.5 ou dans la question 1.8, une VAN du plan erronée reprise dans la question 1.11).

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 Activité, rentabilité, BFR saisonnier, investissements et structure financière face aux références | `1.a` Réaliser une analyse financière des comptes consolidés | 2 |
| 1.2 Notes IFRS : garanties, bateaux repris, remises aux concessionnaires, moules | `1.b` Interpréter les états financiers des groupes en normes comptables internationales (IFRS) | 1,5 |
| 1.3 Capitaux engagés, rentabilités, effet de levier et coût de la dette | `1.c` Apprécier la performance opérationnelle et financière d'un groupe | 2 |
| 1.4 Modèle d'affaires et indicateurs de durabilité | `2.1.a` Identifier les éléments extra-financiers pour le diagnostic, dans la lignée du modèle d'affaires de l'entreprise (1 pt) ; `2.1.b` Interpréter le reporting RSE et de durabilité (1 pt) | 2 |
| 1.5 Score de SORVENTE Notation et notation de la Banque CORLÉVANT | `2.1.c` Utiliser les outils de notation financière et extra-financière | 1,5 |
| 1.6 La commande du catamaran de 16 mètres | `2.2.c` Appliquer la réglementation pour la lutte contre le blanchiment et le financement du terrorisme (LCB-FT) | 1 |
| 1.7 La demande de l'agent commercial | `2.2.d` Sensibiliser au risque de corruption et de fraude interne et externe | 1 |
| 1.8 Dividende demandé par M. TALMADEC avant la transmission | `4.1.a` Déchiffrer la politique de dividende et les signaux associés | 1 |
| 1.9 Cygne noir et prévisions du fondateur | `5.1.d` Maîtriser les grands enseignements de la finance comportementale | 0,5 |
| 1.10 Catamaran de 15 mètres : VAN, TRI, indice de profitabilité, délai de récupération actualisé | `7.1.a` Évaluer et classer des projets en milieu certain | 1,5 |
| 1.11 Deux scénarios de commandes au premier salon | `7.1.b` Évaluer et classer des projets en milieu incertain | 1 |
| 1.12 Cession de la flotte de location | `7.1.c` Déterminer la création de valeur à travers la décision d'investissement ou de désinvestissement | 1 |
| **Total** | | **16** |

Part du calcul : environ 7 points (1.1-01, 1.1-02, 1.2-01, 1.3-01, 1.3-02, 1.4-02, 1.5-01, 1.7-01 pour partie, 1.8-01, 1.10-01, 1.10-02, 1.11-01, 1.12-01). Part de l'analyse : environ 9 points. Les questions 1.4 à 1.12 se traitent sans les calculs des questions 1.1 à 1.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 1.1 Activité, rentabilité, BFR saisonnier, investissements et structure financière face aux références (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.1-01 | Chiffre d'affaires + 9,68 % puis + 8,82 % ; bateaux livrés + 7,69 % puis + 7,14 % ; chiffre d'affaires des bateaux par bateau 400,00, 410,71, 420,00 k€, soit + 2,68 % puis + 2,26 % ; marge d'EBITDA 10,48 %, 11,03 %, 11,49 % ; marge opérationnelle 5,84 %, 6,40 %, 6,76 % | 0,5 |
| 1.1-02 | Stocks 116,13, 116,47, 121,62 jours ; passifs sur contrats 52,26, 55,59, 63,24 jours ; BFR 25,20, 20,33, 14,59 jours ; flux disponible 3,10, 5,90, 6,88 ; intensité des investissements 5,85 %, 5,88 %, 6,08 % ; acquisitions / amortissements 1,28, 1,31, 1,41 ; DFN 16,00, 14,00, 12,00 ; DFN / EBITDA 1,23, 0,93, 0,71 ; DFN / capitaux propres 0,25, 0,21, 0,17 ; en 2026, stocks moins acomptes 32,00, 29,00, 39,00, 24,00 et trésorerie nette des crédits de campagne 16,00, 11,00, − 3,00, 22,00 | 0,5 |
| 1.1-03 | Analyse : croissance par les volumes et un peu par le prix et le mix ; marge en progrès mais sous la référence ; stocks lourds et en hausse ; BFR de fin d'année presque nul grâce aux acomptes, point bas de trésorerie en septembre ; investissements d'entretien autofinancés ; endettement faible mais mesuré à un point haut de trésorerie ; conclusion hiérarchisée | 1 |

**Activité et marges (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Variation du chiffre d'affaires** | | 136 / 124 − 1 = **+ 9,68 %** | 148 / 136 − 1 = **+ 8,82 %** | |
| **Variation des bateaux livrés** | | 280 / 260 − 1 = **+ 7,69 %** | 300 / 280 − 1 = **+ 7,14 %** | |
| Chiffre d'affaires des bateaux (voile + moteur) | 104,00 | 115,00 | 126,00 | |
| **Chiffre d'affaires des bateaux par bateau livré** | 104 / 260 = **400,00 k€** | 115 / 280 = **410,71 k€** | 126 / 300 = **420,00 k€** | |
| **Variation du chiffre d'affaires par bateau** | | **+ 2,68 %** | **+ 2,26 %** | |
| **Marge d'EBITDA** | 13 / 124 = **10,48 %** | 15 / 136 = **11,03 %** | 17 / 148 = **11,49 %** | 12,50 % |
| **Marge opérationnelle** | 7,24 / 124 = **5,84 %** | 8,70 / 136 = **6,40 %** | 10 / 148 = **6,76 %** | 7,50 % |

**BFR, flux, investissements, endettement et saisonnalité (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Stocks en jours de chiffre d'affaires** | 40 / 124 × 360 = **116,13** | 44 / 136 × 360 = **116,47** | 50 / 148 × 360 = **121,62** | 100 |
| **Passifs sur contrats en jours** | 18 / 124 × 360 = **52,26** | **55,59** | 26 / 148 × 360 = **63,24** | |
| BFR (stocks + clients + autres créances − fournisseurs − acomptes − provisions pour garanties − autres dettes) | 49,00 − 40,32 = 8,68 | 54,00 − 46,32 = 7,68 | 61,00 − 55,00 = 6,00 | |
| **BFR en jours** | **25,20** | **20,33** | 6 / 148 × 360 = **14,59** | |
| **Flux de trésorerie disponible** | 10,36 − 7,26 = **3,10** | 13,90 − 8,00 = **5,90** | 15,88 − 9,00 = **6,88** | |
| **Intensité des investissements** | 7,26 / 124 = **5,85 %** | 8 / 136 = **5,88 %** | 9 / 148 = **6,08 %** | |
| **Acquisitions / amortissements des immobilisations** | 7,26 / 5,66 = **1,28** | 8 / 6,10 = **1,31** | 9 / 6,40 = **1,41** | |
| **DFN** | 30 − 14 = **16,00** | 32 − 18 = **14,00** | 34 − 22 = **12,00** | |
| **DFN / EBITDA** | **1,23** | **0,93** | 12 / 17 = **0,71** | 1,50 |
| **DFN / capitaux propres** | 16 / 63,78 = **0,25** | **0,21** | 12 / 72 = **0,17** | |

| Fin de trimestre 2026 | 31/03 | 30/06 | 30/09 | 31/12 |
|---|---:|---:|---:|---:|
| **Stocks − passifs sur contrats** | 54 − 22 = **32,00** | **29,00** | 44 − 5 = **39,00** | 50 − 26 = **24,00** |
| **Trésorerie nette des crédits de campagne** | **16,00** | **11,00** | 3 − 6 = **− 3,00** | **22,00** |

**Analyse (1 pt).**
- **L'activité** : la croissance (+ 9,68 % puis + 8,82 %) vient surtout des volumes (+ 7,69 % puis + 7,14 % de bateaux livrés) et, pour le reste, d'un effet de prix et de mix (+ 2,68 % puis + 2,26 % par bateau) : la part des catamarans à moteur, plus chers, progresse (60 à 80 bateaux). Les services croissent moins vite (+ 5,00 % puis + 4,76 %). Cette croissance régulière doit cependant être rapprochée des remises et des stocks des concessionnaires (question 1.2).
- **La rentabilité** : la marge d'EBITDA progresse chaque année (10,48 % → 11,49 %) par la dilution des charges fixes, mais reste inférieure d'un point à la référence (12,50 %), soit 1,50 M€ d'EBITDA (12,50 % × 148 − 17,00) ; la marge opérationnelle (6,76 %) reste aussi sous la référence (7,50 %).
- **Le BFR et sa saisonnalité** : les stocks sont lourds (121,62 jours, contre 100 pour la branche, soit environ 8,9 M€ de stocks en plus de la référence) et augmentent en 2026 (coques produites au-delà des livraisons, bateaux repris). Le BFR de fin d'année paraît faible (14,59 jours) parce que les acomptes des salons financent plus de la moitié des stocks au 31 décembre (26,00 M€ sur 50,00 M€ ; 63,24 jours contre 121,62), le reste étant couvert par les fournisseurs et les autres dettes d'exploitation. C'est une photographie flatteuse : le 31 décembre est le point haut de la trésorerie ; à la fin de septembre, les stocks nets des acomptes atteignent 39,00 M€ et le groupe est emprunteur net à court terme (− 3,00 M€). Le diagnostic de fin d'année sous-estime le besoin de financement moyen.
- **Les investissements et les flux** : les acquisitions représentent environ 6 % du chiffre d'affaires et 1,3 à 1,4 fois les amortissements : le groupe entretient et renouvelle son outil (moules, flotte) sans phase d'investissement lourd ; le flux lié à l'activité finance ces investissements ; le flux disponible qui reste, positif et croissant (3,10 → 6,88 M€), couvre les frais financiers, les loyers et un dividende modeste ; il restait 4,78 M€ en 2026 après frais financiers et loyers. Il ne suffira pas à financer seul le programme de 24 M€ de 2027-2028.
- **La structure financière** : la dette nette baisse (16,00 → 12,00 M€) et ne représente que 0,71 fois l'EBITDA (référence 1,50) et 0,17 fois les capitaux propres. Mais elle est mesurée au point haut de la trésorerie : les 22,00 M€ de trésorerie de fin d'année sont en grande partie les acomptes des clients (26,00 M€), qui seront consommés par la production des bateaux.
- **Conclusion** : un groupe sain, en croissance régulière, peu endetté et autofinancé ; ses faiblesses sont une marge inférieure à la branche, des stocks lourds et une structure financière qui paraît plus solide au 31 décembre qu'au cours de l'année. Priorités : réduire les stocks, rattraper la marge de référence, raisonner sur la trésorerie de septembre plutôt que de décembre.

**Réponses tolérées** : chiffre d'affaires par bateau en M€ (0,40 ; 0,41 ; 0,42) ; jours calculés sur 365 jours si la convention est annoncée ; DFN / capitaux propres en % (25,09 %, 20,69 %, 16,67 %) ; provisions pour garanties exclues du BFR et traitées comme une dette, si le choix est justifié et appliqué de façon cohérente aux trois exercices.

**Erreurs fréquentes**
- Juger le BFR de fin d'année « excellent » sans voir le rôle des acomptes ni la saisonnalité.
- Conclure à une trésorerie excédentaire de 22 M€ disponible pour les actionnaires.
- `JUR-T07` — calculs dispersés au lieu d'un tableau ; `JUR-T13` — analyse générale sans les chiffres du groupe.

Références : programme l. 465-473 et guide p. 57 (démarche du diagnostic : activité, rentabilité, structure financière et flux, comptes consolidés fournis, périmètre constant), d'après `programme/perimetre_ue2.yaml` ; F04 § 2, § 4, § 5 et § 6.

---

### 1.2 Notes IFRS : garanties, bateaux repris, remises aux concessionnaires, moules (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.2-01 | Chiffre d'affaires des bateaux avant remises 106,60, 118,40, 131,00 ; taux des remises 2,44 %, 2,87 %, 3,82 % ; variation avant remises + 11,07 % et + 10,64 %, après remises + 10,58 % et + 9,57 % ; stocks des concessionnaires 9,23 %, 11,43 %, 15,65 % des bateaux vendus ; part réglée par des reprises 3,85 %, 5,22 %, 7,14 % ; dépréciation des bateaux repris 6,67 %, 8,70 %, 13,89 % ; EBITDA après dépréciations 12,90, 14,80, 16,40 (10,40 %, 10,88 %, 11,08 %) ; garanties 1,35 %, 1,39 %, 1,75 % du chiffre d'affaires des bateaux ; coûts de garantie 3,85, 4,29, 4,67 k€ par bateau ; moules du 12 mètres : 10 k€ par coque, 0,60 M€ restant à amortir | 0,5 |
| 1.2-02 | Ce que changent les notes : croissance en partie achetée par les remises et poussée chez les concessionnaires ; une part croissante du prix payée en bateaux d'occasion, dont la perte de valeur échappe à l'EBITDA ; garanties en hausse et défaut de série ; moules amortis selon la production et risque de valeur sur un modèle remplacé ; acomptes ; conséquences pour l'analyse | 1 |

**Calculs (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Chiffre d'affaires des bateaux avant remises** | 104 + 2,60 = **106,60** | 115 + 3,40 = **118,40** | 126 + 5 = **131,00** |
| **Taux des remises de fin de saison** | 2,60 / 106,60 = **2,44 %** | **2,87 %** | 5 / 131 = **3,82 %** |
| **Variation avant remises / après remises** | | **+ 11,07 %** / **+ 10,58 %** | **+ 10,64 %** / **+ 9,57 %** |
| **Bateaux neufs en stock chez les concessionnaires / bateaux qu'ils ont vendus** | 18 / 195 = **9,23 %** | 24 / 210 = **11,43 %** | 36 / 230 = **15,65 %** |
| **Part du chiffre d'affaires des bateaux réglée par des bateaux repris** | 4 / 104 = **3,85 %** | 6 / 115 = **5,22 %** | 9 / 126 = **7,14 %** |
| **Taux de dépréciation des bateaux repris** | 0,20 / 3 = **6,67 %** | 0,40 / 4,60 = **8,70 %** | 1 / 7,20 = **13,89 %** |
| **EBITDA après dépréciations nettes des bateaux repris** | 13 − 0,10 = **12,90** (**10,40 %**) | 15 − 0,20 = **14,80** (**10,88 %**) | 17 − 0,60 = **16,40** (**11,08 %**) |
| Dotations nettes aux provisions pour garanties (dotations − reprises) | 1,40 | 1,60 | 2,20 |
| **Dotations nettes / chiffre d'affaires des bateaux** | 1,40 / 104 = **1,35 %** | **1,39 %** | 2,20 / 126 = **1,75 %** |
| **Coûts de garantie pris sur la provision par bateau livré** | 1 000 / 260 = **3,85 k€** | **4,29 k€** | 1 400 / 300 = **4,67 k€** |

**Moules du 12 mètres** : amortissement par coque = 1,20 / 120 = **10 k€** ; s'il est remplacé après 60 coques, il resterait **1,20 − 60 × 0,01 = 0,60 M€** à amortir, soit 0,60 M€ de charge supplémentaire : l'amortissement passerait à 20 k€ par coque sur les 60 coques restantes si la décision est prise maintenant, ou cette valeur devrait être dépréciée si le remplacement était décidé tard.

**Ce que changent les notes (1 pt).**
- **Note C, remises et concessionnaires** : le chiffre d'affaires est présenté net des remises estimées, ce qui traduit le prix réellement obtenu (substance) ; mais les remises augmentent plus vite que les ventes (2,44 % → 3,82 %) après le relèvement du barème de 2026 pour les gros concessionnaires. Avant remises, la croissance de 2026 était de 10,64 % ; après remises, de 9,57 % : une partie de la croissance a été achetée. Surtout, les bateaux neufs en stock chez les concessionnaires passent de 18 à 36 (15,65 % de leurs ventes) : les concessionnaires achètent ferme pour toucher la remise, sans avoir encore revendu. Le chiffre d'affaires du groupe anticipe la demande finale ; si celle-ci se retourne, les commandes des concessionnaires baisseront d'autant plus qu'ils devront écouler leurs stocks (question 1.9).
- **Note B, bateaux repris** : 7,14 % du prix des bateaux neufs est désormais payé en bateaux d'occasion, non en trésorerie ; ces bateaux s'accumulent (20 en stock, dont 7 depuis plus d'un an) et se déprécient (13,89 %). Le chiffre d'affaires retient la valeur de reprise convenue comme valeur du bateau repris : si cette estimation est optimiste, la part de la reprise qui est en réalité une remise n'est pas déduite du chiffre d'affaires et n'apparaît que plus tard, en dépréciation du stock. Or cette dépréciation est classée dans les dotations, sous l'EBITDA : l'EBITDA de 2026 inclut un prix de vente qui ne sera pas entièrement encaissé ; après déduction des dépréciations, la marge d'EBITDA n'est que de 11,08 %, et sa progression de 2025 à 2026 est réduite de plus de moitié (+ 0,20 point au lieu de + 0,46). Les stocks de bateaux repris pèsent aussi sur le BFR.
- **Note A, garanties** : la provision traduit dès la livraison le coût attendu des réparations (rattachement de la charge au chiffre d'affaires). Les dotations nettes montent à 1,75 % du chiffre d'affaires des bateaux en 2026, dont 0,50 M€ pour un défaut de collage sur un modèle à moteur : c'est un signal de qualité, avec un risque de réputation auprès des concessionnaires et des loueurs, et un coût qui pourrait dépasser la provision si le défaut s'étend. Les coûts pris sur la provision augmentent aussi par bateau (3,85 → 4,67 k€).
- **Note D, moules** : leur amortissement suit la production (5 000 € par coque) : il baisse quand la production baisse, ce qui rend le résultat opérationnel un peu moins sensible à un recul d'activité. Mais la valeur des moules dépend de la vie commerciale de chaque modèle : remplacer le 12 mètres plus tôt que prévu ajouterait 0,60 M€ d'amortissements sur une production plus courte (doublement de l'amortissement par coque), ou une dépréciation si la décision était tardive ; la valeur des moules (9,00 M€) est donc un actif risqué, lié au succès des modèles.
- **Les acomptes** (passifs sur contrats) ne sont ni du chiffre d'affaires ni une dette financière ; ils financent les stocks à la clôture (question 1.1) et reviendront en chiffre d'affaires à la livraison.
- **Au total** : les notes ne changent pas les totaux, mais elles montrent une croissance en partie poussée dans le réseau et payée en bateaux d'occasion, un EBITDA légèrement flatté par le classement des dépréciations et un risque de qualité : l'analyse doit raisonner sur l'EBITDA après dépréciations des bateaux repris et sur la demande finale, pas seulement sur les livraisons.

**Réponses tolérées** : taux des remises calculé sur le chiffre d'affaires après remises (2,50 %, 2,96 %, 3,97 %), si la définition est annoncée ; garanties rapportées au chiffre d'affaires total (1,13 %, 1,18 %, 1,49 %) ; lecture de la note B fondée sur le BFR et la trésorerie plutôt que sur l'EBITDA, si le risque de prix de reprise est identifié ; remarque selon laquelle une reprise au-dessus de la valeur du bateau devrait réduire le chiffre d'affaires (contrepartie en nature évaluée à sa valeur), valorisée.

**Erreurs fréquentes**
- Refaire l'estimation de la provision, de la dépréciation ou de la remise (exclu : les traitements sont fournis).
- Ne pas voir que les dépréciations des bateaux repris sont sous l'EBITDA.
- `JUR-T13` — notes paraphrasées sans conséquence sur l'analyse.

Références : programme l. 468 et l. 472, guide p. 58 (adapter l'analyse au référentiel IFRS, substance, approche économique de la performance, effet d'une norme sur la lecture financière, retraitements fournis), d'après `programme/perimetre_ue2.yaml` ; F04 § 1, § 2 et § 6.

---

### 1.3 Capitaux engagés, rentabilités, effet de levier et coût de la dette (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.3-01 | Capitaux engagés 79,78, 81,68, 84,00 ; rentabilité économique après impôt 6,81 %, 7,99 %, 8,93 % = marge opérationnelle après impôt 4,38 %, 4,80 %, 5,07 % × rotation 1,55, 1,67, 1,76 ; rentabilité des capitaux propres 7,34 %, 8,42 %, 9,17 % | 0,5 |
| 1.3-02 | Coût net de l'endettement 4,69 %, 5,89 %, 7,50 % ; effet de levier 0,53, 0,43, 0,24 point ; coût apparent de la dette brute 3,67 %, 3,91 %, 4,12 % | 0,5 |
| 1.3-03 | Appréciation : rentabilité économique en progrès par la marge et la rotation, mais sous la référence ; levier faible et décroissant ; coût net de la dette gonflé par la trésorerie saisonnière de fin d'année ; rentabilité des capitaux propres sous la référence ; capacité à créer de la valeur à confirmer ; leviers d'amélioration | 1 |

**Rentabilités (0,5 pt).**

| | 2024 | 2025 | 2026 | Référence |
|---|---:|---:|---:|---:|
| **Capitaux engagés** = capitaux propres + DFN | 63,78 + 16 = **79,78** | 67,68 + 14 = **81,68** | 72 + 12 = **84,00** | |
| **Rentabilité économique après impôt** | 7,24 × 0,75 / 79,78 = **6,81 %** | 8,70 × 0,75 / 81,68 = **7,99 %** | 10 × 0,75 / 84 = **8,93 %** | 10,00 % |
| **Marge opérationnelle après impôt** | 5,43 / 124 = **4,38 %** | 6,525 / 136 = **4,80 %** | 7,50 / 148 = **5,07 %** | |
| **Rotation des capitaux engagés** | 124 / 79,78 = **1,55** | 136 / 81,68 = **1,67** | 148 / 84 = **1,76** | |
| **Rentabilité des capitaux propres** | 4,68 / 63,78 = **7,34 %** | 5,70 / 67,68 = **8,42 %** | 6,60 / 72 = **9,17 %** | 11,00 % |

**Levier et coût de la dette (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Coût net de l'endettement** = frais financiers nets × 0,75 / DFN | 1,00 × 0,75 / 16 = **4,69 %** | 1,10 × 0,75 / 14 = **5,89 %** | 1,20 × 0,75 / 12 = **7,50 %** |
| **Effet de levier** = (rentabilité économique − coût net) × DFN / capitaux propres | (6,81 − 4,69) × 0,2509 = **0,53 point** | (7,99 − 5,89) × 0,2069 = **0,43 point** | (8,93 − 7,50) × 0,1667 = **0,24 point** |
| Contrôle : rentabilité économique + effet de levier | 7,34 % | 8,42 % | 9,17 % |
| **Coût apparent de la dette brute** = charges financières / dettes financières | 1,10 / 30 = **3,67 %** | 1,25 / 32 = **3,91 %** | 1,40 / 34 = **4,12 %** |

**Appréciation (1 pt).**
- **La performance opérationnelle** progresse : la rentabilité économique passe de 6,81 % à 8,93 %, par la marge (4,38 % → 5,07 % après impôt) et par la rotation des capitaux engagés (1,55 → 1,76), les capitaux engagés augmentant beaucoup moins vite que le chiffre d'affaires. Elle reste inférieure à la référence (10,00 %) : il manquerait environ 0,90 M€ de résultat opérationnel après impôt (1,07 point × 84). Les leviers sont ceux de la question 1.1 : marge (remises, garanties, bateaux repris) et stocks.
- **La performance financière** : la rentabilité des capitaux propres (9,17 %) suit la rentabilité économique et reste sous la référence (11,00 %). L'effet de levier est faible (0,24 point) et décroissant : le groupe est peu endetté. Le coût net de l'endettement paraît élevé (7,50 %) alors que la dette brute ne coûte que 4,12 % : la DFN de fin d'année est réduite par une trésorerie saisonnière (les acomptes), qui rapporte peu (0,20 M€) ; rapportés à une DFN aussi basse, les frais financiers donnent un taux qui ne mesure pas le coût réel de la dette. Sur l'année, l'endettement moyen est plus élevé (crédits de campagne en septembre) et l'effet de levier réel plus fort.
- **La création de valeur** : le dossier ne donne pas le coût du capital du groupe ; la comparaison à la référence de la branche et la progression régulière montrent une capacité à créer de la valeur en voie de consolidation, à confirmer quand les remises et les bateaux repris seront maîtrisés. Les taux exigés par le conseil (10,00 % et 8,00 %) servent à juger des projets précis, pas la rentabilité de l'ensemble.
- **Les leviers** : relever la marge d'un point (1,50 M€ d'EBITDA), réduire les stocks vers 100 jours (environ 8,9 M€ de capitaux libérés), et utiliser la capacité d'endettement pour des projets rentables plutôt que garder une trésorerie qui rapporte peu.

**Réponses tolérées** : rentabilités calculées sur des capitaux moyens si la convention est annoncée ; effet de levier calculé avec un rapport DFN / capitaux propres arrondi (écart de 0,01 point accepté) ; coût de la dette calculé sur la dette brute dans l'effet de levier si la démarche est annoncée (le contrôle par la rentabilité des capitaux propres ne tombe plus juste).

**Erreurs fréquentes**
- Conclure que la dette « coûte 7,50 % » sans voir l'effet de la trésorerie de fin d'année.
- Comparer la rentabilité des capitaux propres au taux exigé pour les nouveaux modèles.
- `JUR-T14` — effet de levier mal défini ; `JUR-T02` — formules sans interprétation.

Références : programme l. 469-473 et guide p. 58 (bilan économique, rentabilité économique et des capitaux propres, effet de levier, capacité à créer de la valeur de manière durable, comparaison avec des références sectorielles), d'après `programme/perimetre_ue2.yaml` ; F04 § 2 et § 3.

---

### 1.4 Modèle d'affaires et indicateurs de durabilité (2 pts)

| Item | Attendu | Points |
|---|---|---:|
| 1.4-01 | Modèle d'affaires et éléments extra-financiers : ressources clés (savoir-faire d'architecture navale du fondateur, moules, personnel qualifié, réseau, salons) ; enjeux qui en découlent (résines et déchets de stratification, exposition aux solvants et accidents, consommation des bateaux et transition vers l'hybride, dépendance au fondateur et succession, conduite des affaires dans le réseau et à l'export) ; gouvernance (cumul des fonctions, deux indépendants, actionnaire majoritaire familial, flottant) et parties prenantes ; lien avec les coûts, les risques et la valeur | 1 (`2.1.a`) |
| 1.4-02 | Déchets 2,00, 1,90, 1,80 t par coque ; hybrides 6,67 %, 12,86 %, 18,75 % des catamarans à moteur ; taux de fréquence 30,00, 32,00, 25,00 ; formation 15,00, 16,00, 18,00 heures par salarié ; de 2024 à 2026, déchets + 5,68 % en valeur absolue, − 10,00 % par coque | 0,5 (`2.1.b`) |
| 1.4-03 | Interprétation : intensité en baisse mais déchets absolus en hausse et peu valorisés ; résines biosourcées encore marginales ; hybride en forte progression, levier commercial et réglementaire ; accidents en baisse en 2026 mais au-dessus du secteur jusqu'en 2025 ; formation en hausse ; limites (publication volontaire, non vérifiée, sans objectifs ni émissions) | 0,5 (`2.1.b`) |

**Modèle d'affaires, gouvernance et éléments extra-financiers (1 pt).**
- **Un métier de conception, de savoir-faire et de réseau** : ALVÉSANE vend des bateaux conçus par son fondateur et son bureau d'études, fabriqués dans des moules propres à chaque modèle par un personnel qualifié et rare, et vendus par un réseau de concessionnaires et lors des salons. Les éléments extra-financiers à suivre en découlent : **matières et déchets** (résines d'origine fossile, chutes de stratification difficiles à recycler : coût, exigences des clients et des ports) ; **santé et sécurité** (vapeurs de solvants, coupures, chutes : absentéisme, recrutement difficile) ; **compétences** (formation interne, attractivité sur le littoral) ; **usage des bateaux** (consommation de gazole des catamarans à moteur, rejets dans les mouillages : la propulsion hybride est à la fois un impact réduit et un argument commercial) ; **conduite des affaires** (ventes à l'export par intermédiaires, clients fortunés étrangers, questions 1.6 et 1.7).
- **Une gouvernance de société familiale cotée** : TALMADEC Participations contrôle le conseil (quatre sièges sur sept) ; M. TALMADEC cumule les fonctions de président et de directeur général et reste le concepteur des modèles ; deux administrateurs seulement sont indépendants ; aucun comité de durabilité, aucun plan de succession publié. Au sens de la théorie de l'agence (Jensen et Meckling, 1976), le risque n'est pas tant celui de dirigeants opposés aux actionnaires que celui d'un actionnaire majoritaire dont les choix (dividende, cession d'actifs avant la transmission : questions 1.8 et 1.12) peuvent s'écarter de l'intérêt des actionnaires du flottant. La dépendance au fondateur (savoir-faire, réseau) est un risque majeur au moment de la transmission.
- **Des parties prenantes multiples** (Freeman, 1984) : clients et sociétés de location (qualité, garanties, consommation), concessionnaires (remises, stocks), salariés (sécurité, formation), territoire littoral (déchets, emploi), banque et agences de notation (question 1.5), actionnaires du flottant et salariés actionnaires.
- **Le lien avec la valeur** : déchets et résines dans les coûts d'achat et d'élimination ; accidents dans les coûts de personnel et la capacité de production ; hybride dans le chiffre d'affaires futur (question 1.10) ; gouvernance et succession dans la notation et le coût du crédit (question 1.5).

**Indicateurs (0,5 pt).**

| | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| **Déchets de stratification par coque produite** (t) | 528 / 264 = **2,00** | 543 / 286 = **1,90** | 558 / 310 = **1,80** |
| **Part des catamarans hybrides dans les catamarans à moteur livrés** | 4 / 60 = **6,67 %** | 9 / 70 = **12,86 %** | 15 / 80 = **18,75 %** |
| **Taux de fréquence des accidents du travail** | 36 × 10⁶ / 1 200 000 = **30,00** | 40 × 10⁶ / 1 250 000 = **32,00** | 32 × 10⁶ / 1 280 000 = **25,00** |
| **Heures de formation par salarié** | 11 400 / 760 = **15,00** | 12 640 / 790 = **16,00** | 14 760 / 820 = **18,00** |

De 2024 à 2026 : **déchets de stratification + 5,68 %** (558 / 528 − 1) ; **déchets par coque − 10,00 %** (1,80 / 2,00 − 1).

**Interprétation (0,5 pt).**
- **Déchets et matières** : l'intensité baisse (− 10 % par coque) mais les déchets augmentent en valeur absolue (+ 5,68 %) avec la production, et 62 % ne sont toujours pas valorisés ; les résines biosourcées progressent (6 % → 12 %) mais restent marginales : c'est le point faible relevé par l'agence (question 1.5).
- **Usage des bateaux** : la part de l'hybride triple (6,67 % → 18,75 %) et la consommation des modèles thermiques baisse (52 → 47 litres par heure) ; c'est cohérent avec le projet de 15 mètres hybride (question 1.10), qui transforme une exigence environnementale en avantage commercial.
- **Social** : le taux de fréquence était au-dessus de la moyenne du secteur (28) en 2024 et 2025 ; il passe en dessous en 2026 (25,00), en même temps que la formation augmente (18 heures par salarié) ; une seule année ne fait pas une tendance, et l'exposition aux solvants n'est pas mesurée.
- **Limites** : indicateurs publiés volontairement, sans vérification par un tiers, sans objectifs chiffrés ni trajectoire, sans mesure des émissions ; intensités qui flattent un groupe dont la production augmente. Ce sont des informations à rapprocher des coûts, des risques et des projets, non des éléments de communication.

**Réponses tolérées** : déchets exprimés en kg par coque (2 000, 1 900, 1 800) ; part de l'hybride rapportée à l'ensemble des bateaux livrés (1,54 %, 3,21 %, 5,00 %), si la définition est annoncée ; mention de la publication volontaire comme signal (Spence, 1973).

**Erreurs fréquentes**
- Présenter la baisse de l'intensité comme une baisse des déchets.
- Confondre RSE et critères ESG (`JUR-D01`) ou réciter les normes de durabilité au lieu de les relier au modèle d'affaires.
- `JUR-D02` — gouvernance décrite sans théorie de l'agence ni parties prenantes ; `JUR-T05` — performance durable absente du raisonnement.

Références : programme l. 477-489 et guide p. 59-60 (éléments extra-financiers en lien avec le modèle d'affaires, gouvernance et théorie de l'agence, valeur partenariale, lecture et interprétation des indicateurs ESG), d'après `programme/perimetre_ue2.yaml` ; F08 § 1 et § 2 ; fiche commune CSRD et ESRS § 1 et § 5 ; F10 § 3.

---

### 1.5 Score de SORVENTE Notation et notation de la Banque CORLÉVANT (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.5-01 | Score SORVENTE 52,30, catégorie C ; banque : DFN / EBITDA 0,71 → 100 ; couverture 14,17 → 100 ; marge 11,49 % → 60 ; score SORVENTE → 60 ; gouvernance 40 ; score 78, classe 2, marge 1,00 %, coût 0,20 M€ ; dégradation : 72, classe 3, 1,30 %, 0,26 M€ (+ 0,06) ; amélioration : 86, classe 1, 0,80 %, 0,16 M€ (− 0,04) | 0,5 |
| 1.5-02 | Méthode et limites : score non sollicité sur données publiques et questionnaire, critères communs à tous les secteurs, pondérations arbitraires, absence de données lue comme une faiblesse, sensibilité aux controverses ; notation bancaire dominée par les critères financiers mesurés au 31 décembre ; effet de seuil | 0,5 |
| 1.5-03 | Effets et actions : la notation fixe la marge, les garanties et l'accès au crédit ; les critères financiers sont au maximum, la marge de progrès est extra-financière et de gouvernance ; actions (succession, dissociation, comité, publication d'indicateurs et d'objectifs, dialogue avec l'agence, dispositif anticorruption) ; risque d'une controverse | 0,5 |

**Calculs (0,5 pt).**

Score de SORVENTE Notation = 40 % × 52 + 30 % × 64 + 30 % × 41 = 20,80 + 19,20 + 12,30 = **52,30**, catégorie **C** (40 à moins de 55).

| Critère de la Banque CORLÉVANT (poids) | Valeur 2026 | 2026 | Dégradation | Amélioration |
|---|---:|---:|---:|---:|
| DFN / EBITDA (30 %) | 12 / 17 = 0,71 | 100 | 100 | 100 |
| EBITDA / frais financiers nets (20 %) | 17 / 1,20 = 14,17 | 100 | 100 | 100 |
| Marge d'EBITDA (20 %) | 11,49 % | 60 | 60 | 60 |
| Score SORVENTE (20 %) | 52,30 (dégradation 46,30 ; amélioration 60) | 60 | 40 | 80 |
| Gouvernance et succession (10 %) | appréciation | 40 | 20 | 80 |
| **Score** | | 30 + 20 + 12 + 12 + 4 = **78** | **72** | **86** |
| **Classe** | | **2** | **3** | **1** |
| **Marge de la classe** | | **1,00 %** | **1,30 %** | **0,80 %** |
| **Coût annuel de la marge sur 20,00 M€** | | **0,20 M€** | **0,26 M€** (+ 0,06) | **0,16 M€** (− 0,04) |

**Méthode et limites (0,5 pt).**
- **Le score de l'agence** est un avis extérieur, non sollicité, fondé sur les publications du groupe et un questionnaire, avec des critères communs à tous les secteurs et des pondérations choisies par l'agence ; les agences divergent souvent entre elles. Une information absente est lue comme une faiblesse (aucune mesure des émissions, aucune donnée sur les solvants) : un groupe qui publie peu est mal noté, ce qui ne veut pas dire qu'il se comporte mal. Le score résume en un chiffre des réalités hétérogènes ; ses trois notes séparées sont plus utiles que le score global (la gouvernance, à 41, tire le score vers le bas). Depuis 2026, l'activité des fournisseurs de notations ESG est encadrée par un règlement européen (transparence des méthodes, notes E, S et G distinctes, indépendance) ; le groupe peut faire corriger une erreur factuelle.
- **La notation de la banque** est une grille interne qui mélange critères financiers (70 %) et extra-financiers (30 %, dont le score d'une agence) ; les ratios sont mesurés au 31 décembre, point haut de la trésorerie (question 1.1) : la DFN / EBITDA de septembre serait moins favorable. La grille crée des effets de seuil (un score de 74 ou de 75 change la marge) et reprend sans recul le score de l'agence.

**Effets et actions (0,5 pt).**
- **L'accès au crédit et son coût** : la classe fixe la marge des concours renouvelés, et les garanties exigées en classe 5 ; elle conditionne aussi la disposition de la banque à financer le programme de 24 M€ et la transmission. L'enjeu chiffré est modeste (0,04 à 0,06 M€ par an sur 20 M€), mais il s'applique à tout nouveau concours et se cumule avec l'image du groupe auprès des fonds de valeurs responsables.
- **Où se trouve la marge de progrès** : les deux critères d'endettement sont déjà au maximum ; la marge d'EBITDA (60) progresserait avec le rattrapage de la référence (12 % donnerait 80) ; l'essentiel du gain possible est extra-financier et de gouvernance. Les actions de l'hypothèse d'amélioration répondent exactement aux points faibles relevés : publier un plan de succession, dissocier les fonctions de président et de directeur général (ce qui prépare aussi la transmission), créer un comité chargé de la durabilité, publier des émissions et des objectifs, mesurer l'exposition aux solvants, et dialoguer avec l'agence.
- **Le risque de controverse** : une affaire de blanchiment ou de corruption (questions 1.6 et 1.7) ferait perdre une classe à elle seule : le coût d'une conduite des affaires défaillante dépasse largement la commission d'un agent ou le prix d'un bateau.

**Réponses tolérées** : score de la banque exprimé sur 5 (3,90 ; 3,60 ; 4,30) si les seuils sont convertis de la même façon ; coût de la marge exprimé en écart seulement ; tout plan d'action argumenté.

**Erreurs fréquentes**
- Confondre la notation extra-financière de l'agence et la notation de crédit de la banque.
- Calculer le score sans en discuter la méthode, ou critiquer la méthode sans calcul (`JUR-T10`).
- `JUR-T13` — actions générales sans lien avec les points faibles relevés.

Références : programme l. 490 et guide p. 60-61 (mesures ESG et scoring, calcul d'un score sur une grille fournie, influence de la notation sur les conditions de crédit), d'après `programme/perimetre_ue2.yaml` ; F08 § 3 ; F09 § 2.2.

---

### 1.6 La commande du catamaran de 16 mètres (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.6-01 | Signaux : client non identifié derrière une société d'un pays tiers sans associés connus ; paiements fractionnés par trois sociétés tierces de pays différents ; 30 000 € en espèces, trente fois le plafond applicable à une société ; remboursement demandé vers une quatrième société ; urgence, livraison dans un autre pays, supplément offert, absence de négociation ; bien de grande valeur, facile à revendre et à déplacer : risque d'utiliser le bateau pour placer et transformer des fonds d'origine illicite | 0,5 |
| 1.6-02 | Conduite à tenir et rôle de la banque : refuser les espèces ; identifier le client, la société et ses associés ; n'accepter qu'un paiement du compte de l'acheteur ; rembourser seulement au compte d'origine ; refuser l'urgence et le changement de destination sans justification ; consigner et informer la banque ; renoncer à défaut ; la banque assujettie exerce sa vigilance, examine les fonds, déclare son soupçon à Tracfin, qui analyse et peut s'opposer ou transmettre ; le cabinet assujetti aussi ; conséquences d'une acceptation | 0,5 |

**Les signaux (0,5 pt).**
- **L'acheteur réel est inconnu** : la commande passe par TERVIALE Holdings Ltd, société d'un pays hors de l'Union européenne dont M. BRESSIGNY se dit seulement « le représentant » et dont il ne présente pas les associés : on ne sait pas qui paie ni qui possède le bateau.
- **Le paiement est fractionné et passe par des tiers** : l'acompte de 435 000 € (30 % de 1 450 000 €) arriverait en trois virements de 135 000 € de trois sociétés de trois pays différents, sans lien apparent avec l'acheteur, et 30 000 € en espèces, alors que le paiement en espèces d'une société est plafonné à 1 000 € : c'est trente fois le plafond, et un commerçant qui accepterait plus de 10 000 € en espèces deviendrait lui-même soumis aux obligations de vigilance. Le remboursement demandé vers le compte d'une quatrième société, en cas d'annulation, permettrait de transformer des fonds douteux en un virement d'ALVÉSANE, d'apparence propre.
- **Le comportement est inhabituel** : urgence (trois mois au lieu de neuf), livraison dans un autre pays, supplément offert pour prendre le bateau d'un autre client, aucune négociation du prix. Un catamaran de 1,45 M€ est un bien de grande valeur, mobile, facile à revendre : il peut servir à placer et à dissimuler des fonds d'origine criminelle (placement, empilage, intégration).
- L'« aubaine » vue par le directeur commercial est précisément ce qui doit alerter : un prix non négocié et une urgence payée font partie du schéma.

**Conduite à tenir et rôle de la banque (0,5 pt).**
- **ALVÉSANE**, qui n'est pas soumise aux obligations de lutte contre le blanchiment, doit pourtant se protéger : refuser tout paiement en espèces ; demander l'identité de l'acheteur réel, les documents de TERVIALE Holdings et de ses associés, et l'origine des fonds ; n'accepter qu'un paiement unique du compte de l'acheteur (ou de sa société, si elle est identifiée) ; prévoir que tout remboursement se fera au compte d'origine ; refuser de détourner le bateau d'un autre client et de livrer dans un autre pays sans justification ; consigner les échanges, en informer la direction générale, Mme ESTORVAL et la Banque CORLÉVANT. Sans réponses satisfaisantes, renoncer à la vente.
- **La banque**, assujettie, doit connaître ses clients et exercer une vigilance constante sur les opérations : des fonds reçus de sociétés tierces de plusieurs pays pour un même bateau sont des opérations inhabituelles qu'elle examine de façon renforcée ; si elle a de bonnes raisons de soupçonner que les fonds proviennent d'une infraction, elle adresse une **déclaration de soupçon à Tracfin**, la cellule de renseignement financier nationale, composée d'agents habilités par le ministre chargé de l'économie, qui reçoit et analyse ces déclarations, peut s'opposer à l'exécution d'une opération et transmettre les faits à la justice. La banque n'informe pas son client de sa déclaration. Le **cabinet d'expertise comptable**, lui aussi assujetti, exerce sa propre vigilance sur les opérations de son client.
- **Les enjeux d'une acceptation** : fonds bloqués, bateau saisi ou impossible à livrer, perte de la relation bancaire, poursuites contre les personnes impliquées, et une controverse qui ferait chuter la notation (question 1.5) au moment de la transmission ; 1,45 M€ de chiffre d'affaires ne valent pas ce risque.

**Réponses tolérées** : mention d'un paiement par crédit documentaire ou par une garantie bancaire de l'acheteur, si le principe (paiement venant d'un acheteur identifié) est respecté ; mention de la vigilance renforcée pour des pays à risque, sans les nommer.

**Erreurs fréquentes**
- Affirmer qu'ALVÉSANE doit elle-même déclarer à Tracfin : ce sont la banque et le cabinet, assujettis, qui déclarent.
- Accepter les espèces « dans la limite du plafond » d'un particulier : la commande est passée par une société.
- Développer le détail des textes ou des sanctions (exclu : principes seulement) ; `JUR-T13` — signaux récités sans application au cas.

Références : programme l. 496 et guide p. 62 (enjeux et objectifs de la LCB-FT, vigilance, connaissance du client, déclaration de soupçon, rôle de Tracfin, conséquences d'un manquement ; détail procédural et pénal exclu), d'après `programme/perimetre_ue2.yaml` ; F09 § 3 ; fiche commune Sapin II, LCB-FT et MiCA § 2.2 à § 2.4.

---

### 1.7 La demande de l'agent commercial (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.7-01 | Commission 8 % × 6,40 = 0,51 M€ (512 000 €), soit 53,33 % de la marge attendue (0,96 M€), marge restante 0,45 M€ ; à 3 %, 0,19 M€, écart 0,32 M€ ; risque de corruption : commission élevée sans prestation, payée dans un pays tiers, par un intermédiaire qui revendique l'accès aux décideurs d'un acheteur public, refus de l'évaluation ; une partie de la commission pourrait rémunérer un agent public (corruption active par intermédiaire) | 0,5 |
| 1.7-02 | Ce qu'impose le dispositif : cartographie (risque élevé), évaluation de l'intermédiaire avant tout contrat, code de conduite (pas de paiement sans prestation réelle et documentée, compte dans le pays de la prestation), contrôles comptables, formation, alerte ; décision : refuser ou exiger un contrat conforme ; conséquences : sanctions, exclusion des marchés, notation, banques, cours, transmission ; le dispositif ne vaut que s'il est appliqué | 0,5 |

**Chiffrage et risque (0,5 pt).**
- Commission demandée = 8 % × 6,40 = **0,51 M€** (512 000 €) ; marge opérationnelle attendue = 15 % × 6,40 = **0,96 M€** ; la commission en absorberait **53,33 %** et ne laisserait que **0,45 M€** (448 000 €). Une commission habituelle de 3 % coûterait **0,19 M€** (192 000 €) : l'écart (**0,32 M€**) ne correspond à aucune prestation décrite.
- **Le risque** : une « commission de succès » élevée, sans contrat de prestations, versée dans un pays tiers à un intermédiaire qui revendique l'accès « aux personnes qui comptent » chez un acheteur public étranger et qui refuse toute évaluation, présente les signes classiques d'une rémunération destinée en partie à un agent public pour obtenir le marché : ce serait, pour le groupe, une corruption active par l'intermédiaire de l'agent. Il n'est pas demandé de rechercher quelle infraction serait constituée : il suffit d'identifier le risque et ses conséquences.

**Le dispositif et les conséquences (0,5 pt).**
- **Ce qu'impose le dispositif** : le groupe entre dans le champ de l'obligation de prévention de la loi Sapin II (plus de 500 salariés, chiffre d'affaires consolidé de plus de 100 M€) et s'est doté des mesures requises ; encore faut-il les appliquer. Sa propre cartographie classe ce type de vente en risque élevé : l'intermédiaire doit être évalué avant tout engagement (identité, associés, réputation, compétences) ; le code de conduite interdit tout paiement sans prestation réelle, décrite par un contrat et payée à un prix normal sur un compte au nom de l'agent dans le pays de la prestation ; les contrôles comptables doivent repérer les commissions anormales ; les commerciaux non formés doivent l'être ; tout salarié peut utiliser le dispositif d'alerte. La pression commerciale (« nos concurrents en ont tous un ») ne justifie aucune exception : le directeur commercial ne peut pas décider seul.
- **Décision recommandée** : refuser la demande telle quelle ; ne recourir à un agent que s'il accepte l'évaluation, un contrat de prestations précises et une rémunération proportionnée (2 à 3 %) versée dans le pays E ; à défaut, répondre seul à l'appel d'offres ou y renoncer. Perdre un marché de 0,96 M€ de marge coûte moins que ses conséquences.
- **Les conséquences d'une acceptation** : poursuites contre la société et ses dirigeants dans plusieurs pays ; sanction de l'autorité de contrôle si le dispositif se révèle inappliqué ; exclusion des marchés publics ; dommage de réputation auprès des clients, des concessionnaires et des loueurs ; controverse qui dégraderait la note de gouvernance de l'agence et la classe bancaire (question 1.5 : + 0,06 M€ par an au moins) ; baisse du cours d'une société cotée ; enfin, défiance de tout repreneur ou investisseur au moment de la transmission, qui exigerait des garanties ou baisserait son prix. La corruption détruit de la valeur bien au-delà de la commission versée.

**Réponses tolérées** : mention du devoir d'alerte et de la protection du lanceur d'alerte ; recommandation de faire valider tout contrat d'intermédiaire à l'export par la conformité et le comité d'audit.

**Erreurs fréquentes**
- Analyser la commission comme une simple charge commerciale à rentabiliser.
- Rechercher les infractions constituées ou détailler les sanctions (exclu).
- `JUR-T13` — mesures générales sans lien avec la cartographie et la procédure du groupe.

Références : programme l. 495 et l. 497-498, guide p. 62 (risques de corruption active et passive, prévention par le dispositif anticorruption, conséquences sur la performance, la confiance et la réputation ; recherche des infractions exclue), d'après `programme/perimetre_ue2.yaml` ; F09 § 4.1 et § 4.2 ; fiche commune Sapin II, LCB-FT et MiCA § 1.2 et § 1.4.

---

### 1.8 Dividende demandé par M. TALMADEC avant la transmission (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.8-01 | Résultat par action 0,78 €, 0,95 €, 1,10 € ; dividende 0,30 €, 0,38 €, 0,44 € (direction) ou 0,77 € (fondateur) ; taux de distribution 38,46 %, 40,00 %, 40,00 % ou 70,00 % ; rendement 2,88 %, 3,11 %, 3,20 % ou 5,60 % ; montant 2,64 ou 4,62 ; TALMADEC Participations 1,53 ou 2,68, fonds des salariés 0,11 ou 0,18, public 1,00 ou 1,76 ; 55,23 % ou 96,65 % du flux disponible après frais et loyers (4,78) ; DFN / EBITDA 0,86 ou 0,98 | 0,5 |
| 1.8-02 | Appréciation et signal : résultat réel mais trésorerie de fin d'année saisonnière (3,00 M€ et crédits de campagne en septembre) ; besoins de 2027-2028 ; flux disponible absorbé ; flottant attaché à la régularité ; neutralité et frictions, signal (Spence, Ross), effet cliquet, financement hiérarchique ; signal ambigu avant la transmission (extraction de liquidités par le majoritaire, agence) ; recommandation | 0,5 |

**Calculs (0,5 pt).**

| | 2024 | 2025 | 2026 (direction) | 2026 (fondateur) |
|---|---:|---:|---:|---:|
| **Résultat par action** | 4,68 / 6 = **0,78 €** | 5,70 / 6 = **0,95 €** | 6,60 / 6 = **1,10 €** | **1,10 €** |
| **Dividende par action** | **0,30 €** | **0,38 €** | **0,44 €** | **0,77 €** |
| **Taux de distribution** | 0,30 / 0,78 = **38,46 %** | **40,00 %** | **40,00 %** | **70,00 %** |
| **Rendement du dividende** | 0,30 / 10,40 = **2,88 %** | 0,38 / 12,20 = **3,11 %** | 0,44 / 13,75 = **3,20 %** | 0,77 / 13,75 = **5,60 %** |
| **Montant distribué** | 1,80 | 2,28 | **2,64** | **4,62** |
| **TALMADEC Participations** (58 %) | | | **1,53** | **2,68** |
| **Fonds des salariés** (4 %) | | | **0,11** | **0,18** |
| **Public** (38 %) | | | **1,00** | **1,76** |
| **Part du flux disponible après frais et loyers** (6,88 − 1,20 − 0,90 = 4,78) | | | **55,23 %** | **96,65 %** |
| **DFN / EBITDA après versement** | | | 14,64 / 17 = **0,86** | 16,62 / 17 = **0,98** |

**Appréciation, signal et recommandation (0,5 pt).**
- **Ce que permettent le résultat et la trésorerie** : le résultat est réel et la dette reste faible même après un dividende de 70 % (0,98 fois l'EBITDA). Mais la trésorerie de 22 M€ invoquée par M. TALMADEC est celle du 31 décembre, faite des acomptes des clients ; à la fin de septembre, elle n'était que de 3,00 M€ avec 6,00 M€ de crédits de campagne : un dividende de 4,62 M€ versé en juillet serait financé par la dette de campagne. Il absorberait 96,65 % du flux disponible de 2026, alors que le groupe doit financer en 2027-2028 un programme de 24 M€, peut-être le catamaran de 15 mètres (8 M€) et environ 9 M€ par an d'acquisitions courantes. Le supplément demandé (1,98 M€) ne serait pas financé par le produit de la flotte, dont la cession détruirait de la valeur (question 1.12).
- **Le signal et les théories** : dans un marché parfait, la politique de dividende ne change pas la valeur (Modigliani et Miller, 1961) ; mais les frictions (coût d'une dette supplémentaire, asymétrie d'information, coûts d'agence) la rendent significative. Le dividende est un signal (Spence, 1973 ; Ross, 1977, qui étudie le signal par l'endettement, rapproché du dividende par le programme) : un bond de 0,38 € à 0,77 € (+ 102,63 %) serait lu comme l'annonce de résultats durablement plus élevés, et l'effet cliquet rendrait difficile de revenir ensuite à 40 %, ce que les actionnaires du flottant, attachés à la régularité, sanctionneraient. Selon le financement hiérarchique (Myers et Majluf, 1984), distribuer l'autofinancement pour emprunter ensuite renchérit le financement.
- **Avant la transmission** : la demande vient de l'actionnaire majoritaire, qui recevrait 2,68 M€ au lieu de 1,53 M€ juste avant de céder ou de transmettre ses titres ; le marché et les futurs repreneurs pourraient y voir une extraction de liquidités plutôt qu'une confiance dans l'avenir (conflit d'agence entre majoritaire et minoritaires, Jensen et Meckling, 1976). Les deux administrateurs indépendants doivent veiller à l'intérêt de tous les actionnaires.
- **Recommandation** : retenir la proposition de la direction financière (0,44 €, 40 %), dans la continuité, ou un dividende un peu supérieur sans engagement de taux, en expliquant au marché la politique suivie pendant le programme d'investissement. Toute recommandation argumentée est acceptée.

**Réponses tolérées** : taux de distribution calculés sur les montants (1,80 / 4,68 = 38,46 %) ; rendement de 2026 calculé sur un autre cours s'il est justifié ; recommandation d'un dividende exceptionnel non reconductible, si son caractère ponctuel et son financement sont discutés.

**Erreurs fréquentes**
- Juger le dividende sur la trésorerie de clôture sans voir la saisonnalité.
- Appliquer la neutralité de Modigliani et Miller sans discuter les frictions.
- `JUR-I04` — opposer revenu immédiat et renforcement des fonds propres sans auteurs ni chiffres du cas.

Références : programme l. 542-546 et guide p. 67-68 (dividende comme outil de répartition de la valeur et signal, neutralité de Modigliani et Miller, effet cliquet, frictions, arbitrage distribution et réinvestissement), d'après `programme/perimetre_ue2.yaml` ; F05 § 2 ; F10 § 2 et § 3.

---

### 1.9 Cygne noir et prévisions du fondateur (0,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.9-01 | Définition (Taleb, 2007) : événement hors du champ des attentes, à impact extrême, expliqué après coup ; le plan prolonge dix ans de croissance sans recul (biais de représentativité, ancrage sur le passé récent) ; le marché a connu des chutes brutales de 40 % et 55 % ; ce que cela impose : scénarios extrêmes, marges de sécurité, coûts flexibles, trésorerie de précaution et lignes confirmées, prudence sur le dividende et les stocks des concessionnaires, prix de transmission qui ne capitalise pas une croissance continue | 0,5 |

- **La notion** : un cygne noir (Taleb, 2007) est un événement qui sort du champ des attentes fondées sur le passé, dont l'impact est extrême et que l'on rationalise après coup comme s'il avait été prévisible. Les prévisions fondées sur la moyenne des années récentes l'ignorent par construction.
- **Le plan de M. TALMADEC** prolonge dix années de croissance (+ 8 % par an, sans recul) : c'est extrapoler une série favorable (biais de représentativité, Kahneman et Tversky, 1973), alors que la note de la direction commerciale rappelle des chutes brutales des commandes (− 40 % puis − 55 % d'une saison à l'autre) qu'aucune moyenne ne montre. Le métier y est très exposé : achats de loisir reportables, concessionnaires qui ont déjà du stock (36 bateaux, question 1.2), acomptes qui disparaissent si les salons se vident.
- **Ce que cela impose** : ne pas fonder la transmission ni la politique financière sur un seul scénario ; construire des scénarios de chute brutale et vérifier que le groupe y survit (coûts fixes, stocks, crédits de campagne) ; garder une trésorerie de précaution et des lignes confirmées plutôt que distribuer la trésorerie de fin d'année (question 1.8) ; limiter les stocks chez les concessionnaires ; rendre une partie des coûts flexible ; se méfier d'un prix de transmission qui capitaliserait une croissance continue. Il s'agit de rendre le groupe robuste, non de prévoir l'imprévisible.

**Réponses tolérées** : mention du biais d'excès de confiance ou du biais de disponibilité, si le lien avec le plan est fait ; calcul illustratif du chiffre d'affaires de 2036 dans le plan (148 × 1,08¹⁰ = 319,52 M€).

**Erreurs fréquentes**
- Confondre un cygne noir avec un risque élevé déjà identifié et probabilisé (le scénario « accueil réservé » de la question 1.11 n'en est pas un).
- Exposé psychologique général sans lien avec le plan et la trésorerie (`JUR-T13`).

Références : programme l. 573-576 et guide p. 74 (biais cognitifs, cygnes noirs, mobilisation pour nuancer les décisions financières ; approfondissement technique exclu), d'après `programme/perimetre_ue2.yaml` ; F06 § 4.2 et § 4.3 ; F10 § 1.

---

### 1.10 Catamaran de 15 mètres : VAN, TRI, indice de profitabilité et délai de récupération actualisé (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.10-01 | Facteurs à 10 % : 0,9091 ; 0,8264 ; 0,7513 ; 0,6830 ; 0,6209 ; 0,5645 ; flux actualisés 1,09 ; 1,90 ; 2,03 ; 1,91 ; 1,55 ; 1,69 ; valeur actuelle 10,18 ; VAN 2,18 ; indice de profitabilité 1,27 | 0,5 |
| 1.10-02 | TRI 17,83 % (VAN de 0,20 à 17 % et de − 0,04 à 18 %) ; cumul des flux actualisés 6,93 à la fin de l'année 4 et 8,48 à la fin de l'année 5 ; délai de récupération actualisé 4,69 ans | 0,5 |
| 1.10-03 | Conclusion : projet rentable selon le plan (VAN positive, TRI au-dessus de 10 %), mais récupération tardive (4,69 ans sur 6) ; création de valeur de 0,36 € par action ; flux de la direction commerciale, à confronter aux scénarios (question 1.11) ; cohérence avec le modèle d'affaires (hybride) ; durée de vie d'un modèle et risque des moules | 0,5 |

**VAN et indice de profitabilité (0,5 pt).**

| Année | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Flux | 1,20 | 2,30 | 2,70 | 2,80 | 2,50 | 3,00 | |
| Facteur à 10 % | 0,9091 | 0,8264 | 0,7513 | 0,6830 | 0,6209 | 0,5645 | |
| Flux actualisé | 1,09 | 1,90 | 2,03 | 1,91 | 1,55 | 1,69 | **10,18** |
| Cumul (flux actualisés non arrondis) | 1,09 | 2,99 | 5,02 | 6,93 | 8,48 | 10,18 | |

**VAN** = 10,18 − 8,00 = **2,18 M€** ; **indice de profitabilité** = 10,18 / 8,00 = **1,27**.

**TRI et délai de récupération actualisé (0,5 pt).**
- **TRI** : VAN de 0,20 à 17 % et de − 0,04 à 18 % ; par interpolation, 17 % + 0,20 / 0,24 × 1 % ≈ **17,83 %**.
- **Délai de récupération actualisé** : le cumul atteint 6,93 à la fin de l'année 4 et 8,48 à la fin de l'année 5 ; il manque 8,00 − 6,93 = 1,07, récupérés en 1,07 / 1,55 = 0,69 année : **4,69 ans**.

**Conclusion (0,5 pt).**
- Selon le plan, le catamaran de 15 mètres crée de la valeur : VAN de 2,18 M€ (0,36 € par action), TRI de 17,83 % au-dessus du taux exigé de 10 %, chaque euro investi rapporte 1,27 € actualisé. Il prolonge la stratégie du groupe (part de l'hybride en forte hausse, question 1.4) et répond aux attentes environnementales des clients et des ports.
- Mais l'investissement n'est récupéré qu'après 4,69 ans sur une vie de 6 ans : la création de valeur repose sur les dernières années, les plus incertaines pour un modèle nouveau ; les moules (3,20 M€) n'ont pas de valeur de reprise et perdraient leur valeur si le modèle échouait (question 1.2, note D). Les flux viennent de la direction commerciale, qui porte le projet : ils doivent être confrontés aux scénarios du premier salon (question 1.11) et au risque d'un retournement du marché (question 1.9).

**Réponses tolérées** : TRI à 0,1 point près ; indice de profitabilité défini comme 1 + VAN / investissement (même résultat) ; délai de récupération actualisé arrondi à 4,7 ans ou exprimé en années et mois (4 ans et 8 mois environ) ; valeur actuelle de 10,17 et VAN de 2,17 si les flux actualisés sont arrondis avant d'être additionnés.

**Erreurs fréquentes**
- Calculer un délai de récupération simple (3,64 ans) au lieu du délai actualisé.
- Oublier la récupération du BFR dans le flux de l'année 6 ou l'ajouter une seconde fois.
- `JUR-T04` — erreur de facteur d'actualisation ou d'interpolation du TRI.

Références : programme l. 643-645 et guide p. 80-81 (VAN, TRI, indice de profitabilité, délai de récupération simple et actualisé, interprétation de la création de valeur), d'après `programme/perimetre_ue2.yaml` ; F01 § 4.

---

### 1.11 Deux scénarios de commandes au premier salon (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.11-01 | Facteur des années 1 à 6 : 4,3552 ; VAN accueil favorable 2,18 ; accueil réservé 2,18 − 1,10 × 4,3552 = − 2,61 ; espérance 0,50 ; écart-type 2,29 ; coefficient de variation 4,56 ; probabilité d'une VAN négative 0,35 | 0,5 |
| 1.11-02 | Comparaison et décision : espérance positive mais quatre fois plus faible que la VAN du plan ; risque élevé (une chance sur trois de détruire 2,61 M€) ; seuil de probabilité d'environ 55 % ; le plan ne présentait que le scénario favorable ; décision : lancer sous conditions (précommandes, maîtrise des coûts de moules, essais) ou retravailler le projet | 0,5 |

**VAN probabilisée (0,5 pt).** Facteur d'actualisation des années 1 à 6 à 10 % : 0,9091 + 0,8264 + 0,7513 + 0,6830 + 0,6209 + 0,5645 = **4,3552**.

| Scénario | Probabilité | VAN |
|---|---:|---:|
| Accueil favorable (plan) | 0,65 | **2,18** |
| Accueil réservé | 0,35 | 2,18 − 1,10 × 4,3552 = **− 2,61** |

- **Espérance de la VAN** = 0,65 × 2,18 + 0,35 × (− 2,61) = **0,50 M€**.
- **Variance** = 0,65 × (2,18 − 0,50)² + 0,35 × (− 2,61 − 0,50)² = 5,22 ; **écart-type = 2,29 M€**.
- **Coefficient de variation** = 2,2850 / 0,5015 = **4,56** (VAN non arrondies, facteurs à quatre décimales ; 4,55 avec les facteurs exacts).
- **Probabilité d'une VAN négative** = **0,35**.

**Comparaison et décision (0,5 pt).**
- L'espérance de la VAN reste positive (0,50 M€, soit 0,08 € par action), mais elle est plus de quatre fois inférieure à la VAN du plan (2,18 M€) : le plan ne présentait que le scénario favorable. Le risque est élevé : un coefficient de variation de 4,56 et une chance sur trois de détruire 2,61 M€ ; dans le scénario réservé, les flux ne remboursent même pas l'investissement. Le projet n'est préférable au statu quo que si la probabilité d'accueil favorable dépasse environ 55 % (2,61 / (2,18 + 2,61) = 54,49 % ; 54,53 % avec les VAN non arrondies) : la marge de sécurité est faible par rapport à l'estimation de 65 %.
- **Décision** : le projet peut être lancé, mais en réduisant le risque avant d'engager les 8 M€ : recueillir des intentions de commande des concessionnaires et des loueurs avant le salon, présenter le prototype en avant-première, limiter le coût des moules (pièces communes avec les modèles existants), s'assurer que la nouveauté ne se fait pas au détriment des ventes des autres modèles à moteur. Si ces éléments faisaient baisser la probabilité d'un accueil favorable, il faudrait retravailler le projet plutôt que le lancer en l'état. Dans tous les cas, ce scénario défavorable reste un risque identifié et probabilisé, distinct d'un retournement brutal du marché (question 1.9).

**Réponses tolérées** : variance calculée avec les VAN arrondies (même résultat, 5,22) ; VAN du scénario réservé recalculée flux par flux (même résultat à 0,01 près) ; coefficient de variation de 4,54 à 4,58 selon les arrondis des facteurs et des VAN (4,56 avec les facteurs à quatre décimales et les VAN non arrondies).

**Erreurs fréquentes**
- Appliquer la baisse de flux à l'investissement ou à une seule année.
- Calculer l'écart-type avec des poids égaux ou sur n − 1 au lieu des probabilités.
- `JUR-T13` — conclusion sans lien avec la méthode de construction du plan.

Références : programme l. 646-647 et guide p. 81 (milieu probabilisable, scénarios, espérance et écart-type de la VAN), d'après `programme/perimetre_ue2.yaml` ; F01 § 5.

---

### 1.12 Cession de la flotte de location (1 pt)

| Item | Attendu | Points |
|---|---|---:|
| 1.12-01 | Facteurs à 8 % : 0,9259 ; 0,8573 ; 0,7938 ; 0,7350 ; 0,6806 ; valeur actuelle des flux conservés 16,23 (total des flux actualisés non arrondis ; 2,59 ; 2,31 ; 2,06 ; 1,84 ; 7,42) ; plus-value 16,00 − 15,00 − 0,20 = 0,80 ; impôt 0,20 ; produit net 15,60 ; valeur détruite − 0,63 M€, soit − 0,10 € par action ; prix minimal 16,84 M€ | 0,5 |
| 1.12-02 | Conclusion : une plus-value comptable n'est pas une création de valeur ; la cession détruit de la valeur au prix proposé, avant même la perte de la vitrine commerciale ; motif du fondateur (financer le dividende) non pertinent ; négocier au-dessus de 16,84 M€ et compenser la vitrine, ou refuser | 0,5 |

**Calculs (0,5 pt).**

| Année | 1 | 2 | 3 | 4 | 5 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Flux de la flotte conservée (année 5 : 2,40 + 8,50) | 2,80 | 2,70 | 2,60 | 2,50 | 10,90 | |
| Facteur à 8 % | 0,9259 | 0,8573 | 0,7938 | 0,7350 | 0,6806 | |
| Flux actualisé | 2,59 | 2,31 | 2,06 | 1,84 | 7,42 | **16,23** (total des flux actualisés non arrondis) |

| | Montant (M€) |
|---|---:|
| Prix proposé | 16,00 |
| Plus-value = 16,00 − 15,00 − 0,20 | **0,80** |
| Impôt sur la plus-value (25 %) | **0,20** |
| **Produit net** = 16,00 − 0,20 − 0,20 | **15,60** |
| Valeur actuelle des flux de la flotte conservée | 16,23 |
| **Valeur créée (détruite) par la cession** | **− 0,63** |
| **Par action** (6 000 000 actions) | **− 0,10 €** |
| **Prix minimal** : 0,75 × P − 0,75 × 0,20 + 0,25 × 15,00 = 16,23 | **16,84** |

**Conclusion (0,5 pt).**
- La cession dégagerait une plus-value comptable (0,80 M€), mais elle détruirait de la valeur : ALVÉSANE renoncerait à des flux qui valent 16,23 M€ au taux de 8 % exigé pour la location, contre 15,60 M€ nets de frais et d'impôt. La plus-value compare le prix à une valeur comptable ; la création de valeur compare le produit net aux flux futurs évités.
- Le calcul ne retient pas tout : la flotte sert de vitrine (un client sur dix a d'abord loué un catamaran ALVÉSANE), ce qui augmenterait encore la valeur de la conservation ; à l'inverse, la cession réduirait les capitaux engagés de 15 M€ et rendrait le groupe moins exposé à l'activité de location, au moment où il doit financer son programme.
- Le motif de M. TALMADEC (apporter des liquidités pour le dividende, question 1.8) n'est pas un critère : vendre un actif sous sa valeur pour distribuer, juste avant la transmission, réduirait la valeur que recevront le repreneur et les actionnaires du flottant.
- **Réponse recommandée** : refuser l'offre au prix de 16,00 M€ ; ne l'accepter qu'au-delà de 16,84 M€ et avec un accord qui préserve la vitrine (engagement du loueur d'acheter des bateaux neufs ALVÉSANE, maintien de l'entretien par Services, marque visible). Toute recommandation argumentée est acceptée.

**Réponses tolérées** : valeur actuelle calculée sans actualiser séparément la revente (même résultat) ; valeur par action arrondie à − 0,10 € ou exprimée à trois décimales (− 0,105 €) ; prix minimal exprimé à 0,01 près selon les arrondis intermédiaires ; valeur actuelle de 16,22, valeur détruite de − 0,62 M€ et prix minimal de 16,83 M€ si les flux actualisés sont arrondis avant d'être additionnés.

**Erreurs fréquentes**
- Conclure à une création de valeur à partir de la plus-value comptable.
- Oublier l'impôt sur la plus-value ou les frais de cession, ou actualiser au taux de 10 % des nouveaux modèles.
- `JUR-T13` — conclusion sans les éléments non chiffrés (vitrine, salariés repris, motif du fondateur).

Références : programme l. 648 et guide p. 81 (arbitrage conserver ou vendre : flux futurs évités, valeur de cession, coûts associés ; lecture de la VAN comme création de valeur), d'après `programme/perimetre_ue2.yaml` ; F01 § 4.
