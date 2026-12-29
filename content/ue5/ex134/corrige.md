# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 134 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire et dictionnaire de données ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, tableau de bord et indicateurs ; § 7, corrélation et causalité), F09 performance du SI (§ 4.1, structure du tableau de bord du SI et axes ; § 4.2, indicateurs à cinq champs, dont la résolution au premier contact et la durée moyenne de réparation ; § 4.3, critique d'un suivi), F02 (§ 1, norme, référentiel et solution ; § 5, ITIL), F12 (MTBF et MTTR), F15 § 1 (délégué à la protection des données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 La qualité des données des clients | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 4 |
| 2.2 Les méthodes d'analyse au service de la saison longue | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model | 4 |
| 2.3 Le cycle de vie et la gouvernance des données des séjours | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2,5 |
| 2.4 Le tableau de bord du centre de services en saison | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2,5 |
| **Dossier 2 – Fiabiliser, analyser et gouverner les données et piloter le support** |  | **13** |

Répartition indicative : connaissances (dimensions de la qualité des données et dictionnaire ; méthodes d'analyse descriptive, exploratoire, prédictive et prescriptive ; science des données et informatique décisionnelle ; étapes du cycle de vie ; gouvernance des données selon le DAMA-DMBOK ; indicateurs de performance et de qualité du SI) environ 2,75 points (les items 2.1-1, 2.2-1, 2.2-2 et 2.4-1, la moitié des items 2.1-5 et 2.3-4, le quart de l'item 2.3-1) ; analyse des annexes et recommandations environ 10,25 points, soit près de 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 2.1 – La qualité des données des clients (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », diagnostic d'un fichier de clients alimenté par cinq canaux selon les dimensions de la qualité (ISO/IEC 25012), dictionnaire de données de deux attributs, règles de maintien de la qualité, rôles de propriétaire et d'intendant. Limites : aucun schéma de données, aucune requête, aucun modèle de données ; le programme de fidélité est un fait, pas un projet à arbitrer ; les ressaisies sont ici des causes de défauts de qualité, pas des ruptures d'un parcours à cartographier (dossier 1).

**Annexes mobilisées** : annexe 2.1 (dix fiches : Émilie CHAVRONNET sous quatre fiches créées par le centre d'appels, le site, l'accueil et une plateforme, dont une au nom « CHAVRONET » et une au prénom « E. », accord pour les offres « non » puis « oui » ; Joris HOLSTEDE sous deux fiches, pays « Hollande » et « NL », téléphone « 06 XX XX XX 88 » sans indicatif ; Anja WENDELHOF ressaisie depuis un voyagiste sans adresse ni téléphone ; Marc DELVAUQUE avec une adresse sans extension de domaine ; deux dates « 01/01/1900 » ; contrôle de 2 000 fiches sur environ 1,6 million : 17 % de clients sous plusieurs fiches, 29 % d'adresses de relais, 24 % de téléphones sans indicatif, 46 % de dates de naissance vides et 3 % à « 01/01/1900 », 38 % de cases des offres vides, 41 graphies pour 12 pays ; clients résidant hors de France : 27 % des séjours ; constats de Mme BRUSCAMBEL ; programme de fidélité qui sera lancé en mai 2029, qui reconnaîtra le client par son adresse électronique, premières récompenses en 2030 ; offres de mars et de novembre par courriel dès l'automne 2029) ; annexe 2.5 (ISO/IEC 25012, DAMA-DMBOK, RGPD) ; annexe 1.1 (ventes directes à 70 %, saison de mars à novembre, logiciel de réservation, gestionnaire de canaux, site et application).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Dimensions de la qualité des données (exactitude, complétude, cohérence, actualité, accessibilité selon ISO/IEC 25012 ; unicité) et rôle d'un dictionnaire de données | 0,5 |
| 2 | Quatre défauts du fichier des clients, chacun rattaché à une dimension, illustré par l'extrait ou le contrôle, avec sa cause et sa conséquence pour le groupe | 1,5 |
| 3 | Entrée du dictionnaire de données pour deux attributs : définition, type et format, domaine de valeurs ou règle, caractère obligatoire, source, propriétaire, sensibilité (0,5 par attribut) | 1 |
| 4 | Deux règles de maintien de la qualité, appliquées aux canaux de l'annexe | 0,5 |
| 5 | Rôles du propriétaire (décide) et de l'intendant (applique) des données des clients, attribués au sein du groupe | 0,5 |

Quatre défauts complets (dimension, illustration, cause, conséquence) donnent les 1,5 point de l'item 2 ; un défaut sans cause ni conséquence vaut la moitié d'un défaut complet.

**Réponse attendue**

**Les dimensions de la qualité et le dictionnaire de données** (0,5 pt) : une donnée est de qualité si elle est apte à l'usage qu'on en attend. ISO/IEC 25012, norme qui décrit un modèle de qualité des données (annexe 2.5), en retient notamment l'**exactitude** (la valeur correspond à la réalité), la **complétude** (les valeurs attendues sont renseignées), la **cohérence** (les valeurs ne se contredisent pas et suivent le même format d'un canal à l'autre), l'**actualité** (la valeur est encore valable au moment de l'usage) et l'**accessibilité** ; l'**unicité** (un objet du réel n'est représenté qu'une fois) est une dimension usuelle (F07 § 8.3). Le **dictionnaire de données** décrit chaque donnée par son nom, sa définition, son type et son format, son domaine de valeurs ou sa règle, sa source, son propriétaire et sa sensibilité (F07 § 1) : il fixe une définition commune que tous les canaux appliquent. Il ne se confond pas avec un modèle de données, qui représente les objets et leurs liens. Le fichier des clients de VARENGEOL n'a ni l'un ni l'autre : chaque canal remplit la fiche à sa façon.

**Quatre défauts du fichier des clients** (1,5 pt), parmi les suivants :

| Défaut | Dimension | Illustration (annexe 2.1) | Cause | Conséquence pour le groupe |
|---|---|---|---|---|
| Un même client sous plusieurs fiches | unicité | Émilie CHAVRONNET sous quatre fiches (centre d'appels, site, accueil, plateforme), dont « CHAVRONET » et « E. » ; Joris HOLSTEDE, Anja WENDELHOF et Marc DELVAUQUE sous deux fiches ; 17 % des fiches contrôlées | à l'accueil, création d'une fiche sans recherche quand la file attend ; au centre d'appels, recherche sur le nom exact ; réservations des plateformes et des voyagistes jamais rapprochées des fiches existantes | séjours éclatés entre plusieurs fiches : le programme de fidélité ne cumulera pas les séjours depuis 2019 ; nombre de clients surestimé ; un client reçoit deux fois la même offre, ou aucune |
| Adresse électronique de relais des plateformes | exactitude et actualité (l'adresse n'est valable que jusqu'à la fin du séjour) | « relais-7f3k2@plateforme-a.exemple » ; 29 % des fiches ; aucune adresse pour les clients des voyagistes | les plateformes transmettent une adresse de relais par le gestionnaire de canaux ; personne ne demande l'adresse personnelle à l'arrivée | client injoignable après le séjour : pas d'offre de mars et de novembre, pas de reconnaissance par le programme de fidélité, qui identifie le client par son adresse ; frein direct à l'objectif de 70 % de ventes directes |
| Pays saisi en texte libre | cohérence (et exactitude du format) | « France », « FR », « Fr. » ; « Hollande », « NL » ; 41 graphies pour 12 pays | liste fermée sur le site, texte libre dans le logiciel de réservation à l'accueil et au centre d'appels | provenance inexploitable : impossible de compter les clients étrangers (27 % des séjours) et de cibler les offres par pays et par langue (question 2 du gérant, annexe 2.2) |
| Téléphone sans indicatif | exactitude et cohérence | « 06 XX XX XX 88 » de M. HOLSTEDE, résidant aux Pays-Bas, ressemble à un mobile français ; 24 % des fiches | aucun format imposé dans le logiciel | client étranger injoignable ; rapprochement des doublons par le téléphone faussé |
| Date de naissance vide ou fictive | complétude et exactitude | 46 % de dates vides, 3 % à « 01/01/1900 » (Mme CHAVRONNET, M. DELVAUQUE) | champ obligatoire à l'accueil seulement, contourné par une valeur fictive ; finalité inconnue (« personne ne sait à quoi elle sert ») | donnée inutilisable et trompeuse ; si elle ne sert à aucune finalité, elle ne devrait pas être collectée (données limitées à ce qui est nécessaire : RGPD, annexe 2.5) |
| Accord pour les offres vide ou contradictoire | complétude et cohérence | 38 % de cases vides ; Mme CHAVRONNET « non » au centre d'appels, « oui » sur le site, sans date | case absente des réservations des plateformes et des voyagistes, question jamais posée à l'accueil, réponse non datée | impossible de savoir à qui envoyer les offres de mars et de novembre : risque d'écrire à un client qui a refusé, ou de se priver de clients qui acceptent |

La cause commune est **organisationnelle** : cinq canaux créent des fiches avec des règles différentes, et « personne n'est chargé du fichier des clients ».

**L'entrée du dictionnaire de données pour deux attributs** (1 pt, 0,5 par attribut). Exemple :

| Rubrique | Pays de résidence | Adresse électronique de contact |
|---|---|---|
| Définition | pays de l'adresse de résidence habituelle du client, déclaré par lui | adresse personnelle que le client donne pour recevoir les messages du groupe (confirmation, offres s'il les accepte, programme de fidélité) ; elle se distingue de l'**adresse de relais** d'une plateforme, rangée dans un attribut distinct et valable jusqu'à la fin du séjour |
| Type et format | code à deux lettres choisi dans une liste fermée (« FR », « NL », « DE », « BE »…), libellé affiché dans la langue de l'écran | texte, format contrôlé (un identifiant, « @ », un domaine avec son extension) ; adresse vérifiée par un message de confirmation |
| Domaine de valeurs ou règle | uniquement les codes de la liste ; aucune saisie libre ; détermine l'indicatif du téléphone proposé par défaut | une seule fiche active par adresse (clé de rapprochement des doublons) ; une adresse de relais n'est jamais enregistrée comme adresse de contact |
| Caractère obligatoire | obligatoire pour toute fiche | obligatoire pour les réservations directes ; demandée à l'arrivée aux clients des plateformes et des voyagistes, sans obligation |
| Source | client (site, application), conseiller du centre d'appels, accueil du domaine, plateforme (code converti à l'arrivée par le gestionnaire de canaux) | client, conseiller ou accueil ; jamais la plateforme |
| Propriétaire | direction commerciale | direction commerciale |
| Sensibilité | donnée personnelle (RGPD) | donnée personnelle (RGPD) |

**Deux règles de maintien de la qualité** (0,5 pt), parmi :
- **rechercher avant de créer** : dans tous les canaux, une recherche approchée (nom proche, adresse, téléphone) est obligatoire avant toute création ; les réservations des plateformes et des voyagistes sont rapprochées des fiches existantes à leur arrivée ; les doublons existants sont fusionnés par l'intendant, en commençant par les clients venus depuis trois ans ;
- **les mêmes contrôles à la saisie dans tous les canaux** : liste fermée des pays, téléphone au format international avec indicatif, format de l'adresse contrôlé, adresse de relais rangée à part ;
- **demander à l'arrivée ce que les plateformes ne transmettent pas** : adresse personnelle et accord pour les offres, enregistré avec sa date et son canal ; la réponse la plus récente prévaut ;
- **ne collecter que l'utile** : retirer l'obligation de la date de naissance à l'accueil, ou ne plus la collecter si aucune finalité n'est fixée ;
- **mesurer chaque mois** la qualité du fichier (part des clients sous plusieurs fiches, part des fiches avec une adresse de contact valide, part des fiches où l'accord pour les offres est renseigné), suivie par l'intendant et présentée au propriétaire.

**Le propriétaire et l'intendant des données des clients** (0,5 pt) : le DAMA-DMBOK décrit ces deux rôles (annexe 2.5 ; F07 § 8.1 et 8.2).
- **Propriétaire : la direction commerciale**, qui utilise le fichier pour les offres et le programme de fidélité. Elle **décide** : définitions du dictionnaire, niveau de qualité attendu (cibles des indicateurs), règles de saisie imposées aux canaux, droits d'accès, usages autorisés des données.
- **Intendante : Mme Nathalie BRUSCAMBEL, responsable de la relation client**, qui connaît les canaux et leurs défauts. Elle **applique** au quotidien : tient le dictionnaire, mesure la qualité, fusionne les doublons, forme les conseillers et les équipes d'accueil, relaie les corrections auprès des référents informatiques des domaines.
- La DSI, et l'éditeur qui héberge le logiciel de réservation, en sont les **dépositaires** : ils paramètrent les contrôles et gardent les données, sans décider de leur usage.

**Réponses tolérées**
- Autres attributs décrits dans le dictionnaire (téléphone, accord pour les offres, date de naissance avec sa finalité, canal de création), si toutes les rubriques sont renseignées.
- Défaut de l'adresse « marc.delvauque@exemple », sans extension de domaine, rattaché à l'exactitude.
- Adresse de relais rattachée à la complétude (l'adresse personnelle manque), si la conséquence est vue.
- Direction générale ou gérant proposé comme propriétaire, si le rôle de décision est bien décrit ; un référent par domaine proposé comme intendant local, coordonné par la responsable de la relation client.
- Référentiel unique des clients (données de référence) proposé comme cible, s'il s'appuie sur les règles et les rôles demandés.

**Erreurs fréquentes**
- *Dimensions récitées sans les relier aux fiches de l'annexe* (`JUR-T01`) ; *défauts cités sans les chiffres ni les exemples de l'extrait* (`JUR-T08`).
- *Dictionnaire de données confondu avec un modèle de données*, ou *schéma de données, requête de dédoublonnage* — exclus par l'énoncé (`JUR-T07`).
- *Solution réduite à un nettoyage ponctuel* : sans contrôle à la saisie dans chaque canal ni responsable, les doublons reviennent dès la saison suivante.
- *DSI présentée comme propriétaire des données des clients* : elle en est dépositaire ; gouvernance confondue avec la gestion courante du SI.
- *Arbitrage du programme de fidélité ou cartographie du parcours du client* — hors de la question (dossier 1).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012 (2008), modèle de qualité des données | exactitude, complétude, cohérence, actualité, accessibilité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| Dictionnaire de données ; unicité | rubriques d'un dictionnaire ; dimension usuelle | F07 § 1 et § 8.3 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | propriétaire et intendant des données ; qualité et données de référence parmi les onze domaines | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | données exactes, limitées à ce qui est nécessaire, en principe | `rgpd` ; annexe 2.5 | en vigueur |

---

### 2.2 – Les méthodes d'analyse au service de la saison longue (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », quatre questions de la gérance associées aux analyses descriptive, exploratoire, prédictive et prescriptive, science des données distinguée de l'informatique décisionnelle, corrélation distinguée de la causalité, conditions d'organisation dans un groupe très saisonnier sans spécialiste des données. Limites : aucun calcul statistique, aucune requête, aucun nom de produit, aucune grille de prix ; ni chaîne de traitement à décrire, ni outils à comparer, ni graphiques à critiquer ; la tarification relève de l'UE 3 et la gestion des compétences n'est pas à traiter.

**Annexes mobilisées** : annexe 2.2 (quatre questions du gérant : bilan 2028 par domaine et par canal, groupes de clients semblables, réservations attendues en mars et en novembre sans historique, offres à proposer ; 6 domaines à piscine chauffée occupés à 52 % en avril et en octobre 2028, contre 31 % pour les 28 autres, tous sur le littoral, près d'une grande ville, surtout des chalets, parmi les mieux notés ; réservations depuis 2019, d'avril à octobre, 2020 et 2021 écourtées ; ventes des caisses depuis avril 2028, par domaine et par jour, non rattachées au client ; avis depuis 2022, 18 % de réponses ; météo publique jamais utilisée ; un contrôleur de gestion sans formation en statistique, aucun spécialiste des données, ni entrepôt ni outil d'analyse) ; annexe 2.1 (qualité du fichier des clients, accord pour les offres) ; annexe 1.1 (saison de mars à novembre, ventes directes à 70 %, réduction des consommations d'énergie, 34 domaines, 58 % de ventes directes).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Analyses descriptive, exploratoire, prédictive et prescriptive définies par la question à laquelle chacune répond | 0,5 |
| 2 | Science des données distinguée de l'informatique décisionnelle (finalité, méthodes, compétences), appliquée au groupe | 0,5 |
| 3 | Chacune des quatre questions associée à une méthode, avec les données mobilisées et une limite tirée des annexes (0,5 par question) | 2 |
| 4 | Réponse argumentée à la question sur les piscines chauffées : corrélation n'est pas causalité, facteurs confondants de l'annexe, vérification proposée | 0,5 |
| 5 | Deux conditions d'organisation appliquées au cas | 0,5 |

**Réponse attendue**

**Les quatre méthodes d'analyse** (0,5 pt) (F08 § 2) :
- l'analyse **descriptive** répond à « que s'est-il passé ? » : agrégats, répartitions, évolutions, comparaisons à une cible, dans des tableaux de bord ;
- l'analyse **exploratoire** répond à « que montrent les données que l'on ne cherchait pas ? » : profils, groupes, motifs, valeurs inhabituelles, recherchés sans hypothèse arrêtée à l'avance (fouille de données) ;
- l'analyse **prédictive** répond à « que va-t-il se passer ? » : prévision ou probabilité estimée à partir de l'historique ;
- l'analyse **prescriptive** répond à « que faut-il faire ? » : elle recommande une action en comparant ses effets attendus.
Elles vont de la description à la recommandation et se complètent.

**Science des données et informatique décisionnelle** (0,5 pt) : l'**informatique décisionnelle** est une démarche qui collecte les données des applications de gestion, les nettoie, les rassemble dans un entrepôt et les restitue dans des tableaux de bord aux indicateurs définis à l'avance ; elle décrit et explique l'existant, surtout de façon descriptive (F08 § 1). La **science des données** explore et modélise les données pour découvrir des régularités, prévoir et recommander (analyses exploratoire, prédictive et prescriptive) ; elle mobilise des méthodes statistiques et d'apprentissage automatique et des compétences spécialisées. Les deux se complètent : la science des données a besoin des données fiables et partagées que construit l'informatique décisionnelle. Chez VARENGEOL, le tableur de M. PELISSORT est une informatique décisionnelle embryonnaire (aucun entrepôt, un seul tableau des séjours par mois) ; la question 1 relève de l'informatique décisionnelle, les questions 2 à 4 de la science des données, que personne au groupe ne pratique.

**Les quatre questions du gérant** (2 pts, 0,5 par question) :

| Question | Méthode | Données mobilisées | Une limite |
|---|---|---|---|
| 1. Bilan de la saison 2028 par domaine et par canal | **descriptive** : séjours, chiffre d'affaires, taux d'occupation et notes, par domaine, par canal, par mois, comparés à 2027 | réservations 2028 (domaine, canal, dates, montants), ventes des caisses par domaine depuis avril 2028, avis | les ventes des caisses ne sont rattachées ni au client ni au séjour : on ne sait pas si les clients d'un canal dépensent plus que ceux d'un autre ; une seule saison de ventes des caisses ; les indicateurs (séjour, taux d'occupation) doivent être définis de la même façon pour les 34 domaines |
| 2. Groupes de clients qui se ressemblent | **exploratoire** : regrouper les clients selon la durée, la période et le type de séjour, le montant, la provenance, sans groupes fixés à l'avance, puis les interpréter avec la direction commerciale | réservations depuis 2019 (durée, période, type d'hébergement, nombre de personnes, montant, pays), avis | groupes faussés par la qualité du fichier (17 % de clients sous plusieurs fiches, pays saisi de 41 façons : annexe 2.1) ; « dépenses » limitées à l'hébergement, faute de ventes des caisses rattachées au client ; saisons 2020 et 2021 atypiques ; seuls les clients qui ont accepté les offres pourront ensuite être sollicités |
| 3. Réservations attendues en mars et en novembre | **prédictive** : estimer la demande de ces mois par domaine à partir des mois voisins et des facteurs qui l'expliquent | réservations d'avril et d'octobre depuis 2019 (hors 2020 et 2021), délai entre réservation et séjour, météo publique de mars et de novembre comparée à celle d'avril et d'octobre, avis | **aucun historique** de mars et de novembre : on suppose que ces mois ressemblent à avril et à octobre, ce qu'il faut vérifier ; les données d'avant ne s'extrapolent pas sans précaution ; une prévision n'est pas infaillible : la présenter en fourchette, l'éprouver sur quelques domaines, la corriger après la première saison |
| 4. Offres à proposer, à qui et quand | **prescriptive** : recommander, pour chaque groupe de clients, l'offre (durée, services inclus, avantages), le domaine et le moment de l'envoi qui devraient remplir le mieux ces mois | résultats des questions 2 et 3, accord pour les offres du fichier des clients, réponses aux premières offres (à recueillir) | dépend de la qualité des analyses précédentes ; aucune donnée sur la réaction des clients à une offre : tester deux offres sur de petits groupes avant de généraliser ; la recommandation éclaire la décision de la gérance et de la direction commerciale, elle ne la remplace pas ; elle ne fixe pas les prix |

**La question des piscines chauffées** (0,5 pt) : l'écart (52 % contre 31 %) est une **corrélation**, pas la preuve que la piscine chauffée **cause** le remplissage (F08 § 7). Les 6 domaines diffèrent des 28 autres par plusieurs facteurs que l'annexe donne : tous sur le littoral, à moins de 20 minutes d'une grande ville, surtout des chalets, parmi les mieux notés. Chacun de ces facteurs peut expliquer l'écart à lui seul. De plus, 6 domaines et une seule saison forment une base étroite. Avant de décider, il faut comparer des domaines semblables (littoral, près d'une ville, avec et sans piscine chauffée), lire ce que disent les avis des piscines, ou essayer sur quelques domaines. Chauffer les 34 piscines irait aussi contre l'objectif de réduction des consommations d'énergie d'« Horizon 2033 ». La corrélation est une piste d'analyse exploratoire, pas une décision.

**Deux conditions d'organisation** (0,5 pt), parmi :
- **des données fiables et partagées** : fichier des clients fiabilisé (question 2.1), définitions communes des indicateurs (séjour, taux d'occupation, canal), historique des réservations, ventes et avis rassemblé dans une base commune à l'analyse ; sans elles, les groupes et les prévisions seront faux ;
- **des compétences d'analyse** que le groupe n'a pas : un analyste de données recruté, ou un prestataire pour les analyses exploratoire et prédictive, travaillant avec M. PELISSORT, qui connaît les domaines et les chiffres ;
- **un commanditaire et des décideurs identifiés** : le gérant porte les quatre questions, les directions commerciale et de l'exploitation et des directeurs de domaine interprètent les résultats ; les analyses éclairent des décisions humaines (quels domaines ouvrir, quelles offres) ;
- **le respect des données personnelles** : les clients ne sont analysés que pour des finalités déterminées, avec des données limitées à ce qui est nécessaire, et seuls ceux qui ont accepté les offres les reçoivent (RGPD, annexe 2.5) ; la personne chargée de la protection des données est consultée avant les analyses des clients ;
- **une démarche progressive** : commencer par le bilan descriptif de 2028, qui fiabilise les données, avant les groupes, la prévision et les offres.

**Réponses tolérées**
- Question 1 rattachée à une analyse descriptive prolongée d'un diagnostic (expliquer les écarts entre domaines), si la description est d'abord vue.
- Question 3 traitée par des scénarios (prudent, central, favorable) plutôt que par une prévision unique, si la limite de l'historique est vue.
- Question 4 rattachée à une analyse prédictive suivie d'une décision humaine, si la recommandation d'action est identifiée comme l'objet de la question.
- Essai d'ouverture en mars et en novembre dans quelques domaines proposé pour obtenir un premier historique.
- Entrepôt de données cité comme condition, sans description de la chaîne de traitement.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) : décider de chauffer toutes les piscines sur la seule comparaison des taux d'occupation ; prévoir mars et novembre en recopiant avril et octobre sans précaution (`JUR-D06`).
- *Science des données confondue avec l'informatique décisionnelle* (`ET-25`), ou *informatique décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`).
- *IA générative proposée pour prévoir les réservations*, confondue avec l'apprentissage automatique (`ET-09`), ou *prévision présentée comme infaillible*.
- *Calcul statistique, modèle de prévision décrit techniquement, grille de prix ou tarification dynamique* — exclus par l'énoncé.
- *Méthodes récitées sans les données ni les limites des annexes* (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Méthodes d'analyse descriptive, exploratoire, prédictive et prescriptive | définitions et choix | F08 § 2 | notion de cours |
| Informatique décisionnelle et science des données | démarche décisionnelle ; exploration et modélisation | F08 § 1 ; `erreurs_types.md` (ET-25) | notion de cours |
| Corrélation et causalité | prudence d'interprétation | F08 § 7 ; `erreurs_types.md` (ET-26) | notion de cours |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités déterminées, données limitées à ce qui est nécessaire, en principe | `rgpd` ; annexe 2.5 | en vigueur |

---

### 2.3 – Le cycle de vie et la gouvernance des données des séjours (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », appliquées à deux catégories de données en suivant la politique de conservation fournie, avec les écarts constatés ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) », matrice de cinq rôles et comité de gouvernance des données. Limites : durées fixées par la politique du groupe, données dans l'annexe ; aucune base légale à qualifier, aucune durée légale à rechercher, aucune analyse juridique ; la sécurité est un rôle de la matrice, sans mesure technique ; l'audit du SI et les incidents de sécurité relèvent du dossier 3.

**Annexes mobilisées** : annexe 2.3 (inventaire : réservations et factures depuis 2019 jamais supprimées, états des lieux et factures imprimés dans les domaines ; lectures des plaques sans limite depuis 2021 à 2024, environ 9 millions par saison, sur le serveur local de chaque domaine ; avis sans limite depuis 2022, environ 56 000 par an, certains publiés ; données des saisonniers dans des tableurs depuis 2015 ; politique de mars 2024 jamais appliquée : réservations 3 ans après le dernier séjour, factures 2 ans puis archivage jusqu'à 10 ans après la fin de l'exercice, lectures des plaques 30 jours sauf incident signalé, avis 3 ans, saisonniers jusqu'à la fin de la saison suivante, sauvegardes purgées dans les 3 mois, un exemplaire de référence ; constats : durée des lectures jamais réglée, sauvegardes jamais purgées depuis 2019, règles de l'éditeur inconnues, papier et numérique mêlés, personne ne décide, pas de responsable de la sécurité, aucune instance) ; annexe 2.5 (DAMA-DMBOK, RGPD) ; annexe 1.1 (logiciel de réservation hébergé par l'éditeur, barrières à lecture des plaques, référent informatique de chaque domaine, DSI de 16 personnes).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Cycle de vie de deux catégories, aux cinq étapes, avec les durées et le sort final de la politique du groupe (0,5 par catégorie) | 1 |
| 2 | Deux écarts entre la politique et la pratique, chacun avec sa conséquence | 0,5 |
| 3 | Matrice des cinq rôles pour les deux catégories, attribués au sein du groupe, avec ce que fait chacun | 0,5 |
| 4 | Comité de gouvernance des données appuyé sur le DAMA-DMBOK : composition, fréquence, rôle, distinct de la gestion courante | 0,5 |

**Réponse attendue**

**Le cycle de vie de deux catégories de données** (1 pt) : toute donnée passe par cinq étapes, **création, stockage, usage, archivage et suppression** (F07 § 8.4) ; pour chacune, on fixe la durée d'usage courant, l'archivage éventuel, le sort final et la personne qui le décide. La politique du groupe fixe ces durées ; elle n'est pas appliquée. Exemple :

| Étape | Lectures des plaques aux barrières | Réservations et factures des séjours |
|---|---|---|
| Création | caméra de la barrière, à chaque passage d'un véhicule : plaque, date et heure, barrière, photographie de l'avant du véhicule | réservation créée par le client (site, application), le centre d'appels, le gestionnaire de canaux (plateformes), la ressaisie des tableurs des voyagistes ou l'accueil ; facture éditée au départ par le logiciel de réservation |
| Stockage | serveur local du domaine ; sauvegardes copiées chaque semaine au siège | logiciel de réservation hébergé par l'éditeur, et ses sauvegardes ; états des lieux et factures imprimés dans les domaines |
| Usage | ouverture de la barrière, puis recherche en cas d'incident signalé, pendant le séjour et au plus **30 jours après la sortie du véhicule** | séjour, facturation, réclamations, statistiques et, pour les clients qui l'acceptent, offres et programme de fidélité ; réservations utilisées jusqu'à **3 ans après le dernier séjour du client**, factures **2 ans après le séjour** |
| Archivage | aucun ; seules les lectures liées à un incident signalé sont mises à part jusqu'au règlement de l'incident | factures archivées, en accès réservé à la comptabilité, **jusqu'à 10 ans après la fin de l'exercice** ; aucun archivage des réservations |
| Suppression | **suppression automatique** au terme de 30 jours, par le réglage de la durée dans le système des barrières ; disparition des sauvegardes **dans les 3 mois** | réservations supprimées, ou anonymisées pour les statistiques, 3 ans après le dernier séjour ; factures détruites au terme de l'archivage ; un seul exemplaire de référence (papier numérisé puis détruit, ou l'inverse) ; sauvegardes de l'éditeur alignées sur ces durées |

Ces durées servent les usages de l'annexe : 30 jours couvrent le séjour et le signalement d'un incident ; 3 ans après le dernier séjour laissent au programme de fidélité les séjours des clients qui reviennent, et font disparaître ceux qui ne sont pas revenus. Elles traduisent le principe d'une conservation limitée des données personnelles (RGPD, annexe 2.5).

**Deux écarts entre la politique et la pratique** (0,5 pt), parmi :
- **lectures des plaques conservées sans limite** au lieu de 30 jours : environ 9 millions de lectures par saison, depuis 2021 à 2024 selon les domaines, gardées sur 34 serveurs locaux, alors que le système des barrières permet de régler la durée ; le groupe garde des données personnelles sur les déplacements de ses clients sans aucun usage ;
- **sauvegardes jamais purgées** depuis 2019 au lieu de 3 mois, et règles de l'éditeur inconnues : même une donnée supprimée resterait dans les sauvegardes ;
- **réservations jamais supprimées** depuis 2019 au lieu de 3 ans après le dernier séjour : en février 2029, les réservations des clients dont le dernier séjour date de 2025 ou d'avant devraient avoir disparu ;
- **papier et numérique mêlés** au lieu d'un exemplaire de référence : on ne sait ni quel document fait foi, ni quand détruire l'autre ;
- **avis** (sans limite depuis 2022 au lieu de 3 ans) et **tableurs des saisonniers** (depuis 2015 au lieu de la fin de la saison suivante) ;
- **cause commune** : une politique arrêtée en 2024 mais sans responsable de son application ; « personne ne sait qui décide de la suppression ».

**La matrice des rôles** (0,5 pt) : la gouvernance distingue celui qui **décide** des données, celui qui **applique** les règles et celui qui les **garde** (F07 § 8.1). Exemple :

| Rôle | Ce qu'il fait | Lectures des plaques | Réservations et factures |
|---|---|---|---|
| Propriétaire | décide : usages autorisés, accès, durées, suppression, qualité attendue | direction de l'exploitation (barrières, accueil des domaines) | direction commerciale (réservations) ; direction administrative et financière (factures) |
| Intendant | applique au quotidien : vérifie les réglages, déclenche et contrôle les purges, tient l'inventaire, signale les écarts | référent informatique de chaque domaine (assistant de direction), coordonné au siège | responsable de la relation client, Mme BRUSCAMBEL (réservations) ; un comptable du siège (factures) |
| Dépositaire | garde : stocke, sauvegarde, exécute les suppressions décidées, sans décider de l'usage | DSI (serveurs locaux, sauvegardes copiées au siège, réglage de la durée dans le système des barrières) | éditeur du logiciel de réservation, sous le contrôle de la DSI, qui fait aligner ses sauvegardes sur la politique |
| Personne chargée de la protection des données | conseille et contrôle : finalités, durées, inventaire des traitements, application de la politique ; ne décide pas à la place des directions | Mme TRESSAGUE | Mme TRESSAGUE |
| Responsable de la sécurité des systèmes d'information | protège : règles d'accès, protection des sauvegardes, suivi des incidents ; **rôle à créer**, le groupe n'en ayant pas | accès aux lectures réservé à l'accueil et au directeur du domaine | accès au logiciel de réservation et aux archives des factures |

**Le comité de gouvernance des données** (0,5 pt) : le DAMA-DMBOK, référentiel de bonnes pratiques et non norme (annexe 2.5 ; F02 § 1), place la **gouvernance des données au centre** des onze domaines de la gestion des données : c'est elle qui fixe les règles et en contrôle l'application, les autres domaines (qualité, sécurité, métadonnées, données de référence…) les mettent en œuvre (F07 § 8.2). Le comité en est l'instance :
- **composition** : présidé par le gérant ou par un membre de la gérance qu'il désigne ; les propriétaires (directions commerciale, de l'exploitation, administrative et financière), le DSI, la personne chargée de la protection des données, le responsable de la sécurité une fois désigné, un directeur de domaine ;
- **fréquence** : chaque trimestre, et avant l'ouverture de chaque saison ;
- **rôle** : adopter et faire appliquer la politique de conservation, nommer les propriétaires et les intendants, arbitrer les désaccords (la direction commerciale qui veut tout garder pour la fidélité, la personne chargée de la protection des données qui demande de supprimer), valider les définitions communes et le dictionnaire, décider des nouveaux usages des données (programme de fidélité, analyses des clients), suivre quelques indicateurs (purges réalisées, qualité du fichier des clients).
Le comité **décide et contrôle** ; la DSI et les domaines **exécutent**. La gouvernance des données ne se confond pas avec la gestion courante des serveurs et des sauvegardes.

**Réponses tolérées**
- Autres catégories traitées (avis des clients, données des saisonniers), si les cinq étapes sont renseignées avec les durées de la politique.
- Matrice présentée sous la forme d'une matrice de responsabilités (réalise, rend compte, consulté, informé), si les cinq rôles y figurent.
- Directeur de domaine proposé comme intendant des lectures des plaques, ou responsable du service technique, si le rôle d'application est décrit.
- Délégué à la protection des données nommé ainsi, si son rôle de conseil et de contrôle est respecté.
- Responsable des données du groupe (*Chief Data Officer*) proposé pour animer le comité, à titre illustratif et non normatif.

**Erreurs fréquentes**
- *Cycle de vie réduit à l'archivage*, ou *durées inventées* au lieu de celles de la politique du groupe (`JUR-T08`).
- *Conservation sans limite défendue « au cas où »*, ou *sauvegardes oubliées* dans la suppression.
- *DSI présentée comme propriétaire des données* : elle en est dépositaire ; *personne chargée de la protection des données présentée comme décideuse ou comme responsable de la sécurité* (`ET-29`).
- *Gouvernance confondue avec la gestion courante du service des SI*, ou réduite à la seule conformité.
- *Analyse juridique* (fondement des traitements, durées légales, formalités) ou *mesures techniques de sécurité* — exclues par l'énoncé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données | création, stockage, usage, archivage, suppression | F07 § 8.4 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Personne chargée de la protection des données | conseil et contrôle, sans décision à la place des directions | F15 § 1 ; `erreurs_types.md` (ET-29) | notion de cours |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | conservation limitée, sécurité, en principe | `rgpd` ; annexe 2.5 | en vigueur |

---

### 2.4 – Le tableau de bord du centre de services en saison (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », indicateurs de performance et de qualité du SI distingués, critique d'un suivi réduit au nombre de tickets, quatre indicateurs justifiés dont la résolution au premier contact et un indicateur fondé sur la durée moyenne de réparation ou la durée moyenne entre deux pannes des équipements. Limites : aucune analyse d'écarts, aucun calcul au-delà d'une lecture ; ni tableau de bord d'un comité qui équilibre performance, risques et coûts, ni coûts du SI ; les pannes des barrières sont ici des indicateurs du support, pas des risques de sécurité (dossier 3).

**Annexes mobilisées** : annexe 2.4 (centre de services de 4 personnes, 6 en juillet et en août, du lundi au samedi de 8 h à 20 h ; aucun délai convenu, aucune priorité ; suivi actuel : tickets par mois, de 300 en avril à 3 100 en juillet ; 6 000 tickets en juillet et en août, reclassés à la main : comptes et mots de passe 1 600 (85 % résolus dès le premier appel), logiciel de réservation 1 400 (40 %, 9 heures), barrières et bornes 900 (5 %, 27 heures), ensemble environ 47 % ; attente de 4 minutes en semaine, 35 minutes le samedi ; barrières : 70, 140 pannes dont 40 % un samedi, environ 31 jours entre deux pannes, 9 heures de réparation (2 heures avec le technicien du domaine pour les trois quarts des pannes, 30 heures pour les autres, le soir ou le week-end) ; bornes : 5 500, 1 100 pannes, environ 310 jours, 30 heures, dont 340 sans ticket ; logiciel de réservation : 98,4 % en juillet avec deux interruptions de 5 et 7 heures deux samedis, 100 % en août, engagement de 99,5 % ; enquête : 5,8 sur 10, 24 sur 30 jugent l'attente trop longue le samedi, 25 sur 30 jugent les techniciens compétents) ; annexe 2.5 (ITIL) ; annexe 1.1 (34 domaines, saisonniers en juillet et en août, référent informatique de chaque domaine, saison de mars à novembre).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Indicateurs de performance (efficacité, résultat) et de qualité (conformité à un engagement, satisfaction) distingués, avec un exemple de chaque | 0,5 |
| 2 | Suivi actuel critiqué avec les chiffres de l'annexe : volume sans délai, sans priorité, sans cible, sans le samedi ni les équipements, rythme mensuel | 0,5 |
| 3 | Quatre indicateurs justifiés par un constat de l'annexe, dont la résolution au premier contact et un indicateur fondé sur la durée moyenne de réparation ou la durée moyenne entre deux pannes des équipements, performance et qualité représentées (0,25 par indicateur) | 1 |
| 4 | Deux indicateurs complets : formule, source, fréquence, cible et axe (0,25 par indicateur) | 0,5 |

**Réponse attendue**

**Indicateurs de performance et indicateurs de qualité du SI** (0,5 pt) : un **indicateur de performance** mesure l'efficacité et le résultat du service : rapidité, capacité à résoudre, disponibilité (délai de résolution, résolution au premier contact, durée moyenne de réparation, disponibilité d'une application). Un **indicateur de qualité** mesure la conformité du service à ce qui a été convenu et la façon dont il est perçu (part des tickets résolus dans le délai convenu, tickets rouverts, satisfaction des utilisateurs) (F08 § 3). Un tableau de bord du centre de services équilibre les deux : un service rapide mais qui ne règle pas durablement les problèmes, ou bien noté mais hors des délais nécessaires aux arrivées du samedi, ne sert pas le métier.

**La critique du suivi actuel** (0,5 pt) : un tableau de bord est un ensemble restreint d'indicateurs reliés à un objectif, avec cibles, seuils d'alerte et responsables (F09 § 4.1). Le suivi du centre de services n'en est pas un :
- il ne compte qu'un **volume** : 3 100 tickets en juillet disent l'activité, pas la qualité du service ; la hausse d'avril à juillet est la saison elle-même, pas un signal ;
- il n'a **ni délai, ni priorité, ni cible** : aucun délai n'est convenu avec les domaines, une barrière bloquée un samedi pèse autant qu'une imprimante ; les catégories ont dû être reclassées à la main ;
- il ignore ce qui compte pour les domaines : **le samedi** (35 minutes d'attente, 24 directeurs sur 30 mécontents), **les équipements** (9 heures de réparation d'une barrière en moyenne, 30 heures en l'absence du technicien du domaine ; 30 heures pour une borne ; 340 pannes de bornes sur 1 100 qu'il ne voit même pas, faute de ticket), **la disponibilité du logiciel de réservation** (98,4 % en juillet, sous l'engagement de 99,5 % de l'éditeur, deux samedis d'arrivée), **la satisfaction** (5,8 sur 10) ;
- il est **mensuel et présenté au comité de direction**, alors qu'en saison le centre de services a besoin d'un suivi chaque semaine pour réagir ;
- il ne distingue pas, comme le propose ITIL (annexe 2.5 ; F02 § 5), les **incidents** (une panne) des **demandes** (1 600 comptes et mots de passe), ni les **problèmes** récurrents (140 pannes de barrières) qu'il faudrait traiter à la cause.

**Quatre indicateurs justifiés, dont deux complets** (1 pt pour les quatre indicateurs justifiés, 0,5 pt pour deux indicateurs complets) : le tableau de bord du centre de services est suivi **chaque semaine en juillet et en août** par le responsable du centre de services et le DSI, avec une synthèse mensuelle au comité de direction ; chaque indicateur porte sa valeur, sa cible, sa tendance et un seuil d'alerte. Le nombre de tickets reste un **indicateur d'activité**, utile pour dimensionner les renforts de l'été, mais ne mesure pas la performance. Exemple :

| Nature | Axe | Indicateur | Formule | Source | Fréquence | Cible | Constat de l'annexe 2.4 |
|---|---|---|---|---|---|---|---|
| performance | client | Taux de résolution au premier contact | tickets résolus lors du premier contact (appel ou courriel) / tickets reçus × 100 | outil de gestion des tickets, avec une case « résolu au premier contact » | hebdomadaire en juillet et en août, mensuelle le reste de la saison | au moins 60 % à l'été 2029, au moins 90 % pour les comptes et mots de passe | environ 47 % en 2028 ; 5 % pour les barrières et les bornes, 40 % pour le logiciel de réservation |
| performance | processus | Durée moyenne de réparation des barrières d'entrée (MTTR) | somme des durées entre la déclaration de la panne et la remise en service / nombre de pannes de barrières | outil de gestion des tickets et comptes rendus d'intervention du technicien du domaine et du prestataire | hebdomadaire en saison | au plus 4 heures, y compris le soir et le week-end (technicien de permanence ou astreinte du prestataire) | 9 heures en moyenne, 30 heures en l'absence du technicien du domaine (le soir ou le week-end), 2 heures quand il est présent ; 140 pannes, dont 40 % un samedi |
| qualité | processus | Part des tickets résolus dans le délai convenu pour leur priorité | tickets résolus dans le délai fixé pour leur priorité / tickets résolus × 100 | outil de gestion des tickets, après définition de trois priorités et de leurs délais avec les directeurs de domaine (barrière bloquée et logiciel de réservation en priorité la plus haute) | hebdomadaire en saison | au moins 90 % à l'été 2029 | aucun délai convenu, aucune priorité |
| qualité | client | Satisfaction des directeurs de domaine | moyenne des notes sur 10 données au centre de services par les directeurs de domaine | enquête auprès des 34 directeurs de domaine | à la mi-saison (fin juillet) et à la fin de chaque saison | au moins 7 sur 10 fin 2029 | 5,8 sur 10 ; 24 sur 30 jugent l'attente trop longue le samedi |

Le corrigé donne les quatre indicateurs complets ; deux suffisent pour l'item 4.

**Réponses tolérées**
- Durée moyenne entre deux pannes (MTBF) des barrières (environ 31 jours) ou durée moyenne de réparation des bornes électriques (30 heures) à la place de la durée moyenne de réparation des barrières, si l'indicateur est justifié.
- Disponibilité mensuelle du logiciel de réservation (98,4 % en juillet, engagement de 99,5 %) ou part des appels du samedi pris en charge en moins de 5 minutes (attente de 35 minutes), à la place d'un des indicateurs proposés.
- Délai moyen de résolution par catégorie, si une cible et un lien avec l'annexe sont donnés.
- Autre rattachement d'un indicateur à un axe (résolution au premier contact en processus, satisfaction en client), si le choix est justifié.
- Engagement de délai entre le centre de services et les domaines nommé accord de niveau de service, si la différence avec l'engagement de l'éditeur est vue (`ET-22`).

**Erreurs fréquentes**
- *Indicateurs génériques*, *sans les cinq champs* ou *sans lien avec un constat de l'annexe* (`ET-18`) ; *performance et qualité non distinguées* (`JUR-A02`).
- *Nombre de tickets présenté comme une mesure de la performance*.
- *Constats cités sans les chiffres de l'annexe* : samedi, barrières, disponibilité du logiciel (`JUR-T08`).
- *Analyse d'écarts budgétaires* ou *coûts du SI* — hors de la question.
- *Pannes des barrières traitées comme un risque de sécurité* — hors de la question (dossier 3).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Indicateurs de performance et de qualité ; tableau de bord du SI ; indicateurs à cinq champs | distinction, structure, critique d'un suivi | F08 § 3 ; F09 § 4.1 à 4.3 | notion de cours |
| Durée moyenne de réparation (MTTR), durée moyenne entre deux pannes (MTBF) | définitions | F09 § 4.2 ; F12 | notion de cours |
| Tableau de bord prospectif appliqué aux SI (*IT Balanced Scorecard*), Van Grembergen, 2001 | axes des indicateurs | `van_grembergen_it_bsc` ; F09 § 4.1 | publié (modèle théorique) |
| ITIL 4 (2019) ; ITIL (version 5), publiée en 2026 | centre de services, incidents, demandes et problèmes, niveaux de service | `itil_4`, `itil_5` ; F02 § 5 ; annexe 2.5 | en vigueur |
