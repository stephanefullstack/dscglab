# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 101

**DOSSIER 2 – MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 34, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2028. ALTEVANE Montagne est une société publique locale, société anonyme dont le capital est détenu par le Département, la communauté de communes des vallées d'Altevane et les communes d'Altevane et de Combrelaz, dans un massif des Alpes du Nord. Créée en 2009, elle exploite les domaines skiables de deux stations : Altevane 1800, station d'altitude (de 1 650 à 2 750 mètres, 38 remontées mécaniques, 110 kilomètres de pistes), et Combrelaz, station-village (de 1 150 à 1 850 mètres, 12 remontées mécaniques, 30 kilomètres de pistes), où elle ouvre aussi l'été une télécabine aux piétons, des pistes de VTT de descente et une luge sur rail. Sur l'exercice 2027-2028, clos le 30 septembre 2028, elle a vendu 1,1 million de journées-skieur et réalisé un chiffre d'affaires de 62 M€, dont 87 % de forfaits de ski ; 45 % des forfaits ont été vendus en ligne. Elle emploie 320 salariés permanents et recrute chaque hiver environ 650 saisonniers. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ALTEVANE 2032 », adopté par le conseil d'administration en juin 2028, fixe quatre objectifs. Le premier est d'adapter les deux stations au changement climatique en développant les activités hors de l'hiver, surtout à Combrelaz, dont l'enneigement naturel diminue. Le deuxième est de vendre directement et simplement toute l'offre des stations, avec les partenaires (écoles de ski, loueurs de matériel, office de tourisme intercommunal). Le troisième est de garantir la sécurité et la fiabilité des installations et du système d'information, y compris des systèmes industriels. Le quatrième est de réduire les consommations d'eau, d'énergie et de ressources numériques. Le système d'information comprend un logiciel de billetterie et de contrôle d'accès acquis en 2014 et installé sur les serveurs du siège, qui pilote 420 bornes lisant les forfaits à puce sans contact ; un site de vente en ligne et une application mobile maintenus par une agence web ; un progiciel de gestion intégré (finance, achats, paie) hébergé et maintenu par une entreprise de services du numérique ; un logiciel de gestion de la maintenance des remontées mécaniques ; un logiciel de supervision de la production de neige de culture, fourni avec les 900 enneigeurs par leur intégrateur ; 130 écrans d'affichage dynamique et un réseau Wi-Fi public. La direction des systèmes d'information compte 11 personnes au siège, à Combrelaz ; 9 techniciens automaticiens, rattachés à la direction de l'exploitation, entretiennent les automatismes des remontées et de la production de neige. Les dépenses du système d'information se sont élevées à environ 3,6 M€ en 2027-2028.

Vous êtes directeur (directrice) des systèmes d'information et du numérique depuis septembre 2028, membre du comité de direction et rattaché(e) au directeur général, M. Arnaud SEVRANDIER ; la présidente du conseil d'administration est Mme Josiane MARVOISIN, conseillère départementale, et le directeur de l'exploitation des remontées mécaniques et des pistes est M. Thierry CASTELVOIX. Le directeur général vous confie trois travaux : orienter, organiser et faire évoluer le système d'information (dossier 1) ; modéliser, analyser et gouverner les données et piloter la performance du système d'information (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ALTEVANE Montagne et chiffres clés

ALTEVANE Montagne est une société publique locale, société anonyme dont le capital est détenu par quatre collectivités : le Département, la communauté de communes des vallées d'Altevane et les communes d'Altevane et de Combrelaz. Créée en 2009, elle exploite les domaines skiables de deux stations d'un massif des Alpes du Nord ; son siège est à Combrelaz. Elle est dirigée par M. Arnaud SEVRANDIER, directeur général ; son conseil d'administration est présidé par Mme Josiane MARVOISIN, conseillère départementale ; M. Thierry CASTELVOIX dirige l'exploitation des remontées mécaniques et des pistes. Le directeur (la directrice) des systèmes d'information et du numérique, en fonction depuis septembre 2028, est membre du comité de direction et rattaché(e) au directeur général. L'exercice va du 1er octobre au 30 septembre : l'exercice 2027-2028, clos le 30 septembre 2028, est le dernier exercice clos.

**Les deux stations**

| Station | Caractère | Altitudes | Remontées mécaniques | Pistes | Activités d'été |
|---|---|---|---|---|---|
| Altevane 1800 | station d'altitude | de 1 650 à 2 750 m | 38 | 110 km | — |
| Combrelaz | station-village | de 1 150 à 1 850 m | 12 | 30 km | télécabine ouverte aux piétons, pistes de VTT de descente, luge sur rail |

Les deux domaines sont équipés au total de 900 enneigeurs.

**ALTEVANE Montagne en quelques chiffres (exercice 2027-2028)**

| Donnée | Valeur |
|---|---|
| Journées-skieur vendues | 1,1 million |
| Chiffre d'affaires | 62 M€, dont 87 % de forfaits de ski |
| Forfaits vendus en ligne (site et application) | 45 % |
| Salariés permanents | 320 |
| Saisonniers recrutés chaque hiver | environ 650 |
| Direction des systèmes d'information (DSI) | 11 personnes, au siège, à Combrelaz |
| Techniciens automaticiens | 9, rattachés à la direction de l'exploitation |
| Dépenses du système d'information | environ 3,6 M€ |

**Le système d'information en quelques lignes**

- un logiciel de billetterie et de contrôle d'accès acquis en 2014, installé sur les serveurs du siège, qui pilote 420 bornes lisant les forfaits à puce sans contact ;
- un site de vente en ligne et une application mobile, maintenus par une agence web ;
- un progiciel de gestion intégré (finance, achats, paie), hébergé et maintenu par une entreprise de services du numérique ;
- un logiciel de gestion de la maintenance des remontées mécaniques ;
- un logiciel de supervision de la production de neige de culture, fourni avec les 900 enneigeurs par leur intégrateur ;
- 130 écrans d'affichage dynamique et un réseau Wi-Fi public.

**Le plan « ALTEVANE 2032 » (juin 2028)**

1. Adapter les deux stations au changement climatique en développant les activités hors de l'hiver, surtout à Combrelaz, dont l'enneigement naturel diminue.
2. Vendre directement et simplement toute l'offre des stations, avec les partenaires (écoles de ski, loueurs de matériel, office de tourisme intercommunal).
3. Garantir la sécurité et la fiabilité des installations et du système d'information, y compris des systèmes industriels.
4. Réduire les consommations d'eau, d'énergie et de ressources numériques.

### ANNEXE 2.1 – La production de neige de culture (note de Mme Nadine PRAVOZIN, cheffe nivocultrice, octobre 2028)

**A. Ce que nous voulons suivre**

- **Les installations** : les deux domaines sont découpés en 14 secteurs d'enneigement (10 à Altevane 1800, 4 à Combrelaz). Cinq retenues d'altitude, d'une capacité totale de 1,2 million de m³ (trois à Altevane 1800 pour 900 000 m³, deux à Combrelaz pour 300 000 m³), alimentent en eau les 900 enneigeurs : 740 enneigeurs à perche et 160 à ventilateur, installés sur 70 des quelque 100 pistes. L'équipe compte 30 nivoculteurs : 10 permanents et 20 saisonniers.
- **L'hiver 2027-2028** : nous avons produit de la neige pendant 75 nuits et consommé environ 1,5 million de m³ d'eau ; les retenues, remplies à l'automne, sont réalimentées pendant l'hiver.
- **Aujourd'hui** : le logiciel de supervision fourni par l'intégrateur pilote les enneigeurs et enregistre leurs mises en route et leurs arrêts, mais il ne conserve que les trente derniers jours et ne connaît ni les pistes ni les retenues. Chaque matin, je recopie dans un tableur le volume d'eau consommé par secteur ; les nivoculteurs notent sur une feuille les secteurs dont ils ont eu la charge. Personne ne sait dire combien d'eau a reçu une piste sur un hiver, ni quelle retenue a été la plus sollicitée.
- **Le besoin** : une base de suivi de la production, alimentée chaque matin par le logiciel de supervision, qui conserve l'historique de chaque hiver. Elle doit nous dire, pour chaque nuit, chaque piste, chaque secteur et chaque retenue, l'eau consommée et le temps de fonctionnement des enneigeurs, pour produire mieux avec moins d'eau. Avant de choisir une application, je veux que l'équipe valide le modèle des données. Aucun détail technique des échanges avec le logiciel de supervision n'est à traiter.

**B. Les règles de gestion**

- **RG1** – Une retenue d'altitude est identifiée par un code ; on connaît son nom et sa capacité en mètres cubes. Une retenue alimente au moins un secteur, le plus souvent plusieurs.
- **RG2** – Un secteur d'enneigement est identifié par un code ; on connaît son nom et sa station (Altevane 1800 ou Combrelaz). Un secteur équipé d'enneigeurs est alimenté par une seule retenue ; les deux secteurs de haute altitude d'Altevane 1800, sans enneigeur, ne sont alimentés par aucune.
- **RG3** – Une piste est identifiée par un code ; on connaît son nom, son niveau de difficulté (verte, bleue, rouge ou noire) et sa longueur en mètres. Une piste est rattachée à un seul secteur ; un secteur compte au moins une piste.
- **RG4** – Un enneigeur est identifié par un numéro ; on connaît son type (à perche ou à ventilateur) et son année de mise en service. Il est installé sur une seule piste, dont il ne change jamais ; une piste peut n'en compter aucun.
- **RG5** – Un nivoculteur est identifié par un matricule ; on connaît son nom, son prénom et son statut (permanent ou saisonnier).
- **RG6** – Chaque soir, une « nuit de production » est ouverte pour chaque secteur à enneiger. Elle est identifiée par un numéro ; on connaît sa date (celle du soir où elle commence) et la température relevée au début de la nuit par la station météorologique du secteur. Une nuit de production concerne un seul secteur et elle est confiée à un seul nivoculteur. Un nivoculteur peut avoir la charge de deux secteurs la même nuit ; un nivoculteur qui vient d'être recruté n'a encore eu la charge d'aucune nuit. Un secteur peut n'avoir connu aucune nuit de production.
- **RG7** – Au cours d'une nuit de production, au moins un enneigeur fonctionne. Pour chaque enneigeur et chaque nuit de production où il fonctionne, on enregistre l'heure de mise en route, l'heure d'arrêt et le volume d'eau consommé en mètres cubes ; un enneigeur arrêté puis remis en route au cours de la même nuit fait l'objet d'un seul enregistrement (première mise en route, dernier arrêt, volume total). Un enneigeur neuf ou en panne peut n'avoir jamais fonctionné.

Les stations, les niveaux de difficulté, les types d'enneigeurs et les statuts des nivoculteurs ne sont pas à modéliser en entités. Les durées de fonctionnement et les volumes cumulés se déduisent des données enregistrées : ils ne sont pas à stocker.

### ANNEXE 2.2 – Prévoir l'affluence (note de M. Thierry CASTELVOIX, directeur de l'exploitation des remontées mécaniques et des pistes, et fréquentation de l'hiver 2027-2028, octobre 2028)

**A. Fréquentation journalière des deux stations pendant l'hiver 2027-2028, par type de journée**

| Période | Jour | Temps | Nombre de jours | Journées-skieur par jour (moyenne) | Journée la plus basse – la plus haute |
|---|---|---|---|---|---|
| Vacances scolaires (d'au moins une zone) | dimanche à vendredi | beau temps | 36 | 14 000 | 11 000 – 17 000 |
| Vacances scolaires | dimanche à vendredi | mauvais temps | 12 | 9 000 | 6 000 – 12 000 |
| Vacances scolaires | samedi | tous temps | 8 | 10 000 | 6 000 – 13 000 |
| Hors vacances | dimanche à vendredi | beau temps | 40 | 6 000 | 3 500 – 9 000 |
| Hors vacances | dimanche à vendredi | mauvais temps | 23 | 3 000 | 1 500 – 5 000 |
| Hors vacances | samedi | tous temps | 11 | 9 000 | 3 000 – 15 000 |
| **Ensemble de l'hiver** | | | **130** | **environ 8 500** | **1 500 – 17 000** |

Total : 1,1 million de journées-skieur ; les 56 jours de vacances scolaires en ont réuni 63 %. Une journée-skieur correspond à un forfait passé au moins une fois aux bornes dans la journée. Beau temps : ensoleillé ou peu nuageux ; mauvais temps : chute de neige, pluie, vent fort ou brouillard.

**B. Note du directeur de l'exploitation**

- **Les samedis** : d'un samedi à l'autre, la fréquentation varie de 3 000 à 15 000 journées-skieur. Hors vacances, un samedi de beau temps qui suit une chute de neige attire les skieurs de la région, qui viennent pour la journée ; un samedi de vacances est un jour de départs et d'arrivées des vacanciers.
- **La neige fraîche** : hors vacances, une journée de beau temps qui suit une chute de neige récente attire en moyenne deux fois plus de skieurs qu'une autre journée de beau temps.
- **Deux journées de l'hiver dernier** : un samedi de janvier 2028, après 40 cm de neige fraîche, 15 000 skieurs sont venus alors que nous en attendions 6 000 : les caisses ont été débordées et trois des quatre restaurants d'altitude que nous exploitons n'avaient plus de repas à 13 h. Un samedi de mars, 3 000 skieurs seulement sont venus, sous la pluie, alors que toutes les remontées étaient ouvertes et que les saisonniers avaient été appelés comme pour un grand samedi.
- **Ce qui dépend de l'affluence** : le planning des saisonniers aux caisses et aux remontées, fixé le jeudi pour la semaine suivante ; les remontées à ouvrir chaque jour et leurs horaires ; les secteurs où produire de la neige avant un week-end ; les commandes des restaurants d'altitude, passées le mercredi pour le week-end.
- **Aujourd'hui** : je fais la prévision au jugé, le jeudi, avec les responsables des deux stations, à partir de mon tableur et de mon expérience. Mon tableur reprend la fréquentation de chaque jour depuis 2014, saisie à la main à partir d'un état imprimé de la billetterie. Le service commercial suit les ventes en ligne dans son propre tableur ; il compte des forfaits vendus, et moi des journées-skieur : nos chiffres ne concordent jamais.
- **Mon souhait** : « Je ne demande pas une boule de cristal. Je veux savoir le jeudi, avec une marge, combien nous aurons de skieurs le week-end et la semaine suivante, et pouvoir le revoir chaque jour. »

**C. Les données disponibles**

| Donnée | Où elle se trouve | Depuis | Remarque |
|---|---|---|---|
| Passages aux bornes (forfait, borne, date et heure) | logiciel de billetterie et de contrôle d'accès | 2014 | environ 15 millions de passages par hiver |
| Ventes en ligne (date d'achat, premier jour et durée du forfait) | site de vente en ligne et application | 2016 | 45 % des forfaits ; les forfaits vendus aux caisses le sont presque tous le jour même |
| Prévisions météorologiques à cinq jours | abonnement à un service de prévisions | 2022 | les prévisions passées n'ont pas été conservées ; le temps observé est noté chaque jour par les pisteurs |
| Hauteur de neige et chutes de neige | relevés quotidiens des pisteurs, tableur de l'exploitation | 2014 | — |
| Taux de remplissage des hébergements des deux stations | office de tourisme intercommunal, chaque lundi par courriel | 2020 | prévision pour les deux semaines suivantes |
| Calendrier des vacances scolaires | calendrier publié | — | trois zones |

**D. Trois options d'outil décisionnel (première estimation de la DSI, sommes rondes)**

| | Option 1 : tableurs améliorés | Option 2 : module décisionnel de l'éditeur de billetterie | Option 3 : outil de visualisation en libre-service alimenté par un entrepôt de données |
|---|---|---|---|
| Principe | un modèle de tableur commun, partagé, alimenté chaque semaine par des extractions | module complémentaire du logiciel de billetterie de GLACERNE Solutions, avec des tableaux prédéfinis | un entrepôt de données réunit toutes les sources ; les services construisent eux-mêmes leurs tableaux de bord |
| Données couvertes | celles qui sont extraites ou saisies | ventes et passages de la billetterie seulement | toutes les sources du tableau C, et d'autres demain |
| Prévision | faite à la main | comparaison avec la même période de l'hiver précédent | fonctions de prévision de l'outil, mises en œuvre par un analyste de données |
| Délai de mise en place | 1 mois | 3 mois | 9 mois |
| Coût annuel estimé | 10 k€ | 40 k€ | 90 k€ |
| Compétences | tableur | paramétrage par l'éditeur | un analyste de données à recruter ou à former ; entrepôt administré par la DSI |

Aucun calcul statistique, aucun développement et aucun nom de logiciel ne sont attendus.

### ANNEXE 2.3 – Les données des forfaits (note de M. Bruno SALVENTAZ, délégué à la protection des données, et demandes reçues, octobre 2028)

**A. Note du délégué à la protection des données**

- **Les skieurs identifiés** : environ 180 000 skieurs sont identifiés chaque hiver, par leur compte sur le site ou l'application (nom, prénom, date de naissance, adresse postale, adresse électronique, téléphone) ou par un forfait nominatif. Environ un forfait nominatif sur quatre est celui d'un enfant, acheté par un parent.
- **Les forfaits saison** : les quelque 9 000 forfaits saison portent la photo de leur titulaire. Au contrôle, la photo s'affiche sur le terminal de l'agent, qui la compare à l'œil au visage du skieur ; aucune reconnaissance automatique n'est utilisée. Les photos sont conservées depuis 2015.
- **Les passages** : environ 15 millions de passages horodatés sont enregistrés chaque hiver (forfait, borne, date et heure). Pour un forfait nominatif, ils retracent les déplacements de son titulaire sur le domaine. Ils sont conservés depuis 2014 : aucune donnée n'a jamais été supprimée.
- **La qualité** : un skieur qui achète en ligne puis à une caisse a souvent deux comptes ; un contrôle de septembre 2028 estime à 15 % la part des comptes en double. Environ 10 % des adresses électroniques sont invalides.
- **L'organisation** : personne n'est responsable de ces données. Le responsable de la billetterie administre le logiciel ; le service commercial et la direction de l'exploitation reçoivent chaque semaine des extractions en tableur, par courriel ; une quarantaine de tableurs contenant des noms de skieurs circulent ainsi. Chacun corrige ce qu'il voit, dans son propre fichier.
- **La conformité** : le registre des traitements décrit la vente des forfaits, mais ni le contrôle des passages, ni les photos, ni les extractions. Aucune durée de conservation n'est fixée.
- **Ce qui ne figure pas dans ces données** : aucune donnée de santé ni aucune donnée biométrique n'est collectée.

**B. Trois demandes reçues en octobre 2028**

1. **L'office de tourisme intercommunal** demande, chaque semaine, la fréquentation de chaque station par jour et par pays ou région de résidence des skieurs, pour orienter sa promotion.
2. **Un groupe de résidences de tourisme**, présent dans les deux stations, demande la liste des skieurs qui ont acheté un forfait de six jours l'hiver dernier (nom, adresse électronique, dates du séjour), pour leur proposer ses hébergements ; il propose de rémunérer ce fichier.
3. **M. Damien ROCHEBRAZ, directeur commercial et marketing**, veut envoyer des offres ciblées selon l'historique des passages de chaque skieur : skieurs fidèles, skieurs qui ne viennent que par beau temps, familles, remontées préférées.

Aucune analyse juridique, aucune valorisation financière des données et aucun traitement comptable ne sont attendus.

### ANNEXE 2.4 – Le tableau de bord du SI (extrait du tableau de bord mensuel et note de M. Arnaud SEVRANDIER, directeur général, octobre 2028)

**A. Extrait du tableau de bord mensuel du système d'information (8 des 24 indicateurs)**

| Indicateur | Août 2028 | Septembre 2028 | Cible | Responsable |
|---|---|---|---|---|
| Disponibilité du système d'information (part des heures sans arrêt d'aucune application, sur douze mois glissants) | 99,6 % | 99,6 % | — | — |
| Demandes d'assistance reçues | 280 | 310 | — | — |
| Demandes d'assistance résolues | 265 | 290 | — | — |
| Postes de travail en service | 385 | 390 | — | — |
| Espace de stockage utilisé sur les serveurs du siège | 40 To | 41 To | — | — |
| Taux d'occupation des processeurs des serveurs du siège | 30 % | 32 % | — | — |
| Courriels reçus | 0,9 million | 1,0 million | — | — |
| Pages vues sur le site de vente en ligne | 0,4 million | 0,6 million | — | — |

Les seize autres indicateurs sont du même type (volumes et mesures techniques).

**B. Note du directeur général**

- **L'origine** : le tableau de bord a été créé en 2026 par l'ancien responsable informatique. Il compte 24 indicateurs mensuels, présentés de la même façon toute l'année ; aucun n'a de cible ni de responsable. Il n'a jamais été revu.
- **La diffusion** : il est envoyé par courriel le 10 de chaque mois aux 9 membres du comité de direction ; selon la messagerie, deux l'ouvrent. Il n'a jamais été examiné en comité. Sa production demande deux jours de travail par mois à l'équipe d'exploitation de la DSI.
- **La disponibilité** : 99,6 % sur douze mois, soit environ 35 heures pendant lesquelles au moins une application était arrêtée. Or 70 % du chiffre d'affaires se fait de décembre à mars. Parmi ces arrêts : la vente en ligne a été indisponible trois heures un samedi matin de février 2028, en pleines vacances, et la billetterie des caisses de Combrelaz six heures pendant les vacances de Noël.
- **Ce qui manque** : aucun indicateur sur les ventes en ligne (paiements refusés, achats abandonnés), sur les 420 bornes (environ 300 pannes l'hiver dernier, notées dans le cahier de l'exploitation) ni sur les incidents des samedis, jours où se vendent le plus de forfaits de six jours. Les dépenses du système d'information (environ 3,6 M€) ne sont connues qu'une fois par an, à la clôture de l'exercice.
- **Ma demande** : « Je veux savoir chaque lundi de la saison si le système d'information a tenu ses promesses aux skieurs le week-end, et que ce tableau soit revu, au lieu d'être empilé. »

Aucune analyse d'écarts, aucun coût complet et aucun calcul exigeant une calculatrice ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel des skieurs, des clients et des salariés sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Anonymisation | autorité de contrôle française, « L'anonymisation de données personnelles », 19 mai 2020 | des données anonymisées ne permettent plus, de façon irréversible, de reconnaître une personne ; des données pseudonymisées (un nom ou un numéro remplacés par un code) restent des données personnelles |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les métadonnées, les données de référence) autour de la gouvernance des données ; il décrit notamment les rôles de propriétaire et d'intendant des données |
| Tableau de bord du SI | tableau de bord prospectif appliqué aux systèmes d'information (*IT Balanced Scorecard*), Van Grembergen, 2001 | modèle théorique qui adapte le tableau de bord prospectif au système d'information, selon quatre perspectives : la contribution à l'entreprise, l'orientation vers les utilisateurs, l'excellence opérationnelle et l'orientation vers le futur |

### Travail à faire

Le plan « ALTEVANE 2032 » veut réduire l'eau consommée, vendre directement toute l'offre des stations et garantir la fiabilité du système d'information. Or la production de neige de culture n'est suivie que dans un tableur, l'affluence est prévue au jugé, les données des forfaits n'ont aucun responsable et le tableau de bord du système d'information n'est pas lu. M. SEVRANDIER vous demande de modéliser, d'analyser et de gouverner les données et de piloter la performance du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données de la production de neige de culture (4 points)**

Construisez, à partir des règles de gestion de l'annexe 2.1, le modèle conceptuel des données de la production de neige de culture, puis traduisez-le en modèle relationnel en énonçant les règles de passage utilisées. Indiquez enfin par quel chemin le modèle permet de connaître le volume d'eau consommé par chaque retenue au cours d'un hiver, et une règle de cohérence que le modèle ne garantit pas à lui seul. Aucune requête et aucun modèle physique ne sont attendus.

**2.2 – La prévision de l'affluence journalière (4,5 points)**

a) Après avoir distingué l'analyse descriptive de l'analyse prédictive, proposez, à partir de l'annexe 2.2, une démarche d'analyse prédictive de l'affluence journalière des deux stations : la variable à prévoir, quatre variables explicatives, les données mobilisées, les étapes et deux limites. Indiquez trois décisions qu'elle éclairerait.

b) Comparez les trois options d'outil décisionnel de l'annexe 2.2 selon quatre critères de votre choix, puis recommandez-en une.

Aucun calcul statistique, aucun développement et aucun nom de logiciel ne sont attendus.

**2.3 – La gouvernance des données des forfaits (2,5 points)**

Après avoir défini la gouvernance des données, proposez, à partir des annexes 2.3 et 2.5, les principes d'une gouvernance stratégique des données des forfaits : les rôles à attribuer, puis une mesure pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation (en indiquant la réponse à donner à chacune des trois demandes reçues) et le cycle de vie. Aucune analyse juridique n'est attendue.

**2.4 – La revue du tableau de bord du système d'information (2 points)**

Appréciez, à partir des annexes 2.4 et 2.5, le tableau de bord du système d'information en relevant trois insuffisances, puis proposez sa revue et son amélioration continue : trois améliorations, deux indicateurs définis chacun par sa formule, sa source, sa fréquence, sa cible et son axe, et un rythme de revue adapté à la saison. Aucune analyse d'écarts n'est attendue.
