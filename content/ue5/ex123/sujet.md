# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 123

**DOSSIER 3 – AUDITER, FIABILISER, SÉCURISER ET MESURER L'EMPREINTE DU SYSTÈME D'INFORMATION (13 points)**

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

### ANNEXE 3.1 – Les donateurs méritent mieux (délibération du conseil d'administration du jeudi 14 décembre 2028 et note de Mme Solène QUERVANDE, responsable du mécénat, janvier 2029)

**A. Extrait de la délibération du conseil d'administration**

« Le conseil a pris connaissance de trois lettres de donateurs adressées à la présidente à l'automne 2028 et de l'écart, relevé à la clôture des comptes, entre le montant des dons suivi par le service du mécénat et celui de la comptabilité. Les dons et le mécénat sont au cœur du deuxième objectif de "Lirandel 2032" : la confiance des donateurs et des mécènes ne doit pas être mise en jeu. Le conseil demande au directeur général de faire conduire une mission d'audit du système d'information des donateurs et des mécènes, qui portera sur sa performance, sa conformité et sa gouvernance. La mission pourra être confiée à un cabinet extérieur ou à une équipe interne ; le choix sera justifié. Le rapport sera présenté au conseil lors de sa séance du jeudi 14 juin 2029. »

**B. Note de Mme Solène QUERVANDE, responsable du mécénat, au directeur (à la directrice) administratif(ve) et financier(ère)**

- **L'outil des donateurs** : l'outil de gestion de la relation avec les donateurs et les mécènes est un logiciel en ligne choisi en 2019 par le service du mécénat, sans le pôle SI. Il contient 25 000 fiches : environ 3 000 donateurs particuliers actifs, 120 mécènes, des donateurs anciens et des spectateurs qui ont coché « je souhaite soutenir le Festival » lors d'un achat de billet. Le service du mécénat compte quatre personnes.
- **Ce qui ne va pas** :
  - en novembre 2028, 140 donateurs qui avaient demandé à ne plus être sollicités ont reçu l'appel aux dons de fin d'année : leur demande avait été notée dans un champ de commentaire libre, que l'extraction préparée pour l'envoi ne lit pas ; trois d'entre eux ont écrit à la présidente ;
  - au 31 décembre 2028, l'outil totalise 1,52 M€ de dons des particuliers pour 2028, la comptabilité 1,46 M€ ; personne ne sait expliquer l'écart de 60 k€ : les dons par chèque sont saisis à la main dans l'outil par le service du mécénat, et séparément en comptabilité à partir des remises de chèques ; les dons en ligne arrivent du site par un fichier hebdomadaire ;
  - l'accès à l'outil devait être réservé au service du mécénat ; en réalité, les 110 salariés permanents y disposent d'un compte, tous avec le même profil, qui permet de consulter et de modifier toutes les fiches, y compris les montants des dons ;
  - pour le gala des mécènes du samedi 17 juin 2028, une chargée de mission a exporté les 1 000 principaux donateurs (nom, adresse, téléphone, montants donnés depuis 2019) dans un tableur, qu'elle a conservé sur son ordinateur personnel et transmis par sa messagerie personnelle au traiteur et à l'agence chargée de l'événement ;
  - aucune durée de conservation n'est fixée : environ 9 000 fiches concernent des personnes qui n'ont plus rien donné depuis 2015 ;
  - personne n'est désigné comme responsable de l'outil ; le contrat de l'éditeur n'a jamais été relu ; l'outil ne figure pas au registre des traitements commencé par le pôle SI en 2025 ;
  - la direction ne dispose d'aucun suivi des dons : chaque mois, le service recompose ses statistiques dans un tableur.
- **Les possibilités pour la mission** :
  - un cabinet extérieur spécialisé dans l'audit des systèmes d'information propose une mission de 30 k€, réalisable de mars à mai 2029 ;
  - une équipe interne pourrait réunir Mme Nadège BELCOURNE, comptable, un membre du pôle SI et moi-même, chacun pour une dizaine de jours de travail, du lundi 5 mars au jeudi 31 mai 2029. Le Festival n'a pas de service d'audit interne.

La fiscalité des dons et du mécénat n'est pas à traiter ; aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus.

### ANNEXE 3.2 – Des billets impossibles à copier ? (chiffres de la revente illicite en 2028, par Mme Agathe BRIZANDE, responsable de la billetterie et des publics, et proposition de SCELLIDA, janvier 2029)

**A. La revente illicite en 2028**

- Les billets vendus en ligne sont envoyés par courriel, sous la forme d'un fichier portant un code à lire à l'entrée ; une copie du fichier ou une capture d'écran passe le contrôle tant que le billet d'origine n'a pas été présenté.
- Environ 3 000 billets du festival, surtout pour les premières d'opéra au théâtre de plein air, ont été revendus sur des sites d'annonces et de revente non autorisés par le Festival, jusqu'à trois fois leur prix ; le Festival ne propose aucune revente officielle et ne perçoit rien sur ces reventes.
- 180 spectateurs se sont présentés avec un billet déjà utilisé ou falsifié et ont été refusés à l'entrée ; le Festival a reçu environ 250 réclamations.
- Selon l'enquête des publics de 2027, environ un spectateur sur cinq n'utilise pas de smartphone.

**B. Extrait de la proposition de SCELLIDA, jeune entreprise de billets numériques**

« Chaque billet du Festival deviendrait un jeton non fongible, unique (date, lieu, place), inscrit sur un registre distribué et rattaché au portefeuille numérique du spectateur, que celui-ci crée gratuitement dans notre application pour smartphone. À l'entrée, l'application affiche un code qui change toutes les trente secondes : une copie ne passe plus.

La revente ne serait possible que sur notre place de marché, à un prix plafonné à 110 % du prix d'origine ; 5 % de chaque prix de revente seraient reversés au Festival, et l'acheteur paierait 1 € de frais. Après le spectacle, le jeton resterait dans le portefeuille comme souvenir numérique.

Nos frais : 0,40 € par billet émis, soit environ 50 k€ par an pour 120 000 billets, en plus de la commission de votre éditeur de billetterie, SCÉNALYS, avec lequel nous sommes reliés. Deux registres sont possibles : une blockchain publique à preuve d'enjeu, où chaque billet et chaque revente sont visibles de tous, ou une blockchain de consortium, que nous exploitons avec trois autres festivals, dont nous faisons fonctionner les nœuds. Dans les deux cas, la consommation d'énergie par billet est sans commune mesure avec celle des premières blockchains. Le registre ne contient que l'adresse du portefeuille, la représentation et la place ; l'identité du spectateur reste dans notre application.

Notre plateforme est certifiée conforme à la norme ISO 22739. Nos billets étant des jetons, ils relèvent du règlement MiCA, qui protège les spectateurs. »

SCELLIDA ne fournit aucune mesure de la consommation d'énergie de ses registres. Aucun développement de registre ni de contrat intelligent n'est attendu ; aucune fiscalité, aucune analyse juridique et aucune règle sur la revente de billets ne sont à traiter.

### ANNEXE 3.3 – De la billetterie aux comptes (note de Mme Nadège BELCOURNE, comptable, et constats, janvier 2029)

**A. La chaîne des recettes en 2028**

| Canal | Billets | Recettes en comptabilité | Fonctionnement |
|---|---|---|---|
| Site internet | 84 000 | 11,0 M€ | vente dans la billetterie en ligne de SCÉNALYS ; paiement par carte, encaissé par un prestataire de paiement, qui verse les fonds au Festival deux jours plus tard |
| Guichets (auditorium et lieux du festival) | 24 000 | 2,8 M€ | vente dans la même billetterie par les agents des guichets ; espèces, cartes et chèques ; caisse clôturée chaque soir par l'agent qui l'a tenue |
| Trois revendeurs (office de tourisme, association de comités d'entreprise, agence de séjours musicaux) | 12 000 | 1,5 M€ | contingents de places attribués dans la billetterie ; relevé mensuel des ventes envoyé par chaque revendeur |
| **Total** | **120 000** | **15,3 M€** | |

S'y ajoutent 6 000 invitations et exonérations (billets à 0 €) en 2028, contre 4 000 en 2026.

**B. Les constats de Mme BELCOURNE**

| N° | Constat |
|---|---|
| C1 | Tous les comptes de la billetterie, y compris les huit comptes communs des guichets, peuvent créer une invitation ou appliquer une exonération, sans validation et sans motif obligatoire ; 900 invitations de 2028 n'ont aucun motif. |
| C2 | Deux représentations au théâtre de plein air ont été touchées par l'orage : le samedi 22 juillet 2028 (annulée avant le début, 2 000 spectateurs, remboursement intégral) et le mercredi 26 juillet 2028 (interrompue après quarante minutes, 1 800 spectateurs, remboursement de la moitié du prix, selon la règle décidée par la direction). Sur 3 800 spectateurs concernés, 2 900 ont été remboursés, pour 250 k€, et 900 ont choisi un avoir valable sur les spectacles de la saison, pour 100 k€. Une agente de billetterie a calculé les remboursements dans un tableur, à partir d'une extraction de la billetterie, puis les a saisis elle-même dans l'outil du prestataire de paiement : 40 spectateurs ont été remboursés deux fois. |
| C3 | Les avoirs sont suivis dans le tableur de l'agente ; personne ne rapproche les avoirs utilisés dans la billetterie de ceux du tableur. À la fin de décembre 2028, 18 k€ d'avoirs utilisés ne figurent pas dans le tableur. |
| C4 | Chaque mois, j'exporte de la billetterie un fichier des ventes par jour, par canal et par mode de paiement. Je le retraite à la main dans un tableur pendant deux jours (regroupement des tarifs, suppression des lignes d'invitations, ajout des relevés des revendeurs, correction des annulations), puis je l'importe dans le PGI. Il n'existe aucun total de contrôle ; les lignes rejetées à l'import sont corrigées dans le tableur, sans trace. |
| C5 | Mme Agathe BRIZANDE, responsable de la billetterie et des publics, et ses deux adjoints ont les droits d'administrateur de la billetterie : ils créent les tarifs, vendent, annulent, remboursent et clôturent les caisses. |
| C6 | Une annulation efface la vente dans la billetterie : ni son auteur, ni son motif, ni sa date ne sont conservés. |
| C7 | Au 31 décembre 2028, la billetterie totalise 15,42 M€ de ventes pour 2028, la comptabilité 15,3 M€ ; l'écart de 120 k€ n'est pas expliqué. Aucun rapprochement entre la billetterie, les versements du prestataire de paiement, les remises en banque et la comptabilité n'est fait en cours d'année. |

Aucune écriture, aucune règle comptable, aucun audit légal et aucune analyse d'écarts ne sont attendus ; les options de renouvellement de la billetterie ne sont pas à comparer ; aucune règle sur le remboursement des billets n'est à traiter.

### ANNEXE 3.4 – Qui a accès à quoi ? (inventaire des comptes et récit de deux incidents, par M. Julien TERNAVAUX, responsable des systèmes d'information, janvier 2029)

**A. Inventaire des comptes (janvier 2029)**

| Application | Comptes | Constats |
|---|---|---|
| Billetterie (SCÉNALYS) | 60 comptes nominatifs et 8 comptes communs « GUICHET-1 » à « GUICHET-8 » | les 30 agents saisonniers des guichets du festival se partagent les huit comptes communs, dont les mots de passe n'ont pas changé depuis 2025 |
| Logiciel de planification des productions | 420 comptes | 260 comptes d'artistes et de techniciens engagés en 2027, qui y consultaient leur planning, sont toujours actifs |
| Messagerie et suite bureautique en ligne | 180 comptes ouverts pour les saisonniers de 2028 | 150 sont toujours actifs |
| Application des lecteurs du contrôle des billets | 60 lecteurs | les 120 bénévoles du contrôle se connectent avec le compte de Mme Laetitia FRÉMONDAL, chargée des bénévoles, dont le mot de passe est écrit sur la mallette des lecteurs |
| Plateforme vidéo et espace de stockage des captations | 1 compte d'administrateur | la société de production audiovisuelle qui réalise les captations dispose depuis 2024 d'un accès d'administrateur permanent, utilisé par une dizaine de ses techniciens, sans trace des connexions |

- Les comptes des contrats courts (environ 1 100 par an) sont créés par le pôle SI sur demande par courriel de l'administration de production, sans date de fin ; aucun départ n'est signalé au pôle SI.
- Les bénévoles sont renouvelés à 60 % chaque été ; ils sont recrutés et formés par Mme FRÉMONDAL en juin.
- Aucune revue des comptes et des droits n'a jamais été faite.

**B. Deux incidents de 2028**

- **Mardi 18 janvier 2028, ouverture des ventes du festival** : à 10 h, le service de la communication envoie un courriel d'annonce aux 40 000 adresses de la lettre d'information ; dans les minutes qui suivent, 25 000 personnes se connectent à la billetterie, contre 2 000 au plus fort d'une journée ordinaire. SCÉNALYS, qui n'avait pas été prévenue, ne peut faire face : la billetterie en ligne reste inaccessible de 10 h à 13 h, et les guichets, qui utilisent le même logiciel, sont bloqués. Le site affiche une page d'erreur, sans message ; le Festival reçoit environ 1 500 appels. Environ 300 commandes payées n'ont donné lieu à aucun billet : il faut deux semaines pour les reconstituer à la main à partir des relevés du prestataire de paiement. Le premier jour représente habituellement 15 % des ventes du festival. En janvier 2029, prévenue un mois à l'avance, SCÉNALYS a renforcé ses capacités et l'ouverture des ventes du mardi 16 janvier 2029 s'est déroulée sans interruption ; rien n'a été écrit pour les années suivantes, et aucune solution de repli n'est prévue si l'incident se reproduisait.
- **Samedi 15 juillet 2028, première de l'opéra d'ouverture au théâtre de plein air** : vers 21 h, le réseau sans fil installé pour l'été tombe en panne ; les lecteurs, qui interrogent la billetterie en direct, ne fonctionnent plus. Faute de réseau, les contrôleurs utilisent une liste papier imprimée à partir d'une extraction de la veille ; les billets des 2 000 spectateurs sont vérifiés à la main et la représentation commence avec 40 minutes de retard. La liste ne comprenait pas les 150 billets vendus le jour même : leurs acheteurs ont été admis sur leur parole.

Le Festival n'a aucun plan de continuité ; aucune durée maximale d'interruption ni aucune perte de données admissible n'ont été fixées. Aucun test technique de sécurité, aucun paramétrage d'équipement et aucun produit du marché ne sont attendus ; le contrat avec l'ESN n'est pas à traiter dans ce dossier.

### ANNEXE 3.5 – Mesurer l'empreinte de notre numérique (premier bilan de M. Julien TERNAVAUX et questions du conseil d'administration, décembre 2028)

**A. Le premier bilan présenté au conseil**

« En 2028, la salle des serveurs de l'auditorium a consommé 60 MWh d'électricité, d'après le sous-compteur de la salle, soit 5 % de la consommation de l'auditorium. Notre numérique est donc sobre. »

**B. Ce que ce bilan ne prend pas en compte**

| Élément | Données |
|---|---|
| Captations | 20 spectacles filmés par an, chacun par huit caméras en haute définition ; environ 4 To par spectacle (prises brutes et version montée), soit 80 To par an ; la direction artistique envisage l'ultra haute définition à partir de 2030, qui multiplierait les volumes |
| Diffusion | en direct et en différé sur la plateforme vidéo, qui compte 9 000 abonnés ; jusqu'à 3 000 personnes regardent un direct en même temps ; le fournisseur de la plateforme ne communique aucune donnée environnementale |
| Archives des captations | environ 550 To depuis 2015, sans aucune règle de tri ; les prises brutes de tous les spectacles sont gardées |
| Billets dématérialisés | 84 000 billets envoyés par courriel en 2028 ; 60 lecteurs de billets ; selon les contrôleurs, de nombreux spectateurs impriment encore leur billet |
| Écrans d'information | 40 écrans dans les six lieux du festival et à l'auditorium, allumés jour et nuit pendant les cinq semaines du festival |
| Site internet et boutique | la page d'accueil lance une vidéo dès son ouverture et pèse 9 Mo ; une application mobile pour les festivaliers est à l'étude |
| Équipements | 130 postes de travail, remplacés tous les trois ans quel que soit leur état ; 90 postes retirés depuis 2025 attendent dans la réserve de l'auditorium ; 110 smartphones professionnels |

**C. Les questions des administrateurs**

- « Notre numérique pèse-t-il vraiment si peu ? »
- « Que pèsent nos captations et nos directs, par rapport aux billets papier que nous avons supprimés ? »
- « Faut-il compter les écrans de nos spectateurs qui regardent nos directs chez eux ? »
- « Nous voulons suivre chaque année trois indicateurs de l'empreinte de notre numérique, présentés au conseil avec le tableau de bord de "Lirandel 2032". »

Aucun calcul d'émissions et aucun chiffre d'étude nationale ne sont attendus ; aucun assujettissement de l'association à un cadre de durabilité n'est à déterminer. L'hébergement et la souveraineté des captations ne sont pas à traiter dans ce dossier.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données des donateurs et des mécènes, des spectateurs, des abonnés, des artistes, des techniciens, des salariés et des bénévoles sont des données personnelles : elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; les traitements sont inscrits dans un registre. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Gouvernance du SI | COBIT 2019, ISACA | Référentiel de gouvernance et de management de l'information et des technologies, organisé en 40 objectifs ; utilisable comme grille d'audit. Ce n'est ni une norme ni un logiciel. | Version courante |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, dont le contrôle des accès et la gestion des identités. Son application est volontaire. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité : analyse des impacts sur l'activité, stratégies de continuité, plans, exercices et amélioration. Son application est volontaire. | En vigueur |
| Cryptoactifs | Règlement (UE) 2023/1114 du 31 mai 2023 sur les marchés de crypto-actifs (MiCA) | Il encadre l'offre au public de crypto-actifs, les jetons dits stables et l'agrément des prestataires de services sur crypto-actifs. Les crypto-actifs uniques et non fongibles sont exclus de son champ. | Applicable depuis le 30/12/2024 |
| Vocabulaire des registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition) | Norme de terminologie (bloc, nœud, consensus, jeton, contrat intelligent…) ; ce n'est pas une norme d'exigences et elle ne donne lieu à aucune certification. | En vigueur |
| Mesure des émissions | GHG Protocol, *Corporate Accounting and Reporting Standard* (WRI et WBCSD) ; méthode Bilan Carbone | Cadres de comptabilité des émissions de gaz à effet de serre, réparties en trois périmètres : émissions directes (scope 1), émissions liées à l'énergie achetée (scope 2), autres émissions indirectes, dont la fabrication des équipements achetés, les services achetés et l'utilisation des produits vendus (scope 3). | En vigueur |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), Arcep, Arcom et ADEME | Critères d'écoconception des services numériques, regroupés par thèmes (stratégie, contenus, interface, hébergement…), dont la compatibilité des services avec des équipements anciens. | En vigueur depuis le 17/05/2024 |
| Performance environnementale d'une page web | EcoIndex (Collectif Conception Numérique Responsable) | Note de A à G d'une page web, calculée à partir de sa complexité, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui n'est pas une analyse du cycle de vie. | En vigueur |

La directive (UE) 2022/2555 dite « NIS 2 » n'est pas mobilisée dans ce dossier.

### Travail à faire

Le conseil d'administration s'inquiète du traitement des donateurs et des mécènes ; une jeune entreprise propose des billets numériques infalsifiables pour lutter contre la revente illicite ; la chaîne des recettes de billetterie produit des écarts que personne n'explique ; les accès aux applications ne sont pas maîtrisés et l'ouverture des ventes comme le soir d'une première ont montré la fragilité de l'exploitation ; enfin, la seule mesure de l'empreinte du numérique se limite à la salle des serveurs. M. BROSSELIN et Mme AUDRESSAC vous demandent d'auditer, de fiabiliser, de sécuriser et de mesurer l'empreinte du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La mission d'audit du SI des donateurs et des mécènes (2 points)**

Après avoir défini l'audit du système d'information, présentez, à partir des annexes 3.1 et 3.6, la conduite de la mission demandée par le conseil d'administration : ses objectifs au regard de la performance, de la conformité et de la gouvernance, son périmètre, les référentiels retenus, l'équipe et les conditions de son indépendance, ses étapes et ses livrables. Aucun constat n'est à rédiger ; aucune fiscalité, aucune écriture, aucune règle comptable, aucun audit légal et aucune norme d'audit ne sont attendus.

**3.2 – Des billets émis comme jetons non fongibles (1 point)**

Appréciez, à partir des annexes 3.2 et 3.6, deux opportunités et deux risques des billets émis comme jetons non fongibles sur un registre distribué, situez le projet au regard du règlement MiCA et de la norme ISO 22739, puis donnez votre recommandation. Aucun développement et aucune fiscalité ne sont attendus.

**3.3 – La fiabilisation de la chaîne des recettes de billetterie (3,5 points)**

Définissez la fiabilisation d'un système d'information comptable. Proposez ensuite, à partir de l'annexe 3.3, quatre mesures de fiabilisation de la chaîne des recettes de billetterie, l'une portant sur les contrôles applicatifs, l'une sur l'interface entre la billetterie et le PGI, l'une sur la séparation des tâches et l'une sur la piste d'audit, chacune rattachée à un constat. Indiquez enfin comment le Festival pourrait expliquer chaque mois l'écart entre la billetterie et la comptabilité, et dans quel ordre vous mettriez en œuvre vos mesures. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.4 – Les identités, les accès et la continuité de l'exploitation (3 points)**

Après avoir défini la gestion des identités et des accès, proposez, à partir de l'annexe 3.4, les règles adaptées aux arrivées et aux départs des saisonniers et des contrats courts, aux bénévoles et aux prestataires. Après avoir distingué le plan de continuité d'activité du plan de reprise d'activité, présentez ensuite les principes d'un dispositif de continuité et de reprise pour l'ouverture des ventes et pour le soir d'une représentation : durée maximale d'interruption admissible, perte de données maximale admissible et solution de repli pour chacune des deux situations. Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – La mesure de l'impact environnemental du système d'information (3,5 points)**

Critiquez, à partir de l'annexe 3.5, le premier bilan présenté au conseil d'administration en relevant trois limites, et répondez aux deux premières questions des administrateurs. Présentez ensuite la démarche de mesure de l'impact environnemental du système d'information du Festival et deux outils de mesure, en répondant à la question des administrateurs sur les écrans des spectateurs. Proposez enfin trois indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'émissions n'est attendu.
