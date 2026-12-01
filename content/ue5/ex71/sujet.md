# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 71

**DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DE FABRICATION, DE QUALITÉ ET DES CLIENTS (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
