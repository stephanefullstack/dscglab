# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 72

**DOSSIER 3 – PILOTER, AUDITER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION DU GROUPE (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
