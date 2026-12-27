# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 121

**DOSSIER 1 – PLANIFIER, GOUVERNER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 1.2 – Six projets pour « Lirandel 2032 » (note de M. Antoine BROSSELIN, directeur général, et liste des demandes des services, février 2029)

**A. Note du directeur général**

« Depuis l'adoption de "Lirandel 2032", chaque service m'a adressé, par courriel, le projet numérique qu'il juge le plus urgent. Le Festival n'a jamais établi de schéma directeur du système d'information : jusqu'ici, nous avons lancé les projets au fil des demandes et des occasions. Le conseil d'administration vote chaque année, en décembre, le budget de l'année suivante ; il veut savoir ce que nous ferons d'ici 2032, dans quel ordre et pourquoi. Je vous demande une méthode et une proposition d'ordre de réalisation. »

**B. Les six demandes**

| N° | Projet | Demandé par | Ce que dit le service | Charge pour le pôle SI (estimation de M. TERNAVAUX) |
|---|---|---|---|---|
| P1 | Application mobile du festivalier « Lirandel en poche » | responsable de la billetterie et des publics | billets, programme, plan des lieux, alertes ; un mécène s'est engagé à la financer si elle est en service pour le festival de juillet 2030 (annexe 1.7) | forte, avec une agence de développement externe |
| P2 | Refonte du site internet et de sa boutique | responsable de la communication | site mis en ligne en 2019 ; environ 65 % des visites se font depuis un téléphone, sur des pages mal adaptées ; la boutique est séparée du site | moyenne |
| P3 | Référentiel unique des publics | responsable de la billetterie et des publics ; responsable du mécénat | un même spectateur peut figurer dans la billetterie, la boutique, l'outil des donateurs et la plateforme vidéo, sous des fiches différentes ; personne ne sait combien de personnes différentes fréquentent le Festival ; l'application et le site en auraient besoin pour reconnaître un spectateur | forte |
| P4 | Surtitrage automatique | responsable de la billetterie et des publics, avec des réserves de la directrice artistique | proposition d'un jeune éditeur (annexe 1.5) ; les surtitres sont aujourd'hui préparés à la main | faible pour un essai |
| P5 | Outil de gestion des engagements d'artistes | administratrice de production | erreurs de dates et retards de paiement en 2028 (annexe 1.4) | moyenne |
| P6 | Remplacement de la billetterie | responsable de la billetterie et des publics | le contrat avec l'éditeur actuel prend fin le 31 décembre 2030 ; le conseil d'administration juge la commission par billet élevée ; la billetterie porte 45 % des produits | forte |

**C. Contraintes rappelées par M. TERNAVAUX**

- Aucune mise en service n'est possible entre le 1er mai et le 31 août : les équipes préparent puis exploitent le festival.
- Aucun changement touchant la billetterie n'est possible entre le 1er décembre et le 28 février, autour de l'ouverture des ventes à la mi-janvier.
- Le pôle SI consacre environ 60 % de son temps au fonctionnement courant ; il ne peut pas conduire plus de deux projets importants à la fois.
- Plusieurs projets dépendent les uns des autres : l'application affiche les billets vendus par la billetterie et reconnaîtrait le spectateur grâce au référentiel des publics ; le site renvoie vers la billetterie pour l'achat des billets.

Aucun chiffrage des projets, aucun calcul de rentabilité et aucune analyse stratégique générale du secteur ne sont attendus.

### ANNEXE 1.3 – « Nous sommes au niveau 4 » (auto-évaluation de la maturité numérique remplie par les chefs de service et constats de M. Julien TERNAVAUX, janvier 2029)

**A. L'auto-évaluation présentée au conseil d'administration de décembre 2028**

Chaque chef de service a rempli, en une heure, un questionnaire d'une page pour son propre domaine. Il attribuait une note de 1 (« débutant ») à 5 (« excellent ») ; les notes intermédiaires n'étaient pas définies. Aucun référentiel n'était cité et aucune pièce n'était demandée.

| Domaine | Note | Commentaire du chef de service |
|---|---|---|
| Relation avec les publics | 4 | « Nous avons une billetterie en ligne, un site, une plateforme vidéo et une lettre d'information : nous sommes très numériques. » |
| Exploitation des productions | 4 | « Toutes les répétitions sont saisies dans le logiciel de planification. » |
| Gestion administrative et financière | 3 | « Le PGI fonctionne bien. » |
| Diffusion numérique | 4 | « Vingt spectacles diffusés en 2028. » |

La dernière diapositive présentée au conseil concluait : « Nous sommes au niveau 4. »

**B. Constats de M. Julien TERNAVAUX**

| Domaine | Constats |
|---|---|
| Relation avec les publics | les spectateurs figurent dans quatre fichiers non reliés (billetterie, boutique, outil des donateurs, plateforme vidéo) ; sur un échantillon de 1 000 fiches de la billetterie examiné en 2028, environ 300 étaient des doublons ; la lettre d'information est envoyée deux fois par an à partir d'un tableur fusionné à la main ; aucun indicateur sur les publics (renouvellement, fidélité, part des jeunes) n'est suivi |
| Exploitation des productions | les répétitions sont bien saisies dans le logiciel de planification, mais les plannings techniques (montages, lumières, équipes) sont tenus par chaque régisseur dans ses tableurs personnels ; en 2028, trois conflits de salle ou d'équipe ont été découverts le jour même ; chaque production est préparée selon les habitudes de son régisseur, sans procédure écrite ; aucun indicateur n'est suivi |

**C. La demande de la présidente**

Mme Claire AUDRESSAC : « Avant de voter des projets, le conseil veut un vrai diagnostic, pas une impression. »

La gestion des compétences n'est pas à traiter et aucune démarche de certification n'est attendue.

### ANNEXE 1.4 – De l'engagement à la paie (description du processus d'engagement d'un artiste invité par Mme Inès CHAMBRELIN, administratrice de production, janvier 2029)

**A. Les étapes**

Le Festival engage chaque année environ 350 artistes invités (solistes, chefs d'orchestre, metteurs en scène), parmi les quelque 1 100 contrats courts de l'année.

| N° | Étape | Acteur | Support ou outil |
|---|---|---|---|
| 1 | Proposition artistique : choix de l'artiste, des dates et du cachet | directrice artistique, Mme Hortense GALMIARD | courriel à l'administratrice de production |
| 2 | Accord de l'artiste ou de son agent | administratrice de production | échange de courriels |
| 3 | Préparation du contrat | administratrice de production | traitement de texte, à partir d'un modèle ; dates et cachet recopiés depuis les courriels |
| 4 | Planning des répétitions et des représentations | régie de production | logiciel de planification ; dates ressaisies depuis le contrat |
| 5 | Réservation de l'hôtel et du transport | assistante de production | téléphone ; confirmations conservées dans sa messagerie |
| 6 | Calcul des défraiements (repas, déplacements) | assistante de production | tableur |
| 7 | Transmission à la paie | service de la paie | cachet, dates et défraiements ressaisis dans le logiciel de paie à partir du contrat et du tableur, en fin de mois |
| 8 | Remboursement des frais engagés par l'artiste | comptabilité | notes de frais sur papier, remises après le départ de l'artiste, puis saisies dans le PGI |

**B. Ce qui s'est passé en 2028**

- Les informations d'un engagement (identité, dates, cachet, hébergement) sont saisies environ cinq fois, dans cinq outils différents.
- 40 contrats portaient des dates différentes de celles du planning.
- 25 artistes ont été payés plus d'un mois après leur dernière représentation.
- Un soliste est arrivé alors que son hôtel avait été réservé pour la semaine suivante.
- Environ 600 notes de frais papier ont été traitées par la comptabilité.
- Aucun outil ne permet de savoir où en est un engagement ; Mme CHAMBRELIN : « Pour savoir si un artiste a signé, s'il a son hôtel et s'il a été payé, je dois interroger trois personnes. »

Aucune règle du droit du travail ni de la paie n'est à exposer et aucun détail technique des échanges n'est attendu.

### ANNEXE 1.5 – Des surtitres traduits par une machine ? (proposition de LYRÉVIA et réserves de Mme Hortense GALMIARD, directrice artistique, février 2029)

**A. Les surtitres aujourd'hui**

Pour chaque opéra, une surtitreuse indépendante prépare les surtitres en français et en anglais à partir du livret, dont le texte est connu à l'avance ; il lui faut environ six semaines par œuvre. Pendant la représentation, un régisseur fait défiler les surtitres à la main, phrase par phrase, sur l'écran placé au-dessus de la scène.

**B. La proposition de LYRÉVIA**

LYRÉVIA, jeune éditeur créé en 2027, propose un surtitrage automatique :
- un logiciel de **reconnaissance de la parole**, fondé sur un modèle d'apprentissage automatique entraîné par l'éditeur sur des enregistrements de voix, transcrit en texte ce qui est chanté sur scène ;
- un logiciel de **traduction automatique**, entraîné sur de grands volumes de textes et de leurs traductions, traduit ce texte en anglais, en allemand et en espagnol ;
- les surtitres s'affichent sur l'écran au-dessus de la scène et, en option, sur le téléphone des spectateurs.

L'offre est facturée par abonnement ; LYRÉVIA ne demande ni le livret ni la partition.

**C. Les essais**

| Essai | Ce qui a été traduit | Phrases jugées correctes par la surtitreuse |
|---|---|---|
| Concert-lecture à l'auditorium (texte parlé), novembre 2028 | lecture de lettres de compositeurs entre les morceaux | environ 95 % |
| Répétition d'un opéra, airs lents chantés par un seul chanteur, décembre 2028 | airs lents | environ 85 % |
| Même répétition, airs rapides et ensembles (plusieurs chanteurs en même temps) | airs rapides et ensembles | environ 55 % |
| Répétition d'une œuvre baroque chantée dans un italien ancien | récitatifs et airs | environ la moitié |

Les surtitres s'affichaient environ trois secondes après le chant.

**D. Réserves de Mme Hortense GALMIARD**

« La démonstration sur le concert-lecture était convaincante. Mais à l'opéra, un contresens pendant un air, c'est le spectacle qui est trahi devant 2 000 personnes. Et pourquoi deviner ce que chantent les artistes, alors que nous avons le livret ? »

Aucun développement n'est demandé et aucune analyse juridique des droits sur les livrets ou sur les traductions n'est attendue.

### ANNEXE 1.6 – Le contrat avec VELDRASSE Services (extraits du contrat de support et d'infogérance et notes de M. Julien TERNAVAUX, février 2029)

**A. Extraits du contrat**

VELDRASSE Services est l'ESN, de 60 salariés, qui assure le support des utilisateurs et l'infogérance des serveurs et du réseau du Festival.

| Article | Extrait |
|---|---|
| Article 1 – Objet | « VELDRASSE Services assure le support des utilisateurs du Festival et l'infogérance de ses serveurs et de son réseau. » |
| Article 2 – Durée | « Le contrat est conclu pour trois ans, du 1er octobre 2026 au 30 septembre 2029. Les parties examinent son renouvellement au plus tard trois mois avant son terme. » |
| Article 3 – Prix | « Forfait de 180 000 € par an, payable par mensualités égales. » |
| Article 4 – Horaires | « Le support est assuré du lundi au vendredi, de 9 h à 18 h ; la surveillance des serveurs et du réseau est assurée aux mêmes heures. En dehors de ces horaires, VELDRASSE Services intervient au mieux, sans délai garanti. » |

Le contrat ne prévoit aucun délai d'intervention ou de rétablissement, aucun indicateur, aucun comité de suivi et aucune clause sur la fin du contrat.

**B. Notes de M. Julien TERNAVAUX**

| Donnée | Valeur |
|---|---|
| Demandes de support par mois, de septembre à mai | environ 30 |
| Demandes de support en janvier (ouverture des ventes) | environ 80 |
| Demandes de support en juillet (festival) | environ 120 |
| Représentations du festival qui ont lieu le soir ou le week-end | presque toutes |

- Samedi 15 juillet 2028, vers 21 h : les lecteurs du contrôle des billets du théâtre de plein air sont tombés en panne. VELDRASSE Services, appelée, n'est intervenue que le lundi matin ; les billets de 2 000 spectateurs ont été vérifiés à la main et la représentation a commencé avec 40 minutes de retard.
- Samedi 29 juillet 2028, en soirée : le réseau des guichets de l'auditorium est tombé en panne ; aucun billet n'a pu être vendu sur place de toute la soirée. L'incident n'a été résolu que le lundi.
- VELDRASSE Services propose de remplacer le contrat par un forfait « premium », avec un support et une surveillance 24 heures sur 24 et 7 jours sur 7 toute l'année, pour 300 000 € par an.
- « Je n'ai besoin d'un support renforcé que pendant les cinq semaines du festival et quelques jours autour de l'ouverture des ventes. Le reste de l'année, le contrat actuel nous suffit. »
- « Les autres clients de VELDRASSE Services, des entreprises, la sollicitent peu en juillet et en août. Le Festival représente environ 3 % de son chiffre d'affaires. »
- « Il n'existe que deux autres ESN dans la région, et aucune ne connaît le spectacle. Changer de prestataire demanderait environ six mois. »
- M. BROSSELIN : « Je n'irai pas au-delà de 200 000 € par an pour ce contrat. »

Aucune analyse juridique au-delà du principe n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.7 – L'application du festivalier « Lirandel en poche » (fiche de lancement du projet, février 2029)

| Rubrique | Contenu |
|---|---|
| Objet | une application pour téléphone, au nom du Festival, destinée aux spectateurs |
| Fonctions envisagées | afficher les billets achetés sur la billetterie en ligne, que les lecteurs du contrôle lisent à l'entrée ; programme et horaires ; plan des six lieux ; alertes (changement d'horaire, météo pour les représentations en plein air) ; en option, les surtitres sur le téléphone (annexe 1.5) |
| Sponsor | M. Antoine BROSSELIN, directeur général |
| Demandeur | la responsable de la billetterie et des publics, très prise de la mi-janvier à la fin du mois d'août |
| Date de mise en service | intangible : l'application doit être utilisable dès l'ouverture du festival de juillet 2030 ; le mécène qui la finance en a fait une condition |
| Besoins des publics | encore flous : aucune enquête n'a été faite ; la communication veut d'abord le programme, la billetterie d'abord les billets ; personne ne sait ce que les jeunes spectateurs attendent |
| Exigences du contrôle des billets | fixes et connues : format du code du billet imposé par la billetterie et par les lecteurs existants ; lecture possible sans réseau, car le réseau mobile du théâtre de plein air est saturé dès que les 2 000 spectateurs arrivent ; aucune erreur admise à l'entrée |
| Réalisation | une agence de développement externe, qui livre d'habitude une version testable toutes les deux semaines |
| Tests | des bénévoles et les jeunes de l'académie (présents chaque printemps) se sont portés volontaires |
| Données traitées | identité des spectateurs, billets achetés, position du téléphone si le spectateur l'accepte pour le plan des lieux |

Aucun chiffrage du projet n'est attendu et aucune liste des risques du projet n'est demandée.

### ANNEXE 1.8 – Ce qui se perd chaque année (témoignages recueillis par le pôle SI, janvier 2029)

- **M. Fabrice SAUVERLIN, directeur technique** : « En 2028, nous avons repris une production de 2017. Les plans de lumière étaient sur deux clés USB, dont une illisible ; les conduites (le déroulé des effets, minute par minute) étaient dans la messagerie d'un régisseur parti en 2020 ; les notes de mise en scène étaient incomplètes. Il a fallu trois semaines pour tout reconstituer. Nous reprenons en moyenne deux productions anciennes par an. »
- **Mme Laetitia FRÉMONDAL, chargée des bénévoles** : « Sur nos 350 bénévoles, environ 60 % sont nouveaux chaque été. Je les forme oralement en une demi-journée : placement, accueil, que faire quand un billet ne passe pas. Pendant le festival, ils me posent cent fois les mêmes questions par téléphone, et les anciens connaissent des astuces que personne n'a jamais écrites. »
- **Un régisseur** : « Les photos de plateau, qui montrent où sont posés les décors et les repères au sol, on les partage sur un groupe de messagerie instantanée sur nos téléphones personnels, une quarantaine de techniciens. Quand quelqu'un change de téléphone ou quitte le groupe, elles disparaissent. »
- **M. Julien TERNAVAUX** : « L'intranet ouvert en 2021 compte environ 120 pages ; la plupart n'ont pas été mises à jour depuis 2023 et personne n'en est responsable. La suite bureautique en ligne offre un espace de stockage partagé que personne n'organise. »

Aucun outil réel n'est à nommer, aucune règle de sécurité des lieux n'est à exposer et la gestion des compétences n'est pas à traiter.

### ANNEXE 1.9 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Planification stratégique du SI | notions de cours | le schéma directeur du SI fixe, pour trois à cinq ans et à partir de la stratégie de l'organisation, les orientations du SI, sa cible et un portefeuille de projets priorisé ; démarche : cadrage, diagnostic, orientations et cible, plan d'actions, pilotage et révision ; un portefeuille de projets s'arbitre selon la valeur, le risque, la charge et les dépendances ; un schéma directeur n'est pas un plan de projet |
| Maturité numérique | notions de cours ; CMMI V3.0 (CMMI Institute, ISACA) ; COBIT 2019 (ISACA) ; MAGNum 2026 (Cigref, IFACI, ISACA France) | évaluer la maturité, c'est situer chaque domaine, preuves à l'appui, sur une échelle de niveaux décrits, pour fixer une cible ; CMMI décrit cinq niveaux de maturité (initial, géré, défini, géré quantitativement, en optimisation) ; COBIT 2019, référentiel de gouvernance et de management de l'informatique, évalue la capacité des processus de 0 à 5 ; MAGNum 2026, modèle de maturité et d'audit de la gouvernance du numérique, compte 13 vecteurs notés de 1 à 5 ; aucun n'est une norme |
| Processus et architecture du SI | notions de cours ; BPMN 2.0.2 (OMG), notation des processus | un processus est un enchaînement d'activités, déclenché par un événement, qui produit un résultat ; l'architecture du SI organise les applications et leurs échanges : une donnée de référence a un seul propriétaire, elle est saisie une seule fois et circule par des échanges automatiques plutôt que par des ressaisies |
| Intelligence artificielle | notions de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 : en vigueur, application échelonnée | l'apprentissage automatique produit un résultat (transcription, traduction, classement) à partir d'un modèle entraîné sur des exemples : ce résultat est probable, non garanti exact, et dépend de la ressemblance entre les données d'entraînement et la situation réelle ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA doivent assurer à leur personnel un niveau suffisant de maîtrise de l'IA ; depuis le 2 août 2026, des obligations de transparence s'appliquent |
| Contrats avec une ESN et négociation | notions de cours ; ITIL, référentiel de gestion des services informatiques | niveaux de service (SLA) mesurables : horaires, délais de prise en charge et de rétablissement, astreinte, pénalités ; comités de suivi et indicateurs ; réversibilité ; préparer une négociation : objectifs hiérarchisés, marge de chaque objectif (position idéale, position acceptable, point de rupture), contreparties, risques, solution de repli en cas d'échec |
| Méthodes de projet | notions de cours ; The Scrum Guide (novembre 2020) | cycle en V : phases successives (besoin, spécifications, conception, réalisation) et tests en miroir ; agile : livraisons courtes et fréquentes, priorités revues avec le métier ; Scrum : Product Owner, Scrum Master, Developers, sprints d'un mois au plus ; approche hybride : cadrage et parties stables en V, parties évolutives en itérations ; rôles : sponsor, maîtrise d'ouvrage, maîtrise d'œuvre, chef de projet ; jalons : points de décision datés |
| Outils de gestion des connaissances | notions de cours | connaissances tacites (savoir-faire des personnes) et explicites (formalisées) ; un dispositif de gestion des connaissances combine outils, processus et culture du partage ; outils : gestion électronique des documents (GED : classement, métadonnées, versions, droits d'accès), wiki (pages rédigées et mises à jour à plusieurs), forum (questions et réponses), intranet (portail d'information interne), intégrés au travail quotidien et aux autres applications |
| Règlement (UE) 2016/679 (RGPD) | applicable depuis le 25/05/2018 | protège les données personnelles des spectateurs, des artistes, des techniciens, des salariés et des bénévoles, y compris les images où ils apparaissent ; seules les données nécessaires à la finalité poursuivie sont collectées |

### Travail à faire

Le Festival lance ses projets numériques au fil des demandes, sans plan d'ensemble ; il croit son numérique mature sans l'avoir mesuré ; l'engagement d'un artiste passe par cinq outils qui ne se parlent pas ; un éditeur propose de confier les surtitres à une machine ; le contrat avec l'ESN ne couvre pas les soirées du festival ; l'application du festivalier doit être prête à une date fixée par son mécène ; et les savoirs des productions et des bénévoles se perdent d'une saison à l'autre. M. BROSSELIN et Mme AUDRESSAC vous demandent de planifier, de gouverner et de faire évoluer le système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.9 ainsi que vos connaissances professionnelles.

**1.1 – La planification du système d'information et la priorisation des six projets (3,5 points)**

Présentez la démarche de planification stratégique du système d'information (étapes, productions, acteurs, horizon) que vous proposez au Festival, en l'adaptant à une association dont l'activité est saisonnière et dont le budget est voté chaque année. Construisez ensuite, à partir de l'annexe 1.2, une grille de priorisation à quatre critères, appliquez-la aux six projets et proposez un ordre de réalisation compatible avec les contraintes du Festival. Aucun chiffrage, aucun calcul de rentabilité et aucune analyse stratégique générale du secteur ne sont attendus.

**1.2 – Le diagnostic de la maturité numérique (3 points)**

Relevez, à partir de l'annexe 1.3, trois limites de l'auto-évaluation présentée au conseil d'administration. Présentez ce qu'apporte un référentiel de maturité, en retenant CMMI ou COBIT 2019 et en justifiant votre choix. Construisez ensuite, pour les domaines « relation avec les publics » et « exploitation des productions », une grille de maturité à quatre niveaux différenciés, puis situez le Festival sur cette grille. La gestion des compétences n'est pas à traiter.

**1.3 – Le processus d'engagement d'un artiste et le surtitrage automatique (2 points)**

Analysez, à partir de l'annexe 1.4, trois dysfonctionnements du processus d'engagement d'un artiste invité, puis montrez le rôle que l'architecture du système d'information peut jouer dans sa rationalisation. Expliquez ensuite, à partir de l'annexe 1.5, le fonctionnement du surtitrage automatique proposé par LYRÉVIA et deux de ses limites pour un opéra. Aucune règle du droit du travail ni de la paie n'est à exposer.

**1.4 – La négociation du renouvellement du contrat avec VELDRASSE Services (2 points)**

Préparez, à partir de l'annexe 1.6, la négociation du renouvellement du contrat de support et d'infogérance : trois objectifs du Festival, avec pour chacun sa marge de négociation, deux risques de cette négociation et la solution de repli du Festival en cas d'échec. Aucune analyse juridique au-delà du principe n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – La méthode du projet « Lirandel en poche » (2 points)**

Comparez, à partir de l'annexe 1.7, le cycle en V, une méthode agile et une approche hybride pour le projet d'application du festivalier. Recommandez-en une, puis précisez deux rôles et deux jalons du projet. Aucun chiffrage du projet n'est attendu.

**1.6 – Les outils de gestion des connaissances au service des reprises et des bénévoles (1,5 point)**

Proposez, à partir de l'annexe 1.8, trois outils de gestion des connaissances, choisis parmi la GED, le wiki, le forum et l'intranet, intégrés au système d'information du Festival. Pour chacun, précisez les savoirs qu'il conserve, ses utilisateurs et son raccordement aux applications existantes. Aucun produit du marché n'est à nommer.
