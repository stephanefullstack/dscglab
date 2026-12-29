# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 127

**DOSSIER 1 – ALIGNER, GOUVERNER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)**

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

### ANNEXE 1.2 – Agents ou distributeurs ? (écho dans la presse professionnelle, février 2029, et note de M. Didier ARMANCHET aux associés, mars 2029)

**A. Un écho dans la presse professionnelle (fictif, février 2029)**

« Les constructeurs A et B l'ont confirmé à leurs réseaux : à partir du 1er janvier 2030, leurs véhicules neufs seront vendus en France selon le modèle d'agent. Le constructeur fixera seul le prix de vente, unique sur tout le territoire, et facturera directement le client ; les véhicules neufs resteront dans son stock jusqu'à la livraison. Le distributeur deviendra son agent : il présentera les véhicules, organisera les essais, conseillera, livrera, reprendra l'ancien véhicule du client et en assurera l'entretien, contre une commission fixée par le constructeur pour chaque véhicule vendu ou livré. Les clients pourront aussi commander en ligne, sur le site du constructeur, et choisir la concession qui leur livrera le véhicule. Les deux constructeurs souhaitent par ailleurs disposer des coordonnées et de l'historique des clients de leurs marques, aujourd'hui détenus par les distributeurs. »

**B. Note du président aux associés (extraits)**

Répartition du chiffre d'affaires et de la marge brute du groupe par activité en 2028 :

| Activité | Part du chiffre d'affaires | Part de la marge brute |
|---|---|---|
| Véhicules neufs | 63 % | 30 % |
| Véhicules d'occasion | 27 % | 35 % |
| Après-vente (entretien, réparation, pièces, carrosserie) | 10 % | 35 % |
| **Total** | **100 %** | **100 %** |

- Les marques des constructeurs A et B sont représentées par sept de nos douze concessions, qui ont vendu en 2028 environ 8 000 des 14 000 véhicules neufs du groupe.
- Nos trois logiciels de gestion de concession ont été conçus pour vendre et facturer des véhicules neufs : tout y part du bon de commande et de la facture du véhicule neuf. Ils ne savent ni enregistrer une vente conclue en ligne par le constructeur, ni calculer une commission, ni suivre un client que la concession n'a pas facturé.
- Les commissions que verseront les constructeurs A et B seront suivies, faute de mieux, dans un tableur de la direction financière.
- Dans les logiciels de concession, la reprise d'un véhicule d'occasion n'est qu'une ligne de la facture du véhicule neuf ; le stock commun des deux centres de véhicules d'occasion est suivi dans un tableur. L'atelier utilise le module d'atelier de chaque logiciel, et un client qui fait entretenir son véhicule dans une autre concession du groupe que celle qui le lui a vendu y est inconnu.
- Les données de nos clients sont dispersées dans les trois logiciels, concession par concession ; les constructeurs A et B en demandent la transmission.
- Depuis vingt ans, nos projets informatiques ont été lancés à la demande des constructeurs (nouveau portail, nouvelle version d'un logiciel imposée par une marque) ; nous n'avons jamais fixé nous-mêmes ce que notre système d'information devait apporter au groupe.

**C. Témoignages**

- **M. Hervé DUBREUVAL, directeur d'une concession de la marque A, associé** : « Dans un an, je ne facturerai plus mes voitures neuves. Si notre système ne sait suivre que des factures de voitures neuves, il ne saura plus rien de mon métier. »
- **M. Gilles MONTARGUEL, directeur de l'après-vente** : « L'atelier et l'occasion font sept dixièmes de la marge, et nous les gérons avec des modules annexes et des tableurs. »
- **Mme Sophie LORVALIN, responsable des systèmes d'information** : « Chaque marque nous dit quoi installer. Personne ne nous a jamais demandé ce que le système d'information devait apporter au groupe. »

Aucune analyse stratégique générale du secteur, aucun calcul de part de marché et aucune analyse juridique du modèle d'agent ne sont attendus.

### ANNEXE 1.3 – Ce que nous voulons voir (demandes des associés, extrait de la charte « réseau durable » du constructeur A et questionnaire d'un établissement financier partenaire, février et mars 2029)

**A. Ce que demandent les associés (comité des associés du 12 février 2029)**

Le comité des associés réunit chaque trimestre le président et les six directeurs de concession associés. Sur le système d'information, il ne reçoit aujourd'hui qu'un tableau mensuel des ventes de véhicules neufs et d'occasion par concession.

- **Un directeur de concession associé** : « Nous ne savons rien du système d'information, sauf quand il tombe en panne. »
- **M. Hervé DUBREUVAL** : « Le constructeur A va nous évaluer sur des indicateurs que nous ne suivons pas. »
- **Un autre associé** : « La banque nous a envoyé un questionnaire sur nos données. Personne n'a su y répondre. »
- **M. Didier ARMANCHET** : « Je veux savoir si notre numérique sert notre plan, et je veux le savoir avant les constructeurs et les banques. »

**B. Extrait de la charte « réseau durable » du constructeur A (diffusée à ses distributeurs en janvier 2029)**

« À partir de 2030, chaque distributeur communique chaque année au constructeur quelques indicateurs sur ses pratiques numériques :
- environnement : durée d'usage des équipements numériques et devenir des équipements réformés ;
- social : formation des collaborateurs aux outils numériques ; accessibilité des services en ligne aux clients ;
- gouvernance : suivi des incidents, maîtrise des prestataires, éthique des données des clients.
Ces indicateurs seront pris en compte dans l'évaluation annuelle du distributeur. »

**C. Questionnaire d'un établissement financier partenaire (mars 2029, extrait)**

1. Qui est responsable, dans votre groupe, de la sécurité et de l'usage des données de vos clients ?
2. Vos incidents informatiques graves sont-ils analysés et présentés à votre direction ?
3. Contrôlez-vous vos prestataires informatiques ?
4. Vos collaborateurs sont-ils formés à un usage éthique des données et des outils d'intelligence artificielle ?

**D. Informations disponibles en dehors du tableau des ventes (service des SI, mars 2029)**

- En 2028, 14 incidents majeurs (interruption de plus de quatre heures d'un logiciel de concession ou du réseau d'une concession) ont été constatés ; aucun n'a fait l'objet d'une analyse de ses causes, et aucun n'a été présenté au comité des associés.
- Le groupe utilise environ 600 ordinateurs et 150 tablettes. Les ordinateurs sont renouvelés tous les trois ans et les tablettes tous les deux ans, par habitude et concession par concession ; personne ne sait ce que deviennent les équipements réformés.
- Environ 250 vendeurs et réceptionnaires d'atelier utilisent chaque jour les logiciels de concession et l'outil de relation client ; en 2028, environ 20 % d'entre eux ont suivi une formation à ces outils, les autres ont appris auprès de leurs collègues.
- Le contrat de l'ESN ORBELTIS est suivi par le service des SI ; aucun indicateur n'en est présenté aux associés.
- Aucune règle n'encadre l'usage des données des clients ni des outils d'IA ; aucun responsable n'est désigné.

Aucune mesure de l'empreinte du numérique, aucun calcul d'émissions et aucun indicateur de coûts ne sont demandés ; aucun assujettissement à un cadre de publication n'est à déterminer.

### ANNEXE 1.4 – Trois logiciels, quatre portails (inventaire des applications et des projets, Mme Sophie LORVALIN, mars 2029)

**A. Les applications et leurs échanges**

| Application | Utilisée par | Données des clients et des véhicules | Échanges avec les autres applications |
|---|---|---|---|
| Logiciel de gestion de concession n° 1 | les concessions de la marque A | fichier des clients et des véhicules propre au logiciel | commandes de véhicules neufs, garanties et pièces ressaisies depuis le portail du constructeur A ; factures transmises chaque mois au progiciel de comptabilité par fichier |
| Logiciel de gestion de concession n° 2 | les concessions de la marque B | idem, autre fichier | idem avec le portail du constructeur B |
| Logiciel de gestion de concession n° 3 | les concessions des marques C et D et l'atelier central de carrosserie | idem, autre fichier | idem avec les portails des constructeurs C et D |
| Portails des constructeurs A, B, C et D | vendeurs, réceptionnaires, magasiniers, techniciens | données des clients et des véhicules de chaque marque | aucun échange automatique avec les logiciels de concession : tout est ressaisi |
| Outil de gestion de la relation client commun | vendeurs, service marketing du siège | clients repris des trois logiciels | alimenté chaque semaine par des exports en tableur, chargés à la main |
| Site des véhicules d'occasion | clients, deux centres de véhicules d'occasion | véhicules en stock | alimenté à partir des trois logiciels et du tableur du stock commun ; annonces transmises aux plateformes |
| Application de reprise sur tablette | vendeurs | véhicules repris et leurs vendeurs | aucun échange : la fiche de reprise est ressaisie dans le logiciel de la concession |
| Progiciel de comptabilité et de paie en ligne | direction financière | — | fichiers mensuels des trois logiciels |
| Tableurs | toutes les directions | stock commun des véhicules d'occasion, planning de l'atelier central de carrosserie, futures commissions | aucun |

**B. Constats**

- Il n'existe aucune cartographie du système d'information ; l'inventaire ci-dessus est le premier.
- Les trois logiciels assurent les mêmes fonctions (vente, atelier, pièces, facturation), chacun avec ses propres fichiers des clients et des véhicules ; un client qui achète dans une concession et fait entretenir son véhicule dans une autre existe deux fois.
- Les logiciels n° 1 et n° 2 ont été imposés par les constructeurs A et B ; chacun des quatre portails change de version plusieurs fois par an, sans préavis ; chaque changement de portail ou d'exigence d'une marque se répercute sur le logiciel de ses concessions.
- Un projet de remplacement des trois logiciels par un logiciel de gestion de concession unique, accepté par les quatre constructeurs, a été lancé en 2029 (annexe 1.6).

**C. Deux projets proposés au comité des associés**

1. **Un assistant d'IA générative pour les réceptionnaires d'atelier**, proposé par un fournisseur spécialisé : à partir de ce que dit le client, il rédigerait un projet d'ordre de réparation, et il préparerait les réponses aux courriels et aux messages des clients (avancement de l'intervention, devis complémentaire). Il devrait lire le dossier du client, l'historique de son véhicule et le planning de l'atelier. Lors d'une démonstration en février 2029, il a proposé une opération d'entretien qui n'existe pas pour le modèle présenté.
2. **Une plateforme des données des véhicules connectés**, demandée par M. Gilles MONTARGUEL : elle recevrait les alertes que transmettent les constructeurs A et B pour les véhicules de leurs marques dont le conducteur l'a accepté (kilométrage, échéance d'entretien, voyant allumé) et permettrait de proposer un rendez-vous à l'atelier. Chaque constructeur transmet ses alertes à sa façon ; la plateforme n'est reliée à aucun logiciel.

Aucun schéma technique, aucun modèle de données et aucun détail technique des échanges ne sont fournis ni attendus.

### ANNEXE 1.5 – Une ESN qu'on ne pilote pas (extraits du contrat et constats de Mme Sophie LORVALIN, mars 2029)

**A. Extraits du contrat signé avec ORBELTIS**

| Élément | Contenu |
|---|---|
| Durée | trois ans, du 1er janvier 2028 au 31 décembre 2030 ; renouvelable à partir de 2031 |
| Périmètre | centre de services (support des utilisateurs du siège, des concessions, des centres de véhicules d'occasion et de l'atelier central de carrosserie) ; exploitation des serveurs et du réseau |
| Niveaux de service | incident bloquant résolu en 4 heures ouvrées ; demande courante traitée en 2 jours ouvrés dans 90 % des cas ; disponibilité des serveurs et du réseau de 99,5 % par mois |
| Pénalités | « en cas de manquement constaté » |
| Suivi | rapport mensuel d'activité remis par ORBELTIS ; comité trimestriel |
| Audit | aucune clause |

**B. Constats**

- Les niveaux de service n'ont jamais été mesurés par le groupe ; aucune pénalité n'a été appliquée, faute de manquement « constaté ».
- Les rapports mensuels d'ORBELTIS (une quarantaine de pages, environ 9 000 demandes traitées en 2028) arrivent par courriel ; personne ne les lit.
- Trois réunions ont eu lieu en 2028, au lieu des quatre comités prévus, à la demande d'ORBELTIS ; aucune n'a donné lieu à un compte rendu.
- Les directeurs de concession appellent directement le technicien d'ORBELTIS qu'ils connaissent : selon ORBELTIS, environ 3 000 demandes ont été reçues ainsi en 2028, hors de l'outil de suivi des demandes ; elles n'apparaissent dans aucun rapport.
- Le groupe ne peut vérifier ni les chiffres des rapports, ni la façon dont ORBELTIS exploite et protège les serveurs qui portent les données des clients.
- La décision de renouveler ou non le contrat devra être prise en 2030.

Aucune analyse juridique du contrat n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.6 – Le plan qualité du logiciel de concession unique (extrait du plan qualité de QUINSORAL et compte rendu de la revue de projet du 19 mars 2029)

**A. Le projet**

Le groupe remplacera ses trois logiciels de gestion de concession par un logiciel de gestion de concession unique, accepté par les quatre constructeurs. L'intégrateur QUINSORAL est chargé du paramétrage, de la reprise des données et de la formation. Calendrier : paramétrage de janvier à juin 2029 ; mise en service en octobre 2029 dans deux concessions pilotes, l'une de la marque A, l'autre de la marque C ; généralisation aux dix autres concessions en 2030.

**B. Extrait du plan qualité (huit pages, rédigé par QUINSORAL seul, janvier 2029)**

- « Objectif : assurer un projet de qualité et la satisfaction du client. »
- « Organisation : le chef de projet de QUINSORAL anime une équipe de quatre consultants. Le client désignera ses interlocuteurs. »
- « Documents : les documents du projet sont échangés par courriel. »
- « Tests : les tests du paramétrage sont réalisés par QUINSORAL ; la recette est effectuée par les utilisateurs. »
- « Anomalies : elles sont corrigées dans les meilleurs délais. »
- Le plan ne comporte ni critère d'acceptation, ni indicateur ; il n'a pas été validé par le groupe.

**C. Compte rendu de la revue de projet du 19 mars 2029**

- 40 anomalies ont été relevées sur les premiers paramétrages ; elles sont notées dans un tableur de QUINSORAL, sans classement par gravité ni responsable de correction.
- Les deux concessions pilotes sont en désaccord sur le paramétrage de l'ordre de réparation et des remises ; personne, au groupe, n'est désigné pour trancher.
- Deux versions différentes du dossier de paramétrage circulent ; on ignore laquelle a été suivie.
- La date de la prochaine revue n'a pas été fixée.

Aucun chiffrage du projet n'est fourni ni attendu, aucune analyse d'écarts n'est demandée, et la méthode de projet n'est pas à choisir.

### ANNEXE 1.7 – L'atelier face à l'électrique (note de M. Gilles MONTARGUEL, directeur de l'après-vente, mars 2029)

**A. Constats**

- **Une part qui monte vite** : les véhicules électriques et hybrides représentaient 9 % des véhicules entrés dans nos ateliers en 2026 et 22 % en 2028, soit environ 35 000 des 160 000 interventions de 2028.
- **Des procédures dispersées** : les méthodes de diagnostic et de réparation des batteries et des moteurs électriques sont publiées par chaque constructeur dans son propre portail, sous sa propre forme, et changent souvent ; un technicien qui travaille sur deux marques doit en suivre deux.
- **Trois experts pour douze concessions** : trois techniciens experts des batteries, rattachés à trois concessions, sont appelés sans cesse par les autres ateliers ; un véhicule électrique en panne attend souvent leur passage plusieurs jours.
- **Des solutions jamais partagées** : une panne résolue dans une concession est diagnostiquée de nouveau, de zéro, dans une autre ; les retours d'expérience ne sont ni écrits ni échangés entre concessions.
- **Un espace abandonné** : un espace documentaire de l'après-vente a été créé en 2027 sur l'intranet ; une soixantaine de documents y ont été déposés la première année, aucun n'a été mis à jour depuis, et personne n'en est responsable.
- **Une idée en l'air** : certains chefs d'atelier proposent que l'assistant d'IA générative des réceptionnaires (annexe 1.4) réponde aussi aux questions techniques des techniciens.

**B. Témoignages**

- **M. Damien FERNASSE, technicien expert des batteries** : « Je passe ma journée au téléphone à répondre aux mêmes questions, et quand je pars en intervention, plus personne ne répond. »
- **Un technicien recruté en 2028** : « J'ai trouvé une astuce pour un défaut de charge que le portail ne décrit pas. Je l'ai notée dans mon téléphone. »
- **Un chef d'atelier** : « L'espace documentaire ? Personne n'y va, on ne sait jamais si ce qui s'y trouve est encore valable. »
- **M. Gilles MONTARGUEL** : « L'électrique est l'avenir de l'atelier. Si notre savoir reste dans la tête de trois personnes, nous ne serons pas prêts. »

La gestion des compétences n'est pas à traiter, et les habilitations des techniciens ne sont pas à analyser.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique | notion de cours | mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; il se refait à chaque changement de stratégie et ne se réduit pas au choix d'un logiciel |
| Chaîne de valeur | Porter (1985), modèle théorique | l'organisation est décrite en activités principales, qui créent directement la valeur pour le client, et en activités de soutien ; le système d'information automatise, informe ou transforme chaque activité et relie les activités entre elles et avec les partenaires |
| Tableau de bord du système d'information | IT Balanced Scorecard (Van Grembergen, 2001), modèle théorique | le tableau de bord équilibré appliqué au système d'information l'évalue selon plusieurs perspectives (contribution à l'organisation, utilisateurs, excellence opérationnelle, orientation future) ; le programme demande d'y intégrer les indicateurs environnementaux, sociaux et de gouvernance, et non de les isoler ; chaque indicateur porte une formule, une source, une fréquence et une cible |
| Gouvernance du système d'information | COBIT 2019 (ISACA), référentiel de gouvernance et de management ; ISO/IEC 38500:2024, norme de gouvernance des technologies de l'information | la direction évalue, oriente et surveille l'usage du système d'information ; le management planifie, construit, exécute et surveille |
| Urbanisation du système d'information | notion de cours | organisation du système d'information en zones, quartiers et îlots faiblement dépendants, reliés par une zone d'échange : une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire ; démarche stratégique, et non simple inventaire |
| IA générative | notion de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), en vigueur, application échelonnée | modèle qui produit des contenus nouveaux (textes, réponses) plausibles mais non garantis exacts ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA) |
| Relation avec un prestataire | notion de cours ; ITIL 4 (PeopleCert), référentiel de bonnes pratiques de gestion des services | instances de suivi à plusieurs niveaux, niveaux de service mesurés par le client, gestion des incidents et des changements, clause d'audit ; le client reste responsable de ce qu'il confie à un prestataire |
| Plan qualité d'un projet | notion de cours | document, validé par le client, qui fixe les objectifs de qualité, l'organisation et les responsabilités, la gestion des documents et des versions, les revues, les tests et la recette, le traitement des anomalies, les critères d'acceptation et les indicateurs ; son application se contrôle tout au long du projet |
| Gestion des connaissances | notion de cours | les connaissances tacites tiennent aux personnes, les connaissances explicites sont formalisées ; la gestion des connaissances combine outils, processus et culture ; elle est distincte de la gestion des compétences |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des clients, des conducteurs des véhicules connectés et des salariés sont protégées |

### Travail à faire

Le système d'information du groupe BRESCALIN a été construit pour vendre et facturer des véhicules neufs, au moment où deux constructeurs passent au modèle d'agent ; les associés ne disposent que d'un tableau des ventes ; trois logiciels font la même chose et quatre portails imposent leurs ressaisies ; l'ESN ORBELTIS n'est pas pilotée ; le plan qualité du logiciel de concession unique a été rédigé par l'intégrateur seul ; les savoirs des ateliers sur l'électrique restent dans quelques têtes. M. Didier ARMANCHET vous demande d'aligner, de gouverner et de faire évoluer le système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – La chaîne de valeur du groupe et l'alignement du système d'information sur le modèle d'agent (3,5 points)**

Après avoir défini l'alignement stratégique du système d'information, présentez la chaîne de valeur du groupe BRESCALIN en distinguant ses activités principales et ses activités de soutien, et situez le rôle du système d'information dans chacune. Analysez ensuite, à partir de l'annexe 1.2, deux désalignements entre le système d'information actuel et le modèle d'agent, puis proposez deux orientations pour réaligner le système d'information. Aucune analyse stratégique générale du secteur, aucun calcul de part de marché et aucune analyse juridique du modèle d'agent ne sont attendus.

**1.2 – Le tableau de bord du système d'information du comité des associés (3 points)**

Proposez, à partir de l'annexe 1.3, un tableau de bord du système d'information destiné au comité des associés, qui intègre les dimensions environnementale, sociale et de gouvernance : sa structure ; trois indicateurs, un par dimension, précisés chacun par sa formule, sa source, sa fréquence, sa cible et son axe ; son pilotage (responsable, fréquence, revue, décisions attendues). Relevez enfin deux limites de ce tableau de bord. Aucune mesure de l'empreinte du numérique ni aucun indicateur de coûts ne sont demandés.

**1.3 – L'architecture du système d'information et les deux projets (2,5 points)**

Après avoir défini l'urbanisation du système d'information, évaluez, à partir de l'annexe 1.4, l'architecture actuelle selon trois critères : cohérence, redondance et dépendance envers les constructeurs. Proposez ensuite une architecture cible organisée en zones et en quartiers, qui intègre l'assistant d'IA générative des réceptionnaires et la plateforme des données des véhicules connectés, et formulez deux conditions d'intégration de ces projets. Aucun schéma technique, aucun modèle de données et aucun détail technique des échanges ne sont demandés.

**1.4 – La gouvernance de la relation avec ORBELTIS (2 points)**

Après avoir rappelé ce que recouvre la gouvernance de la relation avec un prestataire, proposez, à partir de l'annexe 1.5, un dispositif de gouvernance de la relation avec ORBELTIS : trois instances de niveaux différents, avec leur composition et leur fréquence ; deux indicateurs de suivi, précisés chacun par sa formule, sa source, sa fréquence, sa cible et son axe ; le contenu de la clause d'audit à prévoir. Aucune analyse juridique du contrat n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le plan qualité du logiciel de concession unique (1,5 point)**

Après avoir présenté le rôle d'un plan qualité dans un projet, relevez, à partir de l'annexe 1.6, trois insuffisances du plan qualité rédigé par QUINSORAL, puis proposez deux moyens de contrôler son application jusqu'à la mise en service dans les concessions pilotes. Aucun chiffrage du projet n'est demandé et aucune analyse d'écarts n'est attendue.

**1.6 – Les connaissances des ateliers sur les véhicules électriques et hybrides (1,5 point)**

Proposez, à partir de l'annexe 1.7, une stratégie de gestion des connaissances des ateliers sur les véhicules électriques et hybrides, soutenue par le système d'information : son objectif, relié au plan « BRESCALIN 2032 », sa gouvernance (rôles), deux indicateurs de pilotage, précisés chacun par sa formule, sa source, sa fréquence, sa cible et son axe, et deux leviers d'appropriation. La gestion des compétences n'est pas à traiter.
