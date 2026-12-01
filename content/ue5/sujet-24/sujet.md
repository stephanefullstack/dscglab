# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 24

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER LE SYSTÈME D'INFORMATION SUR « CADENCES 2030 » ET PRÉPARER LE DÉPLOIEMENT DU MES GROUPE | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER ET EXPLOITER LES DONNÉES DE FABRICATION, DE QUALITÉ ET DES CLIENTS | 13 points | 58 min |
| DOSSIER 3 | PILOTER, AUDITER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION DU GROUPE | 13 points | 59 min |

Le sujet comporte 18 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation de SOLMÉRAC Industries et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | Ce que changent les technologies et les clients (note de veille de la direction industrielle, octobre 2027, et écho dans la presse professionnelle) |
|  | Annexe 1.3 | Le pilote d'IA de Saint-Orbès (échanges de novembre 2027) |
|  | Annexe 1.4 | Les applications des quatre usines (tableau établi par la DSI groupe, octobre 2027) |
|  | Annexe 1.5 | La proposition de TREVANIS Numérique pour le projet FRAISURE (extraits, novembre 2027) et la note du directeur industriel |
|  | Annexe 1.6 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | La traçabilité des pièces (note de Mme Anne LESCOUBET, directrice de la qualité, octobre 2027) |
|  | Annexe 2.2 | Les données techniques (constats de Mme Inès MARGUESTE, responsable des méthodes du groupe, novembre 2027) |
|  | Annexe 2.3 | Les rebuts de 2026 (tableaux de la direction de la qualité, octobre 2027, et positions) |
|  | Annexe 2.4 | Programmes, données des clients et hébergement (note de Mme Claire VAUTRINEL, responsable de la DSI groupe, extrait d'un courrier de TORSAVEN Moteurs et offre de KESTRAVIA, octobre et novembre 2027) |
|  | Annexe 2.5 | Un registre partagé des certificats de conformité (courrier d'AVERNYS à ses fournisseurs de rang 1, octobre 2027, et réactions) |
|  | Annexe 2.6 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Le système d'information des quatre usines en chiffres (tableau de M. Fabien VERDALOUX, contrôleur de gestion, et de la DSI groupe, octobre 2027) |
|  | Annexe 3.2 | Les licences des logiciels (note de Mme Hélène CASTAYROL, responsable de l'audit interne, au comité d'audit, octobre 2027) |
|  | Annexe 3.3 | Les risques du système d'information industriel (note de M. Sébastien LOUBRANTE, responsable de la sécurité des systèmes d'information du groupe, et offre de SENTORAL Cyberdéfense, novembre 2027) |
|  | Annexe 3.4 | Identités, ateliers et continuité (constats de la DSI groupe, novembre 2027) |
|  | Annexe 3.5 | Quatre salles informatiques (note de Mme Claire VAUTRINEL, responsable de la DSI groupe, novembre 2027) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « CADENCES 2030 » ET PRÉPARER LE DÉPLOIEMENT DU MES GROUPE (14 points)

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

---

## DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DE FABRICATION, DE QUALITÉ ET DES CLIENTS (13 points)

### ANNEXE 2.1 – La traçabilité des pièces (note de Mme Anne LESCOUBET, directrice de la qualité, octobre 2027)

**A. Pourquoi modéliser ces données maintenant**

- En septembre 2027, AVERNYS nous a signalé un lot de titane suspect livré par un producteur de métal à plusieurs sous-traitants. Il a fallu neuf jours et quatre personnes pour retrouver, dans les dossiers de fabrication papier, les tableurs et les trois progiciels de gestion, les 340 pièces livrées issues de ce lot. Une partie de ces pièces était déjà montée sur des avions.
- AVERNYS nous demande désormais d'être capables de **retrouver en moins d'une heure toutes les pièces livrées issues d'un même lot de matière**, et, à l'inverse, le lot de matière d'une pièce livrée.
- Aujourd'hui, le numéro de lot de matière est noté sur le dossier de fabrication papier, sauf à Valcor, où le MES l'enregistre ; les résultats des contrôles sont dans les tableurs des ingénieurs qualité ; les non-conformités sont décrites de quatre façons différentes. Le futur MES groupe deviendra la source de ces données : la direction de la qualité veut disposer d'un modèle des données validé avant son déploiement.

**B. Les règles de gestion**

- **RG1** – Une référence (article) est identifiée par un code ; on connaît sa désignation, sa famille (structure aluminium, structure titane, moteur) et l'indice de plan en vigueur.
- **RG2** – Un ordre de fabrication est identifié par un numéro ; on connaît sa date de lancement, la quantité à fabriquer, l'usine qui le réalise et l'indice de plan appliqué au lancement. Il porte sur une seule référence ; une nouvelle référence peut n'avoir encore fait l'objet d'aucun ordre.
- **RG3** – Chaque pièce fabriquée est identifiée par son numéro de série ; on connaît sa date de fin de fabrication et, si elle a été livrée, sa date d'expédition. Elle appartient à un seul ordre de fabrication ; un ordre qui vient d'être lancé peut n'avoir encore aucune pièce.
- **RG4** – Un lot de matière est identifié par un numéro interne ; on connaît son numéro de coulée, sa nuance (alliage), le nom de son fournisseur et la référence de son certificat matière. Un ordre de fabrication consomme un ou plusieurs lots ; un lot peut servir à plusieurs ordres, ou à aucun s'il est encore en stock. Pour chaque lot consommé par un ordre, on enregistre la quantité consommée.
- **RG5** – Une machine est identifiée par un numéro ; on connaît sa désignation et son nombre d'axes.
- **RG6** – Une opération est identifiée par un numéro ; on connaît son libellé (ébauche, finition, perçage…), sa date et son heure, et la version du programme de commande numérique utilisée. Elle est réalisée sur une seule pièce et sur une seule machine. Toute pièce a subi au moins une opération ; une machine nouvellement installée peut n'en avoir réalisé aucune.
- **RG7** – Un contrôle est identifié par un numéro ; on connaît la caractéristique contrôlée (une cote, un état de surface…), la valeur mesurée, le résultat (conforme ou non conforme) et la date. Il porte sur une seule pièce ; une pièce en cours de fabrication peut n'avoir encore subi aucun contrôle.
- **RG8** – Une non-conformité est identifiée par un numéro ; on connaît sa date d'ouverture, sa cause et la décision prise (retouche, rebut, dérogation accordée par le client). Elle est ouverte sur une seule pièce ; la plupart des pièces n'en ont aucune.

Les fournisseurs, les usines, les clients, les gammes théoriques et les programmes eux-mêmes ne sont pas à modéliser.

### ANNEXE 2.2 – Les données techniques (constats de Mme Inès MARGUESTE, responsable des méthodes du groupe, novembre 2027)

Mme MARGUESTE est rattachée à la direction industrielle. Les données techniques sont les indices de plan des références et les programmes de commande numérique qui pilotent les machines.

- **Indices de plan.** Sur un échantillon de 200 références actives contrôlé en octobre 2027, 30 références (15 %) n'avaient pas le même indice de plan sur le portail du client, dans le progiciel de gestion de l'usine et dans le dossier de l'atelier. Quand un client modifie un plan, il publie le nouvel indice sur son portail ; le service commercial de l'usine le reporte dans le progiciel « quand il le voit », et l'atelier garde l'ancien dossier tant qu'on ne lui en remet pas un nouveau.
- **Programmes.** Les serveurs de fichiers des quatre usines contiennent environ 60 000 fichiers de programmes de commande numérique, dont environ 15 000 servent aux 4 500 références actives. Un même programme existe souvent en plusieurs versions, jusqu'à cinq, dans des dossiers différents (« final », « final_v2 », « OK_nuit »…), sans indication de la version validée ni de l'indice de plan auquel elle correspond. Les pièces usinées au Portugal puis finies à Valcor ont des programmes dans les deux usines, modifiés séparément.
- **Responsabilités.** Personne n'est désigné pour valider une version, la mettre à disposition des machines ou retirer l'ancienne : chaque programmeur range ses fichiers à sa façon.
- **Conservation.** Aucun programme n'a jamais été supprimé ni archivé depuis vingt ans, même pour des références arrêtées depuis longtemps.
- **Conséquences.** En 2027, deux non-conformités sont dues à un programme périmé, chargé sur la machine à la place de la version correspondant au dernier indice de plan : 60 pièces rebutées à Saint-Orbès et une réclamation de TORSAVEN Moteurs pour une série livrée.

### ANNEXE 2.3 – Les rebuts de 2026 (tableaux de la direction de la qualité, octobre 2027, et positions)

Conventions : chiffres arrondis ; les parts sont données, aucun calcul n'est nécessaire. Le taux de rebut rapporte les pièces rebutées aux pièces fabriquées. En 2026, environ 1 250 000 pièces ont été fabriquées et 50 000 rebutées (4 %).

**A. Pièces fabriquées et taux de rebut, par usine et par famille de pièces**

| Usine | Structure aluminium | Structure titane | Moteur | Ensemble de l'usine | Part des rebuts du groupe |
|---|---|---|---|---|---|
| Valcor | 200 000 pièces ; 2 % | 100 000 pièces ; 5 % | 150 000 pièces ; 3 % | 450 000 pièces ; 3 % | 27 % |
| Saint-Orbès | 250 000 pièces ; 3 % | — | 100 000 pièces ; 3 % | 350 000 pièces ; 3 % | 21 % |
| Brassignac | 50 000 pièces ; 2 % | 150 000 pièces ; 10 % | — | 200 000 pièces ; 8 % | 32 % |
| Nord du Portugal | 250 000 pièces ; 4 % | — | — | 250 000 pièces ; 4 % | 20 % |
| **Groupe** | **750 000 pièces ; 3 %** | **250 000 pièces ; 8 %** | **250 000 pièces ; 3 %** | **1 250 000 pièces ; 4 %** | **100 %** |
| Part des rebuts du groupe | 45 % | 40 % | 15 % | 100 % | |

Valcor et Brassignac achètent leur titane aux deux mêmes producteurs de métal.

**B. Causes déclarées (part des rebuts de chaque famille)**

La cause est choisie par le chef d'équipe dans une liste de cinq rubriques, sans obligation de la renseigner ; une seule cause par pièce rebutée.

| Cause déclarée | Structure aluminium | Structure titane | Moteur | Ensemble du groupe |
|---|---|---|---|---|
| Usure d'outil | 15 % | 35 % | 20 % | environ 25 % |
| Défaut matière | 10 % | 15 % | 5 % | environ 10 % |
| Erreur de programme | 20 % | 10 % | 20 % | environ 15 % |
| Réglage de la machine | 25 % | 10 % | 25 % | environ 20 % |
| Mesure contestée | 5 % | 5 % | 10 % | environ 5 % |
| Cause non renseignée | 25 % | 25 % | 20 % | environ 25 % |

En mars 2026, un même lot de titane, reconnu défectueux par son producteur, a causé à lui seul environ 1 500 rebuts à Brassignac, soit la moitié des rebuts de titane déclarés pour défaut matière.

**C. Rebuts par équipe (ensemble du groupe)**

Seules les usines de Valcor et de Brassignac travaillent de nuit ; les deux autres usines travaillent de 5 h à 21 h. La nuit, aucun régleur ni aucun technicien des méthodes n'est présent : les changements de série prévus après 21 h sont faits par les opérateurs.

| Équipe | Part des pièces fabriquées | Taux de rebut | Part des rebuts du groupe | Part des rebuts de l'équipe sans cause renseignée |
|---|---|---|---|---|
| Matin (5 h – 13 h) | 45 % | 3 % | environ 34 % | 20 % |
| Après-midi (13 h – 21 h) | 40 % | 4 % | 40 % | 20 % |
| Nuit (21 h – 5 h) | 15 % | 7 % | environ 26 % | 40 % |

**D. Comment ces chiffres sont produits**

- Chaque usine tient son propre tableur des rebuts, tenu par son ingénieur qualité. Les définitions diffèrent : Brassignac compte comme rebutée toute pièce déclarée non conforme, même si elle est ensuite retouchée et livrée ; l'usine du Portugal ne compte que les pièces rejetées au contrôle final, et non celles qui sont écartées en cours d'usinage ; Valcor et Saint-Orbès comptent les pièces dont la non-conformité s'est conclue par la décision « rebut ».
- Le numéro de lot de matière n'est enregistré sur la fiche de rebut qu'à Valcor. Un défaut matière déclaré n'est confirmé par une analyse que pour un rebut sur trois environ.
- La direction de la qualité consolide les quatre tableurs une fois par trimestre ; cela lui demande trois jours. Le comité exécutif reçoit le taux de rebut du groupe, sans détail.

**E. Une affirmation et deux positions sur les outils (comité exécutif du 15 novembre 2027 et échanges qui ont suivi)**

- **M. Éric SAUVETERNE, directeur industriel** : « Nos rebuts viennent de la matière livrée par nos fournisseurs. »
- **Mme Claire VAUTRINEL, responsable de la DSI groupe** : « Je propose un outil de visualisation en libre-service, relié au MES groupe au fil de son déploiement et aux trois progiciels de gestion. Chaque ingénieur qualité pourrait composer ses propres tableaux de bord à partir des mêmes données, mises à jour chaque jour. »
- **Un ingénieur qualité de Brassignac** : « Mon tableur, je le maîtrise et je le modifie en cinq minutes. Avec un outil de la DSI, il faudra attendre des mois pour obtenir un nouveau graphique. Et mes chiffres sont justes pour mon usine. »

### ANNEXE 2.4 – Programmes, données des clients et hébergement (note de Mme Claire VAUTRINEL, responsable de la DSI groupe, extrait d'un courrier de TORSAVEN Moteurs et offre de KESTRAVIA, octobre et novembre 2027)

**A. Note de la responsable de la DSI groupe (octobre 2027)**

- **Nos programmes.** Les quelque 60 000 programmes de commande numérique sont le fruit de vingt ans de savoir-faire : choix des outils, des trajectoires et des vitesses de coupe. La mise au point du programme d'une pièce de titane demande deux à trois semaines de travail d'un programmeur et d'une machine ; un programme optimisé usine la même pièce en deux fois moins de temps que sa première version. Ces programmes ne figurent dans aucun inventaire et chaque usine les sauvegarde selon ses propres règles.
- **Un départ.** En juin 2027, un régleur-programmeur de Brassignac a quitté le groupe pour rejoindre un concurrent. On a découvert ensuite qu'il avait copié plusieurs centaines de programmes de pièces en titane sur une clé USB personnelle.
- **Les données des clients.** Les serveurs de fichiers contiennent aussi les plans, maquettes numériques et spécifications que les clients nous confient pour fabriquer leurs pièces, mélangés aux programmes. Les contrats nous imposent de les protéger et de ne les utiliser que pour leurs commandes.
- **Mon projet.** Je propose de regrouper en 2028 les quatre serveurs de fichiers dans l'offre de stockage en ligne d'un grand fournisseur d'informatique en nuage, dont le siège est hors de l'Union européenne : données hébergées dans ses centres de données situés en Europe, accès depuis les quatre usines, sauvegarde et partage compris. Son offre n'est pas qualifiée SecNumCloud. Les offres qualifiées de prestataires européens que nous avons consultées coûtent environ 50 % de plus et proposent moins de fonctions de partage.

**B. Extrait d'un courrier de TORSAVEN Moteurs à ses fournisseurs (septembre 2027)**

« À compter du 1er janvier 2029, les plans, maquettes numériques et spécifications que TORSAVEN Moteurs confie à ses fournisseurs devront être hébergés dans l'Union européenne, par un prestataire dont l'offre est qualifiée SecNumCloud ou bénéficie d'une qualification européenne équivalente, et qui ne peut pas être contraint par une législation extérieure à l'Union de communiquer ces données. La réversibilité devra être garantie. Chaque fournisseur nous communiquera la liste de ses hébergeurs. Les fournisseurs qui ne respecteront pas cette exigence ne recevront plus les données techniques des nouvelles références. »

**C. L'offre de KESTRAVIA (courrier de novembre 2027)**

KESTRAVIA, avionneur d'affaires, représente environ 5 % du chiffre d'affaires du groupe. SOLMÉRAC Industries usine pour lui 120 références, dont 40 en titane.

« Nous vous proposons de partager avec nous les programmes de commande numérique de nos 120 références, déposés dans notre plateforme d'échange. Nous pourrions ainsi les confier à d'autres fournisseurs en cas de pic de charge. En contrepartie, nous vous garantirions un volume de commandes de 12 M€ par an pendant trois ans. »

Au comité exécutif, Mme Valérie DUTRENAC, directrice commerciale et des programmes, juge l'offre « intéressante : trois ans de visibilité ». M. Éric SAUVETERNE, directeur industriel, répond : « Ce sont nos meilleurs programmes de titane. »

### ANNEXE 2.5 – Un registre partagé des certificats de conformité (courrier d'AVERNYS à ses fournisseurs de rang 1, octobre 2027, et réactions)

**A. Le courrier d'AVERNYS**

« En 2026, des certificats matière falsifiés ont été découverts dans notre filière, ce qui nous a contraints à rappeler des pièces déjà montées. Nous créons donc, avec nos 40 fournisseurs de rang 1 et deux laboratoires d'essais, un **registre distribué à permission** :

- **Ce qui y est inscrit.** Pour chaque certificat de conformité et chaque certificat matière, une empreinte du document, horodatée et signée par son émetteur (le fournisseur pour le certificat de conformité ; le producteur de métal ou le laboratoire pour le certificat matière). Le document lui-même reste chez son émetteur. À la réception des pièces, AVERNYS vérifiera que le certificat reçu correspond à l'empreinte inscrite.
- **Qui fait quoi.** AVERNYS et les deux laboratoires tiennent les nœuds qui valident les inscriptions ; les fournisseurs inscrivent leurs empreintes et consultent celles qui les concernent. AVERNYS fixe seul les règles d'admission, les évolutions du registre et les tarifs.
- **Ce que cela coûte.** Adhésion de 20 k€, puis 10 k€ par an. Le raccordement des progiciels de gestion de chaque fournisseur au registre est à sa charge.
- **Ce que nous attendons.** Les fournisseurs inscrits avant la fin de 2028 seront privilégiés lors de nos consultations pour les nouvelles références.
- **Une seconde phase, envisagée pour 2029.** AVERNYS réglerait les factures des fournisseurs inscrits en jetons de monnaie électronique adossés à l'euro, émis par la Banque ORVELIS, établissement de crédit partenaire d'AVERNYS, et inscrits sur le même registre : le paiement interviendrait cinq jours après la livraison, au lieu de soixante aujourd'hui. Les jetons reçus seraient conservés, moyennant des frais de tenue, dans un portefeuille tenu par la Banque ORVELIS, qui les rembourserait en euros à la demande du fournisseur. »

La Banque ORVELIS est une banque fictive.

**B. Les réactions**

- **Mme Claire VAUTRINEL, responsable de la DSI groupe** : « Il faudrait raccorder séparément nos trois progiciels de gestion, pour environ 40 k€ chacun, alors que le projet de MES groupe mobilise déjà l'équipe. »
- **Mme Anne LESCOUBET, directrice de la qualité** : « Si nous quittons un jour ce consortium, que deviennent nos preuves de conformité ? »
- **M. Olivier BRESSOLIN, directeur administratif et financier** : « Être payés à cinq jours plutôt qu'à soixante serait précieux, mais je ne veux pas que nos encaissements dépendent d'un jeton que je ne connais pas. »

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Qualité et gouvernance des données | notions de cours | dimensions de la qualité : exactitude, complétude, unicité, cohérence entre sources, actualité ; le propriétaire d'une donnée, responsable métier, fixe sa définition, ses règles et la qualité attendue ; l'intendant la tient au quotidien ; une donnée de référence est gérée en un lieu unique, qui fait foi ; cycle de vie : création, stockage, usage, archivage, suppression, avec pour chaque donnée une durée de conservation et un sort final |
| Analyse de données et outils décisionnels | notions de cours | l'analyse descriptive dit ce qui s'est passé ; l'analyse exploratoire croise les données pour repérer des concentrations, des anomalies et des pistes d'explication, sans les prouver ; l'analyse prédictive estime ce qui se passera ; une corrélation n'est pas une causalité ; l'informatique décisionnelle est une démarche (collecte, nettoyage, structuration, analyse, restitution) et non un simple outil ; un outil en libre-service laisse les utilisateurs composer leurs tableaux de bord à partir de données préparées et partagées |
| Données comme patrimoine immatériel | notions de cours | une donnée a une valeur d'usage (ce qu'elle permet de produire ou de décider) et une valeur d'échange (ce qu'un tiers serait prêt à donner pour l'obtenir) ; elle est exposée à des risques de perte, de fuite, d'altération et d'obsolescence |
| Informatique en nuage et souveraineté numérique | notions de cours | la souveraineté numérique tient à la maîtrise de la localisation des données, du droit applicable au prestataire, y compris des lois extra-européennes qui peuvent le contraindre à communiquer des données, de la dépendance envers un fournisseur et de la réversibilité, c'est-à-dire la capacité à reprendre ses données et à changer de prestataire |
| Qualification des offres d'informatique en nuage | SecNumCloud, version 3.2 (ANSSI) | référentiel d'exigences qui permet de qualifier des offres de services d'informatique en nuage, y compris au regard de leur protection contre l'application de lois extra-européennes ; en vigueur depuis le 08/03/2022 |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués – Vocabulaire* (2e édition) | norme de vocabulaire : elle définit les termes du domaine (registre distribué, nœud, consensus, empreinte, contrat intelligent, jeton…) ; ce n'est ni une norme d'exigences ni une solution ; un registre distribué à permission n'admet que des participants identifiés |
| Crypto-actifs | règlement (UE) 2023/1114 du 31 mai 2023 sur les marchés de crypto-actifs (MiCA), applicable depuis le 30/12/2024 ; ses dispositions sur les jetons se référant à des actifs et sur les jetons de monnaie électronique s'appliquent depuis le 30/06/2024 | encadre l'offre au public de crypto-actifs ; l'émission de jetons stables, dont les jetons de monnaie électronique, qui visent à garder une valeur stable en se référant à une seule monnaie officielle, et dont l'émetteur doit être agréé comme établissement de crédit ou comme établissement de monnaie électronique et publier un livre blanc ; l'agrément et les obligations des prestataires de services sur crypto-actifs, parmi lesquels la conservation de crypto-actifs pour le compte de clients et leur échange contre des fonds ; depuis le 02/07/2026, seuls les prestataires agréés selon ce règlement peuvent exercer ; les crypto-actifs uniques et non fongibles et les instruments financiers sont exclus de son champ |

### Travail à faire

Le plan « Cadences 2030 » veut ramener le taux de rebut de 4 % à 2 % et garantir la traçabilité complète de chaque pièce. Or le groupe met neuf jours à retrouver les pièces issues d'un lot de matière, ses données techniques sont incohérentes, ses rebuts sont mesurés de trois façons et attribués à la matière, ses programmes et les données de ses clients sont mal protégés, et AVERNYS lui propose de rejoindre un registre partagé des certificats. M. ORBANEL vous demande de modéliser les données de la traçabilité, de proposer des règles de gouvernance des données techniques, d'analyser les rebuts et l'outil qui servira à les suivre, d'éclairer les décisions sur les programmes, les données des clients et leur hébergement, puis sur le registre d'AVERNYS. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – La traçabilité des pièces (2,5 points)**

a) À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données de la traçabilité des pièces, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez.

b) Montrez comment ce modèle permet de répondre à la demande d'AVERNYS, puis indiquez une limite du modèle et une condition pour que la réponse soit obtenue en moins d'une heure dans les quatre usines. Aucune requête n'est attendue.

**2.2 – La qualité des données techniques (1,5 point)**

Identifiez, à partir de l'annexe 2.2, trois défauts de qualité des données techniques, en rattachant chacun à une dimension de la qualité ou à une lacune de gouvernance, et proposez pour chacun une règle de gouvernance : la première désigne un propriétaire, la deuxième fixe une version de référence, la troisième organise le cycle de vie. Aucun paramétrage de progiciel n'est attendu.

**2.3 – L'analyse des rebuts de 2026 (4 points)**

a) Après avoir distingué l'analyse descriptive de l'analyse exploratoire, montrez ce que la seconde apporte à l'étude des rebuts de 2026.

b) Formulez, à partir de l'annexe 2.3, trois constats argumentés, chacun tiré du croisement d'au moins deux informations de l'annexe, puis appréciez l'affirmation de M. SAUVETERNE. Aucun calcul statistique n'est attendu.

c) Comparez les tableurs des ingénieurs qualité et l'outil de visualisation en libre-service proposé par la DSI groupe, puis recommandez une solution, avec trois conditions de réussite. Aucun outil du marché n'est à citer.

d) Indiquez la représentation visuelle la plus adaptée pour montrer au comité exécutif où se concentrent les rebuts, et formulez en cinq lignes au plus le diagnostic que vous lui présenteriez.

**2.4 – Programmes, données des clients et hébergement (3 points)**

a) Appréciez, à partir de l'annexe 2.4, la valeur des programmes de commande numérique et des données techniques confiées par les clients comme patrimoine immatériel du groupe, et les risques qui pèsent sur eux, puis donnez votre avis sur l'offre de KESTRAVIA. Aucun calcul de valeur ni aucune analyse juridique n'est attendu.

b) Analysez les enjeux du projet d'hébergement de la responsable de la DSI groupe au regard de la souveraineté numérique et de l'exigence de TORSAVEN Moteurs, puis indiquez l'orientation que vous recommandez. Aucune démarche de qualification ni aucune expertise des infrastructures n'est attendue.

c) Proposez quatre principes d'une gouvernance stratégique des programmes et des données techniques des clients, qui couvrent ensemble la qualité, la conformité, la sécurité, la valorisation et le cycle de vie. L'analyse des droits d'accès n'est pas demandée.

**2.5 – Le registre des certificats d'AVERNYS (2 points)**

a) Appréciez, à partir de l'annexe 2.5, les opportunités et les risques, pour SOLMÉRAC Industries, de rejoindre le registre partagé d'AVERNYS, dans chacune de ses deux phases, puis donnez votre recommandation.

b) Situez le projet au regard des cadres de l'annexe 2.6 : le vocabulaire de l'ISO 22739, puis le règlement MiCA pour la seconde phase, en précisant qui en relève et à quel titre, et si SOLMÉRAC Industries en relève. Aucun développement, aucun contrat intelligent ni aucune analyse juridique n'est attendu.

---

## DOSSIER 3 – PILOTER, AUDITER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION DU GROUPE (13 points)

### ANNEXE 3.1 – Le système d'information des quatre usines en chiffres (tableau de M. Fabien VERDALOUX, contrôleur de gestion, et de la DSI groupe, octobre 2027)

**A. Les dépenses et la performance du système d'information en 2026**

| Donnée (2026) | Siège et services communs du groupe | Valcor | Saint-Orbès | Brassignac | Portugal | Groupe |
|---|---|---|---|---|---|---|
| Dépenses du système d'information (k€) | 2 900 | 1 400 | 900 | 700 | 500 | 6 400 |
| dont dépenses engagées par l'usine elle-même, sans la DSI groupe : prestataires locaux, logiciels, abonnements (k€) | — | 200 | 250 | 500 | 400 | 1 350 |
| Effectif au 31/12/2026 | 110 | 560 | 410 | 250 | 270 | 1 600 |
| Dépense du système d'information par salarié (k€, ratio arrondi) | — | 2,5 | 2,2 | 2,8 | 1,9 | 4,0 |
| Postes de travail | 130 | 460, dont 150 partagés en atelier | 330, dont 110 partagés | 190, dont 70 partagés | 190, dont 70 partagés | 1 300, dont 400 partagés |
| Applications utilisées | 25 | 60 | 40 | 55 | 35 | 215, dont une cinquantaine qui remplissent la même fonction dans deux usines ou plus |
| Disponibilité des applications de production (PGI, MES, serveurs de programmes) pendant les heures de production | — | 99,5 % | 98,5 % | 97 % | 98 % | — |
| Incidents signalés au support | 600 | 2 800 | 2 300 | 1 900 | 1 100 | 8 700 |
| Incidents par poste de travail et par an (ratio arrondi) | 5 | 6 | 7 | 10 | 6 | — |
| Délai moyen de résolution d'un incident | 8 h | 6 h | 10 h | 30 h | 20 h | — |
| Part du support assurée par des prestataires locaux | 0 % | 10 % | 30 % | 80 % | 70 % | — |

Les services communs du groupe comprennent la DSI groupe (26 personnes), la comptabilité et la consolidation, la paie, la messagerie et la bureautique en ligne, et les réseaux entre les sites. Le ratio du groupe (4,0 k€ par salarié) inclut les dépenses du siège et de ces services communs.

**B. Ce que reçoit le comité exécutif : le budget du système d'information par nature (2026, en k€)**

| Nature | Montant |
|---|---|
| Personnel de la DSI groupe | 2 000 |
| Logiciels et abonnements | 1 800 |
| Prestations externes | 1 300 |
| Matériel | 800 |
| Télécommunications et réseaux | 500 |
| **Total** | **6 400** |

**C. Commentaires**

- **M. VERDALOUX** : « Le tableau A a été reconstitué à la main, pour la première fois, à partir des factures des usines. Le comité exécutif ne reçoit que le budget B, une fois par an, en décembre : il ne voit ni les usines, ni la qualité du service, ni les risques. Aucun indicateur de risque n'est suivi. »
- **M. Olivier BRESSOLIN, directeur administratif et financier** : « Chaque année, le conseil d'administration me demande pourquoi l'informatique coûte 6,4 M€. Je ne sais dire ni ce que coûte une usine, ni ce que nous obtenons en échange. »
- **M. Éric SAUVETERNE, directeur industriel** : « Ce que les usines attendent du système d'information, c'est que les lignes ne s'arrêtent pas. »
- **Mme Claire VAUTRINEL, responsable de la DSI groupe** : « À Brassignac et au Portugal, le support est assuré par des prestataires que la DSI groupe n'a pas choisis, et qui travaillent aux heures de bureau : un incident qui bloque une ligne la nuit attend le lendemain matin. »

### ANNEXE 3.2 – Les licences des logiciels (note de Mme Hélène CASTAYROL, responsable de l'audit interne, au comité d'audit, octobre 2027)

**A. Le courrier de CALVERIX Logiciels (septembre 2027)**

CALVERIX Logiciels édite le logiciel de programmation des machines (fabrication assistée par ordinateur) qu'utilisent les programmeurs et les régleurs des quatre usines. « Conformément aux conditions de nos licences, nous vérifierons, à partir de mai 2028, l'utilisation de nos logiciels dans vos quatre usines. Vous voudrez bien nous communiquer d'ici là la liste des postes sur lesquels ils sont installés et celle des personnes qui les utilisent. »

**B. Ce que l'on sait aujourd'hui**

- **Les achats** : les usines ont acheté elles-mêmes, sur leurs budgets, 60 licences du logiciel de CALVERIX Logiciels : 25 à Valcor, 15 à Saint-Orbès, 12 à Brassignac et 8 au Portugal. L'usine portugaise passe par un revendeur local, dont les factures, en portugais, ne détaillent pas les licences. Les conditions des licences diffèrent d'un achat à l'autre : par poste pour certaines, par utilisateur nommé pour d'autres.
- **Les installations** : un premier recensement de la DSI groupe, en octobre 2027, a trouvé 85 installations de ce logiciel, dont 20 sur des postes partagés en atelier, utilisés par les régleurs de toutes les équipes.
- **L'inventaire** : l'outil d'inventaire de la DSI groupe ne couvre que les postes de bureau du siège, de Valcor et de Saint-Orbès, soit 660 postes, environ la moitié du parc. Ni les postes d'atelier, ni ceux de Brassignac et du Portugal n'y figurent.
- **Les abonnements en ligne** : 35 abonnements (dessin, stockage et partage de fichiers, visioconférence, traduction, gestion de projets) sont payés avec les cartes d'achat des usines, pour environ 90 k€ en 2026. Leurs conditions ont été acceptées en ligne ; personne ne sait qui y accède.
- **Les départs et les postes remplacés** : les postes remplacés sont réinstallés ou détruits sans que les logiciels soient désinstallés ni les licences récupérées. Les licences d'un logiciel de dessin sont encore attribuées à 30 personnes qui ont quitté le groupe.
- **Le montant** : les usines ont engagé environ 400 k€ de logiciels et d'abonnements en 2026, hors de la DSI groupe.

**C. La mission demandée par le comité d'audit (séance du 22 septembre 2027)**

- **Objectif** : savoir si le groupe maîtrise ses licences et ses abonnements, de l'achat à la désinstallation, et être prêt avant la vérification de CALVERIX Logiciels.
- **Calendrier** : premier trimestre 2028.
- **Équipe** : deux auditeurs internes, venus du contrôle de gestion et de la comptabilité, sans spécialiste du système d'information ; ni l'un ni l'autre ne parle portugais.

**D. Les réactions**

- **Mme Claire VAUTRINEL, responsable de la DSI groupe** : « La DSI groupe ne sait pas ce que les usines achètent. Je fournirai les extractions, mais je ne veux pas que l'audit devienne le procès de la DSI. »
- **Mme Laure PEYRAMONDE, directrice de l'usine de Brassignac** : « Nos logiciels sont payés par notre budget. Si l'audit nous les retire, nos programmeurs s'arrêtent, et l'atelier avec eux. »

### ANNEXE 3.3 – Les risques du système d'information industriel (note de M. Sébastien LOUBRANTE, responsable de la sécurité des systèmes d'information du groupe, et offre de SENTORAL Cyberdéfense, novembre 2027)

**A. Les constats du responsable de la sécurité des systèmes d'information (RSSI)**

M. LOUBRANTE est le RSSI du groupe depuis janvier 2027 ; il travaille seul, au sein de la DSI groupe.

- **Des machines sur le réseau des bureaux** : les 120 machines-outils (sur 210) qui transmettent leurs données sont reliées, dans chaque usine, au même réseau que les postes de bureau ; depuis n'importe quel poste, on peut joindre une machine.
- **Des systèmes que plus personne ne met à jour** : les commandes numériques de 70 de ces machines fonctionnent sous un système d'exploitation que son éditeur ne met plus à jour ; leurs constructeurs refusent toute modification. 150 des 400 postes partagés en atelier ont plus de huit ans et ne reçoivent plus de mises à jour de sécurité, parce que certains logiciels des machines ne fonctionnent pas sur les versions récentes.
- **Deux attaques dans le secteur** : en 2027, deux sous-traitants aéronautiques de taille comparable ont subi un rançongiciel. Chez le premier, l'attaque, partie d'un poste de bureau, a atteint les machines par le réseau : ses ateliers sont restés à l'arrêt trois semaines. Chez le second, des plans de pièces d'un client ont été publiés ; ce client a suspendu ses nouvelles commandes.
- **Les exigences des clients** : à partir du premier semestre 2028, AVERNYS et TORSAVEN Moteurs évalueront chaque année la cybersécurité de leurs fournisseurs, sur questionnaire et preuves ; un fournisseur jugé insuffisant ne sera plus consulté pour les nouvelles références.
- **Les données des opérateurs** : depuis 2026, les capteurs des machines et le MES de Valcor enregistrent, avec l'identifiant de l'opérateur connecté, ses temps de cycle, ses arrêts, les pauses entre deux pièces et ses pièces rebutées. Ces données sont conservées sans limite de durée ; les opérateurs ne savent pas ce qui est enregistré ni à quoi cela sert. M. Jérôme CARBONNEL, directeur de l'usine de Valcor, voudrait afficher chaque semaine dans l'atelier « le classement des opérateurs par nombre de pièces bonnes à l'heure ». Les opérateurs ne travaillent pas tous sur les mêmes machines : certaines ont trente ans, d'autres deux.

**B. L'offre de SENTORAL Cyberdéfense (entreprise de services du numérique spécialisée en cybersécurité, novembre 2027)**

*Ce que promet SENTORAL Cyberdéfense*
- « Notre plateforme apprend en trois mois le comportement normal de vos réseaux, de vos postes, de vos serveurs, de vos machines et de vos comptes, puis détecte en temps réel tout comportement anormal : connexion à une heure inhabituelle, copie massive de fichiers, poste qui interroge des machines qu'il ne contacte jamais. »
- « Elle détecte 99 % des attaques et peut bloquer automatiquement un compte ou isoler un poste suspect. Nos analystes surveillent vos alertes 24 heures sur 24. Vous n'avez besoin d'aucune compétence interne. »

*Ce que disent les conditions de l'offre*
- Les journaux de connexion et d'activité de tous les postes, serveurs, comptes et équipements de réseau des quatre usines sont transmis à la plateforme de SENTORAL Cyberdéfense et conservés douze mois. Les équipements qui ne produisent pas de journaux ne sont pas couverts.
- Pendant les trois mois d'apprentissage, « une part importante des alertes peut correspondre à des comportements normaux non encore appris ».
- Les analystes de SENTORAL Cyberdéfense qualifient les alertes ; la décision d'agir revient au client, qui désigne un interlocuteur joignable 24 heures sur 24. Le blocage automatique des comptes et des postes est activé par défaut.

*Le commentaire de M. LOUBRANTE* : « Je suis seul. Nos 400 postes d'atelier s'ouvrent avec des comptes génériques, et nos machines les plus anciennes ne produisent aucun journal. Quant aux horaires "inhabituels", ce sont ceux de nos équipes de nuit et de la maintenance du week-end. »

**C. L'échelle d'évaluation des risques retenue par le comité exécutif**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | peu probable : rien de comparable dans le groupe ni dans le secteur | limitée : gêne pour les utilisateurs, sans arrêt de ligne ni atteinte à des données |
| 2 | possible : déjà survenu dans le secteur, ou dans le groupe il y a plus de deux ans, ou dont une partie des causes seulement est présente dans le groupe | sérieuse : ligne arrêtée moins d'une journée, livraisons en retard, données personnelles traitées de façon non conforme ou exposées, confiance du personnel ou d'un client entamée |
| 3 | probable : déjà survenu dans le groupe depuis moins de deux ans, ou dont toutes les causes sont présentes dans le groupe (menace active dans le secteur, situation déjà en place, décision annoncée) | grave : usine à l'arrêt plus d'une journée, données d'un client divulguées, nouvelles références perdues chez un client |

La criticité est le produit de la probabilité et de la gravité, de 1 à 9 : 6 ou plus, risque prioritaire ; 3 ou 4, risque à traiter ; 1 ou 2, risque à surveiller.

### ANNEXE 3.4 – Identités, ateliers et continuité (constats de la DSI groupe, novembre 2027)

**A. Les identités et les accès**

- **Les postes partagés en atelier** : les 400 postes partagés restent ouverts en permanence sous un compte générique par atelier, dont le mot de passe est collé sur l'écran. Dans le MES de Valcor, les opérateurs s'identifient par leur matricule, sans mot de passe.
- **Les comptes** : le relevé d'octobre 2027 compte 1 900 comptes actifs dans l'annuaire du groupe, pour 1 600 salariés et environ 250 intérimaires présents en moyenne. Parmi eux, 140 comptes de salariés partis depuis plus de trois mois, dont 12 ont des droits d'administration ou un accès à distance, et 180 comptes d'intérimaires dont la mission est terminée.
- **Les intérimaires** : leurs comptes sont créés par chaque usine, à la demande d'un chef d'équipe, sans date de fin.
- **Les départs** : la direction des ressources humaines prévient l'usine par courriel ; la DSI groupe n'est pas informée.
- **Les badges** : les badges d'accès aux ateliers sont gérés à part, par les services généraux de chaque usine. Un salarié qui part rend son badge, mais son compte reste ouvert.
- **Les prestataires** : le prestataire local de Brassignac et le revendeur de l'usine portugaise disposent d'un accès à distance permanent, avec un compte d'administration partagé.

**B. Les règles de sécurité**

- Aucune politique de sécurité n'est commune au groupe : Valcor applique des règles écrites en 2019, Brassignac celles de son prestataire, l'usine portugaise n'a aucune règle écrite.
- Le RSSI n'a aucune autorité sur les usines. Les directeurs d'usine rappellent que « la sécurité ne doit pas arrêter les lignes ».
- Aucune usine n'a de plan de continuité ni de plan de reprise. Les sauvegardes sont copiées chaque nuit sur un disque placé dans la salle informatique de l'usine ; aucune n'a jamais été restaurée pour essai.

**C. L'arrêt du MES de Valcor (samedi 13 mars 2027)**

- À 2 h du matin, le disque du serveur du MES, installé dans la salle informatique de Valcor, est tombé en panne. La dernière sauvegarde datait de la veille à 23 h : les enregistrements de trois heures de production ont été perdus.
- Le MES est le seul support des ordres de fabrication, des dossiers de fabrication et des enregistrements des contrôles, et c'est lui qui édite les certificats de conformité. Sans lui, les lignes se sont arrêtées.
- Les deux personnes de la DSI groupe qui connaissent le MES ont été appelées chez elles ; l'assistance de l'éditeur est fermée le week-end. Le MES a été remis en service après huit heures d'arrêt.
- Les contrôles perdus ne pouvaient pas être reconstitués : 300 pièces ont été contrôlées une seconde fois. Faute de certificats, trois livraisons à AVERNYS et une à TORSAVEN Moteurs sont parties en retard.

**D. Ce qu'il faut savoir pour la suite**

- L'usine de Valcor travaille en trois équipes et en continu le week-end. Le MES actuel, en service depuis 2015, doit fonctionner jusqu'à son remplacement par le MES groupe, prévu à Valcor en avril 2030.
- Selon M. CARBONNEL, une équipe peut travailler une durée de poste (8 heures) sur des dossiers de fabrication papier, à condition qu'ils aient été imprimés à l'avance, ce qui n'est pas le cas aujourd'hui. Au-delà de quatre heures d'arrêt des lignes, les expéditions du jour ne partent plus.
- Un enregistrement de contrôle perdu oblige à contrôler de nouveau les pièces concernées.

### ANNEXE 3.5 – Quatre salles informatiques (note de Mme Claire VAUTRINEL, responsable de la DSI groupe, novembre 2027)

**A. Les salles**

| Salle | Serveurs | Taux moyen d'utilisation des serveurs | Climatisation installée en | Consommation électrique en 2026 |
|---|---|---|---|---|
| Valcor | 60 | 20 % | 2009 | 400 MWh |
| Saint-Orbès | 30 | 15 % | 2012 | 200 MWh |
| Brassignac | 25 | 10 % | 2008 | 200 MWh |
| Portugal | 15 | 15 % | 2014 | 100 MWh |
| **Total** | **130 serveurs** | | | **900 MWh** |

- Environ la moitié de l'électricité des salles sert à les refroidir ; dans un centre de données récent, cette part tombe à environ un quart.
- Une trentaine de serveurs ne servent plus à aucune application connue, mais personne n'ose les éteindre.
- Les quatre usines consomment environ 60 000 MWh d'électricité par an, surtout pour les machines, les fours de traitement thermique et l'air comprimé : les salles informatiques en représentent environ 1,5 %.
- Ni l'énergie consommée par le système d'information ni ses autres impacts environnementaux ne sont suivis ; aucune instance du groupe ne traite du numérique responsable.

**B. Les équipements**

- Les 1 300 postes de travail sont renouvelés par lots tous les quatre ans, quel que soit leur état, soit environ 325 postes achetés chaque année ; les écrans sont remplacés en même temps. Les serveurs sont renouvelés tous les cinq ans.
- Les postes remplacés sont détruits par un prestataire de chaque usine ; aucun n'est réemployé ni reconditionné. Les achats ne comportent aucun critère de durée de vie ni de réparabilité.

**C. Trois options pour l'hébergement des serveurs d'applications** (le stockage des fichiers des usines fait l'objet d'une étude distincte)

| Option | Contenu | Ce qu'il faut savoir |
|---|---|---|
| 1. Moderniser les quatre salles | climatisation neuve dans chaque salle ; serveurs regroupés par virtualisation dans chaque usine (de 130 à environ 50) | énergie des salles divisée environ par deux ; quatre salles à exploiter, à sécuriser et à renouveler |
| 2. Regrouper dans un centre de données régional à faible empreinte | hébergeur régional alimenté en électricité bas carbone, dont la chaleur est récupérée par un réseau de chaleur urbain ; refroidissement d'environ un quart de l'électricité ; serveurs regroupés et virtualisés (de 130 à environ 35) | chaque usine garde un petit local technique pour le réseau et pour les applications qui doivent fonctionner même si la liaison est coupée (MES, et copie locale des programmes des ordres de fabrication en cours) ; liaisons doublées entre les usines et le centre |
| 3. Basculer vers l'informatique en nuage d'un grand fournisseur | plus aucune salle ni aucun serveur à acheter ; capacités « illimitées, à la demande » | le fournisseur publie ses émissions pour l'ensemble de ses activités mondiales, sans détail par client ; les ateliers dépendraient de la liaison internet de chaque usine ; celle de l'usine portugaise a été coupée quatre fois en 2027 |

**D. Les positions**

- **Mme VAUTRINEL** : « Notre priorité est de suivre les cadences ; le numérique responsable viendra ensuite. »
- **M. SAUVETERNE** : « Si les salles ne pèsent que 1,5 % de notre électricité, elles ne nous feront pas gagner les 25 % d'énergie par pièce de "Cadences 2030". »

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 établissant des règles harmonisées concernant l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 | Approche par les risques ; depuis le 2 février 2025, certaines pratiques sont interdites et les organisations qui utilisent des systèmes d'IA doivent assurer à leur personnel un niveau suffisant de maîtrise de l'IA. Aucun classement d'un système n'est attendu. | Application générale depuis le 02/08/2026 ; obligations des systèmes à haut risque reportées par le règlement (UE) 2026/1744 |
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; un traitement susceptible d'engendrer un risque élevé pour les personnes fait l'objet d'une analyse d'impact préalable. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques regroupés par thèmes, dont l'hébergement ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

« Cadences 2030 » demande au groupe de suivre la hausse des cadences sans dégrader les délais, de répondre aux exigences de cybersécurité des donneurs d'ordre et de réduire de 25 % l'énergie consommée par pièce. Or le comité exécutif ne voit des dépenses du système d'information qu'un budget par nature, un éditeur annonce la vérification de ses licences, les machines des ateliers sont reliées au réseau des bureaux, le MES de Valcor s'est arrêté huit heures sans plan de secours, et quatre salles informatiques vieillissantes tournent à faible charge. M. ORBANEL vous demande de rendre lisibles les coûts et la performance du système d'information des usines, de préparer l'audit des licences, d'évaluer les risques du système d'information industriel et l'offre de détection par l'IA, de proposer la politique de sécurité, la gestion des identités et la continuité du MES de Valcor, puis de tracer une trajectoire plus sobre pour l'hébergement et les équipements. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les coûts et la performance du système d'information des usines (2 points)**

a) Analysez, à partir de l'annexe 3.1, les coûts et la performance du système d'information des quatre usines : relevez trois constats, puis proposez trois leviers d'optimisation, chacun appuyé sur un constat. Aucune analyse d'écarts ni aucun calcul actualisé n'est attendu.

b) Après avoir indiqué ce qu'un tableau de bord du système d'information doit équilibrer, proposez quatre indicateurs, suivis par usine, qui équilibrent les coûts, la performance et les risques pour le comité exécutif ; précisez pour chacun sa formule, sa source, sa fréquence, sa cible et son axe.

**3.2 – L'audit des licences des logiciels (2 points)**

a) Présentez, à partir de l'annexe 3.2, la méthodologie de la mission d'audit interne : périmètre et objectifs, étapes, livrables et échéancier ; cartographie du processus de gestion des licences et des abonnements, de l'achat à la désinstallation, avec le risque principal de chaque étape ; trois contrôles à tester, avec la façon de les tester. Aucune analyse juridique des contrats de licence n'est attendue.

b) Indiquez trois facteurs de succès et trois points de vigilance propres à cette mission.

**3.3 – Les risques du système d'information industriel et la détection par l'IA (3 points)**

a) Identifiez, à partir de l'annexe 3.3, trois risques du système d'information industriel, un technologique, un réglementaire et un éthique. Formulez chacun comme un événement redouté, évaluez-le avec l'échelle de l'annexe 3.3 C et proposez pour chacun un traitement justifié.

b) Après avoir présenté ce que l'intelligence artificielle peut apporter à la détection des risques, appréciez l'offre de SENTORAL Cyberdéfense : son apport pour le groupe, ses limites et trois conditions de réussite, puis donnez votre recommandation. Aucun paramétrage ni aucun développement d'apprentissage automatique n'est attendu ; le règlement sur l'intelligence artificielle et le RGPD ne sont à mobiliser qu'en principe.

**3.4 – La sécurité des ateliers, les identités et la continuité du MES de Valcor (3 points)**

a) Après avoir défini la politique de sécurité du système d'information, proposez, à partir des annexes 3.3 et 3.4, quatre principes d'une politique de sécurité du groupe adaptée aux ateliers, puis indiquez comment la piloter entre le siège et les usines.

b) Proposez le dispositif de gestion des identités et des accès pour les salariés permanents, les intérimaires, les postes partagés en atelier et les départs. Après avoir distingué le plan de continuité d'activité et le plan de reprise d'activité, proposez ensuite ceux du MES de Valcor, avec un RTO et un RPO justifiés par l'annexe 3.4. Aucun paramétrage d'équipement ni aucune expertise des réseaux n'est attendu.

**3.5 – Les salles informatiques et la stratégie SI responsable (3 points)**

a) Après avoir distingué le Green IT, l'IT for green et la sobriété numérique, proposez trois axes d'une stratégie SI responsable pour le groupe, puis répondez à l'objection de M. SAUVETERNE (annexe 3.5).

b) Appréciez les trois options d'hébergement de l'annexe 3.5 au regard de la réduction de l'empreinte environnementale, puis recommandez une trajectoire de transition en trois étapes. Aucun calcul d'empreinte n'est attendu.

c) Proposez trois bonnes pratiques Green IT qui accompagnent cette trajectoire, dont une de mutualisation et une sur le cycle de vie des équipements, chacune appuyée sur un constat de l'annexe 3.5.
