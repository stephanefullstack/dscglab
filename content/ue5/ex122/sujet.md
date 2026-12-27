# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 122

**DOSSIER 2 – ORGANISER, ANALYSER ET HÉBERGER LES DONNÉES ET MAÎTRISER LES COÛTS DU SI (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 41, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en février 2029. Le Festival de Lirandel est une association loi 1901 fondée en 1986, dont le siège est à Lirandel, une ville moyenne du centre-ouest de la France. Chaque été, pendant cinq semaines, elle présente environ 90 représentations d'opéras et de concerts symphoniques dans six lieux de la ville, dont un théâtre de plein air de 2 000 places ; le reste de l'année, elle programme une soixantaine de concerts à l'auditorium municipal, dont elle assure l'exploitation, et forme chaque printemps 80 jeunes chanteurs et instrumentistes dans son académie. En 2028, elle a vendu 120 000 billets, dont 70 % en ligne, et diffusé en direct et en différé vingt spectacles filmés sur sa plateforme vidéo payante. Ses produits ont atteint 34 M€ : billetterie 45 %, mécénat et partenariats 25 %, subventions de l'État et des collectivités 22 %, autres recettes 8 %. Elle emploie 110 salariés permanents et engage chaque année environ 1 100 artistes, techniciens et saisonniers pour des contrats courts ; 350 bénévoles l'aident pendant le festival. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le projet « Lirandel 2032 », adopté par le conseil d'administration en 2028, fixe quatre objectifs : renouveler et élargir les publics, en particulier les jeunes et les habitants du territoire ; diversifier les ressources par le mécénat, les dons et la diffusion numérique ; professionnaliser la gestion et sécuriser l'exploitation ; réduire l'empreinte environnementale du festival, y compris celle de son numérique. Le système d'information comprend une billetterie en ligne fournie par un éditeur et rémunérée par une commission sur chaque billet, le site internet et sa boutique, un outil de gestion de la relation avec les donateurs et les mécènes, un logiciel de planification des productions, un progiciel de gestion intégré pour la comptabilité et les achats, un logiciel de paie, la plateforme vidéo, le contrôle des billets à l'entrée des salles, une messagerie et une suite bureautique en ligne, ainsi que de nombreux tableurs. Une entreprise de services du numérique assure le support des utilisateurs et l'infogérance des serveurs et du réseau. Le pôle des systèmes d'information compte cinq personnes ; les dépenses du système d'information se sont élevées à environ 1,4 M€ en 2028.

Vous êtes le directeur (la directrice) administratif(ve) et financier(ère) du Festival, recruté(e) à l'automne 2028 ; le responsable des systèmes d'information, M. Julien TERNAVAUX, vous est rattaché. Le directeur général, M. Antoine BROSSELIN, et la présidente du conseil d'administration, Mme Claire AUDRESSAC, vous confient trois travaux : planifier, gouverner et faire évoluer le système d'information (dossier 1) ; organiser, analyser et héberger les données et maîtriser les coûts du SI (dossier 2) ; auditer, fiabiliser, sécuriser et mesurer l'empreinte du système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du Festival de Lirandel et chiffres clés

Le Festival de Lirandel est une association loi 1901 fondée en 1986, qui organise un festival d'été de musique lyrique et symphonique ; son siège est à Lirandel, une ville moyenne du centre-ouest de la France. Elle est administrée par un conseil d'administration de bénévoles, présidé par Mme Claire AUDRESSAC. M. Antoine BROSSELIN en est le directeur général ; M. Julien TERNAVAUX est le responsable des systèmes d'information. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**Les activités**

- Le festival d'été : pendant cinq semaines, de juillet à début août, environ 90 représentations d'opéras et de concerts symphoniques dans six lieux de la ville, dont un théâtre de plein air de 2 000 places.
- L'auditorium municipal, que l'association exploite : une soixantaine de concerts le reste de l'année.
- L'académie : chaque printemps, 80 jeunes chanteurs et instrumentistes y sont formés.
- La diffusion numérique : vingt spectacles filmés en 2028, diffusés en direct et en différé sur la plateforme vidéo payante de l'association.

Les ventes de billets du festival ouvrent chaque année à la mi-janvier.

**Le Festival en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Billets vendus | 120 000, dont 70 % en ligne |
| Spectacles filmés et diffusés sur la plateforme vidéo | 20 |
| Produits | 34 M€ |
| Répartition des produits | billetterie 45 % ; mécénat et partenariats 25 % ; subventions de l'État et des collectivités 22 % ; autres recettes (diffusion, boutique, locations) 8 % |
| Salariés permanents | 110 |
| Artistes, techniciens et saisonniers engagés pour des contrats courts | environ 1 100 par an |
| Bénévoles pendant le festival | 350 |
| Pôle des systèmes d'information | 5 personnes |
| Dépenses du système d'information | environ 1,4 M€ |

**Le système d'information en quelques lignes**

- une billetterie en ligne fournie par un éditeur, rémunérée par une commission sur chaque billet vendu ;
- le site internet et sa boutique ;
- un outil de gestion de la relation avec les donateurs et les mécènes ;
- un logiciel de planification des productions ;
- un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ;
- un logiciel de paie ;
- la plateforme vidéo (diffusion en direct et en différé, abonnements) ;
- le contrôle des billets à l'entrée des salles ;
- une messagerie et une suite bureautique en ligne ;
- de nombreux tableurs.

Une entreprise de services du numérique (ESN) assure le support des utilisateurs et l'infogérance des serveurs et du réseau.

**Le projet « Lirandel 2032 » (2028)**

1. Renouveler et élargir les publics, en particulier les jeunes et les habitants du territoire.
2. Diversifier les ressources par le mécénat, les dons et la diffusion numérique.
3. Professionnaliser la gestion et sécuriser l'exploitation.
4. Réduire l'empreinte environnementale du festival, y compris celle de son numérique.

### ANNEXE 2.1 – « Un lac de données pour tout garder » (note de M. Bastien VIRMONTEL, responsable de la communication, et inventaire des sources par M. Julien TERNAVAUX, responsable des systèmes d'information, janvier 2029)

**A. Note de M. Bastien VIRMONTEL**

« Nous ne savons rien de nos publics : chaque service garde ses données dans son outil, et avant chaque conseil d'administration, il faut une semaine pour assembler quelques chiffres dans des tableurs. Une agence de conseil nous propose un lac de données dans le nuage : chaque nuit, toutes les données de tous nos outils y seraient copiées, brutes, sans tri, et conservées sans limite de durée ; elle suggère d'y verser aussi nos captations vidéo, pour tout avoir au même endroit. Je veux tout garder : on ne sait jamais ce qui servira. Les analyses viendront ensuite ; l'agence assure qu'un outil d'analyse trouvera seul ce qui fait venir les jeunes. »

**B. Inventaire des sources de données sur les publics (M. Julien TERNAVAUX)**

| Source | Données | Ordre de grandeur | Remarques |
|---|---|---|---|
| Billetterie en ligne (SCÉNALYS, logiciel fourni en service) | billets, tarifs, représentations ; acheteurs : identité, coordonnées, historique d'achats, date de naissance facultative | 120 000 billets par an ; environ 50 000 fiches d'acheteurs | seul l'acheteur est enregistré, pas chacun des spectateurs ; date de naissance renseignée par environ un acheteur sur trois ; export dans un tableur à la demande |
| Boutique du site | commandes, clients | 8 000 commandes par an ; environ 6 000 fiches de clients | fiches distinctes de celles de la billetterie |
| Plateforme vidéo | abonnés, abonnements, visionnages | 9 000 abonnés | données conservées par le fournisseur de la plateforme ; l'export se limite à la liste des abonnés |
| Outil des donateurs et des mécènes | identité des donateurs et des mécènes, montants des dons | 3 000 donateurs et 120 mécènes | accès réservé au service du mécénat |
| Lettre d'information | adresses de messagerie, accord pour recevoir la lettre | 40 000 adresses | deux envois par an, à partir d'un tableur fusionné à la main |
| Questionnaires de satisfaction | notes, commentaires libres | 4 000 réponses par an | tableur ; certains commentaires nomment des salariés ou d'autres spectateurs |
| Journaux de connexion du site | identifiant technique de l'appareil connecté, pages consultées, date et heure | environ 20 Go par an | jamais consultés ; conservés depuis 2019 |

Les outils n'ont aucun identifiant commun : une même personne peut figurer dans la billetterie, la boutique, la plateforme vidéo et l'outil des donateurs, sous des fiches différentes et avec des adresses de messagerie différentes. Personne ne sait combien de personnes différentes fréquentent le Festival.

**C. Les besoins exprimés par les services**

1. La responsable de la billetterie et des publics veut savoir combien de personnes différentes viennent au Festival, quel est leur âge et combien reviennent d'une année à l'autre.
2. Le service du mécénat veut repérer, parmi les spectateurs fidèles, ceux qui ne sont pas encore donateurs.
3. M. Antoine BROSSELIN veut présenter chaque mois au conseil d'administration les mêmes indicateurs, calculés de la même façon : billets vendus, part des jeunes, renouvellement des publics, dons, abonnés de la plateforme vidéo.
4. La communication veut adresser une lettre d'information différente selon les centres d'intérêt (opéra, concerts symphoniques, académie, diffusion vidéo).

**D. Les moyens**

M. Julien TERNAVAUX : « Le pôle SI compte cinq personnes, aucune n'est spécialiste des données, et l'essentiel de notre temps va au fonctionnement courant. Aucune analyse régulière n'est produite aujourd'hui. Personne, chez nous, ne saurait exploiter un lac de données brutes. »

Aucun modèle de données, aucune requête et aucun produit du marché ne sont attendus.

### ANNEXE 2.2 – Le tarif « moins de 28 ans » (note de Mme Agathe BRIZANDE, responsable de la billetterie et des publics, et graphique présenté au conseil d'administration, décembre 2028)

**A. Note de Mme Agathe BRIZANDE**

Jusqu'en 2026, un tarif réduit était réservé aux élèves et aux étudiants de moins de 26 ans. Depuis le festival 2027, un tarif unique de 10 € est ouvert à toute personne de moins de 28 ans, sur toutes les représentations, pour renouveler les publics (objectif 1 de « Lirandel 2032 »). L'âge du bénéficiaire est déclaré lors de l'achat et contrôlé à l'entrée ; la billetterie n'enregistre que l'acheteur. Depuis 2027, le Festival a signé des conventions avec douze établissements scolaires et deux conservatoires, dont les classes achètent des billets en groupe. En 2028, il a aussi programmé au théâtre de plein air deux concerts de musiques de films, qui ont attiré un public très jeune.

Lors de sa séance de décembre 2028, la présidente, Mme Claire AUDRESSAC, a posé la question : « Le tarif a-t-il rajeuni le public ? » Le conseil doit décider en juin 2029 de maintenir, de modifier ou de supprimer ce tarif.

**B. Les données de la billetterie (festival et auditorium)**

| Donnée | 2026 | 2027 | 2028 |
|---|---|---|---|
| Billets vendus | 110 000 | 114 000 | 120 000 |
| Part des billets vendus au tarif jeune (tarif élèves et étudiants en 2026, « moins de 28 ans » ensuite) | 6 % | 10 % | 12 % |
| dont part des billets jeunes achetés en groupe par des établissements scolaires et des conservatoires | 30 % | 35 % | 40 % |
| dont part des billets jeunes achetés par un acheteur de 28 ans ou plus (parents, grands-parents), d'après l'âge déclaré par l'acheteur lors de l'achat depuis 2027 | non mesurée | 25 % | 30 % |
| Part des primo-acheteurs parmi les acheteurs individuels de billets jeunes | non mesurée | 60 % | 55 % |
| Part des primo-acheteurs parmi l'ensemble des acheteurs | non mesurée | non mesurée | 25 % |
| Taux de retour l'année suivante | — | acheteurs individuels de billets jeunes de 2027 revenus en 2028 : 20 % ; ensemble des acheteurs de 2027 revenus en 2028 : 45 % | non connu à ce jour |

Les parts sont déjà calculées par la billetterie. Une personne qui achète plusieurs fois dans l'année sous des adresses de messagerie différentes compte pour plusieurs acheteurs.

**C. Le graphique présenté au conseil d'administration (diapositive de décembre 2028, décrite)**

| Élément | Contenu |
|---|---|
| Titre | « Le tarif jeunes a doublé notre jeune public ! » |
| Type | trois barres verticales : 2026, 2027, 2028 |
| Axe vertical | gradué de 5 % à 13 % |
| Valeurs | 6 %, 10 %, 12 % ; la barre de 2028 paraît sept fois plus haute que celle de 2026 |
| Légende | « part des jeunes spectateurs » |
| Source | « billetterie » |
| Mentions absentes | changement de tarif entre 2026 et 2027 ; achats en groupe ; billets achetés par des adultes ; nombre total de billets |

Aucun calcul statistique n'est attendu.

### ANNEXE 2.3 – Les captations et leurs archives (note de M. Loïc PRANDIVE, responsable de la diffusion numérique, janvier 2029)

**A. Ce que nous produisons et ce que nous gardons**

- Depuis 2015, le Festival filme des spectacles ; il en filme vingt par an depuis 2024. Chaque spectacle est filmé par plusieurs caméras : avec les prises brutes et la version montée, il représente environ 4 To, soit environ 80 To par an.
- Les archives de 2015 à 2023, environ 150 To, sont sur une centaine de disques durs externes rangés dans la réserve de l'auditorium. Aucune copie de sauvegarde n'en existe ; en 2028, deux disques de 2016 se sont révélés illisibles.
- Les archives de 2024 à 2028, environ 400 To, sont stockées chez un hébergeur établi en France, qui loue au Festival de l'espace de stockage dans son centre de données ; le contrat est renouvelé chaque année.
- La direction artistique veut pouvoir ressortir une captation ancienne pour une rediffusion ou pour une exposition.

**B. La plateforme de diffusion**

- La plateforme vidéo du Festival est un service fourni par une société dont le siège est établi hors de l'Union européenne ; le Festival ne sait pas dans quels pays se trouvent les centres de données qui stockent ses vidéos et les données de ses abonnés.
- Elle diffuse en direct et en différé les vingt spectacles de l'année ; jusqu'à 3 000 personnes regardent en même temps un direct du festival.
- Elle compte 9 000 abonnés, dont plus de la moitié hors de France, dans une quarantaine de pays. Elle conserve leur identité, leurs coordonnées, leurs abonnements et l'historique de leurs visionnages ; elle gère elle-même les paiements.
- Ses conditions d'utilisation peuvent être modifiées par le fournisseur avec un préavis de trente jours. En 2028, il a porté sa commission de 15 % à 20 % du montant des abonnements, et a annoncé que les données de visionnage pourraient servir à « améliorer ses services ».
- Le Festival ne peut exporter que la liste de ses abonnés, sans leurs abonnements ni l'historique de leurs visionnages.

**C. Une autre possibilité**

Une société de diffusion vidéo établie dans l'Union européenne, qui héberge ses services dans ses propres centres de données en France, propose au Festival de reprendre sa diffusion et le stockage de ses archives. Elle compte peu de clients du spectacle et n'a jamais diffusé de direct à plus de 2 000 personnes simultanées.

Aucune analyse juridique, aucun droit des artistes filmés et aucune expertise des serveurs et des réseaux ne sont attendus ; l'impact environnemental des captations n'est pas à traiter dans ce dossier.

### ANNEXE 2.4 – Garder ou changer de billetterie ? (offres de SCÉNALYS et de KALVIRE Logiciels, et remarques de Mme Nadège BELCOURNE, comptable, février 2029)

**A. Les deux options, pour cinq ans (2031 à 2035)**

Le contrat de billetterie avec SCÉNALYS prend fin le 31 décembre 2030. Les montants sont en milliers d'euros (k€), sur l'hypothèse de 120 000 billets par an.

- **Option A – renouveler SCÉNALYS** : le logiciel reste fourni en service sur l'infrastructure de l'éditeur, qui absorbe la charge de l'ouverture des ventes à la mi-janvier. Coûts : une commission de 1 € par billet émis, quel que soit le canal de vente, soit 120 k€ par an ; des frais de paiement en ligne de 20 k€ par an ; des modules payants (revendeurs, statistiques) de 10 k€ par an ; aucun coût de départ.
- **Option B – acheter la licence de KALVIRE Logiciels** : le logiciel est installé sur des serveurs hébergés et exploités par l'ESN du Festival. Coûts présentés par KALVIRE Logiciels : licence 150 k€ et mise en place 60 k€ la première année ; maintenance de l'éditeur 30 k€ par an ; hébergement et exploitation par l'ESN 40 k€ par an ; formation des équipes de billetterie 20 k€ la première année.

**B. L'argumentaire de KALVIRE Logiciels (extrait)**

« Avec notre licence, fini la commission : 120 k€ d'économies par an. La licence et la mise en place, soit 210 k€, sont remboursées en moins de deux ans. Sur cinq ans, notre offre vous coûte 580 k€, contre 750 k€ chez SCÉNALYS. »

**C. Les remarques de Mme Nadège BELCOURNE, comptable**

- Les frais de paiement en ligne restent dus dans l'option B, auprès de la banque du Festival : 20 k€ par an.
- Option A : le pôle SI consacre déjà au paramétrage des saisons et à l'aide aux guichets l'équivalent de 10 k€ par an ; l'éditeur facture en moyenne 5 k€ par an d'évolutions demandées hors contrat.
- Option B : selon M. Julien TERNAVAUX, l'administration du logiciel, les mises à jour et l'aide aux guichets occuperaient le pôle SI pour l'équivalent de 30 k€ par an.
- Option B : la reprise des fiches d'acheteurs, de leur historique et des abonnements en cours coûterait environ 40 k€ ; pendant la bascule, à l'automne 2030, les deux logiciels fonctionneraient en parallèle pendant trois mois, pour environ 30 k€ (double saisie et assistance des deux éditeurs) ; les coûts de départ engagés en 2030 sont inclus dans la comparaison sur cinq ans ; l'ESN facturerait chaque année 10 k€ pour renforcer les serveurs et leur surveillance autour de l'ouverture des ventes.
- Chaque tranche de 10 000 billets vendus en plus par an coûterait 10 k€ de commission supplémentaire par an dans l'option A, et rien dans l'option B.

M. Antoine BROSSELIN : « Je veux comparer ce que chaque option nous coûtera vraiment. » Aucun calcul actualisé, aucune écriture, aucune règle comptable et aucune analyse d'écarts ne sont attendus ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des spectateurs, des abonnés de la plateforme vidéo, des donateurs et des mécènes sont des données personnelles : elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées ; l'organisation qui les confie à un prestataire en reste responsable ; leur transfert hors de l'Union européenne est encadré ; aucune analyse juridique n'est attendue |
| Gestion des données | DAMA-DMBOK (Data Management Body of Knowledge), 2e édition (2017), révision lancée en 2024, DAMA International | référentiel de bonnes pratiques de gestion des données, et non une norme ; il organise onze domaines de connaissance autour de la gouvernance des données, dont l'architecture des données, les données de référence et les données maîtres, les entrepôts de données et l'informatique décisionnelle, les métadonnées et la qualité des données |
| Informatique en nuage de confiance | SecNumCloud, référentiel d'exigences applicables aux prestataires de services d'informatique en nuage, version 3.2 (8 mars 2022), ANSSI | référentiel qui permet à l'ANSSI de qualifier une offre d'informatique en nuage précise ; une offre qualifiée doit notamment être protégée contre l'application de lois extra-européennes ; ce n'est ni un produit ni une norme |
| Changement de fournisseur en nuage | règlement (UE) 2023/2854 du 13 décembre 2023 concernant des règles harmonisées portant sur l'équité de l'accès aux données et de l'utilisation des données (Data Act), applicable depuis le 12 septembre 2025 | il facilite notamment le changement de fournisseur de services d'informatique en nuage et la récupération des données par le client ; aucune analyse juridique n'est attendue |

### Travail à faire

Les données sur les publics du Festival sont dispersées dans sept sources sans identifiant commun, et la communication propose de tout verser dans un lac de données ; le conseil d'administration se demande si le tarif « moins de 28 ans » a rajeuni le public, à partir d'un graphique contestable ; les captations accumulent des centaines de téraoctets, en partie sans copie, et leur diffusion dépend d'une plateforme établie hors de l'Union européenne ; enfin, le contrat de billetterie arrive à son terme et deux options sont à comparer. M. BROSSELIN et Mme AUDRESSAC vous demandent d'organiser, d'analyser et d'héberger les données et de maîtriser les coûts du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Le projet de lac de données et l'architecture des données des publics (4 points)**

Présentez les architectures orientées données que sont l'entrepôt de données, le lac de données et le référentiel de données maîtres. Appréciez ensuite, à partir de l'annexe 2.1, le projet de lac de données au regard de trois besoins du Festival et de ses moyens. Proposez enfin une architecture des données des publics proportionnée au Festival, en précisant le rôle de chacun de ses composants, et deux données que vous n'y verseriez pas, en justifiant votre choix. Aucun modèle de données, aucune requête et aucun produit du marché ne sont attendus.

**2.2 – La chaîne de valeur des données au service de la question du conseil (4 points)**

Décrivez, à partir de l'annexe 2.2, la chaîne de valeur des données qui permettrait de répondre à la question « Le tarif a-t-il rajeuni le public ? » : trois questions précises qui traduisent celle du conseil, données à mobiliser, nettoyage, analyses et restitution au conseil d'administration. Relevez trois défauts du graphique présenté au conseil, puis proposez deux visualisations adaptées, en justifiant leur choix. Précisez enfin l'indicateur principal que suivrait le conseil (formule, source, fréquence, cible et axe). Aucun calcul statistique n'est attendu.

**2.3 – Les captations, l'informatique en nuage et la souveraineté (2,5 points)**

Présentez, à partir des annexes 2.3 et 2.5, les enjeux de volume, d'informatique en nuage, de centres de données et de souveraineté numérique que posent les captations du Festival et leurs archives. Proposez ensuite trois critères pour décider de garder ou de changer de plateforme de diffusion et de lieu d'hébergement des archives. Aucune analyse juridique et aucune expertise des serveurs et des réseaux ne sont attendues.

**2.4 – Le coût total de possession des deux options de billetterie (2,5 points)**

Après avoir défini le coût total de possession, calculez-le, à partir de l'annexe 2.4, sur cinq ans pour chacune des deux options de billetterie, en distinguant les coûts directs, les coûts indirects et les coûts cachés. Appréciez ensuite le retour sur investissement « en moins de deux ans » annoncé par KALVIRE Logiciels, puis indiquez l'option que vous recommandez. Les totaux se calculent de tête ; aucun calcul actualisé n'est demandé.
