# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 129

**DOSSIER 3 – ÉVALUER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 43, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2029. Le groupe BRESCALIN distribue des véhicules neufs et d'occasion et en assure l'entretien. Sa société de tête, BRESCALIN Distribution, est une société par actions simplifiée fondée en 1991, dont le siège est à Corvassieu, une ville moyenne du centre-est de la France ; elle est détenue à 60 % par son fondateur et à 40 % par six directeurs de concession associés. Le groupe exploite douze concessions qui représentent quatre marques de constructeurs, deux centres de véhicules d'occasion et un atelier central de carrosserie. En 2028, il a vendu 14 000 véhicules neufs et 9 000 véhicules d'occasion, ses ateliers ont réalisé 160 000 interventions, et son chiffre d'affaires a atteint 520 M€, dont 330 M€ pour les véhicules neufs, 140 M€ pour les véhicules d'occasion et 50 M€ pour l'après-vente. Il emploie 820 salariés, dont 310 dans les ateliers. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « BRESCALIN 2032 », adopté par les associés en 2028, fixe quatre objectifs : se préparer au modèle d'agent que deux constructeurs veulent imposer à leurs distributeurs et à la vente en ligne ; développer l'après-vente et l'occasion, les activités les plus rentables du groupe ; fiabiliser et sécuriser le système d'information ; réduire l'empreinte environnementale du groupe, y compris celle de son numérique. Le système d'information du groupe comprend trois logiciels de gestion de concession, choisis selon les exigences des marques, les portails des quatre constructeurs (commandes de véhicules, garanties, pièces, diagnostic), un outil de gestion de la relation client commun, un site des véhicules d'occasion relié à des plateformes d'annonces, une application de reprise des véhicules d'occasion sur tablette, un progiciel de comptabilité et de paie utilisé en ligne et de nombreux tableurs. Une entreprise de services du numérique assure le support des utilisateurs et l'exploitation des serveurs et du réseau. Le service des systèmes d'information du groupe compte neuf personnes ; les dépenses du système d'information se sont élevées à environ 4,1 M€ en 2028.

Vous êtes le (la) secrétaire général(e) du groupe, recruté(e) en janvier 2029 et rattaché(e) au président, M. Didier ARMANCHET ; la responsable des systèmes d'information du groupe, Mme Sophie LORVALIN, vous est rattachée. Le président vous confie trois travaux : aligner, gouverner et faire évoluer le système d'information (dossier 1) ; organiser, analyser et protéger les données et maîtriser les coûts du SI (dossier 2) ; évaluer, sécuriser et rendre plus sobre le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe BRESCALIN et chiffres clés

Le groupe BRESCALIN distribue des véhicules neufs et d'occasion et en assure l'entretien. Il représente les marques de quatre constructeurs automobiles, désignés dans ce cas comme les constructeurs A, B, C et D. Sa société de tête, BRESCALIN Distribution, est une société par actions simplifiée fondée en 1991, dont le siège est à Corvassieu, ville moyenne du centre-est de la France. Son capital est détenu à 60 % par son fondateur, M. Didier ARMANCHET, qui la préside, et à 40 % par six directeurs de concession associés. Le (la) secrétaire général(e) du groupe, recruté(e) en janvier 2029, est rattaché(e) au président ; Mme Sophie LORVALIN, responsable des systèmes d'information du groupe, lui est rattachée. M. Gilles MONTARGUEL dirige l'après-vente du groupe. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**Le groupe BRESCALIN en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Implantations | douze concessions, qui représentent les marques des constructeurs A, B, C et D ; deux centres de véhicules d'occasion ; un atelier central de carrosserie |
| Véhicules neufs vendus | 14 000 |
| Véhicules d'occasion vendus | 9 000 |
| Interventions des ateliers | 160 000 |
| Chiffre d'affaires | 520 M€, dont véhicules neufs 330 M€, véhicules d'occasion 140 M€ et après-vente 50 M€ |
| Salariés | 820, dont 310 dans les ateliers |
| Service des systèmes d'information du groupe | 9 personnes |
| Dépenses du système d'information | environ 4,1 M€ |

**Le système d'information en quelques lignes**

- **Les applications** : trois logiciels de gestion de concession, choisis selon les exigences des marques ; les portails des quatre constructeurs (commandes de véhicules, garanties, pièces, diagnostic) ; un outil de gestion de la relation client commun ; un site des véhicules d'occasion relié à des plateformes d'annonces ; une application de reprise des véhicules d'occasion sur tablette ; un progiciel de comptabilité et de paie utilisé en ligne ; de nombreux tableurs.
- **L'exploitation** : le support des utilisateurs et l'exploitation des serveurs et du réseau sont confiés à l'entreprise de services du numérique (ESN) ORBELTIS.

**Le plan « BRESCALIN 2032 » (adopté par les associés en 2028)**

1. Se préparer au modèle d'agent que deux constructeurs veulent imposer à leurs distributeurs et à la vente en ligne.
2. Développer l'après-vente et l'occasion, les activités les plus rentables du groupe.
3. Fiabiliser et sécuriser le système d'information.
4. Réduire l'empreinte environnementale du groupe, y compris celle de son numérique.

### ANNEXE 3.1 – La reprise des véhicules d'occasion sous la loupe (synthèse des constats de Mme Pauline VERDASSOU, auditrice interne du groupe, février 2029)

**A. Le processus**

Quand un client achète un véhicule, neuf ou d'occasion, le vendeur lui propose de reprendre son ancien véhicule. En 2028, le groupe a repris environ 6 000 véhicules, qui alimentent pour l'essentiel le stock des deux centres de véhicules d'occasion. Les vendeurs utilisent l'application de reprise sur l'une des 60 tablettes de reprise du groupe, partagées entre les vendeurs de chaque site :

| Étape | Ce que fait le vendeur dans l'application |
|---|---|
| Cotation | il saisit le modèle, l'âge et le kilométrage ; l'application affiche la cote interne du groupe, que le vendeur peut modifier librement |
| Photos | il photographie le véhicule ; la procédure du groupe en exige douze (extérieur, intérieur, compteur, pneus, chocs) |
| État du véhicule | il remplit une grille de contrôle (carrosserie, mécanique, entretien) |
| Vendeur du véhicule repris | il photographie la pièce d'identité du client et le certificat d'immatriculation, demandés pour les formalités de changement de titulaire (qui ne sont pas à analyser) |
| Signature | le client signe l'offre de reprise sur la tablette |

La fiche de reprise est hébergée par l'éditeur de l'application, une jeune entreprise ; elle n'est transmise à aucun logiciel du groupe : un assistant commercial la ressaisit dans le logiciel de gestion de la concession, qui la transmet au centre de véhicules d'occasion.

**B. Les constats de l'auditrice interne (échantillon de 200 reprises de 2028)**

- **La cotation** : 30 reprises sur 200 (15 %) ont été conclues à un prix supérieur de plus de 10 % à la cote interne, sans justification écrite ni validation par un responsable. L'auditrice estime à environ 1 000 € par véhicule la perte constatée à la revente sur ces reprises ; si l'échantillon est représentatif, cela concerne environ 900 reprises en 2028 et environ 0,9 M€.
- **Les photos** : 50 dossiers sur 200 (25 %) comportent moins de douze photos ; les centres de véhicules d'occasion découvrent alors des défauts à la réception du véhicule.
- **La ressaisie** : la fiche est ressaisie en moyenne quatre jours ouvrés après la reprise, et jusqu'à dix jours ; 24 dossiers sur 200 (12 %) présentent un écart entre la fiche et le logiciel (kilométrage, prix, options). Pendant ce délai, le véhicule repris n'apparaît dans aucun stock et ne peut pas être préparé pour la vente.
- **Les pannes** : l'application a été indisponible six jours en 2028, dont deux samedis, jours de plus forte affluence ; aucune procédure de secours n'existe. Environ 140 reprises ont été notées sur papier ; certains vendeurs ont photographié les véhicules et les pièces d'identité avec leur téléphone personnel.
- **Les comptes** : sur chaque site, les vendeurs se connectent à l'application avec un compte commun, dont le mot de passe est inscrit au dos des tablettes ; on ne peut savoir quel vendeur a saisi ou modifié une cote. Un tiers des tablettes n'ont aucun code de verrouillage ; deux tablettes ont été perdues en 2028.
- **Les pièces d'identité** : les photos prises par la tablette restent dans sa galerie après l'envoi de la fiche ; sur dix tablettes examinées, l'auditrice a compté environ 2 400 photos de pièces d'identité et de certificats d'immatriculation, dont les plus anciennes datent de 2026.
- **Les données** : le registre des traitements du groupe, tenu par le service des systèmes d'information, ne mentionne pas l'application de reprise ; aucune durée de conservation n'est fixée pour les fiches ni pour les copies de pièces d'identité ; le contrat de l'éditeur ne dit rien de la protection ni de la suppression des données.

Aucune norme d'audit, aucun audit légal, aucune écriture et aucune règle des formalités d'immatriculation ne sont attendus.

### ANNEXE 3.2 – « Puis-je payer en jetons ? » (courriel d'un client, proposition de MONEVRANCE et réaction de M. Frédéric LANDRIVEL, directeur des véhicules d'occasion du groupe, mars 2029)

**A. Le courriel du client**

« Je dirige une société de conseil, cliente de votre centre de véhicules d'occasion de Corvassieu depuis 2022. Je souhaite acheter, au nom de ma société, le coupé d'occasion à 85 000 € exposé dans votre centre et le payer en jetons adossés à l'euro, que ma société détient sur une plateforme d'échange. Un jeton vaut toujours un euro : le paiement est instantané et sans frais bancaires. Je ne connais pas le statut de la société qui émet ces jetons, mais tout le monde les utilise. »

**B. La proposition de MONEVRANCE (extraits de sa plaquette commerciale)**

- « Encaissez les cryptoactifs de vos clients sans rien changer : vos clients versent leurs jetons sur notre portefeuille ; nous les convertissons et nous versons les euros sur votre compte bancaire sous 48 heures, contre une commission de 1 % du prix de vente (850 € pour un véhicule de 85 000 €). Vous n'avez ni portefeuille à ouvrir, ni jeton à détenir. »
- « Vous pouvez remettre le véhicule à votre client dès réception des jetons sur notre portefeuille. »
- « MONEVRANCE, enregistrée en France depuis 2023 comme prestataire de services sur actifs numériques, est agréée par les autorités européennes. Notre plateforme est conforme à la norme ISO 22739. »

**C. La réaction de M. LANDRIVEL**

« Soyons les premiers de la région ! Les jetons attireront une clientèle jeune et internationale pour nos véhicules haut de gamme. Nous pourrions même garder une partie des jetons sur un portefeuille du groupe, au lieu de tout convertir en euros. »

Aucune règle fiscale, aucune écriture, aucune règle comptable et aucun développement ne sont attendus ; aucun portefeuille de jetons n'est à organiser.

### ANNEXE 3.3 – Faux dossiers de financement (note de Mme Corinne VALMESTE, responsable comptable du groupe, et propositions de FINELVA et d'ORBELTIS, mars 2029)

**A. La note de Mme VALMESTE**

- En 2028, les concessions et les centres de véhicules d'occasion ont transmis environ 10 000 demandes de financement de clients à deux organismes de financement : environ 6 000 à FINELVA et 4 000 à BELCAURE Finance. Les pièces du dossier (pièce d'identité, justificatifs de revenus et de domicile) sont photographiées ou numérisées par les vendeurs, qui les contrôlent à l'œil.
- **Six dossiers frauduleux** ont été découverts en 2028 : justificatifs de revenus falsifiés, identité usurpée. Les six véhicules, d'une valeur totale d'environ 240 k€, ont été livrés puis ont disparu ; le groupe a supporté environ 90 k€ de pertes. Quatre de ces dossiers ont été traités par la même concession, un samedi.
- Selon FINELVA, deux des faux justificatifs auraient été fabriqués avec un outil d'intelligence artificielle générative : ils étaient impossibles à distinguer à l'œil des documents authentiques.
- **Les connexions** : en juin 2028, le compte d'un vendeur parti depuis trois mois a servi, un dimanche, à exporter environ 3 000 fiches de clients d'un logiciel de concession ; en novembre 2028, une commande de pièces de 25 k€ a été passée de nuit sur le portail du constructeur B, depuis une connexion située à l'étranger, et livrée à une adresse inconnue. Les journaux de connexion sont conservés 30 jours par ORBELTIS ; personne ne les lit.

**B. La proposition de FINELVA : un outil de détection des documents falsifiés**

- Un outil d'apprentissage automatique analyserait chaque pièce des dossiers de financement (cohérence des informations, mise en page, traces de modification de l'image) et attribuerait au dossier un score de risque de 0 à 100, sans indiquer ce qui motive le score.
- L'outil a été entraîné « sur des millions de documents » ; FINELVA ne précise ni leur origine ni leur période.
- FINELVA annonce que l'outil détecte « neuf falsifications sur dix » et que « seulement 3 % » des dossiers authentiques sont signalés à tort : au rythme de 2028, environ 300 dossiers par an, alors que six dossiers frauduleux ont été découverts.
- L'outil traiterait aussi les dossiers transmis à BELCAURE Finance ; les pièces seraient conservées cinq ans par FINELVA pour améliorer l'outil.
- FINELVA propose que tout dossier dont le score dépasse 70 soit **bloqué automatiquement**, sans examen par une personne.

**C. La proposition d'ORBELTIS : un service de détection des connexions anormales**

- Le service analyserait les journaux de connexion des quelque 600 utilisateurs aux trois logiciels de concession, au progiciel de comptabilité et aux portails des quatre constructeurs ; il apprendrait le comportement habituel de chaque compte (horaires, lieux de connexion, volumes consultés ou exportés) et signalerait les écarts.
- ORBELTIS prévoit une vingtaine d'alertes par semaine pendant les premiers mois, le temps que l'outil apprenne ; elles seraient examinées par ORBELTIS du lundi au vendredi, de 9 h à 18 h. Ni la personne du groupe qui recevrait les alertes ni la suite à leur donner ne sont prévues.

**D. La position de M. Didier ARMANCHET**

« Si l'outil de FINELVA est fiable à 90 %, laissons-le décider : mes vendeurs ont mieux à faire que de vérifier des fiches de paie. »

Aucun droit du crédit, aucune qualification pénale, aucun développement d'algorithme et aucun outil réel ne sont attendus.

### ANNEXE 3.4 – Après la fraude au faux fournisseur (récit de Mme Corinne VALMESTE et synthèse de l'analyse des risques conduite par Mme Sophie LORVALIN avec ORBELTIS, mars 2029)

**A. Le mardi 12 septembre 2028**

La comptabilité du groupe a reçu un courriel signé du « service des règlements du constructeur B », dont l'adresse ne différait de l'adresse habituelle que d'une lettre : il annonçait un changement de banque et joignait de nouvelles coordonnées bancaires. Une comptable les a modifiées le jour même dans le progiciel de comptabilité, puis a lancé le règlement d'une échéance de véhicules neufs de 380 k€, qu'elle peut préparer et valider seule. Le constructeur B a relancé le groupe le mardi 3 octobre 2028 : la banque n'a pu récupérer aucune somme. En 2028, la comptabilité a reçu environ 25 courriels du même type ; aucune procédure ne prévoit de vérifier un changement de coordonnées bancaires.

**B. L'analyse des risques (février et mars 2029)**

Mme LORVALIN et ORBELTIS ont conduit une analyse des risques selon une démarche inspirée d'EBIOS Risk Manager. Ils ont retenu cinq scénarios, notés de 1 (faible) à 4 (très élevé) en gravité et en vraisemblance :

| Scénario | Ce qui le rend possible aujourd'hui | Gravité | Vraisemblance | Niveau de risque |
|---|---|---|---|---|
| Fraude au virement (faux fournisseur, faux constructeur, faux dirigeant) | une seule personne modifie les coordonnées bancaires et lance les règlements ; aucune vérification ; salariés jamais sensibilisés | 3 | 4 | élevé |
| Rançongiciel sur un logiciel de concession (données chiffrées, ventes et ateliers arrêtés) | serveurs des concessions sauvegardés chaque nuit sur un disque branché en permanence au serveur ; restauration jamais essayée ; postes utilisés avec des droits d'administrateur | 4 | 3 | élevé |
| Prise de contrôle d'un compte d'un portail de constructeur (commandes frauduleuses, garanties détournées) | identifiants partagés par les vendeurs d'une concession ; double authentification proposée par les constructeurs A et B mais non activée ; comptes des salariés partis non supprimés | 3 | 3 | élevé |
| Fuite de la base des clients (environ 210 000 clients) | tout vendeur peut exporter la totalité de la base de l'outil de relation client dans un tableur ; exports envoyés vers des messageries personnelles | 4 | 2 | moyen |
| Vol de tablettes de reprise | tablettes laissées dans les showrooms, un tiers sans code de verrouillage ; copies de pièces d'identité dans leur galerie | 2 | 3 | moyen |

**C. Les constats**

- Le groupe n'a aucune politique de sécurité du système d'information écrite, et personne n'est désigné comme responsable de la sécurité.
- ORBELTIS : « Nous exploitons les serveurs et le réseau ; ce que le groupe attend de nous en matière de sécurité n'est écrit nulle part. »
- Les directeurs de concession achètent eux-mêmes des services en ligne et gèrent les accès de leurs vendeurs aux portails des constructeurs.
- Le groupe se prépare au modèle d'agent : les constructeurs A et B échangeront davantage de données avec ses concessions.
- **M. Didier ARMANCHET** : « Je veux une politique d'une dizaine de pages, que je signerai et qu'un vendeur pourra comprendre ; pas une liste de logiciels à acheter. »

Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucun atelier détaillé de la méthode ne sont attendus ; aucun assujettissement à un cadre n'est à déterminer.

### ANNEXE 3.5 – Des showrooms qui ne s'éteignent jamais (constats de Mme Sophie LORVALIN, mars 2029)

**A. Les constats**

| Élément | Situation |
|---|---|
| Écrans d'affichage dynamique | 180 écrans, 15 par concession, allumés jour et nuit, sept jours sur sept, alors que les showrooms sont ouverts du lundi au samedi de 9 h à 19 h, soit 60 heures sur les 168 heures d'une semaine ; chaque nuit, chaque écran télécharge les vidéos des constructeurs en très haute définition, les mêmes pour tous les écrans d'une concession |
| Bornes de configuration en 3D | douze bornes, une par concession, équipées d'un ordinateur puissant allumé en permanence ; elles sont utilisées en moyenne cinq fois par jour ; les sites des constructeurs offrent la même configuration aux clients |
| Site des véhicules d'occasion | environ 1 500 véhicules en ligne ; 40 photos en haute définition par véhicule, toutes chargées à l'ouverture de l'annonce, et une vidéo de présentation lancée automatiquement : une page d'annonce pèse environ 30 Mo ; 70 % des visites viennent d'un téléphone et la plupart des visiteurs regardent moins de dix photos ; les photos des véhicules vendus ne sont jamais supprimées (9 000 véhicules vendus en 2028, soit 360 000 photos de plus) |
| Serveurs | un serveur dans chaque concession, pour les fichiers et les impressions, installé dans un local climatisé ; ils sont utilisés en moyenne à environ 10 % de leur capacité ; ORBELTIS les exploite |
| Tablettes | 150 tablettes (reprise, réception de l'atelier, livraisons), renouvelées tous les deux ans par habitude, concession par concession ; les tablettes remplacées sont détruites ; une tablette dont l'écran est cassé est remplacée par une neuve |
| Impressions | 140 imprimantes individuelles et 16 copieurs partagés, un par site |
| Achats | chaque concession achète ses écrans, ses bornes et ses tablettes ; aucun achat informatique ne comporte de critère environnemental |

**B. Témoignages**

- **Un client, sur le site des véhicules d'occasion** : « Sur mon téléphone, la page met longtemps à s'afficher, et la vidéo démarre alors que je voulais seulement voir le prix. »
- **Une vendeuse** : « La borne sert surtout à faire patienter les enfants. Les clients arrivent avec leur configuration faite sur leur téléphone. »
- **Un réceptionnaire d'atelier** : « Ma tablette a deux ans et marche très bien ; on va pourtant me la changer en juin. »

Aucun calcul d'émissions, aucun chiffre d'étude nationale, aucune analyse de coûts et aucun assujettissement à un cadre ne sont attendus.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des clients, des vendeurs de véhicules repris, des conducteurs des véhicules connectés et des salariés sont des données personnelles ; elles sont collectées pour une finalité déterminée, limitées à ce qui est nécessaire, exactes, conservées pendant une durée définie et protégées par des mesures de sécurité appropriées ; le responsable du traitement tient un registre des traitements, encadre par un contrat écrit les prestataires qui traitent des données pour son compte et conduit une analyse d'impact avant un traitement susceptible d'engendrer un risque élevé (par exemple l'évaluation de personnes, une décision automatisée ou un usage innovant à grande échelle) ; aucune analyse juridique n'est attendue |
| Cryptoactifs | Règlement (UE) 2023/1114 du 31 mai 2023 (MiCA), applicable depuis le 30 décembre 2024, et depuis le 30 juin 2024 pour les jetons stables | le règlement encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les prestataires de services sur cryptoactifs ; il distingue notamment les jetons se référant à un ou des actifs et les jetons de monnaie électronique, qui visent à conserver une valeur stable en se référant à une seule monnaie officielle, comme l'euro ; un jeton de monnaie électronique ne peut être émis que par un établissement de crédit ou un établissement de monnaie électronique ; les prestataires de services sur cryptoactifs (conservation pour le compte de clients, échange de cryptoactifs contre des euros, transfert…) doivent être agréés, les établissements déjà régulés pouvant fournir ces services après une simple notification ; depuis le 2 juillet 2026, seuls les prestataires agréés selon ce règlement peuvent exercer en France ; aucune analyse juridique n'est attendue |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, portefeuille, jeton…) ; ce n'est ni une norme d'exigences ni une norme certifiable |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 | approche par les risques ; depuis le 2 février 2025, certaines pratiques sont interdites et les organisations qui utilisent des systèmes d'IA doivent assurer un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent ; les obligations relatives aux systèmes à haut risque de l'annexe III (dont l'évaluation de la solvabilité des personnes physiques, à l'exception des systèmes utilisés pour détecter les fraudes financières) s'appliqueront à compter du 2 décembre 2027 : gestion des risques, qualité des données, documentation, journalisation, contrôle humain ; le classement d'un outil n'est pas à établir |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale d'application volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques) |
| Gestion des risques | ISO/IEC 27005:2022, en vigueur | lignes directrices pour identifier, analyser, évaluer et traiter les risques liés à la sécurité de l'information |
| Appréciation des risques numériques | EBIOS Risk Manager, version 1.5 (2024), méthode publiée par l'Agence nationale de la sécurité des systèmes d'information | méthode d'appréciation et de traitement des risques numériques en cinq ateliers, qui prend en compte l'écosystème de l'organisation (prestataires, partenaires) |
| Écoconception des services numériques | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié le 17 mai 2024 par l'Arcep et l'Arcom, en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…) : vérifier l'utilité d'un service, le dimensionner au juste besoin, alléger ses contenus, le rendre utilisable sur des équipements anciens |

### Travail à faire

Le processus de reprise des véhicules d'occasion est mal maîtrisé, un client veut payer en jetons, de faux dossiers de financement et des connexions suspectes ont coûté cher au groupe, une fraude au faux fournisseur a révélé l'absence de politique de sécurité, et les showrooms comme le site des véhicules d'occasion consomment beaucoup plus que nécessaire. M. Didier ARMANCHET vous demande d'évaluer, de sécuriser et de rendre plus sobre le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – L'évaluation du processus de reprise des véhicules d'occasion (2,5 points)**

Après avoir précisé ce que recouvre chacun des quatre critères de performance et de conformité suivants : la fiabilité, l'efficacité, la sécurité et la conformité au RGPD, évaluez, à partir des annexes 3.1 et 3.6, le processus de reprise des véhicules d'occasion au regard de ces quatre critères. Pour chaque critère, présentez un constat tiré de l'annexe et une recommandation.

Aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

**3.2 – Le paiement en jetons adossés à l'euro (1 point)**

Présentez, à partir des annexes 3.2 et 3.6, le cadre réglementaire qui s'applique aux jetons adossés à l'euro du client et au service proposé par MONEVRANCE (règlement MiCA et norme ISO 22739, en principe), puis formulez votre recommandation au président.

Aucune analyse juridique, aucune règle fiscale, aucune écriture et aucun développement ne sont attendus.

**3.3 – L'intelligence artificielle contre la fraude (3,5 points)**

Après avoir présenté ce que l'intelligence artificielle peut apporter à la détection des risques, analysez, à partir des annexes 3.3 et 3.6, les apports des deux outils proposés (la détection des documents falsifiés de FINELVA et la détection des connexions anormales d'ORBELTIS) et trois de leurs limites. Précisez ensuite les conditions d'un usage maîtrisé de ces outils (supervision humaine, données, AI Act et RGPD en principe), puis formulez votre recommandation.

Aucun droit du crédit, aucune qualification pénale et aucun développement d'algorithme ne sont attendus.

**3.4 – La politique de cybersécurité du groupe (3,5 points)**

Après avoir défini une politique de sécurité du système d'information fondée sur l'analyse des risques, élaborez, à partir des annexes 3.4 et 3.6, les grandes lignes de la politique de cybersécurité du groupe BRESCALIN : ses objectifs, son périmètre, ses principes et son organisation ; une mesure prioritaire pour chacun des cinq scénarios de l'analyse des risques ; l'ordre de priorité de ces mesures, justifié ; les modalités de suivi et de révision de la politique.

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus ; aucun assujettissement à un cadre n'est à déterminer.

**3.5 – Des showrooms et un site plus sobres (3,5 points)**

Après avoir défini le Green IT, proposez, à partir des annexes 3.5 et 3.6, deux bonnes pratiques Green IT appliquées au cas pour chacun des trois axes suivants : l'écoconception, la mutualisation et le cycle de vie des équipements. Proposez ensuite trois indicateurs de suivi de ces pratiques, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun calcul d'émissions, aucun chiffre d'étude nationale et aucune analyse de coûts ne sont attendus.
