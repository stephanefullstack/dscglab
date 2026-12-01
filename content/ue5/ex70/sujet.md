# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 70

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « CADENCES 2030 » ET PRÉPARER LE DÉPLOIEMENT DU MES GROUPE (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 24, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2027. SOLMÉRAC Industries est une société anonyme à conseil d'administration, fondée en 1974 à Valcor, dans le Sud-Ouest, et cotée depuis 2011 sur le marché réglementé d'Euronext Paris (compartiment B). La holding de la famille ORBANEL, fondatrice, en détient 41 % ; le reste du capital est dans le public. Sous-traitant de rang 1 de l'aéronautique, le groupe usine des pièces en aluminium et en titane et assemble des sous-ensembles pour des avionneurs et des motoristes. Il exploite quatre usines : Valcor, Saint-Orbès et Brassignac en France, et une usine au nord du Portugal, détenue par la filiale SOLMÉRAC Portugal. En 2026, il a réalisé un chiffre d'affaires de 290 M€, dont 70 % avec ses deux premiers clients, et il employait 1 600 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Cadences 2030 », adopté en mars 2027 par le conseil d'administration, fixe quatre objectifs. Le premier est de suivre la hausse des cadences annoncée par les clients, soit 30 % de pièces livrées en plus d'ici 2030, sans dégrader les délais. Le deuxième est de ramener le taux de rebut de 4 % à 2 % et de garantir la traçabilité complète de chaque pièce. Le troisième est de répondre aux exigences de cybersécurité que les donneurs d'ordre imposent désormais à leurs fournisseurs. Le quatrième est de réduire de 25 % l'énergie consommée par pièce. Le système d'information s'est construit usine par usine : trois progiciels de gestion différents, un seul système de pilotage de la production, à Valcor, et de nombreux tableurs.

Vous êtes directeur (directrice) de la transformation industrielle et numérique du groupe depuis septembre 2027, membre du comité exécutif, et vous avez autorité sur la direction des systèmes d'information du groupe. Vous rendez compte au directeur général, M. Bastien ORBANEL. Il vous demande trois travaux : aligner le système d'information sur « Cadences 2030 » et préparer le déploiement du système de pilotage de la production dans les quatre usines (dossier 1) ; organiser et exploiter les données de fabrication, de qualité et des clients (dossier 2) ; piloter, auditer, sécuriser et rendre plus sobre le système d'information du groupe (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de SOLMÉRAC Industries et chiffres clés

SOLMÉRAC Industries est une société anonyme à conseil d'administration, fondée en 1974 à Valcor par Henri ORBANEL et cotée depuis 2011 sur le marché réglementé d'Euronext Paris (compartiment B). La holding de la famille ORBANEL en détient 41 % ; le reste du capital est dans le public. Sous-traitant de rang 1 de l'aéronautique, le groupe usine des pièces en aluminium et en titane et assemble des sous-ensembles pour des avionneurs et des motoristes. Ses deux premiers clients sont l'avionneur AVERNYS et le motoriste TORSAVEN Moteurs ; une quinzaine d'autres clients se partagent le reste du chiffre d'affaires. Les usines de Valcor, de Saint-Orbès et de Brassignac sont situées dans le Sud-Ouest ; celle du nord du Portugal est détenue à 100 % par la filiale SOLMÉRAC Portugal. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Les usines**

| Usine | Description |
|---|---|
| Valcor | siège du groupe et première usine, fondée en 1974 ; seule usine équipée d'un système de pilotage de la production (MES) |
| Saint-Orbès | usine du groupe, en France |
| Brassignac | usine acquise en 2021, en France |
| Usine du nord du Portugal | usine de la filiale SOLMÉRAC Portugal, détenue à 100 % |

Les usines travaillent en deux ou trois équipes ; l'usine de Valcor travaille aussi en continu le week-end.

**La gouvernance**

| Instance | Composition et rôle |
|---|---|
| Conseil d'administration | neuf membres : trois membres de la famille ORBANEL, quatre administrateurs indépendants, deux représentants des salariés ; un comité d'audit ; la présidence du conseil est dissociée de la direction générale ; il a adopté le plan « Cadences 2030 » en mars 2027 |
| Directeur général | M. Bastien ORBANEL, petit-fils du fondateur |
| Comité exécutif | le directeur général et les directeurs (directrices) industriel, de la qualité, commerciale et des programmes, administratif et financier, des ressources humaines, des achats, et de la transformation industrielle et numérique |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Produits | pièces de structure (cadres, longerons, ferrures) et pièces de moteur (carters, supports), usinées en aluminium et en titane ; sous-ensembles assemblés |
| Pièces livrées | environ 1,2 million |
| Références actives | 4 500 |
| Machines-outils à commande numérique | 210, dont 60 à cinq axes |
| Taux de rebut | 4 % des pièces fabriquées |

**Le chiffre d'affaires 2026 (290 M€)**

| Activité | Montant |
|---|---|
| Pièces de structure | 175 M€ |
| Pièces de moteur | 115 M€ |

Les deux premiers clients, AVERNYS et TORSAVEN Moteurs, réalisent ensemble 70 % du chiffre d'affaires. Les achats de matière (aluminium, titane) représentent environ 40 % du chiffre d'affaires et le résultat opérationnel courant environ 6 %. Les dépenses du système d'information se sont élevées à 6,4 M€, soit environ 2,2 % du chiffre d'affaires.

**L'effectif au 31/12/2026 (1 600 salariés)**

| Site | Effectif |
|---|---|
| Siège, à Valcor | 110, dont la direction des systèmes d'information du groupe (DSI groupe) : 26 personnes |
| Usine de Valcor | 560 |
| Usine de Saint-Orbès | 410 |
| Usine de Brassignac | 250 |
| Usine du nord du Portugal | 270 |

S'y ajoutent environ 250 intérimaires en moyenne dans les usines.

**Le système d'information en quelques lignes**

- **Gestion** : trois progiciels de gestion intégrés (PGI) : le PGI commun à Valcor et à Saint-Orbès, de 2012 ; celui de Brassignac, gardé depuis l'acquisition ; celui de l'usine portugaise, d'un éditeur local.
- **Production** : un système de pilotage de la production (MES) à Valcor seulement ; dans les autres usines, des dossiers de fabrication papier et des tableurs.
- **Programmes de commande numérique** : stockés sur les serveurs de fichiers de chaque usine.
- **Contrôle qualité** : machines de mesure tridimensionnelle et tableurs des ingénieurs qualité.
- **Portails fournisseurs des clients** (commandes, prévisions, certificats de conformité) : alimentés par saisie manuelle.
- **Fonctions du siège** : comptabilité et consolidation ; paie ; messagerie et bureautique en ligne.
- **Infrastructures** : une salle informatique dans chacune des quatre usines ; environ 1 300 postes de travail, dont 400 postes partagés en atelier.
- **Projet décidé en octobre 2027** : le projet FRAISURE, déploiement d'un MES groupe dans les quatre usines, avec l'entreprise de services du numérique (ESN) TREVANIS Numérique.

**Organigramme simplifié (novembre 2027)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | conseil d'administration | présidence dissociée de la direction générale |
| Conseil d'administration | direction générale | M. Bastien ORBANEL, directeur général |
| Directeur général | direction industrielle | M. Éric SAUVETERNE ; sous son autorité, les directeurs (directrices) des quatre usines : M. Jérôme CARBONNEL (Valcor), M. Damien ROUQUETTAL (Saint-Orbès), Mme Laure PEYRAMONDE (Brassignac), M. Nuno VASCONDES (usine du nord du Portugal) |
| | direction de la qualité | Mme Anne LESCOUBET |
| | direction commerciale et des programmes | Mme Valérie DUTRENAC |
| | direction administrative et financière | M. Olivier BRESSOLIN |
| | direction des ressources humaines | Mme Sandrine POUYALET |
| | direction des achats | M. Romain TEYSSANDRE |
| | direction de la transformation industrielle et numérique | vous, depuis septembre 2027 (poste créé par le plan « Cadences 2030 ») ; sous votre autorité, la DSI groupe (26 personnes), dirigée par Mme Claire VAUTRINEL, responsable de la DSI groupe |

### ANNEXE 1.2 – Ce que changent les technologies et les clients (note de veille de la direction industrielle, octobre 2027, et écho dans la presse professionnelle)

**A. Trois technologies observées chez des sous-traitants et sur les salons professionnels**

Les gains sont ceux qu'annoncent les entreprises visitées et les fournisseurs des solutions ; ils n'ont pas été vérifiés chez SOLMÉRAC Industries.

| Technologie | Ce qu'elle fait | Gains annoncés (ordres de grandeur) | Conditions relevées |
|---|---|---|---|
| Contrôle visuel des pièces par IA | des caméras photographient les pièces au poste de contrôle final ; un modèle d'apprentissage automatique, entraîné sur des images de pièces conformes et défectueuses, signale les défauts d'aspect (rayures, bavures, traces d'outil) ; le contrôleur décide | défauts d'aspect non détectés divisés par deux ; temps de contrôle visuel réduit d'environ 40 % | plusieurs milliers d'images étiquetées par famille de pièces ; changement de méthode de contrôle accepté par chaque client ; contrôleurs et ingénieurs qualité formés |
| Jumeau numérique des lignes d'usinage | réplique numérique des machines et des flux d'un atelier, alimentée en continu par les données de production, qui permet de simuler une hausse de cadence, un changement de série ou une panne avant de décider | 10 à 15 % de capacité en plus sans machine nouvelle ; lancement plus rapide d'une nouvelle référence | données de fabrication fiables et en temps réel, donc un MES dans chaque usine ; compétences de simulation rares ; projet de plusieurs années, adopté surtout par de grands sous-traitants |
| Surveillance des machines par capteurs | capteurs de vibration, de température et de consommation électrique sur les machines ; alertes avant une panne et suivi de l'énergie consommée, machine par machine | arrêts imprévus réduits d'environ 30 % ; énergie consommée visible par machine et par pièce | 120 des 210 machines transmettent déjà des données, les 90 plus anciennes doivent être équipées ; réseau d'atelier ; compétences d'analyse des données ; raccordement des machines à encadrer avec la DSI groupe |

Avis de la direction industrielle : « Nous ne pourrons pas tout lancer à la fois : le projet FRAISURE mobilisera l'essentiel des forces de la DSI groupe jusqu'en 2030. »

**B. Ce que demandent désormais les deux premiers clients (courriers reçus en 2027)**

| Client | Exigence | Échéance | Pratique actuelle de SOLMÉRAC Industries |
|---|---|---|---|
| AVERNYS (avionneur) | certificat de conformité et données de contrôle (cotes mesurées) de chaque lot déposés sur son portail fournisseur dans les 24 heures qui suivent l'expédition | 1er juillet 2028 | certificats ressaisis à la main sur le portail 2 à 5 jours après l'expédition ; cotes envoyées par courriel, sur demande |
| TORSAVEN Moteurs (motoriste) | prévisions de cadence partagées chaque semaine sur son portail ; capacité confirmée par le fournisseur dans les 48 heures | 1er janvier 2028 | prévisions téléchargées chaque mois dans un tableur par chaque usine ; capacité confirmée en une à deux semaines |
| AVERNYS et TORSAVEN Moteurs | évaluation annuelle de la cybersécurité de chaque fournisseur, sur questionnaire et preuves ; un fournisseur jugé insuffisant n'est plus consulté pour les nouvelles références | première évaluation au premier semestre 2028 | aucune évaluation à ce jour |
| AVERNYS et TORSAVEN Moteurs | réduction du nombre de leurs fournisseurs de rang 1 (de 40 à 25 d'ici 2030 chez AVERNYS), en retenant « ceux qui partagent leurs données en temps réel » | 2030 | — |

**C. Écho dans la presse professionnelle (brève d'une revue de la sous-traitance industrielle, fictive, septembre 2027)**

« FORVANDE Précision, sous-traitant de taille comparable à SOLMÉRAC Industries, ouvre à ses clients un accès en temps réel à l'avancement de leurs commandes : chaque client voit l'opération en cours, le résultat des contrôles et la date d'expédition prévue. Son dirigeant indique avoir obtenu en 2027 trois nouvelles références de pièces de moteur chez TORSAVEN Moteurs, "parce que l'acheteur n'a plus besoin de nous appeler pour savoir où en est sa commande". »

### ANNEXE 1.3 – Le pilote d'IA de Saint-Orbès (échanges de novembre 2027)

**A. Courriel de Mme Claire VAUTRINEL, responsable de la DSI groupe, à la directrice (au directeur) de la transformation industrielle et numérique, 6 novembre 2027**

« Mardi 2 novembre, le réseau de l'usine de Saint-Orbès a été coupé pendant trois heures pour une intervention prévue. Le contrôle final s'est arrêté, et nous avons découvert que quatre postes de contrôle utilisent depuis juin une solution de contrôle visuel par IA de la jeune entreprise VIZORANT. L'usine l'a souscrite en ligne, sur abonnement mensuel payé par son budget, sans la DSI groupe ni la direction des achats. Les caméras envoient environ 8 000 images de pièces par jour, dont des pièces d'AVERNYS et de TORSAVEN Moteurs, vers un hébergement dont nous ne connaissons ni le lieu ni le prestataire : les conditions d'utilisation acceptées en ligne n'en disent rien. Personne à la DSI groupe ne sait administrer cet outil. Cette semaine, les usines de Brassignac et du Portugal m'ont demandé de leur "installer la même chose". Nous découvrons les projets quand ils tombent en panne. Je ne veux pas être la DSI qui dit non, mais je ne peux pas soutenir ce que je ne connais pas. »

**B. Réponse de M. Damien ROUQUETTAL, directeur de l'usine de Saint-Orbès, 7 novembre 2027**

« Je n'ai rien caché : M. SAUVETERNE savait que nous testions un outil. En janvier, j'ai demandé à la DSI groupe une solution pour le contrôle visuel ; on m'a répondu d'inscrire la demande au budget de l'année suivante et d'attendre le MES. La DSI met six mois à répondre ; moi, je rends compte chaque mois de mon taux de rebut et des réclamations des clients devant le directeur industriel. Depuis juin, sur les quatre références du pilote, les défauts d'aspect non détectés signalés par les clients sont passés de 10 à 4 par trimestre. Si la DSI veut aider, qu'elle sécurise l'outil au lieu de l'arrêter. »

**C. Ce qu'en disent les autres membres du comité exécutif (réunion du 15 novembre 2027)**

- **M. Éric SAUVETERNE, directeur industriel** : « Les usines doivent pouvoir innover : ce sont leurs rebuts et leurs cadences. Mais je ne peux pas arbitrer seul entre quatre usines qui veulent chacune leur outil. »
- **Mme Anne LESCOUBET, directrice de la qualité** : « Le contrôle des pièces fait partie du système qualité exigé par nos clients : tout changement de méthode de contrôle doit leur être déclaré, et accepté par eux, avant d'être appliqué à des pièces livrées. AVERNYS n'a pas été informé. Et mes ingénieurs qualité ne savent pas expliquer pourquoi l'outil rejette une pièce. »
- **M. Bastien ORBANEL, directeur général** : « Je ne veux ni freiner les usines ni découvrir des projets par hasard. Les usines ont déjà huit autres idées d'IA : planification, maintenance, réponse aux demandes de prix. Je veux des règles communes pour tous les projets d'IA en production, présentées au comité exécutif de décembre. »

### ANNEXE 1.4 – Les applications des quatre usines (tableau établi par la DSI groupe, octobre 2027)

| Domaine fonctionnel | Valcor | Saint-Orbès | Brassignac | Portugal | Flux et remarques |
|---|---|---|---|---|---|
| Commandes et prévisions des clients | PGI commun | PGI commun | PGI de Brassignac | PGI portugais | commandes et prévisions relevées sur les portails des clients et ressaisies dans le PGI de chaque usine ; une même référence porte un code différent dans chaque PGI |
| Achats de matière | PGI commun | PGI commun | PGI de Brassignac | PGI portugais | trois fichiers de fournisseurs et trois codifications des nuances d'aluminium et de titane |
| Planification de la production | tableur alimenté par le MES | tableur | tableur | tableur | charge des machines connue usine par usine, jamais pour le groupe |
| Fabrication et suivi des ordres | MES | dossiers de fabrication papier | dossiers de fabrication papier | dossiers papier et tableur | ordres de fabrication créés dans le PGI ; à Valcor, transférés au MES par un fichier chaque nuit ; ailleurs, avancement ressaisi dans le PGI en fin de poste |
| Programmes de commande numérique | serveur de fichiers de l'usine | serveur de fichiers de l'usine | serveur de fichiers de l'usine | serveur de fichiers de l'usine | aucun lien avec le MES ni avec les ordres de fabrication |
| Contrôle qualité et non-conformités | machines de mesure tridimensionnelle ; non-conformités dans le MES | machines de mesure, tableurs ; pilote de contrôle visuel par IA (annexe 1.3) | machines de mesure, tableurs | machines de mesure, tableurs | résultats des mesures recopiés dans les tableurs des ingénieurs qualité ; quatre façons de décrire une non-conformité |
| Maintenance des machines | logiciel de gestion de la maintenance (GMAO) | tableur | cahiers papier | module du PGI portugais | historique des pannes non comparable d'une usine à l'autre |
| Expéditions et certificats de conformité | PGI commun ; certificat édité par le MES | PGI commun ; certificat rédigé sur traitement de texte | PGI de Brassignac ; certificat sur tableur | PGI portugais ; certificat sur tableur | certificats ressaisis à la main sur les portails des clients, 2 à 5 jours après l'expédition |
| Comptabilité et consolidation | PGI commun ; logiciel de consolidation au siège | PGI commun | PGI de Brassignac | PGI portugais | balances de Brassignac et du Portugal envoyées au siège chaque mois par fichier, puis ressaisies |
| Paie | logiciel de paie du siège | logiciel de paie du siège | logiciel de paie du siège | prestataire de paie au Portugal | — |
| Échanges entre usines | — | — | — | — | pièces usinées au Portugal puis finies et assemblées à Valcor : ordres et lots échangés par courriel et tableur |
| Saisies dans les portails des clients | — | — | — | — | l'équivalent de six personnes à temps plein, réparties dans les quatre usines, saisit commandes, prévisions et certificats sur les portails d'AVERNYS et de TORSAVEN Moteurs ; aucune liaison automatique |

### ANNEXE 1.5 – La proposition de TREVANIS Numérique pour le projet FRAISURE (extraits, novembre 2027) et la note du directeur industriel

**A. Extraits de la proposition de TREVANIS Numérique**

- **Objet** : déployer le MES groupe, progiciel retenu par SOLMÉRAC Industries en octobre 2027, dans les quatre usines, et remplacer le MES actuel de Valcor.
- **Calendrier** : cadrage de janvier à mars 2028 ; pilote à Saint-Orbès, mis en service en octobre 2028 ; puis une usine tous les six mois : Brassignac en avril 2029, l'usine du nord du Portugal en octobre 2029, Valcor en avril 2030.
- **Dossiers de fabrication électroniques** : avant la mise en service dans une usine, chaque client valide le dossier de fabrication électronique de ses références (gammes, consignes, enregistrements des contrôles). AVERNYS compte trois mois de validation ; TORSAVEN Moteurs exige en outre une série de pièces fabriquée avec le nouveau dossier. Toute modification ultérieure d'un dossier validé doit être de nouveau soumise au client.
- **Besoins** : « clairs à Valcor, qui utilise un MES depuis 2015 ; encore flous dans les trois autres usines, qui travaillent sur papier, chacune à sa façon ».
- **Méthode proposée** : « tout en agile : des sprints de trois semaines, on montre l'outil aux ateliers et on ajuste ».
- **Trois options de contrat** :

| Option | Contenu | Engagements |
|---|---|---|
| 1. Forfait pour tout le projet | cadrage, paramétrage, reprise des données, formation et mise en service dans les quatre usines | prix et calendrier fermes, établis sur un cahier des charges complet que SOLMÉRAC Industries fournit avant mars 2028 ; toute demande nouvelle donne lieu à un avenant ; support des usines non compris |
| 2. Régie pour toute la durée | une équipe de six consultants pendant toute la durée du projet, sous la direction de SOLMÉRAC Industries ; support des usines dans la même régie, les jours ouvrés de 8 h à 18 h | facturation au temps passé |
| 3. Forfait pour le pilote, puis centre de services | forfait pour le cadrage et le pilote de Saint-Orbès ; ensuite, le centre de services de TREVANIS Numérique déploie les trois autres usines et assure le support de toutes les usines, par unités d'œuvre (déploiement d'une usine, lot d'évolutions, demande de support) | prix unitaires fermes pour trois ans ; niveaux de service et horaires du support à convenir |

**B. Note de M. Éric SAUVETERNE, directeur industriel, au comité exécutif (novembre 2027)**

- « Nos usines travaillent en deux ou trois équipes, de 5 h à 21 h ou en continu ; Valcor tourne aussi le week-end. Un chef d'équipe bloqué la nuit par le MES ne peut pas attendre le lendemain 8 h. »
- « La DSI groupe ne compte que deux personnes qui connaissent un MES, toutes deux à Valcor. Si l'ESN fait tout, nous ne saurons jamais piloter notre propre outil. »
- « Je veux que le MES enregistre l'énergie consommée par ordre de fabrication : sans cela, nous ne suivrons jamais l'objectif de − 25 % d'énergie par pièce. Et je veux savoir, avant de généraliser, si le pilote a vraiment supprimé le papier. »
- « À la méthode "tout en agile" de TREVANIS Numérique, Mme LESCOUBET, directrice de la qualité, oppose une exigence : que tout soit spécifié avant de commencer, "nos clients valident un dossier figé, pas un produit qui change toutes les trois semaines". »

### ANNEXE 1.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique du système d'information | notion de cours | mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; elle se refait à chaque changement de stratégie, et la technologie peut aussi ouvrir des choix stratégiques nouveaux ; elle ne se réduit pas à un choix technique |
| Veille technologique et analyse d'impact | notion de cours | veille active : repérer une technologie, en apprécier les gains et leurs conditions, puis ses effets sur ce que l'entreprise apporte à ses clients, sur ses ressources, sur ses partenaires et sur ses revenus |
| Gouvernance du système d'information et relations entre la DSI et les métiers | notions de cours | la direction évalue, oriente et surveille l'usage du système d'information ; instances (comité stratégique, comité d'arbitrage, comité de pilotage d'un projet) ; une DSI « fournisseur » répond aux demandes, une DSI « partenaire » construit les projets avec les métiers ; on parle d'informatique fantôme lorsqu'un métier met en place une solution sans la DSI |
| Intelligence artificielle | notions de cours | l'apprentissage automatique apprend à partir de données pour prédire, classer ou détecter ; l'IA générative produit des contenus ; gouvernance de l'IA : rôles, inventaire des usages, validation avant déploiement, contrôle humain, indicateurs, formation |
| Règlement sur l'intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 établissant des règles harmonisées concernant l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 | approche par les risques ; depuis le 2 février 2025, certaines pratiques sont interdites et les organisations qui utilisent des systèmes d'IA doivent assurer à leur personnel un niveau suffisant de maîtrise de l'IA ; application générale depuis le 2 août 2026 ; les obligations des systèmes à haut risque sont reportées par le règlement de 2026 |
| Système de management de l'intelligence artificielle | ISO/IEC 42001:2023 | norme internationale, d'application volontaire, qui cadre le management des systèmes d'intelligence artificielle d'une organisation |
| Cartographies et urbanisation | notions de cours | cartographie fonctionnelle (fonctions et informations, indépendamment des logiciels) et applicative (applications et flux) ; urbanisation : découpage du système d'information en zones, quartiers et îlots faiblement couplés, référentiels uniques, échanges par une zone d'échange plutôt que par des liaisons de point à point ; interopérabilité technique, sémantique et organisationnelle |
| Contrats de prestation informatique | notions de cours | régie : compétences facturées au temps passé, sous la direction du client, qui porte le risque du résultat ; forfait : livrable défini, à prix et délai fixés : le prestataire s'engage sur le résultat ; centre de services : prestations récurrentes payées par unités d'œuvre, avec des niveaux de service ; infogérance : prise en charge durable de tout ou partie du système d'information |
| Méthodes de projet | notions de cours ; The Scrum Guide, novembre 2020 | cycle en V : spécification, conception, réalisation, puis tests et recette en miroir ; agile (Scrum) : itérations d'un mois au plus, un responsable du produit, un garant de la méthode et des développeurs, un carnet de produit priorisé ; hybride : combinaison des deux ; jalons ; cahier des charges ; analyse des risques ; plan qualité (organisation, contrôles, critères d'acceptation, recette) |

### Travail à faire

« Cadences 2030 » demande au système d'information de suivre la hausse des cadences, de garantir la traçabilité et de répondre aux donneurs d'ordre. Or les deux premiers clients exigent des données que le groupe ressaisit à la main, une usine a lancé seule un outil d'IA, chaque usine a ses propres applications, et le MES groupe doit être déployé dans quatre usines qui travaillent en équipes. M. ORBANEL vous demande d'analyser ce que les technologies et les clients changent au modèle économique du groupe et d'en tirer les orientations du système d'information, de proposer une gouvernance des projets d'IA en production, de cartographier le système d'information des usines et d'en dessiner l'urbanisation cible, puis de préparer le contrat et la méthode du projet FRAISURE. Vous mobiliserez pour cela les annexes 1.1 à 1.6 ainsi que vos connaissances professionnelles.

**1.1 – Technologies, exigences des clients et orientations du système d'information (4 points)**

a) Analysez, à partir de l'annexe 1.2, l'impact de deux des trois technologies observées, puis celui des exigences numériques des deux premiers clients, sur le modèle économique de SOLMÉRAC Industries : création de valeur, dépendance, position face aux concurrents.

b) Après avoir défini l'alignement stratégique du système d'information, proposez trois orientations du système d'information, chacune reliée à un objectif de « Cadences 2030 » et à un risque à maîtriser. Aucun chiffrage n'est demandé.

**1.2 – Le pilote d'IA de Saint-Orbès et la gouvernance des projets d'IA en production (3 points)**

a) Analysez, à partir de l'annexe 1.3, les enjeux relationnels entre la DSI groupe, la direction générale, la direction industrielle et les directeurs d'usine que révèle le pilote de Saint-Orbès.

b) Proposez une gouvernance des projets d'IA en production : l'instance et sa fréquence, les parties prenantes associées, trois critères de décision dont un de durabilité, et deux indicateurs de suivi, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun classement du pilote au regard du règlement sur l'intelligence artificielle ni aucune analyse des risques de sécurité de la solution n'est demandé.

**1.3 – La cartographie du système d'information des usines et son urbanisation (3 points)**

a) Établissez, à partir de l'annexe 1.4, la cartographie applicative et fonctionnelle du groupe sans recopier l'annexe : regroupez les domaines fonctionnels en trois ou quatre grands ensembles et indiquez, pour chaque ensemble et chaque usine, le support utilisé (application, tableur ou papier) et les ruptures de flux (ressaisies, fichiers, courriels). Relevez ensuite trois faiblesses, avec leurs effets sur « Cadences 2030 ».

b) Proposez quatre principes d'une urbanisation cible qui assure l'interopérabilité entre les usines et avec les portails des clients. Aucun détail technique des échanges ni aucun paramétrage de progiciel n'est attendu.

**1.4 – Le contrat avec TREVANIS Numérique (2 points)**

Présentez les types de contrats des trois options proposées par TREVANIS Numérique (annexe 1.5) et appréciez-les au regard du projet FRAISURE et du support des usines. Recommandez une option, puis indiquez comment l'intégrer à la gouvernance contractuelle du groupe. Aucune rédaction juridique des clauses ni aucune procédure de choix d'un prestataire n'est attendue.

**1.5 – La méthode et les jalons du projet FRAISURE (2 points)**

a) Comparez le cycle en V, une méthode agile et une méthode hybride pour le projet FRAISURE, puis recommandez-en une au regard de la validation par les clients et du déploiement usine par usine.

b) Proposez quatre jalons de pilotage du projet, du cahier des charges au plan qualité, dont un qui intègre la performance durable ; pour chacun, précisez le livrable attendu et la condition de passage. Aucun planning détaillé ni aucun chiffrage du projet n'est demandé.
