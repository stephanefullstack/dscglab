# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 131

**DOSSIER 2 – ORGANISER, GOUVERNER ET RESTITUER LES DONNÉES ET LE PILOTAGE DU SI (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 44, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2029. Le groupe CLAIRVESSE assure la propreté de bureaux, de commerces, de sites industriels, d'établissements d'enseignement et de gares, ainsi que des services aux occupants de ces bâtiments (accueil, petite maintenance). Sa société de tête, CLAIRVESSE SA, est une société anonyme à conseil d'administration non cotée, fondée en 1974, dont le siège est à Miraubès, une ville moyenne du sud-ouest de la France ; elle est détenue à 62 % par la famille fondatrice et à 38 % par ses salariés au travers d'un fonds commun de placement d'entreprise, et elle est devenue société à mission en 2023. Le groupe compte seize agences réparties entre quatre directions régionales et intervient sur 5 800 sites pour 2 300 clients. En 2028, son chiffre d'affaires a atteint 430 M€, dont 370 M€ pour la propreté et 60 M€ pour les services aux occupants. Il emploie 11 000 salariés, dont 9 900 agents qui travaillent sur les sites des clients, souvent à temps partiel. Depuis l'exercice 2026, il publie volontairement un état de durabilité conforme aux normes européennes d'information en matière de durabilité (ESRS). Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « CLAIRVESSE 2032 », adopté par le conseil d'administration en 2027, fixe quatre objectifs : proposer à tous les grands clients un nettoyage à la demande, ajusté à l'usage réel des locaux ; rendre les métiers des agents plus attractifs ; fiabiliser et sécuriser le système d'information ; tenir les engagements de la mission, notamment réduire l'usage de l'eau et des produits chimiques. Le système d'information du groupe comprend un progiciel de gestion intégré (devis, contrats, facturation, comptabilité), un logiciel de planification des interventions et de paie utilisé en ligne, une application de pointage que les agents installent sur leur téléphone personnel, un portail des clients (bons d'intervention, réclamations, contrôles de qualité), des capteurs de fréquentation installés en 2028 chez quarante clients pilotes, deux outils de planification propres à des directions régionales et de nombreux tableurs. Le service des systèmes d'information du siège compte vingt-deux personnes, et neuf correspondants informatiques travaillent dans les directions régionales ; les dépenses du système d'information se sont élevées à environ 5,6 M€ en 2028.

Vous êtes le directeur général adjoint (la directrice générale adjointe) chargé(e) des fonctions support, recruté(e) en septembre 2028 et rattaché(e) à la présidente-directrice générale, Mme Nathalie FERVALOUX ; le directeur des systèmes d'information du groupe, M. Olivier QUERVANIL, vous est rattaché depuis janvier 2029. La présidente vous confie trois travaux : orienter, organiser et faire évoluer le système d'information (dossier 1) ; organiser, gouverner et restituer les données et le pilotage du SI (dossier 2) ; auditer, sécuriser et fiabiliser le système d'information et ses données de durabilité (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe CLAIRVESSE et chiffres clés

Le groupe CLAIRVESSE assure la propreté de bureaux, de commerces, de sites industriels, d'établissements d'enseignement et de gares, ainsi que des services aux occupants de ces bâtiments (accueil, petite maintenance). Sa société de tête, CLAIRVESSE SA, est une société anonyme à conseil d'administration non cotée, fondée en 1974 ; son siège est à Miraubès, une ville moyenne du sud-ouest de la France. Son capital est détenu à 62 % par la famille fondatrice et à 38 % par les salariés, au travers d'un fonds commun de placement d'entreprise. Elle est devenue société à mission en 2023. Le groupe est dirigé par Mme Nathalie FERVALOUX, présidente-directrice générale ; M. Olivier QUERVANIL est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**CLAIRVESSE en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Activités | propreté (bureaux, commerces, sites industriels, établissements d'enseignement, gares) ; services aux occupants (accueil, petite maintenance) |
| Agences | 16, réparties entre 4 directions régionales |
| Sites des clients | 5 800, dont aucun établissement de santé |
| Clients | 2 300, dont 40 clients pilotes équipés de capteurs de fréquentation depuis 2028 |
| Chiffre d'affaires | 430 M€, dont propreté 370 M€ et services aux occupants 60 M€ |
| Salariés | 11 000, dont 9 900 agents qui travaillent sur les sites des clients, souvent à temps partiel |
| Service des systèmes d'information du siège | 22 personnes |
| Correspondants informatiques dans les directions régionales | 9 |
| Dépenses du système d'information | environ 5,6 M€ |

**Le système d'information en quelques lignes**

- un progiciel de gestion intégré (PGI) : devis, contrats, facturation, comptabilité ;
- un logiciel de planification des interventions et de paie, utilisé en ligne, fourni par l'éditeur HORVELIA ;
- une application de pointage que les agents installent sur leur téléphone personnel ;
- un portail des clients : bons d'intervention, réclamations, contrôles de qualité ;
- des capteurs de fréquentation installés en 2028 chez quarante clients pilotes ;
- deux outils de planification propres à des directions régionales ;
- de nombreux tableurs.

**Le plan « CLAIRVESSE 2032 » (2027)**

1. Proposer à tous les grands clients un nettoyage à la demande, ajusté à l'usage réel des locaux.
2. Rendre les métiers des agents plus attractifs.
3. Fiabiliser et sécuriser le système d'information.
4. Tenir les engagements de la mission, notamment réduire l'usage de l'eau et des produits chimiques.

**La durabilité**

Depuis l'exercice 2026, le groupe publie volontairement un état de durabilité conforme aux normes européennes d'information en matière de durabilité (ESRS).

### ANNEXE 2.1 – « Où sont les données des sites ? » (note de M. Olivier QUERVANIL, directeur des systèmes d'information, et trois propositions, avril 2029)

**A. Un site, quatre descriptions**

Aucune application ne fait foi pour décrire un site : chacune le décrit à sa façon et le numérote selon ses propres règles.

| Application | Ce qu'elle connaît du site | Qui la met à jour | Constat |
|---|---|---|---|
| Progiciel de gestion intégré (PGI) | le client, le contrat, les prestations prévues et leur prix | l'administration des ventes, à la signature du contrat | l'adresse enregistrée est souvent celle du siège du client, et non celle du site |
| Logiciel de planification des interventions et de paie | l'adresse d'intervention, les surfaces à nettoyer, les horaires | les planificateurs des agences | 6 300 fiches de sites, dont environ 500 sites fermés ou en double ; les deux outils de planification régionaux tiennent leur propre liste |
| Portail des clients | les consignes du site (accès, zones, produits autorisés), les réclamations, les contrôles de qualité | les chefs d'équipe et les clients | une fiche par site, créée à l'ouverture du site |
| Plateforme des capteurs de fréquentation, tenue par la jeune entreprise qui conduit le pilote | les passages comptés par zone (sanitaires, salles de réunion) | les capteurs, automatiquement | 260 sites des quarante clients pilotes ; les zones y portent des noms différents de ceux des consignes |

Un contrôle de mars 2029 a comparé 200 sites tirés au hasard : pour 60 d'entre eux (30 %), l'adresse diffère entre le PGI et le logiciel de planification ; pour 40 (20 %), la surface à nettoyer diffère de plus de 10 % entre le contrat et le planning. Le contrôleur de gestion rapproche chaque mois à la main, dans un tableur, les contrats, les heures planifiées, les réclamations et les contrôles : il y consacre cinq jours.

**B. Les données des capteurs**

Les 2 800 capteurs des sites pilotes transmettent un comptage toutes les deux minutes, soit environ deux millions de mesures par jour. Selon la direction commerciale, les 300 grands clients visés par le plan « CLAIRVESSE 2032 » représentent environ 2 600 sites : s'ils étaient tous équipés, les capteurs produiraient environ vingt millions de mesures par jour. Les capteurs comptent des passages ; ils n'identifient personne.

**C. Les trois besoins exprimés au comité exécutif**

1. Un **tableau de bord mensuel des contrats et de la qualité**, par site, par agence, par direction régionale et par client : heures facturées, réclamations, résultats des contrôles.
2. Des **prévisions de passages** par zone et par jour, pour ajuster les plannings des sites en nettoyage à la demande.
3. Une **vue unique du site pour chaque client**, dans le portail : son contrat, les consignes, les passages, les contrôles et les réclamations.

**D. Les trois propositions reçues**

| Proposition | Portée par | Contenu |
|---|---|---|
| **1. Un entrepôt de données** | le directeur financier | alimenter chaque nuit, à partir du PGI, du logiciel de planification et du portail, une base historisée organisée pour l'analyse, qui produira le tableau de bord mensuel |
| **2. Un lac de données** | le directeur commercial | verser dans un même espace toutes les données brutes, sans les retraiter : mesures des capteurs, contrats, plannings, réclamations, photos des contrôles ; « les analystes y trouveront de quoi prévoir les passages » |
| **3. Un référentiel de données maîtres des sites et des clients** | Mme Amandine CHAULVERT, responsable de la qualité | attribuer à chaque site et à chaque client un identifiant unique dans le groupe, tenir une description de référence (adresse, surfaces, zones, client) validée par un responsable, et la diffuser aux quatre applications |

**E. La conclusion du directeur des systèmes d'information**

« Chacun défend sa proposition. Le budget des projets de 2029 et 2030 ne permet d'en lancer que deux, l'une après l'autre. Je dois savoir lesquelles, et dans quel ordre. »

Aucun nom de produit, aucun modèle de données, aucune requête, aucun détail technique des échanges et aucun chiffrage du projet ne sont attendus.

### ANNEXE 2.2 – Le comité qualité du premier trimestre 2029 (extraits de la présentation de Mme Amandine CHAULVERT, responsable de la qualité, et du compte rendu du comité, avril 2029)

**A. Les trois graphiques présentés**

- **Graphique 1 – « Réclamations par direction régionale, premier trimestre 2029 »** : un camembert en trois dimensions, incliné, dont la part de la direction Sud-Ouest, en rouge vif, est placée au premier plan. Parts affichées : Sud-Ouest 35 %, Sud-Est 25 %, Ouest 20 %, Nord-Est 20 %. Aucun nombre de réclamations, aucune donnée d'activité ni aucune comparaison avec les trimestres précédents n'y figure.
- **Graphique 2 – « Direction Sud-Est : taux de conformité des contrôles de qualité »** : deux barres verticales, « 2e trimestre 2027 : 94 % » et « 1er trimestre 2029 : 91 % » ; l'axe vertical est gradué de 90 % à 95 %, si bien que la barre de 2027 paraît quatre fois plus haute que celle de 2029.
- **Graphique 3 – « Les réclamations explosent alors que l'activité stagne »** : deux courbes mensuelles de janvier 2028 à mars 2029 sur un même cadre. Les réclamations se lisent sur l'axe de gauche, gradué de 320 à 410 ; les heures facturées se lisent sur l'axe de droite, gradué de 0 à 1,5 million d'heures. La courbe des réclamations part du bas du cadre et finit en haut ; celle des heures paraît presque plate.

**B. Les données jointes à la présentation**

| Indicateur du groupe | 1er trimestre 2028 | 1er trimestre 2029 |
|---|---|---|
| Heures facturées | 3,45 millions | 3,55 millions (+ 3 %) |
| Réclamations enregistrées dans le portail | 1 000 | 1 200 (+ 20 %) |
| dont signalements des occupants par un code affiché dans les sanitaires (dispositif ouvert en octobre 2028 sur tous les sites) | 0 | 200 |
| Réclamations pour 10 000 heures facturées | environ 2,9 | environ 3,4 |
| Taux de conformité des contrôles de qualité réguliers (environ 6 000 contrôles par trimestre faits par les chefs d'équipe, chaque site au moins une fois) | 92 % | 92 % |

| Direction régionale | Sites | Heures facturées au 1er trimestre 2029 | Réclamations au 1er trimestre 2029 | Réclamations pour 10 000 heures facturées |
|---|---|---|---|---|
| Sud-Ouest | 2 000 | 1,40 million | 420 | 3 |
| Sud-Est | 1 200 | 0,75 million | 300 | 4 |
| Ouest | 1 400 | 0,80 million | 240 | 3 |
| Nord-Est | 1 200 | 0,60 million | 240 | 4 |
| **Groupe** | **5 800** | **3,55 millions** | **1 200** | **environ 3,4** |

Taux de conformité des contrôles réguliers de la direction Sud-Est, par trimestre :

| 2027 T1 | 2027 T2 | 2027 T3 | 2027 T4 | 2028 T1 | 2028 T2 | 2028 T3 | 2028 T4 | 2029 T1 |
|---|---|---|---|---|---|---|---|---|
| 91 % | 94 % | 91 % | 92 % | 91 % | 92 % | 91 % | 92 % | 91 % |

Au deuxième trimestre 2027, la direction Sud-Est préparait le renouvellement de son plus gros contrat : les contrôles de ce trimestre avaient été annoncés aux équipes une semaine à l'avance.

**C. Les nouveaux contrôles inopinés**

Depuis janvier 2029, l'équipe qualité du siège fait des contrôles inopinés. Au premier trimestre 2029, elle en a fait 150, sur des sites choisis parmi les 600 sites qui avaient reçu au moins trois réclamations en 2028. Taux de conformité constaté : 80 %.

**D. Extraits du compte rendu du comité qualité (avril 2029)**

- « La direction Sud-Est s'effondre : son taux de conformité est passé de 94 % à 91 %. Nous lui demandons un plan de redressement d'ici juin. » (Mme Karine POLVENIÈRE, directrice des opérations)
- « Les nouveaux contrôles confirment ce que nous pensions : avec 80 % de conformité, la qualité se dégrade partout. Il faut doubler les contrôles. » (le directeur régional Sud-Ouest)
- « Les réclamations explosent, et c'est la direction Sud-Ouest qui en a le plus. » (un membre du comité)

Aucun calcul statistique et aucune requête ne sont attendus.

### ANNEXE 2.3 – Le projet de charte de la donnée (projet rédigé par la direction générale en mars 2029 et situations relevées en avril 2029)

**A. Le projet de charte (texte intégral)**

> **Charte de la donnée du groupe CLAIRVESSE**
>
> 1. Les données du groupe appartiennent à la DSI, qui en assure la gestion.
> 2. Chaque salarié peut utiliser les données dont il a besoin pour son travail.
> 3. Les données sont conservées sans limite de durée, car elles peuvent toujours servir.
> 4. La DSI protège les données par des moyens techniques.
> 5. Toute demande extérieure de données est soumise à la présidente.

**B. Situations relevées en avril 2029**

- **Personne ne répond des données dans les métiers** : quand l'adresse ou la surface d'un site diffère d'une application à l'autre (annexe 2.1), aucun responsable ne tranche ; chaque service corrige sa propre application.
- **Rien sur la qualité** : aucune règle ne dit quand une donnée est juste, complète ou à jour, ni qui la vérifie.
- **Les pointages géolocalisés** : l'application de pointage enregistre la position du téléphone de l'agent à son arrivée et à son départ du site. Ces positions sont conservées depuis 2025, sans durée fixée. En mars 2029, un chef d'équipe a demandé à la DSI les positions d'une agente sur trois mois « pour vérifier ses trajets ».
- **Les données des capteurs convoitées** : trois clients pilotes (un gestionnaire d'immeubles de bureaux, une chaîne de magasins et un établissement d'enseignement supérieur) proposent d'acheter des tableaux de bord de l'occupation de leurs locaux, tirés des capteurs. Le gestionnaire d'immeubles voudrait aussi comparer ses immeubles « à ceux des autres clients équipés ». Dans quelques petits bureaux, un capteur ne compte les passages que d'une ou deux personnes.
- **Des tableurs régionaux** : les quatre directions régionales tiennent environ 140 tableurs (plannings de remplacement, listes de sites, contacts des clients) sur les postes de leurs planificateurs, sans sauvegarde. En février 2029, la panne d'un poste de la direction Ouest a fait perdre le planning des remplacements, reconstitué en deux semaines.

Aucune base légale à déterminer, aucune qualification des parties, aucune analyse juridique et aucune évaluation financière des données ne sont attendues.

### ANNEXE 2.4 – Le reporting mensuel de la DSI (extrait du reporting de mars 2029 présenté au comité exécutif et remarques de ses membres, avril 2029)

**A. Extrait du reporting de mars 2029 (6 des 25 indicateurs)**

| Indicateur | Février 2029 | Mars 2029 |
|---|---|---|
| Tickets ouverts à l'assistance | 1 380 | 1 450 |
| Tickets clos | 1 390 | 1 400 |
| Disponibilité des serveurs du siège | 99,9 % | 99,8 % |
| Volume de stockage utilisé | 41 To | 42 To |
| Postes de travail installés au siège | 305 | 310 |
| Pages imprimées au siège | 175 000 | 180 000 |

**B. Ce que l'on sait du reporting**

- Les 25 indicateurs ont été choisis en 2022 par le service des systèmes d'information et n'ont jamais changé ; ils sont tous tirés des outils techniques de ce service (assistance, serveurs, stockage, impression).
- Aucun indicateur n'a de cible, ni de commentaire, ni de responsable ; le document aligne douze pages de tableaux de chiffres, sans graphique d'évolution.
- Le reporting est envoyé par courriel aux neuf membres du comité exécutif le 15 du mois suivant ; il n'est inscrit à l'ordre du jour d'aucune réunion. Interrogés en avril 2029, deux membres sur neuf déclarent le lire.
- Le 27 mars 2029, le service en ligne de planification et de paie a été interrompu pendant dix heures, et la paie de mars a été versée avec deux jours de retard ; le reporting de mars n'en dit rien, car ce service n'est pas hébergé sur les serveurs du siège.
- Aucun indicateur ne porte sur l'avancement des projets du plan « CLAIRVESSE 2032 », sur la satisfaction des utilisateurs (agences, chefs d'équipe, agents, clients du portail), sur la qualité des données ou sur l'impact environnemental du SI.

**C. Remarques des membres du comité exécutif**

- « En mars, la paie a été versée avec deux jours de retard, et le reporting affiche 99,8 % de disponibilité. Je veux savoir si le système d'information sert le plan, pas combien de pages nous imprimons. » (Mme Nathalie FERVALOUX, présidente-directrice générale)
- « Douze pages de chiffres sans cible : je ne sais jamais si c'est bien ou mal. » (le directeur financier)
- « Rien sur ce que vivent les agences, les chefs d'équipe et les agents. » (Mme Karine POLVENIÈRE, directrice des opérations)
- « Ces indicateurs sortent directement de nos outils ; personne ne nous a jamais dit ce que le comité attendait. » (M. Olivier QUERVANIL, directeur des systèmes d'information)

Aucune analyse d'écarts et aucun calcul de coût ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des agents (identité, plannings, pointages géolocalisés), des clients et des occupants des sites (contacts, réclamations) sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; des passages comptés sans identifier les personnes ne sont pas des données personnelles |
| Données des produits connectés | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12 septembre 2025 | l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la transmission à un tiers de son choix |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les métadonnées, les données de référence et les données maîtres, les entrepôts de données et l'informatique décisionnelle) autour de la gouvernance des données ; on y associe les rôles de propriétaire et d'intendant des données |
| Amélioration continue | roue de Deming (planifier, faire, vérifier, agir), notion de cours | un dispositif de pilotage se revoit en boucle : on fixe les objectifs et les indicateurs, on les met en œuvre, on mesure leur utilité et leurs résultats, puis on ajuste les indicateurs, les cibles et les actions |

Aucune analyse juridique n'est attendue.

### Travail à faire

Le groupe CLAIRVESSE décrit chacun de ses 5 800 sites dans quatre applications qui ne concordent pas, alors que les capteurs de fréquentation annoncent un flux de données sans précédent ; son comité qualité tire de graphiques trompeurs des conclusions hâtives ; son projet de charte de la donnée confie tout à la DSI et ne dit rien de la qualité ni de la durée de vie des données ; le reporting de la DSI n'est plus lu. La présidente vous demande d'organiser, de gouverner et de restituer les données et le pilotage du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – L'architecture des données des sites (4,5 points)**

Présentez l'entrepôt de données, le lac de données, l'architecture hybride (*lakehouse*) et le référentiel de données maîtres. Comparez ensuite, à partir de l'annexe 2.1, les trois propositions reçues selon quatre critères : les besoins servis, la nature des données, la qualité des données des sites et l'évolutivité. Recommandez enfin les deux projets à lancer en 2029 et 2030 et leur ordre, en précisant deux conditions de réussite. Aucun nom de produit, aucun modèle de données, aucune requête et aucun chiffrage du projet ne sont attendus.

**2.2 – Les graphiques et les conclusions du comité qualité (4 points)**

Critiquez, à partir de l'annexe 2.2, chacune des trois représentations présentées au comité qualité et proposez pour chacune une représentation adaptée. Relevez ensuite les deux biais qui fragilisent les deux premières conclusions du comité, puis formulez un diagnostic argumenté de la qualité des prestations au premier trimestre 2029. Aucun calcul statistique n'est attendu.

**2.3 – La gouvernance stratégique de la donnée (2 points)**

Proposez, à partir des annexes 2.3 et 2.5, une gouvernance stratégique de la donnée pour le groupe : les instances et les rôles, dont les propriétaires et les intendants des données, puis un principe de la future charte, appliqué au cas, pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation et le cycle de vie des données. Aucune analyse juridique et aucune évaluation financière des données ne sont attendues.

**2.4 – La revue du reporting de la DSI (2,5 points)**

Relevez, à partir de l'annexe 2.4, trois faiblesses du reporting mensuel de la DSI au comité exécutif. Proposez ensuite une démarche d'amélioration continue de ce reporting fondée sur la roue de Deming (une action par étape), en précisant comment ses cibles seront revues, et un indicateur défini par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.
