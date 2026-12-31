# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 146

**DOSSIER 2 – ARCHITECTURER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE LOGISTIQUE (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 49, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2029. Le groupe DORMENAC distribue du matériel électrique, de plomberie, de chauffage et de génie climatique aux professionnels du bâtiment et de la maintenance : 31 000 clients actifs, pour l'essentiel des électriciens, des plombiers-chauffagistes et des entreprises de génie climatique, mais aussi les services de maintenance d'industriels et de collectivités. Sa société de tête, DORMENAC Distribution, est une société par actions simplifiée fondée en 1979, dont le siège et la plateforme logistique principale sont à Vernistal, une ville moyenne du centre-est de la France ; elle est détenue à 84 % par la famille fondatrice, au travers d'une holding, et à 16 % par 52 cadres. En mars 2027, elle a racheté la totalité du capital d'HALDREVIN, un distributeur régional de plomberie, de chauffage et de génie climatique qui exploite 18 agences et son propre entrepôt. Le groupe compte 88 agences, ouvertes de 7 h à 18 h du lundi au samedi midi, qui associent un comptoir de vente, une zone de libre-service et un stock ; il propose 140 000 références de 650 fabricants. En 2028, il a réalisé un chiffre d'affaires de 560 M€ (470 M€ pour DORMENAC Distribution et 90 M€ pour HALDREVIN), dont 46 % au comptoir des agences, 36 % par des livraisons sur les chantiers et 18 % par son site et son application de commande en ligne pour les professionnels. Il emploie 1 480 salariés : 1 060 dans les agences (dont 140 technico-commerciaux itinérants), 260 dans la logistique (dont 120 chauffeurs-livreurs) et 160 au siège. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « Cap Chantier 2032 », adopté en 2028, fixe quatre objectifs : devenir le partenaire des installateurs dans la rénovation énergétique (pompes à chaleur, panneaux solaires, bornes de recharge), avec des services de dimensionnement, de devis et de préparation des chantiers ; livrer sur les chantiers en moins de trois heures dans les grandes agglomérations et porter la commande en ligne à 30 % du chiffre d'affaires ; intégrer HALDREVIN et ouvrir dix agences ; réduire l'empreinte environnementale des livraisons, des emballages et du système d'information. La direction des systèmes d'information, de 40 personnes, gère le progiciel de gestion du négoce utilisé depuis 2015 (achats, stocks, ventes, prix, facturation), hébergé dans la salle informatique du siège ; le logiciel de gestion de la plateforme logistique, automatisée depuis 2026 ; le logiciel de gestion des tournées et les terminaux des chauffeurs ; le logiciel de gestion de la relation client des technico-commerciaux ; un outil décisionnel ; la messagerie et la bureautique, en mode SaaS. Le site et l'application de commande en ligne sont gérés par une équipe de la direction commerciale. Depuis 2026, les factures du groupe sont émises et reçues par une plateforme agréée de facturation électronique. HALDREVIN garde son propre progiciel, sa salle informatique et une équipe informatique de 6 personnes. Les dépenses du système d'information du groupe se sont élevées à environ 9,5 M€ en 2028.

Vous êtes le directeur (la directrice) administratif et financier du groupe, en poste depuis 2027 et rattaché(e) à la directrice générale, Mme Agnès FALCORANE. Le président, M. Édouard DORMENAC, est le fils du fondateur ; le directeur des systèmes d'information, M. Yannick SORVANDE, vous est rattaché. La directrice générale vous confie trois travaux : aligner, organiser et outiller le système d'information du groupe (dossier 1) ; architecturer, analyser et gouverner les données et piloter la performance logistique (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe DORMENAC et chiffres clés

Le groupe DORMENAC distribue du matériel électrique, de plomberie, de chauffage et de génie climatique aux professionnels du bâtiment et de la maintenance. Sa société de tête, DORMENAC Distribution, est une société par actions simplifiée fondée en 1979 ; son siège et sa plateforme logistique principale sont à Vernistal, une ville moyenne du centre-est de la France. Son capital est détenu à 84 % par la famille fondatrice, au travers d'une holding, et à 16 % par 52 cadres. En mars 2027, elle a racheté la totalité du capital d'HALDREVIN, un distributeur régional de plomberie, de chauffage et de génie climatique. Le président est M. Édouard DORMENAC, fils du fondateur ; la directrice générale est Mme Agnès FALCORANE ; M. Yannick SORVANDE est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2028, clos le 31 décembre 2028, est le dernier exercice clos.

**DORMENAC en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Clients | 31 000 clients professionnels actifs : électriciens, plombiers-chauffagistes, entreprises de génie climatique, services de maintenance d'industriels et de collectivités |
| Agences | 88, dont les 18 agences d'HALDREVIN ; ouvertes de 7 h à 18 h du lundi au samedi midi ; chacune associe un comptoir de vente, une zone de libre-service et un stock |
| Offre | 140 000 références de 650 fabricants |
| Logistique | plateforme logistique principale à Vernistal, automatisée depuis 2026 ; entrepôt propre d'HALDREVIN |
| Chiffre d'affaires | 560 M€, dont DORMENAC Distribution 470 M€ et HALDREVIN 90 M€ |
| Répartition du chiffre d'affaires | comptoir des agences 46 % ; livraisons sur les chantiers 36 % ; site et application de commande en ligne pour les professionnels 18 % |
| Salariés | 1 480 : 1 060 dans les agences (dont 140 technico-commerciaux itinérants), 260 dans la logistique (dont 120 chauffeurs-livreurs), 160 au siège |
| Direction des systèmes d'information | 40 personnes, au siège |
| Équipe informatique d'HALDREVIN | 6 personnes |
| Dépenses du système d'information du groupe | environ 9,5 M€ |

**Le système d'information en quelques lignes**

- un progiciel de gestion du négoce, utilisé depuis 2015 (achats, stocks, ventes, prix, facturation), hébergé dans la salle informatique du siège ;
- un logiciel de gestion de la plateforme logistique, automatisée depuis 2026 ;
- un logiciel de gestion des tournées et les terminaux des chauffeurs ;
- un logiciel de gestion de la relation client des technico-commerciaux ;
- un outil décisionnel ;
- la messagerie et la bureautique, en mode SaaS ;
- le site et l'application de commande en ligne pour les professionnels, gérés par une équipe de la direction commerciale ;
- une plateforme agréée de facturation électronique, par laquelle les factures du groupe sont émises et reçues depuis 2026 ;
- chez HALDREVIN : un progiciel propre, une salle informatique propre et une équipe informatique de 6 personnes.

**Le plan stratégique « Cap Chantier 2032 » (2028)**

1. Devenir le partenaire des installateurs dans la rénovation énergétique (pompes à chaleur, panneaux solaires, bornes de recharge), avec des services de dimensionnement, de devis et de préparation des chantiers.
2. Livrer sur les chantiers en moins de trois heures dans les grandes agglomérations et porter la commande en ligne à 30 % du chiffre d'affaires.
3. Intégrer HALDREVIN et ouvrir dix agences.
4. Réduire l'empreinte environnementale des livraisons, des emballages et du système d'information.

### ANNEXE 2.1 – Trois besoins de données (note de M. Yannick SORVANDE, directeur des systèmes d'information, au directeur (à la directrice) administratif et financier, avril 2029)

Trois directions me demandent, chacune, « une base de données » pour 2030. Ce sont trois besoins de nature différente ; je souhaite que nous choisissions pour chacun l'architecture adaptée, et que ces architectures travaillent ensemble.

**Besoin 1 – Un référentiel unique des produits (demandé par la direction des achats et la direction de l'offre)**

- Le catalogue de DORMENAC Distribution, tenu dans le progiciel de gestion du négoce, compte 140 000 références : c'est l'offre du groupe. Le progiciel d'HALDREVIN en tient 45 000 : environ 36 000 (80 %) désignent des produits également au catalogue de DORMENAC Distribution, mais sous d'autres codes, d'autres libellés et d'autres familles ; les 9 000 autres (20 %) sont des produits que leurs fabricants ne fabriquent plus, restés actifs dans le progiciel de la filiale.
- Les 650 fabricants envoient leurs données (prix publics, caractéristiques techniques, poids et dimensions, photos, notices) dans des formats différents : environ 150 utilisent un format commun à la profession ; les 500 autres envoient des tableurs de présentations diverses ou des catalogues à lire et à ressaisir.
- Environ 8 000 fiches de produits sont créées ou modifiées chaque mois. Les acheteurs créent les références dans le progiciel avec leur prix ; l'équipe du commerce en ligne ajoute ses propres descriptions et photos dans l'outil du site.
- Sur les 140 000 fiches, 42 000 (30 %) n'ont ni poids ni dimensions, et beaucoup n'ont pas les caractéristiques techniques que les installateurs cherchent en ligne (puissance, tension, diamètre de raccordement).

**Besoin 2 – L'analyse des ventes et des marges sur cinq ans (demandée par la direction administrative et financière et la direction commerciale)**

- La directrice générale veut suivre les ventes et les marges commerciales par agence, par famille de produits et par client, mois par mois, sur les cinq dernières années (2024 à 2028), et comparer les agences d'HALDREVIN à celles de DORMENAC Distribution.
- Le groupe facture environ 6 millions de lignes de vente par an, soit environ 30 millions sur cinq ans.
- L'outil décisionnel ne lit que le mois en cours et le mois précédent, directement dans le progiciel de négoce ; il ne lit pas le progiciel d'HALDREVIN. Pour le reste, deux contrôleurs de gestion font des extractions des deux progiciels et les rapprochent dans des tableurs : ils y passent huit jours par mois, et deux directions présentent rarement le même chiffre d'affaires pour la même famille de produits.

**Besoin 3 – Les données des opérations logistiques (demandées par Mme Laure ABRESSAC, directrice de la logistique)**

- Les automates de la plateforme logistique produisent environ 3 millions d'événements par jour (passages de bacs, pesées, arrêts et alertes des convoyeurs).
- Les terminaux des 120 chauffeurs-livreurs envoient leur position toutes les 30 secondes pendant les tournées, soit environ 150 000 positions par jour, et enregistrent environ 1 500 preuves de livraison par jour (heure d'arrivée, signature, photo du matériel déposé).
- Depuis 2028, les installateurs peuvent joindre à leurs commandes en ligne des photos du chantier (accès, emplacement prévu du matériel) : environ 2 000 photos par jour, en forte hausse.
- Mme ABRESSAC veut conserver ces données pour les explorer : repérer les causes des retards, les chantiers difficiles d'accès, les arrêts des automates, et préparer la livraison en moins de trois heures. Elle ne sait pas encore quelles analyses seront utiles. Aujourd'hui, ces données restent chacune dans son logiciel et ne sont jamais rapprochées des commandes ni des produits.

Aucun nom de produit ni de logiciel, aucun modèle de données, aucune requête, aucun détail technique des échanges, aucune option d'hébergement et aucun chiffrage du projet ne sont attendus.

### ANNEXE 2.2 – Le pilote « libre-service élargi et retrait en casiers » (extraits de la présentation de M. Stéphane CORVALEC, directeur commercial, au comité de direction, et résultats du pilote, avril 2029)

**A. Le pilote**

En octobre 2027, la direction commerciale a lancé un pilote dans 20 des 88 agences : un libre-service agrandi, et des casiers installés devant l'agence, où les installateurs retirent à toute heure le matériel commandé en ligne. Les 20 agences pilotes ont été choisies par la direction commerciale parmi des agences volontaires : 16 sont situées dans une grande agglomération (contre 15 des 50 autres agences de DORMENAC Distribution) ; 12 ont été ouvertes ou rénovées entre 2024 et 2026 (contre 5 des 50 autres). Les 18 agences d'HALDREVIN ne sont pas comparées : leurs ventes sont tenues dans un autre progiciel.

**B. Les résultats (2028 par rapport à 2026, année précédant le pilote)**

| Indicateur | 20 agences pilotes | 50 autres agences de DORMENAC Distribution |
|---|---|---|
| Chiffre d'affaires de l'agence (ventes au comptoir et commandes retirées à l'agence ou en casiers) | 70 M€ en 2026, 80 M€ en 2028 (+ 14 %) | 150 M€ en 2026, 159 M€ en 2028 (+ 6 %) |
| dont agences d'une grande agglomération | 16 agences : 60 M€, puis 69 M€ (+ 15 %) | 15 agences : 50 M€, puis 56 M€ (+ 12 %) |
| dont autres agences | 4 agences : 10 M€, puis 11 M€ (+ 10 %) | 35 agences : 100 M€, puis 103 M€ (+ 3 %) |
| Nombre de clients actifs de l'agence | + 12 % | + 3 % |
| Panier moyen | + 2 % | + 3 % |
| Part des commandes retirées en casiers en 2028 | 9 % | sans objet |

Part des commandes des agences pilotes retirées en casiers, par trimestre :

| 2027 T4 | 2028 T1 | 2028 T2 | 2028 T3 | 2028 T4 | 2029 T1 |
|---|---|---|---|---|---|
| 3 % | 6 % | 8 % | 10 % | 12 % | 13 % |

Moment du retrait en casiers en 2028 : pendant les heures d'ouverture de l'agence (de 7 h à 18 h du lundi au vendredi, de 7 h à midi le samedi), 40 % ; avant 7 h, 35 % ; après 18 h, le samedi après-midi et le dimanche, 25 %.

**C. Extraits de la présentation de M. Stéphane CORVALEC**

- « Je commence par le chiffre qui résume tout : + 40 % de chiffre d'affaires à l'agence pilote de Vernistal-Est. »
- « Je vous présente les 12 agences pilotes dont le chiffre d'affaires a progressé de plus de 10 % ; les 8 autres ont connu des difficultés locales, travaux de voirie ou départ d'un vendeur, qui ne disent rien du concept. »
- « Le pilote a fait gagner huit points de croissance. Je propose de l'étendre aux 88 agences en 2030, HALDREVIN comprise. »

Aucun calcul statistique, aucune tarification et aucun calcul de rentabilité ne sont attendus.

### ANNEXE 2.3 – Cinq situations sur les données (extraits de comptes rendus de réunions de direction, janvier à avril 2029)

1. **Les camions mal chargés** : le logiciel de gestion des tournées calcule le chargement de chaque camion à partir du poids et des dimensions des produits. Quand ces données manquent, il retient des valeurs par défaut. Au premier trimestre 2029, environ 400 livraisons ont été reportées au lendemain parce que le matériel ne tenait pas dans le camion prévu. Les acheteurs disent que ces données « ne sont pas leur travail » ; la logistique constate les erreurs sans pouvoir corriger les fiches.
2. **Les positions des chauffeurs** : le logiciel de gestion des tournées conserve toutes les positions des chauffeurs-livreurs depuis 2026. Elles servent à annoncer aux installateurs l'heure d'arrivée du camion. Personne n'a fixé leur durée de conservation, et elles sont consultables par tous les agents d'exploitation de la plateforme et par les 70 agences de DORMENAC Distribution.
3. **L'export des prix nets** : en janvier 2029, la veille de sa démission, un technico-commercial a exporté du logiciel de gestion de la relation client la liste de ses 250 clients, avec leurs prix nets négociés ; il a rejoint un distributeur concurrent. Chacun des 140 technico-commerciaux peut consulter et exporter les prix nets de tous les clients du groupe.
4. **Les données de vente convoitées** : un fabricant de pompes à chaleur et un fabricant de matériel électrique proposent de payer, chaque trimestre, le détail des ventes de leurs produits par client installateur (nom de l'entreprise, quantités, commune du chantier). Beaucoup de ces installateurs sont des artisans qui exercent en nom propre. La direction des achats y voit « une recette facile ».
5. **Les données d'HALDREVIN** : depuis le rachat, les clients, les produits et les prix d'HALDREVIN restent dans le progiciel de la filiale, et personne au groupe n'en répond. Environ 4 000 clients d'HALDREVIN sont aussi clients de DORMENAC Distribution, avec d'autres codes et d'autres conditions. Quand le contrôle de gestion demande une donnée, l'équipe informatique de la filiale répond « selon ses disponibilités ».

Le groupe n'a aucune instance consacrée aux données : chaque direction décide seule pour les applications qu'elle utilise.

Aucune analyse juridique, aucun droit de la concurrence et aucune évaluation financière des données ne sont attendus.

### ANNEXE 2.4 – Le tableau de bord de la logistique et des livraisons (extrait du tableau de bord mensuel et constats de Mme Laure ABRESSAC, directrice de la logistique, avril 2029)

**A. Les indicateurs du tableau de bord**

| Indicateur | Définition | Cible (fixée en 2024) | Moyenne de 2028 |
|---|---|---|---|
| Taux de service de la plateforme | lignes de commande préparées complètes / lignes commandées | 95 % | 97 % |
| Livraisons à l'heure | camions partis de la plateforme à l'heure prévue / camions partis | 90 % | 96 % |
| Commandes livrées complètes | commandes livrées sans produit manquant / commandes livrées | 92 % | 93 % |
| Coût moyen d'une livraison | coûts de la logistique des livraisons / nombre de livraisons | 60 € | 58 € |
| Réclamations sur les livraisons | réclamations des installateurs / 1 000 livraisons | 10 | 12 |

**B. Constats**

- Le tableau de bord a été créé en 2024, avant l'automatisation de la plateforme ; ses indicateurs et ses cibles n'ont jamais été revus.
- Il ne porte que sur la plateforme de Vernistal et les livraisons de DORMENAC Distribution : l'entrepôt et les livraisons d'HALDREVIN n'y figurent pas.
- Le groupe livre environ 1 500 commandes par jour sur les chantiers. En 2028, la moitié des réclamations sur les livraisons portaient sur un camion arrivé en retard sur le chantier. Un relevé fait en mars 2029 à partir des preuves de livraison horodatées montre que 80 % des camions sont arrivés sur le chantier dans le créneau annoncé à l'installateur, alors que l'indicateur « livraisons à l'heure » affiche 96 %.
- Depuis janvier 2029, la livraison en moins de trois heures est proposée à l'essai dans deux agglomérations ; aucun indicateur ne la mesure.
- Rien n'est mesuré sur l'empreinte environnementale des livraisons, alors que les terminaux des chauffeurs enregistrent les tournées.
- Le tableau de bord est envoyé par courriel le 10 de chaque mois au comité de direction et aux responsables d'agence. Aucune réunion ne l'examine ; aucune action n'est décidée ni suivie à partir de ses chiffres.

Aucune analyse d'écarts, aucune refacturation et aucun calcul de coût ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des installateurs et de leurs salariés, des particuliers chez qui ont lieu les chantiers et des salariés du groupe (dont les positions des chauffeurs) sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; les données d'un artisan qui exerce en nom propre sont des données personnelles |
| Monétisation des données personnelles | publication de l'autorité de contrôle française du 17 novembre 2025 sur la monétisation des données personnelles | céder un droit de propriété sur ses données personnelles n'est pas possible dans le cadre légal actuel : une donnée personnelle n'est pas une marchandise |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | la qualité d'une donnée s'apprécie selon des critères, dont l'exactitude, la complétude, l'unicité, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les données de référence et les données maîtres, les entrepôts de données et l'informatique décisionnelle) autour de la gouvernance des données ; on y associe les rôles de propriétaire et d'intendant des données |
| Amélioration continue | roue de Deming (planifier, faire, vérifier, agir), notion de cours | un dispositif de pilotage se revoit en boucle : on fixe les objectifs et les indicateurs, on les met en œuvre, on mesure leur utilité et leurs résultats, puis on ajuste les indicateurs, les cibles et les actions |

Aucune analyse juridique n'est attendue.

### Travail à faire

Le groupe DORMENAC décrit ses produits dans deux catalogues incomplets, analyse ses ventes par extractions et laisse dormir les données de sa logistique ; son directeur commercial veut généraliser un pilote sur la foi de résultats choisis ; aucune règle ne dit qui répond des données, combien de temps on les garde ni à qui on peut les vendre ; le tableau de bord de la logistique affiche de bons résultats que démentent les arrivées sur les chantiers. La directrice générale vous demande d'architecturer, d'analyser et de gouverner les données du groupe et de piloter la performance de sa logistique. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les architectures des données du groupe (4 points)**

Présentez l'entrepôt de données, le lac de données, l'architecture hybride (*lakehouse*) et le référentiel de données maîtres, et comparez-les selon quatre critères : leur finalité, la nature des données qu'ils accueillent, le moment où la structure des données est définie et leurs exigences de gouvernance. Retenez ensuite, à partir de l'annexe 2.1, l'architecture adaptée à chacun des trois besoins, en justifiant chaque choix par les données de l'annexe. Montrez enfin comment ces architectures s'articulent et indiquez celle qui doit être mise en place en premier. Aucun nom de produit, aucun modèle de données, aucune requête et aucun chiffrage du projet ne sont attendus.

**2.2 – Le diagnostic du pilote d'agences (3,5 points)**

Présentez les règles de choix d'une représentation visuelle et les biais qui menacent un diagnostic. Choisissez ensuite, à partir de l'annexe 2.2, une représentation pour chacun des trois messages suivants destinés au comité de direction, en justifiant votre choix : la croissance du chiffre d'affaires des agences pilotes comparée à celle des autres agences, à type d'agence comparable ; la montée du retrait en casiers depuis le lancement du pilote ; la répartition des retraits en casiers selon le moment de la journée. Rédigez enfin un diagnostic argumenté du pilote, qui relève deux biais de la présentation du directeur commercial, distingue corrélation et causalité et conclut sur sa proposition de généralisation. Aucun calcul statistique n'est attendu.

**2.3 – La gouvernance stratégique de la donnée (2 points)**

Présentez les composantes d'une gouvernance stratégique de la donnée. Proposez ensuite, à partir des annexes 2.3 et 2.5, la gouvernance des données du groupe : ses principes, ses instances et ses rôles, puis une mesure appliquée au cas pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation et le cycle de vie des données. Aucune analyse juridique et aucune évaluation financière des données ne sont attendues.

**2.4 – La revue du tableau de bord de la logistique (2,5 points)**

Présentez la revue d'un dispositif de pilotage et la roue de Deming. Relevez ensuite, à partir de l'annexe 2.4, quatre faiblesses du tableau de bord de la logistique et des livraisons. Proposez les étapes de sa revue selon la roue de Deming (une action par étape), la façon dont ses cibles seront révisées, et un nouvel indicateur défini par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.
