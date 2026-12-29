# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 132

**DOSSIER 3 – AUDITER, SÉCURISER ET FIABILISER LE SYSTÈME D'INFORMATION ET SES DONNÉES DE DURABILITÉ (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 3.1 – Du pointage à la paie (notes de travail de Mme Laure ESCALVIN, auditrice interne du groupe, avril 2029)

**A. La chaîne du pointage à la paie**

| Étape | Qui | Outil |
|---|---|---|
| Pointage de l'arrivée et du départ sur le site | l'agent | application de pointage installée sur son téléphone personnel, qui enregistre la position du téléphone |
| Correction des heures pointées (oubli, absence de réseau, pointage erroné) | le chef d'équipe | logiciel de planification et de paie d'HORVELIA |
| Reprise des heures des deux directions régionales dotées de leur propre outil de planification | les planificateurs de ces deux directions | chaque semaine, export d'un tableur depuis l'outil régional, retouché à la main, puis importé dans le logiciel d'HORVELIA |
| Calcul de la paie | le service de la paie | logiciel d'HORVELIA, chaque fin de mois |
| Régularisation des erreurs constatées après la paie | le service de la paie | bulletin corrigé le mois suivant |

**B. Mes constats, sur un échantillon de 2 000 journées pointées en 2028, tirées dans les seize agences, et sur les droits du logiciel**

- **Un point fort** : chaque heure payée provient d'un pointage ou d'une correction enregistrés dans le logiciel d'HORVELIA ; les agents apprécient de pointer avec leur téléphone plutôt que sur une feuille.
- **Constat 1 – Des pointages acceptés loin du site** : l'application accepte un pointage à moins de deux kilomètres du site. Dans l'échantillon, dans environ 200 journées (10 %), un pointage a été fait à plus de 500 mètres du site ; dans 40 cas, un même téléphone a servi à pointer pour deux agents différents le même jour.
- **Constat 2 – Des heures corrigées sans trace ni motif** : environ 400 journées de l'échantillon (20 %) ont été corrigées par un chef d'équipe ; trois corrections sur quatre ajoutent des heures. Le logiciel ne conserve que la dernière valeur : ni l'heure pointée d'origine, ni l'auteur, ni la date, ni le motif de la correction.
- **Constat 3 – Un transfert manuel du planning vers la paie** : dans les deux directions régionales dotées de leur propre outil, les heures sont transférées chaque semaine par export et import d'un tableur retouché à la main ; en 2028, environ 1 500 lignes ont été rejetées à l'import, puis ressaisies à la main. Personne ne rapproche le total des heures exportées et celui des heures importées.
- **Constat 4 – Des bulletins corrigés après coup** : sur environ 132 000 bulletins de paie établis en 2028, environ 4 000 (3 %) ont été corrigés le mois suivant, deux sur trois à la suite d'une erreur d'heures ; les agents concernés ont dû réclamer auprès de leur agence.
- **Constat 5 – Les droits d'anciens chefs d'équipe toujours actifs** : sur 600 comptes du logiciel autorisés à corriger les heures, 90 (15 %) appartiennent à des chefs d'équipe qui ont quitté le groupe ou changé de fonction ; deux de ces comptes ont servi après le départ de leur titulaire. Les agences ne signalent pas les départs au service des systèmes d'information.
- **Constat 6 – Aucune revue des corrections** : ni les directeurs d'agence ni le service de la paie ne revoient les corrections d'heures ; le logiciel n'en produit aucun état.

**C. La demande de la présidente**

« Je ne lirai pas un rapport de quarante pages. Je veux une note de synthèse de deux pages au plus, que je pourrai présenter au comité exécutif de juin 2029. »

Aucun calcul de paie, aucun droit du travail, aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

### ANNEXE 3.2 – « Un registre partagé des bons d'intervention ? » (proposition de la jeune entreprise NODALISSE et note du directeur commercial, avril 2029)

**A. La note du directeur commercial**

- À la fin de chaque intervention, un bon d'intervention est enregistré dans le portail des clients : site, date et heure, tâches réalisées, nom de l'agent et du chef d'équipe, « signature » du représentant du client. Le portail horodate déjà chaque bon et conserve tous les bons depuis 2026. Le groupe enregistre environ 20 000 bons par jour.
- Trois grands clients (un exploitant de centres commerciaux, une université et un groupe industriel), soit environ 450 sites et 3 000 bons par jour, veulent pouvoir vérifier eux-mêmes les prestations facturées.
- En 2028, ces trois clients ont contesté deux factures, chacune pour environ 10 k€ ; les deux litiges ont été réglés en un mois environ, en leur envoyant les bons du portail.
- « Un registre infalsifiable serait un argument commercial auprès des grands clients. »

**B. La proposition de NODALISSE**

- **Le principe** : chaque bon d'intervention des trois clients serait inscrit sur un registre distribué partagé entre CLAIRVESSE et ces trois clients ; chaque inscription serait horodatée, chaînée aux précédentes et ne pourrait plus être modifiée ensuite ; elle serait validée par les nœuds des quatre participants, tous identifiés, sans calcul intensif.
- **L'exploitation** : NODALISSE exploiterait elle-même les quatre nœuds, sur ses serveurs, pour le compte des participants.
- **Le contenu inscrit** : le bon complet, y compris les noms de l'agent et du chef d'équipe et l'image de la signature.
- **Les coûts pour CLAIRVESSE** : un abonnement de 90 k€ par an ; le service des systèmes d'information estime à environ 40 k€ le raccordement du portail au registre. Le raccordement au progiciel de gestion intégré, qui émet les factures, n'est pas prévu.

**C. L'autre voie, selon le service des systèmes d'information**

Ouvrir aux trois clients un accès en consultation aux bons de leurs sites dans le portail, avec un journal de toutes les modifications d'un bon (qui, quand, quoi) et un export mensuel des bons rapprochés des factures : environ 30 k€ de projet, puis 5 k€ par an.

Aucun développement de chaîne de blocs, aucune écriture et aucun jeton ne sont attendus.

### ANNEXE 3.3 – Ce qui remonte du terrain (notes des directions régionales et de l'ingénieur du service des systèmes d'information chargé de la sécurité, avril 2029)

**A. Les téléphones des agents**

- Les 9 900 agents pointent avec l'application installée sur leur téléphone personnel. Environ 30 % de ces téléphones, soit environ 3 000, ont plus de six ans, et leur système ne reçoit plus de mises à jour de sécurité.
- Dans plusieurs familles, le téléphone est partagé, notamment avec les enfants ; l'application reste connectée et affiche le planning de l'agent, l'adresse et les horaires des sites.

**B. Les groupes de messagerie des chefs d'équipe**

- Les chefs d'équipe ont créé environ 400 groupes sur une messagerie grand public pour échanger avec leurs agents : plannings, remplacements, photographies des clés des sites, codes d'alarme des clients. Environ un groupe sur trois compte encore d'anciens salariés.
- En janvier 2029, le téléphone d'un chef d'équipe a été volé : ses groupes donnaient accès aux codes d'alarme de 25 sites, que les clients ont dû changer.

**C. Les capteurs de fréquentation**

- Chez les quarante clients pilotes, les capteurs sont reliés au réseau sans fil du client ; chez quinze d'entre eux, il s'agit du réseau interne du client, et non d'un réseau réservé aux visiteurs. Ils n'ont reçu aucune mise à jour depuis leur installation.
- En mars 2029, un client pilote a demandé la preuve que les capteurs ne peuvent pas servir de porte d'entrée dans son réseau ; la jeune entreprise qui conduit le pilote n'a pas répondu. Selon l'ingénieur chargé de la sécurité, des capteurs connectés ont déjà servi de porte d'entrée chez d'autres entreprises de services aux bâtiments ; cela n'est jamais arrivé chez CLAIRVESSE.

**D. Un seul service pour la planification et la paie**

La planification, les pointages et la paie des 11 000 salariés reposent sur le service en ligne d'HORVELIA. Le mardi 27 mars 2029, ce service a été interrompu pendant dix heures ; la paie de mars a été versée avec deux jours de retard. CLAIRVESSE ne conserve aucune copie des plannings ni des heures pointées, et aucune procédure ne prévoit comment travailler sans le service.

**E. L'appel du samedi 17 mars 2029**

Vers 18 heures, le chef d'équipe d'astreinte d'une agence reçoit un appel : il reconnaît la voix du responsable des services généraux d'un client industriel, qui lui demande de faire ouvrir le site le dimanche 18 mars pour une livraison urgente et de communiquer le code d'alarme au livreur. Le chef d'équipe s'exécute. Le lundi, le client constate la disparition d'ordinateurs portables, pour environ 60 k€ ; son responsable n'avait jamais appelé. Selon l'ingénieur chargé de la sécurité, la voix a sans doute été imitée par un outil d'intelligence artificielle à partir d'enregistrements publics. Le client, qui représente environ 1,2 M€ de chiffre d'affaires par an, envisage de mettre fin au contrat.

**F. L'outil d'IA proposé pour repérer les pointages anormaux**

- HORVELIA propose un module d'apprentissage automatique qui repère les pointages anormaux : pointage loin du site, horaires inhabituels, même téléphone pour plusieurs agents, corrections répétées par un même chef d'équipe.
- **L'essai de janvier à mars 2029 dans une agence** : environ 900 alertes, dont environ 150 confirmées après vérification par le directeur de l'agence ; les autres s'expliquaient par des parkings en sous-sol sans réseau, des sites très étendus comme les gares ou des remplacements de dernière minute. L'outil a révélé douze cas d'heures payées sans travail effectué, que personne n'avait vus. Il ne voit pas les heures reprises des deux outils régionaux.
- HORVELIA propose d'afficher pour chaque agent un « score de fiabilité » transmis au directeur de l'agence, sans explication du calcul.

**G. L'échelle de cotation des risques du groupe**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | rare : jamais observé dans la profession | faible : gêne interne, sans effet pour les clients ni pour les salariés |
| 2 | possible : déjà observé dans la profession, jamais dans le groupe | modéré : un client ou quelques salariés touchés, perte inférieure à 50 k€ |
| 3 | probable : déjà arrivé dans le groupe | grave : plusieurs clients ou de nombreux salariés touchés, perte de 50 k€ à 500 k€, atteinte à des données personnelles ou à la sûreté d'un site |
| 4 | quasi certain : l'événement redouté se produit déjà, de façon continue ou plusieurs fois par an | critique : perte d'un grand client, perte supérieure à 500 k€, paie ou activité de nombreux sites interrompue |

Sur la cartographie, un risque se place en **zone rouge** si sa probabilité et son impact sont tous deux au moins égaux à 3 (à traiter sans délai), en **zone orange** si l'un des deux seulement l'est (à traiter dans l'année), en **zone verte** sinon (à surveiller).

Aucune analyse juridique, aucun droit du travail et aucun développement d'apprentissage automatique ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – L'architecture actuelle et la doctrine Zero Trust (description par le service des systèmes d'information et extrait résumé de la doctrine, avril 2029)

**A. L'architecture actuelle**

| Situation | Description |
|---|---|
| Agents | application de pointage sur le téléphone personnel ; identification par le matricule et un code à quatre chiffres choisi à l'installation, jamais changé ; aucune adresse de messagerie professionnelle : les plannings et les consignes arrivent par SMS ou par les groupes de messagerie des chefs d'équipe |
| Chefs d'équipe | environ 500 chefs d'équipe ; environ 600 tablettes ouvertes par un compte unique par agence, dont le mot de passe, connu de tous, n'a pas changé depuis 2026 ; depuis la tablette, la session du logiciel de planification et de paie reste ouverte toute la journée ; les tablettes donnent aussi accès au portail des clients et à la messagerie de l'agence |
| Portail des clients | environ 5 000 comptes pour les 2 300 clients ; identifiant et simple mot de passe ; un même compte est souvent partagé par plusieurs salariés du client ; en février 2029, on a découvert qu'un ancien salarié d'un client consultait depuis trois mois les bons et les contrôles de qualité des sites de son ancien employeur |
| Capteurs | reliés aux réseaux sans fil des clients, ils transmettent leurs comptages à la plateforme de la jeune entreprise qui conduit le pilote ; une partie d'entre eux les transmettent en clair |
| Réseau des agences | un réseau unique dans chaque agence : postes des planificateurs, tablettes, imprimantes et accès sans fil des visiteurs (candidats, stagiaires) ; depuis n'importe quel équipement d'une agence, on peut joindre le progiciel de gestion intégré et les serveurs du siège |
| Bons d'intervention | « signés » par le représentant du client d'un trait de doigt sur l'écran de la tablette ou du téléphone ; le trait est enregistré comme une image jointe au bon, avec un nom saisi librement ; rien ne relie la signature au signataire ni ne permet de détecter une modification ultérieure du bon ; en 2028, une quarantaine de bons ont été contestés par des clients (« personne de chez nous n'a signé ») |

**B. La doctrine Zero Trust (résumé, par le service des systèmes d'information, de l'avis de l'ANSSI de 2021)**

- Aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau.
- Chaque demande d'accès est vérifiée selon l'identité de l'utilisateur, l'état de son équipement et le contexte, puis autorisée pour le seul besoin, et elle reste contrôlée.
- Le système est découpé en zones dont les échanges sont limités et surveillés.
- Le modèle est un cadre d'architecture qui se construit progressivement, et non un produit ; il complète la défense en profondeur sans la remplacer.

**C. La demande de M. Olivier QUERVANIL**

« Aujourd'hui, un code à quatre chiffres, une tablette d'agence ou un capteur branché chez un client suffisent pour entrer. Je veux une architecture où chaque accès se mérite, sans bloquer des agents qui pointent avec des téléphones anciens. »

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

### ANNEXE 3.5 – L'état de durabilité et ses données (note de M. Julien PRAVELOT, responsable de la RSE, avril 2029)

**A. Comment sont obtenus les chiffres publiés pour 2028**

L'état de durabilité de l'exercice 2028 a été publié en avril 2029. Ses chiffres sont collectés dans seize tableurs, un par agence, envoyés par courriel et recopiés à la main dans un tableur central ; deux personnes de la RSE y consacrent huit semaines par an.

| Donnée publiée | Source | Méthode |
|---|---|---|
| Eau consommée par les prestations | achats de produits d'entretien des agences, dans le progiciel de gestion intégré | volume de produits acheté multiplié par une dose d'eau par litre de produit, fixée en 2026 ; l'eau des sites, payée par les clients, n'est pas mesurée |
| Produits chimiques consommés | factures d'achats des agences | total des achats de l'année ; stocks des agences non pris en compte |
| Carburant des 900 véhicules de service | relevés des cartes de carburant, reçus chaque mois par courriel dans chaque agence | ressaisis dans le tableur de l'agence ; deux agences ont oublié trois mois, remplacés par une estimation |
| Nombre d'accidents du travail | extraction du logiciel de paie | 410 selon une extraction de janvier 2029, 440 selon une extraction de mars 2029 ; 410 a été publié, sans explication de l'écart |
| Heures de formation | extraction du logiciel de paie et tableurs des agences | trois agences comptent les heures prévues, et non les heures suivies |
| Part des agents à temps partiel | extraction du logiciel de paie | 72 % publiés ; calculée au 31 décembre dans dix agences et en moyenne sur l'année dans les six autres |

**B. Ce que j'observe**

- Dans cinq des seize tableurs, des formules ont été modifiées à la main ou remplacées par des valeurs.
- Aucun chiffre publié ne peut être rapproché de ses sources : on ne sait plus quel tableur, quelle version ni quelle extraction ont servi.
- Les consommations d'eau et de produits ne sont connues que par agence : aucune donnée n'est rattachée à un site.
- Le service des systèmes d'information n'a jamais été associé à la collecte ; les tableurs sont sur mon poste.

**C. La demande d'un grand client**

Un gestionnaire d'immeubles de bureaux, client de CLAIRVESSE sur 120 sites, prépare son propre état de durabilité. Il demande, pour chacun de ses sites, l'eau et les produits consommés par nos prestations en 2028, puis chaque trimestre à partir de 2029, ainsi que la méthode de calcul.

Aucun code d'exigence ni aucun point de données des ESRS, aucun calcul d'émissions et aucun assujettissement ne sont à déterminer ; aucune donnée de santé n'est à traiter.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des agents (identité, pointages géolocalisés, plannings, éléments de paie), des clients et des occupants des sites sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement ; des passages comptés sans identifier les personnes ne sont pas des données personnelles |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué…) ; ce n'est pas une norme d'exigences |
| Services de confiance | règlement (UE) n° 910/2014 (eIDAS), révisé par le règlement (UE) 2024/1183 du 11 avril 2024 (eIDAS 2), en vigueur | cadre européen de l'identification électronique et des services de confiance (signature électronique, cachet électronique, horodatage électronique) ; trois niveaux de signature électronique : simple ; avancée, liée au signataire de manière univoque, qui permet de l'identifier et de détecter toute modification ultérieure du document ; qualifiée, signature avancée créée par un dispositif qualifié de création de signature et reposant sur un certificat qualifié délivré par un prestataire de services de confiance qualifié, équivalente à une signature manuscrite |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, mesure de l'efficacité, amélioration continue ; ses mesures couvrent notamment le contrôle des accès, l'authentification, la cryptographie, la sécurité des réseaux et les relations avec les fournisseurs |
| Architecture de confiance | « Le modèle Zero Trust », avis de l'ANSSI (2021) | cadre d'architecture, et non produit : voir le résumé de l'annexe 3.4 B |
| Information en matière de durabilité | directive (UE) 2022/2464 (CSRD), modifiée en 2025 et par la directive (UE) 2026/470 ; règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027 | les ESRS fixent le contenu d'un état de durabilité : des normes transversales et des normes thématiques (environnement : climat, pollution, eau, biodiversité, ressources et économie circulaire ; social : notamment le personnel de l'entreprise ; gouvernance) ; l'état repose sur la double matérialité (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise) et couvre, dans la mesure nécessaire, la chaîne de valeur ; les informations doivent être pertinentes et fidèles (complètes, neutres, précises), comparables, vérifiables et compréhensibles ; les indicateurs sont définis et calculés de façon cohérente dans le temps ; une estimation est admise si ses principales hypothèses et ses limites sont expliquées |

### Travail à faire

La chaîne qui va du pointage à la paie laisse passer des heures corrigées sans trace, une jeune entreprise propose d'inscrire les bons d'intervention sur un registre distribué, le terrain fait remonter des risques nouveaux, l'architecture accorde sa confiance à quiconque détient un code ou une tablette, et personne ne sait d'où viennent les chiffres de l'état de durabilité. La présidente vous demande d'auditer, de sécuriser et de fiabiliser le système d'information et ses données de durabilité. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – L'audit de la chaîne du pointage à la paie (2 points)**

Rédigez, à partir de l'annexe 3.1, le diagnostic de trois constats de l'audit de la chaîne du pointage à la paie, en précisant pour chacun le constat, le risque, la recommandation, la priorité et l'échéance. Présentez ensuite le plan et les règles de rédaction de la note de synthèse de deux pages au plus destinée à la présidente.

Aucun calcul de paie, aucun droit du travail, aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

**3.2 – Un registre distribué des bons d'intervention ? (1 point)**

Appréciez, à partir des annexes 3.2 et 3.6, la valeur ajoutée, les coûts et deux limites du registre proposé par NODALISSE, en le comparant à la solution centralisée du service des systèmes d'information, puis donnez votre recommandation.

Aucun développement de chaîne de blocs et aucune écriture ne sont attendus.

**3.3 – Les risques qui remontent du terrain (3,5 points)**

Après avoir présenté les quatre types de risques liés au système d'information (cybermenace, défaillance opérationnelle, risque réglementaire, risque métier), classez selon ces types cinq risques tirés de l'annexe 3.3, en couvrant les quatre types. Positionnez chacun sur la cartographie de l'annexe 3.3 en justifiant sa probabilité et son impact, et proposez pour chacun une mesure de traitement. Appréciez enfin l'apport et une limite de l'outil d'IA proposé par HORVELIA.

Aucune analyse juridique et aucun droit du travail ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – Une architecture de confiance (3,5 points)**

Présentez les principes de l'architecture Zero Trust. Proposez ensuite, à partir des annexes 3.4 et 3.6, une architecture de confiance pour quatre situations (les agents, les chefs d'équipe, le portail des clients, les capteurs) en mobilisant l'authentification forte, l'accès conditionnel, la segmentation et le chiffrement, ainsi que la signature électronique des bons d'intervention. Indiquez enfin l'ordre de mise en œuvre et un indicateur d'efficacité de cette architecture, défini par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – Des données de durabilité fiables et traçables (3 points)**

Présentez, à partir des annexes 3.5 et 3.6, les exigences de collecte, de traçabilité et de fiabilité des données d'un état de durabilité conforme aux ESRS. Appliquez-les aux données environnementales et sociales du groupe, puis à la demande du grand client. Proposez enfin trois mesures relevant du système d'information et précisez le rôle de la DSI.

Aucun code d'exigence ni aucun point de données des ESRS, aucun calcul d'émissions et aucun assujettissement ne sont à déterminer.
